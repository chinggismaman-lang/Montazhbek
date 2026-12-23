const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,df,ts,out]=process.argv,b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error('ҚАТЕ',e.message);process.exitCode=1});p.on('requestfailed',r=>console.error('жүктелмеді',r.url()));
await p.goto('file://'+path.join(__dirname,'page.html'));
await p.evaluate(async()=>{for(const f of['800 80px MS','italic 900 80px MS'])await document.fonts.load(f,'AаәғқңөұүһіЖ2!');});
await p.evaluate(d=>setup(d),JSON.parse(fs.readFileSync(df,'utf8')));let i=0;
for(const t of ts.split(',')){await p.evaluate(t=>t=='cover'?cover():draw(+t),t);await p.screenshot({path:path.join(out,String(i++).padStart(2,'0')+'.jpg'),type:'jpeg',quality:93})}
await b.close()})();
