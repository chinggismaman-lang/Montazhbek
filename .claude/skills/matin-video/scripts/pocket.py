"""Табиғи қазақша дикторлар (видеокартасыз). Өз ортасында (~/.cache/pocket-kz/venv) жұмыс істейді.
  F1 F2 F3 M1 M2 — Tynda-TTS-kk (CC BY 4.0, KazakhTTS2 деректері): коммерциялық видеоға болады, баяу.
  female male    — Pocket TTS KZ (TilLabs): 6 эмоция, жылдам. Авторлары KazEmoTTS дерегінің коммерциялық
                   құқығы нақтыланбаған дейді — жарнама/сату видеосына ҚОЛДАНБА.
matin.py шақырады; қолмен орнату: python3 pocket.py setup"""
import json, os, re, subprocess, sys

DIR = os.path.expanduser("~/.cache/pocket-kz")
PY = DIR + "/venv/bin/python"
HF = "https://huggingface.co/%s/resolve/%s/"
SRC = {  # тексерілген нұсқаларға бекітілген
    "model": (HF % ("TilLabs/pocket-tts-kz", "4610c0ced2b89480e27d2cadb0281f4e61c8b2c9"),
              ["pocket_tts_kz.py", "config.yaml", "tokenizer.json", "model_int8.safetensors", "LICENSE", "LICENSE-CODE", "NOTICE"]),
    "tynda": (HF % ("baisalovar/Tynda-TTS-kk", "719445afe8bf6ed600fe85dc3f5e76cb1d34cd3f"),
              ["README.md", "tynda_tts_kk.yaml", "tokenizer.json", "model.safetensors"] + ["voices/%s.wav" % v for v in ("F1", "F2", "F3", "M1", "M2")]),
}
PKG = ["pocket-tts @ git+https://github.com/kyutai-labs/pocket-tts@796abfa0037a4172e9334566b3cfbf6df8eec240",
       "tokenizers==0.22.2", "soundfile", "pyyaml"]
TYNDA, EMO = ["F1", "F2", "F3", "M1", "M2"], ["female", "male"]
EMOTIONS = ["neutral", "happy", "sad", "angry", "fear", "surprise"]


def kind(voice):
    if voice in TYNDA: return "tynda"
    if voice in EMO: return "model"
    raise ValueError("белгісіз дауыс: %s (бар: %s)" % (voice, ", ".join(TYNDA + EMO)))


def setup(which=("tynda", "model")):
    import urllib.request
    for k in which:
        url, files = SRC[k]
        for f in files:
            p = os.path.join(DIR, k, f)
            if not os.path.exists(p):
                os.makedirs(os.path.dirname(p), exist_ok=True)
                urllib.request.urlretrieve(url + f, p + ".part")
                os.replace(p + ".part", p)
    ok = os.path.exists(PY) and subprocess.run([PY, "-c", "import pocket_tts, soundfile, yaml, tokenizers as t; assert t.__version__ < '1'"], capture_output=True).returncode == 0
    if not ok:
        print("Дикторлар орнатылуда (1-2 мин, бір рет)...", flush=True)
        if not os.path.exists(PY):
            subprocess.run([sys.executable, "-m", "venv", DIR + "/venv"], check=True)
        subprocess.run([PY, "-m", "pip", "install", "-q"] + PKG, check=True)


def speak(jobs, threads=None):
    """jobs: [{"text","out","voice","emotion","speed"}] — әр модель бір рет қана жүктеледі."""
    setup(sorted({kind(j.get("voice") or "F1") for j in jobs}))
    r = subprocess.run([PY, os.path.abspath(__file__), "_work", str(threads or min(4, os.cpu_count() or 2))],
                       input=json.dumps(jobs), text=True, capture_output=True)
    if r.returncode:
        raise RuntimeError("диктор қатесі:\n" + r.stderr[-1500:])


def _work(threads):
    jobs = json.load(sys.stdin)
    sys.path.insert(0, DIR + "/model")
    import soundfile as sf
    import torch
    cache = {}
    for j in jobs:
        v = j.get("voice") or "F1"
        text = re.sub(r"\s+[—–-]\s+", ", ", j["text"])
        if kind(v) == "model":
            if "emo" not in cache:
                from pocket_tts_kz import PocketTTSKz
                cache["emo"] = PocketTTSKz(path=DIR + "/model", threads=threads)
            a, sr = cache["emo"].generate(text, j.get("emotion") or "neutral", v), cache["emo"].sample_rate
        else:
            if "tynda" not in cache:
                import tempfile, yaml
                from pocket_tts import TTSModel
                d = DIR + "/tynda/"
                c = yaml.safe_load(open(d + "tynda_tts_kk.yaml", encoding="utf-8"))
                c["weights_path"] = d + "model.safetensors"
                c["flow_lm"]["lookup_table"]["tokenizer_path"] = d + "tokenizer.json"
                with tempfile.TemporaryDirectory() as t:
                    open(t + "/c.yaml", "w", encoding="utf-8").write(yaml.safe_dump(c, allow_unicode=True))
                    cache["tynda"] = TTSModel.load_model(config=t + "/c.yaml", temp=0.3)
                torch.set_num_threads(threads)
            m = cache["tynda"]
            if v not in cache:
                cache[v] = m.get_state_for_audio_prompt(DIR + "/tynda/voices/%s.wav" % v)
            text = re.sub(r"\[\w+\]", "", text).replace("«", "").replace("»", "").lower().strip()  # модель кіші әріппен үйренген
            a, sr = m.generate_audio(cache[v], text), m.sample_rate
        a, sp = a.numpy(), float(j.get("speed") or 1)
        if abs(sp - 1) < .01:
            sf.write(j["out"], a, sr, subtype="PCM_16")
        else:  # модельде жылдамдық параметрі жоқ — үн биіктігін сақтап ffmpeg-пен өзгертеміз
            tmp = j["out"] + ".raw.wav"
            sf.write(tmp, a, sr, subtype="PCM_16")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "atempo=%.3f" % sp, "-c:a", "pcm_s16le", j["out"]], check=True)
            os.remove(tmp)


if __name__ == "__main__":
    _work(int(sys.argv[2])) if sys.argv[1:2] == ["_work"] else setup()
