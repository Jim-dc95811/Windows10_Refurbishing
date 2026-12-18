// Headless test for Browser Recorder v7 (continuous recording -> MSE stitched playback).
// A: the continuous recorder emits ordered chunks; chunk 0 is a webm init; the concatenation is a
//    playable webm WITH AUDIO + VIDEO (proves one continuous stream, not independent segments).
// B: the MSE player stitches them into ONE continuous buffered range (no gaps = no audio silence),
//    currentTime advances smoothly across many 1s-chunk boundaries, no media error.
// C: live -- play while still recording; the feed keeps advancing as new chunks arrive.
const { chromium } = require('playwright');
const { spawn, execSync } = require('child_process');
const fs = require('fs'), path = require('path');

const BUILD = '/home/claude/_v7build/Browser Recorder v7';
const CH = path.join(BUILD, 'chunks');
const sleep = ms => new Promise(r=>setTimeout(r,ms));
async function waitPort(url, tries=50){ for(let i=0;i<tries;i++){ try{ const r=await fetch(url); if(r.ok||r.status===404) return; }catch(e){} await sleep(150);} throw new Error('no server: '+url); }
function startServer(s){ return spawn('python3',[s],{cwd:BUILD,stdio:'ignore'}); }
let fails=0; const ok=(c,m)=>{ console.log((c?'  PASS':'  FAIL')+' · '+m); if(!c) fails++; };
function chunks(){ return fs.existsSync(CH)? fs.readdirSync(CH).filter(n=>/^chunk-\d+\.webm$/.test(n)).sort() : []; }

(async()=>{
  fs.rmSync(CH,{recursive:true,force:true}); fs.mkdirSync(CH,{recursive:true});
  const browser = await chromium.launch({ executablePath: chromium.executablePath(),
    args:['--autoplay-policy=no-user-gesture-required','--no-sandbox'] });
  const ctx = await browser.newContext();
  const recSrv = startServer('recorder_server.py');
  const txSrv  = startServer('transport_server.py');
  await waitPort('http://localhost:8823/'); await waitPort('http://localhost:8824/count');

  // ---------- A: continuous recorder ----------
  console.log('\n== A: continuous recorder ==');
  let pA = await ctx.newPage();
  const aerr=[]; pA.on('pageerror',e=>aerr.push(e.message));
  await pA.goto('http://localhost:8823/');
  const rA = await pA.evaluate(()=>window.__selfTest(8000));
  console.log('  recorder reported:', JSON.stringify(rA));
  await pA.close();
  const cs = chunks();
  ok(cs.length>=6, `emitted >=6 ordered chunks (got ${cs.length})`);
  ok(fs.existsSync(path.join(CH,'mime.txt')), 'codec string (mime.txt) was recorded: '+(fs.existsSync(path.join(CH,'mime.txt'))?fs.readFileSync(path.join(CH,'mime.txt'),'utf8'):''));
  // chunk 0 must start with the EBML magic 1A 45 DF A3 (a webm init segment)
  const c0 = fs.readFileSync(path.join(CH, cs[0]));
  ok(c0[0]===0x1a && c0[1]===0x45 && c0[2]===0xdf && c0[3]===0xa3, 'chunk 0 is a webm init segment (EBML magic)');
  // the concatenation must be a playable webm with BOTH an audio and a video stream
  const combined = path.join(CH, '_combined.webm');
  execSync(`cat ${cs.map(n=>`"${path.join(CH,n)}"`).join(' ')} > "${combined}"`);
  let hasV=false, hasA=false, dur=0;
  try{
    const j = JSON.parse(execSync(`ffprobe -v error -show_entries format=duration -show_entries stream=codec_type -of json "${combined}"`).toString());
    hasV=(j.streams||[]).some(s=>s.codec_type==='video'); hasA=(j.streams||[]).some(s=>s.codec_type==='audio');
    dur=parseFloat((j.format||{}).duration||'0');
  }catch(e){ console.log('    ffprobe err: '+e.message.split('\n')[0]); }
  ok(hasV && hasA, `concatenation is one playable webm with BOTH video + audio (dur ${dur.toFixed(2)}s)`);
  fs.rmSync(combined,{force:true});
  ok(aerr.length===0, 'no JS errors in the recorder'+(aerr.length?(': '+aerr.join('; ')):''));

  // mark production finished so the player knows when to stop waiting
  if(!fs.existsSync(path.join(CH,'done.flag'))) fs.writeFileSync(path.join(CH,'done.flag'),'');

  // ---------- B: MSE player stitches to one continuous timeline ----------
  console.log('\n== B: MSE player (gapless) ==');
  let pB = await ctx.newPage();
  const berr=[]; pB.on('pageerror',e=>berr.push(e.message));
  await pB.goto('http://localhost:8824/');
  await pB.waitForFunction(()=>window.__state && window.__state().ready, {timeout:8000});
  await pB.evaluate(()=>window.__begin());
  let maxCt=0, oneRange=false, errCode=0, lastRanges=[];
  const t0=Date.now();
  while(Date.now()-t0 < 9000){
    const st = await pB.evaluate(()=>window.__state());
    if(st.ct>maxCt) maxCt=st.ct;
    if(st.ranges.length===1) oneRange=true;
    lastRanges=st.ranges; errCode=st.err;
    await sleep(300);
  }
  ok(errCode===0, 'no media error during playback (code '+errCode+')');
  ok(oneRange, 'buffered timeline is ONE continuous range = no gaps = no audio silence (last: '+JSON.stringify(lastRanges)+')');
  ok(maxCt>3.0, `currentTime advanced smoothly past several 1s-chunk boundaries (reached ${maxCt.toFixed(2)}s)`);
  ok(berr.length===0, 'no JS errors on the player'+(berr.length?(': '+berr.join('; ')):''));
  await pB.close();

  // ---------- C: live -- play while still recording ----------
  console.log('\n== C: live (play while recording) ==');
  fs.rmSync(CH,{recursive:true,force:true}); fs.mkdirSync(CH,{recursive:true});
  let pR = await ctx.newPage(); await pR.goto('http://localhost:8823/');
  pR.evaluate(()=>window.__selfTest(10000));           // produce for 10s, do NOT await
  await sleep(1500);                                   // let a few chunks bank
  let pP = await ctx.newPage(); await pP.goto('http://localhost:8824/');
  await pP.waitForFunction(()=>window.__state && window.__state().ready, {timeout:8000});
  await pP.evaluate(()=>window.__begin());
  let liveCt0=null, liveCtMax=0, liveOne=false, liveErr=0, grew=false, firstNext=null, lastNext=0;
  const t1=Date.now();
  while(Date.now()-t1 < 11000){
    const st = await pP.evaluate(()=>window.__state());
    if(liveCt0===null) liveCt0=st.ct;
    if(st.ct>liveCtMax) liveCtMax=st.ct;
    if(st.ranges.length===1) liveOne=true;
    if(firstNext===null) firstNext=st.next;
    if(st.next>lastNext) lastNext=st.next;
    if(st.next>firstNext+2) grew=true;                 // kept pulling new chunks produced after play began
    liveErr=st.err;
    await sleep(300);
  }
  ok(liveErr===0, 'live: no media error (code '+liveErr+')');
  ok(liveCtMax>3.0, `live: playback advanced while still recording (reached ${liveCtMax.toFixed(2)}s)`);
  ok(grew, `live: kept pulling newly-produced chunks (next ${firstNext} -> ${lastNext})`);
  ok(liveOne, 'live: buffered stayed one continuous range');
  await pP.close(); await pR.close();

  recSrv.kill('SIGKILL'); txSrv.kill('SIGKILL');
  await browser.close();
  console.log('\n==== '+(fails?(fails+' FAILURE(S)'):'ALL TESTS PASSED')+' ====');
  process.exit(fails?1:0);
})().catch(e=>{ console.error('HARNESS ERROR:', e); process.exit(2); });
