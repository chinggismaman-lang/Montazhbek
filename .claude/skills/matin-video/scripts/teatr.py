"""teatr.py — «Көлеңке театры» стилі ("look": "teatr"): от жарығы түскен экран, көк кірпіш қақпа,
қуырлы көлеңке-қуыршақтар (қолы IK арқылы қозғалады), шымылдық, барабан мен ішекті аспап.

Әр сахнада "act" — төмендегі act_* функциялардың бірі, "title" — жоғарғы тақтайша жазуы,
"shot" — раскадровка кадры (сөйлем соңынан ығысу, сек). Жаңа оқиғаға жаңа act_* функция қосылады.
plan: "watermark", "cover": {"lines": [...]}. Дайын дауыс "timed" арқылы беріледі (matin.py).
"""
import math, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import montazh as M
from altyn import text_block, to_rgba, font, button_img, norm, _bezier

W, H = M.W, M.H
SX0, SY0, SX1, SY1 = 70, 230, 1010, 1130      # жарық экран
FLOOR = 1088
def C(r, g, b): return (b, g, r)
INK, SKIN = C(30, 14, 9), C(44, 20, 12)
LAPIS, CRIM, GOLD, OLIVE, SAND = C(26, 44, 104), C(112, 26, 20), C(196, 132, 34), C(58, 62, 28), C(92, 56, 28)
LIGHT = C(255, 206, 128)
ease, clamp = M.ease, M.clamp


def back(x):
    x = clamp(x, 0, 1)
    return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2


def smooth(p, n=6):
    """Тұйық Catmull-Rom."""
    p = np.asarray(p, float)
    a, b, c, d = np.roll(p, 1, 0), p, np.roll(p, -1, 0), np.roll(p, -2, 0)
    t = (np.arange(n) / n)[:, None, None]
    q = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
    return q.transpose(1, 0, 2).reshape(-1, 2)


def ell(cx, cy, rx, ry=None, n=24):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(a), cy + (ry or rx) * np.sin(a)], 1)


def rot(p, deg, o=(0, 0)):
    a = math.radians(deg)
    p = np.asarray(p, float) - o
    return np.stack([p[..., 0] * math.cos(a) - p[..., 1] * math.sin(a), p[..., 0] * math.sin(a) + p[..., 1] * math.cos(a)], -1) + o


class Ink:
    """Бояу қабаты: түс + маска. hole — жарық өтетін тесік."""
    def __init__(self):
        self.c, self.m = np.zeros((H, W, 3), np.uint8), np.zeros((H, W), np.uint8)

    def fill(self, p, col):
        q = [np.round(np.asarray(p) * 8).astype(np.int32)]
        cv2.fillPoly(self.c, q, col, lineType=cv2.LINE_AA, shift=3)
        cv2.polylines(self.c, q, True, col, 3, cv2.LINE_AA, 3)
        cv2.fillPoly(self.m, q, 255, lineType=cv2.LINE_AA, shift=3)

    def hole(self, p, a=40):
        cv2.fillPoly(self.m, [np.round(np.asarray(p) * 8).astype(np.int32)], a, lineType=cv2.LINE_AA, shift=3)

    def line(self, p, col, w, closed=False):
        q = [np.round(np.asarray(p) * 8).astype(np.int32)]
        cv2.polylines(self.c, q, closed, col, max(1, int(w + 2)), cv2.LINE_AA, 3)
        cv2.polylines(self.m, q, closed, 255, max(1, int(w)), cv2.LINE_AA, 3)

    def cut(self, p, w, a=40, closed=False):
        cv2.polylines(self.m, [np.round(np.asarray(p) * 8).astype(np.int32)], closed, a, max(1, int(w)), cv2.LINE_AA, 3)


# ------------------------------------------------------------ қуыршақ
HEAD_B = smooth([(-8, -566), (24, -560), (42, -540), (46, -522), (66, -494), (50, -487), (54, -477), (50, -470), (58, -458),
                 (60, -420), (52, -378), (30, -366), (8, -384), (-8, -440), (-34, -428), (-64, -440), (-70, -474), (-52, -512), (-44, -545)])
HEAD_S = smooth([(-8, -566), (24, -560), (42, -540), (46, -522), (64, -494), (50, -487), (54, -477), (49, -468), (50, -450),
                 (30, -436), (18, -420), (20, -395), (-30, -395), (-34, -430), (-46, -470), (-50, -515), (-40, -548)])
EYE = smooth([(16, -516), (28, -524), (40, -515), (28, -510)], 5)


def man(k, x, y, s=1.0, d=1, kind="man", kneel=0.0, lean=0.0, tilt=0.0, hand=None, hand2=None, crown=True, staff=False, col=SAND, eye=True):
    """x,y — табан; d — қарау бағыты (1 оңға). hand/hand2 — қол жететін нүкте (экранда)."""
    hip = np.array([0, -250 + 118 * kneel])
    def T(p):
        p = np.asarray(p, float)
        return np.stack([x + d * s * p[..., 0], y + s * p[..., 1]], -1)
    def U(p):  # кеуде жүйесі: -250 белдеу деп сызылған
        return T(rot(np.asarray(p, float) + [0, 250 + hip[1]], lean, hip))
    def Hd(p):
        return U(rot(p, tilt, (-5, -430)))
    mod = kind == "modern"
    def arm(tg, w=1.0):
        sh = U([(0, -405)])[0]
        L = 108 * s
        v = np.asarray(tg, float) - sh
        D = max(20 * s, min(np.linalg.norm(v), 2 * L - 1))
        v = v / (np.linalg.norm(v) + 1e-6)
        h = math.sqrt(max(0, L * L - D * D / 4))
        n = np.array([-v[1], v[0]])
        if n[1] < 0:
            n = -n
        el, hd = sh + v * D / 2 + n * h, sh + v * D
        f = (hd - el) / (np.linalg.norm(hd - el) + 1e-6)
        for g, cc in ((5, LIGHT), (0, None)):
            for a, b, w0, w1, c in ((sh, el, 27, 23, col), (el, hd, 21, 13, col if not mod else col)):
                u = (b - a) / (np.linalg.norm(b - a) + 1e-6)
                nn = np.array([-u[1], u[0]])
                w0, w1 = (w0 * s * w + g), (w1 * s * w + g)
                k.fill(np.array([a + nn * w0, b + nn * w1, b + u * w1 * .7, b - nn * w1, a - nn * w0, a - u * w0 * .7]), cc or c)
            nn = np.array([-f[1], f[0]])
            k.fill(smooth(np.array([hd - nn * (10 * s + g), hd + f * 30 * s - nn * (13 * s + g), hd + f * (54 * s + g) - nn * 4 * s,
                                    hd + f * (52 * s + g) + nn * 6 * s, hd + f * 24 * s + nn * (13 * s + g), hd + nn * (10 * s + g)]), 4), cc or SKIN)
        k.hole(ell(*sh, 5 * s), 90)
        k.hole(ell(*el, 4 * s), 90)
        return hd + f * 25 * s
    if hand2 is not None:
        h2 = arm(hand2, .95)
        if staff:
            stick(k, h2, s)
    # төменгі бөлік
    if mod:
        for sx in (-1, 1):
            k.fill(T([(sx * 24 - 26, -262), (sx * 24 + 24, -262), (sx * 30 + 20, -20), (sx * 30 + 44, -2), (sx * 30 - 22, -2)]), INK)
    else:
        a = np.array([(-58, -262), (52, -262), (66, -140), (84, -14), (62, -2), (30, -2), (-60, -2), (-92, -12), (-72, -140)], float)
        b = np.array([(-62, -146), (56, -146), (96, -110), (112, -40), (96, -2), (0, -2), (-170, -2), (-196, -26), (-120, -90)], float)
        lo = a * (1 - kneel) + b * kneel
        k.fill(T(smooth(lo, 5)), col)
        if kneel < .02:
            for yy, n in ((-34, 13), (-62, 0), (-150, 0)):
                if n:
                    for i in range(n):
                        xx = -74 + i * 12.4
                        k.cut(T([(xx, yy - 14), (xx - 2, yy + 18)]), 3 * s, 110)
                else:
                    k.cut(T([(-82 if yy > -100 else -70, yy), (76 if yy > -100 else 64, yy)]), 4 * s, 90)
            if kind in ("king", "god"):
                for i in range(4):
                    r_ = T(ell(-46 + i * 31, -106, 9))
                    k.hole(r_, 90)
        else:
            k.cut(T(lo[[7, 6, 5]] + [0, -14]), 4 * s, 90)
    # кеуде
    k.fill(U(smooth([(-60, -240), (54, -240), (62, -320), (50, -392), (30, -430), (-26, -432), (-62, -396), (-66, -320)], 5)), col)
    if mod:
        k.cut(U([(14, -428), (22, -330), (18, -244)]), 3 * s, 90)
    else:
        k.cut(U([(-62, -256), (56, -256)]), 6 * s, 70)
        k.cut(U([(-52, -396), (0, -330), (56, -290)]), 4 * s, 90)
        if kind in ("king", "priest", "god"):
            for i in range(6):
                k.hole(U(ell(-34 + i * 15, -372 + i * 13, 4.5)), 100)
    # бас
    beard = kind in ("king", "man", "god")
    k.fill(Hd(HEAD_B if beard else HEAD_S), SKIN)
    if eye:
        k.hole(Hd(EYE), 20)
        k.fill(Hd(ell(29, -516, 4.2, n=12)), SKIN)
    k.cut(Hd([(12, -533), (28, -538), (43, -531)]), 3.2 * s, 70)
    k.cut(Hd(_bezier((-14, -505), (-30, -520), (-24, -488))), 3 * s, 90)
    if beard:
        for r_ in range(5):
            yy = -452 + r_ * 16
            xs = np.linspace(4 + r_ * 3, 52 - r_ * 2, 14)
            k.cut(Hd(np.stack([xs, yy + 3.5 * np.sin(np.arange(14) * 1.6)], 1)), 2.6 * s, 105)
        for r_ in range(3):
            k.cut(Hd(np.stack([np.linspace(-62, -36, 9), -466 + r_ * 13 + 2.5 * np.sin(np.arange(9) * 1.6)], 1)), 2.6 * s, 105)
    if kind == "priest":
        k.fill(Hd([(-50, -540), (44, -540), (54, -640), (-60, -640)]), CRIM)
        k.cut(Hd([(-52, -556), (46, -556)]), 5 * s, 70)
        k.hole(Hd(np.concatenate([_bezier((-20, -615), (-4, -572), (14, -615), 12), _bezier((14, -615), (-4, -592), (-20, -615), 12)])), 60)
    if kind == "king" and crown:
        crown_at(k, Hd)
    if kind == "god":
        for i in range(4):
            yy = -548 - i * 34
            k.fill(Hd(smooth([(-50 + i * 5, yy), (44 - i * 4, yy), (62 - i * 5, yy - 40), (30 - i * 3, yy - 24), (-30 + i * 3, yy - 24), (-66 + i * 6, yy - 40)], 4)), GOLD)
        k.fill(Hd([(-20, -660), (18, -660), (8, -720), (-10, -720)]), GOLD)
    if hand is not None:
        return arm(hand)


def crown_pts():
    return smooth([(-52, -538), (46, -538), (38, -590), (18, -650), (0, -706), (-14, -650), (-46, -595)], 5)


def crown_at(k, f, s=1.0):
    k.fill(f(crown_pts()), GOLD)
    k.cut(f([(-50, -556), (44, -556)]), 6 * s, 60)
    for i in range(4):
        k.hole(f(ell(-34 + i * 21, -578, 6)), 60)
    k.hole(f(smooth([(-4, -668), (8, -632), (-4, -600), (-16, -632)], 4)), 70)


def crown_free(k, x, y, s=1.0, deg=0):
    crown_at(k, lambda p: rot(np.asarray(p, float) + [0, 600], deg) * s + [x, y], s)


def stick(k, h, s=1.0, deg=0):
    f = lambda p: rot(np.asarray(p, float), deg) * s + h
    k.line(f([(0, -330), (0, 230)]), GOLD, 11 * s)
    k.fill(f(ell(0, -345, 26)), GOLD)
    k.hole(f(ell(0, -345, 13)), 40)
    for yy in (-300, -285):
        k.line(f([(-14, yy), (14, yy)]), GOLD, 6 * s)


# ------------------------------------------------------------ декор
def layer(fn):
    k = Ink()
    fn(k)
    return k.c, cv2.GaussianBlur(k.m, (0, 0), 2.2)


def zig(k, cx=540, y=FLOOR, s=1.0, col=C(120, 62, 28)):
    w = [400, 330, 262, 196, 132, 76]
    for i, a in enumerate(w):
        t = y - (i + 1) * 88 * s
        k.fill([(cx - a * s, t + 88 * s), (cx + a * s, t + 88 * s), (cx + (a - 14) * s, t), (cx - (a - 14) * s, t)], col)
        k.cut([(cx - a * s + 8, t + 6), (cx + a * s - 8, t + 6)], 4, 140)
        for j in range(int(a // 34)):
            for sg in (-1, 1):
                xx = cx + sg * (50 + j * 38) * s
                if abs(xx - cx) < (a - 26) * s:
                    k.cut([(xx, t + 24 * s), (xx, t + 74 * s)], 7 * s, 170)
    k.fill([(cx - 46 * s, y), (cx + 46 * s, y), (cx + 22 * s, y - 440 * s), (cx - 22 * s, y - 440 * s)], col)
    for i in range(26):
        yy = y - 8 * s - i * 16.5 * s
        ww = (43 - i * .9) * s
        k.cut([(cx - ww, yy), (cx + ww, yy)], 3, 150)


def palm(k, x, y=FLOOR, s=1.0, col=C(84, 46, 20)):
    k.fill(smooth([(x - 12 * s, y), (x + 12 * s, y), (x + 18 * s, y - 200 * s), (x + 30 * s, y - 380 * s), (x + 14 * s, y - 380 * s), (x, y - 200 * s)], 4), col)
    for a in (-165, -140, -110, -70, -40, -15, 10, 170):
        r = math.radians(a)
        o = np.array([x + 22 * s, y - 380 * s])
        e = o + np.array([math.cos(r) * 170, math.sin(r) * 100 + 55]) * s
        m = o + np.array([math.cos(r) * 95, math.sin(r) * 130 - 25]) * s
        k.fill(np.concatenate([_bezier(o, m, e, 12), _bezier(e, m + [0, 34 * s], o, 12)]), col)


def temple(k):
    col = C(96, 48, 22)
    for x in (150, 930):
        k.fill([(x - 44, FLOOR), (x + 44, FLOOR), (x + 36, 420), (x - 36, 420)], col)
        k.fill([(x - 66, 420), (x + 66, 420), (x + 76, 370), (x - 76, 370)], col)
        k.fill([(x - 62, FLOOR), (x + 62, FLOOR), (x + 62, FLOOR - 40), (x - 62, FLOOR - 40)], col)
        for i in (-18, 0, 18):
            k.cut([(x + i, 440), (x + i, FLOOR - 60)], 5, 150)
    k.fill([(70, 372), (1010, 372), (1010, 300), (70, 300)], col)
    for i in range(22):
        k.hole(ell(98 + i * 42, 336, 12), 150)
    for x in (330, 750):
        k.line([(x, 372), (x, 470)], col, 5)
        k.fill(smooth([(x - 40, 470), (x + 40, 470), (x + 18, 505), (x - 18, 505)], 4), col)


def gate(k, cx=540):
    col = C(40, 52, 104)
    k.fill([(cx - 330, FLOOR), (cx + 330, FLOOR), (cx + 330, 470), (cx - 330, 470)], col)
    for i in range(12):
        x = cx - 330 + i * 60
        k.fill([(x, 470), (x + 34, 470), (x + 34, 436), (x, 436)], col)
    for sg in (-1, 1):
        x = cx + sg * 250
        k.fill([(x - 80, FLOOR), (x + 80, FLOOR), (x + 80, 400), (x - 80, 400)], col)
        for i in range(3):
            k.fill([(x - 80 + i * 62, 400), (x - 44 + i * 62, 400), (x - 44 + i * 62, 362), (x - 80 + i * 62, 362)], col)
        for r in range(5):
            for c in range(3):
                k.hole(ell(x - 46 + c * 46, 480 + r * 116, 13), 150)
    a = np.linspace(math.pi, 2 * math.pi, 30)
    arch = np.concatenate([np.stack([cx + 120 * np.cos(a), 720 + 120 * np.sin(a)], 1), [(cx + 120, FLOOR), (cx - 120, FLOOR)]])
    k.hole(arch, 0)
    k.cut(np.stack([cx + 140 * np.cos(a), 720 + 140 * np.sin(a)], 1), 7, 130)


def backlight(c0, c1, c2):
    y, x = np.mgrid[0:H // 6, 0:W // 6].astype(np.float32)
    d = np.sqrt(((x * 6 - 540) / 560) ** 2 + ((y * 6 - 640) / 560) ** 2)[..., None]
    c0, c1, c2 = (np.array(C(*c), np.float32) for c in (c0, c1, c2))
    u, v = np.clip(d / .75, 0, 1), np.clip((d - .55) / .75, 0, 1)
    im = cv2.resize((c0 * (1 - u) + c1 * u) * (1 - v) + c2 * v, (W, H), interpolation=cv2.INTER_CUBIC)
    rng = np.random.default_rng(4)
    g = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 1.3) * 9
    g += cv2.resize(rng.standard_normal((40, 24)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 5
    yy, xx = np.mgrid[0:H, 0:W]
    g += 2.2 * ((xx % 6) < 2) + 2.2 * ((yy % 6) < 2)
    return np.clip(im + g[..., None], 0, 255).astype(np.uint8)


def proscenium():
    """Көк кірпіш қақпа жақтауы + төменгі субтитр панелі."""
    rng = np.random.default_rng(8)
    im = Image.new("RGB", (W, H), (14, 24, 62))
    d = ImageDraw.Draw(im)
    for r in range(H // 38 + 1):
        for c in range(-1, W // 96 + 1):
            x, y = c * 96 + (r % 2) * 48, r * 38
            j = int(rng.integers(-9, 10))
            q = .62 if y > SY1 + 60 else 1
            d.rounded_rectangle([x + 2, y + 2, x + 93, y + 35], 4, fill=(int((24 + j) * q), int((48 + j) * q), int((116 + 2 * j) * q)))
            d.line([x + 5, y + 4, x + 90, y + 4], fill=(int(50 * q), int(82 * q), int(160 * q)), width=2)
    def ros(cx, cy, r):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(18, 28, 70), outline=(214, 158, 58), width=3)
        for i in range(12):
            a = i * math.pi / 6
            x, y = cx + r * .58 * math.cos(a), cy + r * .58 * math.sin(a)
            d.ellipse([x - r * .19, y - r * .19, x + r * .19, y + r * .19], fill=(238, 222, 184))
        d.ellipse([cx - r * .28, cy - r * .28, cx + r * .28, cy + r * .28], fill=(220, 162, 56))
    for y0, y1 in ((150, 222), (1142, 1200), (1500, 1558)):
        d.rectangle([0, y0, W, y1], fill=(12, 18, 46))
        for y in (y0, y1):
            d.rectangle([0, y - 3, W, y + 3], fill=(206, 150, 52))
        for i in range(16):
            ros(34 + i * 67.5, (y0 + y1) / 2, 24)
    for x0, x1 in ((0, SX0), (SX1, W)):
        for y in range(262, 1130, 78):
            ros((x0 + x1) / 2, y, 25)
    d.rectangle([SX0 - 5, SY0 - 6, SX1 + 5, SY1 + 6], outline=(206, 150, 52), width=6)
    return np.asarray(im)[:, :, ::-1].copy()


def curtain_half():
    w, h = (SX1 - SX0) // 2 + 30, SY1 - SY0
    x = np.arange(w)[None, :].repeat(h, 0).astype(np.float32)
    y = np.arange(h)[:, None].astype(np.float32)
    f = .5 + .5 * np.sin((x + 10 * np.sin(y / 170)) / 15.5)
    im = np.array(C(150, 22, 26), np.float32) * (.28 + .8 * f[..., None])
    im[-46:] = np.array(C(206, 150, 52), np.float32) * (.45 + .6 * f[-46:, :, None])
    return np.clip(im, 0, 255).astype(np.uint8)


def bubble(text, w=520):
    tx = [t for t in text.split("\n")]
    f = font(46, 800)
    h = 62 * len(tx) + 60
    im = Image.new("RGBA", (w + 40, h + 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], 34, fill=(255, 240, 206, 255), outline=(60, 24, 14, 255), width=6)
    d.polygon([(130, 14 + h), (200, 14 + h), (120, h + 76)], fill=(255, 240, 206, 255))
    d.line([(130, 17 + h), (120, h + 76), (200, 17 + h)], fill=(60, 24, 14, 255), width=6)
    for i, t in enumerate(tx):
        d.text((20 + w / 2, 20 + 30 + 31 + i * 62), t, font=f, fill=(60, 24, 14, 255), anchor="mm")
    return im


def plaque(text, px=50):
    f = font(px, 900)
    w = int(f.getlength(text)) + 80
    im = Image.new("RGBA", (w + 60, 150), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 36, 30 + w, 122], 14, fill=(0, 0, 0, 190))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 28, 30 + w, 114], 14, fill=(40, 16, 10, 255), outline=(222, 164, 62, 255), width=5)
    d.text((30 + w / 2, 71), text, font=f, fill=(255, 214, 128, 255), anchor="mm")
    return im


def bolt(x0, y0, y1, seed):
    r = np.random.default_rng(seed)
    n = 9
    y = np.linspace(y0, y1, n)
    return np.stack([x0 + np.cumsum(r.normal(0, 34, n)), y], 1)


# ------------------------------------------------------------ оқиға уақыттары (сурет пен дыбысқа ортақ)
def wt(t, stem, default=None):
    for w in t["words"]:
        if norm(w["w"]).startswith(norm(stem)):
            return w["s"]
    return t["s"] if default is None else default


def events(plan, tl):
    ev = {"slap": [], "thunder": [], "tear": [], "steps": [], "clink": []}
    for sc, t in zip(plan["scenes"], tl["scenes"]):
        a = sc["act"]
        if a == "slap":
            ev["slap"].append((t["speech_e"] + .2, 1.0))
        elif a == "ear":
            ev["slap"].append((wt(t, "тартып") + .12, .6))
        elif a == "tear":
            ev["tear"].append(wt(t, "жас"))
        elif a == "notear":
            ev["thunder"].append((wt(t, "апат"), .8))
        elif a == "debt":
            ev["thunder"].append((wt(t, "қаһарын"), 1.0))
        elif a == "strip":
            ev["clink"] += [wt(t, "тәжін") + .3, wt(t, "тартып") + .1]
        elif a == "parade":
            ev["clink"] += [wt(t, "он")]
    return ev


class Renderer:
    def __init__(self, plan, tl):
        self.plan, self.tl = plan, tl
        self.sc = [dict(sc=s, tl=t, cache={}, chunks=M.chunk_words(t["words"], 6, 30) if t["words"] else []) for s, t in zip(plan["scenes"], tl["scenes"])]
        self.warm = backlight((255, 214, 134), (226, 122, 44), (92, 30, 12))
        self.red = backlight((255, 120, 70), (176, 36, 22), (44, 8, 8))
        self.blue = backlight((196, 214, 255), (78, 96, 190), (18, 20, 60))
        self.frm = proscenium()
        self.cur = curtain_half()
        self.L = {n: layer(f) for n, f in {
            "city": lambda k: (zig(k, 540, FLOOR, 1.0), palm(k, 130, s=.95), palm(k, 925, s=.8)),
            "temple": temple, "gate": lambda k: (gate(k), palm(k, 125, s=.9), palm(k, 930, s=1.0)),
            "field": lambda k: (zig(k, 800, FLOOR, .5, C(150, 78, 34)), palm(k, 120, s=1.0))}.items()}
        self.ev = events(plan, tl)
        self.wm = to_rgba(text_block([{"w": plan.get("watermark", "")}], 9, 34, 500, weight=600))

    # --- көмекші
    def cached(self, s, key, fn):
        if key not in s["cache"]:
            s["cache"][key] = to_rgba(fn())
        return s["cache"][key]

    def blend(self, fr, rgba, x, y, al=1.0, z=1.0):
        rgb, a = rgba
        if abs(z - 1) > .004:
            sz = (max(2, int(a.shape[1] * z)), max(2, int(a.shape[0] * z)))
            x, y = x + (a.shape[1] - sz[0]) / 2, y + (a.shape[0] - sz[1]) / 2
            rgb, a = cv2.resize(rgb, sz), cv2.resize(a, sz)[:, :, None]
        h, w = a.shape[:2]
        x, y = int(x), int(y)
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x1 <= x0 or y1 <= y0 or al <= .004:
            return
        sa = a[y0 - y:y1 - y, x0 - x:x1 - x] * al
        fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - sa) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * sa).astype(np.uint8)

    def center(self, fr, rgba, cy, al=1.0, z=1.0, cx=W / 2):
        self.blend(fr, rgba, cx - rgba[1].shape[1] / 2, cy - rgba[1].shape[0] / 2, al, z)

    def comp(self, scr, c, m, al=1.0, dy=0, dx=0):
        """Экранға (кесіндіге) қабат қою."""
        if dy or dx:
            A = np.float32([[1, 0, dx], [0, 1, dy]])
            c, m = cv2.warpAffine(c, A, (W, H)), cv2.warpAffine(m, A, (W, H))
        c, m = c[SY0:SY1, SX0:SX1], m[SY0:SY1, SX0:SX1]
        a = cv2.merge([m, m, m]).astype(np.uint16)
        if al < 1:
            a = (a * int(al * 256) >> 8).astype(np.uint16)
        scr[:] = ((scr * (255 - a) + c * a) // 255).astype(np.uint8)

    # --- кадр
    def frame(self, t):
        i = max([0] + [j for j, s in enumerate(self.sc) if t >= s["tl"]["s"] - .12])
        s = self.sc[i]
        sc, st = s["sc"], s["tl"]["s"]
        self.t, self.s, self.st = t, s, st
        self.light, self.mood, self.back_l, self.back_a, self.flash, self.shake = 1.0, 0.0, "city", .55, 0.0, 0.0
        self.mood_im, self.back_dx, self.over = self.red, 0, []
        self.k = k = Ink()
        getattr(self, "act_" + sc["act"])(t)
        # жер
        k.fill([(0, FLOOR - 4), (W, FLOOR - 4), (W, SY1 + 10), (0, SY1 + 10)], INK)
        base = self.warm if self.mood <= 0 else (self.mood_im if self.mood >= 1 else cv2.addWeighted(self.warm, 1 - self.mood, self.mood_im, self.mood, 0))
        scr = base[SY0:SY1, SX0:SX1].copy()
        if self.back_l:
            c, m = self.L[self.back_l]
            self.comp(scr, c, m, self.back_a, 0, self.back_dx)
        soft = cv2.GaussianBlur(cv2.resize(k.m, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 4)
        soft = cv2.warpAffine(cv2.resize(soft, (W, H)), np.float32([[1.02, 0, 4], [0, 1.02, -8]]), (W, H))
        self.comp(scr, np.zeros_like(k.c), soft, .30)
        self.comp(scr, k.c, cv2.GaussianBlur(k.m, (3, 3), 0), .97)
        fl = 1 + .035 * math.sin(t * 9.1) + .025 * math.sin(t * 14.7 + 1) + .02 * math.sin(t * 5.3)
        din = .25 + .75 * ease((t - st + .12) / .28) if i else 1.0
        scr = cv2.convertScaleAbs(scr, alpha=self.light * fl * din, beta=self.flash * 170)
        fr = self.frm.copy()
        ox = int(self.shake * 26 * math.sin(t * 95))
        if ox:
            scr = np.roll(scr, ox, 1)
        fr[SY0:SY1, SX0:SX1] = scr
        for fn in self.over:
            fn(fr)
        if sc.get("title") and sc["act"] != "cta":
            q = (t - st - sc.get("title_d", .1)) / .35
            if q > 0:
                self.center(fr, self.cached(s, "ttl", lambda: plaque(sc["title"], sc.get("title_px", 50))), 300 - 26 * (1 - ease(q)), clamp(q * 2, 0, 1))
        op = ease((t + .35) / 1.05) if i == 0 else 1.0
        if sc["act"] == "cta":
            op = 1 - ease((t - st) / .6)
        self.curtain(fr, op)
        if sc["act"] == "cta":
            z = back((t - st - .55) / .4)
            if z > 0:
                self.center(fr, self.cached(s, "nm", lambda: plaque(self.plan["watermark"], 62)), 560, clamp(z * 2, 0, 1), .8 + .2 * z)
                p = back((t - st - .8) / .4)
                self.center(fr, self.cached(s, "bt", lambda: button_img(sc.get("button", "Жазылыңыз"))), 760, clamp(p * 2, 0, 1),
                            (.8 + .2 * p) * (1 + .035 * math.sin(t * 5.5)))
        elif self.plan.get("watermark"):
            self.center(fr, self.wm, 1476, .75, cx=W / 2 - 40)
        self.subs(fr, s, t)
        return fr

    def curtain(self, fr, op):
        w = self.cur.shape[1]
        off = int(op * (w - 46))
        for left in (True, False):
            c = self.cur if left else self.cur[:, ::-1]
            vis = min(w, (SX1 - SX0) // 2) - off
            if vis <= 2:
                continue
            c = cv2.resize(c, (vis, c.shape[0]), interpolation=cv2.INTER_AREA) if vis < w * .55 else (c[:, -vis:] if left else c[:, :vis])
            if left:
                fr[SY0:SY1, SX0:SX0 + vis] = c
            else:
                fr[SY0:SY1, SX1 - vis:SX1] = c

    def subs(self, fr, s, t):
        for i, ch in enumerate(s["chunks"]):
            nxt = s["chunks"][i + 1]["s"] if i + 1 < len(s["chunks"]) else 1e9
            if ch["s"] - .05 <= t < min(ch["e"] + .3, nxt - .03):
                n = max(1, sum(w["s"] <= t + .03 for w in ch["items"]))
                im = self.cached(s, ("sub", i, n), lambda: text_block(ch["items"], n, 62, 780))
                self.center(fr, im, (1315 if im[1].shape[0] < 230 else 1328) + (1 - ease((t - ch["s"] + .05) / .15)) * 12, cx=W / 2 - 40)

    def w(self, stem, default=None):
        return wt(self.s["tl"], stem, default)

    def E(self, t0, dur=.4):
        return ease((self.t - t0) / dur)

    # ------------------------------------------------------------ сахналар
    def act_intro(self, t):
        k = self.k
        q = self.E(self.w("құттықтамайтын"), .5)
        for x, d, sc in ((205, 1, .74), (330, 1, .8), (760, -1, .8), (885, -1, .74)):
            bow = 52 * (1 - q) + 5 * math.sin(t * 3 + x)
            dd = d if q < .5 else -d
            man(k, x, FLOOR, sc, dd, "man", lean=bow, col=SAND if sc < .78 else OLIVE, hand=(x + dd * 90 * sc, FLOOR - (250 - 90 * (1 - q)) * sc))
        man(k, 545, FLOOR, 1.02, 1, "king", tilt=2 * math.sin(t * 1.5), hand2=(545 + 125, FLOOR - 330), staff=True, col=LAPIS,
            hand=(545 + 70, FLOOR - 300))

    def act_slap(self, t):
        k = self.k
        sl = self.ev["slap"][0][0]
        self.slapscene(t, sl, 1.0)

    def slapscene(self, t, sl, power, lean=0):
        k = self.k
        self.back_l = "temple"
        px, kx = 385, 640
        come = self.E(self.st - .1, .7)
        x = px - 330 * (1 - come)
        face = np.array([kx - 48, FLOOR - 492])
        u = (t - sl) / .09
        wind = self.E(sl - .85, .5)
        rest, back_ = np.array([x + 95, FLOOR - 330]), np.array([x - 90, FLOOR - 590])
        h = rest * (1 - wind) + back_ * wind
        if u > -1:
            q = clamp(u + 1, 0, 1)
            h = h * (1 - q) + (face + [18, 0]) * q
            h[1] -= 40 * math.sin(q * math.pi)
        if u > 0:
            h = face + [18 + 46 * ease(u / 2.5), 10 * ease(u / 3)]
        hit = math.exp(-max(0, t - sl) * 1.6) if t > sl else 0
        rec = ease((t - sl) / .12) if t > sl else 0
        man(k, kx + 22 * rec, FLOOR, 1.02, -1, "king", tilt=-20 * rec * (.55 + .45 * hit), lean=-13 * rec * (.6 + .4 * hit), crown=True, col=LAPIS, hand2=(kx + 110, FLOOR - 270))
        man(k, x, FLOOR, 1.02, 1, "priest", lean=7 * ease(u + 1), hand=h, hand2=(x + 70, FLOOR - 290), col=CRIM)
        if t > sl:
            d = t - sl
            self.shake = power * math.exp(-d * 9)
            self.flash = .8 * power * math.exp(-d * 11)
            r = 60 + 210 * ease(d / .25)
            al = clamp(1 - d / .55, 0, 1)
            if al > 0:
                def burst(fr):
                    lay = np.zeros((H, W, 3), np.uint8)
                    for i in range(14):
                        a = i * math.tau / 14 + .2
                        v = np.array([math.cos(a), math.sin(a)])
                        p, q_ = face + v * r * .55, face + v * r * (1.15 if i % 2 else .9)
                        cv2.line(lay, tuple(int(z) for z in p), tuple(int(z) for z in q_), tuple(int(c * al) for c in C(255, 244, 206)), 11, cv2.LINE_AA)
                    lay[:SY0] = 0; lay[SY1:] = 0; lay[:, :SX0] = 0; lay[:, SX1:] = 0
                    cv2.add(fr, lay, fr)
                self.over.append(burst)

    def act_babylon(self, t):
        k, st = self.k, self.st
        self.back_a = .85
        p = self.E(self.w("көктемгі"), .9)
        self.mood, self.mood_im = 0, self.blue
        if p > 0:  # таразы: күн мен түн тең
            cx, cy = 540, 440
            tip = 14 * math.exp(-(t - self.w("көктемгі")) * 1.1) * math.cos((t - self.w("көктемгі")) * 4.2)
            f = lambda q: rot(np.asarray(q, float), tip, (cx, cy))
            def draw(fr):
                kk = Ink()
                kk.line([(cx, cy - 40), (cx, cy + 40)], GOLD, 14)
                kk.fill(ell(cx, cy, 20), GOLD)
                kk.line(f([(cx - 250, cy), (cx + 250, cy)]), GOLD, 14)
                for sg in (-1, 1):
                    e = f([(cx + sg * 250, cy)])[0]
                    c = e + [0, 130]
                    for dx in (-62, 62):
                        kk.line([e, c + [dx, 50]], INK, 5)
                    kk.fill(np.concatenate([_bezier(c + [-86, 50], c + [0, 125], c + [86, 50], 16)]), GOLD)
                    if sg < 0:
                        kk.fill(ell(*c, 50), C(255, 236, 150))
                        for i in range(10):
                            a = i * math.tau / 10 + t * .4
                            v = np.array([math.cos(a), math.sin(a)])
                            kk.line([c + v * 60, c + v * 82], C(255, 236, 150), 9)
                    else:
                        kk.fill(ell(*c, 58), C(34, 36, 92))
                        a = np.linspace(-2.0, 2.0, 24)
                        o = np.stack([c[0] + 40 * np.cos(a), c[1] + 40 * np.sin(a)], 1)
                        kk.fill(np.concatenate([o, _bezier(o[-1], c + [24, 0], o[0], 16)]), C(236, 240, 255))
                scr = fr[SY0:SY1, SX0:SX1]
                self.comp(scr, kk.c, kk.m, p)
            self.over.append(draw)

    def act_parade(self, t):
        k, st = self.k, self.st
        self.back_l = "gate"
        for i in range(7):
            x = -120 + ((t - st) * 95 + i * 185 + 330) % 1300
            bob = 7 * abs(math.sin(t * 4.2 + i * 1.3))
            kd = ("man", "priest", "man")[i % 3]
            h = (x + 85, FLOOR - 400 - bob * 2)
            man(k, x, FLOOR - bob, .72, 1, kd, lean=3 * math.sin(t * 4.2 + i), hand=h, col=(SAND, CRIM, OLIVE, LAPIS)[i % 4])
            if kd == "man":
                palm(k, h[0] + 16, h[1] + 70, .42, OLIVE)
            else:
                k.line([(h[0] + 10, h[1] + 70), (h[0] + 10, h[1] - 130)], GOLD, 8)
                k.fill(ell(h[0] + 10, h[1] - 150, 28), GOLD)
                k.hole(ell(h[0] + 10, h[1] - 150, 15), 40)
        t0 = self.w("он")
        n = int(clamp((t - t0) / .075 + 1, 0, 12)) if t >= t0 else 0
        if n:
            def dots(fr):
                for i in range(n):
                    x, y = 540 + (i - 5.5) * 66, 405
                    z = 1 + .5 * math.exp(-(t - t0 - i * .075) * 9)
                    cv2.circle(fr, (int(x), y), int(25 * z), INK, -1, cv2.LINE_AA)
                    cv2.circle(fr, (int(x), y), int(20 * z), C(255, 214, 110), -1, cv2.LINE_AA)
                    cv2.circle(fr, (int(x), y), int(8 * z), C(190, 60, 30), -1, cv2.LINE_AA)
            self.over.append(dots)

    def act_strip(self, t):
        k = self.k
        self.back_l = "temple"
        px, kx = 385, 650
        a, b, c = self.w("тәжін"), self.w("билік"), self.w("тартып")
        up = self.E(a - .45, .4)
        off = self.E(a + .15, .75)
        to = self.E(c - .35, .35)
        pull = self.E(c, .5)
        head = np.array([kx + 10, FLOOR - 604])
        cpos = head + np.array([-300, -20]) * off + np.array([0, -90]) * math.sin(off * math.pi)
        kh = np.array([kx - 120, FLOOR - 330])
        rest = np.array([px + 90, FLOOR - 320])
        h1 = rest * (1 - up) + (cpos + [-34, 40]) * up
        grab = kh + np.array([-190, -10]) * pull
        h2 = np.array([px + 60, FLOOR - 270]) * (1 - to) + (grab + [-20, 30]) * to
        kg = kh * (1 - ease(pull * 2)) + np.array([kx - 90, FLOOR - 260]) * ease(pull * 2)
        man(k, kx, FLOOR, 1.02, -1, "king", crown=False, tilt=8 * off, lean=4 * pull, col=LAPIS, hand=kg)
        stick(k, grab, 1.0, -9 * pull)
        man(k, px, FLOOR, 1.02, 1, "priest", col=CRIM, hand=h1, hand2=h2)
        crown_free(k, cpos[0], cpos[1], 1.02, -14 * off)

    def act_ear(self, t):
        k = self.k
        sl = self.ev["slap"][1][0]
        a, kn = self.w("құлағынан"), self.w("тізерлетіп")
        if t < sl - .42:
            self.back_l = "temple"
            g = self.E(a - .3, .3)
            drag = 90 * self.E(a + .1, .9) + 8 * math.sin(t * 16) * g
            kx, px = 700 - drag, 420 - drag
            ear = np.array([kx - 18, FLOOR - 478])
            h = np.array([px + 90, FLOOR - 320]) * (1 - g) + (ear - [30, 0]) * g
            man(k, kx, FLOOR, 1.02, -1, "king", crown=False, lean=17 * g, tilt=13 * g, col=LAPIS, hand=(kx - 60 - 60 * g, FLOOR - 300 - 60 * math.sin(t * 12) * g))
            man(k, px, FLOOR, 1.02, 1, "priest", lean=-7 * g, col=CRIM, hand=h, hand2=(px + 50, FLOOR - 270))
            return
        kq = self.E(kn, .5)
        if kq <= 0:
            self.slap2(t, sl)
        else:
            self.back_l = "temple"
            man(k, 662, FLOOR, 1.02, -1, "king", kneel=kq, crown=False, lean=-8 + 26 * kq, tilt=-10 + 24 * kq, col=LAPIS, hand=(590, FLOOR - 200))
            man(k, 385, FLOOR, 1.02, 1, "priest", col=CRIM, hand=(385 + 190, FLOOR - 430 + 60 * kq), hand2=(450, FLOOR - 270))

    def slap2(self, t, sl):
        st, self.st = self.st, self.st - 5
        k = self.k
        fn = man
        g = globals()
        g["man"] = lambda *a, **kw: fn(*a, **(dict(kw, crown=False) if a[5] == "king" else kw))
        try:
            self.slapscene(t, sl, .7)
        finally:
            g["man"] = fn
            self.st = st

    def act_oath(self, t):
        k = self.k
        self.back_l = "temple"
        a = self.E(self.w("ант") - .2, .4)
        k.fill([(660, FLOOR), (950, FLOOR), (930, FLOOR - 70), (680, FLOOR - 70)], INK)
        man(k, 800, FLOOR - 66, 1.0, -1, "god", col=C(120, 74, 18), hand=(705, FLOOR - 400), hand2=(720, FLOOR - 330), staff=True)
        man(k, 330, FLOOR, 1.02, 1, "king", kneel=1, crown=False, lean=6 - 6 * a, tilt=-12 * a, col=LAPIS,
            hand=(430 + 10 * a, FLOOR - 230 - 270 * a), hand2=(425, FLOOR - 210))

    def face(self, t, sad):
        k = self.k
        s = 3.05
        man(k, 470, FLOOR + 1145, s, 1, "king", crown=False, col=LAPIS, tilt=-4 + 3 * math.sin(t * .9))
        return lambda p: np.array([470 + s * p[0], FLOOR + 1145 + s * p[1]])

    def act_tear(self, t):
        self.back_l = None
        P = self.face(t, 1)
        t0 = self.w("жас")
        for j in range(3):
            q = (t - t0 - j * .8) / 1.25
            if 0 < q < 1:
                a, b = P((31, -508)), P((47, -455))
                p = a + (b - a) * ease(q / .55) if q < .55 else np.array([b[0] + 26, b[1] + (FLOOR - b[1]) * ((q - .55) / .45) ** 2])
                r = 15 + 5 * min(1, q * 3)
                def drop(fr, p=p, r=r):
                    q_ = smooth([p + [0, -2.1 * r], p + [.8 * r, -.2 * r], p + [.7 * r, .7 * r], p + [0, r], p + [-.7 * r, .7 * r], p + [-.8 * r, -.2 * r]], 5)
                    pts = [np.round(q_ * 8).astype(np.int32)]
                    cv2.fillPoly(fr, pts, C(150, 220, 255), lineType=cv2.LINE_AA, shift=3)
                    cv2.polylines(fr, pts, True, C(20, 70, 140), 3, cv2.LINE_AA, 3)
                    cv2.circle(fr, (int(p[0] - r * .25), int(p[1] + r * .2)), max(2, int(r * .22)), (255, 255, 255), -1, cv2.LINE_AA)
                self.over.append(drop)
        g0 = self.w("берекелі", 1e9) - .5
        if t > g0:
            def wheat(fr):
                kk = Ink()
                for i in range(17):
                    x = 100 + i * 55
                    if x > SX1 - 20:
                        continue
                    g = ease((t - g0 - (i * 7 % 17) * .045) / 1.1)
                    if g <= 0:
                        continue
                    hh = (240 + 70 * math.sin(i * 2.3)) * g
                    sw = 12 * math.sin(t * 1.8 + i)
                    top = np.array([x + sw, FLOOR - hh])
                    kk.line(_bezier((x, FLOOR), (x, FLOOR - hh * .6), top, 10), C(150, 100, 22), 7)
                    for j in range(6):
                        for sg in (-1, 1):
                            c = top + [sg * 11 * g, j * 19 * g - 12]
                            kk.fill(rot(ell(0, 0, 7 * g, 15 * g, 12), sg * 24) + c, C(226, 160, 40))
                self.comp(fr[SY0:SY1, SX0:SX1], kk.c, kk.m)
            self.over.append(wheat)

    def lightning(self, t, t0, xs):
        d = t - t0
        if 0 <= d < 1.6:
            self.flash = max(self.flash, .75 * math.exp(-d * 6) + (.4 * math.exp(-(d - .35) * 9) if d > .35 else 0))
            for j, x in enumerate(xs):
                dd = d - j * .28
                if 0 <= dd < .38:
                    b = bolt(x, SY0 + 90, FLOOR - 40, 11 + j)
                    def dr(fr, b=b):
                        pts = [np.round(np.clip(b, [SX0 + 6, SY0], [SX1 - 6, SY1]) * 8).astype(np.int32)]
                        cv2.polylines(fr, pts, False, C(255, 190, 120), 20, cv2.LINE_AA, 3)
                        cv2.polylines(fr, pts, False, (255, 255, 255), 9, cv2.LINE_AA, 3)
                    self.over.append(dr)

    def clouds(self, a):
        if a <= 0:
            return
        for i in range(7):
            x = 90 + i * 150 + 20 * math.sin(self.t * .7 + i)
            y = SY0 + 20 - 150 * (1 - a) + 26 * math.sin(i * 2.1)
            for dx, r in ((-60, 62), (0, 84), (62, 66)):
                self.k.fill(ell(x + dx, y, r, r * .72), C(36, 10, 10))

    def act_notear(self, t):
        self.back_l = None
        self.face(t, 0)
        self.mood = self.E(self.w("елге") - .1, .5)
        self.clouds(self.mood)
        self.lightning(t, self.w("апат"), (820, 930, 760))

    def act_promise(self, t):
        k, s = self.k, self.s
        self.back_a = .28
        man(k, 330, FLOOR, 1.05, 1, "modern", col=C(30, 60, 66), tilt=-4, hand=(330 + 130, FLOOR - 470 + 14 * math.sin(t * 5)), hand2=(330 + 60, FLOOR - 250))
        q = self.E(self.w("сол") - .1, .7)
        self.back_a = .28 + .55 * q
        if q > 0:
            man(k, 800 + 300 * (1 - q), FLOOR, .95, -1, "man", col=SAND, hand=(800 + 300 * (1 - q) - 120, FLOOR - 400 + 14 * math.sin(t * 5 + 1)))
        p = back((t - self.w("жаңа") + .15) / .4)
        if p > 0:
            self.over.append(lambda fr: self.blend(fr, self.cached(s, "bub", lambda: bubble("ЖАҢА ЖЫЛДАН\nБАСТАП ӨЗГЕРЕМІН!", 560)), 390, 385, clamp(p * 2, 0, 1), .8 + .2 * p))

    def act_gym(self, t):
        k = self.k
        self.back_l = None
        u = .5 + .5 * math.sin((t - self.st) * 5)
        y = FLOOR - 560 - 150 * u
        man(k, 540, FLOOR, 1.05, 1, "modern", col=C(30, 60, 66), tilt=-8, hand=(590, y), hand2=(500, y))
        k.line([(330, y - 14), (760, y - 14)], INK, 16)
        for x in (330, 365, 725, 760):
            k.fill([(x - 14, y - 84), (x + 14, y - 84), (x + 14, y + 56), (x - 14, y + 56)], INK)
        q = self.E(self.w("емес") - .1, .3)
        if q > 0:
            def cross(fr):
                for j, (a, b) in enumerate((((250, 420), (830, 1010)), ((830, 420), (250, 1010)))):
                    z = clamp(q * 2 - j, 0, 1)
                    if z > 0:
                        e = (int(a[0] + (b[0] - a[0]) * z), int(a[1] + (b[1] - a[1]) * z))
                        cv2.line(fr, a, e, C(60, 8, 8), 42, cv2.LINE_AA)
                        cv2.line(fr, a, e, C(214, 34, 30), 30, cv2.LINE_AA)
            self.over.append(cross)

    def act_plough(self, t):
        k = self.k
        self.back_l, self.back_a = "field", .6
        g = self.E(self.w("қайтаруды") - .2, .9)
        x = 440 + 175 * g
        a, b = 270, 815
        c = np.array([x + 20, FLOOR - 250 - 26 * math.sin(g * math.pi)])
        f = lambda p: rot(np.asarray(p, float), -6) + c
        man(k, b, FLOOR, 1.0, -1, "man", col=OLIVE, hand2=(max(x + 120, b - 200), c[1] - 20))
        k.line(f(_bezier((-150, -120), (-90, 40), (30, 50), 14)), SAND, 20)       # соқа: тұтқа, мойын, түрен
        k.line(f(_bezier((0, 50), (90, 10), (190, -70), 14)), SAND, 17)
        k.fill(f([(-46, 34), (40, 44), (16, 118), (-22, 96)]), INK)
        k.line(f([(-128, -78), (-160, -70)]), SAND, 14)
        man(k, a, FLOOR, 1.0, 1, "man", col=SAND, hand=(min(x - 90, a + 215), c[1] - 30))
        q = self.E(self.w("қарызы") - .1, .35)
        if q > 0:
            sx = 545
            k.fill(smooth(np.array([(-66, 0), (66, 0), (76, -70), (26, -128), (34, -156), (-30, -156), (-24, -128), (-74, -70)], float) * [q, q] + [sx, FLOOR], 5), C(126, 78, 34))
            k.cut(np.array([(-28, -128), (28, -128)]) * q + [sx, FLOOR], 7, 80)

    def act_debt(self, t):
        k = self.k
        self.back_l, self.back_a = "gate", .7
        g, th = self.E(self.w("құдайлардың") - .15, .9), self.w("қаһарын")
        self.mood = self.E(self.w("құдайлардың"), .8)
        self.clouds(self.mood)
        if g > 0:
            y = FLOOR + 760 * (1 - g)
            man(k, 730, y, 1.13, -1, "god", col=C(120, 74, 18), hand=(560, y - 520 - 60 * self.E(th - .2, .2)), hand2=(620, y - 330))
        fear = self.E(th, .3)
        x = 160 + 120 * self.E(self.st, 2.2) - 25 * fear
        bob = 6 * abs(math.sin(t * 6)) * (1 - g)
        man(k, x, FLOOR - bob, .74, 1, "man", lean=24 - 36 * fear, tilt=-10 * fear, col=SAND, hand=(x + 40 + 60 * fear, FLOOR - 330 - 80 * fear))
        c = np.array([x - 62, FLOOR - 300 - bob])
        k.fill(smooth(np.array([(-64, 34), (0, 62), (62, 30), (56, -40), (18, -78), (-20, -80), (-62, -38)], float) * 1.15 + c, 5), C(70, 34, 16))
        k.cut(np.array([(-22, -76), (24, -72)], float) * 1.1 + c, 6, 90)
        self.lightning(t, th, (470, 910, 400))

    def act_cta(self, t):
        self.back_a = .55


def render_cover(plan, tl, out):
    r = Renderer(plan, tl)
    r.plan = dict(plan, watermark=None)
    i = next(j for j, s in enumerate(r.sc) if s["sc"]["act"] == "slap")
    r.sc[i]["sc"] = dict(r.sc[i]["sc"], title=None)
    r.sc[i]["chunks"] = []
    fr = r.frame(r.ev["slap"][0][0] + .13)
    r.center(fr, r.wm, 82, .95)
    for j, (tx, px, col) in enumerate(zip(plan["cover"]["lines"], (142, 118), ((255, 255, 255), (255, 206, 96)))):
        f = font(px, 900)
        while f.getlength(tx) > 960:
            px -= 4
            f = font(px, 900)
        im = Image.new("RGBA", (W, 190), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((W / 2, 95), tx, font=f, fill=col + (255,), anchor="mm")
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(12)))
        r.center(fr, to_rgba(Image.alpha_composite(sh, im)), 1272 + j * 138)
    cv2.imwrite(out, fr, [cv2.IMWRITE_JPEG_QUALITY, 93])
    return out


# ------------------------------------------------------------ дыбыс
SR = 48000


def _save(x, path):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -.95, .95) * 32767).astype(np.int16).tobytes())


def make_sfx(plan, tl, path):
    ev, n = events(plan, tl), int((tl["dur"] + 1) * SR)
    out, rng = np.zeros(n, np.float32), np.random.default_rng(5)
    def add(t, s):
        i = max(0, int(t * SR))
        s = s[:max(0, n - i)]
        out[i:i + len(s)] += s.astype(np.float32)
    T = lambda d: np.arange(int(d * SR)) / SR
    def lp(x, m): return np.convolve(x, np.ones(m) / m, "same")
    def whoosh(t, v, d=.4):
        x = np.linspace(0, 1, int(d * SR))
        add(t - d * .6, lp(rng.standard_normal(len(x)), 26) * np.exp(-((x - .6) ** 2) / .03) * v)
    for t in tl["scenes"][1:]:
        whoosh(t["s"], .35)
    for t, v in ev["slap"]:
        whoosh(t - .02, .7 * v, .3)
        x = T(.45)
        z = rng.standard_normal(len(x))
        crack = (z - lp(z, 9)) * np.exp(-x * 75) * 1.1 + lp(z, 5) * np.exp(-x * 28) * .8 + np.sin(2 * np.pi * (170 * np.exp(-x * 14) + 60) * x) * np.exp(-x * 16) * .7
        add(t, crack * v)
        for j in range(1, 5):
            add(t + .085 * j, lp(crack, 14) * v * .32 * .6 ** j)
    for t, v in ev["thunder"]:
        x = T(2.4)
        z = np.cumsum(rng.standard_normal(len(x)))
        z = z - lp(z, 2400)
        z /= np.abs(z).max()
        add(t, (z * np.exp(-x * 1.7) * .95 + rng.standard_normal(len(x)) * np.exp(-x * 26) * .4) * np.clip(x / .01, 0, 1) * v)
    for t in ev["tear"]:
        for j in range(3):
            x = T(.3)
            add(t + 1.22 + j * .8, np.sin(2 * np.pi * (620 + 900 * x / .3 * np.exp(-x * 5)) * x) * np.exp(-x * 22) * .5)
    for t in ev["clink"]:
        x = T(1.1)
        add(t, sum(a * np.sin(2 * np.pi * f * x) for f, a in ((1860, .3), (2790, .2), (4130, .12))) * np.exp(-x * 5.5) * .6)
    c = tl["scenes"][-1]["s"]
    whoosh(c + .3, .8, .7)
    _save(out, path)


def make_music(plan, tl, path):
    """Барабан (дум-тек) + ішекті аспап, D хиджаз. Шапалақ сәтінде тынады."""
    dur = tl["dur"] + 1
    n = int(dur * SR)
    out, rng = np.zeros(n, np.float32), np.random.default_rng(12)
    beat = 60 / 92
    def add(t, s, v=1):
        i = int(t * SR)
        s = s[:max(0, n - i)]
        out[i:i + len(s)] += (s * v).astype(np.float32)
    def pluck(f, d=1.6):
        P = int(SR / f)
        b = rng.uniform(-1, 1, P)
        b = (b + np.roll(b, 1) + np.roll(b, 2)) / 3
        reps = int(d * SR / P)
        o = np.empty((reps, P))
        for i in range(reps):
            o[i] = b
            b = .996 * .5 * (b + np.roll(b, 1))
        return o.ravel()
    x = np.arange(int(.5 * SR)) / SR
    dum = np.sin(2 * np.pi * (62 + 60 * np.exp(-x * 28)) * x) * np.exp(-x * 9)
    z = rng.standard_normal(len(x))
    tek = (z - np.convolve(z, np.ones(7) / 7, "same")) * np.exp(-x * 55) * .5 + np.sin(2 * np.pi * 420 * x) * np.exp(-x * 40) * .4
    sc = [146.83, 155.56, 185.0, 196.0, 220.0, 233.08, 261.63, 293.66]
    ph = [[4, None, 5, 4, 3, None, 2, None], [3, 4, 3, 2, 1, None, 0, None], [4, None, 7, 6, 5, 4, 3, 4], [2, 3, 2, 1, 0, None, 0, None]]
    cache = {i: pluck(f) for i, f in enumerate(sc)}
    low = pluck(73.42, 2.8)
    bar, k = beat * 4, 0
    while k * bar < dur:
        t0 = k * bar
        for p, s, v in ((0, dum, .95), (.5, tek, .35), (1.5, tek, .5), (2, dum, .7), (3, tek, .5), (3.5, tek, .28)):
            add(t0 + p * beat, s, v)
        add(t0, low, .55)
        for j, q in enumerate(ph[k % 4]):
            if q is not None:
                add(t0 + j * beat / 2 + rng.uniform(0, .012), cache[q], .75)
        k += 1
    t = np.arange(n) / SR
    drone = (np.sin(2 * np.pi * 73.42 * t) + .5 * np.sin(2 * np.pi * 110.1 * t)) * .10
    out = out / np.abs(out).max() * .8 + drone.astype(np.float32)
    g = np.clip(t / .5, 0, 1) * np.clip((tl["dur"] - t) / 1.6, 0, 1)
    for s, v in events(plan, tl)["slap"]:
        g *= 1 - np.clip((t - (s - .32)) / .1, 0, 1) * np.clip((s + .55 - t) / .35, 0, 1)
    _save(out * g * .6, path)
