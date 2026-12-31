#!/usr/bin/env python3
"""mereke.py — мерекелік құттықтау стилі: тірі фото (тереңдік-параллакс) + алтын 2D анимация + ірі тілек сөздер.
Алдымен `matin.py voice PLAN` жүргізіледі. Фотолар: Мәтін/<аты>/NN.jpg + NNd.png (тереңдік).
  raskadrovka PLAN | sample PLAN T0 T1 | render PLAN [--max-mb 90]
"""
import json, math, os, random, subprocess, sys
from multiprocessing import Pool
import cv2, numpy as np, skia

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
FD = os.path.join(HERE, "..", "mereke")
W, H, FPS = 1080, 1920, 30
GOLD, CREAM, RED = 0xFFFFCF70, 0xFFFFF4DC, 0xFFC8283C
TAU = math.tau
sin, cos = math.sin, math.cos
XF = 0.26


def cl(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def ez(x): x = cl(x); return 1 - (1 - x) ** 3
def ss(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x): x = cl(x) - 1; return 1 + 2.2 * x ** 3 + 1.2 * x ** 2
def alpha(c, a): return (int(cl(a) * 255) << 24) | (c & 0xFFFFFF)


def tf(name, wt):
    t = skia.Typeface.MakeFromFile(os.path.join(FD, name))
    c = skia.FontArguments.VariationPosition.Coordinate(0x77676874, wt)
    fa = skia.FontArguments()
    fa.setVariationDesignPosition(skia.FontArguments.VariationPosition(skia.FontArguments.VariationPosition.Coordinates([c])))
    return t.makeClone(fa)


# ---------- сурет салу көмекшілері
def fill(c, a=1.0, blur=0, add=False):
    p = skia.Paint(Color=alpha(c, a), AntiAlias=True)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if add: p.setBlendMode(skia.BlendMode.kPlus)
    return p


def stroke(c, w, a=1.0, blur=0, add=False):
    p = fill(c, a, blur, add); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def part(path, k):
    if k >= 1: return path
    out = skia.Path()
    m = skia.PathMeasure(path, False)
    while True:
        m.getSegment(0, m.getLength() * cl(k), out, True)
        if not m.nextContour(): break
    return out


def glow(cv, path, w=5, k=1.0, c=GOLD, a=1.0):
    if k <= 0 or a <= 0: return
    p = part(path, k)
    cv.drawPath(p, stroke(0xFF3A1606, w * 2.4, a * .45, w * 1.3)); cv.drawPath(p, stroke(c, w * 2.8, a * .5, w * 1.8))
    cv.drawPath(p, stroke(c, w, a)); cv.drawPath(p, stroke(0xFFFFFF, w * .3, a * .55))


def dot(cv, x, y, r, c=GOLD, a=1.0):
    cv.drawCircle(x, y, r * 3, fill(c, a * .35, r * 1.8, True)); cv.drawCircle(x, y, r, fill(0xFFFFF8E8, a))


def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    return p


def horn(x, y, s, d=1, turns=1.35):
    """қошқар мүйіз: түбінен шығып, ішке оралатын қос мүйіз"""
    p = skia.Path()
    for m in (-1, 1):
        pts = []
        for i in range(60):
            u = i / 59; r = s * (1 - .82 * u); th = -math.pi / 2 + m * 0 + u * TAU * turns
            pts.append((x + m * (s * .95 + r * cos(th + math.pi / 2 + math.pi)), y - d * (s * .55 + r * sin(th + math.pi / 2)) ))
        p.moveTo(x, y + d * s * .7)
        p.quadTo(x, y, pts[0][0], pts[0][1])
        for q in pts[1:]: p.lineTo(*q)
    return p


def heart(x, y, s):
    return poly([(x + s * 16 * sin(t) ** 3 / 16, y - s * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 16)
                 for t in [math.pi + i / 90 * TAU for i in range(91)]])


def star(x, y, r, n=5, k=.42, rot=-math.pi / 2):
    p = poly([(x + (r if i % 2 == 0 else r * k) * cos(rot + i * math.pi / n), y + (r if i % 2 == 0 else r * k) * sin(rot + i * math.pi / n)) for i in range(n * 2)])
    p.close(); return p


def twinkle(cv, x, y, r, a, c=0xFFFFF3D0):
    cv.drawPath(star(x, y, r, 4, .16), fill(c, a)); cv.drawCircle(x, y, r * .8, fill(c, a * .35, r * .5, True))


def rays(cv, x, y, R, t, n=14, a=.16, c=GOLD, a0=0, a1=TAU):
    for i in range(n):
        th = a0 + (i + .5) / n * (a1 - a0) + t * .12; w = .05 + .03 * sin(i * 2.3 + t)
        p = poly([(x, y), (x + R * cos(th - w), y + R * sin(th - w)), (x + R * cos(th + w), y + R * sin(th + w))]); p.close()
        pt = fill(c, a * (.6 + .4 * sin(t * 1.7 + i * 1.9)), 10, True)
        sh = skia.GradientShader.MakeRadial((x, y), R, [alpha(c, a), alpha(c, 0)]); pt.setShader(sh)
        cv.drawPath(p, pt)


def bird(cv, x, y, s, f, c=0xFF2A1810, a=1.0, ang=0):
    """қалықтаған құс силуэті; f — қанат қағу фазасы"""
    u = sin(f) * .55; cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, -6)
    for m in (1, -1):
        p.moveTo(0, -7); p.cubicTo(m * 30, -22 - 40 * u, m * 62, -20 - 58 * u, m * 100, 2 - 80 * u)
        p.cubicTo(m * 66, 0 - 36 * u, m * 34, 6 - 14 * u, 0, 11); p.close()
    p.addOval(skia.Rect.MakeLTRB(-9, -26, 9, 26)); p.addCircle(0, -28, 8)
    p.moveTo(-6, 18); p.lineTo(-16, 46); p.lineTo(16, 46); p.lineTo(6, 18); p.close()
    cv.drawPath(p, fill(c, a)); cv.restore()


def yurt(cv, x, y, s, k, t):
    """қазақ киіз үйі: дөңес уық, ою-бау, ағаш есік, шаңырақ"""
    if k <= 0: return
    cv.save(); cv.translate(x, y); q = back(k); cv.scale(s * q, s * q)
    cv.drawOval(skia.Rect.MakeLTRB(-330, -20, 330, 40), fill(0xFF000000, .35, 18))
    cv.drawCircle(0, -140, 300, fill(0xFFFFB347, .25, 90, True))
    b = skia.Path(); b.moveTo(-250, 0); b.lineTo(-262, -150); b.cubicTo(-235, -245, -110, -318, -46, -334); b.lineTo(46, -334)
    b.cubicTo(110, -318, 235, -245, 262, -150); b.lineTo(250, 0); b.close()
    g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-262, 0), (262, 0)], [0xFFCDB894, 0xFFFFF7E6, 0xFFF5E6C8, 0xFFB89C74], [0, .35, .6, 1]))
    cv.drawPath(b, g)
    cv.save(); cv.clipPath(b, doAntiAlias=True)
    for yy, hh, c in ((-172, 44, 0xFFA5202F), (-300, 12, 0xFFA5202F), (-14, 14, 0xFFA5202F)):
        cv.drawRect(skia.Rect.MakeXYWH(-270, yy, 540, hh), fill(c))
        cv.drawRect(skia.Rect.MakeXYWH(-270, yy, 540, 3), fill(GOLD)); cv.drawRect(skia.Rect.MakeXYWH(-270, yy + hh - 3, 540, 3), fill(GOLD))
    for i in range(-5, 6): cv.drawPath(horn(i * 50, -148, 9), stroke(GOLD, 3))
    for i in range(-3, 4):
        if i: cv.drawLine(i * 72, -130, i * 72, -14, stroke(0xFFA5202F, 5, .55))
        cv.drawPath(horn(i * 62, -222, 15), stroke(0xFFA5202F, 4, .8))
    cv.restore()
    cv.drawRect(skia.Rect.MakeXYWH(-52, -146, 104, 146), fill(0xFF6B2A14)); cv.drawRect(skia.Rect.MakeXYWH(-42, -136, 84, 136), fill(0xFFFFB84D))
    cv.drawRect(skia.Rect.MakeXYWH(-42, -136, 84, 136), fill(0xFFFFE9A8, .5 + .2 * sin(t * 5), 14, True))
    for m in (-1, 1): cv.drawRect(skia.Rect.MakeXYWH(-42 if m < 0 else 22, -136, 20, 136), fill(0xFF8C3A1C))
    e = skia.Path(); e.addArc(skia.Rect.MakeLTRB(-48, -368, 48, -304), 180, 180); cv.drawPath(e, stroke(0xFF6B2A14, 7))
    for m in (-20, 0, 20): cv.drawLine(m, -336, m * .8, -364 + abs(m) * .3, stroke(0xFF6B2A14, 4))
    for i in range(5):
        u = (t * .35 + i / 5) % 1; cv.drawCircle(18 * sin(t + i * 2) + u * 40, -370 - 190 * u, 12 + 34 * u, fill(0xFFFFFFFF, .28 * (1 - u) * cl(k * 2 - 1), 12))
    cv.restore()


def shanyrak(cv, x, y, R, k, rot, a=1.0):
    ring = skia.Path(); ring.addCircle(x, y, R); ring.addCircle(x, y, R * .86); glow(cv, ring, 6, k, a=a)
    for j in (0, 1):
        for i in (-1, 0, 1):
            p = skia.Path(); th = rot + j * math.pi / 2; nx, ny = -sin(th), cos(th); o = i * R * .2; L = math.sqrt(max(0, (R * .86) ** 2 - o * o))
            p.moveTo(x + nx * o - cos(th) * L, y + ny * o - sin(th) * L)
            p.quadTo(x + nx * o * 2.0, y + ny * o * 2.0, x + nx * o + cos(th) * L, y + ny * o + sin(th) * L); glow(cv, p, 5, cl(k * 1.6 - .5), a=a)
    for i in range(36):
        th = rot + i / 36 * TAU; q = ez(k * 2 - 1 + .3 * sin(i))
        if q > 0: cv.drawLine(x + R * cos(th), y + R * sin(th), x + R * (1 + .5 * q) * cos(th), y + R * (1 + .5 * q) * sin(th), stroke(GOLD, 4, .7 * a))


def firework(cv, x, y, R, u, c, seed):
    if not 0 < u < 1: return
    r = random.Random(seed); q = 1 - (1 - u) ** 3; a = (1 - u) ** 1.2
    if u < .12: cv.drawCircle(x, y, R * .5, fill(0xFFFFFFFF, .7 * (1 - u / .12), R * .3, True))
    for i in range(64):
        th = r.random() * TAU; v = R * (.35 + .65 * math.sqrt(r.random())); q0 = max(0, q - .16)
        f = lambda z: (x + v * z * cos(th), y + v * z * sin(th) + 190 * u * u)
        cc = c if i % 3 else 0xFFFFF0C0
        cv.drawLine(*f(q0), *f(q), stroke(cc, 9, a * .45, 6, True)); cv.drawLine(*f(q0), *f(q), stroke(cc, 3.4, a)); cv.drawCircle(*f(q), 4, fill(0xFFFFFFFF, a * (.5 + .5 * sin(u * 60 + i))))


FWC = [0xFFFF5A6E, 0xFFFFD35A, 0xFF5AC8FF, 0xFFB47CFF, 0xFF6EF0A0, 0xFFFF9A4A]


def fireworks(cv, t, d=.42, top=300, bot=760, R=(230, 400), seed=0, t0=0):
    n = int(max(0, t - t0) / d) + 1
    for j in range(max(0, n - 6), n):
        r = random.Random(seed * 100 + j)
        firework(cv, r.uniform(170, 910), r.uniform(top, bot), r.uniform(*R), (t - t0 - j * d) / 1.7, FWC[(j + seed) % 6], j + seed * 100)


def garland(cv, t, k=1.0):
    for row, (y0, sag, n, ph) in enumerate(((60, 150, 13, 0), (20, 260, 15, .5))):
        P = [(-40 + 1160 * i / 60, y0 + sag * (1 - (2 * i / 60 - 1) ** 2) + 8 * sin(t * 1.4 + i * .1 + row)) for i in range(61)]
        cv.drawPath(part(poly(P), k), stroke(0xFF2E3B2B, 5))
        for i in range(n):
            u = (i + .5) / n
            if u > k: break
            x, y = P[int(u * 60)]; c = FWC[(i + row) % 6]; b = .45 + .55 * sin(t * 4.5 + i * 2.1 + row) ** 2
            cv.drawCircle(x, y + 22, 58, fill(c, .5 * b, 26, True)); cv.drawOval(skia.Rect.MakeLTRB(x - 13, y + 4, x + 13, y + 42), fill(c, .55 + .45 * b)); cv.drawCircle(x - 3, y + 16, 5, fill(0xFFFFFFFF, .8 * b))


def snow(cv, t, n=70, a=.8, seed=1, c=0xFFFFFFFF, v=1.0):
    r = random.Random(seed)
    for i in range(n):
        z = r.random(); x = r.random() * W; y = (r.random() * H + t * v * (90 + 240 * z)) % (H + 60) - 30; s = 2 + 7 * z * z
        cv.drawCircle((x + 34 * sin(t * .9 + i)) % W, y, s, fill(c, a * (.35 + .65 * z), s * .35 if z < .8 else s * .6))


def dust(cv, t, n=36, seed=3, a=.8):
    r = random.Random(seed)
    for i in range(n):
        x = r.random() * W; z = r.random(); y = H - (r.random() * H + t * (40 + 90 * z)) % (H + 40); b = max(0, sin(t * (1 + 2 * z) + i * 1.7))
        cv.drawCircle(x + 26 * sin(t + i), y, 3 + 9 * z, fill(GOLD, a * .55 * b, 4 + 5 * z, True)); cv.drawCircle(x + 26 * sin(t + i), y, 1.5 + 2 * z, fill(0xFFFFF6D8, a * b))


def steam(cv, t, k, xs=(330, 540, 750), y=760):
    y += 60
    for j, x in enumerate(xs):
        P = [(x + (18 + 40 * u) * sin(u * 7 - t * 2.4 + j * 1.8), y - 460 * u * k) for u in [i / 40 for i in range(41)]]
        cv.drawPath(poly(P), stroke(0xFFFFFFFF, 60, .3, 28)); cv.drawPath(poly(P), stroke(0xFFFFFFFF, 26, .4, 13))


def leaf(cv, x, y, s, ang, c, a=1.0):
    cv.save(); cv.translate(x, y); cv.rotate(ang); p = skia.Path(); p.moveTo(0, 0); p.quadTo(s * .5, -s * .42, s, 0); p.quadTo(s * .5, s * .42, 0, 0)
    cv.drawPath(p, fill(c, a)); cv.drawLine(0, 0, s * .8, 0, stroke(0xFFFFFFFF, 1.6, .4 * a)); cv.restore()


def ornband(cv, k, y0=0, a=1.0):
    """жоғары-төменгі ою жолағы: сызылып шығады"""
    for y, d in ((92 + y0, 1), (H - 92 - y0, -1)):
        for i in range(9):
            q = cl(k * 2.2 - abs(i - 4) * .22); glow(cv, horn(60 + 120 * i, y, 25, d), 4, q, a=a)
        ln = skia.Path(); L = 540 * ez(k * 1.5)
        for o in (-58, 62): ln.moveTo(540 - L, y + o); ln.lineTo(540 + L, y + o)
        glow(cv, ln, 3, 1, a=.8 * a)


# ---------- 30 кадрдың 2D қозғалысы: t — кадр ішіндегі уақыт, d — ұзақтығы
def m0(cv, t, d): snow(cv, t, 110); ornband(cv, t / 1.4)
def m1(cv, t, d): rays(cv, 540, 820, 900, t, a=.3); yurt(cv, 540, 1085, 1.2, t / .8, t); shanyrak(cv, 540, 430, 150, cl((t - .8) / 1.3), t * .35); snow(cv, t, 50, .6)
def m2(cv, t, d):
    r = random.Random(5)
    for i in range(60): twinkle(cv, r.random() * W, r.random() * 1000, 6 + 16 * r.random(), ez(t * 3 - i * .02) * (.4 + .6 * sin(t * 5 + i) ** 2))
    u = cl(t / .9); x, y = -100 + 1300 * u, 180 + 420 * u; cv.drawLine(x - 330, y - 108, x, y, stroke(0xFFFFF3D0, 10, .5, 6, True)); cv.drawLine(x - 260, y - 84, x, y, stroke(0xFFFFFFFF, 4)); dot(cv, x, y, 9)
def m3(cv, t, d):
    r = random.Random(2)
    for i in range(26):
        x = i / 25 * W; hgt = (230 + 330 * (abs(x / W - .5) * 2) ** 2 + 60 * r.random()) * ez(t * 1.7 - r.random() * .35); b = 34 * sin(t * 2.6 + x * .008)
        p = skia.Path(); p.moveTo(x, H + 10); p.quadTo(x, H - hgt * .5, x + b, H - hgt); cv.drawPath(p, stroke(0xFFE8B04B, 5))
        for j in range(7):
            yy = H - hgt + j * 25; xx = x + b * (1 - j * .03)
            for m in (-1, 1): leaf(cv, xx, yy + 14, 34, -90 + m * 34, 0xFFFFC94F if j % 2 else 0xFFFFDF8A)
    dust(cv, t * 2, 44)
def m4(cv, t, d):
    hx, hy, s = 540, 520, 230 * (1 + .06 * max(0, sin(t * 9)) * cl(t * 2 - 1)); k = ez(t / .8); p = heart(hx, hy, s); m = skia.PathMeasure(p, False); L = m.getLength()
    if k > .97: cv.drawPath(p, fill(0xFFFF3B5C, .35 * cl((t - .75) * 5), 24, True))
    for s0, s1 in ((0, .5 * k), (1 - .5 * k, 1)):
        q = skia.Path(); m.getSegment(L * s0, L * s1, q, True); glow(cv, q, 8, 1, 0xFFFF8FA3)
    for i in range(12):
        u = (t * .5 + i / 12) % 1; cv.drawPath(heart(540 + 420 * sin(i * 2.4), 1050 - 900 * u, 14 + 18 * ((i * 7) % 5) / 5), fill(0xFFFF6B86, .8 * (1 - u) * cl(t * 2)))
def m5(cv, t, d):
    for i in range(5):
        u = (t * .55 + i / 5) % 1; R = 70 + 560 * u; cv.drawOval(skia.Rect.MakeLTRB(540 - R, 1130 - R * .26, 540 + R, 1130 + R * .26), stroke(0xFFFFE7B0, 5, (1 - u) * .9 * cl(t * 3)))
    c = skia.Path(); c.addCircle(540, 420, 120); c2 = skia.Path(); c2.addCircle(590, 392, 104); mo = skia.Op(c, c2, skia.PathOp.kDifference_PathOp); q = ez(t * 2)
    cv.drawCircle(520, 430, 210, fill(GOLD, .3 * q, 70, True)); cv.drawPath(mo, fill(0xFFFFE9B0, q))
    for i in range(14): twinkle(cv, 120 + (i * 197) % 860, 230 + (i * 131) % 560, 16, q * sin(t * 4 + i) ** 2)
def m6(cv, t, d):
    r = random.Random(9)
    for i in range(90):   # шашу
        x0 = r.random() * W; v = 520 + 620 * r.random(); y = -80 - r.random() * 620 + v * t + 200 * t * t; x = x0 + 60 * sin(t * 2 + i); a = i * 40 + t * 260 * (1 if i % 2 else -1); c = FWC[i % 6]
        cv.save(); cv.translate(x, y); cv.rotate(a)
        if i % 3 == 0:
            cv.drawOval(skia.Rect.MakeLTRB(-22, -15, 22, 15), fill(c)); [cv.drawPath((lambda p: (p.close(), p)[1])(poly([(m * 18, 0), (m * 42, -16), (m * 42, 16)])), fill(c)) for m in (-1, 1)]; cv.drawOval(skia.Rect.MakeLTRB(-14, -10, 4, -3), fill(0xFFFFFFFF, .6))
        elif i % 3 == 1:
            w = 20 * abs(cos(t * 7 + i)) + 3; cv.drawOval(skia.Rect.MakeLTRB(-w, -20, w, 20), fill(0xFFE9A92F)); cv.drawOval(skia.Rect.MakeLTRB(-w * .7, -14, w * .7, 14), stroke(0xFFFFF0B8, 3))
        else: cv.drawRect(skia.Rect.MakeLTRB(-7, -16, 7, 16), fill(c))
        cv.restore()
def m7(cv, t, d):
    q = ez(t / 1.0); y = 860 - 400 * q; rays(cv, 540, y, 1100, t, 18, .5 * q); cv.drawCircle(540, y, 210, fill(0xFFFFC04D, .55, 80, True)); cv.drawCircle(540, y, 112, fill(0xFFFFE9A8))
    P = [(-20, 1080), (180, 1080), (230, 1030), (270, 1080), (330, 1080), (380, 760), (450, 1220), (520, 930), (570, 1080), (690, 1080), (740, 1000), (790, 1080), (1100, 1080)]; p = poly(P); k = cl(t / 1.1); glow(cv, p, 9, k, 0xFFFF6B6B)
    m = skia.PathMeasure(p, False); pt = m.getPosTan(m.getLength() * k)[0]; dot(cv, pt.x(), pt.y(), 13, 0xFFFF6B6B)
def m8(cv, t, d):
    garland(cv, t + 1, ez(t * 2.2)); snow(cv, t, 50, .7)
    p = star(540, 560, 90 * back(t * 2), 5, .45, -math.pi / 2 + .2 * sin(t * 2)); cv.drawPath(p, fill(GOLD, .5, 40, True)); glow(cv, p, 6)
def m9(cv, t, d): fireworks(cv, t + .25, .24, 260, 900, seed=1)
def m10(cv, t, d):
    s = 90 * back(t * 2) * (1 + .1 * max(0, sin(t * 9))); cv.drawCircle(400, 1070, 240, fill(0xFFFF9AA8, .35 * cl(t * 2), 90, True)); p = heart(400, 860, s); cv.drawPath(p, fill(0xFFFF4D6D, .9)); glow(cv, p, 5, 1, 0xFFFFC2CC)
    for i in range(16):
        u = (t * .55 + i / 16) % 1; cv.drawPath(heart(400 + 330 * sin(i * 1.9 + u * 2) * u, 1000 - 860 * u, 12 + (i * 7) % 24), fill([0xFFFF6B86, 0xFFFFB3C0, GOLD][i % 3], (1 - u) * cl(t * 3)))
def muiz(x, y, s, d=1):
    """қос қошқар мүйіз (жоғары-төмен) + ортасында ромб — шапанның ірі оюы"""
    p = horn(x, y - s * .55, s, d); p.addPath(horn(x, y + s * .55, s, -d)); r = s * .42; p.addPath(poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y), (x, y - r)])); return p


def shapan(cv, x, y, s, k, t):
    """қазақ шапаны: белі қиылмаған, кең, ұзын, алды ашық, өңірі мен етегі оюлы; үстінде айыр қалпақ"""
    if k <= 0: return
    q = back(k); o = ez(k * 1.2 - .2); cv.save(); cv.translate(x, y); cv.scale(s * q, s * q); cv.drawOval(skia.Rect.MakeLTRB(-430, -420, 430, 480), fill(0xFFFFC04D, .5, 110, True))
    NAVY, DK = 0xFF14357F, 0xFF0B1F52
    def velvet(p, x0, x1):
        g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(x0, 0), (x1, 0)], [0xFF0E2A6B, 0xFF1E4DAE, 0xFF143A8C, 0xFF2456BC, 0xFF0C2358], [0, .25, .5, .75, 1])); cv.drawPath(p, fill(0xFF000000, .4, 16)); cv.drawPath(p, g)
    def band(l, tp, r, bt): cv.drawRect(skia.Rect.MakeLTRB(l, tp, r, bt), fill(GOLD)); cv.drawRect(skia.Rect.MakeLTRB(l, tp + 7, r, bt - 7), fill(DK))
    for m in (-1, 1):   # кең, түзу жең
        cv.save(); cv.translate(m * 178, -262); cv.rotate(-m * (6 + 20 * o)); p = skia.Path(); p.moveTo(-m * 60, -30); p.lineTo(m * 58, -8); p.lineTo(m * 84, 470); p.lineTo(-m * 84, 470); p.close(); velvet(p, -84, 84)
        cv.save(); cv.clipPath(p, doAntiAlias=True); band(-100, 384, 100, 470); [cv.drawPath(horn(i * 52, 428, 20), stroke(GOLD, 5)) for i in (-1, 0, 1)]; cv.restore(); cv.drawPath(muiz(m * 26, 272, 27), stroke(GOLD, 5)); cv.restore()
    L = skia.Path(); L.moveTo(-60, -318); L.lineTo(60, -318); L.lineTo(74, 470); L.lineTo(-74, 470); L.close(); cv.drawPath(L, fill(0xFF7E1024))   # ішкі астары
    for i in range(-2, 3): cv.drawLine(i * 24, -300, i * 26, 470, stroke(0xFF4E0814, 3, .6))
    for m in (-1, 1):   # екі өңірі, белсіз түзу пішім
        P = skia.Path(); P.moveTo(m * 52, -330); P.quadTo(m * 150, -318, m * 236, -276); P.lineTo(m * 262, 100); P.lineTo(m * 288, 480); P.lineTo(m * 66, 480); P.lineTo(m * 44, -120); P.close(); velvet(P, 40 * m, 290 * m)
        cv.save(); cv.clipPath(P, doAntiAlias=True); band(-300, 392, 300, 480); [cv.drawPath(horn(m * (96 + i * 58), 438, 21), stroke(GOLD, 5)) for i in range(4)]
        e = skia.Path(); e.moveTo(m * 52, -340); e.lineTo(m * 44, -120); e.lineTo(m * 66, 490); cv.drawPath(e, stroke(GOLD, 104)); cv.drawPath(e, stroke(DK, 90))   # өңір жиегі
        for i in range(11): cv.save(); cv.translate(m * (74 - 6 * (i < 3) + i * 1.4), -285 + i * 64); cv.rotate(m * 90); cv.drawPath(horn(0, 0, 14), stroke(GOLD, 4)); cv.restore()
        cv.restore(); glow(cv, muiz(m * 172, -140, 42), 7, k * 1.5 - .3); glow(cv, muiz(m * 184, 210, 46), 7, k * 1.5 - .45)
    c = skia.Path(); c.moveTo(-64, -322); c.quadTo(0, -372, 64, -322); cv.drawPath(c, stroke(GOLD, 42)); cv.drawPath(c, stroke(DK, 28))   # жаға
    # айыр қалпақ
    cv.save(); cv.translate(0, -400 - 60 * (1 - ez(k * 1.3 - .3)))
    h = skia.Path(); h.moveTo(-104, 0); h.cubicTo(-98, -92, -52, -170, 0, -196); h.cubicTo(52, -170, 98, -92, 104, 0); h.close(); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-104, 0), (104, 0)], [0xFFD9CDB4, 0xFFFFFBF0, 0xFFF6EDD8, 0xFFC9B994])); cv.drawPath(h, fill(0xFF000000, .4, 14)); cv.drawPath(h, g)
    cv.drawLine(0, -194, 0, -20, stroke(DK, 5)); cv.drawPath(horn(-46, -72, 20), stroke(NAVY, 5)); cv.drawPath(horn(46, -72, 20), stroke(NAVY, 5)); cv.drawCircle(0, -200, 9, fill(GOLD))
    for m in (-1, 1):   # екіге айырылған қайырма
        b = skia.Path(); b.moveTo(m * 5, 14); b.lineTo(m * 16, -40); b.quadTo(m * 80, -34, m * 152, -66); b.quadTo(m * 140, 6, m * 100, 26); b.quadTo(m * 50, 34, m * 5, 14); b.close(); cv.drawPath(b, fill(NAVY)); cv.drawPath(b, stroke(GOLD, 5)); cv.drawPath(horn(m * 70, -6, 14), stroke(GOLD, 4))
    cv.restore(); [twinkle(cv, xx, yy, 34, max(0, sin(t * 5 + xx))) for xx, yy in ((-190, -250), (180, 60), (0, -590), (230, 380), (-250, 330))]; cv.restore()
def m11(cv, t, d): rays(cv, 540, 640, 1300, t, 20, .5); shapan(cv, 540, 740, .86, t / .5, t); dust(cv, t * 2, 44)
def mcity(cv, t, d): rays(cv, 540, 420, 1300, t, 18, .35); [bird(cv, 60 + 520 * t + i * 80, 900 - 170 * t - abs(i - 2) * 60, .5, t * 9 + i, 0xFFFFFFFF, .95, 60) for i in range(5)]; snow(cv, t, 60, .7)
def m5b(cv, t, d):
    for i in range(5): u = (t * .7 + i / 5) % 1; R = 60 + 560 * u; cv.drawOval(skia.Rect.MakeLTRB(540 - R, 1050 - R * .24, 540 + R, 1050 + R * .24), stroke(0xFFFFE7B0, 5, (1 - u) * cl(t * 4)))
    snow(cv, t, 80); ornband(cv, t / .7)
def mrug(cv, t, d): cv.drawCircle(540, 620, 480, fill(0xFF1A0508, .62, 120)); shanyrak(cv, 540, 620, 260, t / .8, t * .6); dust(cv, t * 2, 50)
def m15b(cv, t, d): steam(cv, t, ez(t * 2), (400, 560), 560); dust(cv, t, 40)
def mrise(cv, t, d):
    rays(cv, 330, 1500, 1900, t, 20, .4, a0=math.pi, a1=TAU)
    for i in range(7): bird(cv, 200 + i * 110 + 60 * t, 900 - 320 * t - abs(i - 3) * 70, .62, t * 9 + i, 0xFFFFFFFF, .98, 15)
def m16b(cv, t, d):
    for i in range(30): u = (t * .5 + i * .618) % 1; twinkle(cv, (i * 223) % W, 1300 - 1200 * u, 14 + i % 4 * 6, sin(u * math.pi))
    p = star(540, 560, 200 * back(t / .5), 8, .62, t * .4); glow(cv, p, 7); q = skia.Path(); q.addCircle(540, 560, 120 * ez(t * 2)); glow(cv, q, 5)
def mleaf(cv, t, d):
    rays(cv, 540, 700, 1300, t, 18, .35)
    for i in range(44): u = (t * .4 + (i * .618) % 1) % 1; leaf(cv, (i * 173) % W + 80 * sin(t * 2 + i), -60 + 2000 * u, 50 + i % 3 * 12, t * 140 + i * 50, [0xFFFFC94F, 0xFFF08A3C, 0xFFFFE08A][i % 3], .95)
def m20b(cv, t, d):
    for i in range(14):
        x = (i * 191) % 1000 + 40; y = -120 - (i * 257) % 700 + 900 * t + 260 * t * t; cv.save(); cv.translate(x, y); cv.rotate(t * 160 + i * 40); s = 30 + i % 3 * 8; cv.drawCircle(-s * .35, 0, s, fill(0xFFE8283F)); cv.drawCircle(s * .35, 0, s, fill(0xFFE8283F)); cv.drawCircle(-s * .6, -s * .4, s * .25, fill(0xFFFFFFFF, .75)); cv.drawLine(0, -s * .7, 6, -s * 1.4, stroke(0xFF5B3A1A, 6)); leaf(cv, 4, -s * 1.1, s * 1.1, -20, 0xFF7BC96F); cv.restore()
    dust(cv, t * 2, 40)
def mfly(cv, t, d): rays(cv, 540, 260, 1400, t, 18, .4); [bird(cv, x + v * t, y - w * t, s, t * 5 + x, 0xFF1A0F08, 1, a) for x, y, s, v, w, a in ((120, 900, 2.5, 330, 270, 40), (780, 640, 1.2, 120, 160, 25), (420, 420, .8, 160, 60, 40))]
def m22b(cv, t, d): m22(cv, t + 3, d)
def mdome(cv, t, d): rays(cv, 540, 960, 1300, t * 2, 24, .5); shanyrak(cv, 540, 820, 330, t / .8, t * .5); dust(cv, t * 2, 50)
def m4b(cv, t, d):
    s = 260 * back(t * 2.2) * (1 + .07 * max(0, sin(t * 9))); p = heart(540, 640, s); cv.drawPath(p, fill(0xFFFF3B5C, .55, 60, True)); cv.drawPath(p, fill(0xFFF0304F, .92)); glow(cv, p, 7, 1, 0xFFFFD98A)
    glow(cv, horn(540, 660, s * .28), 8, cl(t * 1.6 - .3)); [cv.drawPath(heart(540 + 460 * sin(i * 2.4), 1250 - 1150 * ((t * .7 + i / 14) % 1), 14 + i % 4 * 6), fill(0xFFFFB3C0, .9 * (1 - (t * .7 + i / 14) % 1))) for i in range(14)]
def mram(cv, t, d): rays(cv, 540, 200, 1500, t, 18, .3); ornband(cv, t / .7); dust(cv, t * 2, 44); m22b(cv, t, d) if False else None
def mconf(cv, t, d): fireworks(cv, t + .5, .22, 220, 900, seed=4); m6(cv, t + .5, d)
def m12(cv, t, d):
    for i in range(4):
        u = (t * .5 + i / 4) % 1; cv.drawCircle(700, 560, 90 + 760 * u, stroke(GOLD, 6, .55 * (1 - u) * cl(t * 3), 5, True))
    rays(cv, 700, 560, 1000, t, 16, .28 * cl(t * 2))
    for i in range(46):
        u = (t * .45 + (i * .618) % 1) % 1; dot(cv, 700 + (120 + 520 * u) * sin(i * 2.4 + u * 1.5), 620 - 640 * u + 200 * sin(i), 3 + 4 * (i % 3) / 2, a=(1 - u) * cl(t * 3))
def m13(cv, t, d):
    rays(cv, 540, 780, 1100, t, 16, .3)
    for i in range(34):
        r = random.Random(i); x = r.random() * W; y = (r.random() * 1500 + t * 620) % 1500 - 60; w = 34 * abs(cos(t * 5 + i)) + 3; a = cl((1300 - y) / 300)
        cv.drawOval(skia.Rect.MakeLTRB(x - w, y - 34, x + w, y + 34), fill(0xFFD9901E, a)); cv.drawOval(skia.Rect.MakeLTRB(x - w * .86, y - 30, x + w * .86, y + 30), fill(0xFFFFD567, a)); cv.save(); cv.translate(x, y); cv.scale(w / 34, 1); cv.drawPath(horn(0, 4, 8), stroke(0xFFA8650F, 3, a)); cv.restore()
def m14(cv, t, d):
    q = ez(t * 1.6); c = skia.Path(); c.addCircle(500, 470, 150); c2 = skia.Path(); c2.addCircle(562, 440, 128); mo = skia.Op(c, c2, skia.PathOp.kDifference_PathOp)
    cv.drawCircle(500, 470, 300, fill(GOLD, .22 * q, 90, True)); cv.drawPath(mo, fill(0xFFFFE7A6, q)); glow(cv, mo, 3, q, a=.6); p = star(640, 440, 52 * back(t * 2 - .6)); cv.drawPath(p, fill(0xFFFFF0C0)); pass
    R_ = random.Random(6)
    for i in range(22): twinkle(cv, R_.random() * W, 60 + R_.random() * 700, 9 + i % 5 * 4, q * sin(t * 3 + i * 1.3) ** 2)
    for i in range(5): bird(cv, -200 + 520 * t + i * 90, 820 - 60 * t - abs(i - 2) * 46, .42, t * 9 + i, 0xFFFFFFFF, .95, 60)
def m15(cv, t, d): steam(cv, t, ez(t)); ornband(cv, t / 1.2); dust(cv, t, 40)
def m16(cv, t, d):
    k = ez(t / 1.6); rays(cv, 540, 1230, 1500, t, 20, .4 * k, a0=math.pi, a1=TAU)
    for x, c in ((400, GOLD), (680, 0xFF9FE0FF)):
        p = skia.Path(); p.addCircle(x, 620, 235); cv.drawPath(p, fill(c, .12 * k, 40, True)); glow(cv, p, 9, k, c)
    for i in range(40): th = i / 40 * TAU + t * .5; x = 400 if i % 2 else 680; dot(cv, x + 235 * cos(th), 620 + 235 * sin(th), 4, a=cl(t - .8) * sin(t * 3 + i) ** 2)
def m17(cv, t, d):
    X = [(180, 1290, .56), (430, 1215, .4), (650, 1185, .32), (885, 1260, .48)]; p = skia.Path(); p.moveTo(180, 1070)
    for i in range(3): p.quadTo((X[i][0] + X[i + 1][0]) / 2, 720, X[i + 1][0], X[i + 1][1] - 390 * X[i + 1][2])
    glow(cv, p, 6, cl(t / 1.4)); [yurt(cv, x, y, s, (t - .3 * i) / .5, t + i) for i, (x, y, s) in enumerate(X)]; shanyrak(cv, 540, 420, 160, cl(t / 1.0), t * .5)
def m18(cv, t, d):
    for i in range(6):
        u = (t * .5 + i / 6) % 1; R = 120 + 900 * u; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(540 - R, 1080 - R * .7, 540 + R, 1080 + R * .7), 180, 180); glow(cv, p, 6, 1, a=(1 - u) * .8 * cl(t * 3))
    for i in range(9): bird(cv, 80 + 430 * t + abs(i - 4) * -50 + 200, 640 - 90 * t + (i - 4) * 62, .55, t * 8 + i * .7, 0xFFFFFFFF, .95, 75)
def m19(cv, t, d):
    im = photo19(); q = back(t / .7); cv.save(); cv.translate(540, 760); cv.rotate(-2.2 + 1.2 * sin(t)); z = q * (1 + .02 * t); cv.scale(z, z); w, h = im.width(), im.height(); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    o = r.makeOutset(34, 34); cv.drawRect(o.makeOffset(10, 24), fill(0xFF000000, .5, 26)); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(o.left(), o.top()), (o.right(), o.bottom())], [0xFF8A5A12, 0xFFFFE9A6, 0xFFC98A25, 0xFFFFF0BD, 0xFF8A5A12])); cv.drawRect(o, g); cv.drawImageRect(im, r, skia.SamplingOptions(skia.CubicResampler.Mitchell())); cv.drawRect(r, stroke(0xFF6B430C, 4))
    for sx in (-1, 1):
        for sy in (-1, 1): cv.save(); cv.translate(sx * (w / 2 + 6), sy * (h / 2 + 6)); cv.rotate(45 * sx * (1 if sy < 0 else -1) + (180 if sy > 0 else 0)); glow(cv, horn(0, 0, 26), 5, cl(t - .5)); cv.restore()
    cv.restore()
    for i in range(26):
        u = (t * .22 + (i * .618) % 1) % 1; leaf(cv, (i * 173) % W + 70 * sin(t * 1.5 + i), -60 + 2000 * u, 46, t * 90 + i * 50, [0xFFFFC94F, 0xFFE8743B, 0xFFFFE08A][i % 3], .9)
def m20(cv, t, d):
    for m in (-1, 1):
        p = skia.Path(); x = 540 + m * 560; p.moveTo(x, 1300); p.cubicTo(540 + m * 480, 900, 540 + m * 520, 520, 540 + m * 60, 300); k = ez(t / 1.4); glow(cv, p, 8, k); me = skia.PathMeasure(p, False); L = me.getLength()
        for i in range(16):
            u = .06 + i * .058
            if k > u:
                pt = me.getPosTan(L * u)[0]; g = back((k - u) * 6); leaf(cv, pt.x(), pt.y(), 76 * g, (-90 + m * (55 if i % 2 else -40)) + 8 * sin(t * 2 + i), [0xFF7BC96F, GOLD, 0xFFB5E08A][i % 3])
                if i % 4 == 2: cv.drawCircle(pt.x(), pt.y() + 40 * g, 27 * g, fill(0xFFE23B4E)); cv.drawCircle(pt.x() - 9, pt.y() + 32 * g, 7 * g, fill(0xFFFFFFFF, .7))
    dust(cv, t, 40)
def m21(cv, t, d):
    r = random.Random(4)
    for i in range(26): y = r.random() * 1500; u = (t * (1.1 + r.random()) + r.random()) % 1; x = 1250 - 1500 * u; cv.drawLine(x, y, x + 260, y - 24, stroke(0xFFFFFFFF, 4, .55, 2))
    rays(cv, 900, 160, 1500, t, 16, .4, 0xFFFFD98A); [bird(cv, 930 - 190 * t + i * 120, 1000 - 170 * t + i * 60, .8 - i * .13, t * 6 + i, 0xFF20130A, .95, -55) for i in range(3)]
def m22(cv, t, d):
    for i in range(40):
        u = (t * .2 + (i * .618) % 1) % 1; leaf(cv, (i * 211) % W + 90 * sin(t + i), -60 + 2000 * u, 26 + i % 4 * 7, t * 80 + i * 37, [0xFFFFC7D6, 0xFFFFFFFF, 0xFFFFE3B8][i % 3], .92)
    for j in range(3):
        x, y = (190, 420, 900)[j] + 60 * sin(t * 1.3 + j * 2), (520, 260, 330)[j] + 60 * cos(t * 1.7 + j); f = abs(sin(t * 11 + j)) * .85 + .15
        cv.save(); cv.translate(x, y); cv.rotate(20 * sin(t + j)); cv.scale(1.3, 1.3); cv.drawCircle(0, 0, 60, fill(GOLD, .3, 26, True))
        for m in (-1, 1): cv.drawOval(skia.Rect.MakeLTRB(min(0, m * 54 * f), -46, max(0, m * 54 * f), 8), fill(0xFFFFB3C9)); cv.drawOval(skia.Rect.MakeLTRB(min(0, m * 38 * f), 0, max(0, m * 38 * f), 36), fill(0xFFFFE08A))
        cv.drawOval(skia.Rect.MakeLTRB(-4, -30, 4, 30), fill(0xFF5B2B1A)); cv.restore()
def m23(cv, t, d):
    k = ez(t / 1.5); rays(cv, 760, 850, 1200, t, 18, .45 * k)
    for w, a in ((90, .25), (26, .6)):
        for i in range(60):
            u = i / 59
            if u > k: break
            x = 470 + 310 * ss(u) - 60 * sin(u * 3.1); y = 1920 - 1060 * (1 - (1 - u) ** 2.0); cv.drawCircle(x, y, w * (1 - u) + 4, fill(GOLD, a * (.35 + .65 * max(0, sin(u * 16 - t * 7))), w * .35 + 2, True))
    cv.drawCircle(760, 850, 130 * k, fill(0xFFFFF3D0, .8 * k, 60, True)); [bird(cv, 160 + 260 * t + i * 80, 480 - 40 * t + abs(i - 1) * 40, .5, t * 8 + i, 0xFFFFFFFF, .95, 70) for i in range(3)]
def m24(cv, t, d):
    rays(cv, 540, 640, 1300, t, 22, .38 * cl(t * 1.5), 0xFFFFE6A8)
    for i in range(70):
        u = (t * .32 + (i * .618) % 1) % 1; dot(cv, 540 + 500 * (2 * random.Random(i).random() - 1) * (1 - .5 * u) + 20 * sin(t * 2 + i), 1750 - 1700 * u, 3 + i % 4 * 1.6, a=sin(u * math.pi) * cl(t * 2))
def m25(cv, t, d): steam(cv, t, ez(t), (250, 540, 830), 800); ornband(cv, t / 1.2); dust(cv, t, 30)
def m26(cv, t, d):
    k = ez(t / 1.1); s = 270 * (1 + .05 * max(0, sin(t * 7))); p = heart(540, 520, s); cv.drawPath(p, fill(0xFFFF9A3D, .4 * k, 50, True)); m = skia.PathMeasure(p, False)
    for i in range(110):
        q = m.getPosTan(m.getLength() * i / 110)[0]; r = random.Random(i); a = r.random() * TAU; D = 900 * (1 - k); dot(cv, q.x() + D * cos(a) + 5 * sin(t * 4 + i), q.y() + D * sin(a), 5, a=.5 + .5 * sin(t * 5 + i) ** 2)
def m27(cv, t, d): fireworks(cv, t + .3, .22, 220, 950, seed=2); garland(cv, t + 2, 1)
def m28(cv, t, d):
    rays(cv, 930, 120, 1500, t, 18, .4); k = ss(t / 1.5); x = 1150 - 480 * k; y = 160 + 545 * k + 70 * sin(t * 3) * (1 - k); land = k >= 1
    bob = 5 * sin(t * 5) if land else 0; cv.save(); cv.translate(x, y + bob); cv.scale(-1.5, 1.5); br, li = 0xFF9A6B3C, 0xFFF3DDB8     # бозторғай
    cv.drawPath((lambda p: (p.close(), p)[1])(poly([(-34, 0), (-92, -14), (-88, 8)])), fill(0xFF6E4722)); cv.drawOval(skia.Rect.MakeLTRB(-44, -26, 40, 28), fill(br)); cv.drawOval(skia.Rect.MakeLTRB(-28, -2, 38, 27), fill(li)); cv.drawCircle(40, -26, 22, fill(br)); cv.drawCircle(46, -18, 12, fill(li))
    cv.drawPath((lambda p: (p.close(), p)[1])(poly([(28, -44), (16, -66), (42, -48)])), fill(0xFF6E4722)); op = 7 * abs(sin(t * 9)); cv.drawPath((lambda p: (p.close(), p)[1])(poly([(60, -30), (82, -26 - op), (60, -22)])), fill(0xFFE8A33A)); cv.drawPath((lambda p: (p.close(), p)[1])(poly([(60, -26), (78, -22 + op), (58, -18)])), fill(0xFFC9832A)); cv.drawCircle(46, -31, 4.5, fill(0xFF1A0F08)); cv.drawCircle(47.5, -32.5, 1.6, fill(0xFFFFFFFF))
    f = 0 if land else sin(t * 22); w = skia.Path(); w.moveTo(18, -12); w.quadTo(-10, -20 - 95 * f, -66, 6 - 80 * f) if not land else w.quadTo(-10, -30, -66, 4); w.quadTo(-20, 22, 18, -12); w.close(); cv.drawPath(w, fill(0xFF6E4722)); cv.drawPath(w, stroke(li, 2.5, .7))
    if land: [cv.drawLine(a, 26, a, 44, stroke(0xFF5B3A1A, 4)) for a in (-4, 12)]
    cv.restore()
    for i in range(6):
        u = (t * .5 + i / 6) % 1; a = (1 - u) * cl(t - .4); nx, ny = x - 110 - 260 * u, y - 60 - 260 * u + 40 * sin(u * 8 + i); cv.drawOval(skia.Rect.MakeXYWH(nx, ny, 28, 20), fill(GOLD, a)); cv.drawLine(nx + 26, ny + 8, nx + 26, ny - 48, stroke(GOLD, 5, a)); cv.drawLine(nx + 26, ny - 48, nx + 46, ny - 30, stroke(GOLD, 5, a))
    for i in range(18):
        u = ez(t * 1.2 - i * .04); xx = 30 + i * 60; yy = 1920 - 130 * u - 60 * abs(sin(i * 1.7)); cv.drawLine(xx, 1920, xx, yy, stroke(0xFF4F9A3C, 6)); [cv.drawCircle(xx + 15 * u * cos(j * TAU / 5), yy + 15 * u * sin(j * TAU / 5), 12 * u, fill([0xFFE8344A, 0xFFFFD35A, 0xFFFFFFFF][i % 3])) for j in range(5)]; cv.drawCircle(xx, yy, 8 * u, fill(0xFFFFB300))
def m29(cv, t, d): fireworks(cv, t + .5, .3, 220, 900, seed=3); ornband(cv, t / 1.2); dust(cv, t, 40)


PAIR = set(range(3, 15))
KEY = set("шаңырақтың Жаңа Баршаңызға... қанағатшылық бақытын Шаңырақтарыңыз өрісіңіз Ата-аналық еселеп мәуелі жемісті Ұлдарыңыз қырандай Қыздарыңыз періштедей еліктей Қыдыр Пір Бекет Алла қабыл Дастархандарыңыз жүректеріңіз әділіне жылдарыңыз құтты бозторғай".split())
# түс реңі (B,G,R көбейткіш) және күңгірттеу
G = {}
G.update({0: (1.08, 1, .98, .92), 1: (1, 1, 1.03, .95), 2: (1.15, .9, .85, .65), 5: (1.12, 1.02, .92, .95), 7: (1.02, .98, 1.04, .95), 6: (1, 1, 1.05, 1.2), 9: (1, 1, 1, 1.05), 11: (1.02, .98, 1.03, 1), 13: (.8, .95, 1.12, .9), 14: (1.02, .97, 1.03, .9), 16: (1.02, 1, 1.03, 1.1), 17: (1, .98, 1.05, .95), 18: (.95, 1.02, 1.03, 1), 19: (.75, .85, 1.05, .8), 21: (1.08, .96, .92, .92), 23: (1, 1, 1.02, 1), 24: (.9, .97, 1.08, .95), 15: (.9, .98, 1.05, .95), 25: (.92, .98, 1.06, 1), 27: (1.1, 1, 1, 1.15), 29: (1.05, .9, 1, .85)})
ST = {}


def photo19():
    if "p19" not in ST: ST["p19"] = skia.Image.open(os.path.join(ST["dir"], "19p.jpg"))
    return ST["p19"]


def init(plan):
    cv2.setNumThreads(1)
    P = json.load(open(plan, encoding="utf-8")); T = json.load(open(os.path.join(ROOT, ".matin", P["name"], "timeline.json")))
    ST.update(P=P, dir=os.path.join(os.path.dirname(os.path.abspath(plan)), P["name"]), pf=tf("playfair.ttf", 800), mf=tf("mont.ttf", 700))
    S = T["scenes"]; st = [max(0, s["s"] - .16) for s in S] + [70.6]; st[0] = 0
    for i, x in enumerate(S):
        for w in x['words']: w['s'] = min(w['s'], st[i + 1] - .5)
    sh = []
    for i, im, m, w in P["shots"]:
        x = st[i] if w == 0 else (st[i] + 2.2 if w == 99 else S[i]["words"][w]["s"] - .08)
        sh.append((x, i, im, globals()[m]))
    ST.update(S=S, st=st, dur=75.0, im={}, sh=sh)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ST["xy"] = (xx, yy)
    v = 1 - .32 * np.clip(np.hypot((xx - 540) / 800, (yy - 860) / 1250) - .55, 0, 1); s = 1 - .6 * np.clip((yy - 1020) / 420, 0, 1) ** 1.2
    ST["vig"] = (v * s)[..., None].astype(np.float32)


def loadimg(i):
    if i not in ST["im"]:
        if len(ST["im"]) > 3: ST["im"].pop(next(iter(ST["im"])))
        f = os.path.join(ST["dir"], i); d = cv2.imread(f + "d.png", 0); d = cv2.resize(d, (1240, 2200), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
        ST["im"][i] = (cv2.imread(f + ".jpg"), d)
    return ST["im"][i]


def bg(n, t, d):
    key = ST['sh'][n][2]; im, dep = loadimg(key); i = n; gk = int(key) if key.isdigit() else -1; xx, yy = ST["xy"]; u = t / max(d, 1.2); e = ss(cl(u)) * .6 + .4 * u
    z = (1.12 - .10 * e) if i % 2 else (1.0 + .10 * e); z = 1.12 / (z * (1 + .16 * (1 - ez(t / .4))))   # кіргенде серпінді наезд
    if d > 1.45: z /= 1 + .13 * ez((t - d * .5) / .28)      # ұзақ кадрдың ортасында серпінді жақындату
    X = 620 + (xx - 540) * z; Y = 1100 + (yy - 960) * z; D = cv2.remap(dep, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - .45
    m = [(1, .15), (-1, .1), (.2, -1), (-.2, 1)][i % 4]; a = 84 * (e - .5)
    X += D * a * m[0] + 6 * D * sin(t * 1.3); Y += D * a * m[1]
    f = cv2.remap(im, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    g = G.get(gk, (.97, .99, 1.04, .98)); f *= np.array(g[:3], np.float32) * g[3]
    l = f.mean(2, keepdims=True); f = l + (f - l) * 1.42; f = 255 * (f.clip(0, 255) / 255) ** .92
    return np.clip(f * ST["vig"], 0, 255)


def txt(cv, s, x, y, font, k, gold, shine=None, a=1.0):
    """сөз: астынан көтеріліп, үлкейіп шығады; алтын градиент + жылтыр жүгіреді"""
    if k <= 0: return
    w = font.measureText(s); q = back(k); cv.save(); cv.translate(x + w / 2, y + 46 * (1 - ez(k))); cv.scale(.72 + .28 * q, .72 + .28 * q); al = cl(k * 2.5) * a; z = font.getSize()
    cv.drawString(s, -w / 2, 5, font, fill(0xFF1A0508, .85 * al, z * .09))
    if gold: cv.drawString(s, -w / 2, 0, font, fill(0xFFFFA52E, .42 * al, z * .16, True))
    p = fill(CREAM, al)
    if gold: p.setShader(skia.GradientShader.MakeLinear([(0, -z * .8), (0, z * .2)], [0xFFFFF6D0, 0xFFFFD267, 0xFFF0A32C, 0xFFFFE59A], [0, .45, .75, 1])); p.setAlphaf(al)
    cv.drawString(s, -w / 2, 0, font, p)
    if shine is not None and 0 < shine < 1:
        X = -w / 2 - 80 + (w + 160) * shine; p = fill(0xFFFFFFFF); p.setShader(skia.GradientShader.MakeLinear([(X - 60, 0), (X + 60, 30)], [0x00FFFFFF, 0xEEFFFFFF, 0x00FFFFFF])); cv.drawString(s, -w / 2, 0, font, p)
    cv.restore()


def text(cv, i, T, tl, d):
    if i == 29:
        k = tl / .7; f = skia.Font(ST["pf"], 250); w = f.measureText("2027"); txt(cv, "2027", 540 - w / 2, 1130, f, k, True, tl / 1.3 - .5)
        f = skia.Font(ST["pf"], 88)
        for j, s in enumerate(("Жаңа жылдарыңыз", "құтты болсын!")): w = f.measureText(s); txt(cv, s, 540 - w / 2, 1290 + j * 108, f, (tl - .35 - j * .2) / .5, j == 1, tl / 1.3 - .9)
        f = skia.Font(ST["pf"], 54); s = "Жақындарыңызға жолдаңыз"; w = f.measureText(s); txt(cv, s, 540 - w / 2, 1560, f, (tl - 1.1) / .5, False); cv.drawPath(heart(540, 1625, 20 * (1 + .15 * sin(tl * 7))), fill(0xFFFF5A72, cl(tl * 2 - 2.4))); return
    W_ = ST["S"][i]["words"]
    if i in PAIR:
        ws = [(w["w"].strip(",.… "), w["s"]) for w in W_]; j = next(n for n, w in enumerate(ws) if w[0] in ("пен", "мен", "менен"))
        L = [" ".join(w[0] for w in ws[:j]).upper(), ws[j][0], " ".join(w[0] for w in ws[j + 1:]).upper()]; t0 = [ws[0][1], ws[j][1], ws[j + 1][1]]
        y = 1330
        for n, s in enumerate(L):
            f = skia.Font(ST["pf"], 74 if n == 1 else 190); f.setSubpixel(True)
            if n != 1:
                w = f.measureText(s); f.setSize(min(190, 190 * 900 / w))
            z = f.getSize(); y += 0 if n == 0 else (78 if n == 1 else z * .86 + 8); w = f.measureText(s); txt(cv, s, 540 - w / 2, y, f, (T - t0[n] + .1) / .32, n != 1, (T - t0[n] - .15) / .7)
        return
    sz = 84 if len(W_) <= 6 else 74; f = skia.Font(ST["pf"], sz); f.setSubpixel(True); sp = f.measureText(" "); L = [[]]; cw = 0
    for w in W_:
        ww = f.measureText(w["w"])
        if L[-1] and cw + sp + ww > 900: L.append([]); cw = 0
        cw += ww + (sp if L[-1] else 0); L[-1].append((w, ww))
    y = (1540 if i == 17 else 1440) - (len(L) - 1) * sz * .6
    for row in L:
        x = 540 - (sum(r[1] for r in row) + sp * (len(row) - 1)) / 2
        for w, ww in row:
            key = w["w"].strip(",!") in KEY or w["w"] in KEY; txt(cv, w["w"], x, y, f, (T - w["s"] + .1) / .3, key, (T - w["s"] - .1) / .7 if key else None); x += ww + sp
        y += sz * 1.28


def frame(T):
    SH = ST["sh"]; n = max(k for k, x in enumerate(SH) if x[0] <= T); s, i, _, mo = SH[n]; e = SH[n + 1][0] if n + 1 < len(SH) else ST["dur"]; tl = T - s; f = bg(n, tl, e - s); ps = SH[n - 1][0] if n else 0
    new = n == 0 or SH[n - 1][1] != i; X_ = XF if new else .2; pm = SH[n - 1][3] if n else None
    if n and tl < X_:
        x = ss(tl / X_); p = bg(n - 1, T - ps, s - ps); xx, yy = ST["xy"]
        if new: g = x * 1.5 * W - (xx if n % 2 else W - xx) - .12 * yy + 60; sw = np.clip(g / 240, 0, 1)[..., None]
        else: sw = np.clip((x * 1500 - np.hypot(xx - 540, yy - 800) + 60) / 200, 0, 1)[..., None]      # сөйлем ішінде — ортадан ашылатын шеңбер
        f = p * (1 - sw) + f * sw + np.array([70, 170, 255], np.float32) * (4 * sw * (1 - sw)) * .75
    f = np.clip(f, 0, 255).astype(np.uint8); b = np.dstack([f, np.full((H, W), 255, np.uint8)]); b = np.ascontiguousarray(b)
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), b, W * 4); cv = sf.getCanvas()
    if n and tl < .16: cv.saveLayerAlpha(None, int(255 * (1 - tl / .16))); pm(cv, T - ps, s - ps); cv.restore()
    if tl < .12 and n: cv.saveLayerAlpha(None, int(255 * tl / .12)); mo(cv, tl, e - s); cv.restore()
    else: mo(cv, tl, e - s)
    dust(cv, T, 22, 8, .7)
    text(cv, i, T, T - ST['st'][i], 0); sf.flushAndSubmit()
    o = b[..., :3].astype(np.float32); k = min(1, T / .5) * cl((ST["dur"] - T) / .7)
    return (o * k).astype(np.uint8) if k < 1 else b[..., :3].copy()


def seg(a):
    n0, n1, out = a; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out


def audio(P, dur, out):
    sys.path.insert(0, os.path.join(ROOT, "sfx")); import kit, wave
    v = os.path.join(ROOT, ".matin", P["name"], "voice.wav"); nv = out + ".v.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-af", "loudnorm=I=-15:TP=-1.5:LRA=9,apad", "-t", str(dur), "-ac", "1", "-ar", "48000", nv], check=True)
    x = np.zeros(int(dur * 48000), np.float32); kit.extra(x, P.get("sounds"), .3); fx = out + ".fx.wav"
    with wave.open(fx, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    mu = kit.music_bed(P, nv, dur, out + ".mu.wav"); r = dur - 5
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", nv, "-i", fx, "-i", mu, "-filter_complex", "[2]volume='if(gt(t,%.1f),min(3,1+(t-%.1f)*1.6),1)':eval=frame[m];[0][1][m]amix=3:normalize=0,alimiter=limit=.89:level=0" % (r, r), "-ar", "48000", "-ac", "2", out], check=True)


def main():
    cmd, plan = sys.argv[1:3]; plan = os.path.abspath(plan); os.chdir(ROOT); init(plan); P = ST["P"]; nm = P["name"]; wd = os.path.join(".matin", nm)
    if cmd == "raskadrovka":
        b = [x[0] for x in ST["sh"]] + [ST["dur"]]; T = [b[i] + (b[i + 1] - b[i]) * .86 for i in range(len(b) - 1)]; T[-1] = b[-2] + 1.6
        print("кадр: %d, ең ұзағы %.1f с, орташа %.1f с" % (len(T), max(b[i + 1] - b[i] for i in range(len(T))), ST["dur"] / len(T)), [round(b[i + 1] - b[i], 1) for i in range(len(T))])
        only = [int(x) for x in sys.argv[3:]] or range(len(T))
        with Pool(4, init, (plan,)) as p: F = p.map(frame, [T[i] for i in only])
        n = len(F); c = 6; w = 396; h = 704; sh = np.full(((n + c - 1) // c * (h + 12) + 12, c * (w + 12) + 12, 3), 18, np.uint8)
        for j, f in enumerate(F): y, x = 12 + j // c * (h + 12), 12 + j % c * (w + 12); sh[y:y + h, x:x + w] = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
        o = "Раскадровка/%s_раскадровка%s.jpg" % (nm, "" if len(sys.argv) < 4 else "_бөлік"); cv2.imwrite(o, sh, [1, 88]); print(o); return
    a, b = (float(sys.argv[3]), float(sys.argv[4])) if cmd == "sample" else (0, ST["dur"]); N0, N1 = int(a * FPS), int(b * FPS); m = 4 if cmd == "sample" else 16
    c = [N0 + (N1 - N0) * j // m for j in range(m + 1)]; J = [(c[j], c[j + 1], os.path.join(wd, "s%02d.mp4" % j)) for j in range(m)]
    with Pool(4, init, (plan,)) as p:
        for n, o in enumerate(p.imap(seg, J, 1)): print("бөлік %d/%d" % (n + 1, m), flush=True)
    open(os.path.join(wd, "l.txt"), "w").write("".join("file '%s'\n" % os.path.basename(j[2]) for j in J)); au = os.path.join(wd, "mix.wav"); audio(P, ST["dur"], au)
    if cmd == "sample": o = "Раскадровка/%s_қозғалыс_үлгісі.mp4" % nm
    else:
        v = 1
        while os.path.exists("Дайын/%s_v%d.mp4" % (nm, v)): v += 1
        o = "Дайын/%s_v%d.mp4" % (nm, v)
    mb = float(sys.argv[sys.argv.index("--max-mb") + 1]) if "--max-mb" in sys.argv else 90; br = min(9000, int(mb * 8000 / (b - a) * .92) - 192)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", os.path.join(wd, "l.txt"), "-ss", str(a), "-i", au, "-t", str(b - a), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "%dk" % br, "-bufsize", "%dk" % (br * 2), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", o], check=True); print(o)


if __name__ == "__main__": main()
