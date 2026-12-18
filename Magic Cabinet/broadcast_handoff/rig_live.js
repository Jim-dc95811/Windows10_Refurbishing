// Integration rig for the broadcast-handoff package. Tests the NEW code paths headless
// (getDisplayMedia is Jim's one live gesture — the documented exception — so the recorder
// is driven off a synthetic canvas+oscillator stream instead).
//   A) recorder segment-loop -> server receives N valid, standalone .webm segments
//   B) viewer, DEEP BUFFER (all segs present): idx timeline 0..5, continuous playback, idle muted
//   C) viewer, LIVE ARRIVAL (segs POSTed over time): same, picks up each new segment
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path'), http = require('http');
const DIR = '/home/claude/windows10_refurbishing/Magic Cabinet/broadcast_handoff';
const SF = path.join(DIR, 'System Files');
const PORT = 8850, BASE = 'http://127.0.0.1:' + PORT;
const sleep = ms => new Promise(r => setTimeout(r, ms));
function waitPort(p, ms = 8000){ return new Promise((res, rej) => { const net = require('net'); const t0 = Date.now();
  (function t(){ const s = net.connect(p, '127.0.0.1'); s.on('connect', () => { s.end(); res(); });
    s.on('error', () => { s.destroy(); Date.now()-t0>ms ? rej(new Error('noport')) : setTimeout(t, 150); }); })(); }); }
function postSeg(i, buf){ return new Promise((res, rej) => {
  const req = http.request(BASE + '/seg?i=' + i, { method:'POST', headers:{'Content-Length':buf.length} },
    r => { let d=''; r.on('data',c=>d+=c); r.on('end',()=>res(d)); });
  req.on('error', rej); req.write(buf); req.end(); }); }
function getJSON(p){ return new Promise((res,rej)=>{ http.get(BASE+p, r=>{ let d=''; r.on('data',c=>d+=c); r.on('end',()=>res(JSON.parse(d))); }).on('error',rej); }); }

let PASS = true; const ok = (c,m)=>{ console.log((c?'  ✓':'  ✗')+' '+m); if(!c) PASS=false; };

(async () => {
  // clean segments, start server
  const segdir = path.join(SF, 'segments'); fs.rmSync(segdir, {recursive:true, force:true});
  const srv = spawn('python3', ['broadcast_server.py'], { cwd: SF, stdio:'inherit', env:{...process.env, BH_PORT:String(PORT)} });
  await waitPort(PORT);
  const browser = await chromium.launch({ executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader'] });

  // ---- TEST A: recorder segment loop produces standalone segments ----
  console.log('\nA) recorder segment-loop -> server');
  { const pg = await (await browser.newContext()).newPage();
    pg.on('pageerror', e=>console.log('[rec err]', e.message));
    await pg.goto(BASE + '/record?seg=1');
    await pg.evaluate(async () => {
      const cv = document.createElement('canvas'); cv.width=160; cv.height=90; const cx=cv.getContext('2d');
      let f=0; setInterval(()=>{ cx.fillStyle=['#300','#030','#003','#330'][f++%4]; cx.fillRect(0,0,160,90); }, 100);
      const vs = cv.captureStream(30);
      const ac = new AudioContext(); const osc = ac.createOscillator(); osc.frequency.value=440;
      const dst = ac.createMediaStreamDestination(); osc.connect(dst); osc.start();
      const s = new MediaStream([...vs.getVideoTracks(), ...dst.stream.getAudioTracks()]);
      window.__testStart(s);
    });
    await sleep(7200);
    await pg.evaluate(()=>window.__testStop());
    await sleep(700);
    const list = await getJSON('/list');
    // loop CONTINUES past the first two (>=3 = it keeps making segments); exact throughput is
    // headless/synthetic overhead, not the product — the real per-boundary gap is Jim's run to measure.
    ok(list.segs.length >= 3, `loop made ${list.segs.length} sequential segments (continues past #0/#1)`);
    // each is a standalone webm: EBML magic 1A 45 DF A3 at byte 0
    let allEbml = true;
    for (const i of list.segs){ const b = fs.readFileSync(path.join(segdir, `seg_${i}.webm`));
      if (!(b[0]===0x1a && b[1]===0x45 && b[2]===0xdf && b[3]===0xa3)) allEbml=false; }
    ok(allEbml, 'every segment starts with the EBML header (independently playable)');
    await pg.close();
  }

  // segment fixtures (known tones) for the viewer tests
  const fixtures = [0,1,2,3,4,5].map(i => fs.readFileSync(path.join(DIR, `seg_${i}.webm`)));

  async function runViewer(label, arrival){
    fs.rmSync(segdir, {recursive:true, force:true}); fs.mkdirSync(segdir);
    if (arrival === 'all'){ for (let i=0;i<6;i++) await postSeg(i, fixtures[i]); }
    const pg = await (await browser.newContext()).newPage();
    pg.on('pageerror', e=>console.log('[view err]', e.message));
    await pg.goto(BASE + '/view?lead=150');
    const timeline = []; let drip = null;
    if (arrival === 'live'){ await postSeg(0, fixtures[0]); let n=1;
      drip = setInterval(async()=>{ if(n<6){ await postSeg(n, fixtures[n]); n++; } }, 2500); }
    await pg.evaluate(()=>window.__tuneIn());
    const t0 = Date.now();
    while (Date.now()-t0 < 21000){
      const st = await pg.evaluate(()=>{ const s=window.__state(); const lv=document.getElementById('v'+s.live);
        const idle=document.getElementById('v'+(s.live^1));
        return {idx:s.idx, lct:lv?+lv.currentTime.toFixed(2):-1, lvol:lv?lv.volume:-1,
                lpaused:lv?lv.paused:true, ivol:idle?idle.volume:-1}; });
      timeline.push({t:((Date.now()-t0)/1000).toFixed(1), ...st});
      if (st.idx===5 && st.lct>2.5) break;
      await sleep(250);
    }
    if (drip) clearInterval(drip);
    await pg.close();
    // analyze
    const idxSeq = []; for (const s of timeline){ if (idxSeq[idxSeq.length-1]!==s.idx && s.idx>=0) idxSeq.push(s.idx); }
    const monotonic = idxSeq.every((v,k)=> k===0 || v===idxSeq[k-1]+1);
    const reached5 = idxSeq[idxSeq.length-1]===5;
    const startedOK = idxSeq[0]===0;
    // live player muted-idle + advancing: sample where idx stable
    let idleMuted=true, liveAudible=true;
    for (const s of timeline){ if(s.idx<0) continue; if(s.ivol>0.01) idleMuted=false; if(s.lvol<0.99) liveAudible=false; }
    // continuity: within a segment, live currentTime should advance (not stall long)
    let maxStall=0, run=0, prev=null;
    for (const s of timeline){ if(prev && s.idx===prev.idx){ if(Math.abs(s.lct-prev.lct)<0.02) run++; else run=0; maxStall=Math.max(maxStall,run); } prev=s; }
    console.log(`\n${label}:  idx sequence ${idxSeq.join(',')}`);
    ok(startedOK, 'started at seg 0');
    ok(monotonic, 'idx advanced 0→1→2… with no skip/back');
    ok(reached5, 'reached the last segment (5)');
    ok(idleMuted, 'idle player stays muted (volume 0) — no overlap');
    ok(liveAudible, 'live player stays at full volume');
    ok(maxStall<=3, `no long playback stall (max flat-run ${maxStall} samples ≈ ${maxStall*250}ms)`);
  }

  console.log('\nB) viewer — DEEP BUFFER (all segments already present)');
  await runViewer('B deep-buffer', 'all');
  console.log('\nC) viewer — LIVE ARRIVAL (segments POSTed over time, viewer kept ahead)');
  await runViewer('C live-arrival', 'live');

  await browser.close(); srv.kill();
  console.log('\n' + (PASS ? 'ALL PASS' : 'FAIL'));
  process.exit(PASS ? 0 : 1);
})().catch(e => { console.error('ERR', e); process.exit(1); });
