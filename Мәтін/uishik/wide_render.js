// EP=N node wide_render.js frames "t1,t2" outdir | video a b (кадр нөмірі a/30, теріс уақыт — тарау картасы) | shots
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const[,,mode,a,b]=process.argv,EP=+(process.env.EP||1);
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>{console.error(e);process.exit(1)});p.on('console',m=>console.error(m.text()));
const css=fs.readFileSync(path.join(__dirname,'film.html'),'utf8').match(/<style>[^]*?<\/style>/)[0].replace(/url\(fonts\/([^)]+)\)/g,(_,f)=>`url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname,'fonts',f)).toString('base64')})`);
await p.setContent(`<!doctype html><meta charset=utf-8>${css}<canvas id=c width=1920 height=1080></canvas>`);
await p.addScriptTag({content:'var EP='+EP});for(const f of[`words${EP>1?EP:''}.js`,'lib.js','shots.js',...(EP>1?[`ep${EP}.js`]:[]),'wide.js','wide_fix.js'])await p.addScriptTag({content:fs.readFileSync(path.join(__dirname,f),'utf8').replace(/^(const|let) /gm,'var ')});
await p.evaluate(async()=>{for(const f of['800 40px MS','900 40px MS','40px CV'])await document.fonts.load(f,'Aaәғқңөұүһі')});
if(mode=='shots'){console.log(JSON.stringify(await p.evaluate(()=>({s:SH.map(s=>s[0]),cut:CUT,intro:INTRO}))));return br.close()}
const get=async t=>Buffer.from(await p.evaluate(t=>{t==-99?thumb():draw(t);return cv.toDataURL('image/jpeg',.94).slice(23)},t),'base64');
if(mode=='frames'){let i=0;for(const t of a.split(','))fs.writeFileSync(path.join(b,`f${String(i++).padStart(2,'0')}.jpg`),await get(+t))}
else for(let i=+a;i<+b;i++){if(!process.stdout.write(await get(i/30)))await new Promise(r=>process.stdout.once('drain',r))}
await br.close()})();
