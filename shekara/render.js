// node render.js <бөлім> frames "t1,t2" <папка> | video <a> <b> <fps>  (jpeg ағыны stdout-қа)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,n,mode,a1,a2,a3]=process.argv;const WD=!!process.env.WIDE;const S=JSON.parse(fs.readFileSync(path.join(__dirname,`p${n}.subs.json`)));
 const b=await chromium.launch(),p=await b.newPage({viewport:WD?{width:1920,height:1080}:{width:1080,height:1920}});p.on('pageerror',e=>console.error('ҚАТЕ',e.message));
 await p.goto('file://'+path.join(__dirname,'page.html'));await p.addScriptTag({path:path.join(__dirname,'set.js')});if(WD)await p.addScriptTag({path:path.join(__dirname,'wide.js')});await p.addScriptTag({path:path.join(__dirname,`p${n}.js`)});
 // FILM=ұзақтық: толық фильм — «Жалғасы бар» карточкасы жоқ, басы-соңы қараңғыланады
 if(process.env.FILM)await p.evaluate(([n,D])=>{if(n<5){const e=SC.pop()[0];for(let i=CUTS.length;i--;)if(CUTS[i]>=e)CUTS.splice(i,1)}window.FD=D;window.FN=n},[+n,+process.env.FILM]);
 await p.evaluate(async S=>{window.S=S;await document.fonts.load('900 60px M','Aәғқңөұүһі');await document.fonts.ready;const k=document.getElementById('k'),wd=typeof WIDE!=='undefined',sw=wd?WW:W,sh=wd?HH:H;k.width=sw;k.height=sh;c=k.getContext('2d',{willReadFrequently:true});
  // whip-ауысу: кесуге жақын кадрлар көлденең сырғып, бұлдырайды
  window.draw=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,sw,sh);if(wd){VW=VIEW(t);base()}
   let dx=0;for(const q of CUTS){const d=t-q;if(d>-.1&&d<0)dx=-Math.pow((d+.1)/.1,2)*620;if(d>=0&&d<.14)dx=Math.pow(1-d/.14,2)*620}
   if(Math.abs(dx)>12){const o=new OffscreenCanvas(sw,sh),m=c;c=o.getContext('2d');if(wd)base();scene(t);if(window.over)over(t);c=m;c.save();c.setTransform(1,0,0,1,0,0);const n=9;for(let i=0;i<n;i++){c.globalAlpha=1/(i+1);const x=dx*(.55+.9*i/n);for(const w of [-sw,0,sw])c.drawImage(o,x+w,0)}c.restore()}else{scene(t);if(window.over)over(t)}
   dots('#000',.13);vign(.5);subs(S.subs,t);mark(S.mark);if(window.FD&&t>=0){const k=Math.max(FN>1?1-t/.25:0,1-(FD-.04-t)/.4);if(k>0){c.setTransform(1,0,0,1,0,0);c.fillStyle=`rgba(0,0,0,${Math.min(1,k)})`;c.fillRect(0,0,sw,sh)}}return k.toDataURL('image/jpeg',.92).slice(23)}},S);
 if(mode==='frames'){for(const t of a1.split(','))fs.writeFileSync(path.join(a2,`f${(+t).toFixed(2).padStart(6,'0')}.jpg`),Buffer.from(await p.evaluate(t=>draw(t),+t),'base64'))}
 else{for(let i=+a1;i<+a2;i++){const u=Buffer.from(await p.evaluate(t=>draw(t),i/a3),'base64');if(!process.stdout.write(u))await new Promise(r=>process.stdout.once('drain',r))}}
 await b.close()})();
