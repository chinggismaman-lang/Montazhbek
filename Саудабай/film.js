// node film.js N frames "t1,t2" OUT | node film.js N video FROM TO OUT.mp4   (кадр нөмірлері)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{const [,,N,mode,a,b,c]=process.argv;const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error('ҚАТЕ',e.message);process.exit(1)});await p.goto('file://'+__dirname+'/page.html');
await p.addScriptTag({path:path.join(__dirname,`../.matin/saudabai-${N}/data.js`)});await p.addScriptTag({path:path.join(__dirname,`film${N}.js`)});
await p.evaluate(async()=>{for(const f of ['700 40px Osw','800 40px Rub','700 40px Cav'])await document.fonts.load(f,'Әқғһіөұү A');setup();await draw(8);await new Promise(r=>setTimeout(r,400))});
const shot=async t=>{await p.evaluate(t=>draw(t),t);return p.screenshot({type:'jpeg',quality:94})};
if(mode=='frames'){const fs=require('fs');for(const t of a.split(','))fs.writeFileSync(`${b}/t${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t))}
else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',c],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+b;i++){const f=await shot(i/30);if(!ff.stdin.write(f))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await br.close()})();
