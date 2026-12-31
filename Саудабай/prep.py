#!/usr/bin/env python3
"""python3 prep.py 1  -> .matin/saudabai-N/data.js (сөз, субтитр, ауыз) + mix.wav (дауыс+әуен+эффект). Репо түбірінен."""
import json, os, re, subprocess, sys, wave
import numpy as np
sys.path.insert(0, "sfx"); import kit
N = sys.argv[1]; P = json.load(open(f"Мәтін/saudabai-{N}.json", encoding="utf-8")); D = f".matin/saudabai-{N}/"
TL = json.load(open(D + "timeline.json")); FPS = 30; DUR = round(TL["scenes"][-1]["speech_e"] + P.get("outro", 3.2), 2)
with wave.open(D + "voice.wav") as w: sr = w.getframerate(); v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
n = int(DUR * FPS) + 1; hop = sr // FPS; vv = np.pad(v, (0, max(0, n * hop - len(v) + hop)))
env = np.array([np.sqrt(np.mean(vv[i*hop:(i+1)*hop]**2)) for i in range(n)]); env = np.clip(env / np.percentile(env[env > .01], 85), 0, 1) ** .6
OPEN = {**dict.fromkeys("аәя", 1.), **dict.fromkeys("еэоөё", .75), **dict.fromkeys("ыіи", .5), **dict.fromkeys("ұүую", .45), **dict.fromkeys("мбп", 0.), **dict.fromkeys("вф", .12)}
RND = set("оөұүую"); h = np.zeros(n); r = np.zeros(n); words = []
for s in TL["scenes"]:
    for k, w in enumerate(s["words"]):
        w = dict(w, sc=s["i"]); w["e"] = max(w["e"], w["s"] + .12); words.append(w)
for i in range(n):
    t = (i + .5) / FPS
    c = next((w for w in reversed(words) if w["s"] - .03 <= t <= w["e"] + .04), None)
    L = re.sub(r"[^а-яёәғқңөұүһі]", "", c["w"].lower()) if c else ""
    if L:
        ch = L[int(np.clip((t - c["s"]) / (c["e"] - c["s"]), 0, .999) * len(L))]; h[i] = OPEN.get(ch, .3) * env[i]; r[i] = ch in RND
    else: h[i] = .4 * env[i] if env[i] > .25 else 0
K = np.array([.22, .56, .22]); h = np.convolve(h, K, "same"); r = np.convolve(r, np.ones(5) / 5, "same"); h[env < .08] *= .3
pages = []; cur = []
for w in words:
    if cur and (w["sc"] != cur[0]["sc"] or len(cur) >= 4 or sum(len(x["w"]) + 1 for x in cur) + len(w["w"]) > 27 or re.search(r"[.,:?—]$", cur[-1]["w"])): pages.append(cur); cur = []
    cur.append(w)
pages.append(cur)
out = [dict(s=p[0]["s"], e=min(p[-1]["e"] + .35, pages[i+1][0]["s"] if i + 1 < len(pages) else 1e9), w=[[x["w"], x["s"], x["a"]] for x in p]) for i, p in enumerate(pages)]
json_ = dict(dur=DUR, fps=FPS, scenes=[[s["s"], s["e"]] for s in TL["scenes"]], words=[[w["w"], w["s"], w["sc"]] for w in words], subs=out, h=h.round(3).tolist(), r=r.round(2).tolist())
open(D + "data.js", "w").write("window.DATA=" + json.dumps(json_, ensure_ascii=False))
# дыбыс
SR = 48000; tot = int(DUR * SR); V = v if sr == SR else np.interp(np.arange(int(len(v)*SR/sr))/SR, np.arange(len(v))/sr, v)
V = np.pad(V, (0, max(0, tot - len(V))))[:tot]; rv = np.sqrt(np.mean(V[np.abs(V) > .02]**2)); mix = np.repeat((V * .16 / rv)[:, None], 2, 1)
for m in P["music_parts"]:
    a, b = m["from"], m["to"] or DUR; f = D + f"m_{m['mood']}.wav"
    subprocess.run([sys.executable, "Саудабай/music.py", f, "--sec", str(b - a + 1), "--mood", m["mood"]], check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)[:int((b-a)*SR)].copy()
    q = int(m.get("fade", .3) * SR); x[-q:] *= np.linspace(1, 0, q)[:, None]; x[:q//2] *= np.linspace(0, 1, q//2)[:, None]
    i = int(a*SR); x = x[:tot-i]; e = np.convolve(np.abs(V[i:i+len(x)])[::48], np.ones(400)/400, "same"); d = 1 - .45*np.clip(e/.03, 0, 1); d = np.interp(np.arange(len(x)), np.arange(len(d))*48, d)
    mix[i:i+len(x)] += x * d[:, None] * m["vol"] * .16 / np.sqrt(np.mean(x**2))
S = np.zeros(tot, np.float32); kit.extra(S, P["sounds"], .34); mix += S[:, None]
mix = np.tanh(mix * 1.05); mix *= .92 / np.abs(mix).max()
with wave.open(D + "mix.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
print("ұзақтығы", DUR, "субтитр", len(out), "ең ұзын", max(len(" ".join(x[0] for x in p["w"])) for p in out))
