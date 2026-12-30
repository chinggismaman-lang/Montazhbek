const W=1080,H=1920,INK='#2a2140';let c;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,p)=>a+(b-a)*p;
const eo=p=>1-Math.pow(1-cl(p),3),eio=p=>{p=cl(p);return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2};
const back=p=>{p=cl(p);const k=1.9;return 1+(k+1)*Math.pow(p-1,3)+k*Math.pow(p-1,2)};
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const S=Math.sin,PI=Math.PI;
function G(x,y,s,r,f){c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);f();c.restore()}
function fs(fill,lw=8,st=INK){if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=st;c.stroke()}}
function R(x,y,w,h,r,fill,lw=8,st){c.beginPath();c.roundRect(x,y,w,h,r);fs(fill,lw,st)}
function E(x,y,a,b,fill,lw=8,st,rot=0){c.beginPath();c.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),rot,0,PI*2);fs(fill,lw,st)}
function PL(pts,fill,lw=8,st,close=true){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(close)c.closePath();fs(fill,lw,st)}
function PA(d,fill,lw=8,st){const p=new Path2D(d);if(fill){c.fillStyle=fill;c.fill(p)}if(lw){c.lineWidth=lw;c.strokeStyle=st||INK;c.stroke(p)}}
function limb(pts,w,col){for(const [ww,cc] of [[w+14,INK],[w,col]]){c.beginPath();c.moveTo(...pts[0]);if(pts.length>2)c.quadraticCurveTo(pts[1][0],pts[1][1],pts[2][0],pts[2][1]);else c.lineTo(...pts[1]);c.lineWidth=ww;c.strokeStyle=cc;c.stroke()}}
function T(s,x,y,size,col='#fff',o={}){c.font=`${o.it?'italic 900':o.w||800} ${size}px MS`;c.textAlign=o.al||'center';c.textBaseline='middle';if(o.st){c.lineWidth=o.st;c.strokeStyle=o.sc||INK;c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y)}
function cam(z,fx,fy,r,f){c.save();c.translate(W/2,H/2);if(r)c.rotate(r);c.scale(z,z);c.translate(-fx,-fy);f();c.restore()}
function sh(x,y,a,b=a*.16){c.globalAlpha=.22;E(x,y,a,b,INK,0);c.globalAlpha=1}
function grad(a,b){const g=c.createLinearGradient(0,-300,0,H+300);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(-1500,-1500,4100,5000)}
function glow(x,y,r,col,a=.6){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(255,255,255,0)');c.globalAlpha=a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.globalAlpha=1}
function rays(x,y,col,rot,n=14,a=.35){c.globalAlpha=a;for(let i=0;i<n;i++){const q=rot+i*2*PI/n,w=PI/n/1.1;PL([[x,y],[x+2400*Math.cos(q),y+2400*S(q)],[x+2400*Math.cos(q+w),y+2400*S(q+w)]],col,0)}c.globalAlpha=1}
function speed(p,col='#fff'){c.globalAlpha=.6*(1-p*.3);for(let i=0;i<26;i++){const a=rnd(i+Math.floor(p*12)*31)*PI*2,r=620+rnd(i*7)*200;c.beginPath();c.moveTo(540+Math.cos(a)*r,960+S(a)*r*1.4);c.lineTo(540+Math.cos(a)*1500,960+S(a)*1900);c.lineWidth=6+rnd(i)*12;c.strokeStyle=col;c.stroke()}c.globalAlpha=1}
function snow(t,n=70,wind=60,col='#fff'){for(let i=0;i<n;i++){const v=150+rnd(i)*220,x=((rnd(i+50)*1500+wind*t*(1+rnd(i+9))+S(t*2+i)*20)%1500+1500)%1500-200,y=(rnd(i+90)*2100+v*t)%2100-90;c.globalAlpha=.85;E(x,y,5+rnd(i+3)*9,5+rnd(i+3)*9,col,0)}c.globalAlpha=1}
function confetti(t,n=70){const k=['#ff5a5f','#ffd23f','#3ec5ff','#4ade80','#ff8ad8'];for(let i=0;i<n;i++){const x=rnd(i)*1180-50+S(t*3+i)*30,y=(rnd(i+7)*2000+(300+rnd(i+2)*300)*t)%2000-50;G(x,y,1,t*5+i,()=>{c.fillStyle=k[i%5];c.fillRect(-12,-7,24,14)})}}
function garland(y,t,x0=-100,x1=1180){c.beginPath();c.moveTo(x0,y);const n=4,w=(x1-x0)/n;for(let i=0;i<n;i++)c.quadraticCurveTo(x0+w*(i+.5),y+110,x0+w*(i+1),y);c.lineWidth=7;c.strokeStyle='#2f6b4f';c.stroke();const k=['#ff5a5f','#ffd23f','#3ec5ff','#ff8ad8'];for(let i=0;i<n*4;i++){const q=(i%4+.5)/4,yy=y+110*2*q*(1-q)+16,x=x0+w*(Math.floor(i/4)+q),on=Math.floor(t*3+i)%2;if(on)glow(x,yy,60,k[i%4],.6);E(x,yy,13,17,k[i%4],5)}}

/* ---------- ҚОЙ ---------- */
function wool(a,b,n,fill,rot=0,lw=9){c.beginPath();for(let i=0;i<=n;i++){const q=rot+i*2*PI/n,x=a*Math.cos(q),y=b*S(q);if(!i)c.moveTo(x,y);else{const m=q-PI/n;c.quadraticCurveTo(a*1.33*Math.cos(m),b*1.33*S(m),x,y)}}c.closePath();fs(fill,lw)}
function sheepHead(o){const f='#4b3a45',bl=o.blink||0,lid=Math.max(bl,o.lid??.22),lx=o.lx||0,ly=o.ly||0,t=o.t||0;
 for(const k of[-1,1])G(k*92,-28,1,k*(.38+(o.ear||0)*.25+S(t*2.3+k)*.05),()=>{E(k*52,8,62,27,f,8);E(k*56,10,38,13,'#c98a94',0)});
 c.beginPath();c.moveTo(-96,-60);c.bezierCurveTo(-104,60,-70,140,0,142);c.bezierCurveTo(70,140,104,60,96,-60);c.bezierCurveTo(60,-110,-60,-110,-96,-60);fs(f,9);
 E(0,96,50,36,'#6a5360',0);
 G(0,-86,1,0,()=>wool(94,48,9,'#fff8ea',.2));
 for(const k of[-1,1]){const w=o.big?46:40,h=o.big?52:42;c.save();c.beginPath();c.ellipse(k*50,-4,w,h,0,0,PI*2);c.fillStyle='#fff';c.fill();c.clip();
  const pr=o.big?29:17;E(k*50+k*(o.big?0:5)+lx*17,2+ly*17,pr,pr*1.08,'#1c1526',0);E(k*50+lx*17-6,-7+ly*17,o.big?11:6,o.big?11:6,'#fff',0);if(o.big)E(k*50+10+lx*17,14,5,5,'#fff',0);
  c.fillStyle='#7a6070';c.fillRect(k*50-60,-4-h,120,2*h*lid);c.restore();E(k*50,-4,w,h,null,8);
  if(lid>.05){const yy=-4-h+2*h*lid,d=Math.sqrt(Math.max(0,1-Math.pow((yy+4)/h,2)))*w;c.beginPath();c.moveTo(k*50-d,yy);c.lineTo(k*50+d,yy);c.lineWidth=8;c.strokeStyle=INK;c.stroke()}}
 E(-17,82,6,8,INK,0);E(17,82,6,8,INK,0);
 if(o.baa){E(0,121,25,8+26*o.baa,'#8c2f45',7);E(0,121+14*o.baa,14,10*o.baa,'#ff8fa0',0)}
 else{const m=(o.chew?S(t*11)*9:0);c.beginPath();c.moveTo(-24+m,112);c.quadraticCurveTo(m,o.smile?136:122,24+m,112);c.lineWidth=7;c.strokeStyle=INK;c.stroke()}}
function tag(sw,big){G(0,0,1,sw,()=>{c.beginPath();c.moveTo(0,0);c.lineTo(0,50);c.lineWidth=7;c.strokeStyle='#c0392b';c.stroke();R(-62,48,124,84,8,'#fff3c4',7);T('1-орын',0,76,25,'#c0392b');T('Бауыржан',0,106,18,INK)})}
function sheep(o){const t=o.t||0,br=1+S(t*3)*.012;
 const leg=(x,ph)=>{const st=o.walk?S(ph)*46:0,l=o.walk?Math.max(0,Math.cos(ph))*26:0;limb([[x,-120],[x+st,-14-l]],34,'#4b3a45');R(x+st-24,-24-l,48,28,9,INK,0)};
 G(o.x,o.y,o.flip?[-o.s,o.s]:o.s,o.r||0,()=>{if(!o.nosh)sh(0,2,o.side?270:190);const w=(o.walk||0)*1;
  if(o.side){leg(-130,w);leg(-60,w+PI);leg(85,w+PI);leg(150,w);const by=o.walk?-Math.abs(S(w))*10:0;
   G(0,-250+by,[br,2-br],0,()=>{G(-235,10,1,-.3,()=>wool(58,64,7,'#f3e7d0'));wool(222,142,15,'#fff8ea');wc(222,142)});
   if(o.snow)PA('M-190 -368 Q-90 -430 0 -416 Q110 -430 190 -368 Q90 -350 0 -376 Q-90 -350 -190 -368Z','#eaf6ff',7);
   G(218,-330+by+(o.hy||0),1,(o.hr||0),()=>{if(o.tag)G(-14,120,[o.flip?-.95:.95,.95],0,()=>tag(S(t*2.6)*.12));G(0,0,o.flip?[-1,1]:1,0,()=>sheepHead({...o,lx:o.flip?-(o.lx||0):o.lx}))})}
  else{if(!o.nolegs){leg(-95,w);leg(95,w+PI)}
   G(0,-265,[br,2-br],0,()=>{wool(205,185,15,'#fff8ea');wc(205,185)});
   if(o.tag)G(0,-245,1.05,0,()=>tag(S(t*2.6)*.1));
   G(0,-385+(o.hy||0),o.hs||1.08,o.hr||0,()=>sheepHead(o));
   if(o.snow)PA('M-86 -500 Q-60 -548 0 -544 Q70 -548 88 -500 Q40 -488 0 -500 Q-40 -486 -86 -500Z','#eaf6ff',7)}})}
function wc(a,b){for(const[x,y]of[[-.5,-.3],[.05,-.55],[.5,-.2],[-.62,.3],[-.1,.1],[.42,.42],[-.2,.62]]){c.beginPath();c.arc(a*x,b*y,24,.3,PI*1.1);c.lineWidth=7;c.strokeStyle='#dccdb0';c.stroke()}}

/* ---------- АДАМДАР ---------- */
const CH={
 gul:{skin:'#ffd9bd',hair:'long',hc:'#5b2c2a',top:'#ff7f8e',pants:'#ff7f8e',shoe:'#fff',robe:1,lash:1,w:.86},
 bau:{skin:'#f3bf95',hair:'messy',hc:'#2b1c22',top:'#3f8cff',pants:'#39406b',shoe:'#fff',w:1},
 ser:{skin:'#eab587',hair:'side',hc:'#1f1a24',top:'#2fa77a',pants:'#5a4a3a',shoe:'#3a2a2a',glass:1,w:.9},
 bas:{skin:'#f0b48c',hair:'bald',hc:'#6b5b57',top:'#4a4f7c',pants:'#33375c',shoe:'#1c1526',tie:'#e5322d',must:'#6b5b57',w:1.32},
 kud:{skin:'#e0a478',hair:'takiya',hc:'#cfcfd6',top:'#8d3b4a',pants:'#3b3340',shoe:'#1c1526',must:'#e6e6ec',w:1.12},
 kor:{skin:'#eab58c',hair:'ush',hc:'#7a4a2b',top:'#6b7f3a',pants:'#3a3f55',shoe:'#5a3a22',stub:1,w:1.05,coat:1},
 bala:{skin:'#ffd2ac',hair:'boy',hc:'#2b1c22',top:'#ffc233',pants:'#3f6fbf',shoe:'#ff5a5f',w:.9},
 kur:{skin:'#f1bb92',hair:'hood',hc:'#1f7fd6',top:'#1f7fd6',pants:'#2f3658',shoe:'#1c1526',w:1,coat:1,hand:'#ff6b62',nose:'#ff7a6b',scarf:'#ffd23f'},
 a1:{skin:'#f3bf95',hair:'long',hc:'#2b1c22',top:'#b07cff',pants:'#444',shoe:'#222',w:.9,lash:1},a2:{skin:'#e0a478',hair:'side',hc:'#47291c',top:'#ff9d4a',pants:'#444',shoe:'#222',w:1}};
function face(k,o){const lx=o.lx||0,ly=o.ly||0,ox=lx*30,oy=ly*16,t=o.t||0,skin=o.pale?'#dfe6dc':k.skin;
 if(k.hair=='long')PA('M-140 -40 C-170 -190 170 -190 140 -40 L158 120 C120 160 -120 160 -158 120Z',k.hc);
 if(k.hair=='hood')E(0,-4,164,166,k.hc,9);
 if(!o.back&&k.hair!='hood')for(const s of[-1,1])E(s*124-ox*.4,8,24,32,skin,8);
 E(0,0,124,136,o.back?k.hc:skin,9);
 if(o.back){if(k.hair=='bald'){E(0,-40,100,86,skin,0)}if(k.hair=='takiya')PA('M-126 -44 Q0 -10 126 -44 L104 -132 Q0 -170 -104 -132Z','#1f6b5a');return}
 c.save();c.translate(ox,oy);
 if(k.stub){c.globalAlpha=.18;E(0,72,88,52,INK,0);c.globalAlpha=1}
 E(-74,46,24,15,k.nose||'#ff8f86',0);E(74,46,24,15,k.nose||'#ff8f86',0);
 const lid=Math.max(o.blink||0,o.lid??0.06),br=o.br||0,ra=o.ra||0;
 for(const s of[-1,1]){const h=o.wide?44:35,w=o.wide?36:30;if(o.happy){c.beginPath();c.arc(s*48,0,27,PI*1.1,PI*1.9);c.lineWidth=11;c.strokeStyle=INK;c.stroke()}else{c.save();c.beginPath();c.ellipse(s*48,-8,w,h,0,0,PI*2);c.fillStyle='#fff';c.fill();c.clip();const pr=o.wide?11:15;E(s*48+lx*11,-6+ly*13,pr,pr*1.1,'#1c1526',0);E(s*48+lx*11-5,-12+ly*13,5,5,'#fff',0);c.fillStyle=skin;c.fillRect(s*48-50,-8-h,100,2*h*lid);c.restore();E(s*48,-8,w,h,null,7);
   if(lid>.12){const yy=-8-h+2*h*lid,d=Math.sqrt(Math.max(0,1-Math.pow((yy+8)/h,2)))*w;c.beginPath();c.moveTo(s*48-d,yy);c.lineTo(s*48+d,yy);c.lineWidth=7;c.strokeStyle=INK;c.stroke()}
   if(k.lash){c.beginPath();c.moveTo(s*76,-20);c.lineTo(s*92,-32);c.moveTo(s*70,-32);c.lineTo(s*84,-46);c.lineWidth=7;c.strokeStyle=INK;c.stroke()}}
  G(s*48,-64-ra*20,1,-s*br*.42,()=>{c.beginPath();c.moveTo(-30,3);c.quadraticCurveTo(0,-9,30,3);c.lineWidth=k.must?17:13;c.strokeStyle=k.must||(k.hair=='takiya'?'#cfcfd6':(k.hair=='hood'||k.hair=='ush')?'#3a2a2a':k.hc);c.stroke()});
  if(k.glass)E(s*48,-6,44,44,null,8)}
 if(k.glass){c.beginPath();c.moveTo(-6,-8);c.lineTo(6,-8);c.stroke()}
 c.beginPath();c.moveTo(-4,14);c.quadraticCurveTo(22,40,-6,42);if(k.nose)E(4,32,20,17,k.nose,7);else{c.lineWidth=8;c.strokeStyle=INK;c.stroke()}
 const m=o.m||'flat',my=80,tk=o.talk?Math.abs(S(t*13)+.5*S(t*21))/1.5:0;
 if(o.talk){c.beginPath();c.moveTo(-36,my-8);c.quadraticCurveTo(0,my+(o.sad?-18:6),36,my-8);c.quadraticCurveTo(0,my+20+56*tk,-36,my-8);fs('#8c2f45',8)}
 else if(m=='grin'){c.beginPath();c.moveTo(-58,my-16);c.quadraticCurveTo(0,my-2,58,my-16);c.quadraticCurveTo(0,my+74,-58,my-16);fs('#fff',8);c.beginPath();c.moveTo(-48,my+8);c.quadraticCurveTo(0,my+20,48,my+8);c.lineWidth=5;c.stroke()}
 else if(m=='laugh'){c.beginPath();c.moveTo(-58,my-20);c.quadraticCurveTo(0,my-6,58,my-20);c.quadraticCurveTo(0,my+92+S(t*18)*8,-58,my-20);fs('#8c2f45',8);E(0,my+22,24,12,'#ff8fa0',0)}
 else if(m=='o')E(0,my+4,17,22,'#8c2f45',8);
 else{const b={smile:26,flat:0,sad:-24,smirk:14}[m];c.beginPath();c.moveTo(m=='smirk'?-22:-36,my+(b<0?12:0));c.quadraticCurveTo(0,my+b*1.3+(b<0?12:0),m=='smirk'?42:36,my+(m=='smirk'?-14:0)+(b<0?12:0));c.lineWidth=9;c.strokeStyle=INK;c.stroke()}
 if(o.foam){for(const[x,y,r]of[[-26,86,18],[0,96,22],[26,86,17],[8,116,14]])E(x,y,r,r,'#fff',5);}
 if(k.must){G(0,60,1,0,()=>PA('M0 -10 C-30 -26 -70 -6 -88 24 C-54 22 -22 22 0 8 C22 22 54 22 88 24 C70 -6 30 -26 0 -10Z',k.must,7))}
 if(o.tear){E(-52,40+((t*50)%60),9,14,'#8fd8ff',5)}
 c.restore();
 const h=k.hair;
 if(h=='long')PA('M-132 6 C-140 -170 140 -170 132 6 C110 -50 70 -84 10 -92 C-40 -70 -110 -60 -132 6Z',k.hc);
 if(h=='messy')PA('M-128 -26 C-150 -90 -110 -120 -104 -150 L-66 -132 L-40 -178 L-4 -140 L40 -176 L56 -134 L104 -148 C104 -110 146 -90 128 -26 C100 -80 40 -92 0 -88 C-50 -92 -104 -76 -128 -26Z',k.hc);
 if(h=='side')PA('M-128 -14 C-150 -150 -40 -184 30 -164 C120 -160 144 -90 128 -14 C110 -60 90 -86 60 -94 C0 -70 -90 -80 -128 -14Z',k.hc);
 if(h=='boy')PA('M-126 -24 C-140 -150 -40 -170 -10 -158 L10 -196 L30 -154 C110 -150 138 -90 126 -24 C80 -74 40 -70 20 -92 C-20 -64 -90 -76 -126 -24Z',k.hc);
 if(h=='bald'){PA('M-130 10 C-146 -40 -126 -70 -110 -76 C-112 -40 -112 -20 -114 14Z',k.hc,7);PA('M130 10 C146 -40 126 -70 110 -76 C112 -40 112 -20 114 14Z',k.hc,7);PA('M-6 -134 Q20 -176 44 -146 M4 -136 Q-20 -170 -40 -150',null,7)}
 if(h=='takiya'){PA('M-126 -56 Q0 -96 126 -56 L104 -138 Q0 -180 -104 -138Z','#1f6b5a');for(let i=-2;i<3;i++)PA(`M${i*42-14} -108 q14 -22 28 0 q-14 18 -28 0Z`,'#ffd23f',0)}
 if(h=='ush'){PA('M-138 -40 C-150 -180 150 -180 138 -40 C60 -76 -60 -76 -138 -40Z',k.hc);PA('M-112 -52 Q0 -100 112 -52 L104 -112 Q0 -150 -104 -112Z','#a8703f',7);for(const s of[-1,1])PA(`M${s*138} -50 Q${s*176} 10 ${s*142} 62 Q${s*112} 40 ${s*114} -40Z`,k.hc)}
 if(h=='hood'){c.beginPath();c.ellipse(0,-4,164,166,0,0,PI*2);c.ellipse(0,8,118,124,0,0,PI*2,true);fs(k.hc,8);PA('M-112 -46 Q0 -104 112 -46 L100 -86 Q0 -140 -100 -86Z','#ffd23f',7)}
 if(o.snow)PA('M-100 -140 Q-50 -196 0 -186 Q70 -196 104 -138 Q50 -128 0 -146 Q-50 -128 -100 -140Z','#eaf6ff',7);
 if(o.sweat){const y=-60+((t*90)%70);PA(`M150 ${y-22} q22 34 0 44 q-22 -10 0 -44Z`,'#8fd8ff',6)}}
function person(n,o){const k=CH[n],t=o.t||0,w=k.w,br=S(t*3)*3;
 G(o.x,o.y,o.flip?[-o.s,o.s]:o.s,o.r||0,()=>{if(!o.nosh)sh(0,2,170);
  const wk=o.walk;const sit=o.sit;
  if(!sit)for(const s of[-1,1]){const q=(wk||0)+(s>0?PI:0),dx=wk!=null?S(q)*100:0,l=wk!=null?Math.max(0,Math.cos(q))*50:0;limb([[s*48*w,-340],[s*52*w+dx*.3+(wk!=null?20:0),-180-l*.4],[s*52*w+dx,-34-l]],66,k.pants);PA(`M${s*52*w+dx-44} ${-2-l} q-4 -46 44 -46 q${o.dir>0||wk!=null?66:52} 4 58 46Z`,k.shoe,8)}
  const by=(wk!=null?-Math.abs(S(wk))*14:0)+br;c.translate(0,by);if(o.lean)c.rotate(o.lean);
  const arm=(s,h)=>{const sx=s*92*w,sy=-590,[hx,hy]=h,mx=(sx+hx)/2,my=(sy+hy)/2,d=Math.hypot(hx-sx,hy-sy),b=Math.sqrt(Math.max(0,160*160-d*d/4))*1.25,nx=-(hy-sy)/(d||1),ny=(hx-sx)/(d||1),dirr=(nx*s>0||(Math.abs(nx)<.15&&ny>0))?1:-1;limb([[sx,sy],[mx+nx*b*dirr,my+ny*b*dirr],[hx,hy]],54,k.top);E(hx,hy,33,33,k.hand||k.skin,8)};
  const hl=o.hl||[-150*w,-340],hr=o.hr||[150*w,-340];
  if(o.hb){arm(-1,hl);arm(1,hr)}
  const bot=k.robe?-150:k.coat?-230:-310;
  c.beginPath();c.moveTo(-70*w,-648);c.quadraticCurveTo(-128*w,-630,-122*w,-540);c.quadraticCurveTo(-134*w,-400,(k.robe?-150:-124)*w,bot);c.quadraticCurveTo(0,bot+26,(k.robe?150:124)*w,bot);c.quadraticCurveTo(134*w,-400,122*w,-540);c.quadraticCurveTo(128*w,-630,70*w,-648);c.closePath();fs(k.top,9);
  if(!o.back){if(k.robe){PA('M-50 -648 L0 -520 L50 -648','#fff',8);PA(`M-116 -400 Q0 -380 116 -400 L114 -362 Q0 -342 -114 -362Z`,'#ffb3bc',7)}
   if(k.tie){PA('M-60 -650 L0 -560 L60 -650Z','#fff',8);PA('M-16 -606 L16 -606 L26 -470 L0 -436 L-26 -470Z',k.tie,7)}
   if(k.coat){c.beginPath();c.moveTo(0,-620);c.lineTo(0,bot+10);c.lineWidth=7;c.strokeStyle=INK;c.stroke();for(let i=0;i<3;i++)E(22,-540+i*90,9,9,'#fff',5)}
   if(n=='bau'){R(-64,-560,128,70,8,null,0);T('ҚОЙ',0,-520,0,'#fff')}
   if(n=='bala'){PA('M-104 -520 L104 -520 L106 -470 L-106 -470Z','#ff5a5f',0)}}
  if(o.shapan)shapanWorn(w);
  c.save();c.translate(o.hx||0,-775+(o.hy||0));if(o.hr2)c.rotate(o.hr2);face(k,o);c.restore();
  if(k.scarf){PA('M-112 -668 Q0 -610 112 -668 L112 -616 Q0 -556 -112 -616Z',k.scarf,8)}
  if(o.pre)o.pre();
  if(!o.hb){if(!o.noL)arm(-1,hl);if(!o.noR)arm(1,hr)}
  if(o.post)o.post()})}
function orn(x,y,s,col){G(x,y,s,0,()=>PA('M0 30 C-10 0 -46 6 -44 -20 C-42 -42 -14 -40 -16 -22 M0 30 C10 0 46 6 44 -20 C42 -42 14 -40 16 -22 M0 30 L0 -34',null,9,col))}
function shapanWorn(w){PA(`M${-74*w} -654 Q${-140*w} -630 ${-140*w} -520 L${-160*w} -170 L${-40*w} -160 L${-20*w} -600Z`,'#2456b8',9);PA(`M${74*w} -654 Q${140*w} -630 ${140*w} -520 L${160*w} -170 L${40*w} -160 L${20*w} -600Z`,'#2456b8',9);for(const s of[-1,1])for(let i=0;i<3;i++)orn(s*96*w,-480+i*110,.8,'#ffd23f')}
function shapan(x,y,s,r=0){G(x,y,s,r,()=>{PA('M-60 -230 L-170 -196 L-318 96 L-216 146 L-150 10 L-176 360 L176 360 L150 10 L216 146 L318 96 L170 -196 L60 -230 Q0 -180 -60 -230Z','#2456b8',10);PA('M-60 -230 L-24 360 L24 360 L60 -230 Q0 -180 -60 -230Z','#ffd23f',8);PA('M-20 -196 L-8 354 L8 354 L20 -196Z','#c0392b',0);for(const k of[-1,1]){for(let i=0;i<4;i++)orn(k*96,-70+i*110,1,'#ffd23f');PA(`M${k*310} 66 L${k*216} 112`,null,20,'#ffd23f')}PA('M-168 330 L-34 330 M34 330 L168 330',null,14,'#ffd23f')})}
function phone(x,y,s,r,f){G(x,y,s,r,()=>{R(-190,-370,380,740,52,'#1c1526',10);c.save();c.beginPath();c.roundRect(-166,-342,332,684,32);c.clip();f();c.restore();R(-50,-328,100,18,9,'#1c1526',0)})}
function bubble(x,y,w,h,tx,ty,s,col='#fff'){PL([[tx,ty],[x-30,y+h/2-14],[x+30,y+h/2-14]],col,8);R(x-w/2,y-h/2,w,h,36,col,8);c.fillStyle=col;c.fillRect(x-24,y+h/2-24,48,16);T(s,x,y+2,Math.min(46,1.55*w/s.length),INK)}
function car(x,y,s,col,t,drv,f){G(x,y,s,0,()=>{sh(0,4,360,30);PA('M-350 -50 L-350 -150 Q-340 -190 -250 -196 L-170 -310 Q-150 -334 -110 -334 L110 -334 Q150 -334 176 -300 L240 -196 Q340 -184 352 -120 L352 -50Z',col,10);PA('M-216 -196 L-146 -290 L-14 -290 L-14 -196Z','#cfeeff',8);PA('M14 -196 L14 -290 L110 -290 Q134 -290 146 -272 L196 -196Z','#cfeeff',8);if(drv)drv();R(-14,-196,28,140,0,null,0);E(330,-130,16,24,'#fff3a0',7);for(const k of[-200,205])G(k,-46,1,t*12,()=>{E(0,0,62,62,'#2a2140',8);E(0,0,28,28,'#cfd4e6',6);c.beginPath();c.moveTo(-28,0);c.lineTo(28,0);c.lineWidth=6;c.stroke()});R(-370,-86,60,26,8,'#cfd4e6',7);R(320,-86,60,26,8,'#cfd4e6',7);if(f)f()})}
function carFront(x,y,s,col,o={}){G(x,y,s,0,()=>{sh(0,6,330,34);for(const k of[-1,1])R(k*220-45,-90,90,100,20,'#2a2140',8);PA('M-200 -330 Q-190 -470 -110 -476 L110 -476 Q190 -470 200 -330Z',col,10);PA('M-164 -336 Q-154 -436 -100 -440 L100 -440 Q154 -436 164 -336Z','#cfeeff',8);if(o.drv){c.save();c.beginPath();c.rect(-160,-440,320,104);c.clip();o.drv();c.restore()}R(-290,-336,580,250,60,col,10);R(-120,-200,240,70,16,INK,0);for(const k of[-1,1])E(k*210,-220,48,48,'#fff8c8',9);R(-90,-120,180,44,8,'#fff',7);T('777 QOI',0,-97,30,INK)})}
function bird(x,y,s,t,o={}){G(x,y,s,o.r||0,()=>{PA('M-60 6 L-116 -14 L-104 22Z','#9c7447',7);E(0,0,66,46,'#c89a63',8);E(12,16,42,26,'#fbe9cd',0);E(56,-38,34,32,'#c89a63',8);PA('M44 -66 L36 -96 L62 -76Z','#9c7447',7);PL([[86,-42],[118,-32],[86,-24]],'#ffb52e',6);if(o.happy){c.beginPath();c.arc(62,-42,9,PI*1.1,PI*1.9);c.lineWidth=6;c.stroke()}else E(62,-42,6,8,INK,0);G(-8,-6,[1,o.fly?S(t*22):1],0,()=>PA('M20 -10 Q-10 -64 -66 -30 Q-30 26 20 -10Z','#9c7447',7))})}

/* ---------- ОРЫНДАР ---------- */
function bath(t,o={}){grad('#7fd0cc','#a9e6df');c.lineWidth=5;c.strokeStyle='#6cc0bc';c.beginPath();for(let x=-600;x<1800;x+=130){c.moveTo(x,-600);c.lineTo(x,1440)}for(let y=-600;y<1440;y+=130){c.moveTo(-600,y);c.lineTo(1800,y)}c.stroke();
 c.fillStyle='#4a6f8f';c.fillRect(-900,1440,2900,1500);c.strokeStyle=INK;c.lineWidth=9;c.beginPath();c.moveTo(-900,1440);c.lineTo(2000,1440);c.stroke();
 PA('M-40 700 L70 700 Q110 700 110 745 L110 780 L64 780 L64 752 L-40 752Z','#dfe6f2',9);R(0,650,46,56,10,'#ff5a5f',8)}
function drip(t,x=87,y0=792,y1=1130){const p=(t%1.5)/1.5;if(p<.35){E(x,y0+p*20,6+p*22,8+p*36,'#5cc8ff',6)}else{const q=(p-.35)/.3;if(q<1)PA(`M${x} ${lerp(y0,y1,q*q)-24} q24 38 0 48 q-24 -10 0 -48Z`,'#5cc8ff',6);else{const z=(p-.65)/.35;c.globalAlpha=1-z;for(const k of[-1,0,1])E(x+k*50*z,y1-60*S(z*PI)*(k?.7:1),9,9,'#5cc8ff',5);c.globalAlpha=1}}}
function tub(){PA('M-60 1180 L800 1180 Q840 1180 836 1220 Q810 1490 690 1500 L20 1500 Q-60 1490 -80 1220 Q-84 1180 -60 1180Z','#fff',10);PA('M0 1290 Q20 1420 90 1440',null,9,'#cfe3ea');R(-100,1160,960,52,26,'#f2f8fb',9);for(const x of[40,680])PA(`M${x-34} 1500 L${x+34} 1500 L${x+12} 1556 L${x-12} 1556Z`,'#e8b04b',8)}
function hall(w1,w2,fl='#7d5a44'){grad(w1,w2);c.fillStyle=fl;c.fillRect(-900,1560,2900,1500);c.lineWidth=9;c.strokeStyle=INK;c.beginPath();c.moveTo(-900,1560);c.lineTo(2000,1560);c.stroke();c.fillStyle='rgba(0,0,0,.1)';c.fillRect(-900,1500,2900,56)}
function door(col,op,o={}){const x=o.x??260,w=o.w??560,y=520,h=1040;R(x-34,y-34,w+68,h+34,10,o.fr||'#fff1dc',9);c.save();c.beginPath();c.rect(x,y,w,h);c.clip();const g=c.createLinearGradient(0,y,0,y+h);g.addColorStop(0,o.in1||'#ffe2a0');g.addColorStop(1,o.in2||'#ffb86b');c.fillStyle=g;c.fillRect(x,y,w,h);if(o.inside)o.inside();c.restore();c.lineWidth=9;c.strokeStyle=INK;c.strokeRect(x,y,w,h);if(o.mid)o.mid();
 const q=lerp(1,.22,op),sk=op*70,L=x,X=x+w*q*(op>0?1:1);if(op<.98||o.keep!==false){PL([[L,y],[X,y-sk],[X,y+h+sk],[L,y+h]],col,9);G(L,y,[q,1],0,()=>{for(const[yy,hh]of[[90,370],[540,390]])R(70,yy,w-140,hh,14,'rgba(0,0,0,.12)',7);if(o.sign)T(o.sign,w/2,40+10,56,'#fff',{st:12});if(o.num){E(w/2,150,60,60,'#ffd23f',8);T(o.num,w/2,152,58,INK)}E(w-46,540,22,22,'#ffd23f',7)})}}
function night(){grad('#141a4a','#3a3f8f')}
function city(t){for(let i=0;i<7;i++){const x=-250+i*240,h=600+rnd(i+4)*500;R(x,1500-h,210,h+60,6,['#27306b','#2f2a63','#1f3a6b'][i%3],8);for(let a=0;a<3;a++)for(let b=0;b<Math.floor(h/110)-1;b++){const on=rnd(i*31+a*7+b)>.45;R(x+24+a*60,1540-h+b*110,40,56,5,on?'#ffd97a':'#1a1f4c',5)}}}
function ground(col='#eaf3ff',y=1500){c.fillStyle=col;c.beginPath();c.moveTo(-900,y);c.quadraticCurveTo(200,y-40,900,y);c.quadraticCurveTo(1400,y+20,2000,y);c.lineTo(2000,3000);c.lineTo(-900,3000);c.closePath();fs(col,9)}
function rope(x1,y1,x2,y2,sag=80){c.beginPath();c.moveTo(x1,y1);c.quadraticCurveTo((x1+x2)/2,(y1+y2)/2+sag,x2,y2);c.lineWidth=20;c.strokeStyle=INK;c.stroke();c.lineWidth=10;c.strokeStyle='#e0564a';c.stroke()}
function clockF(x,y,r,h,m){E(x,y,r,r,'#fff',12);for(let i=0;i<12;i++){const a=i*PI/6;c.beginPath();c.moveTo(x+S(a)*r*.82,y-Math.cos(a)*r*.82);c.lineTo(x+S(a)*r*.92,y-Math.cos(a)*r*.92);c.lineWidth=r*.05;c.strokeStyle=INK;c.stroke()}for(const[a,l,w]of[[(h+m/60)*PI/6,.5,.08],[m*PI/30,.75,.05]]){c.beginPath();c.moveTo(x,y);c.lineTo(x+S(a)*r*l,y-Math.cos(a)*r*l);c.lineWidth=r*w;c.stroke()}E(x,y,r*.07,r*.07,'#e5322d',0)}
function firework(x,y,p,col,R0=330){if(p<0||p>1)return;c.globalAlpha=1-p*p;for(let i=0;i<18;i++){const a=i*PI/9,r=eo(p)*R0;c.beginPath();c.moveTo(x+Math.cos(a)*r*.55,y+S(a)*r*.55);c.lineTo(x+Math.cos(a)*r,y+S(a)*r+p*50);c.lineWidth=11;c.strokeStyle=i%2?col:'#fff';c.stroke()}c.globalAlpha=1}
function tree(x,y,s,t){G(x,y,s,0,()=>{R(-24,-60,48,60,4,'#7a4a2b',8);for(let i=0;i<3;i++)PL([[-190+i*42,-60-i*130],[190-i*42,-60-i*130],[0,-300-i*130]],'#2f8f5b',9);const k=['#ff5a5f','#ffd23f','#3ec5ff'];for(let i=0;i<11;i++){const yy=-90-i*42,xx=(rnd(i)*2-1)*(150-i*11);if(Math.floor(t*3+i)%2)glow(xx,yy,50,k[i%3],.7);E(xx,yy,14,14,k[i%3],5)}G(0,-575,1,t,()=>{c.beginPath();for(let i=0;i<10;i++){const a=i*PI/5,r=i%2?20:48;c.lineTo(S(a)*r,-Math.cos(a)*r)}c.closePath();fs('#ffd23f',7)})})}
