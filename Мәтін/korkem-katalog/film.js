// «Көркем көзқарас» мультролигі. draw(t) — t секундтағы кадр (360x640 бірлік, 3x).
const cv=document.getElementById('c'),c=cv.getContext('2d');
const W=360,H=640,PI=Math.PI,TAU=PI*2,sin=Math.sin,cos=Math.cos;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const sg=(t,a,b)=>cl((t-a)/(b-a)),eo=x=>1-(1-x)**3,ei=x=>x**3,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2;
const back=x=>x<=0?0:x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2,pop=(t,a,d=.38)=>back(sg(t,a,a+d));
const rnd=i=>{const x=sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const INK='#1f2747',YEL='#FFD23F',BLUE='#0284C7',TEAL='#14B8A6',CORAL='#FB4F67';
const IM={};
function G(f,x=0,y=0,s=1,r=0,a=1){if(s<=0.001||a<=0)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.globalAlpha*=a;f();c.restore()}
function P(d,f,s,w=2){const p=typeof d==='string'?new Path2D(d):d;c.lineJoin=c.lineCap='round';if(f){c.fillStyle=f;c.fill(p)}if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke(p)}}
function E(x,y,a,b,f,s,w=2,r=0){const p=new Path2D();p.ellipse(x,y,Math.max(a,0),Math.max(b,0),r,0,TAU);P(p,f,s,w)}
function R(x,y,w,h,r,f,s,l=2){const p=new Path2D();p.roundRect(x,y,w,h,r);P(p,f,s,l)}
function L(pts,s,w=2){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.strokeStyle=s;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.stroke()}
function T(s,x,y,z,f,o={}){c.font=`${o.b||800} ${z}px MS,"Noto Color Emoji"`;c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';if(o.st){c.strokeStyle=o.st;c.lineWidth=o.sw||5;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
function LG(x0,y0,x1,y1,...st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(([k,v])=>g.addColorStop(k,v));return g}
function RG(x,y,r,...st){const g=c.createRadialGradient(x,y,0,x,y,r);st.forEach(([k,v])=>g.addColorStop(k,v));return g}
function sh(b,y,col,f){c.save();c.shadowBlur=b*3;c.shadowOffsetY=y*3;c.shadowColor=col;f();c.restore()}
const star=(x,y,r,f,rot=0,n=4,k=.32)=>{c.beginPath();for(let i=0;i<n*2;i++){const a=rot+i*PI/n-PI/2,q=i%2?r*k:r;c.lineTo(x+cos(a)*q,y+sin(a)*q)}c.closePath();c.fillStyle=f;c.fill()};
function mix(a,b,k){const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16)),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')}

// ───── кейіпкерлер
function teacher(x,y,s,o){ // мойын түбі = (0,0)
 const t=o.t||0,m=o.mood||'happy';
 const arm=(sd,h)=>{const sx=sd*36,sy=26,ex=o['e'+(sd<0?'L':'R')]||[sx+sd*22,sy+34];
  c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(ex[0],ex[1],h[0],h[1]);c.lineCap='round';c.strokeStyle='#0B8F83';c.lineWidth=20;c.stroke();c.strokeStyle='#17B5A5';c.lineWidth=16;c.stroke();
  E(h[0],h[1],9.5,9.5,'#F9CBA7','#E3A47B',1.5);if(o.point===sd){L([[h[0],h[1]-4],[h[0]+sd*3,h[1]-19]],'#E3A47B',8.5);L([[h[0],h[1]-4],[h[0]+sd*3,h[1]-19]],'#F9CBA7',6)}};
 G(()=>{
  if(!o.noBody){if(o.long)R(-50,88,100,260,0,'#0C958A'),L([[0,88],[0,340]],'#0A7F75',2);
   P('M-50 92 C-54 30 -40 8 -14 3 L14 3 C40 8 54 30 50 92Z',LG(0,0,0,92,[0,'#1CC3B2'],[1,'#0C958A']));
   P('M-15 2 L0 40 L15 2Z','#fff');P('M-15 2 L-22 14 L-5 26 L0 14Z','#EAF6FF');P('M15 2 L22 14 L5 26 L0 14Z','#EAF6FF');
   L([[0,40],[0,92]],'#0A7F75',2);E(5,54,2.4,2.4,YEL);E(5,70,2.4,2.4,YEL);
   // ұлттық өрнекті түйреуіш
   G(()=>{E(0,0,7,7,YEL,'#D99A00',1.2);horn(0,-.5,.27,'#B45309')},-27,34);
  }
  if(o.back&&o.hL)arm(-1,o.hL);
  R(-8,-10,16,20,7,'#EDB48C');
  G(()=>{ // бас
   const br=sin(t*2)*.8;c.translate(0,br);
   const messy=m==='tired'||m==='stress';
   E(0,-85,17,16,'#4A2A1D');E(-4,-89,7,5,'#6B4030');R(-11,-73,22,6,3,CORAL);
   E(0,-40,40,41,'#4A2A1D');
   if(messy){for(let i=0;i<6;i++){const a=-2.5+i*.38;L([[cos(a)*36,-42+sin(a)*36],[cos(a)*49+sin(t*3+i)*2,-44+sin(a)*50]],'#4A2A1D',3)}}
   E(-34,-30,7,9,'#F3BE97');E(34,-30,7,9,'#F3BE97');E(-35,-19,2.6,2.6,YEL);E(35,-19,2.6,2.6,YEL);
   P('M-33 -38 C-34 -8 -20 5 0 5 C20 5 34 -8 33 -38 C32 -62 -32 -62 -33 -38Z','#FCD5B5');
   P('M-37 -32 C-40 -76 40 -76 37 -32 C32 -50 20 -57 6 -58 C-6 -44 -26 -46 -37 -32Z','#5A3526');
   P('M-22 -61 C-8 -68 12 -67 22 -60',null,'#7E503C',3);
   E(-21,-14,6.5,4,m==='tired'?'#E7B7A6':'#F9A59A');E(21,-14,6.5,4,m==='tired'?'#E7B7A6':'#F9A59A');
   // көз
   let op=o.open??1;const bl=(t*0.37)%1;if(o.open==null&&bl<.045)op=.08;
   for(const d of[-1,1]){const X=d*14,Y=-28;
    if(m==='sleep'||op<.1)P(`M${X-7} ${Y} Q${X} ${Y+(m==='sleep'?7:4)} ${X+7} ${Y}`,null,INK,2.6);
    else if(m==='joy')P(`M${X-7} ${Y+3} Q${X} ${Y-8} ${X+7} ${Y+3}`,null,INK,3);
    else if(m==='stress'){E(X,Y,9.5,10,'#fff',INK,1.4);c.beginPath();for(let i=0;i<34;i++){const a=i*.42+t*9*d,r=i*.23;c.lineTo(X+cos(a)*r,Y+sin(a)*r)}c.strokeStyle=INK;c.lineWidth=1.7;c.stroke()}
    else{c.save();const p=new Path2D();p.ellipse(X,Y,8.5,10,0,0,TAU);P(p,'#fff');c.clip(p);const lx=(o.lx||0)*3,ly=(o.ly||0)*3;E(X+lx,Y+1+ly,6,7,'#5B3A29');E(X+lx,Y+1+ly,3.6,4.4,'#1b1420');E(X+lx+2.2,Y-2+ly,2,2.2,'#fff');
      if(op<1){R(X-10,Y-12,20,22*(1-op),0,'#F1BC97')}c.restore();P(`M${X-8.5} ${Y-10+22*(1-op)*.92} Q${X} ${Y-13+22*(1-op)} ${X+8.5} ${Y-10+22*(1-op)*.92}`,null,INK,2.4);
      if(m==='tired')P(`M${X-6} ${Y+13} Q${X} ${Y+17} ${X+6} ${Y+13}`,null,'#B98AA0',2)}
    const by=Y-17-(m==='wow'?5:0),k=m==='tired'||m==='stress'?4*d:0;L([[X-6,by-k*(1)],[X+6,by+k*(1)]],'#5A3526',3);
    if(m!=='sleep')E(X,Y,12,12,null,'#E08A2B',1.8)}
   if(m!=='sleep')P('M-3 -29 Q0 -32 3 -29',null,'#E08A2B',1.8);
   P('M-2 -18 Q0 -15 3 -18',null,'#DB9A77',2);
   const mo=o.mouth??0;
   if(m==='tired'){if(mo>.05)E(0,-6,4+5*mo,2+8*mo,'#8E2F3E',INK,1.6);else P('M-7 -5 Q0 -10 7 -5',null,INK,2.4)}
   else if(m==='stress')P('M-10 -6 Q-6 -11 -3 -6 Q0 -1 4 -6 Q7 -11 10 -6',null,INK,2.4);
   else if(m==='sleep')P('M-5 -7 Q0 -2 5 -7',null,INK,2.2);
   else if(m==='wow')E(0,-6,5,7,'#8E2F3E',INK,1.6);
   else{P('M-11 -10 Q0 8 11 -10Z','#8E2F3E',INK,1.8);P('M-9 -9.5 L9 -9.5 L7 -6.5 L-7 -6.5Z','#fff')}
  },o.hx||0,o.hy||0,1,o.tilt||0);
  if(!o.back&&o.hL)arm(-1,o.hL);if(o.hR)arm(1,o.hR);
 },x,y,s,o.rot||0)}
function owl(x,y,s,t,md){G(()=>{E(0,30,20,4,'#0003');
 P('M-17 -22 L-21 -42 L-6 -31Z','#7A4E2D');P('M17 -22 L21 -42 L6 -31Z','#7A4E2D');E(0,0,23,31,LG(0,-30,0,30,[0,'#A66E3F'],[1,'#7A4E2D']));E(0,9,14,18,'#F2D7AE');
 for(let i=0;i<3;i++)P(`M${-8+i*8-3} ${6+(i%2)*6} q3 4 6 0`,null,'#B98853',1.8);
 const bl=(t*.43)%1<.06;for(const d of[-1,1]){E(d*9,-14,10.5,10.5,'#FFF4DC','#5B381F',1.5);
  if(md==='sleep'||bl)P(`M${d*9-6} -14 Q${d*9} -9 ${d*9+6} -14`,null,INK,2.2);else{E(d*9+(md==='side'?-3:0),-14,5.5,5.5,'#F59E0B');E(d*9+(md==='side'?-3:0),-14,3.2,3.2,'#111');E(d*9+1.5,-16,1.3,1.3,'#fff')}}
 P('M-3.5 -7 L3.5 -7 L0 0Z','#F59E0B');
 const w=md==='hide'?1:0;for(const d of[-1,1])G(()=>E(0,12,8,18,'#8B5A33','#5B381F',1.2),d*lerp(21,10,w),-8,1,d*lerp(.12,2.75,w)+(md==='flap'?d*-(1+sin(t*22)*.6):0));
 L([[-6,30],[-6,34]],'#F59E0B',3);L([[6,30],[6,34]],'#F59E0B',3)},x,y,s)}
function moon(x,y,r,t,md){G(()=>{c.fillStyle=RG(0,0,95,[0,'#FFF3B055'],[1,'#FFF3B000']);c.fillRect(-95,-95,190,190);
 E(0,0,34,34,RG(-10,-12,55,[0,'#FFFBE0'],[1,'#F6CF62']));E(-18,-16,5,5,'#EFC55A88');E(17,-20,3.5,3.5,'#EFC55A88');E(22,12,5,5,'#EFC55A88');
 P('M-16 -2 q5 5 10 0 M6 -2 q5 5 10 0',null,'#8A6414',2.5);E(-17,8,4,2.6,'#F59E7a');E(17,8,4,2.6,'#F59E7a');
 if(md==='yawn')E(0,13,5+sin(t*2)*2,7+sin(t*2)*3,'#8A6414');else P('M-7 9 Q0 16 7 9',null,'#8A6414',2.5);
 if(md==='cap'){P('M-30 -16 C-26 -44 10 -58 44 -34 C28 -34 26 -26 28 -18 C8 -30 -14 -28 -30 -16Z','#5B6CFF');P('M-31 -15 C-12 -29 10 -29 29 -17',null,'#fff',7);E(46,-32,6,6,'#fff')}
 },x,y,r/34)}
function sun(x,y,r,t){G(()=>{c.fillStyle=RG(0,0,120,[0,'#FFE48A99'],[1,'#FFE48A00']);c.fillRect(-120,-120,240,240);for(let i=0;i<12;i++)G(()=>P('M-6 -40 L0 -55 L6 -40Z','#FFB51F'),0,0,1,i*TAU/12+t*.35);E(0,0,35,35,RG(-10,-10,55,[0,'#FFF0A0'],[1,'#FFC42E']));P('M-17 -3 q5 -7 10 0 M7 -3 q5 -7 10 0',null,'#9A5B00',2.8);P('M-11 7 Q0 21 11 7Z','#B8433A','#9A5B00',2);E(-20,8,5,3,'#FF9A6b');E(20,8,5,3,'#FF9A6b')},x,y,r/35)}
function kid(x,y,s,i,t,sing){const sk=['#FCD5B5','#F3C196','#FFDDBF'][i%3],hr=['#3A2318','#5A3526','#1F1A24'][i%3],sr=['#FF7A59','#5B6CFF','#FFC02E','#22B573'][i%4];
 G(()=>{P('M-20 44 C-20 22 -10 17 0 17 C10 17 20 22 20 44Z',sr);if(i%2){E(-21,-4,7,8,hr);E(21,-4,7,8,hr);E(-17,-9,3,3,CORAL);E(17,-9,3,3,CORAL)}E(0,-3,20,20,hr);E(0,2,18,17,sk);P(i%2?'M-18 0 C-18 -24 18 -24 18 0 C8 -11 -8 -11 -18 0Z':'M-18 -3 C-16 -26 18 -24 18 -3 C10 -9 0 -14 -18 -3Z',hr);
  if(sing)P('M-10 2 q3 -4 6 0 M4 2 q3 -4 6 0',null,INK,2);else{E(-7,2,2.4,3,INK);E(7,2,2.4,3,INK)}E(-11,8,3,2,'#F9A59A');E(11,8,3,2,'#F9A59A');
  if(sing)E(0,10,3.5,2+3*Math.abs(sin(t*9+i)),'#8E2F3E');else P('M-5 8 Q0 13 5 8',null,INK,2)},x,y,s,sin(t*4+i)*.06)}
function bird(x,y,s,t,col,fl=1){G(()=>{c.scale(fl,1);P('M-16 2 L-32 -6 L-30 8Z',col);E(0,0,18,14,col);E(4,5,11,8,'#fff8');E(12,-9,10,10,col);P('M20 -11 L31 -7 L20 -4Z','#F59E0B');E(14,-11,3.6,4,'#fff');E(15,-11,2,2.4,INK);G(()=>P('M0 0 C-8 -22 -20 -24 -24 -18 C-22 -6 -10 2 0 0Z',mix(col,'#000000',.18)),0,-3,1,sin(t*20)*.6)},x,y,s)}

const horn=(x,y,s,col)=>G(()=>{L([[0,14],[0,-2]],col,3.2);for(const d of[-1,1]){c.beginPath();for(let i=0;i<=26;i++){const k=i/26,a=PI-k*4.6,q=8.5*(1-k*.62);c.lineTo(d*(8.5+cos(a)*q),-2-sin(a)*q)}c.strokeStyle=col;c.lineWidth=3.2;c.lineCap='round';c.stroke()}L([[-5,14],[5,14]],col,3.2)},x,y,s);
// ───── заттар
function doc(x,y,s,r,i=0,lab){G(()=>{sh(4,2,'#0004',()=>R(-24,-31,48,62,5,'#fff'));if(lab)R(-24,-31,48,15,[5,5,0,0],BLUE),T(lab,0,-23,7.4,'#fff');else R(-17,-23,26,5,2,['#7DB7FF','#FFB38A','#9BE3C1'][i%3]);for(let k=0;k<5;k++)R(-17,-10+k*7.5,k%3==2?22:34,3,1.5,'#C9D2E3')},x,y,s,r)}
function pic(x,y,s,r,i=0){G(()=>{sh(4,2,'#0004',()=>R(-28,-22,56,44,5,'#fff'));c.save();const p=new Path2D();p.roundRect(-24,-18,48,36,3);c.clip(p);R(-24,-18,48,36,0,['#BFE8FF','#FFE3B8','#D9F7D2'][i%3]);
 if(i%3==0){E(-6,24,24,18,'#6CCB6A');E(14,24,18,14,'#4DB35A');E(14,-8,6,6,'#FFC42E')}else if(i%3==1){E(-7,4,9,9,'#F0453A');P('M-7 -5 q3 -7 8 -6',null,'#4DB35A',3);E(11,6,8,8,'#FF9F1C')}else{E(0,2,12,11,'#F08A3C');P('M-11 -4 L-12 -15 L-3 -8Z M11 -4 L12 -15 L3 -8Z','#F08A3C');E(-4,1,1.8,2.2,INK);E(4,1,1.8,2.2,INK);P('M-3 6 Q0 9 3 6',null,INK,1.6)}c.restore()},x,y,s,r)}
function vid(x,y,s,r,col){if(typeof col!=='string')col='#7C3AED';G(()=>{sh(4,2,'#0004',()=>R(-32,-22,64,44,6,'#20253f'));R(-28,-18,56,30,3,LG(-28,-18,28,12,[0,col],[1,'#EC4899']));E(0,-3,10,10,'#fff');P('M-3 -8 L6 -3 L-3 2Z',col);R(-28,15,56,3,1.5,'#566');R(-28,15,22,3,1.5,CORAL)},x,y,s,r)}
function srch(x,y,s,r,q){G(()=>{sh(4,2,'#0004',()=>R(-48,-13,96,26,13,'#fff'));E(-35,-1,5,5,null,'#8492B0',2.4);L([[-31,3],[-27,7]],'#8492B0',2.6);T(q,-21,0,9,INK,{al:'left'})},x,y,s,r)}
function clock(x,y,r,h,ang=0){G(()=>{sh(5,3,'#0005',()=>E(0,0,30,30,'#fff','#F28A30',5));for(let i=0;i<12;i++)G(()=>R(-1,-25,2,i%3?3:6,1,INK),0,0,1,i*TAU/12);G(()=>L([[0,2],[0,-13]],INK,4),0,0,1,h*TAU/12);G(()=>L([[0,3],[0,-20]],CORAL,2.8),0,0,1,(h%1)*TAU);E(0,0,3,3,INK)},x,y,r/30,ang)}
function phone(x,y,w,r,scr,o={}){const k=w/250,h=o.h||470;G(()=>{sh(16,8,'#0B1B3A66',()=>R(-125,-h/2,250,h,30,'#141a33'));R(-122,-h/2+3,244,h-6,28,null,'#46507a',1.5);c.save();const p=new Path2D();p.roundRect(-116,-h/2+9,232,h-18,22);c.clip(p);c.translate(-116,-h/2+9);c.scale(232/390,232/390);R(0,0,390,(h-18)*390/232,0,'#EAF4F8');scr((h-18)*390/232);c.restore();R(-28,-h/2+13,56,11,6,'#141a33')},x,y,k,r)}
function site(n,sc,vh){const im=IM[n];if(!im)return;const q=2.5,top=28;const s=cl(sc,0,im.height/q-vh+top);c.drawImage(im,0,s*q,975,Math.min(im.height-s*q,(vh-top)*q),0,top,390,Math.min(im.height/q-s,vh-top));R(0,0,390,28,0,'#fff');if(s>0)c.drawImage(IM.s0,0,0,975,71*q,0,top,390,71)}
function tap(x,y,t,a){const k=sg(t,a,a+.45);if(k>0&&k<1){E(x,y,8+30*eo(k),8+30*eo(k),null,`rgba(2,132,199,${1-k})`,4)}}
function hand(x,y,s,p=0){G(()=>sh(5,3,'#0005',()=>P('M-6 2 V-24 a6 6 0 0 1 12 0 V-6 l15 4 a7 7 0 0 1 5 9 l-4 16 a10 10 0 0 1 -10 7 H-2 a10 10 0 0 1 -8 -4 l-13 -16 a5 5 0 0 1 7 -7Z','#fff',INK,2.6)),x+6,y+28,s*(1-.12*p),-.18)}
const CF=['#FF5C7A','#FFD23F','#3EC5FF','#4ADE80','#A78BFA','#FF9F43'];
function confetti(t,a,n=60,cx=180,cy=240,pw=1){const d=t-a;if(d<0||d>3)return;for(let i=0;i<n;i++){const an=rnd(i)*TAU,v=(90+rnd(i+50)*210)*pw,x=cx+cos(an)*v*(1-Math.exp(-2.4*d))*.9,y=cy+sin(an)*v*(1-Math.exp(-2.4*d))-50*d+95*d*d;G(()=>{c.scale(1,cos(d*8+i));i%3?R(-4,-2.5,8,5,1,CF[i%6]):E(0,0,3.2,3.2,CF[i%6])},x,y,1,d*4*(rnd(i+9)-.5)+i,cl(3-d))}}
function rays(x,y,t,col,n=14){c.save();c.translate(x,y);c.rotate(t*.15);c.fillStyle=col;for(let i=0;i<n;i++){c.beginPath();c.moveTo(0,0);const a=i*TAU/n;c.lineTo(cos(a)*620,sin(a)*620);c.lineTo(cos(a+PI/n)*620,sin(a+PI/n)*620);c.fill()}c.restore()}
function title(s,x,y,z,k,o={}){if(k<=0)return;c.font=`900 ${z}px MS,"Noto Color Emoji"`;const w=c.measureText(s).width+z*1.3;G(()=>{sh(6,3,'#0004',()=>R(-w/2,-z*.85,w,z*1.7,z*.55,o.bg||YEL));T(s,0,1,z,o.f||INK,{b:900})},x,y,k,o.r||0)}
function day(t){c.fillStyle=LG(0,0,0,H,[0,'#38BDF8'],[.55,'#BDEBFF'],[1,'#FFF4D6']);c.fillRect(0,0,W,H);for(let i=0;i<4;i++){const x=((i*130+t*9)%470)-60,y=60+i*47;G(()=>{E(0,0,24,12,'#ffffffcc');E(-15,4,16,9,'#ffffffcc');E(16,4,17,9,'#ffffffcc')},x,y,.8+rnd(i)*.5)}}
function hills(y=560){E(80,y+80,190,95,'#8BDB7C');E(300,y+90,190,100,'#67C76B');}

// ───── СЫНЫП/ТҮНГІ БӨЛМЕ
function room(t,dawn){
 c.fillStyle=LG(0,0,0,H,[0,mix('#232B5C','#7E7FB8',dawn)],[1,mix('#3A3573','#E9B39B',dawn)]);c.fillRect(0,0,W,H);
 for(let i=0;i<8;i++)R(i*48+8,0,20,H,0,'#ffffff07');
 // терезе
 c.save();const p=new Path2D();p.roundRect(28,92,170,176,10);P(p,LG(0,92,0,268,[0,mix('#0B1238','#6FA8E8',dawn)],[1,mix('#27348B','#FFC48A',dawn)]));c.clip(p);
 for(let i=0;i<22;i++)star(34+rnd(i)*160,98+rnd(i+30)*150,1.6+1.6*Math.abs(sin(t*2+i)),`rgba(255,255,255,${.9*(1-dawn)})`,0);
 moon(100,lerp(154,320,io(dawn)),27,t,'yawn');if(dawn>.3)sun(140,lerp(320,226,eo(sg(dawn,.3,1))),24,t);
 c.restore();R(28,92,170,176,10,null,'#8A5A3A',7);L([[113,94],[113,266]],'#8A5A3A',5);L([[30,180],[196,180]],'#8A5A3A',5);R(18,266,190,11,4,'#A9724B');
 P('M20 84 C44 130 40 200 22 262 L10 262 L10 84Z',CORAL);P('M206 84 C182 130 186 200 204 262 L216 262 L216 84Z',CORAL);R(4,79,218,8,4,'#6F4630');
}
function desk(t){R(-10,468,380,180,0,LG(0,468,0,640,[0,'#A8693F'],[1,'#6A3D26']));R(-10,462,380,12,3,'#C98654')}
function lamp(t){c.save();c.globalCompositeOperation='screen';c.fillStyle=LG(300,340,250,470,[0,'#FFE9A0aa'],[1,'#FFE9A011']);c.beginPath();c.moveTo(286,356);c.lineTo(322,372);c.lineTo(330,466);c.lineTo(150,466);c.fill();c.restore();
 L([[330,464],[340,390],[312,348]],'#F6B73C',6);G(()=>{P('M-20 16 L-10 -14 L10 -14 L20 16Z','#FFCB45');E(0,17,18,4,'#FFF7CF')},306,352,1,.45);R(312,458,38,8,4,'#D9922A')}
function mug(x,y,t){P(`M${x+13} ${y-20} q14 2 0 14`,null,'#fff',4);R(x-14,y-26,28,28,5,'#fff');T('☕',x,y-12,12,INK);for(let i=0;i<3;i++){const k=((t*.5+i/3)%1);P(`M${x-6+i*6} ${y-30-k*22} q4 -5 0 -10`,null,`rgba(255,255,255,${.6*(1-k)})`,2.6)}}
function s1(t){const dawn=sg(t,2.3,3.9),sh0=t>7.9?sin(t*60)*3*cl(8.5-t,0,.6):0;c.save();c.translate(180+sh0,300);const z=1+.05*sg(t,0,4)+.07*sg(t,4.4,8);c.scale(z,z);c.translate(-180,-300);
 const chaos=t>4.4,dd=chaos?0:dawn;room(t,dd);
 const hr=chaos?10+(t-4.4)*1.2:lerp(3,6,io(dawn));clock(275,140,33,hr,chaos?sin(t*30)*.06:0);
 owl(170,236,.82,t,t>7.7?'hide':'side');
 if(!chaos){ // мүлгіп отыр
  const nod=t<2.2?sg(t,1.1,2.0)-0:0,sn=t>=2.2&&t<2.7?back(sg(t,2.2,2.6)):t>=2.7?1:0,q=t<2.2?ei(nod):1-sn;
  const yw=sin(PI*sg(t,2.9,4.1));
  teacher(180,392,1.12,{t,mood:'tired',open:t<2.2?lerp(.55,.12,nod):lerp(.6,.35,yw),tilt:.1+q*.28,hy:q*13,hx:q*4,hL:[-36,-16],eL:[-72,46],hR:[42,66],mouth:yw,lx:0,ly:.5});
  desk(t);lamp(t);mug(52,464,t);doc(120,470,.9,-1.35,0);doc(232,476,.9,1.75,1);R(146,440,68,30,5,'#C7D2EA');R(140,466,80,6,3,'#93A3C7');E(180,455,5,5,'#fff');
  for(let i=0;i<3;i++){const k=(t*.5+i/3)%1;T('Z',232+k*26,310-k*56,11+k*10,`rgba(255,255,255,${sin(k*PI)*(t<2.2?1:.0)})`,{b:900})}
 }else{
  const bury=ei(sg(t,7.9,8.35));
  if(bury<1)teacher(180,392+bury*34,1.12,{t,mood:'stress',tilt:sin(t*9)*.07,hL:[-46,-44+sin(t*17)*3],eL:[-86,12],hR:[46,-44+cos(t*17)*3],eR:[86,12]});
  desk(t);lamp(t);
  // ұшып жүрген материалдар
  const it=[[4.68,'d'],[5.04,'d'],[5.2,'d'],[5.58,'p'],[5.8,'p'],[6.0,'p'],[6.3,'v'],[6.44,'v'],[6.62,'v'],[6.8,'s'],[7.0,'d'],[7.2,'p'],[7.45,'d'],[7.6,'s']];
  it.forEach(([a,k],i)=>{const g=pop(t,a,.45);if(!g)return;const an=i*2.4+t*1.5,rx=118+16*rnd(i),ry=92,ox=180+cos(an)*rx,oy=318+sin(an)*ry;const f=ei(sg(t,7.85+i*.02,8.3+i*.02)),tx=180+(rnd(i+3)-.5)*170,ty=452-(i%7)*13;
   const x=lerp(ox,tx,f),y=lerp(oy,ty,f),r=lerp(sin(t*3+i)*.3,(rnd(i)-.5)*1.1,f),s=g*1.02;k=='d'?doc(x,y,s,r,i,i==1?'КОНСПЕКТ':null):k=='p'?pic(x,y,s*1.05,r,i):k=='v'?vid(x,y,s,r):srch(x,y,s*.95,r,i>10?'видео іздеу...':'көрнекілік...')});
  if(t>8.05){const g=eo(sg(t,8.05,8.4));for(let i=0;i<24;i++){const x=180+(rnd(i+70)-.5)*(250-(i/24)*150),y=466-i*6.6;(i%3?doc:pic)(x,lerp(y-190,y,g),1,(rnd(i+20)-.5)*1.6,i)}
   // үйіндіден шыққан қол мен ақ жалауша
   const h=pop(t,8.42,.35);if(h){const y=302-0+(1-h)*60,w=sin(t*9)*.16;G(()=>{L([[0,40],[0,-6]],'#0B8F83',19);L([[0,40],[0,-2]],'#17B5A5',15);L([[0,-6],[0,-70]],'#8A5A3A',4);P(`M2 -70 Q18 ${-78+sin(t*12)*4} 44 -68 L44 -40 Q20 ${-48+sin(t*12)*4} 2 -42Z`,'#fff','#C9D2E3',1.5);T('SOS',23,-56,11,CORAL,{b:900});E(0,-8,10,10,'#F9CBA7','#E3A47B',1.5)},214,y+8,1,w+.1)}}
 }
 c.restore();
 c.fillStyle=RG(180,320,430,[.55,'#0000'],[1,'#070a2499']);c.fillRect(0,0,W,H);
 if(!chaos){const k=pop(t,.12);title('Ашық сабаққа дайындық...',180,54,15,k,{r:-.02,bg:'#fff'});const h=Math.floor(3+dawn*3),mm=Math.floor(((dawn*3)%1)*60);G(()=>{R(-43,-16,86,32,9,'#0b1030','#FF5C5C',2);T(`0${h}:${String(mm).padStart(2,'0')}`,0,1,21,'#FF6B6B',{b:900})},275,200,pop(t,.35))}
 else title(t<7.7?'Конспект? Көрнекілік? Видео?':'Түнімен сарсылу...',180,54,t<7.7?14:16,pop(t,t<7.7?4.7:7.7),{bg:CORAL,f:'#fff',r:-.02});
}
// ───── 3: телефон бәрін жинап алады → сайт
function s3(t){day(t);const big=io(sg(t,11.95,12.6));rays(180,300,t,'#ffffff2e');sun(300,96,30*(1-big*.2),t);hills();
 const px=180,py=lerp(410,308,eo(sg(t,9.55,9.95)))+sin(t*2.4)*3,pw=lerp(lerp(60,150,back(sg(t,9.55,10))),232,big);
 if(t<12.4)teacher(lerp(62,-80,big),470,1.05,{long:1,t,mood:t<10.3?'wow':'joy',hR:[52,-24+sin(t*7)*4],eR:[74,30],hL:[-40,64],tilt:.08});
 if(t<12.4)owl(lerp(306,430,big),452-Math.abs(sin(t*6))*9,1.05,t,'flap');
 const scr=vh=>{if(t<11.9){R(0,0,390,vh,0,LG(0,0,390,vh,[0,BLUE],[1,TEAL]));G(()=>{for(let i=0;i<5;i++){c.beginPath();for(let k=0;k<50;k++){const a=k*.13+t*-5+i*TAU/5,r=k*6;c.lineTo(cos(a)*r,sin(a)*r)}c.strokeStyle='#ffffff66';c.lineWidth=9;c.stroke()}},195,vh/2)}else site('s0',lerp(0,930,io(sg(t,13.3,14.9))),vh)};
 phone(px,py,pw,lerp(sin(t*16)*.05,0,sg(t,11.6,12.2)),scr);
 // қағаздар телефонға сорылады
 for(let i=0;i<26;i++){const a=9.75+i*.07,k=sg(t,a,a+.62);if(k<=0){const x=(rnd(i+70)*330)+15,y=505-rnd(i)*60;if(t<a)(i%3?doc:i%2?vid:pic)(x,y,.75,(rnd(i)-.5)*2,i);continue}if(k>=1)continue;const an=rnd(i)*TAU+k*4.5,r0=170*(1-ei(k));(i%3?doc:i%2?vid:pic)(180+cos(an)*r0,308+sin(an)*r0,lerp(.95,.1,ei(k)),k*6+i,i)}
 for(let i=0;i<14;i++){const an=i*TAU/14+t,r=95+40*sin(t*3+i);if(t<12.5)star(180+cos(an)*r,308+sin(an)*r*1.3,5+3*sin(t*8+i),'#FFF6B0',t)}
 if(t>10.5&&t<12.3){const k=pop(t,10.75)*(1-ei(sg(t,12,12.3)));clock(180,150,34*k,3+t*2);const q=eo(sg(t,11.6,11.8));if(q>0&&k>0)G(()=>{L([[-34,-34],[-34+68*q,-34+68*q]],'#EF233C',9);if(q>.5)L([[34,-34],[34-68*(q*2-1),-34+68*(q*2-1)]],'#EF233C',9)},180,150,k)}
 const fl=1-sg(t,9.5,9.85);if(fl>0){c.fillStyle=`rgba(255,255,255,${fl})`;c.fillRect(0,0,W,H)}
 if(t>12.55){title('Көркем көзқарас',180,60,22,pop(t,12.7),{bg:BLUE,f:'#fff',r:-.02});title('онлайн каталог',250,92,13,pop(t,13.95),{r:.04})}
}
// ───── 4: алты бөлім
const CAT=[['Ашық сабақ',15.75,'#0EA5E9','#7DD3FC'],['Ертеңгілік',16.85,'#F43F5E','#FDA4AF'],['Қоштасу',17.75,'#7C3AED','#C4B5FD'],['Ойын',18.6,'#F59E0B','#FDE68A'],['Ертегі',19.25,'#10B981','#A7F3D0'],['Көрнекілік',19.95,'#EC4899','#FBCFE8']];
function catArt(i,t){ // 150x84 аймақ, ортасы 0,0
 if(i==0){R(-46,-36,92,48,4,'#1F6F54','#A9724B',4);T('А Ә Б',-14,-20,13,'#fff');T('2+1=3',12,-1,11,'#FFE48A');kid(-32,26,.62,0,t);kid(0,28,.62,1,t);kid(32,26,.62,2,t)}
 if(i==1){for(let k=0;k<7;k++)P(`M${-66+k*19} -38 L${-50+k*19} -38 L${-58+k*19} -23Z`,CF[k%6]);L([[-70,-38],[70,-38]],'#fff',2);[-46,-24,44].forEach((x,k)=>{const y=-4+sin(t*3+k)*4;L([[x,y+14],[x+3,y+38]],'#fff',1.5);E(x,y,11,14,CF[(k*2+1)%6]);E(x-4,y-5,3,4,'#fff8')});kid(8,14,.85,1,t,true)}
 if(i==2){const f=Math.abs(sin(t*2.6));[-34,0,34].forEach((x,k)=>{kid(x,22,.68,k,t,true);G(()=>{P('M-20 0 L0 -9 L20 0 L0 9Z','#1F2747');P('M-10 4 V11 Q0 17 10 11 V4','#1F2747');L([[14,1],[16,12]],YEL,2.4)},x,-2-f*(20+k*5),.85,sin(t*3+k)*.25)})}
 if(i==3){[['#EF4444','1',-44],['#3B82F6','2',-16],['#22C55E','3',12]].forEach(([q,n,x],k)=>{R(x-13,8,26,26,5,q);T(n,x,22,16,'#fff',{b:900})});const b=Math.abs(sin(t*4.2));G(()=>{E(0,0,14,14,'#fff');P('M0 -14 A14 14 0 0 1 14 0 L0 0Z','#FF5C7A');P('M0 14 A14 14 0 0 1 -14 0 L0 0Z','#3EC5FF');E(0,0,14,14,null,'#0002',1.5)},48,20-b*46,1,t*4);R(-30,-20,26,26,5,'#A855F7');T('★',-17,-6,15,'#fff')}
 if(i==4){P('M-52 12 Q-26 0 0 14 Q26 0 52 12 V36 Q26 26 0 38 Q-26 26 -52 36Z','#fff','#0E7A5A',2.4);L([[0,14],[0,38]],'#CBD5E1',2);const r=sin(t*3)*2;G(()=>{P('M-26 14 V-6 H26 V14Z','#fff','#C2703D',2);P('M-32 -5 Q0 -40 32 -5Z','#F3E3C3','#C2703D',2);P('M-26 1 H26',null,'#E5484D',4);R(-7,-1,14,15,2,'#B45309')},-14,2+r);G(()=>{E(0,4,12,11,'#F08A3C');P('M-11 -2 L-12 -14 L-3 -6Z M11 -2 L12 -14 L3 -6Z','#F08A3C');E(-4,3,1.8,2.2,INK);E(4,3,1.8,2.2,INK);E(0,9,5,4,'#fff');E(0,7,1.8,1.4,INK)},36,2-r);star(-52,-24,6+sin(t*6)*2,YEL);star(20,-32,5+cos(t*6)*2,YEL)}
 if(i==5){pic(-34,2+sin(t*3)*2,1,-.16,0);pic(34,2-sin(t*3)*2,1,.16,2);pic(0,-2,1.15,0,1)}
}
function s4(t){c.fillStyle=LG(0,0,W,H,[0,'#0369A1'],[.6,'#0EA5E9'],[1,'#14B8A6']);c.fillRect(0,0,W,H);rays(180,280,t,'#ffffff14');
 for(let i=0;i<18;i++)star(rnd(i)*360,(rnd(i+40)*640+t*16*(1+rnd(i)))%640,3+2*sin(t*4+i),'#ffffff66',0);
 const all=t>20.7,b=all?Math.abs(sin((t-20.7)*6))*Math.exp(-(t-20.7)*2):0;
 title(all?'ТҮГЕЛ БІР ЖЕРДЕ!':'Каталогта не бар?',180,58,all?24:18,pop(t,all?20.72:15.55),{r:all?-.03:0,bg:all?YEL:'#fff'});
 const dr=[...CAT.keys()].filter(i=>t>=CAT[i][1]);
 dr.forEach(i=>{const [n,a,q,q2]=CAT[i],g=back(sg(t,a,a+.3)),m=io(sg(t,a+.42,a+.72)),X=95+(i%2)*170,Y=148+Math.floor(i/2)*128;
  G(()=>{sh(9,5,'#0004',()=>R(-78,-58,156,116,16,LG(-78,-58,78,58,[0,q2],[1,q])));R(-78,-58,156,116,16,null,'#ffffffcc',2.5);G(()=>catArt(i,t),0,-13,.98);R(-72,31,144,22,9,'#ffffff');T(n,0,42.5,14.5,q,{b:900})},lerp(180,X,m),lerp(280,Y,m),lerp(1.85,1,m)*g*(1+b*.07),lerp(-.05,0,m)+(all?sin(t*14+i)*b*.05:0))});
 confetti(t,20.74,80,180,260,1.1)}
// ───── 5: сайттан іздеу
const RC={search:[31,1160,328,49],g:[31,1334,118,35],ai:[31,1468,193,36],card:[16,1573,358,300]};
function s5(t){c.fillStyle=LG(0,0,0,H,[0,'#E0F2FE'],[1,'#BAE6FD']);c.fillRect(0,0,W,H);for(let i=0;i<9;i++)E(rnd(i)*360,(rnd(i+7)*700-t*12*(1+rnd(i)))%700,18+30*rnd(i+3),18+30*rnd(i+3),'#ffffff66');
 const im=t<22.9?'s0':t<23.55?'q'+cl(1+Math.floor((t-22.9)/.11),1,6):t<24.02?'q6':t<25.05?'g':'a';
 const sc=lerp(lerp(1040,1150,io(sg(t,23.5,23.8))),1430,io(sg(t,25.5,26.1)));
 const pw=lerp(270,300,io(sg(t,22.6,23.2)))-lerp(0,50,io(sg(t,26.1,26.5))),py=312,out=back(sg(t,26.25,26.7)),h=480;
 phone(180,py,pw*eo(sg(t,22.3,22.7)),0,vh=>{site(im,sc,vh);const y=v=>v-sc+28;tap(195,y(1184),t,22.7);tap(90,y(1351),t,24.0);tap(128,y(1486),t,25.03);
  const hp=[[22.4,300,1500],[22.68,210,1186],[23.6,210,1190],[23.98,100,1352],[24.6,100,1352],[25.0,130,1487],[25.5,130,1487],[25.9,420,1800]];let k=0;while(k<hp.length-2&&t>hp[k+1][0])k++;const q=io(sg(t,hp[k][0],hp[k+1][0]));const press=[22.7,24.02,25.05].some(a=>Math.abs(t-a)<.09)?1:0;hand(lerp(hp[k][1],hp[k+1][1],q),y(lerp(hp[k][2],hp[k+1][2],q)),1.5,press)},{h});
 // қадам белгілері
 const st=[['1  Тақырыбы',22.75,BLUE],['2  Тобы',23.75,'#7C3AED'],['3  ЖИ видеосы',24.85,TEAL]];const cur=t<23.7?0:t<24.8?1:2;
 if(t<26.2)title(st[cur][0],180,56,20,pop(t,st[cur][1]-.1),{bg:st[cur][2],f:'#fff',r:-.02});
 if(out>0){c.fillStyle=`rgba(3,60,100,${.35*cl(out)})`;c.fillRect(0,0,W,H);rays(180,270,t,'#ffffff22');
  const [x,y,w,hh]=RC.card,k=318/w;G(()=>{sh(16,8,'#0006',()=>R(-159,-hh*k/2,318,hh*k,14,'#fff'));c.save();const p=new Path2D();p.roundRect(-159,-hh*k/2,318,hh*k,14);c.clip(p);c.drawImage(IM.a,x*2.5,y*2.5,w*2.5,hh*2.5,-159,-hh*k/2,318,hh*k);c.restore()},180,310+(1-out)*80,out,sin(t*2)*.012);
  title('⚡ Лезде табылды!',180,132,20,pop(t,26.95),{r:-.04,bg:'#fff'});
  [['#3EA6FF',26.6,60],['#FF7A59',26.8,300],['#22B573',27.0,180]].forEach(([q,a,x0],i)=>{const k=eo(sg(t,a,a+.8));if(k>0){const xx=lerp(180,x0+sin(t*2+i)*14,k),yy=lerp(300,[88,82,66][i]+sin(t*3+i)*7,k);bird(xx,yy,k*1.05,t+i,q,i==1?-1:1)}});
 }}
// ───── 6: жеке сабақ
function s6(t){c.fillStyle=LG(0,0,0,H,[0,'#FFF1E0'],[1,'#FFD9C9']);c.fillRect(0,0,W,H);rays(180,420,t,'#ffffff55');
 const g=pop(t,28.42,.45),K=316/358;title('Өз тақырыбыңызға!',180,54,19,pop(t,28.7),{bg:CORAL,f:'#fff',r:-.02});
 G(()=>{sh(14,6,'#C2410C44',()=>R(-158,-334*K/2,316,334*K,18,'#fff'));c.save();const p=new Path2D();p.roundRect(-158,-334*K/2,316,334*K,18);c.clip(p);c.drawImage(IM.s0,16*2.5,583*2.5,358*2.5,334*2.5,-158,-334*K/2,316,334*K);c.restore();
  const hl=[[20,167,181,32,29.74],[20,207,131,32,30.48],[159,207,156,32,31.14]];hl.forEach(([x,y,w,h,a])=>{const k=pop(t,a,.3);if(k>0){R(x*K-158-3,y*K-334*K/2-3,w*K+6,h*K+6,9,'#FFD23F55',CORAL,3*k)}})},180,226,g);
 // сиқырлы қорап
 const by=462,close=eo(sg(t,31.95,32.2)),bump=[30.25,30.98,31.65].reduce((s,a)=>s+Math.max(0,1-Math.abs(t-a)*7),0);
 kid(48,438-Math.abs(sin(t*6))*6,1,1,t,t>31.1);kid(312,438-Math.abs(cos(t*6))*6,1,0,t,t>31.1);
 G(()=>{P('M-60 -36 L60 -36 L60 -48 L-60 -48Z','#0B5E8A');
  const fall=(a,f)=>{const k=sg(t,a,a+.55);if(k>0&&k<1)f(lerp(-120,-26,ei(k))-sin(k*PI)*14,lerp(1.2,.6,k),k)};
  fall(29.76,(y,s,k)=>doc(0,y,s,k*.6-.3,0,'КОНСПЕКТ'));fall(30.5,(y,s,k)=>{pic(-14,y,s,-.3+k*.3,2);pic(14,y-6,s,.3,1)});fall(31.16,(y,s)=>G(()=>T('🎵',0,0,46,INK),0,y,s));
  R(-56,-40,112,58,7,LG(0,-40,0,18,[0,'#38BDF8'],[1,'#0369A1']));R(-9,-40,18,58,0,YEL);
  G(()=>{R(-63,-14,126,18,6,'#0EA5E9');R(-10,-14,20,18,0,YEL);P('M0 -14 C-34 -40 -34 -8 0 -14 C34 -40 34 -8 0 -14Z',YEL,'#D99A00',2)},lerp(120,0,close),lerp(-90,-40,close),close>0?1:0,lerp(1,0,close))},180,by,1.05+bump*.05*sin(t*40)+.12*pop(t,32.2,.3));
 for(let i=0;i<6;i++){const k=((t-31.1)*.55+i/6)%1;if(t>31.1)T(i%2?'♪':'♫',40+i*56+sin(k*6+i)*8,430-k*110,20,`rgba(124,58,237,${sin(k*PI)})`,{b:900})}
 confetti(t,32.2,46,180,410,.7)}
// ───── 7: тыныш ұйқы
function s7(t){c.fillStyle=LG(0,0,0,H,[0,'#0E1545'],[1,'#3B3A8F']);c.fillRect(0,0,W,H);for(let i=0;i<46;i++)star(rnd(i)*360,rnd(i+30)*330,1.6+2*Math.abs(sin(t*1.6+i)),'#ffffffcc');
 moon(276,130,42,t,'cap');for(let i=0;i<3;i++)G(()=>{E(0,0,36,11,'#ffffff18');E(20,6,34,10,'#ffffff18')},(i*140+t*8)%420-20,190+i*34);
 R(-6,500,372,150,0,'#5B3A78');R(18,282,26,200,10,'#8A5A3A');E(31,280,17,17,'#A9724B');
 R(26,402,330,76,20,'#F5F0FF');G(()=>R(-54,-30,108,60,26,LG(0,-30,0,30,[0,'#fff'],[1,'#D9DDF7'])),96,392,1,-.1);
 const br=sin(t*2.2)*4;teacher(118,398,1.12,{t,mood:'sleep',noBody:true,rot:-.62,tilt:.03});
 P(`M132 ${398-br} C190 ${352-br*2} 300 ${366-br*2} 366 ${392-br} L366 486 L104 486 C100 446 110 416 132 ${398-br}Z`,LG(120,360,300,490,[0,'#22B8CF'],[1,'#0B7285']));P(`M132 ${398-br} C108 420 100 450 104 486`,null,'#E6FCFF',13);
 for(let i=0;i<5;i++)horn(170+i*42,434-br*.7+(i%2)*14,.92,'#FFE48A');
 R(10,474,350,20,7,'#8A5A3A');owl(326,352-br*1.4,.9,t,'sleep');
 for(let i=0;i<3;i++){const k=(t*.4+i/3)%1;T('Z',130+k*46,300-k*90,14+k*18,`rgba(255,255,255,${sin(k*PI)})`,{b:900})}
 title('Тәтті ұйқы ❤',124,64,18,pop(t,33.75),{bg:'#fff',r:-.03})}
// ───── 8: шақыру
function s8(t){day(t);rays(180,250,t,'#ffffff40');sun(58,92,27,t);hills(540);
 const j=t<36.9?Math.abs(sin((t-36.1)*7))*14:0;
 title('Дәл қазір сайтқа кіріңіз!',188,56,17,pop(t,36.1),{bg:CORAL,f:'#fff',r:-.02});
 phone(244,lerp(700,258,back(sg(t,36.0,36.5))),168,.06+sin(t*2)*.012,vh=>site(t<37.8?'s0':'a',t<37.8?lerp(0,980,io(sg(t,36.6,37.5))):1430,vh),{h:470});
 teacher(88,356-j,1.2,{long:1,t,mood:'joy',tilt:-.06+sin(t*3)*.03,hL:[-34,66],hR:[58,-10+sin(t*8)*4],eR:[70,46],point:1});
 const k=pop(t,36.65,.45),pu=1+.035*sin(t*7),pr=Math.max(0,1-Math.abs(t-38.7)*8);
 G(()=>{sh(14,6,'#0369A177',()=>R(-150,-31,300,62,31,LG(-150,0,150,0,[0,'#0284C7'],[1,'#14B8A6'])));R(-150,-31,300,62,31,null,'#fff',3.5);c.save();const p=new Path2D();p.roundRect(-150,-31,300,62,31);c.clip(p);const gx=((t*.55)%1)*460-230;P(`M${gx} -31 L${gx+26} -31 L${gx-4} 31 L${gx-30} 31Z`,'#ffffff44');c.restore();T('Сілтеме профильде',0,1,24,'#fff',{b:900})},180,432,k*pu*(1-pr*.07));
 if(t>37.3)hand(lerp(380,322,eo(sg(t,37.3,38))),lerp(560,450,eo(sg(t,37.3,38)))+sin(t*5)*3,1,pr);
 if(t>38.7){const q=sg(t,38.7,39.3);G(()=>R(-150,-31,300,62,31,null,`rgba(2,132,199,${1-q})`,4),180,432,1+q*.22)}
 confetti(t,38.72,90,180,380,1.2);
 if(t>39.25)title('Көркем көзқарас',180,506,21,pop(t,39.25),{bg:'#fff',f:BLUE})}

// ───── субтитр: [сөз,уақыт]; жеке массив = бір экран
const CAP=[[['Ашық',.05],['сабақ',.56],['десе...',.96]],[['тағы да',1.4],['таңды',2.3],['көзбен',2.7],['атырмақсыз',3.06],['ба?',3.76]],[['Бұрын',4.55],['конспект,',5.04]],[['көрнекілік,',5.58],['видео',6.35],['іздеп...',6.8]],[['түнімен',7.5],['сарсылатынсыз.',7.98]],
[['Енді',9.55],['дайындыққа',10.02]],[['сағаттап',10.75],['уақыт',11.3],['кетпейді.',11.7]],[['Бәрі',12.5],['«Көркем',12.95],['көзқарас»',13.44]],[['онлайн',13.95],['каталогында!',14.44]],
[['Ашық',15.7],['сабақ,',16.2]],[['ертеңгілік,',16.85]],[['қоштасу,',17.75]],[['ойын,',18.6]],[['ертегі,',19.25]],[['көрнекілік...',19.95]],[['ТҮГЕЛ',20.7],['бір',21.25],['жерде!',21.6]],
[['Тақырыбы',22.8],['мен',23.25],['тобына',23.42],['қарай',23.8],['іздеп,',24.1]],[['жасанды',24.55],['интеллект',25.15],['видеосы',25.7],['бар',26.15]],[['сабақты',26.42],['лезде',26.95],['табасыз.',27.55]],
[['Өз',28.5],['тақырыбыңызға да',28.82]],[['конспект,',29.72],['көрнекілік,',30.45],['әнімен',31.12]],[['жеке',31.68],['сабақ',32.0],['жасата',32.3],['аласыз.',32.65]],
[['Түн',33.65],['ұйқыңызды',34.15],['босқа',34.72],['қимаңыз!',35.15]],[['Дәл',36.05],['қазір',36.32],['сайтқа',36.68],['кіріп,',37.15]],[['керек',37.55],['сабағыңызды',37.93],['таңдаңыз!',38.55]]];
function captions(t){let i=-1;for(let k=0;k<CAP.length;k++)if(t>=CAP[k][0][1]-.06)i=k;if(i<0)return;const g=CAP[i];const end=[8.95,15.25,22.15,28.2,33.3,35.95,39.2];for(const e of end)if(t>e&&g[0][1]<e)return;
 const z=g.length==1?30:25;c.font=`900 ${z}px MS`;const sp=z*.3;let rows=[[]],w=0;g.forEach(q=>{const m=c.measureText(q[0]).width;if(w+m>316&&rows.at(-1).length){rows.push([]);w=0}rows.at(-1).push([...q,m]);w+=m+sp});
 const y0=t>36?512:rows.length>1?520:528,k=pop(t,g[0][1]-.06,.22);let cur=0;g.forEach((q,n)=>{if(t>=q[1]-.03)cur=n});let n=0;
 G(()=>rows.forEach((r,ri)=>{const tw=r.reduce((s,q)=>s+q[2],0)+sp*(r.length-1);let x=-tw/2;const y=(ri-(rows.length-1)/2)*z*1.42;r.forEach(q=>{const on=n===cur;c.font=`900 ${z}px MS`;if(on)R(x-6,y-z*.66,q[2]+12,z*1.32,8,YEL);T(q[0],x,y+1,z,on?INK:'#fff',{b:900,al:'left',st:on?null:'#16204a',sw:7});x+=q[2]+sp;n++})}),180,y0,.75+.25*k,0,cl(k*2))}

// ───── ауысулар
const SC=[[0,s1],[9.5,s3],[15.42,s4],[22.4,s5],[28.32,s6],[33.42,s7],[35.95,s8]];
function draw(t){c.setTransform(3,0,0,3,0,0);c.globalAlpha=1;let i=0;SC.forEach((s,k)=>{if(t>=s[0])i=k});SC[i][1](t);
 for(let k=2;k<SC.length;k++){const a=SC[k][0],d=t-a;if(Math.abs(d)<.24){const q=(d+.24)/.48; // қиғаш түсті жолақтар
  [[YEL,0],[CORAL,.0],[BLUE,.0]].forEach(([col],n)=>{const x=lerp(-560,440,io(cl(q)))+ (n-1)*46;P(`M${x} -10 L${x+430} -10 L${x+350} 650 L${x-80} 650Z`,col)})}}
 captions(t)}
window.ready=(async()=>{for(const w of[800,900])for(const s of['Aa','Ая','әғқңөұүһі'])await document.fonts.load(`${w} 20px MS`,s);await Promise.all(['s0','q1','q2','q3','q4','q5','q6','g','a'].map(async n=>{const im=new Image();im.src='site/'+n+'.jpg';await im.decode();IM[n]=im}));})();

function cover(){c.setTransform(3,0,0,3,0,0);const t=1.35;c.save();c.translate(180,360);c.scale(1.12,1.12);c.translate(-180,-300);room(t,0);clock(275,140,33,3);owl(170,236,.82,t,'side');
 teacher(180,392,1.12,{t,mood:'tired',open:.5,tilt:.1,hL:[-36,-16],eL:[-72,46],hR:[42,66],ly:.5});desk(t);lamp(t);mug(52,464,t);doc(120,470,.9,-1.35,0);doc(232,476,.9,1.75,1);R(146,440,68,30,5,'#C7D2EA');R(140,466,80,6,3,'#93A3C7');E(180,455,5,5,'#fff');
 [[40,400,'d'],[322,300,'v'],[48,330,'p']].forEach(([x,y,k],i)=>k=='d'?doc(x,y,1,-.2,0,'КОНСПЕКТ'):k=='v'?vid(x,y,.95,.15):pic(x,y,1,.15,1));c.restore();
 c.fillStyle=LG(0,0,0,330,[0,'#0a0f35f5'],[.62,'#0a0f35d0'],[1,'#0a0f3500']);c.fillRect(0,0,W,330);
 T('Ашық сабаққа',180,122,38,'#fff',{b:900,st:'#0a0f35',sw:8});G(()=>{R(-128,-27,256,54,12,YEL);T('ТҮНІМЕН',0,2,46,INK,{b:900})},180,172,1,-.03);T('дайындаласыз ба?',180,224,29,'#fff',{b:900,st:'#0a0f35',sw:8})}
