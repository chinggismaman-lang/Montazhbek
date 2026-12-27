// Киіз-аппликация кейіпкерлері мен заттары. Бәрі t уақытына ғана тәуелді.
const W=1080,H=1920,cv=document.getElementById('c'),PI=Math.PI;let c=cv.getContext('2d');
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),k=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-u,3),ei=u=>u*u*u,io=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
const bk=u=>u<=0?0:u>=1?1:1+2.7*Math.pow(u-1,3)+1.7*Math.pow(u-1,2);
const sp=(t,f=3,d=5)=>t<0?0:Math.exp(-d*t)*Math.sin(t*f*2*PI);
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const S=f=>{c.save();f();c.restore()},at=(x,y,f,s=1,r=0,sy=s)=>S(()=>{c.translate(x,y);c.rotate(r);c.scale(s,sy);f()});
const pats={};
function pat(col){ if(pats[col])return pats[col];
 const q=document.createElement('canvas');q.width=q.height=256;const g=q.getContext('2d');g.fillStyle=col;g.fillRect(0,0,256,256);
 for(let i=0;i<1500;i++){const x=rnd(i)*256,y=rnd(i+.3)*256,a=rnd(i+.6)*PI*2,l=4+rnd(i+.8)*11;
  g.strokeStyle=i%2?'rgba(255,255,255,.085)':'rgba(30,10,0,.07)';g.lineWidth=.8+rnd(i+.1);
  for(const ox of[0,-256,256]){ if(x+ox<-20||x+ox>276)continue; g.beginPath();g.moveTo(x+ox,y);g.quadraticCurveTo(x+ox+Math.cos(a)*l,y+Math.sin(a)*l,x+ox+Math.cos(a+1)*l,y+Math.sin(a+1)*l);g.stroke();}}
 return pats[col]=c.createPattern(q,'repeat');}
function F(p,col,sh=6){ if(sh){S(()=>{c.translate(sh*.5,sh);c.fillStyle='rgba(45,20,10,.22)';c.fill(p)})} c.fillStyle=pat(col);c.fill(p);c.strokeStyle='rgba(50,20,10,.16)';c.lineWidth=2;c.setLineDash([]);c.stroke(p);}
const P=f=>{const p=new Path2D();f(p);return p};
const RR=(x,y,w,h,r)=>P(p=>p.roundRect(x,y,w,h,r)),EL=(x,y,a,b=a,r=0)=>P(p=>p.ellipse(x,y,a,b,r,0,2*PI));
function stitch(p,col='rgba(255,255,255,.75)',w=3.5){S(()=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.setLineDash([13,11]);c.stroke(p)})}
function rr(x,y,w,h,r,col,sh=6,st){F(RR(x,y,w,h,r),col,sh);if(st){const n=11;stitch(RR(x+n,y+n,w-2*n,h-2*n,Math.max(2,(typeof r==='number'?r:r[0])-n)),st===1?undefined:st)}}
function el(x,y,a,b,col,sh=4,r=0){F(EL(x,y,a,b,r),col,sh)}
const poly=(pts,col,sh=6)=>F(P(p=>{pts.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath()}),col,sh);
function ln(pts,col,w,sh=0){ const p=P(p=>{p.moveTo(pts[0][0],pts[0][1]);pts.slice(1).forEach(q=>q.length>2?p.quadraticCurveTo(...q):p.lineTo(...q))});
 S(()=>{c.lineCap=c.lineJoin='round';c.lineWidth=w;if(sh){c.save();c.translate(sh*.5,sh);c.strokeStyle='rgba(45,20,10,.2)';c.stroke(p);c.restore()}c.strokeStyle=col[0]=='#'?pat(col):col;c.stroke(p)})}
function tx(s,x,y,px,col,o={}){S(()=>{c.font=`${o.it?'italic ':''}${o.w||900} ${px}px ${o.f||'MS'}`;c.textAlign=o.al||'center';c.textBaseline='middle';if(o.ol){c.lineJoin='round';c.lineWidth=o.lw||px*.22;c.strokeStyle=o.ol;c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y)})}
function glow(x,y,r,col,a=1){S(()=>{c.globalAlpha=cl(a);c.globalCompositeOperation='screen';const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)})}
function shade(col,a){S(()=>{c.globalAlpha=a;c.fillStyle=col;c.fillRect(-2000,-2000,5000,6000)})}

function horn(z,col,w=9){S(()=>{c.scale(z,z);ln([[0,46],[0,-8]],col,w);for(const s of[-1,1]){ln([[0,-8],[s*4,-52,s*40,-50],[s*72,-46,s*68,-12],[s*62,16,s*36,10],[s*20,2,s*30,-16]],col,w);ln([[0,30],[s*22,30,s*30,44]],col,w)}})}
// ---------- кейіпкерлер
const SK='#f0bd94';
const KIND={
 aigul:{a:1,hair:'#33211c',top:'#d9654a',trim:'#fff1dc',leg:'#7a4a3a',shoe:'#5b2f2a'},
 salta:{a:1,hair:'#54423f',top:'#6d4a8e',trim:'#e9d9f5',leg:'#8a6250',shoe:'#2f2338'},
 madina:{a:1,hair:'#241a1e',top:'#c9a77c',trim:'#5c7f96',leg:'#3e4b63',shoe:'#4a3428'},
 arman:{a:0,hair:'#2a1c18',top:'#3f7fb5',trim:'#e8f0e0',leg:'#3f7fb5',shoe:'#c8503c'},
 zhanar:{a:1,hair:'#7a4a2c',top:'#5fa777',trim:'#fff1dc',leg:'#3f5a68',shoe:'#f0c25a'},
 k1:{as:'ayala',a:0,hair:'#5a3520',top:'#f2a33c',trim:'#fff0f3',leg:'#c96f3a',shoe:'#7a4a8e'},
 k2:{as:'arman',a:0,hair:'#4a2f1e',top:'#5c9c62',trim:'#f7e2b8',st:'#d8483f',leg:'#5c9c62',shoe:'#3f5a8e'},
 k3:{as:'ayala',a:0,hair:'#1f1614',top:'#9a78c8',trim:'#fff0f3',leg:'#9a78c8',shoe:'#d8483f'},
 k4:{as:'arman',a:0,hair:'#151010',top:'#c9553f',trim:'#dfe9f5',st:'#3f6fa8',leg:'#c9553f',shoe:'#2f3a4e'},
 q1:{as:'salta',a:1,hair:'#8d8488',top:'#35506e',trim:'#eef3f8',leg:'#8a6250',shoe:'#22303f'},
 q2:{as:'zhanar',a:1,hair:'#2a1d1a',top:'#8a3f52',trim:'#fff1dc',leg:'#5a3a42',shoe:'#3a1f28'},
 ayala:{a:0,hair:'#3a241c',top:'#ee8fa6',trim:'#fff0f3',leg:'#ee8fa6',shoe:'#fff0f3'}};
function ik(sx,sy,hx,hy,a,b,dir){let dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy)||1;const m=(a+b)*.995;if(d>m){hx=sx+dx/d*m;hy=sy+dy/d*m;d=m;dx=hx-sx;dy=hy-sy}
 const q=Math.acos(cl((a*a+d*d-b*b)/(2*a*d),-1,1)),t=Math.atan2(dy,dx)+q*dir;return[[sx,sy],[sx+Math.cos(t)*a,sy+Math.sin(t)*a],[hx,hy]]}
function person(o){const K=KIND[o.kind],kd=K.as||o.kind,ad=K.a,g=ad?{sh:-540,hd:-672,r:122,hw:72,hem:-150,hm:138,ua:135,la:128,aw:46}:{sh:-232,hd:-356,r:120,hw:50,hem:-78,hm:80,ua:72,la:68,aw:38};
 const T=o.t||0,turn=o.turn||0,br=Math.sin(T*2.6+(o.x||0))*3,r=g.r;
 at(o.x,o.y,()=>{ if(o.sit)c.translate(0,ad?128:55); c.rotate(o.lean||0); c.scale(1+(o.sq||0)*.5,1-(o.sq||0));
  if(!o.sit&&!o.noShadow)S(()=>{c.fillStyle='rgba(40,20,10,.18)';c.fill(EL(0,4,g.hm*1.15,20))});
  const hd=[ (o.hx||0)+turn*8, g.hd+br+(o.hy||0) ],tilt=o.tilt||0;
  // артқы шаш
  at(hd[0],hd[1],()=>{ if(kd=='madina')rr(-r*1.12,-r*.7,r*2.24,r*2.25,[r*.9,r*.9,50,50],K.hair,5);
   if(kd=='zhanar')rr(-r*1.13,-r*.75,r*2.26,r*1.62,[r*.9,r*.9,60,60],K.hair,5);
   if(kd=='aigul')el(-turn*34,-r*1.16,52,48,K.hair,5);
   if(kd=='salta'){el(0,-r*.86,r*.98,r*.66,K.hair,5);el(0,-r*1.3,r*.5,r*.33,K.hair,4)}
   if(kd=='ayala'&&!o.back)for(const s of[-1,1]){const w=Math.sin(T*5+s)*6;for(let i=0;i<4;i++)el(s*(r*1.05+i*5)+w*i*.4,r*.25+i*34,25-i*2,24,K.hair,3);el(s*(r*1.05+16)+w,r*.25+122,22,14,'#f2c230',3)}
  },1,tilt);
  // аяқ
  if(o.sit&&ad){for(const s of[-1,1]){el(s*(g.hm+6),g.hem+2,40,22,K.shoe,4);el(s*66,g.hem+6,60,26,K.leg,4)}}
  else if(o.sit){for(const s of[-1,1]){ln([[s*30,-80],[s*52,-108,s*74,-66]],K.leg,44,4);el(s*82,-58,34,26,K.shoe,4)}}
  else for(const s of[-1,1]){const ph=(o.walk||0)+(s>0?PI:0),w=o.walk!=null?1:0,fx=s*(ad?36:30)+w*Math.sin(ph)*(ad?58:44)*(o.dir||1),fy=-w*Math.max(0,Math.cos(ph))*(ad?36:30);
   ln([[s*(ad?34:28),g.hem-20],[fx,fy-16]],K.leg,ad?38:42,4);el(fx+(o.dir||turn)*8,fy-10,ad?40:38,ad?21:24,K.shoe,4)}
  ln([[0,g.sh+22],[0,g.hd+r*.6]],'#e0a57a',ad?58:50,0);
  // дене
  const hem=g.hem,hw=g.hw;
  F(P(p=>{p.moveTo(-hw,g.sh+8);p.quadraticCurveTo(0,g.sh-24,hw,g.sh+8);p.quadraticCurveTo(hw+16,(g.sh+hem)/2,g.hm,hem);p.quadraticCurveTo(0,hem+26,-g.hm,hem);p.quadraticCurveTo(-hw-16,(g.sh+hem)/2,-hw,g.sh+8)}),K.top,7);
  if(!o.back){
  if(kd=='aigul'){ stitch(P(p=>{p.moveTo(-g.hm+16,hem-20);p.quadraticCurveTo(0,hem+4,g.hm-16,hem-20)}),'#fff1dc',4);
    F(P(p=>{p.moveTo(-66,-395);p.lineTo(66,-395);p.lineTo(92,-215);p.quadraticCurveTo(0,-190,-92,-215);p.closePath()}),'#fff1dc',4);
    at(0,-295,()=>horn(.85,'#3b8f86',10));
    F(P(p=>{p.moveTo(-46,g.sh-6);p.lineTo(0,g.sh+46);p.lineTo(46,g.sh-6);p.quadraticCurveTo(0,g.sh-24,-46,g.sh-6)}),'#fff1dc',3)}
  if(kd=='zhanar'){F(P(p=>{p.moveTo(-50,g.sh-6);p.quadraticCurveTo(0,g.sh+50,50,g.sh-6);p.quadraticCurveTo(0,g.sh-24,-50,g.sh-6)}),K.trim,3);for(let i=0;i<9;i++)el(-70+rnd(i+3)*140,-420+rnd(i+8)*230,10,10,K.trim,0);stitch(P(p=>{p.moveTo(-g.hm+16,hem-20);p.quadraticCurveTo(0,hem+4,g.hm-16,hem-20)}),K.trim,4)}
  if(kd=='salta'){F(P(p=>{p.moveTo(-34,g.sh-10);p.lineTo(0,g.sh+130);p.lineTo(34,g.sh-10);p.closePath()}),K.trim,2);ln([[-36,g.sh-6],[0,g.sh+135]],'#4e3269',12);ln([[36,g.sh-6],[0,g.sh+135]],'#4e3269',12);for(const y of[160,205,250])el(4,g.sh+y,9,9,'#e8b04b',2);el(-48,g.sh+72,16,16,'#e8b04b',3);el(-48,g.sh+72,7,7,'#d9654a',0)}
  if(kd=='madina'){ln([[0,g.sh+20],[4,hem-4]],'#a88559',6);for(const y of[110,190,270])el(20,g.sh+y,10,10,'#7a5a3c',2);rr(-62,g.sh-22,124,48,24,K.trim,4);ln([[-60,g.sh],[84,-250]],'#7d3f33',13);rr(52,-275,120,96,18,'#96503f',5,1)}
  if(kd=='arman'){F(P(p=>{p.moveTo(-hw,g.sh+8);p.quadraticCurveTo(0,g.sh-24,hw,g.sh+8);p.lineTo(hw+8,-175);p.lineTo(-hw-8,-175);p.closePath()}),K.trim,0);for(const y of[-222,-200])ln([[-hw,y],[hw,y]],(K.st||'#6bb089'),9);rr(-34,-198,68,64,12,K.top,2,1);for(const s of[-1,1]){ln([[s*26,-190],[s*36,-236]],K.top,13);el(s*26,-186,7,7,'#fff1dc',0)}}
  if(kd=='ayala'){for(let i=0;i<7;i++)el(-46+rnd(i+5)*92,-190+rnd(i+9)*100,7,7,'#fff0f3',0);rr(-40,g.sh-12,80,26,13,K.trim,2)}}
  if(o.coat){F(P(p=>{p.moveTo(-hw-6,g.sh+4);p.quadraticCurveTo(0,g.sh-26,hw+6,g.sh+4);p.quadraticCurveTo(hw+30,-150,g.hm+6,hem-4);p.quadraticCurveTo(0,hem+18,-g.hm-6,hem-4);p.quadraticCurveTo(-hw-30,-150,-hw-6,g.sh+4)}),o.coat,5);const z=mix(hem,g.sh+14,o.zip??1);ln([[0,hem+4],[0,z]],'#f3e2c3',9);if((o.zip??1)<.97)poly([[0,z],[-26,g.sh],[26,g.sh]],K.trim,0);el(0,z,9,9,'#e8b04b',2);rr(-hw-8,g.sh-16,2*hw+16,32,16,'#fff1dc',3)}
  // бас
  const head=()=>at(hd[0],hd[1],()=>{ const f=turn*r*.3;
   if(!o.back)for(const s of[-1,1])el(s*r*.97-f*.25,14,19,24,SK,3);
   el(0,0,r,r*.98,o.back?K.hair:SK,6);
   if(o.back){ if(kd=='ayala')for(const s of[-1,1]){for(let i=0;i<4;i++)el(s*(r*.6+i*4),r*.62+i*34,25,24,K.hair,3);el(s*(r*.6+14),r*.62+120,22,14,'#f2c230',3)}; return}
   // алдыңғы шаш
   const hs={aigul:.5,zhanar:.46,salta:.52,madina:.55,arman:.5,ayala:.42}[kd];
   F(P(p=>{p.moveTo(-r*1.03,r*.12);p.bezierCurveTo(-r*1.12,-r*1.38,r*1.12,-r*1.38,r*1.03,r*.12);
     if(kd=='arman'){p.quadraticCurveTo(r*.92,-r*.35,r*.72,-r*.42);for(let i=0;i<5;i++){p.lineTo(r*(.55-i*.3)+f*.4,-r*(.36+(i%2)*.18));} p.quadraticCurveTo(-r*.92,-r*.35,-r*1.03,r*.12)}
     else if(kd=='ayala'){p.quadraticCurveTo(r*.9,-r*.4,r*.7,-r*.38);p.quadraticCurveTo(f,-r*.5,-r*.7,-r*.38);p.quadraticCurveTo(-r*.9,-r*.4,-r*1.03,r*.12)}
     else {p.quadraticCurveTo(r*.98,-r*.5,r*.3+f*.6,-r*(hs+.3));p.quadraticCurveTo(-r*.5+f*.4,-r*.74,-r*.86,-r*.32);p.quadraticCurveTo(-r,-r*.1,-r*1.03,r*.12)}}),K.hair,2);
   if(kd=='salta')ln([[r*.2,-r*.78],[r*.7,-r*.75,r*.92,-r*.2]],'#b9aeb2',10);
   if(kd=='arman'){ln([[0,-r*.98],[8,-r*1.25,30,-r*1.2]],K.hair,13)}
   // бет
   const e=o.eye??1,bl=(T*.37+(o.x||0)*.013)%1<.03&&!o.nb?.08:1,shut=o.closed||bl<1,lx=(o.look||[0,0])[0],ly=(o.look||[0,0])[1],ex=r*.4,ey=r*.08;
   for(const s of[-1,1]){S(()=>{c.globalAlpha=.38;c.fillStyle='#e5735c';c.fill(EL(f+s*r*.6,r*.42,r*.17,r*.12))});
    const h=r*.21*e*bl,x=f+s*ex*(1-Math.abs(turn)*.12);
    if(shut)ln([[x-r*.16,ey],[x,ey+r*.14,x+r*.16,ey]],'#3a2018',7);
    else{F(EL(x,ey,r*.175*(e>1.1?1.12:1),Math.max(4,h)),'#fffaf2',0);S(()=>{c.clip(EL(x,ey,r*.175*(e>1.1?1.12:1),Math.max(4,h)));const pr=r*(e>1.2?.085:.125);c.fillStyle='#2b1712';c.fill(EL(x+lx*r*.075,ey+ly*r*.09,pr,pr*1.1));c.fillStyle='#fff';c.fill(EL(x+lx*r*.075+pr*.35,ey+ly*r*.09-pr*.4,pr*.35))});
     S(()=>{c.lineCap='round';c.strokeStyle='#3a2018';c.lineWidth=5;c.beginPath();c.ellipse(x,ey,r*.18*(e>1.1?1.12:1),Math.max(4,h),0,PI*1.08,PI*1.92);c.stroke()})}
    const by=ey-r*.36-(o.br||0)*r*.12,bt=(o.bt||0)*r*.15;
    ln([[x-s*r*.17,by+bt],[x,by-r*.05,x+s*r*.19,by-bt*.8]],K.hair,kd=='salta'?13:10);
    if(kd=='salta')S(()=>{c.strokeStyle='#7d2f3c';c.lineWidth=7;c.stroke(RR(x-r*.25,ey-r*.23,r*.5,r*.46,20))});
    if(o.tear)S(()=>{const u=(T*.6+(s>0?.4:0))%1;c.globalAlpha=(1-u)*.9;c.fillStyle='#9fd4f0';c.fill(EL(x+s*10,ey+r*.22+u*r*.5,7,11))}) }
   if(kd=='salta')ln([[f-ex+r*.25,ey-4],[f+ex-r*.25,ey-4]],'#7d2f3c',6);
   ln([[f+turn*7-8,r*.3],[f+turn*9,r*.36,f+turn*7+8,r*.3]],'#cf8a66',6);
   const mc=o.m??.4,mo=o.mo||0,mx=f+turn*3,my=r*.58;
   if(mo>.06&&mc>=1.05)S(()=>{const w=r*.24,h=r*(.12+mo*.2),q=P(p=>{p.moveTo(mx-w,my-r*.05);p.quadraticCurveTo(mx,my+r*.03,mx+w,my-r*.05);p.bezierCurveTo(mx+w*.85,my+h,mx-w*.85,my+h,mx-w,my-r*.05)});c.fillStyle='#7a2a26';c.fill(q);c.clip(q);c.fillStyle='#e8776a';c.fill(EL(mx,my+h*.85,r*.15,r*.09));c.fillStyle='#fff';c.fill(EL(mx,my-r*.03,w*.75,r*.045))});
   else if(mo>.06)S(()=>{const q=EL(mx,my,r*.13+mo*r*.05,r*.03+mo*r*.16);c.fillStyle='#7a2a26';c.fill(q);c.clip(q);c.fillStyle='#e8776a';c.fill(EL(mx,my+r*.17*mo+4,r*.11,r*.08))});
   else ln([[mx-r*.18,my-mc*r*.05],[mx,my+mc*r*.16,mx+r*.18,my-mc*r*.05]],'#8a3a30',7);
   if(o.sweat)S(()=>{c.fillStyle='#8fcdea';const y=-r*.35+((T*.7)%1)*r*.5;c.beginPath();c.moveTo(r*.82,y-22);c.quadraticCurveTo(r*.82+17,y+8,r*.82,y+13);c.quadraticCurveTo(r*.82-17,y+8,r*.82,y-22);c.fill()});
  },1,tilt);
  const arm=s=>{const h=(s<0?o.L:o.R)||[s*(hw+(ad?46:34)),ad?-262:-110],q=ik(s*(hw-12),g.sh+34,h[0],h[1],g.ua,g.la,(h[1]<g.sh||Math.abs(h[0])>hw*1.9)?s:-s);
   const hold=s<0?o.holdL:o.holdR; ln([q[0],[...q[1],...q[2]]],o.coat||(kd=='arman'?K.trim:K.top),g.aw,5); if(hold)at(q[2][0],q[2][1],hold);el(q[2][0],q[2][1],g.aw*.5,g.aw*.5,SK,3);
   const fg=s<0?o.fL:o.fR; if(fg)for(let i=0;i<fg;i++){const a=-PI/2+(i-(fg-1)/2)*.38;ln([[q[2][0],q[2][1]],[q[2][0]+Math.cos(a)*52,q[2][1]+Math.sin(a)*52]],SK,17)}};
  if(o.armsUnder){arm(-1);arm(1);head()}else{head();arm(-1);arm(1)}
 },o.s||1);}

// ---------- үйшік
const DC=['#d8483f','#3f86c4','#58a65c','#ee8a3a','#f7c92e','#8a5bb0'],DP=[[-122,-160],[0,-160],[122,-160],[-122,-16],[0,-16],[122,-16]];
const door=(col,w=94,h=120)=>{const p=q=>P(p=>{const a=q;p.moveTo(-w/2+a,-a);p.lineTo(-w/2+a,-h*.6);p.quadraticCurveTo(-w/2+a,-h+a,0,-h+a);p.quadraticCurveTo(w/2-a,-h+a,w/2-a,-h*.6);p.lineTo(w/2-a,-a);p.closePath()});F(p(0),col,5);stitch(p(9),'rgba(255,255,255,.8)',3);el(w*.24,-h*.4,8,8,'#fff1dc',2);el(-w*.05,-h*.66,13,13,'rgba(255,255,255,.35)'.startsWith('r')?'#fff1dc':'',1)};
const hole=()=>{S(()=>{c.fillStyle='#8f6f52';c.beginPath();c.moveTo(-40,-3);c.lineTo(-40,-70);c.quadraticCurveTo(-40,-112,0,-112);c.quadraticCurveTo(40,-112,40,-70);c.lineTo(40,-3);c.fill()});rr(-24,-88,48,16,5,'#d9cbb5',0);rr(-24,-38,48,16,5,'#d9cbb5',0)};
const roof=()=>{F(P(p=>{p.moveTo(-250,0);p.quadraticCurveTo(-130,-60,0,-205);p.quadraticCurveTo(130,-60,250,0);p.quadraticCurveTo(0,26,-250,0)}),'#c94f3d',7);stitch(P(p=>{p.moveTo(-205,-8);p.quadraticCurveTo(0,12,205,-8)}));at(0,-72,()=>horn(.92,'#fff1dc',10))};
const wall=(x,w)=>rr(x,-310,w,310,14,'#f3e2c3',7,'#c98d5e');
function house(o={}){const n=o.n??9; if(n>0)at(0,0,()=>wall(-205,410),bk(cl(n)));
 for(let i=0;i<6;i++){const q=cl(n-1-i);if(q<=0)continue;if(i==4&&o.noY){at(...DP[4],hole);continue}
  const w=(o.wig||[])[i]||0;at(DP[i][0],DP[i][1],()=>door(DC[i]),bk(q),w);
  if((o.glue||0)>i)S(()=>{c.strokeStyle='rgba(255,246,215,.95)';c.lineWidth=9;c.lineCap='round';c.beginPath();const g=cl(o.glue-i);c.rect(DP[i][0]-49,DP[i][1]-116,98,118*g);c.stroke();c.fillStyle='rgba(255,246,215,.95)';c.fill(EL(DP[i][0]+38,DP[i][1]+4,8,8+10*g))})}
 if(n>7)at(0,-305-(1-eo(cl(n-7)))*260,roof);}
function fall(t,x0,y0,vx,vy,fl,rv,g=2300){if(t<0)return[x0,y0,0];const th=(-vy+Math.sqrt(vy*vy+2*g*Math.max(1,fl-y0)))/g;if(t<th)return[x0+vx*t,y0+vy*t+g*t*t/2,rv*t];const q=t-th,b=.36,vb=Math.sqrt(vy*vy+2*g*(fl-y0))*b,tb=2*vb/g,u=Math.min(q,tb);return[x0+vx*th+vx*.45*u,fl-(vb*u-g*u*u/2),rv*th+rv*.4*u]}

// ---------- 2–5 бөлімдердің заттары
const chair=(x,y,s=1,col='#d99a62')=>at(x,y,()=>{rr(-62,-215,124,90,20,col,5,1);for(const q of[-1,1]){rr(q*52-8,-130,16,130,6,'#b5774a',3)}rr(-72,-112,144,26,10,col,5)},s);
const seated=(kind,x,y,s,o={})=>{chair(x,y,s,o.cc);person({kind,x,y:y-88*s+(o.dy||0),s:s*.98,sit:1,noShadow:1,L:[-34,-108],R:[34,-108],...o})};
const paper=()=>{rr(-62,-86,124,164,6,'#fffaf0',6);for(let i=0;i<5;i++)ln([[-42,-46+i*24],[i%2?20:40,-46+i*24]],'#b9aa9a',6);el(34,56,17,17,'rgba(63,111,168,.75)'.length?'#6f97c8':'',0);tx('ЖОСПАР',0,-68,20,'#d9654a')};
const box=(o=0,full=1)=>{if(full)for(let i=0;i<7;i++)at(-90+i*30,-118-(i%3)*16-(o>.5?14:0),()=>door(DC[(i*2+1)%6],58,74),1,-.4+i*.15);rr(-130,-120,260,120,16,'#3f86c4',7,1);tx('КИІЗ',0,-58,40,'#fff1dc');at(0,-128,()=>rr(-138,-16,276,32,12,'#2f6ca4',5),1,0);};
function boxLid(o){at(-130*o,-128-120*o,()=>rr(-138,-16,276,32,12,'#2f6ca4',5),1,-1.1*o)}
const boxOpen=(o)=>{if(o>.02)for(let i=0;i<7;i++)at(-90+i*30,-60-70*o-(i%3)*16,()=>door(DC[(i*2+1)%6],58,74),1,-.4+i*.15);rr(-130,-120,260,120,16,'#3f86c4',7,1);tx('КИІЗ',0,-58,40,'#fff1dc');boxLid(o)};
function clock(x,y,s,h,m){at(x,y,()=>{el(0,0,118,118,'#c98d5e',8);el(0,0,98,98,'#fffaf0',0);for(let i=0;i<12;i++)at(0,0,()=>rr(-4,-90,8,i%3?12:20,3,'#3b2a24',0),1,i*PI/6);at(0,0,()=>rr(-7,-52,14,62,7,'#3b2a24',2),1,(h+m/60)*PI/6);at(0,0,()=>rr(-5,-80,10,90,5,'#d8483f',2),1,m*PI/30);el(0,0,11,11,'#3b2a24',0)},s)}
const stamp=(txt,q,y=1290,x=540)=>{if(q>0)at(x,y,()=>{c.font='900 44px MS';const w=c.measureText(txt).width+76;rr(-w/2,-42,w,84,42,'#3b2a24',6);tx(txt,0,2,44,'#ffd23f')},Math.max(.001,bk(cl(q))))};
function heartS(x,y,s,col='#e5575c'){at(x,y,()=>F(P(p=>{p.moveTo(0,30);p.bezierCurveTo(-52,-6,-30,-44,0,-18);p.bezierCurveTo(30,-44,52,-6,0,30)}),col,3),s)}
function msg(y,name,lines,q,col='#fffaf0',nc='#3b8f86'){if(q<=0)return;const h=lines.length*46+74;at(-262,y,()=>{rr(-14,0,550,h,26,col,5);tx(name,18,32,28,nc,{al:'left'});lines.forEach((l,i)=>tx(l,18,78+i*46,33,'#33211c',{al:'left',w:800}))},Math.max(.001,bk(cl(q))))}
function phone(f){rr(-322,-600,644,1200,74,'#2b2330',14);S(()=>{const p=RR(-292,-568,584,1136,50);c.fillStyle=pat('#dfeee6');c.fill(p);c.clip(p);S(f);c.fillStyle=pat('#3b8f86');c.fillRect(-292,-568,584,132);tx(phone.a||'Балапан',-250,-520,40,'#fff',{al:'left'});tx(phone.b||'Ата-аналар чаты',-250,-474,27,'#d5f0e8',{al:'left',w:800})})}
function office(T){wallbg('#d8cfe6','#cbbfde');floor(1190,'#b98f6a');rr(-80,330,330,420,14,'#c98d5e',7);for(let r=0;r<3;r++)for(let i=0;i<7;i++)rr(-58+i*43,350+r*132,34,104,5,DC[(i+r*2)%6],2);clock(880,420,.95,1,20);rr(560,560,0,0,0,'#fff',0)}
const laptop=(pl)=>{rr(-190,-250,380,240,16,'#3b3a48',6);rr(-172,-234,344,204,8,'#cfe6df',0);at(0,-60,()=>{for(let i=0;i<4;i++)el(-110+i*74,0,24,24,SK,0)});if(pl)S(()=>{c.fillStyle='rgba(30,20,40,.45)';c.fill(RR(-172,-234,344,204,8));rr(-34,-172,22,76,6,'#fff',0);rr(12,-172,22,76,6,'#fff',0)});rr(-220,-14,440,24,10,'#5a5868',5)};
// ---------- 3–5 бөлімдердің заттары
const bag=(o=0)=>{ln([[-62,-120],[-50,-230,0,-232],[50,-230,62,-120]],'#7d3f33',14,3);rr(-95,-130,190,150,26,'#96503f',6,1);if(o)F(EL(0,-126,88,20),'#4a231c',0);el(0,-60,15,15,'#e8b04b',2)};
const bunny=()=>{for(const s of[-1,1])el(s*13,-74,10,30,'#f6efe6',3,s*.15);el(0,-34,28,27,'#f6efe6',3);el(0,14,24,30,'#f6efe6',3);for(const s of[-1,1])el(s*10,-37,4,5,'#2b1712',0);el(0,-26,5,4,'#e5735c',0)};
function plan(q=1,ticks=0){rr(-210,-290,420,580,14,'#fffaf0',10);tx('БАЙҚАУ ЖОСПАРЫ',0,-235,36,'#d9654a');['Түстерді ажырату','Санау','Сөйлеу, сөздік','Достық, бірлік'].forEach((l,i)=>{rr(-180,-180+i*82,46,46,8,'#f0e4d0',0);tx(l,-118,-156+i*82,29,'#3b2a24',{al:'left',w:800});if(ticks>i)at(-157,-157+i*82,()=>ln([[-16,0],[-4,14],[24,-24]],'#58a65c',12),Math.max(.001,bk(cl(ticks-i))))});S(()=>{c.translate(110,215);c.rotate(-.2);c.strokeStyle='#4f7fc0';c.lineWidth=7;c.beginPath();c.arc(0,0,56,0,7);c.stroke();tx('БЕКІТІЛДІ',0,2,15,'#4f7fc0')})}
const gate=(x,y,s=1,col=DC[4],q=1,cc)=>at(x,y,()=>{chair(-112,0,.78,cc);chair(112,0,.78,cc);if(q>0)at(0,-8-(1-eo(cl(q)))*260,()=>door(col,120,165))},s);
function street(T,off=0){S(()=>{const g=c.createLinearGradient(0,-200,0,1100);g.addColorStop(0,'#7f9ccb');g.addColorStop(.6,'#f3b98a');g.addColorStop(1,'#ffdca0');c.fillStyle=g;c.fillRect(-900,-700,2900,2700)});el(850,640,90,90,'#ffe28a',0);
 for(let i=-3;i<9;i++){const x=((i*260-off*.5)%3120+3120)%3120-800,h=360+rnd(i+20)*330;rr(x,1130-h,235,h+60,10,['#c98a6e','#a98bb0','#8fa3c4','#d9a26a'][(i+8)%4],5);for(let a=0;a<3;a++)for(let b=0;b<Math.floor(h/110);b++)rr(x+26+a*66,1160-h+b*105,42,56,6,rnd(i*7+a+b*3)>.4?'#ffe9a8':'#6d6a86',0)}
 S(()=>{c.fillStyle=pat('#8b8496');c.fillRect(-900,1170,2900,1700)});rr(-900,1150,2900,34,0,'#d9d2c4',4);for(let i=-2;i<9;i++)rr(((i*300-off)%2700+2700)%2700-700,1560,170,20,8,'#f3e2c3',0)}
function stop(x){rr(x-250,470,500,34,12,'#3b8f86',7);for(const s of[-1,1])rr(x+s*225-10,500,20,680,8,'#5f6f7a',4);rr(x-215,504,430,330,6,'#cfe3e6',0);rr(x-190,1000,380,34,10,'#c98d5e',6);for(const s of[-1,1])rr(x+s*150-10,1030,20,140,5,'#5f6f7a',3);rr(x-140,395,280,72,16,'#d9654a',6);tx('АЯЛДАМА',x,433,42,'#fff')}
function gdoor(x,y,f,o={}){rr(x-215,y-900,430,900,16,'#c98d5e',9);rr(x-190,y-875,380,875,10,'#e8b27a',3,1);S(()=>{const p=RR(x-140,y-810,280,470,14);c.fillStyle='#ffe7ad';c.fill(p);c.clip(p);if(f)f();glow(x,y-580,330,'rgba(255,215,120,.55)');c.globalAlpha=.4;ln([[x-120,y-420],[x+60,y-800]],'rgba(255,255,255,.8)',26);ln([[x-60,y-400],[x+110,y-760]],'rgba(255,255,255,.7)',10)});rr(x-120,y-1000,240,72,18,'#3b8f86',6,1);tx('БАЛАПАН',x,y-963,40,'#fff');el(x+150,y-300,17,17,'#7a5a3c',4)}
function hall(T,f){wallbg('#d3e2c4','#c4d5b3');floor(1190,'#c79a72');for(let i=0;i<3;i++)rr(-330+i*230,470,170,210,10,'#fffaf0',5);for(let i=0;i<3;i++)at(-245+i*230,585,()=>[()=>heartS(0,0,1.3),()=>star(0,0,60),()=>door(DC[1],80,100)][i]());gdoor(780,1190,f)}
const gold=(a=.4)=>S(()=>{c.globalCompositeOperation='multiply';shade('#ffd98a',a)});
const say=(L,T,px=100,y0=420)=>L.forEach(([s,t,col,p],i)=>{const a=k(T,t,t+.16);if(a>0)at(540,y0+i*(p||px)*1.18,()=>tx(s,0,0,p||px,col||'#fff',{ol:'#8a4a1c',lw:22}),mix(1.6,1,eo(a)))});
const kid=(kind,x,y,o={})=>person({kind,x,y,sit:1,L:[-60,-110],R:[60,-110],...o});
function endcard(T,L,t1,x='Жалғасы бар…'){c.fillStyle='#0b0709';c.fillRect(0,0,W,H);at(540,740,()=>L.forEach(([s,t,p,y,col])=>{const a=k(T,t,t+.25);if(a>0)at(0,y,()=>tx(s,0,0,p,col||'#fff'),mix(1.5,1,eo(a)))}));c.globalAlpha=k(T,t1,t1+.3);tx(x,540,1110,64,'#e9dccb',{w:800});at(540,1310,()=>yd(1.1,Math.sin(T*2)*.06));c.globalAlpha=1}
const ttl=(a,b,n,pa=112,pb=130)=>{at(540,395,()=>{rr(-490,-150,980,300,40,'#d8483f',12,1);tx(a,0,-58,pa,'#fff',{ol:'#7d1f1c',lw:18});tx(b,0,72,pb,'#ffd23f',{ol:'#7d1f1c',lw:18})},1,-.035);part(n+'-бөлім');tx('@korkem_kozqaras',540,1690,58,'#fff',{w:800,ol:'rgba(40,20,20,.7)',lw:12})};
// ---------- бөлмелер
function win(x,y,w,h,night){rr(x-20,y-20,w+40,h+40,22,night?'#5a4a5e':'#fff6e6',8);S(()=>{c.clip(RR(x,y,w,h,10));c.fillStyle=pat(night?'#1d2a52':'#a8dcee');c.fillRect(x,y,w,h);if(night){el(x+w*.68,y+h*.3,44,44,'#fbeeb8',0);el(x+w*.68+18,y+h*.3-10,38,38,'#1d2a52',0);for(let i=0;i<12;i++)el(x+rnd(i)*w,y+rnd(i+.5)*h*.8,3+rnd(i+.7)*3,3+rnd(i+.7)*3,'#fff4cf',0)}else{el(x+w*.75,y+h*.25,42,42,'#ffd75e',0);el(x+w*.3,y+h*.4,60,24,'#ffffff',0);el(x+w*.45,y+h*.36,44,28,'#ffffff',0);el(x+w*.3,y+h*1.05,w*.5,h*.3,'#86c47e',0);el(x+w*.9,y+h*1.1,w*.45,h*.3,'#6db36d',0)}});rr(x+w/2-7,y,14,h,3,night?'#5a4a5e':'#fff6e6',2);rr(x,y+h*.5-7,w,14,3,night?'#5a4a5e':'#fff6e6',2)}
function floor(y,col='#e0ac72',ln2='rgba(120,70,30,.16)'){S(()=>{c.fillStyle=pat(col);c.fillRect(-900,y,2900,1700);c.strokeStyle=ln2;c.lineWidth=4;for(let i=1;i<7;i++){c.beginPath();c.moveTo(-900,y+i*i*16+30*i);c.lineTo(2000,y+i*i*16+30*i);c.stroke()}});rr(-900,y-26,2900,30,0,'#fff3df',4)}
function wallbg(col,dot){S(()=>{c.fillStyle=pat(col);c.fillRect(-900,-700,2900,2700)});if(dot)for(let i=0;i<13;i++)for(let j=0;j<8;j++)el(-560+i*185+(j%2)*92,120+j*145,9,9,dot,0)}
function poster(x,y,s=1,stamp=1,T=0){at(x,y,()=>{rr(-190,-230,380,460,16,'#fffaf0',8);stitch(RR(-172,-212,344,424,10),'#d9654a',5);el(0,-150,30,30,'#f7c92e',3);for(const q of[-1,1])ln([[q*8,-125],[q*24,-86]],'#d9654a',16);tx('ҮЗДІК',0,-50,58,'#3b2a24');tx('ТӘРБИЕШІ',0,6,52,'#3b2a24');
 at(0,125,()=>{rr(-150,-62,300,124,20,'#d8483f',5,1);tx((window.DAYS||3)+' КҮН',0,-14,58,'#fff');tx('ҚАЛДЫ',0,34,38,'#ffe28a')},stamp>0?mix(2.6,1,eo(stamp)):0.001,mix(-.3,-.05,eo(stamp)))},s)}
function group(T){wallbg('#f7e3bd','#efd2a0');win(-120,330,330,400);if(!group.noPoster)poster(800,600,.86);
 for(let i=0;i<16;i++)poly([[-360+i*115,205+Math.sin(i*.9)*16],[-265+i*115,205+Math.sin(i*.9+.8)*16],[-312+i*115,300+Math.sin(T*2+i)*6]],DC[i%6],4);
 floor(1150);S(()=>{});el(540,1400,640,135,'#6bb0a8',6);S(()=>{c.setLineDash([22,18]);c.strokeStyle='#fff1dc';c.lineWidth=6;c.stroke(EL(540,1400,590,112))});
 rr(-420,900,300,260,14,'#c98d5e',6);el(-340,870,44,44,DC[0]);rr(-270,820,80,80,8,DC[1],4,1);rr(1090,820,330,340,14,'#c98d5e',6);rr(1120,730,90,90,8,DC[2],4,1);el(1290,772,48,48,DC[3])}
const table=(x,y,w=560)=>{for(const s of[-1,1])rr(x+s*(w/2-60)-17,y+20,34,300,10,'#b5774a',5);rr(x-w/2,y,w,46,20,'#d99a62',8,1)};
function badge(i){el(0,0,58,58,'#fff6e6',4);if(i==0){for(let a=0;a<11;a++)at(0,4,()=>poly([[-11,-22],[11,-22],[0,-50]],'#6b4a38',0),1,-1.7+a*.34);el(0,8,30,28,'#e9c39a',0);el(0,16,7,6,'#2b1712',0)}
 else{const q=['','#8f5c3a','#cfd3da','#e8803a','#58a65c'][i];if(i==2)for(const s of[-1,1])el(s*14,-34,9,24,q,0);else for(const s of[-1,1])el(s*24,-24,13,13,q,0);el(0,4,34,32,q,0);el(0,14,8,6,'#2b1712',0)}
 for(const s of[-1,1])el(s*12,0,4.5,5.5,'#2b1712',0)}
function lockers(T,open=1){wallbg('#cfe6df','#bfdcd3');floor(1190,'#cfa277');
 const cols=['#6db3a4','#f0a35c','#7fa8d8','#e98a8a','#9cc36a'];
 for(const i of[-2,-1,1,2,0]){const x=540+i*290;if(i==0){rr(x-140,400,280,790,18,'#f0a35c',8);S(()=>{c.fillStyle=pat('#5a3a2a');c.fill(RR(x-120,420,240,750,10))});ln([[x-120,560],[x+120,560]],'#7a5238',14);
   const dw=230*open;poly([[x+135,404],[x+135+dw*.6,374],[x+135+dw*.6,1222],[x+135,1186]],'#f6b574',8);at(x+135+dw*.3,640,()=>badge(0),.95,0,.95);at(x,490,()=>badge(0),.85)}
  else{rr(x-140,400,280,790,18,cols[i+2],8,1);at(x,580,()=>badge([1,2,0,3,4][i+2]),1.1);el(x+100,820,13,13,'#fff6e6',3)}}}
function inside(T){S(()=>{c.fillStyle=pat('#6b4430');c.fillRect(-900,-700,2900,3400)});poly([[-900,-700],[330,150],[330,1500],[-900,2700]],'#8a5a3e',0);poly([[330,1500],[2000,1500],[2000,2700],[-900,2700]],'#543322',0);rr(330,330,1500,30,6,'#8a5a3e',8);
 for(const x of[620,900]){ln([[x,360],[x,420],[x+40,450,x+30,405]],'#d9cbb5',14,5)}
 F(P(p=>{p.moveTo(840,440);p.lineTo(960,440);p.quadraticCurveTo(1060,520,1080,900);p.lineTo(730,900);p.quadraticCurveTo(740,520,840,440)}),'#58a65c',10);ln([[900,450],[904,890]],'#fff1dc',7)}
function kitchen(T){wallbg('#3b3560');win(60,330,330,390,1);rr(700,190,620,240,16,'#5b4a78',8,1);rr(585,480,260,116,20,'#17132c',6);tx(window.KT||'22:30',715,540,76,(T*2%2)<1.4?'#ff7a5c':'#ff9a80');lamp(T);floor(1190,'#5a4664','rgba(0,0,0,.2)')}
function lamp(T,x=540){ln([[x,-300],[x,215]],'#1d1830',8);F(P(p=>{p.moveTo(x-36,205);p.lineTo(x+36,205);p.quadraticCurveTo(x+100,250,x+116,320);p.lineTo(x-116,320);p.quadraticCurveTo(x-100,250,x-36,205)}),'#e8b04b',6);S(()=>{c.globalCompositeOperation='screen';const g=c.createLinearGradient(0,320,0,1300);g.addColorStop(0,'rgba(255,205,120,.5)');g.addColorStop(1,'rgba(255,170,80,0)');c.fillStyle=g;c.beginPath();c.moveTo(x-110,322);c.lineTo(x+110,322);c.lineTo(x+560,1320);c.lineTo(x-560,1320);c.fill()});glow(x,360,560,'rgba(255,190,100,.55)')}
const gun=()=>{rr(-40,-26,165,58,18,'#ee8a3a',5,1);poly([[120,-12],[165,-4],[165,10],[120,18]],'#e9e2d4',3);rr(-30,20,52,110,14,'#d8483f',5);ln([[30,34],[46,62,22,72]],'#5b2f2a',9);ln([[-40,2],[-85,2]],'#fff6dc',16)};
const doll=()=>{el(0,-66,26,26,'#fff6e6',3);poly([[-14,-42],[14,-42],[40,40],[-40,40]],'#9ad0e8',3);ln([[-38,-14],[38,-14]],'#fff6e6',10);for(const s of[-1,1]){ln([[s*14,40],[s*14,66]],'#fff6e6',10);el(s*9,-68,3,4,'#2b1712',0)}ln([[-8,-58],[0,-52,8,-58]],'#d8483f',3)};
const folder=()=>{at(0,-60,()=>{rr(-88,-70,176,150,10,'#b8324a',6,1);rr(-50,-40,100,40,6,'#fff6e6',2);tx('ТЕКСЕРУ',0,-19,18,'#b8324a')},1,-.08)};
const cup=()=>{for(const s of[-1,1])ln([[s*70,-250],[s*150,-250,s*110,-170],[s*90,-140,s*50,-140]],'#e0a92a',18,4);F(P(p=>{p.moveTo(-90,-280);p.lineTo(90,-280);p.quadraticCurveTo(80,-110,0,-100);p.quadraticCurveTo(-80,-110,-90,-280)}),'#f7c92e',7);rr(-14,-110,28,60,4,'#e0a92a',4);rr(-70,-56,140,56,12,'#7a4a3a',6);tx('1',0,-200,84,'#fff6dc')};
function cal(x,y,s,txt,sub,r=0,col='#d8483f'){at(x,y,()=>{rr(-170,-180,340,360,22,'#fffaf0',9);rr(-170,-180,340,96,[22,22,0,0],col,0);for(const q of[-1,1])rr(q*90-9,-208,18,56,9,'#6b5a55',3);tx(sub,0,-130,42,'#fff');tx(txt,0,40,txt.length>3?82:150,'#3b2a24')},s,r)}
function bubble(x,y,lines,tx0,ty0,q,o={}){if(q<=0)return;const px=o.px||54,lh=px*1.22;c.font=`800 ${px}px MS`;const w=Math.max(...lines.map(l=>c.measureText(l).width))+90,h=lines.length*lh+62,u=bk(cl(q));
 at(x+(tx0-x)*(1-u)*.6,y+(ty0-y)*(1-u)*.6,()=>{const p=P(p=>{p.roundRect(-w/2,-h/2,w,h,44)}),dx=tx0-x,dy=ty0-y,tl=P(p=>{const bx=cl(dx*.45,-w/2+90,w/2-90);p.moveTo(bx-34,h/2-12);p.lineTo(dx,dy);p.lineTo(bx+34,h/2-12);p.closePath()});F(tl,'#fffdf6',7);F(p,'#fffdf6',7);c.fillStyle=pat('#fffdf6');c.fill(tl);
  lines.forEach((l,i)=>tx(l,0,(i-(lines.length-1)/2)*lh+2,px,o.hot===i?'#d8483f':'#33211c',{w:o.hot===i?900:800}))},Math.max(.001,u),Math.sin(q*3)*.006)}
function tag(name,sub,x,y,q){if(q<=0)return;const u=bk(cl(q));at(x,y,()=>{c.font='900 46px MS';const w=Math.max(c.measureText(name).width,sub.length*17)+70;rr(-w/2,-54,w,112,22,'#d9654a',7,1);tx(name,0,-18,46,'#fff');tx(sub,0,28,28,'#ffe9c9',{w:800})},Math.max(.001,u),-.045+sp(q*.5,2,4)*.05)}
const speed=(T,a,col='rgba(255,255,255,.75)')=>S(()=>{c.globalAlpha=a;c.strokeStyle=col;c.lineCap='round';for(let i=0;i<20;i++){const y=280+rnd(i)*1000,l=150+rnd(i+.4)*330,x=((rnd(i+.7)*1800+T*2900*(1+rnd(i)))%1900)-400;c.lineWidth=4+rnd(i+.2)*8;c.beginPath();c.moveTo(W-x,y);c.lineTo(W-x+l,y);c.stroke()}});
const burst=(x,y,q,n=16,R=420,col='#fff6dc')=>{if(q<=0||q>=1)return;S(()=>{c.globalAlpha=1-q;c.strokeStyle=col;c.lineCap='round';for(let i=0;i<n;i++){const a=i/n*2*PI+rnd(i)*.2,r1=mix(80,R,eo(q)),r2=r1+(1-q)*150;c.lineWidth=14*(1-q)+2;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke()}})};
const dust=(x,y,q,n=9)=>{if(q<=0||q>=1)return;S(()=>{c.globalAlpha=.8*(1-q);for(let i=0;i<n;i++){const a=PI+rnd(i)*PI,d=eo(q)*(90+rnd(i+.4)*230);c.fillStyle='#fff3df';c.fill(EL(x+Math.cos(a)*d*1.3,y+Math.sin(a)*d*.5,18+q*46*rnd(i+.8)+8))}})};
