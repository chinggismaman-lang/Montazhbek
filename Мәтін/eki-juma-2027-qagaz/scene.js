// «Екі жұманың ортасындағы жыл» — қағаз әлем. draw(t) кез келген секундтың кадрын салады.
const W=1080,H=1920,cv=document.getElementById('c'),c=cv.getContext('2d');
const PI=Math.PI,rad=d=>d*PI/180,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E=x=>{x=cl(x);return x*x*(3-2*x)},U=(t,a,b)=>E((t-a)/(b-a)),L=(a,b,k)=>a+(b-a)*k;
const rnd=s=>{const x=Math.sin(s*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,k)=>{const A=hex(a),B=hex(b);return '#'+A.map((v,i)=>Math.round(L(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
const key=(ks,t)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const k=E((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]));const a=ks[i-1][1],b=ks[i][1];return typeof a==='string'?mix(a,b,k):L(a,b,k)}return ks[ks.length-1][1]};
const SER='"Liberation Serif",serif',SANS='Mont,sans-serif';
// қағаз түйіршігі
const grain=document.createElement('canvas');grain.width=W;grain.height=H;{const g=grain.getContext('2d'),im=g.createImageData(W,H);for(let i=0;i<W*H;i++){const v=128+(rnd(i*.37)-.5)*50+(rnd(Math.floor(i/3)*.91)-.5)*26;im.data.set([v,v,v,255],i*4)}g.putImageData(im,0,0)}
const sh=(b=18,y=6,a=.35)=>{c.shadowColor=`rgba(20,12,30,${a})`;c.shadowBlur=b;c.shadowOffsetY=y;c.shadowOffsetX=0},nosh=()=>{c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetY=0};
const poly=(p,f)=>{c.beginPath();p.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fillStyle=f;c.fill()};
const blob=(x,y,r,f,s=1,n=9,w=.12)=>{c.beginPath();for(let i=0;i<=n;i++){const a=i/n*2*PI,q=r*(1+w*(rnd(s+i%n)-.5)*2),a2=(i+.5)/n*2*PI,px=x+q*Math.cos(a),py=y+q*Math.sin(a);if(!i)c.moveTo(px,py);else c.quadraticCurveTo(x+r*1.12*Math.cos(a2-2*PI/n),y+r*1.12*Math.sin(a2-2*PI/n),px,py)}c.fillStyle=f;c.fill()};
const MON=['ҚАҢТАР','АҚПАН','НАУРЫЗ','СӘУІР','МАМЫР','МАУСЫМ','ШІЛДЕ','ТАМЫЗ','ҚЫРКҮЙЕК','ҚАЗАН','ҚАРАША','ЖЕЛТОҚСАН'],WD=['ЖЕКСЕНБІ','ДҮЙСЕНБІ','СЕЙСЕНБІ','СӘРСЕНБІ','БЕЙСЕНБІ','ЖҰМА','СЕНБІ'];
const RED='#b5352c',INK='#2b2430';
// бір парақ, центрі 0,0, өлшемі 620x800
function page(n,ring=0){
  const d=new Date(Date.UTC(2027,0,1+n)),wd=d.getUTCDay(),fri=wd===5;
  sh(30,14,.4);c.fillStyle='#f6ecd9';c.beginPath();c.moveTo(-310,-400);for(let i=0;i<=31;i++)c.lineTo(-310+i*20,-400+(i%2?5:0));c.lineTo(310,400);c.lineTo(-310,400);c.closePath();c.fill();nosh();
  const g=c.createLinearGradient(0,-400,0,400);g.addColorStop(0,'rgba(120,80,40,.16)');g.addColorStop(.12,'rgba(120,80,40,0)');g.addColorStop(1,'rgba(120,80,40,.10)');c.fillStyle=g;c.fill();
  c.textAlign='center';c.textBaseline='alphabetic';c.fillStyle=INK;c.font=`bold 62px ${SER}`;c.fillText(MON[d.getUTCMonth()],0,-290);c.font=`bold 34px ${SER}`;c.fillText('2027',0,-238);
  c.fillRect(-240,-212,480,3);c.fillStyle=fri?RED:INK;c.font=`bold 440px ${SER}`;c.fillText(d.getUTCDate(),0,135);
  c.fillRect(-240,205,480,3);c.font=`bold 92px ${SER}`;c.fillText(WD[wd],0,312);
  if(ring>0){c.strokeStyle=RED;c.lineWidth=9;c.lineCap='round';c.beginPath();const N=70;for(let i=0;i<=N*ring;i++){const a=-2.4+i/N*2*PI*1.08,r=1+.04*Math.sin(i*.16)+i*.0009;const x=205*r*Math.cos(a)*1.02,y=281+74*r*Math.sin(a);i?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}
}
const FR=n=>n; // күн нөмірі
function calendar(t,cx,cy,s,rot){
  c.save();c.translate(cx,cy);c.rotate(rot);c.scale(s,s);
  // қалған парақтар шеті
  const k=Math.pow(cl((t-3.95)/2.35),1.5),cur=t<3.95?0:Math.min(364,Math.round(364*k));
  const left=Math.round(L(16,1,k));for(let i=left;i>0;i--){c.fillStyle=i%2?'#d9c8a8':'#efe2c8';c.fillRect(-306+i*.6,-396+i*2.6,614,800)}
  page(cur,cur===0?U(t,3.05,3.5):cur===364?U(t,8.35,8.85):0);
  // жоғарғы тақтайша
  sh(16,8,.4);c.fillStyle='#8c2f2a';c.beginPath();c.roundRect(-325,-446,650,66,10);c.fill();nosh();c.fillStyle='#a8433a';c.fillRect(-318,-440,636,10);c.fillStyle='#e9d6ae';for(const x of[-220,220]){c.beginPath();c.arc(x,-413,11,0,7);c.fill()}
  c.restore();
  // жыртылған парақтар
  if(t>3.9&&t<8){const N=26;for(let i=0;i<N;i++){const tb=3.95+2.3*Math.pow(i/N,.72),u=t-tb;if(u<0||u>1.5)continue;const dir=rnd(i)>.5?1:-1;c.save();c.translate(cx+dir*(120*u+620*u*u*(.5+rnd(i+3))),cy-260*u+1500*u*u);c.rotate(dir*(u*1.1+u*u*.9)*(.5+rnd(i+9)));const fl=Math.cos(u*3.6+rnd(i));c.scale(s*(.55+.45*Math.abs(fl)),s);page(Math.round(364*Math.pow(i/N,1.1)));c.restore()}}
}
// ---- планета
const SEAS=[[0,'#e8eef2'],[38,'#dfe8ea'],[62,'#a9c47f'],[130,'#8dbb5f'],[165,'#6fa64f'],[215,'#8ea548'],[240,'#dba73e'],[290,'#c97a35'],[315,'#cdbfae'],[332,'#e6ecf1'],[360,'#e8eef2']];
function disc(r,rot,shade,seed,w=10){
  c.save();c.rotate(rad(rot));sh(26,-4,.38);const g=c.createConicGradient(-PI/2,0,0);SEAS.forEach(([a,h])=>g.addColorStop(a/360,mix(h,shade[0],shade[1])));
  c.beginPath();for(let i=0;i<=180;i++){const a=i*2*PI/180-PI/2,q=r+w*(Math.sin(i*2*PI/180*9+seed)+.6*Math.sin(i*2*PI/180*17+seed*2));i?c.lineTo(q*Math.cos(a),q*Math.sin(a)):c.moveTo(q*Math.cos(a),q*Math.sin(a))}c.fillStyle=g;c.fill();nosh();c.strokeStyle='rgba(255,255,255,.28)';c.lineWidth=3;c.stroke();c.restore()}
function tree(kind,s=1,sd=1){c.save();c.scale(s,s);sh(9,4,.28);
  poly([[-9,8],[9,8],[5,-120],[-5,-120]],kind==='w'?'#5b4a52':'#6b4a38');
  if(kind==='w'){c.strokeStyle='#5b4a52';c.lineCap='round';for(const[a,b,x,y,w]of[[0,-60,-52,-128,8],[0,-84,48,-150,8],[0,-110,-22,-186,7],[-28,-95,-64,-96,5],[26,-118,62,-112,5]]){c.lineWidth=w;c.beginPath();c.moveTo(a,b);c.lineTo(x,y);c.stroke();c.save();nosh();c.strokeStyle='#f5f8fa';c.lineWidth=w*.5;c.beginPath();c.moveTo(a,b-4);c.lineTo(x,y-4);c.stroke();c.restore()}}
  else{const p={s:['#e99bab','#f4bcc5','#fbdde0'],u:['#3f7d46','#569a50','#79b55e'],a:['#b5482a','#d9702c','#eda23c']}[kind];[[0,-170,78],[-46,-132,54],[48,-136,56],[6,-196,52]].forEach(([x,y,r],i)=>blob(x,y,r,p[i%3===0?0:1],sd+i*3,10,.14));nosh();blob(-14,-192,30,p[2],sd+20,8,.2);blob(30,-150,20,p[2],sd+30,8,.2)}c.restore()}
function terek(s,f){c.save();c.scale(s,s);sh(8,4,.28);poly([[-5,5],[5,5],[3,-60],[-3,-60]],'#6b4a38');c.beginPath();c.moveTo(0,-290);c.bezierCurveTo(46,-190,38,-70,0,-40);c.bezierCurveTo(-38,-70,-46,-190,0,-290);c.fillStyle=f;c.fill();c.restore()}
// адам: тұлға қағаздан қиылған. arm 0..1 — дұғаға көтерілген қол
function man(walk,arm,s=1,coat='#1f5f6b',o={}){c.save();c.scale(s,s);sh(9,4,.32);
  const sw=Math.sin(walk)*26*(o.w??1);c.lineCap='round';c.strokeStyle='#2c2733';c.lineWidth=21;for(const d of[sw,-sw]){c.beginPath();c.moveTo(0,-78);c.lineTo(d,-6);c.lineTo(d+11,-5);c.stroke()}
  c.beginPath();c.moveTo(-25,-198);c.quadraticCurveTo(0,-214,25,-198);c.lineTo(41,-62);c.quadraticCurveTo(0,-50,-41,-62);c.closePath();c.fillStyle=coat;c.fill();nosh();c.fillStyle='#e6b85c';c.fillRect(-35,-73,70,6);c.fillRect(-29,-134,58,8);c.fillRect(13,-196,5,126);
  sh(6,3,.3);c.fillStyle='#e7b48d';c.beginPath();c.ellipse(3,-231,24,28,0,0,7);c.fill();c.beginPath();c.ellipse(27,-228,6,6,0,0,7);c.fill();
  c.beginPath();c.moveTo(-25,-238);c.quadraticCurveTo(-22,-268,2,-268);c.quadraticCurveTo(27,-266,28,-240);c.closePath();c.fillStyle='#2a2733';c.fill();nosh();c.fillStyle='#e6b85c';c.fillRect(-24,-245,51,5);
  // қол
  const sx=4,sy=-182,a=L(Math.PI/2+sw*.012,.62,arm),ex=sx+46*Math.cos(a),ey=sy+46*Math.sin(a),b=L(a-.25,-.95,arm),hx=ex+46*Math.cos(b),hy=ey+46*Math.sin(b);sh(6,3,.35);
  for(const off of(arm>.05?[10,0]:[0])){c.strokeStyle=off?mix(coat,'#101020',.25):mix(coat,'#ffffff',.1);c.lineWidth=18;c.lineJoin='round';c.beginPath();c.moveTo(sx,sy);c.lineTo(ex+off,ey-off*.3);c.lineTo(hx+off,hy-off*.3);c.stroke();c.save();c.translate(hx+off+3,hy-off*.3-5);c.rotate(L(1.2,.25,arm));c.fillStyle='#e7b48d';c.beginPath();c.ellipse(0,-7,8,16,0,0,7);c.fill();c.restore()}
  c.restore()}
function sitter(s,coat,f=1,hat='#fff6ea'){c.save();c.scale(s*f,s);sh(8,3,.3);c.beginPath();c.moveTo(-52,0);c.quadraticCurveTo(-46,-44,-22,-96);c.quadraticCurveTo(0,-110,20,-94);c.quadraticCurveTo(34,-50,62,0);c.closePath();c.fillStyle=coat;c.fill();c.strokeStyle=mix(coat,'#ffffff',.14);c.lineWidth=15;c.lineCap='round';c.beginPath();c.moveTo(4,-80);c.lineTo(34,-50);c.lineTo(62,-62);c.stroke();c.fillStyle='#e7b48d';c.beginPath();c.ellipse(2,-126,21,24,0,0,7);c.fill();c.beginPath();c.arc(1,-134,23,PI*.96,PI*2.02);c.closePath();c.fillStyle=hat;c.fill();c.restore()}
function house(){sh(14,6,.35);poly([[-140,6],[140,6],[140,-130],[-140,-130]],'#f3e3c8');poly([[-172,-122],[0,-236],[172,-122]],'#2f7f86');poly([[62,-170],[92,-150],[92,-235],[62,-235]],'#b5573e');nosh();poly([[-172,-122],[0,-236],[172,-122],[150,-122],[0,-218],[-150,-122]],'#4b9ea2');
  c.fillStyle='#8c4a34';c.fillRect(64,-92,50,98);c.fillStyle='#ffd98a';c.fillRect(-108,-102,118,72);
  c.save();c.beginPath();c.rect(-108,-102,118,72);c.clip();c.fillStyle='#7a3f35';[[-82,-72,9],[-50,-80,10],[-20,-60,7]].forEach(([x,y,r])=>{c.beginPath();c.arc(x,y,r,0,7);c.fill();c.beginPath();c.ellipse(x,y+r+32,r*1.5,31,0,0,7);c.fill()});c.restore();c.strokeStyle='#8c4a34';c.lineWidth=6;c.strokeRect(-108,-102,118,72)}
function table(t){sitterRow();sh(12,6,.35);c.fillStyle='#b9473b';c.beginPath();c.ellipse(0,-34,150,32,0,0,7);c.fill();poly([[-120,-28],[120,-28],[104,4],[-104,4]],'#8c2f2a');nosh();c.strokeStyle='#f0cf86';c.lineWidth=4;c.beginPath();c.ellipse(0,-34,132,24,0,0,7);c.stroke();
  for(const[x,y]of[[-88,-38],[-36,-26],[86,-36],[40,-25]]){c.fillStyle='#fff8ec';c.beginPath();c.arc(x,y-4,14,0,PI);c.fill();c.fillStyle='#9a5a2c';c.fillRect(x-12,y-7,24,4)}
  c.fillStyle='#e9b254';[[-8,-46],[12,-44],[2,-56]].forEach(([x,y])=>{c.beginPath();c.ellipse(x,y,15,9,0,0,7);c.fill()});
  c.strokeStyle='rgba(255,255,255,.65)';c.lineWidth=5;c.lineCap='round';for(const x of[-36,40]){c.beginPath();for(let i=0;i<12;i++)c.lineTo(x+7*Math.sin(i*.7+t*5),-50-i*6);c.stroke()}}
function sitterRow(){c.save();c.translate(-165,0);sitter(1,'#2f7f86',1);c.restore();c.save();c.translate(165,0);sitter(1,'#7d3b62',-1,'#fff6ea');c.restore();c.save();c.translate(-50,-30);sitter(.8,'#d98b3a',1,'#3a2a2a');c.restore();c.save();c.translate(55,-30);sitter(.74,'#5a8f4e',-1,'#3a2a2a');c.restore()}
function wheat(t){for(let i=-9;i<=9;i++){const x=i*21,h=118+26*rnd(i+40),b=7*Math.sin(t*2.4+i*.5)+i;c.strokeStyle=i%2?'#c98a24':'#e3ac3a';c.lineWidth=5;c.beginPath();c.moveTo(x,8);c.quadraticCurveTo(x,-h*.6,x+b,-h);c.stroke();sh(4,2,.25);c.fillStyle=i%2?'#e9b443':'#f5cd63';for(let k=0;k<5;k++)for(const m of[-1,1]){c.beginPath();c.ellipse(x+b+m*7,-h+k*11-8,5,10,m*.5,0,7);c.fill()}nosh()}}
function leafOn(n,s){c.save();c.scale(s,s);sh(10,4,.3);c.fillStyle='#6b4a38';c.fillRect(-10,-130,20,140);c.fillRect(-10,-130,20,140);nosh();c.translate(0,-500);page(n,1);c.restore()}
function mosque(s,f){c.save();c.scale(s,s);c.fillStyle=f;c.beginPath();c.moveTo(-70,20);c.lineTo(-70,-70);c.bezierCurveTo(-80,-130,-20,-150,0,-180);c.bezierCurveTo(20,-150,80,-130,70,-70);c.lineTo(70,20);c.fill();for(const x of[-112,112]){c.fillRect(x-11,-190,22,210);poly([[x-15,-190],[x+15,-190],[x,-238]],f)}c.strokeStyle=f;c.lineWidth=5;c.beginPath();c.arc(0,-200,13,.9,5.4);c.stroke();c.restore()}
const PL=[];{const add=(a,k,s,sd)=>PL.push([a,k,s,sd]);[[30,'w',1],[44,'w',.75],[60,'s',.8],[74,'s',1.05],[88,'s',.85],[132,'s',.7],[140,'u',.95],[152,'t',.85],[158,'t',.7],[205,'t',.9],[212,'u',1],[224,'u',.8],[275,'a',1],[289,'a',.8],[300,'a',1.05],[314,'w',.8],[326,'w',1]].forEach(([a,k,s],i)=>add(a,k,s,i+1))}
function radial(a,R,f){c.save();c.rotate(rad(a));c.translate(0,-R);f();c.restore()}
// planet(t,phi,zoom,groundY): адам тұрған жер экранда groundY-те
function planet(t,phi,z,gy,o={}){
  const R=900;c.save();c.translate(W/2,gy+R*z);c.scale(z,z);
  const nt=o.night||0,vis=a=>{let d=((a-phi)%360+540)%360-180;return z<.6||Math.abs(d)<62};
  if(o.back!==0){c.save();disc(R+150,-phi*.45+(o.br||0),['#8fa6b8',.55+.2*nt],3,26);c.restore();
    const ma=phi*.45+16;c.save();c.rotate(rad(-phi*.45));radial(ma*0+30,R+165,()=>mosque(.72,mix('#6f8ba0','#3d4a68',nt)));c.restore();
    disc(R+62,-phi*.72+40,['#5d7f8d',.32+.3*nt],7,16)}
  disc(R,-phi,['#2a3358',.5*nt],1,4);
  // жер қабаттары (қағаз стратасы)
  disc(R-70,-phi,['#5b3b2e',.34],5,9);disc(R-165,-phi,['#4b2f2a',.55],9,11);disc(R-280,-phi,['#4a3038',.9],2,12);
  c.save();c.rotate(rad(-phi));
  for(const[a,k,s,sd]of PL)if(vis(a))radial(a,R-4,()=>k==='t'?terek(s,sd%2?'#4b8a4a':'#5f9c50'):tree(k,s,sd));
  const bs=z<.6?1.35:1;
  if(vis(110))radial(110,R-4,()=>{c.scale(bs,bs);house()});if(vis(180))radial(180,R-4,()=>{c.scale(bs,bs);table(t)});if(vis(250))radial(250,R-4,()=>{c.scale(bs,bs);wheat(t)});
  const ls=o.ls||.34;
  if(!o.no1)radial(-(o.sp||9),R-4,()=>leafOn(364,ls*(o.g31??1)));if(!o.n0)radial(o.sp||9,R-4,()=>leafOn(0,ls*(o.g1??1)));
  c.restore();
  if(o.man!==0){c.save();c.translate(0,-R+2);man(o.walk||0,o.arm||0,1.06,'#1f5f6b',{w:o.w??0});c.restore()}
  c.restore()}
function sky(a,b,d){const g=c.createLinearGradient(0,0,0,1350);g.addColorStop(0,a);g.addColorStop(.6,b);g.addColorStop(1,d);c.fillStyle=g;c.fillRect(0,0,W,H)}
function sunD(x,y,r,f,glow){for(let i=3;i>0;i--){c.globalAlpha=.16*glow;c.fillStyle=f;c.beginPath();c.arc(x,y,r+i*58,0,7);c.fill()}c.globalAlpha=1;sh(14,4,.2);c.fillStyle=f;c.beginPath();c.arc(x,y,r,0,7);c.fill();nosh()}
function cloud(x,y,s,f){c.save();c.translate(x,y);c.scale(s,s);sh(16,8,.16);c.fillStyle=f;c.beginPath();c.moveTo(-120,30);c.bezierCurveTo(-160,-10,-90,-46,-62,-26);c.bezierCurveTo(-44,-84,44,-82,52,-32);c.bezierCurveTo(96,-54,150,-8,118,30);c.closePath();c.fill();c.restore()}
function moon(x,y,r,a,bg){if(a<=0)return;c.save();c.globalAlpha=a;c.beginPath();c.arc(x,y,r,.95,5.35);const b=Math.acos(0);c.arc(x+r*.42,y,r*.82*1.0,5.15,1.13,true);c.closePath();sh(24,0,.0);c.shadowColor='rgba(255,236,190,.8)';c.shadowBlur=36;c.fillStyle='#fff3d2';c.fill();c.restore()}
function stars(t,a){if(a<=0)return;for(let i=0;i<110;i++){const x=rnd(i)*W,y=rnd(i+200)*1150,tw=.45+.55*Math.sin(t*2+i);c.globalAlpha=a*(.35+.65*Math.abs(tw));c.fillStyle='#fff3d2';const r=i%9===0?6:2.6;c.beginPath();for(let k=0;k<8;k++){const q=k%2?r*.35:r*1.5,g=k*PI/4;c.lineTo(x+q*Math.cos(g),y+q*Math.sin(g))}c.fill()}c.globalAlpha=1}
function fall(t,kind,a){if(a<=.01)return;const col={w:['#ffffff','#eaf2f8'],s:['#f7c6cf','#f1a5b5'],a:['#e08a35','#c5552c']}[kind];for(let i=0;i<46;i++){const sp=90+120*rnd(i+5),y=(rnd(i+70)*2100+t*sp)%2100-90,x=(rnd(i+33)*1200+50*Math.sin(t*1.1+i)-t*40+9000)%1200-60,r=kind==='w'?5+7*rnd(i):9+6*rnd(i);c.save();c.globalAlpha=a*.9;c.translate(x,y);c.rotate(t*1.4+i);c.fillStyle=col[i%2];c.beginPath();c.ellipse(0,0,r,kind==='w'?r:r*.5,0,0,7);c.fill();c.restore()}}
function birds(t,x,y,a){if(a<=0)return;c.globalAlpha=a;c.strokeStyle='#33445e';c.lineWidth=6;c.lineCap='round';c.lineJoin='round';for(let i=0;i<7;i++){const q=Math.abs(i-3),bx=x+(i-3)*64,by=y+q*34,f=15*Math.sin(t*9+i);c.beginPath();c.moveTo(bx-24,by-8-f);c.quadraticCurveTo(bx-8,by-12,bx,by);c.quadraticCurveTo(bx+8,by-12,bx+24,by-8-f);c.stroke()}c.globalAlpha=1}
// φ жолы: сөз айтылғанда үй, дастарқан, егін адамның алдында тұрады
const PHI=[[20.15,20],[21.6,38],[22.8,70],[23.7,91],[24.35,96],[25,160],[25.65,165],[26.2,229],[27,236],[27.95,338]];
const phiAt=t=>{if(t<=PHI[0][0])return 20;for(let i=1;i<PHI.length;i++)if(t<PHI[i][0]){const[a,x]=PHI[i-1],[b,y]=PHI[i];const k=(t-a)/(b-a);return L(x,y,(i%2&&i>3)||i>8?E(k):L(k,E(k),.6))}return 338};
function dawn(t,lit){sky(mix('#31476e','#78b4c4',lit),mix('#c98a8e','#f3cfa6',lit),'#f8d9ae');
  c.save();c.translate(700,980);for(let i=0;i<14;i++){const a=-PI+i*PI/13+.03*Math.sin(t+i);c.globalAlpha=lit*.20*(i%2?1:.55);poly([[0,0],[1700*Math.cos(a-.055),1700*Math.sin(a-.055)],[1700*Math.cos(a+.055),1700*Math.sin(a+.055)]],'#fff2c4')}c.restore();c.globalAlpha=1;stars(t,.5*(1-lit));sunD(700,L(1090,930,lit),96,'#ffdf94',.5+.5*lit);cloud(190+t*4,470,1,'#fff1e2');cloud(930-t*5,650,.72,'#fbe3d3')}
function dusk(t,n){sky(mix('#3a3a6e','#141a3c',n),mix('#a85a7a','#2b2e5e',n),mix('#f0a06a','#4a3f70',n));stars(t,.25+.75*n);if(n<.9)sunD(330,960+220*n,92,'#ff9d62',.7*(1-n));cloud(820-t*3,560,.9,mix('#d98a92','#3a3f6c',n));moon(800,420,84,U(n,.1,.6))}
function text(str,x,y,px,o={}){c.save();c.textAlign='center';c.textBaseline='alphabetic';c.font=`${o.w||800} ${px}px ${o.f||SANS}`;c.globalAlpha=o.a??1;c.shadowColor=o.sc||'rgba(20,14,34,.75)';c.shadowBlur=o.sb??20;c.shadowOffsetY=3;if(o.st){c.lineJoin='round';c.lineWidth=12;c.strokeStyle=o.st;c.strokeText(str,x,y)}c.fillStyle=o.c||'#fff8ea';c.fillText(str,x,y);c.restore()}
function subs(t){const SKIP=new Set([0,9]);for(const s of TL.scenes){if(SKIP.has(s.i))continue;const nx=TL.scenes[s.i+1];if(t<s.s-.02||t>=(nx?nx.s-.02:99))continue;
  // тыныс белгісімен немесе 24 әріптен асса бөлеміз
  const ch=[[]];let len=0;for(const w of s.words){if(s.i===8&&/[«»]|^бере/.test(w.w)){if(ch[ch.length-1].length)ch.push([]);len=0;continue}if(len+w.w.length>23&&ch[ch.length-1].length){ch.push([]);len=0}ch[ch.length-1].push(w);len+=w.w.length+1;if(/[.,!?]$/.test(w.w)){ch.push([]);len=0}}
  const cs=ch.filter(x=>x.length);let k=-1;cs.forEach((x,i)=>{if(t>=x[0].s-.08)k=i});if(k<0)return;const x=cs[k];if(s.i===8&&t>x[x.length-1].e+.25)return;
  c.font=`800 58px ${SANS}`;const sp=17,ws=x.map(w=>c.measureText(w.w).width),tot=ws.reduce((a,b)=>a+b,0)+sp*(x.length-1);const sc=Math.min(1,780/tot);let px=W/2-tot*sc/2;c.save();x.forEach((w,i)=>{const a=U(t,w.s-.1,w.s+.12);text(w.w,px+ws[i]*sc/2,1452+12*(1-a),58*sc,{a:Math.max(a,0),st:t<8.95?'#123f4a':0,sc:'rgba(18,12,30,.95)',sb:16});px+=(ws[i]+sp)*sc});c.restore()}}
function wall(k=1){const g=c.createRadialGradient(540,760,80,540,900,1250);g.addColorStop(0,'#3f8f8f');g.addColorStop(1,'#123f4a');c.fillStyle=g;c.fillRect(0,0,W,H);
  // таңғы терезе жарығы
  c.save();c.globalAlpha=.17;for(let i=0;i<2;i++)for(let j=0;j<2;j++)poly([[120+i*420+j*70,180+j*640],[500+i*420+j*70,80+j*640],[560+i*420+j*70,660+j*640],[180+i*420+j*70,760+j*640]],'#ffe9b8');c.restore()}
function tornClip(y,up,t){c.beginPath();c.moveTo(0,up?0:H);for(let i=0;i<=54;i++)c.lineTo(i*20,y-70+i*2.6+(rnd(i*3)*22-11)+(up?0:0));c.lineTo(W,up?0:H);c.closePath()}
function draw(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;nosh();c.clearRect(0,0,W,H);
  if(t<9.75){ // күнтізбе → планета
    const k=U(t,8.95,9.75);
    if(k>0){dawn(t,.7);planet(t,0,.36,1190,{man:0,ls:.62,sp:17,g31:k>.98?1:0,g1:0,back:1});c.globalAlpha=1-k;wall();c.globalAlpha=1}else wall();
    const z=1+.035*Math.sin(t*.5)+.05*U(t,2.8,3.4)-.05*U(t,3.7,4.1)+.05*U(t,8.2,8.7);
    if(t<9.72){const a=rad(-17);const Rz=900*.36,px=W/2+(Rz+500*.62*.36)*Math.sin(a),py=1190+Rz-(Rz+500*.62*.36)*Math.cos(a);calendar(t,L(540,px,k),L(t<3.7?800:790,py,k),L(1.12*z,.62*.36,k),L(.012*Math.sin(t*1.3),a,k))}
    if(t<3.75){const a=1-U(t,3.55,3.75);TL.scenes[0].words.slice(0,5).forEach(()=>0);const ws=TL.scenes[0].words,ln=[[0,1,2],[3,4]];ln.forEach((l,j)=>{c.font=`800 62px ${SANS}`;const sp=18,w=l.map(i=>c.measureText(ws[i].w).width),tot=w.reduce((a,b)=>a+b,0)+sp*(l.length-1);let x=W/2-tot/2;l.forEach((i,m)=>{text(ws[i].w,x+w[m]/2,1416+j*78,62,{a:a*U(t,ws[i].s-.12,ws[i].s+.1)});x+=w[m]+sp})})}
  }else if(t<11.5){ // бүтін жыл
    const k=U(t,10.95,11.5),sw=6*Math.sin((t-9.7)*.9);dawn(t,.7);birds(t,300+(t-9.7)*70,420,U(t,9.9,10.4));
    planet(t,sw*(1-k)+20*k,L(.36,1,E(k*k)),L(1190,1210,k),{man:U(t,10.9,11.2)>.5?1:0,ls:L(.62,.34,k),sp:L(17,9,k),g1:U(t,9.8,10.15)*(1+.15*Math.sin(cl((t-9.8)/.5)*PI)),w:0});
  }else if(t<16.5){const lit=.15+.3*U(t,11.5,14)+.55*U(t,14.5,15.6),arm=U(t,14.2,15);dawn(t,lit);moon(300,360,66,1-U(t,14.3,15.4));birds(t,760-(t-14.6)*60,520,U(t,14.9,15.5));planet(t,20,1+.05*U(t,11.5,16.5),1210,{arm});fall(t,'w',.5);
  }else if(t<20.2){ // екі жұма бір кадрда
    const k=U(t,18.2,18.75)*(1-U(t,19.9,20.2)),z=1;dawn(t,1);planet(t,20,L(1.05,.8,k),L(1210,800,k),{arm:1});fall(t,'w',.5*(1-k));
    if(k>0){const y=L(2050,960,k);c.save();c.save();c.translate(0,-13);tornClip(y,false,t);sh(34,-14,.6);c.fillStyle='#fbf1de';c.fill();c.restore();nosh();tornClip(y,false,t);c.clip();c.save();c.translate(0,y-250);c.scale(1,1);dusk(t,.15);c.restore();c.fillStyle='#4a3f70';planet(t,338,.8,y+375,{arm:U(t,18.9,19.5),night:.25,br:60});c.restore()}
  }else if(t<33.3){const ph=phiAt(t),w=ph*.42,day=U(t,27.2,28.2),n=U(t,29.8,32.5),mv=cl(Math.abs(phiAt(t+.05)-phiAt(t-.05))/1.2);
    if(t<28.2){const a=key([[20,'#78b4c4'],[22.8,'#7cc3cf'],[25.3,'#4fa9cf'],[26.6,'#7fb0bd'],[27.6,'#5a5a8e']],t),b=key([[20,'#f3cfa6'],[22.8,'#d6ead0'],[25.3,'#bfe6e4'],[26.6,'#f6d9a0'],[27.6,'#a85a7a']],t),d=key([[20,'#f8d9ae'],[25.3,'#f4f1d0'],[26.6,'#f3b673'],[27.6,'#f0a06a']],t);sky(a,b,d);const u=cl((t-20.2)/7);sunD(L(700,330,u),960-620*Math.sin(u*PI),92,key([[20,'#ffdf94'],[25,'#fff0ae'],[27.5,'#ff9d62']],t),.8);cloud((1300-(t-20)*130),420,1,'#fffaf0');cloud(1700-(t-20)*170,640,.75,'#fff3e4');birds(t,1000-(t-25.6)*260,360,U(t,25.6,26))}
    if(day>0){c.globalAlpha=day;dusk(t,n);c.globalAlpha=1}
    const arm=U(t,28.1,28.8);planet(t,ph,1,1210,{walk:w,w:mv,arm,night:key([[27,0],[28.2,.25],[32.5,.9]],t),br:60*U(ph,200,340)});
    fall(t,'w',.5*(1-U(t,21.3,22.2)));fall(t,'s',U(t,21.9,22.6)*(1-U(t,24.2,24.8)));fall(t,'a',U(t,26,26.6)*(1-U(t,27.3,27.8)));fall(t,'w',U(t,27.6,28.4)*.9);
    const q1=U(t,28.35,28.8),q2=U(t,29.35,29.8)*0;if(t<31.6&&t>28.3){const o=1-U(t,31,31.5);text('«Алла,',540,560-40*(1-o),124,{a:o*U(t,28.35,28.65),f:SER,w:'bold'});text('бере гөр»',540,690-40*(1-o),124,{a:o*U(t,28.95,29.3),f:SER,w:'bold'})}
    if(t>31.4){text('«Аллаға',540,590,128,{a:U(t,31.5,31.8)*(1-U(t,32.95,33.28)),f:SER,w:'bold',c:'#ffe3a3'});text('шүкір»',540,725,128,{a:U(t,32.05,32.4)*(1-U(t,32.95,33.28)),f:SER,w:'bold',c:'#ffe3a3'})}
  }else{const k=U(t,33.3,34.7);dusk(t,1);planet(t,338+22*k+ (t-34.7>0?(t-34.7)*1.5:0),L(1,.36,k),L(1210,1120,k),{arm:1,man:k<.12?1:0,night:L(.9,.55,k),ls:L(.34,.62,k),sp:L(9,17,k)});fall(t,'w',.7);
    text('Жұма күнгі',540,600,88,{a:U(t,33.45,33.9),f:SER,w:'bold'});text('дұғаларыңыз',540,705,88,{a:U(t,34.15,34.5),f:SER,w:'bold'});text('қабыл болсын!',540,830,118,{a:U(t,35.05,35.4),f:SER,w:'bold',c:'#ffe3a3'})}
  const ME='@soiqan_bloger',fe=U(t,35.6,36.1);text(ME,540,212,34,{a:.72*(1-fe),sb:10});if(fe>0)text(ME,540,1458,46,{a:fe,c:'#ffe3a3'});
  subs(t);nosh();c.globalAlpha=.34;c.globalCompositeOperation='overlay';c.drawImage(grain,0,0);c.globalCompositeOperation='source-over';c.globalAlpha=1}
function cover(){c.setTransform(1,0,0,1,0,0);nosh();dawn(10,.75);planet(10.5,0,.45,1120,{man:0,ls:.62,sp:17});text('2027',540,480,250,{f:SER,w:'bold'});text('ЕКІ ЖҰМАНЫҢ',540,600,92,{});text('ОРТАСЫНДАҒЫ ЖЫЛ',540,690,72,{});text('@soiqan_bloger',540,1540,52,{c:'#ffe3a3'});c.globalAlpha=.34;c.globalCompositeOperation='overlay';c.drawImage(grain,0,0);c.globalCompositeOperation='source-over';c.globalAlpha=1}
