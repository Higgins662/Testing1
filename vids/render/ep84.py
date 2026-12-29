"""Ep 84 Squirrel Hunter (daily run Dec 29, 2026, for Jan 3, 2027): ground squirrels hunting voles, template v2 loop, Fenrir.
Smith, Ingbretson, Miner et al., "Vole hunting: novel predatory and carnivorous behavior by California ground squirrels",
Journal of Ethology 43:3-12 (doi 10.1007/s10164-024-00832-6); UC Davis release Dec 18, 2024. Briones Regional Park,
Contra Costa County, June 10-July 30, 2024: 74 vole events, 31 (42%) active hunts, 17 caught. Mostly short chases (19),
sometimes stalking low (3). The species is "primarily granivorous". The behavior "likely emerged, at least in part, in
response to" a vole boom (iNaturalist reports about 7x the 10-year average).
Guardrails: California ground squirrels only, one park, one summer; "probably" for the reason; voles always get away
here: no catch, no bite, no blood; no "first ever carnivorous squirrels"; no percentages in the VO."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep84'
STYLE = 'jazz'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SQUIRREL', 'HUNTING.', 'NOT', 'NUTS.'], 1: ['SEEDS', 'PLANTS.'],
                                                    2: [], 3: ['VOLES', 'EVERYWHERE'], 4: ['CROUCHING']})
_c = CHUNKS[2]                                      # split the long third line at its full stop
_m = _c['vs'] + _c['vd'] * 0.63
CHUNKS[2:3] = [dict(_c, t1=_m, text='But in one park, they were caught chasing voles.', vd=_m - _c['vs'], emph=['CHASING', 'VOLES']),
               dict(_c, t0=_m, text='Like chubby little mice.', vs=_m, vd=_c['vs'] + _c['vd'] - _m, emph=['CHUBBY'])]
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'SQUIRREL HUNTER?!'
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

FUR, FUR_D, FUR_L = (172, 132, 92), (126, 92, 62), (222, 194, 156)
MANTLE = (204, 176, 144)                            # the pale shoulder patch of a California ground squirrel
CREAM, PINK = (248, 234, 210), (226, 150, 140)
VOLE, VOLE_D, VOLE_L = (112, 78, 62), (80, 54, 44), (160, 120, 98)
GOLD, GOLD_D, GOLD_L = (226, 184, 98), (186, 140, 66), (244, 212, 134)
DIRT, DIRT_D = (188, 142, 98), (150, 108, 72)
OAK, OAK_D = (92, 124, 72), (66, 96, 56)

def frac(x): return x - math.floor(x)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img); f = font(FONT_CAP, max(2, int(50 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 36 * s, x + w / 2, y + 36 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

# ------------------------------------------------------------ backgrounds: golden California summer hills
def _hills(seed, gy, path=True):
    base = bg_canvas([(0, (104, 178, 222)), (0.34, (186, 220, 226)), (0.46, (252, 236, 196)), (1, (232, 190, 110))],
                     glows=[(860, 420, 420, (255, 246, 206), 0.6)])
    def fn(pen):
        rng = random.Random(seed)
        pen.poly([(-20, gy - 170), (200, gy - 280), (460, gy - 210), (760, gy - 320), (1100, gy - 200), (1100, gy + 40), (-20, gy + 40)],
                 GOLD_L, w=5, amp=2)
        for k in range(7):                          # round oaks dotted over the hills
            x = 40 + k * 165 + rng.uniform(-30, 30); y = gy - 190 + rng.uniform(-50, 30); r = rng.uniform(34, 62)
            pen.line([(x, y), (x, y + r + 16)], OUT, 9, amp=0.5)
            pen.ell(x, y, r * 1.25, r, fill=OAK if k % 2 else OAK_D, w=5, amp=2.5)
        pen.poly([(-20, gy), (360, gy - 26), (760, gy - 6), (1100, gy - 24), (1100, 1960), (-20, 1960)], GOLD, w=6, amp=1.6)
        if path:
            pen.poly([(-20, gy + 90), (1100, gy + 70), (1100, gy + 290), (-20, gy + 310)], DIRT, w=5, amp=2)
            for _ in range(24):
                pen.ell(rng.uniform(0, 1080), rng.uniform(gy + 120, gy + 270), rng.uniform(5, 13), rng.uniform(4, 8), fill=DIRT_D, outline=None, amp=0.4)
        for _ in range(110):
            x, y = rng.uniform(0, 1080), rng.uniform(gy + 14, 1890)
            if path and gy + 70 < y < gy + 330: continue
            pen.line([(x, y), (x + rng.uniform(-10, 10), y - rng.uniform(18, 38))], rng.choice([GOLD_D, GOLD_L]), 5, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=base)
G1 = 860
HILL1, HILL2, HILL3 = _hills(5, G1), _hills(8, 760, False), _hills(13, 700, False)

# ------------------------------------------------------------ sprites
def fluffy_tail(pen, pts, r0, r1):
    """bushy tail along a polyline: dark base silhouette, light frosted fringe"""
    shapes = []
    n = len(pts)
    for i in range(n - 1):
        for j in range(4):
            t = j / 4; u = (i + t) / (n - 1)
            x, y = lerp(pts[i][0], pts[i + 1][0], t), lerp(pts[i][1], pts[i + 1][1], t)
            r = lerp(r0, r1, math.sin(math.pi * min(1, u * 0.8 + 0.12)))
            shapes.append(ellpts(x, y, r, r))
    rng = random.Random(pen.seed * 7 + 1)
    for sh in shapes[2:]:                           # wispy hairs sticking out all around
        for x, y in rng.sample(sh, 7):
            cx, cy = sum(p[0] for p in sh) / len(sh), sum(p[1] for p in sh) / len(sh)
            pen.line([(x, y), (x + (x - cx) * 0.42 - 8, y + (y - cy) * 0.42)], OUT, 6, amp=0.4)
    pen.silhouette(shapes, (158, 128, 98), w=5, amp=1.4)
    for sh in shapes[2:]:
        for x, y in rng.sample(sh, 3):
            cx, cy = sum(p[0] for p in sh) / len(sh), sum(p[1] for p in sh) / len(sh)
            pen.line([(cx + (x - cx) * 0.6, cy + (y - cy) * 0.6), (x, y)], FUR_L, 5, amp=0.3)
    for i in range(n - 1):
        for _ in range(9):
            t = rng.random()
            x, y = lerp(pts[i][0], pts[i + 1][0], t), lerp(pts[i][1], pts[i + 1][1], t)
            dx, dy = rng.uniform(-r1 * 0.6, r1 * 0.6), rng.uniform(-r1 * 0.6, r1 * 0.6)
            pen.line([(x + dx, y + dy), (x + dx - 18, y + dy + rng.uniform(-6, 6))], rng.choice([FUR_L, FUR_D]), 4, amp=0.3)

def speckles(pen, cx, cy, rx, ry, n, seed=3):
    rng = random.Random(seed)
    for _ in range(n):
        a, q = rng.uniform(0, 6.28), math.sqrt(rng.random())
        x, y = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a)
        pen.ell(x, y, 6, 4, fill=FUR_L, outline=None, amp=0.2)

def head_side(pen, hx, hy, fierce=True):
    pen.ell(hx - 34, hy - 72, 17, 28, rot=12, fill=FUR_D, w=5, amp=0.5)
    pen.ell(hx, hy, 88, 68, rot=-6, fill=FUR, w=6, amp=1)
    pen.ell(hx + 66, hy + 18, 44, 34, fill=CREAM, w=5, amp=0.6)
    pen.ell(hx + 40, hy + 24, 40, 30, fill=CREAM, outline=None, amp=0.5)
    pen.ell(hx - 8, hy - 70, 19, 30, rot=-8, fill=FUR, w=5, amp=0.5)
    pen.ell(hx - 8, hy - 66, 9, 17, rot=-8, fill=PINK, outline=None, amp=0.3)
    pen.ell(hx + 104, hy + 6, 14, 11, fill=(60, 40, 40), w=3, amp=0.3)
    pen.ell(hx + 22, hy - 14, 27, 25, fill=CREAM, outline=None, amp=0.4)        # pale eye ring
    pen.dot(hx + 26, hy - 13, 17, OUT); pen.dot(hx + 33, hy - 19, 6, (255, 255, 255))
    if fierce:
        pen.line([(hx - 6, hy - 46), (hx + 50, hy - 30)], OUT, 9, amp=0.3)      # determined brow
    pen.line([(hx + 56, hy + 36), (hx + 74, hy + 42), (hx + 92, hy + 32)], OUT, 5, amp=0.3)
    for k in (-1, 0, 1):
        pen.line([(hx + 74, hy + 20 + 5 * k), (hx + 30, hy + 26 + 16 * k)], (90, 70, 60), 2.5, amp=0.3)

def leg(pen, x0, y0, x1, y1, r, col):
    pen.silhouette([capsule(x0, y0, x1, y1, r), ellpts(x1 + 16, y1 + 4, r + 12, r * 0.62)], col, w=5, amp=0.7)

def sq_run(pose):
    """canvas 860x460, facing right"""
    def fn(pen):
        if pose == 'A':                             # stretched, flying
            fluffy_tail(pen, [(270, 215), (205, 160), (150, 105), (80, 78)], 28, 56)
            leg(pen, 290, 270, 190, 340, 20, FUR_D); leg(pen, 580, 280, 690, 350, 17, FUR_D)
            pen.ell(430, 235, 215, 84, rot=4, fill=FUR, w=6, amp=1.2)
            pen.ell(440, 272, 160, 38, rot=4, fill=CREAM, outline=None, amp=1)
            pen.ell(570, 200, 72, 44, rot=8, fill=MANTLE, outline=None, amp=1)
            leg(pen, 320, 280, 230, 372, 25, FUR); leg(pen, 600, 275, 730, 325, 18, FUR)
            speckles(pen, 400, 205, 130, 38, 22); head_side(pen, 690, 180)
        elif pose == 'B':                           # gathered, back arched
            fluffy_tail(pen, [(300, 240), (225, 185), (165, 130), (90, 105)], 28, 56)
            leg(pen, 380, 290, 500, 372, 20, FUR_D); leg(pen, 560, 290, 470, 360, 17, FUR_D)
            pen.ell(440, 225, 180, 108, rot=0, fill=FUR, w=6, amp=1.2)
            pen.ell(450, 285, 125, 36, fill=CREAM, outline=None, amp=1)
            pen.ell(560, 190, 62, 48, rot=-10, fill=MANTLE, outline=None, amp=1)
            leg(pen, 370, 300, 460, 392, 26, FUR); leg(pen, 580, 290, 520, 385, 18, FUR)
            speckles(pen, 420, 185, 110, 46, 22); head_side(pen, 672, 200)
        else:                                       # crouch: belly to the ground, rump up
            fluffy_tail(pen, [(250, 260), (170, 280), (100, 310), (40, 300)], 28, 52)
            pen.ell(420, 300, 210, 78, rot=6, fill=FUR, w=6, amp=1.2)
            pen.ell(300, 262, 112, 92, fill=FUR, w=6, amp=1.2)
            pen.ell(330, 285, 90, 60, fill=FUR, outline=None, amp=1)
            pen.ell(560, 285, 62, 38, fill=MANTLE, outline=None, amp=1)
            leg(pen, 310, 330, 360, 385, 24, FUR); leg(pen, 580, 345, 670, 385, 18, FUR)
            speckles(pen, 370, 260, 150, 40, 24); head_side(pen, 680, 280)
    return fn
SQ = {p: [make_sprite(860, 460, sq_run(p), seed=s) for s in (1, 2, 3)] for p in 'ABC'}

def sq_sit(level):
    """upright, facing us. canvas 700x820; cheeks swell with level 0..3"""
    def fn(pen):
        fluffy_tail(pen, [(470, 700), (580, 640), (620, 520), (580, 410)], 30, 50)
        pen.ell(250, 762, 84, 34, fill=FUR_D, w=5); pen.ell(450, 762, 84, 34, fill=FUR_D, w=5)
        pen.ell(350, 590, 176, 190, fill=FUR, w=6, amp=1.4)
        pen.ell(350, 620, 112, 142, fill=CREAM, outline=None, amp=1.2)
        for sx in (-1, 1):
            pen.ell(350 + sx * 135, 470, 44, 58, rot=-sx * 20, fill=MANTLE, outline=None, amp=1)
            pen.ell(350 + sx * 96, 140, 32, 50, rot=-sx * 14, fill=FUR, w=5, amp=0.6)
            pen.ell(350 + sx * 96, 146, 15, 28, rot=-sx * 14, fill=PINK, outline=None, amp=0.3)
        pen.ell(350, 280, 150, 138, fill=FUR, w=6, amp=1.2)
        rng = random.Random(5)
        for _ in range(12):
            pen.ell(350 + rng.uniform(-75, 75), 176 + rng.uniform(-14, 34), 6, 4, fill=FUR_L, outline=None, amp=0.2)
        c = 52 + 24 * level
        for sx in (-1, 1):
            pen.ell(350 + sx * (62 + 18 * level), 350, c, c * 0.84, fill=FUR_L, w=5, amp=0.8)
        pen.ell(350, 338, 64, 48, fill=CREAM, outline=None, amp=0.5)
        for sx in (-1, 1):
            pen.ell(350 + sx * 66, 252, 33, 32, fill=CREAM, outline=None, amp=0.4)
            pen.dot(350 + sx * 64, 254, 21, OUT); pen.dot(350 + sx * 64 + 7, 246, 7, (255, 255, 255))
        pen.ell(350, 312, 18, 13, fill=(60, 40, 40), w=3, amp=0.3)
        pen.line([(326, 350), (350, 360), (374, 350)], OUT, 5, amp=0.3)
        pen.poly([(340, 358), (360, 358), (359, 380), (341, 380)], (255, 252, 244), w=3, amp=0.2)
        for sx in (-1, 1):
            pen.silhouette([capsule(350 + sx * 140, 500, 350 + sx * 44, 520, 24)], FUR, w=5, amp=0.7)
    return fn
SIT = [[make_sprite(700, 820, sq_sit(l), seed=s) for s in (1, 2, 3)] for l in range(4)]

def vole_side(phase):
    """chubby, tiny ears, short tail. canvas 340x240, facing right"""
    def fn(pen):
        pen.line([(66, 150), (36, 138), (16, 146)], VOLE_D, 9, amp=0.5)
        dx = 16 if phase else -12
        pen.ell(110 - dx, 206, 24, 11, fill=PINK, w=4, amp=0.3); pen.ell(222 + dx, 206, 22, 10, fill=PINK, w=4, amp=0.3)
        pen.ell(158, 134, 108, 76, fill=VOLE, w=6, amp=1.2)
        pen.ell(160, 176, 78, 26, fill=VOLE_L, outline=None, amp=0.8)
        pen.ell(248, 128, 62, 52, fill=VOLE, w=6, amp=0.8); pen.ell(222, 136, 52, 48, fill=VOLE, outline=None, amp=0.6)
        pen.ell(222, 86, 21, 18, fill=VOLE_L, w=4, amp=0.4)
        pen.dot(264, 116, 15, (255, 252, 244)); pen.dot(268, 117, 10, OUT); pen.dot(271, 113, 4, (255, 255, 255))
        pen.ell(309, 134, 10, 9, fill=PINK, w=3, amp=0.2)
        pen.ell(276, 158, 10, 8, fill=(60, 30, 34), w=3, amp=0.2)
        for k in range(5): pen.line([(80 + k * 26, 90 - 6 * (k % 3)), (70 + k * 26, 100)], VOLE_L, 4, amp=0.3)
    return fn
VS = [[make_sprite(340, 240, vole_side(p), seed=s) for s in (1, 2, 3)] for p in (0, 1)]

def vole_front(pen):
    """peeking up, facing us. canvas 300x320"""
    pen.ell(150, 220, 104, 110, fill=VOLE, w=6, amp=1.2); pen.ell(150, 256, 64, 70, fill=VOLE_L, outline=None, amp=0.8)
    for sx in (-1, 1): pen.ell(150 + sx * 66, 58, 23, 20, fill=VOLE_L, w=4, amp=0.4)
    pen.ell(150, 118, 96, 80, fill=VOLE, w=6, amp=1)
    for sx in (-1, 1):
        pen.ell(150 + sx * 56, 142, 34, 28, fill=VOLE_L, outline=None, amp=0.4)
        pen.dot(150 + sx * 40, 104, 14, OUT); pen.dot(150 + sx * 40 + 5, 99, 5, (255, 255, 255))
        pen.ell(150 + sx * 34, 206, 18, 13, fill=PINK, w=4, amp=0.3)
    pen.ell(150, 130, 13, 10, fill=PINK, w=3, amp=0.2)
    pen.poly([(142, 152), (158, 152), (157, 168), (143, 168)], (255, 248, 226), w=3, amp=0.2)
VF = [make_sprite(300, 320, vole_front, seed=s) for s in (1, 2, 3)]

def tuft_fn(h, seed0):
    def fn(pen):
        rng = random.Random(seed0)
        for k in range(15):
            x = 30 + k * 15
            tip = x + rng.uniform(-50, 50); hh = h * rng.uniform(0.6, 1)
            pen.poly([(x - 9, h + 10), (tip, h + 10 - hh), (x + 11, h + 10)], rng.choice([GOLD, GOLD_L, GOLD_D]), outline=(120, 84, 40), w=3, amp=0.7)
    return fn
TUFT = [make_sprite(270, 200, tuft_fn(180, 20 + s), seed=s) for s in (1, 2, 3)]
TALL = [make_sprite(270, 340, tuft_fn(320, 30 + s), seed=s) for s in (1, 2, 3)]

def seed_fn(pen):
    pen.poly([(60, 10), (86, 54), (76, 96), (60, 108), (44, 96), (34, 54)], (236, 214, 164), w=5, amp=0.5)
    for dx in (-10, 4): pen.line([(60 + dx, 34), (60 + dx * 1.3, 88)], (96, 76, 60), 5, amp=0.3)
def leaf_fn(pen):
    pen.poly([(60, 6), (92, 40), (84, 84), (60, 104), (36, 84), (28, 40)], (120, 172, 84), w=5, amp=0.7)
    pen.line([(60, 20), (60, 116)], OAK_D, 5, amp=0.4)
SEEDS = [make_sprite(120, 120, seed_fn, seed=s) for s in (1, 2, 3)]
LEAFS = [make_sprite(120, 120, leaf_fn, seed=s) for s in (1, 2, 3)]

def hole_fn(front):
    def fn(pen):
        if not front:
            pen.ell(170, 80, 160, 62, fill=DIRT, w=5, amp=1.5); pen.ell(170, 74, 112, 36, fill=(66, 44, 34), w=5, amp=0.8)
        else:                                       # the near lip hides whatever is inside the hole
            pts = ellpts(170, 74, 112, 36, a0=180, a1=360) if False else [(170 + 112 * math.cos(a), 74 + 36 * math.sin(a)) for a in [math.pi * i / 20 for i in range(21)]]
            out = [(170 + 160 * math.cos(a), 80 + 62 * math.sin(a)) for a in [math.pi * i / 20 for i in range(21)]]
            pen.poly(pts + out[::-1], DIRT, w=5, amp=0.6)
    return fn
HOLE = [make_sprite(340, 160, hole_fn(False), seed=s) for s in (1, 2, 3)]
LIP = [make_sprite(340, 160, hole_fn(True), seed=s) for s in (1, 2, 3)]
FUZZ_S = fuzz_sprites('shock')

def above(img, spr, cx, cy, cut, scale=1.0, rot=0, flip=False):
    """paste a sprite but hide everything below y = cut (it is inside a hole)"""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    paste(lay, spr, cx, cy, scale, rot=rot, flip=flip)
    if cut < H: lay.paste((0, 0, 0, 0), (0, int(cut), W, H))
    img.alpha_composite(lay)

def puff(img, x, y, r, a):
    if r < 3 or a <= 0.02: return
    lay = Image.new('RGBA', (int(r * 2.4) + 4,) * 2, (0, 0, 0, 0)); c = lay.width / 2
    ImageDraw.Draw(lay).ellipse([c - r, c - r * 0.8, c + r, c + r * 0.8], fill=(238, 210, 170, int(230 * a)), outline=OUT + (int(220 * a),), width=4)
    img.alpha_composite(lay, (int(clamp(x - c, 0, W - 1)), int(clamp(y - c, 0, H - 1))))

# ------------------------------------------------------------ frame one: the chase (tau = 0 at the seam)
CP = 0.34                                           # one gallop bound
V = 1150                                            # ground scroll, px/s
SX, SY, VX, VY = 425, 850, 905, 985
def ground(img, frame, tau, front=False):
    for k in range(5):
        span = 1500
        if not front:
            x = 1300 - frac((tau * V * 0.8 + k * 300) / span) * span; paste(img, TUFT[k % 3], x, G1 + 25, 0.75)
        elif k < 3:
            x = 1300 - frac((tau * V * 1.25 + 160 + k * 500) / span) * span; paste(img, TUFT[k % 3], x, G1 + 305, 1.05)

def chase(img, frame, tau):
    ground(img, frame, tau)
    u = frac(tau / CP + 0.12)
    pose = 'A' if u < 0.56 else 'B'
    hop = 46 * math.sin(math.pi * seg(u, 0.0, 0.56)) if pose == 'A' else 0
    d = ImageDraw.Draw(img)
    for k in range(4):                              # dust kicked up behind
        q = frac(tau / CP * 0.5 + k / 4)
        puff(img, 190 - 180 * q, 1048 - 50 * q, 16 + 34 * q, 1 - q)
    vu = frac(tau / (CP * 0.62))
    paste(img, VS[int(vu * 2) % 2][boil(frame)], VX, VY - 30 * math.sin(math.pi * vu), 0.95, rot=8 * math.cos(math.pi * vu))
    for k in range(2):                              # a sweat drop off the vole
        q = frac(tau * 1.7 + k * 0.5)
        x, y, r = VX - 40 - 80 * q, VY - 110 - 60 * q, 12 * (1 - q)
        if r > 2: d.ellipse([x - r, y - r * 1.3, x + r, y + r * 1.3], fill=(140, 208, 246), outline=OUT, width=3)
    paste(img, SQ[pose][boil(frame)], SX, SY - hop, 1.06, rot=(3 if u < 0.28 else -4) if pose == 'A' else 2)
    ground(img, frame, tau, front=True)

def s1(tl, frame, sd):        # FRAME ONE (payoff): a ground squirrel at full gallop, right behind a chubby vole
    img = HILL1.copy(); chase(img, frame, tl)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0.2, sd))), 620, 900)

def s2(tl, frame, sd):        # SEEDS + PLANTS: the same squirrel sitting up, stuffing its cheeks
    img = HILL2.copy()
    lv = min(3, int(seg(tl, 0.35, sd - 0.7) * 4))
    ph = frac(tl * 3.2)
    paste(img, SIT[lv][boil(frame)], 540, 800, 0.92, sx=1 + 0.02 * math.sin(ph * 6.28), sy=1 - 0.02 * math.sin(ph * 6.28))
    mx, my = 540, 748
    for k in range(9):
        a = seg(tl, 0.1 + k * 0.27, 0.7 + k * 0.27)
        if 0 < a < 1:
            sgn = -1 if k % 2 else 1
            x = lerp(540 + sgn * 560, mx, ease_in(a) * 0.5 + a * 0.5); y = lerp(640 + 60 * (k % 3), my, a) - 150 * math.sin(math.pi * a)
            paste(img, (SEEDS if sgn < 0 else LEAFS)[boil(frame)], x, y, lerp(1.5, 0.45, ease_in(a)), rot=tl * 300 * sgn)
    tag(img, 190, 560, 'SEEDS', s=ease_back(seg(tl, 1.25, 1.5))); tag(img, 895, 560, 'PLANTS', col=(200, 226, 170), s=ease_back(seg(tl, 1.8, 2.05)))
    overlay(img, 'SEED EATERS', ease_back(seg(tl, 0.3, 0.6)))
    return img

HX = [170, 560, 880]; HY = [800, 1040, 860]
def s3(tl, frame, sd):        # BUT... VOLES?!: vole dives in a burrow, the squirrel dives after it and gets stuck; the vole pops out elsewhere
    img = HILL3.copy()
    for x, y in zip(HX, HY): paste(img, HOLE[boil(frame)], x, y, 1.0)
    run = seg(tl, 0.0, 1.0); srun = seg(tl, 0.32, 1.35)
    if run < 1:
        x, y = lerp(-120, HX[1], run), lerp(900, HY[1] - 70, run) - 70 * abs(math.sin(run * 12)) - 90 * math.sin(math.pi * seg(run, 0.75, 1))
        paste(img, VS[int(tl * 14) % 2][boil(frame)], x, y, 0.8, rot=-30 * seg(run, 0.88, 1))
    if srun < 0.86:
        q = srun / 0.86; g = frac(tl / 0.36)
        paste(img, SQ['A' if g < 0.55 else 'B'][boil(frame)], lerp(-420, 330, q), 850 - 40 * math.sin(math.pi * g), 0.8)
    elif srun < 1:
        q = (srun - 0.86) / 0.14
        above(img, SQ['A'][boil(frame)], lerp(330, 540, q), lerp(850, 900, q) - 90 * math.sin(math.pi * q), HY[1] + 6, 0.8, rot=lerp(0, -70, q))
    else:                                           # stuck: rump and tail stick out and wiggle
        w = math.sin(tl * 17) * 5
        above(img, SQ['A'][boil(frame)], 556 + w, 985, HY[1] + 6, 0.8, rot=-82 + w)
        for k in range(3):
            puff(img, 420 + 140 * k, 1015 - 50 * seg(tl, 1.35, 1.9), 44 * (1 - seg(tl, 1.4, 2.0)) + 1, 1 - seg(tl, 1.4, 2.0))
    paste(img, LIP[boil(frame)], HX[1], HY[1], 1.0)
    up = ease_back(seg(tl, 1.75, 2.05))
    if up > 0.02:
        above(img, VF[boil(frame)], HX[2], HY[2] + 170 - 250 * up, HY[2] + 10, 1.15, rot=4 * math.sin(tl * 7))
        paste(img, LIP[boil(frame)], HX[2], HY[2], 1.0)
        tag(img, HX[2], 545, 'VOLE', col=HL, s=ease_back(seg(tl, 2.0, 2.25)))
    overlay(img, 'BUT... VOLES?!', ease_back(seg(tl, 0.05, 0.35)))
    return img

SPOTS = [(130, 640), (330, 590), (740, 600), (950, 650), (90, 830), (985, 840), (270, 760), (815, 765), (180, 990), (905, 1000), (330, 1100), (745, 1105), (540, 1130)]
def s4(tl, frame, sd):        # VOLES EVERYWHERE: they pop up all around until the squirrel's seed drops
    img = HILL3.copy()
    def pops(sel):
        for i in sel:
            x, y = SPOTS[i]; t0 = 0.08 + 0.11 * ((i * 5) % 13)
            u = ease_back(seg(tl, t0, t0 + 0.25))
            if u <= 0.02: continue
            b = 16 * abs(math.sin(tl * 7 + i * 1.7)); s = 0.42 + 0.34 * (y - 580) / 550
            above(img, VF[boil(frame, off=i)], x, y + 190 * s * (1 - u) - b, y + 95 * s, s)
            paste(img, TUFT[i % 3], x, y + 70 * s, s * 0.95)
    pops([i for i in range(13) if SPOTS[i][1] < 900])
    paste(img, SIT[1][boil(frame)], 540, 810, 0.72, flip=frac(tl * 0.9) > 0.5, rot=3 * math.sin(tl * 5))
    q = seg(tl, 0.9, 1.5)
    paste(img, SEEDS[boil(frame)], 575 + 60 * q, lerp(800, 1090, ease_in(q)), 0.6, rot=-220 * q, alpha=1 - seg(tl, 1.8, 2.0))
    pops([i for i in range(13) if SPOTS[i][1] >= 900])
    overlay(img, 'SO MANY VOLES', ease_back(seg(tl, 0.05, 0.35)))
    return img

SPRING = 0.8
def s_last(tl, frame, sd):    # CROUCHING: belly down in tall grass, rump wiggling, the Fuzz peeks; it springs into frame one's chase
    img = HILL1.copy(); tau = tl - sd
    if tau >= -SPRING:
        chase(img, frame, tau)
        out = seg(tau, -SPRING, -SPRING + 0.35)
        if out < 1:
            for k in range(6): paste(img, TALL[k % 3], 60 + k * 130 - 1100 * out, 1000, 1.0, rot=20 * out)
        return img
    ground(img, frame, -SPRING)
    f = ease_back(seg(tl, 0.35, 0.65)) * (1 - ease(seg(tl, sd - SPRING - 0.3, sd - SPRING)))
    paste(img, VS[0][boil(frame)], VX, VY + 3 * math.sin(tl * 12), 0.95)
    paste(img, SEEDS[boil(frame)], VX + 118, VY + 34 + 4 * math.sin(tl * 14), 0.5)
    if f > 0.02: paste(img, FUZZ_S[boil(frame)], 640, lerp(1080, 795, f), 0.62, rot=6 * math.sin(tl * 6))
    w = math.sin(tl * 22) * 7 * seg(tl, 0.3, 0.6)
    paste(img, SQ['C'][boil(frame)], SX + w, SY + 30, 1.06, rot=w * 0.25)
    ground(img, frame, -SPRING, front=True)
    for k in range(6): paste(img, TALL[k % 3], 60 + k * 130, 1000 + 5 * math.sin(tl * 5 + k), 1.0, rot=3 * math.sin(tl * 3 + k))
    return img

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = [(A.whoosh(0.5), 0.05, 0.28, 0), (A.rustle(), 0.5, 0.2, -0.3), (A.boing(), 1.0, 0.14, 0.5), (A.rustle(), 1.6, 0.18, 0.2), (A.boing(), 2.2, 0.12, 0.5)]
    sfx += [(A.pop(), B[1] + 0.65 + 0.27 * k, 0.17, 0.3 * (-1) ** k) for k in range(9)]
    sfx += [(A.whoosh(0.5), B[2] + 0.1, 0.24, -0.4), (A.thud(), B[2] + 1.35, 0.34, 0), (A.boing(), B[2] + 1.5, 0.2, 0), (A.pop(), B[2] + 1.78, 0.3, 0.5), (A.chime(), B[2] + 2.05, 0.14, 0.5)]
    sfx += [(A.pop(), B[3] + 0.1 + 0.11 * k, 0.18, 0.5 * math.sin(k * 2.1)) for k in range(13)]
    sfx += [(A.tick(), B[3] + 1.5, 0.2, 0.1)]
    sfx += [(A.rustle(), B[4] + 0.3, 0.26, -0.3), (A.rustle(), B[4] + 0.9, 0.2, -0.2), (A.pop(), B[4] + 0.4, 0.2, 0.2), (A.whoosh(0.6), DUR - SPRING - 0.05, 0.34, 0)]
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
