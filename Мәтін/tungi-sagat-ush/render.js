// node render.js <outdir> <part> <parts>  — 30 fps, бөлшектеп
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const root=path.resolve(__dirname,'../..'),[out,p,n]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream'});r.end(d||'')})}).listen(0);
const b=await chromium.launch(),pg=await b.newPage();pg.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await pg.goto(`http://localhost:${srv.address().port}/${encodeURIComponent('Мәтін')}/tungi-sagat-ush/index.html`);const dur=await pg.evaluate('init()'),N=Math.round(dur*30),a=Math.round(N*p/n),z=Math.round(N*(+p+1)/n);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${out}/p${p}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=a;i<z;i++){const d=await pg.evaluate(`draw(${i/30});C.toDataURL('image/jpeg',.95)`);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('part',p,'ok',z-a);await b.close();srv.close()})()
