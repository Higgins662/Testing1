"""Ep 57 Silver Tinsel (standard) · 12 Days of Weird Christmas, Day 2: the first tinsel (Germany, early 1600s) was
real silver cut into thin strips to make candlelight sparkle; silver tarnishes, so it often went dark before Christmas.
Later copper, aluminum and lead; today's tinsel is PVC plastic with a metallic finish.
Source: Wikipedia "Tinsel"; Irish Times "Design Moment: Tinsel, 1600s" (2018); Mental Floss tinsel history (2019)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep57'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.14},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['REAL', 'SILVER.'], 1: ['BLACK.'], 2: ['400', 'GERMANY,', 'STRIPS.'],
                                                    3: ['CANDLELIGHT', 'SPARKLE.'], 4: ['TARNISHES,', 'DARK'],
                                                    5: ['COPPER,', 'ALUMINUM,', 'LEAD.'], 6: ['PLASTIC', 'COSTUME.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'REAL SILVER?!'
SERIES = ('12 Days of Weird Christmas', 2, 12)

SILVER = (226, 232, 242)
SILVER_D = (150, 158, 172)
BLACKISH = (44, 40, 48)
PINE = (40, 104, 70)
PINE_L = (62, 138, 88)
PINE_D = (28, 76, 52)
WOOD = (132, 88, 60)
WOOD_D = (98, 64, 44)
DENIM = (78, 110, 160)
WAX = (250, 240, 214)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def mix(c0, c1, u):
    return tuple(int(lerp(a, b, clamp(u, 0, 1))) for a, b in zip(c0, c1))

def tarnish_col(u):                               # 0 shiny silver -> 0.5 grey -> 1 black
    return mix(SILVER, SILVER_D, u * 2) if u < 0.5 else mix(SILVER_D, BLACKISH, (u - 0.5) * 2)

# ------------------------------------------------------------ backgrounds
def _room():
    img = bg_canvas([(0, (70, 44, 52)), (0.55, (110, 66, 62)), (0.72, (96, 58, 52)), (1, (64, 40, 38))],
                    glows=[(430, 900, 620, (255, 200, 130), 0.45), (900, 1000, 300, (255, 180, 110), 0.25)])
    def fn(pen):
        # wallpaper stripes
        for k in range(10):
            pen.line([(k * 120 + 40, 0), (k * 120 + 40, 1300)], (124, 76, 70), 6, amp=1.0)
        # window, top left
        pen.poly(rrect(80, 420, 330, 760, 14), (40, 50, 92), w=7, amp=0.7)
        pen.line([(205, 422), (205, 758)], (170, 120, 90), 9, amp=0.3)
        pen.line([(82, 590), (328, 590)], (170, 120, 90), 9, amp=0.3)
        rng = random.Random(6)
        for _ in range(14):
            pen.dot(rng.uniform(100, 310), rng.uniform(440, 740), rng.uniform(2.5, 4.5), (230, 236, 250))
        # mantel, right
        pen.poly([(760, 900), (1110, 900), (1110, 1330), (760, 1330)], (150, 100, 76), w=6, amp=0.8)
        pen.poly([(820, 1000), (1060, 1000), (1060, 1330), (820, 1330)], (44, 28, 30), w=5, amp=0.8)
        pen.poly([(730, 870), (1120, 870), (1120, 912), (730, 912)], (176, 120, 86), w=6, amp=0.6)
        for k in range(3):                                            # embers
            pen.ell(880 + k * 70, 1290, 40, 22, fill=(230, 120, 60), w=3, amp=0.6)
        # floor
        pen.poly([(-40, 1330), (1120, 1330), (1120, 1960), (-40, 1960)], WOOD, w=6, amp=0.8)
        for k in range(7):
            pen.line([(-20, 1400 + k * 90), (1100, 1396 + k * 90)], WOOD_D, 3, amp=1.4)
        pen.ell(430, 1420, 300, 46, fill=(150, 60, 60), w=5, amp=0.8)    # rug under the tree
    return make_sprite(W, H, fn, seed=2, base=img)
ROOM = _room()

def _shop():
    img = bg_canvas([(0, (54, 46, 60)), (0.6, (84, 70, 76)), (1, (60, 50, 50))],
                    glows=[(540, 820, 560, (255, 210, 150), 0.4)])
    def fn(pen):
        for k in range(6):                                            # plank wall
            pen.line([(0, 180 + k * 160), (1080, 176 + k * 160)], (70, 58, 66), 5, amp=1.2)
        pen.poly(rrect(700, 360, 980, 640, 10), (60, 70, 110), w=6, amp=0.6)     # small window
        pen.line([(840, 362), (840, 638)], (130, 100, 80), 8, amp=0.3)
        pen.ell(250, 470, 70, 70, fill=None, w=6, amp=0.5)            # hanging tools
        pen.line([(230, 300), (250, 400)], (90, 80, 80), 5, amp=0.3)
        pen.poly([(380, 330), (400, 330), (400, 560), (380, 560)], (120, 110, 110), w=4, amp=0.3)
        # bench
        pen.poly([(-40, 1120), (1120, 1120), (1120, 1180), (-40, 1180)], (160, 110, 74), w=6, amp=0.7)
        pen.poly([(-40, 1180), (1120, 1180), (1120, 1960), (-40, 1960)], (96, 64, 44), w=6, amp=0.8)
        for k in range(5):
            pen.line([(-20, 1260 + k * 120), (1100, 1254 + k * 120)], (76, 50, 36), 3, amp=1.4)
    return make_sprite(W, H, fn, seed=4, base=img)
SHOP = _shop()

def _plain():
    img = bg_canvas([(0, (62, 44, 62)), (0.5, (98, 64, 74)), (1, (58, 40, 48))],
                    glows=[(540, 900, 640, (255, 200, 150), 0.32)])
    return downsample(img, W, H)
PLAIN = _plain()

# ------------------------------------------------------------ sprites
TW, TH = 660, 920
def tree(pen):
    pen.poly([(300, 820), (360, 820), (356, 900), (304, 900)], (110, 70, 46), w=5, amp=0.4)
    tiers = [(330, 120, 150, 330), (330, 270, 230, 560), (330, 470, 310, 830)]
    for cx, top, half, bot in tiers:
        n = 6
        right = [(cx + half * (i / n), lerp(top, bot, i / n) + (14 if i % 2 else 0)) for i in range(1, n + 1)]
        bottom = [(cx + half - 2 * half * (j / 8), bot + 22 * math.sin(math.pi * (j % 2))) for j in range(1, 8)]
        bottom = [(x, bot + (20 if j % 2 else 0)) for j, (x, _) in enumerate(bottom)]
        left = [(cx - half * (i / n), lerp(top, bot, i / n) + (14 if i % 2 else 0)) for i in range(n, 0, -1)]
        pts = [(cx, top)] + right + bottom + left
        pen.poly(pts, PINE, w=6, amp=1.2)
        for k in range(5):
            pen.line([(cx - half * 0.15 * k, lerp(top, bot, 0.3 + 0.12 * k)), (cx + half * 0.12 * k, lerp(top, bot, 0.36 + 0.12 * k))],
                     PINE_D, 3, amp=0.8)
    pen.poly([(330, 70), (346, 108), (388, 110), (354, 134), (366, 176), (330, 152), (294, 176), (306, 134), (272, 110), (314, 108)],
             (255, 214, 110), w=5, amp=0.4)                         # plain gold star
TREE = [make_sprite(TW, TH, tree, seed=s) for s in (1, 2, 3)]
TX, TY, TS = 430, 900, 1.0
def tpt(px, py, cx=TX, cy=TY, s=TS):
    return cx + (px - TW / 2) * s, cy + (py - TH / 2) * s

CANDLES = [(250, 300), (420, 290), (180, 520), (330, 470), (480, 530), (130, 790), (270, 740), (400, 760), (540, 800)]
_r = random.Random(3)
STRANDS = []                                       # hanging points (tree canvas), length
for tier, (top, half, bot) in enumerate([(120, 150, 330), (270, 230, 560), (470, 310, 830)]):
    for k in range(7 + 3 * tier):
        u = (k + 0.5) / (7 + 3 * tier)
        yb = lerp(top, bot, _r.uniform(0.45, 0.95))
        hw = half * (yb - top) / (bot - top)
        STRANDS.append((330 - hw + 2 * hw * u, yb, _r.uniform(90, 150)))

def candle_flames(img, t, cx=TX, cy=TY, s=TS):
    d = ImageDraw.Draw(img)
    for i, (px, py) in enumerate(CANDLES):
        x, y = tpt(px, py, cx, cy, s)
        d.rectangle([x - 9 * s, y - 40 * s, x + 9 * s, y], fill=WAX, outline=OUT, width=3)
        fl = 1 + 0.18 * math.sin(t * 13 + i * 1.7) + 0.1 * math.sin(t * 7.1 + i)
        glow(img, x, y - 56 * s, 70 * s, (255, 190, 100), 0.35)
        d.ellipse([x - 9 * s * fl, y - 72 * s * fl - 4, x + 9 * s * fl, y - 44 * s], fill=(255, 196, 80), outline=(140, 70, 20), width=2)
        d.ellipse([x - 4 * s, y - 60 * s, x + 4 * s, y - 48 * s], fill=(255, 250, 220))

def tinsel(img, t, dark=0.0, cx=TX, cy=TY, s=TS, gleam=1.0, which=None, sway=1.0):
    """dark: float or per-strand list (0 shiny .. 1 black)"""
    d = ImageDraw.Draw(img)
    rng = random.Random(8)
    for i, (px, py, L) in enumerate(STRANDS):
        if which is not None and i not in which: continue
        u = dark[i] if isinstance(dark, (list, tuple)) else dark
        col = tarnish_col(u)
        x0, y0 = tpt(px, py, cx, cy, s)
        pts = []
        for j in range(9):
            f = j / 8
            pts.append((x0 + sway * 10 * f * math.sin(t * 2.4 + i * 0.7 + f * 2), y0 + L * s * f))
        d.line(pts, fill=OUT, width=int(12 * s), joint='curve')
        d.line(pts, fill=col, width=int(7 * s), joint='curve')
        if u < 0.4:
            d.line(pts[1:5], fill=(255, 255, 255), width=max(1, int(2 * s)))
        if gleam * (1 - u) > 0.05:
            ph = (t * 1.3 + rng.random()) % 1
            if ph < 0.25:
                k = int(rng.uniform(1, 8))
                sparkle(img, pts[k][0], pts[k][1], 16 * s * math.sin(math.pi * ph / 0.25) * gleam * (1 - u))

def stocking(pen):                                 # canvas 260x320: denim stocking with a cream cuff
    pen.poly([(60, 60), (190, 60), (196, 230), (240, 262), (230, 306), (120, 306), (74, 270), (64, 230)], DENIM, w=6, amp=0.9)
    pen.poly(rrect(40, 30, 210, 92, 16), (250, 240, 220), w=5, amp=0.6)
    pen.line([(80, 140), (180, 140)], (226, 180, 100), 3, amp=0.5)
STOCK = [make_sprite(260, 320, stocking, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_mantel(img, frame, t, shock=False, bounce=0.0, x=930, y=990):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 58 + 4 * math.sin(t * 5) - bounce, 0.42)
    paste(img, STOCK[boil(frame)], x, y + 60, 0.72)

def calendar(img, x, y, day, flip=0.0, s=1.0):
    d = ImageDraw.Draw(img)
    w, h = 230 * s, 250 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 18, fill=(252, 246, 232), outline=OUT, width=6)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y - h / 2 + 70 * s], 18, fill=(200, 60, 60), outline=OUT, width=6)
    d.text((x, y - h / 2 + 36 * s), 'DEC', font=font(FONT_CAP, int(50 * s)), fill=(252, 246, 232), anchor='mm')
    d.text((x, y + 36 * s), str(day), font=font(FONT_CAP, int(116 * s)), fill=OUT, anchor='mm')
    if flip > 0.02:                                   # last page flying off
        d.polygon([(x - w / 2 + 300 * flip, y - h / 2 + 70 * s - 200 * flip), (x + w / 2 + 300 * flip, y - h / 2 + 70 * s - 240 * flip),
                   (x + w / 2 + 260 * flip, y + h / 2 - 220 * flip), (x - w / 2 + 260 * flip, y + h / 2 - 180 * flip)],
                  fill=(240, 232, 214), outline=OUT)

def strand_char(img, x, y, col, t, cape=False, face=True, s=1.0, label=None, lab_col=OUT):
    d = ImageDraw.Draw(img)
    pts = [(x + 16 * math.sin(t * 3 + f * 5) * s, y - 160 * s + 320 * s * f) for f in [j / 10 for j in range(11)]]
    if cape:
        cx, cy = pts[3]
        fl = 12 * math.sin(t * 4)
        d.polygon([(cx - 26, cy - 24), (cx + 26, cy - 24), (cx + 110 * s + fl, cy + 200 * s), (cx + 40 * s, cy + 186 * s + fl * 0.5),
                   (cx, cy + 204 * s), (cx - 40 * s, cy + 186 * s - fl * 0.5), (cx - 110 * s - fl, cy + 200 * s)],
                  fill=(206, 214, 228), outline=OUT, width=5)
        d.line([(cx - 20, cy - 10), (cx + 70 * s, cy + 160 * s)], fill=(240, 244, 252), width=4)
        sparkle(img, cx + 40, cy + 70, 18 * (0.6 + 0.4 * math.sin(t * 5)))
    d.line(pts, fill=OUT, width=int(26 * s), joint='curve')
    d.line(pts, fill=col, width=int(16 * s), joint='curve')
    if face:
        fx, fy = pts[2]
        e = 13 * s
        d.ellipse([fx - 2.2 * e, fy - e, fx - 0.2 * e, fy + e], fill=(255, 255, 255), outline=OUT, width=3)
        d.ellipse([fx + 0.2 * e, fy - e, fx + 2.2 * e, fy + e], fill=(255, 255, 255), outline=OUT, width=3)
        d.ellipse([fx - 1.5 * e, fy - 0.4 * e, fx - 0.7 * e, fy + 0.4 * e], fill=OUT); d.ellipse([fx + 0.9 * e, fy - 0.4 * e, fx + 1.7 * e, fy + 0.4 * e], fill=OUT)
        if cape:                                        # mask stripe
            d.rounded_rectangle([fx - 3 * e, fy - 1.3 * e, fx + 3 * e, fy + 1.3 * e], 8, outline=(60, 60, 90), width=6)
    if label:
        d.text((x, y + 210 * s), label, font=font(FONT_CAP, int(40 * s)), fill=lab_col, anchor='mm', stroke_width=6, stroke_fill=OUT)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: candlelit tree, silver strands gleam; one strand goes black
    img = ROOM.copy()
    paste(img, TREE[boil(frame)], TX, TY, TS)
    dk = [0.0] * len(STRANDS)
    for i in (2, 5, 6, 9, 12, 13, 17, 22, 25, 29):
        dk[i] = ease(seg(tl, 0.8, 3.2 + 0.2 * (i % 3)))
    tinsel(img, tl, dk)
    candle_flames(img, tl)
    fuzz_mantel(img, frame, tl, shock=tl > 2.6)
    return camera(img, lerp(1.1, 1.0, ease(seg(tl, 0, sd))), 450, 900)

def s2(tl, frame, sd):        # 1600s GERMANY: a hand-cranked roller flattens a silver bar and snips strips
    img = SHOP.copy()
    d = ImageDraw.Draw(img)
    # machine frame
    d.rounded_rectangle([330, 760, 690, 1120], 20, fill=(120, 90, 70), outline=OUT, width=7)
    d.rounded_rectangle([360, 800, 660, 1080], 14, fill=(92, 66, 50), outline=OUT, width=5)
    for ry in (900, 980):
        d.ellipse([440, ry - 44, 580, ry + 44], fill=(170, 170, 180), outline=OUT, width=6)
        a = tl * 6
        d.line([(510 + 40 * math.cos(a), ry + 40 * math.sin(a)), (510 - 40 * math.cos(a), ry - 40 * math.sin(a))], fill=(110, 110, 120), width=5)
    # crank wheel turning by itself
    wx, wy = 760, 820
    d.ellipse([wx - 90, wy - 90, wx + 90, wy + 90], outline=OUT, width=14)
    d.ellipse([wx - 90, wy - 90, wx + 90, wy + 90], outline=(170, 120, 80), width=8)
    for k in range(4):
        a = tl * 3 + k * math.pi / 2
        d.line([(wx, wy), (wx + 86 * math.cos(a), wy + 86 * math.sin(a))], fill=(170, 120, 80), width=8)
    d.ellipse([wx - 16, wy - 16, wx + 16, wy + 16], fill=(90, 70, 60), outline=OUT, width=4)
    hx, hy = wx + 86 * math.cos(tl * 3), wy + 86 * math.sin(tl * 3)
    d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=(200, 150, 100), outline=OUT, width=4)
    # silver bar sliding in from the left
    u = seg(tl, 0, sd)
    bx1 = lerp(470, 520, u)
    d.rounded_rectangle([lerp(120, 330, u), 912, bx1, 968], 10, fill=SILVER, outline=OUT, width=5)
    sparkle(img, lerp(200, 380, u), 920, 22 * abs(math.sin(tl * 3)))
    # strips spilling out the bottom and curling down onto the bench
    for k in range(7):
        ph = (tl * 0.7 + k / 7) % 1
        if tl < 0.4 + k * 0.08: continue
        x0 = 400 + k * 38
        pts = [(x0 + 30 * math.sin(f * 7 + k), 1030 + f * lerp(40, 140, ph) + 0 * f) for f in [j / 12 for j in range(13)]]
        d.line(pts, fill=OUT, width=9, joint='curve')
        d.line(pts, fill=SILVER, width=5, joint='curve')
    for k in range(10):                                  # finished strips on the bench
        x = 120 + k * 22
        pts = [(x + 14 * math.sin(f * 9 + k), 1100 + 4 * f) for f in [j / 8 for j in range(9)]]
        d.line([(x, 1060), (x + 16 * math.sin(k), 1110)], fill=OUT, width=8)
        d.line([(x, 1060), (x + 16 * math.sin(k), 1110)], fill=SILVER, width=4)
    for k in range(3):
        sparkle(img, 160 + k * 70, 1070 + 10 * math.sin(k), 16 * abs(math.sin(tl * 2 + k)))
    img = camera(img, lerp(1.32, 1.22, ease(seg(tl, 0, sd))), 540, 930)
    overlay(img, '1600s GERMANY', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s3(tl, frame, sd):        # CANDLE SPARKLE: strands on the tree throw sparkles across the room
    img = ROOM.copy()
    paste(img, TREE[boil(frame)], TX, TY, TS)
    tinsel(img, tl, 0.0, gleam=1.0)
    candle_flames(img, tl)
    rng = random.Random(12)
    for k in range(16):
        x, y = rng.uniform(60, 1020), rng.uniform(380, 1300)
        ph = (tl * 0.8 + rng.random()) % 1
        sparkle(img, x, y, 24 * math.sin(math.pi * ph) * ease(seg(tl, 0.2, 0.8)))
    fuzz_mantel(img, frame, tl)
    overlay(img, 'CANDLE SPARKLE', ease_back(seg(tl, 0.15, 0.45)))
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 430, 800)

def s4(tl, frame, sd):        # TARNISHED: calendar flips toward Dec 25 as the strands fade to grey, then black
    img = ROOM.copy()
    u = ease(seg(tl, 0.2, sd - 0.2))
    paste(img, TREE[boil(frame)], TX, TY, TS)
    tinsel(img, tl, [clamp(u * 1.15 - (i % 5) * 0.04, 0, 1) for i in range(len(STRANDS))], gleam=1 - u)
    candle_flames(img, tl)
    day = min(25, 1 + int(u * 24))
    calendar(img, 880, 620, day, flip=0.0, s=1.05)
    fuzz_mantel(img, frame, tl, shock=u > 0.6)
    overlay(img, 'TARNISHED', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # PLASTIC NOW: copper, aluminum, lead pop in, then a plastic strand in a silver cape
    img = PLAIN.copy()
    t6 = starts[6] - B[4]
    mats = [('COPPER', (204, 120, 72), (240, 150, 100)), ('ALUMINUM', (214, 220, 228), (230, 236, 244)), ('LEAD', (110, 116, 132), (170, 176, 196))]
    for k, (lab, col, lc) in enumerate(mats):
        a = ease_back(seg(tl, 0.15 + k * 0.6, 0.45 + k * 0.6))
        if a <= 0.02: continue
        x = 150 + k * 250
        strand_char(img, x, 860 + (1 - a) * 600, col, tl + k, s=1.25, label=lab, lab_col=lc)
    if tl > t6:
        a = ease_back(seg(tl, t6, t6 + 0.4))
        strand_char(img, 900, 820 + (1 - a) * 700, (236, 240, 248), tl * 1.3, cape=True, s=1.35, label='PLASTIC', lab_col=HL)
        overlay(img, 'PLASTIC NOW', ease_back(seg(tl, t6 + 0.15, t6 + 0.45)))
    fuzz_mantel(img, frame, tl, shock=tl < t6, x=540, y=480, bounce=abs(math.sin(tl * 4.4)) * 26 * seg(tl, t6 + 1.2, t6 + 1.5))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.sparkles(8, 1.0, 2400), 0.05, 0.3, 0), (A.rustle(0.4), 0.3, 0.3, 0.6), (A.boing(), 2.7, 0.2, 0.3)]
    sfx += [(A.whoosh(0.5), B[1] + 0.05, 0.3, 0)]
    for k in range(8):
        sfx.append((A.tick(300, 0.1, 0.5), B[1] + 0.3 + k * 0.5, 0.3, -0.3))       # roller clanks
        sfx.append((A.tick(2200, 0.05, 0.4), B[1] + 0.55 + k * 0.5, 0.18, 0.3))    # snips
    sfx += [(A.chime(1046.5), B[2] + 0.3, 0.25, 0), (A.sparkles(10, 1.6, 2200), B[2] + 0.4, 0.3, 0)]
    for k in range(10):
        sfx.append((A.tick(1200, 0.04, 0.4), B[3] + 0.3 + k * 0.3, 0.18, 0.4))     # calendar flips
    sfx += [(A.boing(), B[4] - 0.6, 0.3, 0)]
    for k in range(3):
        sfx.append((A.pop(), B[4] + 0.2 + k * 0.6, 0.35, -0.4 + k * 0.4))
    t6 = starts[6]
    sfx += [(A.whoosh(0.6), t6 - 0.1, 0.3, 0.3), (A.sparkles(), t6 + 0.3, 0.3, 0.3), (A.pop(), END_TAG, 0.4, 0)]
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
