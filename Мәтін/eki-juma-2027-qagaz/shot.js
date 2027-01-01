// node shot.js <шығу папкасы> <t1,t2,...|cover>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'../..');
(async()=>{const[out,ts]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const F=path.join(R,'.claude/skills/matin-video/mult/fonts'),b=n=>fs.readFileSync(path.join(F,n)).toString('base64');
const face=['cyrillic','cyrillic-ext','latin'].map((s,i)=>`@font-face{font-family:Mont;font-weight:800;src:url(data:font/woff2;base64,${b(`montserrat-${s}-800-normal.woff2`)});unicode-range:${['U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116','U+0460-052F','U+0000-00FF,U+2000-206F'][i]}}`).join('');
const tl=fs.readFileSync(path.join(R,'.matin/eki-juma-2027/timeline.json'),'utf8');
const br=await chromium.launch(),p=await br.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.setContent(`<style>${face}</style><canvas id=c width=1080 height=1920></canvas><script>const TL=${tl};${fs.readFileSync(path.join(__dirname,'scene.js'))}</script>`);
await p.evaluate(()=>Promise.all(['800 40px Mont'].map(f=>document.fonts.load(f,'Жұма қңғөәһі «2027»'))));
for(const t of ts.split(',')){const s=Date.now();const d=await p.evaluate(t=>{t==='cover'?cover():draw(+t);return cv.toDataURL('image/jpeg',.93)},t);fs.writeFileSync(path.join(out,(t==='cover'?t:(+t).toFixed(3).padStart(7,'0'))+'.jpg'),Buffer.from(d.split(',')[1],'base64'));if(process.env.V)console.log(t,Date.now()-s)}
await br.close()})();
