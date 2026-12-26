let WORDS=[],DUR=59.45;
const RED='#FF2438',CY='#3FE0FF',WH='#F4F6FF',GOLD='#FFC83D',BK='#050509';
const blinkAt=(t,a)=>1-Math.min(1,Math.abs(t-a)/.09);
const line=(p,close)=>{X.beginPath();p.forEach((q,i)=>i?X.lineTo(...q):X.moveTo(...q));if(close)X.closePath()};
// неон сызық
function neon(d,c,w=8,a=1){X.lineJoin=X.lineCap='round';g(()=>{X.globalCompositeOperation='lighter';const A=X.globalAlpha*a;for(const [k,q] of[[7,.07],[4,.13],[2.2,.25]]){X.globalAlpha=A*q;d();X.lineWidth=w*k;X.strokeStyle=c;X.stroke()}X.globalAlpha=A;d();X.lineWidth=w;X.strokeStyle=c;X.stroke();d();X.lineWidth=w*.4;X.strokeStyle='rgba(255,255,255,.85)';X.stroke()})}
function base(c='rgba(60,70,110,.30)',y=820){X.fillStyle=BK;X.fillRect(-2500,-2500,6000,7000);X.fillStyle=rad(540,y,1150,c,'rgba(0,0,0,0)');X.fillRect(-900,-900,2900,3800)}
function dust(t,c='#fff',n=36,vy=-30){for(let i=0;i<n;i++){const y=((rnd(i*3)*2000+t*vy*(1+rnd(i)))%2000+2000)%2000-40;X.globalAlpha=.10+.22*rnd(i*7)*(.5+.5*S(t*1.4+i));el(rnd(i)*1080+S(t*.6+i)*30,y,2+rnd(i*2)*5,2+rnd(i*2)*5,c,0)}X.globalAlpha=1}
/* ---------- стикмен: (0,0)=жамбас ---------- */
function stick(o={}){const {t=0,arms=[[-.5,-.2],[.5,.2]],legs=[[-.18,-.08],[.18,.08]],lean=0,hx=0,c=WH,w=19,rim=null,bend=0}=o;
 const all=[];const L=(p)=>all.push(p);const sh=[S(-lean+PI)*0+S(lean)*170,-Math.cos(lean)*170],neck=[S(lean+bend)*205,-Math.cos(lean+bend)*205];
 legs.forEach(([a,b])=>{const k=ang(0,0,a,112);L([[0,0],k,ang(...k,b,112)])});L([[0,0],[S(lean+bend*.4)*95,-Math.cos(lean+bend*.4)*95],sh,neck]);
 const H=arms.map(([a,b])=>{const k=ang(...sh,a,88);const h=ang(...k,b,88);L([sh,k,h]);return h});
 const head=[neck[0]+S(lean+bend+hx)*50,neck[1]-Math.cos(lean+bend+hx)*50];
 X.lineCap=X.lineJoin='round';if(rim){g(()=>{X.globalCompositeOperation='lighter';for(const [k,a] of[[3.4,.10],[2,.2]]){X.globalAlpha=a;for(const p of all){line(p);X.lineWidth=w*k;X.strokeStyle=rim;X.stroke()}el(...head,56+w*k*.4,56+w*k*.4,rim,0)}})}
 if(o.held)o.held(H,'back');
 for(const p of all){line(p);X.lineWidth=w;X.strokeStyle=c;X.stroke()}
 at(...head,1,lean+bend+hx,()=>{el(0,0,56,58,c,0);if(o.back)return;const e=o.eye||'open',fx=(o.lx||0)*14,fy=(o.ly||0)*10,bl=o.bl||0;
  for(const s of[-1,1]){const x=s*20+fx,y=-4+fy;if(e=='closed'||bl>.6){path(`M${x-10},${y} Q${x},${y+7} ${x+10},${y}`,null,6,'#111')}else{el(x,y,e=='wide'?9:6.5,(e=='wide'?12:9)*(1-bl),'#111',0)}
   if(o.brow){at(x,y-19,1,-s*o.brow,()=>path('M-11,0 L11,0',null,5.5,'#111'))}}
  const m=o.mouth||'flat';if(m=='flat')path(`M${fx-11},${24+fy} L${fx+11},${24+fy}`,null,5.5,'#111');if(m=='sad')path(`M${fx-13},${30+fy} Q${fx},${18+fy} ${fx+13},${30+fy}`,null,5.5,'#111');if(m=='smile')path(`M${fx-14},${20+fy} Q${fx},${34+fy} ${fx+14},${20+fy}`,null,5.5,'#111');if(m=='yawn')el(fx,25+fy,10+4*(o.mk||1),4+17*(o.mk||1),'#111',0);if(m=='grit'){rr(fx-16,17+fy,32,15,5,'#111',0);path(`M${fx-10},${24+fy} l20,0`,null,2.5,'#fff')}
  if(o.sweat)path(`M58,-24 q-9,16 0,20 q9,-4 0,-20Z`,'#9FDFFF',0)});
 if(o.held)o.held(H,'front',head);return{H,head}}
/* ---------- заттар ---------- */
function coin(x,y,r,th=0,gr=0){at(x,y,[Math.max(.12,Math.abs(Math.cos(th))),1],0,()=>{el(0,0,r,r,gr?'#7D8089':'#E8A81E',0);el(0,0,r*.84,r*.84,gr?'#A9ACB6':GOLD,0);T('₸',0,r*.05,r*1.15,gr?'#6A6D77':'#A66E00')})}
function hour(x,y,s,o={}){const c=o.c||GOLD,k=o.k??.5;at(x,y,s,o.r||0,()=>{if(o.glow!==0)glow(0,0,150,c==CY?'rgba(60,210,255,.75)':'rgba(255,190,50,.6)',o.glow||1);
  path('M-42,-66 C-42,-24 -12,-14 -7,0 C-12,14 -42,24 -42,66 L42,66 C42,24 12,14 7,0 C12,-14 42,-24 42,-66Z','rgba(210,235,255,.20)',5,'rgba(255,255,255,.9)');
  g(()=>{X.beginPath();X.moveTo(-37,-66);X.bezierCurveTo(-37,-26,-10,-14,-5,0);X.bezierCurveTo(-10,14,-37,26,-37,66);X.lineTo(37,66);X.bezierCurveTo(37,26,10,14,5,0);X.bezierCurveTo(10,-14,37,-26,37,-66);X.clip();X.fillStyle=c;X.fillRect(-40,-58+k*50,80,60-k*50);X.fillRect(-2,0,4,62);X.beginPath();X.moveTo(-46,70);X.lineTo(0,62-k*46);X.lineTo(46,70);X.fill()});
  for(const q of[-1,1])rr(-52,q*70-8,104,16,7,c==CY?'#DDF8FF':c==GOLD?'#FFE7A6':'#B9BCC6',0)})}
function smoke(x,y,s,a,seed=0,c='#8B8E99'){for(let i=0;i<7;i++){const an=rnd(i+seed)*TAU,r=rnd(i*3+seed)*70*s;X.globalAlpha=a*(.18+.2*rnd(i*5+seed));el(x+Math.cos(an)*r,y+S(an)*r*.7,(38+rnd(i+seed*2)*46)*s,(34+rnd(i*2+seed)*40)*s,c,0)}X.globalAlpha=1}
function chain(p,t,k=1,c=RED){let tot=0;const seg=[];for(let i=1;i<p.length;i++){const d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);seg.push(d);tot+=d}const n=Math.floor(tot/27);for(let j=0;j<=n*k;j++){let d=j*27,i=0;while(i<seg.length-1&&d>seg[i]){d-=seg[i];i++}const q=d/seg[i],x=mix(p[i][0],p[i+1][0],q),y=mix(p[i][1],p[i+1][1],q),a=Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0]);at(x,y,1,a,()=>{const d=()=>{X.beginPath();j%2?X.roundRect(-19,-4,38,8,4):X.roundRect(-19,-11,38,22,11)};g(()=>{X.globalCompositeOperation='lighter';X.globalAlpha=.25;d();X.lineWidth=20;X.strokeStyle=c;X.stroke()});d();X.lineWidth=7;X.strokeStyle=c;X.stroke();d();X.lineWidth=2;X.strokeStyle='rgba(255,255,255,.6)';X.stroke()})}}
/* ---------- шұңқыр ---------- */
function pit(x,y,r,t,o={}){const f=o.freeze||0,sq=o.sq||.34,c=f?`rgb(${mix(255,120,f)},${mix(36,130,f)},${mix(56,150,f)})`:RED;g(()=>{glow(x,y,r*1.75,`rgba(255,20,45,${.5*(1-f)})`);X.beginPath();X.ellipse(x,y,r,r*sq,0,0,TAU);X.fillStyle='#070005';X.fill();X.clip();X.fillStyle=lin(0,y-r*sq,0,y+r*sq,'#14000a',f?'#1b1d24':'#4d0716');X.fillRect(x-r,y-r,2*r,2*r);
   for(let i=0;i<9;i++){const k=((i+(1-f)*((t*.9)%1))/9),q=1-k*.86;X.globalAlpha=(1-k)*.85;X.beginPath();X.ellipse(x,y+k*r*.52,r*q,r*sq*q,0,0,TAU);X.lineWidth=6*(1-k)+1.5;X.strokeStyle=c;X.stroke()}X.globalAlpha=1;for(let i=0;i<14;i++){const a=i*TAU/14+(1-f)*t*.25;X.globalAlpha=.35;path(`M${x+Math.cos(a)*r},${y+S(a)*r*sq} L${x+Math.cos(a)*r*.14},${y+r*.45+S(a)*r*.05}`,null,2.5,c)}X.globalAlpha=1});
  neon(()=>{X.beginPath();X.ellipse(x,y,r,r*sq,0,0,TAU)},c,9)}
function magnet(x,y,tx,ty,t,a,n=5){for(let i=0;i<n;i++){const o=(i-(n-1)/2);X.globalAlpha=a*(.55+.45*S(t*14+i*2));neon(()=>{X.beginPath();for(let k=0;k<=18;k++){const q=k/18,X0=mix(x+o*70,tx+o*16,q),Y0=mix(y,ty+o*26,q),w=S(q*PI)*(o*46+S(q*17-t*17+i)*13);k?X.lineTo(X0+w*.4,Y0+w*.35):X.moveTo(X0+w*.4,Y0+w*.35)}},RED,4);X.globalAlpha=1}}
function word(s,x,y,sz,c='#fff',gl=null,k=1,r=0){if(k<=0)return;at(x,y,k,r,()=>{if(gl)g(()=>{X.shadowColor=gl;X.shadowBlur=60;T(s,0,0,sz,c);T(s,0,0,sz,c)});T(s,0,0,sz,c)})}
const slam=(t,a,f=2.2)=>t<a?0:mix(f,1,out(P(t,a,a+.2)));
/* ================= 1 ================= */
function screen(t,x,y,w,h){glow(x,y+80,820,'rgba(150,160,185,.42)',.8+.2*S(t*9)*S(t*5));poly([[x-w/2,y+h/2],[x+w/2,y+h/2],[x+w*.95,1500],[x-w*.95,1500]],'rgba(170,180,205,.055)',0);rr(x-w/2-16,y-h/2-16,w+32,h+32,22,'#1b1c22',0);g(()=>{X.beginPath();X.roundRect(x-w/2,y-h/2,w,h,10);X.clip();X.fillStyle=lin(0,y-h/2,0,y+h/2,'#8d9098','#6b6e77');X.fillRect(x-w/2,y-h/2,w,h);
   X.fillStyle='#5c5f68';X.fillRect(x-w/2,y+h*.18,w,h);for(const q of[-1,1]){const b=S(t*1.6+q)*4;el(x+q*w*.2,y-h*.06+b,54,62,'#474a53',0);path(`M${x+q*w*.2-90},${y+h*.36} C${x+q*w*.2-86},${y+h*.1} ${x+q*w*.2+86},${y+h*.1} ${x+q*w*.2+90},${y+h*.36}Z`,'#474a53',0)}
   X.fillStyle='rgba(0,0,0,.45)';X.fillRect(x-w/2,y+h/2-104,w,104);const pr=.5+.004*t;rr(x-w/2+44,y+h/2-52,w-88,14,7,'#c2c5cd55',0);rr(x-w/2+44,y+h/2-52,(w-88)*pr,14,7,'#e9ebf2',0);el(x-w/2+44+(w-88)*pr,y+h/2-45,15,15,'#fff',0);T('50%',x-w/2+44+(w-88)*pr,y+h/2-82,40,'#fff');
   for(let i=0;i<5;i++){X.globalAlpha=.07;X.fillStyle='#fff';X.fillRect(x-w/2,y-h/2+((t*90+i*130)%h),w,5)}X.globalAlpha=1})}
function chair(x,y,c='#C9CDD8'){path(`M${x-86},${y-250} L${x-70},${y} L${x+100},${y}`,null,17,c);path(`M${x-70},${y} L${x-84},${y+190} M${x+94},${y} L${x+106},${y+190}`,null,17,c)}
function sit(t,o={}){const x=400,y=1180;chair(x,y+18);const yw=S(P(t,1.5,2.7)*PI),be=io(P(t,3.0,3.5))*(1-io(P(t,4.9,5.4)));
  at(x-6,y,1.12,0,()=>stick({t,legs:[[1.42,.05],[1.36,-.12]],lean:mix(-.10,.62,be)+S(t*1.7)*.012,bend:mix(.02,.42,be),hx:mix(-.12,.1,be)-yw*.12,arms:yw>.05?[[.7,.25],[mix(.9,1.9,yw),mix(.4,3.0,yw)]]:[[mix(.7,.42,be),mix(.25,.30,be)],[mix(.95,.62,be),mix(.3,.12,be)]],lx:.9,ly:be?.6:-.4,eye:yw>.5?'closed':'open',mouth:yw>.1?'yawn':'flat',mk:yw,bl:Math.max(blinkAt(t,.8),blinkAt(t,5.4)),rim:o.rim||'rgba(190,200,230,.6)'}));
  const k=io(P(t,3.35,4.55));if(k>0){chain(Array.from({length:42},(_,i)=>[492+Math.cos(i*.4+2.2)*66,1292+i*2.1+S(i*.4+2.2)*17]),t,k);if(t>4.6)at(492,1352,mix(1.7,1,out(P(t,4.6,4.78))),0,()=>{neon(()=>{X.beginPath();X.arc(0,-24,19,PI,TAU)},RED,8);rr(-30,-24,60,50,9,RED,0);el(0,-4,7,7,'#fff',0);X.fillStyle='#fff';X.fillRect(-3,-2,6,15)})}}
function floor(y=1392){path(`M-900,${y} L2000,${y}`,null,4,'rgba(255,255,255,.14)')}
function s1(t){const z=io(P(t,3.05,3.6))*(1-io(P(t,5.0,5.45)));const hit=t>4.6&&t<4.85?S(t*95)*7:0;
  if(t<5.72){cam(mix(540,500,z)+hit,mix(940+t*4,1270,z),mix(1+t*.012,2.05,z),S(t*.5)*.008,()=>{base();screen(t,570,520,800,540);floor();sit(t);dust(t)});return}
  const k=t-5.72,sh=Math.exp(-k*7)*S(t*90)*26;base('rgba(255,20,45,.34)',760);cam(540+sh,960+sh*.6,1+k*.028,0,()=>{word('НЕГЕ?',540,640,272,WH,RED,slam(t,5.72,3));neon(()=>line([[90,850],[90+900*out(P(t,5.9,6.7)),850]]),RED,9);
    at(540,1130,.62,0,()=>{X.translate(-400,-1180);floor();sit(6);const q=t;glow(492,1345,160,'rgba(255,30,50,.6)',.6+.4*S(q*8))})});dust(t,RED,30)}
/* ================= 2 ================= */
function s2(t){
  if(t<12.35){const op=io(P(t,9.12,9.95)),dr=P(t,9.75,10.25);const tm=t>10.0;const sh=(1-P(t,9.1,9.9))*S(t*80)*9;
   cam(540+sh,mix(1060,960,P(t,9.1,11)),1.12-.1*out(P(t,9.1,10)),0,()=>{base('rgba(255,20,45,.16)',1300);floor(1320);pit(540,1330,470*op,t);
     // орындық құлайды, стикмен жиекке секіреді
     if(dr<1)g(()=>{const q=inn(dr);at(540,1140+q*420,.95*(1-q*.5),q*1.1,()=>{X.beginPath();chair(0,0)});});
     const j=io(P(t,9.6,10.2));at(mix(540,170,j),mix(1130,1085,j)-S(j*PI)*170,1,0,()=>stick({t,legs:j<1?[[mix(1.2,-.12,j),.1],[mix(1.1,.18,j),.05]]:[[-.13,-.05],[.16,.06]],lean:mix(0,.14,j),arms:[[-.7-.8*S(j*PI),-.4],[.8+1.2*S(j*PI),.5]],eye:'wide',mouth:'sad',lx:.8,ly:.7,rim:'rgba(255,40,60,.75)'}));dust(t,RED,30,-90)});
   if(tm){const f=1-inn(P(t,12.1,12.35));g(()=>{X.globalAlpha=f;word('ШЫҒЫНҒА',540,290,150,WH,RED,slam(t,10.15));word('БАТУ',540,452,184,RED,RED,slam(t,10.78));word('ҚАТЕЛІГІ',540,618,150,WH,RED,slam(t,11.08))})}return}
  // лақтыру
  const TH=[12.65,13.25,13.85,14.45,15.05,15.6],pull=io(P(t,12.5,16.4));const px=mix(215,305,pull),ln=mix(.05,.40,pull);let sw=0;TH.forEach(a=>{const k=P(t,a-.28,a+.22);sw=Math.max(sw,k>0&&k<1?S(k*PI):0)});const last=TH.filter(a=>t>=a).pop()||0;
  cam(560,mix(980,1000,pull),1.06+.12*pull,S(t*2)*.006-.02*pull,()=>{base('rgba(255,20,45,.22)',1300);floor(1300);pit(730,1330,440,t);
   if(last)magnet(730,1330,px+60,980,t,Math.exp(-(t-last)*2.1)*.6+.35*pull,5);
   at(px,1080,1.08,0,()=>stick({t,lean:ln-sw*.1,bend:.1*pull,legs:[[-.35-.3*pull,-.25-.1*pull],[.22,-.02-.15*pull]],arms:[[-.7-.5*pull,-1.1],[mix(.5,2.3,sw),mix(1.4,1.9,sw)]],eye:pull>.5?'wide':'open',brow:-.3,mouth:pull>.6?'grit':'flat',lx:.9,ly:.5,rim:'rgba(255,40,60,.8)',sweat:pull>.5,held(H,w){if(w=='front'&&sw<.4){const nx=TH.findIndex(a=>a>t);if(nx>=0)nx%2?hour(H[1][0]+16,H[1][1]-20,.55,{glow:.6}):coin(H[1][0]+16,H[1][1]-10,34,t*2)}}}));
   TH.forEach((a,i)=>{const k=(t-a)/.95;if(k>0&&k<1){const x=mix(px+190,700+i%3*50,out(Math.min(1,k*1.2))),y=850-S(Math.min(1,k*1.5)*PI)*190+k*k*580,s=1-k*.62;g(()=>{X.globalAlpha=k>.8?(1-k)*5:1;i%2?hour(x,y,.95*s,{r:k*7}):[0,1,2].forEach(j=>coin(x+j*52*s-40,y+j*26-20,46*s,t*9+j))})}});dust(t,RED,30,-120)})}
/* ================= 3 ================= */
function siren(x,y,t,s=1){at(x,y,s,0,()=>{const a=t*7;for(const q of[0,PI]){const c=Math.cos(a+q);g(()=>{X.globalCompositeOperation='lighter';X.globalAlpha=.35*Math.abs(c)+.05;poly([[0,-10],[c*900,-190],[c*900,220]],lin(0,0,c*900,0,'rgba(255,30,50,.95)','rgba(255,30,50,0)'),0)})}glow(0,0,260,'rgba(255,30,50,.95)',.6+.4*S(t*14));path('M-58,34 L-58,-14 C-58,-86 58,-86 58,-14 L58,34Z',RED,0);path('M-34,14 L-34,-14 C-34,-48 -10,-58 8,-58',null,9,'rgba(255,255,255,.65)');rr(-76,34,152,30,10,'#D7DAE4',0)})}
function office(t){base('rgba(120,128,150,.38)',800);for(let r=0;r<4;r++)for(let i=0;i<3;i++){const x=180+i*360,y=300+r*210;X.globalAlpha=.16;rr(x-120,y-70,240,120,8,null,5,'#9DA3B5');X.globalAlpha=1}
  at(800,370,1,0,()=>{el(0,0,98,98,'#1a1b21',9,'#8E93A3');const a=(t-19.2)*13;path(`M0,0 L${S(a)*70},${-Math.cos(a)*70}`,null,8,'#fff');path(`M0,0 L${S(a/12)*46},${-Math.cos(a/12)*46}`,null,10,'#fff')});
  // үйіліп жатқан қағаз
  const k=P(t,19.3,21.9);rr(130,1140,820,30,8,'#878C9B',0);rr(180,1170,26,240,4,'#6E7382',0);rr(874,1170,26,240,4,'#6E7382',0);for(let i=0;i<Math.floor(4+k*20);i++)rr(700+S(i*3)*14,1128-i*15,190,12,3,i%2?'#B9BDC9':'#8F94A4',0);
  rr(200,890,250,180,12,'#23252c',9,'#8E93A3');rr(310,1070,30,60,2,'#8E93A3',0);
  at(540,1150,1.12,0,()=>stick({t,legs:[[0,0],[0,0]],lean:.5+S(t*2)*.02,bend:.75,arms:[[.9,1.5],[-.2,-1.35]],eye:'closed',mouth:'flat',c:'#BFC4D2'}));rr(130,1140,820,30,8,'#878C9B',0);
  // желім
  for(let i=0;i<6;i++){const x=440+i*62;path(`M${x},1168 q6,${30+S(t*2+i)*10+i%3*18} 0,${46+i%3*26}`,null,11,'#C9CDD8')}floor(1410)}
function wheel(t){base('rgba(120,128,150,.30)',900);const f=t-22.0;const px=600+S(t*5)*8,gx=-(f*150)%240;for(let i=-1;i<7;i++)path(`M${gx+i*240},1400 l-70,46`,null,6,'rgba(255,255,255,.16)');floor(1396);
  at(300+S(t*5)*6,1190,1,-.12+S(t*5)*.09,()=>{for(let i=0;i<8;i++){if(i==2||i==5)continue;const a=i*TAU/8;path(`M0,0 L${Math.cos(a)*175},${S(a)*175}`,null,14,'#8E93A3')}X.beginPath();X.arc(0,0,190,.55,TAU-.35);X.lineWidth=34;X.strokeStyle='#A9AEBD';X.lineCap='butt';X.stroke();path('M168,96 L212,140 M178,-66 L226,-96',null,13,'#6E7382');el(0,0,34,34,'#C9CDD8',0)});
  path(`M330,1175 L${px+42},1128`,null,10,RED);neon(()=>line([[330,1175],[px+42,1128]]),RED,6);const p=S(t*5);at(px+90,1175,1.1,0,()=>stick({t,lean:.62,bend:.12,legs:[[-.55+p*.3,-.8+p*.2],[.35-p*.3,-.25]],arms:[[-1.0,-.95],[-.75,-1.1]],eye:'closed',mouth:'grit',brow:.35,lx:.8,sweat:1,rim:'rgba(255,40,60,.35)'}));for(let i=0;i<6;i++){const k=(t*1.3+i/6)%1;X.globalAlpha=.5*(1-k);el(250-k*200,1390-k*50*rnd(i),14+k*30,10+k*20,'#8E93A3',0);X.globalAlpha=1}}
function bond(t){const k=P(t,23.65,25.8);base('rgba(255,20,45,.17)',900);floor(1400);const d=k*52,vb=S(t*60)*(2+k*7);for(const q of[-1,1])at(540+q*(270+d),1180,1.12,0,()=>{X.scale(-q,1);stick({t,lean:-.18-k*.12,legs:[[-.05,-.12],[.42,.2]],arms:[[1.25,1.5],[1.05,1.62]],back:q>0?0:0,eye:'open',mouth:'sad',lx:-.7,rim:'rgba(255,40,60,.4)'})});
  const a=[540-(128+d),1036],b=[540+(128+d),1036];const th=mix(9,2.2,k);neon(()=>{X.beginPath();X.moveTo(...a);X.quadraticCurveTo(540-40,1036+vb,540-16,1036+vb*.4);X.moveTo(...b);X.quadraticCurveTo(540+40,1036+vb,540+16,1036+vb*.4)},RED,th);
  for(let i=0;i<5;i++)path(`M${520+S(i)*4},${1036+(i-2)*5*k} q20,${(i-2)*9*k+vb} 40,${(i%2?-1:1)*4}`,null,Math.max(1.6,3.4-k*2),i==2?'#fff':RED);
  for(let i=0;i<8;i++){const q=(t*1.6+i/8)%1;X.globalAlpha=(1-q)*k;el(540+(rnd(i)-.5)*150*q,1036+q*150,4,4,'#FFB0B8',0);X.globalAlpha=1}glow(540,1036,210,'rgba(255,30,50,.8)',.3+k*.6)}
function s3(t){
  if(t<19.25){const pu=1+P(t,16.4,19.2)*.10;cam(540+S(t*30)*3,960,pu,0,()=>{base('rgba(255,20,45,.12)',700);siren(540,560,t,1.35);floor(1420);at(540,1190,1.32,0,()=>stick({t,arms:[[-1.15,-2.75],[1.15,2.75]],legs:[[-.2,-.05],[.2,.05]],lean:S(t*22)*.018,eye:'wide',mouth:'grit',brow:-.35,lx:S(t*7)*.7,sweat:1,rim:'rgba(255,40,60,.9)'}));
    for(let i=0;i<3;i++){const k=(t*1.5+i/3)%1;X.globalAlpha=(1-k)*.7;neon(()=>{X.beginPath();X.arc(540,560,110+k*560,1.12*PI,1.88*PI)},RED,6);X.globalAlpha=1}});return}
  const F=[[19.25,office],[22.0,wheel],[23.62,bond]];const [a,f]=F.filter(q=>t>=q[0]).pop();const e=out(P(t,a,a+.22)),k=t-a;cam(540+(1-e)*820+Math.exp(-k*9)*S(t*90)*14,960,1+.03*k+(1-e)*.15,(1-e)*.05,()=>f(t))}
/* ================= 4 ================= */
function tunnel(t,sp,n=16){base('rgba(255,20,45,.28)',900);for(let i=0;i<n;i++){const k=((i/n)+t*sp)%1,r=30+Math.pow(k,2.4)*1300;X.globalAlpha=Math.min(1,k*2.2)*(k>.9?(1-k)*10:1);const p=()=>{X.beginPath();for(let j=0;j<=60;j++){const a=j/60*TAU;const q=r*(1+.06*S(a*5+i*2.3+t*2)+.03*S(a*9-i));j?X.lineTo(540+Math.cos(a)*q,860+S(a)*q):X.moveTo(540+Math.cos(a)*q,860+S(a)*q)}};neon(p,RED,2+k*7);X.globalAlpha=1}for(let i=0;i<34;i++){const a=rnd(i)*TAU,k=(rnd(i*5)+t*sp*2)%1,r=50+k*k*1200;X.globalAlpha=k*.7;path(`M${540+Math.cos(a)*r},${860+S(a)*r} L${540+Math.cos(a)*(r+k*220)},${860+S(a)*(r+k*220)}`,null,2+k*4,'#FF9AA6');X.globalAlpha=1}}
function s4(t){
  if(t<27.72){const sp=1.1+P(t,25.8,27.7)*.5;cam(540,960,1+inn(P(t,27.3,27.72))*.5,(t-25.8)*.35,()=>{tunnel(t,sp);at(540,860,.62+S(t*6)*.03,t*1.6,()=>stick({t,arms:[[-2.2+S(t*9)*.3,-2.6],[2.2-S(t*9)*.3,2.6]],legs:[[-.6+S(t*8)*.3,-.9],[.6-S(t*8)*.3,.3]],eye:'wide',mouth:'yawn',mk:.8,rim:'rgba(255,40,60,.8)'}))});X.globalAlpha=P(t,27.55,27.72);X.fillStyle='#000';X.fillRect(0,0,W,H);X.globalAlpha=1;return}
  if(t<28.45){X.fillStyle='#000';X.fillRect(0,0,W,H);return}
  if(t<33.3){const k0=P(t,28.75,30.2),sh=t<28.8?S(t*90)*18*(1-P(t,28.45,28.8)):0;cam(540+sh,960+P(t,28.45,33)*20,1.02+P(t,28.45,33.2)*.05,0,()=>{base('rgba(90,95,115,.34)',1150);
    // тор
    const gy=1270;for(let i=0;i<9;i++)path(`M${120+i*105},${gy-20} L${40+i*125},${gy+120}`,null,8,'#4A4D58');for(let i=0;i<4;i++)path(`M${115-i*26},${gy-16+i*44} L${965+i*26},${gy-16+i*44}`,null,8,'#4A4D58');
    for(let i=0;i<20;i++){const x=200+(i%7)*113+rnd(i)*40,y=gy-30-(i/7|0)*72+rnd(i*3)*22,d=28.75+rnd(i*7)*1.0,k=P(t,d,d+.55),m=P(t,d+.15,d+1.7);if(k<1)g(()=>{X.globalAlpha=1-k;i%3==0?hour(x,y-16,.72,{c:k>.1?'#9A9DA8':GOLD,glow:k>.1?0:.5,r:rnd(i)*2-1}):coin(x,y,44,rnd(i)*1.2,k>.1)});if(m>0&&m<1){smoke(x+S(i+t)*16,y-S(m*PI)*46+m*m*330,.9+m*.5,(1-m)*1.6,i)}}
    // сынық
    for(let i=0;i<26;i++){const k=P(t,28.46,29.5);if(k<1){const a=rnd(i)*TAU,r=out(k)*(200+rnd(i*3)*700);X.globalAlpha=1-k;at(540+Math.cos(a)*r,900+S(a)*r+k*k*300,1,a+k*8,()=>poly([[-18,10],[4,-26],[20,14]],'rgba(255,255,255,.75)',0));X.globalAlpha=1}}
    word('КЕТКЕН',540,470,190,WH,'rgba(255,255,255,.6)',slam(t,29.01));word('УАҚЫТ',540,670,216,WH,'rgba(255,255,255,.6)',slam(t,29.31));word('ҚАЙТПАЙДЫ',540,850,120,RED,RED,slam(t,30.81))});
    if(t>28.44&&t<28.6){X.globalAlpha=1-P(t,28.45,28.6);X.fillStyle='#fff';X.fillRect(0,0,W,H);X.globalAlpha=1}
    if(t>31.85){X.globalAlpha=.75*io(P(t,31.85,32.7));X.fillStyle='#000';X.fillRect(0,0,W,H);X.globalAlpha=1}return}
  const e=out(P(t,33.3,33.9));cam(540,960,1.12-.1*e+P(t,33.5,35.9)*.05,0,()=>{base('rgba(40,190,235,.34)',850);floor(1410);const y=mix(1000,760,io(P(t,33.5,34.4)));at(540,1190,1.3,0,()=>stick({t,arms:[[-.95,-2.3],[.95,2.3]].map(([a,b],i)=>[mix(a,a*2.35,e),mix(b,b*1.12,e)]),legs:[[-.18,-.05],[.18,.05]],ly:-.7,eye:'wide',mouth:'smile',rim:'rgba(60,215,255,.85)'}));glow(540,y-110,520,'rgba(60,215,255,.65)',.75+.25*S(t*5));hour(540,y-152+S(t*3)*8,2.1,{c:CY,k:.12+P(t,33.5,36)*.1});
   for(let i=0;i<18;i++){const k=(t*.5+i/18)%1,a=i*2.4;X.globalAlpha=S(k*PI)*.8;el(540+Math.cos(a)*(120+k*300),y-110+S(a)*(120+k*300),5,5,CY,0);X.globalAlpha=1}});}
/* ================= 5 ================= */
function bucket(t){path('M-78,-60 L78,-60 L56,84 L-56,84Z','#6E7382',0);path('M-78,-60 L-56,84 L-20,84 M20,84 L56,84 L78,-60',null,11,'#D7DAE4');el(0,-60,78,17,'#3a3d47',7,'#D7DAE4');X.beginPath();X.arc(0,-62,74,PI*1.08,PI*1.92);X.lineWidth=7;X.strokeStyle='#D7DAE4';X.stroke();el(0,86,26,9,'#08080c',0)}
function graph(t,k){const p=[[60,300],[210,250],[330,380],[450,340],[590,540],[700,500],[850,760],[1010,1010]];let n=k*(p.length-1);const q=[];for(let i=0;i<p.length;i++){if(i<=n)q.push(p[i]);else{const f=n-(i-1);if(f>0)q.push([mix(p[i-1][0],p[i][0],f),mix(p[i-1][1],p[i][1],f)]);break}}if(q.length<2)return;for(let i=0;i<7;i++){path(`M40,${250+i*130} L1040,${250+i*130}`,null,2,'rgba(255,255,255,.07)')}neon(()=>line(q),RED,10);const e=q[q.length-1],l=q[q.length-2],a=Math.atan2(e[1]-l[1],e[0]-l[0]);at(...e,1,a,()=>poly([[34,0],[-20,-28],[-20,28]],RED,0));glow(...e,150,'rgba(255,30,50,.9)')}
function s5(t){const k=P(t,36,42.3),sp=1+k*1.6;cam(540+S(t*40)*3*k,980,1.03+.09*k,S(t*3)*.008*k,()=>{base('rgba(255,20,45,.24)',1300);graph(t,io(P(t,36.3,41.7)));floor(1330);pit(540,1370,470,t*(1+k));
   // түтін
   for(let i=0;i<7;i++){const q=(t*.55+i/7)%1;smoke(330+S(i*2+t)*110-q*50,1330-q*360,.75+q*.5,S(q*PI)*1.1,i)}
   const sc=S(t*5*1.1),bob=Math.abs(S(t*5))*8;const o=at;at(520,1120-bob,1.16,0,()=>stick({t,lean:.02+sc*.07,legs:[[-.62,-.2],[.62,.2]],arms:[[-1.05+sc*.18,-.55+sc*.25],[1.25-sc*.12,1.75]],eye:'wide',brow:-.35,mouth:'grit',lx:sc,ly:.4,sweat:1,rim:'rgba(255,40,60,.7)',held(H,w){if(w!='front')return;at(H[0][0]-4,H[0][1]+72,.98,sc*.14,()=>bucket(t));for(let j=0;j<8;j++){const q=(t*1.7+j/8)%1;X.globalAlpha=(1-q)*.75;el(H[0][0]-4+S(j*3+t*5)*10,H[0][1]+162+q*190,10+q*16,12+q*18,'#A3A7B4',0);X.globalAlpha=1}
     hour(H[1][0]+34,H[1][1]+8,.78,{c:CY,r:1.9+S(t*9)*.12,k:.3})}}));
   for(let i=0;i<7;i++){const q=(t*(.95+k*.7)+i/7)%1;const x=770-q*90+S(i*4)*46,y=930+q*q*500;g(()=>{X.globalAlpha=q>.8?(1-q)*5:1;hour(x,y,.62*(1-q*.45),{c:q>.72?'#C94B5C':CY,r:q*8+i,k:.4,glow:.8})})}
   dust(t,RED,36,-160)})}
/* ================= 6 ================= */
const CUT=43.75;
function s6(t){
  if(t<45.55){const f=P(t,42.4,42.75),lz=P(t,CUT-.12,CUT+.06),sep=out(P(t,CUT+.05,CUT+.7)),sh=t>CUT&&t<CUT+.35?S(t*95)*16:0;cam(540+sh,980,1.05,0,()=>{base(`rgba(${mix(255,60,f)},${mix(20,120,f)},${mix(45,170,f)},.24)`,1200);floor(1330);pit(730+sep*70,1370,390,42.4,{freeze:f});
     for(let i=0;i<4;i++)g(()=>{X.globalAlpha=(1-P(t,43,44))*.9;hour(640+i*66,1080+S(i*5)*110,.55,{c:'#8FA6B5',r:i,glow:0})});
     if(t<CUT)magnet(730,1350,270,1000,42.4,.7*(1-f*.5));
     const fall=P(t,CUT+.1,CUT+.55);const by=1185+inn(fall)*150;at(mix(255,215,sep),1120,1.16,0,()=>stick({t,lean:mix(.3,-.03,sep),legs:[[-.3,-.12],[.3,.1]],arms:[[mix(.7,-.3,sep),mix(.5,-.12,sep)],[mix(1.4,.45,sep),mix(1.6,.3,sep)]],eye:'wide',mouth:t>CUT+.7?'flat':'grit',lx:.8,bl:blinkAt(t,44.9),rim:t>CUT?'rgba(60,215,255,.8)':'rgba(255,40,60,.5)'}));
     at(mix(360,390,fall),by,.95,fall*1.9,()=>bucket(t));
     if(lz>0){const x=430,y1=mix(-300,1900,lz),a=1-P(t,45.0,45.55)*.5;X.globalAlpha=a;neon(()=>line([[x,-300],[x,y1]]),CY,15);X.globalAlpha=1;glow(x,1330,430,'rgba(60,215,255,.95)',lz*(1-.6*P(t,CUT,45)));for(let i=0;i<30;i++){const k=P(t,CUT,CUT+.4+rnd(i)*.6);if(k>0&&k<1){const an=-PI*rnd(i*3),r=out(k)*(160+rnd(i*5)*420);X.globalAlpha=1-k;path(`M${x+Math.cos(an)*r},${1330+S(an)*r+k*k*260} l${Math.cos(an)*34},${S(an)*34}`,null,6,i%3?CY:'#fff');X.globalAlpha=1}}}});
    if(t>CUT-.02&&t<CUT+.16){X.globalAlpha=(1-P(t,CUT,CUT+.16))*.85;X.fillStyle='#E6FBFF';X.fillRect(0,0,W,H);X.globalAlpha=1}return}
  if(t<48.55){const o=inn(P(t,48.3,48.55));cam(540,960,1+P(t,45.55,48.5)*.05+o*.6,0,()=>{base('rgba(40,190,235,.30)',820);X.globalAlpha=1-o;word('БҮГІН',540,500,205,WH,CY,slam(t,46.25,1.6));word('НӨЛДЕН',540,720,186,CY,CY,slam(t,46.71,1.9));word('БАСТАР',540,935,190,WH,CY,slam(t,47.07,1.6));word('МА ЕДІМ?',540,1130,168,WH,CY,slam(t,47.42,1.6));neon(()=>line([[540-440*out(P(t,45.6,46.3)),330],[540+440*out(P(t,45.6,46.3)),330]]),CY,7);neon(()=>line([[540-440*out(P(t,47.6,48.1)),1290],[540+440*out(P(t,47.6,48.1)),1290]]),CY,7);if(t<46.3)T('«',540,560,300*pop(t,45.62,.3),'rgba(63,224,255,.9)');X.globalAlpha=1});dust(t,CY,30);return}
  // тоқта
  const st=50.8,k=out(P(t,st-.12,st+.1)),sh=t>st&&t<st+.3?S(t*95)*12:0;cam(540+sh,960,1+P(t,48.55,51.3)*.06,0,()=>{base(t>st?'rgba(40,190,235,.40)':'rgba(120,130,160,.26)',850);floor(1420);if(t>st)for(let i=0;i<3;i++){const q=P(t,st+i*.09,st+.6+i*.09);if(q<1){X.globalAlpha=1-q;neon(()=>{X.beginPath();X.arc(700,900,60+q*760,0,TAU)},CY,10);X.globalAlpha=1}}
   const no=S(P(t,49.1,49.8)*PI*4)*.55*(1-P(t,49.75,49.9));at(500,1190,1.42,0,()=>stick({t,arms:[[-.45,-.2],[mix(.5,1.62,k),mix(.3,1.75,k)]],legs:[[-.26,-.08],[.26,.08]],lx:no||(t>st?.7:0),hx:no*.12,brow:.22,mouth:'flat',eye:'open',bl:blinkAt(t,50),rim:t>st?'rgba(60,215,255,.9)':'rgba(190,200,230,.5)',held(H,w){if(w=='front'&&k>.5)at(...H[1],1,0,()=>{for(const a of[1.1,1.42,1.75,2.05])path(`M0,0 L${S(a+.55)*36},${-Math.cos(a+.55)*36}`,null,11,WH);el(0,0,20,22,WH,0)})}}))});dust(t,CY,20)}
/* ================= 7 ================= */
function s7(t){const k=P(t,51.35,55.6),far=io(P(t,51.35,58.6)),cta=t>56.7;base('rgba(40,190,235,.30)',560);g(()=>{glow(540,560,620,'rgba(90,225,255,.75)',.7+.12*S(t*2));
   // жол
   poly([[500,570],[580,570],[1180,1960],[-100,1960]],lin(0,570,0,1900,'rgba(120,235,255,.62)','rgba(20,90,130,.24)'),0);neon(()=>{line([[500,570],[-100,1960]]);X.moveTo(580,570);X.lineTo(1180,1960)},CY,7);
   for(let i=0;i<9;i++){const q=((i/9)+t*.32)%1,z=q*q,y=570+z*1390,w=8+z*46;X.globalAlpha=Math.min(1,q*3);poly([[540-w*.35,y],[540+w*.35,y],[540+w*.55,y+18+z*120],[540-w*.55,y+18+z*120]],'rgba(225,250,255,.85)',0);X.globalAlpha=1}});
  // артта қалған шұңқыр
  const pk=1-io(P(t,51.4,54.6));if(t<54.9){const r=Math.max(9,330*pk);if(pk>.03)pit(mix(860,900,1-pk),mix(1560,1330,1-pk),r,t);else{const f=1-P(t,54.5,54.85);el(900,1330,9*f+1,9*f+1,RED,0);glow(900,1330,110,'rgba(255,30,50,1)',f)}}if(t>54.8&&t<55.3){const q=P(t,54.8,55.3);X.globalAlpha=1-q;neon(()=>{X.beginPath();X.arc(900,1330,8+q*70,0,TAU)},RED,4);X.globalAlpha=1}
  const p=t*7.2,s=mix(1.5,.62,far),y=mix(1200,830,far)-Math.abs(S(p))*10*s;at(540,y,s,0,()=>stick({t,back:1,lean:S(p)*.025,legs:[[S(p)*.20-.03,S(p)*.12-.03-.18*Math.max(0,Math.cos(p))],[-S(p)*.20+.03,-S(p)*.12+.03+.18*Math.max(0,-Math.cos(p))]],arms:[[-.28-S(p)*.22,-.1-S(p)*.2],[.28-S(p)*.22,.1-S(p)*.2]],rim:'rgba(60,215,255,.95)'}));
  dust(t,CY,34,30);
  if(t>56.6)at(540,1190,pop(t,56.7,.4)*(1+S(t*5)*.018),0,()=>{g(()=>{X.globalAlpha=.92;rr(-380,-110,760,220,110,'#06131B',0)});neon(()=>{X.beginPath();X.roundRect(-380,-110,760,220,110)},CY,8);const fl=P(t,57.6,57.75);at(-285,0,1+.25*S(P(t,57.6,57.95)*PI),0,()=>path('M-42,-62 L42,-62 L42,62 L0,26 L-42,62Z',fl>.5?CY:null,11,fl>.5?CY:WH));T('Сақтап ал',62,4,94,WH)})}
/* ---------- субтитр ---------- */
const KEY=/^(жартысын|қателіктер|уақыт|ақша|қиындай|зая|дабыл|пайдасыз|біткен|шындық|кетті|ертеңгі|қолыңда|шұңқырға|еселейді|сұрақ|жоқ|тоқта|тоқтау|құтқару|сақтап)[^\p{L}]*$/u,CYW=/^(ертеңгі|қолыңда|сұрақ|жоқ|тоқта|тоқтау|құтқару|сақтап|ертеңіңді)/u;
const HIDE=[[10.1,12.2],[46.2,48.5]];
let CH=[];function chunks(){CH=[];let c=[];WORDS.forEach((w,i)=>{c.push(w);const n=WORDS[i+1],len=c.map(q=>q.w).join(' ').length;if(!n||n.seg!=w.seg||/[.!?:,]$/.test(w.w)&&len>9||c.length>=4||len+n.w.length>21){CH.push(c);c=[]}});}
function subs(t){if(HIDE.some(([a,b])=>t>=a&&t<b))return;const i=CH.findIndex((c,k)=>t>=c[0].s-.05&&t<(CH[k+1]?Math.min(CH[k+1][0].s-.05,c[c.length-1].e+.3):c[c.length-1].e+.3));if(i<0)return;const c=CH[i];let sz=74;X.font=`900 ${sz}px M`;const ms=c.map(q=>({...q,m:X.measureText(q.w).width})),wd=l=>l.reduce((a,q)=>a+q.m+28,-28);let lines=[ms];if(wd(ms)>900&&ms.length>1){let b=1e9;for(let n=1;n<ms.length;n++){const A=ms.slice(0,n),Z=ms.slice(n),v=Math.max(wd(A),wd(Z));if(v<b){b=v;lines=[A,Z]}}}
 const k=.93+.07*out(P(t,c[0].s-.05,c[0].s+.1));at(540,1560,k,0,()=>lines.forEach((l,j)=>{let tot=l.reduce((a,q)=>a+q.m+28,-28),x=-tot/2,y=(j-(lines.length-1)/2)*92;const f=Math.min(1,940/tot);g(()=>{X.scale(f,1);l.forEach(q=>{const on=t>=q.s-.04,b=q.w.replace(/[«»]/g,'');T(q.w,x+q.m/2,y,sz,KEY.test(b)&&on?(CYW.test(b)?CY:'#FF5A68'):on?'#fff':'#8C90A0',20,'#050509');x+=q.m+28})})}))}
function grain(t){g(()=>{X.globalAlpha=.05;const s=Math.floor(t*30);for(let i=0;i<130;i++){X.fillStyle=i%2?'#fff':'#000';X.fillRect(rnd(i+s*131)*1080,rnd(i*3+s*77)*1920,3+rnd(i)*4,3)}})}
const CUTS=[9.08,12.35,16.4,33.3,36.0,42.35,45.55,48.55,51.35];
function draw(t,sub=true){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.clearRect(0,0,W,H);
 (t<9.08?s1:t<16.4?s2:t<25.8?s3:t<36.0?s4:t<42.35?s5:t<51.35?s6:s7)(t);
 const v=X.createRadialGradient(540,860,620,540,960,1200);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.72)');X.fillStyle=v;X.fillRect(0,0,W,H);grain(t);
 for(const c of CUTS){const d=t-c;if(d>=0&&d<.13){X.globalAlpha=(1-d/.13)*.5;X.fillStyle=c<33||c==36||c==42.35?'#3a0008':'#BDF3FF';X.fillRect(0,0,W,H);X.globalAlpha=1}}
 if(sub)subs(t);if(t>DUR-.45){X.globalAlpha=P(t,DUR-.45,DUR);X.fillStyle='#000';X.fillRect(0,0,W,H);X.globalAlpha=1}}
function cover(){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;const t=4.9;base('rgba(255,20,45,.30)',1250);pit(560,1520,500,t);magnet(560,1520,540,1150,t,.9,5);at(520,1260,1.5,0,()=>stick({t,lean:.12,legs:[[-.3,-.1],[.28,.05]],arms:[[-1.2,-2.2],[1.2,2.3]],eye:'wide',brow:-.35,mouth:'grit',sweat:1,rim:'rgba(255,40,60,.95)'}));chain([[400,1560],[450,1600],[520,1585],[570,1630],[640,1640],[700,1720]],t,1);hour(850,1130,1.15,{r:.3});coin(210,1180,62,.4);coin(300,1330,46,.9);
 const v=X.createLinearGradient(0,0,0,820);v.addColorStop(0,'rgba(0,0,0,.9)');v.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=v;X.fillRect(0,0,W,820);word('НЕГЕ',540,290,190,WH,RED);word('ТОҚТАЙ',540,475,190,RED,RED);word('АЛМАЙСЫҢ?',540,650,122,WH,RED)}
async function init(){const j=await(await fetch('words.json')).json();WORDS=j.words;DUR=j.dur;chunks();await Promise.all(['ҚӘАҢ₸','Aa1«'].map(s=>document.fonts.load('900 80px M',s+'АБ')));await document.fonts.ready;return DUR}
