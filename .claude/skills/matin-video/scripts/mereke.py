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
    if blur > .05: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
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
def m11(cv, t, d):
    """желбіреген ту (tu.png — фотодан қиылған); сабы тік тұрады, толқын ұшына қарай күшейеді"""
    if "tu" not in ST:
        im = cv2.imread(os.path.join(ST["dir"], "tu.png"), -1).astype(np.float32); im[..., :3] *= im[..., 3:] / 255; ST["tu"] = np.pad(np.concatenate([im[:-6], np.repeat(im[-7:-6], 620, 0)]), ((60, 0), (60, 60), (0, 0))); ST["tuh"] = im.shape[0] + 120
    im = ST["tu"]; h, w = im.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); u = np.clip((.86 * w - xx) / (.8 * w), 0, 1)
    ph = xx * .0125 + yy * .003 + t * 7.5; f = cv2.remap(im, xx + 9 * u * np.cos(ph * 1.2), yy + 40 * u ** 1.1 * np.sin(ph), cv2.INTER_LINEAR); sh = 1 + .2 * u * np.cos(ph)
    f[..., :3] *= sh[..., None]; f[..., :3] = np.minimum(f[..., :3], f[..., 3:]); rays(cv, 560, 560, 1600, t * 1.5, 22, .55 * ez(t * 2)); cv.drawCircle(520, 640, 420, fill(GOLD, .35 * ez(t * 2), 120, True))
    a = np.ascontiguousarray(f.clip(0, 255).astype(np.uint8)); im2 = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    z = .8 + .2 * back(t / .45); cv.save(); cv.translate(560, 800); cv.scale(z, z); cv.drawImage(im2, -w / 2, -ST["tuh"] * .52); cv.restore(); dust(cv, t * 2, 60)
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
BP = [(110, 300), (62, 370), (110, 435), (200, 470), (300, 520), (380, 580), (440, 660), (480, 730), (505, 800)]   # бұлақтың арнасы (620x1100)
def bulaq(im, t):
    """фотодағы суды шынымен ағызады: арна бойымен екі фазалы ағын"""
    if "bq" not in ST:
        q = cv2.resize(im, (620, 1100), interpolation=cv2.INTER_AREA); P = np.array(BP, np.float32); yy, xx = np.mgrid[0:1100, 0:620].astype(np.float32); W0 = np.zeros((1100, 620), np.float32); fx = W0.copy(); fy = W0.copy()
        for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]):
            L = math.hypot(x1 - x0, y1 - y0); k = np.clip(((xx - x0) * (x1 - x0) + (yy - y0) * (y1 - y0)) / L ** 2, 0, 1); r = np.hypot(xx - x0 - k * (x1 - x0), yy - y0 - k * (y1 - y0)); g = np.exp(-(r / 45) ** 2) + 1e-9; W0 += g; fx += g * (x1 - x0) / L; fy += g * (y1 - y0) / L
        lo = q.min(2).astype(np.float32); m = np.clip((cv2.GaussianBlur(lo, (0, 0), 3) - 105) / 50, 0, 1) * np.clip(W0 * 3 - .5, 0, 1); m = cv2.GaussianBlur(m, (0, 0), 2)
        ST["bq"] = [cv2.resize(v, (1240, 2200)) for v in (fx / W0, fy / W0, m)] + [np.mgrid[0:2200, 0:1240].astype(np.float32)]
    fx, fy, m, (yy, xx) = ST["bq"]; o = 0
    for ph in (0, .5):
        u = (t * 1.5 + ph) % 1; D = 85 * (u - .5) * m; o = o + cv2.remap(im, xx - fx * D, yy - fy * D, cv2.INTER_LINEAR).astype(np.float32) * (1 - abs(2 * u - 1))
    m = m[..., None]; return np.clip(im * (1 - m) + (o * 1.06) * m, 0, 255).astype(np.uint8)


def dove(cv, x, y, s, f, dr=1, ang=0):
    """ақ көгершін (қырынан): құйрығы жайылған, қанаты қағады"""
    cv.save(); cv.translate(x, y); cv.scale(dr * s, s); cv.rotate(ang); u = sin(f)
    def wing(k, c):
        p = skia.Path(); p.moveTo(24, -6); ty = -118 * k; p.cubicTo(14, ty * .55, -10, ty * .95, -52, ty)
        for i in range(5): v = i / 4; p.quadTo(-58 + 12 * v, ty * (.8 - .72 * v), -44 + 20 * v, ty * (.74 - .7 * v))
        p.close(); cv.drawPath(p, fill(c)); [cv.drawLine(4 - i * 6, -8, -40 + i * 5, ty * (.86 - i * .2), stroke(0xFFB9C6DA, 1.6, .7)) for i in range(4)]
    wing(.35 + .75 * u, 0xFFD5DEEC)
    q = skia.Path(); q.moveTo(-34, 0)
    for i in range(5): q.lineTo(-104 + abs(i - 2) * 5, -20 + i * 11); q.lineTo(-94, -14 + i * 11) if i < 4 else None
    q.lineTo(-30, 12); q.close(); cv.drawPath(q, fill(0xFFEFF3FA)); b = skia.Path(); b.moveTo(-46, 4); b.cubicTo(-20, -24, 26, -26, 46, -30); b.cubicTo(62, -46, 84, -36, 80, -20); b.cubicTo(66, 24, 0, 34, -46, 4); b.close(); cv.drawPath(b, fill(0xFFFFFFFF))
    k = skia.Path(); k.moveTo(79, -30); k.lineTo(96, -22); k.lineTo(78, -18); k.close(); cv.drawPath(k, fill(0xFFE59A4A)); cv.drawCircle(69, -29, 3, fill(0xFF26202A)); wing(.2 + .95 * u, 0xFFFFFFFF); cv.restore()


def koshet(cv, x, y, h, k, t):
    """жерден өсіп шығып, гүлдейтін көшет"""
    R = random.Random(5); T = []
    def br(x, y, a, L, dep, k0):
        g = ez((k - k0) / .3)
        if g <= 0: return
        a2 = a + .025 * sin(t * 2.2 + dep); x1, y1 = x + L * g * cos(a2), y + L * g * sin(a2); p = skia.Path(); p.moveTo(x, y); p.quadTo((x + x1) / 2 + 6, (y + y1) / 2, x1, y1); cv.drawPath(p, stroke(0xFF6B4426, max(3, 22 * .62 ** dep))); cv.drawPath(p, stroke(0xFFB07A48, max(1, 7 * .6 ** dep)))
        if dep >= 2: T.append((x1, y1, k0 + .2)); T.append(((x + x1) / 2, (y + y1) / 2, k0 + .22))
        if dep < 4: [br(x1, y1, a + da + R.uniform(-.1, .1), L * R.uniform(.68, .8), dep + 1, k0 + .13) for da in ((-.5, .05, .52) if dep < 2 else (-.42, .42))]
    br(x, y, -math.pi / 2, h * .32, 0, 0)
    for i, (a, b, k0) in enumerate(T):
        g = back((k - k0) / .25) if k > k0 else 0
        if g <= 0: continue
        for j in range(2): leaf(cv, a, b, 30 * g, i * 67 + j * 170, (0xFF6CC04A, 0xFF9ADB62)[j])
    for i, (a, b, k0) in enumerate(T):
        g = back((k - k0 - .08) / .25) if k > k0 + .08 else 0
        if g <= 0 or i % 3 == 0: continue
        cv.save(); cv.translate(a, b); cv.rotate(i * 31 + 6 * sin(t * 3 + i)); s = (11 + i % 3 * 2.5) * g
        for j in range(5): cv.save(); cv.rotate(j * 72); cv.drawOval(skia.Rect.MakeLTRB(-s * .62, -s * 1.75, s * .62, -s * .1), fill((0xFFFFE3EC, 0xFFFFC2D6)[i % 2])); cv.restore()
        cv.drawCircle(0, 0, s * .42, fill(0xFFFFC533)); cv.restore()


def mkese(cv, t, d):
    """оюлы кесе, ішіне сүт қатқан шай құйылады — қанағат белгісі"""
    cv.drawRect(skia.Rect.MakeWH(W, H), fill(0xFF1A0508, .5)); cv.drawCircle(540, 700, 520, fill(GOLD, .4 * ez(t * 2), 130, True)); q = .85 + .15 * back(t / .4); cv.save(); cv.translate(540, 760); cv.scale(q, q); k = ez(t / .9)
    cv.drawOval(skia.Rect.MakeLTRB(-400, 210, 400, 330), fill(0xFF000000, .5, 26))
    def grad(c): g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-330, 0), (330, 0)], c)); return g
    PO = [0xFFCFD6E6, 0xFFFFFFFF, 0xFFF4F6FB, 0xFFB4BED4]; cv.drawOval(skia.Rect.MakeLTRB(-380, 200, 380, 300), grad(PO)); cv.drawOval(skia.Rect.MakeLTRB(-372, 206, 372, 290), stroke(GOLD, 6)); cv.drawOval(skia.Rect.MakeLTRB(-190, 205, 190, 262), fill(0xFF8C97B0, .55, 10))
    b = skia.Path(); b.moveTo(-320, -120); b.cubicTo(-310, 90, -190, 215, -110, 228); b.lineTo(-104, 252); b.quadTo(0, 272, 104, 252); b.lineTo(110, 228); b.cubicTo(190, 215, 310, 90, 320, -120); b.close(); cv.drawPath(b, grad(PO))
    cv.save(); cv.clipPath(b, doAntiAlias=True); z = skia.Path(); z.moveTo(-330, -40); z.quadTo(0, 60, 330, -40); z.lineTo(300, 80); z.quadTo(0, 190, -300, 80); z.close(); cv.drawPath(z, fill(0xFF17408F))
    for y0 in (-40, 80): e = skia.Path(); e.moveTo(-330, y0); e.quadTo(0, y0 + 105, 330, y0); cv.drawPath(e, stroke(GOLD, 8))
    for i in range(-3, 4): cv.save(); cv.translate(i * 88, 66 - abs(i) ** 2 * 6); cv.rotate(-i * 5); cv.drawPath(horn(0, 0, 30), stroke(GOLD, 7)); cv.restore()
    cv.restore(); cv.drawOval(skia.Rect.MakeLTRB(-320, -190, 320, -50), fill(0xFFE4E9F4)); cv.drawOval(skia.Rect.MakeLTRB(-320, -190, 320, -50), stroke(GOLD, 8))
    a = skia.Path(); a.addOval(skia.Rect.MakeLTRB(-300, -180, 300, -58)); cv.save(); cv.clipPath(a, doAntiAlias=True); y = 40 * (1 - k); r = .8 + .2 * k; T = skia.Rect.MakeLTRB(-292 * r, -170 + y, 292 * r, -58 + y); cv.drawOval(T, fill(0xFFC27A45)); cv.drawOval(skia.Rect.MakeLTRB(-230 * r, -160 + y, 120, -92 + y), fill(0xFFDFA272, .7, 14))
    for i in range(3): u = (t * 1.1 + i / 3) % 1; cv.drawOval(skia.Rect.MakeLTRB(-230 * u, -116 + y - 42 * u, 230 * u, -116 + y + 42 * u), stroke(0xFFFFE2C4, 4, (1 - u) * .8))
    cv.restore()
    if t < 1.0:   # құйылып жатқан шай
        h = cl(t / .12); w = 13 * min(1, (1.0 - t) * 6); j = skia.Path(); j.moveTo(150, -900); j.quadTo(20, -620, 0, -900 + 784 * h); cv.drawPath(j, stroke(0xFFC9824C, w * 2)); cv.drawPath(j, stroke(0xFFF2C79B, w * .6)); [dot(cv, 46 * sin(i * 2.4 + t * 9), -122 - 60 * ((t * 3 + i / 7) % 1), 6, c=0xFFE0A06A) for i in range(7)] if h >= 1 else None
    cv.restore(); steam(cv, t + 1, ez(t * 2), (430, 660), 600); dust(cv, t * 2, 50)


def qarlygash(cv, x, y, s, f, ang=0, dr=1):
    """қарлығаш: айыр құйрық, қызғылт тамақ"""
    cv.save(); cv.translate(x, y); cv.scale(dr * s, s); cv.rotate(ang); u = sin(f); BL = 0xFF1B2A5C
    for m in (-1, 1): p = skia.Path(); p.moveTo(-30, 2); p.quadTo(-90, m * 6 + 4, -165, m * 30 + 8); p.quadTo(-90, m * 16 + 8, -26, 12); p.close(); cv.drawPath(p, fill(0xFF15204A))
    def wing(k, c): p = skia.Path(); p.moveTo(34, -8); p.cubicTo(30, -70 * k, -30, -130 * k, -112, -150 * k); p.cubicTo(-70, -84 * k, -44, -30 * k, -16, 2); p.close(); cv.drawPath(p, fill(c))
    wing(.25 + .8 * u, 0xFF111A3E); b = skia.Path(); b.moveTo(-44, 6); b.cubicTo(-10, -26, 40, -30, 66, -22); b.cubicTo(88, -16, 88, 4, 70, 8); b.cubicTo(40, 28, -10, 28, -44, 6); b.close(); cv.drawPath(b, fill(BL)); cv.save(); cv.clipPath(b, doAntiAlias=True); cv.drawOval(skia.Rect.MakeLTRB(-50, 4, 70, 50), fill(0xFFFFF4E6)); cv.drawCircle(76, 6, 17, fill(0xFFC8502F)); cv.restore()
    k = skia.Path(); k.moveTo(84, -10); k.lineTo(103, -3); k.lineTo(84, 2); k.close(); cv.drawPath(k, fill(0xFF26202A)); cv.drawCircle(68, -11, 4, fill(0xFFFFFFFF)); cv.drawCircle(69, -11, 2.6, fill(0xFF000000)); wing(.15 + .95 * u, 0xFF2B4288); cv.restore()


def muya(cv, t, d):
    """ата-ана парызы: ұясындағы балапандарына ұшып келген қарлығаштар"""
    cv.drawRect(skia.Rect.MakeWH(W, H), fill(0xFF2A1808, .22)); rays(cv, 540, 200, 1600, t, 20, .5 * ez(t * 2)); cv.drawCircle(540, 760, 420, fill(GOLD, .45 * ez(t * 2), 120, True)); by = 1000
    P = skia.Path(); P.moveTo(-40, by + 60); P.cubicTo(260, by + 10, 700, by + 70, 1120, by - 60); cv.drawPath(P, stroke(0xFF4A2D18, 44)); cv.drawPath(P, stroke(0xFF8A5B36, 14))
    for i in range(12): x = 40 + i * 92; leaf(cv, x, by + 30 - (i % 2) * 16, 74, (-60, -120, 40)[i % 3] + 6 * sin(t * 3 + i), (0xFF6CB84A, 0xFFFFC94F, 0xFF8FD062)[i % 3])
    for i in range(4):   # балапандар
        x = 390 + i * 100; h = 12 * abs(sin(t * 9 + i * 1.3)); y = by - 150 - h - (14 if i in (1, 2) else 0); cv.drawOval(skia.Rect.MakeLTRB(x - 46, y - 30, x + 46, y + 110), fill(0xFF55618F)); cv.drawOval(skia.Rect.MakeLTRB(x - 30, y + 24, x + 30, y + 110), fill(0xFFFFEBD2)); cv.drawCircle(x, y - 8, 42, fill(0xFF3C4A80))
        o = 12 + 16 * abs(sin(t * 9 + i * 1.3)); k = skia.Path(); k.moveTo(x - 24, y - 26); k.lineTo(x, y - 34 - o * 1.7); k.lineTo(x + 24, y - 26); k.quadTo(x, y - 4, x - 24, y - 26); cv.drawPath(k, fill(0xFFFFB52E)); q = skia.Path(); q.moveTo(x - 13, y - 26); q.lineTo(x, y - 30 - o); q.lineTo(x + 13, y - 26); q.quadTo(x, y - 14, x - 13, y - 26); cv.drawPath(q, fill(0xFFE2463B))
        for m in (-1, 1): cv.drawCircle(x + m * 25, y - 6, 7, fill(0xFFFFFFFF)); cv.drawCircle(x + m * 25, y - 7, 4.5, fill(0xFF101010))
    n = skia.Path(); n.moveTo(300, by - 95); n.quadTo(540, by - 20, 780, by - 95); n.cubicTo(760, by + 90, 640, by + 110, 540, by + 110); n.cubicTo(440, by + 110, 320, by + 90, 300, by - 95); n.close(); cv.drawPath(n, fill(0xFF000000, .4, 14)); cv.drawPath(n, fill(0xFF7A5230)); cv.save(); cv.clipPath(n, doAntiAlias=True); r = random.Random(3)
    for i in range(90): x = r.uniform(280, 790); y = by + r.uniform(-95, 110); a = r.uniform(-.45, .45); L = r.uniform(60, 130); cv.drawLine(x - L, y - L * a, x + L, y + L * a, stroke((0xFFB98A55, 0xFF5B3A1F, 0xFFD9B27A, 0xFF8E6238)[i % 4], r.uniform(3, 7)))
    cv.restore(); g = ez(t / .8); qarlygash(cv, 60 + 200 * g, 380 + 260 * g + 10 * sin(t * 8), 1.5, t * 15, 26); qarlygash(cv, 1080 - 210 * g, 250 + 260 * g + 10 * sin(t * 7), 1.35, t * 14 + 2, 24, -1); dust(cv, t * 2, 40)


def melik(cv, t, d):
    """елік портреті: айналасында ақ гүл желектері мен жұмсақ нұр, бетіне ештеңе түспейді"""
    w = fill(0xFFFFA04A, .62); w.setBlendMode(skia.BlendMode.kSoftLight); cv.drawRect(skia.Rect.MakeWH(W, H), w); cv.drawCircle(860, 260, 520, fill(GOLD, .4, 160, True))
    rays(cv, 900, 60, 1600, t, 20, .4 * ez(t * 2))
    for i in range(26):
        u = (t * .3 + i * .618) % 1; x = (i % 2) * 760 + (i * 97) % 320 + 30 * sin(t * 2 + i); cv.save(); cv.translate(x, -40 + 1950 * u); cv.rotate(t * 110 + i * 50); s = 13 + i % 3 * 5; cv.drawOval(skia.Rect.MakeLTRB(-s, -s * .55, s, s * .55), fill((0xFFFFFFFF, 0xFFFFDCE8)[i % 2], .95)); cv.restore()
    dust(cv, t * 2, 50)


def mdawn(cv, t, d):
    """таң: тау артынан күн көтеріледі, құстар ұшады"""
    y = 1050 - 600 * ez(t / 1.5); cv.drawRect(skia.Rect.MakeWH(W, H), fill(0xFF7A3A12, .28)); rays(cv, 540, y, 1700, t * 1.6, 24, .6 * ez(t * 1.5)); cv.drawCircle(540, y, 430, fill(0xFFFFB347, .5, 120, True)); cv.drawCircle(540, y, 250, fill(0xFFFFD98A, .75, 40)); snow(cv, t, 50, .6); ornband(cv, t / 1.1); dust(cv, t * 2, 50)
    for i in range(5): bird(cv, -260 + 300 * t + i * 80, 640 - 60 * t - abs(i - 2) * 50, .5, t * 9 + i, 0xFF2A1408, .95, 65)


def mnur(cv, t, d):
    """мешіт үстіндегі нұр мен көгершіндер"""
    rays(cv, 640, 200, 1700, t * 1.4, 24, .5 * ez(t * 2)); dust(cv, t * 2, 60)
    for x, y, s, vx, vy, dr, ph in ((-60, 860, 1.25, 330, -170, 1, 0), (1130, 620, .95, -260, -90, -1, 2), (-160, 560, .75, 300, -60, 1, 4)): dove(cv, x + vx * t, y + vy * t, s, t * 13 + ph, dr, -16)


def mshar(cv, t, d):
    """бала қуанышы: кемпірқосақ үстінде шарлар көтеріледі"""
    rays(cv, 200, 60, 1600, t, 18, .3); C = (0xFFFF4D6D, 0xFFFFC93C, 0xFF2EC4F1, 0xFF7BD66B, 0xFFB07CFF, 0xFFFF8A3D)
    for i in range(13):
        s = 62 + (i * 37) % 40; x = 70 + (i * 311) % 940 + 24 * sin(t * 2 + i); y = 1250 + (i * 197) % 760 - (560 + s * 3) * t; c = C[i % 6]; p = skia.Path(); p.moveTo(x, y + s * 1.2); p.cubicTo(x + 26, y + s * 1.9, x - 26, y + s * 2.6, x + 8, y + s * 3.3); cv.drawPath(p, stroke(0xFFFFFFFF, 3, .75))
        q = skia.Path(); q.moveTo(x, y + s * 1.25); q.cubicTo(x - s * 1.25, y + s * .4, x - s, y - s, x, y - s); q.cubicTo(x + s, y - s, x + s * 1.25, y + s * .4, x, y + s * 1.25); g = fill(0xFFFFFFFF); k = lambda m: 0xFF000000 | sum(min(255, int(((c >> h) & 255) * m)) << h for h in (0, 8, 16)); g.setShader(skia.GradientShader.MakeRadial((x - s * .35, y - s * .4), s * 1.9, [k(1.3), c, k(.62)])); cv.drawPath(q, g); cv.save(); cv.translate(x - s * .4, y - s * .45); cv.rotate(-35); cv.drawOval(skia.Rect.MakeLTRB(-s * .13, -s * .28, s * .13, s * .28), fill(0xFFFFFFFF, .75)); cv.restore()
        h = skia.Path(); h.moveTo(x, y + s * 1.2); h.lineTo(x - 11, y + s * 1.2 + 16); h.lineTo(x + 11, y + s * 1.2 + 16); h.close(); cv.drawPath(h, fill(c))


def mqazan(cv, t, d):
    """қазан: астында от, үстінде бу"""
    q = .88 + .12 * back(t / .35); cv.drawCircle(540, 1010, 480, fill(0xFFFF8A2B, .5, 130, True)); cv.save(); cv.translate(540, 780); cv.scale(q, q)
    for i in range(15):   # жалын
        x = -230 + i * 33; h = 130 + 60 * sin(t * 14 + i * 1.9) + 40 * (1 - abs(i - 7) / 7); w = 34; b = 330
        for z, c in ((1, 0xFFFF6A1F), (.66, 0xFFFFA62B), (.36, 0xFFFFF0A8)): p = skia.Path(); p.moveTo(x - w * z, b); p.cubicTo(x - w * z, b - h * z * .5, x - 6, b - h * z * .7, x + 8 * sin(t * 11 + i), b - h * z); p.cubicTo(x + 10, b - h * z * .6, x + w * z, b - h * z * .4, x + w * z, b); p.close(); cv.drawPath(p, fill(c, .9))
    for m in (-1, 1): cv.drawLine(m * 220, 120, m * 285, 350, stroke(0xFF17130F, 22)); cv.save(); cv.translate(m * 20, 345); cv.rotate(m * 9); cv.drawRoundRect(skia.Rect.MakeLTRB(-250, -18, 250, 18), 16, 16, fill((0xFF5B3418, 0xFF7A4A24)[m > 0])); cv.restore()
    b = skia.Path(); b.moveTo(-310, -90); b.cubicTo(-300, 130, -150, 235, 0, 235); b.cubicTo(150, 235, 300, 130, 310, -90); b.close(); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-310, 0), (310, 0)], [0xFF14110F, 0xFF5A524B, 0xFF2A2521, 0xFF0C0A09], [0, .3, .65, 1])); cv.drawPath(b, g)
    for m in (-1, 1): e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(m * 318 - 42, -62, m * 318 + 42, 14)); cv.drawPath(e, stroke(0xFF2A2521, 17))
    cv.save(); cv.clipPath(b, doAntiAlias=True); [glow(cv, horn(i * 105, 30 - abs(i) * 8, 34), 6, t / .5) for i in range(-2, 3)]; cv.restore()
    cv.drawOval(skia.Rect.MakeLTRB(-325, -140, 325, -42), fill(0xFF3B342E)); cv.drawOval(skia.Rect.MakeLTRB(-325, -140, 325, -42), stroke(0xFF8A7C6D, 7)); cv.drawOval(skia.Rect.MakeLTRB(-292, -126, 292, -54), fill(0xFFD9963F)); cv.save(); a = skia.Path(); a.addOval(skia.Rect.MakeLTRB(-292, -126, 292, -54)); cv.clipPath(a, doAntiAlias=True)
    for i in range(16): x = -260 + (i * 137) % 520; y = -112 + (i * 29) % 48; u = abs(sin(t * 5 + i * 1.7)); cv.drawCircle(x, y, 9 + 13 * u, fill(0xFFFFE0A0, .75)); cv.drawCircle(x, y, 9 + 13 * u, stroke(0xFFFFFFFF, 2, .5))
    cv.restore(); cv.restore(); steam(cv, t + 1, ez(t * 3), (370, 540, 710), 690)
    for i in range(24): u = (t * .8 + i * .618) % 1; dot(cv, 540 + 330 * sin(i * 2.4) + 30 * sin(t * 5 + i), 1080 - 720 * u, 4, c=0xFFFFB347, a=1 - u)


def mshyq(cv, t, d):
    """үміт: алдынан таң атады"""
    y = 1120 - 480 * ez(t / 1.2); rays(cv, 540, y, 1700, t * 1.6, 26, .55 * ez(t * 2)); cv.drawCircle(540, y, 330, fill(0xFFFFC26B, .55, 90, True)); cv.drawCircle(540, y, 170, fill(0xFFFFF0C4, .95, 14)); [bird(cv, 160 + i * 125 + 90 * t, 720 - 190 * t - abs(i - 3) * 60, .6, t * 9 + i, 0xFF2A1408, .95, 25) for i in range(7)]; dust(cv, t * 2, 60)


def mend(cv, t, d): mnur(cv, t * .8, d); ornband(cv, t / 1.0); fireworks(cv, t + .3, .3, 260, 700, seed=6)


def m12(cv, t, d):
    """бұлақ (фотода ағады) + гүлдеген көшет + ақ көгершіндер + мерекелік шам мен гүл шашу"""
    rays(cv, 640, 60, 1700, t * 1.4, 22, .5 * ez(t * 2.5)); P = [(a * 1.74, b * 1.74) for a, b in BP]
    for i in range(26):
        u = (t * .55 + i * .618) % 1 * 7.98; j = int(u); a, b = P[j], P[j + 1]; r = random.Random(i); twinkle(cv, a[0] + (b[0] - a[0]) * (u - j) + r.uniform(-45, 45), a[1] + (b[1] - a[1]) * (u - j) + r.uniform(-14, 14), 15 + i % 4 * 7, max(0, sin(t * 7 + i * 2)))
    cv.drawOval(skia.Rect.MakeLTRB(20, 420, 600, 1000), fill(GOLD, .4 * ez(t * 2), 90, True)); koshet(cv, 300, 1100, 620, .12 + t / 1.05, t); garland(cv, t + 2, 1)
    for x, y, s, vx, vy, dr, an, ph in ((640, 800, 1.5, 130, -130, 1, -20, 0), (1010, 470, 1.0, -110, -40, -1, -12, 2), (560, 480, .8, 60, -50, 1, -10, 4)): dove(cv, x + vx * t, y + vy * t, s, t * 13 + ph, dr, an)
    for i in range(34):
        u = (t * .32 + i * .618) % 1; cv.save(); cv.translate((i * 197) % W + 60 * sin(t * 2 + i), -40 + 1900 * u); cv.rotate(t * 130 + i * 50); s = 11 + i % 3 * 4; cv.drawOval(skia.Rect.MakeLTRB(-s, -s * .55, s, s * .55), fill((0xFFFFD0DF, 0xFFFFE9A8, 0xFFFFFFFF)[i % 3], .95)); cv.restore()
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
def uki(cv, x, y, s, ang, a=1.0):
    """үкінің қауырсыны: теңбіл, жұмсақ ұшты"""
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, 170); p.cubicTo(-70, 110, -86, -60, -8, -200); p.cubicTo(80, -80, 72, 100, 0, 170); p.close()
    cv.drawPath(p, fill(0xFFFFC04D, .5 * a, 40, True)); g = fill(0xFFFFFFFF, a); g.setShader(skia.GradientShader.MakeLinear([(0, -200), (0, 170)], [alpha(0xFFFFF6DF, a), alpha(0xFFE9C68C, a), alpha(0xFFFFFFFF, a)])); cv.drawPath(p, g)
    cv.save(); cv.clipPath(p, doAntiAlias=True)
    for i in range(6):
        for m in (-1, 1): q = skia.Path(); yy = -150 + i * 50; q.moveTo(0, yy + 26); q.quadTo(m * 34, yy + 8, m * 84, yy - 22); cv.drawPath(q, stroke(0xFF7A4A20, 13, .62 * a))
    cv.restore(); cv.drawLine(0, 235, -4, -180, stroke(0xFF8A5A2A, 5, a)); [cv.drawLine(m * 3, 150 + j * 9, m * 30, 178 + j * 12, stroke(0xFFFFFFFF, 3, .8 * a)) for m in (-1, 1) for j in range(3)]; cv.restore()
def muki(cv, t, d):
    rays(cv, 540, 640, 1300, t, 20, .32)
    for i in range(9): u = (t * .28 + i * .618) % 1; uki(cv, (i * 241) % 1000 + 40 + 60 * sin(t * 2 + i), -120 + 1500 * u, .3 + i % 3 * .08, 35 * sin(t * 2.4 + i * 2), .75 * sin(u * math.pi))
    k = back(t / .5); [uki(cv, 540 + dx * k, 660 + dy, z * k, a0 * k + 5 * sin(t * 3 + a0)) for dx, dy, z, a0 in ((-120, 40, 1.05, -27), (120, 40, 1.05, 27), (0, 0, 1.35, 0))]
    cv.drawCircle(540, 940, 30 * k, fill(0xFFB5202F)); cv.drawCircle(540, 940, 30 * k, stroke(GOLD, 6)); dust(cv, t * 2, 50)
def mqanat(cv, t, d):
    """жүректен жайылған алтын қанат"""
    rays(cv, 540, 660, 1400, t, 22, .45 * ez(t * 2)); k = back(t / .7); fl = 5 * sin(t * 5)
    for m in (-1, 1):
        cv.save(); cv.translate(540 + m * 40, 700); cv.scale(m, 1); cv.rotate(fl)
        for L, n, c in ((430, 9, 0xFFFFF3D6), (300, 8, 0xFFFFE09A), (185, 7, 0xFFFFC04D)):
            for i in range(n):
                cv.save(); cv.rotate((-74 + 92 * i / (n - 1)) * k + 40 * (1 - k)); l = L * (1 - .45 * i / (n - 1)) * (.3 + .7 * k); w = L * .085
                q = skia.Path(); q.moveTo(0, -w * .5); q.cubicTo(l * .4, -w * 1.3, l * .85, -w, l, 0); q.cubicTo(l * .8, w * .9, l * .35, w, 0, w * .5); q.close(); cv.drawPath(q, fill(c, .96)); cv.drawPath(q, stroke(0xFFC98A2E, 2.5, .7)); cv.restore()
        cv.restore()
    p = heart(540, 700, 92 * k * (1 + .06 * sin(t * 9))); cv.drawPath(p, fill(0xFFFFB347, .7, 50, True)); cv.drawPath(p, fill(0xFFE8304A)); cv.drawPath(p, stroke(GOLD, 6)); dust(cv, t * 2, 60)
def mtun(cv, t, d):
    """түндегі шырағы жанған киіз үй"""
    cv.drawCircle(540, 1000, 560, fill(0xFFFFA940, .38 * ez(t * 2) * (1 + .1 * sin(t * 4)), 160, True)); yurt(cv, 540, 1120, 1.25, .5 + t / .8, t)
    for i in range(16): twinkle(cv, (i * 263) % W, 330 + (i * 151) % 420, 12 + i % 4 * 6, .5 + .5 * sin(t * 4 + i * 1.7))
def mhearts(cv, t, d):
    rays(cv, 540, 500, 1300, t, 18, .22); [cv.drawPath(heart(540 + 400 * sin(i * 2.4 + t * .4), 1200 - 950 * ((t * .45 + i / 13) % 1), 20 + i % 4 * 9), fill(0xFFFF5A72, .92 * sin(((t * .45 + i / 13) % 1) * math.pi))) for i in range(13)]
def murpaq(cv, t, d):
    """ұрпақ ағашы: үлкен жүректен балаға, немереге, шөбереге тараған жүректер"""
    cv.drawCircle(540, 720, 520, fill(0xFFFFB347, .28, 130, True)); L = [[(540, 440, 96)], [(300, 690, 66), (780, 690, 66)], [(170, 930, 46), (410, 930, 46), (670, 930, 46), (910, 930, 46)]]
    for r in (0, 1):
        for i, (x, y, _) in enumerate(L[r + 1]):
            a, b, _ = L[r][i // 2]; p = skia.Path(); p.moveTo(a, b); p.cubicTo(a, (b + y) / 2, x, (b + y) / 2, x, y); glow(cv, p, 6, cl((t - .15 - r * .3) / .35))
    for r, row in enumerate(L):
        for i, (x, y, z) in enumerate(row):
            k = back((t - r * .32) / .3) if t > r * .32 else 0
            if k > 0: p = heart(x, y, z * k * (1 + .05 * sin(t * 7 + i))); cv.drawPath(p, fill(0xFFFF3B5C, .55, 30, True)); cv.drawPath(p, fill((0xFFD91E3C, 0xFFF0465F, 0xFFFF7A8C)[r])); cv.drawPath(p, stroke(GOLD, 5))
def bala(cv, x, y, s, t, coat, hat, girl=False, sit=False, arm=1.0):
    """салынған қуанған бала (қысқы киіммен); x, y — аяғының табаны"""
    SK, HR = 0xFFF8D2AC, 0xFF1E1614; cv.save(); cv.translate(x, y); cv.scale(s, s); dk = 0xFF2F3E5C; w = sin(t * 9)
    if sit:
        for m in (0, 1): cv.drawLine(0, -42, 92 + m * 12, -34 - m * 12, stroke((dk, 0xFF3B4D70)[m], 46)); cv.drawRoundRect(skia.Rect.MakeXYWH(92 + m * 12, -74 - m * 12, 44, 66), 18, 18, fill(0xFF6B3A22))
    else:
        for m in (-1, 1): cv.drawLine(m * 30, -90, m * 36, -26, stroke(dk, 46)); cv.drawRoundRect(skia.Rect.MakeXYWH(m * 36 - 30 + m * 5, -36, 60, 36), 17, 17, fill(0xFF6B3A22))
    for m in (-1, 1):   # қолдары жоғары көтерілген
        a = -math.pi / 2 + m * ((.72 if m > 0 or not sit or girl else .05) + .2 * w * m * (.3 if sit else 1)) if arm else (.15 if m > 0 else .45); ax, ay = m * 56, -196
        if not arm: ax = 30
        bx, by = ax + 96 * cos(a), ay + 96 * sin(a); cv.drawLine(ax, ay, bx, by, stroke(coat, 44)); cv.drawCircle(bx, by, 27, fill(0xFFFFF4E0)); cv.drawCircle(bx - m * 17, by + 9, 11, fill(0xFFFFF4E0))
    b = skia.Path(); b.moveTo(-54, -228); b.cubicTo(-80, -170, -88, -110, -86, -74); b.quadTo(0, -54, 86, -74); b.cubicTo(88, -110, 80, -170, 54, -228); b.close(); cv.drawPath(b, fill(coat))
    cv.save(); cv.clipPath(b, doAntiAlias=True); cv.drawRect(skia.Rect.MakeLTRB(-100, -98, 100, -50), fill(0xFFFFF4E0)); cv.drawRect(skia.Rect.MakeLTRB(28, -240, 110, -50), fill(0xFF000000, .1)); cv.restore()
    for i in range(3): cv.drawCircle(0, -190 + i * 32, 6.5, fill(GOLD))
    cv.save(); cv.translate(0, -300); cv.rotate(5 * sin(t * 4.5))
    if girl:
        for m in (-1, 1):
            for j in range(4): cv.drawCircle(m * (74 + 5 * sin(t * 6 + j)), 22 + j * 27, 17 - j * 1.5, fill(HR))
            cv.drawCircle(m * 76, 128, 12, fill(0xFFFF4D6D))
    cv.drawCircle(0, 0, 84, fill(HR)); cv.drawOval(skia.Rect.MakeLTRB(-76, -62, 76, 80), fill(SK))
    cv.save(); q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(-76, -62, 76, 80)); cv.clipPath(q, doAntiAlias=True); h = skia.Path(); h.moveTo(-90, -80); h.lineTo(90, -80); h.lineTo(90, -14); h.quadTo(44, -30, 16, -24); h.quadTo(-30, -26, -90, -8); h.close(); cv.drawPath(h, fill(HR)); cv.restore()
    for m in (-1, 1):
        e = skia.Path(); e.moveTo(m * 32 - 15, 14); e.quadTo(m * 32, -9, m * 32 + 15, 14); cv.drawPath(e, stroke(HR, 7)); cv.drawCircle(m * 48, 32, 15, fill(0xFFFF7F7F, .5, 5))
    mo = skia.Path(); mo.moveTo(-25, 34); mo.quadTo(0, 41, 25, 34); mo.cubicTo(22, 66, -22, 66, -25, 34); mo.close(); cv.drawPath(mo, fill(0xFF9C2433)); cv.save(); cv.clipPath(mo, doAntiAlias=True); cv.drawRect(skia.Rect.MakeLTRB(-26, 30, 26, 43), fill(0xFFFFFFFF)); cv.drawOval(skia.Rect.MakeLTRB(-15, 51, 15, 72), fill(0xFFFF8A8A)); cv.restore()
    k = skia.Path(); k.moveTo(-86, -24); k.cubicTo(-92, -128, 92, -128, 86, -24); k.quadTo(0, -52, -86, -24); k.close(); cv.drawPath(k, fill(hat)); r = skia.Path(); r.moveTo(-84, -30); r.quadTo(0, -58, 84, -30); cv.drawPath(r, stroke(0xFFFFF4E0, 27)); cv.drawCircle(4 * w, -116, 25, fill(0xFFFFFFFF)); cv.restore()
    sc = (0xFFFFC93C, 0xFF2EC4F1)[girl]; c = skia.Path(); c.moveTo(-54, -222); c.quadTo(0, -196, 54, -222); cv.drawPath(c, stroke(sc, 30)); cv.drawLine(38, -212, 54 + 12 * w, -138, stroke(sc, 25)); cv.restore()
def qartobe(cv, y, tilt=0):
    """астындағы қар төбе: жоғарысы ақ, төменде мәтін оқылатындай сөнеді"""
    p = skia.Path(); p.moveTo(-40, y + 50 - tilt); p.cubicTo(260, y - 40 - tilt * .5, 760, y - 30 + tilt * .5, 1120, y + 40 + tilt); p.lineTo(1120, y + 420); p.lineTo(-40, y + 420); p.close()
    g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(0, y - 40), (0, y + 330)], [0xFFFFFFFF, 0xB8AFC6E4, 0x00303C58], [0, .3, 1])); cv.drawPath(p, g)
def mbala(cv, t, d):
    """қарда секіріп ойнаған балалар"""
    rays(cv, 540, 420, 1400, t, 20, .35); qartobe(cv, 1120)
    for i in range(26):   # шашылған қар
        u = (t * 1.1 + i * .618) % 1; a = -math.pi / 2 + 1.1 * sin(i * 2.4); R = 620 * u; cv.drawCircle(540 + 300 * sin(i * 1.3) + R * .6 * cos(a), 900 + R * sin(a) + 620 * u * u, 15 - 8 * u, fill(0xFFFFFFFF, .95 * (1 - u)))
    for x, z, c, h, g, ph in ((235, 1.12, 0xFFE8384F, 0xFF2E7BD6, False, 0), (850, 1.08, 0xFF8E5BD8, 0xFFFF8A3D, True, 2.0), (540, 1.3, 0xFF1FA7A0, 0xFFE8384F, True, 1.1)):
        j = abs(sin(t * 4.6 + ph)); cv.drawOval(skia.Rect.MakeLTRB(x - 90 + 20 * j, 1098, x + 90 - 20 * j, 1126), fill(0xFF5B7AA8, .4, 8)); bala(cv, x, 1115 - 105 * j, z, t + ph, c, h, g)
def mshana(cv, t, d):
    """шанамен сырғанаған екі бала"""
    rays(cv, 540, 420, 1400, t, 20, .35); qartobe(cv, 1090, 70); u = ss(t / 1.5); x = 330 + 270 * u; y = 1040 + 42 * u - 12 * abs(sin(t * 11)); cv.save(); cv.translate(x, y); cv.rotate(6 + 2 * sin(t * 8)); cv.scale(1.3, 1.3)
    for i in range(22): v = (t * 2.2 + i * .618) % 1; cv.drawCircle(-170 - 260 * v, 20 - 130 * v * (i % 5) / 4 + 30 * v * v, 20 * (1 - v) + 4, fill(0xFFFFFFFF, .9 * (1 - v)))
    q = skia.Path(); q.moveTo(-215, 26); q.lineTo(190, 26); q.cubicTo(250, 26, 256, -40, 214, -54); cv.drawPath(q, stroke(0xFF8A4A22, 15)); [cv.drawLine(a, 24, a, -18, stroke(0xFF8A4A22, 12)) for a in (-140, 0, 120)]
    bala(cv, -128, -10, .84, t + 1, 0xFF8E5BD8, 0xFFFF8A3D, True, True); bala(cv, 66, -10, .92, t, 0xFFE8384F, 0xFF2E7BD6, False, True); cv.drawRoundRect(skia.Rect.MakeXYWH(-205, -28, 375, 19), 9, 9, fill(0xFFC7793A)); cv.restore()
def tenge(cv, x, y, r, rot=0.0, a=1.0):
    """алтын тиын: айналып тұрады"""
    w = max(.16, abs(cos(rot))); cv.save(); cv.translate(x, y); cv.scale(w, 1); cv.drawCircle(3, 3, r, fill(0xFF8A5208, a)); cv.drawCircle(0, 0, r, fill(0xFFF0AE22, a)); cv.drawCircle(0, 0, r * .8, fill(0xFFFFD75A, a)); cv.drawPath(horn(0, 0, r * .3), stroke(0xFFB26E0C, r * .1, a)); cv.drawCircle(-r * .35, -r * .45, r * .16, fill(0xFFFFFFFF, .75 * a)); cv.restore()
def tiyndar(cv, x, y, t, n=16, H0=520, W0=330, r=34):
    """бұрқақтай атылып, қайта түсетін тиындар"""
    for i in range(n):
        u = (t * .75 + i * .618) % 1; dx = W0 * sin(i * 2.4); tenge(cv, x + dx * u, y - H0 * (.7 + .3 * cos(i * 1.7)) * 4 * u * (1 - u) * (1 if u < .5 else .8 + .2 * (1 - u)), r * (.75 + .25 * sin(i * 3.1)), t * 6 + i, cl(t * 3) * cl(u * 9) * cl((1 - u) * 5))
def mstar(cv, t, d):
    """жұлдыз биікке көтеріліп, жарқырайды"""
    u = ez(t / 1.3); x, y = 200 + 340 * u, 1120 - 560 * u; P = [(200 + 340 * v, 1120 - 560 * v + 90 * sin(v * math.pi)) for v in [u * i / 30 for i in range(31)]]; y += 90 * sin(u * math.pi)
    rays(cv, x, y, 760, t * 1.5, 20, .6 * u); cv.drawPath(poly(P), stroke(0xFFFFD35A, 46, .45, 24)); cv.drawPath(poly(P), stroke(0xFFFFF3C8, 9, .8, 3))
    for i in range(18): v = (i * .618 + t * .4) % 1; twinkle(cv, 200 + 340 * u * v + 70 * sin(i * 3.1), 1120 - 560 * u * v + 60 * cos(i * 1.9), 12 + i % 3 * 8, .9 * (1 - v) + .1)
    R = 80 + 90 * u + 8 * sin(t * 5); cv.drawCircle(x, y, R * 1.6, fill(0xFFFFC94A, .5, R * .6, True)); q = star(x, y, R, 5, .46, -math.pi / 2 + .12 * sin(t * 3)); cv.drawPath(q, fill(0xFFFFD75A)); cv.drawPath(q, stroke(0xFFFFF3C8, 7)); cv.drawPath(star(x, y, R * .55, 5, .46, -math.pi / 2 + .12 * sin(t * 3)), fill(0xFFFFF0B0))
def mqalam(cv, t, d):
    """алтын қауырсын қалам ою сызады"""
    cv.save(); cv.translate(540, 1030); cv.scale(.8, .8); cv.translate(-540, -1030)
    cv.drawCircle(540, 640, 470, fill(0xFF140A1E, .5, 130)); k = cl(t / 1.0); L = horn(540, 720, 185); glow(cv, L, 11, k)
    for i in range(8): glow(cv, horn(190 + 100 * i, 1010, 20), 4, cl(k * 2.4 - .8 - i * .12))
    m = skia.PathMeasure(part(L, max(.01, k)), False); px, py = 540, 720
    while True:
        r = m.getPosTan(m.getLength())
        if r: px, py = r[0].x(), r[0].y()
        if not m.nextContour(): break
    if k >= 1: px += 130 * ez((t - 1.0) * 2); py -= 40 * ez((t - 1.0) * 2)
    for i in range(10): u = (t * 1.6 + i * .618) % 1; dot(cv, px + 90 * u * sin(i * 2.4), py + 120 * u * u + 40 * u * cos(i), 4 * (1 - u) + 1, a=1 - u)
    cv.save(); cv.translate(px, py); cv.rotate(32 + 5 * sin(t * 9)); f = skia.Path(); f.moveTo(0, -60); f.cubicTo(-70, -150, -66, -300, 10, -430); f.cubicTo(74, -310, 66, -150, 0, -60); f.close(); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-60, 0), (60, 0)], [0xFFFFFFFF, 0xFFFFE7B0, 0xFFE8A93A], [0, .5, 1])); cv.drawPath(f, g)
    for i in range(9): y = -120 - i * 30; cv.drawLine(0, y, -44 + i * 2, y - 34, stroke(0xFFC98A22, 2.5, .6)); cv.drawLine(0, y, 44 - i * 2, y - 34, stroke(0xFFC98A22, 2.5, .6))
    cv.drawLine(0, -12, 8, -420, stroke(0xFF9A5E10, 6)); n = poly([(0, 0), (-9, -30), (0, -64), (9, -30)]); n.close(); cv.drawPath(n, fill(0xFF5A3208)); cv.restore(); cv.restore()
def mqadam(cv, t, d):
    """қар үстінде алтын іздер күнге қарай жүреді"""
    rays(cv, 640, 520, 1300, t, 22, .45)
    for i in range(9):
        a = back(cl(t * 5.2 - i * .75))
        if a <= 0: continue
        z = 1 - i * .088; x, y = 400 + i * 27 + (1 if i % 2 else -1) * 82 * z, 1190 - i * 66 + i * i * 1.6; cv.save(); cv.translate(x, y); cv.rotate(10); cv.scale(z * a, z * a * .8); h = fill(0xFFFFC23A, .6, 24, True); cv.drawOval(skia.Rect.MakeLTRB(-52, -84, 52, 80), h)
        for c, e in ((0xFFB8740F, 5), (0xFFFFD35A, 0)): cv.drawOval(skia.Rect.MakeLTRB(-33, -74 + e, 33, 22 + e), fill(c)); cv.drawRoundRect(skia.Rect.MakeLTRB(-25, 32 + e, 25, 74 + e), 20, 20, fill(c))
        cv.restore()
    dust(cv, t * 2, 40)
def msandyq(cv, t, d):
    """оюлы сандық ашылып, ішінен алтын төгіледі"""
    o = back(cl((t - .15) / .6)); cv.drawCircle(540, 830, 420, fill(0xFFFFB347, .45 * cl(o), 120, True)); rays(cv, 540, 850, 1000, t, 16, .6 * cl(o), a0=math.pi * 1.08, a1=math.pi * 1.92)
    def ou(y, hh):
        for i in range(5): cv.drawPath(horn(310 + i * 115, y + hh / 2, 24), stroke(GOLD, 6))
    cv.drawOval(skia.Rect.MakeLTRB(220, 1120, 860, 1180), fill(0xFF000000, .45, 18)); H1 = 190; cv.save(); cv.translate(0, 860 - 120 * cl(o)); cv.scale(1, .55 + .45 * cl(o)); l = skia.Path(); l.moveTo(250, 0); l.cubicTo(250, -130, 330, -H1, 540, -H1); l.cubicTo(750, -H1, 830, -130, 830, 0); l.close(); cv.drawPath(l, fill(0xFF8E1F2A)); cv.drawPath(l, stroke(GOLD, 12)); ou(-120, 90); cv.restore()
    if o > .1: q = poly([(250, 870), (830, 870), (830, 860 - 120 * o), (250, 860 - 120 * o)]); q.close(); cv.drawPath(q, fill(0xFF3A0E0C)); cv.drawOval(skia.Rect.MakeLTRB(270, 770, 810, 950), fill(0xFFFFC93C, .9 * cl(o), 16))
    for i in range(26): r = random.Random(i); tenge(cv, 300 + 480 * r.random(), 868 - 62 * cl(o) * (.2 + r.random()) * (1 - abs(r.random() - .5)), 36, .5 * sin(i), cl(o * 2 - .3))
    if o > .3: tiyndar(cv, 540, 840, t, 14)
    b = skia.Rect.MakeLTRB(240, 870, 840, 1150); cv.drawRoundRect(b, 16, 16, fill(0xFFA5202F)); cv.drawRoundRect(b, 16, 16, stroke(GOLD, 12)); ou(990, 60); [cv.drawRect(skia.Rect.MakeLTRB(x, 870, x + 26, 1150), fill(0xFFE2A52C)) for x in (270, 784)]; cv.drawRoundRect(skia.Rect.MakeLTRB(500, 850, 580, 940), 12, 12, fill(0xFFFFD75A)); cv.drawCircle(540, 890, 12, fill(0xFF5A3208))
def maltyn(cv, t, d):
    """қар ұшқыны алтынға айналады"""
    k = cl((t - .45) / .7); rays(cv, 540, 650, 1100, t, 22, .6 * k); R = 250 * back(cl(t * 2.6)); cv.drawCircle(540, 650, R * 1.25, fill(0xFF0A1C38, .4, 80)); cv.drawCircle(540, 650, R, fill(0xFFFFB020, .55 * k, 70, True))
    def qar(c, c2):
        for j in range(6):
            cv.save(); cv.translate(540, 650); cv.rotate(j * 60 + t * 24)
            for w, cc in ((24, c2), (14, c)):
                cv.drawLine(0, 0, 0, -R, stroke(cc, w))
                for y, l in ((.42, .2), (.64, .26), (.85, .15)): [cv.drawLine(0, -R * y, m * R * l, -R * (y + l * .75), stroke(cc, w * .85)) for m in (-1, 1)]
            cv.drawCircle(0, -R, 15, fill(c)); cv.restore()
        cv.drawPath(star(540, 650, R * .24, 6, .62, t * .42), fill(c))
    qar(0xFFFFFFFF, 0xFF7FB6F0)
    if k > 0: cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 980 - 660 * k, W, H)); qar(0xFFFFD04A, 0xFFB8740F); cv.restore()
    if 0 < k < 1: cv.drawLine(250, 980 - 660 * k, 830, 980 - 660 * k, stroke(0xFFFFF6D0, 16, .8, 12))
    for i in range(18): u = cl((t - 1.0) * .9 - i * .01); twinkle(cv, 540 + (200 + 330 * u) * cos(i * 2.4), 650 + (200 + 330 * u) * sin(i * 2.4), 14 + i % 4 * 8, sin(u * math.pi))
def mqorjyn(cv, t, d):
    """оюлы қалта алтынға толады"""
    cv.drawCircle(540, 860, 430, fill(0xFFFFB347, .4, 130, True)); rays(cv, 540, 800, 1100, t, 20, .4); tiyndar(cv, 540, 820, t + .5, 16, 470, 290); q = 1 + .03 * sin(t * 7); cv.save(); cv.translate(540, 1170); cv.scale(back(cl(t * 3)) * q, back(cl(t * 3)) * (2 - q)); cv.drawOval(skia.Rect.MakeLTRB(-240, -26, 240, 30), fill(0xFF000000, .45, 16))
    for i in range(9): tenge(cv, -128 + i * 32, -352 - 22 * sin(i * 2.2), 34, .4 * sin(i))
    b = skia.Path(); b.moveTo(-130, -330); b.cubicTo(-110, -270, -250, -200, -240, -90); b.cubicTo(-236, 10, -120, 8, 0, 8); b.cubicTo(120, 8, 236, 10, 240, -90); b.cubicTo(250, -200, 110, -270, 130, -330); b.quadTo(0, -300, -130, -330); b.close(); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-240, 0), (240, 0)], [0xFF12635E, 0xFF23A79C, 0xFF0D4B48], [0, .4, 1])); cv.drawPath(b, g); cv.drawPath(b, stroke(GOLD, 9))
    cv.drawPath(horn(0, -110, 58), stroke(GOLD, 13)); [cv.drawPath(horn(m * 155, -75, 24), stroke(GOLD, 7)) for m in (-1, 1)]; r = skia.Path(); r.moveTo(-122, -262); r.quadTo(0, -232, 122, -262); cv.drawPath(r, stroke(0xFFE8384F, 20))
    for m in (-1, 1): cv.drawLine(m * 20, -246, m * 62 + 8 * sin(t * 6), -165, stroke(0xFFE8384F, 11)); cv.drawCircle(m * 62 + 8 * sin(t * 6), -158, 15, fill(GOLD))
    cv.restore()
def mkulki(cv, t, d):
    """күліп тұрған күн"""
    y = 660 + 260 * (1 - back(cl(t * 1.9))); rays(cv, 540, y, 1400, t * 1.5, 24, .5); cv.drawCircle(540, y, 330, fill(0xFFFFB020, .6, 90, True)); cv.save(); cv.translate(540, y); cv.rotate(5 * sin(t * 6))
    for i in range(16):
        cv.save(); cv.rotate(i * 22.5 + t * 20); L = 285 + 24 * sin(t * 8 + i * math.pi); p = poly([(-30, -205), (0, -L), (30, -205)]); p.close(); cv.drawPath(p, fill((0xFFFFC22E, 0xFFFF9A2E)[i % 2])); cv.restore()
    cv.drawCircle(0, 0, 212, fill(0xFFFFD84A)); cv.drawCircle(-50, -60, 120, fill(0xFFFFF0A0, .55, 40))
    for m in (-1, 1): e = skia.Path(); e.moveTo(m * 76 - 36, -18); e.quadTo(m * 76, -76, m * 76 + 36, -18); cv.drawPath(e, stroke(0xFF6B3208, 15)); cv.drawCircle(m * 128, 36, 36, fill(0xFFFF7A5C, .6, 10))
    k = 1 + .12 * sin(t * 10); o = skia.Path(); o.moveTo(-86, 30); o.quadTo(0, 52, 86, 30); o.cubicTo(74, 30 + 118 * k, -74, 30 + 118 * k, -86, 30); o.close(); cv.drawPath(o, fill(0xFF8C2A1C)); cv.save(); cv.clipPath(o, doAntiAlias=True); cv.drawRect(skia.Rect.MakeLTRB(-90, 20, 90, 60), fill(0xFFFFFFFF)); cv.drawOval(skia.Rect.MakeLTRB(-50, 84, 50, 160), fill(0xFFFF8A7A)); cv.restore(); cv.restore()
def mjol(cv, t, d):
    """ақ жолдың үстімен алтын нұр алға жүгіреді"""
    u = ez(t / 1.1); P = [(560 - 60 * v + 26 * sin(v * 5), 1900 - 1040 * v) for v in [u * i / 40 for i in range(41)]]; rays(cv, 500, 820, 1300, t, 22, .55 * u, a0=math.pi, a1=TAU); cv.drawCircle(500, 830, 210, fill(0xFFFFC94A, .6 * u, 90, True))
    for i in range(7):
        v = (t * .55 + i / 7) % 1
        if v < u: z = 1 - .8 * v; x, y = 560 - 60 * v, 1900 - 1040 * v; cv.drawPath(poly([(x - 120 * z, y + 60 * z), (x, y), (x + 120 * z, y + 60 * z)]), stroke(0xFFFFC22E, 44 * z, .6, 20)); cv.drawPath(poly([(x - 120 * z, y + 60 * z), (x, y), (x + 120 * z, y + 60 * z)]), stroke(0xFFFFE08A, 24 * z, .95))
    for i in range(5): bird(cv, 180 + 190 * t + i * 75, 700 - 110 * t - abs(i - 2) * 50, .5, t * 9 + i, 0xFFFFFFFF, .95, 60)
def mdombyra(cv, t, d):
    """домбыра: шегі дірілдеп, әуені ою болып ұшады"""
    cv.drawCircle(540, 760, 470, fill(0xFF140A08, .45, 130)); rays(cv, 540, 760, 1100, t, 20, .35); cv.save(); cv.translate(500, 860); cv.rotate(38 + 1.5 * sin(t * 5)); q = .55 + .45 * back(cl(t * 2.4)); cv.scale(q, q)
    gr = lambda a, b, cs: skia.GradientShader.MakeLinear([(a, 0), (b, 0)], cs); nk = fill(0xFFFFFFFF); nk.setShader(gr(-17, 17, [0xFF5A2A12, 0xFFA85A28, 0xFF4A200C])); cv.drawRoundRect(skia.Rect.MakeLTRB(-17, -600, 17, -120), 8, 8, nk)
    for i in range(11): cv.drawLine(-18, -560 + i * 38, 18, -560 + i * 38, stroke(0xFFF2D9A8, 4))
    h = skia.Path(); h.moveTo(-18, -590); h.lineTo(-27, -700); h.quadTo(0, -740, 27, -700); h.lineTo(18, -590); h.close(); cv.drawPath(h, fill(0xFF7A3A18)); [(cv.drawLine(m * 24, y, m * 56, y, stroke(0xFF4A200C, 11)), cv.drawCircle(m * 60, y, 12, fill(0xFFE2A52C))) for m, y in ((-1, -680), (1, -645))]
    b = skia.Path(); b.moveTo(0, -210); b.cubicTo(50, -190, 158, -60, 158, 70); b.cubicTo(158, 180, 80, 226, 0, 226); b.cubicTo(-80, 226, -158, 180, -158, 70); b.cubicTo(-158, -60, -50, -190, 0, -210); b.close(); cv.drawPath(b, fill(0xFF000000, .4, 22)); g = fill(0xFFFFFFFF); g.setShader(gr(-158, 158, [0xFFC9762E, 0xFFF0B566, 0xFFD98B3E, 0xFF9A4F1C])); cv.drawPath(b, g); cv.drawPath(b, stroke(0xFF5A2A12, 11))
    cv.save(); cv.scale(.9, .9); cv.drawPath(b, stroke(0xFFFFE2A0, 3, .7)); cv.restore(); cv.drawCircle(0, 30, 21, fill(0xFF2A1006)); cv.drawCircle(0, 30, 29, stroke(0xFF7A3A18, 5)); cv.drawPath(horn(0, -75, 30), stroke(0xFF7A3A18, 6)); [cv.drawPath(horn(m * 88, 95, 24), stroke(0xFF7A3A18, 5)) for m in (-1, 1)]; cv.drawRoundRect(skia.Rect.MakeLTRB(-38, 140, 38, 154), 6, 6, fill(0xFF4A200C))
    for m in (-1, 1): P = [(m * (6 + 4 * u) + 5 * sin(u * math.pi) * sin(t * 42 + m + u * 9), -600 + 745 * u) for u in [i / 50 for i in range(51)]]; cv.drawPath(poly(P), stroke(0xFFFFF6DC, 3.2))
    cv.restore()
    for i in range(9):
        u = (t * .42 + i * .618) % 1; x, y = 480 + (i % 3 - 1) * 90 + (190 + 60 * (i % 4)) * u * (1 if i % 2 else -1) + 40 * sin(u * 7 + i), 860 - 560 * u; glow(cv, horn(x, y, 15 + 16 * u), 4, 1, a=sin(u * math.pi) * cl(t * 2))
def mtereze(cv, t, d):
    """терезе ашылып, ішке нұр құйылады"""
    o = ez((t - .2) / .9); gl = skia.Rect.MakeLTRB(300, 340, 780, 900); cv.drawCircle(540, 620, 520, fill(0xFF120A1E, .5, 120)); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(0, 340), (0, 900)], [0xFF6FB2F2, 0xFFFFD9A0, 0xFFFFF3D6], [0, .7, 1])); cv.drawRect(gl, g)
    cv.save(); cv.clipRect(gl); rays(cv, 540, 760 - 130 * o, 620, t * 1.5, 18, .8); cv.drawCircle(540, 760 - 130 * o, 92, fill(0xFFFFC22E)); cv.drawCircle(540, 760 - 130 * o, 150, fill(0xFFFFE08A, .7, 40)); [cv.drawPath(p, fill(c)) for p, c in ((poly([(300, 900), (300, 790), (420, 730), (560, 810), (690, 740), (780, 800), (780, 900)]), 0xFFDCE8FF), (poly([(300, 900), (300, 850), (520, 830), (780, 870), (780, 900)]), 0xFFFFFFFF))]; cv.restore()
    for w, a in ((250, .22), (150, .26), (70, .3)):
        p = poly([(300 - w * .1, 900), (780 + w * .1, 900), (780 + w, 1330), (300 - w, 1330)]); p.close(); q = fill(0xFFFFD873, 1, 12, True); q.setShader(skia.GradientShader.MakeLinear([(0, 900), (0, 1330)], [alpha(0xFFFFD873, a * 2 * o), alpha(0xFFFFD873, 0)])); cv.drawPath(p, q)
    for m in (-1, 1):
        cv.save(); cv.translate(540 + m * 240, 0); cv.scale(max(.16, 1 - .84 * o) * -m, 1); r = skia.Rect.MakeLTRB(0, 340, 240, 900); cv.drawRect(r, fill(0xFFBFE0FF, .28)); cv.drawRect(r, stroke(0xFFFFF4E0, 24)); cv.drawLine(0, 560, 240, 560, stroke(0xFFFFF4E0, 15)); [cv.drawPath(star(x, y, 30, 6, .3, .4), fill(0xFFFFFFFF, .7)) for x, y in ((60, 830), (150, 790), (70, 420))]; cv.restore()
    cv.drawRect(gl.makeOutset(24, 24), stroke(0xFF8C4A22, 36)); cv.drawRect(gl.makeOutset(38, 38), stroke(GOLD, 6)); cv.drawRoundRect(skia.Rect.MakeLTRB(230, 915, 850, 960), 12, 12, fill(0xFFA85A28)); [cv.drawPath(horn(330 + 105 * i, 322, 13), stroke(GOLD, 4)) for i in range(5)]
    for i in range(26): u = (t * .6 + i * .618) % 1; dot(cv, 540 + (230 + 190 * u) * sin(i * 2.4), 880 + 400 * u, 3 + i % 3 * 2, a=sin(u * math.pi) * o)
def mdastar(cv, t, d):
    """дөңгелек дастарқан: кеселер бірінен соң бірі жиналады"""
    q = back(cl(t * 2.4)); cv.drawCircle(540, 720, 430, fill(0xFFFFB347, .35, 110, True)); cv.save(); cv.translate(540, 720); cv.scale(q, q); cv.drawCircle(10, 22, 395, fill(0xFF000000, .4, 26)); [cv.drawCircle(0, 0, r, fill(c)) for r, c in ((392, 0xFF6B3016), (376, 0xFF9A1E2B), (360, 0xFFFFF4E0), (226, 0xFFA5202F), (214, 0xFFFFF4E0))]; cv.drawCircle(0, 0, 376, stroke(GOLD, 6))
    for i in range(16): cv.save(); cv.rotate(i * 22.5 + t * 3); cv.drawPath(horn(0, -338, 13), stroke(0xFFA5202F, 5)); cv.restore()
    cv.drawCircle(4, 8, 138, fill(0xFF000000, .3, 12)); cv.drawCircle(0, 0, 134, fill(0xFF1B4FA8)); cv.drawCircle(0, 0, 134, stroke(GOLD, 7)); cv.drawCircle(0, 0, 112, fill(0xFFF7FAFF))
    for i in list(range(7, 19)) + list(range(1, 7)) + [0]: R = 0 if i == 0 else (44 if i < 7 else 84); a = i * TAU / 6 + .3 if i < 7 else i * TAU / 12; x, y = R * cos(a), R * sin(a); cv.drawCircle(x + 2, y + 4, 29, fill(0xFF8A4A10, .6)); cv.drawCircle(x, y, 28, fill((0xFFE59A35, 0xFFF0AE4A)[i % 2])); cv.drawCircle(x - 7, y - 8, 9, fill(0xFFFFDE9A, .8, 3))
    for i in range(8):
        k = back(cl(t * 3.2 - .5 - i * .28))
        if k <= 0: continue
        a = -math.pi / 2 + i * TAU / 8; R = 284 + 260 * (1 - k); x, y = R * cos(a), R * sin(a); cv.save(); cv.translate(x, y); cv.scale(min(1, k), min(1, k)); cv.drawCircle(4, 8, 60, fill(0xFF000000, .3, 8)); cv.drawCircle(0, 0, 58, fill(0xFFFFFFFF)); cv.drawCircle(0, 0, 54, stroke(0xFF1B4FA8, 7)); cv.drawCircle(0, 0, 43, fill(0xFFC98A58)); cv.drawCircle(-11, -12, 14, fill(0xFFE8BC92, .8, 5)); cv.restore()
        for j in range(3): u = (t * .7 + j / 3 + i * .13) % 1; cv.drawCircle(x + 10 * sin(t * 3 + j * 2 + i), y - 70 * u, 9 + 16 * u, fill(0xFFFFFFFF, .3 * (1 - u), 8))
    cv.restore()
def magash(cv, t, d):
    """алтын бәйтерек: тамырынан өсіп, жапырағы жарқырайды"""
    rays(cv, 540, 640, 1200, t, 22, .4 * cl(t)); cv.drawCircle(540, 650, 400, fill(0xFF1A1030, .35, 110)); k = cl(t / 1.25); L = []
    def br(x, y, a, l, n, t0, r):
        u = ez((k - t0) / .24)
        if u <= 0: return
        x2, y2 = x + l * u * cos(a), y + l * u * sin(a); p = skia.Path(); p.moveTo(x, y); p.quadTo(x + l * u * .5 * cos(a + .18 * r), y + l * u * .5 * sin(a + .18 * r), x2, y2); w = 30 * .66 ** n; cv.drawPath(p, stroke(GOLD, w * 2, .4, w)); cv.drawPath(p, stroke(0xFF9A5E10, w)); cv.drawPath(p, stroke(0xFFFFD35A, w * .55))
        if n >= 2: L.append((x2, y2, n))
        if n < 5: [br(x2, y2, a + da + .03 * sin(t * 2 + n), l * .76, n + 1, t0 + .13, -r) for da in ((-.5, .46) if n else (-.62, 0, .62))]
    br(540, 1130, -math.pi / 2, 205, 0, 0, 1); [(lambda p: (p.moveTo(540, 1120), p.quadTo(540 + m * 60, 1150, 540 + m * 150 * cl(k * 3), 1160), cv.drawPath(p, stroke(0xFFE2A52C, 13))))(skia.Path()) for m in (-1, 1)]
    for i, (x, y, n) in enumerate(L):
        if n < 3: continue
        a = .6 + .4 * sin(t * 4 + i * 1.7); cv.drawCircle(x, y, 34, fill(0xFFFFC22E, .28 * a, 16, True))
        for m in range(5 if n < 5 else 4): r = random.Random(i * 7 + m); leaf(cv, x + 52 * (r.random() - .5), y + 46 * (r.random() - .5), 36 + 14 * r.random(), r.random() * 360 + 10 * sin(t * 3 + i + m), (0xFFFFD35A, 0xFFFFB22E, 0xFFFFE890, 0xFFF59E1E)[(i + m) % 4])
def qarush(cv, x, y, R, rot, c=0xFFFFFFFF, a=1.0):
    """бір қар ұшқыны"""
    w = max(3, R * .085)
    for j in range(6):
        cv.save(); cv.translate(x, y); cv.rotate(rot + j * 60); cv.drawLine(0, 0, 0, -R, stroke(c, w, a)); [cv.drawLine(0, -R * u, m * R * l, -R * (u + l * .75), stroke(c, w * .85, a)) for u, l in ((.42, .2), (.66, .25)) for m in (-1, 1)]; cv.restore()
    cv.drawPath(star(x, y, R * .22, 6, .62, rot * math.pi / 180), fill(c, a))
def tamshy(cv, x, y, s, a=1.0):
    p = skia.Path(); p.moveTo(x, y - 1.5 * s); p.cubicTo(x + .3 * s, y - .85 * s, x + s, y - .2 * s, x + s, y + .35 * s); p.cubicTo(x + s, y + .98 * s, x + .5 * s, y + 1.3 * s, x, y + 1.3 * s); p.cubicTo(x - .5 * s, y + 1.3 * s, x - s, y + .98 * s, x - s, y + .35 * s); p.cubicTo(x - s, y - .2 * s, x - .3 * s, y - .85 * s, x, y - 1.5 * s); p.close()
    g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeRadial((x - .25 * s, y + .1 * s), 1.5 * s, [alpha(0xFFE8FBFF, .95 * a), alpha(0xFF6FD0F8, .85 * a), alpha(0xFF1E86D8, .92 * a)], [0, .5, 1])); cv.drawPath(p, g); cv.drawPath(p, stroke(0xFFFFFFFF, max(2, s * .035), .9 * a)); cv.drawOval(skia.Rect.MakeXYWH(x - .68 * s, y - .1 * s, .24 * s, .55 * s), fill(0xFFFFFFFF, .85 * a, s * .03))
def mtabigat(cv, t, d):
    """сөйлейтін алты кейіпкер: тау, бұлақ, күн, ай, жел, қар"""
    rays(cv, 540, 740, 1200, t, 22, .3); q = ez(t); cv.drawCircle(540, 740, 400 * q, fill(0xFF0E1638, .35, 60)); shanyrak(cv, 540, 740, 105, cl(t / .9), t * .3)
    for i in range(6):
        k = back(cl(t * 2.6 - i * .3))
        if k <= 0: continue
        a = -math.pi / 2 + i * TAU / 6 + .05 * sin(t); cv.save(); cv.translate(540 + 300 * cos(a), 740 + 300 * sin(a)); cv.scale(k, k); cv.drawCircle(0, 0, 112, fill(0xFFFFC94A, .4, 26, True)); cv.drawCircle(0, 0, 98, fill((0xFF3E6FC4, 0xFF0F6E8C, 0xFF3FA3E8, 0xFF1B2358, 0xFF4B9CC8, 0xFF2E5FAE)[i])); cv.drawCircle(0, 0, 98, stroke(GOLD, 7)); c = skia.Path(); c.addCircle(0, 0, 94); cv.save(); cv.clipPath(c, doAntiAlias=True)
        if i == 0:
            for P, c1 in (([(-110, 100), (-40, -30), (20, 100)], 0xFF8FA8DC), ([(-40, 100), (30, -55), (110, 100)], 0xFFC4D4F4), ([(4, 2), (30, -55), (60, 6), (44, -4), (30, 12), (18, -4)], 0xFFFFFFFF), ([(-58, 4), (-40, -30), (-24, 6), (-40, -4)], 0xFFFFFFFF)): p = poly(P); p.close(); cv.drawPath(p, fill(c1))
        elif i == 1: tamshy(cv, 0, 4, 42)
        elif i == 2: rays(cv, 0, 0, 100, t * 3, 12, .9); cv.drawCircle(0, 0, 40, fill(0xFFFFD23E))
        elif i == 3: m = skia.Path(); m.addCircle(-4, 0, 54); n = skia.Path(); n.addCircle(22, -14, 48); cv.drawPath(skia.Op(m, n, skia.PathOp.kDifference_PathOp), fill(0xFFFFE9A8)); twinkle(cv, 38, -14, 17, 1)
        elif i == 4: [jel(cv, -70, y, l, t * 2 + y, 8) for y, l in ((-28, 92), (6, 118), (38, 80))]
        else: qarush(cv, 0, 0, 60, t * 30)
        cv.restore(); cv.restore()
def jel(cv, x, y, L, ph, w=14, a=1.0, c=0xFFFFFFFF):
    """жел: ұшы оралған толқын"""
    r = L * .17; P = [(x + L * u, y + L * .05 * sin(u * 6 + ph)) for u in [i / 20 for i in range(21)]]; x0, y0 = P[-1]; P += [(x0 + r * (1 - .012 * i) * sin(i * .16), y0 - r + r * (1 - .012 * i) * cos(i * .16)) for i in range(1, 31)]; cv.drawPath(poly(P), stroke(c, w * 2.2, .3 * a, w)); cv.drawPath(poly(P), stroke(c, w, a))
def mtamshy(cv, t, d):
    """мөлдір тамшы тамып, ішінде жүрек жарқырайды"""
    rays(cv, 540, 690, 1100, t, 20, .35)
    for i in range(4): u = (t * .55 + i / 4) % 1; cv.drawOval(skia.Rect.MakeLTRB(540 - 420 * u, 1080 - 90 * u, 540 + 420 * u, 1080 + 90 * u), stroke(0xFFE8FBFF, 9 * (1 - u) + 1, .9 * (1 - u)))
    q = back(cl(t * 2)); y = 700 - 420 * (1 - q) + 10 * sin(t * 3); tamshy(cv, 540, y, 205 * (1 + .02 * sin(t * 6))); k = back(cl(t * 2 - .9))
    if k > 0: cv.drawCircle(540, y + 70, 130, fill(0xFFFFE08A, .6 * k, 44, True)); cv.drawPath(heart(540, y + 70, 74 * k * (1 + .07 * sin(t * 7))), fill(0xFFFF4D6D)); cv.drawPath(heart(540, y + 70, 74 * k * (1 + .07 * sin(t * 7))), stroke(0xFFFFE9C0, 5))
    for i in range(12): u = (t * .8 + i * .618) % 1; tamshy(cv, 540 + 360 * sin(i * 2.4) * u, 1060 - 250 * 4 * u * (1 - u) * (.5 + .5 * abs(cos(i))), 12 + i % 3 * 5, cl((1 - u) * 4))
def mshuaq(cv, t, d):
    """күн шуағы баланың маңдайынан сипайды"""
    cv.save(); cv.translate(540, 520); cv.scale(.62, .62); cv.translate(-540, -660); mkulki(cv, t + .4, d); cv.restore(); qartobe(cv, 1140)
    for i in range(7): a = (i - 3) * .17 + .05 * sin(t * 2.4 + i); p = poly([(540 + 150 * sin(a), 650), (540 + 560 * sin(a) - 26, 1130), (540 + 560 * sin(a) + 26, 1130)]); p.close(); g = fill(0xFFFFD873, 1, 12, True); g.setShader(skia.GradientShader.MakeLinear([(0, 650), (0, 1130)], [alpha(0xFFFFD873, .75), alpha(0xFFFFD873, .08)])); cv.drawPath(p, g)
    for x, z, c, h, gi, ph in ((330, .95, 0xFF1FA7A0, 0xFFE8384F, True, 1), (750, .95, 0xFFE8384F, 0xFF2E7BD6, False, 0)): j = abs(sin(t * 3.4 + ph)); bala(cv, x, 1135 - 30 * j, z, t + ph, c, h, gi)
    for i in range(20): u = (t * .5 + i * .618) % 1; dot(cv, 540 + 420 * sin(i * 2.4) * (.3 + .7 * u), 660 + 470 * u, 3 + i % 3 * 2, a=sin(u * math.pi))
def mai(cv, t, d):
    """бұлтқа сүйеніп ұйықтаған ай, жіпке ілінген жұлдыздар"""
    cv.drawCircle(540, 680, 460, fill(0xFF0B1238, .5, 120)); cv.drawCircle(540, 660, 330, fill(0xFFFFE9A8, .35, 110, True))
    for i, (x, l) in enumerate(((170, 330), (300, 190), (800, 210), (920, 350))): L = (300 + l) * ez(t * 1.6 - i * .15); sx = x + 16 * sin(t * 1.6 + i); cv.drawLine(x, 286, sx, 286 + L * .8, stroke(0xFFFFE9A8, 3, .6)); q = star(sx, 286 + L * .8 + 30, 40, 5, .5, -math.pi / 2 + .2 * sin(t * 1.6 + i)); cv.drawPath(q, stroke(0xFFFFC94A, 20, .4, 12)); cv.drawPath(q, fill(0xFFFFDC7A))
    y = 690 + 12 * sin(t * 1.5) + 200 * (1 - back(cl(t * 1.8))); cv.save(); cv.translate(540, y); cv.rotate(-12 + 3 * sin(t * 1.5)); m = skia.Path(); m.addCircle(0, 0, 245); n = skia.Path(); n.addCircle(118, -58, 205); mo = skia.Op(m, n, skia.PathOp.kDifference_PathOp); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-245, 0), (160, 200)], [0xFFFFF6D0, 0xFFFFCB52])); cv.drawPath(mo, stroke(0xFFFFE9A8, 30, .5, 24)); cv.drawPath(mo, g)
    e = skia.Path(); e.moveTo(-165, 6); e.quadTo(-136, 36, -104, 10); cv.drawPath(e, stroke(0xFF6B3A10, 11)); [cv.drawLine(-160 + 24 * i, 18 + 8 * (i % 2), -168 + 26 * i, 36 + 8 * (i % 2), stroke(0xFF6B3A10, 6)) for i in range(3)]; u = skia.Path(); u.moveTo(-108, 92); u.quadTo(-78, 122, -44, 104); cv.drawPath(u, stroke(0xFF6B3A10, 11)); cv.drawCircle(-168, 72, 30, fill(0xFFFF8A6A, .55, 10)); cv.restore()
    for x, y2, z, v in ((330, 930, 1.0, 22), (700, 965, 1.25, -16)): [cv.drawCircle(x + v * t + dx * z, y2 + dy * z, r * z, fill(0xFFDCE6FF, .96)) for dx, dy, r in ((-120, 20, 60), (-50, -20, 82), (45, -34, 92), (130, 14, 64), (0, 32, 72))]
def mjel(cv, t, d):
    """жел қуанышты хаттарды ұшырып барады"""
    for i, (y, L) in enumerate(((420, 620), (590, 760), (770, 560), (930, 700))): x = -300 + (420 * t + i * 330) % 1100; jel(cv, x - 200, y, L * ez(t * 2 + .3), t * 3 + i, 16, .9)
    for i, (y, z, v, o) in enumerate(((600, 1.25, 260, 420), (880, 1.0, 260, 900), (430, .8, 260, 1180))):
        x = -200 + (v * t + o) % 1500; cv.save(); cv.translate(x, y + 46 * sin(t * 2.6 + i * 2)); cv.rotate(-9 + 9 * sin(t * 2.6 + i * 2 + 1)); cv.scale(z, z)
        for m in (-1, 1): p = skia.Path(); f = sin(t * 11 + i) * 34; p.moveTo(m * 60, -40); p.cubicTo(m * 120, -150 + f, m * 210, -130 + f, m * 235, -60 + f); p.cubicTo(m * 180, -62 + f * .6, m * 130, -20, m * 70, 6); p.close(); cv.drawPath(p, fill(0xFFFFFFFF, .95)); cv.drawPath(p, stroke(0xFFBCD6F6, 4))
        cv.drawRoundRect(skia.Rect.MakeLTRB(-112, -72, 120, 86), 12, 12, fill(0xFF0A1C38, .28, 12)); cv.drawRoundRect(skia.Rect.MakeLTRB(-116, -78, 116, 78), 12, 12, fill(0xFFFFF7E6)); cv.drawRoundRect(skia.Rect.MakeLTRB(-116, -78, 116, 78), 12, 12, stroke(GOLD, 6)); cv.drawPath(poly([(-112, -72), (0, 18), (112, -72)]), stroke(0xFFE2B45C, 7)); cv.drawPath(heart(0, 14, 34), fill(0xFFE8384F)); cv.restore()
def msyi(cv, t, d):
    """сүйінші: сый қорабы ашылып, шашу шашылады"""
    rays(cv, 540, 800, 1200, t, 22, .5); o = back(cl(t * 2 - .25)); sh = 7 * sin(t * 40) * cl(.5 - t) * 2; tiyndar(cv, 540, 860, t, 12, 480, 360, 30) if o > .2 else None
    if o > .2:
        for i in range(22): u = (t * .7 + i * .618) % 1; x, y = 540 + 430 * sin(i * 2.4) * u, 860 - 560 * (.6 + .4 * cos(i * 1.7)) * 4 * u * (1 - u); cv.save(); cv.translate(x, y); cv.rotate(t * 260 + i * 50); c = FWC[i % 6]; cv.drawOval(skia.Rect.MakeLTRB(-20, -12, 20, 12), fill(c, cl((1 - u) * 5))); [cv.drawPath((lambda p: (p.close(), p)[1])(poly([(m * 18, 0), (m * 36, -13), (m * 36, 13)])), fill(c, cl((1 - u) * 5))) for m in (-1, 1)]; cv.restore()
    cv.save(); cv.translate(540 + sh, 0); cv.drawOval(skia.Rect.MakeLTRB(-260, 1110, 260, 1170), fill(0xFF000000, .4, 18)); cv.drawRoundRect(skia.Rect.MakeLTRB(-215, 860, 215, 1145), 14, 14, fill(0xFF1B6FC8)); [cv.drawPath(horn(x, 1010, 34), stroke(GOLD, 8)) for x in (-130, 130)]; cv.drawRect(skia.Rect.MakeLTRB(-36, 860, 36, 1145), fill(0xFFFFC93C))
    cv.save(); cv.translate(-240 * cl(o), -190 * cl(o)); cv.rotate(-32 * cl(o)); cv.drawRoundRect(skia.Rect.MakeLTRB(-240, 790, 240, 874), 14, 14, fill(0xFF2F8BEA)); cv.drawRect(skia.Rect.MakeLTRB(-36, 790, 36, 874), fill(0xFFFFC93C))
    for m in (-1, 1): p = skia.Path(); p.moveTo(0, 790); p.cubicTo(m * 40, 690, m * 170, 680, m * 150, 760); p.cubicTo(m * 130, 800, m * 40, 796, 0, 790); p.close(); cv.drawPath(p, fill(0xFFFFC93C)); cv.drawPath(p, stroke(0xFFD98A12, 6))
    cv.restore(); cv.restore()
def mqar(cv, t, d):
    """үлкен қар ұшқындары баяу түседі"""
    rays(cv, 540, 560, 1200, t, 20, .3); R = 230 * back(cl(t * 2)); cv.drawCircle(540, 660, 330, fill(0xFF0A2A5C, .35, 90)); cv.drawCircle(540, 660, R, fill(0xFFBFE6FF, .5, 70, True)); qarush(cv, 543, 666, R, t * 22, 0xFF6FA8E8); qarush(cv, 540, 660, R, t * 22)
    for i in range(12): u = (t * .28 + i * .618) % 1; qarush(cv, 90 + (i * 263) % 900 + 40 * sin(t + i), 300 + 860 * u, 34 + i % 4 * 12, t * 40 * (1 if i % 2 else -1) + i * 20, a=.95 * sin(u * math.pi))
def altyn(cv, x, y, s, z, a=1.0, face="pf"):
    """алтын жазу, ортасы x"""
    f = skia.Font(ST[face], z); w = f.measureText(s); g = fill(0xFFFFFFFF, a); g.setShader(skia.GradientShader.MakeLinear([(0, y - z * .75), (0, y)], [0xFFFFF3C0, 0xFFFFC93C, 0xFFE0941A], [0, .5, 1])); cv.drawString(s, x - w / 2, y + z * .03, f, fill(0xFF3A1606, .7 * a, z * .06)); cv.drawString(s, x - w / 2, y, f, g)
def mjeti(cv, t, d):
    """қасиетті жеті саны ою шеңберінде"""
    cv.drawCircle(540, 720, 420, fill(0xFF0C1230, .5, 100)); rays(cv, 540, 720, 1200, t, 21, .5); k = cl(t / 1.1); c = skia.Path(); c.addCircle(540, 720, 300); glow(cv, c, 7, k); c = skia.Path(); c.addCircle(540, 720, 262); glow(cv, c, 3, k)
    for i in range(7): q = cl(t * 2.2 - i * .24); cv.save(); cv.translate(540, 720); cv.rotate(i * 360 / 7 + t * 9); glow(cv, horn(0, -352, 32), 6, q); twinkle(cv, 0, -281, 17, q * (.6 + .4 * sin(t * 5 + i))); cv.restore()
    q = back(cl(t * 2 - .3))
    if q > 0: cv.save(); cv.translate(540, 720); cv.scale(q, q); altyn(cv, 0, 148, "7", 430, 1, "mf"); cv.restore()
def mtilek7(cv, t, d):
    """жеті жұлдыз доға болып жанады"""
    rays(cv, 540, 1000, 1400, t, 21, .4, a0=math.pi, a1=TAU)
    for i in range(7):
        k = back(cl(t * 3 - i * .38))
        if k <= 0: continue
        a = math.pi * (1.1 + .8 * i / 6); x, y = 540 + 400 * cos(a), 1010 + 520 * sin(a) + 10 * sin(t * 3 + i); R = 68 * k; cv.drawCircle(x, y, R * 1.7, fill(0xFFFFC94A, .5, R * .7, True)); q = star(x, y, R, 5, .5, -math.pi / 2 + .12 * sin(t * 3 + i)); cv.drawPath(q, stroke(0xFFB8740F, 9)); cv.drawPath(q, fill(0xFFFFD75A)); cv.drawPath(star(x, y, R * .5, 5, .5, -math.pi / 2 + .12 * sin(t * 3 + i)), fill(0xFFFFF3C0))
    k = back(cl(t * 2 - .8)); cv.drawCircle(540, 900, 150, fill(0xFFFF5A72, .35 * cl(k), 50, True))
    if k > 0: cv.drawPath(heart(540, 890, 105 * k * (1 + .06 * sin(t * 7))), fill(0xFFE8384F)); cv.drawPath(heart(540, 890, 105 * k * (1 + .06 * sin(t * 7))), stroke(GOLD, 7))
def mshejire(cv, t, d):
    """алтын шежіре: бәйтеректің бойында жеті ата"""
    magash(cv, t + .55, d)
    for i, (x, y) in enumerate(((540, 1010), (440, 860), (640, 860), (330, 700), (540, 690), (750, 700), (540, 480))):
        k = back(cl(t * 3.4 - i * .42))
        if k <= 0: continue
        cv.save(); cv.translate(x, y); cv.scale(k, k); cv.drawCircle(0, 0, 76, fill(0xFFFFC94A, .5, 24, True)); cv.drawCircle(0, 0, 56, fill(0xFF7A1420)); cv.drawCircle(0, 0, 56, stroke(GOLD, 8)); altyn(cv, 0, 23, str(i + 1), 64, 1, "mf"); cv.restore()
def mshelpek(cv, t, d):
    """табаққа жеті шелпек бірінен соң бірі түседі"""
    cv.drawRect(skia.Rect.MakeWH(W, H), fill(0xFF1A0A06, .5)); cv.drawCircle(540, 820, 430, fill(0xFFFFB347, .45, 120, True)); steam(cv, t, ez(t * 1.5 - .4), (400, 540, 680), 560); cv.drawOval(skia.Rect.MakeLTRB(130, 1000, 950, 1170), fill(0xFF000000, .5, 22)); cv.drawOval(skia.Rect.MakeLTRB(130, 950, 950, 1150), fill(0xFF1B4FA8)); cv.drawOval(skia.Rect.MakeLTRB(130, 950, 950, 1150), stroke(GOLD, 8)); cv.drawOval(skia.Rect.MakeLTRB(185, 968, 895, 1118), fill(0xFFF7FAFF))
    for i in range(7):
        k = cl(t * 3.6 - i * .42)
        if k <= 0: continue
        b = k * k; y = 1025 - i * 27 - 620 * (1 - b); sq = 1 + .05 * sin(min(1, max(0, t * 3.6 - i * .42 - 1)) * math.pi); x = 540 + (i % 3 - 1) * 12; w = (335 - i * 4) * sq; P = [(x + w * cos(a) * (1 + .022 * sin(a * 6 + i * 2)), y + 84 * sin(a) * (1 + .03 * sin(a * 5 + i * 2)) + 7 * sin(a * 4 + i * 1.7)) for a in [j / 48 * TAU for j in range(49)]]; lo = poly([(u, v + 9) for u, v in P]); lo.close(); up = poly(P); up.close(); cv.drawPath(lo, fill(0xFF8F4E12)); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeRadial((x - 60, y - 16), 300, [0xFFFFE6A6, 0xFFF9C766, 0xFFE0963A], [0, .6, 1])); cv.drawPath(up, g); cv.drawPath(up, stroke(0xFFFFE9B0, 3, .7)); r = random.Random(i)
        for j in range(16): a = r.random() * TAU; R = .84 * math.sqrt(r.random()); z = 12 + 16 * r.random(); bx, by = x + w * R * cos(a), y + 72 * R * sin(a); cv.drawOval(skia.Rect.MakeLTRB(bx - z, by - z * .4, bx + z, by + z * .42), fill(0xFFC27A24, .75, 2)); cv.drawOval(skia.Rect.MakeLTRB(bx - z * .7, by - z * .42, bx + z * .5, by + z * .1), fill(0xFFFFEFC0, .8, 2))
def mqazyna(cv, t, d):
    mshapqan(cv, t, d); cv.save(); cv.translate(0, 75); mfly(cv, t * .6, d); cv.restore()
def mkitap(cv, t, d):
    """кітап оқыған бала, жеті тілдегі сәлем"""
    rays(cv, 540, 760, 1300, t, 21, .4); qartobe(cv, 1140); bala(cv, 540, 1130, 1.25, t * .6, 0xFF1F6FC8, 0xFFE8384F, False, False, 0); cv.save(); cv.translate(540, 905 + 6 * sin(t * 3)); cv.drawOval(skia.Rect.MakeLTRB(-170, -60, 170, 100), fill(0xFFFFE08A, .55, 36, True))
    for m in (-1, 1):
        for o, c in ((12, 0xFFA5202F), (0, 0xFFFFFFFF)): p = skia.Path(); p.moveTo(0, -30 + o); p.quadTo(m * 70, -72 + o, m * 150, -42 + o); p.lineTo(m * 150, 66 + o); p.quadTo(m * 70, 36 + o, 0, 78 + o); p.close(); cv.drawPath(p, fill(c)); cv.drawPath(p, stroke(0xFF8A1A28, 4)) if o else None
        for j in range(4): cv.drawLine(m * 26, -22 + j * 21, m * 128, -36 + j * 21, stroke(0xFF9AA8C0, 5))
    for m in (-1, 1): cv.drawCircle(m * 146, 30, 30, fill(0xFFFFF4E0))
    cv.restore()
    for i, (w, x, y, c) in enumerate((("Сәлем!", 250, 440, 0xFF00A7C4), ("Hello!", 560, 420, 0xFF3B62D6), ("Merhaba!", 850, 460, 0xFFE8384F), ("Привет!", 190, 620, 0xFF8E5BD8), ("Hola!", 900, 640, 0xFFFF8A3D), ("Bonjour!", 200, 800, 0xFF2E9E63), ("Hallo!", 890, 810, 0xFFD9489A))):
        k = back(cl(t * 3 - i * .36))
        if k <= 0: continue
        f = skia.Font(ST["mf"], 46); L = f.measureText(w) / 2 + 30; cv.save(); cv.translate(x, y + 9 * sin(t * 2.6 + i)); cv.scale(k, k); cv.drawRoundRect(skia.Rect.MakeLTRB(-L, -40, L, 44), 34, 34, fill(0xFF0A1C38, .3, 12)); q = poly([(-18 if x > 540 else 18, 30), (-44 if x > 540 else 44, 72), (-50 if x > 540 else 50, 28)]); q.close(); cv.drawPath(q, fill(c)); cv.drawRoundRect(skia.Rect.MakeLTRB(-L, -42, L, 40), 34, 34, fill(c)); cv.drawString(w, -L + 30, 15, f, fill(0xFFFFFFFF)); cv.restore()
def mjetiq(cv, t, d):
    """Жетіқарақшы: жұлдыздар бірінен соң бірі жанып, Темірқазықты нұсқайды"""
    P = [(170, 560), (330, 510), (450, 590), (570, 660), (620, 820), (850, 810), (850, 630)]; n = t * 4.4
    for i in range(50): r = random.Random(i); twinkle(cv, r.random() * W, 300 + r.random() * 800, 5 + 8 * r.random(), .35 + .3 * sin(t * 3 + i))
    for a, b, i in [(P[i], P[i + 1], i) for i in range(6)] + [(P[6], P[3], 6)]:
        k = cl(n - i - .3)
        if k > 0: cv.drawLine(*a, a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, stroke(0xFFBFD8FF, 16, .4, 9)); cv.drawLine(*a, a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, stroke(0xFFE8F2FF, 4, .9))
    for i, (x, y) in enumerate(P):
        k = back(cl(n - i))
        if k > 0: cv.drawCircle(x, y, 60 * k, fill(0xFFFFE08A, .6, 26, True)); twinkle(cv, x, y, 58 * k * (1 + .12 * sin(t * 6 + i)), 1, 0xFFFFF6DC); cv.drawCircle(x, y, 13 * k, fill(0xFFFFFFFF))
    k = cl(t * 1.6 - 2.3)
    if k > 0: [cv.drawCircle(850, 630 - 250 * k * (j + 1) / 8, 5, fill(0xFFFFE08A, .9)) for j in range(7)]; rays(cv, 850, 372, 300 * k, t, 12, .7); twinkle(cv, 850, 372, 84 * k, 1)
def mkok(cv, t, d):
    """жеті қат көк: жеті доғадан үйге нұр құйылады"""
    C = [0xFF1B2A7A, 0xFF2B4FB0, 0xFF3D7FD8, 0xFF5BB4EE, 0xFF9AD8F4, 0xFFFFE3A8, 0xFFFFC65A]
    for i in range(7):
        k = ez(t * 2.6 - i * .3)
        if k > 0: R = (630 - i * 62) * k; cv.drawArc(skia.Rect.MakeLTRB(540 - R, 1030 - R, 540 + R, 1030 + R), 180, 180, False, stroke(C[i], 56, .8)); cv.drawArc(skia.Rect.MakeLTRB(540 - R - 33, 997 - R, 573 + R, 1063 + R), 180, 180, False, stroke(GOLD, 4, .8)); a = math.pi * (1.5 + .3 * sin(i * 2.1 + t * .5)); twinkle(cv, 540 + R * cos(a), 1030 + R * sin(a), 20, k)
    o = cl(t * 1.5 - .9); p = poly([(490, 380), (590, 380), (860, 1120), (220, 1120)]); p.close(); g = fill(0xFFFFE9A8, 1, 22, True); g.setShader(skia.GradientShader.MakeLinear([(0, 300), (0, 1120)], [alpha(0xFFFFE9A8, .85 * o), alpha(0xFFFFE9A8, .15 * o)])); cv.drawPath(p, g); yurt(cv, 540, 1125, .95, .4 + t / .8, t)
    for i in range(24): u = (t * .7 + i * .618) % 1; dot(cv, 540 + (40 + 270 * u) * sin(i * 2.4), 320 + 780 * u, 4 + i % 3 * 2, a=sin(u * math.pi) * o)
def mkun7(cv, t, d):
    """аптаның жеті күні: жеті күн бірінен соң бірі жанады"""
    rays(cv, 540, 740, 1300, t, 21, .35)
    for i, w in enumerate(("Дс", "Сс", "Ср", "Бс", "Жм", "Сб", "Жс")):
        x, y = ((210, 530), (540, 500), (870, 530), (540, 775), (210, 980), (870, 980), (540, 1060))[(0, 1, 2, 3, 4, 6, 5)[i]]; k = back(cl(t * 3.2 - i * .4)); cv.drawCircle(x, y, 82, fill(0xFF0E1638, .45)); cv.drawCircle(x, y, 82, stroke(GOLD, 3, .6))
        if k <= 0: continue
        cv.save(); cv.translate(x, y); cv.scale(k * (1.2 if i == 3 else 1), k * (1.2 if i == 3 else 1)); cv.drawCircle(0, 0, 130, fill(0xFFFFB020, .5, 40, True))
        for j in range(14): cv.save(); cv.rotate(j * 360 / 14 + t * 24); p = poly([(-15, -84), (0, -122 - 8 * sin(t * 7 + j * math.pi)), (15, -84)]); p.close(); cv.drawPath(p, fill((0xFFFFC22E, 0xFFFF9A2E)[j % 2])); cv.restore()
        cv.drawCircle(0, 0, 88, fill(0xFFFFD84A)); cv.drawCircle(-22, -26, 46, fill(0xFFFFF0A0, .6, 18)); f = skia.Font(ST["mf"], 66); cv.drawString(w, -f.measureText(w) / 2, 24, f, fill(0xFF7A2E08)); cv.restore()
def sanaq(cv, T):
    """жоспардағы "sanaq": {сахна: сан} — күннің астында 1–7 алтын санауыш"""
    P = ST["P"]
    if "sanaq" not in P: return
    st = ST["st"]; i = max(k for k, x in enumerate(st) if x <= T); N = {int(k): v for k, v in P["sanaq"].items()}; lo, hi = min(N), max(N)
    if i < lo or i > hi: return
    a = cl((T - st[lo]) * 3) * (cl((st[hi + 1] - T) * 4) if hi + 1 < len(st) else 1)
    cv.drawRoundRect(skia.Rect.MakeLTRB(336, 294, 744, 350), 28, 28, fill(0xFF1A0A04, .6 * a))
    for j in range(7):
        x = 540 + (j - 3) * 56; on = [st[k] for k, v in N.items() if v == j + 1]; k = back(cl((T - on[0]) * 3)) if on and T >= on[0] else 0; q = star(x, 322, 17, 4, .55); cv.drawPath(q, fill(0xFF1A0A04, .6 * a)); cv.drawPath(q, stroke(GOLD, 2.5, .8 * a))
        if k > 0: cv.drawCircle(x, 322, 26 * k, fill(0xFFFFC94A, .6 * a, 12, True)); cv.drawPath(star(x, 322, 23 * k, 4, .55), fill(0xFFFFDC6A, a))
def aishyq(cv, x, y, R, rot=-20, a=1.0):
    """алтын жарты ай"""
    if R <= 1: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); m = skia.Path(); m.addCircle(0, 0, R); n = skia.Path(); n.addCircle(R * .42, -R * .1, R * .82); p = skia.Op(m, n, skia.PathOp.kDifference_PathOp); g = fill(0xFFFFFFFF, a); g.setShader(skia.GradientShader.MakeLinear([(-R, -R), (R, R)], [0xFFFFF6CC, 0xFFFFCB45, 0xFFDD8F1A], [0, .5, 1])); cv.drawPath(p, stroke(0xFFFFC94A, R * .16, .5 * a, R * .14)); cv.drawPath(p, g); cv.restore()
def mduga(cv, t, d):
    """дұға: жерден көкке көтерілген нұрлы тілектер"""
    rays(cv, 540, 430, 1300, t, 22, .5); k = back(cl(t * 2)); aishyq(cv, 520, 470, 130 * k, -24 + 3 * sin(t * 2)); twinkle(cv, 640, 440, 62 * k * (1 + .12 * sin(t * 6)), 1)
    for i in range(16):
        u = (t * .34 + i * .618) % 1; x = 540 + (i * 7 % 16 - 7.5) * 58 * (1 - .6 * u) + 18 * sin(t * 2 + i); y = 1180 - 640 * u; z = (20 + i % 4 * 7) * (1 - .45 * u); a = sin(u * math.pi) * cl(t * 2); cv.drawLine(x, y + z, x, y + z + 120, stroke(0xFFFFE08A, z * .5, .35 * a, z * .3)); cv.drawCircle(x, y, z * 1.9, fill(0xFFFFC94A, .55 * a, z, True)); cv.drawPath(heart(x, y, z * 1.25), fill((0xFFFFE9A8, 0xFFFF8FA3)[i % 2], a))
def mbesik(cv, t, d):
    """оюлы бесік тербеледі, үстінде ай мен жұлдыздар"""
    cv.drawCircle(540, 800, 450, fill(0xFFFFB347, .38, 130, True)); q = back(cl(t * 2)); aishyq(cv, 300, 450, 84 * q, -24)
    for i in range(9): twinkle(cv, 420 + i * 67, 400 + 70 * sin(i * 2.3), 13 + i % 3 * 9, (.5 + .5 * sin(t * 4 + i)) * cl(t * 2))
    cv.drawOval(skia.Rect.MakeLTRB(200, 1120, 880, 1176), fill(0xFF000000, .45, 18)); cv.save(); cv.translate(540, 1150); cv.scale(q, q); cv.rotate(5 * sin(t * 2.6)); W1, W2, GD = 0xFF8A3A1C, 0xFFB4582A, GOLD
    r = skia.Path(); r.moveTo(-330, -46); r.quadTo(0, 44, 330, -46); cv.drawPath(r, stroke(W1, 30)); cv.drawPath(r, stroke(GD, 5, .9))
    for m in (-1, 1):
        a = skia.Path(); a.moveTo(m * 262, -26); a.lineTo(m * 262, -380); cv.drawPath(a, stroke(W1, 34)); [cv.drawCircle(m * 262, y, 23, fill(W2)) for y in (-70, -170, -270, -370)]; [cv.drawCircle(m * 262, y, 23, stroke(GD, 4)) for y in (-70, -170, -270, -370)]; cv.drawCircle(m * 262, -418, 30, fill(GD))
    cv.drawRoundRect(skia.Rect.MakeLTRB(-300, -396, 300, -360), 18, 18, fill(W2)); cv.drawRoundRect(skia.Rect.MakeLTRB(-300, -396, 300, -360), 18, 18, stroke(GD, 4)); b = skia.Rect.MakeLTRB(-256, -150, 256, -44); cv.drawRoundRect(b, 20, 20, fill(W1)); cv.drawRoundRect(b, 20, 20, stroke(GD, 6)); [cv.drawPath(horn(-180 + i * 90, -92, 20), stroke(GD, 5)) for i in range(5)]
    c = skia.Path(); c.moveTo(-226, -384); c.quadTo(0, -408, 226, -384); c.quadTo(246, -260, 236, -142); c.quadTo(118, -112, 0, -140); c.quadTo(-118, -112, -236, -142); c.quadTo(-246, -260, -226, -384); c.close(); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeLinear([(-230, 0), (230, 0)], [0xFFC02A3C, 0xFFEF5566, 0xFFB02234], [0, .45, 1])); cv.drawPath(c, g); cv.drawPath(c, stroke(0xFFFFF0D0, 9)); cv.drawPath(horn(0, -262, 54), stroke(0xFFFFE9B0, 11)); [cv.drawPath(horn(m * 142, -250, 32), stroke(0xFFFFE9B0, 7)) for m in (-1, 1)]; [cv.drawLine(x, -400, x, -424, stroke(GD, 5)) for x in (-90, 0, 90)]; [cv.drawCircle(x, -428, 13, fill(CC)) for x, CC in ((-90, 0xFF2EC4F1), (0, 0xFFFFC93C), (90, 0xFF6FD07A))]; cv.restore()
    for i in range(6): u = (t * .4 + i / 6) % 1; cv.drawPath(heart(540 + 190 * sin(i * 2.4 + u * 2), 720 - 260 * u, 16 + 10 * u), fill(0xFFFF8FA3, .95 * sin(u * math.pi)))
def mshipa(cv, t, d):
    """шипа: жүрек соғып, тамыр соғысы алтынға айналады"""
    b = max(0, sin(t * 6)) ** 4; R = 255 * back(cl(t * 2)) * (1 + .07 * b); rays(cv, 540, 700, 1200, t, 22, .5)
    for i in range(3): u = (t * .9 + i / 3) % 1; cv.drawPath(heart(540, 700, R * (1 + .75 * u)), stroke(0xFFFFE9A8, 10 * (1 - u) + 1, .8 * (1 - u)))
    p = heart(540, 700, R); cv.drawPath(p, fill(0xFFFF5A72, .6, 50, True)); g = fill(0xFFFFFFFF); g.setShader(skia.GradientShader.MakeRadial((470, 610), 430, [0xFFFF8C9A, 0xFFE8304A, 0xFFA8142C], [0, .55, 1])); cv.drawPath(p, g); cv.drawPath(p, stroke(GOLD, 9)); L = [(150, 720), (370, 720), (415, 680), (455, 720), (490, 720), (525, 560), (575, 850), (615, 690), (645, 720), (930, 720)]; q = poly(L); glow(cv, q, 13, cl((t - .25) / 1.1), 0xFFFFF6DC)
    for i in range(18): u = (t * .5 + i * .618) % 1; twinkle(cv, 540 + (300 + 170 * u) * cos(i * 2.4), 690 + (300 + 170 * u) * sin(i * 2.4), 12 + i % 4 * 7, sin(u * math.pi) * cl(t * 2))
def mjar(cv, t, d):
    """екі жарты жүрек бір-біріне қосылады"""
    k = ez((t - .15) / .85); z = cl((t - .95) * 3); rays(cv, 540, 690, 1200, t, 22, .2 + .5 * z); R = 250 * (1 + .05 * z * sin(t * 7)); g = 260 * (1 - k); p = heart(540, 700, R); cv.drawPath(p, fill(0xFFFF6A80, .6 * z, 60, True))
    for m, c in ((-1, 0xFF2E86E0), (1, 0xFFE8384F)):
        cv.save(); cv.translate(m * g, 30 * sin(t * 4 + m) * (1 - k)); cv.rotate(m * 14 * (1 - k), 540, 700); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 540.5, H) if m < 0 else skia.Rect.MakeLTRB(539.5, 0, W, H)); cv.drawPath(p, fill(c)); cv.drawPath(p, stroke(GOLD, 20)); [cv.drawPath(horn(540 + m * 118, 620 + 105 * j, 40 - 12 * j), stroke(0xFFFFF0C8, 9 - 2 * j)) for j in (0, 1)]; cv.restore(); cv.restore()
    if z: cv.drawLine(540, 590, 540, 960, stroke(0xFFFFF6DC, 7, z)); cv.drawLine(540, 590, 540, 960, stroke(0xFFFFE08A, 26, .6 * z * (1 - .5 * cl(t - 1.3)), 14))
    for i in range(20):
        u = cl((t - 1) * .8 - i * .008)
        if 0 < u < 1: cv.drawPath(heart(540 + (120 + 420 * u) * cos(i * 2.4), 700 + (120 + 420 * u) * sin(i * 2.4), 13 + i % 4 * 7), fill((0xFFFF8FA3, 0xFFFFD75A)[i % 2], 1 - u))
def mkolik(cv, t, d):
    """қарлы жолмен келе жатқан көлік, алдында нұр"""
    rays(cv, 900, 640, 1300, t, 22, .45); qartobe(cv, 1050); rd = skia.Path(); rd.moveTo(-40, 1150); rd.cubicTo(260, 1060, 760, 1070, 1120, 1120); cv.drawPath(rd, stroke(0xFF39445E, 92)); cv.drawPath(rd, stroke(0xFFFFFFFF, 98, .0))
    for i in range(9): x = 1120 - ((i * 140 + 620 * t) % 1260); y = 1105 - 27 * sin((x + 40) / 1160 * math.pi) + 8; cv.drawLine(x, y, x + 62, y, stroke(0xFFFFD75A, 8))
    for i in range(6):   # жол бойындағы қарлы шыршалар
        x = 1200 - ((i * 250 + 330 * t) % 1500); z = .8 + .3 * (i % 3) / 2; y = 1052 - 34 * sin(cl(x / W) * math.pi)
        for j in range(3): w = (100 - j * 24) * z; yy = y - 62 * j * z; p = poly([(x - w, yy), (x, yy - 120 * z), (x + w, yy)]); p.close(); cv.drawPath(p, fill(0xFF1F6B57)); s = poly([(x - w * .5, yy - 60 * z), (x, yy - 120 * z), (x + w * .5, yy - 60 * z), (x + w * .2, yy - 48 * z), (x, yy - 64 * z), (x - w * .22, yy - 46 * z)]); s.close(); cv.drawPath(s, fill(0xFFFFFFFF))
    X = -260 + 740 * ez(t / 1.1); cv.save(); cv.translate(X, 1080 + 4 * sin(t * 15)); cv.rotate(-1.5); cv.scale(1.25, 1.25); L = poly([(205, -78), (720, -170), (720, 10)]); L.close(); g = fill(0xFFFFF0B0, 1, 10, True); g.setShader(skia.GradientShader.MakeLinear([(205, 0), (720, 0)], [0xCCFFF0B0, 0x00FFF0B0])); cv.drawPath(L, g); cv.drawOval(skia.Rect.MakeLTRB(-220, -8, 220, 22), fill(0xFF000000, .4, 10))
    c = skia.Path(); c.moveTo(-205, -28); c.lineTo(-208, -92); c.quadTo(-205, -122, -170, -126); c.lineTo(-120, -130); c.quadTo(-88, -206, -50, -208); c.lineTo(42, -208); c.quadTo(78, -206, 118, -130); c.quadTo(206, -122, 210, -84); c.lineTo(210, -28); c.close(); cv.drawPath(c, fill(0xFFE8384F)); cv.drawRect(skia.Rect.MakeLTRB(-208, -50, 210, -28), fill(0xFFB5202F)); [(p.close(), cv.drawPath(p, fill(0xFFFFE9A8))) for p in (poly([(-98, -130), (-72, -188), (-8, -188), (-8, -130)]), poly([(8, -130), (8, -188), (44, -188), (92, -130)]))]; cv.drawRoundRect(skia.Rect.MakeLTRB(182, -96, 212, -66), 8, 8, fill(0xFFFFF6C8)); cv.drawLine(-110, -222, 84, -222, stroke(0xFF5A2A12, 7)); [cv.drawRoundRect(skia.Rect.MakeXYWH(x, -222 - h, w, h), 6, 6, fill(k)) for x, w, h, k in ((-96, 82, 44, 0xFF2E7BD6), (-6, 70, 58, 0xFFFFB52E))]; cv.drawLine(-55, -222, -55, -266, stroke(0xFFFFFFFF, 7)); cv.drawLine(29, -222, 29, -280, stroke(0xFFE8384F, 7))
    for x in (-118, 122): cv.drawCircle(x, -18, 44, fill(0xFF1C2230)); cv.drawCircle(x, -18, 24, fill(0xFFDDE5F2)); cv.save(); cv.translate(x, -18); cv.rotate(t * 560); [(cv.rotate(72), cv.drawLine(0, 0, 0, -22, stroke(0xFF6A7690, 5))) for _ in range(5)]; cv.restore()
    cv.restore()
def mizde(cv, t, d):
    """алты тілектің ішінен өзіңдікін тап: нұр бірінен біріне көшеді"""
    rays(cv, 540, 740, 1200, t, 22, .3); cv.drawCircle(540, 740, 430, fill(0xFF0E1638, .4, 70)); n = int(t / .36) % 6; k0 = back(cl(t * 2)); cv.drawPath(heart(540, 735, 112 * k0 * (1 + .06 * sin(t * 7))), fill(0xFFE8384F)); cv.drawPath(heart(540, 735, 112 * k0 * (1 + .06 * sin(t * 7))), stroke(GOLD, 8))
    for i in range(6):
        k = back(cl(t * 3.4 - i * .2)); a = -math.pi / 2 + i * TAU / 6; on = i == n
        if k <= 0: continue
        cv.save(); cv.translate(540 + 300 * cos(a), 740 + 300 * sin(a)); z = k * (1.16 if on else 1); cv.scale(z, z); cv.drawCircle(0, 0, 124, fill(0xFFFFC94A, .95 if on else .3, 30, True)); cv.drawCircle(0, 0, 100, fill((0xFFB8324A, 0xFF12806A, 0xFF8A3FA8, 0xFF2466B8, 0xFFB56A10, 0xFF1C7FA0)[i])); cv.drawCircle(0, 0, 100, stroke(0xFFFFF0B8 if on else GOLD, 9 if on else 6)); wh = 0xFFFFFFFF
        if i == 0: [cv.drawLine(m * 44, 34, m * 44, -46, stroke(wh, 9)) for m in (-1, 1)]; cv.drawLine(-50, -44, 50, -44, stroke(wh, 11)); cv.drawRoundRect(skia.Rect.MakeLTRB(-38, -40, 38, 22), 8, 8, fill(0xFFFFC9D2)); cv.drawPath(horn(0, -6, 17), stroke(0xFFB8324A, 5)); q = skia.Path(); q.moveTo(-62, 32); q.quadTo(0, 66, 62, 32); cv.drawPath(q, stroke(wh, 10))
        elif i == 1: cv.drawPath(heart(0, 4, 56), fill(wh)); cv.drawPath(poly([(-58, 0), (-20, 0), (-6, -26), (12, 26), (24, 0), (58, 0)]), stroke(0xFF12806A, 9))
        elif i == 2: [cv.drawCircle(m * 24, 8, 36, stroke((0xFFFFD75A, wh)[m > 0], 11)) for m in (-1, 1)]; twinkle(cv, -24, -40, 24, 1)
        elif i == 3: p = poly([(-52, 56), (-10, -50), (10, -50), (52, 56)]); p.close(); cv.drawPath(p, fill(wh)); [cv.drawLine(0, y, 0, y + h, stroke(0xFF2466B8, w)) for y, h, w in ((-36, 14, 5), (-8, 18, 7), (26, 22, 9))]
        elif i == 4: [tenge(cv, x, y, 30) for x, y in ((-28, 24), (28, 24), (0, -20))]
        else: bala(cv, 0, 70, .36, t, 0xFFE8384F, 0xFFFFB52E, False, False, 1)
        cv.restore()
def mjuma(cv, t, d):
    """жұма: ою шеңберіндегі алтын ай, салбыраған шамдар"""
    cv.drawCircle(540, 640, 400, fill(0xFF0B1238, .45, 100)); rays(cv, 540, 640, 1300, t, 24, .5); k = cl(t / .9); c = skia.Path(); c.addCircle(540, 640, 268); glow(cv, c, 7, k)
    for i in range(8): cv.save(); cv.translate(540, 640); cv.rotate(i * 45 + t * 8); glow(cv, horn(0, -316, 28), 5, cl(t * 2 - i * .12)); cv.restore()
    q = back(cl(t * 2 - .1)); aishyq(cv, 520, 650, 172 * q, -22 + 2 * sin(t * 2)); p = star(622, 606, 58 * q, 5, .5, -math.pi / 2 + .1 * sin(t * 3)); cv.drawPath(p, stroke(0xFFFFC94A, 24, .5, 14)); cv.drawPath(p, fill(0xFFFFE58A))
    for i, (x, y) in enumerate(((110, 620), (970, 620), (215, 940), (865, 940))): cv.save(); cv.translate(x, 290); cv.rotate(3 * sin(t * 2 + i)); L = (y - 290) * ez(t * 1.8 - i * .1); cv.drawLine(0, 0, 0, L - 52, stroke(GOLD, 4)); cv.drawCircle(0, L, 100, fill(0xFFFFB347, .55, 32, True)); b = poly([(-16, L - 56), (16, L - 56), (42, L - 22), (34, L + 46), (-34, L + 46), (-42, L - 22)]); b.close(); cv.drawPath(b, fill(0xFFFFE08A)); cv.drawPath(b, stroke(0xFFB8740F, 7)); cv.drawLine(0, L - 54, 0, L + 46, stroke(0xFFB8740F, 4)); cv.drawCircle(0, L + 2, 15, fill(0xFFFFFFFF)); cv.restore()
def mbaq(cv, t, d):
    """шаңыраққа қонған бақ құсы"""
    rays(cv, 540, 820, 1500, t, 24, .22 * ez(t * 2)); shanyrak(cv, 540, 820, 220, t / .6, t * .25); u = ss(t / 1.1); x, y = 1150 - 610 * u, 330 + 235 * u - 60 * sin(u * math.pi); cv.drawCircle(x, y, 170, fill(0xFFE08A1E, .5, 60)); dove(cv, x, y, 1.5, t * (13 if u < 1 else 3), -1, 14 * (1 - u))
    for i in range(16): v = (t * .8 + i / 16) % 1; twinkle(cv, x + 150 * v + 50 * sin(i * 3), y + 40 * cos(i * 2) + 160 * v, 20 * (1 - v), 1 - v)
def mqydyr(cv, t, d):
    """жолға түскен нұр"""
    rays(cv, 640, 1150, 1500, t, 20, .5 * ez(t * 2), a0=math.pi, a1=TAU); m24(cv, t, d)
def mshapqan(cv, t, d): rays(cv, 470, 900, 1700, t * 1.5, 26, .5); [cv.drawCircle(1000 - ((i * 97) % 1000 + 420 * t) % 1000, 1080 - (i * 53) % 130, 40 + i % 4 * 18, fill(0xFFFFDFA0, .2, 26)) for i in range(16)]; dust(cv, t * 4, 80)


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
    ST.update(P=P, dir=os.path.join(os.path.dirname(os.path.abspath(plan)), P["name"]), pf=tf("playfair.ttf", 800), mf=skia.Typeface.MakeFromFile(os.path.join(FD, "mont-bold.ttf")))
    S = T["scenes"]; st = [max(0, s["s"] - .16) for s in S] + [P.get("end_card", T["dur"] + .3)]; st[0] = 0
    for i, x in enumerate(S):
        for w in x['words']: w['s'] = min(w['s'], st[i + 1] - .5)
    sh = []
    for i, im, m, w in P["shots"]:
        x = st[i] if w == 0 else (st[i] + 2.2 if w == 99 else S[i]["words"][w]["s"] - .08)
        sh.append((x, i, im, globals()[m]))
    ST.update(S=S, st=st, dur=P.get("dur", T["dur"] + 4.7), im={}, sh=sh)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ST["xy"] = (xx, yy)
    v = 1 - .32 * np.clip(np.hypot((xx - 540) / 800, (yy - 860) / 1250) - .55, 0, 1); s = 1 - .6 * np.clip((yy - 1020) / 420, 0, 1) ** 1.2
    ST["vig"] = (v * s)[..., None].astype(np.float32)


def loadimg(i):
    if i not in ST["im"]:
        if len(ST["im"]) > 3: ST["im"].pop(next(iter(ST["im"])))
        f = os.path.join(ST["dir"], i); f = f if os.path.exists(f + ".jpg") else os.path.join(os.path.dirname(ST["dir"]), ST["P"].get("assets", ""), i); d = cv2.imread(f + "d.png", 0); d = cv2.resize(d, (1240, 2200), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
        ST["im"][i] = (cv2.imread(f + ".jpg"), d)
    return ST["im"][i]


def bg(n, t, d):
    key = ST['sh'][n][2]; im, dep = loadimg(key); i = n; gk = int(key) if key.isdigit() else -1; xx, yy = ST["xy"]; u = t / max(d, 1.2); e = ss(cl(u)) * .6 + .4 * u
    z = (1.12 - .10 * e) if i % 2 else (1.0 + .10 * e); z = 1.12 / (z * (1 + .16 * (1 - ez(t / .4))))   # кіргенде серпінді наезд
    if d > 1.45: z /= 1 + .13 * ez((t - d * .5) / .28)      # ұзақ кадрдың ортасында серпінді жақындату
    X = 620 + (xx - 540) * z; Y = 1100 + (yy - 960) * z; D = cv2.remap(dep, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - .45
    m = [(1, .15), (-1, .1), (.2, -1), (-.2, 1)][i % 4]; a = 84 * (e - .5)
    X += D * a * m[0] + 6 * D * sin(t * 1.3); Y += D * a * m[1]
    if key == 'b12': im = bulaq(im, t)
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
    P = ST["P"]
    if i == 0 and "date" in P:      # күнделікті серия: күн мен апта күні
        a, b = P["date"]; cv.drawOval(skia.Rect.MakeLTRB(-60, 640, 1140, 1330), fill(0xFF2A0E04, .62 * cl(tl * 3), 90))
        for s, y, z, t0, g in (("Бүгін", 760, 84, 0, False), (a, 960, 190, .22, True), (b, 1230, 280, .62, True)):
            f = skia.Font(ST["mf" if s[0].isdigit() else "pf"], z); w = f.measureText(s); f.setSize(min(z, z * (860 if s[0].isdigit() else 940) / w)); w = f.measureText(s); cv.drawString(s, 540 - w / 2, y + 6, f, fill(0xFF1A0A02, .75 * cl((tl - t0) / .3), 16)); txt(cv, s, 540 - w / 2, y, f, (tl - t0) / .4, g, (tl - t0 - .3) / 1.0)
        return
    if i == len(ST["S"]) and "end" in P:
        y = 1190
        for j, (s, z, g) in enumerate(P["end"]): f = skia.Font(ST["mf" if s[0].isdigit() else "pf"], z * (.8 if s[0].isdigit() else 1)); w = f.measureText(s); y += z * 1.25 + (20 if j == 2 else 0); cv.drawString(s, 540 - w / 2, y + 5, f, fill(0xFF000000, .7 * cl(tl - j * .25), 14)); txt(cv, s, 540 - w / 2, y, f, (tl - j * .25) / .5, g, tl / 1.3 - .4)
        return
    if i == 29:
        k = tl / .7; f = skia.Font(ST["pf"], 250); w = f.measureText("2027"); txt(cv, "2027", 540 - w / 2, 1130, f, k, True, tl / 1.3 - .5)
        f = skia.Font(ST["pf"], 88)
        for j, s in enumerate(("Жаңа жылдарыңыз", "құтты болсын!")): w = f.measureText(s); txt(cv, s, 540 - w / 2, 1290 + j * 108, f, (tl - .35 - j * .2) / .5, j == 1, tl / 1.3 - .9)
        f = skia.Font(ST["pf"], 54); s = "Жақындарыңызға жолдаңыз"; w = f.measureText(s); txt(cv, s, 540 - w / 2, 1560, f, (tl - 1.1) / .5, False); cv.drawPath(heart(540, 1625, 20 * (1 + .15 * sin(tl * 7))), fill(0xFFFF5A72, cl(tl * 2 - 2.4))); return
    W_ = ST["S"][i]["words"]
    if i in P.get("pair", PAIR):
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
    y = (1540 if i == 17 and "end" not in P else 1440) - (len(L) - 1) * sz * .6
    for row in L:
        x = 540 - (sum(r[1] for r in row) + sp * (len(row) - 1)) / 2
        for w, ww in row:
            K = P.get("keys", KEY); key = w["w"].strip(",.!") in K or w["w"] in K; txt(cv, w["w"], x, y, f, (T - w["s"] + .1) / .3, key, (T - w["s"] - .1) / .7 if key else None); x += ww + sp
        y += sz * 1.28


def badge(cv, T):
    """күнделікті серия: күн мен апта күні видео бойы жоғарыда тұрады (бірінші сөйлемде сол жазу үлкен болып тұр)"""
    P = ST["P"]
    if "date" not in P: return
    a = 1.0 if len(ST["st"]) < 2 else cl((T - ST["st"][1]) / .35)
    if a <= 0: return
    d, w = P["date"]; fo = skia.Font(ST["mf"], 50); x1, x2 = fo.measureText(d), fo.measureText(w); g = 64; L = x1 + g + x2; x = 540 - L / 2; y = 236
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 44, y - 48, x + L + 44, y + 48), 48, 48)
    cv.drawRRect(r, fill(0xFF1A0A04, .3 * a, 16)); cv.drawRRect(r, fill(0xFF1A0A04, .66 * a)); cv.drawRRect(r, stroke(GOLD, 2.5, .9 * a))
    cv.drawString(d, x, y + 18, fo, fill(0xFFFFFFFF, a)); cv.drawCircle(x + x1 + g / 2, y, 6, fill(GOLD, a)); cv.drawString(w, x + x1 + g, y + 18, fo, fill(0xFFFFD873, a))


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
    if ST["P"].get("season") == "қыс" and SH[n][2] not in ST["P"].get("indoor", []): snow(cv, T, 95, .9, 11)      # қысқы күндерде бүкіл видеода қар жауады
    dust(cv, T, 22, 8, .7)
    text(cv, i, T, T - ST['st'][i], 0); badge(cv, T); sanaq(cv, T); sf.flushAndSubmit()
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


def cover(P, o):
    """обложка: "cover": {"bg": сурет, "top": , "big": [..], "sub": }"""
    c = P["cover"]; im = loadimg(c["bg"])[0]; im = cv2.resize(im[:, 1:1238], (W, H + 1))[:H].astype(np.float32); l = im.mean(2, keepdims=True); im = np.clip((l + (im - l) * 1.35) * 1.12, 0, 255); yy = np.mgrid[0:H, 0:W][0][..., None]; im *= 1 - .62 * np.clip((yy - 760) / 420, 0, 1)
    b = np.ascontiguousarray(np.dstack([im.astype(np.uint8), np.full((H, W), 255, np.uint8)])); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W, H, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), b, W * 4); cv = sf.getCanvas()
    fireworks(cv, 1.3, .22, 200, 800, seed=2); ornband(cv, 1); dust(cv, 3, 70)
    def line(s, y, z, gold):
        y -= P["cover"].get("up", 0)
        fo = skia.Font(ST["pf"], z); w = fo.measureText(s)
        if w > 900: fo = skia.Font(ST["pf"], z * 900 / w); w = 900
        cv.drawString(s, 540 - w / 2, y + 6, fo, fill(0xFF000000, .8, 14)); txt(cv, s, 540 - w / 2, y, fo, 1, gold)
    line(c["top"], 1010, 104, False); y = 1010
    for x in c["big"]: y += 205; line(x, y, 230, True)
    line(c["sub"], y + 120, 62, False); sf.flushAndSubmit(); cv2.imwrite(o, b[..., :3], [1, 93]); print(o)


def main():
    cmd, plan = sys.argv[1:3]; plan = os.path.abspath(plan); os.chdir(ROOT); init(plan); P = ST["P"]; nm = P["name"]; wd = os.path.join(".matin", nm)
    if cmd == "oblozhka": cover(P, "Дайын/%s_обложка.jpg" % nm); return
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
