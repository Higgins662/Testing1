"""Ep 17 Gator & Croc (standard): South Florida is the only place where American alligators and American crocodiles
live together in the wild (NPS Everglades, "American Crocodile"; Florida FWC). Gators: typically fresh water;
crocs: coastal, brackish and salt water. Gator snout wide and U-shaped; croc snout narrow and pointy, lower teeth show."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep17'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.12, 1: 0.3, 2: 0.26, 3: 0.32, 4: 0.18, 5: 0.34},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['ONLY', 'ONE', 'PLACE'], 1: ['SOUTH', 'FLORIDA.'], 2: ['FRESH', 'SALT.'],
                                                    3: ['EVERGLADES,', 'MEET.'], 4: ['WIDE', 'ROUND.'], 5: ['POINTY,', 'TEETH'],
                                                    6: ['FLORIDA.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'ONLY ONE PLACE ON EARTH'

GATOR = (74, 88, 60)
GATOR_D = (52, 62, 44)
GATOR_B = (150, 150, 112)
CROC = (150, 146, 96)
CROC_D = (112, 108, 70)
CROC_B = (210, 200, 150)
TOOTH = (250, 246, 232)
FRESH = (64, 104, 84)
SALT = (86, 150, 168)
MANG = (96, 82, 60)
LEAF = (88, 130, 80)
LEAF_D = (64, 100, 64)
PAPER = (240, 228, 196)
CHALK = (246, 244, 232)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def mangrove(pen, x, y, h, s=1.0):
    for k in range(5):                                                   # arching prop roots
        dx = (k - 2) * 46 * s
        pen.line([(x + dx * 1.8, y), (x + dx * 1.2, y - 70 * s), (x + dx * 0.3, y - 130 * s), (x, y - 150 * s)], MANG, 9 * s, amp=1.2)
    pen.line([(x, y - 150 * s), (x + 6, y - h)], MANG, 16 * s, amp=1.2)
    for k in range(6):
        a = k * 1.05
        pen.ell(x + 120 * s * math.cos(a), y - h - 30 * s + 60 * s * math.sin(a), 110 * s, 62 * s,
                fill=(LEAF if k % 2 else LEAF_D), w=4, amp=2)

def _swamp():
    img = bg_canvas([(0, (182, 214, 222)), (0.42, (226, 234, 214)), (0.52, (190, 204, 170)), (1, (40, 70, 66))],
                    glows=[(760, 420, 520, (255, 250, 222), 0.5)])
    def fn(pen):
        pen.poly([(-20, 980), (1100, 960), (1100, 1100), (-20, 1100)], (120, 150, 104), w=4, amp=2)     # far bank
        mangrove(pen, 140, 1010, 420, 0.9); mangrove(pen, 930, 1000, 470, 1.0); mangrove(pen, 560, 990, 330, 0.6)
        pen.poly([(-20, 1040), (1100, 1030), (1100, 1940), (-20, 1940)], (72, 116, 108), w=6, amp=1.5)    # water
        for k in range(9):
            y = 1110 + k * 90
            pen.line([(60 + (k * 97) % 400, y), (360 + (k * 97) % 400, y + 4)], (130, 176, 166), 4, amp=1)
            pen.line([(600 - (k * 53) % 300, y + 40), (880 - (k * 53) % 300, y + 44)], (110, 160, 150), 4, amp=1)
    return make_sprite(W, H, fn, seed=4, base=img)
SWAMP = _swamp()

def _paper():
    img = bg_canvas([(0, (236, 222, 188)), (1, (214, 196, 158))], glows=[(540, 800, 600, (255, 248, 226), 0.5)])
    def fn(pen):
        pen.poly([(30, 30), (1050, 30), (1050, 1890), (30, 1890)], None, outline=(170, 146, 110), w=6, amp=2)
        sea = (150, 192, 200)
        for k in range(14):                                               # sea hatching
            y = 120 + k * 120
            pen.line([(60, y), (220, y + 10)], sea, 4, amp=1.2); pen.line([(860, y + 50), (1020, y + 60)], sea, 4, amp=1.2)
        fl = [(110, 330), (330, 350), (520, 380), (610, 420), (700, 380), (760, 520), (820, 700), (870, 860), (880, 980),
              (840, 1070), (790, 1110), (740, 1080), (700, 960), (650, 840), (600, 730), (560, 610), (520, 520), (430, 470),
              (330, 450), (210, 440), (110, 430)]
        pen.poly(fl, (196, 214, 150), w=7, amp=2)
        pen.poly([(700, 960), (840, 1070), (790, 1110), (740, 1080)], (150, 190, 120), w=0, outline=None, amp=1)  # the south tip
    return make_sprite(W, H, fn, seed=2, base=img)
MAP = _paper()

def _split():
    img = bg_canvas([(0, (182, 214, 222)), (0.4, (226, 234, 214)), (1, (60, 90, 80))])
    def fn(pen):
        mangrove(pen, 900, 960, 420, 1.0)                                  # salty side: mangroves
        pen.poly([(-20, 900), (1100, 890), (1100, 980), (-20, 990)], (120, 150, 104), w=4, amp=2)
        pen.poly([(-20, 960), (560, 955), (520, 1940), (-20, 1940)], FRESH, w=6, amp=1.5)
        pen.poly([(540, 955), (1100, 950), (1100, 1940), (500, 1940)], SALT, w=6, amp=1.5)
        for (x, y) in ((110, 1060), (300, 1140), (180, 1260), (380, 1010)):   # lily pads on the fresh side
            pen.ell(x, y, 56, 20, fill=(110, 160, 90), w=4, amp=0.8)
            pen.line([(x, y), (x + 40, y - 8)], (60, 100, 60), 3)
        for k in range(6):                                                 # salty ripples
            y = 1020 + k * 110
            pen.line([(640, y), (860, y + 6)], (170, 214, 224), 4, amp=1)
    return make_sprite(W, H, fn, seed=8, base=img)
SPLIT = _split()
CHALKB = downsample(bg_canvas([(0, (52, 70, 62)), (1, (36, 50, 44))], glows=[(540, 760, 600, (90, 110, 96), 0.4)]), W, H)

# ------------------------------------------------------------ sprites
HW, HH = 560, 260            # head canvas, side view facing right, jaw line ~ y 175

def head(pen, kind='gator'):
    col, dk, bl = (GATOR, GATOR_D, GATOR_B) if kind == 'gator' else (CROC, CROC_D, CROC_B)
    if kind == 'gator':     # blunt, broad, rounded tip
        top = [(30, 200), (40, 120), (110, 96), (170, 62), (220, 70), (250, 104), (420, 112), (500, 120), (532, 146), (530, 180)]
        jaw = [(530, 180), (500, 204), (300, 210), (80, 220), (30, 200)]
    else:                   # long, tapered, lower tip
        top = [(30, 200), (40, 122), (110, 100), (170, 64), (220, 72), (250, 110), (420, 140), (520, 160), (548, 176), (540, 192)]
        jaw = [(540, 192), (500, 204), (300, 210), (80, 220), (30, 200)]
    pen.poly(top + jaw[1:], col, w=6, amp=1.3)
    pen.line([(260, 188), (520, 182 if kind == 'gator' else 190)], dk, 4, amp=0.6)            # mouth line
    for k in range(7):                                                                      # back bumps
        pen.ell(70 + k * 26, 112 + k * 2, 12, 8, fill=dk, w=3, amp=0.4)
    pen.ell(195, 78, 30, 22, fill=bl, w=4, amp=0.5)                                         # eye
    pen.ell(198, 80, 8, 16, fill=(30, 30, 20), outline=None, amp=0.2)
    pen.ell(500 if kind == 'gator' else 520, 128 if kind == 'gator' else 160, 14, 9, fill=dk, w=3, amp=0.3)   # nostril bump
    if kind == 'croc':      # lower teeth stick up outside the shut mouth
        for x in (300, 350, 400, 452, 494):
            pen.poly([(x - 9, 192), (x, 162 if x == 452 else 172), (x + 9, 190)], TOOTH, w=3, amp=0.2)
GHEAD = [make_sprite(HW, HH, lambda p: head(p, 'gator'), seed=s) for s in (1, 2, 3)]
CHEAD = [make_sprite(HW, HH, lambda p: head(p, 'croc'), seed=s) for s in (1, 2, 3)]

BW, BH = 1100, 340          # full body side view, head right, belly on y ~ 280
def body(pen, kind='gator'):
    col, dk = (GATOR, GATOR_D) if kind == 'gator' else (CROC, CROC_D)
    pen.poly([(20, 250), (120, 214), (330, 180), (560, 176), (640, 200), (640, 290), (520, 300), (300, 290), (120, 272)],
             col, w=6, amp=1.5)                                                               # tail + body
    for x in (260, 520):                                                                     # stubby legs
        pen.poly([(x - 30, 280), (x - 40, 326), (x + 30, 330), (x + 24, 284)], col, w=5, amp=1)
    for k in range(12):
        pen.ell(150 + k * 40, 200 - (k > 3) * 10, 13, 8, fill=dk, w=3, amp=0.4)
    hd = Image.new('RGBA', (1, 1))
    head(_Shift(pen, 560, 76), kind)

class _Shift:                 # draw head() into the body canvas at an offset
    def __init__(self, pen, dx, dy): self.p, self.dx, self.dy = pen, dx, dy
    def _m(self, pts): return [(x + self.dx, y + self.dy) for x, y in pts]
    def poly(self, pts, *a, **k): return self.p.poly(self._m(pts), *a, **k)
    def line(self, pts, *a, **k): return self.p.line(self._m(pts), *a, **k)
    def ell(self, cx, cy, *a, **k): return self.p.ell(cx + self.dx, cy + self.dy, *a, **k)
    def dot(self, cx, cy, *a, **k): return self.p.dot(cx + self.dx, cy + self.dy, *a, **k)
GBODY = [make_sprite(BW + 60, BH, lambda p: body(p, 'gator'), seed=s) for s in (1, 2, 3)]
CBODY = [make_sprite(BW + 80, BH, lambda p: body(p, 'croc'), seed=s) for s in (1, 2, 3)]

def snout_top(pen, kind):    # seen from above, pointing up, canvas 420x620
    col, dk = (GATOR, GATOR_D) if kind == 'gator' else (CROC, CROC_D)
    if kind == 'gator':
        pts = [(60, 600), (70, 300)] + [(210 + 140 * math.cos(math.pi * (1 - i / 16)), 150 - 110 * math.sin(math.pi * i / 16))
                                        for i in range(17)] + [(350, 300), (360, 600)]
    else:
        pts = [(80, 600), (110, 380), (160, 200), (195, 70), (210, 40), (225, 70), (260, 200), (310, 380), (340, 600)]
    pen.poly(pts, col, w=7, amp=1.4)
    pen.ell(130, 540, 36, 26, fill=(200, 200, 150), w=4, amp=0.5); pen.ell(290, 540, 36, 26, fill=(200, 200, 150), w=4, amp=0.5)
    pen.dot(130, 540, 10, (30, 30, 20)); pen.dot(290, 540, 10, (30, 30, 20))
    pen.dot(190, 90 if kind == 'croc' else 70, 8, dk); pen.dot(230, 90 if kind == 'croc' else 70, 8, dk)
    if kind == 'croc':
        for y, s_ in ((240, 1), (330, 1), (420, 1)):
            for side in (-1, 1):
                x = 210 + side * (60 + (y - 200) * 0.33)
                pen.poly([(x, y - 14), (x + side * 22, y), (x, y + 14)], TOOTH, w=3, amp=0.2)
GTOP = [make_sprite(420, 620, lambda p: snout_top(p, 'gator'), seed=s) for s in (1, 2, 3)]
CTOP = [make_sprite(420, 620, lambda p: snout_top(p, 'croc'), seed=s) for s in (1, 2, 3)]

def pin(pen):
    pen.poly([(60, 150), (14, 64), (30, 20), (90, 20), (106, 64)], (226, 80, 90), w=5)
    pen.dot(60, 58, 18, (252, 248, 236))
PIN = make_sprite(120, 160, pin, seed=1)

def log(pen):                # canvas 1000x200
    pen.poly([(20, 60), (960, 40), (990, 100), (960, 160), (30, 170), (10, 110)], (128, 96, 66), w=7, amp=2)
    pen.ell(965, 100, 30, 58, fill=(170, 132, 92), w=5, amp=1)
    for k in range(6):
        pen.line([(80 + k * 150, 80), (200 + k * 150, 86)], (96, 70, 48), 4, amp=1)
LOG = make_sprite(1000, 200, log, seed=2)

def shades(pen):             # sunglasses for the Fuzz, canvas 300x300 to overlay a fuzz sprite
    pen.poly([(88, 128), (148, 128), (144, 168), (92, 168)], (24, 22, 30), w=4, amp=0.3)
    pen.poly([(152, 128), (212, 128), (208, 168), (156, 168)], (24, 22, 30), w=4, amp=0.3)
    pen.line([(148, 136), (152, 136)], OUT, 5)
    pen.line([(96, 136), (118, 140)], (120, 120, 140), 3, amp=0.2); pen.line([(160, 136), (182, 140)], (120, 120, 140), 3, amp=0.2)
SHADES = make_sprite(300, 300, shades, seed=1)
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def water_over(img, y, col=(72, 116, 108), alpha=230, tl=0.0, x0=0, x1=W):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = [(x, y + 6 * math.sin(x / 60 + tl * 3)) for x in range(x0, x1 + 20, 20)]
    d.polygon(pts + [(x1, H), (x0, H)], fill=col + (alpha,))
    d.line(pts, fill=(200, 230, 220, 255), width=5)
    img.alpha_composite(lay)

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 1.1, starts[2] - 0.12, starts[4] - 0.12, starts[6] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a gator and a croc rise side by side and eye each other
    img = SWAMP.copy()
    rise = ease_out(seg(tl, 0.0, 1.2))
    yb = 1150 - 50 * rise
    paste(img, GHEAD[boil(frame)], 240 + 6 * math.sin(tl * 2), yb + 8 * math.sin(tl * 2.5), 1.25)
    paste(img, CHEAD[boil(frame)], 850 + 6 * math.sin(tl * 2 + 1), yb + 8 * math.sin(tl * 2.5 + 1), 1.25, flip=True)
    water_over(img, 1186, tl=tl)
    d = ImageDraw.Draw(img)
    for k, x in enumerate((240, 850)):                                  # ripple rings
        r = 120 + 140 * ((tl * 0.6 + k * 0.5) % 1)
        d.ellipse([x - r, 1190 - r * 0.16, x + r, 1190 + r * 0.16], outline=(210, 236, 228), width=4)
    if tl > 3.2:                                                         # side-eye
        for x in (300, 780):
            sparkle(img, x, 960, 16 * math.sin(math.pi * seg(tl, 3.2, 3.9)))
    return camera(img, lerp(1.14, 1.0, ease(seg(tl, 0.0, sd))), 540, 1080)

def s2(tl, frame, sd):        # SOUTH FLORIDA: a gator icon drifts down from the north, a croc icon in from the coast
    img = MAP.copy()
    u = ease(seg(tl, 0.1, sd - 0.5))
    paste(img, GHEAD[boil(frame)], lerp(470, 720, u), lerp(470, 980, u), 0.45)
    paste(img, CHEAD[boil(frame)], lerp(1010, 880, u), lerp(1220, 1060, u), 0.45, flip=True)
    g = ease_out(seg(tl, sd - 0.9, sd - 0.3))
    if g > 0:
        glow(img, 790, 1040, 200, (255, 230, 150), 0.5 * g)
        paste(img, PIN, 790, lerp(820, 960, ease_out(g)), 0.9)
    overlay(img, 'SOUTH FLORIDA', ease_back(seg(tl, starts[1] - B[1] - 0.15, starts[1] - B[1] + 0.15)))
    return img

def s3(tl, frame, sd):        # FRESH vs SALT, then the two meet where the waters mix
    img = SPLIT.copy()
    t_meet = starts[3] - B[2]
    m = ease(seg(tl, t_meet, t_meet + 1.4))
    gx = lerp(240, 430, m); cx = lerp(830, 660, m)
    paste(img, GHEAD[boil(frame)], gx, 1080 + 6 * math.sin(tl * 3), 0.7)
    paste(img, CHEAD[boil(frame)], cx, 1080 + 6 * math.sin(tl * 3 + 1), 0.7, flip=True)
    water_over(img, 1110, FRESH, 220, tl, 0, 540)
    water_over(img, 1110, SALT, 220, tl + 1, 540, W)
    if m > 0:                                                            # the waters mix in the middle
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).ellipse([540 - 260 * m, 1100, 540 + 260 * m, 1500], fill=(76, 128, 128, int(150 * m)))
        img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for x, txt, a in ((220, 'FRESH', 0.15), (860, 'SALT', 0.9)):        # little signs
        u = ease_back(seg(tl, a, a + 0.35))
        if u > 0.02:
            d.rounded_rectangle([x - 110 * u, 560 - 44 * u, x + 110 * u, 560 + 44 * u], 12, fill=PAPER, outline=OUT, width=5)
            d.line([(x, 560 + 44 * u), (x, 900)], fill=(110, 84, 60), width=int(10 * u) + 1)
            d.text((x, 560), txt, font=font(FONT_CAP, max(8, int(56 * u))), fill=OUT, anchor='mm')
    if m > 0.6:
        sparkle(img, 545, 990, 30 * math.sin(math.pi * seg(tl, t_meet + 0.9, t_meet + 1.8)))
    if tl < t_meet - 0.1:
        overlay(img, 'FRESH vs SALT', ease_back(seg(tl, 0.15, 0.45)) * (1 - ease(seg(tl, t_meet - 0.4, t_meet - 0.1))))
    else:
        overlay(img, 'THEY MEET', ease_back(seg(tl, t_meet, t_meet + 0.3)))
    return img

def s4(tl, frame, sd):        # ROUND vs POINTY: snouts from above on a chalkboard, lower teeth pop out
    img = CHALKB.copy()
    t_c = starts[5] - B[3]
    gu = ease_back(seg(tl, 0.1, 0.5), 1.5); cu = ease_back(seg(tl, t_c - 0.1, t_c + 0.3), 1.5)
    if gu > 0.02: paste(img, GTOP[boil(frame)], 290, 780, 1.0 * gu)
    if cu > 0.02: paste(img, CTOP[boil(frame)], 790, 780, 1.0 * cu)
    d = ImageDraw.Draw(img)
    if gu > 0.6:
        d.arc([140, 430, 440, 660], 200, 340, fill=CHALK, width=7)                         # U outline
        d.text((290, 1115), 'WIDE "U"', font=font(FONT_CAP, 64), fill=CHALK, anchor='mm')
    if cu > 0.6:
        d.line([(690, 640), (790, 430), (890, 640)], fill=CHALK, width=7)                   # V outline
        d.text((790, 1115), 'POINTY "V"', font=font(FONT_CAP, 64), fill=CHALK, anchor='mm')
        if tl > t_c + 1.2:
            for k, (x, y) in enumerate(((700, 900), (880, 900))):
                sparkle(img, x, y, 22 * math.sin(math.pi * seg(tl, t_c + 1.2 + k * 0.2, t_c + 2.0 + k * 0.2)))
    d.line([(540, 440), (540, 1100)], fill=(150, 160, 150), width=4)
    overlay(img, 'ROUND vs POINTY', ease_back(seg(tl, 0.15, 0.45)), size=96)
    return img

def s5(tl, frame, sd):        # payoff: both sunbathe on one log, the Fuzz sits between them in sunglasses
    img = SWAMP.copy()
    paste(img, LOG, 540, 1150, 1.08)
    paste(img, GBODY[boil(frame)], 290, 1000 + 3 * math.sin(tl * 1.5), 0.56, flip=True)
    paste(img, CBODY[boil(frame)], 800, 1000 + 3 * math.sin(tl * 1.5 + 1), 0.56)
    hop = abs(math.sin(tl * 5)) * 22 * (1 - seg(tl, 1.2, 1.6))
    fz = (FUZZ_W if tl < 1.4 else FUZZ)[boil(frame)]
    paste(img, fz, 545, 975 - hop, 0.6)
    paste(img, SHADES, 545, 975 - hop, 0.6)
    if tl > 1.4:
        sparkle(img, 610, 900, 18 * math.sin(math.pi * seg(tl, 1.4, 2.1)))
    water_over(img, 1200, tl=tl)
    overlay(img, 'OF COURSE.', ease_back(seg(tl, 0.2, 0.5)))
    return camera(img, lerp(1.04, 1.14, ease(seg(tl, 0, sd))), 540, 1040)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.splash(), 0.05, 0.35, -0.3), (A.splash(), 0.35, 0.3, 0.3), (A.rustle(0.5), 1.2, 0.25, 0.4),
           (A.tick(500, 0.08, 0.4), 3.4, 0.3, -0.3), (A.tick(520, 0.08, 0.4), 3.7, 0.3, 0.3)]
    sfx += [(A.scribble(0.6), B[1] + 0.1, 0.35, 0), (A.whoosh(0.8, False), B[1] + 0.3, 0.3, 0), (A.pop(), B[2] - 0.6, 0.4, 0.2)]
    sfx += [(A.splash(), B[2] + 0.2, 0.25, -0.4), (A.pop(), B[2] + 0.3, 0.35, -0.5), (A.pop(), B[2] + 1.0, 0.35, 0.5),
            (A.whoosh(1.2), starts[3] + 0.05, 0.3, 0), (A.chime(), starts[3] + 1.0, 0.3, 0)]
    sfx += [(A.scribble(0.7), B[3] + 0.15, 0.4, -0.3), (A.scribble(0.7), starts[5] - 0.05, 0.4, 0.3),
            (A.sparkles(), starts[5] + 1.2, 0.3, 0.3)]
    sfx += [(A.thud(), B[4] + 0.1, 0.35, 0), (A.boing(), B[4] + 0.3, 0.3, 0), (A.pop(), B[4] + 1.4, 0.45, 0)]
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
