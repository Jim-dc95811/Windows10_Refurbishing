const {chromium}=require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
const srv=spawn('python3',['-m','http.server','8864'],{cwd:'/home/claude/tagteam',stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{ await sleep(800);
  const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']});
  const pg=await (await b.newContext()).newPage(); pg.on('pageerror',e=>console.log('[err]',e.message));
  await pg.goto('http://127.0.0.1:8864/live.html');
  const r=await pg.evaluate(()=>window.__live());
  fs.writeFileSync('/home/claude/tagteam/reasm_live.webm',Buffer.from(r.reasm,'base64'));
  fs.writeFileSync('/home/claude/tagteam/chunk0.webm',Buffer.from(r.chunk0,'base64'));
  fs.writeFileSync('/home/claude/tagteam/midchunk.webm',Buffer.from(r.mid,'base64'));
  console.log('live chunks:',r.nchunks,' sizes(first8):',r.sizes.slice(0,8));
  await b.close(); srv.kill();
})().catch(e=>{console.error('ERR',e);srv.kill();process.exit(1);});
