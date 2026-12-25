// node render.js frames "t1,t2|cover" outdir   |   node render.js video from to  (jpeg stream -> stdout)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const[,,mode,a,b]=process.argv,br=await chromium.launch({args:['--allow-file-access-from-files']}),p=await br.newPage();p.on('pageerror',e=>console.error(String(e)));
await p.goto('file://'+path.join(__dirname,'page.html')+(process.env.LAYOUT=='h'?'#h':''));await p.evaluate(()=>window.ready);
const shot=async e=>Buffer.from((await p.evaluate(e+";cv.toDataURL('image/jpeg',.94)")).split(',')[1],'base64');
if(mode=='frames')for(const t of a.split(','))fs.writeFileSync(path.join(b,t+'.jpg'),await shot(t=='cover'?'cover()':`draw(${t})`));
else for(let i=+a;i<+b;i++){const f=await shot(`draw(${i/30})`);if(!process.stdout.write(f))await new Promise(r=>process.stdout.once('drain',r))}
await br.close()})();
