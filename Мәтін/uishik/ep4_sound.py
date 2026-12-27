# 4-бөлім: «Құлау» дыбысы
from mix import *
m=Mix(86.6,"Бастапқы/uishik4_dauys.mp3")
m.M("hopeful",0,11.4,0,0,.1,.05)                 # үміт -> әдіскер бас шайқағанда үзіледі
m.M("driving-concern",13.4,18.5,2,-3,.4,.05)
m.M("nostalgic-piano",19.4,33.6,0,2,.6,1.2)      # шабыт сөнді, бос шкаф
m.M("motions",36.3,45.9,0,2,.8,.05)              # Мәдина -> есік жабылады
m.M("motions",46.8,51.3,68,1,.6,.8)
m.M("lovely-piano-song",51.3,65.1,0,2,.7,.6)     # Аяланың суреті
m.M("romantic-inspiration",65.1,73.9,44,2,.6,.5) # шешім
m.M("goodnightmare",73.9,82.9,30,-2,.4,.04)      # қазылар жақын, соңғы сұрақта кілт үзіледі
for i in range(11):m.S("impact-light-soft",.1+i*.19,.32)
m.S("click-tap-firm",3.5,.5);m.S("shimmer-medium-soft",9.8,.35)
for t in(5.35,13.45,19.3,27.55,39.75,54.3,62.1,67.95,75.1,77.25):m.S("whoosh-fast-medium",t,.22)
for t in(3.1,11.35,17.9,25.35,45.35,57.0,70.25):m.S("whoosh-medium-soft",t,.24)
m.S("impact-deep-firm",12.7,.6);m.S("bass-sub-drop-medium",12.75,.35)
for t in(15.85,16.24,16.63,17.02):m.S("click-snap-firm",t,.35)
m.S("impact-heavy-hard",18.55,.65);m.S("bass-rumble-medium",19.5,.25)
n=int(1.1*SR);z=np.convolve(rng.normal(size=n),np.ones(9)/9,"same");tt=np.linspace(0,1,n);m.put(m.fx,z/np.abs(z).max()*np.sin(np.pi*tt**.6),21.0,.5) # су
m.S("bass-sub-drop-medium",26.0,.45)
for t in(28.1,29.2,30.4):m.S("foley-plastic-slide",t,.5)
m.S("boom-drop-soft",32.7,.35);m.sigh(35.2,.12)
m.S("notification-failure-deflate",42.3,.18)
for i in range(4):m.S("impact-light-soft",41.3+i*.5,.28)
m.S("mechanical-lock-light",45.95,.5);m.S("impact-heavy-firm",46.0,.6)
for i in range(3):m.heart(46.9+i*1.3,.4)
for i in range(3):m.S("time-clock",51.6+i*1.0,.25)
m.S("foley-paper-slide",55.8,.6);m.S("shimmer-medium-soft",57.2,.25)
m.S("foley-fabric-touch",67.5,.6);m.S("shimmer-medium-soft",68.3,.35)
m.S("notification-message-out-clear",71.2,.45);m.S("notification-message-out-soft",72.1,.4)
m.S("time-clock-fast",75.2,.3)
for i in range(4):m.S("impact-light-firm",75.4+i*.42,.3)
m.S("click-latch-firm",77.2,.4)
m.S("boom-drop-medium",83.15,.6);m.S("impact-deep-soft",83.85,.5)
m.out(f"{R}/.matin/uishik4/mix.wav")
