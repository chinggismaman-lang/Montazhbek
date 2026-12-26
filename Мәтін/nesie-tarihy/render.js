// node render.js frames "t1,t2|cover" outdir   |  node render.js part i n fps outdir
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,mode,a,b,c,d]=process.argv;const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.error('ҚАТЕ',e.message));await p.goto('file://'+path.join(__dirname,'page.html'));await p.evaluate(()=>setup());
 const get=async(expr,arg)=>Buffer.from((await p.evaluate(([e,g])=>{e==='cover'?cover():draw(g[0],g[1]);return document.getElementById('c').toDataURL('image/jpeg',.94)},[expr,arg])).split(',')[1],'base64');
 if(mode==='frames'){fs.mkdirSync(b,{recursive:true});for(const t of a.split(','))fs.writeFileSync(path.join(b,(t==='cover'?t:(+t).toFixed(2).padStart(5,'0'))+'.jpg'),await get(t==='cover'?t:'f',[+t,1/60]))}
 await br.close()})().catch(e=>{console.error(e);process.exit(1)});
