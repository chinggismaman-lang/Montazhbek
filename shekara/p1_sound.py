import sys; from snd import *
M=Mix(62)
# --- музыка
M.bg(pad([33,40,45],5,500),0,.9)
pat=[57,64,60,64,56,62,59,62]                      # пиццикато
def pz(a,b,v=.8,st=.25):
    i=0;t=a
    while t<b: M.bg(pizz(pat[i%8]+(12 if i%16>11 else 0)),t,v); (i%4==0) and M.bg(bass(pat[i%8]-24),t,v*.8); t+=st; i+=1
pz(4.4,11.2)
M.bg(pad([48,55,60,64,71],4,1600,.3,.5),11.2,1.1)
pz(14.98,21.7,.75)
M.bg(pad([48,55,62,67],3.5,1400,.5,.05),21.8,1.1)
M.bg(pad([28,29,40],6.3,320,.1,.4),25.3,1.5)
for i in range(11): M.bg(taiko(.55),25.4+i*.55,.8)
M.bg(pad([33,34,45],11.2,420,.4,.1),31.4,1.1)
for i in range(12): M.bg(bass(33),31.5+i*.45,.9)
M.bg(trem([57,60,63,69],5.4),36.7,2.0)
i=0;t=42.35                                         # тыңшы ритмі
while t<51.2: M.bg(bass([33,33,36,33,39,38,36,33][i%8]),t,1.1); M.bg(hat(.6 if i%2 else .3),t); t+=.27; i+=1
M.bg(pad([57,63,68],3,1500,.02,1),48.2,.7)
i=0;t=51.32                                         # экшн, 140 BPM
while t<59.2:
    b=60/140/2; k=i%8
    if k in(0,3,6): M.bg(taiko(1),t,1.25)
    if k in(2,): M.bg(taiko(.6),t+b/2)
    if k==4: M.bg(snare(1),t,1.1)
    M.bg(hat(.8),t); M.bg(bass([28,28,31,28,33,31,28,26][k]),t,1.0); t+=b; i+=1
M.bg(pad([40,47,52,55],7.8,1800,.05,.1),51.32,.6)
M.bg(pad([28,40],2.6,400,.01,1.6),59.3,1.4)
for a,b in((2.93,4.36),(20.28,20.68),(25.22,25.32),(42.2,42.34),(51.22,51.32),(59.2,59.3)): M.mute(a,b)
# --- эффектілер
f=M.fx
f('phone-vibrate-table',.35,.55,cut=1.1); f('phone-vibrate-table',1.75,.55,cut=1.1); f('click-toggle-firm',2.95,.8)
f('whoosh-medium-medium',4.36,.6)
for i in range(8): f('pop-small-in',4.45+i*.13,.35)
f('whoosh-fast-medium',6.7,.6); f('foley-paper-slide',7.0,.5)
for i in range(11): f('money-register' if i==10 else 'tone-ding-high',7.97+i*.13,.6 if i==10 else .28,1+i*.04)
f('impact-deep-firm',11.35,.8)
for i in range(3): f('mechanical-lock-heavy',12.57+i*.28,.7)
f('digital-power-up',13.05,.4)
f('whoosh-fast-soft',14.95,.5); f('impact-heavy-hard',16.5,.95); f('impact-deep-soft',16.5,.6)
f('whoosh-fast-soft',17.2,.5); f('props-tape',17.65,.7); f('impact-heavy-hard',18.0,.9)
f('pop-medium-bubble',18.6,.4); f('pop-small-bubble',19.2,.4,1.6); f('pop-small-bubble',19.35,.4,1.9)
f('cinematic-slam-big',20.36,.8,cut=1.3)
f('whoosh-medium-soft',21.8,.5); f('digital-corrupt',25.25,.45,cut=.4); f('props-tape',25.35,.6); f('foley-paper-slide',25.7,.8)
f('foley-glass-touch',26.1,.8); f('foley-glass-touch',26.17,.7,1.3); f('foley-glass-touch',26.27,.6,.8); f('cinematic-metal-big',26.1,.35); f('bass-sub-drop-medium',26.15,.9)
f('digital-power-down',29.0,.8); f('digital-denied',30.0,.5); f('click-snap-firm',30.4,.7); f('click-snap-firm',30.62,.7,.9); f('tone-ding-mid',30.9,.25)
f('props-page-turn',31.5,.7); f('digital-static',32.3,.22,cut=.8); f('writing-marker-write',34.6,.4,cut=.9); f('digital-blip-clear',35.12,.8,.8)
for i in range(7): f('time-clock' if 0 else 'click-tap-firm',36.1+i,.35)
f('writing-marker-draw',35.55,.4)
f('riser-1s-strong',37.85,.5); f('impact-deep-hard',37.9,.8)
for i in range(11): f('notification-message-in-clear',38.9+i*.27*(1-.03*i),.3+.015*i,1+.05*(i%4))
f('notification-failure-wobble',41.5,.35)
f('props-tape',42.5,.75); f('mechanical-slider-light',43.2,.6); f('mechanical-shutter-heavy',43.8,.7)
f('digital-scan-subtle',44.1,.35); f('writing-marker-draw',45.0,.5); f('writing-marker-tick',45.6,.8); f('digital-denied',48.2,.55); f('impact-deep-soft',48.2,.6)
f('whoosh-fast-hard',51.32,.6); f('mechanical-ratchet-heavy',51.7,.6,cut=.5); f('mechanical-lock-heavy',52.17,1)
f('whoosh-fast-hard',52.95,.6); f('mechanical-latch-heavy',53.65,1)
f('whoosh-fast-hard',54.25,.6); f('click-clap-firm',54.75,1); f('impact-medium-hard',54.75,.6)
f('mechanical-lock-heavy',55.8,.8); f('mechanical-latch-heavy',56.05,.7); f('cinematic-metal-big',56.35,.6); f('shimmer-medium-bright',56.6,.4)
f('riser-1s-strong',58.05,.4); f('boom-hit-strong',58.2,1)
f('props-tape',59.75,.7); f('cinematic-drum-massive',59.35,1)
M.save(sys.argv[1],sys.argv[2])
