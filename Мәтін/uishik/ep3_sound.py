# 3-бөлім: «Төңкеріс» дыбысы
from mix import *
m=Mix(81,"Бастапқы/uishik3_dauys.mp3")
m.M("driving-concern",0,10.96,2,-2,.2,.05)      # ізденіс, асығу -> сілейіп тоқтайды
m.M("and-just-like-that",12.0,18.75,0,-4,.8,.06) # есік ар жағындағы ойын, кілт үзіледі
m.M("one-step-closer",23.9,41.6,0,0,.5,.25)      # жылы, жандана бастайды
m.M("adding-the-sun",41.8,54.6,0,1,.1,.6)        # Арман сөйледі
m.M("romantic-inspiration",54.6,65.6,52,2,.5,.6) # Айгүлдің жасы
m.M("nostalgic-piano",65.6,71.5,0,1,.4,.4)       # ойынды желімдеген өзі
m.M("goodnightmare",71.5,77.3,30,-2,.4,.05)      # ертең қазылар
m.M("motions",77.4,81,34,1,.05,1.4)
m.S("props-zip",2.0,.4,.6);m.S("impact-deep-firm",3.6,.5);m.S("pop-small-in",4.3,.35);m.S("time-clock-fast",6.1,.35)
for i in range(14):m.S("impact-light-soft",7.6+i*.2,.33)
for t in(4.05,7.5,9.2,17.4,23.85,29.85,37.2,47.25,54.45,62.15,68.05,73.75):m.S("whoosh-fast-medium",t,.22)
for t in(2.55,16.25,28.1,34.0,41.7,71.4):m.S("whoosh-medium-soft",t,.24)
m.S("foley-wood-slide",10.9,.45);m.S("bass-sub-drop-medium",18.8,.5);m.heart(19.3,.45);m.heart(20.2,.45)
m.S("shimmer-medium-soft",25.3,.4)
for i in range(7):m.S("pop-small-in",28.4+i*.18,.22)
for i in range(4):m.S("foley-wood-touch",30.05+i*.32,.4);m.S("impact-light-soft",30.75+i*.28,.4)
m.S("shimmer-medium-soft",36.2,.3);m.S("foley-wood-touch",38.9,.6);m.S("notification-success-warm",39.0,.4)
m.S("tone-ding-mid",41.86,.25);m.S("shimmer-medium-soft",46.4,.35);m.S("impact-medium-firm",48.5,.45)
m.S("shimmer-medium-soft",51.2,.3)
for i in range(4):m.S("tone-step-%d"%(i+1),64.4+i*.22,.28)
m.S("mechanical-lock-heavy",66.8,.4)
for i in range(4):m.S("writing-marker-tick",69.35+i*.53,.45)
for i in range(3):m.S("time-clock",71.6+i*2.0,.4)
m.S("boom-drop-medium",77.5,.6);m.S("impact-deep-soft",78.2,.5)
m.out(f"{R}/.matin/uishik3/mix.wav")
