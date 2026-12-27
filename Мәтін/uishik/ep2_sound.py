# 2-бөлім: «Қысым» дыбысы
from mix import *
m=Mix(89.4,"Бастапқы/uishik2_dauys.mp3")
m.M("silly-boy",0,3.72,0,1,.1,.04)              # балалар жүгіреді -> есік ашылмайды, кілт үзіледі
m.M("driving-concern",7.85,20.35,2,-2,.3,.05)    # қатаң ырғақ -> Арман селк еткенде үзіледі
m.M("painting-room",20.9,24.0,24,1,.6,.6)        # шкафқа қайту
m.M("goodnightmare",25.0,35.7,0,-3,.5,.8)        # чат: мазасыз
m.M("nostalgic-piano",35.7,50.9,0,2,.5,.8)       # ауыр пианино
m.M("magic-in-the-garden",50.9,62.2,0,1,.5,.8)   # көк қорап: құпия жылы әуен
m.M("motions",62.2,71.9,0,3,.6,.08)              # кешкі бөлме -> ілгек тоқтайды, тыныштық
m.M("motions",76.5,89.4,17.0,1,.5,2.2)           # Мәдина кетеді, қара экран
for i in range(12):m.S("impact-light-soft",.3+i*.17,.28)              # жүгірген аяқ
for t in(3.0,3.35,3.72):m.S("impact-light-firm",t,.42)                # қатты картон
m.S("mechanical-lock-heavy",3.75,.5);m.S("impact-medium-firm",3.75,.45);m.S("bass-sub-drop-medium",7.15,.45)
for t in(4.85,7.8,14.2,19.25,23.5,32.9,37.4,50.8,55.45,70.15):m.S("whoosh-fast-medium",t,.22)
for t in(12.05,21.5,25.85,44.7,59.05,72.2):m.S("whoosh-medium-soft",t,.24)
for i in range(5):m.S("time-clock-fast",7.9+i*.3,.22) if i==0 else None
for i in range(5):m.S("foley-wood-touch",9.55+i*.28,.4)               # орындықтар қатарға тұрады
m.S("impact-heavy-firm",12.2,.45);m.S("impact-heavy-firm",13.15,.6);m.S("boom-drop-soft",13.15,.35)
m.sigh(17.45,.18,1.1);m.S("foley-wood-slide",20.38,.55);m.S("impact-light-firm",20.4,.35)
for i in range(4):m.S("impact-light-soft",21.8+i*.45,.3)
m.S("phone-vibrate-table",23.75,.5);m.S("phone-vibrate-table",24.8,.45)
for i in range(5):m.S("notification-message-in-clear",24.0+i*.32,.2)
for t in(26.9,27.6):m.S("notification-message-in-soft",t,.3)
for t in(29.25,30.4,31.55):m.S("notification-message-in-clear",t,.34);m.S("impact-medium-soft",t,.4)
m.S("notification-message-in-clear",33.65,.4);m.S("boom-drop-soft",34.35,.4)
m.S("click-mouse-firm",38.0,.5);m.sigh(36.3,.15)
m.S("bass-rumble-medium",47.0,.35);m.S("impact-deep-firm",47.5,.55)
m.S("foley-paper-slide",53.6,.55);[m.S("impact-light-soft",54.6+i*.24,.26) for i in range(4)]
m.S("props-box-open",58.65,.6);m.S("shimmer-medium-soft",58.9,.4);m.S("shimmer-medium-soft",61.35,.3)
m.S("props-zip",70.4,.4,1.3);m.S("impact-light-soft",71.9,.35)
for i in range(3):m.heart(73.2+i*1.0,.45)
m.S("impact-deep-firm",75.8,.6);m.S("boom-drop-medium",75.82,.4)
for i in range(5):m.S("impact-light-soft",78.2+i*.5,.26)
m.S("mechanical-lock-light",83.4,.35);m.S("boom-drop-medium",86.15,.6);m.S("impact-deep-soft",87.0,.5)
m.out(f"{R}/.matin/uishik2/mix.wav")
