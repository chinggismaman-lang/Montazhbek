# 1-бөлім: «Үйшік» дыбысы
from mix import *
m=Mix(86.7,"Бастапқы/uishik_dauys.mp3")
m.M("silly-boy",0,11.42,0,1,.1,.04)            # жеңіл таңғы -> есікше жұлынғанда кілт үзіледі
m.M("driving-concern",15.6,28.1,2,-2,.5,.3)     # әдіскер: ширыққан
m.M("painting-room",28.1,41.6,6,2,.5,.6)        # шешінетін бөлме: жұмбақ
m.M("motions",41.5,55.4,0,3,.5,.8)              # Мәдина: мұң
m.M("nostalgic-piano",55.4,66.6,0,3,.4,.6)      # түнгі ас үй
m.M("driving-concern",66.5,71.42,62,-1,.3,.04)  # желім: кернеу -> құлып, кілт үзіледі
m.drone(74.1,82.6)                              # қараңғы шкаф: тек жүрек соғысы
m.M("motions",83.0,86.7,0,2,.02,1.2)
# --- эффектілер
sn=lambda d:np.arange(int(d*SR))/SR
for i in range(7):m.S("pop-small-in",.25+i*.28,.2)
for t in(3.35,5.15,7.35,14.2,17.65,28.05,30.85,57.1,62.55,79.65):m.S("whoosh-fast-medium",t,.24)
for t in(19.85,26.3,35.2,41.55,47.8,74.1):m.S("whoosh-medium-soft",t,.25)
m.S("impact-medium-firm",4.13,.6);m.S("impact-light-firm",5.95,.55);m.S("shimmer-medium-soft",6.05,.28)
for i in range(9):m.S("impact-light-soft",7.5+i*.165,.32)          # жүгірген аяқ
m.S("props-tape",10.75,.35);m.S("props-tape",11.12,.5,.32);m.S("impact-medium-hard",11.42,.5) # киіз «сырт»
m.S("bass-sub-drop-medium",12.0,.55);m.S("impact-heavy-firm",12.76,.7);m.S("boom-drop-soft",12.78,.45)
for t0,s in((14.72,"impact-medium-soft"),(14.86,"impact-medium-firm"),(14.95,"impact-heavy-firm"),(15.08,"impact-light-firm"),(15.2,"impact-medium-soft"),(15.36,"impact-light-firm")):m.S(s,t0,.5)
m.S("foley-wood-slide",16.6,.5);m.S("foley-wood-touch",17.2,.4)
m.S("impact-deep-firm",22.3,.5);m.S("props-book-close",24.38,1.);m.S("impact-medium-hard",24.38,.45)
m.S("impact-light-soft",32.15,.4)
m.S("impact-light-soft",38.1,.6);m.S("shimmer-medium-soft",38.25,.35);m.S("move-spring",40.25,.13)
m.S("time-clock",42.0,.22);m.S("time-clock",45.0,.2)
m.S("cinematic-drum-big",53.12,.6);m.S("bass-rumble-medium",53.9,.35)
for k in range(4):m.S("time-clock",55.4+k*3,.28 if k else .4)
for i in range(6):m.S("impact-light-soft",57.3+i*.24,.26)
for i in range(4):m.S("impact-light-soft",63.45+i*.42,.3)
m.S("mechanical-switch-light",66.7,.35)
m.sizzle(67.4,2.4);m.sigh(43.4)
m.S("cinematic-metal-big",71.42,.4,1.);m.S("mechanical-lock-heavy",71.42,.8);m.S("impact-heavy-hard",71.42,.5);m.S("foley-wood-touch",73.3,.7);m.S("impact-medium-firm",73.3,.4)
for i in range(9):m.heart(74.42+i*.87,.55 if i<4 else .4)
for i in range(3):m.S("impact-light-firm",78.3+i*.17,.35)
m.S("boom-drop-medium",83.0,.7);m.S("impact-deep-soft",83.75,.55)
m.out(f"{R}/.matin/uishik/mix.wav")
