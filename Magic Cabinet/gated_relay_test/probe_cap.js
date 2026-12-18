const { chromium } = require('playwright');
const { spawn } = require('child_process'); const fs=require('fs');
const srv = spawn('python3',['-m','http.server','8861'],{cwd:'/home/claude/tagteam',stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{ await sleep(800);
  const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']});
  const pg=await (await b.newContext()).newPage();
  pg.on('pageerror',e=>console.log('[err]',e.message));
  await pg.goto('http://127.0.0.1:8861/cap.html');
  const r=await pg.evaluate(s=>window.__rec(s), 3);
  console.log('audioTracks=%d videoTracks=%d bytes=%d mime=%s', r.audioTracks, r.videoTracks, r.bytes, r.mime);
  fs.writeFileSync('/home/claude/tagteam/probe_cap.webm', Buffer.from(r.b64,'base64'));
  await b.close(); srv.kill();
})().catch(e=>{console.error('ERR',e);srv.kill();process.exit(1);});
