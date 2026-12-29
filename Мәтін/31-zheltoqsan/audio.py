"""Музыка + эффектілер + диктор -> .matin/31/mix.wav. Бәрі синтезделген немесе sfx/ (CC0)."""
import json, os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(H + "/../..")
sys.path.insert(0, ROOT + "/sfx"); import kit
SR = 48000; N = 60 * SR; rng = np.random.default_rng(31)
W = json.load(open(H + "/words.json"))
def at(k, sc): return next(w["s"] for w in W if w["sc"] == sc and w["w"].lower().strip("«»").startswith(k))
def T(d): return np.arange(int(d * SR)) / SR
def filt(x, f, kind="lowpass", n=2): return sosfilt(butter(n, f, kind, fs=SR, output="sos"), x)
def put(b, x, t, v=1.):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += x * v
def ir(d, fc):
    t = T(d); return filt(rng.standard_normal(len(t)) * np.exp(-t * 5 / d), fc) / np.sqrt(SR * d / 10)
def verb(x, d=1.8, fc=4000, wet=.3): return x + wet * fftconvolve(x, ir(d, fc))[:len(x)]
def fx(b, name, t, pk):
    x, s = kit._load(name); put(b, x * pk / abs(x).max(), t - s / SR)
def fade(x, a, r):
    x = x.copy(); n = int(a * SR); m = int(r * SR)
    if n: x[:n] *= np.linspace(0, 1, n)
    if m: x[-m:] *= np.linspace(1, 0, m)
    return x
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
music = np.zeros(N); sfx = np.zeros(N)
# --- 1: 135 BPM
B = 60 / 135; L = 11.0; b = np.zeros(int(L * SR) + SR)
def kick(v=1): t = T(.28); return v * np.sin(2 * np.pi * (48 * t + 5.5 * (1 - np.exp(-t * 32)))) * np.exp(-t * 11)
def hat(d=.05): t = T(d); return filt(rng.standard_normal(len(t)), 7000, "highpass") * np.exp(-t * 5 / d)
def clap(): t = T(.18); return filt(rng.standard_normal(len(t)), [900, 5000], "bandpass") * np.exp(-t * 26)
def perc(f): t = T(.09); return np.sin(2 * np.pi * f * t * (1 + .3 * np.exp(-t * 60))) * np.exp(-t * 45)
def bass(m, d): t = T(d); return fade(filt(np.sign(np.sin(2 * np.pi * hz(m) * t)) * .5 + np.sin(2 * np.pi * hz(m) * t), 420), .004, .03)
for k in range(int(L / B) + 1):
    put(b, kick(), k * B, .62)
    if k % 2: put(b, clap(), k * B, .28)
    for q in range(4): put(b, hat(.03 if q != 2 else .07), (k + q / 4) * B, [.10, .06, .17, .08][q])
    for q in (0.5, .75): put(b, bass([33, 33, 36, 31][(k // 4) % 4], B * .23), (k + q) * B, .26)
    for q, f in ((.25, 720), (.75, 980), (1.5, 1240)) if k % 2 == 0 else (): put(b, perc(f), (k + q) * B, .16)
a0, a1 = 10.5, 10.95   # tape stop
n = int((a1 - a0) * SR); u = np.linspace(0, 1, n); pos = a0 * SR + np.cumsum((1 - u) ** 1.4)
stop = np.interp(pos, np.arange(len(b)), b) * (1 - u ** 4)
i0 = int(a0 * SR); music[:i0] += b[:i0]; music[i0:i0 + n] += stop
# эффектілер
q = [at("үш", 1), at("кешіккен", 1), at("бөліп", 1), at("жұмыстағы", 1), at("біреу", 1)]
fx(sfx, "impact-deep-firm", .1, .5)
for x in q[:4]: fx(sfx, "swish-medium", x + .02, .16)
def horn(d):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * t) / h for f in (415, 523) for h in (1, 2, 3, 4, 5)); return fade(filt(x, 2600), .01, .04) * .2
put(sfx, horn(.12), q[0] + .08, .55); put(sfx, horn(.3), q[0] + .27, .55)
for k in (.08, .24): put(sfx, fade(np.sin(2 * np.pi * 2100 * T(.08)), .003, .01), q[1] + k, .17)
fx(sfx, "money-register", q[2] + .1, .38)
fx(sfx, "keyboard-typing-quick-medium", q[3] + .05, .32)
fx(sfx, "whoosh-medium-medium", q[4] + .1, .28)
def clink(f): t = T(.5); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 14), (2.76, .6, 20), (5.4, .35, 30)))
ow = at("асүйін", 1)
for k, f, v in ((0, 2300, .09), (.09, 2950, .07), (.2, 2050, .09), (.42, 3200, .06), (.5, 2500, .08)): put(sfx, clink(f), ow + k, v)
# --- 2-3: сағат тықылы, pad
def tick(f): t = T(.35); return filt(np.sin(2 * np.pi * f * t) * np.exp(-t * 17) + .8 * rng.standard_normal(len(t)) * np.exp(-t * 220), 900)
tk = np.zeros(N)
for k in range(17): put(tk, tick(74 if k % 2 == 0 else 62), 11.4 + k, .62 * (1 if k < 16 else .5))
music += verb(tk, 1.2, 900, .35)
def pad(ms, d):
    t = T(d); x = np.zeros(len(t))
    for m in ms:
        for det in (-.06, 0, .07): x += np.sin(2 * np.pi * hz(m + det) * t + rng.random() * 6) + .25 * np.sin(4 * np.pi * hz(m + det) * t)
    return fade(x / len(ms) / 3, 1.2, 1.4)
pd = np.zeros(N)
for t0, ms in ((16, (45, 52, 57, 60, 64)), (19.6, (41, 48, 57, 60, 65)), (23.2, (38, 50, 57, 62, 65))): put(pd, pad(ms, 5), t0, .21)
music += verb(pd, 2.5, 2500, .5)
fx(sfx, "transform-morph", at("миымыз", 3) - .05, .14)
fx(sfx, "props-page-turn", at("таза", 3), .42)
for k in ("шаршауды", "уәделер", "күйзелісті"): fx(sfx, "impact-heavy-soft", at(k, 3), .4)
def bell(f, d=4): t = T(d); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((.5, .6, .9), (1, 1, 1.2), (1.19, .5, 1.6), (1.5, .3, 2), (2, .5, 2.4)))
ch = np.zeros(N)
for k in (0, 1.9): put(ch, bell(392), at("түнгі", 3) + .3 + k, .17 * (1 - k * .15))
c = verb(filt(ch, 900), 3, 1200, .9); c[int(28 * SR):] *= np.exp(-np.arange(N - int(28 * SR)) / SR * 5); sfx += c
# --- 4
def mbox(m): t = T(1.6); f = hz(m); return np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) + .3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 11)
mb = np.zeros(N)
for k, m in enumerate((84, 88, 91, 96, 95, 91, 88, 91, 93, 88, 84, 86, 88)): put(mb, mbox(m), 28.05 + k * .27, .15)
mb *= np.interp(np.arange(N) / SR, (30.8, 32.2), (1, 0)); music += verb(mb, 2, 6000, .35)
sq = at("лентадағы", 4)
t = sq - .1
gap = .5
while t < 35.75: fx(sfx, "swipe-fast-soft", t, .3); t += gap; gap = max(.15, gap * .86)
for k, nm in enumerate(("notification-message-in-soft", "pop-small-in", "notification-message-in-clear", "phone-vibrate-hand", "pop-medium-bubble", "notification-message-in-soft", "pop-small-in", "notification-message-in-clear", "pop-medium-bubble")): fx(sfx, nm, sq + .35 + k * .43, .24 + .015 * k)
d = 36 - sq; t = T(d); r = (t / d); ph = np.cumsum(90 * 2 ** (r * 3)) / SR
noise = rng.standard_normal(len(t)); bn = filt(noise, 900) * (1 - r) + filt(noise, [1500, 7000], "bandpass") * r
put(music, 2.1 * r ** 1.8 * (.10 * np.sin(2 * np.pi * ph) + .07 * np.sin(2 * np.pi * ph * 1.5) + .16 * bn), sq, 1)
ci = int(36 * SR); g = int(.004 * SR)
for x in (music, sfx): x[ci - g:ci] *= np.linspace(1, 0, g); x[ci:] = 0   # шерту бәрін өшіреді
fx(sfx, "click-button-firm", 36.0, .6); fx(sfx, "mechanical-switch-light", 36.01, .4)
# --- 5-6: пианино, 80 BPM
def piano(m, d, v=1):
    t = T(d + .5); f = hz(m); x = np.zeros(len(t))
    for h in range(1, 9):
        fh = f * h * np.sqrt(1 + .0004 * h * h)
        if fh < 9000: x += np.sin(2 * np.pi * fh * t + h) * np.exp(-t * (.7 + .45 * h) * (f / 260) ** .4) / h ** 1.7
    x += filt(rng.standard_normal(len(t)), 1200) * np.exp(-t * 90) * .10
    return fade(x, .003, .45) * v
pn = np.zeros(N); dr = np.zeros(N); b8 = .75; t0 = 36.3
CH = [(41, 57, 60, 64), (36, 55, 60, 64), (38, 57, 60, 65), (43, 55, 59, 62)]
MEL = [(76, 0, 1.5), (72, 1.5, .5), (74, 2, 1), (72, 3, 1), (67, 0, 1.5), (72, 2, 2), (77, 0, 1), (76, 1, 1), (72, 2, 2), (74, 0, 2), (71, 2, 2)]
bars = [MEL[0:4], MEL[4:6], MEL[6:9], MEL[9:11]]
for bar in range(7):
    s = t0 + bar * 4 * b8; c = CH[bar % 4]
    put(pn, piano(c[0], 3), s, .30)
    for k, m in enumerate((c[1], c[2], c[3], c[2], c[1], c[2], c[3], c[2])): put(pn, piano(m, .9), s + k * b8 / 2 + rng.uniform(0, .012), .13)
    for m, o, l in bars[bar % 4]: put(pn, piano(m, l * b8 + .6), s + o * b8, .17)
    if s < 48:
        for k in range(4):
            if s + k * b8 > 48.6: break
            put(dr, filt(kick(), 500) if k % 2 == 0 else filt(clap(), 2600), s + k * b8, .30 if k % 2 == 0 else .15)
            for o in (0, .54): put(dr, filt(hat(.05), 9000), s + (k + o) * b8, .035)
fin = t0 + 7 * 4 * b8   # 57.3: соңғы жылы аккорд (до мажор)
for k, m in enumerate((36, 48, 55, 60, 64, 67, 72)): put(pn, piano(m, 3.2), fin + k * .05, .22)
music += verb(filt(pn, 5000), 2.2, 3500, .35) + dr
fx(sfx, "swipe-slow-soft", at("еш", 5) + .2, .2); fx(sfx, "whoosh-slow-soft", at("еш", 5) + .5, .2)
def breath(d, lo, hi):
    t = T(d); x = rng.standard_normal(len(t)); r = t / d; w = np.sin(np.pi * r) ** 1.5
    return (filt(x, [lo, lo * 3], "bandpass") * (1 - r) + filt(x, [hi, hi * 3], "bandpass") * r) * w
put(sfx, breath(1.9, 500, 1100), 49.1, .16); put(sfx, breath(2.0, 900, 350), 51.1, .17)
fx(sfx, "shimmer-medium-soft", at("сабырмен", 6) - .3, .10)
# --- араластыру: дауыс кезінде музыка бәсеңдейді
w = wave.open(ROOT + "/.matin/31/voice.wav"); vo = np.frombuffer(w.readframes(N), np.int16)[:N] / 32768.; vo = np.pad(vo, (0, N - len(vo)))
vo = filt(vo, 80, "highpass"); 
env = filt(abs(vo), 3); env = np.clip(env / .05, 0, 1); duck = 1 - .5 * env
fo = np.interp(np.arange(N) / SR, (58.4, 59.95), (1, 0))
mt = (music * .62 * duck + sfx * .8 * (1 - .25 * env)) * fo
for n_, x in (("voice", vo), ("bed", mt), ("mix", vo * 1.5 + mt)):
    m = abs(x).max(); x = x / max(1, m / .97) if n_ != "mix" else np.tanh(x * 1.1)
    if n_ != "voice":
        with wave.open(ROOT + "/.matin/31/%s.wav" % n_, "wb") as o: o.setparams((1, 2, SR, 0, "NONE", "")); o.writeframes((x * 32000).astype("<i2").tobytes())
rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
for a, z in ((0, 10.5), (10.98, 11.35), (11.4, 16.2), (16.4, 27.7), (28, 31), (31, 34), (34, 36), (36.03, 36.28), (36.3, 48), (49, 57), (57.5, 59.5), (59.9, 60)):
    s = slice(int(a * SR), int(z * SR)); print("%5.1f-%5.1f дауыс %6.1f фон %6.1f дБ" % (a, z, rms(vo[s] * 1.5), rms(mt[s])))
