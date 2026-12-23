const C=document.getElementById('c'),g=C.getContext('2d'),W=1080,H=1920,PI=Math.PI,S=Math.sin,Q=Math.cos;
const GOLD='#FFCF5A',RED='#D7263D',INK='#13204A',SKIN='#F6C79B';
let D;window.setup=d=>{D=d};
const rnd=i=>{const x=S(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ez=x=>1-Math.pow(1-cl(x),3);
const back=x=>{x=cl(x);return 1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)};
function at(x,y,s,r,f){g.save();g.translate(x,y);g.rotate(r||0);Array.isArray(s)?g.scale(s[0],s[1]):g.scale(s,s);f();g.restore()}
function P(d,fill,st,w){const p=new Path2D(d);if(fill){g.fillStyle=fill;g.fill(p)}if(st){g.strokeStyle=st;g.lineWidth=w||6;g.lineCap=g.lineJoin='round';g.stroke(p)}}
function O(x,y,r,f,ry){g.beginPath();g.ellipse(x,y,r,ry||r,0,0,7);g.fillStyle=f;g.fill()}
function R(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill()}
function lin(y0,y1,...c){const G=g.createLinearGradient(0,y0,0,y1);c.forEach((k,i)=>G.addColorStop(i/(c.length-1),k));return G}
function glow(x,y,r,c,a=1){const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,c);G.addColorStop(1,c.slice(0,7)+'00');g.save();g.globalAlpha*=a;g.fillStyle=G;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function star(x,y,r,f,n=5,k=.45,a=0){g.beginPath();for(let i=0;i<n*2;i++){const q=i%2?r*k:r,b=a-PI/2+i*PI/n;g.lineTo(x+Q(b)*q,y+S(b)*q)}g.closePath();g.fillStyle=f;g.fill()}
// қошқар мүйіз
function orn(x,y,s,c=GOLD,w=7){at(x,y,s,0,()=>P('M0 30 L0 -6 M0 0 C-4 -34 -46 -34 -44 -6 C-42 14 -16 10 -20 -6 M0 0 C4 -34 46 -34 44 -6 C42 14 16 10 20 -6',null,c,w))}
function sky(t,a='#0B1440',b='#1D3479',c='#5566B8'){g.fillStyle=lin(0,1300,a,b,c);g.fillRect(0,0,W,H);
 for(let i=0;i<90;i++){const x=rnd(i)*W,y=rnd(i+200)*950,z=.35+.65*Math.abs(S(t*1.4+i*1.7));g.globalAlpha=z;i%9?O(x,y,1.5+rnd(i+9)*2.5,'#fff'):star(x,y,13,'#FFF3C4',4,.22);g.globalAlpha=1}}
function moon(x,y,r){glow(x,y,r*2.6,'#FFE9A8',.55);O(x,y,r,'#FFF0BE');O(x-r*.3,y-r*.2,r*.17,'#F7DD96');O(x+r*.32,y+r*.28,r*.22,'#F7DD96');O(x+r*.2,y-r*.45,r*.1,'#F7DD96')}
function snow(t,n=130,k=1){for(let i=0;i<n;i++){const d=.4+rnd(i+50)*.9,y=((rnd(i)*2000+t*(110+130*d)*k)%2000)-40,x=rnd(i+400)*W+S(t*.9+i)*30*d;g.globalAlpha=.45+.5*rnd(i+7);O(x,y,3+6*d,'#fff')}g.globalAlpha=1}
function hill(y,h,c0,c1,ph=0,L=900){g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=20)g.lineTo(x,y+S(x/L*2*PI+ph)*h);g.lineTo(W,H);g.closePath();g.fillStyle=lin(y-h,y+500,c0,c1);g.fill()}
function fir(x,y,s,c='#1F6B5B'){at(x,y,s,0,()=>{R(-12,-30,24,40,4,'#5B3A29');for(let i=0;i<3;i++){const w=110-i*28,Y=-25-i*70;P(`M${-w} ${Y} Q0 ${Y+22} ${w} ${Y} L0 ${Y-120}Z`,c);P(`M${-w*.45} ${Y-66} Q0 ${Y-48} ${w*.45} ${Y-66} L0 ${Y-120}Z`,'#F4F9FF')}})}
const LC=['#FFD54A','#FF5470','#5AD1FF','#8CF27C','#FF9BE1'];
function tree(x,y,s,t,lit=1){at(x,y,s,0,()=>{
 if(lit)glow(0,-420,620,'#FFD978',.45*lit);O(0,6,230,'rgba(20,40,100,.25)',30);R(-38,-70,76,80,10,'#6B4430');
 for(let i=0;i<4;i++){const w=285-i*58,Y=-60-i*150,h=265-i*14;P(`M${-w} ${Y} Q${-w*.7} ${Y+42} ${-w*.42} ${Y+12} Q${-w*.2} ${Y+52} 0 ${Y+18} Q${w*.2} ${Y+52} ${w*.42} ${Y+12} Q${w*.7} ${Y+42} ${w} ${Y} Q${w*.3} ${Y-h*.5} 0 ${Y-h} Q${-w*.3} ${Y-h*.5} ${-w} ${Y}Z`,lin(Y-h,Y+40,'#2FA36B','#0F5F4B'));
  P(`M${-w*.8} ${Y-26} Q0 ${Y+45} ${w*.72} ${Y-62}`,null,'#F3C452',7);
  for(let k=0;k<6-i;k++){const u=(k+.5)/(6-i),X=-w*.76+u*w*1.46,YY=(1-u)*(1-u)*(Y-26)+2*u*(1-u)*(Y+45)+u*u*(Y-62)+8,c=LC[(k+i*2)%5],on=lit*cl((lit*9-(i+k*.4))/1.5),b=on*(.55+.45*S(t*5+k*2+i));
   O(X,YY,13,on>.05?c:'#43705F');if(on)glow(X,YY,48,c,.8*b)}
  if(i<3){O(-w*.38,Y-62,23,RED);O(-w*.38-7,Y-70,6,'#ffb3bd');O(w*.3,Y-85,21,'#F0B93A');O(w*.3-6,Y-92,6,'#fff0c0')}}
 if(lit)glow(0,-795,170,'#FFE680',.9*lit);star(0,-790,64,GOLD,5,.45,S(t*2)*.08);star(0,-790,34,'#FFF2BD',5,.45,S(t*2)*.08)})}
function gift(x,y,w,h,c,r){R(x-w/2,y-h,w,h,10,c);R(x-w/2-8,y-h-8,w+16,30,8,c);R(x-13,y-h-8,26,h+8,0,r);P(`M${x} ${y-h-8} C${x-65} ${y-h-75} ${x-75} ${y-h+5} ${x} ${y-h-8} C${x+65} ${y-h-75} ${x+75} ${y-h+5} ${x} ${y-h-8}`,null,r,13)}
function face(t,o={}){const bl=((t+(o.id||0)*.77)%3.1)<.12;
 for(const s of[-1,1]){if(o.joy||bl)P(`M${s*27-13} -2 Q${s*27} ${bl?4:-19} ${s*27+13} -2`,null,'#3A2320',6);else{O(s*27,-6,10,'#3A2320',13);O(s*27+3,-11,4,'#fff')}
  O(s*44,19,14,'rgba(240,90,90,.42)',10);P(`M${s*27-13} -31 Q${s*27} -40 ${s*27+13} -31`,null,o.brow||'#3A2320',o.brow?9:5)}
 if(o.beard)return;O(0,9,7,'#EBA97C',5);const m=o.m===undefined?.6:o.m;P(`M-20 22 Q0 ${26} 20 22 Q14 ${30+m*22} 0 ${30+m*22} Q-14 ${30+m*22} -20 22Z`,'#A3273A');}
function arm(x,y,a,len,c,mit,w=40,cuff='#fff'){at(x,y,1,a,()=>{P(`M0 0 L0 ${len}`,null,c,w);P(`M-6 ${len} L6 ${len}`,null,cuff,w+6);O(0,len+30,24,mit)})}
// бала / ересек: табаны (0,0)
function kid(x,y,s,o,t){at(x,y,s,o.r||0,()=>{const c=o.c,sw=S(t*9+(o.id||0))*.12;
 R(-42,-70,32,62,10,o.pants||'#26315E');R(10,-70,32,62,10,o.pants||'#26315E');R(-52,-24,46,28,13,'#7A3E2A');R(6,-24,46,28,13,'#7A3E2A');
 if(o.braids)for(const q of[-1,1])P(`M${q*52} -290 Q${q*88} -240 ${q*76} -170`,null,'#2B1A18',24);
 arm(-52,-212,(o.al??2.5)+sw,66,c,o.mit||RED);arm(52,-212,-(o.ar??2.5)-sw,66,c,o.mit||RED);
 P('M-52 -238 Q0 -262 52 -238 L74 -66 Q0 -48 -74 -66Z',c);P('M-73 -72 Q0 -52 73 -72',null,'#fff',22);P('M0 -245 L0 -66',null,'rgba(255,255,255,.55)',7);orn(-33,-120,.42,GOLD,9);orn(33,-120,.42,GOLD,9);
 O(0,-312,80,o.skin||SKIN,75);if(o.hair!==0)P('M-78 -318 C-80 -400 80 -400 78 -318 C50 -352 -40 -356 -78 -318Z','#2B1A18');
 at(0,-302,1,0,()=>face(t,o));
 if(o.hat=='tumaq'){P('M-74 -352 C-66 -450 66 -450 74 -352Z',o.hc||'#2B62C9');orn(0,-392,.55,GOLD,8);P('M-78 -350 Q0 -380 78 -350',null,'#8A5A3C',34);for(const q of[-1,1])P(`M${q*80} -345 Q${q*94} -300 ${q*80} -266`,null,'#8A5A3C',30)}
 else if(o.hat=='pom'){P('M-76 -346 C-70 -452 70 -452 76 -346Z',o.hc||RED);P('M-76 -348 Q0 -376 76 -348',null,'#fff',28);O(0,-438,25,'#fff')}
 else if(o.hat=='taqia'){P('M-66 -362 L-56 -412 Q0 -428 56 -412 L66 -362 Q0 -388 -66 -362Z',o.hc||'#7B2CBF');orn(0,-388,.4,GOLD,9)}
 if(o.scarf)P('M-46 -243 Q0 -222 46 -243',null,o.scarf,28);})}
function ayaz(x,y,s,t,o={}){at(x,y,s,S(t*1.6)*.015,()=>{O(0,4,170,'rgba(20,40,100,.25)',22);
 if(!o.nostaff){P('M172 10 L172 -520',null,'#E7B94A',16);star(172,-545,50,'#BDEBFF',6,.4,t*.5);glow(172,-545,130,'#BDEBFF',.8)}
 const wv=o.wave?2.55+S(t*7)*.2:.5;arm(-92,-318,wv,125,RED,'#2458B8',66);
 P('M-88 -355 Q0 -395 88 -355 L150 -14 Q0 26 -150 -14Z',lin(-380,0,'#E8344B','#B0162C'));P('M-147 -20 Q0 20 147 -20',null,'#fff',42);P('M0 -340 L0 0',null,'#fff',34);
 for(const q of[-1,1]){orn(q*78,-85,.85,GOLD,7);}P('M-114 -205 Q0 -178 114 -205',null,GOLD,24);R(-24,-214,48,42,9,'#FFF0B8');
 arm(92,-318,o.nostaff?-.5:-.72,112,RED,'#2458B8',66);
 O(0,-440,92,SKIN,86);
 P('M-93 -442 C-125 -330 -80 -235 0 -212 C80 -235 125 -330 93 -442 C76 -408 46 -408 0 -412 C-46 -408 -76 -408 -93 -442Z','#fff');P('M-40 -330 Q-32 -285 -10 -258 M42 -330 Q34 -285 14 -258',null,'#DCE8F7',7);
 at(0,-452,1.05,0,()=>face(t,{beard:1,brow:'#fff',id:o.id}));const m=o.m??.6;P(`M-20 -388 Q0 -384 20 -388 Q14 ${-376+m*20} 0 ${-374+m*20} Q-14 ${-376+m*20} -20 -388Z`,'#A3273A');
 P('M0 -412 C-24 -436 -64 -414 -74 -388 C-46 -378 -16 -386 0 -402 C16 -386 46 -378 74 -388 C64 -414 24 -436 0 -412Z','#F4F8FF','#DCE8F7',3);O(0,-424,17,'#F0A07C',14);
 P('M-92 -492 C-84 -630 84 -630 92 -492Z',lin(-610,-490,'#E8344B','#B0162C'));orn(0,-548,.75,GOLD,8);P('M-94 -494 Q0 -530 94 -494',null,'#fff',46);O(0,-606,27,'#fff')})}
function aqsha(x,y,s,t,o={}){at(x,y,s,S(t*1.6+1)*.015,()=>{O(0,4,130,'rgba(20,40,100,.25)',18);
 arm(70,-262,o.wave?-2.5-S(t*7+1)*.2:-.45,98,'#7CC4F5','#fff',50);arm(-70,-262,.45,98,'#7CC4F5','#fff',50);
 P('M-62 -298 Q0 -322 62 -298 Q74 -170 128 -12 Q0 24 -128 -12 Q-74 -170 -62 -298Z',lin(-300,0,'#A9DEFF','#4C9BE6'));P('M-125 -18 Q0 18 125 -18',null,'#fff',36);P('M0 -290 L0 0',null,'#fff',24);
 for(const q of[-1,1]){orn(q*62,-78,.72,'#fff',7);P(`M${q*66} -372 Q${q*94} -290 ${q*66} -190`,null,'#2B1A18',27);O(q*65,-186,15,'#FF6F91')}P('M-52 -297 Q0 -270 52 -297',null,'#fff',32);
 O(0,-378,78,SKIN,75);P('M-77 -382 C-78 -462 78 -462 77 -382 C40 -424 -40 -424 -77 -382Z','#2B1A18');at(0,-368,1,0,()=>face(t,{id:3,m:o.m}));
 P('M-74 -420 L-54 -470 L-30 -462 L0 -535 L30 -462 L54 -470 L74 -420 Q0 -456 -74 -420Z',lin(-530,-420,'#DDF3FF','#69B4F2'),'#fff',6);star(0,-472,19,GOLD);P('M-76 -418 Q0 -452 76 -418',null,'#fff',26)})}
function snowman(x,y,s,t){at(x,y,s,S(t*3)*.04,()=>{P('M-70 -210 L-150 -275 M70 -210 L150 -285',null,'#6B4430',11);O(0,-80,100,'#F3F8FF',90);O(0,-215,74,'#fff');O(0,-325,58,'#fff');for(const Y of[-240,-200,-100])O(0,Y,8,INK);O(-20,-337,7,INK);O(20,-337,7,INK);P('M0 -326 L48 -314 L0 -308Z','#FF8A3C');P('M-22 -300 Q0 -282 22 -300',null,INK,5);P('M-52 -272 Q0 -250 52 -272 M34 -262 L48 -190',null,RED,24);P('M-50 -366 L-40 -440 L40 -440 L50 -366Z','#2B62C9');P('M-62 -366 L62 -366',null,'#1c4696',14)})}
function yurt(x,y,s,t){at(x,y,s,0,()=>{glow(0,-90,330,'#FFC860',.35);P('M-180 0 L-190 -130 L190 -130 L180 0Z','#EFE6D6');P('M-198 -126 Q-120 -262 -34 -276 L34 -276 Q120 -262 198 -126Z','#FBF6EC');P('M-198 -128 Q-120 -262 -34 -276 L34 -276 Q120 -262 198 -128 Q150 -190 60 -205 Q0 -185 -70 -207 Q-150 -180 -198 -128Z','#fff');R(-188,-140,376,34,6,RED);for(let i=-4;i<5;i++)if(i)orn(i*42,-122,.32,GOLD,10);R(-42,-106,84,106,6,'#A5472B');R(-31,-95,62,95,4,'#FFC85A');orn(0,-48,.55,'#A5472B',8)})}
function house(x,y,s,c,t){at(x,y,s,0,()=>{R(60,-300,36,90,4,'#8A4B3A');for(let i=0;i<4;i++){const u=(t*.35+i/4)%1;g.globalAlpha=.4*(1-u);O(78+S(u*5)*22,-310-u*160,14+u*30,'#fff');g.globalAlpha=1}R(-120,-165,240,165,6,c);P('M-155 -158 L0 -292 L155 -158Z','#7E3550');P('M-162 -152 L0 -296 L162 -152',null,'#fff',30);for(const q of[-1,1]){glow(q*62,-90,110,'#FFD873',.6);R(q*62-28,-122,56,60,6,'#FFDF86');P(`M${q*62} -122 L${q*62} -62 M${q*62-28} -92 L${q*62+28} -92`,null,'#A8663A',5)}R(-20,-88,40,88,6,'#6B3B2B')})}
function sleigh(x,y,s,t){at(x,y,s,-.1,()=>{
 for(let i=0;i<34;i++){const u=(i/34+t*.5)%1;g.globalAlpha=(1-u);star(-150-u*430,20+S(i*3)*45+u*50,4+12*rnd(i),i%2?GOLD:'#fff',4,.3);g.globalAlpha=1}
 for(let k=0;k<2;k++){const X=230+k*165,b=S(t*9+k)*9;at(X,b,1,0,()=>{for(const q of[-1,1])P(`M${q*38} 25 L${q*38+S(t*11+q+k)*26} 88`,null,'#7A4A30',13);O(0,8,66,'#A9683F',36);P('M44 0 L80 -56',null,'#A9683F',34);O(94,-66,32,'#A9683F',22);O(122,-62,8,RED);O(94,-73,4.5,INK);P('M78 -84 L66 -132 M71 -112 L48 -122 M90 -86 L98 -134 M95 -114 L116 -126',null,'#5B3A29',7);P('M48 14 L68 -26',null,RED,10)})}
 P('M85 -25 L470 -28',null,GOLD,5);
 at(0,30,.42,0,()=>ayaz(0,80,1,t,{nostaff:1,wave:1}));O(-85,-14,52,'#8A5A3C');O(-85,-14,52,'rgba(255,207,90,.25)');
 P('M-150 -30 Q-150 70 -60 70 L70 70 Q118 60 112 -20 Q70 32 0 22 Q-100 22 -150 -30Z',RED,GOLD,7);orn(-20,44,.5,GOLD,9);P('M-150 105 L110 105 Q165 100 158 55 M-90 72 L-90 105 M55 72 L55 105',null,GOLD,10)})}
function garland(y,t,sag=70){for(let j=0;j<3;j++){const x0=j*360,f=u=>[x0+u*360,y+sag*4*u*(1-u)];g.beginPath();for(let u=0;u<=1.01;u+=.05)g.lineTo(...f(u));g.strokeStyle='#274A45';g.lineWidth=7;g.stroke();for(let k=1;k<6;k++){const[X,Y]=f(k/6),c=LC[(k+j)%5];O(X,Y+14,14,c,18);glow(X,Y+14,60,c,.35+.35*S(t*4+k+j))}}}
function burst(x,y,r,c,u,seed=0){if(u<0||u>1)return;const e=ez(u);glow(x,y,r*1.3,c,.45*(1-u));for(let k=0;k<3;k++)for(let i=0;i<22;i++){const a=i/22*2*PI+k*.14+seed,q=r*e*(1-k*.3),X=x+Q(a)*q,Y=y+S(a)*q+u*u*80;g.globalAlpha=(1-u)*(k==1?.75:1);P(`M${x+Q(a)*q*.8} ${y+S(a)*q*.8+u*u*66} L${X} ${Y}`,null,k==1?'#FFF6D0':c,6);O(X,Y,7*(1-u*.5),'#fff')}g.globalAlpha=1}
const FW=[[.1,240,430,240,'#FFD54A'],[.7,840,340,260,'#FF5470'],[1.4,540,250,220,'#5AD1FF'],[2.0,180,680,210,'#8CF27C'],[2.5,900,640,230,'#FF9BE1'],[3.1,380,300,270,'#FFD54A'],[3.8,780,420,250,'#5AD1FF'],[4.4,240,480,240,'#FF5470'],[5.0,850,300,250,'#FFD54A'],[5.7,520,340,270,'#8CF27C'],[6.3,250,600,230,'#FF9BE1']];
function T(s,x,y,px,o={}){g.font=`${o.it?'italic 900':'800'} ${px}px MS`;g.textAlign=o.al||'center';g.textBaseline='alphabetic';g.lineJoin='round';if(o.st){g.strokeStyle=o.st;g.lineWidth=o.w||18;g.strokeText(s,x,y)}g.fillStyle=o.f||'#fff';g.fillText(s,x,y)}
const goldF=(y0,y1)=>lin(y0,y1,'#FFF6C8','#FFD25C','#F0A52E');
function mouth(t){return cl(D.env[Math.round(t*D.fps)]||0)}
const A={
title(l,t,p){sky(t);moon(760,400,150);hill(1130,45,'#7E95DA','#5C74C4',1);fir(110,1190,1.1);fir(985,1200,1.3);fir(250,1165,.7,'#2A7C69');hill(1235,30,'#F2F7FF','#B9CDF3',2.4);
 const e=back(l/.9);ayaz(500,1290+(1-e)*900,1.18,t,{wave:1,m:mouth(t)});aqsha(840,1300+(1-back((l-.35)/.9))*900,.98,t,{m:.6})},
village(l,t,p){sky(t);moon(210,330,105);hill(960,60,'#8FA4E2','#6A82CE',.6);fir(70,1010,.9);fir(985,985,1);house(300,1060,.95,'#D98B5F',t);house(905,1085,.95,'#5E8FCB',t);hill(1120,26,'#E4EDFF','#BFD1F5',2.2);yurt(590,1240,1.12,t);fir(120,1290,1.25,'#1B7A5E');fir(1010,1300,1.05,'#1B7A5E');hill(1290,24,'#FFFFFF','#B9CDF3',4);
 sleigh(-250+p*1100,640-S(p*PI)*130,.92,t)},
tree(l,t,p){sky(t,'#101A52','#2A3C8E','#7A6FC0');hill(1080,40,'#93A8E6','#6A82CE',.2);house(140,1120,.8,'#D98B5F',t);house(960,1125,.8,'#C76B7E',t);hill(1190,24,'#F7FAFF','#B9CDF3',1.6);
 tree(540,1255,1.08,t,cl(l/1.6));gift(265,1300,130,105,'#6C4BD8','#FFD25C');gift(395,1325,100,82,RED,'#fff');gift(815,1305,140,115,'#1E9FB8','#FFD25C');gift(690,1328,92,80,'#F0A52E',RED);
 for(let i=0;i<14;i++){const a=t*.9+i/14*2*PI;g.globalAlpha=.5+.5*S(t*4+i);star(540+Q(a)*(330+40*S(i)),800+S(a)*150+i*9-60,14,'#FFF1B0',4,.28);g.globalAlpha=1}},
kids(l,t,p){sky(t,'#152266','#3A55B4','#9DB2F0');for(let i=0;i<5;i++){const u=(l*.16+i*.21)%1,x=110+i*215+S(t+i)*22,y=930-u*820;g.globalAlpha=S(u*PI);glow(x,y,95,'#FFE58A',.8);star(x,y,40,GOLD,5,.48,S(t+i)*.3);g.globalAlpha=1}
 fir(90,1080,1);fir(1000,1080,1.1);hill(1110,34,'#F7FAFF','#B4C9F2',.8);snowman(592,1080,1.05,t);
 const J=i=>Math.abs(S(t*4.4+i))*62;[[185,1315,1.05,'#F08A2E','tumaq','#2B62C9',0],[455,1350,1.1,'#D7263D','pom','#D7263D',1.3],[725,1345,1.05,'#21A179','tumaq','#D7263D',2.5],[930,1305,1,'#A14BD0','pom','#F0A52E',3.6]].forEach((k,i)=>{O(k[0],k[1]+4,85-J(k[6])*.4,'rgba(30,60,130,.22)',14);kid(k[0],k[1]-J(k[6]),k[2],{c:k[3],hat:k[4],hc:k[5],id:i,joy:1,m:1,braids:i%2,mit:i%2?'#fff':RED,scarf:['#fff','#FFD25C','#FFD25C','#fff'][i],r:S(t*4.4+k[6])*.05},t)})},
home(l,t,p){g.fillStyle=lin(0,1300,'#7A2E45','#B4514E','#D98055');g.fillRect(0,0,W,H);g.globalAlpha=.1;for(let y=0;y<9;y++)for(let x=0;x<7;x++)orn(x*180+(y%2)*90,y*140+60,1,'#fff',7);g.globalAlpha=1;
 g.save();g.beginPath();g.roundRect(330,330,420,430,210);g.clip();g.fillStyle=lin(330,760,'#0F1B55','#4B62B8');g.fillRect(330,330,420,430);O(640,460,42,'#FFF0BE');fir(420,745,.8);hill(735,10,'#fff','#cde',0);snow(t,120);g.restore();g.beginPath();g.roundRect(330,330,420,430,210);g.strokeStyle='#FFE9C9';g.lineWidth=24;g.stroke();P('M540 335 L540 755 M335 560 L745 560',null,'#FFE9C9',12);
 garland(215,t);tree(935,1130,.62,t,1);glow(480,900,700,'#FFD27A',.3);
 kid(190,1330,1.3,{c:'#7A5A3C',hat:'taqia',hc:'#2B4E9E',id:5,joy:1,al:.35,ar:.9,mit:SKIN,m:.5},t);kid(425,1330,1.25,{c:'#C2386B',id:2,braids:1,al:.6,ar:.5,mit:SKIN,m:.6},t);kid(665,1330,1.32,{c:'#2C6FBF',id:7,al:.5,ar:.4,mit:SKIN,m:.6},t);kid(890,1330,1.02,{c:'#F0A52E',hat:'taqia',id:1,joy:1,al:2.4,ar:2.6,mit:SKIN,m:1},t);
 // дастарқан
 P('M20 1165 L1060 1165 L1080 1330 L1080 1920 L0 1920 L0 1330Z','#8E2136');P('M20 1160 L1060 1160 L1085 1250 L-5 1250Z','#FFF6E6');R(-5,1250,1090,26,0,GOLD);for(let i=0;i<9;i++)orn(60+i*120,1318,.9,GOLD,8);R(0,1362,1080,8,0,GOLD);
 O(330,1215,125,'#3E8ED0',26);O(330,1208,112,'#fff',20);[[260,1195],[310,1200],[362,1200],[405,1195],[285,1165],[335,1160],[385,1166],[312,1132],[358,1132]].forEach(b=>{O(b[0],b[1],31,'#D98E36',26);O(b[0]-7,b[1]-8,13,'#F3BC68',8)});
 P('M560 1215 Q515 1120 590 1105 L650 1105 Q725 1120 680 1215Z','#fff');P('M682 1140 Q740 1130 745 1090 M558 1140 Q505 1120 530 1180',null,'#fff',17);O(620,1100,40,'#3E8ED0',12);O(620,1084,11,GOLD);orn(620,1165,.75,'#3E8ED0',8);
 for(const X of[130,820,960]){P(`M${X-48} 1172 Q${X-40} 1226 ${X} 1226 Q${X+40} 1226 ${X+48} 1172Z`,'#fff');O(X,1172,48,'#C98A55',11);P(`M${X-42} 1192 Q${X} 1206 ${X+42} 1192`,null,'#3E8ED0',6);for(let i=0;i<2;i++){g.globalAlpha=.35;P(`M${X-12+i*24} 1150 q${14*S(t*2+i)} -22 0 -42 q${-14*S(t*2+i)} -20 0 -40`,null,'#fff',7);g.globalAlpha=1}}
 O(470,1222,28,'#E23B3B');O(505,1226,26,'#F59A23');O(485,1200,25,'#F59A23')},
final(l,t,p){sky(t,'#0A1038','#1B2A74','#5B4FA8');for(const f of FW){burst(f[1],f[2],f[3],f[4],(l-f[0])/1.5,f[0])}
 hill(1180,34,'#8FA4E2','#6A82CE',.5);tree(540,1290,.62,t,1);hill(1330,22,'#F7FAFF','#B0C6F2',2);ayaz(240,1440,.86,t,{wave:1,m:mouth(t),nostaff:0});aqsha(845,1440,.92,t,{wave:1,m:.7});gift(465,1440,105,85,RED,'#fff');gift(610,1445,120,95,'#6C4BD8',GOLD);
 final_text(t,D.scenes[5].words)}
};
function final_text(t,w,all){const k=i=>all?1:back((t-w[i].s+.05)/.4);const y=430;
 const wd=(s,x,yy,px,i,f)=>{const q=k(i);if(q>0)at(x,yy,q,0,()=>T(s,0,0,px,{st:'#0B1440',w:28,f}))};
 wd('ЖАҢА ЖЫЛ',540,y,138,1>0?0:0,goldF(-105,5));wd('құтты болсын!',540,y+122,98,2,'#fff');
 const q=all?1:back((t-w[w.length-1].e-.1)/.5);if(q>0)at(540,y+305,q*(1+.02*S(t*5)),0,()=>{glow(0,-55,330,'#FFD25C',.5);T('2027',0,0,190,{it:1,st:'#8E1226',w:32,f:goldF(-140,0)})})}
// субтитр: 2–4 сөзден топ, айтылған сөз алтынмен
function subs(t){for(const s of D.scenes){if(s.art=='final')continue;for(let i=0;i<s.chunks.length;i++){const c=s.chunks[i],e=i+1<s.chunks.length?s.chunks[i+1][0].s:s.words[s.words.length-1].e+.7;if(t<c[0].s-.08||t>=e-.08)continue;
 let px=84;const m=()=>{g.font=`800 ${px}px MS`;return c.map(w=>g.measureText(w.w).width)};let ws=m(),sp=px*.3;while(ws.reduce((a,b)=>a+b)+sp*(c.length-1)>850){px-=2;ws=m();sp=px*.3}
 const tot=ws.reduce((a,b)=>a+b)+sp*(c.length-1),q=.85+.15*back((t-c[0].s+.08)/.25);at(540,1500,q,0,()=>{R(-tot/2-42,-px-12,tot+84,px+62,40,'rgba(11,20,64,.86)');let x=-tot/2;c.forEach((w,j)=>{const on=t>=w.s-.04;T(w.w,x,0,px,{al:'left',f:on?(w.a?GOLD:'#fff'):'rgba(255,255,255,.5)'});x+=ws[j]+sp})})}}}
function scene(i,t){const s=D.scenes[i];g.save();const l=t-s.t0,p=cl(l/(s.t1-s.t0)),z=1+.045*p;g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000);A[s.art](l,t,p);g.restore()}
window.draw=t=>{g.globalAlpha=1;let i=D.scenes.findIndex(s=>t<s.t1);if(i<0)i=D.scenes.length-1;const s=D.scenes[i],TR=.55;
 if(i&&t<s.t0+TR){scene(i-1,t);const r=ez((t-s.t0)/TR)*1250;g.save();g.beginPath();g.arc(540,900,r,0,7);g.clip();scene(i,t);g.restore();g.beginPath();g.arc(540,900,r,0,7);g.strokeStyle='#fff';g.lineWidth=26;g.stroke()}else scene(i,t);
 if(s.art!='home')snow(t);subs(t);
 const a=t<.4?1-t/.4:t>D.dur-.5?1-(D.dur-t)/.5:0;if(a>0){g.globalAlpha=cl(a);g.fillStyle='#070D2B';g.fillRect(0,0,W,H);g.globalAlpha=1}};
window.cover=()=>{const t=2.2;sky(t);moon(890,210,95);burst(190,250,190,'#FF5470',.35);burst(540,190,160,'#5AD1FF',.4,1);hill(1080,45,'#8FA4E2','#6A82CE',1);tree(800,1330,.76,t,1);hill(1340,22,'#F7FAFF','#B0C6F2',2);ayaz(370,1500,1.32,t,{wave:1,m:.7});gift(700,1500,150,120,'#6C4BD8',GOLD);gift(880,1510,120,95,RED,'#fff');snow(t);
 T('ЖАҢА ЖЫЛ',540,470,132,{st:'#0B1440',w:32,f:goldF(365,475)});T('құтты болсын!',540,600,98,{st:'#0B1440',w:28})};
