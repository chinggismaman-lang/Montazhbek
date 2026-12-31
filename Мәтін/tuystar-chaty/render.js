// node render.js frames "t1,t2|cover" outdir   |  node render.js seg from to  (jpeg ағыны stdout-қа)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,m,a,b]=process.argv;const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error(e.message));
await p.goto('file://'+path.join(__dirname,'page.html'));await p.evaluate(()=>window.ready);
const shot=(t,q)=>p.evaluate(([t,q])=>{t==='cover'?cover():draw(t);return document.getElementById('c').toDataURL('image/jpeg',q).slice(23)},[t,q]).then(s=>Buffer.from(s,'base64'));
if(m=='frames'){for(const t of a.split(','))fs.writeFileSync(path.join(b,`${t}.jpg`),await shot(t=='cover'?t:+t,.92))}
else if(m=='cues')console.log(JSON.stringify(await p.evaluate(()=>INFO.cues())));
else for(let i=+a;i<+b;i++){const s=await shot(i/30,.95);if(!process.stdout.write(s))await new Promise(r=>process.stdout.once('drain',r))}
await br.close()})();
