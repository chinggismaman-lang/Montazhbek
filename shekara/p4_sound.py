import sys; from snd import *
M=Mix(65.5); f=M.fx
drone(M,0,9.6,28,1.4); western(M,9.7,15.9,.9); drone(M,9.7,16,33,.6); M.bg(pad([57,60,64],5,1500,.3,.8),16.2,.9); [M.bg(piano(n),16.3+i*.55,.9) for i,n in enumerate((69,68,64,60,57,56,52,45))]
action(M,21.7,31.55,160,1.,0,True); action(M,31.6,35.95,160,1.,2,True); M.bg(trem([64,71,76],4.3),31.7,1.6); drone(M,36,41.6,31,1.5); M.bg(trem([52,59,64],3.8),36.2,2.)
drone(M,54.7,57,28,1.); action(M,54.7,60,168,.9); drone(M,60,62.3,28,1.6); drone(M,62.8,65.5,28,1.3)
M.mute(42.3,54.65)
clock(M,.2,9.6,.33,.4); clock(M,9.7,21.5,.66,.2)
f('time-alarm',.1,.3,cut=1); f('whoosh-slow-medium',2.6,.6); f('cinematic-slam-massive',3.15,1); f('bass-sub-drop-medium',3.2,.7); f('writing-scribble',4.2,.35)
f('cinematic-metal-massive',6.95,1); f('boom-hit-strong',7.0,.9); f('whoosh-fast-hard',9.65,.7); f('whoosh-fast-hard',11.6,.6)
f('foley-paper-slide',12.75,1,1.3); f('props-tape',12.8,.5); f('whoosh-fast-hard',14.45,.7); f('cinematic-slam-big',14.55,1); f('mechanical-lock-heavy',14.6,1); f('mechanical-shutter-heavy',15.45,.9)
f('money-card-tap',17.05,.8); f('appear-poof',18.0,.9); f('pop-medium-bubble',18.15,.5,1.4); f('writing-wipe',19.4,.5,.6); f('whoosh-slow-soft',19.6,.7); f('whoosh-slow-soft',20.4,.7); f('foley-glass-touch',20.2,.6,1.4)
f('impact-heavy-hard',21.9,1); f('impact-deep-hard',21.92,.8); f('boom-hit-strong',22.75,.9)
[f('swish-hard',22.9+i*.31,.45,1+.1*(i%3)) for i in range(11)]; [f('impact-medium-hard',23.05+i*.31,.5,1+.15*(i%3)) for i in range(11)]
for t in(26.85,27.3,27.75,28.5,29.0,30.0): f('whoosh-medium-hard',t+.3,.55)
for t in(27.6,28.3,29.3,30.4): f('cinematic-metal-big',t,.45,1.3,cut=.8); f('impact-heavy-hard',t,.8)
[f('foley-glass-touch',26.7+i*.5,.3,1.2) for i in range(9)]
f('digital-power-up',31.7,.6); f('bass-rumble-long',32,.7,cut=3.8); f('riser-4s-strong',35.9,.4)
f('whoosh-slow-hard',36.6,.7); f('whoosh-slow-hard',37.2,.7); f('cinematic-thunder-big',40.05,1,.75); f('impact-deep-hard',40.05,1); f('shimmer-long-bright',41.6,.6); f('digital-breach',42.3,.35,cut=.4)
f('shimmer-medium-soft',43.6,.4); f('pop-medium-in',45.5,.4); f('pop-medium-in',49.5,.4); f('impact-deep-soft',52.9,.6)
x=T(1.7); M.x[int(52.4*SR):int(52.4*SR)+len(x)]+=fade(lp(np.sign(np.sin(2*np.pi*(190*x+2*np.sin(9*x)))),1500),.3,.4)*.12*(.6+.4*np.sin(5*x))
f('pop-large-out',53.22,.8); f('pop-large-out',53.36,.8,1.15)
[f('digital-blip-clear',54.8+i*.55*(1-.03*i),.6,1.1) for i in range(10)]; f('foley-wood-slide',56.7,.8); f('impact-heavy-hard',56.9,.6); f('whoosh-medium-hard',57.2,.9); f('whoosh-slow-hard',58.3,.8)
f('impact-medium-hard',61.35,.7); f('time-timer',61.6,.4,cut=.9); f('digital-denied',61.6,.7); f('mechanical-switch-heavy',62.35,1.2); f('boom-hit-strong',62.4,.9); f('cinematic-drum-massive',62.95,.8); f('props-tape',63.1,.7)
M.save(sys.argv[1],sys.argv[2])
