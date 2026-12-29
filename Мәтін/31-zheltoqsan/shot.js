// node shot.js <папка> <кадр,кадр|cover...>
const {chromium}=require('playwright'),p=require('path');
(async()=>{const[,,dir,list]=process.argv;const b=await chromium.launch();const g=await b.newPage({viewport:{width:1080,height:1920}});
g.on('pageerror',e=>console.log('ERR',e.message));await g.goto('file://'+p.join(__dirname,'page.html'));await g.evaluate('boot()');
for(const f of list.split(',')){await g.evaluate(f=='cover'?'drawCover()':`draw(${f})`);await g.screenshot({path:`${dir}/${f}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
