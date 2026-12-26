const DUR=57,T=[0,2.3,8.1,11.25,15.2,18.75,21.8,27.85,32.3,35.9,39.95,44.05,48.45,57],BEAT=60/118;
// соққылар: [уақыт, күш, түс]
const HITS=[[.42,1,C.gold],[3.28,.6,C.clay],[7.38,.7,C.clay],[8.66,.9,C.silver],[10.06,.6,C.gold],[12.8,.8,C.gold],[17.66,.9,C.neon],[20.44,.7,C.neon],[21.0,.9,C.mint],[24.3,1,C.red],[26.92,.8,C.red],[30.55,.6,C.paper],[31.5,.5,C.gold],[34.68,1,C.neon],[38.64,1.2,C.red],[42.78,1.6,C.red],[46.98,.9,C.neon],[51.22,.7,C.gold],[54.5,1,C.gold]];
const inn=(t,i,d=.38,o=.08)=>back(pr(t,T[i]-o,d)),out=(t,i)=>i>=12?1:1-ei(pr(t,T[i+1]-.24,.24));
const vis=(t,i)=>cl(inn(t,i)*2)*out(t,i);
// ---- басты нысан: сахна сайын [пішін, жоғарғы түс, төменгі түс]
const colH=t=>lerp(330,900,eo(pr(t,36.5,2.3)));
const chartPts=t=>{const p=pr(t,40.2,2.5),f=pr(t,42.78,.3),o=[];for(let i=0;i<=60;i++){const k=i/60;let y=1290-(60+620*Math.pow(k/.74,2.1));if(k>.74)y=lerp(610,1250,ei(cl((k-.74)/.2)));
  const v=k<=.74?p*p*.94+.06*p:f;o.push([120+k*840,lerp(1290,y,eo(v))])}return o};
const HERO=[
 t=>[t<1.05?S.circ(540,880,250,Math.max(.06,Math.abs(Math.cos(cSpin(t))))):null,'#FFE59A','#B87817'],
 t=>[S.rect(150,570,780,790,60),'#D68A5E','#8F4B2C'],
 t=>[S.stele(540,925,410,810),'#6C7690','#262D40'],
 t=>[S.rect(110,1012,860,14,7),C.gold,'#B87817'],
 t=>t<17.35?[S.table(540,1080,860,430),'#B9793F','#5E3517']:[S.bank(540,960,780,720),'#4FC8EE','#12466B'],
 t=>[S.rect(320,480,440,880,64),'#26334F','#0C1428'],
 t=>[S.circ(540-Math.cos(tilt7(t))*330*.94,wy7(t),104),'#FF7A86','#B31D33'],
 t=>[S.book(540,1180,860,330),'#FBEFD2','#D8BE8B'],
 t=>[S.rect(120,640,430,520,40),'#FFFFFF','#CFE6F2'],
 t=>[S.rect(600,1330-colH(t),290,colH(t),14),'#FF7583','#8E1730'],
 t=>[chartPts(t).concat([[960,1310],[120,1310]]),'#FF5D6C','#3A0F28'],
 t=>[S.tri(540,886,704,634),'#2E4C78','#0E1B34'],
 t=>[S.circ(540,lerp(900,880,io(pr(t,55.4,1))),lerp(330,250,io(pr(t,55.4,1)))),mix('#123A66','#FFE59A',pr(t,55.5,.8)),mix('#071226','#B87817',pr(t,55.5,.8))],
];
const cSpin=t=>-(t+57-(t>30?57:0)<0?0:t)*5.2*(1-.25*t);
const tilt7=t=>.0+ .30*elas(pr(t,22.3,1.5))+.03*Math.sin(t*3),wy7=t=>690+Math.sin(tilt7(t))*330*.94+211-100;
const earS=t=>S.ear(540,985,108,580);
let cache={};
function heroPts(i,t){let s=HERO[i](t);if(i===0&&!s[0])s=[earS(t),'#F9DD8C','#B87D22'];return[norm(s[0]),s[1],s[2]]}
function hero(t){let i=0;while(i<12&&t>=T[i+1])i++;let a,b,p=1;
 const M=[[1.05,.5,()=>[norm(S.circ(540,880,250,.5)),'#FFE59A','#B87817'],0],[17.35,.45,()=>[norm(S.table(540,1080,860,430)),'#B9793F','#5E3517'],4]];
 for(const[a0,d,f,s]of M)if(i===s&&t>=a0&&t<a0+d&&t<T[i+1]-.2){a=f();b=heroPts(i,t);p=(t-a0)/d}
 if(!a){if(i<12&&t>T[i+1]-.22){a=heroPts(i,t);b=heroPts(i+1,t);p=(t-T[i+1]+.22)/.52}else if(i>0&&t<T[i]+.3){a=heroPts(i-1,t);b=heroPts(i,t);p=(t-T[i]+.22)/.52}else{b=heroPts(i,t);a=b}}
 return{p:morph(a[0],b[0],p,t),c1:mix(a[1],b[1],p),c2:mix(a[2],b[2],p),m:p<1?Math.sin(Math.PI*cl(p)):0,i}}
function drawHero(h,t){let y0=1e9,y1=-1e9,cx=0,cy=0;h.p.forEach(([x,y])=>{y0=Math.min(y0,y);y1=Math.max(y1,y);cx+=x/N;cy+=y/N});
 if(h.m>.02)glow(cx,cy,560,h.c1,.5*h.m);
 const D=(y1-y0)<40?6:22;sv(()=>{X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=50;X.shadowOffsetY=30;fp(h.p.map(([x,y])=>[x+D*.5,y+D]),mix(h.c2,'#000000',.45))});
 for(let k=D;k>0;k-=4)fp(h.p.map(([x,y])=>[x+k*.5,y+k]),mix(h.c2,'#000000',.4));
 fp(h.p,gr(y0,y1,h.c1,h.c2));ln(h.p,rgba('#FFFFFF',.35),3,true);
 // морф кезіндегі ұшқындар
 if(h.m>.02)for(let i=0;i<70;i++){const q=h.p[(i*37)%N],d=h.m*(60+rn(i)*260),an=Math.atan2(q[1]-cy,q[0]-cx)+h.m*1.4;disc(q[0]+Math.cos(an)*d,q[1]+Math.sin(an)*d,(3+rn(i+9)*10)*h.m,i%3?h.c1:'#FFFFFF')}}
// ---- фон: ежелгі алтын → цифрлық көк
const era=t=>t<17?0:t<18.2?pr(t,17,1.2):t<21.8?1:t<22.6?1-pr(t,21.8,.8)*.85:t<32.2?.15:t<33?.15+.85*pr(t,32.2,.8):t<54.8?1:1-pr(t,54.8,2);
function bg(t){const e=era(t),a=cl(t<30?pr(t,23.6,1.2)*(1-pr(t,27.6,.8)):pr(t,38.2,.8)*(1-pr(t,45,1.2)));
 X.fillStyle=gr(0,H,mix(mix('#1C1426','#0A1734',e),'#2A0C1C',a*.8),mix('#0B0D18','#050A18',e));X.fillRect(0,0,W,H);
 const g=mix(mix('#C9822B','#1C7FD0',e),'#D0213F',a);glow(540+Math.sin(t*.7)*90,880+Math.cos(t*.5)*70,1000,g,.55);
 at(540,900,1,t*.10,()=>{X.globalAlpha=(1-e)*.20;for(let k=0;k<5;k++){const r=390+k*120,n=36+k*12;for(let i=0;i<n;i++)sv(()=>{X.rotate(i/n*TAU*(k%2?-1:1)+(k%2?-t*.16:0));wedge(0,-r,18+k*4,0,C.gold)});disc(0,0,r+46,null,C.gold,2)}});
 if(e>0)sv(()=>{X.globalAlpha=e*.34;X.strokeStyle=C.neon;X.lineWidth=2;for(let i=-14;i<=14;i++){X.beginPath();X.moveTo(540+i*46,1180);X.lineTo(540+i*300,H);X.stroke()}for(let k=0;k<13;k++){const z=((k+t*2.4)%13)/13,y=1180+740*z*z;X.globalAlpha=e*.4*z;X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke()}
  X.globalAlpha=e*.5;for(let i=0;i<26;i++){const x=rn(i)*W,y=H-((t*(120+rn(i+5)*320)+rn(i+2)*H)%H);X.fillStyle=gr(y,y+130,C.neon,'rgba(53,214,255,0)');X.fillRect(x,y,2.5,130)}});
 for(let i=0;i<60;i++){const z=.3+rn(i+40)*1.2,x=(rn(i)*W+Math.sin(t*.8+i)*36*z+t*22*z)%W,y=(rn(i+20)*H-t*46*z+H*9)%H;X.globalAlpha=.16+.5*rn(i+60);disc(x,y,2+z*3.2,mix('#FFD98A','#8FE9FF',e))}X.globalAlpha=1}
// ---- сахналардың бөлшектері
const at7=(t)=>null;
const D=[
// 0 монета → масақ алқабы
t=>{const s=t<1.05;const g=pr(t,1.0,.9);
 if(g>0)for(let k=0;k<3;k++)for(let i=0;i<11;i++){const j=k*11+i,x=-20+i*112+k*37,h=(330+k*110+rn(j)*120),p=back(pr(g,rn(j)*.35,.6)),sw=Math.sin(t*3.4+x*.01+k)*.07;if(Math.abs(x-540)<100&&k==2)continue;sv(()=>{X.globalAlpha=(.4+.28*k)*out(t,0);X.translate(x,1360+k*40+(1-p)*560);X.rotate(sw);ln([[0,0],[0,-h]],'#9A6A20',8);X.translate(0,-h);wheat(200+k*50,mix('#8A5A20','#F2CC70',.3+k*.35),'#7A4A14',1,true)})}
 if(s){X.save();X.translate(540,880);const c=Math.cos(cSpin(t));X.scale(Math.max(.06,Math.abs(c)),1);disc(0,0,205,null,'#9A6212',12);for(let i=0;i<48;i++){const q=i/48*TAU;ln([[Math.cos(q)*224,Math.sin(q)*224],[Math.cos(q)*243,Math.sin(q)*243]],'#A96E16',5)}at(0,6,1,0,()=>{X.globalAlpha=1;wheat(290,'#FFF0B8','#8A5410',1,false)});X.restore();
  const k=(t*1.3+.2)%1;sv(()=>{X.beginPath();X.arc(540,880,250*1,0,TAU);X.clip();X.globalAlpha=.45*Math.abs(c);fp([[200+k*700,600],[270+k*700,600],[150+k*700,1160],[80+k*700,1160]],'#FFFFFF')})}
 else sv(()=>{const o=out(t,0);X.translate(540,985);X.globalAlpha=cl(pr(t,1.3,.2))*o;wheat(585,'#FFE08E','#9C641A',pr(t,1.25,.5))});
 if(t>.95&&t<1.9)for(let i=0;i<16;i++){const p=pr(t,.98+rn(i)*.2,.6);if(p>0&&p<1)sv(()=>{X.translate(540+(rn(i+3)-.5)*400,960+p*p*560);X.scale(1-p*.3,1+p*1.3);disc(0,0,(9+rn(i+8)*18)*(1-p*.5),'#FFD566')})}},
// 1 саз тақтайша
t=>{const v=vis(t,1);sv(()=>{X.globalAlpha=v;const dk='#5B2A17',lt='#EDB088';
 rr(180,600,720,730,42,null,rgba(dk,.45),6);
 const em=(s,y,z,a)=>{const p=back(pr(t,a,.3));if(p<=0)return;at(540,y,lerp(1.5,1,p),0,()=>{X.globalAlpha=v*cl(p);tx(s,3,4,z,lt);tx(s,-3,-4,z,'#4A1F10');tx(s,0,0,z,'#FFF1DC')})};
 em('МЕСОПОТАМИЯ',690,102,3.28);em('б.з.б. ~3000 ж.',796,58,3.62);
 // масақ батуы мен күміс
 const w=back(pr(t,4.18,.35)),s=back(pr(t,4.72,.35));
 if(w>0)at(370,960,lerp(1.9,1,w),-.12,()=>{X.globalAlpha=v*cl(w);sv(()=>{X.translate(4,6);wheat(200,lt,lt,1,false)});wheat(200,'#F6D27A','#5B2A17',1,false)});
 if(s>0)at(710,960,lerp(1.9,1,s),0,()=>{X.globalAlpha=v*cl(s);for(const[a,b,r]of[[-44,34,52],[48,40,52],[2,-34,58]]){disc(a+4,b+7,r,'#5B2A17');disc(a,b,r,gr(b-r,b+r,'#FFFFFF','#8D9BB0'));disc(a,b,r*.66,null,'#77859A',6)}});
 const pl=back(pr(t,4.95,.25));if(pl>0)tx('+',540,955,100*pl,'#4A1F10');
 // сына жазу таяқшамен басылады
 const n=60,k=pr(t,5.3,2.1)*n;for(let i=0;i<k;i++){const x=228+(i%15)*45,y=1105+Math.floor(i/15)*54,a=[0,-1.57,-.7][Math.floor(rn(i)*3)],p=pr(k,i,2);wedge(x+2,y+3,19*lerp(1.7,1,p),a,lt);wedge(x,y,19*lerp(1.7,1,p),a,'#4A1F10')}
 if(t>5.2&&t<7.5){const i=Math.min(n-1,Math.floor(k)),x=228+(i%15)*45,y=1105+Math.floor(i/15)*54,b=Math.abs(Math.sin(t*24))*26;at(x,y-b,1,.5,()=>{fp([[0,0],[-20,-46],[-20,-420],[20,-420],[20,-46]],gr(-420,0,'#F0D08C','#9A6A2A'));ln([[0,-50],[0,-410]],'#80551F',4)})}
 })},
// 2 Хаммурапи бағанасы
t=>{const v=vis(t,2);sv(()=>{X.globalAlpha=v;const L='#98A4BD',M='#3A445C';
 // бедер: тұрған патша мен отырған құдай (жеңіл силуэт)
 at(540,690,1.05,0,()=>{
  fp([[-120,110],[-128,-6],[-112,-42],[-78,-42],[-66,0],[-60,110]],L);disc(-94,-68,25,L);rr(-122,-100,54,24,10,L);fp([[-78,-60],[-62,-30],[-88,-34]],L);ln([[-82,-22],[-40,-40],[-34,-66]],L,14);
  fp([[34,110],[40,34],[24,34],[28,12],[52,2],[58,-44],[94,-44],[106,10],[104,110]],L);disc(74,-70,25,L);fp([[48,-88],[100,-88],[86,-132],[62,-132]],L);ln([[62,-20],[22,-26],[8,-50]],L,14);disc(4,-62,14,null,C.gold,7);rr(92,20,34,90,4,L);ln([[-150,118],[150,118]],L,8)});
 const n=84,k=pr(t,8.4,1.5)*n;for(let i=0;i<k;i++){const x=372+(i%12)*30.5,y=868+Math.floor(i/12)*66;wedge(x+2,y+3,14,[0,-1.57,-.7][Math.floor(rn(i+4)*3)],M);wedge(x,y,14,[0,-1.57,-.7][Math.floor(rn(i+4)*3)],C.gold)}
 ln([[345,844],[735,844]],M,5);
 [[10.06,190,'20%','КҮМІС',C.silver],[10.5,890,'33%','БИДАЙ',C.gold]].forEach(([a,x,s,b,c],q)=>{const p=back(pr(t,a,.32));if(p<=0)return;at(lerp(540,x<540?186:894,p),1010,p*.84,0,()=>{rr(-138,-130,276,290,34,'rgba(9,14,30,.86)',c,6);tx(s,0,-38,124,c);tx(b,0,82,62,C.white)})})})},
// 3 CREDERE
t=>{const v=out(t,3);const F=cl(pr(t,12.62,.2));sv(()=>{X.globalAlpha=v;const L=credere();
 if(F<1)L.forEach(([x,y],i)=>{const d=rn(i)*.35,p=io(pr(t,11.05+d,1.15)),sx=372+(i%12)*30.5,sy=868+Math.floor(i/12)%7*66,a=Math.sin(Math.PI*p);const xx=lerp(sx,x,p)+Math.sin(i+t*3)*170*a+(x-540)*.5*a,yy=lerp(sy,y,p)-a*(120+rn(i+3)*330);X.globalAlpha=v*(1-F)*cl(p*8+.2);wedge(xx,yy,lerp(17,13,p),a*7*(rn(i+7)-.5)*2,i%4?C.gold:C.white)});
 if(F>0){const k=1+.12*(1-eo(pr(t,12.7,.35)));at(540,850,k,0,()=>{X.globalAlpha=v*F;X.shadowColor=C.gold;X.shadowBlur=50;const z=250*860/tw('CREDERE',250,'Se');tx('CREDERE',0,0,z,gr(-90,90,'#FFF3C4',C.gold,'#D08A1E'),{f:'Se'})});
  const p=eo(pr(t,13.0,.35));sv(()=>{X.beginPath();X.rect(0,1030,W,260);X.clip();X.globalAlpha=v;tx('= СЕНІМ',540,1150-(1-p)*230,170,C.white)})}
 })},
// 4 айырбас үстелі → банк
t=>{const v=vis(t,4),b=t<17.3;
 if(b)sv(()=>{const q=v*(1-pr(t,17.15,.15));X.globalAlpha=q;
  for(let i=0;i<9;i++){const x=150+i*93;ln([[x,872],[x+780/9*.6,872]],'rgba(255,220,160,.25)',4)}
  tx('BANCO',540,975,120,'#FFE2AE',{f:'Se'});
  const st=[[200,5],[290,8],[380,4],[800,7],[885,5]];st.forEach(([x,n],j)=>{for(let i=0;i<n;i++){const p=eo(pr(t,15.5+j*.09+i*.05,.28));if(p>0){X.globalAlpha=q*p;const y=846-i*22-(1-p)*420;X.beginPath();X.ellipse(x,y+9,42,14,0,0,TAU);X.fillStyle='#8E5B14';X.fill();X.beginPath();X.ellipse(x,y,42,14,0,0,TAU);X.fillStyle=j%2?'#E6ECF5':'#FFD566';X.fill()}}});X.globalAlpha=q;
  scales(590,560,.42*back(pr(t,15.6,.35))+1e-3,.18*Math.sin(t*6),null,null,C.gold,1);
  for(let i=0;i<5;i++){const p=((t*1.5+i/5)%1);sv(()=>{X.globalAlpha=q*Math.sin(p*Math.PI)*pr(t,16.4,.3);coin(lerp(290,840,p),700-Math.sin(p*Math.PI)*170,34,Math.cos(t*9+i),'')})}});
 else sv(()=>{X.globalAlpha=out(t,4)*pr(t,17.55,.2);
  for(let i=0;i<5;i++){const p=back(pr(t,17.6+i*.05,.3)),x=232+i*134;rr(x,1232-390*p,82,390*p,8,gr(840,1240,'#CFF4FF','#3E9CCB'),'rgba(255,255,255,.6)',3);for(let k=1;k<3;k++)ln([[x+k*27,1226],[x+k*27,1240-380*p]],'rgba(10,50,90,.3)',5)}
  coin(540,728,54,Math.cos(t*4),'₸');const k=((t-17.6)*.9)%1.2;fp([[200+k*700,840],[260+k*700,840],[160+k*700,1240],[100+k*700,1240]],'rgba(255,255,255,.25)')})},
// 5 смартфон
t=>{const v=vis(t,5),pz=back(pr(t,20.98,.25)),dn=Math.sin(Math.PI*pr(t,20.86,.22));sv(()=>{X.globalAlpha=v;
 rr(340,500,400,840,48,gr(500,1340,'#0F2145','#0A1226'));rr(475,516,130,26,13,'#000');
 tx('НЕСИЕ',540,600,58,C.white);rr(372,650,336,220,30,gr(650,870,'#2AB8F0','#2456D6'));coin(436,720,34,1,'₸');for(let i=0;i<3;i++)rr(398,782+i*25,[250,190,120][i]*eo(pr(t,19.1+i*.1,.4)),13,7,'rgba(255,255,255,.6)');
 for(let i=0;i<3;i++){const p=eo(pr(t,19.2+i*.12,.35));X.globalAlpha=v*p;rr(372,900+i*78+(1-p)*60,336,62,18,'rgba(255,255,255,.08)');disc(404,931+i*78+(1-p)*60,15,[C.gold,C.mint,C.neon][i]);rr(434,924+i*78+(1-p)*60,[190,150,210][i],13,7,'rgba(255,255,255,.35)')}X.globalAlpha=v;
 const on=t>20.97,pl=1+.03*Math.sin(t*10);at(540,1210,(1-.1*dn)*(on?1:pl)*lerp(1,1.32,back(pr(t,20.1,.3))),0,()=>{X.shadowColor=on?C.mint:C.neon;X.shadowBlur=60;rr(-172,-56,344,112,56,on?C.mint:C.neon);X.shadowBlur=0;tx('МАҚҰЛДАУ',on?-24:0,3,on?54:60,'#06182C');if(on)ln([[112,2],[126,17],[150,-15]].map(([x,y])=>[x-4,y]),'#06182C',10*pz+.1)});
 const f=eo(pr(t,20.45,.4)),q=1-pr(t,21.3,.25);at(610+(1-f)*330,1262+(1-f)*330+dn*-14,1,-.35,()=>{X.globalAlpha=v*f*q;rr(-34,0,68,250,34,'#F7D3B2','#5E3A22',5);rr(-20,8,40,38,16,'#FFEFE2')})});
 ring(540,1210,t,21,C.mint,620,34)},
// 6 таразы, % — рибa
t=>{const v=vis(t,6),a=tilt7(t);sv(()=>{X.globalAlpha=v;scales(540,690,.94,a,null,()=>{for(const[x,y]of[[-46,0],[0,0],[46,0],[-24,-34],[24,-34]])coin(x,y-14,24,1,'')})});
 const h=heroPts(6,t)[0];let cx=0,cy=0;h.forEach(q=>{cx+=q[0]/N;cy+=q[1]/N});sv(()=>{X.globalAlpha=v;tx('%',cx,cy+4,150,C.white);
 const p=pr(t,26.54,.38);if(p>0){at(cx,cy,lerp(2,1,back(p)),0,()=>{X.globalAlpha=v*cl(p*2);disc(0,0,128,null,C.white,24);ln([[-88,-88],[88,88]],C.white,24);disc(0,0,128,null,C.red,14);ln([[-88,-88],[88,88]],C.red,14)})}})},
// 7 қолжазба, теңесу
t=>{const v=vis(t,7),z=lerp(.24,0,elas(pr(t,30.9,1.3)));sv(()=>{X.globalAlpha=v;
 ln([[540,1000],[540,1326]],'#A5814A',7);
 for(let s=0;s<2;s++)for(let i=0;i<6;i++)rr(s?590:160,1052+i*42,[300,270,320,250,310,200][i]*.98,11,5,'rgba(110,72,30,.38)');
 // парақтар ұшып ашылады
 for(let i=0;i<7;i++){const p=pr(t,27.95+i*.19,.5);if(p<=0||p>=1)continue;const q=Math.cos(p*Math.PI),h=330,l=Math.sin(p*Math.PI)*150;fp([[540,1006],[540+q*424,1006-l-20],[540+q*424,1006+h-l],[540,1006+h]],gr(850,1330,'#FFF6DF',q>0?'#E3CB9A':'#CDB07A'));for(let k=0;k<4;k++)ln([[540+q*60,1080+k*52-l*.2],[540+q*360,1080+k*52-l*.85]],'rgba(110,72,30,.35)',7)}
 const g=back(pr(t,29.3,.35));if(g>0){tx('%',750,1164,250*g,'#7A2E1C',{f:'Se'})}
 const p=io(pr(t,30.15,.45));if(p>0){const L=[];for(let i=0;i<=24*p;i++){const k=i/24;L.push([610+k*280,1270-k*220+Math.sin(k*9)*13])}ln(L,C.red,22);const e=L[L.length-1];if(t<31.2)at(e[0]+pr(t,30.7,.4)*260,e[1]-pr(t,30.7,.4)*300,1,.5,()=>{X.beginPath();X.moveTo(0,0);X.bezierCurveTo(-70,-130,-50,-280,20,-350);X.bezierCurveTo(70,-250,60,-120,0,0);X.fillStyle='#FFFFFF';X.fill();ln([[0,0],[14,-320]],'#93A0B5',5)})}
 scales(540,560,.66*cl(inn(t,7),0,1.1),z,()=>{coin(0,-30,46,1,'')},()=>{coin(0,-30,46,1,'')},C.gold,0);})},
// 8 болашақ → бүгін
t=>{const v=vis(t,8);sv(()=>{X.globalAlpha=v;
 rr(120,640,430,130,[40,40,0,0],C.red);for(const x of[230,440])rr(x-13,600,26,64,13,'#E8EEF6','#6B7A92',4);
 tx('БҮГІН',335,722,84,C.white);
 // табыс бағандары өседі
 const n=9,k=pr(t,33.5,1.9)*n;for(let i=0;i<k;i++){const p=eo(pr(k,i,1)),c=i%3,r=Math.floor(i/3);coin(210+c*125,1085-r*104,48*p,1,'₸')}
 for(let i=14;i>=0;i--){const u=(t-32.3)*1.25+.8-i*.36,p=cl(u/2.2);const yr=2027+i;if(u<0||u>2.2)continue;const e=Math.pow(p,1.8),x=lerp(1190,400,e),s=lerp(1.05,.22,e),y=lerp(900,900,e)+Math.sin(i*2)*lerp(190,0,e);at(x,y,s,lerp(.16,-.3,e),()=>{X.globalAlpha=v*cl(p*9)*(1-pr(p,.86,.14));rr(-150,-165,300,330,30,'#EAF7FF',C.neon,8);rr(-150,-165,300,88,[30,30,0,0],'#1D6FC0');tx(yr,0,24,124,'#0C2348');coin(0,118,30,1,'')});if(p>.12&&p<.86)for(let q=0;q<3;q++)ln([[x+170*s+q*8,y-60+q*60],[x+(170+190*(1-e))*s,y-60+q*60]],rgba(C.neon,.55*v),7)}
 })},
// 9 қарыз бағанасы
t=>{const v=vis(t,9);sv(()=>{X.globalAlpha=v;const h=colH(t);for(let y=1330-18;y>1330-h;y-=22)ln([[606,y],[884,y]],'rgba(255,225,225,.38)',4);
 sv(()=>{X.translate(745,1330-h/2);X.rotate(-Math.PI/2);tx('ҚАРЫЗ',0,0,Math.min(180,h*.34),C.white)});
 for(let i=0;i<9;i++){const p=pr(t,36.1+i*.27,.42);if(p>0&&p<1)at(745+(rn(i)-.5)*300*(1-p),lerp(320,1330-h,ei(p)),1,(1-p)*(rn(i+3)-.5)*3,()=>rr(-145,-10,290,22,5,'#FFF3F3','#C4304A',3))}
 globe(320,1110,210*cl(inn(t,9),0,1.08),t,1,C.neon);tx('ЖІӨ',320,1090,120,C.white,{st:'#071226',lw:16});tx('1×',320,1200,84,C.neon,{st:'#071226',lw:14});
 ln([[90,1336],[990,1336]],'rgba(255,255,255,.6)',6);
 for(const[y,a]of[[900,37.4],[455,38.6]]){const p=eo(pr(t,a,.3));if(p>0){X.setLineDash([16,14]);ln([[110,y],[110+800*p,y]],'rgba(255,255,255,.5)',4);X.setLineDash([])}}
 const c=lerp(1,2,io(pr(t,36.6,2.0))),f=t>38.62;if(!f)at(310,650,1+.35*(1-eo(pr(t,38.64,.35)))*(f?1:0),0,()=>tx(f?'2×+':c.toFixed(1)+'×',0,0,f?230:180,f?C.red:C.white))})},
// 10 инфляция → дағдарыс
t=>{const v=vis(t,10),P=chartPts(t);sv(()=>{X.globalAlpha=v;for(let i=0;i<6;i++)ln([[120,1310-i*140],[960,1310-i*140]],'rgba(255,255,255,.12)',3);
 for(let i=0;i<9;i++){const k=(i+.5)/12.2,q=P[Math.floor(k*60)],h=(1300-q[1])*.5;rr(q[0]-24,1300-h,48,h,8,'rgba(255,255,255,.22)')}
 const up=P.slice(0,45),dw=P.slice(44);X.shadowColor=C.red;X.shadowBlur=40;ln(up,C.white,15);if(t>42.78)ln(dw,C.red,17);X.shadowBlur=0;
 let m=up.reduce((a,b)=>b[1]<a[1]?b:a);if(t<42.8){disc(m[0],m[1],22+6*Math.sin(t*20),C.white);glow(m[0],m[1],150,C.red,.7)}
 else{const q=pr(t,42.78,1.1);for(let i=0;i<34;i++){const an=-2.6+rn(i)*2.4,sp=300+rn(i+4)*620,x=742+Math.cos(an)*sp*q,y=620+Math.sin(an)*sp*q+980*q*q,s=16+rn(i+9)*42;at(x,y,1,q*9*(rn(i+2)-.5),()=>fp([[-s,-s*.5],[s*.7,-s],[s*.4,s]],i%3?C.red:'#FFD5DA'))}
  const cr=pr(t,42.78,.2);ln([[742,620],[700,760],[760,850],[690,1000],[750,1130],[700,1300]].slice(0,1+Math.ceil(cr*5)),'#12060E',13)}})},
// 11 пирамида
t=>{const v=vis(t,11),g=50*back(pr(t,46.42,.5));sv(()=>{X.globalAlpha=v;X.translate(540,560);X.scale(.88,.88);X.translate(-540,-560);
 const lev=[[570,730,C.gold,'#C17F1B'],[742,930,'#4AA8E8','#235C9E'],[942,1110,'#33699F','#1C3F70'],[1122,1290,'#27466F','#13294A']];
 lev.forEach(([a,b,c,d],i)=>{const p=back(pr(t,44.1+(3-i)*.14,.4));if(p<=0)return;const wd=y=>(y-570)/720*400,dy=(i?g*.35:-g);at(540,(a+b)/2+dy,p,(1-p)*(i%2?.8:-.8),()=>{const m=(a+b)/2;fp([[-wd(a),a-m],[wd(a),a-m],[wd(b),b-m],[-wd(b),b-m]],gr(a-m,b-m,c,d));ln([[-wd(a),a-m],[wd(a),a-m]],'rgba(255,255,255,.5)',4);
   const n=[1,4,7,10][i];for(let k=0;k<n;k++){const sp=[0,82,74,68][i];person((k-(n-1)/2)*sp,[36,8,8,8][i],[62,50,46,42][i],i?'rgba(255,255,255,.82)':'#4A2A05')}})});
 for(let i=0;i<20;i++){const u=((t-44.6)*.9+i/20)%1,s=i%2?1:-1;if(t<44.7)continue;const y=lerp(1270,560-g,io(u)),x=540+s*(lerp(440,60,io(u))+22);X.globalAlpha=v*Math.sin(Math.PI*u);coin(x,y,23,Math.cos(t*8+i),'')}X.globalAlpha=v;
 if(t>45)glow(540,600-g,230,C.gold,.55)})},
// 12 жаһандық тор → монета (loop)
t=>{const v=vis(t,12),e=pr(t,55.3,.6);sv(()=>{X.globalAlpha=v*(1-e);globe(540,900,330,t,.75,C.neon);
 for(let i=0;i<9;i++){const p=((t*.5+rn(i))%1),r0=pr(t,48.8+i*.22,.4);if(r0<=0)continue;const a=rn(i+3)*TAU+t*.12,b=a+1.4+rn(i+7)*1.6,A=[540+Math.cos(a)*330,900+Math.sin(a)*330],B=[540+Math.cos(b)*330,900+Math.sin(b)*330],m=[540+Math.cos((a+b)/2)*560,900+Math.sin((a+b)/2)*560];X.beginPath();X.moveTo(...A);X.quadraticCurveTo(...m,...B);X.strokeStyle=rgba(i%2?C.neon:C.gold,.75*r0);X.lineWidth=5;X.stroke();const q=[0,1].map(k=>(1-p)*(1-p)*A[k]+2*p*(1-p)*m[k]+p*p*B[k]);disc(...q,12,C.white);disc(...A,14,C.neon);disc(...B,14,C.gold)}
 X.globalAlpha=v});
 const w=back(pr(t,49.7,.45)),pc=back(pr(t,50.4,.4)),mg=io(pr(t,52.6,.7));
 sv(()=>{X.globalAlpha=1-pr(t,56.1,.4);if(w>0){glow(540,900,330,C.gold,.55*w*(1-e));at(540-105*(1-mg)*pc,900,.98*w*lerp(1,.72,e),-.14*(1-mg)*pc,()=>wheat(lerp(400,540,mg*(1-e)),'#FFE08E','#8A5410',1,false))}
 if(pc>0&&e<1)sv(()=>{X.globalAlpha*=1-e;const q=mg;tx('%',540+lerp(130,0,q),lerp(900,905,q),lerp(250,200,q)*pc,C.white,{st:'#071226',lw:18})})});
 const c=io(pr(t,52.7,1.6));if(c>0)sv(()=>{X.globalAlpha=1-e;X.beginPath();X.arc(540,900,374,-Math.PI/2,-Math.PI/2+TAU*c);X.strokeStyle=C.gold;X.lineWidth=24;X.lineCap='round';X.shadowColor=C.gold;X.shadowBlur=40;X.stroke()});
 if(t>56)sv(()=>{X.globalAlpha=pr(t,56.1,.4);disc(540,880,205,null,'#9A6212',12);for(let i=0;i<48;i++){const q=i/48*TAU;ln([[540+Math.cos(q)*224,880+Math.sin(q)*224],[540+Math.cos(q)*243,880+Math.sin(q)*243]],'#A96E16',5)}at(540,886,1,0,()=>wheat(290,'#FFF0B8','#8A5410',1,false))})},
];
function globe(x,y,R,t,a,c){if(R<2)return;const g=X.createRadialGradient(x-R*.35,y-R*.4,R*.1,x,y,R);g.addColorStop(0,'#1F5E9C');g.addColorStop(1,'#061428');disc(x,y,R,g,rgba(c,.9),6);
 const ro=t*.55,tl=.35;const pj=(lo,la)=>{const p=la*Math.PI/180,l=lo*Math.PI/180+ro,X0=Math.cos(p)*Math.sin(l),Y0=Math.sin(p),Z0=Math.cos(p)*Math.cos(l);return[x+R*X0,y-R*(Y0*Math.cos(tl)-Z0*Math.sin(tl)),Y0*Math.sin(tl)+Z0*Math.cos(tl)]};
 X.save();X.globalAlpha*=a;X.strokeStyle=rgba(c,.5);X.lineWidth=2.5;const L=f=>{X.beginPath();let on=0;for(let i=0;i<=60;i++){const q=f(i/60);if(q[2]>0){on?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]);on=1}else on=0}X.stroke()};
 for(let l=0;l<360;l+=30)L(k=>pj(l,-90+k*180));for(let l=-60;l<=60;l+=30)L(k=>pj(k*360,l));
 X.fillStyle=mix(c,'#FFFFFF',.35);LAND.forEach(([lo,la])=>{const q=pj(lo,la);if(q[2]>.02){X.beginPath();X.arc(q[0],q[1],R*.0165*(.4+.6*q[2]),0,TAU);X.fill()}});X.restore()}
let _cr;function credere(){if(_cr)return _cr;const c=document.createElement('canvas');c.width=W;c.height=H;const o=X;X=c.getContext('2d');const z=250*860/tw('CREDERE',250,'Se');tx('CREDERE',540,850,z,'#fff',{f:'Se'});const d=X.getImageData(0,0,W,H).data;X=o;_cr=[];for(let y=700;y<1000;y+=11)for(let x=60+(y%2)*5;x<1020;x+=11)if(d[(y*W+x)*4+3]>128)_cr.push([x,y]);return _cr}
// ---- титрлер (кестедегі мәтін)
function titles(t){
 title('АҚШАДАН',330,200,t,.3,2.3,{});title('БҰРЫН',520,200,t,.62,2.3,{c:C.gold});
 title('ХАММУРАПИ ЗАҢЫ',310,142,t,8.4,11.2,{line:C.gold});title('б.з.б. ~1750 ж.',455,74,t,8.8,11.2,{c:C.gold});
 title('БАНК',400,260,t,17.66,18.8,{c:C.white,line:C.neon});
 title('1 БАТЫРМА',350,190,t,20.16,21.8,{c:C.neon,sg:.015});
 title('% — ШЕКТЕУ',300,170,t,24.0,27.8,{c:C.white});title('РИБА',480,160,t,25.94,27.8,{c:C.red});
 title('ӨСІМСІЗ ҚАРЫЗ',315,158,t,30.1,32.3,{c:C.white,line:C.gold});title('Ислам · Христиан · Яһуди',450,62,t,30.9,32.3,{c:C.gold,sg:.008});
 title('БОЛАШАҚ ТАБЫС',320,150,t,33.5,35.9,{c:C.white});if(t>34.4&&t<35.7)arrow(300,478,1.1,0,C.neon,pr(t,34.5,.25));title('БҮГІН',478,160,t,34.66,35.9,{c:C.neon,x:580});
 title('ӘЛЕМДІК ҚАРЫЗ',300,150,t,35.98,39.9,{c:C.white});title('2× ЖІӨ+',650,190,t,38.6,39.9,{c:C.red,x:330,mw:450});
 title('ИНФЛЯЦИЯ',340,170,t,41.0,42.78,{x:440,mw:660});if(t>41.2&&t<42.7)arrow(880,345,1.4,-Math.PI/2,C.red,pr(t,41.25,.2));
 title('ДАҒДАРЫС',340,180,t,42.78,44.05,{c:C.red,x:440,mw:660,sg:.012});if(t>42.9&&t<43.9)arrow(880,345,1.4,Math.PI/2,C.white,pr(t,42.95,.2));
 const g=40*back(pr(t,46.98,.45));title('ӘЛЕУМЕТТІК',395-g,150,t,46.3,48.45,{c:C.white});title('АЛШАҚТЫҚ',1284+g*.5,122,t,46.75,48.45,{c:C.gold,mw:760});
 title('СЕНІМ ТЕТІГІ',240,140,t,50.7,55.5,{c:C.gold});if(t>52.0&&t<55.3)arrow(540,340,.6,Math.PI/2,C.white,pr(t,52.0,.25));title('ЖАҺАНДЫҚ ЖҮЙЕ',435,122,t,52.4,55.5,{c:C.neon});
}
function subs(t){for(let i=0;i<SUBS.length;i++){const s=SUBS[i],a=s[0][1]-.06,n=i+1<SUBS.length?SUBS[i+1][0][1]-.06:55.1;const b=Math.min(n,s[s.length-1][1]+1.1);if(t<a||t>=b)continue;
 let z=60;const f=()=>s.map(w=>tw(w[0],z,'Ru',800));let ws=f(),g=18,tot=ws.reduce((p,q)=>p+q,0)+g*(s.length-1);if(tot>840){z*=840/tot;ws=f();tot=ws.reduce((p,q)=>p+q,0)+g*(s.length-1)}
 const p=back(pr(t,a,.16)),y=1468;at(540,y,lerp(.86,1,p),0,()=>{rr(-tot/2-34,-54,tot+68,108,30,'rgba(5,9,22,.72)');let x=-tot/2;s.forEach((w,j)=>{const nx=j+1<s.length?s[j+1][1]:b,on=t>=w[1]-.05&&t<nx-.05;tx(w[0],x+ws[j]/2,3,z,on?C.gold:C.white,{f:'Ru',w:800});x+=ws[j]+g})})}}
// ---- камера
function cam(t){let i=0;while(i<12&&t>=T[i+1])i++;const u=pr(t,T[i],T[i+1]-T[i]),a=t-T[i],b=T[i+1]-t;let s=1+.05*u,x=0,y=0,r=0;const d=i%2?1:-1;
 if(i>0&&a<.4){const p=1-eo(a/.4);s*=1+.28*p;x+=d*170*p;r+=d*.05*p}if(i<12&&b<.2){const p=ei(1-b/.2);s*=1+.16*p;x-=-d*-1*110*p*-1;r-=d*.03*p}
 const quiet=(t>21.3&&t<32.3)||t>54.8;if(!quiet&&t>2.3)s*=1+.012*Math.exp(-((t%BEAT)/BEAT)*5);
 HITS.forEach(([h,k])=>{const q=t-h;if(q>=0&&q<.42){const e=Math.pow(1-q/.42,2)*k;x+=Math.sin(q*95)*15*e;y+=Math.cos(q*83)*18*e;s*=1+.035*e}});
 if(i===2)y+=lerp(110,0,eo(pr(t,8.1,1.5)));if(t>56){const p=pr(t,56,1);s=lerp(s,1,p);x*=1-p;r*=1-p}return{s,x,y,r,i}}
let G;function noise(){const c=document.createElement('canvas');c.width=c.height=270;const x=c.getContext('2d'),d=x.createImageData(270,270);for(let i=0;i<270*270;i++){const v=rn(i)*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=26}x.putImageData(d,0,0);return c}
function frame(t,clean){const k=cam(t);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.shadowBlur=0;X.shadowColor='transparent';
 sv(()=>{X.translate(540,960);X.scale(1+(k.s-1)*.4,1+(k.s-1)*.4);X.rotate(k.r*.4);X.translate(-540+k.x*.35,-960+k.y*.35);X.scale(1.06,1.06);X.translate(-30,-54);bg(t)});
 sv(()=>{X.translate(540+k.x,900+k.y);X.scale(k.s,k.s);X.rotate(k.r);X.translate(-540,-900);
  if(k.i===6){D[6](t)}drawHero(hero(t),t);
  D.forEach((f,i)=>{if(t>=T[i]-.1&&t<T[i+1]||(i===12&&t>=T[12]-.1))f(t)});
  HITS.forEach(([h,p,c],i)=>{ring(540,900,t,h,c,560+p*160,22);burst(540,880,t,h,c,Math.round(30*p),520,i)})});
 HITS.forEach(([h,p,c])=>{const q=pr(t,h,.22);if(q>0&&q<1){X.fillStyle=rgba(c,(1-q)*.2*p);X.fillRect(0,0,W,H)}});
 const g=X.createRadialGradient(540,900,520,540,960,1180);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.62)');X.fillStyle=g;X.fillRect(0,0,W,H);
 if(!clean){sv(()=>{X.translate(540,400);const q=1+(k.s-1)*.35;X.scale(q,q);X.translate(-540+k.x*.4,-400+k.y*.4);titles(t)});subs(t);sv(()=>{X.globalAlpha=.62;tx('@soihan_bloger',540,1575,40,C.white,{f:'Ru',w:600})})}
 }
let M,B,bx;async function setup(){for(const f of['700 40px Os','800 40px Ru','600 40px Ru','700 40px Se'])await document.fonts.load(f,'АқәғңөұүһіCREDERE₸');await document.fonts.ready;M=document.getElementById('c').getContext('2d',{willReadFrequently:false});B=document.createElement('canvas');B.width=W;B.height=H;bx=B.getContext('2d');X=bx;credere();G=noise()}
function draw(t,sh=0){X=bx;let i=0;while(i<12&&t>=T[i+1])i++;const near=T.slice(1,13).some(q=>t>q-.2&&t<q+.24);const n=sh&&near?4:1;M.globalAlpha=1;M.globalCompositeOperation='source-over';
 for(let k=0;k<n;k++){frame(Math.min(DUR,t+k*sh/n));M.globalAlpha=1/(k+1);M.drawImage(B,0,0)}
 M.globalAlpha=.5;M.globalCompositeOperation='overlay';const ox=Math.floor(rn(t*30)*270),oy=Math.floor(rn(t*30+5)*270);for(let y=-oy;y<H;y+=270)for(let x=-ox;x<W;x+=270)M.drawImage(G,x,y);M.globalAlpha=1;M.globalCompositeOperation='source-over'}
function cover(){X=bx;const s=SUBS;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;bg(1);X=M;M.globalAlpha=1;M.drawImage(B,0,0);X.globalAlpha=1;X.fillStyle=gr(0,H,'rgba(5,8,20,.75)','rgba(5,8,20,.05)');X.fillRect(0,0,W,H);
 glow(540,1060,640,C.gold,.5);sv(()=>{X.translate(540,1185);wheatHalf()});
 const F=(s,y,z,c)=>{const w=tw(s,z);tx(s,540,y,w>900?z*900/w:z,c,{st:'rgba(5,8,20,.9)',lw:22})};F('НЕСИЕ',400,270,C.gold);F('АҚШАДАН БҰРЫН',605,200,C.white);F('ПАЙДА БОЛҒАН',765,150,C.white);tx('@soihan_bloger',540,1575,40,C.white,{f:'Ru',w:600})}
function wheatHalf(){sv(()=>{X.beginPath();X.rect(-500,-500,500,1000);X.clip();coin(0,0,300,1,'');disc(0,0,246,null,'#9A6212',12);tx('₸',0,16,320,'#8A5410')});
 for(let i=0;i<44;i++){const p=rn(i);grain(20+p*330,(rn(i+5)-.5)*560*(1-p*.55),20+rn(i+8)*16,rn(i+2)*3,'#FFD87A','#9C641A')}
 at(150,-30,1,.28,()=>wheat(560,'#FFE08E','#8A5410',1,true));ln([[0,-300],[24,-200],[-18,-90],[22,30],[-20,150],[14,240],[0,300]],'#FFF3C4',8)}
