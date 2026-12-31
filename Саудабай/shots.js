const {chromium}=require('playwright');const out=process.argv[2];const keys=process.argv.slice(3);
(async()=>{const b=await chromium.launch();await Promise.all(keys.map(async k=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(k,e.message));
await p.goto('file://'+__dirname+'/page.html');await p.evaluate(async()=>{for(const f of ['700 40px Osw','800 40px Rub','700 40px Cav'])await document.fonts.load(f,'Әқғһіөұү A')});await p.evaluate(k=>show(k),k);await p.waitForTimeout(500);await p.screenshot({path:`${out}/${k}.png`});}));await b.close()})();
