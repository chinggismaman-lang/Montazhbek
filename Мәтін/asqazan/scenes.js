let FZ=null,WORDS=[],DUR=61.2;
const blinkAt=(t,a)=>1-Math.min(1,Math.abs(t-a)/.09),blinks=(t,s=0)=>{const q=(t+s*1.7)%3.1;return blinkAt(q,.4)};
const G1='#B8F03A',G2='#6FCB1F',G3='#3E9A1B',PK='#FF9DB0',PK2='#F2708F',PK3='#D84C74',GEL='#7FE6FF',GEL2='#35BDEB';
/* ---------- кейіпкерлер ---------- */
function eyes(d,r,o={}){const {lx=0,ly=0,bl=0,ang=0,lid=0,px=.5}=o;for(const s of[-1,1]){if(bl>.6){X.beginPath();X.arc(s*d,-2,r*.8,.12*PI,.88*PI);fs(null,Math.max(5,r*.22));continue}
  g(()=>{X.beginPath();X.ellipse(s*d,0,r,r*1.08*(1-bl),0,0,TAU);fs('#fff',Math.max(5,r*.2));X.clip();el(s*d+lx*r*.4,ly*r*.4,r*px,r*px,INK,0);el(s*d+lx*r*.4-r*px*.35,ly*r*.4-r*px*.4,r*px*.36,r*px*.36,'#fff',0);if(lid){X.fillStyle=o.lidc||PK2;X.fillRect(s*d-r*1.3,-r*1.4,r*2.6,r*2.8*lid)}});
  if(ang)g(()=>{X.translate(s*d,-r*.95);X.translate(0,r*.12);X.rotate(-s*ang);path(`M${-r*1.05},0 L${r*1.05},0`,null,Math.max(7,r*.38),o.bc||INK)})}}
// қышқыл көпіршігі
function acid(x,y,r,t,o={}){at(x,y,[(o.sx||1)*r/100,(o.sy||1)*r/100],o.r||0,()=>{const w=S(t*7+x)*4;
  path(`M0,${-100+w} C62,${-100-w} 104,-52 100,4 C97,66 54,100 0,100 C-54,100 -97,66 -100,4 C-104,-52 -62,${-100+w} 0,${-100+w}Z`,X.fillStyle=rad(-30,-40,150,'#E9FF8A',G1,G2),11);
  el(-46,-54,20,12,'rgba(255,255,255,.85)',0,0,-.6);el(-66,-26,7,7,'rgba(255,255,255,.7)',0);
  at(0,-12,1,0,()=>eyes(34,25,{ang:o.calm?0:.42,lx:o.lx||0,ly:o.ly||0,bl:o.dizzy?0:blinks(t,x)}));
  if(o.dizzy)for(const s of[-1,1])at(s*34,-12,1,t*9,()=>{el(0,0,25,26,'#fff',5);path('M0,0 q8,-8 0,-14 q-16,0 -14,16 q6,18 24,8',null,5)});
  if(o.mouth=='o')el(0,46,15,19,'#2F6B12',7);else if(o.mouth=='smile')path('M-32,34 Q0,72 32,34',null,8);
  else{path('M-44,34 C-20,24 20,24 44,34 C38,74 -38,74 -44,34Z','#2F6B12',7);poly([[-32,31],[-20,30],[-26,48]],'#fff',0);poly([[32,31],[20,30],[26,48]],'#fff',0);poly([[-6,29],[8,29],[1,44]],'#fff',0)}})}
// микроб
function germ(x,y,s,t,c,k=0){at(x,y,s,S(t*11+x)*.09,()=>{for(let i=0;i<11;i++){const a=i*TAU/11+S(t*6+i)*.07;limb([[Math.cos(a)*70,S(a)*66],[Math.cos(a)*112,S(a)*106]],10,c);el(Math.cos(a)*114,S(a)*108,12,12,c,7)}
  el(0,0,86,80,c,11);el(-40,-44,15,10,'rgba(255,255,255,.55)',0,0,-.5);el(44,34,9,9,'rgba(0,0,0,.16)',0);el(-52,24,11,11,'rgba(0,0,0,.16)',0);at(0,-10,1,0,()=>eyes(30,25,{ly:.7,px:.3}));for(const q of[-1,1])path(`M${q*48},-48 L${q*14},-60`,null,8);path(`M-24,38 q8,-14 16,0 q8,14 16,0 q8,-14 16,0`,null,7);
  path(`M74,-52 q-12,22 0,28 q12,-6 0,-28Z`,'#8FE3FF',4)})}
// жасуша-құрылысшы
function cell(x,y,s,t,o={}){const c=o.old?'#C9A3A8':PK,c2=o.old?'#A67D86':PK2;at(x,y+(o.still?0:Math.abs(S(t*5+x*.01))*-10),[s*(o.flip?-1:1),s*(1+S(t*5+x)*.015)],o.r||0,()=>{
  for(const q of[-1,1])limb([[q*36,84],[q*38,122]],22,c2);el(-44,130,28,15,'#7A3E9E',7);el(44,130,28,15,'#7A3E9E',7);
  const arm=(q,a)=>{const p=ang(q*88,10,a[0],52),e=ang(...p,a[1],50);limb([[q*84,10],p,e],22,c2);el(...e,20,20,c,7);return e};
  const L=o.aL||[-.6,-.3],Rr=o.aR||[.6,.3];arm(-1,L);
  path('M-92,-40 C-94,-104 94,-104 92,-40 L96,54 C94,104 -94,104 -96,54Z',X.fillStyle=rad(-20,-40,170,o.old?'#E3CDCB':'#FFD3DA',c),11);
  el(0,44,0,0);if(!o.old)el(-66,-4,0,0);
  if(o.belt!==0&&!o.old){path('M-96,46 C-50,62 50,62 96,46 L96,70 C50,86 -50,86 -96,70Z','#FFC629',7);rr(-17,52,34,30,6,'#fff',6)}
  at(0,-14,1,0,()=>eyes(33,o.old?22:25,{lx:o.lx||0,ly:o.ly||0,bl:o.happy?0:blinks(t,x*.013),lid:o.old?.5:0,lidc:'#B58C94',px:.55}));
  g(()=>{X.globalAlpha=.55;el(-62,14,14,9,'#FF5C7F',0);el(62,14,14,9,'#FF5C7F',0)});
  if(o.old){path(o.smile?'M-22,20 Q0,46 22,20':'M-18,32 Q0,20 18,32',null,7);path('M-60,-44 q12,-8 24,-2 M60,-44 q-12,-8 -24,-2 M-78,30 l16,6 M78,30 l-16,6',null,5,'#8A5F6A')}else path('M-24,16 C-14,22 14,22 24,16 C20,44 -20,44 -24,16Z','#8A1C44',6);
  if(o.helmet!==0){if(o.old)X.globalAlpha=.8;path('M-86,-58 C-88,-142 88,-142 86,-58Z',o.old?'#C2B27A':'#FFD93B',10);path('M-14,-120 L-14,-64 M14,-120 L14,-64',null,7,o.old?'#8F8152':'#E89A00');rr(-106,-68,212,22,11,o.old?'#C2B27A':'#FFC629',9);X.globalAlpha=1}
  const h=arm(1,Rr);if(o.tool)at(...h,1,0,o.tool)})}
const GUN=()=>{limb([[0,34],[-8,86],[-70,96]],15,'#7D6BC9');rr(-18,-26,48,62,12,'#8E6BD8',8);rr(20,-20,64,24,8,'#5B4BB0',8);path('M82,-26 L108,-38 L108,14 L82,2Z','#FFC629',7)};
/* ---------- бала ---------- */
function kid(o={}){const t=o.t||0,k=o.chew||0;
  el(-128,20,26,32,'#FFC79B',10);el(128,20,26,32,'#FFC79B',10);
  path('M-136,-20 C-150,150 -80,168 0,168 C80,168 150,150 136,-20 C130,-170 -130,-170 -136,-20Z','#FFD3AC',11);
  path('M-142,-14 C-168,-190 -40,-218 20,-196 C120,-210 168,-110 142,-14 C128,-60 112,-84 84,-98 C40,-70 -40,-72 -84,-100 C-112,-80 -130,-54 -142,-14Z','#3A2418',11);path('M10,-196 C10,-236 50,-246 66,-228',null,18,'#3A2418');path('M-84,-150 C-50,-176 0,-178 30,-168',null,9,'#7A5238');
  g(()=>{X.globalAlpha=.55;el(-84,74,30,20,'#FF7F8E',0);el(84,74,30,20,'#FF7F8E',0)});
  if(o.happy)for(const s of[-1,1]){X.beginPath();X.arc(s*56,32,30,1.12*PI,1.88*PI);fs(null,12)}
  else for(const s of[-1,1]){const b=o.bl||0;g(()=>{X.beginPath();X.ellipse(s*56,14,36,42*(1-b)+2,0,0,TAU);fs('#fff',9);X.clip();el(s*56+(o.lx||0)*12,14+(o.ly||0)*14,25,27,'#7A4A22',0);el(s*56+(o.lx||0)*12,14+(o.ly||0)*14,15,16,INK,0);el(s*56-9+(o.lx||0)*12,4+(o.ly||0)*14,9,9,'#fff',0)})}
  for(const s of[-1,1])path(`M${s*30},${-52-(o.up||0)*14} Q${s*58},${-70-(o.up||0)*20} ${s*84},${-50-(o.up||0)*10}`,null,12,'#3A2418');
  path('M-10,58 Q0,68 12,56',null,8,'#D98A5E');
  if(o.mouth=='open')path('M-46,92 C-20,84 20,84 46,92 C44,146 -44,146 -46,92Z','#8A1C44',9);
  else if(o.mouth=='chew'){el(38*S(k),108,46,20+S(k*2)*4,'#FFD3AC',0);path(`M${-24+S(k)*8},104 Q0,${118+S(k*2)*8} ${24+S(k)*8},104`,null,10)}
  else{path('M-46,90 C-20,100 20,100 46,90 C40,136 -40,136 -46,90Z','#8A1C44',9);path('M-36,97 C-16,104 16,104 36,97 L32,108 C14,112 -14,112 -32,108Z','#fff',0)}}
function apple(s=1,bite=0){at(0,0,s,0,()=>{path('M0,-52 C-30,-86 -98,-66 -94,4 C-92,66 -42,96 0,78 C42,96 92,66 94,4 C98,-66 30,-86 0,-52Z',X.fillStyle=rad(-30,-30,130,'#FF8A7A','#F2333F'),10);el(-50,-26,14,22,'rgba(255,255,255,.6)',0,0,.4);path('M0,-52 C0,-80 10,-94 20,-102',null,11,'#6B3A1E');path('M12,-84 C40,-116 74,-104 80,-92 C60,-70 30,-68 12,-84Z','#58C93A',7);
  if(bite){path('M104,-44 C70,-52 58,-24 66,-10 C44,-2 48,30 68,34 C66,52 84,62 96,54 L120,0Z','#FFF3D0',9)}})}
/* ---------- асқазан іші ---------- */
function cave(t,dark=0){bg(rad(540,800,1300,'#FF9CA8','#E85B7C','#8E1F4E'));
  for(let r=7;r>0;r--){const k=r/7;g(()=>{X.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,q=1+.07*S(a*6+r*1.3+t*.8)+.04*S(a*11-r);const x=540+Math.cos(a)*620*k*q*1.15,y=780+S(a)*860*k*q;i?X.lineTo(x,y):X.moveTo(x,y)}X.closePath();X.fillStyle=`hsl(${348-r*2},${78}%,${mix(38,68,k)}%)`;X.fill();X.lineWidth=7;X.strokeStyle='rgba(110,15,60,.28)';X.stroke()})}
  for(let i=0;i<26;i++){const a=rnd(i)*TAU,q=.75+rnd(i*3)*.6;el(540+Math.cos(a)*560*q,780+S(a)*800*q,14+rnd(i)*20,9+rnd(i)*10,'rgba(255,210,220,.4)',0)}}
function sea(t,y,amp=1,o={}){const W1=(k,p,a)=>x=>S(x*.006+t*k+p)*26*amp*a+S(x*.013-t*k*1.3+p)*13*amp*a;
  [[y-34,1.6,0,'#4FA81E'],[y,2.1,2,'#7ED321'],[y+46,2.6,4,'#A8EA35']].forEach(([yy,k,p,c],i)=>{const w=W1(k,p,1);X.beginPath();X.moveTo(-700,3200);for(let x=-700;x<=1800;x+=20)X.lineTo(x,yy+w(x));X.lineTo(1800,3200);X.closePath();fs(i==2?lin(0,yy,0,yy+800,'#B4F03C','#58B81C'):c,i==0?0:9);
   if(i==2){X.beginPath();for(let x=-700;x<=1800;x+=20)x==-700?X.moveTo(x,yy+26+w(x)):X.lineTo(x,yy+26+w(x));fs(null,9,'rgba(255,255,255,.55)')}});
  for(let i=0;i<(o.n||22);i++){const k=(t*(.25+rnd(i)*.4)+rnd(i*5))%1,x=rnd(i*3)*1400-160+S(t*2+i)*16;const r=(8+rnd(i*7)*22)*Math.min(1,k*5);X.globalAlpha=.75*(1-k*k);el(x,y+760-k*700,r,r,'rgba(240,255,170,.45)',5,'#E9FFB0');X.globalAlpha=1}}
function steam(x,y,t,n=9,s=1,a=1){for(let i=0;i<n;i++){const k=(t*.75+i/n)%1;X.globalAlpha=a*(1-k)*.85;const r=(26+k*88)*s;el(x+S(i*2.3+t*2)*60*k*s+(rnd(i)-.5)*70*s,y-k*430*s,r,r*.9,'#fff',0);X.globalAlpha=1}}
function splash(x,y,k,c=G1,s=1){if(k<=0||k>=1)return;for(let i=0;i<14;i++){const a=-PI*(.08+.84*i/13),v=(300+rnd(i)*330)*s,px=x+Math.cos(a)*v*k,py=y+S(a)*v*k*1.6+900*k*k*s;const r=(26-k*18)*(.6+rnd(i*2)*.6)*s;el(px,py,r,r,c,6)}X.globalAlpha=1-k;X.beginPath();X.ellipse(x,y+10,60+k*320*s,14+k*54*s,0,0,TAU);fs(null,11,'#F4FFC9');X.globalAlpha=1}
function sparkle(x,y,k,s=1,cs=['#FFE14A','#fff','#7FE6FF','#FF9DDB']){if(k<=0||k>=1)return;for(let i=0;i<26;i++){const a=rnd(i)*TAU,v=(80+rnd(i*3)*330)*s*out(k);star4(x+Math.cos(a)*v,y+S(a)*v*.8-k*150*s,(1-k)*(20+rnd(i*5)*30)*s,cs[i%4],k*4+i)}}
function label(s,x,y,sz,k,c1='#fff',c2=INK,r=-.04){if(k<=0)return;at(x,y,k,r,()=>{X.font=`900 ${sz}px M`;const w=X.measureText(s).width+sz*.9;rr(-w/2,-sz*.8,w,sz*1.6,sz*.45,c2,12,'#fff');T(s,0,sz*.04,sz,c1)})}
/* ================= 1 ================= */
function nail(k,t){// k 0..1 еру
  const bend=k*70;const p='#9AA7BE';g(()=>{const top=-330+k*150;
   path(`M-34,${top} L34,${top} L${30-k*8},120 C${40+k*30},${190} ${20+k*60},${210+k*20} ${8+k*30},${250-k*30} C${-10-k*20},${230} ${-46-k*30},${190} ${-30+k*8},120Z`,lin(-40,0,40,0,'#E6ECF7',p,'#66728C'),12);
   path(`M-104,${top} C-108,${top-46+k*26} 108,${top-52+k*34} 104,${top+k*24} C${100},${top+34+k*70} ${60},${top+30+k*26} 30,${top+34} C10,${top+30+k*100} -20,${top+32} -40,${top+36} C-66,${top+34+k*130} -108,${top+36} -104,${top}Z`,lin(-100,0,100,0,'#F2F6FF',p,'#66728C'),12);
   if(k<.6)for(let i=0;i<3;i++)path(`M-32,${-180+i*70+k*100} L32,${-196+i*70+k*100}`,null,7,'#5E6A84');
   for(let i=0;i<4;i++){const q=(t*.8+i/4)%1;if(k>.08)el(-60+i*40+S(i)*14,top+50+q*q*420,13*(1-q*.5),18*(1-q*.4),G1,6)}})}
function lab(t,a){[[150,420,.9,'#FF7BC5'],[930,470,.85,'#58C8FF'],[190,1120,.75,'#FFC629']].forEach(([x,y,s,c],i)=>{at(x,y+S(t*2+i)*18,s*pop(t,a+i*.16,.4),S(t*1.5+i)*.12,()=>{path('M-34,-150 L34,-150 M-26,-146 L-26,-50 L-100,90 C-112,124 -92,130 -80,130 L80,130 C92,130 112,124 100,90 L26,-50 L26,-146','rgba(255,255,255,.35)',12);path('M-62,24 L62,24 L98,92 C108,120 92,124 80,124 L-80,124 C-92,124 -108,120 -98,92Z',c,0);for(let k=0;k<4;k++){const q=(t*.8+k/4)%1;el(-40+k*26,100-q*90,10,10,'rgba(255,255,255,.7)',0)}path('M-26,-50 L-100,90 C-112,124 -92,130 -80,130 L80,130 C92,130 112,124 100,90 L26,-50',null,12)})})}
const STOM='M-60,-330 L-60,-210 C-60,-150 -110,-150 -150,-130 C-300,-60 -300,150 -170,230 C-60,300 110,290 200,200 C240,160 270,150 330,160 L330,70 C250,60 210,80 190,20 C160,-70 40,-90 40,-210 L40,-330Z';
function s1(t){
  if(t<7.05){const hit=1.05,z=1.12+.1*P(t,0,3)+.25*io(P(t,4.9,5.6))-0*t,k=.16*io(P(t,1.1,3.8))+.84*io(P(t,5.35,6.95));const sh=t>5.6&&t<6.3?S(t*80)*5:0;
   cam(540+sh,mix(860,760,io(P(t,4.9,5.6))),z*(1-.0*t),S(t*.9)*.012,()=>{cave(t);
    lab(t,2.15);
    // аспа тамшы
    path('M440,-300 C470,150 500,215 540,232 C580,215 610,150 640,-300Z','#E8708C',12);
    el(540,1240,250,40,'rgba(90,10,50,.35)',0);path('M250,1235 C330,1190 760,1186 840,1240 C900,1310 180,1310 250,1235Z','#C94570',11);
    at(540,1010,1.02,.03,()=>nail(k,t));
    const dr=(a,b)=>{const q=P(t,a,b);if(q>0&&q<1){const y=250+inn(q)*395;at(540,y,1+q*.15,0,()=>{path('M0,-74 C16,-34 46,-8 46,24 C46,54 24,70 0,70 C-24,70 -46,54 -46,24 C-46,-8 -16,-34 0,-74Z',X.fillStyle=rad(-10,10,70,'#F1FF9E',G1,G2),10);el(-17,18,9,15,'rgba(255,255,255,.85)',0,0,.3)})}};
    if(t<.55)at(540,240,[1,.4+t*1.1],0,()=>el(0,30,38,48,G1,9));dr(.55,hit);dr(4.75,5.3);
    for(const h of[hit,5.3]){splash(540,650,P(t,h,h+.6),G1,.7)}
    if(t>hit)steam(540,650+k*130,t,k>.3?14:8,1+k*.5,Math.min(1,(t-hit)*3));
    if(t>1.15&&t<2.05)at(735,500,pop(t,1.15,.25)*(1-inn(P(t,1.85,2.05))),.1,()=>T('ПШ-Ш-Ш!',0,0,84,'#fff',26,G3));
    if(t>7.31-.4)0});return}
  // артқа шегіну: асқазан -> бала
  const e=io(P(t,7.05,7.75));cam(540,mix(1010,900,e),mix(5.2,1,e),0,()=>{bg(lin(0,-200,0,1700,'#8FE3FF','#D9F7FF'));rays(540,900,16,1800,t*.2,'rgba(255,255,255,.4)');
   at(540,1000,1,0,()=>body(t,{stom:1,mouth:'open',up:1}))})}
function body(t,o={}){// тұлға ортасы (0,0) = іш
  const w=S(t*3)*5;for(const q of[-1,1]){limb([[q*72,200],[q*76,390]],92,'#3F6FE0');path(`M${q*76-62},440 C${q*76-66},380 ${q*76+66},380 ${q*76+62},440 C${q*76+62},462 ${q*76-62},462 ${q*76-62},440Z`,'#FF5C6C',11);path(`M${q*76-58},442 L${q*76+58},442`,null,8,'#fff')}
  if(!o.armR){limb([[168,-120],[240,0],[222,112]],52,'#FFD3AC');limb([[158,-130],[212,-46]],74,'#FFC21F')}
  const L=o.rub?[-150+S(t*6)*22,190+Math.cos(t*6)*14]:[-222,112];if(!o.rub){limb([[-168,-120],[-240,0],L],52,'#FFD3AC');limb([[-158,-130],[-212,-46]],74,'#FFC21F')}
  rr(-42,-262,84,90,20,'#FFC79B',10);
  path('M-70,-206 C-150,-206 -190,-170 -196,-100 C-206,0 -214,120 -196,226 C-120,268 120,268 196,226 C214,120 206,0 196,-100 C190,-170 150,-206 70,-206 C40,-172 -40,-172 -70,-206Z','#FFD43B',13);path('M-70,-200 C-40,-160 40,-160 70,-200',null,15,'#F29A1F');path('M-190,196 C-110,234 110,234 190,196',null,9,'#F2B51F');
  if(o.stom){g(()=>{el(0,60,172,172,'#FFF7DC',12,'#F29A1F');X.beginPath();X.arc(0,60,166,0,TAU);X.clip();at(0,60,.5,0,()=>{path(STOM,PK,20);g(()=>{const p=new Path2D(STOM);X.clip(p);at(0,0,1,0,()=>{X.beginPath();X.moveTo(-400,400);for(let x=-400;x<=400;x+=20)X.lineTo(x,60+S(x*.03+t*4)*14);X.lineTo(400,400);fs(G1,12)});for(let i=0;i<6;i++){const k=(t*.6+i/6)%1;el(-160+i*62,240-k*190,14,14,'#F4FFC9',4)}});path(STOM,null,20)})})}
  if(o.window)o.window();
  if(o.rub){limb([[-168,-120],[-262,20],L],52,'#FFD3AC');limb([[-158,-130],[-222,-40]],74,'#FFC21F')}
  at(0,-438+w*.6,1.42,o.tilt||0,()=>kid({t,...o}));
  if(o.armR)o.armR()}
/* ================= 2 ================= */
const FOOD=[[12.19,340,()=>{path('M-110,-30 C-80,-120 80,-120 110,-30 C70,60 -70,60 -110,-30Z','#FFF3C9',11);path('M-110,-30 C-80,-120 80,-120 110,-30',null,24,INK);path('M-110,-30 C-80,-120 80,-120 110,-30',null,12,'#F2333F');el(-16,-18,9,15,'#6B3A1E',4);el(18,-18,9,15,'#6B3A1E',4)}],[13.07,700,()=>{path('M-100,90 L-100,-20 C-150,-60 -120,-120 -60,-112 C-20,-130 20,-130 60,-112 C120,-120 150,-60 100,-20 L100,90Z','#F7C97A',12);path('M-74,68 L-74,-24 C-110,-50 -90,-90 -54,-86 C-20,-100 20,-100 54,-86 C90,-90 110,-50 74,-24 L74,68Z','#FFE9B8',0);for(const [a,b] of[[-30,-40],[26,-20],[-20,20],[34,36]])el(a,b,9,6,'#E0AE5E',0)}]];
const GER=[[14.0,250,'#A96BFF',1],[14.25,560,'#FF7B4A',.85],[14.5,840,'#4DB8FF',.95]];
function s2(t){const e=out(P(t,8.2,8.55));cam(540,960,1.35-.35*e+.04*P(t,9,16.6),S(t*1.1)*.012,()=>{cave(t);
  // өңеш
  path('M380,-400 C400,40 400,90 350,140 L730,140 C680,90 680,40 700,-400Z','#B0315F',12);el(540,140,190,44,'#7A1744',12);
  const sy=1060;
  const food=(a,x,f,s)=>{const q=P(t,a-.45,a+.18);if(q>0&&q<1)at(mix(540,x,q),160+inn(q)*(sy-160),s,(q*3+x)*1.2,f);const m=P(t,a+.18,a+.95);if(m>0&&m<1){X.globalAlpha=1-m;at(x,sy-10+m*60,s*(1-m*.75),(3+x)*1.2,f);X.globalAlpha=1}};
  X.save();sea(t,sy-40,.9,{n:1});X.restore();
  FOOD.forEach(([a,x,f])=>food(a,x,f,1.15));
  for(let i=0;i<5;i++){const x=[90,300,520,770,980][i],k=(t*1.05+i*.37)%1,jump=S(k*PI);if(t>8.3)acid(x+S(t+i)*24,sy+40-jump*(150+i%2*70),[62,78,56,84,60][i],t,{sy:1+(k<.12||k>.9?-.18:.08),sx:k<.12||k>.9?1.16:.95,lx:S(t*2+i),mouth:i==2?'smile':''})}
  GER.forEach(([a,x,c,s])=>{const b=15.3+(x%7)*.05;if(t>a-.3&&t<b+.9){const q=P(t,a-.3,a+.25),m=P(t,b,b+.7);X.globalAlpha=1-m;germ(mix(540,x,q),mix(180,sy-90,q*q)+(q==1?S(t*6+x)*16:0),s*(1-m*.6),t,c);X.globalAlpha=1}});
  g(()=>{X.globalAlpha=.94;sea(t+3,sy+110,1)});
  FOOD.forEach(([a,x])=>{splash(x,sy,P(t,a+.15,a+.8));sparkle(x,sy-60,P(t,a+.4,a+1.3),1)});GER.forEach(([a,x])=>{splash(x,sy,P(t,a+.2,a+.8),G1,.7);const b=15.3+(x%7)*.05;sparkle(x,sy-100,P(t,b+.1,b+1.1),1.15);puff(x,sy-90,P(t,b,b+.5),.7)});
  if(t>9.95&&t<11.9)label('ТҰЗ ҚЫШҚЫЛЫ',540,430,104,mix(2.4,1,out(P(t,9.98,10.2)))*(1-inn(P(t,11.65,11.9))),'#D7FF5C',G3);
  if(t>14.65&&t<15.35){at(740,440,pop(t,14.7,.25)*(1-inn(P(t,15.2,15.35))),.1,()=>T('ОЙБАЙ!',0,0,100,'#fff',28,'#7A3EC9'))}})}
/* ================= 3 ================= */
function wall(x,t,o={}){// оң жақ қабырға
  X.beginPath();X.moveTo(1900,-900);X.lineTo(x,-900);for(let y=-900;y<=2600;y+=20)X.lineTo(x+S(y*.012+t*.7)*20+S(y*.03)*8,y);X.lineTo(1900,2600);X.closePath();fs(lin(x,0,x+420,0,'#FFB3C1','#F2708F','#C93F6B'),14);
  for(let i=0;i<9;i++)path(`M${x+110+i%2*70},${-60+i*220} q70,-60 130,0`,null,12,'rgba(170,30,80,.35)')}
function bigAcid(x,y,s,t,o={}){at(x,y,s,o.r||0,()=>{const w=k=>S(t*5+k)*12;
  path(`M-520,520 C-560,120 -470,-190 -240,-330 C-60,-440 190,-440 300,-270 C350,-190 300,-140 220,-150 C300,-60 330,80 300,250 C290,400 330,470 420,520Z`,lin(-300,-400,200,500,'#E4FF72','#A6E62C','#4DA31C'),18);
  path(`M-330,-160 C-260,-270 -120,-340 10,-346`,null,22,'rgba(255,255,255,.7)');for(let i=0;i<7;i++)el(-380+rnd(i)*300,60+rnd(i*3)*380+w(i),16+rnd(i)*22,16+rnd(i)*22,'rgba(240,255,170,.6)',5,'#DDF99A');
  at(40,-150,1,0,()=>{eyes(88,68,{ang:.45,lx:.8,ly:.1,px:.4})});
  const j=o.jaw||0;path(`M-120,20 C0,-30 200,-30 300,10 C320,${120+j*120} 180,${190+j*150} 40,${180+j*130} C-70,${170+j*100} -140,${100+j*40} -120,20Z`,'#24520F',14);
  for(let i=0;i<6;i++)poly([[-92+i*66,6-S(i*.6)*14],[-36+i*66,2-S(i*.6)*14],[-62+i*66,84+(i%2)*22]],'#fff',9);for(let i=0;i<4;i++)poly([[-50+i*74,150+j*118],[4+i*74,166+j*120],[-20+i*74,92+j*96]],'#fff',9)})}
function s3(t){const fz=21.45,q=Math.min(t,fz),e=out(P(t,16.65,17));
  if(t<=fz||!FZ)g(()=>{
   const z=1.25-.25*e+(q>18.2?.1*P(q,18.2,21.4):0);
   if(q<18.1)cam(540,960,z,0,()=>{cave(q);sea(q,1150,1);acid(540,860+S(q*4)*20,250,q,{calm:0,lx:S(q*3)*.8,sy:1+S(q*8)*.03,mouth:'smirk'});acid(180,1090,90,q);acid(900,1110,100,q)});
   else cam(560+S(q*50)*6*P(q,20,21.4),940,z,0,()=>{cave(q);wall(820,q);const l=io(P(q,18.15,18.7)),a=P(q,19.6,21.45);sea(q,1230,1.2);
     bigAcid(mix(-380,330,l)+a*70-S(P(q,20,20.7)*PI)*70,mix(1000,840,l),1.12+a*.08,q,{jaw:.25+.45*Math.abs(S(q*5)),r:-.05+a*.1});sea(q+2,1330,1.2);
     at(940,700,1,0,()=>{eyes(46,38,{lx:-.9,px:.28,bl:blinks(q)});for(const s of[-1,1])path(`M${s*76},-62 L${s*22},-78`,null,12);path('M-34,86 q11,-18 22,0 q11,18 22,0 q11,-18 22,0',null,10);path('M96,-60 q-16,30 0,38 q16,-8 0,-38Z','#8FE3FF',5)})});
  });
  if(t>fz){if(!FZ){FZ=document.createElement('canvas');FZ.width=W;FZ.height=H;FZ.getContext('2d').drawImage(C,0,0)}g(()=>{X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);X.filter=`grayscale(${.75*P(t,fz,fz+.15)}) brightness(${1-.35*P(t,fz,fz+.2)})`;X.drawImage(FZ,0,0)})}
  if(t>fz){const k=pop(t,fz+.05,.5),b=t>23.75?S((t-23.75)*22)*.28*Math.exp(-(t-23.75)*4):0;glow(540,720,800,'rgba(255,215,60,.65)',P(t,fz,fz+.3));rays(540,720,14,1500,t*.7,'rgba(255,240,150,.16)');at(540,720,[k*(1+b),k*(1-b)],S(t*2.2)*.07,()=>T('?',0,0,820,'#FFE14A',70));for(let i=0;i<10;i++)star4(120+rnd(i)*840,240+rnd(i*3)*960,Math.max(0,S(t*4+i*2))*44,'#fff')}}
/* ================= 4 ================= */
function gelTop(x,t,q){return S(x*.011+t*2.2)*13*q+S(x*.023-t*1.6)*7*q}
function lining(t,k,o={}){// төменгі қабырға + гель. k 0..1
  const y=o.y||1010;X.fillStyle=lin(0,y,0,y+700,'#FFB3C1','#E8628A','#A92F63');X.fillRect(-900,y,3000,1700);
  for(let r=0;r<4;r++)for(let i=-3;i<11;i++){const x=i*170+(r%2)*85,yy=y+20+r*150;rr(x+6,yy,158,138,46,r?'#F78CA6':'#FFB9C6',9,'#C64A78');el(x+84,yy+72,26,22,'#D9537F',0)}
  if(k>0){const h=190*k;X.beginPath();X.moveTo(-900,y+16);for(let x=-900;x<=2100;x+=18)X.lineTo(x,y-h+gelTop(x,t,k)*(o.wob||1)+(o.dent?o.dent(x):0));X.lineTo(2100,y+16);X.closePath();g(()=>{X.globalAlpha=.86;fs(lin(0,y-h,0,y,'#D8FAFF',GEL,GEL2),0)});X.beginPath();for(let x=-900;x<=2100;x+=18){const yy=y-h+gelTop(x,t,k)*(o.wob||1)+(o.dent?o.dent(x):0);x==-900?X.moveTo(x,yy):X.lineTo(x,yy)}fs(null,13);
   X.beginPath();for(let x=-900;x<=2100;x+=18){const yy=y-h+24+gelTop(x,t,k)*(o.wob||1)+(o.dent?o.dent(x):0);x==-900?X.moveTo(x,yy):X.lineTo(x,yy)}fs(null,12,'rgba(255,255,255,.9)');
   for(let i=0;i<16;i++)el(-100+i*86+S(t+i)*8,y-h*(.2+rnd(i)*.45),(6+rnd(i*3)*14)*k,(6+rnd(i*3)*14)*k,'rgba(255,255,255,.6)',0)}}
function s4(t){
  if(t<28.95){// микроскоп
   const z=io(P(t,26.2,28.5));bg('#1B1033');const R=mix(1500,470,out(P(t,24.5,25.1)));const inR=R+inn(P(t,28.55,28.95))*1300;
   g(()=>{X.beginPath();X.arc(540,760,inR,0,TAU);X.clip();cam(540,mix(860,960,z),mix(1.05,1.0,z),0,()=>{at(540,960,1,0,()=>{X.translate(-540,-960)});if(t<26.4){cave(t);wall(700,t);sea(t,1300,1)}
     else{const z2=P(t,26.4,28.9);cam(540,900,mix(.55,1,out(z2)),(1-out(z2))*.25,()=>{bg('#FFC2CF');lining(t,.0+.55*P(t,27.3,28.9),{y:960});for(let i=0;i<4;i++)cell(170+i*250,860,.86*pop(t,27+i*.22,.4),t+i,{aR:[2,2.2]})})}});
     if(t>26.3&&t<26.55){X.globalAlpha=1-P(t,26.4,26.55);X.fillStyle='#fff';X.fillRect(0,0,W,H);X.globalAlpha=1}
     X.fillStyle=rad(540,760,480,'rgba(0,0,0,0)','rgba(0,0,0,0)','rgba(20,0,50,.35)');X.fillRect(0,0,W,H)});
   X.beginPath();X.arc(540,760,inR+24,0,TAU);fs(null,50,INK);X.beginPath();X.arc(540,760,inR+24,0,TAU);fs(null,28,'#8E6BD8');
   if(t<28.6){X.beginPath();X.arc(540,760,R-40,1.1*PI,1.4*PI);fs(null,18,'rgba(255,255,255,.55)');at(540,760,1,t*.6,()=>{for(let i=0;i<4;i++){X.rotate(PI/2);path(`M0,${-R+30} L0,${-R+80}`,null,10,'#fff')}})}
   if(t>27.25)label('ҚОРҒАНЫС ШЕБІ',540,240,86,mix(2.2,1,out(P(t,28.05,28.3)))*(t>28.05?1:0)*(1-inn(P(t,28.75,28.95))),'#fff','#2D8FE0');return}
  const e=out(P(t,28.95,29.3)),k=.25+.75*P(t,29.4,33.6);cam(mix(480,600,P(t,29,34.3)),960,1.2-.2*e,S(t*.8)*.01,()=>{bg(lin(0,0,0,1100,'#FFD9C9','#FF9FB4'));for(let i=0;i<5;i++)path(`M-300,${120+i*150} C200,${40+i*150} 700,${240+i*150} 1500,${90+i*150}`,null,26,'rgba(230,80,120,.14)');
   // фондағы қышқыл
   lining(t,k,{y:1100,wob:1+S(t*9)*.25});
   const Y=1100-190*k-70;[[170,1.32,0],[910,1.32,2]].forEach(([x,s,i])=>{const f=i==2;cell(x,Y+gelTop(x,t,k)-46*s,s*pop(t,29+i*.2,.35),t*1.2,{flip:f,...(i==1?{aR:[2.4+S(t*9)*.25,2.7],aL:[-2.4+S(t*9)*.25,-2.7]}:{aR:[1.35+S(t*8+i)*.12,1.5+S(t*8+i)*.12],aL:[-.9,.9],lx:.6,ly:.5,tool:GUN})});
     // бүрку
     const d=f?-1:1;if(i!=1)for(let j=0;j<12;j++){const q=(t*2.2+j/12+i*.3)%1;const gx=x+d*(255+q*170)*s,gy=Y-46*s+30+q*q*150+(rnd(j)-.5)*70*q;X.globalAlpha=(1-q*.55);el(gx,gy,(12+q*24)*s,(11+q*20)*s,GEL,6,GEL2);X.globalAlpha=1}});
   for(let i=0;i<5;i++)star4(80+rnd(i)*940,Y+140+rnd(i*4)*90,Math.max(0,S(t*5+i*2))*34,'#fff');
   if(t>32.75)label('ШЫРЫШТЫ ҚАБАТ',mix(480,600,P(t,29,34.3)),400,86,mix(2.4,1,out(P(t,32.84,33.06)))*(t>32.84?1:0),'#fff','#1E9BD1')})}
/* ================= 5 ================= */
const JMP=[[36.5,250,1],[36.85,800,-1],[37.2,540,-1],[37.5,200,1],[37.75,840,-1],[38.1,560,1],[38.35,300,1],[38.7,880,-1],[38.95,600,1]];
function shield(s,t){at(0,0,s,0,()=>{path('M0,-230 C70,-180 150,-165 200,-165 C205,20 150,170 0,250 C-150,170 -205,20 -200,-165 C-150,-165 -70,-180 0,-230Z',lin(-200,-200,200,200,'#E6FCFF',GEL,GEL2),18);path('M0,-180 C56,-142 116,-128 158,-126 C158,20 116,130 0,196Z','rgba(255,255,255,.35)',0);path('M-70,10 L-18,68 L86,-62',null,46,INK);path('M-70,10 L-18,68 L86,-62',null,26,'#fff')})}
function s5(t){const e=out(P(t,34.4,34.7));
  if(t<36.4){bg(rad(540,820,1300,'#C9F6FF','#4CC3F0','#2461B8'));rays(540,820,18,1700,t*.5,'rgba(255,255,255,.28)');cam(540,960,1.3-.3*e+.06*P(t,35,36.4),0,()=>{lining(t,1,{y:1420});at(540,800+S(t*3)*12,1,S(t*2)*.05,()=>shield(1.7*pop(t,34.45,.45),t));cell(170,1130,.95*pop(t,34.7,.35),t,{aR:[2.4,2.7],aL:[-.6,.9]});cell(910,1130,.95*pop(t,34.85,.35),t+.5,{flip:1,aR:[2.4,2.7],aL:[-.6,.9]});const k=P(t,35.6,36.1);if(k>0&&k<1){g(()=>{X.beginPath();X.rect(0,300,1080,1000);X.clip();X.globalAlpha=.7;poly([[-200+k*1400,300],[-60+k*1400,300],[-360+k*1400,1300],[-500+k*1400,1300]],'#fff',0)})}});return}
  const roll=t>39.3,tilt=io(P(t,39.2,39.8))*-.2;cam(540,960,1+.0*t+.05*P(t,36.4,39)+(roll?.08:0),0,()=>{bg(lin(0,0,0,1300,'#FFC4CE','#FF92AA'));for(let i=0;i<5;i++)path(`M-300,${60+i*150} C200,${160+i*150} 700,${-10+i*150} 1500,${120+i*150}`,null,26,'rgba(220,60,110,.14)');
   g(()=>{X.translate(540,1060);X.rotate(tilt);X.translate(-540,-1060);
    const dent=x=>{let d=0;for(const [a,cx] of JMP){const k=t-a;if(k>0&&k<.9)d+=Math.exp(-Math.pow((x-cx)/120,2))*85*Math.exp(-k*5.5)*Math.cos(k*19)}return d};
    lining(t,1,{y:1230,dent:roll?0:dent});cell(330,1345,.62,t,{aR:[2.6,2.8],aL:[-2.6,-2.8]});cell(760,1345,.62,t+.4,{aR:[2.6,2.8],aL:[-2.6,-2.8]});
    const top=1040;
    if(!roll)JMP.forEach(([a,x,d],i)=>{const k=t-a;if(k<-.45||k>1.1)return;if(k<0){const q=(k+.45)/.45;acid(x-d*(1-q)*260,mix(60,top-86,q*q),92,t,{sy:1.12,sx:.92,r:d*(1-q)*.5,ly:.8})}
      else if(k<.09)acid(x,top-50+S(k/.09*PI)*50,92,t,{sx:1.35,sy:.62,mouth:'o'});else{const q=(k-.09);acid(x+d*q*620,top-86-q*1500+1050*q*q,92*(1-q*.1),t,{r:d*q*13,mouth:'o',dizzy:q>.15})}
      if(k>0&&k<.45){for(let j=0;j<9;j++){const an=-PI*(j+.5)/9;const r1=110+k*330;path(`M${x+Math.cos(an)*r1},${top+S(an)*r1*.8} l${Math.cos(an)*50*(1-k*2)},${S(an)*44*(1-k*2)}`,null,12,'#fff')}if(i%4==0)at(cl(x-d*190,250,830),top-330,pop(t,a,.2),-.1*d,()=>T('БОИНГ!',0,0,84,'#fff',24,'#1E7FC0'))}});
    else for(let i=0;i<7;i++){const a=39.45+i*.42,k=t-a;if(k<0)continue;const x=960-k*k*300-k*330;if(x>-260)acid(x,top-78+gelTop(x,t,1),88-i%2*14,t,{r:-(960-x)/80,dizzy:1,mouth:'o'});for(let j=1;j<4;j++)path(`M${x+110+j*30},${top-130+j*32} l${70},0`,null,9,'rgba(255,255,255,.85)')}});
   if(roll)for(let i=0;i<6;i++)star4(200+rnd(i)*760,700+rnd(i*3)*330,Math.max(0,S(t*5+i*2))*36,'#fff');
   if(roll&&t>40.1)at(700,400,pop(t,40.18,.3),.08,()=>T('СЫРҒ-Ғ!',0,0,112,'#fff',28,'#1E7FC0'));if(t>41&&t<42.6)0})}
/* ================= 6 ================= */
function s6(t){const e=out(P(t,42.5,42.8));
  if(t<44.85||(t>=48.05&&t<51.7)){// қабырғадағы жасушалар қатары
   const rep=t>=48.05;cam(540,960,1.2-.2*(rep?out(P(t,48.05,48.35)):e)+.05*P(t,43,44.8),0,()=>{bg(lin(0,0,0,1200,'#FFE3B8','#FFB0A8'));rays(540,rep?760:500,16,1700,t*.25,'rgba(255,255,255,.25)');
    if(!rep){lining(t,.8,{y:1180});for(let i=0;i<3;i++){const old=i==1;cell(210+i*330,880,old?1.2:1,t*(old?.4:1),{old,still:old,aR:old?[.2,.1]:[.6,.4],aL:old?[-.2,-.1]:[-.6,-.4],lx:old?0:(i?-.8:.8)})}for(let i=0;i<3;i++){const k=(t*.6+i/3)%1;X.globalAlpha=S(k*PI);T('Z',650+k*110,740-k*230,50+k*50,'#fff',14);X.globalAlpha=1}}
    else{at(540,760,1.3+S(t*4)*.02,0,()=>{g(()=>{X.globalAlpha=.4;glow(0,0,520,'rgba(255,240,150,.9)')});path(STOM,PK,18);g(()=>{X.clip(new Path2D(STOM));X.beginPath();X.moveTo(-400,400);for(let x=-400;x<=400;x+=20)X.lineTo(x,90+S(x*.03+t*4)*12);X.lineTo(400,400);fs(G1,11)});path(STOM,null,40,INK);path(STOM,null,22,GEL);const k=P(t,49.9,51.3);
       at(0,-40,1,0,()=>{eyes(58,40,{bl:blinks(t),ly:.1});path('M-44,54 C-20,68 20,68 44,54 C38,104 -38,104 -44,54Z','#8A1C44',9)});
       g(()=>{at(-190,-50,1,.5,()=>{if(k<.95){rr(-54,-20,108,40,16,'#FFE3B0',8);for(const q of[-32,32])el(q,0,5,5,'#C98F4A',0);rr(-20,-20,40,40,6,'#FFD08A',5)}})})});
     cell(150,1130,.86,t*1.6,{aR:[2.2+S(t*13)*.5,2.4+S(t*13)*.5],aL:[-.7,.8],tool:()=>{limb([[0,16],[0,-60]],13,'#A9713C');rr(-40,-90,80,40,9,'#9AA7BE',8)}});cell(930,1130,.86,t*1.6+1,{flip:1,aR:[1.5,1.7],aL:[-.9,.9],tool:GUN});cell(540,1230,.8,t*1.6+2,{aR:[2.6,2.8],aL:[-2.6,-2.8]});
     sparkle(540,760,P(t,50.9,51.7),1.6)}});return}
  if(t<46.7){// күнтізбе
   const d=Math.min(5,1+Math.floor(cl((t-44.95)/1.3)*4.999)),fr=cl(((t-44.95)/1.3*5)%1);bg(rad(540,780,1300,'#FFF1B8','#FFC04A','#FF7F5C'));rays(540,780,18,1700,t*.8,'rgba(255,255,255,.35)');cam(540,960,1.2-.2*out(P(t,44.85,45.05)),S(t*3)*.02,()=>{at(540,760,1.1,0,()=>{for(let i=2;i>0;i--)rr(-300+i*12,-330+i*14,600,700,44,'#E8DFF5',11);rr(-300,-330,600,700,44,'#fff',16);T(String(d),0,60,430,d>=3?'#FF4D6D':'#3F6FE0');T('КҮН',0,290,100,INK);
     if(d<5||fr<.6)g(()=>{const q=P(fr,0,.55);if(d>1&&q<1){X.translate(q*520,-q*620);X.rotate(q*1.3);X.globalAlpha=1-q*.6;rr(-300,-210,600,580,40,'#FFF7E4',12);T(String(d-1),0,60,430,d>3?'#FF4D6D':'#3F6FE0')}});
     rr(-300,-330,600,130,44,'#FF4D6D',16);for(const q of[-170,0,170])rr(q-16,-380,32,96,16,'#C9C4DD',9)});
     if(t>45.6)label('3–5 КҮН САЙЫН',540,300,84,mix(2.2,1,out(P(t,45.62,45.84))),'#FFE14A',INK)});return}
  // ауысу + бестік
  const hf=47.45,ex=io(P(t,46.95,47.3));const hot=P(t,hf,hf+.12);bg(lin(0,0,0,1300,'#C7F3FF','#FFD9E2'));rays(540,800,18,1700,t*.6,'rgba(255,255,255,.5)');const z=1.05+.08*P(t,47.2,47.5);cam(540+(t>hf&&t<hf+.2?S(t*90)*10:0),960,z,0,()=>{lining(t,.6,{y:1240});
   const up=t<hf?P(t,47.1,hf):1;cell(mix(300,300,ex),950,1.25,t*.5,{old:1,smile:t>47.2,still:1,aR:[mix(.3,2.0,up),mix(.2,2.5,up)],aL:[-.3,-.1],lx:.8,ly:-.1});
   cell(mix(1500,790,out(P(t,46.65,46.95))),950,1.35,t*1.6,{flip:1,aR:[mix(.6,2.0,up),mix(.4,2.5,up)],aL:[-1.6,-2.4],lx:.8});for(let i=0;i<7;i++)star4(650+rnd(i)*380,560+rnd(i*3)*560,Math.max(0,S(t*6+i*2))*42,'#fff');
   const k=P(t,hf,hf+.5);if(k>0&&k<1){for(let i=0;i<12;i++){const a=i*TAU/12;path(`M${545+Math.cos(a)*(80+k*230)},${720+S(a)*(80+k*230)} l${Math.cos(a)*80*(1-k)},${S(a)*80*(1-k)}`,null,16,'#FFE14A')}}
   if(t>hf)at(540,470,pop(t,hf,.25),-.06,()=>T('БЕС!',0,0,170,'#FFE14A',36))})}
/* ================= 7 ================= */
function s7(t){const zin=io(P(t,56.55,57.15))*(1-io(P(t,58.35,58.8))),e=out(P(t,51.7,52.1)),fin=t>58.5;
  bg(lin(0,0,0,1700,'#7FD8FF','#D3F5FF','#C9F2A0'));rays(860,260,16,1900,t*.15,'rgba(255,255,255,.35)');
  const fk=io(P(t,58.4,58.9));cam(540,mix(960,1120,zin)-fk*150,(1.14-.14*e)*(1+zin*1.35)*(1+.03*P(t,52,56))*(1-.08*fk),0,()=>{el(870,250,100,100,'#FFE14A',0);
   for(let i=0;i<3;i++){const x=(i*460+t*30)%1500-200,y=190+i*110;el(x,y,110,42,'#fff',0);el(x+50,y-30,66,46,'#fff',0)}
   path('M-600,1420 C100,1300 900,1310 1800,1430 L1800,2700 L-600,2700Z','#7ED957',14);for(let i=0;i<9;i++)at(60+i*125,1490+i%3*110,1,0,()=>{for(let k=0;k<5;k++)el(Math.cos(k*1.257)*20,S(k*1.257)*20,13,13,['#fff','#FFB3D1','#FFE9A0'][i%3],4);el(0,0,10,10,'#FFC629',3)});
   el(540,1440,300,46,'rgba(30,90,20,.35)',0);
   const bite=55.95,bt=P(t,55.6,bite),aw=P(t,56.1,56.5);const hold=t<53?0:1;
   const ax=mix(300,112,bt)+aw*200,ay=mix(-150,-272,bt)+aw*140;
   at(540,1000,1,0,()=>body(t,{rub:t>58.7,happy:t>58.6,mouth:t<55.3?'smile':t<bite?'open':t<57?'chew':'smile',chew:t*14,bl:blinks(t),lx:t<56?.6:0,ly:t>56.5?.5:0,up:.4,
     window(){el(0,60,176,176,'#EAFBFF',14);g(()=>{X.beginPath();X.arc(0,60,168,0,TAU);X.clip();X.fillStyle=rad(0,60,190,'#FFD9E0','#FF8FA9');X.fillRect(-200,-130,400,400);X.beginPath();X.moveTo(-200,260);for(let x=-200;x<=200;x+=16)X.lineTo(x,178+S(x*.04+t*4)*7);X.lineTo(200,260);fs(GEL,8);[[-92,0],[0,1],[92,2]].forEach(([x,i])=>cell(x,112+(i==1?16:0),i==1?.62:.5,t*1.5+i,{aR:[2.5+S(t*10+i)*.35,2.7+S(t*10+i)*.35],aL:i==1?[-2.5-S(t*10)*.35,-2.7]:[-.6,-.3]}))});X.beginPath();X.arc(0,60,150,1.1*PI,1.4*PI);fs(null,13,'rgba(255,255,255,.8)')},
     armR(){limb([[168,-120],[286,-50],[ax,ay+60]],52,'#FFD3AC');limb([[158,-130],[232,-84]],74,'#FFC21F');at(ax,ay,1,-.1,()=>{X.scale(-1,1);apple(.95,t>=bite)});el(ax+44,ay+58,34,28,'#FFD3AC',9)}}));
   if(t>bite&&t<bite+.6){const k=P(t,bite,bite+.6);for(let i=0;i<9;i++){const a=i*.7;el(640+Math.cos(a)*k*230,690+S(a)*k*150+k*k*260,11,9,'#FFF3D0',4)}at(275,400,pop(t,bite,.2),-.14,()=>T('ҚЫТЫР!',0,0,84,'#fff',26,'#E03A45'))}
   if(fin)for(let i=0;i<9;i++){const k=(t*.45+i/9)%1;X.globalAlpha=S(k*PI);at(540+(i%2?1:-1)*(320+rnd(i)*170),1250-k*750,.7+rnd(i)*.6,S(t*3+i)*.3,()=>path('M0,34 C-70,-14 -36,-64 0,-30 C36,-64 70,-14 0,34Z',i%2?'#FF5C8A':'#4DD977',8));X.globalAlpha=1}});
  if(t>58.6)at(540,270,mix(2.2,1,out(P(t,58.62,58.88)))*(1+S(t*4)*.015),-.03,()=>{rr(-430,-150,860,280,70,'#1FAF5A',18,'#fff');T('РАҚМЕТ,',0,-58,120,'#fff',0);T('АСҚАЗАН!',0,62,128,'#FFF07A',0)})}
/* ---------- субтитр ---------- */
const KEY=/^(зертхана|темірді|қышқылы|алманы|нанды|микробтарды|сұрақ|қышқыл|неге|қорғаныс|жасушалар|шырышты|сауыт|домалайды|үш-бес|жаңасына|жөндеп|ақылды|қорғаушыларға|рақмет)[^\p{L}]*$/u;
let CH=[];function chunks(){CH=[];let c=[];WORDS.forEach((w,i)=>{c.push(w);const n=WORDS[i+1],len=c.map(q=>q.w).join(' ').length;if(!n||n.seg!=w.seg||/[.!?:,]$/.test(w.w)&&len>9||c.length>=4||len+n.w.length>21){CH.push(c);c=[]}});}
function subs(t){const i=CH.findIndex((c,k)=>t>=c[0].s-.05&&t<(CH[k+1]?Math.min(CH[k+1][0].s-.05,c[c.length-1].e+.35):c[c.length-1].e+.3));if(i<0)return;const c=CH[i];let sz=78;X.font=`900 ${sz}px M`;const lines=[[]];let w=0;c.forEach(q=>{const m=X.measureText(q.w).width;if(w+m>900&&lines[lines.length-1].length){lines.push([]);w=0}lines[lines.length-1].push({...q,m});w+=m+30});
 const k=.86+.14*back(P(t,c[0].s-.05,c[0].s+.12));at(540,1530,k,0,()=>lines.forEach((l,j)=>{let tot=l.reduce((a,q)=>a+q.m+30,-30),x=-tot/2,y=(j-(lines.length-1)/2)*96;const f=Math.min(1,940/tot);g(()=>{X.scale(f,1);l.forEach(q=>{const on=t>=q.s-.04,cur=on&&t<q.e,b=cur?1+.09*S(P(t,q.s-.04,q.s+.2)*PI):1;at(x+q.m/2,y,b,0,()=>{T(q.w,0,6,sz,INK,28);T(q.w,0,0,sz,KEY.test(q.w)&&on?'#FFE14A':on?'#fff':'#CFC3E6',22)});x+=q.m+30})})}))}
const CUTS=[8.2,16.65,18.1,24.45,28.95,34.4,36.4,42.5,44.85,46.65,48.05,51.7];
function draw(t,sub=true){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.filter='none';X.clearRect(0,0,W,H);
 (t<8.2?s1:t<16.65?s2:t<24.45?s3:t<34.4?s4:t<42.5?s5:t<51.7?s6:s7)(t);
 const v=X.createRadialGradient(540,900,750,540,960,1300);v.addColorStop(0,'rgba(60,0,40,0)');v.addColorStop(1,'rgba(60,0,40,.25)');X.fillStyle=v;X.fillRect(0,0,W,H);
 for(const c of CUTS){const d=t-c;if(d>=0&&d<.15){X.globalAlpha=(1-d/.15)*.55;X.fillStyle='#fff';X.fillRect(0,0,W,H);X.globalAlpha=1}}
 if(sub)subs(t)}
function cover(){X.setTransform(1,0,0,1,0,0);X.filter='none';const t=1.45;cave(t);wall(860,t);sea(t,1330,1.1);bigAcid(330,1120,1.05,t,{jaw:.5,r:.04});sea(t+2,1500,1.1);at(955,1010,1,0,()=>{eyes(44,38,{lx:-.9,px:.28});for(const s of[-1,1])path(`M${s*76},-62 L${s*22},-78`,null,12);path('M-34,86 q11,-18 22,0 q11,18 22,0 q11,-18 22,0',null,10)});cell(830,1420,1.15,t,{flip:1,aR:[1.5,1.7],aL:[-.9,.9],tool:GUN,lx:.6});
 X.fillStyle=lin(0,0,0,760,'rgba(70,5,50,.92)','rgba(70,5,50,0)');X.fillRect(0,0,W,760);T('АСҚАЗАН',540,250,166,'#FFE14A',38);T('ӨЗІН НЕГЕ',540,410,124,'#fff',32);T('ЕРІТПЕЙДІ?',540,560,136,'#C6FF4A',34)}
async function init(){const j=await(await fetch('words.json')).json();WORDS=j.words;DUR=j.dur;chunks();await Promise.all(['ҚӘАҢ','Aa1–'].map(s=>document.fonts.load('900 80px M',s+'АБ')));await document.fonts.ready;return DUR}
