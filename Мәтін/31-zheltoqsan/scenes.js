// Әр кадр тек уақыттан есептеледі: draw(кадр). 30 fps, 1800 кадр.
const {sin,cos,PI,abs,max,min,floor,exp,hypot}=Math;
const cl=(x,a=0,b=1)=>max(a,min(b,x)), mix=(a,b,p)=>a+(b-a)*p;
const pr=(t,a,d)=>cl((t-a)/d);
const io=p=>p<.5?4*p*p*p:1-(-2*p+2)**3/2, out=p=>1-(1-p)**3, inn=p=>p*p*p;
const spring=(t,a)=>t<a?0:1-exp(-9*(t-a))*cos(16*(t-a));
const rnd=n=>{const x=sin(n*127.1+11.7)*43758.5453;return x-floor(x)};
const T=(x,y,s,z,f='#fff',o='')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" font-weight="900" text-anchor="middle" ${o}>${s}</text>`;
const G=(tr,s,o=1)=>o<=0?'':`<g transform="${tr}" opacity="${o}">${s}</g>`;
const R=(x,y,w,h,r,f,o='')=>`<rect x="${x}" y="${y}" width="${max(0,w)}" height="${max(0,h)}" rx="${r}" fill="${f}" ${o}/>`;
const C=(x,y,r,f,o='')=>`<circle cx="${x}" cy="${y}" r="${max(0,r)}" fill="${f}" ${o}/>`;
const P=(d,f='none',o='')=>`<path d="${d}" fill="${f}" ${o}/>`;
const st=(c,w)=>`stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"`;
const at=(k,sc)=>{const w=WORDS.find(w=>w.sc==sc&&w.w.toLowerCase().replace(/[«»]/g,'').startsWith(k));if(!w)throw Error('сөз жоқ: '+k);return w.s};
const RED='#FF3B30',GRN='#00E5A0',GOLD='#F59E0B';
// теңге белгісі шрифтте жоқ — сызамыз
const tenge=(x,y,z,c)=>P(`M${x} ${y-z*.68}h${z*.56}M${x} ${y-z*.46}h${z*.56}M${x+z*.28} ${y-z*.46}V${y}`,'none',`stroke="${c}" stroke-width="${z*.13}"`);

const Q={};
function init(){
 Object.assign(Q,{taxi:at('үш',1),del:at('кешіккен',1),pay:at('бөліп',1),kpi:at('жұмыстағы',1),quad:at('біреу',1),
  brain:at('миымыз',3)-.3,paper:at('таза',3)-.15,b1:at('шаршауды',3),b2:at('уәделер',3),b3:at('күйзелісті',3),mid:at('түнгі',3),ill:at('ертең',3),
  sq:at('лентадағы',4),after:at('одан',5),night:at('түннің',5)-.2,sweep:at('еш',5),win:at('сабырмен',6)-.6,now:at('ол',6),dal:at('дәл',6),otip:at('өтіп',6)});
}
// ---------- 1
function card(i,t){
 const a=[Q.taxi,Q.del,Q.pay,Q.kpi][i],lt=t-a,W=880,H=560;
 const base=(c)=>R(-W/2,-H/2,W,H,44,'#171B25',`stroke="${c}" stroke-width="5"`);
 const lab=(s,c)=>`<text x="${-W/2+56}" y="${-H/2+96}" font-size="50" font-weight="700" fill="${c}">${s}</text>`;
 if(i==0){const v=(1+2.2*out(pr(lt,.1,.6))).toFixed(1);const w=sin(t*30)*2;
  return base(RED)+R(-W/2,-H/2,W,H,44,RED,'opacity=".16"')+lab('ТАКСИ','#fff')+
  T(0,95,'×'+v,230,RED)+G(`translate(270 ${-H/2+82})`,P('M-70 26v-26l22-6 20-30h60l24 30 20 6v26z','#FFD60A')+R(-16,-52,36,14,4,'#fff')+C(-36,28,15,'#0B0D12')+C(44,28,15,'#0B0D12')+P('M-16 -8l12 -18h16v18zM20 -8v-18h14l14 18z','#0B0D12'))+
  [0,1,2,3,4,5,6,7,8,9].map(k=>R(-W/2+56+k*78,170,62,46,10,k<10*pr(lt,.1,.6)?RED:'#2A303D',`opacity="${.35+k*.065}"`)).join('')}
 if(i==1){const p=.9*out(pr(lt,.05,.5)),j=lt>.6?sin(t*50)*3:0;
  return base('#FF9F0A')+lab('ЖЕТКІЗУ','#fff')+G(`translate(290 ${-H/2+80})`,P('M-48 -28l48 -20 48 20v52l-48 22-48-22z','#C98B4B')+P('M-48 -28l48 20 48 -20M0 -8v54','none',st('#7A4E22',6)))+
  T(0,50,floor(p*100)+'%',190,'#fff')+R(-W/2+56,120,W-112,64,32,'#2A303D')+R(-W/2+56,120,(W-112)*p+j,64,32,'#FF9F0A')+
  G(`translate(${W/2-94} 152) rotate(${t*300})`,P('M0 -20A20 20 0 0 1 20 0','none',st('#fff',7)))}
 if(i==2)return base(GRN)+R(-W/2,-H/2,W,H,44,GRN,'opacity=".08"')+lab('БӨЛІП ТӨЛЕУ','#fff')+
  ['0','0','12'].map((s,k)=>G(`translate(${[-270,-40,240][k]} 60) scale(${spring(lt,.05+k*.13)})`,R(k==2?-150:-95,-125,k==2?300:190,250,36,k==2?GRN:'#232A37')+T(0,58,s,160,k==2?'#0B0D12':'#fff'))).join('')+
  R(-170,50,30,12,6,'#fff')+R(62-0,50,22,12,6,'#fff')+T(0,240,'ай сайын',38,'#8B95A7','style="font-weight:600"');
 return base('#5B8CFF')+lab('KPI','#fff')+T(270,-H/2+110,floor(99*out(pr(lt,.05,.6)))+'%',96,GRN)+
  [0,1,2].map(k=>R(-W/2+56,-120+k*112,W-112,92,18,'#232A37')+R(-W/2+84,-86+k*112,190+k*36,24,12,'#5E6A80')+
   R(20,-86+k*112,330,24,12,'#39435A')+R(20,-86+k*112,330*[.99,.96,.99][k]*out(pr(lt,.1+k*.12,.45)),24,12,[GRN,'#FF9F0A',GRN][k])).join('');
}
const plane=P('M-150 6C-150 -14 -120 -20 -90 -20H90C130 -20 160 0 165 14C150 28 110 30 80 30H-100C-130 30 -150 26 -150 6Z','#fff')+P('M-10 12L-70 104H-32L62 12Z','#C9D4E8')+P('M-120 -14L-156 -78H-122L-76 -14Z',RED)+P('M20 -18L-20 -72H8L66 -18Z','#C9D4E8')+[-50,-15,20,55,90].map(x=>R(x,-6,16,14,5,'#3B82F6')).join('');
function quad(t){
 const g=8, a=k=>out(pr(t,Q.quad+k*.03,.32)), z=t*1;
 const tile=(k,x,y,bg,s)=>{const p=a(k),dx=(x?1:-1)*(1-p)*560,dy=(y?1:-1)*(1-p)*980;
  return `<g transform="translate(${x*540+dx} ${y*960+dy})"><svg x="${g}" y="${g}" width="${540-2*g}" height="${960-2*g}" viewBox="0 0 524 944">${R(0,0,524,944,28,bg)}${s}</svg></g>`};
 const lt=t-Q.quad;
 const cloud=(x,y,s)=>G(`translate(${x} ${y}) scale(${s})`,C(0,0,34,'#fff')+C(40,-16,44,'#fff')+C(86,0,34,'#fff')+R(-30,2,146,32,16,'#fff'),.85);
 const s1=cloud(((60-lt*110)%700+700)%700-130,330,1)+cloud(((420-lt*170)%700+700)%700-130,720,1.2)+G(`translate(${262+sin(z*3)*14} ${530-lt*16+sin(z*5)*8}) rotate(${-14+sin(z*4)*2}) scale(1.25)`,plane);
 const s2=C(400,330+lt*-14,64,'#FFD60A')+P('M-20 944V640L150 360L262 520L360 400L560 700V944Z','#2F6B5A')+P('M150 360L212 449L178 480L150 446L112 486L92 456Z','#fff')+P('M360 400L412 478L376 500L350 474L322 498L306 466Z','#fff')+P(`M-20 944V${760+sin(z*2)*8}Q130 690 270 770T560 740V944Z`,'#1B4438');
 const L=.72+.28*sin(z*4);
 // қарашаңырақ терезесі
 const sh=C(262,470,190,'#FFC861',`opacity="${.18+L*.14}"`)+P('M20 420L262 200L504 420V452H20Z','#8C3B2E')+R(64,452,396,360,0,'#5B3A2C')+R(142,496,240,224,12,'#FFD37A',`opacity="${L}"`)+P('M262 496v224M142 608h240','none',st('#3B241A',14))+R(142,496,240,224,12,'none',st('#3B241A',14))+
  P(`M142 496q${50+sin(z*3)*10} 60 0 130zM382 496q${-50-sin(z*3)*10} 60 0 130z`,'#fff','opacity=".9"')+G('translate(262 330)',C(0,0,44,'#F2D9B0')+C(0,0,44,'none',st('#3B241A',8))+P('M-44 0H44M-38 -20H38M-38 20H38M0 -44V44M-20 -38V38M20 -38V38','none',st('#3B241A',5)))+R(0,812,524,140,0,'#E9EEF7');
 // шәйнек пен бу
 const steam=[0,1,2].map(k=>{const u=(lt*.7+k/3)%1,x=402+k*18;return P(`M${x} ${390-u*170}q${26*sin(z*4+k)} -30 0 -60t0 -60`,'none',st('#fff',14)+` opacity="${sin(u*PI)*.8}"`)}).join('');
 const kt=R(0,730,524,220,0,'#7A4B2A')+R(0,716,524,26,0,'#A66A3C')+steam+G(`translate(250 560) rotate(${sin(z*22)*1.2})`,P('M118 -20Q170 -40 158 -120L190 -128Q196 0 122 50Z','#E8505B')+P('M-128 -50Q-230 -60 -200 40Q-180 90 -110 70','none',st('#E8505B',26))+P('M-130 150Q-170 -80 -70 -110H70Q170 -80 130 150Z','#FF6B70')+R(-80,-128,160,26,13,'#E8505B')+C(0,-142,20,'#FFD37A')+P('M-60 40q30 -50 60 0t60 0','none',st('#FFD37A',12)))+G('translate(100 690)',P('M-46 -30H46Q42 30 0 30T-46 -30Z','#fff')+P('M-44 -16H44','none',st('#5B8CFF',7)));
 return tile(0,0,0,'#4DA3FF',s1)+tile(1,0,1,'#9AD8FF',G('translate(0 -130)',s2+R(0,940,524,200,0,'#1B4438')))+tile(2,1,0,'#1E2A4A',sh)+tile(3,1,1,'#0F766E',G('translate(0 -130)',kt+R(0,945,524,200,0,'#7A4B2A')));
}
function s1(t){
 let o=R(0,0,1080,1920,0,'#0B0D12');
 for(let i=0;i<14;i++){const y=((rnd(i)*2100+t*(500+rnd(i+40)*900))%2300)-300;o+=R(rnd(i+9)*1080,y,4,170,2,i%2?RED:GRN,'opacity=".16"')}
 const beat=exp(-((t*135/60)%1)*5);
 const p=io(pr(t,Q.taxi-.15,.35)),sc=spring(t,.03)*mix(1,.42,p)*(1+beat*.03);
 const nm=['0 0 26','0 0 70'];
 const cnt=t<Q.quad+.4?`<g transform="translate(540 ${mix(860,330,p)}) scale(${sc})" style="filter:drop-shadow(0 0 18px ${RED}) drop-shadow(0 0 60px ${RED}99)">`+T(0,140,'2',820,RED)+T(0,370,'КҮН',250,'#fff')+'</g>':'';
 o+=cnt;
 const ts=[Q.taxi,Q.del,Q.pay,Q.kpi];
 if(t<Q.quad+.4)for(let i=0;i<4;i++){if(t<ts[i])continue;
  let d=0;for(let k=i+1;k<4;k++)d+=cl(spring(t,ts[k]),0,1.2);
  const e=spring(t,ts[i]);
  o+=G(`translate(${540+[-14,16,-10,0][i]*d} ${mix(1900,980,e)-d*76}) rotate(${mix(14,[-4,3,-2.5,1.5][i],e)}) scale(${1-d*.055})`,card(i,t),1)}
 if(t>=Q.quad)o+=quad(t);
 return o;
}
// ---------- 2
const N=120;
const ring=(r=400)=>[...Array(N)].map((_,i)=>{const a=i/N*2*PI-PI/2;return[540+r*cos(a),820+r*sin(a)]});
const brainPts=()=>[...Array(N)].map((_,i)=>{const a=i/N*2*PI-PI/2;const b=1+.07*abs(sin(a*5.5+PI*.25))-.17*exp(-(((a+PI/2)/.16)**2))-.17*exp(-(((a-3*PI/2)/.16)**2))-.10*exp(-(((a-PI/2)/.2)**2));return[540+390*b*cos(a),820+330*b*sin(a)]});
const rectPts=(x,y,w,h)=>[...Array(N)].map((_,i)=>{const a=i/N*2*PI-PI/2,c=cos(a),s=sin(a),k=min(w/2/max(abs(c),1e-6),h/2/max(abs(s),1e-6));return[x+w/2+c*k,y+h/2+s*k]});
const poly=p=>'M'+p.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join('L')+'Z';
const lerpP=(a,b,p)=>a.map((q,i)=>[mix(q[0],b[i][0],p),mix(q[1],b[i][1],p)]);
function s2(t,cover){
 let o=R(0,0,1080,1920,0,cover?'#111827':'#0B0D12');
 const c=inn(pr(t,10.85,.45));
 if(c<1&&!cover){o+=G(`translate(540 820) rotate(${c*50}) scale(${1-c}) translate(-540 -820)`,s1(t));
  return o+C(540,820,mix(0,12,c),'#fff')}
 const a=io(pr(t,11.4,.45)), u=(t-11.4)%1, b=exp(-u*5)*(t>11.4);
 o+=C(540,820,mix(12,400,a)+b*16,'none',`stroke="#fff" stroke-width="${mix(24,5,a)}" opacity="${.65+b*.35}"`);
 if(a>=1)o+=C(540,820,400+u*150,'none',`stroke="#fff" stroke-width="3" opacity="${.4*(1-u)}"`);
 o+=G(`translate(540 820) scale(${mix(.8,1,out(pr(t,11.5,.5)))})`,T(0,40,'31',300,'#fff')+T(0,160,'ЖЕЛТОҚСАН',88,'#fff'),pr(t,11.5,.4)*(1-pr(t,16,.3)));
 return o;
}
// ---------- 3
const BLK=[['ШАРШАУ',1050],['УӘДЕЛЕР',870],['КҮЙЗЕЛІС',690]];
function s3(t){
 let o=R(0,0,1080,1920,0,mixc('#0B0D12','#111827',pr(t,16,.6)));
 const a=io(pr(t,Q.brain,.7)),b=io(pr(t,Q.paper,.6)),mv=io(pr(t,Q.b1-.75,.6));
 const px=mix(290,500,mv),pw=mix(500,510,mv),py=470,ph=720;
 const br=brainPts(),re=rectPts(px,py,pw,ph);
 const pts=b>0?lerpP(br,re,b):lerpP(ring(),br,a);
 const sw=io(pr(t,Q.mid-.1,1.9)),lx=mix(-20,1100,sw);
 const blocks=(op)=>BLK.map((q,i)=>{const s=[Q.b1,Q.b2,Q.b3][i];if(t<s-.3)return'';const p=inn(pr(t,s-.3,.3)),sq=t>s?exp(-(t-s)*9)*.12:0;
   return G(`translate(265 ${mix(-200,q[1]+80,p)}) scale(${1+sq} ${1-sq})`,R(-205,-80,410,160,18,'#6B7280')+R(-205,-80,410,20,10,'#8B93A1')+R(-205,48,410,32,14,'#4B5563')+T(0,22,q[0],62,'#F3F4F6'),op)}).join('');
 o+=P(b>=1?`M${px+20} ${py}h${pw-40}q20 0 20 20v${ph-40}q0 20 -20 20h${-(pw-40)}q-20 0 -20 -20v${-(ph-40)}q0 -20 20 -20Z`:poly(pts),b>0?`rgba(255,255,255,${b})`:'rgba(255,255,255,0.05)',st('#fff',mix(6,8,a)));
 if(a>0&&b<1){const f=(1-b*2)*a,g=(s)=>P('M508 545C470 560 440 590 470 640S400 690 380 660M508 700C450 700 430 760 470 800S420 880 340 850M508 960C470 1000 420 980 410 930S330 920 300 960M250 740C290 730 310 760 300 800','none',st('#E5E7EB',9)+` transform="${s}"`);
  if(f>0)o+=`<g opacity="${f}">`+g('')+g('translate(1080 0) scale(-1 1)')+P('M540 570V1080','none',st('#E5E7EB',7))+'</g>'}
 if(b>.6){const q=pr(b,.6,.4)*(1-pr(t,Q.mid+.3,.7)),x=px+pw/2;o+=`<g opacity="${q}">`+P(`M${px+pw-90} ${py}v90h90z`,'#CBD5E1')+T(x,py+330,'ТАЗА',104,'#111827')+T(x,py+440,'ПАРАҚ',104,'#111827')+[0,1,2].map(k=>R(px+70,py+510+k*52,pw-140-(k==2?120:0),10,5,'#D1D5DB')).join('')+'</g>'}
 o+=blocks(1);
 if(sw>0){
  o+=`<defs><clipPath id="cp"><rect x="0" y="0" width="${lx}" height="1920"/></clipPath></defs><g clip-path="url(#cp)">`+R(0,440,1080,800,0,'#111827')+R(40,450,1000,770,26,'#fff')+
  T(710,820,'ЖАҢА',116,'#111827',`opacity="${pr(t,Q.ill,.4)}"`)+T(710,940,'ӨМІР',116,'#111827',`opacity="${pr(t,Q.ill+.15,.4)}"`)+
  blocks(.35+.1*max(0,sin((t-Q.ill)*2.6))*(t>Q.ill))+'</g>';
  if(sw<1)o+=R(lx-4,330,8,960,4,'#fff')+R(lx-26,330,22,960,0,'#fff','opacity=".12"');
  o+=G(`translate(${cl(lx,210,850)} 270)`,T(0,0,'00:00',116,'#fff'),pr(t,Q.mid-.1,.3)*(1-pr(t,Q.mid+2.1,.5)));
 }
 return o;
}
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mixc=(a,b,p)=>{a=hx(a);b=hx(b);return`rgb(${a.map((v,i)=>mix(v,b[i],p).toFixed(0))})`};
const star=(x,y,r,f,o=1)=>P('M'+[...Array(10)].map((_,i)=>{const a=i*PI/5-PI/2,q=i%2?r*.45:r;return(x+q*cos(a)).toFixed(1)+' '+(y+q*sin(a)).toFixed(1)}).join('L')+'Z',f,`opacity="${o}"`);
// ---------- 4
function feed(t,y0){
 const lt=t-28,off=lt*170+max(0,lt-2)**2*150,H=520;let o=R(0,y0,1080,1920-y0,0,'#EEF2F8'),k0=floor(off/H);
 const cs=[['2026','ҚОРЫТЫНДЫСЫ'],['100%','ЖЕТІСТІК'],['«МІНСІЗ','ҚОРЫТЫНДЫ»']];
 for(let k=k0;k<k0+5;k++){const y=y0+30+k*H-off,c=cs[k%3],red=k%2==0,lk=floor(900+k*2300+(t-28)**2*2600+(t-28)*700);
  o+=G(`translate(60 ${y})`,R(0,0,960,490,36,'#fff',`stroke="#D5DCE8" stroke-width="3"`)+C(66,60,34,red?'#EF4444':'#9FB0C8')+C(66,50,12,'#fff')+P('M44 78q22 -26 44 0z','#fff')+R(120,40,230,18,9,'#C3CDDC')+R(120,70,140,14,7,'#DEE5EF')+
   R(30,112,900,270,24,red?'#EF4444':'#DCE6F4')+T(480,222,c[0],108,red?'#fff':'#EF4444')+T(480,334,c[1],82,red?'#fff':'#1F2937')+
   G(`translate(74 436) scale(${1+.18*max(0,sin(t*9+k))})`,P('M0 24C-44 -6 -30 -34 -12 -30C-4 -28 0 -20 0 -16C0 -20 4 -28 12 -30C30 -34 44 -6 0 24Z','#EF4444'))+`<text x="124" y="452" font-size="48" font-weight="900" fill="#1F2937">${String(lk).replace(/\B(?=(\d{3})+$)/g,' ')}</text>`+R(770,424,140,24,12,'#DEE5EF'))}
 return o;
}
function s4(t){
 const p=io(pr(t,Q.sq-.1,1.7)),y=mix(960,480,p),k=pr(t,Q.sq+1.2,1.5)*(t<35?1:0);
 const e=out(pr(t,28,.4));
 const dx=k*(rnd(floor(t*30))-.5)*14,dy=k*(rnd(floor(t*30)+99)-.5)*14;
 let top=R(-30,-30,1140,y+30,0,'#2A1A08');
 for(let i=0;i<22;i++)top+=star(rnd(i)*1080,rnd(i+50)*y*.95,7+rnd(i+9)*13,'#FFD37A',.25+.6*abs(sin(t*1.6+i*2)));
 const sq=mix(1,.5,p);
 let tr=C(0,-120,380,GOLD,'opacity=".13"')+P('M0 -330L120 -160H70L180 10H110L230 190H-230L-110 10H-180L-70 -160H-120Z','#3F6B3A')+R(-28,190,56,70,6,'#7A4B2A')+star(0,-350,58,'#FFC83D');
 [[-60,-170],[10,-190],[70,-165],[-110,5],[-40,-10],[35,-20],[105,0],[-160,180],[-80,160],[0,150],[80,160],[160,180],[-10,-90],[60,-80],[-50,80],[50,75]].forEach((q,i)=>{const l=.5+.5*sin(t*3+i*1.9);tr+=C(q[0],q[1],24,'#FFC83D',`opacity="${l*.3}"`)+C(q[0],q[1],12,'#FFD978',`opacity="${.45+.55*l}"`)});
 top+=G(`translate(540 ${y*.58}) scale(${mix(1.28,.62,p)})`,tr);
 return R(0,0,1080,1920,0,'#111827')+`<g transform="translate(${dx} ${dy}) scale(${1+k*.012})"><g transform="translate(0 ${-(1-e)*1000})">${top}</g><g transform="translate(0 ${(1-e)*1000})"><defs><clipPath id="fd"><rect x="-30" y="${y}" width="1140" height="2000"/></clipPath></defs><g clip-path="url(#fd)">${feed(t,y)}</g>${R(-20,y-6,1140,12,0,'#EF4444')}</g></g>`;
}
// ---------- 5
function s5(t){
 let o=R(0,0,1080,1920,0,'#0F172A');const f=pr(t,35,.35);
 if(f<1)o+=G(`translate(540 ${960+f*200}) scale(${1-f*.5}) translate(-540 -960)`,s4(34.99+t-35),1-f);
 const ck=36,press=t>ck?exp(-(t-ck)*12):0,gr=pr(t,ck,.45),gone=io(pr(t,Q.after-.2,.6));
 if(gone<1){const s=spring(t,35.15)*(1-press*.08);
  o+=G(`translate(540 ${840-gone*140}) scale(${s*(1-gone*.25)})`,R(-410,-150+18,820,340,70,mixc('#991B1B','#374151',gr))+G(`translate(0 ${press*16+gr*8})`,R(-410,-170,820,340,70,mixc('#EF4444','#6B7280',gr))+T(0,10,'00:00',170,mixc('#FFFFFF','#B4BBC7',gr))+T(0,112,'ЖАҢА ӨМІР',78,mixc('#FFFFFF','#B4BBC7',gr))),(1-gone));
  const m=io(pr(t,35.3,.6)),ex=io(pr(t,37.2,.8));
  o+=G(`translate(${mix(mix(980,760,m),1150,ex)} ${mix(mix(1500,930,m),1400,ex)}) scale(${1-press*.14})`,P('M0 0V150L38 116L64 174L92 161L66 105H118Z','#fff',st('#0F172A',9)))}
 const a=pr(t,Q.after,2);
 if(a>0){const y=700,X=i=>150+i*260;
  const line=io(pr(t,Q.after,1.3));o+=R(150,y-4,780*line,8,4,'#475569');
  const D=[['31','ЖЕЛ'],['1','ҚАҢ'],['2','ҚАҢ'],['3','ҚАҢ']];
  const w=mix(0,3,cl((t-Q.after-1.2)/(48.6-Q.after-1.2)));
  D.forEach((d,i)=>{const e=out(pr(t,Q.after+i*.32,.45)),n=max(0,1-abs(w-i)*1.6);
   o+=G(`translate(${X(i)} ${y}) scale(${e})`,C(0,0,30+n*8,mixc('#334155','#F59E0B',n),`stroke="#CBD5E1" stroke-width="5"`)+T(0,-78,d[0],110,'#fff')+T(0,108,d[1],56,'#CBD5E1'),e);
   if(i<3)o+=P(`M${X(i)+122} ${y-16}l18 16l-18 16`,'none',st('#CBD5E1',8)+` opacity="${pr(t,Q.after+.3+i*.32,.3)}"`)});}
 const n=pr(t,Q.night,.5);
 if(n>0){const sw=io(pr(t,Q.sweep-.2,1.5)),fx=mix(-60,1160,sw),y=1090;
  let d='',dd='';for(let x=0;x<=1080;x+=6){const u=((x+t*420)%270)/270;let v=u<.1?0:u<.16?-40*sin((u-.1)/.06*PI):u<.24?0:u<.28?36*(u-.24)/.04:u<.34?mix(36,-170,(u-.28)/.06):u<.42?mix(-170,110,(u-.34)/.08):u<.47?mix(110,0,(u-.42)/.05):0;v+=(rnd(x+floor(t*30)*7)-.5)*22;
    v*=cl((x-fx)/50);d+=(x?'L':'M')+x+' '+(y+v).toFixed(1)}
  const r=mixc('#EF4444','#F59E0B',cl(sw*1.2-.1));
  o+=P(d,'none',st(sw>.98?'#F59E0B':'#EF4444',9)+` opacity="${n}"`);
  if(sw>0&&sw<=1)o+=R(0,y-4.5,cl(fx,0,1080),9,4,'#F59E0B');
  if(sw>0&&sw<1)o+=R(fx-3,y-190,6,560,3,'#fff','opacity=".5"');
  const j=sw?0:(rnd(floor(t*30))-.5)*6,off=sw*1200;
  o+=G(`translate(${off+j} 0)`,`<text x="70" y="${y-196}" font-size="58" font-weight="900" fill="#EF4444">ЖҮЙКЕ</text>`+R(70,y+150,940,150,34,'#3B1219',`stroke="#EF4444" stroke-width="5"`)+`<text x="116" y="${y+246}" font-size="58" font-weight="900" fill="#fff">ҚАРЫЗ</text>`+
   R(446,y+218,46,13,5,'#EF4444')+(s=>`<text x="910" y="${y+250}" font-size="76" text-anchor="end" font-weight="900" fill="#EF4444">${s}</text>`)(floor(120+380*out(pr(t,Q.night+.4,2.6)))+' 000')+tenge(925,y+248,74,'#EF4444'),n)}
 return o;
}
// ---------- 6
function winPts(){return rectPts(200,480,680,760)}
function person(x,c,h,t,k,face){const b=sin(t*1.3+k*2)*3;return G(`translate(${x} ${b})`,P(`M-88 300C-92 190 -60 140 0 140S92 190 88 300Z`,c)+R(-20,96,40,60,16,c)+G(`rotate(${face*5+sin(t*1.7+k)*3} 0 100)`,C(0,62,54,c)+(h==1?P('M-58 60C-62 -10 62 -10 58 60C62 130 50 140 44 120L40 50H-40L-44 120C-50 140 -62 130 -58 60Z',c):h==2?P('M-60 44C-56 -20 56 -20 60 44Z',c):C(0,2,24,c))))}
function s6(t){
 const bg=pr(t,49,.6);let o=R(0,0,1080,1920,0,'#0F172A');
 if(bg<1)o+=`<g opacity="${1-bg}">`+s5(48.99)+'</g>';
 const lt=t-49,m=io(pr(t,Q.win,1)),br=.5-.5*cos(lt*2*PI/4),r=mix(120,350,br)*out(pr(t,49,.6));
 const cx=820,pts=lerpP(ring(r),winPts(),m),d=m>=1?'M200 480H880V1240H200Z':poly(pts);
 if(m<1)for(let k=3;k>0;k--)o+=C(540,820,r+k*(26+br*26),GOLD,`opacity="${.10*(1-m)}"`);
 if(m>0)o+=`<g opacity="${m*.5}">${R(150,430,780,860,60,GOLD,'opacity=".18"')}${R(100,380,880,960,90,GOLD,'opacity=".12"')}</g>`;
 o+=P(d,mixc('#F59E0B','#FFC45C',m));
 if(m>0){o+=`<defs><clipPath id="w"><path d="${d}"/></clipPath></defs><g clip-path="url(#w)" opacity="${io(pr(t,Q.win+.45,.7))}">`+
   P('M540 480V600','none',st('#8A4B12',7))+P('M465 660Q470 590 540 590T615 660Z','#8A4B12')+C(540,664,24,'#FFF3D0')+P('M465 664L330 1240H750L615 664Z','#FFE9B0','opacity=".45"')+
   G('translate(0 760)',person(330,'#5B2E10',0,t,0,1)+person(540,'#6E3913',2,t,1,-1)+person(750,'#5B2E10',1,t,2,-1))+
   R(220,1040,640,30,10,'#3B1D0A')+R(270,1070,28,200,4,'#3B1D0A')+R(782,1070,28,200,4,'#3B1D0A')+
   P('M430 1040q-6 -44 26 -44h34q32 0 26 44zM516 1012l28 -16','#3B1D0A',st('#3B1D0A',8))+[330,620,740].map((x,i)=>P(`M${x-22} 1012h44q-4 28 -22 28t-22 -28z`,'#FFF3D0')+P(`M${x} ${1000}q${8*sin(t*2+i)} -14 0 -28t0 -24`,'none',st('#FFF3D0',5)+' opacity=".6"')).join('')+
   P('M200 480H330Q320 800 200 960ZM880 480H750Q760 800 880 960Z','#C2410C','opacity=".75"')+'</g>'+
   `<g opacity="${io(pr(t,Q.win+.6,.6))}">`+P('M200 480H880V1240H200Z','none',st('#E2E8F0',26))+P('M540 480V1240','none',st('#E2E8F0',10)+' opacity=".0"')+R(160,1240,760,44,16,'#E2E8F0')+P('M170 1240Q260 1206 360 1232T560 1226T760 1230T910 1240Z','#fff')+'</g>'}
 const sn=pr(t,Q.win+.3,1);
 if(sn>0)for(let i=0;i<90;i++){const z=.4+rnd(i+7),y=((rnd(i)*1960+t*70*z)%1960)-20,x=rnd(i+33)*1080+sin(t*.9*z+i)*26;
  const inw=x>215&&x<865&&y>495&&y<1225;if(!inw)o+=C(x,y,3+z*5,'#fff',`opacity="${sn*(.35+.4*rnd(i+3))}"`)}
 const dk=io(pr(t,56.9,.8));
 if(dk>0){o+=R(0,0,1080,1920,0,'#0F172A',`opacity="${dk*.84}"`);
  ['ӨМІР','ДӘЛ ҚАЗІР','ӨТІП ЖАТЫР'].forEach((s,i)=>{const e=out(pr(t,[Q.now-.1,Q.dal-.05,Q.otip-.05][i],.45));o+=T(540,760+i*145+(1-e)*40,s,118,'#fff',`opacity="${e}"`)});
  const e=out(pr(t,Q.otip+.45,.5));o+=T(540,1170,'2027',64,GOLD,`opacity="${e}" letter-spacing="10"`)}
 return o;
}
// ---------- субтитр
let CH=null;
function chunks(){CH=[];let c=[];const L=w=>w.map(x=>x.w).join(' ').length;
 WORDS.forEach((w,i)=>{if(c.length&&(c[0].l!=w.l||L([...c,w])>25)){CH.push(c);c=[]}c.push(w);if((/[,:.?!]$/.test(w.w)&&L(c)>9)||w.w=='—'){CH.push(c);c=[]}});if(c.length)CH.push(c);
 CH.forEach((c,i)=>{const q=c[c.length-1];if(c.length>1&&/^«[^»]*$/.test(q.w)&&CH[i+1]&&CH[i+1][0].l==q.l)CH[i+1].unshift(c.pop())});
 // жалғыз қалған сөзді көршісіне қосу
 for(let i=1;i<CH.length;i++)if(CH[i].length==1&&CH[i-1][0].l==CH[i][0].l){if(L([...CH[i-1],...CH[i]])<=30){CH[i-1].push(...CH[i]);CH.splice(i,1);i--}else if(CH[i-1].length>2)CH[i].unshift(CH[i-1].pop())}
 CH=CH.map((w,i)=>({w,s:w[0].s-.05,e:0}));CH.forEach((c,i)=>{const n=CH[i+1];c.e=min(c.w[c.w.length-1].e+.35,n?n.s:99)})}
const mcv=document.createElement('canvas').getContext('2d');
function sub(t){
 const c=CH.find(c=>t>=c.s&&t<c.e);if(!c||t>=Q.now-.05)return'';
 const S=50;mcv.font=`700 ${S}px ML,MC,MX`;const ws=c.w.map(w=>w.w=='—'?'–':w.w),sp=15,wd=ws.map(w=>mcv.measureText(w).width),W=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1),k=min(1,900/W);
 let x=-W/2,o=R(-W/2-34,-58,W+68,84,26,'#05070C',`opacity="${t>28&&t<35?.94:.8}"`);
 ws.forEach((w,i)=>{const on=t>=c.w[i].s-.03&&(i==ws.length-1||t<c.w[i+1].s-.03);o+=`<text x="${x}" y="0" font-size="${S}" font-weight="700" fill="${on?'#FFC83D':'#fff'}">${w}</text>`;x+=wd[i]+sp});
 return G(`translate(540 ${t>=Q.quad&&t<11.4?1650:1500}) scale(${k*mix(.94,1,out(pr(t,c.s,.12)))})`,o);
}
function cover(){return R(0,0,1080,1920,0,'#0F172A')+[...Array(70)].map((_,i)=>C(rnd(i)*1080,rnd(i+50)*1920,3+rnd(i+9)*5,'#fff',`opacity="${.15+.35*rnd(i+3)}"`)).join('')+C(540,900,500,'#0F172A')+C(540,900,500,'none',`stroke="${GOLD}" stroke-width="10"`)+C(540,900,526,'none',`stroke="${GOLD}" stroke-width="4" opacity=".35"`)+T(540,820,'31',400,GOLD)+T(540,948,'ЖЕЛТОҚСАНДЫ',102)+T(540,1064,'НЕГЕ СОНША',98)+T(540,1186,'КҮТЕМІЗ?',116)}
async function boot(){await Promise.all(['600','700','900'].flatMap(w=>['ML','MC','MX'].map(f=>document.fonts.load(`${w} 40px ${f}`,'AЖҚ'))));init();chunks()}
function draw(f){const t=f/30;const s=t<10.85?s1(t):t<Q.brain&&t<16.35?s2(t):t<28?s3(t):t<35?s4(t):t<49?s5(t):s6(t);
 document.getElementById('s').innerHTML=s+sub(t)}
function drawCover(){document.getElementById('s').innerHTML=cover()}
