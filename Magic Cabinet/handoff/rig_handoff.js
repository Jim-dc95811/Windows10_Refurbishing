// Headless measure rig for the two-player handoff. Runs the page at several ?lead values,
// reads the OUTPUT (AnalyserNode on BOTH players) and checks it reproduces the known input:
// tones 300,400,500,600,700,800 Hz, 3s each. silence at a seam = GAP, a tone far off a 100-step
// = OVERLAP (two tones summing), a tone much shorter than 3s = SKIP.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
function waitPort(p,ms=8000){return new Promise((res,rej)=>{const net=require('net');const t0=Date.now();
 (function t(){const s=net.connect(p,'127.0.0.1');s.on('connect',()=>{s.end();res();});
  s.on('error',()=>{s.destroy();Date.now()-t0>ms?rej(new Error('noport')):setTimeout(t,200);});})();});}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const EXP=[300,400,500,600,700,800];

function analyze(meas){
  // classify each sample
  const cls=meas.map(m=>{
    if(m.db<-85) return {t:m.t,tone:0,raw:m.hz};              // silent
    const near=Math.round(m.hz/100)*100;
    const off=Math.abs(m.hz-near);
    return {t:m.t,tone:(off<=25?near:-1),raw:m.hz};           // -1 = between tones (overlap)
  });
  // run-length of the live tone (ignore brief blips <3 samples)
  const runs=[]; for(const c of cls){ const last=runs[runs.length-1];
    if(last&&last.tone===c.tone) last.end=c.t; else runs.push({tone:c.tone,start:c.t,end:c.t}); }
  const sil=cls.filter(c=>c.tone===0).length, over=cls.filter(c=>c.tone===-1).length;
  // seam silence: longest silent run
  let maxSilRun=0,cur=0; for(const c of cls){ if(c.tone===0){cur++;maxSilRun=Math.max(maxSilRun,cur);} else cur=0; }
  // tone order actually seen (dedup real tones)
  const seq=[]; for(const r of runs){ if(r.tone>0 && (r.end-r.start)>=0.4){ if(seq[seq.length-1]!==r.tone) seq.push(r.tone); } }
  return {sil,over,maxSilRunSamples:maxSilRun,maxSilMs:Math.round(maxSilRun*60),seq,nsamples:cls.length};
}

(async()=>{
 const HERE='/home/claude/windows10_refurbishing/Magic Cabinet/handoff';
 const srv=spawn('python3',['serve_handoff.py'],{cwd:HERE,stdio:'inherit'});
 await waitPort(8840);
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
   args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']});
 for(const lead of [0,150,300]){
   const pg=await (await b.newContext()).newPage();
   pg.on('pageerror',e=>console.log('[err]',e.message));
   await pg.goto('http://127.0.0.1:8840/?lead='+lead);
   const cap=Date.now()+26000;
   while(Date.now()<cap){ if(await pg.evaluate(()=>window.__done)) break; await sleep(500); }
   await sleep(400);
   const meas=await pg.evaluate(()=>window.__meas());
   await pg.close();
   const a=analyze(meas);
   const seqOK = JSON.stringify(a.seq)===JSON.stringify(EXP);
   console.log(`\n=== lead=${lead}ms ===  samples=${a.nsamples}`);
   console.log(`  tone sequence : ${a.seq.join(',')}  ${seqOK?'(== input ✓)':'(≠ input ✗ expected '+EXP.join(',')+')'}`);
   console.log(`  silent samples: ${a.sil}  (longest silent run ≈ ${a.maxSilMs} ms  <- seam GAP)`);
   console.log(`  overlap samples (two tones at once): ${a.over}`);
   console.log(`  VERDICT: ${seqOK && a.maxSilMs<=120 && a.over<=2 ? 'SEAMLESS (reproduces input)' : (seqOK?'plays all tones but seam artifact (gap/overlap)':'sequence wrong')}`);
 }
 await b.close(); srv.kill(); process.exit(0);
})().catch(e=>{console.error('ERR',e);process.exit(1);});
