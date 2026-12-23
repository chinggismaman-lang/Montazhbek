// node render.js sheet <out-dir> | node render.js part <from> <to> <out.mp4>  (30 к/с)
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
(async()=>{const [m,...a]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+path.join(__dirname,'page.html'));await p.evaluate(()=>ready);
if(m=='sheet'){for(const t of a.slice(1)){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${a[0]}/${t}.png`})}await p.evaluate(()=>cover());await p.screenshot({path:a[0]+'/cover.png'})}
else{const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',a[2]],{stdio:['pipe',1,2]});
for(let i=+a[0];i<+a[1];i++){await p.evaluate(t=>seek(t),i/30);const d=await p.screenshot({type:'jpeg',quality:95});if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})()
