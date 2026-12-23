// «Түнгі триллер» стилі: сурет салу құралдары
const cv=document.getElementById('c'),CX=cv.getContext('2d');let X=CX;const W=1080,H=1920,TAU=Math.PI*2;
const COLD='#9CCBFF',RED='#FF2F40',WARM='#FFB765',INK='#04070E',PAPER='#EAF2FF';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lerp=(a,b,p)=>a+(b-a)*p;
const pr=(t,a,d)=>cl((t-a)/d),eo=p=>1-Math.pow(1-p,3),eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const back=p=>p<=0?0:p>=1?1:1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2);
const rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const rgba=(h,a)=>{if(h.length===4)h='#'+[...h.slice(1)].map(q=>q+q).join('');const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`};
function G(fn){X.save();fn();X.restore()}
function at(x,y,s,r,fn){G(()=>{X.translate(x,y);if(r)X.rotate(r);if(s!==1)X.scale(s,s);fn()})}
function lin(x0,y0,x1,y1,...st){const g=X.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,c])=>g.addColorStop(o,c));return g}
function rad(x,y,r,...st){const g=X.createRadialGradient(x,y,0,x,y,r);st.forEach(([o,c])=>g.addColorStop(o,c));return g}
function rect(x,y,w,h,f){X.fillStyle=f;X.fillRect(x,y,w,h)}
function rr(x,y,w,h,r,f){X.beginPath();X.roundRect(x,y,w,h,r);if(f){X.fillStyle=f;X.fill()}}
function circ(x,y,r,f){X.beginPath();X.arc(x,y,r,0,TAU);X.fillStyle=f;X.fill()}
function glow(x,y,r,c,a=1){G(()=>{X.globalCompositeOperation='screen';X.fillStyle=rad(x,y,r,[0,rgba(c,a)],[.35,rgba(c,a*.38)],[1,rgba(c,0)]);X.fillRect(x-r,y-r,2*r,2*r)})}
function txt(s,x,y,px,col,{w=800,al='center',max=0,sp=0,sh=0,shc='#000'}={}){G(()=>{X.font=`${w} ${px}px M,sans-serif`;X.letterSpacing=sp+'px';
  if(max){const m=X.measureText(s).width;if(m>max){px*=max/m;X.font=`${w} ${px}px M,sans-serif`}}
  X.textAlign=al;X.textBaseline='middle';if(sh){X.shadowBlur=sh;X.shadowColor=shc}X.fillStyle=col;X.fillText(s,x,y)})}
function line(pts,lw,col,cap='round'){X.beginPath();pts.forEach((p,i)=>p.length>2?X.bezierCurveTo(...p):i?X.lineTo(...p):X.moveTo(...p));X.lineWidth=lw;X.lineCap=cap;X.lineJoin='round';X.strokeStyle=col;X.stroke()}
// силуэт + жиек жарығы (dx,dy — жарық жағы)
function sil(path,base,rim,dx=10,dy=0,a=1,lw=26){const p=typeof path==='string'?new Path2D(path):path;X.fillStyle=base;X.fill(p);
  if(rim)G(()=>{X.clip(p);X.globalCompositeOperation='screen';X.globalAlpha*=a;const q=new Path2D();q.rect(-3000,-3000,6000,6000);const s=new Path2D();s.addPath(p,new DOMMatrix().translate(-dx,-dy));q.addPath(s);
    X.filter=`blur(${lw*.22}px)`;X.fillStyle=rim;X.fill(q,'evenodd')})}
// ---- адамдар (бірлік: бас ≈ 230px) ----
const MAN='M-58 160 C-56 120 -70 95 -86 52 C-106 -8 -98 -84 -40 -110 C10 -132 68 -112 80 -66 C85 -48 82 -38 86 -26 L90 -14 C87 -7 86 -3 91 6 C98 18 109 28 109 36 C109 44 98 45 92 47 C94 54 98 58 96 64 L89 69 C95 74 94 81 88 85 C92 100 88 114 70 119 C52 123 38 117 28 120 C24 134 28 146 34 162 Z';
const HAIR='M-88 46 C-112 -8 -104 -96 -42 -122 C14 -146 78 -124 86 -72 C70 -78 46 -80 30 -66 C10 -50 -8 -46 -18 -20 C-26 -6 -26 14 -34 26 C-50 24 -56 40 -88 46 Z';
const WOM='M-46 160 C-42 122 -58 96 -74 52 C-92 -4 -86 -78 -34 -102 C12 -122 62 -104 73 -62 C78 -44 75 -36 79 -26 C82 -16 80 -8 85 4 C91 16 99 23 98 31 C97 38 89 40 84 42 C87 50 91 53 88 60 L82 65 C87 71 85 78 79 82 C80 98 74 108 58 112 C42 115 32 110 24 114 C20 130 22 146 26 162 Z';
const WHAIR='M-60 70 C-100 50 -104 -50 -70 -94 C-30 -132 50 -126 76 -66 C54 -72 34 -66 22 -48 C8 -26 -14 -10 -18 24 C-24 52 -40 70 -60 70 Z';
function manSide(x,y,s,o={}){const {f=1,rim=COLD,a=.9,tilt=0,base='#0A1222',hair='#04070F'}=o;at(x,y,s,0,()=>{X.scale(f,1);
  sil('M-262 1100 C-262 380 -230 220 -96 156 C-60 140 30 140 60 160 C150 196 190 300 206 1100 Z',base,rim,9,-5,a*.55);
  at(0,130,1,tilt,()=>at(0,-130,1,0,()=>{sil(MAN,o.skin||'#101C33',rim,16,4,a);sil(HAIR,hair,rim,6,-3,a*.45);X.beginPath();X.ellipse(-20,10,15,23,-.15,0,TAU);X.fillStyle=o.skin||'#16253f';X.fill();X.lineWidth=4;X.strokeStyle='rgba(0,0,0,.35)';X.stroke()}))})}
function womanBack(x,y,s,o={}){const {rim=WARM,a=.8,base='#1A1013'}=o;at(x,y,s,0,()=>{
  sil('M-170 1100 C-160 560 -120 480 -118 400 C-130 330 -128 230 -60 190 C-20 172 20 172 60 190 C128 230 130 330 118 400 C120 480 160 560 170 1100 Z',base,rim,8,-8,a*.8);
  line([[-44,235],[-6,330],[44,235]],7,rgba(rim,.25));line([[-112,408],[112,408]],9,rgba(rim,.28));
  line([[-6,408],[-34,470]],9,rgba(rim,.28));line([[6,408],[30,480]],9,rgba(rim,.28));
  sil('M-30 200 L-28 110 L28 110 L30 200 Z','#24161a',rim,5,0,a*.5);
  sil('M-78 40 C-84 -60 -50 -100 0 -100 C50 -100 84 -60 78 40 C70 100 40 126 0 126 C-40 126 -70 100 -78 40 Z','#120b0e',rim,9,-8,a);
  sil('M-46 -84 C-60 -140 -30 -168 0 -168 C30 -168 60 -140 46 -84 C20 -66 -20 -66 -46 -84 Z','#150d10',rim,7,-6,a)})}
function kidSide(x,y,s,o={}){const {f=-1,rim=WARM,a=.95,tilt=0}=o;at(x,y,s,0,()=>{X.scale(f,1);
  sil('M-130 520 C-140 330 -120 230 -50 190 C-10 176 30 178 56 200 C110 250 124 330 126 520 Z','#3a1d22',rim,9,-5,a*.7);
  at(0,130,1,tilt,()=>at(0,-130,1,0,()=>{
   sil('M-92 -40 C-150 -70 -200 -20 -186 60 C-180 100 -160 120 -150 90 C-140 40 -120 20 -84 10 Z','#1c0f10',rim,8,-6,a*.6);circ(-96,-22,17,RED);
   sil('M-44 190 C-44 130 -66 110 -84 60 C-108 0 -100 -86 -36 -108 C22 -128 82 -104 90 -48 C94 -30 92 -18 95 -4 C97 8 108 12 106 22 C104 30 96 31 92 34 C96 42 98 46 94 52 C98 58 94 66 88 68 C88 92 72 106 48 108 C36 110 30 116 28 130 L32 190 Z','#4b2a27',rim,18,4,a);
   sil('M-86 60 C-122 0 -110 -98 -42 -124 C24 -146 92 -118 98 -44 C70 -40 50 -44 36 -58 C16 -20 -20 -10 -30 14 C-38 44 -60 60 -86 60 Z','#1c0f10',rim,7,-4,a*.6);
   X.beginPath();X.ellipse(66,4,6,11,0,0,TAU);X.fillStyle='#120a0a';X.fill();circ(52,48,15,'rgba(255,110,90,.35)')}))})}
function kidFront(x,y,s,o={}){const {rim=WARM,blink=0,look=0,smile=1}=o;at(x,y,s,0,()=>{
  for(const d of[-1,1])G(()=>{X.scale(d,1);sil('M104 -60 C170 -110 240 -50 226 50 C220 110 196 130 184 90 C176 40 150 20 100 10 Z','#1d1011',rim,7,-7,.55);circ(116,-34,19,RED)});
  sil('M-190 560 C-196 330 -160 220 -60 176 L60 176 C160 220 196 330 190 560 Z','#542a30',rim,0,18,.5);
  X.fillStyle='#8a5344';X.beginPath();X.roundRect(-34,110,68,90,20);X.fill();
  const face=new Path2D('M-118 -10 C-124 80 -70 146 0 146 C70 146 124 80 118 -10 C112 -90 60 -120 0 -120 C-60 -120 -112 -90 -118 -10 Z');
  X.fillStyle=lin(0,150,0,-110,[0,'#FFD6A4'],[.45,'#D08B66'],[1,'#5b3029']);X.fill(face);
  sil('M-126 24 C-150 -90 -80 -152 0 -152 C80 -152 150 -90 126 24 C116 -10 110 -30 96 -44 C40 -30 -40 -30 -96 -44 C-110 -30 -116 -10 -126 24 Z','#1d1011',rim,4,-8,.5);
  for(const d of[-1,1]){X.fillStyle='#170b0b';X.beginPath();X.ellipse(d*46+look*6,24,12,Math.max(2,17*(1-blink)),0,0,TAU);X.fill();if(blink<.5)circ(d*46+look*6+4,30,4.5,'#fff');X.fillStyle='rgba(255,96,80,.38)';X.beginPath();X.ellipse(d*74,66,23,15,0,0,TAU);X.fill()}
  line([[-4,58],[0,62],[5,58]],5,'rgba(110,50,40,.8)');line([[-22,88],[-10,88+14*smile,10,88+14*smile,24,84]],7,'#7a2f2c')})}
// бюст (алдыңнан), бет-әлпетсіз
function bust(x,y,s,o={}){const {rim=RED,a=.9,base='#080C16',type='boss',lit=1,fc='#121a2c'}=o;at(x,y,s,0,()=>{
  sil('M-262 900 C-250 250 -190 190 -60 150 L60 150 C190 190 250 250 262 900 Z',base,rim,-10*lit,-10,a*.7);
  if(type==='boss'){X.fillStyle=rgba(PAPER,.16);X.beginPath();X.moveTo(-56,156);X.lineTo(0,300);X.lineTo(56,156);X.fill();X.fillStyle=rgba(rim,.75);X.beginPath();X.moveTo(-14,188);X.lineTo(14,188);X.lineTo(24,330);X.lineTo(0,366);X.lineTo(-24,330);X.fill()}
  if(type!=='ene'){sil('M-42 170 L-42 90 L42 90 L42 170 C20 188 -20 188 -42 170 Z','#0c1322',rim,-6*lit,0,a*.4);}
  sil('M-88 -10 C-90 70 -50 124 0 124 C50 124 90 70 88 -10 C84 -86 50 -112 0 -112 C-50 -112 -84 -86 -88 -10 Z',fc,rim,-15*lit,-4,a);
  if(type==='boss')sil('M-94 -6 C-110 -96 -60 -140 6 -138 C74 -138 106 -90 94 -6 C84 -30 84 -56 70 -72 C30 -60 -30 -62 -66 -74 C-82 -56 -84 -30 -94 -6 Z','#03060c',rim,-7*lit,-6,a*.6);
  if(type==='ata'){sil('M-92 -52 C-92 -138 -50 -164 0 -170 C50 -164 92 -138 92 -52 C40 -70 -40 -70 -92 -52 Z','#0b1120',rim,-8*lit,-6,a*.8);for(let i=-2;i<3;i++)line([[i*34-12,-84],[i*34,-108],[i*34+12,-84]],5,rgba(rim,.6));
    sil('M-60 60 C-50 90 -40 100 0 100 C40 100 50 90 60 60 C64 130 40 182 0 196 C-40 182 -64 130 -60 60 Z','#2a3348',rim,-6*lit,0,a*.5)}
  if(type==='ene')sil('M-100 10 C-120 -100 -60 -150 0 -150 C60 -150 120 -100 100 10 C104 90 130 150 160 210 L-160 210 C-130 150 -104 90 -100 10 Z M-64 -10 C-64 60 -36 102 0 102 C36 102 64 60 64 -10 C60 -66 36 -84 0 -84 C-36 -84 -60 -66 -64 -10 Z','#111a2e',rim,-8*lit,-6,a*.7)})}
function spy(x,y,s,al){at(x,y,s,0,()=>{G(()=>{X.globalAlpha=al;X.filter='blur(5px)';X.fillStyle='#0b0405';
  X.fill(new Path2D('M-300 760 C-300 420 -260 270 -130 190 L-70 130 L-150 70 L-100 0 L-104 -70 L104 -70 L100 0 L150 70 L70 130 L130 190 C260 270 300 420 300 760 Z'));
  X.fill(new Path2D('M-230 -62 C-150 -100 -120 -96 -112 -120 C-112 -210 -70 -246 -30 -240 C-10 -236 10 -236 30 -240 C70 -246 112 -210 112 -120 C120 -96 150 -100 230 -62 C130 -26 -130 -26 -230 -62 Z'))})})}
// ---- телефон ----
function phone(x,y,w,r,scr,o={}){const h=w*2.05,{g=COLD,ga=.5,face=1}=o;if(ga)glow(x,y,w*2.1,g,ga);
  at(x,y,1,r,()=>{X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=50;rr(-w/2,-h/2,w,h,w*.13,'#05070C');X.shadowBlur=0;X.lineWidth=w*.009;X.strokeStyle='rgba(190,215,255,.45)';X.stroke();
   if(face){const m=w*.035;G(()=>{X.beginPath();X.roundRect(-w/2+m,-h/2+m,w-2*m,h-2*m,w*.1);X.clip();X.translate(-w/2+m,-h/2+m);const sw=w-2*m,sh=h-2*m;X.scale(sw/500,sw/500);scr(500,sh*500/sw);
     X.globalAlpha=.07;X.fillStyle='#fff';X.beginPath();X.moveTo(300,0);X.lineTo(500,0);X.lineTo(500,500);X.lineTo(60,1100);X.fill()});rr(-w*.13,-h/2+w*.065,w*.26,w*.055,w*.03,'#000')}
   else{rr(-w*.42,-h*.46,w*.36,w*.4,w*.09,'#10141d');circ(-w*.31,-h*.41,w*.06,'#1d2635');circ(-w*.17,-h*.34,w*.06,'#1d2635')}})}
function maskIcon(x,y,s,c='#fff'){at(x,y,s,0,()=>{X.fillStyle=c;X.fill(new Path2D('M-62 -14 C-40 -34 -18 -30 0 -20 C18 -30 40 -34 62 -14 C60 26 34 34 0 12 C-34 34 -60 26 -62 -14 Z M-40 -8 C-34 6 -20 8 -12 -2 C-20 -12 -32 -14 -40 -8 Z M40 -8 C34 6 20 8 12 -2 C20 -12 32 -14 40 -8 Z'),'evenodd');X.fill(new Path2D('M-58 -30 L58 -30 L36 -40 C34 -76 20 -82 0 -74 C-20 -82 -34 -76 -36 -40 Z'))})}
// жасырын парақша: оқылмайтын сызықтар + карикатура
function anonPage(w,h,scroll=0,mark=0){rect(0,0,w,h,'#0C111C');G(()=>{X.translate(0,-scroll);rect(0,0,w,190,lin(0,0,w,190,[0,'#2a1030'],[1,'#101d3c']));circ(w/2,200,84,'#0C111C');circ(w/2,200,74,'#26324d');maskIcon(w/2,215,.95,'#dfe9ff');
  txt('Аноним',w/2,318,42,'#fff');rr(w/2-90,350,180,14,7,'#2c3850');
  for(let k=0;k<4;k++){const y=410+k*340;rr(24,y,w-48,310,26,'#151d2d');circ(66,y+42,20,'#26324d');rr(98,y+34,150,14,7,'#3a4765');rr(24+22,y+84,w-92,160,16,'#0a0f19');
   G(()=>{X.beginPath();X.roundRect(46,y+84,w-92,160,16);X.clip();if(k%2==0)bust(w/2,y+185,.62,{type:'boss',rim:COLD,a:.5,fc:'#31405f'});else{bust(w/2-85,y+190,.55,{type:'ata',rim:COLD,a:.5,fc:'#31405f'});bust(w/2+85,y+190,.55,{type:'ene',rim:COLD,a:.5,fc:'#31405f'})}
    const cc=k%2?[w/2-85,w/2+85]:[w/2];if(mark)cc.forEach(cx=>{if(k%2===0){line([[cx-44,y+128],[cx-62,y+92],[cx-26,y+114]],7,RED);line([[cx+44,y+128],[cx+62,y+92],[cx+26,y+114]],7,RED)}else circ(cx,y+193,13,RED);line([[cx-28,y+206],[cx-16,y+230,cx+16,y+230,cx+28,y+204]],7,RED);circ(cx-20,y+172,8,RED);circ(cx+20,y+172,8,RED)})});
   for(let i=0;i<3;i++)circ(66+i*34,y+276,12,['#FFC83D','#FF5B6B','#5BA8FF'][i]);rr(180,y+269,110,14,7,'#3a4765')}})}
// ---- ас үй ----
function kitchen(o={}){const {tone='cold',lamp=0,hood=0,sky=0,clock=null,table=1,phoneY=0}=o;const w=tone==='warm';
  const wl=w?['#3a2119','#1c0f10']:['#0e1a30','#070c18'],cab=w?'#2a1613':'#0a1324',edge=w?'rgba(255,190,120,.16)':'rgba(150,195,255,.13)';
  rect(0,0,W,H,lin(0,0,0,1300,[0,wl[1]],[.6,wl[0]],[1,wl[1]]));
  // плитка
  X.strokeStyle=edge;X.globalAlpha=.4;X.lineWidth=2;for(let y=760;y<1010;y+=62){X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke();for(let x=((y/62|0)%2)*60;x<W;x+=120){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+62);X.stroke()}}X.globalAlpha=1;
  // терезе
  G(()=>{const x=90,y=420,ww=380,hh=430;rect(x-18,y-18,ww+36,hh+36,cab);const c=[['#0a1a3c','#1c3a68'],['#5c86bd','#e8b58c'],['#1a1030','#7a3b46']][sky];rect(x,y,ww,hh,lin(0,y,0,y+hh,[0,c[0]],[1,c[1]]));if(sky!==1)circ(x+275,y+100,38,'rgba(230,240,255,.85)');
   X.fillStyle='rgba(4,8,18,.8)';for(let i=0;i<8;i++){const bh=70+rnd(i+3)*150;X.fillRect(x+i*48,y+hh-bh,46,bh)}X.fillStyle='rgba(255,205,120,.75)';for(let i=0;i<16;i++)if(rnd(i+40)>.45)X.fillRect(x+10+(i%8)*48,y+hh-28-(i>7?34:0),10,13);
   rect(x+ww/2-7,y,14,hh,cab);rect(x,y+hh*.36,ww,12,cab);X.strokeStyle=edge;X.lineWidth=4;X.strokeRect(x-18,y-18,ww+36,hh+36)});
  // шкафтар
  for(let i=0;i<2;i++){rr(560+i*0,370,0,0,0);}
  rr(890,360,230,330,8,cab);X.strokeStyle=edge;X.lineWidth=4;X.stroke();rr(910,380,190,290,6);X.stroke();
  // сорғыш + плита
  X.fillStyle=cab;X.beginPath();X.moveTo(630,360);X.lineTo(790,360);X.lineTo(790,560);X.lineTo(870,660);X.lineTo(550,660);X.lineTo(630,560);X.fill();X.stroke();
  if(hood){G(()=>{X.globalCompositeOperation='screen';X.fillStyle=lin(0,660,0,1120,[0,rgba(WARM,.5*hood)],[1,rgba(WARM,0)]);X.beginPath();X.moveTo(580,662);X.lineTo(840,662);X.lineTo(960,1120);X.lineTo(460,1120);X.fill()});rr(590,652,240,12,6,'#ffe2b0')}
  rect(0,1010,W,26,w?'#5a3524':'#1b2b48');rect(0,1036,W,300,cab);X.strokeStyle=edge;for(let i=0;i<5;i++)X.strokeRect(i*240-60,1060,220,300);
  rr(560,1002,310,340,6,w?'#1b0f10':'#060b16');X.stroke();rr(590,1080,250,160,10,w?'#3b1b12':'#0b1528');for(let i=0;i<4;i++)circ(610+i*70,1052,13,w?'#8a5a3a':'#2b4066');
  // кастрюль
  rr(640,922,150,84,14,w?'#6b3d2a':'#22365a');rr(630,912,170,16,8,w?'#90583a':'#31507f');circ(715,906,10,w?'#90583a':'#31507f');
  if(clock){at(o.cx||925,250,1,0,()=>{circ(0,0,84,w?'#4a2a1e':'#14233f');circ(0,0,72,w?'#f3d9b4':'#cfe2ff');for(let i=0;i<12;i++)at(0,0,1,i*TAU/12,()=>rect(-2.5,-66,5,i%3?9:17,'#17202f'));at(0,0,1,clock[0]/12*TAU,()=>rr(-5,-40,10,46,5,'#17202f'));at(0,0,1,clock[1]/60*TAU,()=>rr(-3.5,-58,7,66,4,'#17202f'));circ(0,0,7,RED)})}
  if(lamp){line([[330,0],[330,190]],5,'#000');X.fillStyle='#7a3b26';X.beginPath();X.moveTo(290,190);X.lineTo(370,190);X.lineTo(430,270);X.lineTo(230,270);X.fill();rr(250,266,160,10,5,'#fff0c8');glow(330,300,760,WARM,.55*lamp)}
  if(table)tableTop(w)}
function tableTop(w){X.fillStyle=lin(0,1290,0,1400,[0,w?'#6b3f28':'#1d3052'],[1,w?'#2b1713':'#0a1222']);X.beginPath();X.moveTo(40,1290);X.lineTo(1040,1290);X.lineTo(1200,1400);X.lineTo(-120,1400);X.fill();rect(0,1398,W,522,lin(0,1398,0,1920,[0,w?'#1d0f0e':'#070d1a'],[1,'#020306']))}
function cup(x,y,s,t){at(x,y,s,0,()=>{for(let i=0;i<3;i++){const q=(t*.5+i/3)%1;G(()=>{X.filter='blur(7px)';line([[-24+i*24,-70-q*110],[-44+i*24,-110-q*110,6+i*24,-130-q*110,-20+i*24,-180-q*110]],12,`rgba(255,235,210,${.32*Math.sin(q*Math.PI)})`)})}
  sil('M-62 -58 L62 -58 C60 0 40 34 0 34 C-40 34 -60 0 -62 -58 Z','#e6d6c4',WARM,8,-6,.6);X.beginPath();X.ellipse(0,-58,62,13,0,0,TAU);X.fillStyle='#8a4a24';X.fill();line([[-40,-20],[0,-6],[40,-20]],6,'#b5553f');rr(-84,32,168,13,7,'#cdb9a4')})}
// ---- кадр үсті ----
let grain=[];function mkGrain(){for(let k=0;k<4;k++){const c=document.createElement('canvas');c.width=c.height=360;const g=c.getContext('2d'),d=g.createImageData(360,360);for(let i=0;i<d.data.length;i+=4){const v=rnd(i*.37+k*999)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);grain.push(c)}}
function finish(T,v=1,red=0){rect(0,0,W,H,(()=>{const g=X.createRadialGradient(W/2,880,420,W/2,900,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,`rgba(0,0,0,${.86*v})`);return g})());
  if(red)rect(0,0,W,H,rad(W/2,900,1300,[0,rgba(RED,0)],[.5,rgba(RED,red*.12)],[1,rgba(RED,red*.6)]));
  G(()=>{X.globalAlpha=.085;X.globalCompositeOperation='overlay';const n=Math.floor(T*15),c=grain[n%4],p=X.createPattern(c,'repeat');p.setTransform(new DOMMatrix().translate(rnd(n)*300,rnd(n+7)*300).scale(1.6));X.fillStyle=p;X.fillRect(0,0,W,H)})}
function flash(a,c='#fff'){if(a>0)rect(0,0,W,H,rgba(c,a))}
function glitch(T,a){if(a<=0)return;const n=Math.floor(T*24);for(let i=0;i<9;i++){const y=rnd(n+i*7)*H,h=20+rnd(n+i*3)*90,d=(rnd(n*3+i)-.5)*160*a;X.drawImage(cv,0,y,W,h,d,y,W,h)}G(()=>{X.globalAlpha=.3*a;X.globalCompositeOperation='screen';X.drawImage(cv,14*a,0);})}
function cam(z,cx=W/2,cy=900,dx=0,dy=0,r=0){X.translate(W/2+dx,900+dy);X.scale(z,z);if(r)X.rotate(r);X.translate(-cx,-cy)}
const shake=(T,a)=>[(rnd(Math.floor(T*30))-.5)*a,(rnd(Math.floor(T*30)+50)-.5)*a];
function stamp(s,p,y=330,col=PAPER,px=62){if(p<=0)return;const n=Math.ceil(s.length*cl(p));G(()=>{X.font=`900 ${px}px M`;X.letterSpacing='6px';const w=X.measureText(s).width;rr(W/2-w/2-34,y-px*.85,w+62,px*1.7,8,'rgba(0,0,0,.55)');rect(W/2-w/2-34,y-px*.85,8,px*1.7,RED);txt(s.slice(0,n),W/2-w/2,y,px,col,{w:900,al:'left',sp:6})})}
// қымбат (бұлыңғыр) суретті бір рет салып сақтау. key сахнада бірегей болсын
const CACHE={};function cached(key,filter,fn){if(!CACHE[key]){const mk=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c},a=mk(),b=mk(),o=X;X=a.getContext('2d');fn();X=o;const g=b.getContext('2d');g.filter=filter;g.drawImage(a,0,0);CACHE[key]=b}X.drawImage(CACHE[key],0,0)}
