// Көлденең (YouTube, 1920×1080) нұсқа: сахнаны кеңейтіп салу. shot.js WIDE=1 болғанда ғана қосады.
// Көрінетін аймақ: сахнаның y=90..1510, x≈-722..1802 бөлігі.
exports.patch=(name,s)=>{const R=(a,b)=>{s=s.split(a).join(b)};
 // толық енді қиықтар (clip) мен жолдар
 s=s.replace(/X\.rect\(0,(\d+),W,/g,'X.rect(-1300,$1,3700,').replace(/X\.rect\(-(?:100|200),(-?\d+),1[2-7]00,/g,'X.rect(-1300,$1,3700,').replace(/X\.rect\(-400,(-?\d+),1900,/g,'X.rect(-1300,$1,3700,');
 // дәліз
 R('M0 0 L400 420 L400 1010 L0 1700 Z','M-900 -945 L400 420 L400 1010 L-900 3253 Z');R('M1080 0 L680 420 L680 1010 L1080 1700 Z','M1980 -945 L680 420 L680 1010 L1980 3253 Z');R('M0 0 L1080 0 L680 420 L400 420 Z','M-900 -945 L1980 -945 L680 420 L400 420 Z');
 if(name==='lib.js'){R('const cv=document','var cv=document');
  R("X.moveTo(0,y);X.lineTo(W,y);X.stroke();for(let x=((y/62|0)%2)*60;x<W;x+=120)","X.moveTo(-1300,y);X.lineTo(2400,y);X.stroke();for(let x=((y/62|0)%2)*60-1200;x<2400;x+=120)");
  R("for(let i=0;i<5;i++)X.strokeRect(i*240-60,1060,220,300);","for(let i=-5;i<11;i++)X.strokeRect(i*240-60,1060,220,300);sideKitchen(cab,edge,w);");
  R("X.moveTo(40,1290);X.lineTo(1040,1290);X.lineTo(1200,1400);X.lineTo(-120,1400)","X.moveTo(-1300,1290);X.lineTo(2400,1290);X.lineTo(2400,1400);X.lineTo(-1300,1400)")}
 if(name==='core.js'){R('X.setTransform(1,0,0,1,0,0)','base()');R('X.translate(540,1500)','X.translate(540,1408)');R('Math.min(1,900/tot)','Math.min(1.06,1700/tot)')}
 if(name==='cast.js'){R("for(let i=0;i<5;i++){X.fillStyle=cold?","for(let i=-5;i<10;i++){X.fillStyle=cold?");R("for(let i=0;i<26;i++){const x=rnd(i)*W,y=120","for(let i=0;i<64;i++){const x=rnd(i)*2600-760,y=120");R("for(let i=0;i<9;i++){const x=40+i*130,y=1010","for(let i=-7;i<16;i++){const x=40+i*130,y=1010");
  R("for(let i=0;i<=20;i++)p.push([i*54,","for(let i=-20;i<=40;i++)p.push([i*54,");R("for(let i=0;i<9;i++){X.fillStyle='rgba(0,0,0,.10)'","for(let i=-6;i<16;i++){X.fillStyle='rgba(0,0,0,.10)'");
  R("for(let i=0;i<3;i++){const x=70+i*330;rect(x,330","for(let i=-3;i<6;i++){const x=70+i*330;rect(x,330");R("for(let i=0;i<2;i++){X.fillStyle='#050a14';X.beginPath();X.moveTo(170+i*480","for(let i=-2;i<4;i++){X.fillStyle='#050a14';X.beginPath();X.moveTo(170+i*480");
  R("(i%3?c:'#ff8f7a')","c")}
 if(/^ep/.test(name)){R('at(rnd(i+3)*W,q*1500','at(rnd(i+3)*2500-700,q*1500')}
 return s};
exports.after=`
const VK=1080/1420,VX=960-540*VK,VY=-90*VK;
function base(){X.setTransform(VK,0,0,VK,VX,VY)}
function rect(x,y,w,h,f){if(x<=0&&x+w>=1000){x=-1400;w=3900;if(y<=0){h=Math.max(h-y,h)+600;if(y+h>1500)h+=600;y-=600}}X.fillStyle=f;X.fillRect(x,y,w,h)}
function screen(fn){G(()=>{X.setTransform(1,0,0,1,0,0);fn()})}
function ell(r0,r1,...st){G(()=>{X.setTransform(1.62,0,0,1,960,560);const g=X.createRadialGradient(0,0,r0,0,0,r1);st.forEach(([o,c])=>g.addColorStop(o,c));X.fillStyle=g;X.fillRect(-700,-600,1400,1200)})}
function finish(T,v=1,red=0){ell(300,800,[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,'+.86*v+')']);if(red)ell(0,800,[0,rgba(RED,0)],[.5,rgba(RED,red*.1)],[1,rgba(RED,red*.6)]);
 screen(()=>{X.globalAlpha=.085;X.globalCompositeOperation='overlay';const n=Math.floor(T*15),p=X.createPattern(grain[n%4],'repeat');p.setTransform(new DOMMatrix().translate(rnd(n)*300,rnd(n+7)*300).scale(1.6));X.fillStyle=p;X.fillRect(0,0,1920,1080)})}
function glitch(T,a){if(a<=0)return;const n=Math.floor(T*24);screen(()=>{for(let i=0;i<9;i++){const y=rnd(n+i*7)*1080,h=12+rnd(n+i*3)*60,d=(rnd(n*3+i)-.5)*160*a;X.drawImage(cv,0,y,1920,h,d,y,1920,h)}X.globalAlpha=.3*a;X.globalCompositeOperation='screen';X.drawImage(cv,14*a,0)})}
function cached(key,filter,fn){if(!CACHE[key]){const mk=()=>{const c=document.createElement('canvas');c.width=2600;c.height=1920;return c},a=mk(),b=mk(),o=X;X=a.getContext('2d');X.translate(760,0);fn();X=o;const g=b.getContext('2d');g.filter=filter;g.drawImage(a,0,0);CACHE[key]=b}X.drawImage(CACHE[key],-760,0)}
// ас үйдің екі қапталы: тоңазытқыш, сөре, шкафтар
function sideKitchen(cab,edge,w){X.lineWidth=4;X.strokeStyle=edge;for(const [x,ww] of[[-700,250],[-430,250],[1150,250],[1420,250]]){rr(x,360,ww,330,8,cab);X.stroke();rr(x+20,380,ww-40,290,6);X.stroke()}rr(-180,520,210,820,16,w?'#33201b':'#101d34');X.stroke();line([[-176,800],[26,800]],4,edge);rr(4-20,700,10,70,5,edge);rr(-16,830,10,110,5,edge);
 for(const [x,h,c] of[[1200,70,w?'#8a4a2c':'#2b4370'],[1290,96,w?'#6b3d2a':'#22365a'],[1370,56,w?'#a5673c':'#31507f'],[-560,84,w?'#7a4530':'#2a4169'],[-470,60,w?'#94603c':'#31507f']]){rr(x,1010-h,66,h,14,c)}}
`;
