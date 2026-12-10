"""Ep 06 Otter Pockets (standard): sea otters have a baggy pouch of loose skin under each forearm; they stash extra
food in it while diving, plus a favorite rock, which they set on their chest as an anvil to bash shellfish against,
and may keep the same rock for months. Sources: NOAA Ocean Today "Sea Otter Anatomy"; ZME Science (Feb 2025);
National Marine Sanctuary Foundation "Sea Otter Fun Facts"; The Star QuickCheck (Jan 2024)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep06'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['POCKETS.'], 1: ['FAVORITE', 'ROCK'], 2: ['BAGGY', 'POUCH'],
                                                    3: ['SNACKS', 'ROCK.'], 4: ['CHEST', 'BASH'], 5: ['MONTHS.'],
                                                    6: ['POCKET', 'ROCK.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'ARMPIT POCKETS?!'
SERIES = None

FUR = (122, 86, 60)
FUR_D = (88, 60, 42)
FUR_L = (214, 190, 156)
NOSE = (40, 30, 30)
ROCK = (150, 150, 158)
ROCK_D = (112, 112, 122)
SEA = (40, 112, 140)
SEA_L = (110, 176, 196)
KELP = (96, 120, 52)
KELP_D = (70, 92, 40)
DENIM = (78, 110, 160)
WOOD = (130, 96, 70)
SHELL = (226, 206, 176)
SHELL_D = (176, 150, 120)
URCH = (120, 70, 140)
PAPER = (246, 236, 212)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
WL = 860                                              # water line
def _sea():
    img = bg_canvas([(0, (90, 110, 170)), (0.3, (236, 160, 120)), (0.42, (252, 210, 150)), (0.45, (60, 120, 150)), (1, (24, 70, 100))],
                    glows=[(760, 780, 380, (255, 230, 170), 0.6)])
    def fn(pen):
        pen.ell(760, 790, 90, 90, fill=(255, 226, 150), outline=None, amp=0.4)     # low sun
        pen.ell(220, 330, 150, 40, fill=(250, 200, 170), w=4, amp=1.2)
        pen.ell(330, 300, 100, 34, fill=(250, 210, 180), w=4, amp=1.2)
        pen.poly([(-20, 760), (180, 700), (420, 750), (620, 710), (620, 862), (-20, 862)], (110, 90, 120), w=5, amp=1.4)  # far headland
        pen.poly([(-20, WL), (1100, WL), (1100, 1940), (-20, 1940)], SEA, w=6, amp=1.2)
        rng = random.Random(4)
        for _ in range(14):                                                        # sun glitter
            x, y = 760 + rng.uniform(-160, 160), rng.uniform(WL + 20, WL + 260)
            pen.line([(x - 30, y), (x + 30, y)], (255, 226, 160), 5, amp=0.4)
        for k in range(6):                                                         # kelp canopy blobs
            x, y = 120 + k * 170 + rng.uniform(-40, 40), 1500 + rng.uniform(-60, 200)
            pen.ell(x, y, 90, 26, fill=KELP, w=4, amp=1.2)
            pen.ell(x + 40, y - 6, 26, 14, fill=(200, 170, 70), w=3, amp=0.6)      # floats
    return make_sprite(W, H, fn, seed=2, base=img)
SEA_BG = _sea()

def _under():
    img = bg_canvas([(0, (90, 170, 196)), (0.4, (34, 110, 140)), (1, (10, 40, 70))],
                    glows=[(540, 0, 700, (200, 240, 240), 0.5)])
    def fn(pen):
        rng = random.Random(9)
        for k in range(7):                                                         # light rays
            x = 80 + k * 160
            pen.poly([(x, -10), (x + 70, -10), (x + 220, 1300), (x + 120, 1300)], (120, 190, 210), outline=None, amp=0.5)
        for k in range(8):                                                         # kelp stalks
            x = rng.uniform(0, 1080)
            pts = [(x + 40 * math.sin(y * 0.01 + k), y) for y in range(1960, 300, -80)]
            pen.line(pts, KELP_D, 14, amp=0.8)
            for (px, py) in pts[2::2]:
                pen.ell(px + 34, py, 40, 14, rot=-20, fill=KELP, w=3, amp=0.6)
        pen.poly([(-20, 1700), (300, 1660), (700, 1700), (1100, 1650), (1100, 1960), (-20, 1960)], (170, 150, 110), w=5, amp=1.6)
        for _ in range(16):
            pen.ell(rng.uniform(20, 1060), rng.uniform(1720, 1900), rng.uniform(16, 30), rng.uniform(10, 16), fill=(140, 130, 110), w=3, amp=0.6)
    return make_sprite(W, H, fn, seed=3, base=img)
UNDER = _under()

def _paper():
    img = bg_canvas([(0, PAPER), (1, (232, 220, 190))])
    def fn(pen):
        for x in range(0, 1081, 90):
            pen.line([(x, 0), (x, 1920)], (214, 200, 170), 2, amp=0.3)
        for y in range(0, 1921, 90):
            pen.line([(0, y), (1080, y)], (214, 200, 170), 2, amp=0.3)
    return make_sprite(W, H, fn, seed=4, base=img)
PAPER_BG = _paper()

# ------------------------------------------------------------ sprites
OW, OH = 680, 400
def otter(pen, arm='chest', rock=None, eyes='open'):
    """otter floating on its back, head left, canvas 680x400. arm: 'chest' paws on chest, 'up' left forearm raised
    showing the pouch, 'hug' paws wrapped round a rock on the chest. rock: None, 'pouch' or 'chest'."""
    pen.poly([(520, 230), (650, 200), (668, 222), (540, 262)], FUR_D, w=5, amp=0.6)          # tail
    pen.ell(540, 150, 34, 54, rot=30, fill=FUR_D, w=5, amp=0.6)                               # hind flippers up
    pen.ell(590, 160, 30, 50, rot=50, fill=FUR_D, w=5, amp=0.6)
    pen.ell(360, 230, 230, 92, fill=FUR, w=6)                                                  # body
    pen.ell(360, 198, 170, 46, fill=(150, 110, 80), outline=None, amp=0.8)                     # belly sheen
    pen.ell(130, 200, 86, 78, fill=FUR, w=6)                                                   # head
    pen.ell(116, 196, 70, 60, fill=FUR_L, outline=None, amp=0.7)                               # pale face
    pen.ell(150, 132, 18, 14, fill=FUR_D, w=4, amp=0.3); pen.ell(80, 150, 16, 14, fill=FUR_D, w=4, amp=0.3)  # ears
    pen.ell(96, 226, 30, 22, fill=(236, 220, 196), w=4, amp=0.4)                               # muzzle
    pen.ell(92, 214, 12, 8, fill=NOSE, outline=None, amp=0.2)
    for s in (-1, 1):
        for k in range(3):
            pen.line([(96 + 18 * s, 230 + k * 6), (96 + 60 * s, 222 + k * 12)], (250, 246, 236), 2, amp=0.2)
    if eyes == 'happy':
        for ex in (104, 150):
            pen.line([(ex - 12, 186), (ex, 178), (ex + 12, 186)], NOSE, 5, amp=0.2)
    else:
        for ex in (104, 150):
            pen.dot(ex, 182, 10, NOSE); pen.dot(ex + 3, 178, 3, (255, 255, 255))
    if rock == 'chest':
        pen.ell(370, 160, 56, 38, fill=ROCK, w=5, amp=0.6)
        pen.ell(354, 148, 20, 10, fill=(190, 190, 198), outline=None, amp=0.3)
    if arm == 'up':                                                                            # raised forearm + pouch fold
        pen.poly(capsule(230, 170, 250, 50, 22), FUR, w=5, amp=0.5)
        pen.ell(252, 42, 26, 20, fill=FUR_D, w=4, amp=0.4)
        pen.poly([(250, 150), (330, 130), (360, 170), (330, 222), (256, 222)], (98, 68, 48), w=5, amp=0.8)   # open pouch fold
        if rock == 'pouch':
            pen.ell(300, 172, 40, 30, fill=ROCK, w=5, amp=0.5)
            pen.ell(288, 162, 14, 8, fill=(196, 196, 204), outline=None, amp=0.3)
        pen.line([(256, 214), (296, 230), (334, 214)], FUR_D, 5, amp=0.4)
        pen.poly(capsule(270, 236, 340, 200, 20), FUR, w=5, amp=0.5)                          # other arm on belly
    elif arm == 'hug':
        pen.poly(capsule(240, 200, 320, 170, 22), FUR, w=5, amp=0.5)
        pen.ell(340, 150, 60, 42, fill=ROCK, w=5, amp=0.6)
        pen.ell(322, 136, 20, 10, fill=(196, 196, 204), outline=None, amp=0.3)
        pen.poly(capsule(250, 230, 360, 190, 22), FUR, w=5, amp=0.5)
        pen.ell(312, 160, 20, 16, fill=FUR_D, w=4, amp=0.4); pen.ell(376, 186, 22, 18, fill=FUR_D, w=4, amp=0.4)
        pen.line([(392, 110), (400, 96)], (230, 100, 120), 4, amp=0.2); pen.line([(410, 116), (424, 106)], (230, 100, 120), 4, amp=0.2)
    else:
        pen.poly(capsule(230, 200, 300, 176, 20), FUR, w=5, amp=0.5)
        pen.poly(capsule(240, 236, 316, 206, 20), FUR, w=5, amp=0.5)
        pen.ell(306, 172, 20, 16, fill=FUR_D, w=4, amp=0.4); pen.ell(322, 202, 20, 16, fill=FUR_D, w=4, amp=0.4)

def oset(**kw):
    return [make_sprite(OW, OH, lambda p: otter(p, **kw), seed=s) for s in (1, 2, 3)]
O_UP = oset(arm='up', rock='pouch')
O_CHEST = oset(arm='chest', rock='chest')
O_PAWS = oset(arm='chest')
O_HUG = oset(arm='hug', eyes='happy')

def bigarm(pen):                                      # diagram close-up: raised forearm with dotted pouch, canvas 760x760
    pen.ell(380, 640, 360, 200, fill=FUR, w=8)
    pen.ell(380, 600, 260, 110, fill=(150, 110, 80), outline=None, amp=1)
    pen.poly(capsule(300, 560, 470, 140, 80), FUR, w=8, amp=1)
    pen.ell(490, 110, 86, 66, fill=FUR_D, w=7, amp=0.8)
    for k in range(4):
        pen.ell(450 + k * 30, 60, 16, 22, fill=FUR_D, w=4, amp=0.4)
    pen.poly([(200, 520), (330, 480), (380, 560), (330, 640), (210, 630)], (98, 68, 48), w=7, amp=1.2)   # the pouch
BIGARM = [make_sprite(760, 760, bigarm, seed=s) for s in (1, 2, 3)]

def rock_spr(pen):                                    # canvas 160x120
    pen.ell(80, 64, 66, 46, fill=ROCK, w=5, amp=0.8)
    pen.ell(60, 48, 22, 12, fill=(196, 196, 204), outline=None, amp=0.3)
    pen.line([(96, 70), (116, 82)], ROCK_D, 4, amp=0.3)
ROCKS = [make_sprite(160, 120, rock_spr, seed=s) for s in (1, 2, 3)]

def clam(pen, open_=False):                           # canvas 180x160
    if open_:
        pen.poly([(30, 100), (90, 120), (150, 100), (140, 140), (40, 140)], SHELL, w=5, amp=0.5)
        pen.poly([(40, 90), (60, 30), (120, 20), (150, 60), (90, 100)], SHELL, w=5, amp=0.5)
        pen.ell(90, 112, 34, 12, fill=(240, 180, 160), outline=None, amp=0.4)
    else:
        pen.ell(90, 90, 70, 50, fill=SHELL, w=5, amp=0.6)
        for k in range(5):
            pen.line([(90, 136), (40 + k * 25, 50)], SHELL_D, 3, amp=0.3)
        pen.line([(22, 96), (158, 96)], OUT, 4, amp=0.4)
CLAM = [make_sprite(180, 160, clam, seed=s) for s in (1, 2, 3)]
CLAM_O = [make_sprite(180, 160, lambda p: clam(p, True), seed=s) for s in (1, 2, 3)]

def urchin(pen):                                      # canvas 160x160
    for k in range(18):
        a = k * math.pi / 9
        pen.line([(80 + 30 * math.cos(a), 80 + 30 * math.sin(a)), (80 + 72 * math.cos(a), 80 + 72 * math.sin(a))], URCH, 5, amp=0.3)
    pen.ell(80, 80, 40, 40, fill=URCH, w=5, amp=0.5)
URCHIN = [make_sprite(160, 160, urchin, seed=s) for s in (1, 2, 3)]

def piling(pen):                                      # canvas 300x620: a wooden post with a denim pocket nailed on
    pen.poly([(110, 20), (190, 20), (196, 620), (104, 620)], WOOD, w=6, amp=0.8)
    for y in (120, 300, 460):
        pen.line([(116, y), (186, y + 10)], (100, 72, 52), 3, amp=0.5)
    pen.poly([(60, 150), (240, 150), (232, 290), (150, 318), (68, 290)], DENIM, w=5)
    pen.line([(64, 178), (236, 178)], (226, 180, 100), 3, amp=0.4)
PILING = [make_sprite(300, 620, piling, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def pebble(pen):
    pen.ell(40, 34, 30, 22, fill=(170, 170, 178), w=4, amp=0.5)
PEBBLE = [make_sprite(80, 70, pebble, seed=s) for s in (1, 2, 3)]

def cal(pen, word):                                   # calendar page, canvas 300x320
    pen.poly(rrect(20, 30, 280, 300, 18), (252, 248, 240), w=6, amp=0.6)
    pen.poly([(20, 30), (280, 30), (280, 100), (20, 100)], (214, 80, 70), w=6, amp=0.4)
    pen.text((150, 200), word, 96, (60, 50, 60))
CALS = [[make_sprite(300, 320, lambda p, w=w: cal(p, w), seed=s) for s in (1, 2, 3)] for w in ('JAN', 'FEB', 'MAR', 'APR', 'MAY')]

# ------------------------------------------------------------ helpers
def waves(img, t, y0=WL, n=7, col=(150, 210, 224)):
    d = ImageDraw.Draw(img)
    for k in range(n):
        y = y0 + 40 + k * 110
        ph = t * 0.8 + k * 1.7
        pts = [(x, y + 8 * math.sin(x * 0.02 + ph)) for x in range(-20, 1100, 20)]
        for i in range(0, len(pts) - 1, 4):
            d.line(pts[i:i + 3], fill=col, width=5)

def bubbles(img, t, n=24, seed=7):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for i in range(n):
        x0, sp, r = rng.uniform(40, 1040), rng.uniform(80, 200), rng.uniform(6, 16)
        y = 1900 - ((rng.uniform(0, 1900) + t * sp) % 1700)
        x = x0 + 14 * math.sin(t * 2 + i)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(220, 246, 250), width=3)

def float_otter(img, frames, frame, t, x=520, y=WL + 30, s=1.25, rot=0.0):
    bob = 10 * math.sin(t * 2.2)
    paste(img, frames[boil(frame)], x, y + bob, s, rot=rot + 2 * math.sin(t * 1.6))
    d = ImageDraw.Draw(img)                           # water ring around the floating body
    for k in range(3):
        rr = 380 + k * 40 + 20 * math.sin(t * 2 + k)
        d.arc([x - rr, y + bob + 40 - 30, x + rr, y + bob + 40 + 50], 10, 170, fill=(150, 210, 224), width=4)

def fuzz_post(img, frame, t, x=900, y=820, shock=False, bounce=0.0):
    paste(img, PILING[boil(frame)], x, y + 200, 0.9)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y + 34 + 5 * math.sin(t * 5) - bounce, 0.44)
    d = ImageDraw.Draw(img)                           # pocket front drawn over the Fuzz's bottom half
    px, py = x, y + 200 - 310 * 0.9 + 150 * 0.9
    d.polygon([(px - 82, py + 6), (px + 82, py + 6), (px + 74, py + 125), (px, py + 150), (px - 74, py + 125)], fill=DENIM, outline=OUT)
    d.line([(px - 80, py + 30), (px + 80, py + 30)], fill=(226, 180, 100), width=3)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: floating otter flashes the rock in its armpit pouch; the Fuzz on a piling
    img = SEA_BG.copy()
    waves(img, tl)
    fuzz_post(img, frame, tl, x=925, y=600, shock=tl < 1.6)
    ox, oy, s = 470, WL + 110, 1.4
    glow(img, ox + (300 - 340) * s, oy + (172 - 200) * s, 120, (255, 240, 200), 0.35 + 0.2 * math.sin(tl * 6))
    float_otter(img, O_UP, frame, tl, x=ox, y=oy, s=s)
    sparkle(img, ox + (330 - 340) * s, oy + (140 - 200) * s, 30 * abs(math.sin(tl * 3)))
    return camera(img, lerp(1.12, 1.0, ease(seg(tl, 0, sd))), 520, 900)

def s2(tl, frame, sd):        # BUILT-IN POUCH: diagram, dotted outline + arrows
    img = PAPER_BG.copy()
    paste(img, BIGARM[boil(frame)], 520, 860, 1.2)
    d = ImageDraw.Draw(img)
    u = ease(seg(tl, 0.3, 1.2))
    cx, cy = 520 + (270 - 380) * 1.2, 860 + (570 - 380) * 1.2
    n = int(36 * u)
    for k in range(n):                                # dotted outline of the pouch, drawn on
        a = k / 36 * 2 * math.pi
        x, y = cx + 150 * math.cos(a), cy + 110 * math.sin(a)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(230, 80, 70))
    ua = ease_back(seg(tl, 0.9, 1.3))
    if ua > 0.02:
        ax, ay = 860, 560
        d.line([(ax, ay + 40), (lerp(ax, cx + 120, ua), lerp(ay + 40, cy - 60, ua))], fill=OUT, width=9)
        d.text((ax, ay), 'POUCH', font=font(FONT_CAP, int(80 * ua)), fill=(230, 80, 70), anchor='mm', stroke_width=6, stroke_fill=OUT)
    overlay(img, 'BUILT-IN POUCH', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # SNACKS + ROCK: underwater, food floats into the pouch, then the rock
    img = UNDER.copy()
    bubbles(img, tl)
    ox, oy = lerp(300, 560, ease(seg(tl, 0, sd))), 860 + 40 * math.sin(tl * 1.5)
    paste(img, O_UP[boil(frame)], ox, oy, 1.15, rot=-28, flip=True)
    pouch = (ox + 70, oy - 40)
    items = [(CLAM, 160, 1250, 0.2), (URCHIN, 940, 1200, 0.7), (CLAM, 820, 1300, 1.2), (ROCKS, 260, 1320, 1.9)]
    for k, (spr, x0, y0, t0) in enumerate(items):
        u = ease(seg(tl, t0, t0 + 0.8))
        if u >= 1: continue
        x, y = lerp(x0, pouch[0], u), lerp(y0, pouch[1], u) - 120 * math.sin(math.pi * u)
        paste(img, spr[boil(frame)], x, y, lerp(0.9, 0.35, u), rot=40 * u)
    for k in range(4):
        sparkle(img, pouch[0] - 30 + k * 20, pouch[1] - 30, 16 * math.sin(math.pi * seg(tl, 0.9 + k * 0.6, 1.4 + k * 0.6)))
    overlay(img, 'SNACKS + ROCK', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # ROCK ANVIL: rock on chest, clam bashed until it pops open
    img = SEA_BG.copy()
    waves(img, tl + 3)
    float_otter(img, O_CHEST, frame, tl, x=520, y=WL + 130, s=1.45)
    rx, ry = 520 + (370 - 340) * 1.45, WL + 130 + (160 - 200) * 1.45
    hits = [0.7, 1.15, 1.6, 2.05]
    open_ = tl > hits[-1] + 0.05
    lift = 0.0
    for h in hits:
        if h - 0.35 < tl < h: lift = math.sin(math.pi * seg(tl, h - 0.35, h)) * 110
    cy = ry - 80 - lift + 10 * math.sin(tl * 2.2)
    paste(img, (CLAM_O if open_ else CLAM)[boil(frame)], rx + 10, cy, 1.0, rot=10 * math.sin(tl * 9) if not open_ else 0)
    d = ImageDraw.Draw(img)
    for h in hits:
        u = seg(tl, h, h + 0.25)
        if 0 < u < 1:
            for k in range(6):
                a = k * math.pi / 3
                d.line([(rx + 90 * u * math.cos(a), cy + 40 + 60 * u * math.sin(a)),
                        (rx + 150 * u * math.cos(a), cy + 40 + 100 * u * math.sin(a))], fill=(255, 240, 190), width=6)
    if open_:
        for k in range(3):
            sparkle(img, rx - 80 + k * 80, cy - 70, 22 * math.sin(math.pi * seg(tl, hits[-1] + k * 0.15, hits[-1] + 0.7 + k * 0.15)))
    overlay(img, 'ROCK ANVIL', ease_back(seg(tl, 0.15, 0.45)))
    return shake(img, 6 * sum(1 for h in hits if 0 < tl - h < 0.12), frame)

def s5(tl, frame, sd):        # MONTHS -> POCKET ROCK: calendar pages flutter, the otter hugs its rock; Fuzz bounces
    img = SEA_BG.copy()
    waves(img, tl + 6)
    t6 = starts[6] - B[4]
    float_otter(img, O_HUG, frame, tl, x=470, y=WL + 120, s=1.4)
    if tl < t6 + 0.4:
        for k, frames in enumerate(CALS):
            u = seg(tl, 0.2 + k * 0.35, 0.65 + k * 0.35)
            if u <= 0 or u >= 1: continue
            x = lerp(820, 160, ease(u)); y = 560 + 140 * math.sin(math.pi * u) - 100 * u
            paste(img, frames[boil(frame)], x, y, 0.75, rot=lerp(-10, 40, u))
        overlay(img, 'MONTHS', ease_back(seg(tl, 0.15, 0.45)))
    else:
        overlay(img, 'POCKET ROCK', ease_back(seg(tl, t6 + 0.1, t6 + 0.4)))
    bounce = abs(math.sin(tl * 4.4)) * 26 * seg(tl, t6 + 0.2, t6 + 0.5)
    fuzz_post(img, frame, tl, x=965, y=600, bounce=bounce)
    paste(img, PEBBLE[boil(frame)], 1010, 720, 0.7)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.5), 0.05, 0.35, 0.4), (A.splash(), 0.3, 0.25, -0.2), (A.boing(), 1.2, 0.2, 0.3)]
    sfx += [(A.scribble(1.0), B[1] + 0.3, 0.3, 0), (A.pop(), B[1] + 1.0, 0.4, 0.3)]
    sfx += [(A.splash(), B[2] + 0.05, 0.35, 0)] + [(A.pop(), B[2] + t0 + 0.8, 0.3, -0.3 + k * 0.2)
                                                   for k, t0 in enumerate([0.2, 0.7, 1.2, 1.9])]
    sfx += [(A.thud(), B[3] + h, 0.5, 0) for h in (0.7, 1.15, 1.6, 2.05)]
    sfx += [(A.chime(1046.5), B[3] + 2.15, 0.3, 0), (A.sparkles(), B[3] + 2.2, 0.25, 0)]
    sfx += [(A.flutter(1.6), B[4] + 0.2, 0.3, 0), (A.pop(), END_TAG, 0.4, 0), (A.sparkles(), END_TAG + 0.3, 0.2, 0)]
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
