// Көлденең (1920x1080) режим: сахна сол 1080x1920 координатада салынады, тек «көзі» кең
const WW=1920,HH=1080,WIDE=1;
let VW={k:.75,cy:885};
WD=1;
const VIEW=t=>t<0?{k:.7,cy:1010,px:1400}:{k:.75,cy:885};
const base=()=>c.setTransform(VW.k,0,0,VW.k,(VW.px||960)-540*VW.k,HH/2-VW.cy*VW.k);
const scr=fn=>{c.save();c.setTransform(1,0,0,1,0,0);fn();c.restore()};
for(const C of [CanvasRenderingContext2D,OffscreenCanvasRenderingContext2D])for(const m of ['fillRect','rect']){const f=C.prototype[m];C.prototype[m]=function(x,y,w,h){if((x===0&&w===1080)||(x===-1080&&w===3240)){x=-1700;w=4500;if(y===0&&h===1920){y=-1920;h=5760}}if(x===-200&&w===1500){x=-1700;w=4500}return f.call(this,x,y,w,h)}}
dots=function(col,a,st=26){scr(()=>{c.globalAlpha=a;c.fillStyle=col;c.beginPath();for(let y=0,j=0;y<HH;y+=st,j++)for(let x=(j%2)*st/2;x<WW;x+=st){const r=st*.3*cl((y/HH-.5)*1.7);if(r>.6){c.moveTo(x+r,y);c.arc(x,y,r,0,7)}}c.fill()})};
vign=function(a=.55){scr(()=>{c.translate(960,520);c.scale(1.7,1);c.fillStyle=rg(0,0,330,760,'rgba(0,0,0,0)',`rgba(5,3,14,${a})`);c.fillRect(-900,-700,1800,1500)})};
timer=function(s,t,hot){scr(()=>G(1730,92,.8*(1+.05*Math.exp(-((t%1)*9))),0,()=>{c.save();c.shadowColor=RED;c.shadowBlur=34;R(-135,-58,270,116,24,'#1a0408',RED,7);c.restore();T(s,0,4,78,hot&&t%1<.5?'#fff':'#ff4358',{w:800})}))};
mark=function(s){if(s)scr(()=>A(.6,()=>T(s,48,62,32,'#fff',{a:'left',w:800,s:'rgba(0,0,0,.55)',lw:7})))};
subs=function(S,t){const g=S.find(g=>t>=g.a&&t<g.b);if(!g)return;scr(()=>{const k=pop(t,g.a,.16);c.font='900 68px M';const sp=30,ws=g.w.map(w=>c.measureText(w.x).width),tw=ws.reduce((s,w)=>s+w+sp,-sp);
 G(960,985,(.8+.2*k)*Math.min(1,1700/tw),0,()=>{let x=-tw/2;g.w.forEach((w,i)=>{const on=t>=w.a,z=on&&t<w.a+.18?1+.12*Math.sin(p01(t,w.a,w.a+.18)*3.14):1;G(x+ws[i]/2,0,z,0,()=>A(on?1:.55,()=>T(w.x,0,0,68,w.k?YEL:'#fff',{s:INK,lw:19})));x+=ws[i]+sp})})})};
const _cafe=cafeBg;cafeBg=function(t,dk=0){_cafe(t,0);const shelf=x=>{for(const y of [520,760]){R(x,y,310,24,4,'#2f1a14',INK,7);for(let i=0;i<5;i++)R(x+22+i*56,y-78+rnd(i+x+y)*16,40,76,9,['#d98a4a','#c2402f','#63c178','#ffce7a','#8fd4ff','#b58cf0','#f1ede0'][Math.floor(rnd(i*3+x+y)*7)],INK,6)}};
 c.save();c.globalAlpha=.14;c.fillStyle='#000';for(let j=0;j<16;j++)for(const i of [-9,-8,-7,-6,-5,-4,9,10,11,12,13,14])c.fillRect(i*170+(j%2)*85,j*84,160,6);c.restore();
 for(const x of [-520,1220]){R(x,330,380,560,190,'#1a1426',INK,14);R(x+22,352,336,516,170,lg(0,350,0,870,'#26305c','#8a4a72'));for(let i=0;i<4;i++)R(x+34+i*78,650+rnd(i+x)*120,68,200,0,'#171a30');P([[x+190,340],[x+190,880]],null,INK,10,1);P([[x+10,620],[x+370,620]],null,INK,10,1)}
 shelf(-900);shelf(1670);lamp(-330,240,1,t);lamp(1410,240,1,t);if(dk)A(dk,()=>fill('#0a0614'))};
table=function(y=1190,k=1){P([[-1700,y],[2380,y],[2600,y+420],[-1800,y+420]],lg(0,y,0,y+420,'#b0703f','#8a4f2a'),INK,12);c.save();c.globalAlpha=.18;for(let i=0;i<6;i++)P([[-1400,y+30+i*62],[2500,y+22+i*66]],null,'#3a1c0e',5,1);c.restore();R(-1700,y+420,4500,70,0,'#5e341c',INK,10);c.fillStyle='#2c1810';c.fillRect(-1700,y+490,4500,1400);if(k>0)tape(540,y+4,540,y+4+412*k,84)};
confetti=function(t,a,n=90){n*=2;for(let i=0;i<n;i++){const q=t-a-rnd(i+5)*1.2;if(q<0)continue;const y=100+q*(330+rnd(i)*340);if(y>1920)continue;G(-740+rnd(i+50)*2560+Math.sin(q*3+i)*50,y,1,q*6*(rnd(i)-.5),()=>{c.fillStyle=['#ffd21f','#ff4d79','#4cc9ff','#63e08a','#b07bf0','#fff'][i%6];c.fillRect(-13,-9*Math.cos(q*8+i),26,18*Math.cos(q*8+i))})}};

const half=(top,cy)=>c.setTransform(.889,0,0,.889,(top?480:1440)-480,540-cy*.889);
SPL=(top,y,cy)=>{c.setTransform(1,0,0,1,0,0);c.beginPath();c.rect(top?0:960,0,960,HH);c.clip();half(top,cy)};
DIV=(y,h,col)=>scr(()=>{c.fillStyle=col;c.fillRect(952,0,16,HH)});
const _R=R;R=function(x,y,w,h,r,f,s,l){if(x<=-100&&x+w>=1180&&w<2000){x=-1700;w=4500}_R(x,y,w,h,r,f,s,l)};
const _tape=tape;tape=function(x1,y1,x2,y2,w,s,k){if(x1<=-60&&x2>=1140){const m=(y2-y1)/(x2-x1);x1-=1600;y1-=1600*m;x2+=1100;y2+=1100*m}_tape(x1,y1,x2,y2,w,s,k)};
function binoW(){const o=new OffscreenCanvas(WW,HH),g=o.getContext('2d');g.fillStyle='#050308';g.fillRect(0,0,WW,HH);g.globalCompositeOperation='destination-out';for(const x of [650,1270]){const r=g.createRadialGradient(x,520,470,x,520,550);r.addColorStop(0,'#000');r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.beginPath();g.arc(x,520,550,0,7);g.fill()}scr(()=>c.drawImage(o,0,0))}
coverT=function(n){scr(()=>{T('ШЕКАРАДАҒЫ',500,330,150,'#fff',{s:INK,lw:36,max:860});T('ТҰЗАҚ',500,520,250,YEL,{s:INK,lw:46,max:860});const f=window.FD;_R(f?90:270,690,f?820:460,140,28,INK);T(f?'ТОЛЫҚ ФИЛЬМ':n+'-БӨЛІМ',500,763,f?84:92,'#fff')})};
