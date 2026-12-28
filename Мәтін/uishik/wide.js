// YouTube 16:9 нұсқасы: тік көріністерді кең экранға орналастыру. Дүние координатасы бұрынғыдай (1080x1920), кең терезе арқылы көрінеді.
var VW=1920,VH=1080,FS={s:.86,xc:540,yc:850};
var CN=['ҮЙШІК','ҚЫСЫМ','ТӨҢКЕРІС','ҚҰЛАУ','ШЕШІМ'][EP-1];
var LAST=SH[SH.length-1],CUT=EP<5?LAST[0]+.35:LAST[0]+16,INTRO=EP>1?2.4:3.0;
if(EP==5)LAST[2]=finale;
// ---- бүкіл экранды жабатын қабаттар
var ident=f=>S(()=>{c.setTransform(1,0,0,1,0,0);f()});
shade=(col,a)=>S(()=>{c.globalAlpha*=a;c.fillStyle=col;c.fillRect(-3000,-3000,7500,7500)});
vign=a=>ident(()=>{c.translate(960,520);c.scale(1.7,1);const g=c.createRadialGradient(0,0,330,0,0,720);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(20,5,15,${a})`);c.fillStyle=g;c.fillRect(-960,-540,1920,1200)});
rays=(x,y,n,T,col,w=.2)=>S(()=>{c.fillStyle=col;for(let i=0;i<n;i++){const a=i/n*2*PI+T*.3;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*2800,y+Math.sin(a)*2800);c.lineTo(x+Math.cos(a+w)*2800,y+Math.sin(a+w)*2800);c.fill()}});
bgfill=col=>{c.fillStyle=pat(col);c.fillRect(-2400,-1400,5900,5000)};
wallbg=(col,dot)=>{S(()=>{c.fillStyle=pat(col);c.fillRect(-2000,-1000,5100,3200)});if(dot)for(let i=-6;i<20;i++)for(let j=0;j<8;j++)el(-560+i*185+(j%2)*92,120+j*145,9,9,dot,0)};
floor=(y,col='#e0ac72',l2='rgba(120,70,30,.16)')=>{S(()=>{c.fillStyle=pat(col);c.fillRect(-2000,y,5100,1900);c.strokeStyle=l2;c.lineWidth=4;for(let i=1;i<7;i++){c.beginPath();c.moveTo(-2000,y+i*i*16+30*i);c.lineTo(3100,y+i*i*16+30*i);c.stroke()}});rr(-2000,y-26,5100,30,0,'#fff3df',4)};
speed=(T,a,col='rgba(255,255,255,.75)')=>S(()=>{c.globalAlpha=a;c.strokeStyle=col;c.lineCap='round';for(let i=0;i<30;i++){const y=250+rnd(i)*1050,l=200+rnd(i+.4)*420,x=((((rnd(i+.7)*2900+T*2900*(1+rnd(i)))%2900)+2900)%2900)-500;c.lineWidth=4+rnd(i+.2)*8;c.beginPath();c.moveTo(1800-x,y);c.lineTo(1800-x+l,y);c.stroke()}});
split=(ang,A,B)=>{const half=(l,f)=>S(()=>{c.clip(P(p=>{const e=l?-1600:2700;p.moveTo(e,-900);p.lineTo(640,-900);p.lineTo(440,2600);p.lineTo(e,2600);p.closePath()}));S(f)});half(1,()=>{c.translate(-520,330);A()});half(0,()=>{c.translate(520,-420);B()});ln([[640,-900],[440,2600]],'#fff6dc',16)};
// ---- бөлмелердің екі шеті
var frame=(x,y,w,h,f)=>{rr(x-w/2,y-h/2,w,h,14,'#fffaf0',7);at(x,y,f)};
var shelf=(x,y,w=300)=>{rr(x-w/2,y,w,22,8,'#c98d5e',5);for(let i=0;i<4;i++){const X=x-w/2+45+i*(w-90)/3;i%2?el(X,y-32,32,32,DC[(i+2)%6]):rr(X-30,y-62,60,62,8,DC[i%6],4,1)}};
var plant=(x,y)=>{for(let i=0;i<7;i++){const a=-1.2+i*.4;ln([[x,y-70],[x+Math.sin(a)*70,y-190,x+Math.sin(a)*140,y-170-Math.cos(a)*110]],i%2?'#58a65c':'#6db36d',26,4)}poly([[x-62,y-95],[x+62,y-95],[x+44,y],[x-44,y]],'#d9654a',6)};
{const g0=group;group=function(T){g0(T);S(()=>{for(let i=-9;i<0;i++)poly([[-360+i*115,205+Math.sin(i*.9)*16],[-265+i*115,205+Math.sin(i*.9+.8)*16],[-312+i*115,300+Math.sin(T*2+i)*6]],DC[(i+12)%6],4);for(let i=16;i<26;i++)poly([[-360+i*115,205+Math.sin(i*.9)*16],[-265+i*115,205+Math.sin(i*.9+.8)*16],[-312+i*115,300+Math.sin(T*2+i)*6]],DC[i%6],4)});win(1130,330,330,330);frame(-330,520,230,260,()=>at(0,40,()=>door(DC[4],100,130)));plant(-520,1200);plant(1540,1200)};
 const l0=lockers;lockers=function(T,o){l0(T,o);const cs=['#9cc36a','#7fa8d8','#e98a8a','#6db3a4'];for(const i of[-7,-6,-5,-4,-3,3,4,5,6,7]){const x=540+i*290,j=Math.abs(i);rr(x-140,400,280,790,18,cs[(j+(i<0?1:0))%4],8,1);at(x,580,()=>badge([1,2,3,4][(j+(i<0?2:0))%4]),1.1);el(x+100,820,13,13,'#fff6e6',3)}};
 const o0=office;office=function(T){o0(T);win(1130,350,330,360);frame(-290,520,230,290,()=>{tx('ҮЗДІК',0,-60,50,'#d9654a');star(0,40,56)});plant(1580,1230);plant(-330,1230);rr(-900,860,360,330,14,'#c98d5e',6)};
 const h0=hall;hall=function(T,f){h0(T,f);win(1130,400,330,360);plant(1590,1230);for(let i=0;i<3;i++)frame(-500-i*230,575,170,210,()=>door(DC[i*2],80,100))};
 const k0=kitchen;kitchen=function(T){k0(T);rr(-560,190,560,240,16,'#5b4a78',8,1);ln([[-280,205],[-280,415]],'#3b3560',6);rr(1400,300,330,890,24,'#6d5c8e',9,1);ln([[1400,640],[1730,640]],'#3b3560',8);for(const y of[520,760])rr(1430,y,18,90,8,'#c9bfe0',3);rr(-620,860,520,330,14,'#4d3f68',7,1);rr(-650,835,580,34,8,'#7a6a9a',5);el(-300,800,60,40,'#d9654a',5);rr(-470,745,90,90,12,'#3b8f86',5)};
 const e0=stop;}
// ---- тарау картасы мен соңғы кадр
var card=q=>{const a=eo(k(q,.05,.5)),b=k(q,.35,.7);bgfill(['#d8483f','#5b6798','#c9762c','#46406e','#3b8f86'][EP-1]);rays(540,850,20,q*.6,'rgba(255,245,215,.1)');
 S(()=>{c.setLineDash([30,24]);c.strokeStyle='rgba(255,246,220,.55)';c.lineWidth=8;c.stroke(RR(-480,310,2040,1080,60))});
 if(EP==1){at(540,560,()=>tx('ТӘРБИЕШІ',0,0,230,'#fff',{ol:'#7d1f1c',lw:30}),mix(1.35,1,a));at(540,800,()=>tx('1-бөлім · Үйшік',0,0,76,'#ffd23f',{w:800}),Math.max(.001,bk(b)));at(540,1090,()=>yd(1.7,Math.sin(q*3)*.06),Math.max(.001,bk(k(q,.6,.95))))}
 else{at(540,600,()=>tx(EP+'-БӨЛІМ',0,0,84,'#ffd23f'),Math.max(.001,bk(a)));at(540,790,()=>tx(CN,0,0,210,'#fff',{ol:'rgba(40,20,30,.55)',lw:24}),mix(1.35,1,a));for(let i=0;i<EP;i++)at(540+(i-(EP-1)/2)*150,1150,()=>door(i==EP-1?DC[4]:DC[[0,1,2,3][i]],96,128),Math.max(.001,bk(k(q,.4+i*.1,.65+i*.1))))}};
function finale(T,u,q){bgfill('#46406e');rays(540,700,18,T*.4,'rgba(255,225,150,.07)');
 at(540,375,()=>{tx('ЖОСПАРҒА МА,',0,0,104,'#fff')},Math.max(.001,bk(k(q,.2,.45))));at(540,500,()=>tx('БАЛАНЫҢ КӨЗІНЕ МЕ?',0,0,112,'#ffd23f'),Math.max(.001,bk(k(q,.9,1.15))));
 const z=k(q,2.6,3.1);S(()=>{c.globalAlpha=z;for(const x of[-140,1220])S(()=>{c.setLineDash([26,20]);c.strokeStyle='rgba(255,246,220,.5)';c.lineWidth=6});
  tx('Пікірге жазыңыз, арнаға жазылыңыз',540,630,56,'#e9dccb',{w:800})});
 at(540,1395,()=>{S(()=>{c.fillStyle=pat('#5a5184');c.fill(EL(0,20,1300,120))})});AI({x:470,y:1400,s:.86,t:T,sit:1,turn:.3,look:[.6,.2],m:1.1,br:.7,L:[-90,-300],R:[150,-330]});AR({x:680,y:1395,s:.95,t:T,sit:1,turn:-.3,look:[-.6,-.3],m:1.3,mo:.3,br:.8,L:[-70,-190],holdL:()=>yd(.8,-.1),R:[80,-120]})}
// ---- субтитр: бір жол, астыңғы жақта
CH.length=0;{let b=[];const fl=()=>{if(b.length)CH.push(b);b=[]};for(const w of WORDS){const n=b.concat([w]).map(x=>x[0]).join(' ').length;if(b.length&&(b.length>=6||n>34||w[1]-b[b.length-1][2]>.6))fl();b.push(w);if(/[.,?!»…:]$/.test(w[0])&&(b.map(x=>x[0]).join(' ').length>14||/[.?!»…]$/.test(w[0])))fl()}fl()}
subs=function(T){if(T<0||T>SUBEND||MUTE.some(m=>T>=m[0]&&T<m[1]))return;let i=-1;CH.forEach((b,j)=>{if(T>=b[0][1]-.05)i=j});if(i<0)return;const b=CH[i],e=b[b.length-1][2];if(T>e+.45)return;
 const px=62,g=24;c.font=`900 ${px}px MS`;const ws=b.map(w=>w[0].toUpperCase().replace(/[.,]+$/,'')),tw=ws.map(w=>c.measureText(w).width),W0=tw.reduce((a,x)=>a+x,0)+g*(ws.length-1);at(960,985,()=>{let x=-W0/2;ws.forEach((s,j)=>{const on=k(T,b[j][1]-.05,b[j][1]+.09);if(on>0)at(x+tw[j]/2,0,()=>{c.globalAlpha=on;tx(s,0,5,px,'#2a130c',{ol:'#2a130c',lw:18});tx(s,0,0,px,HOT.test(b[j][0])?'#ffd23f':'#fff',{ol:'#2a130c',lw:15})},.7+.3*bk(on));x+=tw[j]+g})},Math.min(1,1640/W0))};
var FIT={},EX={};
// шағын түзетулер: FIT[ep][көрініс басы]={s,xc,yc}, EX — қосымша кейіпкерлер (артқы/алдыңғы)
draw=function(T){const crd=T<0;let i=0;if(!crd)SH.forEach((s,j)=>{if(T>=s[0]-1e-4)i=j});const s=crd?[-INTRO,'fade']:SH[i],nx=crd?[0,'fade']:SH[i+1],e=nx?nx[0]:CUT,q=Math.max(0,T-s[0]),u=cl(q/(e-s[0])),F0={...FS,...((FIT[EP]||{})[s[0]]||{})},X=(EX[EP]||{})[s[0]]||{};
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';c.fillStyle='#000';c.fillRect(0,0,VW,VH);
 let ox=0,z=1;if(s[1]=='whip'&&q<.2)ox=(i%2?1:-1)*VW*.4*Math.pow(1-q/.2,3);if(nx&&nx[1]=='whip'&&e-T<.12)ox=((i+1)%2?-1:1)*VW*.36*Math.pow(1-(e-T)/.12,2);if(s[1]=='zoom'&&q<.2)z=1+.35*Math.pow(1-q/.2,3);
 S(()=>{c.translate(960+ox*.55,540);c.scale(z*F0.s,z*F0.s);c.translate(-F0.xc,-F0.yc);if(crd)card(q);else if(!nx&&EP<5){c.fillStyle='#000';c.fillRect(-900,-900,3000,3000)}else{s[2](T,u,q);if(X.post)S(()=>X.post(T,u,q))}});
 if(Math.abs(ox)>25)S(()=>{for(let j=1;j<=5;j++){c.globalAlpha=.32;c.drawImage(cv,-ox*.13*j,0)}});
 const full=(col,a)=>S(()=>{c.globalAlpha=a;c.fillStyle=col;c.fillRect(0,0,VW,VH)});
 if(s[1]=='zoom'&&q<.13)full('#fff6dc',.55*(1-q/.13));if(s[1]=='fade'&&q<.35)full('#000',1-q/.35);if(T>=0&&T<.3)full('#000',1-T/.3);if(nx&&nx[1]=='fade'&&e-T<.18)full('#000',1-(e-T)/.18);if(nx&&nx[1]=='black'&&e-T<.35&&EP<5)full('#000',1-(e-T)/.35);if(EP==5&&!nx&&CUT-T<.8)full('#000',1-(CUT-T)/.8);if(EP==5&&!nx&&q<.35)full('#000',1-q/.35);subs(T)};
