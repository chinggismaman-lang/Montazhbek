"""Диктор: әр сөйлем бөлек оқылады -> .matin/31/voice.wav және words.js (әр сөздің уақыты)."""
import json, os, sys, wave
import numpy as np
from scipy.signal import resample_poly
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT + "/.claude/skills/matin-video/scripts")
import matin as m
OUT, SR = ROOT + "/.matin/31/", 48000
import re
# (сахна, басталуы, ұзақтығы, мәтін). {экранда|айтылуы}
L = [
 (1, .12, 10.35, "Жаңа жылға екі-ақ күн қалды. Айнала түгел абыр-сабыр: үш есе қымбат такси, кешіккен жеткізу, бөліп төлеу, жұмыстағы соңғы есептер. Біреу тау мен шетелді, біреу қарашаңырақ пен өз асүйін қамдап әлек."),
 (2, 11.4, 4.75, "Бір сәт тоқтап ойланайықшы: біз {31|отыз бірінші} желтоқсанды неге сонша жанұшыра күтеміз?"),
 (3, 16.4, 11.4, "Себебі миымыз «таза парақ» іздейді. Жыл бойғы шаршауды, орындалмаған уәделер мен ішкі күйзелісті түнгі он екіде артта қалдырып, ертең жаңа өмір бастаймын деген иллюзияға сенеміз."),
 (4, 28.1, 5.7, "Оған балалық шақтан қалған ғажайып күту әдеті мен лентадағы «мінсіз қорытынды» қысымы қосылады."),
 (5, 35.3, 12.9, "Бірақ {31-іне|отыз біріне} бола қатты даурығудың қажеті жоқ. Сағат {00:00-де|нөл-нөлде} сиқырлы түйме басылмайды — одан кейін де кәдімгі өмір бар. Бір түннің «мінсіз» өтуі үшін жүйкеңді жұқартып, қарызға кірудің еш мәні жоқ."),
 (6, 48.9, 10.4, "Жалған жарысты тоқтатып, терең тыныс ал. {2027-ге|Екі мың жиырма жетіге} титықтап емес, сабырмен әрі жақындарыңды шынайы сезініп кір. Өмір {31-імен|отыз бірімен} бітпейді, ол дәл қазір өтіп жатыр."),
]
from concurrent.futures import ProcessPoolExecutor
def one(i):
    sc, t0, want, raw = L[i]
    say = re.sub(r"\{(.+?)\|(.+?)\}", r"\2", raw); p = OUT + "s%02d.wav" % i; sp = 1.1; best = None
    for _ in range(6):   # жылдамдықты сахна ұзақтығына келтіру
        m.tts_piper(say, p, 4, sp)
        w = wave.open(p); sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.
        k = np.where(abs(a) > .012)[0]; a = a[max(0, k[0] - 200):k[-1] + 900]; d = len(a) / sr
        if best is None or abs(d - want) < abs(best[2] - want): best = (a, sp, d)
        if abs(d - want) < .15: break
        sp *= d / want
    a, sp, dur = best
    with wave.open(p, "wb") as o:
        o.setparams((1, 2, sr, 0, "NONE", "")); o.writeframes((a * 32767).astype("<i2").tobytes())
    spoken = [{"w": x, "a": False} for x in say.split()]
    tm = [dict(x) for x in m.word_times(spoken, p, dur)]
    for j in range(1, len(tm)):   # Whisper бір уақыт берген сөздерді тарату
        if tm[j]["s"] <= tm[j - 1]["s"] + .04:
            n = next((q for q in range(j + 1, len(tm)) if tm[q]["s"] > tm[j - 1]["s"] + .1), None)
            e = tm[n]["s"] if n else dur
            tm[j]["s"] = tm[j - 1]["s"] + (e - tm[j - 1]["s"]) / ((n or len(tm)) - j + 1)
            tm[j - 1]["e"] = min(tm[j - 1]["e"], tm[j]["s"]); tm[j]["e"] = max(tm[j]["e"], tm[j]["s"] + .1)
    return i, a, sr, dur, sp, tm
mix = np.zeros(60 * SR); words = []
if __name__ == "__main__":
  with ProcessPoolExecutor(3) as ex: res = list(ex.map(one, range(len(L))))
  for i, a, sr, dur, sp, tm in res:
    sc, t0, want, raw = L[i]
    y = resample_poly(a, SR, sr); y *= .1 / np.sqrt((y ** 2).mean())
    q0 = int(t0 * SR); y = y[:len(mix) - q0]; mix[q0:q0 + len(y)] += y
    j = 0; l = i * 100
    for g in re.findall(r"\{.+?\}\S*|\S+", raw):
        q = re.match(r"\{(.+?)\|(.+?)\}(\S*)", g)
        d, n = (q[1] + q[3], len(q[2].split())) if q else (g, 1)
        words.append({"w": d, "s": round(t0 + tm[j]["s"], 3), "e": round(t0 + tm[j + n - 1]["e"], 3), "sc": sc, "l": l}); j += n
        if re.search(r"[.?!]$", d): l += 1
    print(sc, "speed %.2f" % sp, t0, round(t0 + dur, 2), " ".join("%s@%.2f" % (x["w"], x["s"]) for x in words if x["sc"] == sc), flush=True)
  mix = np.clip(mix * .9 / max(.9, abs(mix).max()), -1, 1)
  with wave.open(OUT + "voice.wav", "wb") as o:
      o.setparams((1, 2, SR, 0, "NONE", "")); o.writeframes((mix * 32767).astype("<i2").tobytes())
  json.dump(words, open(os.path.dirname(os.path.abspath(__file__)) + "/words.json", "w"), ensure_ascii=False, indent=0)
  open(os.path.dirname(os.path.abspath(__file__)) + "/words.js", "w").write("const WORDS=" + json.dumps(words, ensure_ascii=False))
