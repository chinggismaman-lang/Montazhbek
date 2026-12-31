#!/usr/bin/env python3
"""ElevenLabs дауысы: бүкіл мәтін бір демде оқылады (үн біркелкі болсын), сөздердің нақты уақыты API-ден алынады.
   python3 eleven.py Мәтін/<аты>.json [--again]   -> .matin/<аты>/voice.wav + timeline.json
   Кілт ортаның Network secrets бөлімінде (xi-api-key), мұнда жазылмайды. Дайын дауыс қайта сатып алынбайды (--again болмаса)."""
import sys, json, os, base64, subprocess, urllib.request, urllib.error
plan = sys.argv[1]; P = json.load(open(plan, encoding="utf-8")); V = P["voice"]; D = os.path.join(".matin", P["name"]); os.makedirs(D, exist_ok=True)
T = [s["text"].replace("*", "") for s in P["scenes"]]; full = "\n\n".join(T); raw = os.path.join("Мәтін", P["name"], "dauys.json")
os.makedirs(os.path.dirname(raw), exist_ok=True); old = json.load(open(raw)) if os.path.exists(raw) else {}
key = [full, V["voice_id"], V.get("model", "eleven_v3")]
if old.get("key") != key or "--again" in sys.argv:
    b = json.dumps({"text": full, "model_id": V.get("model", "eleven_v3"), "voice_settings": {"stability": V.get("stability", .5), "similarity_boost": V.get("similarity", .75)}}).encode()
    q = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_128" % V["voice_id"], b, {"Content-Type": "application/json"})
    try: r = json.load(urllib.request.urlopen(q, timeout=170))
    except urllib.error.HTTPError as e: sys.exit("ElevenLabs қатесі %d: %s" % (e.code, e.read().decode()[:400]))
    old = {"key": key, "audio": r["audio_base64"], "al": r["alignment"]}; json.dump(old, open(raw, "w"), ensure_ascii=False)
mp = os.path.join(D, "v.mp3"); open(mp, "wb").write(base64.b64decode(old["audio"])); L = .2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp, "-af", "adelay=%d:all=1,apad=pad_dur=0.4" % (L * 1000), "-ac", "1", "-ar", "48000", os.path.join(D, "voice.wav")], check=True)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(D, "voice.wav")]))
A = old["al"]; C = "".join(A["characters"]); assert C == full, "таңбалар сәйкес емес"; S = []; p = 0
for i, t in enumerate(T):
    W = []; k = p
    for w in t.split():
        a = C.index(w, k); b = a + len(w); k = b
        if any(c.isalnum() for c in w): W.append({"w": w, "a": False, "s": round(A["character_start_times_seconds"][a] + L, 3), "e": round(A["character_end_times_seconds"][b - 1] + L, 3)})
        elif W: W[-1]["w"] += " " + w
    p = k; S.append({"i": i, "s": W[0]["s"], "speech_e": W[-1]["e"], "e": W[-1]["e"], "words": W})
json.dump({"dur": round(dur, 2), "scenes": S}, open(os.path.join(D, "timeline.json"), "w"), ensure_ascii=False)
print("дауыс: %.1f с, %d таңба" % (dur, len(full)))
for s, t in zip(S, T): print("%5.1f–%5.1f %s" % (s["s"], s["e"], t))
