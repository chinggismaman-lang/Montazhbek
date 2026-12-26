import sys; from snd import *
M=Mix(80); f=M.fx
drone(M,0,1.5,28,1.6); lounge(M,5.3,9.9,.8); lounge(M,10,23.9,.95); pz(M,24.05,32.9,.9,.2,(57,60,64,60,56,59,64,59)); pz(M,33,38.4,.85,.22,(60,64,67,64,59,62,67,62))
M.bg(pad([60,64,67,71,76],6.8,2200,.5,.6),38.5,1.); [M.bg(piano(n),38.6+i*.17,.7) for i,n in enumerate((60,64,67,71,72,76,79,83,84,83,79,76,72,71,67,64))]
lounge(M,45.3,51.05,1.1); cathar(M,51.2,64.8,1.25); M.bg(pad([57,61,64,68],3.4,1800,.05,.3),64.85,1.1); pz(M,68.1,71.5,.9,.22); lounge(M,71.6,76.3,.9); M.bg(pad([48,55,64,67],3.2,1500,.1,1.5),76.7,.9)
M.mute(1.5,5.15); M.mute(64.6,64.85); M.mute(71.4,71.62)
f('impact-deep-hard',.05,.8); f('pop-small-in',3.0,.5); f('pop-small-in',3.5,.5,1.2); f('celebration-popper',5.2,1); f('celebration-confetti',5.3,.6); f('notification-success-fanfare',5.6,.5); f('mechanical-slider-heavy',7.4,.7); f('mechanical-slider-heavy',8.1,.6); f('mechanical-latch-heavy',8.8,.7)
[f('pop-small-bubble',10.2+i*.75,.2,1+.1*(i%4)) for i in range(9)]; f('swish-soft',11.0,.5); f('shimmer-short-bright',11.4,.4); f('sting-bright-short',13.8,.35); f('pop-small-bubble',14.8,.4,.7)
f('money-register',17.6,.8); f('money-register',19.1,.8,1.12); f('data-countup-short',21.3,.5); f('money-notes',21.4,.8); f('money-coins-pour',22.0,.4,cut=1.6)
f('whoosh-fast-medium',24,.5); f('impact-heavy-hard',25.35,.9); f('click-tap-firm',27.35,.8); f('notification-message-out-clear',27.45,.9); f('whoosh-fast-medium',28.1,.5); f('click-clap-firm',28.22,1.1); f('impact-medium-hard',28.22,.6)
f('phone-vibrate-hand',29.2,.4,cut=.6); f('notification-success-chime',31.65,.5); f('impact-medium-firm',31.65,.6); f('whoosh-fast-soft',31.45,.4)
f('foley-wood-slide',33.75,.8); f('impact-medium-firm',34.3,.8); f('money-register',35.5,1); f('money-coin-spin',35.8,.35); f('pop-small-out',37.2,.9,1.3); f('pop-small-bubble',37.6,.3)
f('notification-success-sparkle',38.9,.5); f('mechanical-shutter-light',41.6,.9); f('shimmer-medium-soft',42.0,.4); f('pop-medium-in',43.4,.6)
f('click-snap-firm',45.8,1.2); f('celebration-fireworks',46.1,.45,cut=2.5); f('boom-hit-medium',46.05,.7); f('money-coins-pour',46.4,.45,cut=2); f('impact-deep-firm',49.0,.8); f('money-register',49.1,.6)
f('shimmer-short-soft',51.9,.35); f('shimmer-short-soft',53.2,.35,1.1); f('props-tape',56.0,.55); f('props-tape',56.9,.6); f('whoosh-slow-soft',57.4,.5); f('foley-fabric-touch',58.2,.5)
f('digital-power-down',59.6,.4); f('shimmer-long-soft',59.8,.5); [f('shimmer-short-sparkle',60+i*.4,.25,1+.1*i) for i in range(4)]
f('mechanical-switch-heavy',64.6,1); f('digital-hacker',65.2,.2,cut=1.5); f('transform-morph',65.3,.5)
f('swish-medium',68.5,.6); f('digital-scan-clear',69.25,.7); f('digital-scan-clear',69.5,.6,1.1); f('notification-success-ding-ding',70.0,.9); f('notification-success-ding-ding',70.35,.9,1.12)
f('pop-medium-in',72.6,.5); [f('mechanical-ratchet-light',72.95,.5,cut=.7)]; f('money-coin-drop',73.8,.5)
n=T(1.0); s=hp(lp(rng.normal(size=len(n)),2200),250)*(.5+.5*np.sign(np.sin(2*np.pi*(17*n+9*n*n))))*(.5+n)
M.put(M.x,fade(s,.05,.05),76.35,.8); f('money-register',77.5,.9); f('props-tape',77.15,.6)
M.save(sys.argv[1],sys.argv[2])
