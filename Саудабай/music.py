#!/usr/bin/env python3
"""«Саудабай» сериясының төл әуені (толық синтез, авторлық құқық мәселесі жоқ).
   python3 music.py OUT.wav [--sec 30] [--mood dukan|asygys|quanysh|sagat|estelik]"""
import argparse, wave
import numpy as np
SR = 44100
MOODS = {  # bpm, тональдік ығысу, перкуссия, қорапша әуені, соңғы жарық бөлік
    "dukan":   dict(bpm=84,  tr=0,  perc=.55, box=.5),
    "asygys":  dict(bpm=116, tr=2,  perc=1.0, box=.35),
    "quanysh": dict(bpm=100, tr=5,  perc=.8,  box=.7),
    "sagat":   dict(bpm=90,  tr=-2, perc=.9,  box=.4),
    "estelik": dict(bpm=70,  tr=3,  perc=.15, box=.9),
}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
rng = np.random.default_rng(7)

def pluck(m, dur, bright=.55, damp=.996):           # домбыраға ұқсас шертпе (Карплус–Стронг)
    n = int(dur * SR); p = max(2, int(round(SR / hz(m) - .5)))
    b = rng.uniform(-1, 1, p)
    for _ in range(int((1 - bright) * 6)): b = (b + np.roll(b, 1)) / 2
    b -= b.mean(); out = np.empty(n + p); i = 0
    while i < n:
        out[i:i + p] = b[:min(p, len(out) - i)]; b = damp * .5 * (b + np.roll(b, 1)); i += p
    x = out[:n]; x[-400:] *= np.linspace(1, 0, 400)
    return x / (np.abs(x).max() + 1e-9)

def bell(m, dur=1.6):                                # музыкалық қорапша
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    return (np.sin(2*np.pi*f*t)*np.exp(-3.2*t) + .35*np.sin(2*np.pi*f*3.01*t)*np.exp(-8*t)) * np.minimum(1, t/.003)

def bass(m, dur):
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    return (np.sin(2*np.pi*f*t) + .3*np.sin(4*np.pi*f*t)) * np.exp(-1.8*t/dur) * np.minimum(1, t/.01) * np.minimum(1, (dur-t)/.03)

def pad(ms, dur):
    t = np.arange(int(dur * SR)) / SR; x = 0
    for m in ms:
        for d in (-.06, .06): x = x + np.sin(2*np.pi*hz(m+d)*t) + .25*np.sin(4*np.pi*hz(m+d)*t)
    return x / (2*len(ms)) * np.minimum(1, t/.8) * np.minimum(1, (dur-t)/.8)

def tick(hi):
    n = int(.03*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*(2600 if hi else 1900)*t) + .4*rng.uniform(-1,1,n)) * np.exp(-t*220)

def make(sec, mood):
    o = MOODS[mood]; q = 60 / o["bpm"]; N = int(sec*SR); L = np.zeros(N + 4*SR); R = L.copy()
    def put(x, t, g, pan=0.):
        i = max(0, int(t*SR))
        if i >= N: return
        x = x[:len(L)-i]; L[i:i+len(x)] += x*g*np.sqrt(.5*(1-pan)); R[i:i+len(x)] += x*g*np.sqrt(.5*(1+pan))
    # Dm – Bb – Gm – A; басты мотив әр бөлімде қайталанады
    ch = [(38,[62,65,69]), (34,[62,65,70]), (31,[62,67,70]), (33,[61,64,69])]
    motif = [[(0,74),(.75,72),(1,74),(2,69),(3,65)], [(0,70),(.75,69),(1,70),(2,65),(3,62)],
             [(0,67),(.5,69),(1,70),(2,74),(3,70)],  [(0,69),(1,73),(2,76),(3,73)]]
    bar = 0; t = 0.
    while t < sec:
        c = bar % 4; root, tri = ch[c]; tr = o["tr"]
        put(bass(root+tr, q*1.9), t, .55); put(bass(root+tr+7, q*1.5), t+2*q, .35)
        put(pad([m+tr for m in tri], q*4.3), t, .13)
        arp = [root+24, root+12+7, tri[1]-0, root+12+7, tri[2], root+12+7, tri[1], root+12+7]
        for k, m in enumerate(arp):                  # домбыра қағысы
            g = .3 if k % 2 == 0 else .17
            put(pluck(m+tr, .9), t+k*q/2+rng.normal(0,.004), g, -.3)
        if bar >= 2:
            for b, m in motif[c]:
                put(bell(m+12+tr), t+b*q, .2*o["box"], .35)
                if (bar//4) % 2: put(pluck(m+tr, 1.1, .75), t+b*q, .3, .1)
        for b in range(4): put(tick(b % 2 == 0), t+b*q, .07*o["perc"], .5 if b % 2 else -.5)
        if o["perc"] > .5:
            n = int(.12*SR); tt = np.arange(n)/SR; k = np.sin(2*np.pi*(58*tt+3*(1-np.exp(-tt*40))))*np.exp(-tt*28)
            put(k, t, .4*o["perc"]); put(k, t+2.5*q, .25*o["perc"])
        t += 4*q; bar += 1
    X = np.stack([L[:N], R[:N]], 1)
    for d, g in ((.031,.22),(.047,.18),(.073,.14),(.113,.1),(.171,.07)):   # бөлме жаңғырығы
        s = int(d*SR); X[s:, 0] += g*X[:-s, 1]; X[s:, 1] += g*X[:-s, 0]
    X *= .8/np.abs(X).max(); f = int(min(1.5, sec/6)*SR); X[-f:] *= np.linspace(1,0,f)[:,None]
    return X

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--sec", type=float, default=30); a.add_argument("--mood", default="dukan", choices=MOODS)
    a = a.parse_args(); X = make(a.sec, a.mood)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X*32767).astype("<i2").tobytes())
