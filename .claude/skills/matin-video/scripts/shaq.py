"""shaq.py — коллаж стиліне арналған «ағылшын шақтары» карточкалары (art.type = "shaq…").

  shaq         {"time":0-2,"form":0-3,"en","verb","kk","n"} — уақыт осі + ағылшынша мысал + аударма + 12 ұяшық
  shaq_section {"time"}            — жаңа шақ басталуы
  shaq_three / shaq_kinds          — үш шақ / төрт түр
  shaq_grid    {"done":0|12,"stamp"} — 12 шақтың кестесі
time: 0 осы, 1 өткен, 2 келер. form: 0 Simple, 1 Continuous, 2 Perfect, 3 Perfect Continuous.
"""
import math
from PIL import Image, ImageDraw
import kollazh as K
import montazh as M

COL = [(62, 132, 62), (46, 98, 162), (206, 100, 22)]
SOFT = [(216, 230, 208), (205, 219, 232), (244, 224, 200)]
NAMES = ["ОСЫ ШАҚ", "ӨТКЕН ШАҚ", "КЕЛЕР ШАҚ"]
EN = ["Present", "Past", "Future"]
FORMS = ["Simple", "Continuous", "Perfect", "Perfect Continuous"]
MEAN = ["әдеттегі іс", "жүріп жатқан іс", "біткен іс", "біраздан бері жалғасқан іс"]
CELLS = [["I work", "I am working", "I have finished", "I have been working"],
         ["I worked", "I was working", "I had finished", "I had been working"],
         ["I will work", "I will be working", "I will have finished", "I will have been working"]]
WHITE = (246, 244, 238)


LX = 510  # төменгі бөлік: оң жақтағы Instagram батырмаларына тимейтін орталық


def fit(mk, text, px, maxw, mn=20):
    while mk(px).getlength(text) > maxw and px > mn:
        px -= 2
    return mk(px)


def rub(px):
    return K.font("Rubik", px, 700)


def smooth(draw_fn, w, h):
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(im))
    return im.resize((w, h), Image.LANCZOS)


def mark(d, form, x, y, col, w=190, many=False, flag=True):
    """Іс белгісі, (x, y) — орталығы. Координаттар 2 есе үлкен."""
    c = col + (255,)
    def wave(x0, x1):
        p = [(x0 + (x1 - x0) * i / 80, y + math.sin(i / 80 * math.pi * 6) * 22) for i in range(81)]
        d.line(p, fill=c, width=17, joint="curve")
    def flg(fx):
        d.line([(fx, y - 80), (fx, y + 48)], fill=K.INK + (255,), width=9)
        d.polygon([(fx, y - 82), (fx + 50, y - 64), (fx, y - 44)], fill=K.RED + (255,))
    if form == 0:
        for dx in ((-160, -80, 0, 80, 160) if many else (0,)):
            r = 22 if many else 32
            d.ellipse([x + dx - r, y - r, x + dx + r, y + r], fill=c)
    elif form == 1:
        wave(x - w / 2, x + w / 2)
    elif form == 2:
        d.line([(x - 85, y - 8), (x - 50, y + 30), (x + 6, y - 52)], fill=c, width=22, joint="curve")
        if flag:
            flg(x + 45)
    else:
        wave(x + 30 - w * 0.88, x + 30)
        if flag:
            flg(x + 45)


def axis(tm, form):
    w, h = 820, 190
    xs = {1: 280, 0: 820, 2: 1330}
    def f(d):
        y = 170
        ink = K.INK + (255,)
        d.line([(40, y + 62), (1590, y + 62)], fill=ink, width=8)
        d.line([(1550, y + 36), (1596, y + 62), (1550, y + 88)], fill=ink, width=8, joint="curve")
        for k, nm in ((1, "өткен"), (0, "қазір"), (2, "келер")):
            on = k == tm
            d.line([(xs[k], y + 46), (xs[k], y + 78)], fill=ink, width=8)
            d.text((xs[k], y + 140), nm, font=K.font("Rubik", 60, 800 if on else 500),
                   fill=(COL[k] if on else (110, 104, 96)) + (255,), anchor="mm")
        x = xs[tm] - (45 if form >= 2 else 0)
        mark(d, form, x, y - 20, COL[tm], 260, many=tm == 0)
    return smooth(f, w, h)


def wrap(words, f, maxw):
    lines, cur = [], []
    for i, w in enumerate(words):
        if cur and f.getlength(" ".join(words[j] for j in cur + [i])) > maxw:
            lines.append(cur)
            cur = []
        cur.append(i)
    return lines + [cur]


def sentence(text, shown, mk, px, maxw, maxl, col, hi=(), seed=5, bg=WHITE, minh=0, w=850):
    ws = text.split()
    while True:
        f = mk(px)
        ls = wrap(ws, f, maxw)
        if (len(ls) <= maxl and max(f.getlength(" ".join(ws[j] for j in l)) for l in ls) <= maxw) or px < 40:
            break
        px -= 3
    mw = maxw  # жолдарды теңестіру: соңғы жолда жалғыз сөз қалмасын
    while mw > 200 and len(wrap(ws, f, mw - 10)) == len(ls):
        mw -= 10
    ls = wrap(ws, f, mw)
    lh = int(px * 1.28)
    h = max(minh, lh * len(ls) + 50)
    pp, pad = K.paper(w, h, bg, seed, amp=3, grain=3)
    d = ImageDraw.Draw(pp, "RGBA")
    lay = Image.new("RGBA", pp.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y = pad + h / 2 - lh * (len(ls) - 1) / 2
    for l in ls:
        x = pad + w / 2 - f.getlength(" ".join(ws[j] for j in l)) / 2
        for j in l:
            a = 255 if j < shown else 60
            tw = f.getlength(ws[j])
            if j in hi:
                nxt = f.getlength(" ") if j + 1 in hi and j != l[-1] else 0
                d.rectangle([x, y + px * 0.50, x + tw + nxt, y + px * 0.58], fill=col + (a,))
            d.text((x, y), ws[j], font=f, fill=(col if j in hi else K.INK) + (a,), anchor="lm")
            x += tw + f.getlength(" ")
        y += lh
    pp.alpha_composite(lay)
    return pp


def verb_idx(en, verb):
    s = [w.strip(".,") for w in en.split()]
    v = verb.split()
    for i in range(len(s)):
        if s[i:i + len(v)] == v:
            return tuple(range(i, i + len(v)))
    raise ValueError("етістік табылмады: %s / %s" % (en, verb))


def progress(n, col_n):
    def f(d):
        for i in range(12):
            t = i // 4
            x = 20 + i * 132 + t * 20
            on = i < n
            d.rounded_rectangle([x, 20, x + 112, 100], 18, fill=(COL[t] + (255,)) if on else (255, 255, 255, 130),
                                outline=COL[t] + (255,), width=6)
            d.text((x + 56, 60), str(i + 1), font=K.oswald(54), fill=(WHITE if on else COL[t]) + (255,), anchor="mm")
    return smooth(f, 830, 60).resize((790, 57), Image.LANCZOS)


def cell(tm, fo, done, w=276, h=160):
    pp, pad = K.paper(w - 12, h - 12, SOFT[tm] if done else WHITE, 900 + tm * 4 + fo, amp=2, grain=3)
    d = ImageDraw.Draw(pp)
    cx = pad + (w - 12) / 2
    if done:
        nm = FORMS[fo]
        d.text((cx, pad + 34), nm, font=fit(rub, nm, 28, w - 30, 17), fill=K.INK + (255,), anchor="mm")
        words = CELLS[tm][fo]
        f = fit(K.oswald, words, 50, w - 34, 34)
        if f.getlength(words) > w - 34:
            ws = words.split()
            c = ws.index("been") if "been" in ws else len(ws) - 1
            a, b = " ".join(ws[:c]), " ".join(ws[c:])
            f = K.oswald(37)
            d.text((cx, pad + 74), a, font=f, fill=COL[tm] + (255,), anchor="mm")
            d.text((cx, pad + 116), b, font=f, fill=COL[tm] + (255,), anchor="mm")
        else:
            d.text((cx, pad + 92), words, font=f, fill=COL[tm] + (255,), anchor="mm")
    else:
        d.text((cx, pad + h / 2 - 8), "?", font=K.oswald(96), fill=COL[tm] + (255,), anchor="mm")
    return pp


def tag(text, col, w, h, px, seed=1):
    pp, pad = K.paper(w, h, col, seed, amp=2.5, grain=4)
    ImageDraw.Draw(pp).text((pad + w / 2, pad + h / 2), text, font=fit(K.oswald, text, px, w - 30),
                            fill=WHITE + (255,), anchor="mm")
    return pp


def kind_row(fo):
    w, h = 850, 190
    pp, pad = K.paper(w, h, WHITE, 700 + fo, amp=3, grain=3)
    m = smooth(lambda d: mark(d, fo, 225, 150, (92, 66, 140), 250, many=fo == 0), 210, 140)
    pp.alpha_composite(m, (pad + 10, pad + 22))
    d = ImageDraw.Draw(pp)
    d.text((pad + 245, pad + 65), FORMS[fo], font=K.oswald(66), fill=(92, 66, 140, 255), anchor="lm")
    d.text((pad + 245, pad + 138), MEAN[fo], font=fit(K.hand, MEAN[fo], 62, 540), fill=K.INK + (255,), anchor="lm")
    return pp


def pop(r, fr, key, mk, cx, cy, t, t0, oy, d=0.35):
    p = K.back((t - t0) / d)
    if t > t0:
        r.blend(fr, r.C(key, mk), cx, cy + oy, M.clamp((t - t0) / d * 3, 0, 1), 0.8 + 0.2 * p)


def draw(r, fr, k, art, t, st, en, oy):
    X, Y, SW, SH = K.SHEET
    cx, typ = X + SW / 2, art["type"]
    ws = r.scenes[k][1]["words"]
    if typ == "shaq":
        tm, fo, e, kk = art["time"], art["form"], art["en"], art["kk"]
        ne, nk = len(e.split()), len(kk.split())
        i0 = len(ws) - nk - ne
        we, wk = ws[i0:i0 + ne], ws[-nk:]
        pop(r, fr, ("ax", tm, fo), lambda: axis(tm, fo), cx, Y + 340, t, st + 0.15, oy)
        sh = sum(w["s"] <= t + 0.04 for w in we)
        hi = verb_idx(e, art["verb"])
        pop(r, fr, ("en", k, sh), lambda: sentence(e, sh, K.oswald, 104, 780, 2, COL[tm], hi, 60 + k, minh=290),
            cx, Y + 625, t, we[0]["s"] - 0.12, oy)
        sk = sum(w["s"] <= t + 0.04 for w in wk)
        pop(r, fr, ("kk", k, sk), lambda: sentence(kk, sk, K.hand, 84, 730, 2, COL[tm], (), 80 + k, (255, 250, 226), 210, 790),
            LX, Y + 920, t, wk[0]["s"] - 0.12, oy)
        r.blend(fr, r.C(("pr", art["n"]), lambda: progress(art["n"], tm)), LX + 4, Y + 1110 + oy)
    elif typ == "shaq_section":
        tm = art["time"]
        pop(r, fr, ("sec", tm), lambda: tag(EN[tm].upper(), COL[tm], 720, 250, 170, 20 + tm), cx, Y + 580, t, st + 0.1, oy)
        r.blend(fr, r.C(("pr", tm * 4), lambda: progress(tm * 4, tm)), LX + 4, Y + 1110 + oy)
    elif typ == "shaq_three":
        for i, stem in enumerate(("осы", "өткен", "келер")):
            t0 = r.word_time(k, stem, st + 0.5) - 0.1
            pop(r, fr, ("th", i), lambda i=i: K.rotate(tag(NAMES[i], COL[i], 640, 170, 104, 30 + i), (1.5, -1.5, 1)[i]),
                cx, Y + 350 + i * 205, t, t0, oy)
    elif typ == "shaq_kinds":
        starts = [w["s"] for i, w in enumerate(ws) if w["w"].rstrip("–") in ("Simple", "Continuous", "Perfect")
                  and not (w["w"].startswith("Continuous") and ws[i - 1]["w"] == "Perfect")]
        for i, t0 in enumerate(starts):
            pop(r, fr, ("kd", i), lambda i=i: kind_row(i), cx, Y + 320 + i * 208, t, t0 - 0.1, oy)
    elif typ == "shaq_grid":
        done = art.get("done", 0) > 0
        cx, gy = 496, 0
        if k == 0:  # бірінші кадр бос болмасын
            st, gy = -3, 45
        for a in range(3):
            pop(r, fr, ("gh", a), lambda a=a: tag(NAMES[a], COL[a], 264, 74, 50, 40 + a),
                cx + (a - 1) * 279, Y + 270 + gy, t, st - 0.3, oy)
            for b in range(4):
                pop(r, fr, ("gc", done, a, b), lambda a=a, b=b: cell(a, b, done), cx + (a - 1) * 279,
                    Y + 400 + gy + b * 166, t, st - 0.3 + (a * 4 + b) * 0.06, oy, 0.25)
        if art.get("stamp"):
            q = (t - r.word_time(k, "болды", st + 1.5)) / 0.22
            if q > 0:
                s = r.C(("sq", k), lambda: K.rotate(K.stamp(art["stamp"]), 7))
                r.blend(fr, s, cx, Y + 1110 + oy, M.clamp(q * 2, 0, 1), 1 + 0.8 * (1 - K.ease(q)))


def cover(r, out):
    """Обложка: торда (3:4) қиылмайтын орталық аймақта."""
    X, Y, SW, SH = K.SHEET
    fr = r.bg[80:80 + K.H, 80:80 + K.W].copy()
    r.blend(fr, K.to_arr(K.paper(SW, SH, K.PAPERS[0], 100, amp=6)[0]), X + SW / 2, Y + SH / 2)
    r.blend(fr, K.to_arr(K.label("АҒЫЛШЫННЫҢ", 116, None, 41)), 540, Y + 190)
    lets, tw, th = K.ransom_letters("12 ШАҒЫ", 250, 34, 860)
    for im, lx, ly in lets:
        r.blend(fr, K.to_arr(im), 540 - tw / 2 + lx + im.width / 2 - 36, Y + 470 + ly + im.height / 2 - th / 2 - 36)
    for i in range(3):
        r.blend(fr, K.to_arr(K.rotate(tag(EN[i].upper(), COL[i], 265, 130, 78, 50 + i), (2, -2, 1.5)[i])),
                540 + (i - 1) * 288, Y + 790)
    r.blend(fr, K.to_arr(K.label("БІР ВИДЕОДА", 120, None, 47)), 540, Y + 1050)
    Image.fromarray(fr[:, :, ::-1]).save(out, quality=93)
    return out
