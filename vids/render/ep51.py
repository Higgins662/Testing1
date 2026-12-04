"""Ep 51 Orange Knives (standard): Komodo dragons have a thin coating of iron on their tooth tips and serrated edges,
which shows as an orange layer and helps keep the teeth sharp. Crocodiles and other monitor lizards have iron in their
teeth too, but so little it's often invisible. Sources: LeBlanc et al., Nature Ecology & Evolution (24 July 2024);
Natural History Museum London and King's College London releases (July 2024)."""
import sys, math, random
from PIL import Image, ImageDraw, ImageChops
from pf import *

NAME = 'ep51'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.12, 1: 0.34, 2: 0.3, 3: 0.32, 4: 0.14, 5: 0.36, 6: 0.22},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['IRON-TIPPED'], 1: ['ORANGE'], 2: ['IRON'], 3: ['RAZOR-SHARP.'],
                                                    4: ['TOO.'], 5: ['TOO', 'LITTLE'], 6: ['DIRT.'], 7: ['IRON.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'IRON-TIPPED TEETH'

SK = (126, 118, 86)
SK_D = (94, 88, 66)
SK_L = (170, 158, 118)
BELLY = (190, 176, 132)
MOUTH = (150, 62, 74)
TOOTH = (248, 242, 224)
IRON = (232, 116, 36)
IRON_L = (255, 170, 80)
CROC = (98, 140, 82)
CROC_D = (72, 108, 62)
CROC_L = (160, 186, 120)
ROCK = (150, 138, 124)
ROCK_D = (118, 108, 98)
SAND = (232, 210, 160)
SEA = (60, 150, 196)
DENIM = (78, 110, 160)
PAPER = (248, 238, 214)
PALM = (150, 110, 70)
LEAF = (70, 150, 80)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _island():
    img = bg_canvas([(0, (110, 186, 238)), (0.42, (186, 226, 246)), (0.5, (214, 236, 244)), (1, (230, 214, 170))],
                    glows=[(250, 330, 300, (255, 248, 210), 0.55)])
    def fn(pen):
        rng = random.Random(7)
        pen.ell(250, 330, 80, 80, fill=(255, 236, 160), outline=None, amp=0.4)                      # sun
        for cx, cy in ((640, 420), (880, 560)):                                                   # clouds
            for k in range(3):
                pen.ell(cx + k * 60 - 60, cy - 18 * (k == 1), 70, 44, fill=(252, 252, 250), outline=None, amp=0.8)
        pen.poly([(-20, 860), (1100, 860), (1100, 1100), (-20, 1100)], SEA, w=5, amp=1.2)       # sea
        pen.poly([(380, 862), (520, 760), (640, 800), (760, 862)], (110, 150, 110), w=5, amp=1.4)  # far island
        for k in range(8):
            y = 900 + k * 26; x = rng.uniform(40, 900)
            pen.line([(x, y), (x + rng.uniform(60, 140), y)], (130, 196, 226), 4, amp=0.5)
        pen.poly([(-20, 1080), (300, 1060), (700, 1090), (1100, 1060), (1100, 1940), (-20, 1940)], SAND, w=5, amp=1.6)
        for _ in range(60):
            pen.dot(rng.uniform(0, 1080), rng.uniform(1100, 1900), rng.uniform(2, 4), (206, 184, 136))
        # palm on the right
        pts = [(1000 + 30 * math.sin(i * 0.25) - i * 6, 1300 - i * 40) for i in range(16)]
        for i in range(len(pts) - 1):
            pen.poly(capsule(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 26 - i * 0.6), PALM, w=4, amp=0.4)
        tx, ty = pts[-1]
        for a in (-150, -115, -70, -30, 10, 200):
            r = math.radians(a)
            ex, ey = tx + 230 * math.cos(r), ty + 120 * math.sin(r) + 70
            mx, my = tx + 120 * math.cos(r), ty + 60 * math.sin(r) - 30
            pen.poly([(tx, ty), (mx, my - 18), (ex, ey), (mx, my + 22)], LEAF, w=5, amp=0.8)
        pen.ell(tx - 10, ty + 20, 26, 22, fill=(120, 84, 50), w=4); pen.ell(tx + 22, ty + 26, 24, 20, fill=(120, 84, 50), w=4)
        # big rock the Komodo stands on
        pen.poly([(-40, 1290), (60, 1190), (260, 1150), (560, 1160), (760, 1210), (840, 1300), (840, 1940), (-40, 1940)],
                 ROCK, w=6, amp=2)
        for k in range(6):
            x = rng.uniform(60, 700); y = rng.uniform(1220, 1300)
            pen.line([(x, y), (x + rng.uniform(40, 90), y + rng.uniform(-6, 10))], ROCK_D, 4, amp=0.6)
    return make_sprite(W, H, fn, seed=4, base=img)
ISLAND = _island()

def _bench():
    img = bg_canvas([(0, (64, 56, 74)), (0.6, (96, 80, 92)), (1, (140, 110, 96))],
                    glows=[(540, 900, 520, (255, 190, 120), 0.35)])
    def fn(pen):
        pen.poly([(-20, 1420), (1100, 1420), (1100, 1940), (-20, 1940)], (120, 86, 60), w=6, amp=1.2)
        for k in range(5):
            pen.line([(-20, 1460 + k * 90), (1100, 1450 + k * 92)], (100, 70, 48), 4, amp=0.8)
    return make_sprite(W, H, fn, seed=6, base=img)
BENCH = _bench()

def _studio():
    img = bg_canvas([(0, (250, 228, 196)), (1, (236, 196, 160))], glows=[(540, 860, 600, (255, 246, 226), 0.6)])
    def fn(pen):
        rng = random.Random(2)
        for _ in range(26):
            pen.dot(rng.uniform(0, 1080), rng.uniform(420, 1300), rng.uniform(4, 9), (240, 210, 176))
    return make_sprite(W, H, fn, seed=8, base=img)
STUDIO = _studio()

# ------------------------------------------------------------ sprites
UP_TEETH = [606 + i * 24 for i in range(7)]           # upper tooth x positions (sprite coords), tips at y 244
LO_TEETH = [640 + i * 26 for i in range(5)]           # lower teeth, tips at y 222

def komodo(pen, happy=True):                          # facing right, canvas 800x440
    shapes = [ellpts(360, 270, 210, 80),
              [(520, 220), (590, 168), (640, 140), (720, 158), (790, 198), (786, 214), (600, 226), (560, 300), (480, 330)],
              [(250, 240), (120, 262), (30, 318), (4, 344), (50, 344), (150, 318), (270, 318)]]
    pen.poly(capsule(250, 300, 222, 392, 22), SK_D, w=5, amp=0.6)                                # far legs
    pen.poly(capsule(470, 300, 500, 392, 22), SK_D, w=5, amp=0.6)
    pen.silhouette(shapes, SK, w=5)
    pen.ell(380, 314, 150, 28, fill=BELLY, outline=None, amp=0.6)
    rng = random.Random(pen.seed + 11)
    for _ in range(40):                                                                         # scales
        pen.dot(rng.uniform(200, 560), rng.uniform(220, 300), rng.uniform(4, 7), SK_D)
    for k in range(6):
        pen.dot(250 + k * 50, 200 + 6 * math.sin(k), 6, SK_L)
    pen.poly(capsule(300, 300, 272, 398, 26), SK, w=5, amp=0.6)                                  # near legs
    pen.poly(capsule(530, 292, 566, 394, 26), SK, w=5, amp=0.6)
    for fx, fy in ((272, 404), (566, 400)):
        for c in (-18, 0, 18):
            pen.line([(fx + c, fy), (fx + c + 10, fy + 16)], (230, 226, 210), 5, amp=0.2)
    # open grin: mouth, jaw, teeth
    pen.poly([(592, 212), (784, 216), (770, 246), (640, 256), (600, 240)], MOUTH, w=4, amp=0.4)
    pen.poly([(592, 236), (640, 250), (770, 240), (786, 238), (772, 266), (650, 276), (590, 262)], SK, w=5, amp=0.5)
    for x in UP_TEETH:
        pen.poly([(x - 9, 214), (x + 9, 214), (x + 4, 244)], TOOTH, w=3, amp=0.2)
        pen.poly([(x + 1, 233), (x + 7.5, 230), (x + 4, 244)], IRON, outline=None, amp=0.1)
        pen.line([(x + 9, 216), (x + 4, 243)], IRON, 2.5, amp=0.1)
    for x in LO_TEETH:
        pen.poly([(x - 8, 246), (x + 8, 246), (x + 3, 222)], TOOTH, w=3, amp=0.2)
        pen.poly([(x + 0.5, 231), (x + 6.5, 232), (x + 3, 222)], IRON, outline=None, amp=0.1)
    pen.line([(596, 214), (784, 214)], OUT, 4, amp=0.3)                                         # upper lip
    pen.dot(764, 194, 4, OUT)                                                                   # nostril
    pen.ell(655, 168, 15, 13, fill=(250, 246, 230), w=4, amp=0.3)                               # eye
    pen.dot(660, 168, 7, OUT); pen.dot(663, 165, 2.5, (255, 255, 255))
    if happy:
        pen.line([(636, 152), (656, 146), (676, 152)], OUT, 4, amp=0.2)                         # brow
    pen.line([(560, 186), (600, 170)], SK_D, 4, amp=0.4)
KOMODO = [make_sprite(800, 440, komodo, seed=s) for s in (1, 2, 3)]

def croc(pen):                                        # facing right (flip for left), canvas 820x360
    pen.poly(capsule(250, 250, 226, 320, 22), CROC_D, w=5, amp=0.5)
    pen.poly(capsule(470, 250, 496, 320, 22), CROC_D, w=5, amp=0.5)
    shapes = [ellpts(360, 230, 200, 62),
              [(520, 190), (600, 176), (800, 196), (806, 214), (600, 226), (520, 280)],
              [(200, 210), (90, 230), (10, 220), (0, 236), (90, 260), (220, 270)]]
    pen.silhouette(shapes, CROC, w=5)
    pen.ell(380, 264, 150, 22, fill=CROC_L, outline=None, amp=0.6)
    for k in range(9):                                                                          # back bumps
        x = 180 + k * 40
        pen.poly([(x - 14, 176 + abs(k - 4) * 2), (x, 156 + abs(k - 4) * 2), (x + 14, 176 + abs(k - 4) * 2)], CROC_D, w=3, amp=0.3)
    pen.poly([(600, 214), (804, 212), (800, 236), (610, 240)], MOUTH, w=4, amp=0.3)
    pen.poly([(600, 232), (800, 232), (806, 252), (600, 262)], CROC, w=5, amp=0.4)
    for k in range(9):
        x = 620 + k * 20
        pen.poly([(x - 7, 214), (x + 7, 214), (x, 232)], TOOTH, w=2.5, amp=0.15)
    pen.line([(600, 213), (804, 212)], OUT, 4, amp=0.3)
    pen.ell(640, 166, 18, 16, fill=CROC, w=4, amp=0.3)
    pen.ell(640, 166, 12, 10, fill=(250, 240, 170), w=3, amp=0.2); pen.dot(642, 166, 5, OUT)
    pen.dot(790, 190, 4, OUT)
    pen.poly(capsule(290, 254, 268, 330, 24), CROC, w=5, amp=0.5)
    pen.poly(capsule(530, 250, 556, 328, 24), CROC, w=5, amp=0.5)
CROCS = [make_sprite(820, 360, croc, seed=s) for s in (1, 2, 3)]

# the close-up tooth: curved, serrated cutting edge on the right
def _tooth_outline():
    back = [(120, 60), (108, 200), (126, 360), (172, 510), (240, 640), (318, 736)]
    front = []
    n = 26
    for i in range(n + 1):
        u = i / n
        x = lerp(318, 392, ease_out(u)) + 10 * math.sin(u * math.pi)
        y = lerp(736, 60, u)
        x = 318 + (402 - 318) * (1 - (1 - u) ** 2.2) if i else 318
        out = 14 if i % 2 else 0
        front.append((x + out, y))
    return back, front
T_BACK, T_FRONT = _tooth_outline()

def tooth(pen):                                       # canvas 520x780
    pen.poly([(70, 0), (450, 0), (450, 90), (70, 90)], (220, 130, 140), w=5, amp=0.8)          # gum
    pts = T_BACK + T_FRONT
    pen.poly(pts, TOOTH, w=6, amp=0.4)
    pen.line([(170, 140), (166, 330), (206, 480)], (255, 255, 255), 10, amp=0.3)               # shine
    pen.ell(260, 80, 200, 26, fill=(220, 130, 140), outline=None, amp=0.5)
TOOTHS = [make_sprite(520, 780, tooth, seed=s) for s in (1, 2, 3)]

def tooth_iron(pen):                                  # just the orange coat: tip + serrated edge
    pen.poly([(318, 736), (246, 646), (300, 612), (352, 600)], IRON, outline=None, amp=0.3)
    for i in range(len(T_FRONT) - 1):
        (x0, y0), (x1, y1) = T_FRONT[i], T_FRONT[i + 1]
        if y0 < 150: break
        pen.line([(x0 - 6, y0), (x1 - 6, y1)], IRON, 14, amp=0.1)
    pen.line([(296, 700), (332, 640)], IRON_L, 6, amp=0.2)
IRONS = [make_sprite(520, 780, tooth_iron, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_pocket(img, x, y, frame, t, shock=False, bounce=0.0, s=0.4):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], x, y + 20 * s / 0.42, s * 0.55 / 0.42)

def kpt(cx, cy, s, sx, sy, flip=False):
    """sprite point -> world point for a sprite pasted at (cx, cy) with scale s"""
    return (cx - (sx - 400) * s if flip else cx + (sx - 400) * s), cy + (sy - 220) * s

def tongue(img, cx, cy, s, tl, rate=1.6):
    ph = (tl * rate) % 1.0
    ext = math.sin(math.pi * seg(ph, 0.0, 0.45))
    if ext < 0.05: return
    x0, y0 = kpt(cx, cy, s, 786, 228)
    L = 110 * s * ext
    x1, y1 = x0 + L, y0 + 8 * math.sin(tl * 30)
    d = ImageDraw.Draw(img)
    d.line([(x0, y0), (x1, y1)], fill=OUT, width=int(18 * s)); d.line([(x0, y0), (x1, y1)], fill=(236, 200, 90), width=int(11 * s))
    for dy in (-1, 1):
        d.line([(x1, y1), (x1 + 34 * s * ext, y1 + dy * 22 * s * ext)], fill=OUT, width=int(14 * s))
        d.line([(x1, y1), (x1 + 34 * s * ext, y1 + dy * 22 * s * ext)], fill=(236, 200, 90), width=int(8 * s))

def tooth_glints(img, cx, cy, s, tl, strength=1.0):
    for i, x in enumerate(UP_TEETH):
        wx, wy = kpt(cx, cy, s, x + 4, 241)
        a = math.sin(math.pi * ((tl * 0.9 + i * 0.13) % 1.0))
        glow(img, wx, wy, 26 * s, IRON_L, 0.6 * strength * a)
        if (i + int(tl * 3)) % 3 == 0:
            sparkle(img, wx + 4, wy + 4, 16 * s * strength * a, color=(255, 214, 140))

def lens(img, x, y, r=150, tint=True):
    d = ImageDraw.Draw(img, 'RGBA')
    hx, hy = x + r * 0.72, y + r * 0.72
    d.line([(hx, hy), (hx + 120, hy + 120)], fill=OUT, width=40)
    d.line([(hx, hy), (hx + 116, hy + 116)], fill=(150, 90, 60), width=26)
    if tint:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 240, 255, 50))
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUT, width=18)
    d.ellipse([x - r + 5, y - r + 5, x + r - 5, y + r - 5], outline=(190, 196, 210), width=8)
    d.arc([x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7], 200, 250, fill=(255, 255, 255, 200), width=10)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[6] - 0.12, DUR]
KX, KY, KS = 430, 1010, 1.12

def s1(tl, frame, sd):        # HOOK: Komodo on the rock grins; orange tooth tips glint; tongue flicks
    img = ISLAND.copy()
    fuzz_pocket(img, 922, 760, frame, tl, shock=tl < 2.2)
    bob = 6 * math.sin(tl * 2.2)
    paste(img, KOMODO[boil(frame)], KX, KY + bob, KS)
    tongue(img, KX, KY + bob, KS, tl)
    tooth_glints(img, KX, KY + bob, KS, tl)
    tx, ty = kpt(KX, KY, KS, 690, 260)
    return camera(img, lerp(1.32, 1.12, ease(seg(tl, 0, sd))), tx - 40, ty - 60)

def s2(tl, frame, sd):        # THIN IRON COAT: one curved serrated tooth; the magnifier reveals the orange layer
    img = STUDIO.copy()
    tx, ty, ts = 520, 830, 0.95
    paste(img, TOOTHS[boil(frame)], tx, ty, ts)
    lx = lerp(-200, 610, ease(seg(tl, 0.1, 1.1)))
    ly = lerp(1150, 980, ease(seg(tl, 0.1, 1.1))) - 260 * ease(seg(tl, 1.4, 2.4))
    reveal = ease(seg(tl, 2.6, 3.4))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(lay, IRONS[boil(frame)], tx, ty, ts)
    m = Image.new('L', (W, H), int(255 * reveal))
    ImageDraw.Draw(m).ellipse([lx - 140, ly - 140, lx + 140, ly + 140], fill=255)
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    img.alpha_composite(lay)
    for k in range(4):
        sx, sy = tx + (T_FRONT[4 + k * 4][0] - 260) * ts, ty + (T_FRONT[4 + k * 4][1] - 390) * ts
        sparkle(img, sx, sy, 22 * math.sin(math.pi * seg(tl, 2.6 + k * 0.12, 3.4 + k * 0.12)))
    lens(img, lx, ly)
    overlay(img, 'THIN IRON COAT', ease_back(seg(tl, 0.3, 0.6)), size=100)
    return img

SPARKS = [(random.Random(i).uniform(-2.6, -0.6), random.Random(i + 99).uniform(500, 1100), random.Random(i + 7).uniform(0, 1))
          for i in range(36)]

def s3(tl, frame, sd):        # RAZOR-SHARP: the tooth on a spinning whetstone throws orange sparks; the meter stays full
    img = BENCH.copy()
    d = ImageDraw.Draw(img)
    wx, wy, wr = 470, 1120, 300
    d.rectangle([wx - 40, wy, wx + 40, 1440], fill=(80, 80, 90), outline=OUT, width=6)
    d.ellipse([wx - wr, wy - wr, wx + wr, wy + wr], fill=(150, 150, 160), outline=OUT, width=10)
    d.ellipse([wx - wr + 30, wy - wr + 30, wx + wr - 30, wy + wr - 30], outline=(120, 120, 132), width=6)
    ang = tl * 9.0
    for k in range(6):
        a = ang + k * math.pi / 3
        d.line([(wx + 60 * math.cos(a), wy + 60 * math.sin(a)), (wx + (wr - 50) * math.cos(a), wy + (wr - 50) * math.sin(a))],
               fill=(110, 110, 122), width=10)
    d.ellipse([wx - 60, wy - 60, wx + 60, wy + 60], fill=(100, 100, 110), outline=OUT, width=6)
    # the tooth leans in, tip touching the top-right rim
    cxp, cyp = wx + wr * math.cos(-1.3), wy + wr * math.sin(-1.3)
    jig = 4 * math.sin(tl * 40)
    paste(img, TOOTHS[boil(frame)], cxp - 104, cyp - 183 + jig, 0.6, rot=20)
    paste(img, IRONS[boil(frame)], cxp - 104, cyp - 183 + jig, 0.6, rot=20)
    for i, (vx, sp, ph) in enumerate(SPARKS):
        p = (tl * 1.6 + ph) % 1.0
        x = cxp + sp * p * math.cos(vx) * -1
        y = cyp + sp * p * math.sin(vx) + 900 * p * p
        L = 30 * (1 - p)
        col = (255, int(lerp(220, 120, p)), 60)
        d.line([(x, y), (x + L * math.cos(vx) * -1, y + L * math.sin(vx))], fill=col, width=6)
    # SHARP meter
    mx, my = 540, 400
    d.rounded_rectangle([mx - 300, my - 44, mx + 300, my + 44], 22, fill=(250, 246, 236), outline=OUT, width=7)
    fill = 0.97 + 0.03 * math.sin(tl * 7)
    d.rounded_rectangle([mx - 286, my - 30, mx - 286 + 572 * fill, my + 30], 16, fill=(96, 196, 110))
    d.text((mx, my), 'SHARP', font=font(FONT_CAP, 54), fill=OUT, anchor='mm')
    overlay(img, 'RAZOR-SHARP', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s4(tl, frame, sd):        # TOO LITTLE: a crocodile grins beside the Komodo; the magnifier finds only a speck
    img = ISLAND.copy()
    kx, ky, ks = 300, 940, 0.72
    cx, cy, cs = 700, 1130, 0.9
    paste(img, KOMODO[boil(frame)], kx, ky + 4 * math.sin(tl * 2), ks)
    tooth_glints(img, kx, ky + 4 * math.sin(tl * 2), ks, tl, 0.7)
    paste(img, CROCS[boil(frame)], cx, cy + 4 * math.sin(tl * 2 + 1), cs, flip=True)
    lx = lerp(1250, cx - 255 * cs, ease(seg(tl, 0.6, 1.3)))
    ly = cy + 30 * cs
    lens(img, lx, ly, r=100)
    q = seg(tl, 1.5, 1.9)
    if q > 0:
        d = ImageDraw.Draw(img)
        sx, sy = lx - 20, ly + 8
        d.ellipse([sx - 5 * q, sy - 5 * q, sx + 5 * q, sy + 5 * q], fill=IRON)
        if tl > 1.9:
            d.line([(sx + 10, sy - 10), (sx + 70, sy - 120)], fill=OUT, width=5)
            d.text((sx + 80, sy - 150), 'TINY!', font=font(FONT_HAND, 54), fill=(252, 240, 214), anchor='lm',
                   stroke_width=6, stroke_fill=OUT)
    overlay(img, 'TOO LITTLE', ease_back(seg(tl, starts[5] - B[3] - 0.1, starts[5] - B[3] + 0.2)))
    return img

def s5(tl, frame, sd):        # IT'S IRON: back on the rock; a DIRT? tag is crossed out and stamped IRON; the Fuzz bounces
    img = ISLAND.copy()
    bounce = abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.6, 2.0)
    fuzz_pocket(img, 922, 760, frame, tl, bounce=bounce)
    bob = 6 * math.sin(tl * 2.2)
    paste(img, KOMODO[boil(frame)], KX, KY + bob, KS)
    tooth_glints(img, KX, KY + bob, KS, tl, 1.2)
    img = camera(img, 1.12, 520, 900)
    t_iron = starts[7] - B[4]
    u = ease_back(seg(tl, 0.2, 0.6))
    lay = Image.new('RGBA', (560, 300), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([10, 30, 550, 290], 30, fill=PAPER, outline=OUT, width=7)
    dl.ellipse([36, 60, 76, 100], fill=(180, 170, 160), outline=OUT, width=4)
    dl.text((290, 165), 'DIRT?', font=font(FONT_CAP, 110), fill=(120, 110, 100), anchor='mm')
    x_u = seg(tl, 1.0, 1.4)
    if x_u > 0:
        dl.line([(110, 100), (110 + 360 * x_u, 100 + 140 * x_u)], fill=(200, 60, 60), width=16)
    if tl > 1.3:
        y_u = seg(tl, 1.3, 1.7)
        dl.line([(470, 100), (470 - 360 * y_u, 100 + 140 * y_u)], fill=(200, 60, 60), width=16)
    lay = lay.rotate(5 * math.sin(tl * 2.4) * (1 - seg(tl, 0.6, 2.0)) - 4, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(540 - lay.width / 2), int(lerp(-320, 470, u))))
    st = seg(tl, t_iron - 0.05, t_iron + 0.2)
    if st > 0:
        sc = lerp(1.8, 1.0, ease_out(st))
        stamp = Image.new('RGBA', (440, 200), (0, 0, 0, 0))
        ds = ImageDraw.Draw(stamp)
        ds.rounded_rectangle([10, 10, 430, 190], 22, fill=PAPER, outline=IRON, width=16)
        ds.text((220, 102), 'IRON', font=font(FONT_CAP, 120), fill=IRON, anchor='mm')
        stamp = stamp.rotate(-8, resample=Image.BICUBIC, expand=True)
        paste(img, stamp, 545, 625, sc, alpha=min(1.0, st * 3))
        if st < 1:
            img = shake(img, 10 * (1 - st), frame)
    overlay(img, "IT'S IRON", ease_back(seg(tl, t_iron + 0.15, t_iron + 0.45)), y=250)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.4, 0.5), (A.sparkles(5, 0.5, 2600), 0.4, 0.3, 0.1), (A.wind(2.0), 0.1, 0.1, 0),
           (A.slurp(), 1.2, 0.2, 0.3), (A.sparkles(5, 0.5, 2800), 2.2, 0.25, 0.1)]
    sfx += [(A.whoosh(0.5), B[1] + 0.1, 0.4, -0.3), (A.sparkles(), B[1] + 2.6, 0.4, 0.1), (A.chime(1318.5), B[1] + 2.8, 0.25, 0)]
    sfx += [(A.engine(min(3.0, B[3] - B[2]), 140), B[2] + 0.05, 0.18, 0)]
    for k in range(6):
        sfx.append((A.whistle(0.25), B[2] + 0.2 + k * 0.55, 0.08, -0.2 + 0.08 * k))
    sfx += [(A.tick(1800, 0.05, 0.5), B[2] + 0.9, 0.3, 0), (A.chime(1567.98), B[2] + 1.2, 0.3, 0)]
    sfx += [(A.whoosh(0.5, False), B[3] + 0.1, 0.35, 0.3), (A.pop(), B[3] + 1.35, 0.4, 0.2), (A.boing(), B[3] + 1.9, 0.25, 0.3)]
    sfx += [(A.whoosh(0.5), B[4] + 0.15, 0.35, 0), (A.scribble(0.6), B[4] + 1.0, 0.35, 0),
            (A.stamp(), starts[7] - 0.05, 0.6, 0), (A.thud(), starts[7] - 0.05, 0.35, 0), (A.chime(1046.5), starts[7] + 0.3, 0.3, 0),
            (A.boing(), B[4] + 1.7, 0.2, 0.4)]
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
