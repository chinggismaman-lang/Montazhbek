# 5-бөлім: «Шешім» дыбысы
from mix import *
m=Mix(110.5,"Бастапқы/uishik5_dauys.mp3")
m.drone(.2,17.3,65,.13)                          # жалғыз кернеулі нота
m.M("romantic-inspiration",18.9,27.1,48,1,.4,.05) # есіктегі Мәдина мен Арман -> жоспар төңкеріледі
m.M("painting-room",30.9,41.0,6,1,.8,.7)
m.M("inventing-flight",41.0,46.75,4,2,.6,.05)
m.M("inspiration",46.75,56.4,2,0,.03,.6)         # жан бітті!
m.M("nostalgic-piano",56.4,60.9,0,1,.4,.3)
m.M("from-page-to-practice",60.9,71.5,62,1,.3,.6) # диплом, мақтаныш
m.M("adding-the-sun",71.5,80.2,0,-1,.4,.6)
m.M("lovely-piano-song",80.2,110.5,0,2,.5,4.0)      # үй, соңғы сұрақ
for t in(3.3,7.0,12.55,28.0,33.65,47.05,52.15,58.3,63.8,76.4):m.S("whoosh-fast-medium",t,.2)
for t in(8.7,17.35,24.65,35.8,43.45,60.9):m.S("whoosh-medium-soft",t,.24)
for i in range(3):m.S("time-clock",8.95+i*.95,.4)
m.S("writing-pen-write",13.0,.5);m.S("writing-pen-draw",14.0,.45);m.S("bass-sub-drop-medium",16.3,.45)
m.S("foley-wood-slide",18.6,.4);m.S("shimmer-medium-soft",19.8,.35)
m.S("foley-paper-slide",26.8,.6);m.S("impact-heavy-firm",27.15,.65);m.sigh(29.5,.16,1.0)
m.S("props-box-open",33.8,.45)
for i in range(7):m.S("foley-fabric-touch",34.1+i*.18,.35)
m.S("foley-fabric-slide",36.8,.6)
for i in range(3):m.heart(38.3+i*1.0,.5)
m.S("tone-ding-mid",43.6,.25)
for i in range(3):m.S("impact-light-soft",44.6+i*.32,.3)
m.S("foley-wood-touch",46.7,.6);m.S("notification-success-warm",46.8,.4);m.S("shimmer-medium-soft",47.1,.35)
for i in range(4):m.S("tone-step-%d"%(i+1),51.6+i*.16,.25)
for i in range(9):m.S("pop-small-in",52.25+i*.1,.2)
m.S("impact-medium-soft",59.8,.4);m.S("notification-success-soft",61.1,.35)
n=int(5.5*SR);tt=np.arange(n)/SR;cl=np.zeros(n)                       # қол шапалақ
g=np.exp(-np.arange(1400)/260)*rng.normal(size=1400)
for p in range(26):
    for x in np.arange(rng.random()*.25,5.4,.21+rng.random()*.06):
        i=int((x+rng.normal()*.012)*SR)
        if 0<=i<n-1400:cl[i:i+1400]+=g*(.5+.5*rng.random())
cl=np.convolve(cl,np.ones(5)/5,"same");m.put(m.fx,cl/np.abs(cl).max()*np.clip(tt/.5,0,1)*np.clip((5.5-tt)/2.5,0,1),61.2,.26)
for t in(77.0,78.0,79.0):m.S("foley-fabric-slide",t,.35)
for i in range(6):m.S("pop-small-in",80.7+i*.32,.16)
m.S("shimmer-medium-soft",86.6,.35);m.heart(86.9,.35)
m.S("impact-deep-soft",94.7,.4);m.S("shimmer-medium-soft",95.4,.35)
m.out(f"{R}/.matin/youtube/mix5.wav")
