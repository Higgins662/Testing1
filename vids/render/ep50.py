"""Ep 50 Red Leaves (loop): a poinsettia's red "petals" are bracts, modified leaves; the real flowers are the small
yellow cyathia in the middle; the bracts color after long nights (at least 14 hours of darkness, per UMD Extension),
and artificial light at night can stop it. Sources: University of Illinois Extension, University of Missouri Extension,
University of Maryland Extension, Clemson HGIC. National Poinsettia Day is Dec 12."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep50'
STYLE = 'jazz'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.12, 1: 0.32, 2: 0.3, 3: 0.32, 4: 0.3, 5: 0.32},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["AREN'T", 'FLOWERS.'], 1: ['LEAVES.'], 2: ['BRACTS:', 'SPECIAL'],
                                                    3: ['REAL', 'YELLOW', 'BUTTONS'], 4: ['LONG', 'NIGHTS:', '14'],
                                                    5: ['LAMP', 'GREEN.'], 6: ['TELL', 'THEM:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NOT FLOWERS. LEAVES.'

RED = (204, 52, 58)
RED_D = (150, 30, 44)
RED_V = (236, 110, 104)
GRN = (78, 128, 74)
GRN_D = (52, 92, 56)
GRN_L = (128, 172, 98)
GRN_V = (176, 214, 140)
YEL = (246, 206, 70)
POT = (190, 112, 76)
POT_D = (150, 84, 60)
WOOD = (132, 92, 66)
WOOD_D = (100, 68, 50)
WALL = (110, 92, 112)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
WX0, WY0, WX1, WY1 = 130, 250, 950, 1150         # window glass
SILL = 1180

def _room(moon=True, wall=WALL):
    img = bg_canvas([(0, wall), (1, tuple(int(c * 0.75) for c in wall))],
                    glows=[(540, 900, 700, (255, 214, 150), 0.35)])
    def fn(pen):
        pen.poly([(WX0 - 40, WY0 - 40), (WX1 + 40, WY0 - 40), (WX1 + 40, WY1 + 30), (WX0 - 40, WY1 + 30)], WOOD, w=6, amp=1)
        rng = random.Random(4)
        # night glass: a few bands of deep blue
        for k, col in enumerate([(30, 36, 70), (36, 44, 84), (44, 54, 98), (56, 68, 112)]):
            y0 = WY0 + k * (WY1 - WY0) / 4
            pen.poly([(WX0, y0), (WX1, y0), (WX1, y0 + (WY1 - WY0) / 4 + 2), (WX0, y0 + (WY1 - WY0) / 4 + 2)], col, outline=None, amp=0)
        if moon:
            pen.ell(780, 420, 62, 62, fill=(250, 240, 206), w=4, amp=0.6)
            pen.dot(760, 405, 10, (226, 214, 180)); pen.dot(800, 440, 7, (226, 214, 180))
        for _ in range(40):                                               # stars
            pen.dot(rng.uniform(WX0 + 20, WX1 - 20), rng.uniform(WY0 + 20, WY0 + 500), rng.uniform(1.5, 3.5), (220, 220, 240))
        # snowy hills and a tiny cottage outside
        pen.poly([(WX0, 960), (300, 920), (520, 950), (760, 900), (WX1, 930), (WX1, WY1), (WX0, WY1)], (214, 220, 236), w=4, amp=2)
        pen.poly([(250, 950), (250, 890), (300, 850), (350, 890), (350, 950)], (90, 70, 80), w=4, amp=0.8)
        pen.poly([(290, 950), (290, 915), (312, 915), (312, 950)], (255, 210, 120), outline=None, amp=0.3)
        # muntins
        pen.line([((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], WOOD, 18, amp=0.6)
        pen.line([(WX0, (WY0 + WY1) / 2), (WX1, (WY0 + WY1) / 2)], WOOD, 18, amp=0.6)
        pen.poly([(WX0, WY0), (WX1, WY0), (WX1, WY1), (WX0, WY1)], None, w=6, amp=0.8)
        # sill
        pen.poly([(40, SILL - 30), (1040, SILL - 30), (1060, SILL + 40), (20, SILL + 40)], WOOD, w=6, amp=1)
        pen.line([(30, SILL + 6), (1050, SILL + 6)], WOOD_D, 5, amp=0.8)
    return make_sprite(W, H, fn, seed=3, base=img)
ROOM = _room()
ROOM_NOMOON = _room(moon=False)

def _lamp_room():
    img = bg_canvas([(0, (120, 100, 112)), (1, (88, 74, 86))], glows=[(820, 760, 700, (255, 220, 150), 0.55)])
    def fn(pen):
        pen.poly([(40, SILL - 30), (1040, SILL - 30), (1060, SILL + 40), (20, SILL + 40)], WOOD, w=6, amp=1)
        pen.line([(30, SILL + 6), (1050, SILL + 6)], WOOD_D, 5, amp=0.8)
        # picture frame on the wall (abstract hills, no brands)
        pen.poly([(120, 300), (420, 300), (420, 520), (120, 520)], (150, 120, 90), w=6, amp=1)
        pen.poly([(140, 320), (400, 320), (400, 500), (140, 500)], (200, 214, 196), outline=None, amp=0.5)
        pen.poly([(140, 470), (220, 420), (300, 450), (400, 400), (400, 500), (140, 500)], GRN_L, w=3, amp=1)
    return make_sprite(W, H, fn, seed=6, base=img)
LAMPROOM = _lamp_room()

def _soft():
    return downsample(bg_canvas([(0, (122, 108, 140)), (0.6, (150, 132, 150)), (1, (110, 96, 116))],
                                glows=[(540, 900, 640, (255, 226, 180), 0.5)]), W, H)
SOFT = _soft()

# ------------------------------------------------------------ sprites
def leaf_pts(cx, cy, a, L, w, base=0.0):
    ca, sa = math.cos(a), math.sin(a)
    left, right = [], []
    for i in range(13):
        t = i / 12
        half = w * (math.sin(math.pi * min(1, t * 1.08)) ** 0.75) * (1 - 0.15 * t)
        d = base + L * t
        px, py = cx + ca * d, cy + sa * d
        left.append((px - sa * half, py + ca * half)); right.append((px + sa * half, py - ca * half))
    return left + right[::-1]

def leaf(pen, cx, cy, a, L, w, fill, vein, base=10):
    pen.poly(leaf_pts(cx, cy, a, L, w, base), fill, w=4, amp=0.8)
    ca, sa = math.cos(a), math.sin(a)
    pen.line([(cx + ca * (base + 6), cy + sa * (base + 6)), (cx + ca * (base + L * 0.9), cy + sa * (base + L * 0.9))], vein, 3, amp=0.3)
    for t in (0.3, 0.5, 0.7):
        px, py = cx + ca * (base + L * t), cy + sa * (base + L * t)
        half = w * (math.sin(math.pi * min(1, (t + 0.08) * 1.08)) ** 0.75) * (1 - 0.15 * t)
        for s in (-1, 1):
            b = a + s * 0.7
            pen.line([(px, py), (px + math.cos(b) * half * 0.75, py + math.sin(b) * half * 0.75)], vein, 2.4, amp=0.2)

PCX, PCY = 350, 360                       # bract centre in the 700x760 plant canvas
def plant(pen, top='red'):
    # lower green leaves
    for k in range(7):
        a = math.radians(200 + k * 23)
        leaf(pen, PCX, PCY + 40, a if k < 7 else a, 230, 62, GRN if k % 2 else GRN_D, GRN_V)
    pen.line([(PCX, PCY + 40), (PCX, 560)], GRN_D, 14, amp=0.4)
    for k in range(4):
        a = math.radians(-10 + k * 60)
        leaf(pen, PCX, PCY + 60, math.radians(150 + k * -40) if False else math.radians(20 + k * 47), 190, 52, GRN_D, GRN_V)
    # top bracts
    outer, inner = (RED, RED_V) if top == 'red' else (GRN_L, GRN_V)
    for k in range(8):
        a = math.radians(-90 + k * 45 + 10)
        leaf(pen, PCX, PCY, a, 210, 56, outer if k % 2 else (tuple(int(c * 0.92) for c in outer)), inner)
    for k in range(6):
        a = math.radians(-70 + k * 60)
        leaf(pen, PCX, PCY, a, 130, 42, outer, inner, base=6)
    # pot
    pen.poly([(200, 560), (500, 560), (470, 740), (230, 740)], POT, w=5, amp=1)
    pen.poly([(186, 540), (514, 540), (514, 586), (186, 586)], POT_D, w=5, amp=0.8)
    pen.ell(350, 548, 150, 14, fill=(80, 58, 48), w=3, amp=0.5)
PLANT_RED = [make_sprite(700, 760, lambda p: plant(p, 'red'), seed=s) for s in (1, 2, 3)]
PLANT_GRN = [make_sprite(700, 760, lambda p: plant(p, 'green'), seed=s) for s in (1, 2, 3)]

def bract(pen, col='red'):                # one big bract pointing up, canvas 420x760
    fill, vein = (RED, RED_V) if col == 'red' else (GRN_L, GRN_V)
    leaf(pen, 210, 730, -math.pi / 2, 680, 150, fill, vein, base=0)
BRACT = [make_sprite(420, 760, bract, seed=s) for s in (1, 2, 3)]
def bract_veins(pen):                     # the green leaf veins that glow through
    a = -math.pi / 2; cx, cy, L, w = 210, 730, 680, 150
    pen.line([(cx, cy - 6), (cx, cy - L * 0.9)], GRN_V, 9, amp=0.3)
    for t in (0.2, 0.35, 0.5, 0.65, 0.8):
        py = cy - L * t
        half = w * (math.sin(math.pi * min(1, (t + 0.06) * 1.08)) ** 0.75) * (1 - 0.15 * t)
        for s in (-1, 1):
            b = a + s * 0.75
            pen.line([(cx, py), (cx + math.cos(b) * half * 0.8, py + math.sin(b) * half * 0.8)], GRN_V, 6, amp=0.2)
VEINS = [make_sprite(420, 760, bract_veins, seed=s) for s in (1, 2, 3)]
SMALL_BRACT = [make_sprite(220, 300, lambda p: leaf(p, 110, 290, -math.pi / 2, 250, 58, RED, RED_V, base=0), seed=s) for s in (1, 2, 3)]

def tag(pen):                             # paper tag on a string, canvas 460x260
    pen.line([(230, 0), (230, 60)], (60, 50, 46), 4, amp=0.3)
    pen.poly([(40, 80), (190, 60), (270, 60), (420, 80), (420, 240), (40, 240)], (246, 234, 206), w=5, amp=0.8)
    pen.dot(230, 82, 10, (60, 50, 46))
    pen.text((230, 170), 'BRACT = LEAF', 54, OUT)
TAG = [make_sprite(460, 260, tag, seed=s) for s in (1, 2, 3)]

def lamp(pen, on=True):                   # table lamp, canvas 300x520
    pen.poly([(70, 30), (230, 30), (280, 190), (20, 190)], (236, 214, 160) if on else (176, 160, 130), w=5, amp=1)
    pen.line([(150, 190), (150, 450)], (90, 80, 70), 12, amp=0.4)
    pen.ell(150, 470, 90, 28, fill=(120, 100, 90), w=5, amp=0.6)
    pen.line([(150, 190), (175, 250)], (60, 50, 46), 3, amp=0.3)
    pen.dot(176, 254, 7, (200, 170, 70))
LAMP_ON = [make_sprite(300, 520, lambda p: lamp(p, True), seed=s) for s in (1, 2, 3)]
LAMP_OFF = [make_sprite(300, 520, lambda p: lamp(p, False), seed=s) for s in (1, 2, 3)]

def pocket(pen):                          # denim pocket tied round the pot, canvas 260x220
    pen.poly([(20, 24), (240, 24), (230, 176), (130, 206), (30, 176)], (78, 110, 160), w=5)
    pen.line([(24, 56), (236, 56)], (226, 180, 100), 3, amp=0.4)
    pen.line([(40, 168), (130, 194), (222, 168)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(260, 220, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ little drawn things
def buttons(img, cx, cy, s, t, wig=0.0):  # the real flowers (cyathia): a cluster of little yellow buttons
    d = ImageDraw.Draw(img)
    pts = [(0, 0), (-26, -14), (24, -18), (-20, 20), (22, 18), (0, -32), (2, 32)]
    for k, (dx, dy) in enumerate(pts):
        j = wig * 6 * math.sin(t * 9 + k * 1.7)
        x, y = cx + (dx + j) * s, cy + (dy - abs(j) * 0.5) * s
        r = 13 * s * (1 + 0.12 * wig * math.sin(t * 7 + k))
        d.ellipse([x - r, y - r, x + r, y + r], fill=YEL + (255,), outline=(92, 60, 30, 255), width=max(2, int(4 * s)))
        d.ellipse([x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35], fill=(168, 120, 40, 255))

def snow(img, p, alpha=1.0):              # snow drifting past the window glass (a function of loop phase)
    d = ImageDraw.Draw(img)
    rng = random.Random(21)
    for _ in range(46):
        x0 = rng.uniform(WX0 + 10, WX1 - 10); y0 = rng.uniform(0, 1); sp = rng.uniform(0.06, 0.13); r = rng.uniform(3, 7)
        y = WY0 + ((y0 + sp * p) % 1.0) * (WY1 - WY0 - 220)
        x = x0 + 12 * math.sin(p * 1.5 + y0 * 9)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 244, 255, int(220 * alpha)))

# ------------------------------------------------------------ the loop pose (hook scene)
PX, PY = 540, 820                         # plant sprite centre; pot bottom lands on the sill
BCX, BCY = PX, PY - 380 + PCY             # bract centre on screen
FL = 2.4                                  # one bract flips over every FL seconds
def hook_scene(p, frame, fuzz_mood='happy'):
    img = ROOM.copy()
    snow(img, p)
    sway = 2.0 * math.sin(p * 2.2)
    paste(img, PLANT_RED[boil(frame)], PX, PY, 1.0, rot=sway)
    buttons(img, BCX + sway * -3, BCY, 1.0, p, wig=0.4)
    # one bract on the right catches the draft and flips over to show its veins
    ph = (p % FL) / FL
    flip = math.cos(2 * math.pi * ph)
    bx, by = BCX + 210, BCY - 20
    spr = (VEINS if flip < 0 else SMALL_BRACT)
    paste(img, SMALL_BRACT[boil(frame)], bx, by, 1.0, rot=-62 + 6 * math.sin(p * 3), sx=max(0.08, abs(flip)))
    if flip < 0:
        paste(img, VEINS[boil(frame)], bx, by, 300 / 760 * 0.9, rot=-62 + 6 * math.sin(p * 3), sx=max(0.08, abs(flip)), alpha=0.9)
    # the Fuzz in a denim pocket tied round the pot
    fm = FUZZ if fuzz_mood == 'happy' else FUZZ_W
    paste(img, fm[boil(frame)], PX + 10, PY + 250 + 6 * math.sin(p * 4.5), 0.42)
    paste(img, POCKET[boil(frame)], PX + 10, PY + 318, 0.62)
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: the poinsettia on the sill, a bract flips over in the draft
    img = hook_scene(tl, frame)
    return camera(img, lerp(1.0, 1.08, ease(seg(tl, 0.8, sd))), 540, 820)

def s2(tl, frame, sd):        # SPECIAL LEAVES: one big red "petal", green veins glow through, a BRACT = LEAF tag swings in
    img = SOFT.copy()
    r = 4 * math.sin(tl * 1.6)
    u = ease_back(seg(tl, 0.0, 0.4), 1.4)
    paste(img, BRACT[boil(frame)], 470, 930, 1.12 * (0.7 + 0.3 * u), rot=r)
    g = 0.25 + 0.75 * ease(seg(tl, 0.6, 1.3))
    paste(img, VEINS[boil(frame)], 470, 930, 1.12 * (0.7 + 0.3 * u), rot=r, alpha=g * (0.8 + 0.2 * math.sin(tl * 6)))
    tu = seg(tl, 1.1, 2.6)
    if tl > 1.1:
        sw = 26 * math.exp(-3 * tu) * math.sin(tu * 14)
        paste(img, TAG[boil(frame)], 760, lerp(420, 640, ease_back(seg(tl, 1.1, 1.45))), 1.0, rot=sw)
    overlay(img, 'SPECIAL LEAVES', ease_back(seg(tl, 0.2, 0.5)), y=240)
    return img

def s3(tl, frame, sd):        # REAL FLOWERS: zoom into the middle, the little yellow buttons wiggle and sparkle
    img = ROOM.copy()
    snow(img, tl + 7)
    paste(img, PLANT_RED[boil(frame)], PX, PY, 1.0)
    buttons(img, BCX, BCY, 1.0, tl, wig=1.0)
    z = lerp(1.0, 2.6, ease(seg(tl, 0.0, 1.2)))
    img = camera(img, z, BCX, BCY)
    for k in range(5):
        a = k * 1.256 + 0.4
        sparkle(img, 540 + 250 * math.cos(a), 820 + 250 * math.sin(a), 30 * math.sin(math.pi * seg(tl, 0.9 + k * 0.15, 1.6 + k * 0.15)))
    overlay(img, 'REAL FLOWERS', ease_back(seg(tl, 0.9, 1.2)), y=240)
    return img

def s4(tl, frame, sd):        # 14 HOURS OF DARK: the moon crosses the window night after night; the top leaves blush red
    img = ROOM_NOMOON.copy()
    nights = 3
    u = clamp(tl / max(0.1, sd - 0.4), 0, 1)
    n = u * nights
    k, f = int(min(n, nights - 0.001)), n % 1.0
    if k >= nights - 1 and u >= 1: f = 1.0
    mx = lerp(WX0 + 70, WX1 - 70, f); my = 640 - 330 * math.sin(math.pi * f)
    d = ImageDraw.Draw(img)
    d.ellipse([mx - 52, my - 52, mx + 52, my + 52], fill=(250, 240, 206, 255), outline=OUT, width=4)
    snow(img, tl * 0.6 + 3)
    blush = ease(seg(tl, 0.4, sd - 0.4))
    paste(img, PLANT_GRN[boil(frame)], PX, PY, 1.0)
    paste(img, PLANT_RED[boil(frame)], PX, PY, 1.0, alpha=blush)
    buttons(img, BCX, BCY, 1.0, tl, wig=0.2)
    # night tally on the sill
    dd = ImageDraw.Draw(img)
    for j in range(k + 1):                                                 # one little moon per night
        cx, cy = 190 + j * 80, SILL - 64
        dd.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(250, 240, 206, 255), outline=OUT, width=4)
        dd.ellipse([cx - 12, cy - 34, cx + 36, cy + 14], fill=(60, 52, 70, 255))
    overlay(img, '14 HOURS OF DARK', ease_back(seg(tl, 0.2, 0.5)), y=240, size=96)
    return img

def s5(tl, frame, sd):        # LAMP = GREEN: a plant beside a glowing lamp stays green and shrugs; the lamp clicks off
    img = LAMPROOM.copy()
    off = tl > sd - 0.55
    if not off:
        glow(img, 800, 640, 420, (255, 226, 150), 0.55 + 0.05 * math.sin(tl * 5))
    shrug = math.sin(math.pi * seg(tl, 0.9, 1.6))
    paste(img, PLANT_GRN[boil(frame)], 380, PY - 30 * shrug, 1.0, rot=6 * shrug * math.sin(tl * 9))
    buttons(img, 380, PY - 380 + PCY - 30 * shrug, 1.0, tl, wig=0.2)
    paste(img, (LAMP_OFF if off else LAMP_ON)[boil(frame)], 820, 920, 1.0)
    if shrug > 0.05:
        ImageDraw.Draw(img).text((380, 430 - 30 * shrug), '?', font=font(FONT_CAP, int(90 * shrug)), fill=HL, anchor='mm',
                                 stroke_width=8, stroke_fill=OUT)
    overlay(img, 'LAMP = GREEN', ease_back(seg(tl, 0.2, 0.5)), y=240)
    return img

def s6(tl, frame, sd):        # TELL THEM: back to the sill; the camera settles onto exactly frame 0
    p = tl - sd
    img = hook_scene(p, frame)
    overlay(img, 'TELL THEM', ease_back(seg(tl, 0.2, 0.5)) * (1 - ease(seg(tl, sd - 1.0, sd - 0.6))), y=240)
    return camera(img, lerp(1.2, 1.0, ease(seg(tl, 0.0, sd - 0.4))), 540, 900)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

# ------------------------------------------------------------ sound
def click():
    import numpy as np, pf_audio as A
    return A.tick(1800, 0.05, 0.7) * 0.9

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.45, 0.4), (A.wind(2.0), 0.0, 0.12, 0)]
    for c in (FL * 0.25, FL * 1.25, FL * 2.25):              # the bract flipping in the draft (hook)
        if c < B[1]:
            sfx.append((A.flutter(0.5), c, 0.35, 0.4))
    sfx += [(A.whoosh(0.6), B[1] - 0.1, 0.4, 0), (A.flutter(0.4), B[1] + 0.2, 0.35, 0),
            (A.pop(), B[1] + 1.2, 0.45, 0.4)]
    sfx += [(A.whoosh(0.8), B[2], 0.4, 0), (A.sparkles(), B[2] + 0.9, 0.35, 0), (A.chime(1318.5), B[2] + 1.0, 0.25, 0)]
    for j in range(3):
        sfx.append((A.tick(900), B[3] + 0.3 + j * (B[4] - B[3] - 0.4) / 3, 0.4, 0))
    sfx.append((A.chime(1046.5), B[4] - 0.45, 0.3, 0))
    sfx += [(A.boing(), B[4] + 0.95, 0.4, -0.3), (click(), B[5] - 0.55, 0.6, 0.4)]
    sfx += [(A.pop(), B[5] + 0.25, 0.35, 0), (A.rustle(0.5), DUR - 1.2, 0.3, 0.3)]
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
