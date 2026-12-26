"""Монтаж скиллдеріне арналған дайын дыбыстар (sfx/sounds, CC0).
swap() синтезделген эффектіні файлдағы дыбыспен ауыстырады: дауыс деңгейі (peak) мен
соққы сәті бұрынғыдай қалады. Файл табылмаса — ескі синтезделген дыбыс қолданылады.
Дыбысты ауыстыру үшін төмендегі KINDS тізімін өзгерту жеткілікті."""
import json, os, wave

ROOT = os.path.dirname(os.path.abspath(__file__))
KINDS = {
    "pop": ["pop-medium-in", "pop-small-in", "pop-small-bubble"],
    "tick": ["click-tap-soft"],
    "whoosh": ["whoosh-medium-soft", "whoosh-fast-soft"],
    "soft": ["whoosh-fast-medium"],
    "boom": ["impact-deep-soft"],
    "impact": ["impact-deep-firm"],
    "blip": ["digital-blip-clear"],
    "glitch": ["digital-glitch-subtle"],
    "key": ["keyboard-letter-soft"],
}
_cache, _turn = {}, {}


def _load(name):
    import numpy as np
    if name not in _cache:
        with open(os.path.join(ROOT, "sounds.json"), encoding="utf-8") as f:
            meta = {s["id"]: s for s in json.load(f)["sounds"]}[name]
        with wave.open(os.path.join(ROOT, meta["file"]), "rb") as w:
            ch, width, sr = w.getnchannels(), w.getsampwidth(), w.getframerate()
            raw = np.frombuffer(w.readframes(w.getnframes()), np.uint8)
        if width != 3 or sr != 48000:
            raise ValueError("24-bit 48 kHz WAV керек: " + name)
        b = raw.reshape(-1, 3).astype(np.int32)
        v = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16)
        v = np.where(v >= 1 << 23, v - (1 << 24), v)
        x = (v / float(1 << 23)).reshape(-1, ch).mean(axis=1).astype(np.float32)
        _cache[name] = (x, int(meta["sync"]["at"] * sr))
    return _cache[name]


def swap(kind, synth):
    """(дыбыс, ығысу_сэмпл) қайтарады. Ығысуды бастапқы орынға қосу керек."""
    import numpy as np
    try:
        names = KINDS[kind]
        n = _turn.get(kind, 0)
        x, sync = _load(names[n % len(names)])
        _turn[kind] = n + 1
        level = np.convolve(np.abs(synth), np.ones(480) / 480, "same")
        gain = float(np.max(np.abs(synth))) / (float(np.max(np.abs(x))) + 1e-9)
        return (x * gain).astype(np.float32), int(np.argmax(level)) - sync
    except Exception as e:
        print("ЕСКЕРТУ: sfx/%s қолданылмады (%s)" % (kind, e))
        return synth, 0


def extra(out, events, ref):
    """Мағынаға қарай таңдалған дыбыстарды қосады.
    events: [{"id": "celebration-...", "t": 12.4, "vol": 1.0}], t — дыбыстың соққы сәті (секунд)."""
    import numpy as np
    for e in events or []:
        try:
            x, sync = _load(e["id"])
            x = x * (ref * float(e.get("vol", 1.0)) / (float(np.max(np.abs(x))) + 1e-9))
            i = int(float(e["t"]) * 48000) - sync
            if i < 0:
                x, i = x[-i:], 0
            m = max(0, min(len(x), len(out) - i))
            out[i:i + m] += x[:m]
        except Exception as err:
            print("ЕСКЕРТУ: дыбыс қосылмады %s (%s)" % (e, err))
