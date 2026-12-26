// Ортақ құралдар: уақыт, пішін морфингі, титр, субтитр
const W=1080,H=1920,TAU=Math.PI*2;
let X; // ағымдағы canvas контексті
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p;
const pr=(t,a,d)=>cl((t-a)/d);
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,eo=p=>1-Math.pow(1-p,3),ei=p=>p*p*p;
const back=p=>p<=0?0:p>=1?1:1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2);
const elas=p=>p<=0?0:p>=1?1:Math.pow(2,-9*p)*Math.sin((p*8-.75)*TAU/3)+1;
const rn=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const mix=(a,b,p)=>{a=hx(a);b=hx(b);return'#'+a.map((v,i)=>Math.round(lerp(v,b[i],cl(p))).toString(16).padStart(2,'0')).join('')};
const rgba=(c,a)=>{c=hx(c);return`rgba(${c},${a})`};
const C={ink:'#0A0F1F',gold:'#F5B942',wheat:'#EBC976',clay:'#C2744A',clayD:'#7D3F25',stone:'#565F78',stoneD:'#272E42',paper:'#F4E4C1',silver:'#D5DDE9',neon:'#35D6FF',mint:'#3DF2C0',red:'#FF4B5C',white:'#FBF6EA'};
function sv(f){X.save();f();X.restore()}
function at(x,y,s,r,f){X.save();X.translate(x,y);if(r)X.rotate(r);if(s!==1)X.scale(Math.max(s,1e-4),Math.max(s,1e-4));f();X.restore()}
function gr(y0,y1,...c){const g=X.createLinearGradient(0,y0,0,y1);c.forEach((k,i)=>g.addColorStop(i/(c.length-1),k));return g}
function rr(x,y,w,h,r,fill,stroke,lw){X.beginPath();X.roundRect(x,y,w,h,r);if(fill){X.fillStyle=fill;X.fill()}if(stroke){X.strokeStyle=stroke;X.lineWidth=lw||4;X.stroke()}}
function disc(x,y,r,fill,stroke,lw){X.beginPath();X.arc(x,y,Math.max(r,0),0,TAU);if(fill){X.fillStyle=fill;X.fill()}if(stroke){X.strokeStyle=stroke;X.lineWidth=lw||4;X.stroke()}}
function ln(p,c,w,close){X.beginPath();p.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));if(close)X.closePath();X.strokeStyle=c;X.lineWidth=w;X.lineCap=X.lineJoin='round';X.stroke()}
function fp(p,c){X.beginPath();p.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.fillStyle=c;X.fill()}
function glow(x,y,r,c,a){const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,rgba(c,a));g.addColorStop(.45,rgba(c,a*.32));g.addColorStop(1,rgba(c,0));X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r)}
function tx(s,x,y,size,c,o={}){X.font=`${o.w||700} ${size}px ${o.f||'Os'}`;X.textAlign=o.a||'center';X.textBaseline='middle';if(o.st){X.lineJoin='round';X.strokeStyle=o.st;X.lineWidth=o.lw||12;X.strokeText(s,x,y)}X.fillStyle=c;X.fillText(s,x,y)}
function tw(s,size,f='Os',w=700){X.font=`${w} ${size}px ${f}`;return X.measureText(s).width}

// --- пішіндер: әрқайсысы нүктелер тізімі, морф үшін N нүктеге келтіріледі
const N=260;
function res(p){let L=[0];for(let i=1;i<=p.length;i++){const a=p[i-1],b=p[i%p.length];L.push(L[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]))}
 const T=L[p.length],o=[];let j=0;for(let i=0;i<N;i++){const d=T*i/N;while(L[j+1]<d)j++;const a=p[j],b=p[(j+1)%p.length],k=(d-L[j])/((L[j+1]-L[j])||1);o.push([lerp(a[0],b[0],k),lerp(a[1],b[1],k)])}return o}
function norm(p){let A=0;p.forEach((a,i)=>{const b=p[(i+1)%p.length];A+=a[0]*b[1]-b[0]*a[1]});if(A<0)p=p.slice().reverse();
 p=res(p);let xs=p.map(a=>a[0]),cx=(Math.min(...xs)+Math.max(...xs))/2,k=0,m=1e9;p.forEach((a,i)=>{const d=a[1]*1.0+Math.abs(a[0]-cx)*.8;if(d<m){m=d;k=i}});return p.slice(k).concat(p.slice(0,k))}
const S={
 circ:(x,y,r,sx=1)=>Array.from({length:120},(_,i)=>[x+Math.cos(i/120*TAU)*r*sx,y+Math.sin(i/120*TAU)*r]),
 rect:(x,y,w,h,r=20)=>{const o=[];[[x+w-r,y+r,-.25],[x+w-r,y+h-r,0],[x+r,y+h-r,.25],[x+r,y+r,.5]].forEach(([a,b,s])=>{for(let i=0;i<=10;i++){const q=(s+i/40)*TAU;o.push([a+Math.cos(q)*r,b+Math.sin(q)*r])}});return o},
 ear:(x,y,w,h)=>{const R=[],L=[];for(let i=0;i<=80;i++){const k=i/80,b=w*Math.pow(Math.sin(Math.PI*Math.min(1,k*.93+.05)),.6)*(.8+.2*Math.abs(Math.sin(k*Math.PI*8)));R.push([x+b,y-h/2+k*h]);L.unshift([x-b,y-h/2+k*h])}return R.concat(L)},
 stele:(x,y,w,h)=>{const o=[];for(let i=0;i<=40;i++){const q=Math.PI+i/40*Math.PI;o.push([x+Math.cos(q)*w*.44,y-h/2+w*.36+Math.sin(q)*w*.36])}o.push([x+w*.5,y+h/2],[x-w*.5,y+h/2]);return o},
 table:(x,y,w,h)=>{const a=w/2,b=h/2;return[[x-a,y-b],[x+a,y-b],[x+a,y-b+60],[x+a-50,y-b+60],[x+a-34,y+b],[x+a-92,y+b],[x+a-120,y-b+190],[x-a+120,y-b+190],[x-a+92,y+b],[x-a+34,y+b],[x-a+50,y-b+60],[x-a,y-b+60]]},
 bank:(x,y,w,h)=>{const a=w/2,b=h/2;return[[x,y-b],[x+a,y-b+170],[x+a,y-b+225],[x+a-45,y-b+225],[x+a-45,y+b-60],[x+a+10,y+b-60],[x+a+10,y+b],[x-a-10,y+b],[x-a-10,y+b-60],[x-a+45,y+b-60],[x-a+45,y-b+225],[x-a,y-b+225],[x-a,y-b+170]]},
 book:(x,y,w,h)=>{const o=[];for(let i=0;i<=40;i++){const k=i/40;o.push([x-w/2+w*k,y-h/2-34*Math.abs(Math.sin(k*TAU))+(Math.abs(k-.5)<.02?14:0)])}for(let i=40;i>=0;i--){const k=i/40;o.push([x-w/2+w*k,y+h/2-34*Math.abs(Math.sin(k*TAU))])}return o},
 tri:(x,y,w,h)=>[[x,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]],
};
function morph(a,b,p,t){const e=p<=0?0:p>=1?1:io(p),w=Math.sin(Math.PI*e);if(e<=0)return a;if(e>=1)return b;
 let cx=0,cy=0;const o=a.map((q,i)=>{const x=lerp(q[0],b[i][0],e),y=lerp(q[1],b[i][1],e);cx+=x/N;cy+=y/N;return[x,y]});
 const s=Math.sin(w*.22),c=Math.cos(w*.22);
 return o.map(([x,y])=>{x-=cx;y-=cy;const an=Math.atan2(y,x),k=1+w*(.05*Math.sin(an*5+t*14)+.035*Math.sin(an*9-t*19)-.08);return[cx+(x*c-y*s)*k,cy+(x*s+y*c)*k]})}

// --- титр: әріптер бірінен соң бірі соғылады
function title(s,y,size,t,a,b,o={}){if(t<a||t>b)return;const mw=o.mw||900;let w=tw(s,size);if(w>mw){size*=mw/w;w=mw}
 const x0=(o.x||540)-w/2,q=pr(t,b-.22,.22);let x=x0;
 [...s].forEach((c,i)=>{const cw=tw(c,size),p=pr(t,a+i*(o.sg??.022),.26);const X0=x0+tw(s.slice(0,i),size);x+=cw;if(p<=0||c===' ')return;
  sv(()=>{X.globalAlpha*=cl(p*3)*(1-q);X.translate(X0+cw/2,y+(1-eo(p))*70-ei(q)*110);const k=lerp(1.9,1,back(p));X.scale(k,k);X.rotate((1-eo(p))*(i%2?.25:-.25));
   X.shadowColor='rgba(0,0,0,.65)';X.shadowBlur=26;X.shadowOffsetY=8;tx(c,0,0,size,o.c||C.white)})});
 if(o.line){const p=eo(pr(t,a+.2,.35))*(1-q);rr(540-w*p/2,y+size*.68,w*p,9,5,o.line)}}
function arrow(x,y,s,ang,c,p=1){if(p<=0)return;at(x,y,s*back(p),ang,()=>{ln([[-46,0],[40,0]],c,17);ln([[8,-34],[44,0],[8,34]],c,17)})}
function burst(x,y,t,a,c,n=34,R=430,seed=1){const p=pr(t,a,.7);if(p<=0||p>=1)return;for(let i=0;i<n;i++){const q=rn(i+seed*77)*TAU,d=eo(p)*R*(.35+rn(i*3+seed)*.8),s=(1-p)*(5+rn(i*7+seed)*13);disc(x+Math.cos(q)*d,y+Math.sin(q)*d+p*p*90,s,c)}}
function ring(x,y,t,a,c,R=520,lw=26){const p=pr(t,a,.55);if(p<=0||p>=1)return;disc(x,y,eo(p)*R,null,rgba(c,(1-p)*.8),lw*(1-p)+1)}
function wedge(x,y,s,a,c){X.save();X.translate(x,y);X.rotate(a);X.beginPath();X.moveTo(-s*.55,-s*.45);X.lineTo(s*.55,-s*.45);X.lineTo(s*.12,s*.1);X.lineTo(0,s*1.25);X.lineTo(-s*.12,s*.1);X.closePath();X.fillStyle=c;X.fill();X.restore()}
function coin(x,y,r,sx=1,sym){X.save();X.translate(x,y);X.scale(sx,1);disc(4,r*.12,r,'#8A5A12');disc(0,0,r,gr(-r,r,'#FFE59A',C.gold,'#C17F1B'));disc(0,0,r*.76,null,'#A96E16',r*.07);if(sym)tx(sym,0,r*.05,r*1.05,'#8A5410');X.restore()}
function grain(x,y,s,r,c1,c2){X.save();X.translate(x,y);X.rotate(r);X.beginPath();X.moveTo(0,-s);X.bezierCurveTo(s*.75,-s*.45,s*.6,s*.7,0,s);X.bezierCurveTo(-s*.6,s*.7,-s*.75,-s*.45,0,-s);X.fillStyle=c1;X.fill();X.strokeStyle=c2;X.lineWidth=s*.09;X.stroke();X.beginPath();X.moveTo(0,-s*.6);X.lineTo(0,s*.6);X.stroke();X.restore()}
// масақ: төбесі (0,-h/2)
function wheat(h,c1='#F7D67F',c2='#A9701D',grow=1,awn=true){const n=8,s=h*.088;ln([[0,h*.5],[0,-h*.36]],c2,h*.016);
 for(let i=0;i<n;i++){const p=back(pr(grow,i/n*.6,.4));if(p<=0)continue;const y=h*.36-i*h*.094,k=(1-Math.abs(i-3)/14)*p;
  if(awn){ln([[s*.9,y-s],[s*2.5,y-s*4.2]],rgba(c1,.75),h*.006);ln([[-s*.9,y-s],[-s*2.5,y-s*4.2]],rgba(c1,.75),h*.006)}
  grain(s*.85,y,s*k,.48,c1,c2);grain(-s*.85,y,s*k,-.48,c1,c2)}
 grain(0,-h*.41,s*back(pr(grow,.6,.4)),0,c1,c2);if(awn)ln([[0,-h*.48],[0,-h*.66]],rgba(c1,.8),h*.006)}
function person(x,y,s,c){disc(x,y-s*.62,s*.3,c);X.beginPath();X.roundRect(x-s*.42,y-s*.24,s*.84,s*.95,[s*.42,s*.42,s*.1,s*.1]);X.fillStyle=c;X.fill()}
// таразы: (x,y) — арқалықтың ортасы
function scales(x,y,s,tilt,L,R,c=C.gold,post=1){at(x,y,s,0,()=>{const w=330,dx=Math.cos(tilt)*w,dy=Math.sin(tilt)*w;
 if(post){rr(-13,0,26,560,10,gr(0,560,'#FFE08A',c,'#8E5B14'));rr(-150,545,300,34,17,c);rr(-95,515,190,34,14,'#C98A22')}
 X.save();X.rotate(-tilt);rr(-w-14,-13,2*w+28,26,13,gr(-13,13,'#FFE9A8',c));X.restore();disc(0,0,36,'#FFE08A','#8E5B14',8);
 [[-dx,dy,L],[dx,-dy,R]].forEach(([px,py,f])=>{ln([[px-112,py+225],[px,py],[px+112,py+225]],'#D7A84A',6);if(f)sv(()=>{X.translate(px,py+222);f()});
  X.beginPath();X.ellipse(px,py+225,138,56,0,0,Math.PI);X.closePath();X.fillStyle=gr(py+225,py+285,'#FFE08A','#A56C18');X.fill()})})}
