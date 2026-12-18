const {chromium}=require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
const srv=spawn('python3',['-m','http.server','8863'],{cwd:'/home/claude/tagteam',stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{ await sleep(800);
  const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']});
  const pg=await (await b.newContext()).newPage(); pg.on('pageerror',e=>console.log('[err]',e.message));
  await pg.goto('http://127.0.0.1:8863/send.html');
  const b64=await pg.evaluate(()=>window.__send());
  fs.writeFileSync('/home/claude/tagteam/output_final.webm',Buffer.from(b64,'base64'));
  await b.close(); srv.kill(); console.log('output_final.webm written');
})().catch(e=>{console.error('ERR',e);srv.kill();process.exit(1);});
