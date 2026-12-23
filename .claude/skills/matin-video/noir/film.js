// «Аноним» фильмі: атауы, 5 тарау, соңы, YouTube обложкасы. Тек WIDE=1. Экран координаты 1920×1080.
const NOSUB=[0,1,2,3,4,5,6],PARTS=['Бес жасар тыңшы','Сатқын кім?','Тұзақ кімге?','Қолға түстің','Нөл метр'];
const TT=4.2,CT=2.8,ET=12;
function mask2(x,y,s,c,a=1){G(()=>{X.globalAlpha*=a;maskIcon(x,y,s,c)})}
function title(t,T,d){screen(()=>{rect(0,0,1920,1080,'#020206');const p=eo(cl((t-.25)/.7)),g=eo(cl((t-.9)/.7)),z=1+t*.012;X.translate(960,540);X.scale(z,z);X.translate(-960,-540);glow(960,470,1000,RED,.38*p);glow(960,330,460,BLUE,.3*p);
  mask2(960,320,lerp(2.9,2.5,p),'#fff',p);G(()=>{X.globalAlpha=g;txt('АНОНИМ',960,650,230,'#fff',{w:900,sp:lerp(60,18,g),sh:40});rect(960-330*g,790,660*g,8,RED)});G(()=>{X.globalAlpha=eo(cl((t-1.5)/.6));txt('Бес тараулы детектив',960,868,50,'#ffb3ba',{w:800,sp:4})})});finish(T,.6);glitch(T,cl(1-Math.abs(t-.95)/.22));flash(cl((t-d+.35)/.35),'#000000')}
const chap=i=>(t,T,d)=>{screen(()=>{rect(0,0,1920,1080,'#020206');const p=eo(cl(t/.45)),q=eo(cl((t-.3)/.5));glow(960,560,1050,i==4?BLUE:RED,.3*p);G(()=>{X.globalAlpha=.1*p;txt(i+1,960,560,900,'#fff',{w:900})});
  G(()=>{X.globalAlpha=p;txt((i+1)+'-ТАРАУ',960,430,64,i==4?'#7db8ff':'#ff7a86',{w:800,sp:lerp(40,16,p)})});G(()=>{X.globalAlpha=q;txt(PARTS[i].toUpperCase(),960,570,150,'#fff',{w:900,sp:4,max:1650,sh:30});rect(960-190*q,682,380*q,7,i==4?BLUE:RED)})});finish(T,.6);flash(cl((t-d+.3)/.3),'#000000')};
// соңы: оң жағы YouTube-тың «келесі видео» мен «Жазылу» элементтеріне бос қалады
function end(t,T,d){screen(()=>{rect(0,0,1920,1080,'#050308');const k=(a,f)=>G(()=>{const p=eo(cl((t-a)/.6));X.globalAlpha=p;X.translate(0,(1-p)*24);f()});glow(520,480,900,WARM,.3*cl(t));
  k(.4,()=>{txt('СОҢЫ',530,300,190,'#fff',{w:900,sp:12});rect(330,418,400,7,WARM)});k(1.5,()=>{txt('Сіз кімнің жағындасыз?',530,530,66,'#FFD84A',{w:900,max:860});txt('Пікірге жазыңыз',530,622,50,'#fff',{w:800})});
  k(2.8,()=>{rr(230,740,600,104,52,RED);txt('Арнаға жазылыңыз',530,793,48,'#fff',{w:800})});
  k(2.8,()=>{X.lineWidth=3;X.strokeStyle='rgba(255,183,101,.35)';X.fillStyle='rgba(255,183,101,.05)';X.beginPath();X.roundRect(1080,190,720,405,22);X.fill();X.stroke();X.beginPath();X.arc(1440,790,118,0,TAU);X.fill();X.stroke()})});finish(T,.5);flash(cl((t-d+1)/1),'#000000')}
function S(){const o=[[0,TT,title]];for(let i=0;i<5;i++)o.push([TT+i*CT,TT+(i+1)*CT,chap(i)]);o.push([TT+5*CT,TT+5*CT+ET,end]);return o}
window.drawCover=()=>{X.setTransform(1,0,0,1,0,0);G(()=>{base();toi(1,18)});G(()=>{X.setTransform(1,0,0,1,0,0);rect(0,0,1920,1080,'rgba(4,4,16,.55)');glow(520,520,900,BLUE,.6);for(let i=0;i<4;i++){X.beginPath();X.arc(520,500,330+i*95,0,TAU);X.lineWidth=9;X.strokeStyle=rgba(BLUE,.6-i*.13);X.stroke()}
  quatFront(520,540,2.75,{wide:1,rim:BLUE,fc:'#2a4070',look:.9});glow(985,215,260,BLUE,.9);circ(985,215,66,'#fff');circ(985,215,50,BLUE);rect(0,0,1920,1080,lin(760,0,1250,0,[0,'rgba(2,2,8,0)'],[1,'rgba(2,2,8,.8)']));
  circ(985,215,66,'#fff');circ(985,215,50,BLUE);txt('САТҚЫН',1400,470,205,'#fff',{w:900,max:920,sh:40});txt('КІМ?',1400,700,270,RED,{w:900,sh:40});rr(1165,868,470,92,46,'#FFD84A');txt('ТОЛЫҚ ФИЛЬМ',1400,916,48,'#111',{w:900})})};
