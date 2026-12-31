const W=1080,H=1920,TAU=Math.PI*2,cv=document.getElementById('c');let g=cv.getContext('2d');
const DUR=114.6,END=109.75;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pr=(t,a,d)=>cl((t-a)/d),out=x=>1-Math.pow(1-x,3),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2),mix=(a,b,k)=>a+(b-a)*k;
const rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const F=(w,s)=>`${w} ${s}px M`;
/* ---------- белгішелер ---------- */
const IC={};
async function init(){
 for(const w of [500,700,800,900]) await document.fonts.load(F(w,40),'Aaәғқңөұүһі№');
 await Promise.all(Object.entries(ICONS).map(([k,b])=>new Promise((ok,no)=>{const im=new Image();im.onerror=no;im.onload=()=>{const c=document.createElement('canvas');c.width=c.height=640;c.getContext('2d').drawImage(im,0,0,640,640);
   const s=document.createElement('canvas');s.width=s.height=160;s.getContext('2d').imageSmoothingQuality='high';s.getContext('2d').drawImage(c,0,0,160,160);IC[k]=[c,s];ok()};
   im.src='data:image/svg+xml;utf8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="0 0 32 32">${b}</svg>`)})));
}
function ic(k,x,y,s,r=0,a=1,sx=1){if(a<=0||s<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.rotate(r);g.scale(sx,1);g.drawImage(IC[k][s>170?0:1],-s/2,-s/2,s,s);g.restore()}
/* ---------- кэш спрайттар ---------- */
const C={};
function spr(key,w,h,fn){if(!C[key]){const c=document.createElement('canvas');c.width=w;c.height=h;const o=g;g=c.getContext('2d');fn(w,h);g=o;C[key]=c}return C[key]}
function glow(x,y,r,col,a=1){const s=spr('gl'+col,256,256,()=>{const q=g.createRadialGradient(128,128,0,128,128,128);q.addColorStop(0,col);q.addColorStop(.35,col+'77');q.addColorStop(1,col+'00');g.fillStyle=q;g.fillRect(0,0,256,256)});g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.drawImage(s,x-r,y-r,r*2,r*2);g.restore()}
function meas(t,f){g.font=f;return g.measureText(t).width}
function gold(t,size){const f=F(900,size),w=Math.ceil(meas(t,f))+120,h=Math.ceil(size*1.6);return spr('go'+t+size,w,h,()=>{g.font=f;g.textAlign='center';g.textBaseline='alphabetic';const y=h*.68;g.lineJoin='round';
 g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=26;g.shadowOffsetY=12;g.strokeStyle='#5a2a06';g.lineWidth=size*.13;g.strokeText(t,w/2,y+size*.045);g.shadowColor='transparent';
 const q=g.createLinearGradient(0,y-size*.75,0,y+size*.05);q.addColorStop(0,'#fffbe0');q.addColorStop(.38,'#ffd95a');q.addColorStop(.52,'#f0a21c');q.addColorStop(.58,'#ffe38a');q.addColorStop(1,'#ffc22e');g.fillStyle=q;g.fillText(t,w/2,y)})}
function white(t,size,col='#fff',w8=800){const f=F(w8,size),w=Math.ceil(meas(t,f))+60,h=Math.ceil(size*1.6);return spr('wh'+t+size+col+w8,w,h,()=>{g.font=f;g.textAlign='center';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.shadowOffsetY=5;g.fillStyle=col;g.fillText(t,w/2,h*.68)})}
function put(s,x,y,k=1,r=0,a=1){if(a<=0||k<=0)return;g.save();g.globalAlpha*=cl(a);g.translate(x,y);g.rotate(r);g.scale(k,k);g.drawImage(s,-s.width/2,-s.height/2);g.restore()}
function fit(t,max,size){const w=meas(t,F(900,size));return w>max?Math.floor(size*max/w):size}
function rr(x,y,w,h,r,fill,st,lw){g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(st){g.strokeStyle=st;g.lineWidth=lw;g.stroke()}}
function at(x,y,k,r,fn,a=1){if(k<=0||a<=0)return;g.save();g.globalAlpha*=cl(a);g.translate(x,y);g.rotate(r);g.scale(k,k);fn();g.restore()}
function txt(t,x,y,size,col,w8=700,al='left'){g.font=F(w8,size);g.fillStyle=col;g.textAlign=al;g.textBaseline='alphabetic';g.fillText(t,x,y)}
/* ---------- фон ---------- */
function bg(t,c1,c2,ray,rays=1){const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(0,0,W,H);
 if(rays>0){g.save();g.translate(W/2,860);g.rotate(t*.12);g.globalAlpha=.13*rays;g.fillStyle=ray;for(let i=0;i<14;i++){const a=i/14*TAU;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*1500,Math.sin(a)*1500);g.lineTo(Math.cos(a+.22)*1500,Math.sin(a+.22)*1500);g.fill()}g.restore()}
 glow(W/2,880,900,ray,.42);
 for(let i=0;i<16;i++){const s=50+rnd(i)*110;glow(rnd(i+9)*W+Math.sin(t*.5+i)*40,(rnd(i+40)*H+t*-22*(.5+rnd(i)))%H+(((rnd(i+40)*H+t*-22*(.5+rnd(i)))%H)<0?H:0),s,i%2?'#ffd36a':ray,.16+.1*Math.sin(t*2+i))}}
function snow(t,n=70,a=.8){g.fillStyle='#fff';for(let i=0;i<n;i++){const z=.35+rnd(i+3)*.65,y=(rnd(i)*H+t*150*z)%(H+40)-20,x=rnd(i+77)*W+Math.sin(t*(.6+rnd(i))+i)*36;g.globalAlpha=a*z*.75;g.beginPath();g.arc(x,y,2.5+z*5.5,0,TAU);g.fill()}g.globalAlpha=1}
function garland(t){const cs=['#ff5a5f','#ffd34d','#4ade80','#4cc3ff','#ff8ad4'];for(let k=0;k<3;k++){const x0=k*W/3,x1=x0+W/3;g.strokeStyle='#0d3b2a';g.lineWidth=6;g.beginPath();g.moveTo(x0,18);g.quadraticCurveTo((x0+x1)/2,150,x1,18);g.stroke();
 for(let i=0;i<6;i++){const u=(i+.5)/6,x=mix(x0,x1,u),y=18+2*u*(1-u)*132+10,c=cs[(i+k*6)%5],on=.45+.55*Math.max(0,Math.sin(t*5+(i+k*6)*1.9));glow(x,y+12,62,c,on);g.globalAlpha=.55+.45*on;g.fillStyle=c;g.beginPath();g.ellipse(x,y+12,11,16,0,0,TAU);g.fill();g.globalAlpha=1}}}
/* қошқар мүйіз жолағы */
function orn(){return spr('orn',W,96,()=>{g.strokeStyle='#ffcf5c';g.lineWidth=7;g.lineCap='round';for(let i=0;i<9;i++){const x=60+i*120;for(const s of[-1,1]){g.beginPath();g.moveTo(x,88);g.bezierCurveTo(x,40,x+s*8,14,x+s*30,14);g.bezierCurveTo(x+s*54,14,x+s*54,52,x+s*32,52);g.bezierCurveTo(x+s*18,52,x+s*18,34,x+s*30,33);g.stroke()}}g.fillStyle='#ffcf5c';g.fillRect(0,86,W,5)})}
function frame(t){g.globalAlpha=.6;g.drawImage(orn(),0,H-100);g.globalAlpha=1;garland(t)}
/* ---------- конфетти, отшашу ---------- */
const CC=['#ffd34d','#ff5a5f','#4ade80','#4cc3ff','#ff8ad4','#fff'];
function conf(t,t0,x,y,n=70,seed=1,pw=1){const d=t-t0;if(d<0||d>2.6)return;for(let i=0;i<n;i++){const a=-Math.PI/2+(rnd(i+seed)-.5)*TAU*.95,v=(500+rnd(i*3+seed)*1300)*pw,k=(1-Math.exp(-2.6*d))/2.6,px=x+Math.cos(a)*v*k+Math.sin(d*5+i)*14,py=y+Math.sin(a)*v*k+330*d*d;g.save();g.globalAlpha=cl((2.6-d)/.6);g.translate(px,py);g.rotate(d*(4+rnd(i)*8)+i);g.scale(1,Math.cos(d*9+i));g.fillStyle=CC[i%6];if(i%3)g.fillRect(-10,-6,20,12);else{g.beginPath();g.arc(0,0,8,0,TAU);g.fill()}g.restore()}}
function fire(t,t0,x,y,c,s=1){const d=t-t0;if(d<-.5||d>1.7)return;if(d<0){glow(x,mix(H,y,out(1+d*2)),40,c,1);return}const k=out(cl(d/1.1));glow(x,y,420*s,c,.6*cl(1-d*2.2));for(let j=0;j<2;j++)for(let i=0;i<22;i++){const a=i/22*TAU+j*.14,r=k*(j?190:320)*s;const px=x+Math.cos(a)*r,py=y+Math.sin(a)*r+d*d*70;glow(px,py,26*s,j?'#ffe9a8':c,cl(1.6-d));g.globalAlpha=cl(1.5-d);g.strokeStyle=j?'#ffe9a8':c;g.lineWidth=4*s;g.beginPath();g.moveTo(px,py);g.lineTo(x+Math.cos(a)*r*.8,y+Math.sin(a)*r*.8+d*d*50);g.stroke();g.globalAlpha=1}}
/* ---------- субтитр ---------- */
const CAP=[];for(const l of LINES){if(l.k)continue;const ws=l.words;let cur=[];const len=a=>a.map(x=>x.w).join(' ').length;ws.forEach((w,i)=>{cur.push(w);const rest=len(ws.slice(i+1));const L=len(cur);const p=/[,.!?]"?$/.test(w.w);
  if(i==ws.length-1||(p&&L>=16&&rest>=9)||(L>=30&&rest>=10)){CAP.push({ws:cur,s:cur[0].s});cur=[]}})}
CAP.forEach((c,i)=>{const nx=CAP[i+1];c.e=Math.min(c.ws.at(-1).e+.45,nx?nx.s-.04:1e9)});
function caption(t,y,acc){const c=CAP.find(c=>t>=c.s-.06&&t<c.e);if(!c)return;const sz=62,f=F(800,sz);g.font=f;const sp=g.measureText(' ').width;
 const wid=c.ws.map(w=>g.measureText(w.w).width);const tot=wid.reduce((a,b)=>a+b+sp,-sp);let lines=[];
 if(tot<=840)lines=[[0,c.ws.length]];else{let best=1e9,bi=1,a=0;for(let i=1;i<c.ws.length;i++){a+=wid[i-1]+(i>1?sp:0);const m=Math.max(a,tot-a-sp);if(m<best){best=m;bi=i}}lines=[[0,bi],[bi,c.ws.length]]}
 const lw=lines.map(([a,b])=>wid.slice(a,b).reduce((q,x)=>q+x+sp,-sp)),mw=Math.max(...lw),k=back(pr(t,c.s-.06,.26)),sc=Math.min(1,880/mw);
 at(W/2,y,(.8+.2*k)*sc,0,()=>{const bw=mw+96,bh=lines.length*82+58;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=30;g.shadowOffsetY=12;rr(-bw/2,-bh/2,bw,bh,44,'#fffaf0');g.shadowColor='transparent';g.fillStyle='#fffaf0';g.beginPath();g.moveTo(-bw/2+34,bh/2-26);g.lineTo(-bw/2-12,bh/2+22);g.lineTo(-bw/2+84,bh/2-4);g.fill();
  g.textBaseline='alphabetic';g.textAlign='left';lines.forEach(([a,b],li)=>{let x=-lw[li]/2;const by=-bh/2+29+li*82+63;for(let i=a;i<b;i++){const w=c.ws[i],nx=c.ws[i+1],on=t>=w.s-.03&&t<(nx?nx.s-.03:w.e+.15),said=t>=w.s-.03;if(on)rr(x-13,by-57,wid[i]+26,78,20,acc);g.font=f;g.fillStyle=on?'#1b1033':said?'#1b1033':'#b9ae9f';g.fillText(w.w,x,by);x+=wid[i]+sp}})},pr(t,c.s-.06,.1))}
/* ---------- чат бөлшектері ---------- */
function bub(x,y,w,h,me,k,fn,r=0){at(x,y,k,r,()=>{g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=22;g.shadowOffsetY=8;rr(-w/2,-h/2,w,h,36,me?'#d5f8c4':'#ffffff');g.shadowColor='transparent';g.fillStyle=me?'#d5f8c4':'#fff';g.beginPath();const s=me?1:-1;g.moveTo(s*(w/2-30),h/2-24);g.lineTo(s*(w/2+16),h/2+14);g.lineTo(s*(w/2-74),h/2-3);g.fill();fn(w,h)})}
function ring(t,x,y,r,c){glow(x,y,r*1.7,c,.55);g.save();g.translate(x,y);g.lineWidth=12;const q=g.createLinearGradient(-r,-r,r,r);q.addColorStop(0,'#fff3b8');q.addColorStop(.5,'#e59a1a');q.addColorStop(1,'#ffe07a');g.fillStyle='rgba(12,8,36,.5)';g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.strokeStyle=q;g.stroke();g.rotate(t*.5);for(let i=0;i<24;i++){const a=i/24*TAU,on=.4+.6*Math.max(0,Math.sin(t*7+i*1.05));g.globalAlpha=on;g.fillStyle='#fff2b0';g.beginPath();g.arc(Math.cos(a)*(r+30),Math.sin(a)*(r+30),8,0,TAU);g.fill()}g.restore()}
function steam(t,x,y,a=1,n=3,s=1){g.save();g.strokeStyle='#fff';g.lineWidth=11*s;g.lineCap='round';for(let i=0;i<n;i++){const X=x+(i-(n-1)/2)*70*s;g.globalAlpha=a*(.35+.25*Math.sin(t*2+i));g.beginPath();for(let k=0;k<=10;k++){const yy=y-k*15*s;const xx=X+Math.sin(k*.6-t*4+i)*13*s;k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke()}g.restore()}
/* ---------- номинациялар: L — сахнаның ішкі уақыты, w(i) — сөйлем басталуы ---------- */
const PY=890,cx=W/2;
const P=[
 (t,T,b)=>{ // Қайырлы таң
  ring(t,cx,PY,270,'#ff9a3c');ic('sun',cx,PY-20+260*(1-out(pr(t,T,1.1))),430,t*.35,.95);g.save();for(let i=0;i<12;i++){const d=(t-T-.2-i*.12)%3;if(d>0)ic(['rose','tulip','sunflower'][i%3],90+i*82+Math.sin(d*3+i)*30,PY-420+d*330,100,d*2+i,cl((2.6-d)*2))}g.restore();
  ic('bouquet',cx,PY+60,470*back(pr(t,b[0]+.75,.5)),Math.sin(t*4)*.08);ic('alarm-clock',cx-315,PY-200,210*back(pr(t,b[0]-.1,.35)),Math.sin(t*45)*.13*(t<b[0]+1?1:0));
  if(t>b[1])bub(cx+190,PY-225,400,120,0,back(pr(t,b[1]+1,.35)),()=>txt('Не боп қалды?',0,17,46,'#222',800,'center'),.04)},
 (t,T,b)=>{ // Жұма мүбәрак
  ring(t,cx,PY,270,'#37d39a');for(let i=0;i<3;i++){const k=back(pr(t,T+.25+i*.16,.4));ic('flatbread',cx+(i-1)*20,PY+130-i*88+Math.sin(t*3+i)*5-(1-k)*300,400*k,(i-1)*.05)}steam(t,cx,PY-150,pr(t,T+1,.4),4,1.2);
  ic('palms-up-together',cx+275,PY+185,250*back(pr(t,b[0]+.8,.4)),-.1);ic('sparkling-heart',cx-290,PY-170+Math.sin(t*4)*14,170*back(pr(t,b[0]+2.6,.4)),-.15)},
 (t,T,b)=>{ // Абай болыңдар
  ring(t,cx,PY,270,'#4cc3ff');ic('sun-behind-rain-cloud',cx,PY-30+Math.sin(t*2.5)*14,430*back(pr(t,T+.25,.45)));g.strokeStyle='#9adcff';g.lineWidth=6;g.lineCap='round';for(let i=0;i<16;i++){const y=((rnd(i)*240+t*560)%240);g.globalAlpha=.75*pr(t,T+.6,.3);g.beginPath();g.moveTo(cx-150+rnd(i+5)*300-y*.12,PY+100+y*.6);g.lineTo(cx-156+rnd(i+5)*300-y*.12,PY+128+y*.6);g.stroke()}g.globalAlpha=1;
  const m=b[0]+.75;['potato','carrot','tomato','meat-on-bone'].forEach((n,i)=>{const k=back(pr(t,m+i*.13,.35));ic(n,155+i*257,PY+305-Math.abs(Math.sin(t*5+i))*18,190*k,Math.sin(t*3+i)*.1)});ic('chart-increasing',cx+320,PY-215,210*back(pr(t,m+.5,.35)),.06);ic('newspaper',mix(-200,cx-320,out(pr(t,b[1],.45))),PY-200,230,-.12+Math.sin(t*20)*.03)},
 (t,T,b)=>{ // Екі-ақ ауыз
  ic('studio-microphone',cx-270,PY-150,300*back(pr(t,T+.2,.4)),-.2+Math.sin(t*8)*.05);
  bub(cx,PY+90,820,190,1,back(pr(t,T+.45,.4)),()=>{g.fillStyle='#25a56a';g.beginPath();g.arc(-325,0,52,0,TAU);g.fill();g.fillStyle='#fff';g.fillRect(-343,-24,13,48);g.fillRect(-320,-24,13,48);const u=pr(t,b[0]-.1,4.8);for(let i=0;i<34;i++){const h=18+Math.abs(Math.sin(i*1.7)*Math.cos(i*.6))*78*(.75+.25*Math.sin(t*14+i));rr(-245+i*16,-h/2-8,9,h,4,i/34<u?'#25a56a':'#9ab89a')}const s=Math.round(io(pr(t,b[0]+.7,2))*298+2);txt(`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`,390,72,38,'#456',800,'right')});
  const k=back(pr(t,b[0]+.3,.4));if(k)at(cx+230,PY-150,k,.05,()=>{const s=Math.round(io(pr(t,b[0]+.7,2))*298+2);put(gold(`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`,170),0,0)});
  const q=back(pr(t,b[1]-.1,.4));ic('teacup-without-handle',cx,PY+275,300*q);steam(t,cx,PY+190,q*(1-pr(t,b[1]+.7,.9)),3,.9)},
 (t,T,b)=>{ // Жиналып алайық
  ring(t,cx,PY,270,'#ffcf3c');ic('wrapped-gift',cx,PY+30,390*back(pr(t,T+.2,.45))*(1+.04*Math.sin(t*9)));for(let i=0;i<16;i++){const s=T+.5+i*.2,d=pr(t,s,.8);if(d>0&&d<1){const a=rnd(i)*TAU;ic(i%3?'coin':'dollar-banknote',mix(cx+Math.cos(a)*760,cx,io(d)),mix(PY+Math.sin(a)*620,PY-20,io(d))-Math.sin(d*Math.PI)*120,130,d*8)}}
  ic('money-bag',cx-315,PY+190,230*back(pr(t,b[0]+.3,.4)),-.1);
  const k=back(pr(t,b[1]-.05,.35));bub(cx-200,PY-235,480,120,0,k,()=>{txt('✓✓',-205,17,44,'#2aa7ee',900);txt('Оқыды: бәрі',-95,16,42,'#222',800)},-.04);bub(cx+215,PY+255,370,120,1,back(pr(t,b[1]+.85,.35)),()=>txt('Жазды: 3',0,17,48,'#222',900,'center'),.05)},
 (t,T,b)=>{ // Қате кетті
  const sh=t>T+.35&&t<T+.95?Math.sin(t*75)*20:0;bub(cx+sh,PY-215,760,150,1,back(pr(t,T+.2,.35)),()=>{txt('Жаным, шықтың ба?',-335,18,54,'#222',800);txt('✓✓',285,48,36,'#2aa7ee',900)});
  const s=back(pr(t,T+.6,.3));at(cx+345,PY-285,s,.12,()=>{g.fillStyle='#ff3b4a';g.beginPath();g.arc(0,0,66,0,TAU);g.fill();g.strokeStyle='#fff';g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(-24,-24);g.lineTo(24,24);g.moveTo(24,-24);g.lineTo(-24,24);g.stroke()});
  const h=b[0]+1.95;ic('flushed-face',cx,PY+80+Math.sin(t*3)*8,370*back(pr(t,b[0]-.1,.4))*(1-pr(t,h-.15,.15)));ic('see-no-evil-monkey',cx,PY+80,390*back(pr(t,h,.35)),Math.sin(t*7)*.07);
  for(let i=0;i<5;i++)ic('face-with-tears-of-joy',[130,950,190,900,540][i],PY+[60,40,290,300,335][i]-Math.abs(Math.sin(t*7+i))*40,170*back(pr(t,h+.75+i*.1,.35)),Math.sin(t*6+i)*.2)},
 (t,T,b)=>{ // Жойылды
  const del=T+.75,s=1-pr(t,del-.1,.12);if(s>0)bub(cx,PY-150,720,150,0,back(pr(t,T+.1,.3))*(.4+.6*s),()=>{for(let i=0;i<3;i++)rr(-230+i*160,-14,130,28,14,'#c9ced6')});
  for(let i=0;i<34;i++){const d=t-del;if(d>0&&d<1.1){g.globalAlpha=1-d/1.1;g.fillStyle='#fff';const a=rnd(i)*TAU,r=out(d/1.1)*(150+rnd(i+2)*330);g.fillRect(cx+Math.cos(a)*r*1.3-9,PY-150+Math.sin(a)*r*.7-9,18,18);g.globalAlpha=1}}
  bub(cx,PY-150,860,150,0,back(pr(t,del,.35)),()=>{g.strokeStyle='#8a929c';g.lineWidth=7;g.beginPath();g.arc(-365,0,28,0,TAU);g.moveTo(-385,20);g.lineTo(-345,-20);g.stroke();g.save();g.transform(1,0,-.18,1,0,0);txt('Бұл хабарлама жойылды',-312,17,51,'#8a929c',700);g.restore()});
  ic('wastebasket',cx-250,PY+165,280*back(pr(t,b[0]+.3,.4)),Math.sin(t*16)*.05*(t<b[0]+1.4?1:0));ic('thinking-face',cx+30,PY+160,300*back(pr(t,b[1]-.1,.4)),Math.sin(t*3)*.1);bub(cx+300,PY+70,310,120,1,back(pr(t,b[1]+.95,.35)),()=>txt('ештеңе',0,16,54,'#222',900,'center'),.05)},
 (t,T,b)=>{ // Сурет қайда
  ring(t,cx,PY-20,270,'#b98cff');const sn=[T+.5,b[0]+.9,b[1]+.3];const pu=sn.reduce((a,s)=>a+(t>s?Math.exp(-(t-s)*9):0),0);ic(pu>.3?'camera-with-flash':'camera',cx,PY-40,410*back(pr(t,T+.1,.35))*(1+.12*pu));
  ['pot-of-food','grapes','smiling-face-with-smiling-eyes'].forEach((n,i)=>{const k=back(pr(t,sn[i]+.12,.45));at(mix(cx,[215,540,865][i],k),mix(PY,PY+[205,215,205][i],k),k,[-.14,.03,.13][i]+Math.sin(t*2+i)*.02,()=>{g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=20;rr(-135,-150,270,310,10,'#fff');g.shadowColor='transparent';rr(-115,-130,230,215,4,['#ffb45c','#6bd6a5','#7cb8ff'][i]);ic(n,0,-22,190)})})},
 (t,T,b)=>{ // Ұмытпайтын жан
  ring(t,cx,PY,270,'#ff6fa8');for(let i=0;i<9;i++){const d=(t-T-.1-i*.25);if(d>0)ic('balloon',90+((i*397)%900)+Math.sin(d*2+i)*25,PY+720-d*330,190,Math.sin(d*2+i)*.1,cl((3.9-d)))}
  ic('birthday-cake',cx,PY+20,450*back(pr(t,T+.2,.45)),Math.sin(t*3)*.03);glow(cx,PY-160,170,'#ffd34d',.5+.2*Math.sin(t*18));
  at(cx+300,PY-215,back(pr(t,b[0]+.8,.4)),.12,()=>ic('1st-place-medal',0,0,250));ic('grinning-face-with-sweat',cx-300,PY+215,240*back(pr(t,b[0]+2,.4)),Math.sin(t*10)*.08)},
 (t,T,b)=>{ // Әумин
  glow(cx,PY-60,480,'#ffe7a0',.6);ic('palms-up-together',cx,PY+40+Math.sin(t*3)*12,480*back(pr(t,T+.15,.45)));const k=pr(t,b[1],1);for(let i=0;i<8;i++){const a=i/8*TAU+t;ic('glowing-star',cx+Math.cos(a)*255*out(k),PY+20+Math.sin(a)*250*out(k),100*k,t*2)}const st=[T+.15,T+.7,b[0]+.2,b[0]+.6,b[0]+1.6,b[0]+1.75,b[0]+1.9],ps=[[215,-250],[850,-215],[190,30],[895,60],[230,255],[840,270],[540,-300]];ps.forEach((p,i)=>bub(p[0],PY+p[1]+Math.sin(t*2+i)*8,280,108,i%2,back(pr(t,st[i],.35)),()=>txt('Әумин',0,17,52,'#222',900,'center'),(i%2?1:-1)*.05));},
 (t,T,b)=>{ // Үнсіз лайк
  const bt=1+.13*Math.pow(Math.max(0,Math.sin((t-T)*7)),4);for(let i=0;i<26;i++){const s=b[0]+.6+i*.11,d=t-s;if(d>0&&d<2.4)ic('red-heart',cx+(rnd(i)-.5)*940+Math.sin(d*3+i)*40,PY+330-d*430,70+rnd(i+4)*100,Math.sin(d*3+i)*.3,cl((2.4-d)*1.6))}
  glow(cx,PY,560,'#ff3b5c',.6);for(let i=0;i<3;i++){const d=((t-T)*.9+i/3)%1;g.globalAlpha=(1-d)*.6;g.strokeStyle='#ff9ab0';g.lineWidth=9;g.beginPath();g.arc(cx,PY,170+d*330,0,TAU);g.stroke();g.globalAlpha=1}ic('red-heart',cx,PY,470*back(pr(t,T+.15,.45))*bt);
  bub(cx+20,PY+290,560,120,1,back(pr(t,b[1]-.05,.35)),()=>txt('Көрдім, біргемін',0,17,52,'#222',900,'center'))},
 (t,T,b)=>{ // Көрінбейтін оқырман
  g.fillStyle='rgba(4,3,18,.45)';g.fillRect(0,0,W,H);const m=b[1]+1.55,k=pr(t,m,.3),bl=Math.sin(t*2.3)>.97?.1:1;glow(cx,PY-30,460,'#8f7bff',.6);
  g.save();g.translate(cx+Math.sin(t*2)*60*(1-k),PY-40);g.scale(1,bl);ic('eyes',0,0,430*back(pr(t,T+.15,.45))*(1-k));g.restore();ic('smirking-face',cx,PY-30,440*back(pr(t,m+.1,.45)),Math.sin(t*3)*.09);
  bub(cx-280,PY-265,330,115,0,back(pr(t,b[0],.35)),()=>txt('Үн жоқ',0,17,50,'#8a929c',900,'center'),-.05);bub(cx+280,PY-265,330,115,0,back(pr(t,b[0]+1,.35)),()=>txt('Лайк жоқ',0,17,50,'#8a929c',900,'center'),.05);bub(cx,PY+275,610,120,1,back(pr(t,b[1],.35)),()=>{txt('✓✓',-265,18,50,'#2aa7ee',900);txt('Бәрін оқыды',-140,17,52,'#222',900)})}
];
const TT=[["ҚАЙЫРЛЫ","ТАҢ"],["ЖҰМА","МҮБӘРАК"],["АБАЙ","БОЛЫҢДАР"],["ЕКІ-АҚ АУЫЗ","АЙТАЙЫН"],["ЖИНАЛЫП","АЛАЙЫҚ"],["ҚАТЕ","КЕТТІ"],["БҰЛ ХАБАРЛАМА","ЖОЙЫЛДЫ"],["СУРЕТ","ҚАЙДА?"],["ҰМЫТПАЙТЫН","ЖАН"],["ӘУМИН,","БІРГЕ БОЛСЫН"],["ҮНСІЗ","ЛАЙК"],["КӨРІНБЕЙТІН","ОҚЫРМАН"]];
const COL=[['#3a1050','#b8431f','#ff9a3c'],['#053a35','#0b6b4a','#37d39a'],['#0a1f56','#1560a0','#4cc3ff'],['#0b3a3a','#14614f','#5ee6b0'],['#4a1a08','#a8620c','#ffcf3c'],['#4a0a28','#a81c3c','#ff6a7a'],['#1c2340','#434f7a','#a9b8ff'],['#2a0f5c','#6a2ea8','#b98cff'],['#5a0f48','#b8306f','#ff8fc0'],['#2c1c08','#8a5a14','#ffe07a'],['#4a0820','#b01838','#ff6b85'],['#0a0824','#2b2168','#a08fff']];
const NOM=[];LINES.forEach((l,i)=>{if(l.k){const b=[];for(let j=i+1;j<LINES.length&&!LINES[j].k&&b.length<2;j++)b.push(LINES[j].words[0].s);NOM.push({T:l.words[0].s-.16,te:l.words.at(-1).e,ws:l.words,b})}});
const FIN=LINES.findIndex(l=>l.words[0].w=='Бұрын');const FT=LINES[FIN].words[0].s-.25;NOM.forEach((n,i)=>n.E=i<11?NOM[i+1].T:FT);
for(const c of CAP)for(const x of[7.95,...NOM.map(n=>n.T),FT,END,...[1,2,3,4,5,6].map(k=>LINES[FIN+k].words[0].s-.2)])if(c.s<x-.3&&c.e>x)c.e=x;
function shake(t,t0,a){const d=t-t0;return d<0||d>.5?[0,0]:[Math.sin(d*90)*a*Math.exp(-d*9),Math.cos(d*73)*a*Math.exp(-d*9)]}
function nomScene(t,i){const n=NOM[i],[c1,c2,ac]=COL[i],T=n.T;const hold=Math.max(n.te+.05,T+.95),m=io(pr(t,hold-.1,.38));const [sx,sy]=shake(t,n.ws.at(-1).s,26);
 g.save();const z=1.056+.03*pr(t,T,n.E-T)+.06*Math.exp(-(t-T)*7);g.translate(cx+sx,PY+sy);g.scale(z,z);g.translate(-cx,-PY);bg(t,c1,c2,ac,1);
 snow(t,46,.6);
 if(m>0)at(cx,PY,.72+.28*m,0,()=>{g.translate(-cx,-PY);P[i](t,hold-.3,n.b)},m);g.restore();
 frame(t);
 // атауы: алдымен үлкен, сосын жоғары көтеріледі
 const L=TT[i],sz=L.map(x=>fit(x,900,190)),hh=sz.map(s=>s*1.02),S=hh[0]+hh[1];const y0=PY+60,k=mix(1,.56,m),yc=mix(y0,432,m);const all=n.ws.map(w=>w.s),t2=n.ws.at(-1).s;
 const s1=i==9?n.ws[1].s:i==3||i==6?t2:t2;[T+.1,s1-.04].forEach((s,j)=>{const p=pr(t,s,.24);if(p<=0)return;const e=out(p),yy=yc+(j?S/2-hh[1]/2:-S/2+hh[0]/2)*k;put(gold(L[j],sz[j]),cx+sx,yy+sy,k*mix(2.3,1,e),(j?-.05:.05)*(1-e),p*2)});
 // белгі
 const bk=back(pr(t,T+.02,.32)),by=mix(PY-255,262,m),bs=mix(1.15,.82,m);at(cx,by,bk*bs,0,()=>{g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=20;rr(-268,-46,536,92,46,'#c8102e','#ffd76a',6);g.shadowColor='transparent';txt(`НОМИНАЦИЯ №${i+1}`,0,17,46,'#fff',900,'center')});
 if(m<1)for(const s of[-1,1])ic('trophy',cx+s*mix(400,620,m),PY-255,150*bk,s*.15,1-m);
 // санағыш
 for(let j=0;j<12;j++){const x=cx+(j-5.5)*62;g.fillStyle=j<=i?'#ffd34d':'rgba(255,255,255,.28)';if(j==i)glow(x,196,46,'#ffd34d',.9);g.beginPath();g.arc(x,196,j==i?13+3*Math.sin(t*6):9,0,TAU);g.fill()}
 conf(t,t2+.05,cx,PY,80,i*13+1);caption(t,1408,ac)}
/* алтын жолақпен ауысу */
function wipe(t,t0){const d=(t-t0)/.44+.5;if(d<=0||d>=1)return;const x=mix(-1500,2600,io(d));g.save();g.transform(1,0,-.35,1,330,0);const q=g.createLinearGradient(x-620,0,x+620,0);[['#ffd34d00',0],['#e08a12',.04],['#ffe58c',.25],['#c8102e',.27],['#8f0a20',.73],['#ffe58c',.75],['#e08a12',.96],['#ffd34d00',1]].forEach(([c,p])=>q.addColorStop(p,c));g.fillStyle=q;g.fillRect(x-620,0,1240,H);g.restore()}
/* ---------- кіріспе ---------- */
function intro(t){bg(t,'#150a3d','#3a1260','#a06bff',.8);snow(t);frame(t);const s=Math.exp(-t*6)*.12;
 put(gold('ТУЫСТАР',178),cx,330,1+s*.4);put(gold('ЧАТЫ',178),cx,500,1+s*.4);
 const M=[[.0,320,0,'Қайырлы таң!','bouquet'],[.9,745,1,'Жұма мүбәрак','flatbread'],[1.9,330,0,'Әумин!','palms-up-together'],[2.7,745,1,'Сурет қайда?','camera'],[3.8,320,0,'Сәлем!','waving-hand'],[4.9,745,1,'Ха-ха-ха!','face-with-tears-of-joy']];
 M.forEach(([a,x,me,tx,i],j)=>{const vis=j<4?1-pr(t,3.7+j*.05,.2):1-pr(t,6.55,.15);const y=j<4?700+j*165:760+(j-4)*200;const k=(j==0?1:back(pr(t,a,.35)))*vis;const w=meas(tx,F(800,50))+190;bub(x+Math.sin(t*2+j)*5,y,w,124,me,k,()=>{ic(i,-w/2+80,0,96,Math.sin(t*6+j)*.12);txt(tx,-w/2+142,17,50,'#222',800)},(me?1:-1)*.02)});
 if(t>4.6)ic('red-heart',cx+390,1160-(t-4.6)*50,120,Math.sin(t*4)*.2,cl(6.6-t));
 const k=back(pr(t,6.7,.35));put(gold('КЕТТІК!',210),cx,900,k*(1+.05*Math.sin(t*20)),-.06);if(k>0){/*жабу*/}caption(t,1408,'#ffd34d')}
function award(t){const T=7.95;bg(t,'#3a0614','#7a0d22','#ffb43c',1.5);snow(t,40,.6);for(const s of[-1,1]){g.save();g.translate(cx+s*520,120);g.rotate(s*(.45+Math.sin(t*1.6)*.12));const q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,'#fff2b066');q.addColorStop(1,'#fff2b000');g.fillStyle=q;g.beginPath();g.moveTo(-20,0);g.lineTo(-190,1300);g.lineTo(190,1300);g.lineTo(20,0);g.fill();g.restore()}frame(t);
 const m=io(pr(t,9.3,.35));ring(t,cx,900,300*back(pr(t,T+.1,.4)),'#ffb43c');ic('trophy',cx,900,480*back(pr(t,T+.15,.45)),Math.sin(t*2.5)*.05);
 const a=out(pr(t,T+.2,.28)),b=out(pr(t,8.55,.28));if(a>0)put(gold('БИЫЛҒЫ',170),cx,330,mix(2.2,1,a),0,a);if(b>0)put(gold('НОМИНАЦИЯЛАР',fit('НОМИНАЦИЯЛАР',930,190)),cx,490,mix(2.2,1,b),0,b);
 if(t>9.4){for(let i=0;i<6;i++)ic(['old-woman','old-man','boy','girl','child','baby'][i],120+i*168,1185-Math.abs(Math.sin(t*5+i*.8))*26,150*back(pr(t,9.45+i*.09,.35)))}
 conf(t,8.65,cx,760,110,5,1.2);caption(t,1408,'#ffd34d')}
/* ---------- қорытынды ---------- */
function yurt(x,y,s,lit=1){g.save();g.translate(x,y);g.scale(s,s);glow(0,-40,230,'#ffb43c',.5*lit);g.fillStyle='#f3e9d8';g.beginPath();g.moveTo(-150,0);g.lineTo(-150,-95);g.quadraticCurveTo(-110,-190,-28,-215);g.lineTo(28,-215);g.quadraticCurveTo(110,-190,150,-95);g.lineTo(150,0);g.fill();g.fillStyle='#d9c7a8';g.fillRect(-32,-226,64,16);g.fillStyle='#c8102e';g.fillRect(-150,-104,300,24);g.strokeStyle='#ffd76a';g.lineWidth=4;g.beginPath();for(let i=0;i<=20;i++){const xx=-150+i*15;i?g.lineTo(xx,i%2?-98:-86):g.moveTo(xx,-86)}g.stroke();g.strokeStyle='#c8102e55';g.lineWidth=5;for(const q of[-1,1]){g.beginPath();g.moveTo(q*28,-212);g.quadraticCurveTo(q*70,-150,q*95,-104);g.stroke()}rr(-36,-80,72,80,6,'#7a2d0c','#ffd76a',5);g.fillStyle='#ffd98a';g.fillRect(-20,-66,40,30);g.restore()}
function smoke(t,x,y,h,k=1,s=1){for(let i=0;i<44;i++){const u=((i/44+t*.16)%1);const r=(12+u*34)*s;g.globalAlpha=.2*(1-u)*k;g.fillStyle='#e9ecff';g.beginPath();g.arc(x+Math.sin(u*7+t)*5*u*s,y-u*h*k,r,0,TAU);g.fill()}g.globalAlpha=1}
function night(t){const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#070b2e');q.addColorStop(.55,'#23307a');q.addColorStop(1,'#5b4a94');g.fillStyle=q;g.fillRect(0,0,W,H);g.fillStyle='#fff';for(let i=0;i<70;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t*1.3+i));g.beginPath();g.arc(rnd(i)*W,rnd(i+50)*900,1.5+rnd(i+9)*3,0,TAU);g.fill()}g.globalAlpha=1;glow(850,360,260,'#fff3c4',.6);g.fillStyle='#fff6d8';g.beginPath();g.arc(850,360,66,0,TAU);g.fill()}
function hills(){g.fillStyle='#8fa0dc';g.beginPath();g.moveTo(0,1060);g.lineTo(190,860);g.lineTo(330,990);g.lineTo(560,790);g.lineTo(790,1000);g.lineTo(930,880);g.lineTo(W,1010);g.lineTo(W,H);g.lineTo(0,H);g.fill();g.fillStyle='#dfe6ff';g.beginPath();g.moveTo(0,1130);g.quadraticCurveTo(300,1050,560,1130);g.quadraticCurveTo(840,1200,W,1090);g.lineTo(W,H);g.lineTo(0,H);g.fill()}
const FW=k=>LINES[FIN+k].words[0].s;
function fin(t){const a=FW(1)-.2,b=FW(2)-.1,c=FW(3)-.2,d=FW(4)-.05,e=FW(5)-.2,f=FW(6)-.15;
 if(t<a||(t>=c&&t<d)){const ny=t>=c,z=1+.05*pr(t,ny?c:FT,4);g.save();g.translate(cx,1000);g.scale(z,z);g.translate(-cx,-1000);night(t);hills();const Y=[[210,1200,.95],[850,1190,.95],[530,1270,1.25]];Y.forEach(([x,y,s],i)=>{const k=ny?1:back(pr(t,FT+.15+i*.2,.45));if(k){smoke(t+i,x,y-225*s,ny?620:380,ny?out(pr(t,c,1.6)):pr(t,FT+.9,1),s);yurt(x,y,s*k)}});if(ny){ic('christmas-tree',330,1290,170);ic('christmas-tree',745,1290,170);[0,1,2].forEach(i=>fire(t,c+.6+i*.75,[230,820,520][i],[430,520,360][i],['#ffd34d','#ff6b85','#5ee6b0'][i],.8))}g.restore();snow(t,60,.7);garland(t);
  if(ny){const k=back(pr(t,c+.1,.35));put(gold('ЖАҢА ЖЫЛДА',108),cx,265,k)}caption(t,1450,'#ffd34d');return}
 if(t<c){bg(t,'#2a0d3f','#7a2452','#ff9ab0',.6);snow(t,50,.6);frame(t);const m=pr(t,b,.4);
  const L=[190,830],n=6;g.strokeStyle='#ffd34d';g.lineWidth=7;const pt=[[540,520],[850,690],[850,1010],[540,1180],[230,1010],[230,690]];const kk=pr(t,a+.4,2);
  pt.forEach((p,i)=>{const q=pt[(i+1)%6],u=cl(kk*6-i);if(u>0){glow(mix(p[0],q[0],u),mix(p[1],q[1],u),50,'#ffd34d',1-m*.5);g.lineWidth=7+m*7;g.beginPath();g.moveTo(...p);g.lineTo(mix(p[0],q[0],u),mix(p[1],q[1],u));g.stroke()}});
  pt.forEach((p,i)=>{const k=back(pr(t,a+.1+i*.12,.4));at(p[0],p[1]+Math.sin(t*2+i)*7,k,0,()=>{g.fillStyle='#fffaf0';g.beginPath();g.arc(0,0,98,0,TAU);g.fill();g.strokeStyle='#ffcf5c';g.lineWidth=9;g.stroke();ic(['old-man','old-woman','girl','boy','baby','child'][i],0,0,158)})});
  const h=1+.12*Math.pow(Math.max(0,Math.sin(t*6)),3);glow(cx,850,300,'#ff3b5c',.6);ic('red-heart',cx,850,300*back(pr(t,a+.9,.45))*h);put(gold('ҮЗІЛМЕСІН!',fit('ҮЗІЛМЕСІН!',880,140)),cx,310,back(pr(t,b+.75,.3)));caption(t,1408,'#ff9ab0');return}
 if(t<e){bg(t,'#3a1606','#a04a10','#ffc45c',1);snow(t,40,.5);frame(t);const z=FIN+4,mid=LINES[z].words.find(w=>w.w.startsWith('балалар')).s;const m=io(pr(t,mid-.2,.35));
  at(cx-m*1100,0,1,0,()=>{put(gold('БАТА БЕРСІН',fit('БАТА БЕРСІН',900,140)),0,400,back(pr(t,d+1,.35)));ring(t,0,860,300,'#ffc45c');ic('old-man',-170,850+Math.sin(t*3)*8,390*back(pr(t,d+.05,.4)));ic('old-woman',170,850+Math.cos(t*3)*8,390*back(pr(t,d+.2,.4)));ic('palms-up-together',0,1120,250*back(pr(t,d+1,.4)))});
  at(cx+(1-m)*1100,0,1,0,()=>{for(let i=0;i<6;i++)ic('balloon',-450+i*180,1250-((t-mid)*260+i*150)%1100,130,0,m);put(gold('КҮЛКІ ТЫЙЫЛМАСЫН',fit('КҮЛКІ ТЫЙЫЛМАСЫН',930,140)),0,400,back(pr(t,mid+.7,.35)));['boy','girl','child','baby'].forEach((n,i)=>ic(n,[-250,250,-130,150][i],[720,740,1040,1050][i]-Math.abs(Math.sin(t*6+i))*60,320,Math.sin(t*6+i)*.1));});caption(t,1408,'#ffc45c');return}
 if(t<f){bg(t,'#073a2a','#0f7a4a','#ffd34d',1.3);snow(t,40,.5);frame(t);const N=['СҮЙІНШІ!','ТОЙ!','СҮЙІНШІ!'],I=['love-letter','party-popper','bell'];const w=LINES[FIN+5].words,st=[e+.25,w.find(q=>q.w=='той').s-.1,w.find(q=>q.w=='той').s+.5];N.forEach((n,i)=>{bub([400,680,430][i],560+i*250,640,190,i%2,back(pr(t,st[i],.35)),()=>{ic(I[i],-215,0,150,Math.sin(t*12+i)*.15);txt(n,-115,24,68,'#b0102a',900)},[-.04,.04,-.03][i])});conf(t,st[1],cx,900,100,71,1.2);caption(t,1408,'#ffd34d');return}
 // құттықтау
 night(t);hills();[[180,1230,.8],[900,1230,.8]].forEach(([x,y,s],i)=>{smoke(t+i,x,y-215*s,600,1,s);yurt(x,y,s)});ic('christmas-tree',cx,1130,430);glow(cx,960,160,'#ffd34d',.8);
 for(let i=0;i<9;i++)fire(t,f+.15+i*.33,120+((i*367)%860),330+((i*211)%430),['#ffd34d','#ff6b85','#5ee6b0','#4cc3ff','#ff8ad4'][i%5],.9);snow(t,60,.8);garland(t);
 const w=LINES[FIN+6].words;[['ЖАҢА ЖЫЛ',w[0].s,180,470],['ҚҰТТЫ БОЛСЫН,',w[2].s,140,650],['АҒАЙЫН!',w[4].s,190,820]].forEach(([s,q,z,y])=>{const p=out(pr(t,q-.06,.26));if(p>0)put(gold(s,fit(s,960,z)),cx,y,mix(2.2,1,p),0,p)});conf(t,w[4].s,cx,900,140,90,1.4)}
/* ---------- соңғы сұрақ ---------- */
const EI=['bouquet','flatbread','sun-behind-rain-cloud','studio-microphone','wrapped-gift','see-no-evil-monkey','wastebasket','camera','birthday-cake','palms-up-together','red-heart','eyes'];
function endc(t,T=END,cover=0){bg(t,'#3a0614','#8f0d2a','#ffb43c',1.3);snow(t,60,.7);frame(t);const L=['СІЗ ҚАЙ','НОМИНАЦИЯҒА','ЛАЙЫҚСЫЗ?'];L.forEach((s,i)=>{const p=cover?1:out(pr(t,T+.1+i*.16,.28));if(p>0)put(gold(s,fit(s,950,170)),cx,(cover?540:360)+i*(cover?178:165),mix(2,1,p),0,p)});
 if(cover){put(white('ТУЫСТАР ЧАТЫ',74),cx,395);}
 const y0=cover?1090:900,gx=cover?222:222,gy=cover?190:205;EI.forEach((n,i)=>{const x=cx+(i%4-1.5)*gx,y=y0+Math.floor(i/4)*gy,k=cover?1:back(pr(t,T+.5+i*.06,.35)),hot=!cover&&t>T+1.4&&Math.floor((t-T-1.4)*5)%12==(i*5)%12;at(x,y,k*(hot?1.13:1),0,()=>{if(hot)glow(0,0,170,'#ffd34d',1);rr(-88,-88,176,176,40,hot?'#ffd34d':'rgba(255,250,240,.95)','#ffcf5c',6);ic(n,0,0,128);})});
 if(!cover){const k=back(pr(t,T+1.3,.4));at(cx,1540,k*(1+.03*Math.sin(t*7)),0,()=>{rr(-430,-62,860,124,62,'#fffaf0');txt('Комментке жазыңыз!',0,20,58,'#8f0d2a',900,'center')})}}
window.draw=t=>{g.globalAlpha=1;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);if(t<7.95)intro(t);else if(t<NOM[0].T)award(t);else if(t<FT){let i=NOM.findIndex(n=>t<n.E);nomScene(t,i)}else if(t<END)fin(t);else endc(t);
 const cuts=[7.95,...NOM.map(n=>n.T),FT,END];for(const c of cuts)if(Math.abs(t-c)<.3)wipe(t,c)};
window.cover=()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;endc(3.3,0,1);conf(1.05,0,cx,900,90,7,1.5)};
window.INFO={NOM,FT,END,DUR,cues:()=>({FT,END,nom:NOM.map(n=>({T:n.T,hit:n.ws.at(-1).s,b:n.b,E:n.E})),fw:[0,1,2,3,4,5,6].map(FW)})};
window.ready=init();
