const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,df,a,z]=process.argv,D=JSON.parse(fs.readFileSync(df,'utf8')),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error(e.message);process.exit(1)});
await p.goto('file://'+path.join(__dirname,'page.html'));
await p.evaluate(async()=>{for(const f of['800 80px MS','italic 900 80px MS'])await document.fonts.load(f,'AаәғқңөұүһіЖ2!')});
await p.evaluate(d=>setup(d),D);
for(let i=+a;i<+z;i++){const s=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.94).slice(23)},i/D.fps);
if(!process.stdout.write(Buffer.from(s,'base64')))await new Promise(r=>process.stdout.once('drain',r))}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
