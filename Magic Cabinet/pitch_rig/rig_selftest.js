// Sandbox self-test for the Pitch Rig.
// Records ~RECSEC of a known 1000 Hz tone through a continuous MediaRecorder, then replays the
// SAME chunks through the MSE measure-player in BOTH sb.mode values, reading the played tone's
// peak frequency as a number. Decides whether mode="sequence" holds the pitch.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');

const RIG = '/home/claude/_webmexp/Pitch Rig';
const RECSEC = parseInt(process.env.RECSEC || '60', 10);
const TONE = 1000;

function waitPort(p, ms=8000){ return new Promise((res,rej)=>{ const net=require('net'); const t0=Date.now();
  (function tryc(){ const s=net.connect(p,'127.0.0.1'); s.on('connect',()=>{s.end();res();});
    s.on('error',()=>{ s.destroy(); if(Date.now()-t0>ms) rej(new Error('port '+p+' never came up')); else setTimeout(tryc,200); }); })(); }); }
const sleep = ms => new Promise(r=>setTimeout(r,ms));
function median(a){ if(!a.length) return NaN; const b=[...a].sort((x,y)=>x-y); return b[b.length>>1]; }

(async () => {
  // clean chunk store
  require('fs').rmSync(path.join(RIG,'chunks'),{recursive:true,force:true});
  require('fs').mkdirSync(path.join(RIG,'chunks'),{recursive:true});

  const rec = spawn('python3',['recorder_server.py'],{cwd:RIG,stdio:'inherit'});
  const trn = spawn('python3',['measure_transport_server.py'],{cwd:RIG,stdio:'inherit'});
  await waitPort(8823); await waitPort(8824);

  const browser = await chromium.launch({
    executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']
  });
  const ctx = await browser.newContext();

  // ---- RECORD ----
  console.log(`\n=== RECORD ${RECSEC}s of a ${TONE} Hz tone (continuous MediaRecorder) ===`);
  const sender = await ctx.newPage();
  sender.on('console', m => { const t=m.text(); if(/start|stopped|FAIL/.test(t)) console.log('  [sender]', t); });
  await sender.goto('http://127.0.0.1:8823/');
  await sender.evaluate(s => window.__start(s), RECSEC);
  const t0=Date.now();
  while(!(await sender.evaluate(()=>window.__done===true))){ if(Date.now()-t0>(RECSEC+20)*1000){ console.log('  record timed out'); break; } await sleep(500); }
  const realdur = await sender.evaluate(()=>window.__realdur||0);
  const nchunks = await sender.evaluate(()=>window.__chunks?window.__chunks():0);
  console.log(`  recorded realdur=${realdur.toFixed(2)}s  chunks=${nchunks}`);
  await sender.close();

  // ---- PLAY + MEASURE in each mode ----
  const results={};
  for(const mode of ['sequence','segments']){
    console.log(`\n=== PLAY via MSE  (sb.mode="${mode}")  and measure peak Hz ===`);
    const p = await ctx.newPage();
    p.on('pageerror', e=>console.log('  [player err]', e.message));
    await p.goto('http://127.0.0.1:8824/?mode='+mode+'&tone='+TONE);
    // wait ready
    let r0=Date.now();
    while(!(await p.evaluate(()=>window.__state().ready))){ if(Date.now()-r0>15000){ console.log('  never got ready'); break; } await sleep(300); }
    await p.evaluate(()=>window.__begin());
    // play through: stop when ended and currentTime stalls, or cap at realdur+25s
    let last=-1, stall=0, cap=Date.now()+(realdur+25)*1000;
    while(Date.now()<cap){
      const st=await p.evaluate(()=>window.__state());
      if(st.ct===last){ if(++stall>=6 && st.ended) break; } else stall=0;
      last=st.ct;
      await sleep(1000);
    }
    const meas = await p.evaluate(()=>window.__measurements());
    const st = await p.evaluate(()=>window.__state());
    await p.close();

    // analyse: steady region = rows after 3s wall, with a real signal (db > -90)
    const steady = meas.filter(m=>m.wall>=3 && m.db>-90);
    const hz = steady.map(m=>m.hz);
    const medHz = Math.round(median(hz));
    // played-rate: how fast currentTime advanced vs wall over the steady region
    let rate=NaN;
    if(steady.length>=2){ const a=steady[0], b=steady[steady.length-1];
      rate = (b.ct-a.ct)/((b.wall-a.wall)||1); }
    const lastB = meas.length? meas[meas.length-1].bEnd : 0;
    results[mode]={medHz, rate:+rate.toFixed(3), lastB:+lastB.toFixed(2), rows:meas.length, err:st.err};
    console.log(`  samples=${meas.length}  err=${st.err}`);
    console.log(`  wall  played  buffered  peakHz`);
    for(const m of meas.filter((_,i)=>i%Math.max(1,Math.ceil(meas.length/12))===0))
      console.log(`  ${String(m.wall).padStart(5)} ${String(m.ct).padStart(6)} ${String(m.bEnd).padStart(8)} ${String(m.hz).padStart(6)}`);
    console.log(`  => median peak = ${medHz} Hz | played/wall rate = ${results[mode].rate}x | final buffered = ${results[mode].lastB}s`);
  }

  // ---- VERDICT ----
  console.log('\n================ VERDICT ================');
  console.log(`recorded ~${realdur.toFixed(1)}s of a ${TONE} Hz tone`);
  for(const mode of ['sequence','segments']){
    const r=results[mode]; if(!r){console.log(mode+': no data');continue;}
    const pitchOK = Math.abs(r.medHz-TONE)<=40;
    const rateOK  = Math.abs(r.rate-1)<=0.08;
    console.log(`${mode.padEnd(9)}: peak ${r.medHz} Hz (${pitchOK?'PITCH OK':'PITCH OFF'}), play rate ${r.rate}x (${rateOK?'rate OK':'rate OFF'}), buffered ${r.lastB}s, ${r.rows} samples`);
  }
  const seq=results.sequence;
  if(seq && Math.abs(seq.medHz-TONE)<=40 && Math.abs(seq.rate-1)<=0.08)
    console.log('RESULT: mode="sequence" holds the tone at correct pitch & speed in-sandbox.');
  else
    console.log('RESULT: sequence did NOT come out clean in-sandbox — read the table above.');

  await browser.close(); rec.kill(); trn.kill();
  process.exit(0);
})().catch(e=>{ console.error('RIG ERROR', e); process.exit(1); });
