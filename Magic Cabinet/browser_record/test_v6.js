// Headless test for Browser Recorder v6 (segment loop + continuous player).
// Test A: the recorder's segment loop produces multiple INDEPENDENTLY-PLAYABLE .webm files.
// Test B: the continuous player crosses segment boundaries (playIdx advances, src changes, no reset).
// Test C: the player picks up a NEW segment that arrives during playback (live/ongoing feed).
const { chromium } = require('playwright');
const { spawn, execSync } = require('child_process');
const fs = require('fs'), path = require('path');

const BUILD = '/home/claude/_v6build/Browser Recorder v6';
const REC = path.join(BUILD, 'recordings');

function sleep(ms){ return new Promise(r=>setTimeout(r,ms)); }
async function waitPort(url, tries=40){
  for(let i=0;i<tries;i++){ try{ const r=await fetch(url); if(r.ok||r.status===404) return true; }catch(e){} await sleep(150); }
  throw new Error('server never came up: '+url);
}
function startServer(script){
  const p = spawn('python3', [script], { cwd: BUILD, stdio:'ignore' });
  return p;
}
let fails=0; const ok=(c,m)=>{ console.log((c?'  PASS':'  FAIL')+' · '+m); if(!c) fails++; };

(async()=>{
  // clean slate
  fs.rmSync(REC, {recursive:true, force:true}); fs.mkdirSync(REC, {recursive:true});

  const browser = await chromium.launch({
    executablePath: chromium.executablePath(),
    args:['--autoplay-policy=no-user-gesture-required','--no-sandbox']
  });
  const ctx = await browser.newContext();

  // ---------- Test A: recorder segment loop ----------
  console.log('\n== Test A: recorder segment loop ==');
  const recSrv = startServer('recorder_server.py');
  await waitPort('http://localhost:8823/');
  let pageA = await ctx.newPage();
  await pageA.goto('http://localhost:8823/');
  // 7s of recording at 2s segments -> expect ~3-4 complete segments
  const resA = await pageA.evaluate(()=>window.__selfTest(7000, 2000));
  console.log('  recorder reported:', JSON.stringify(resA));
  await pageA.close();
  recSrv.kill('SIGKILL'); await sleep(300);

  const segs = fs.readdirSync(REC).filter(n=>n.endsWith('.webm')).sort();
  ok(segs.length>=3, `produced >=3 segments (got ${segs.length}: ${segs.join(', ')})`);
  // each must be an independently-playable webm (ffprobe decodes a video stream + real duration)
  let allPlayable=true, durs=[];
  for(const n of segs){
    try{
      const out = execSync(`ffprobe -v error -show_entries format=duration -show_entries stream=codec_type -of json "${path.join(REC,n)}"`).toString();
      const j = JSON.parse(out);
      const hasVideo = (j.streams||[]).some(s=>s.codec_type==='video');
      const dur = parseFloat((j.format||{}).duration||'0');
      durs.push(dur.toFixed(2));
      if(!hasVideo || !(dur>0)) allPlayable=false;
    }catch(e){ allPlayable=false; console.log('    ffprobe failed on '+n+': '+e.message.split('\n')[0]); }
  }
  ok(allPlayable, `every segment is independently playable (durations s: ${durs.join(', ')})`);

  // ---------- Test B: continuous player crosses boundaries ----------
  console.log('\n== Test B: continuous player ==');
  const txSrv = startServer('transport_server.py');
  await waitPort('http://localhost:8824/list');
  let pageB = await ctx.newPage();
  const errsB=[]; pageB.on('pageerror',e=>errsB.push(e.message));
  await pageB.goto('http://localhost:8824/');
  await pageB.waitForFunction(()=>window.__state && window.__state().knownN>=2, {timeout:5000});
  await pageB.evaluate(()=>window.__begin());
  // sample for ~ total duration + margin
  const totalMs = Math.min(16000, (segs.length*2200)+2000);
  const names=new Set(); let maxIdx=0, everReset=false, lastByName={};
  const t0=Date.now();
  while(Date.now()-t0 < totalMs){
    const st = await pageB.evaluate(()=>window.__state());
    if(st.curName){ names.add(st.curName);
      // within the SAME segment, currentTime must not jump back to 0 (the v5 reset bug)
      if(lastByName[st.curName]!==undefined && st.curTime+0.05 < lastByName[st.curName] && st.curTime<0.2) everReset=true;
      lastByName[st.curName]=st.curTime;
    }
    if(st.playIdx>maxIdx) maxIdx=st.playIdx;
    await sleep(300);
  }
  ok(maxIdx>=1, `advanced past at least one boundary (reached segment index ${maxIdx})`);
  ok(names.size>=2, `played at least 2 different segment files (saw ${names.size})`);
  ok(!everReset, 'no mid-segment reset-to-zero (v5 reset bug stays dead)');
  ok(errsB.length===0, 'no JS errors on the player page'+(errsB.length?(': '+errsB.join('; ')):''));
  await pageB.close();

  // ---------- Test C: live pickup of a new segment ----------
  console.log('\n== Test C: live pickup of a newly-arrived segment ==');
  // reset to just the first 2 segments, start the player, then drop in a 3rd mid-play.
  const keep = segs.slice(0,2);
  for(const n of fs.readdirSync(REC)) if(!keep.includes(n)) fs.rmSync(path.join(REC,n));
  let pageC = await ctx.newPage();
  await pageC.goto('http://localhost:8824/');
  await pageC.waitForFunction(()=>window.__state().knownN>=2,{timeout:5000});
  const beforeN = await pageC.evaluate(()=>{ window.__begin(); return window.__state().knownN; });
  await sleep(1200);
  // a new segment lands on disk (simulate the recorder saving the next one)
  const src = path.join(REC, keep[1]);
  const newName = keep[1].replace(/-(\d+)\.webm$/, (m,d)=>'-'+String(+d+5).padStart(6,'0')+'.webm');
  fs.copyFileSync(src, path.join(REC, newName));
  // wait for the poll (1.5s) to see it and for playback to reach it
  let sawNew=false, reachedNew=false;
  const t1=Date.now();
  while(Date.now()-t1 < 9000){
    const st = await pageC.evaluate(()=>window.__state());
    if(st.knownN>beforeN) sawNew=true;
    if(st.curName===newName) reachedNew=true;
    if(sawNew && reachedNew) break;
    await sleep(300);
  }
  ok(sawNew, `player picked up the new segment via /list poll (knownN went ${beforeN} -> ${beforeN+1})`);
  ok(reachedNew, 'player played through to the newly-arrived segment (continuous live feed)');
  await pageC.close();

  txSrv.kill('SIGKILL');
  await browser.close();
  console.log('\n==== '+(fails?(fails+' FAILURE(S)'):'ALL TESTS PASSED')+' ====');
  process.exit(fails?1:0);
})().catch(e=>{ console.error('HARNESS ERROR:', e); process.exit(2); });
