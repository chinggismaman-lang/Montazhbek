// Монтаж: әр кадр [басы, ауысу, сурет(T,u,q)]. Уақыт — дауыстағы сөздерге байланған.
let END=86.7;
const cam=(x,y,z=1,r=0,T=0)=>{c.translate(540,830);c.rotate(r+Math.sin(T*1.1)*.004);c.scale(z,z);c.translate(-x+Math.sin(T*1.7)*5,-y+Math.cos(T*1.3)*5)};
const talk=T=>{for(const w of WORDS)if(T>=w[1]-.03&&T<w[2]-.04)return .25+.55*Math.abs(Math.sin((T-w[1])*15));return 0};
const sh=(T,t0,a=26)=>{const q=T-t0;return q<0||q>.6?[0,0]:[Math.sin(q*75)*a*Math.exp(-q*7),Math.cos(q*61)*a*Math.exp(-q*7)]};
const PC=[['roof',640,640,240,-700,2.2],['w1',560,1010,-260,-420,-1.4],['w2',735,1010,300,-360,1.7],[0,545,880,-420,-820,-6],[1,640,880,60,-1000,5],[2,735,880,420,-760,7],[3,545,1000,-330,-560,-4],[5,735,1000,520,-480,5]];
const FL=[1290,1345,1330,1400,1330,1440,1470,1395];
const half1=[[-105,0],[-105,-310],[60,-310],[100,-210],[40,-110],[100,0]],half2=[[100,0],[100,-300],[-60,-310],[-20,-210],[-80,-110],[-20,0]];
function debris(q){PC.forEach((p,i)=>{const[x,y,r]=fall(q-i*.035,p[1],p[2],p[3]*.8,p[4]*.7,FL[i],p[5]);at(x,y,()=>{if(p[0]=='roof')roof();else if(p[0]=='w1')poly(half1,'#f3e2c3');else if(p[0]=='w2')poly(half2,'#f3e2c3');else door(DC[p[0]])},.8,r)})}
const AI=o=>person({kind:'aigul',...o}),AR=o=>person({kind:'arman',...o}),SA=o=>person({kind:'salta',...o}),MA=o=>person({kind:'madina',...o}),AY=o=>person({kind:'ayala',...o});
const yd=(s=1,r=0)=>at(0,0,()=>at(0,55,()=>door(DC[4])),s,r);
const vign=a=>S(()=>{const g=c.createRadialGradient(540,830,420,540,900,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(20,5,15,${a})`);c.fillStyle=g;c.fillRect(0,0,W,H)});
function split(ang,A,B){ // диагональ бөлінген экран
 const half=(y,f)=>S(()=>{c.clip(P(p=>{p.moveTo(0,y);p.lineTo(W,y);p.lineTo(W,830-ang);p.lineTo(0,830+ang);p.closePath()}));S(f)});
 half(0,A);half(H,B);ln([[-40,830+ang*1.07],[W+40,830-ang*1.07]],'#fff6dc',16)}
function rays(x,y,n,T,col,w=.2){S(()=>{c.fillStyle=col;for(let i=0;i<n;i++){const a=i/n*2*PI+T*.3;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*1700,y+Math.sin(a)*1700);c.lineTo(x+Math.cos(a+w)*1700,y+Math.sin(a+w)*1700);c.fill()}})}
const bgfill=col=>{c.fillStyle=pat(col);c.fillRect(-900,-700,2900,3400)};
// есік айналасындағы желім (g: 0..1)
function glueLine(d,g){if(g<=0)return;const[x,y]=DP[d],L=350;S(()=>{c.strokeStyle='#fff6d6';c.lineWidth=11;c.lineCap=c.lineJoin='round';if(g<1)c.setLineDash([L*g,L]);c.beginPath();c.moveTo(x-48,y);c.lineTo(x-48,y-72);c.quadraticCurveTo(x-48,y-121,x,y-121);c.quadraticCurveTo(x+48,y-121,x+48,y-72);c.lineTo(x+48,y);c.stroke();c.fillStyle='#fff6d6';if(g>.8)c.fill(EL(x+48,y+8,9,15))})}
const GD=[0,1,2,3,5],glued=()=>{house({noY:1});GD.forEach(d=>glueLine(d,1))};
const star=(x,y,z)=>at(x,y,()=>poly([[0,-z],[z*.25,-z*.25],[z,0],[z*.25,z*.25],[0,z],[-z*.25,z*.25],[-z,0],[-z*.25,-z*.25]],'#fff3b0',0));

const SH=[
// ===== 1-КӨРІНІС
[0,'cut',(T,u,q)=>{cam(540,860,mix(1.28,1.05,eo(u)),mix(.05,0,eo(u)),T);wallbg('#3b3560');win(90,250,260,300,1);
  cal(800,400,.72,String(Math.min(30,1+Math.floor(q*13))),'КҮН',Math.sin(q*40)*.03);
  lamp(T,620);AI({x:280,y:1330,t:T,turn:.6,look:[.8,.6],m:.5,br:.3,L:[60,-330],R:[235,-360+Math.sin(T*14)*28]});
  table(540,1010,980);at(660,1012,()=>house({n:.6+q*3.6}),.95+sp(q%.28,3,9)*.02);
  const nx=505+Math.sin(T*14)*40,ny=930+Math.cos(T*14)*30;ln([[nx,ny],[nx-60,ny+80,460,1000]],'#d8483f',5);ln([[nx,ny],[nx+48,ny-36]],'#e9eef5',6)}],
[3.35,'whip',(T,u,q)=>{c.translate(...sh(T,4.12,34));S(()=>{cam(800,mix(640,665,u),mix(1.5,1.95,eo(k(q,0,.7)))+u*.12,mix(-.06,.03,u),T);group(T);poster(800,600,.86,k(q,.62,.8))});burst(540,960,k(T,4.13,4.7),18,520,'#ffe28a')}],
[5.15,'whip',(T,u,q)=>{const h=mix(-190,0,ei(k(T,5.3,5.95)));S(()=>{cam(mix(500,540,u),850,mix(1.12,1.24,u),0,T);group(T);
  AI({x:310,y:1330,t:T,turn:.5,look:[.7,.4],m:1,br:.6,closed:T>6.25&&T<6.9,L:[90,-370+h*.6],R:[210,-380+h*.8]});table(540,1010,860);at(640,1010+h,()=>house(),.8,sp(T-5.95,3,6)*.03);dust(640,1010,k(T,5.95,6.6))});
  for(let i=0;i<7;i++){const a=k(T,6+i*.06,6.8+i*.06);if(a>0&&a<1)star(560+rnd(i)*420,420+rnd(i+.4)*330,Math.sin(a*PI)*26)} tag('Айгүл','тәрбиеші',290,1290,k(q,.25,.55)*(1-k(q,1.9,2.05)))}],
[7.35,'whip',(T,u,q)=>{const x=mix(1350,850,eo(k(q,.1,1.5)));S(()=>{cam(mix(900,720,eo(u)),960,mix(1.3,1.45,u),-.035,T);group(T);dust(x+130,1330,(q*3)%1,6);
  AR({x,y:1330,t:T,turn:-.7,dir:-1,look:[-1,0],walk:q*19,lean:-.16,mo:.75,br:.7,eye:1.15,L:[-125,-250+Math.sin(q*19)*20],R:[100,-190-Math.sin(q*19)*40]});table(420,1010,560);at(420,1010,()=>house(),.8)});
  if(q<1.6)speed(T,.65*(1-k(q,1,1.6)));tag('Арман','3 жаста',330,1290,k(T,8.1,8.4)*(1-k(T,9.55,9.7)))}],
[9.85,'zoom',(T,u,q)=>{const pl=io(k(T,10.5,11.42)),sn=T>11.42,z=eo(k(T,11.42,11.75));c.translate(...sh(T,11.42,46));S(()=>{cam(mix(660,720,u),930,mix(1.75,2.2,io(k(u,0,.85))),mix(0,.06,u),T);group(T);table(560,1010,700);
  const got=q>.45,yx=620+(got?pl*85+z*170:0),yy=953-(got?pl*24+z*70:0);at(620,1010,()=>house({noY:got}),.8,pl*.07+(sn?.05:0));
  if(!sn&&got)for(let i=0;i<6;i++)ln([[602+i*7,905+i*18],[yx-30,yy-38+i*16]],'#fff1dc',4);if(!got)0;
  AR({x:mix(930,960,pl)+z*110,y:1335,t:T,turn:-.6,look:[-1,.2],lean:pl*.2+z*.12,br:-.4,bt:.9,m:-.2,mo:sn?.8:0,eye:sn?1.3:1,L:[-130,-215],R:[-60,-210]});
  if(got)at(yx,yy,()=>yd(.8,.1+z*.7));el(yx+38,yy+10,20,20,SK,3);
  if(sn)for(let i=0;i<14;i++){const a=rnd(i)*6.3,d=z*(60+rnd(i+.4)*180);el(650+Math.cos(a)*d,930+Math.sin(a)*d,7*(1-z)+2,5,'#f7c92e',0)}});burst(600,930,k(T,11.42,11.9),16,430,'#fff')}],
[11.98,'cut',(T,u,q)=>{const ti=ei(k(q,0,.75))*.5,b=q>.78;c.translate(...sh(T,12.76,40));cam(600,950,mix(1.42,1.12,eo(u)),mix(.08,-.03,u),T);group(T);AI({x:250,y:1330,t:T,turn:.7,look:[1,.5],eye:1.45,br:1.1,mo:.8,L:[-150,-640],R:[190,-600]});table(560,1010,760);
  if(!b)at(640+ti*120,1010,()=>house({noY:1}),.8,ti);else debris((q-.78)*.62);dust(640,1010,k(q,.78,1.5),12)}],
[13.25,'cut',(T,u,q)=>{const e=bk(k(q,0,.3));S(()=>{c.translate(...sh(T,13.3,18));cam(310,650,mix(2.1,3,eo(u)),mix(0,-.05,u),T);group(T);AI({x:300,y:1330,t:T,nb:1,turn:.35,look:[.3,.6+Math.sin(T*22)*.1],eye:1+.55*e,br:1.4,bt:-.7,mo:.5*e,sweat:1,L:[-112,-615],R:[112,-615]})});vign(.55)}],
[14.2,'whip',(T,u,q)=>{c.translate(...sh(T,14.95,30));cam(600,1230,mix(1.5,1.12,eo(u)),mix(-.08,.02,eo(u)),T);group(T);table(560,1010,700);debris(q*.95+.12);for(let i=0;i<3;i++)dust(420+i*220,1390,k(q,.5+i*.12,1.2+i*.12),7)}],
// ===== 2-КӨРІНІС
[15.6,'cut',(T,u,q)=>{const o=io(k(T,16.55,17.2)),w=510*(1-o*.82);S(()=>{cam(540,mix(1040,930,u),mix(1.5,1.2,io(u)),0,T);wallbg('#f7e3bd','#efd2a0');floor(1190);rr(250,300,580,900,14,'#c98d5e',8);c.fillStyle='#fff2c8';c.fillRect(285,335,510,860);glow(540,760,600,'rgba(255,220,150,.8)',o);
  if(o>.05)SA({x:540,y:1185,s:.98,t:T,m:-.4,bt:.4,holdR:folder,R:[70,-330],L:[-125,-300]});c.fillStyle=`rgba(40,20,40,${.5*(1-o)})`;c.fillRect(285,335,510,860);
  poly([[285,335],[285+w,335-o*46],[285+w,1195+o*56],[285,1195]],'#8fb7a4',8);poly([[285+w*.14,400],[285+w*.86,400-o*30],[285+w*.86,700-o*8],[285+w*.14,700]],'#cfe6df',3);el(285+w*.88,800,17*(1-o*.6),17,'#e8b04b',4)})}],
[17.65,'whip',(T,u,q)=>{const up=io(k(q,.1,1.3));S(()=>{cam(540,mix(1270,720,up),mix(1.7,1.42,up),0,T);wallbg('#f7e3bd','#efd2a0');floor(1190);rr(250,250,580,950,14,'#c98d5e',8);c.fillStyle='#fff2c8';c.fillRect(285,285,510,910);glow(540,700,560,'rgba(255,220,150,.7)');SA({x:540,y:1330,t:T,m:-.35,bt:.35,look:[0,.1],holdR:folder,R:[78,-320],L:[-135,-330],lean:Math.sin(T*2)*.01})});tag('Салтанат апай','әдіскер',540,1290,k(T,18.7,19))}],
[19.85,'whip',(T,u,q)=>{S(()=>{cam(mix(300,900,io(u)),1370,1.6,mix(-.05,.05,u),T);group(T);debris(9)});vign(.45)}],
[21.4,'zoom',(T,u,q)=>{const s=k(T,22.15,22.35);c.translate(...sh(T,22.3,30));cam(540,640,mix(2.2,3,eo(k(q,.7,1.1)))+u*.15,0,T);bgfill('#b8425a');rays(540,640,14,T,'rgba(255,230,200,.13)');SA({x:540,y:1330,t:T,nb:1,m:mix(0,-1.2,s),br:mix(.7,-1.1,s),bt:mix(-.2,1.5,s),eye:mix(1.15,.8,s),look:[0,mix(.9,.1,s)]})}],
[23.15,'cut',(T,u,q)=>{const sl=ei(k(T,24.2,24.4));S(()=>{c.translate(...sh(T,24.38,36));cam(560,700,mix(1.12,1.24,u),.015,T);group(T);SA({x:600,y:1330,t:T,turn:-.4,look:[-.7,.3],br:-.7,bt:1.1,mo:talk(T),L:[-190+Math.sin(T*9)*12,-560+Math.cos(T*9)*16],fL:1,R:[mix(190,70,sl),mix(-520,-330,sl)],holdR:folder,lean:-.03})});
  burst(680,1060,k(T,24.38,24.8),12,300,'#ffe28a');bubble(500,440,T<24.75?['Жұма, сағат 10!']:['Жұма, сағат 10!','Облыстан қазылар','келеді!'],550,640,k(T,23.15,23.45),{px:60,hot:0})}],
[26.3,'whip',(T,u,q)=>{S(()=>{cam(540,765,mix(1.0,1.12,u),-.02,T);group(T);debris(9);SA({x:770,y:1330,t:T,turn:-.7,look:[-1,.2],br:-.7,bt:1.1,mo:talk(T),L:[-190+Math.sin(T*8)*12,-470],fL:1,R:[90,-330],holdR:folder,lean:-.06});AI({x:270,y:1330,t:T,turn:.4,look:[.2,1],br:.9,bt:-1.1,m:-.9,sweat:1,lean:.05+Math.sin(T*24)*.004,hy:34,tilt:.1,L:[-20,-390],R:[30,-380]})});bubble(540,405,['Мына тәртіппен','қайда барасың?!'],690,640,k(T,26.3,26.6),{px:62,hot:1})}],
// ===== 3-КӨРІНІС
[28.05,'whip',(T,u,q)=>{const f=q*14;S(()=>{cam(540,860,1.12,0,T);wallbg('#cfe6df');S(()=>{c.translate(-q*330,0);for(let i=-2;i<6;i++){rr(i*580-60,380,250,330,14,'#fff6e6',7);at(i*580+65,545,()=>badge((i+6)%5),1.5);rr(i*580+260,420,240,770,16,['#f0a35c','#7fa8d8'][(i+6)%2],7,1)}});floor(1190,'#cfa277');
  AR({x:mix(720,1130,eo(k(q,.9,2.3))),y:1330,t:T,turn:.7,dir:1,look:[1,0],walk:q*20,lean:.1,m:-.3,br:.4,R:[74,-170],holdR:()=>yd(.62,.3),L:[-80,-130+Math.sin(q*20)*30]});AI({x:300+u*70,y:1330,t:T,turn:.7,dir:1,look:[1,.3],walk:f,lean:.07,br:.6,bt:-.5,mo:.3,R:[210,-480+Math.sin(f)*20],L:[-130,-320-Math.sin(f)*40]})});if(q<.7)speed(T,.4*(1-q/.7))}],
[30.85,'whip',(T,u,q)=>{S(()=>{cam(540,mix(840,940,io(u)),mix(.92,1.35,io(u)),0,T);lockers(T);AR({x:540,y:1165,s:.86,t:T,sit:1,look:[Math.sin(T*1.5)*.5,.5],br:.6,bt:-.7,m:-.5,L:[-30,-120],R:[42,-120],holdR:()=>yd(.5,.2)})});at(860,440,()=>cal(0,0,.62,'2','КҮН',.07+sp(T-32.15,3,5)*.2),Math.max(.001,bk(k(T,32.05,32.35))))}],
[33.05,'cut',(T,u,q)=>{const n=T<34.1?Math.sin(q*13)*.75:mix(0,.95,eo(k(T,34.15,34.6)));cam(540,1010,mix(1.75,1.95,u),mix(.02,-.02,u),T);lockers(T);AR({x:560,y:1165,s:.95,t:T,sit:1,turn:n,look:[T<34.1?0:1,T<34.1?.2:.5],br:-.1,bt:-.5,m:-.8,L:[-40,-125],R:[50,-125],holdR:()=>yd(.5,.2)});AI({x:180,y:1500,s:1.05,t:T,turn:.85,look:[1,.4],br:.8,bt:-.8,m:.3,R:[mix(150,230,eo(k(q,0,.5)))-60*k(T,34.3,34.8),-430]})}],
[35.2,'whip',(T,u,q)=>{const g=io(k(T,36.2,37.4)),x=mix(620,270,g),y=mix(1050,760,g),re=eo(k(T,38.45,39)),hx=mix(x+50,x+650,re),hy=mix(y+40,y+460,re);S(()=>{cam(mix(480,330,io(u)),mix(930,800,io(u)),mix(1.05,1.65,io(u)),mix(0,-.03,u),T);inside(T);glow(270,760,420,'rgba(255,205,80,.75)',k(T,38.1,38.7));
  at(x,y,()=>yd(1.35-sp(T-38.1,3,7)*.18,mix(.3,-.06,g)));ln([[hx+70,hy+60],[hx+420,hy+560]],'#e8f0e0',118,8);for(let i=0;i<3;i++)ln([[hx+170+i*70-52,hy+250+i*95-20],[hx+170+i*70+45,hy+250+i*95-85]],'#6bb089',16);for(let i=0;i<4;i++)ln([[hx+48,hy+48],[hx-26+i*26,hy-26+Math.abs(i-1.5)*10]],SK,30,3);el(hx+48,hy+52,54,52,SK,5)});vign(.6)}],
[38.95,'whip',(T,u,q)=>{const x=mix(1250,850,eo(k(q,0,.6)));S(()=>{cam(560,900,mix(1.05,1.2,u),0,T);lockers(T);at(455,820,()=>yd(.6,-.06));glow(455,800,210,'rgba(255,205,80,.8)',.7+.3*Math.sin(T*6));AR({x:565,y:1165,s:.82,t:T,sit:1,turn:-.2,look:[T<40.3?-.9:.9,0],br:.5,bt:-.5,m:-.3,L:[-30,-120],R:[42,-120]});
  AI({x:x+Math.sin(T*3)*10,y:1400,t:T,turn:.65+Math.sin(T*5)*.15,look:[1,-.2],br:.9,bt:-1,mo:.3,sweat:1,walk:q<.7?q*18:null,L:[-110,-640],R:[130,-690]})});
  if(T>40.25)at(610,430,()=>tx('?',0,0,190,'#d8483f',{ol:'#fff6dc',lw:26}),Math.max(.001,bk(k(T,40.25,40.5))),.15+Math.sin(T*6)*.08)}],
// ===== 4-КӨРІНІС
[41.55,'whip',(T,u,q)=>{const x=mix(1300,810,eo(k(q,.1,1.5)));S(()=>{cam(mix(620,560,u),850,mix(1.02,1.08,u),0,T);lockers(T);AR({x:540,y:1165,s:.82,t:T,sit:1,turn:.4,look:[1,-.4],br:.9,eye:1.15,m:0,L:[-30,-120],R:[42,-120]});AI({x:230,y:1340,t:T,turn:.7,look:[1,0],br:.8,bt:-.4,mo:.2});MA({x,y:1340,t:T,turn:-.6,dir:-1,look:[-.8,.2],walk:q<1.5?q*13:null,br:.9,bt:-1.1,m:-.6,L:[10,-420],R:[62,-430]})});tag('Мәдина','Арманның анасы',790,1290,k(T,42.7,43)*(1-k(T,43.6,43.72)))}],
[43.75,'zoom',(T,u,q)=>{S(()=>{cam(560,mix(680,650,u),mix(1.55,1.95,u),Math.sin(T*30)*.0015,T);lockers(T);shade('#2e3f63',.28);MA({x:580+Math.sin(T*34)*1.6,y:1340,t:T,turn:-.25,look:[-.5+Math.sin(T*1.8)*.3,.4],br:1,bt:-1.4,mo:T<45?0:talk(T)*.7,m:-.9,tear:T>46.4,L:[-12,-440],R:[40,-450]})});bubble(540,405,['Жұмада сынақ','мерзімім бітеді…'],580,640,k(T,45,45.3),{px:62})}],
[47.8,'whip',(T,u,q)=>{const x=mix(430,760,u);S(()=>{cam(mix(480,640,u),900,mix(1.18,1.05,u),0,T);wallbg('#7f97b8','#768eb0');floor(1190,'#8c94a8');rr(910,330,420,870,10,'#5e6f8e',6);c.fillStyle='#dfe9f5';c.fillRect(945,365,350,830);glow(1120,760,520,'rgba(200,220,255,.6)');
  MA({x:x+130,y:1330,t:T,turn:.7,dir:1,look:[.6,.8],walk:q*6.5,br:.6,bt:-1.2,m:-1,hy:16,L:[-128,-262],R:[60,-420]});AR({x:x-65,y:1330,t:T,turn:-.65,dir:1,look:[-1,0],walk:q*8.5,br:.9,bt:-1.3,m:-1,tear:1,R:[78,-255],L:[-74,-190],holdL:()=>yd(.5,-.2)});
  for(let i=0;i<34;i++){const y=(rnd(i)*1500+T*620)%1600,xx=rnd(i+.4)*1500-200;ln([[xx,y],[xx-9,y+42]],'rgba(225,238,255,.5)',4)}});vign(.45)}],
[51.75,'cut',(T,u,q)=>{const o=1-eo(k(q,0,.3));S(()=>{c.translate(...sh(T,53.1,34));c.translate(540,830);c.scale(1.08,1.08);c.translate(-540,-830);split(150,()=>{c.translate(-o*1100,-330);cam(540,650,mix(2,2.2,u),0,T);wallbg('#d9854a','#cd7a40');AI({x:500,y:1330,t:T,turn:.3,look:[.4,.7],br:1,bt:-1.2,m:-.9,sweat:1})},()=>{c.translate(o*1100,420);cam(540,650,mix(2,2.2,u),0,T);wallbg('#4d6f94','#456688');MA({x:590,y:1330,t:T,turn:-.3,look:[-.4,-.6],br:1,bt:-1.3,m:-.9,tear:1})});
  const s=k(T,52.95,53.12);if(s>0)cal(540,830,mix(2.6,.95,ei(s)),'ЖҰМА','10:00',-.07+sp(T-53.12,3,5)*.06)});burst(540,830,k(T,53.1,53.6),20,520,'#ffe28a')}],
[53.9,'zoom',(T,u,q)=>{const e=mix(330,185,io(u));S(()=>{cam(540,900,mix(1,1.12,u),Math.sin(T*3)*.01,T);bgfill('#c2566a');rays(540,1500,16,T,'rgba(255,215,170,.12)',.16);
  poly([[540-e,1190],[540+e,1190],[540+e*.75,1500],[540+e*.9,2600],[540-e*.9,2600],[540-e*.75,1500]],'#5b2f3f',10);rr(540-e,1172,2*e,36,14,'#8f5a4a',4);
  for(let i=0;i<8;i++){const s=i%2?1:-1,f=(q*1.3+rnd(i))%1;at(540+s*(e+20+rnd(i+.2)*30),1200+f*f*900,()=>poly([[-18,-14],[16,-18],[20,12],[-10,18]],'#5b2f3f',0),1,f*5)}
  AI({x:428,y:1180,s:.78,t:T,turn:-.3,look:[-.4,1],eye:1.3,br:1.2,bt:-1,mo:.35,lean:Math.sin(T*8)*.045,L:[-210,-520],R:[20,-360]});MA({x:655,y:1180,s:.78,t:T,turn:.3,look:[.4,1],eye:1.3,br:1.2,bt:-1.2,mo:.3,lean:-Math.sin(T*8+.6)*.045,R:[210,-520],L:[-20,-360]})});vign(.5)}],
// ===== 5-КӨРІНІС
[55.35,'fade',(T,u,q)=>{S(()=>{cam(560,mix(720,860,io(u)),mix(1.5,1.08,io(u)),0,T);kitchen(T);AI({x:300,y:1330,t:T,turn:.6,look:[.7,.8],br:.4,bt:-.7,m:-.3,hy:20,tilt:.06+Math.sin(T*1.4)*.03,L:[40,-335],R:[180,-350]});table(540,1010,960);at(660,1010,()=>house({noY:1}),.78)});vign(.55)}],
[57.1,'whip',(T,u,q)=>{const x=mix(1230,850,eo(k(q,.1,1.6)));S(()=>{cam(mix(800,640,u),940,mix(1.3,1.2,u),0,T);kitchen(T);AI({x:250,y:1330,t:T,turn:T<59?.4:.8,look:[1,T<59?.8:.3],br:.4,bt:-.6,m:-.1,L:[40,-335],R:[150,-350]});table(380,1010,620);at(500,1010,()=>house({noY:1}),.66);
  AY({x,y:1340-Math.abs(Math.sin(q*9))*26*(1-k(q,1.5,1.7)),t:T,turn:-.6,dir:-1,look:[-.9,-.4],walk:q<1.6?q*13:null,m:1.2,mo:T>58.8?.45:0,br:.6,L:[-108,-250-Math.abs(Math.sin(T*7))*50],holdL:doll,R:[80,-150]})});tag('Аяла','қызы, 5 жаста',780,1290,k(T,57.8,58.1)*(1-k(T,59.9,60.05)))}],
[60.3,'cut',(T,u,q)=>{S(()=>{cam(420,690,mix(1.35,1.5,u),0,T);kitchen(T);AI({x:360,y:1330,t:T,turn:.45,look:[.8,.5],br:.5,bt:-1.1,mo:talk(T)*.8,m:.2,R:[225,-600-sp(T-60.5,3,5)*30],fR:3,L:[-100,-330]});table(400,1010,900)});bubble(560,405,['Үш күн шыдашы,','жаным…'],470,590,k(T,60.45,60.72),{px:64,hot:0})}],
[62.55,'whip',(T,u,q)=>{const s=k(T,62.6,63),b=T>63.35,x=560+eo(k(T,63.4,65))*250;S(()=>{cam(mix(560,640,u),1030,mix(1.75,1.4,io(u)),0,T);kitchen(T);shade('#141034',.18);AY({x,y:1340,t:T,back:b,turn:b?.3:-.3+k(T,62.9,63.35)*.9,dir:1,look:[-.3,s*.9],walk:b?q*7:null,br:.6,bt:-1.3*s,m:mix(.6,-1.1,s),hy:10,L:[-78,-90],holdL:()=>at(0,55,doll,1,.25+Math.sin(T*5)*.1)})});vign(.6)}],
[64.4,'fade',(T,u,q)=>{const g=eo(k(T,66.35,66.9)),m=io(k(T,66,66.6));S(()=>{cam(mix(330,440,m),mix(660,760,m),mix(2.2,1.45,m),0,T);kitchen(T);AI({x:320,y:1330,t:T,turn:mix(.5,.2,g),look:[mix(.9,.4,g),mix(.2,.6,g)],closed:T>65&&T<65.75,br:mix(1,-.3,g),bt:mix(-1.5,.7,g),m:-.8,L:[-30,-450],R:[mix(150,210,g),mix(-280,-520,g)],holdR:g>0?gun:null});table(540,1010,960)});if(g>0)burst(560,760,k(T,66.7,67.2),12,330,'#ffb25c');vign(.6)}],
[67.4,'zoom',(T,u,q)=>{const st=Math.min(4,Math.floor(q/.46)),f=(q/.46)%1,done=q>=2.3,dp=DP[GD[st]];S(()=>{cam(540+(done?0:dp[0]*1.3),950+dp[1]*(done?.8:1.3)-40,done?1.35:2.1+f*.15,done?0:(st%2?1:-1)*.05,T);kitchen(T);table(540,1010,980);at(540,1010,()=>{house({noY:1});GD.forEach((d,i)=>glueLine(d,done||i<st?1:i==st?f:0))},1.3);
  if(!done){const a=PI-f*PI,gx=540+(dp[0]+Math.cos(a)*50)*1.3,gy=1010+(dp[1]-62-Math.sin(a)*56)*1.3;glow(gx,gy,120,'rgba(255,170,70,.9)');at(gx,gy,()=>at(165,0,gun,-1,0,1),1,.5);for(let i=0;i<3;i++){const z=(T*1.6+i*.33)%1;S(()=>{c.globalAlpha=.4*(1-z);c.fillStyle='#fff';c.fill(EL(gx+Math.sin(z*7+i)*16,gy-z*130,10+z*22))})}}});vign(.5)}],
[69.85,'whip',(T,u,q)=>{const p=T>70.2&&T<71.2?Math.sin((T-70.2)*26):0,l=ei(k(T,71.3,71.45));S(()=>{c.translate(...sh(T,71.42,34));cam(540,850,mix(1.1,1.35,io(u)),0,T);kitchen(T);AI({x:270,y:1330,t:T,turn:.6,look:[.8,.5],br:-.7,bt:1,m:-.6,L:[90,-420+p*8],R:[220+p*10,-430],lean:.05+p*.008});table(540,1010,960);at(650,1010,glued,.85,p*.006);
  if(l>0){at(650,850,()=>{for(const s of[-1,1])ln([[-230,-s*170],[230,s*170]],'#8d93a3',28,6)},mix(1.5,.92,l));at(650,850,()=>{ln([[-46,-50],[-46,-128,0,-128],[46,-128,46,-50]],'#c9cedb',22,4);rr(-78,-56,156,130,22,'#e8b04b',8,1);el(0,-2,17,17,'#5b3a1c',0);rr(-8,0,16,40,5,'#5b3a1c',0)},mix(2.2,1,l))}});vign(.5)}],
// ===== 6-КӨРІНІС
[72.35,'fade',(T,u,q)=>{const h=mix(1150,745,ei(k(T,72.9,73.3)))+eo(k(T,73.35,74))*260;S(()=>{c.translate(...sh(T,73.3,24));cam(540,820,mix(1.1,1.4,io(u)),0,T);bgfill('#231d3a');lamp(T);table(540,1010,700);at(540,1010,glued,1.05,sp(T-73.3,5,9)*.012);ln([[h+60,800],[h+520,900]],'#d9654a',92,7);for(let i=0;i<4;i++)ln([[h+30,765+i*21],[h-18,763+i*21]],SK,24);el(h+40,795,46,46,SK,5)});burst(760,790,k(T,73.3,73.7),10,230);vign(.6)}],
[74.1,'whip',(T,u,q)=>{const b=Math.pow(Math.max(0,Math.sin((T-74.1)*PI*1.15)),6),m=io(k(u,0,.8));S(()=>{cam(mix(620,300,m),mix(900,790,m),mix(1,1.75,m),mix(.04,-.02,u),T);inside(T);shade('#0c0716',.66);glow(270,770,470,'rgba(255,200,70,.85)',.45+b*.5);at(270,770,()=>yd(1.35+b*.07,-.06));for(let i=0;i<14;i++)el(120+rnd(i)*420+Math.sin(T+i)*20,1150-((T*45+rnd(i+.4)*700)%700),4,4,'#ffe08a',0)});vign(.75)}],
[77.6,'cut',(T,u,q)=>{S(()=>{cam(540,840,mix(1.06,1.22,u),mix(.03,-.02,u),T);wallbg('#e0a24a','#d6963e');rays(745,850,12,T,'rgba(255,246,215,.28)',.24);floor(1190,'#c98540');rr(620,1010,250,330,14,'#fff1dc',8,'#d9654a');tx('1',745,1180,130,'#d9654a');at(745,1010+Math.sin(T*4)*7,cup,1.15,Math.sin(T*3)*.03);AI({x:300,y:1340,t:T,turn:.7,look:[1,-.1],br:.8,bt:-.6,mo:.35,R:[mix(130,235,eo(u)),-500],lean:.07*eo(u),L:[-110,-330]})});for(let i=0;i<3;i++)at(400+i*190,372,()=>{el(0,0,78,78,'#d8483f',7);tx(String(3-i),0,3,92,'#fff')},Math.max(.001,bk(k(T,78.25+i*.17,78.42+i*.17))))}],
[79.65,'whip',(T,u,q)=>{const m=io(k(T,80.3,81.2));S(()=>{cam(540,mix(920,1000,u),mix(1.25,1.8,io(u)),0,T);lockers(T);shade('#1b2348',.42);glow(540,860,430,'rgba(255,205,110,.6)');at(455,850,()=>yd(.55,-.06));AR({x:555,y:1165,s:.88,t:T,sit:1,turn:mix(.6,0,m),look:[mix(.9,0,m),mix(.6,-.1,m)],br:.9,bt:-1,m:-.4,eye:1.12,L:[-30,-120],R:[42,-120]})});vign(.7)}],
[82.72,'black',(T,u,q)=>{c.fillStyle='#0b0709';c.fillRect(0,0,W,H);const a=k(T,83,83.3),b=k(T,83.75,84),p=1+Math.exp(-(Math.max(0,T-83)%1.15)*7)*.025;at(540,760,()=>{if(a>0)at(0,-90,()=>tx('ЖҮЛДЕ МЕ,',0,0,128,'#fff'),mix(1.5,1,eo(a)));if(b>0)at(0,75,()=>tx('ӘЛДЕ БАЛА МА?',0,0,92,'#ffd23f'),mix(1.5,1,eo(b)))},p);c.globalAlpha=k(T,84.9,85.3);tx('Жалғасы бар…',540,1050,64,'#e9dccb',{w:800});at(540,1270,()=>yd(1.1,Math.sin(T*2)*.06))}]];

// ---------- субтитр
let HOT=/^(үйшік|үш-ақ|атылып|есікшені|бітті|шашылды|салтанат|түйілді|екінші|шықпайды|жабыстырып|жоқ|мәдина|сынақ|мәжбүр|тағдыр|жұма|түн|аяла|кетті|желімді|құламайды|есікше|жүлдеге|бабын)/i;
var SUBEND=82.7;var MUTE=[[23.1,28.02],[60.4,62.4]],CH=[]; // бұлтта сөз тұрғанда субтитр қайталанбайды
{let b=[];const fl=()=>{if(b.length)CH.push(b);b=[]};for(const w of WORDS){const n=b.concat([w]).map(x=>x[0]).join(' ').length;if(b.length&&(b.length>=3||n>19))fl();b.push(w);if(/[.,?!»]$/.test(w[0]))fl()}fl()}
function subs(T){if(T>SUBEND||MUTE.some(m=>T>=m[0]&&T<m[1]))return;
 let i=-1;CH.forEach((b,j)=>{if(T>=b[0][1]-.05)i=j});if(i<0)return;const b=CH[i],e=b[b.length-1][2];if(T>e+.45)return;
 const px=78,g=36;c.font=`900 ${px}px MS`;const ws=b.map(w=>w[0].toUpperCase().replace(/[.,]$/,'')),tw=ws.map(w=>c.measureText(w).width),sum=l=>l.reduce((a,j)=>a+tw[j],0)+g*(l.length-1);
 let lines=[ws.map((_,j)=>j)];if(sum(lines[0])>900&&ws.length>1){let best,bd=1e9;for(let s=1;s<ws.length;s++){const a=lines[0].slice(0,s),z=lines[0].slice(s),d=Math.max(sum(a),sum(z));if(d<bd){bd=d;best=[a,z]}}lines=best}
 at(540,1475,()=>lines.forEach((l,li)=>{let x=-sum(l)/2;for(const j of l){const on=k(T,b[j][1]-.05,b[j][1]+.09),act=T>=b[j][1]-.03&&T<(b[j+1]?b[j+1][1]:e+.4)-.03;
  if(on>0)at(x+tw[j]/2,(li-(lines.length-1)/2)*96,()=>{c.globalAlpha=on;tx(ws[j],0,7,px,'#2a130c',{ol:'#2a130c',lw:22});tx(ws[j],0,0,px,HOT.test(b[j][0])?'#ffd23f':'#fff',{ol:'#2a130c',lw:18})},(.6+.4*bk(on))*(act?1.05:1));x+=tw[j]+g}}),Math.min(1,900/Math.max(...lines.map(sum))))}
function draw(T){let i=0;SH.forEach((s,j)=>{if(T>=s[0]-1e-4)i=j});const s=SH[i],nx=SH[i+1],e=nx?nx[0]:END,q=Math.max(0,T-s[0]),u=cl(q/(e-s[0]));
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.fillStyle='#000';c.fillRect(0,0,W,H);
 let ox=0,z=1;if(s[1]=='whip'&&q<.2)ox=(i%2?1:-1)*W*.55*Math.pow(1-q/.2,3);if(nx&&nx[1]=='whip'&&e-T<.12)ox=((i+1)%2?-1:1)*W*.5*Math.pow(1-(e-T)/.12,2);
 if(s[1]=='zoom'&&q<.2)z=1+.35*Math.pow(1-q/.2,3);
 S(()=>{c.translate(540+ox,830);c.scale(z,z);c.translate(-540,-830);s[2](T,u,q)});
 if(Math.abs(ox)>25)S(()=>{for(let j=1;j<=5;j++){c.globalAlpha=.32;c.drawImage(cv,-ox*.13*j,0)}});
 if(s[1]=='zoom'&&q<.13)shade('#fff6dc',.55*(1-q/.13));if(s[1]=='fade'&&q<.35)shade('#000',1-q/.35);if(nx&&nx[1]=='fade'&&e-T<.18)shade('#000',1-(e-T)/.18);if(nx&&nx[1]=='black'&&e-T<.35)shade('#000',1-(e-T)/.35);
 subs(T);S(()=>{c.font='800 34px MS';const w=c.measureText('@korkem_kozqaras').width;c.fillStyle='rgba(60,25,20,.62)';c.fill(RR(56,196,w+44,58,29));tx('@korkem_kozqaras',78+w/2,226,34,'#fff6e6',{w:800})})}

function cover(){draw.T=0;c.setTransform(1,0,0,1,0,0);S(()=>{cam(540,735,1.12,-.02,0);group.noPoster=1;group(0);group.noPoster=0;AI({x:330,y:1400,s:1.12,t:.9,nb:1,turn:.4,look:[.5,.7],eye:1.55,br:1.4,bt:-.7,mo:.85,sweat:1,L:[-112,-590],R:[112,-590]});AR({x:850,y:1400,s:1.05,t:.9,nb:1,turn:-.4,look:[-.5,-.4],br:.8,bt:-.4,mo:.3,L:[-90,-215],holdL:()=>yd(.95,-.15),R:[80,-120]});
  at(505,1290,()=>at(0,0,()=>poly(half1,'#f3e2c3')),.75,-.25);at(640,1370,roof,.7,.35);at(200,1455,()=>door(DC[0]),1,-.5);at(420,1470,()=>door(DC[1]),1,.4);at(930,1480,()=>door(DC[2]),1,.7)});vign(.35);
 at(540,395,()=>{rr(-470,-150,940,300,40,'#d8483f',12,1);tx('ҮШ КҮН',0,-52,136,'#fff',{ol:'#7d1f1c',lw:18});tx('ҚАЛДЫ!',0,72,120,'#ffd23f',{ol:'#7d1f1c',lw:18})},1,-.035);
 part('1-бөлім',745);tx('@korkem_kozqaras',540,1690,58,'#fff',{w:800,ol:'rgba(40,20,20,.7)',lw:12})}

// обложкадағы сериал белгісі
function part(t,x=540){at(x,612,()=>{rr(-250,-40,500,80,40,'#3b2a24',7);tx('ТӘРБИЕШІ · '+t,0,2,38,'#ffd23f')},1,-.035)}
