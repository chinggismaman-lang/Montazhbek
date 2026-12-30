// node render.js frames <out> t1,t2,..  |  node render.js video <out.mp4> <бірінші кадр> <соңғы кадр> (30 к/с)
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const[,,mode,out,a,b2]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.error('ҚАТЕ',e.message));await p.goto('file://'+path.join(__dirname,'page.html'));
await p.evaluate(async()=>{for(const f of['800 21px MS','italic 900 21px MS'])await document.fonts.load(f,'Aa1Яяәғқңөұүһі');await document.fonts.ready});
const g=(t,q)=>p.evaluate(([t,q])=>{draw(t);return document.getElementById('k').toDataURL('image/jpeg',q).slice(23)},[t,q]).then(x=>Buffer.from(x,'base64'));
if(mode=='shots')console.log(JSON.stringify(await p.evaluate(()=>SH.map((x,i)=>[x[0],SH[i+1]?SH[i+1][0]:END,x[1]]))));
else if(mode=='cover'){await p.evaluate(()=>cover());fs.writeFileSync(out,await p.evaluate(()=>document.getElementById('k').toDataURL('image/jpeg',.94).slice(23)).then(x=>Buffer.from(x,'base64')))}
else if(mode=='frames'){let i=0;for(const t of a.split(','))fs.writeFileSync(path.join(out,`f${String(i++).padStart(3,'0')}.jpg`),await g(+t,.9))}
else{const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',out],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+b2;i++){if(!f.stdin.write(await g(i/30,.95)))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})();
