const C=document.getElementById('c'),X=C.getContext('2d'),W=1080,H=1920,INK='#1B1033',PI=Math.PI,TAU=PI*2;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),inn=k=>k*k*k;
const back=k=>k<=0?0:1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2),pop=(t,a,d=.32)=>back(P(t,a,a+d));
const S=Math.sin,rnd=i=>{const x=S(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const g=(f)=>{X.save();f();X.restore()};
const at=(x,y,s,r,f)=>g(()=>{X.translate(x,y);if(r)X.rotate(r);if(Array.isArray(s))X.scale(s[0],s[1]);else X.scale(s,s);f()});
const cam=(x,y,z,r,f)=>g(()=>{X.translate(W/2,960);X.rotate(r||0);X.scale(z,z);X.translate(-x,-y);f()});
function fs(fill,lw=9,st=INK){if(fill){X.fillStyle=fill;X.fill()}if(lw){X.lineWidth=lw;X.strokeStyle=st;X.lineJoin=X.lineCap='round';X.stroke()}}
const rr=(x,y,w,h,r,fill,lw,st)=>{X.beginPath();X.roundRect(x,y,w,h,r);fs(fill,lw,st)};
const el=(x,y,a,b,fill,lw,st,r=0)=>{X.beginPath();X.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,0,TAU);fs(fill,lw,st)};
const poly=(p,fill,lw,st,close=true)=>{X.beginPath();p.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));if(close)X.closePath();fs(fill,lw,st)};
const path=(d,fill,lw,st)=>{const p=new Path2D(d);X.lineJoin=X.lineCap='round';if(fill){X.fillStyle=fill;X.fill(p)}if(lw){X.lineWidth=lw;X.strokeStyle=st||INK;X.stroke(p)}};
const lin=(x0,y0,x1,y1,...c)=>{const q=X.createLinearGradient(x0,y0,x1,y1);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
const rad=(x,y,r,...c)=>{const q=X.createRadialGradient(x,y,0,x,y,r);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));return q};
const bg=f=>{X.fillStyle=f;X.fillRect(-1500,-1500,W+3000,H+3000)};
const glow=(x,y,r,c,a=1)=>g(()=>{X.globalAlpha*=a;X.globalCompositeOperation='lighter';X.fillStyle=rad(x,y,r,c,'rgba(0,0,0,0)');X.fillRect(x-r,y-r,2*r,2*r)});
function T(s,x,y,sz,fill='#fff',lw=0,st=INK,al='center',w=900){X.font=`${w} ${sz}px M`;X.textAlign=al;X.textBaseline='middle';X.lineJoin='round';if(lw){X.lineWidth=lw;X.strokeStyle=st;X.strokeText(s,x,y)}X.fillStyle=fill;X.fillText(s,x,y)}
function rays(x,y,n,r,rot,c,a=1){g(()=>{X.globalAlpha*=a;X.translate(x,y);X.rotate(rot);X.fillStyle=c;for(let i=0;i<n;i++){X.beginPath();X.moveTo(0,0);X.arc(0,0,r,i*TAU/n,(i+.5)*TAU/n);X.fill()}})}
function limb(pts,w,c){const d=()=>{X.beginPath();pts.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p))};X.lineJoin=X.lineCap='round';d();X.lineWidth=w+16;X.strokeStyle=INK;X.stroke();d();X.lineWidth=w;X.strokeStyle=c;X.stroke()}
const ang=(x,y,a,l)=>[x+S(a)*l,y+Math.cos(a)*l];
const star4=(x,y,r,c='#fff',rot=0)=>at(x,y,r,rot,()=>{X.beginPath();X.moveTo(0,-1);X.quadraticCurveTo(.1,-.1,1,0);X.quadraticCurveTo(.1,.1,0,1);X.quadraticCurveTo(-.1,.1,-1,0);X.quadraticCurveTo(-.1,-.1,0,-1);X.fillStyle=c;X.fill()});
function stars(t,n=70,seed=0,sp=0){for(let i=0;i<n;i++){const x=rnd(i+seed)*1300-110,y=(rnd(i*3+seed)*2100+t*sp*(.4+rnd(i)))%2100-90;X.globalAlpha=.35+.65*Math.abs(S(t*2+i));el(x,y,2+rnd(i*7)*4,2+rnd(i*7)*4,'#fff',0);X.globalAlpha=1}}
function warp(t,n=90,c='#fff'){for(let i=0;i<n;i++){const a=rnd(i)*TAU,k=(rnd(i*5)+t*1.3)%1,r=60+k*k*1300,l=k*k*220;X.globalAlpha=k;X.beginPath();X.moveTo(540+Math.cos(a)*r,900+S(a)*r);X.lineTo(540+Math.cos(a)*(r+l),900+S(a)*(r+l));fs(null,3+k*6,c);X.globalAlpha=1}}

/* ---------- бас ---------- */
const SK='#F7B98B',SK2='#E8976A',HAIR='#2B1B4D';
function head(o={}){const {eye='open',mouth='smile',lx=0,ly=0,brow=0,wild=0,t=0,pupil=1,blink=0,cheek=1,lid=0,tear=0}=o;
 // шаш (артқы)
 const sp=[[-165,-20],[-215,-90],[-168,-105],[-205,-185],[-125,-170],[-120,-250],[-50,-200],[10,-275],[45,-200],[130,-245],[125,-165],[205,-170],[165,-95],[215,-60],[165,-10]];
 const ex=1+wild*.33;
 if(!o.nolid)poly(sp.map((p,i)=>i%2?[p[0]*ex+(wild?S(t*9+i)*6:0),p[1]*ex]:p),HAIR);
 // құлақ
 el(-158,25,30,38,SK);el(158,25,30,38,SK);el(-160,27,12,18,SK2,0);el(160,27,12,18,SK2,0);
 path('M-155,-60 C-165,60 -140,170 0,178 C140,170 165,60 155,-60 C150,-165 -150,-165 -155,-60 Z',SK,10);
 g(()=>{X.beginPath();X.ellipse(0,146,78,20,0,0,TAU);X.globalAlpha=.25;X.fillStyle=SK2;X.fill()});
 // кекіл
 if(!o.nolid){path(wild?'M-160,-50 C-150,-190 150,-190 160,-50 L120,-75 L95,-20 L55,-85 L20,-5 L-25,-88 L-70,-15 L-100,-80 Z':'M-160,-45 C-160,-190 160,-190 160,-45 C120,-80 100,-95 60,-98 L30,-55 L-10,-100 L-55,-50 L-90,-92 C-120,-85 -140,-70 -160,-45 Z',HAIR,8);
 path('M-90,-140 C-50,-165 20,-168 60,-150',null,8,'#5B3E93');}
 if(cheek){g(()=>{X.globalAlpha=.45;el(-98,75,30,18,'#FF6F7D',0);el(98,75,30,18,'#FF6F7D',0)})}
 for(const s of[-1,1]){const ex=s*66,ey=10;
  if(eye=='closed'||blink>.6){X.beginPath();X.arc(ex,ey-8,36,.15*PI,.85*PI);fs(null,11)}
  else if(eye=='happy'){X.beginPath();X.arc(ex,ey+22,34,1.15*PI,1.85*PI);fs(null,12)}
  else{const R=eye=='wide'?56:eye=='swollen'?44:47,Ry=R*(1-blink);
   g(()=>{X.beginPath();X.ellipse(ex,ey,R,Ry+3,0,0,TAU);fs(eye=='swollen'?'#FFE1DC':'#fff',9);X.clip();
    if(eye=='swollen')for(let i=0;i<5;i++){X.beginPath();X.moveTo(ex+Math.cos(i*1.25)*46,ey+S(i*1.25)*46);X.lineTo(ex+Math.cos(i*1.25+.2)*24,ey+S(i*1.25+.2)*24);fs(null,3,'#E0455A')}
    const r=24*pupil;el(ex+lx*20,ey+ly*20,r,r,'#1B1033',0);el(ex+lx*20-r*.35,ey+ly*20-r*.4,r*.35,r*.35,'#fff',0);
    const L=eye=='swollen'?.55:eye=='sleepy'?.6:lid;if(L){X.fillStyle=eye=='swollen'?'#E58A7C':SK2;X.fillRect(ex-70,ey-R-20,140,20+R*2*L);X.beginPath();X.moveTo(ex-70,ey-R+R*2*L);X.lineTo(ex+70,ey-R+R*2*L);fs(null,8)}});
   X.beginPath();X.ellipse(ex,ey,R,Ry+3,0,0,TAU);fs(null,9);
   if(eye=='swollen'||eye=='sleepy'){X.beginPath();X.arc(ex,ey+14,R+4,.2*PI,.8*PI);fs(null,8,'#B5607A')}}
  g(()=>{X.translate(ex,ey-(eye=='wide'?82:68));X.rotate(s*brow);X.beginPath();X.moveTo(-34,4);X.quadraticCurveTo(0,-14,34,4);fs(null,15,HAIR)})}
 path('M-6,44 C-22,72 8,80 18,68',null,8,'#B85F3F');
 const my=112;
 if(mouth=='smile'){X.beginPath();X.arc(0,my-26,46,.15*PI,.85*PI);fs(null,11)}
 if(mouth=='smirk')path(`M-40,${my} C-10,${my+22} 35,${my+10} 55,${my-20}`,null,11);
 if(mouth=='grin'){path(`M-62,${my-14} C-40,${my-6} 40,${my-6} 62,${my-14} C55,${my+48} -55,${my+48} -62,${my-14} Z`,'#fff',9);path(`M-58,${my+8} L58,${my+8}`,null,4,'#C9C4DD');for(const x of[-30,0,30])path(`M${x},${my-8} L${x},${my+30}`,null,4,'#C9C4DD')}
 if(mouth=='open'){path(`M-48,${my-12} C-30,${my-20} 30,${my-20} 48,${my-12} C52,${my+60} -52,${my+60} -48,${my-12} Z`,'#6B1836',9);el(0,my+30,26,13,'#FF6F7D',0)}
 if(mouth=='o')el(0,my+8,17,22,'#6B1836',9);
 if(mouth=='sad'){X.beginPath();X.arc(0,my+42,44,1.2*PI,1.8*PI);fs(null,11);path(`M-22,${my+22} C-10,${my+34} 10,${my+34} 22,${my+22}`,null,7,'#B85F3F')}
 if(mouth=='flat')path(`M-34,${my+6} C-15,${my-4} 15,${my+14} 34,${my+4}`,null,11);
 if(tear){const k=(tear*1)%1;path(`M${-72},${48+k*90} q-16,26 0,34 q16,-8 0,-34Z`,'#6FD3FF',5)}
}
/* ---------- адам ---------- */
function person(o){const {arms=[[-.5,-.2],[.5,.2]],legs=[[-.12,-.05],[.12,.05]],top='#3F7BFF',pants='#33305E',shoe='#FF4D5E',lean=0,h={},hs=.62,sleeve=top,hand=[]}=o;
 // origin = жамбас
 legs.forEach(([a,b],i)=>{const k=ang(i?26:-26,0,a,120),f=ang(...k,b,120);limb([[i?26:-26,0],k,f],44,pants);at(...f,1,(b)*-.6,()=>path('M-26,-14 L22,-14 C46,-10 62,4 62,24 L-28,24 Z',shoe,9))});
 g(()=>{X.rotate(lean);
  if(o.behind)o.behind();
  const arm=i=>{const [a,b]=arms[i],s=[i?74:-74,-185],k=ang(...s,a,100),f=ang(...k,b,100);limb([s,k,f],38,sleeve);el(...f,29,29,SK,8);if(hand[i])at(...f,1,0,hand[i])};
  if(o.armBack!=null)arm(o.armBack);
  path('M-84,-205 C-50,-225 50,-225 84,-205 L70,15 C40,28 -40,28 -70,15 Z',top,10);
  if(o.chest)o.chest();
  [0,1].forEach(i=>{if(i!==o.armBack)arm(i)});
  rr(-24,-240,48,40,12,SK2,8);
  at(0,-335,hs,o.hr||0,()=>head(h));});
}
/* ---------- кеңсе менеджері ---------- */
function mini(x,y,s,ph,o={}){at(x,y-Math.abs(S(ph))*18*(o.still?0:1),[s*(o.flip?-1:1),s],0,()=>{const l=o.still?.1:.9;
 limb([[-14,0],ang(-14,0,S(ph)*l,34),ang(...ang(-14,0,S(ph)*l,34),S(ph)*l-.4*l,34)],20,'#2A2F55');limb([[14,0],ang(14,0,-S(ph)*l,34),ang(...ang(14,0,-S(ph)*l,34),-S(ph)*l-.4*l,34)],20,'#2A2F55');
 const a1=o.a1??(S(ph)*1.1+.6),a2=o.a2??(-S(ph)*1.1+.6);
 limb([[-36,-72],ang(-36,-72,a2,58)],20,o.c||'#4A5BD8');
 path('M-42,-86 L42,-86 L36,6 L-36,6 Z',o.c||'#4A5BD8',8);path('M-16,-86 L0,-60 L16,-86 Z','#fff',5);path('M-8,-66 L8,-66 L13,-24 L0,-10 L-13,-24 Z','#FF4D5E',5);
 const f=ang(36,-72,a1,58);limb([[36,-72],f],20,o.c||'#4A5BD8');el(...f,13,13,SK,6);if(o.prop)at(...f,1,0,o.prop);
 el(0,-138,62,56,o.skin||'#FFD0A6',9);
 if(o.hair!==0)path('M-60,-150 C-60,-215 60,-215 60,-150 C30,-178 -20,-172 -60,-150Z',o.hc||'#5A3420',8);
 if(o.sleep){for(const q of[-22,24]){X.beginPath();X.arc(q,-140,13,.1*PI,.9*PI);fs(null,6)}el(4,-108,8,10,'#6B1836',4)}
 else{for(const q of[-22,24]){el(q,-138,17,18,'#fff',6);el(q+5,-136,7,8,INK,0)}if(o.glass)path('M-42,-138 L-52,-142 M44,-138 L54,-142 M-4,-138 L6,-138',null,6);path(o.mouth||'M-16,-108 Q4,-88 24,-108 Z','#6B1836',5)}})}
/* ---------- электронды сағат ---------- */
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
function digit(ch,x,y,w,h,c){const k=w*.17,q={a:[[k,0],[w-k,0],[w-2*k,k],[2*k,k]],d:[[k,h],[w-k,h],[w-2*k,h-k],[2*k,h-k]],g:[[k,h/2],[2*k,h/2-k/2],[w-2*k,h/2-k/2],[w-k,h/2],[w-2*k,h/2+k/2],[2*k,h/2+k/2]],
 f:[[0,k],[k,2*k],[k,h/2-k*.7],[0,h/2-k*.2]],b:[[w,k],[w-k,2*k],[w-k,h/2-k*.7],[w,h/2-k*.2]],e:[[0,h-k],[k,h-2*k],[k,h/2+k*.7],[0,h/2+k*.2]],c:[[w,h-k],[w-k,h-2*k],[w-k,h/2+k*.7],[w,h/2+k*.2]]};
 for(const s in q){X.beginPath();q[s].forEach((p,i)=>i?X.lineTo(x+p[0],y+p[1]):X.moveTo(x+p[0],y+p[1]));X.closePath();X.fillStyle=SEG[ch].includes(s)?c:'rgba(255,255,255,.05)';X.fill()}}
function clock(x,y,s,txt,o={}){const c=o.c||'#FF2B3D';at(x,y,s,o.r||0,()=>{
 if(o.bells){for(const q of[-1,1]){at(q*200,-190,1,q*.35+S((o.t||0)*70)*.12,()=>{path('M-85,30 A85,85 0 0 1 85,30 Z','#FFC629',12);el(0,-62,14,14,'#E89A00',8)})}at(0,-200,1,S((o.t||0)*60)*.5,()=>{limb([[0,20],[0,-50]],14,'#B9B3D6');el(0,-60,26,26,'#FF4D5E',9)})}
 rr(-250,125,80,45,14,'#120A26',10);rr(170,125,80,45,14,'#120A26',10);
 rr(-330,-150,660,290,60,o.body||'#3A2A6B',14);rr(-312,-138,624,40,24,'rgba(255,255,255,.14)',0);rr(-285,-108,570,205,34,'#0B0414',10);
 g(()=>{X.shadowColor=c;X.shadowBlur=45*s;const w=100,h=150,yy=-81;[-255,-135,35,155].forEach((q,i)=>digit(txt[[0,1,3,4][i]],q,yy,w,h,c));if(!o.nocolon){el(0,-35,13,13,c,0);el(0,25,13,13,c,0)}});
 })}
/* ---------- кроссовка ---------- */
function shoeShape(c1){path('M-210,60 C-215,-10 -205,-90 -190,-120 C-160,-150 -110,-140 -95,-110 C-70,-85 -45,-95 -20,-85 C40,-50 90,-15 170,0 C215,12 230,40 225,70 Z',c1,0)}
function sneaker(x,y,s,th){const c=Math.cos(th),q=S(th);at(x,y,s,-.12,()=>{for(let i=12;i>=-12;i--){g(()=>{X.translate(-q*i*6.5,0);X.scale(Math.abs(c)<.06?.06:c,1);const f=i==-12||i==12;path('M-222,62 L232,62 C240,100 220,118 180,118 L-190,118 C-225,118 -228,90 -222,62Z',f?'#fff':'#D6DAF5',f?10/Math.max(.3,Math.abs(c)):0);if(f)path('M-210,60 C-215,-10 -205,-90 -190,-120 C-160,-150 -110,-140 -95,-110 C-70,-85 -45,-95 -20,-85 C40,-50 90,-15 170,0 C215,12 230,40 225,70 Z','#FF3D6E',10/Math.max(.3,Math.abs(c)));else shoeShape('#C81F52');
  if(i==-12){path('M-120,40 C-40,40 40,10 95,-22 L70,48 C10,64 -70,66 -120,40Z','#FFE14A',7);for(let k=0;k<4;k++)path(`M${-22+k*34},${-88+k*19} l-22,40`,null,11,'#fff');path('M-205,-20 L-150,-25',null,10,'#8E1240');path('M-222,88 L232,88',null,6,'#3EE0FF')}})}})}
/* ---------- телефон ---------- */
function phone(x,y,s,r,f,o={}){at(x,y,s,r,()=>{rr(-230,-430,460,860,66,'#15102B',14);g(()=>{X.beginPath();X.roundRect(-208,-408,416,816,48);X.fillStyle=lin(0,-400,0,400,...(o.bg||['#241A5E','#4B1D7A']));X.fill();X.clip();f()});rr(-60,-392,120,28,14,'#0B0818',0)})}
function finger(x,y,s,r=0){at(x,y,s,r,()=>{path('M-46,10 C-46,-50 46,-50 46,10 L60,420 L-60,420 Z',SK,12);path('M-26,-6 C-24,-36 24,-36 26,-6 L22,16 L-22,16Z','#FFE3CF',6)})}
function puff(x,y,k,s=1){if(k<=0||k>=1)return;for(let i=0;i<9;i++){const a=i*TAU/9+rnd(i),r=(40+out(k)*170)*s;X.globalAlpha=1-k;el(x+Math.cos(a)*r,y+S(a)*r,(70*(1-k*.6))*s,(70*(1-k*.6))*s,'#fff',7);X.globalAlpha=1}}
function confetti(t,n=60){const c=['#FFD60A','#FF4D8D','#3EE0FF','#7CFF6B','#fff'];for(let i=0;i<n;i++){const y=(rnd(i*2)*1900+t*(500+rnd(i)*500))%2100-100;at(rnd(i)*1080+S(t*3+i)*40,y,[1,Math.cos(t*8+i)],i+t*3,()=>{X.fillStyle=c[i%5];X.fillRect(-13,-20,26,40)})}}
