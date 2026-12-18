const { chromium }=require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
const srv=spawn('python3',['-m','http.server','8862'],{cwd:'/home/claude/tagteam',stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{ await sleep(800);
  const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=swiftshader']});
  const pg=await (await b.newContext()).newPage(); pg.on('pageerror',e=>console.log('[err]',e.message));
  await pg.goto('http://127.0.0.1:8862/tag.html');
  const r=await pg.evaluate(a=>window.__tag(a[0],a[1]),[5,4]);
  r.pieces.forEach((b64,i)=>fs.writeFileSync('/home/claude/tagteam/r'+i+'.webm',Buffer.from(b64,'base64')));
  console.log('recorder tag-in at video-times (s):', r.starts.join(', '));
  console.log('wall gap at each handoff (ms):', r.gaps.join(', '));
  await b.close(); srv.kill();
})().catch(e=>{console.error('ERR',e);srv.kill();process.exit(1);});
