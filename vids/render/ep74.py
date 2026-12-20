"""Ep 74 Self-Wrapping Stripes (standard, template v2, Fenrir): candy cane stripes aren't painted on. The first canes were
probably plain white sticks; hot candy is gold and only turns white when pulling fills it with air; red strips go around a
big white log, which is stretched into a rope and twisted, so the stripes wrap themselves. National Candy Cane Day, Dec 26.
Sources: National Geographic 2015 ("most likely a plain white sugar stick"; "We don't know who invented them ... or when and
where they first got their red-and-white stripes"), Smithsonian 2012 and 2014 (amber to white "as the stretching incorporates
air"), CS Monitor 2005 (strips placed on the log, then twisted), VPR ("up to 200 candy canes" from one loaf), NPR 2007."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep74'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['STRIPES', 'PAINTED'], 1: ['PLAIN', 'WHITE', 'NOBODY', 'KNOWS'],
                                                    2: ['BUT', 'TRICK.', 'GOLD.'], 3: ['AIR.', 'WHITE.'], 4: ['RED', '200'],
                                                    5: ['STRETCH', 'TWIST.'], 6: ['WRAP', 'THEMSELVES.']})
def split_chunk(chunks, i, head, frac):  # long lines: two short captions, so they never cover the art
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 4, 'Then red strips go around one big, fat candy log.', .56)
CHUNKS = split_chunk(CHUNKS, 3, 'Pull it and fold it, over and over, and it fills with air.', .71)
CHUNKS = split_chunk(CHUNKS, 1, 'The first ones were probably plain white sticks.', .54)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NOT PAINTED ON!'
CORNER_FUZZ = 'shock'
SERIES = None

RED, RED_D, CREAM = (222, 42, 56), (160, 24, 44), (253, 247, 238)
GOLD, GOLD_D = (240, 168, 52), (196, 116, 30)
COPPER, COPPER_D = (206, 120, 78), (150, 80, 54)

def overlay(img, text, u, y=270, size=112):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL, anchor='mm', stroke_width=11, stroke_fill=OUT)
def mix(a, b, t): return tuple(int(lerp(a[i], b[i], clamp(t, 0, 1))) for i in range(3))

# ------------------------------------------------------------ candy: real cylinder math, so twisting really wraps the stripes
def shade(s, v, e, r, twist, phase, strips, base, seed=0, ow=6.0):
    """s = length along the candy (px), v = -1..1 across it, e = outline distance 0..1. strips: (angle, half width, color, u)"""
    th = np.arcsin(np.clip(v, -1, 1))
    col = np.empty(s.shape + (3,), np.float32); col[...] = base
    wob = (0.035 * np.sin(s / 23.0 + seed * 2.1) + 0.02 * np.sin(s / 9.0 + seed)) * min(1, (62 / r) ** 1.6)
    for (c, hw, rgb, u) in strips:
        if u <= 0: continue
        d = (th + wob - (c + twist * s + phase) + math.pi) % (2 * math.pi) - math.pi
        m = np.abs(d) < hw
        col[m] = col[m] * (1 - u) + np.array(rgb, np.float32) * u
    sh = 0.70 + 0.30 * np.sqrt(np.clip(1 - (v + 0.18) ** 2 / 1.5, 0, 1))
    col *= sh[..., None]
    hi = np.exp(-((v + 0.5) / 0.13) ** 2) * 0.55
    col += (255 - col) * hi[..., None]
    edge = e > 1 - ow / r
    col[edge] = OUT
    a = np.where(e <= 1, 255, 0).astype(np.float32)
    return np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8)

def stripes(n=3, hw=0.42, thin=True, u=1.0):
    out = []
    for k in range(n):
        c = 2 * math.pi * k / n
        out.append((c, hw, RED, u))
        if thin: out.append((c + math.pi / n, 0.09, RED, u))
    return out

SS = 2
def stick(L, r, twist=0., phase=0., strips=(), base=CREAM, seed=0, caps=True, butt=False):
    w, h = int(L), int(2 * r + 8)
    y, x = np.mgrid[0:h * SS, 0:w * SS].astype(np.float32) / SS
    rr = r + 1.6 * np.sin(x / 37 + seed * 2)
    v = (y - h / 2) / rr; e = np.abs(v)
    if caps:
        k = r * 0.5
        ex = np.maximum(np.maximum(k - x, x - (w - k)), 0) / k
        e = np.sqrt(v ** 2 + ex ** 2)
    if butt:                             # rounded far end of the log
        xm = .42 * r * (1 - np.sqrt(np.clip(1 - v ** 2, 0, 1))); e = np.maximum(e, 1 - (x - xm) / r)
    return downsample(Image.fromarray(shade(x, v, e, r, twist, phase, strips, base, seed), 'RGBA'), w, h)

CW, CH, CR, CBR, CXA, CYA, CYB = 520, 860, 72, 142, 110, 250, 800     # cane canvas, tube radius, bend radius, stem x, bend y, foot y
def _cane_fields(seed):
    y, x = np.mgrid[0:CH * SS, 0:CW * SS].astype(np.float32) / SS
    cx = CXA + CBR; Ls = CYB - CYA
    rho = np.hypot(x - cx, y - CYA); ang = np.arctan2(CYA - y, x - cx)
    up = y < CYA; left = x < cx
    v = np.where(up, CBR - rho, np.where(left, x - CXA, cx + CBR - x))
    s = np.where(up, Ls + CBR * (math.pi - ang), np.where(left, CYB - y, Ls + math.pi * CBR + (y - CYA)))
    end = Ls + math.pi * CBR + 120
    r = CR + 1.8 * np.sin(s / 41 + seed * 2)
    v = v / r
    k = CR * .6
    ex = np.maximum(np.maximum(k - s, s - (end - k)), 0) / k
    return s, v, np.sqrt(v ** 2 + ex ** 2)
CF = [_cane_fields(s) for s in (1, 2, 3)]
def cane(b, twist, phase, strips, base=CREAM):
    s, v, e = CF[b]
    return downsample(Image.fromarray(shade(s, v, e, CR, twist, phase, strips, base, b), 'RGBA'), CW, CH)
def face(spr, x, y, mood='smile', k=1.0, blink=False):
    """big cartoon eyes and a mouth drawn on a sprite or frame"""
    def fn(pen):
        for ex in (-34, 34):
            if blink: pen.line([(90 + ex - 22, 70), (90 + ex, 78), (90 + ex + 22, 70)], OUT, 7, amp=.3); continue
            pen.ell(90 + ex, 68, 28, 34 if mood != 'wow' else 38, fill=(255, 255, 255), w=5, amp=.3)
            pen.dot(90 + ex + 4, 72, 14 if mood != 'wow' else 10, OUT); pen.dot(90 + ex + 9, 65, 5, (255, 255, 255))
        if mood == 'wow': pen.ell(90, 130, 15, 19, fill=(120, 30, 40), w=5, amp=.3)
        else: pen.poly([(64, 116), (90, 122), (116, 116), (106, 140), (90, 147), (74, 140)], (120, 30, 40), w=5, amp=.3)
    paste(spr, _face_cache.setdefault((mood, blink), make_sprite(180, 170, fn, seed=1)), x, y, k)
_face_cache = {}
TW = 0.0125                              # full candy-cane twist, radians per px

# ------------------------------------------------------------ sprites
def brush(pen):                          # 170x460 paintbrush, bristles down
    pen.poly([(66, 16), (104, 16), (114, 250), (56, 250)], (70, 150, 170), w=6)
    pen.poly([(48, 244), (122, 244), (126, 312), (44, 312)], (206, 206, 214), w=6)
    for y in (264, 290): pen.line([(48, y), (122, y)], (140, 140, 152), 4, amp=.3)
    pen.poly([(44, 312), (126, 312), (132, 380), (100, 440), (78, 424), (54, 442), (38, 380)], RED, w=6)
    pen.line([(64, 330), (62, 392)], (250, 120, 120), 7)
BRUSH = [make_sprite(170, 460, brush, seed=s) for s in (1, 2, 3)]
def can(pen):                            # 260x250
    pen.line([(40, 70)] + ellpts(130, 70, 90, 62, a0=180, a1=360) + [(220, 70)], (150, 150, 160), 7)
    pen.poly([(34, 70), (226, 70), (216, 226), (44, 226)], (200, 204, 214), w=6)
    pen.ell(130, 70, 96, 24, fill=RED, w=6)
    pen.poly([(60, 84), (100, 92), (98, 150), (84, 168), (72, 146), (64, 110)], RED, w=5)
CAN = [make_sprite(260, 250, can, seed=s) for s in (1, 2, 3)]
def jar(pen):                            # 520x560 glass jar, front half drawn over the sticks
    pen.poly(rrect(60, 120, 460, 540, 60), (200, 226, 240, 70), w=9)
    pen.poly(rrect(84, 70, 436, 130, 22), (176, 208, 228, 150), w=8)
    pen.line([(100, 190), (94, 440)], (255, 255, 255, 210), 16)
    pen.poly(rrect(160, 300, 360, 420, 14), (246, 228, 188), w=6)
    pen.text((260, 342), 'SUGAR', 52, (110, 60, 44)); pen.text((260, 390), 'STICKS', 42, (110, 60, 44))
JAR = [make_sprite(520, 560, jar, seed=s) for s in (1, 2, 3)]
def frame_q(pen):                        # 420x500 empty portrait
    pen.poly(rrect(14, 14, 406, 486, 18), (190, 136, 60), w=8)
    pen.poly(rrect(52, 52, 368, 400, 8), (70, 62, 88), w=6)
    pen.ell(210, 210, 74, 84, fill=(34, 30, 48), outline=None); pen.poly([(90, 398), (110, 320), (210, 290), (310, 320), (330, 398)], (34, 30, 48), outline=None)
    pen.text((210, 214), '?', 150, HL)
    pen.poly(rrect(84, 416, 336, 470, 8), (246, 226, 170), w=5); pen.text((210, 444), 'INVENTOR', 40, (90, 50, 36))
FRAME_Q = [make_sprite(420, 500, frame_q, seed=s) for s in (1, 2, 3)]
def pot(pen):                            # 520x380 copper pot, lip on the left
    pen.poly([(440, 110), (510, 96), (512, 130), (440, 150)], COPPER_D, w=6)
    pen.poly([(70, 90), (450, 90), (424, 310), (360, 350), (160, 350), (96, 310)], COPPER, w=8)
    pen.ell(260, 90, 192, 42, fill=COPPER_D, w=8); pen.ell(258, 98, 160, 28, fill=GOLD, w=5)
    pen.line([(120, 160), (140, 290)], (246, 180, 140), 14)
    pen.poly([(84, 78), (40, 92), (80, 122)], COPPER, w=6)
POT = [make_sprite(520, 380, pot, seed=s) for s in (1, 2, 3)]
def blob(color, hot):
    def fn(pen):                         # 760x380 soft lump of candy
        pts = [(40, 330), (60, 230), (170, 150), (300, 96), (440, 90), (590, 140), (700, 230), (724, 330), (600, 362), (380, 370), (160, 362)]
        smooth = []
        for i in range(len(pts)):
            p0, p1, p2, p3 = (pts[(i + j) % len(pts)] for j in (-1, 0, 1, 2))
            for t in (0, .25, .5, .75):
                smooth.append(tuple(.5 * (2 * p1[q] + (p2[q] - p0[q]) * t + (2 * p0[q] - 5 * p1[q] + 4 * p2[q] - p3[q]) * t * t + (3 * p1[q] - p0[q] - 3 * p2[q] + p3[q]) * t ** 3) for q in (0, 1)))
        pen.poly(smooth, color, w=8)
        hl = (255, 236, 160) if hot else (255, 255, 255)
        pen.line([(150, 220), (240, 160), (330, 134)], hl, 20); pen.dot(380, 126, 10, hl)
        dk = GOLD_D if hot else (216, 206, 206)
        pen.line([(120, 330), (330, 344), (560, 336), (670, 310)], dk, 9)
    return fn
BLOB_W = [make_sprite(760, 400, blob(CREAM, False), seed=s) for s in (1, 2, 3)]
BLOB_G = [make_sprite(760, 400, blob(GOLD, True), seed=s) for s in (1, 2, 3)]
def hook(pen):                           # 300x300 wall hook for pulling candy
    pen.poly(rrect(90, 10, 210, 110, 16), (120, 124, 140), w=7)
    for x in (112, 188): pen.dot(x, 32, 7, OUT); pen.dot(x, 88, 7, OUT)
    pen.line([(150, 60), (150, 190)] + ellpts(190, 190, 40, 44, a0=180, a1=0)[::-1] + [(230, 170)], OUT, 40, amp=.4)
    pen.line([(150, 60), (150, 190), (158, 214), (178, 232), (204, 232), (224, 212), (230, 172)], (186, 192, 206), 24, amp=.4)
HOOKS = [make_sprite(300, 300, hook, seed=s) for s in (1, 2, 3)]
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')
MINI = cane(0, TW, 0, stripes())

# ------------------------------------------------------------ backgrounds
def lights(pen, y=120):
    cols = [(250, 200, 90), (110, 200, 170), (240, 120, 130), (130, 170, 240)]
    pts = [(x, y + 34 * math.sin(x / 90)) for x in range(-20, 1120, 30)]
    pen.line(pts, (40, 50, 60), 6)
    for k, (x, yy) in enumerate(pts[1::4]): pen.ell(x, yy + 22, 13, 19, fill=cols[k % 4], w=4, amp=.3)
def _shop(stops, shelf, warm):
    img = bg_canvas(stops, glows=[(540, 780, 640, warm, .55)])
    def fn(pen):
        rng = random.Random(8)
        for y in (560, 860):
            for x0 in (0, 850):
                for k in range(2):
                    x = x0 + 62 + k * 112
                    c = rng.choice([(244, 170, 90), (120, 190, 170), (240, 140, 160), (160, 150, 220)])
                    pen.poly(rrect(x - 44, y - 130, x + 44, y - 6, 16), (190, 220, 226), w=5); pen.poly(rrect(x - 38, y - 84, x + 38, y - 10, 12), c, outline=None)
                    for _ in range(9): pen.dot(x + rng.uniform(-28, 28), y + rng.uniform(-76, -20), 9, mix(c, (255, 255, 255), .35))
                    pen.poly(rrect(x - 34, y - 152, x + 34, y - 128, 8), shelf, w=4)
                pen.poly([(x0 - 20, y - 6), (x0 + 250, y - 6), (x0 + 250, y + 22), (x0 - 20, y + 22)], shelf, w=6)
        lights(pen)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1960), (-30, 1960)], shelf, w=8)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1176), (-30, 1176)], mix(shelf, (255, 255, 255), .2), w=6)
        for x in (180, 470, 800): pen.line([(x, 1186), (x - 20, 1900)], mix(shelf, (0, 0, 0), .25), 6)
    return make_sprite(W, H, fn, seed=2, base=img)
SHOP = _shop([(0, (18, 74, 88)), (.6, (36, 118, 122)), (1, (18, 60, 74))], (134, 84, 66), (150, 226, 200))

def _old():
    img = bg_canvas([(0, (84, 62, 70)), (.6, (150, 108, 92)), (1, (84, 56, 54))], glows=[(540, 760, 620, (255, 214, 150), .6)])
    def fn(pen):
        for x in range(-20, 1100, 120): pen.line([(x, 0), (x, 1130)], (118, 84, 78), 5, amp=.8)
        pen.poly(rrect(60, 430, 330, 800, 12), (46, 66, 116), w=12)
        rng = random.Random(3)
        for _ in range(34): pen.dot(rng.uniform(76, 314), rng.uniform(446, 786), rng.uniform(3, 7), (238, 244, 255))
        pen.line([(195, 430), (195, 800)], (70, 46, 44), 10); pen.line([(60, 615), (330, 615)], (70, 46, 44), 10)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1960), (-30, 1960)], (110, 66, 52), w=8)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1172), (-30, 1172)], (142, 90, 66), w=6)
        for x in (200, 520, 840): pen.line([(x, 1182), (x + 10, 1900)], (84, 48, 40), 6)
    return make_sprite(W, H, fn, seed=3, base=img)
OLD = _old()

def _kitchen():
    img = bg_canvas([(0, (48, 50, 96)), (.6, (92, 84, 140)), (1, (50, 48, 90))], glows=[(540, 760, 660, (255, 196, 150), .5)])
    def fn(pen):
        for r in range(10):
            for k in range(7): pen.poly(rrect(k * 180 - 80 + (90 if r % 2 else 0), 60 + r * 108, k * 180 + 90 + (90 if r % 2 else 0), 160 + r * 108, 10), None, (116, 108, 164), 4, amp=.5)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1960), (-30, 1960)], (214, 218, 230), w=8)     # marble table
        for (a, b, c, d_) in ((40, 1240, 400, 1330), (500, 1500, 980, 1420), (120, 1640, 560, 1740), (700, 1230, 1060, 1280)): pen.line([(a, b), ((a + c) / 2, (b + d_) / 2 + 24), (c, d_)], (184, 188, 206), 5, amp=2)
    return make_sprite(W, H, fn, seed=5, base=img)
KITCHEN = _kitchen()

def _work():
    img = bg_canvas([(0, (250, 190, 170)), (.6, (255, 220, 190)), (1, (230, 160, 150))], glows=[(540, 760, 640, (255, 250, 226), .7)])
    def fn(pen):
        for x in range(0, 1100, 150):
            for y in range(40, 1100, 150): pen.ell(x + (75 if (y // 150) % 2 else 0), y, 16, 16, fill=(250, 176, 160), outline=None, amp=.5)
        pen.poly([(-30, 1060), (1110, 1060), (1110, 1960), (-30, 1960)], (96, 150, 156), w=8)
        pen.poly([(-30, 1060), (1110, 1060), (1110, 1104), (-30, 1104)], (136, 188, 190), w=6)
        for y in (1250, 1500, 1760): pen.line([(-10, y), (1090, y + 8)], (76, 126, 134), 5)
    return make_sprite(W, H, fn, seed=6, base=img)
WORK = _work()

def cross(d, x, y, r, u):
    for s in (-1, 1): d.line([(x - r * u * s, y - r * u), (x + r * u * s, y + r * u)], fill=OUT, width=54)
    for s in (-1, 1): d.line([(x - (r - 8) * u * s, y - (r - 8) * u), (x + (r - 8) * u * s, y + (r - 8) * u)], fill=(255, 76, 70), width=34)
def qmark(img, x, y, u, rot=0):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((x, y), '?', font=font(FONT_CAP, max(8, int(150 * u))), fill=(252, 248, 240), anchor='mm', stroke_width=10, stroke_fill=OUT)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE: a giant cane whose stripes keep winding; the paintbrush gets booted
    img = SHOP.copy(); b = boil(frame)
    kick = 1.45
    q = seg(tl, 2.2, 2.5)
    paste(img, CAN[b], 900 + 900 * ease_in(seg(tl, kick, kick + .6)), 1040, 1.0, rot=-160 * seg(tl, kick, kick + .6))
    c = cane(b, TW, -tl * 5.0, stripes())
    bl = .9 < tl < 1.0 or 2.75 < tl < 2.85
    face(c, CXA + 4, 400, 'wow' if tl > kick else 'smile', .86, bl)
    sq = 1 + .05 * math.sin(math.pi * seg(tl, kick, kick + .3)) * (1 if tl < kick + .3 else 0)
    paste(img, c, 530, 800 + 7 * math.sin(tl * 6), .92, rot=5 * math.sin(tl * 3.1 + .6), sx=1 / sq, sy=sq)
    u = seg(tl, kick, kick + .55)
    if u < 1:
        bx, by = 700 + 18 * math.sin(tl * 9), 870 + 60 * math.sin(tl * 4.5)
        paste(img, BRUSH[b], bx + 700 * ease_in(u), by - 500 * u, 1.0, rot=-52 + 8 * math.sin(tl * 9) - 400 * u)
    if kick - .35 < tl < kick + .4: cross(ImageDraw.Draw(img), 730, 850, 120, ease_back(seg(tl, kick - .35, kick - .15)) * (1 - ease(seg(tl, kick + .15, kick + .4))) + .001)
    for k, (x, y) in enumerate(((800, 640), (900, 800), (250, 640))): qmark(img, x, y + 10 * math.sin(tl * 5 + k), ease_back(seg(tl, 2.1 + k * .16, 2.4 + k * .16)))
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 540, 820)

def s2(tl, frame, sd):        # plain white sticks in an old shop jar, then an empty inventor's portrait
    img = OLD.copy(); b = boil(frame); T = durs[1] * .54 + .1
    drop = ease_back(seg(tl, T, T + .4), 1.3)
    jx = lerp(540, 330, ease(seg(tl, T - .1, T + .3)))
    for k, (dx, rot) in enumerate(((-120, 9), (-45, 4), (45, -4), (120, -9))):
        hop = 34 * abs(math.sin(tl * 5 + k * .9))
        up = ease_back(seg(tl, .05 + k * .1, .4 + k * .1))
        s = STICK_W[b].copy().rotate(90, expand=True)
        face(s, s.width / 2, 120, 'smile' if k != 1 or tl < T else 'wow', .5, int(tl * 3 + k) % 7 == 0)
        paste(img, s, jx + dx * .86, lerp(1100, 800, up) - hop * .6, 1.0, rot=rot)
    paste(img, JAR[b], jx, 880, 1.0)
    if tl > T: paste(img, FRAME_Q[b], 800, lerp(-200, 740, drop), 1.0, rot=6 * math.exp(-3 * (tl - T)) * math.sin(tl * 14) - 3)
    o = 1 - seg(tl, T - .15, T)
    overlay(img, 'NO STRIPES!', ease_back(seg(tl, .9, 1.2)) * o)
    overlay(img, 'WHO DID IT?', ease_back(seg(tl, T + .5, T + .8)))
    return img
STICK_W = [stick(560, 40, base=CREAM, seed=s) for s in (1, 2, 3)]

def s3(tl, frame, sd):        # the but: the white lump is really gold, hot from the pot
    img = KITCHEN.copy(); b = boil(frame); T = 1.45
    g = ease(seg(tl, T, T + .25))
    sq = 1 + .10 * math.sin(tl * 7) * (.4 + .6 * g)
    py = lerp(-260, 560, ease_back(seg(tl, T - .1, T + .4), 1.1))
    if tl > T + .35:                                  # syrup ribbon
        d = ImageDraw.Draw(img); y1 = lerp(620, 960, ease_in(seg(tl, T + .35, T + .6)))
        pts = [(612 + 10 * math.sin(y / 40 + tl * 12), y) for y in range(590, int(y1), 12)]
        if len(pts) > 1: d.line(pts, fill=OUT, width=60, joint='curve'); d.line(pts, fill=GOLD, width=44, joint='curve'); d.line([(x - 10, y) for x, y in pts], fill=(255, 226, 140), width=8)
    if g < 1: paste(img, BLOB_W[b], 500, 985, 1.0, sx=sq, sy=2 - sq)
    if g > 0: paste(img, BLOB_G[b], 500, 985, 1.0, sx=sq, sy=2 - sq, alpha=g)
    face(img, 480, 985, 'wow' if tl > T else 'smile', 1.25, .5 < tl < .62)
    if tl > T - .1: paste(img, POT[b], 800, py, 1.0, rot=34 + 3 * math.sin(tl * 8))
    for k in range(6):                                # steam
        p = (tl * .7 + k / 6) % 1
        if g > 0: glow(img, 230 + k * 100 + 24 * math.sin(p * 7 + k), 880 - 260 * p, 60 + 40 * p, (255, 244, 226), .34 * g * math.sin(math.pi * p))
    for k in range(7): sparkle(img, 210 + k * 95, 820 + (k % 3) * 60, 40 * math.sin(math.pi * seg(tl, T + k * .04, T + .6 + k * .04)))
    overlay(img, 'THE WHITE?', ease_back(seg(tl, .15, .42)) * (1 - seg(tl, T - .12, T)))
    overlay(img, "IT'S GOLD!", ease_back(seg(tl, T + .4, T + .7)))
    return img

def s4(tl, frame, sd):        # pull and fold on the hook; every fold lets in air and the gold fades to white
    img = KITCHEN.copy(); b = boil(frame); d = ImageDraw.Draw(img)
    cyc = sd / 5.0; n = int(tl / cyc); p = (tl % cyc) / cyc
    w = clamp(tl / (sd * .74), 0, 1)
    col = mix(GOLD, CREAM, ease(w)); dk = mix(GOLD_D, (206, 196, 202), w)
    hx, hy = 440, 560
    L = lerp(230, 560, ease(seg(p, 0, .62))) if p < .62 else lerp(560, 230, ease_in(seg(p, .62, 1)))
    th = clamp(92 * math.sqrt(250 / L), 50, 96); sw = 70 + 26 * math.sin(p * math.pi)
    sway = 22 * math.sin(tl * 4)
    loop_ = [(hx - 10 - sw * math.sin(math.pi * t) * .9 + sway * t, hy + L * t) for t in np.linspace(0, 1, 18)]
    loop_ += [(hx + 10 + sway + (sw * .9) * math.sin(math.pi * t) , hy + L * (1 - t)) for t in np.linspace(0, 1, 18)]
    def tube(pts, c, wd):
        d.line(pts, fill=c, width=int(wd), joint='curve')
        for q in pts: d.ellipse([q[0] - wd / 2, q[1] - wd / 2, q[0] + wd / 2, q[1] + wd / 2], fill=c)
    paste(img, HOOKS[b], hx - 40, hy - 70, 1.0)
    tube(loop_, OUT, th + 16); tube(loop_, col, th)
    for o in (-.26, .05, .3): d.line([(x + o * th, y) for x, y in loop_[2:17]], fill=dk, width=5, joint='curve'); d.line([(x + o * th, y) for x, y in loop_[20:34]], fill=dk, width=5, joint='curve')
    paste(img, HOOK_TIP[b], hx - 40, hy - 70, 1.0)
    bx, by = hx + sway, hy + L + 6
    face(img, bx, by - 6, 'wow' if p < .62 else 'smile', .78)
    # magnifier: the same candy up close, filling with bubbles
    m = ease_back(seg(tl, .35, .7)); mx, my, mr = 820, 740, int(168 * m)
    if m > .05:
        d.line([(mx + mr * .7, my + mr * .7), (mx + mr * 1.35, my + mr * 1.35)], fill=OUT, width=52); d.line([(mx + mr * .75, my + mr * .75), (mx + mr * 1.31, my + mr * 1.31)], fill=(230, 110, 90), width=32)
        d.ellipse([mx - mr - 20, my - mr - 20, mx + mr + 20, my + mr + 20], fill=OUT); d.ellipse([mx - mr - 12, my - mr - 12, mx + mr + 12, my + mr + 12], fill=(206, 212, 226)); d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=col, outline=OUT, width=6)
        rng = random.Random(5)
        for k in range(46):
            a, rr = rng.uniform(0, 6.283), (mr - 26) * math.sqrt(rng.random()); born = k / 46 * .95
            u = ease_back(clamp((w - born) / .08, 0, 1)); rad = rng.uniform(9, 22) * u
            if u > .05:
                x, y = mx + rr * math.cos(a) + 4 * math.sin(tl * 5 + k), my + rr * math.sin(a) + 4 * math.cos(tl * 4 + k)
                d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=mix(col, (255, 255, 255), .75), outline=dk, width=4); d.ellipse([x - rad * .5, y - rad * .55, x - rad * .1, y - rad * .15], fill=(255, 255, 255))
    Tw = durs[3] * .74
    overlay(img, 'PULL + FOLD', ease_back(seg(tl, .1, .4)) * (1 - seg(tl, 1.85, 2.0)))
    overlay(img, 'ADD AIR', ease_back(seg(tl, 2.0, 2.3)) * (1 - seg(tl, Tw - .1, Tw)))
    overlay(img, 'WHITE!', ease_back(seg(tl, Tw + .1, Tw + .4)))
    if tl > Tw: 
        for k in range(6): sparkle(img, 240 + k * 70, 620 + (k % 3) * 150, 44 * math.sin(math.pi * seg(tl, Tw + k * .05, Tw + .6 + k * .05)))
    return img
def hook_tip(pen): pen.line([(204, 232), (224, 212), (230, 172)], OUT, 40, amp=.4); pen.line([(196, 233), (224, 212), (230, 172)], (186, 192, 206), 24, amp=.4)
HOOK_TIP = [make_sprite(300, 300, hook_tip, seed=s) for s in (1, 2, 3)]

def twist_arrow(pen):                    # 200x380: an arrow curling round the front of the rope
    arc = ellpts(70, 180, 92, 150, a0=-84, a1=58)
    pen.line(arc, OUT, 40, amp=.3); hx, hy = arc[-1]
    head = [(hx + 46, hy + 6), (hx - 44, hy - 40), (hx - 52, hy + 70)]
    pen.poly(head, HL, w=8, amp=.3); pen.line(arc, HL, 24, amp=.3)
TWA = [make_sprite(200, 380, twist_arrow, seed=s) for s in (1, 2, 3)]
LOG_ST = [(-.78, .17, RED), (0, .17, RED), (.78, .17, RED), (1.57, .17, RED), (2.36, .17, RED), (3.14, .17, RED), (3.93, .17, RED), (4.71, .17, RED)]
def end_cap(img, x, y, r, t, rings):     # the log's round end: white middle, red strips around the rim
    d = ImageDraw.Draw(img); e = .42
    d.ellipse([x - r * e, y - r, x + r * e, y + r], fill=(246, 236, 228), outline=OUT, width=8)
    for k in range(8):
        if rings <= 0: break
        a = k * math.pi / 4 + t; pts = [(x + r * e * q * math.cos(a + o), y + r * q * math.sin(a + o)) for q, o in ((.96, -.17), (.96, 0), (.96, .17), (.74, .15), (.74, -.15))]
        d.polygon(pts, fill=mix((246, 236, 228), RED, rings))
    d.arc([x - r * e * .4, y - r * .4, x + r * e * .4, y + r * .4], 0, 300, fill=(220, 206, 204), width=6)

def s5(tl, frame, sd):        # red strips slap onto one fat log, then 200 little canes pop out
    img = WORK.copy(); b = boil(frame); T = durs[4] * .56 + .1
    r = 170; land = [.5, .95, 1.4]; y0 = 890 - 14 * sum(math.sin(math.pi * seg(tl, q, q + .16)) for q in land)
    st = []
    for k, (c, hw, rgb) in enumerate(LOG_ST[:3]): st.append((c, hw, rgb, 1.0 if tl > land[k] else 0))
    st += [(c, hw, rgb, 1.0) for c, hw, rgb in LOG_ST[3:]] if tl > land[2] else []
    lx = 500
    paste(img, stick(800, r, 0, 0, st, seed=b, caps=False, butt=True), lx, y0)
    end_cap(img, lx + 396, y0, r, 0, seg(tl, land[2], land[2] + .1))
    for k, q in enumerate(land):                      # strips fall in
        u = seg(tl, q - .38, q)
        if 0 < u < 1: paste(img, STRIP[b], lx, lerp(380, y0 + r * math.sin(LOG_ST[k][0]), ease_in(u)), 1.0, rot=8 * (1 - u) * (-1) ** k)
    face(img, lx - 60, y0 + 8, 'wow' if any(0 < tl - q < .25 for q in land) or tl > T else 'smile', 1.25, 1.9 < tl < 2.0)
    if tl > T:
        for k in range(18):                           # two rows of little canes spring out of the log
            row, i = k // 9, k % 9
            v = tl - T - abs(i - 4) * .07 - row * .18
            if v <= 0: continue
            u = ease_back(clamp(v / .4, 0, 1), 1.5)
            x, top = 92 + i * 112 + (row * 14 - 7), 605 - row * 180 + (i % 2) * 18
            paste(img, MINI, lerp(lx, x, u), lerp(y0 - r, top, u) + 9 * math.sin(tl * 6 + i), .2 * clamp(v / .15, .05, 1), rot=8 * math.sin(tl * 5 + k))
    overlay(img, 'ONE FAT LOG', ease_back(seg(tl, 1.6, 1.9)) * (1 - seg(tl, T - .15, T)))
    if tl > T: overlay(img, f'{int(200 * ease_out(seg(tl, T + .15, T + 1.25)))} CANES!', ease_back(seg(tl, T + .1, T + .35)), size=124)
    return shake(img, 7 if any(0 < tl - q < .12 for q in land) else 0, frame)
STRIP = [stick(800, 34, base=RED, seed=s) for s in (1, 2, 3)]

def s6(tl, frame, sd):        # stretch it thin, then twist: straight strips turn into spirals
    img = WORK.copy(); b = boil(frame); T = 1.62
    u = ease(seg(tl, .12, 1.3)); r = lerp(170, 74, u); L = lerp(800, 1500, u)
    tw = TW * .95 * ease(seg(tl, T, T + 1.0)); ph = -5.5 * max(0, tl - T) * ease(seg(tl, T, T + .5))
    n = [(c, hw * lerp(1, 1.25, u), rgb, 1.0) for c, hw, rgb in LOG_ST[::1]]
    y = 850 + 10 * math.sin(tl * 9) * (1 - u) + (6 * math.sin(tl * 30) if tl > T else 0)
    # twisting about the middle: shift phase so the center stays put
    if tl < T: st = n
    else:                                             # strips merge in pairs as the rope tightens: 8 thin lines -> 3 bold, 3 thin
        v = ease(seg(tl, T, T + .7)); st = [(c, hw, rgb, 1 - v) for c, hw, rgb, _ in n] + [(c, hw, rgb, v) for c, hw, rgb, _ in stripes()]
    spr = stick(L, r, tw, ph - tw * L / 2, st, seed=b, caps=False, butt=u < .9)
    paste(img, spr, 540, y)
    if u < .75: end_cap(img, 540 + L / 2 - 4, y, r, 0, 1)
    face(img, 500, y + 4, 'wow', lerp(1.25, .74, u))
    d = ImageDraw.Draw(img)
    if tl < T:
        for s in (-1, 1):
            a = 60 * ((tl * 2.2) % 1); x = 540 + s * (330 + a)
            v = seg(tl, .15, .35)
            if v > 0: d.polygon([(x, 520), (x + s * 110, 590), (x, 660)], fill=HL, outline=OUT, width=8)
    else:
        v = ease_back(seg(tl, T, T + .3)) * (1 + .06 * math.sin(tl * 16))
        for x in (170, 910): paste(img, TWA[b], x, y, v)
    overlay(img, 'STRETCH...', ease_back(seg(tl, .15, .42)) * (1 - seg(tl, T - .15, T)))
    overlay(img, 'TWIST!', ease_back(seg(tl, T + .05, T + .32)), size=132)
    return img

def s7(tl, frame, sd):        # payoff: back in the shop, the cane's straight strips wind into stripes by themselves; the Fuzz gapes, then grins
    img = SHOP.copy(); b = boil(frame)
    w = ease(seg(tl, .15, 1.35)); spin = -5 * max(0, tl - .2)
    c = cane(b, TW * w, spin, stripes())
    face(c, CXA + 4, 400, 'wow' if tl < 1.1 else 'smile', .86, 2.2 < tl < 2.3 or 3.1 < tl < 3.2)
    jump = 46 * abs(math.sin((tl - 1.3) * 5.2)) * math.exp(-1.1 * (tl - 1.3)) if tl > 1.3 else 0
    paste(img, c, 470, 800 - jump, .92, rot=5 * math.sin(tl * 3.1))
    f = ease_back(seg(tl, .5, .85))
    if f > 0: paste(img, (FUZZ_W if tl < 1.5 else FUZZ_H)[b], 850, lerp(1350, 1010, f) - (22 * abs(math.sin(tl * 7)) if tl > 1.5 else 0), .92)
    img.paste(SHOP.crop((0, 1130, W, H)), (0, 1130))
    for k in range(9): sparkle(img, 170 + k * 92, 520 + (k * 37 % 5) * 110, 46 * max(0, math.sin(math.pi * seg((tl - 1.2 - k * .09) % 1.5, 0, .8))) if tl > 1.2 else 0)
    overlay(img, 'SELF-WRAPPED!', ease_back(seg(tl, .75, 1.05)), size=116)
    return camera(img, lerp(1.05, 1.0, ease(seg(tl, 0, 1.5))), 540, 820)

FNS = [s1, s2, s3, s4, s5, s6, s7]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate(FNS)]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    T1, T4, T5 = durs[1] * .54 + .1, durs[3] * .74, durs[4] * .56 + .1
    cyc = (B[4] - B[3]) / 5
    sfx = [(A.scribble(.7), .25, .4, .3), (A.boing(), 1.42, .5, .2), (A.whoosh(.5), 1.5, .5, .5), (A.pop(), 2.15, .4, .3), (A.pop(), 2.31, .4, .5), (A.pop(), 2.47, .4, -.4)]
    sfx += [(A.pop(), B[1] + .1 + k * .1, .35, -.3 + k * .2) for k in range(4)] + [(A.chime(), B[1] + .95, .25, 0), (A.thud(), B[1] + T1 + .22, .6, .3), (A.stamp(), B[1] + T1 + .5, .35, 0)]
    sfx += [(A.pop(), B[2] + .2, .35, 0), (A.whoosh(.5), B[2] + 1.3, .45, .3), (A.sparkles(), B[2] + 1.5, .4, 0), (A.slurp(), B[2] + 1.85, .6, .2), (A.splash(), B[2] + 2.1, .3, 0)]
    sfx += [(A.whoosh(cyc * .7, k % 2 == 0), B[3] + k * cyc, .38, -.2) for k in range(5)] + [(A.pop(), B[3] + .5 + k * .33, .22, .5) for k in range(8)] + [(A.sparkles(), B[3] + T4 + .05, .4, 0)]
    sfx += [(A.thud(), B[4] + q, .7, 0) for q in (.5, .95, 1.4)] + [(A.pop(), B[4] + T5 + k * .12, .3, (-1) ** k * .5) for k in range(10)] + [(A.chime(), B[4] + T5 + 1.25, .35, 0)]
    sfx += [(A.slurp(), B[5] + .15, .7, 0), (A.whoosh(1.0), B[5] + .3, .4, 0), (A.boing(), B[5] + 1.6, .45, 0), (A.whoosh(.8), B[5] + 1.7, .5, .2)]
    sfx += [(A.whoosh(.9), B[6] + .15, .5, 0), (A.pop(), B[6] + .55, .45, .4), (A.boing(), B[6] + 1.3, .35, -.1), (A.sparkles(), B[6] + 1.35, .45, 0), (A.chime(), B[6] + 1.5, .3, 0)]
    cues = [(f'/home/claude/eps/{NAME}_vo_{i}.wav', s) for i, s in enumerate(starts)]
    return cues, sfx

if __name__ == '__main__':
    if sys.argv[1] == 'audio':
        import pf_audio as A
        cues, sfx = audio_plan()
        A.build(DUR, cues, sfx, f'/home/claude/eps/{NAME}/audio.wav', style=STYLE, loop=LOOP)
        print('audio ok')
    elif sys.argv[1] == 'preview' and 'LAST' in sys.argv[2]:
        EP.main([sys.argv[0], 'preview', sys.argv[2].replace('LAST', f'{DUR - 1 / FPS:.3f}')])
    else:
        EP.main(sys.argv)
