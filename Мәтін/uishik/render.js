// node render.js frames "t1,t2" outdir | node render.js video T0frame T1frame  (jpeg ағыны stdout-қа)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const[,,mode,a,b]=process.argv;
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});p.on('console',m=>console.error(m.text()));
await p.goto('file://'+path.join(__dirname,'film.html')+'?ep='+(process.env.EP||1));await p.evaluate(async()=>{for(const f of['800 40px MS','900 40px MS','40px CV'])await document.fonts.load(f,'Aaәғқңөұүһі')});
const get=async t=>Buffer.from(await p.evaluate(t=>{t<0?cover():draw(t);return cv.toDataURL('image/jpeg',.94).slice(23)},t),'base64');
if(mode=='frames'){let i=0;for(const t of a.split(','))fs.writeFileSync(path.join(b,`f${String(i++).padStart(2,'0')}.jpg`),await get(+t))}
else for(let i=+a;i<+b;i++){if(!process.stdout.write(await get(i/30)))await new Promise(r=>process.stdout.once('drain',r))}
await br.close()})();
