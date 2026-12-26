// Ортақ қозғалтқыш: көмекші функциялар, заттар, кейіпкерлер. Бәрі t (секунд) бойынша есептеледі.
const W=1080,H=1920,INK='#17131f',YEL='#ffd21f',RED='#e5203a';
let c;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), L=(a,b,k)=>a+(b-a)*k;
const p01=(t,a,b)=>cl((t-a)/(b-a));
const io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2, out=k=>1-Math.pow(1-k,3), inn=k=>k*k*k;
const back=k=>{const s=1.9;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
const pop=(t,a,d=.3)=>t<a?0:back(p01(t,a,a+d));
const rnd=n=>{const x=Math.sin(n*127.1+31.7)*43758.5453;return x-Math.floor(x)};
const mix=(a,b,k)=>{const f=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));const A=f(a),B=f(b);return '#'+A.map((v,i)=>Math.round(L(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
const G=(x,y,s,r,fn,sy)=>{c.save();c.translate(x,y);if(r)c.rotate(r);c.scale(s,sy??s);fn();c.restore()};
const A=(a,fn)=>{c.save();c.globalAlpha*=cl(a);fn();c.restore()};
function paint(f,s,w=8){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke()}}
function R(x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);paint(f,s,lw)}
function O(x,y,rx,ry,f,s,lw){c.beginPath();c.ellipse(x,y,Math.max(0,rx),Math.max(0,ry),0,0,7);paint(f,s,lw)}
function P(pts,f,s,lw,open){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(!open)c.closePath();paint(f,s,lw)}
function D(d,f,s,lw){const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(s){c.strokeStyle=s;c.lineWidth=lw||8;c.lineJoin='round';c.lineCap='round';c.stroke(p)}}
function T(s,x,y,z,f,o={}){c.font=`${o.i?'italic ':''}${o.w||900} ${z}px M`;c.textAlign=o.a||'center';c.textBaseline='middle';c.lineJoin='round';
 if(o.max){const m=c.measureText(s).width;if(m>o.max){z*=o.max/m;c.font=`${o.w||900} ${z}px M`}}
 if(o.s){c.strokeStyle=o.s;c.lineWidth=o.lw||z*.22;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
const lg=(x0,y0,x1,y1,...st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g};
const rg=(x,y,r0,r1,...st)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g};
const fill=f=>{c.fillStyle=f;c.fillRect(-W,-H,W*3,H*3)};
// камера: (fx,fy) нүктесі экран ортасына келеді
function cam(fx,fy,z,rot,fn,sh=0,t=0){c.save();c.translate(W/2+Math.sin(t*61)*sh,H/2+Math.cos(t*73)*sh);c.rotate((rot||0)+Math.sin(t*47)*sh*.0006);c.scale(z,z);c.translate(-fx,-fy);fn();c.restore()}
function rays(x,y,n,col,t,r=2200){c.save();c.translate(x,y);c.rotate(t);c.fillStyle=col;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,b=a+Math.PI/n;c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(a)*r,Math.sin(a)*r);c.lineTo(Math.cos(b)*r,Math.sin(b)*r);c.fill()}c.restore()}
function speed(x,y,t,col='#fff',n=46,r0=520){c.save();c.translate(x,y);c.fillStyle=col;const f=Math.floor(t*15);for(let i=0;i<n;i++){const a=(i+rnd(i+f*7))/n*6.283,r=r0+rnd(i*3+f)*330,w=.006+rnd(i+f)*.02;c.beginPath();c.moveTo(Math.cos(a)*r,Math.sin(a)*r);c.lineTo(Math.cos(a-w)*2200,Math.sin(a-w)*2200);c.lineTo(Math.cos(a+w)*2200,Math.sin(a+w)*2200);c.fill()}c.restore()}
function dots(col,a,st=26){c.save();c.globalAlpha=a;c.fillStyle=col;for(let y=0,j=0;y<H;y+=st,j++)for(let x=(j%2)*st/2;x<W;x+=st){const r=st*.34*cl((y/H-.45)*1.7);if(r>.6){c.beginPath();c.arc(x,y,r,0,7);c.fill()}}c.restore()}
function vign(a=.55){c.fillStyle=rg(W/2,H*.46,H*.28,H*.68,'rgba(0,0,0,0)',`rgba(5,3,14,${a})`);c.fillRect(0,0,W,H)}
// ---- заттар
function tape(x1,y1,x2,y2,w=64,txt='ЖЕКЕ ШЕКАРА',k=1){const dx=x2-x1,dy=y2-y1,l=Math.hypot(dx,dy)*k;if(l<2)return;G(x1,y1,1,Math.atan2(dy,dx),()=>{
 c.save();c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=12;c.shadowOffsetY=7;R(0,-w/2,l,w,3,YEL);c.restore();c.save();c.beginPath();c.rect(0,-w/2,l,w);c.clip();
 c.fillStyle=INK;for(let x=-w;x<l+w;x+=w*.42){for(const y of [-w/2,w/2-w*.14]){c.beginPath();c.moveTo(x,y+w*.14);c.lineTo(x+w*.14,y);c.lineTo(x+w*.33,y);c.lineTo(x+w*.19,y+w*.14);c.fill()}}
 c.font=`900 ${w*.46}px M`;const m=c.measureText(txt+'  •  ').width;for(let x=w*.3;x<l;x+=m)T(txt+'  •',x,2,w*.46,INK,{a:'left'});
 c.fillStyle='rgba(255,255,255,.22)';c.fillRect(0,-w*.33,l,w*.12);c.restore()})}
function note(x,y,s,r,txt,col='#ffe14a'){G(x,y,s,r,()=>{c.save();c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=16;c.shadowOffsetY=10;R(-150,-120,300,240,4,col);c.restore();P([[150,70],[150,120],[95,120]],'rgba(0,0,0,.16)');c.fillStyle='rgba(255,255,255,.45)';c.fillRect(-55,-140,110,38);
 const a=txt.split('\n');a.forEach((l,i)=>T(l,0,(i-(a.length-1)/2)*56+4,46,INK,{max:260}))})}
function phone(x,y,s,r,fn){G(x,y,s,r,()=>{c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=30;c.shadowOffsetY=18;R(-190,-380,380,760,52,'#15131c');c.restore();c.save();c.beginPath();c.roundRect(-172,-362,344,724,38);c.clip();fn();c.restore();R(-50,-346,100,24,12,'#000')})}
function roll(x,y,s,r=0){G(x,y,s,r,()=>{O(0,0,92,92,'#d8a800',INK,9);O(0,0,80,80,YEL);O(0,0,63,63,null,'#e0b200',5);O(0,0,42,42,'#c98f4d',INK,8);O(0,0,28,28,'#3a2c22')})}
function crystal(x,y,s,r=0){G(x,y,s,r,()=>{P([[-34,70],[-46,-20],[0,-92],[46,-20],[34,70]],lg(-40,-90,40,70,'#fff0ff','#e6a8f2','#9c5fd0'),INK,8);P([[0,-92],[-8,-14],[-14,70]],null,'rgba(255,255,255,.8)',5,1);P([[-46,-20],[-8,-14],[46,-20]],null,'rgba(255,255,255,.6)',5,1)})}
function barcode(x,y,s,r=0){G(x,y,s,r,()=>{R(-46,-34,92,78,8,'#ff3b50',INK,7);R(-36,-24,72,40,2,'#fff');c.fillStyle=INK;for(let i=0,q=-32;i<13;i++){const w=2+rnd(i)*4;c.fillRect(q,-21,w,34);q+=w+2.2}T('0-0-12',0,30,20,'#fff')})}
function envelope(x,y,s,r=0){G(x,y,s,r,()=>{c.save();c.shadowColor='rgba(255,0,40,.8)';c.shadowBlur=60;R(-210,-130,420,260,12,'#d3102c',INK,9);c.restore();P([[-206,-126],[0,30],[206,-126]],'#f22b45',INK,8);P([[-206,126],[-60,-14]],null,'#8d0a1d',6,1);P([[206,126],[60,-14]],null,'#8d0a1d',6,1);O(0,22,46,46,'#ffce3a',INK,7);T('!',0,24,60,INK);c.fillStyle='rgba(255,255,255,.28)';P([[-190,-118],[-90,-118],[-200,40]],'rgba(255,255,255,.18)')})}
function stamp(x,y,s,r,txt,a=1){A(a,()=>G(x,y,s,r,()=>{c.font='900 92px M';const w=c.measureText(txt).width+80;R(-w/2,-80,w,160,18,'rgba(229,32,58,.94)','#fff',12);T(txt,0,4,92,'#fff')}))}
function timer(s,t,hot){G(890,215,1+.05*Math.exp(-((t%1)*9)),0,()=>{c.save();c.shadowColor=RED;c.shadowBlur=34;R(-135,-58,270,116,24,'#1a0408',RED,7);c.restore();T(s,0,4,78,hot&&t%1<.5?'#fff':'#ff4358',{w:800})})}
// ---- кейіпкерлер
const SKIN={b:'#e2a878',d:'#f3c7a4',k:'#efbd92',z:'#edb78c'};
function hand(x,y,a,sk,o={}){G(x,y,o.hs||1,a,()=>{const g=o.glove?'#48c7ee':sk;const f=(x1,y1,x2,y2)=>{P([[x1,y1],[x2,y2]],null,INK,30,1);P([[x1,y1],[x2,y2]],null,g,18,1);if(o.nail){O(x2,y2,8,11,RED)}};
 if(o.pose==='point'){f(4,-6,62,-8);O(0,0,32,30,g,INK,7);f(-2,12,18,16)}else if(o.pose==='open'){f(8,-14,50,-32);f(14,-4,62,-6);f(12,8,54,20);f(-4,-16,10,-52);O(0,0,32,31,g,null);O(-2,2,26,26,g)}
 else if(o.pose==='zen'){f(10,-10,44,-18);f(10,4,48,6);O(0,0,30,28,g,INK,7);O(24,-22,14,14,null,INK,7)}else{O(0,0,35,33,g,INK,7);P([[12,-16],[24,-10]],null,INK,5,1);P([[14,0],[28,2]],null,INK,5,1)}})}
function arm(sx,sy,hx,hy,bend,col,sk,o={}){const l=o.len||175,d=Math.min(Math.hypot(hx-sx,hy-sy),l*2-2),a=Math.atan2(hy-sy,hx-sx),k=Math.sqrt(Math.max(0,l*l-d*d/4))*bend;hx=sx+Math.cos(a)*d;hy=sy+Math.sin(a)*d;
 const ex=(sx+hx)/2-Math.sin(a)*k,ey=(sy+hy)/2+Math.cos(a)*k;const w=o.w||66;const q=(cc,ww)=>{c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(ex+(ex-(sx+hx)/2)*.5,ey+(ey-(sy+hy)/2)*.5,hx,hy);paint(null,cc,ww)};
 const ha=o.ha??Math.atan2(hy-ey,hx-ex);q(INK,w+16);q(col,w);hand(hx+Math.cos(ha)*30,hy+Math.sin(ha)*30,ha,sk,o);G(hx,hy,1,ha,()=>R(-14,-w/2-3,26,w+6,9,mix(col,'#000000',.22),INK,7))}
function eye(x,y,o,who){const wd=who==='b'?31:(who==='d'||who==='z')?33:30,ht=((who==='d'||who==='z')?25:33)*(o.big||1),lid=o.lid||0;
 if(lid>.92){D(`M${x-wd} ${y} Q${x} ${y+20} ${x+wd} ${y}`,null,INK,9);if((who==='d'||who==='z'))D(`M${x-wd} ${y} l-14 -8 M${x+wd} ${y} l14 -8`,null,INK,7);return}
 c.save();c.beginPath();c.ellipse(x,y,wd*(o.big?1+(o.big-1)*.5:1),ht,0,0,7);c.fillStyle='#fff';c.fill();c.save();c.clip();const pr=((who==='d'||who==='z')?15:15)*(o.pup||1),lx=(o.look?.[0]||0)*15,ly=(o.look?.[1]||0)*14;
 O(x+lx,y+ly,pr+4,pr+4,o.iris||((who==='d'||who==='z')?'#5b2f1d':'#3b2618'));O(x+lx,y+ly,pr*.62,pr*.62,'#000');O(x+lx-5,y+ly-6,5,5,'#fff');
 if(lid>0){c.fillStyle=o.sk;c.fillRect(x-60,y-ht-4,120,ht*2*lid+4);c.fillStyle=INK;c.fillRect(x-60,y-ht+ht*2*lid-2,120,(who==='d'||who==='z')?11:7)}c.restore();if((who!=='d'&&who!=='z')){c.lineWidth=7;c.strokeStyle=INK;c.beginPath();c.ellipse(x,y,wd*(o.big?1+(o.big-1)*.5:1),ht,0,0,7);c.stroke()}
 if((who==='d'||who==='z')){const s=x>0?1:-1,q=y-ht+ht*2*lid;if(lid<.2)D(`M${x-wd} ${y-4} Q${x} ${y-ht-12} ${x+wd} ${y-4}`,null,INK,10);D(`M${x+s*(wd-6)} ${q+3} l${s*15} -13`,null,INK,10);D(`M${x-wd+6} ${y-ht-4} Q${x} ${y-ht-15} ${x+wd-6} ${y-ht-4}`,null,'rgba(120,50,50,.45)',5)}c.restore()}
function mouth(m,who,sk){const lip=who==='d'?RED:who==='z'?'#e0557a':INK,y=who==='b'?74:66;
 if(m==='smile')D(`M-34 ${y} Q0 ${y+32} 34 ${y}`,null,lip,10);
 else if(m==='smirk')D(`M-26 ${y+6} Q12 ${y+14} 36 ${y-10}`,null,lip,12);
 else if(m==='gasp'){O(0,y+16,28,36,'#5a1020',INK,8);O(0,y+36,17,11,'#e0566b')}
 else if(m==='o')O(0,y+8,15,17,'#5a1020',INK,8);
 else if(m==='grit'){R(-42,y-10,84,34,14,'#fff',INK,8);P([[-40,y+7],[40,y+7]],null,INK,5,1);for(const x of [-20,0,20])P([[x,y-8],[x,y+22]],null,INK,5,1)}
 else if(m==='shout'){D(`M-44 ${y-8} Q0 ${y-20} 44 ${y-8} Q38 ${y+52} 0 ${y+52} Q-38 ${y+52} -44 ${y-8}Z`,'#5a1020',INK,8);D(`M-36 ${y-6} Q0 ${y-14} 36 ${y-6} L32 ${y+8} L-32 ${y+8}Z`,'#fff');D(`M-22 ${y+44} Q0 ${y+20} 22 ${y+44} Q0 ${y+52} -22 ${y+44}Z`,'#e0566b')}
 else if(m==='sad')D(`M-28 ${y+16} Q0 ${y-8} 28 ${y+16}`,null,lip,10);
 else P([[-25,y+4],[25,y+4]],null,lip,who==='d'?12:10,1)}
function head(who,o={}){const F=who==='d'||who==='z',HC=o.hair||'#2a2029',sk=mix(SKIN[who],'#cfdcd8',o.pale||0),tx=(o.turn||0)*24;o={...o,sk};
 G(0,0,1,o.tilt||0,()=>{
 if(who==='z'){D('M-124 -60 C-160 -210 160 -210 124 -60 C140 40 215 90 178 190 C205 250 180 330 128 318 C100 300 122 230 100 190 C118 150 104 120 84 90 L-84 90 C-104 120 -118 150 -100 190 C-122 230 -100 300 -128 318 C-180 330 -205 250 -178 190 C-215 90 -140 40 -124 -60Z','#b06a2c',INK,9);for(const s of [-1,1])G(0,0,1,0,()=>{c.scale(s,1);D('M130 40 C150 100 176 120 146 190 C158 240 160 270 142 296 M116 60 C126 110 146 130 122 184',null,'#e0a35a',7)});O(0,-196,56,48,'#c98038',INK,9)}
 if(who==='d')D('M-122 -60 C-150 -200 150 -200 122 -60 C140 10 146 60 176 118 C150 140 110 138 78 118 L-78 118 C-110 138 -150 140 -176 118 C-146 60 -140 10 -122 -60Z','#2b1c33',INK,9);
 O(-108,10,24,32,sk,INK,8);O(108,10,24,32,sk,INK,8);
 if(F){O(-112,52,9,9,'#ffce3a',INK,5);O(112,52,9,9,'#ffce3a',INK,5)}
 D(F?'M-104 -50 C-108 40 -84 104 0 132 C84 104 108 40 104 -50 C100 -140 -100 -140 -104 -50Z':'M-108 -50 C-114 60 -92 128 0 134 C92 128 114 60 108 -50 C104 -146 -104 -146 -108 -50Z',sk,INK,9);
 c.save();c.globalAlpha=.13;D('M40 -110 C120 -80 110 90 30 130 C90 124 112 60 107 -50 C100 -100 80 -120 40 -110Z','#000');c.restore();
 G(tx,0,1,0,()=>{
  if(who!=='b'||o.blush){O(-66,44,20,12,'rgba(255,90,90,.28)');O(66,44,20,12,'rgba(255,90,90,.28)')}
  if(who==='b'){D('M-72 30 Q-46 46 -22 32',null,'rgba(70,40,60,.45)',6);D('M72 30 Q46 46 22 32',null,'rgba(70,40,60,.45)',6);c.fillStyle='rgba(50,40,50,.16)';c.beginPath();c.ellipse(0,92,78,36,0,0,7);c.fill()}
  eye(-46,-4,o,who);eye(46,-4,o,who);
  const b=o.brow||0,by=-52-(o.by||0),bw=F?9:16;for(const s of [-1,1])D(`M${s*78} ${by-b*13+(F?4:0)} Q${s*48} ${by-14} ${s*18} ${by+b*17}`,null,who==='z'?'#7a4520':o.hair||'#241a22',bw);
  D(who==='b'?'M-4 8 Q-24 44 -10 46 Q6 52 16 42':'M2 14 Q-10 38 4 38',null,'rgba(60,20,20,.75)',8);
  mouth(o.mouth,who,sk);
  if(who==='b'&&o.mus!==false)D('M0 56 C-14 44 -44 52 -62 74 C-40 78 -16 78 0 68 C16 78 40 78 62 74 C44 52 14 44 0 56Z',o.hair||'#241a22',INK,5);
  if(o.sweat){for(let i=0;i<3;i++){const k=(o.sweat*1.4+i*.37)%1;A(1-k,()=>D(`M${[-88,84,70][i]} ${-70+k*120} q-14 24 0 30 q14 -6 0 -30Z`,'#9be7ff',INK,4))}}});
 if(who==='b')D('M-114 -28 C-136 -130 -92 -186 -40 -166 C-30 -204 20 -196 26 -172 C74 -200 136 -140 114 -28 C104 -62 92 -84 74 -92 C40 -76 18 -96 6 -108 C-16 -82 -58 -78 -78 -92 C-96 -78 -108 -56 -114 -28Z',HC,INK,9);
 if(who==='k')D('M-114 -30 C-130 -150 -50 -178 0 -166 C60 -180 130 -140 114 -30 C90 -90 40 -100 -10 -96 C-60 -96 -100 -70 -114 -30Z','#3a2a2c',INK,9);
 if(who==='d'){D('M-122 30 C-146 -110 -96 -192 -36 -176 C40 -200 146 -150 122 30 C120 -20 104 -66 78 -92 C40 -84 -20 -96 -52 -140 C-60 -96 -112 -60 -122 30Z','#3a2745',INK,9);D('M-52 -140 C-56 -160 -50 -168 -40 -174',null,INK,7);for(const q of ['M-20 -150 C30 -122 70 -118 96 -92','M10 -168 C60 -150 98 -120 108 -76','M-74 -150 C-100 -120 -112 -80 -114 -36'])D(q,null,'rgba(190,140,215,.5)',6);D('M-150 100 C-134 80 -128 40 -126 10 M150 100 C134 80 128 40 126 10',null,'rgba(190,140,215,.35)',6)}
 if(who==='z'){D('M-122 30 C-146 -110 -96 -192 0 -180 C96 -192 146 -110 122 30 C118 -30 80 -86 0 -136 C-80 -86 -118 -30 -122 30Z','#c98038',INK,9);D('M-90 -120 C-60 -150 -30 -160 0 -162 M90 -120 C60 -150 30 -160 0 -162',null,'rgba(255,220,150,.6)',7);D('M-108 -20 C-120 20 -132 50 -118 84 M108 -20 C120 20 132 50 118 84',null,'#c98038',15);if(o.shades!=null)G(0,o.shades,1,0,()=>{for(const s of [-1,1])D(`M${s*8} -30 L${s*92} -34 Q${s*96} 34 ${s*48} 36 Q${s*8} 34 ${s*8} -30Z`,'#1d1826',INK,8);P([[-10,-22],[10,-22]],null,INK,10,1);for(const s of [-1,1])P([[s*48-22,-16],[s*48-4,14]],null,'rgba(255,255,255,.45)',8,1);if(o.lens)for(const s of [-1,1])T(o.lens,s*50,2,24,'#7dffa0',{max:76})})}
 if(o.note)G(tx*.7,-98,.5,o.nr||-.05,()=>note(0,0,1.05,0,'МЕН\nРЕСУРСТАМЫН'));
 })}
// o: arms [[hx,hy,bend,opts],[..]], legs: lotus|stand|none
function body(who,o={}){const col=o.col||(who==='b'?'#5f8f7d':who==='d'?RED:who==='z'?'#fbf7ee':'#6fb6e8'),sk=mix(SKIN[who],'#cfdcd8',o.pale||0),br=o.br||0;
 const [al,ar]=o.arms||[[-150,400,1],[150,400,-1]];const drawA=(s,a)=>arm(s*118,190,a[0],a[1],a[2],col,sk,{nail:who==='d'||who==='z',...(a[3]||{})});
 if(o.legs==='stand'){for(const s of [-1,1]){const q=o.step?.[s<0?0:1]||0;P([[s*46,440],[s*(60+q*.3),610-Math.abs(q)*.3],[s*(66)+q,790]],null,INK,88,1);P([[s*46,440],[s*(60+q*.3),610-Math.abs(q)*.3],[s*66+q,790]],null,'#3b4258',70,1);R(s*66+q-(s<0?92:40),770,132,62,30,'#e9e4d8',INK,8)}}
 if(al[3]?.back)drawA(-1,al);if(ar[3]?.back)drawA(1,ar);
 R(-36,96,72,90,20,mix(sk,'#7a4030',.25),INK,8);
 D(`M-60 ${150-br} C-120 ${158-br} -146 200 -140 260 L-112 470 L112 470 L140 260 C146 200 120 ${158-br} 60 ${150-br} Q0 ${190-br} -60 ${150-br}Z`,col,INK,9);
 c.save();c.globalAlpha=.14;D('M60 160 C120 160 146 200 140 260 L112 470 L40 470 C90 380 90 240 60 160Z','#000');c.restore();
 if(who==='z'){P([[-60,152],[0,340],[60,152]],sk,INK,7);D('M-64 150 L-14 350 L-34 470 M64 150 L14 350',null,'#e2b04a',16);R(-116,350,232,40,8,'#e2b04a',INK,7)}
 if(o.vest){P([[-60,152],[0,360],[60,152]],'#fff',INK,7);P([[-34,176],[34,206],[34,176],[-34,206]],RED,INK,6)}
 if(o.apron){R(-84,270,168,200,14,'#f1ede0',INK,8);P([[-60,152],[-70,270]],null,'#f1ede0',14,1);P([[60,152],[70,270]],null,'#f1ede0',14,1)}
 if(who==='b'&&!o.vest&&!o.apron){D(`M-62 ${150-br} Q0 ${226-br} 62 ${150-br}`,null,mix(col,'#000000',.35),16);P([[-26,214],[-30,290]],null,'#f1ede0',7,1);P([[26,214],[31,276]],null,'#f1ede0',7,1);D('M-60 390 Q0 370 60 390 L74 460 L-74 460Z',mix(col,'#000000',.14),mix(col,'#000000',.45),6)}
 if(who==='d'){P([[-46,158],[0,330],[46,158]],'#fff6ee',INK,7);P([[-62,150],[-88,250],[-8,350]],mix(RED,'#000000',.16),INK,7,1);P([[62,150],[88,250],[8,350]],mix(RED,'#000000',.16),INK,7,1);O(0,392,9,9,'#ffce3a',INK,5)}
 if(o.belt){R(-116,440,232,34,8,'#4a3524',INK,7);R(-26,434,52,46,8,'#ffce3a',INK,7)}
 if(o.legs==='lotus'){const pc='#3b4258';for(const [w,cc] of [[96,INK],[78,pc]]){P([[-90,470],[-215,520],[30,560]],null,cc,w,1)}for(const [w,cc] of [[96,INK],[78,pc]]){P([[90,470],[215,520],[-30,560]],null,cc,w,1)}O(-72,572,48,26,'#e9e4d8',INK,8)}
 if(!al[3]?.back&&!al[3]?.over)drawA(-1,al);if(!ar[3]?.back&&!ar[3]?.over)drawA(1,ar);
 if(o.chain!=null){for(let i=0;i<11;i++){const k=i/10,a=L(-1.35,1.35,k),x=Math.sin(a)*150,y=170+Math.cos(a)*150-20;const s=cl(pop(o.chain,i*.13,.22),0,1.3);if(i&&s>0){}if(s>0)barcode(x,y,.68*s,-a*.7)}}
 G(0,(o.hy||0)-br*.6,1,0,()=>head(who,{...o.head,pale:o.pale||0}));
 if(al[3]?.over)drawA(-1,al);if(ar[3]?.over)drawA(1,ar);}
const char=(who,x,y,s,o,r=0)=>G(x,y,s,r,()=>body(who,o));
// ---- субтитр, су белгісі
function subs(S,t){const g=S.find(g=>t>=g.a&&t<g.b);if(!g)return;const k=pop(t,g.a,.16);c.font='900 74px M';const sp=36,ws=g.w.map(w=>c.measureText(w.x).width);
 let lines=[[]],lw=0;g.w.forEach((w,i)=>{if(lw+ws[i]>880&&lines.at(-1).length){lines.push([]);lw=0}lines.at(-1).push(i);lw+=ws[i]+sp});
 G(W/2,1430,.8+.2*k,0,()=>lines.forEach((ln,j)=>{const tw=ln.reduce((s,i)=>s+ws[i]+sp,-sp);let x=-tw/2;const y=(j-(lines.length-1)/2)*92;ln.forEach(i=>{const w=g.w[i],on=t>=w.a;const z=on&&t<w.a+.18?1+.12*Math.sin(p01(t,w.a,w.a+.18)*3.14):1;G(x+ws[i]/2,y,z,0,()=>A(on?1:.55,()=>T(w.x,0,0,74,w.k?YEL:'#fff',{s:INK,lw:20})));x+=ws[i]+sp})}))}
function mark(s){if(s)A(.6,()=>T(s,56,215,34,'#fff',{a:'left',w:800,s:'rgba(0,0,0,.55)',lw:7}))}
