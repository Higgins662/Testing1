"""Ep 65 Heart Starts First (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 8: the wood frog freezes
solid every winter, with no heartbeat and no breathing. Ice fills its belly and creeps under its skin, its eyes turn
white, but its liver floods every cell with sugar so the cells don't freeze. In spring it thaws from the inside out,
heart first, then brain and legs, and nobody is sure what restarts the heart.
Sources: NPS Gates of the Arctic "Biological Miracle" (wood frog page 2, 2022); NPS Denali "Amphibians" (2022);
Smithsonian SERC blog "Wintering wood frogs freeze solid" (2014); National Geographic "Animals freeze then thaw" (2022)."""
import sys, math, random, json, os
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep65'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['FROG', 'FREEZES', 'SOLID'], 1: ['NO', 'HEARTBEAT.', 'BREATHING.'],
                                                    2: ['WOOD', 'FROG'], 3: ['ICE', 'SKIN.', 'WHITE.'], 4: ['BUT', 'CELLS', 'KILL'],
                                                    5: ['SUGAR,', 'FREEZING.'], 6: ['INSIDE', 'OUT.'], 7: ['HEART', 'FIRST.', 'HOPS.'],
                                                    8: ['STILL', "AREN'T", 'SURE']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'FROZEN FROG?!'
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 8, 12)

FROG = (178, 126, 80)
FROG_D = (132, 88, 54)
MASK = (64, 40, 30)
BELLY = (242, 228, 196)
ICE_F = (176, 198, 218)
ICE_FD = (128, 154, 182)
ICE_M = (86, 100, 124)
ICE_B = (228, 238, 248)
SNOW = (238, 244, 252)
LEAF = [(150, 96, 50), (176, 120, 60), (120, 76, 44), (196, 140, 70)]
SOIL = (92, 62, 44)
SOIL_D = (70, 46, 34)
SPRUCE = (40, 84, 70)
SPRUCE_D = (28, 62, 52)
CELL = (250, 196, 206)
CELL_D = (226, 150, 168)
SUGAR = (255, 200, 90)
LIVER = (150, 62, 58)
HEART = (226, 52, 72)
MONITOR_G = (90, 255, 150)

def overlay(img, text, u, y=270, size=110):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
GROUND_Y = 640                              # snow surface in the cutaway

def _cutaway(spring=False):
    if spring:
        img = bg_canvas([(0, (120, 190, 240)), (0.3, (190, 226, 244)), (0.33, SOIL), (1, SOIL_D)],
                        glows=[(860, 220, 260, (255, 240, 170), 0.6)])
    else:
        img = bg_canvas([(0, (20, 26, 64)), (0.3, (70, 70, 120)), (0.33, SOIL), (1, SOIL_D)],
                        glows=[(820, 200, 200, (220, 230, 255), 0.25)])
    def fn(pen):
        rng = random.Random(7)
        if spring:
            pen.ell(860, 220, 70, 70, fill=(255, 226, 110), w=5, amp=0.4)
        else:
            for _ in range(40):
                pen.dot(rng.uniform(0, 1080), rng.uniform(40, 560), rng.uniform(1.5, 3.2), (236, 236, 250))
            pen.ell(820, 200, 46, 46, fill=(246, 244, 226), w=5, amp=0.4)
        for x, h in ((120, 380), (300, 300), (930, 420)):                                     # trunks + spruce
            pen.poly([(x - 16, GROUND_Y), (x + 16, GROUND_Y), (x + 12, GROUND_Y - h), (x - 12, GROUND_Y - h)], (90, 62, 46), w=4, amp=0.5)
            for k in range(3):
                yb = GROUND_Y - 80 - k * (h - 80) / 3
                wd = 120 - k * 28
                pen.poly([(x - wd, yb), (x, yb - 150), (x + wd, yb)], SPRUCE, w=5, amp=0.6)
                if not spring:
                    pen.poly([(x - wd + 10, yb - 6), (x, yb - 146), (x + wd - 10, yb - 6), (x, yb - 110)], SNOW, w=3, amp=0.6)
        if spring:
            pen.poly([(-40, GROUND_Y - 30), (1120, GROUND_Y - 40), (1120, GROUND_Y + 20), (-40, GROUND_Y + 20)], (110, 170, 80), w=5, amp=1.0)
            for k in range(14):
                x = 40 + k * 76
                pen.line([(x, GROUND_Y - 30), (x + 6, GROUND_Y - 70)], (70, 140, 60), 5, amp=0.3)
        else:
            pen.poly([(-40, GROUND_Y - 50), (1120, GROUND_Y - 60), (1120, GROUND_Y + 20), (-40, GROUND_Y + 20)], SNOW, w=5, amp=1.4)
        for k in range(60):                                                                    # leaf litter layer
            x, y = rng.uniform(-20, 1100), rng.uniform(GROUND_Y + 20, GROUND_Y + 200)
            pen.ell(x, y, rng.uniform(26, 40), rng.uniform(10, 16), rot=rng.uniform(-40, 40), fill=rng.choice(LEAF), w=3, amp=0.5)
        for k in range(24):                                                                    # pebbles in the soil
            pen.ell(rng.uniform(0, 1080), rng.uniform(GROUND_Y + 640, 1900), rng.uniform(8, 18), rng.uniform(6, 12), fill=(120, 90, 70), w=3, amp=0.3)
        pen.ell(600, 900, 250, 120, fill=(64, 42, 32), w=5, amp=1.0)                           # the frog's leaf pocket
        for k in range(10):
            a = k / 10 * 2 * math.pi
            pen.ell(600 + 240 * math.cos(a), 900 + 112 * math.sin(a), 34, 13, rot=math.degrees(a) + 90, fill=rng.choice(LEAF), w=3, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=img)
CUT_W = _cutaway()
CUT_S = _cutaway(spring=True)

def _forest():
    img = bg_canvas([(0, (16, 22, 58)), (0.55, (56, 60, 110)), (0.62, (210, 220, 240)), (1, (170, 186, 216))],
                    glows=[(780, 330, 220, (230, 236, 255), 0.35), (560, 1060, 240, (255, 220, 150), 0.25)])
    def fn(pen):
        rng = random.Random(9)
        for _ in range(60):
            pen.dot(rng.uniform(0, 1080), rng.uniform(30, 900), rng.uniform(1.5, 3.4), (236, 236, 250))
        pen.ell(780, 330, 64, 64, fill=(248, 246, 228), w=5, amp=0.4)
        for k in range(9):                                                                     # rows of snowy spruce
            x = -60 + k * 140 + (40 if k % 2 else 0)
            base = 1190 + (k % 3) * 30
            h = 520 + (k * 37) % 160
            for j in range(4):
                yb = base - j * h / 4.6
                wd = 120 - j * 24
                pen.poly([(x - wd, yb), (x, yb - h / 3.2), (x + wd, yb)], SPRUCE_D if k % 2 else SPRUCE, w=5, amp=0.6)
                pen.poly([(x - wd + 14, yb - 8), (x, yb - h / 3.2 + 4), (x + wd - 14, yb - 8), (x, yb - h / 4.4)], SNOW, w=3, amp=0.6)
        pen.poly([(-40, 1170), (1120, 1150), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.2)
        for k in range(16):                                                                    # snowy leaf pile
            a = math.pi + k / 15 * math.pi
            pen.ell(560 + 150 * math.cos(a), 1110 + 60 * math.sin(a), 46, 18, rot=math.degrees(a) + 90, fill=LEAF[k % 4], w=3, amp=0.4)
        pen.ell(560, 1080, 160, 40, fill=SNOW, w=4, amp=0.8)
    return make_sprite(W, H, fn, seed=3, base=img)
FOREST = _forest()

def _xray():
    img = bg_canvas([(0, (10, 24, 54)), (1, (20, 50, 90))], glows=[(560, 900, 520, (80, 160, 255), 0.35)])
    def fn(pen):
        for x in range(0, 1100, 90):
            pen.line([(x, 0), (x, 1960)], (30, 60, 110), 3, amp=0.2)
        for y in range(0, 1960, 90):
            pen.line([(0, y), (1080, y)], (30, 60, 110), 3, amp=0.2)
    return make_sprite(W, H, fn, seed=4, base=img)
XRAY = _xray()

def _cellbg(warm=False):
    img = bg_canvas([(0, (60, 30, 50)), (1, (110, 50, 70))] if not warm else [(0, (90, 50, 40)), (1, (150, 90, 50))],
                    glows=[(540, 900, 520, (255, 160, 160) if not warm else (255, 210, 120), 0.3)])
    def fn(pen):
        rng = random.Random(11)
        for _ in range(20):
            pen.ell(rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(30, 70), rng.uniform(30, 70),
                    fill=(130, 60, 80) if not warm else (170, 110, 70), outline=None, amp=0.6)
    return make_sprite(W, H, fn, seed=5, base=img)
CELLBG = _cellbg()
CELLBG_W = _cellbg(True)

def _pond():
    img = bg_canvas([(0, (120, 196, 244)), (0.45, (196, 230, 246)), (0.5, (120, 180, 90)), (1, (80, 140, 70))],
                    glows=[(880, 200, 240, (255, 240, 170), 0.55)])
    def fn(pen):
        pen.ell(880, 200, 66, 66, fill=(255, 226, 110), w=5, amp=0.4)
        for x, h in ((90, 420), (980, 380)):
            pen.poly([(x - 16, 960), (x + 16, 960), (x + 12, 960 - h), (x - 12, 960 - h)], (90, 62, 46), w=4, amp=0.5)
            for k in range(3):
                yb = 960 - 80 - k * (h - 80) / 3
                wd = 120 - k * 28
                pen.poly([(x - wd, yb), (x, yb - 150), (x + wd, yb)], SPRUCE, w=5, amp=0.6)
        pen.ell(600, 1080, 420, 150, fill=(70, 140, 200), w=6, amp=1.0)                       # pond
        pen.ell(600, 1060, 360, 110, fill=(100, 170, 220), outline=None, amp=0.8)
        for x, y in ((380, 1090), (760, 1130)):
            pen.ell(x, y, 70, 26, fill=(80, 160, 80), w=4, amp=0.4)                              # lily pads
        for k in range(12):
            x = 120 + k * 76
            pen.line([(x, 1250 + (k % 3) * 20), (x + 8, 1200 + (k % 3) * 20)], (60, 120, 50), 6, amp=0.3)
    return make_sprite(W, H, fn, seed=6, base=img)
POND = _pond()

# ------------------------------------------------------------ sprites
def frog(pen, ice=False, eye='open', pose='sit'):   # canvas 360x280, wood frog facing right, body centre ~(160, 160)
    c, d, m, b = (ICE_F, ICE_FD, ICE_M, ICE_B) if ice else (FROG, FROG_D, MASK, BELLY)
    if pose == 'hop':
        pen.poly([(110, 150), (40, 200), (6, 250), (30, 262), (70, 220), (130, 186)], d, w=5, amp=0.5)       # stretched back leg
        pen.poly([(6, 250), (-0 + 2, 274), (44, 270), (30, 262)], d, w=3, amp=0.3)
        pen.ell(160, 140, 100, 58, rot=18, fill=c, w=5, amp=0.6)                                    # body tilted up
        pen.ell(184, 160, 60, 30, rot=18, fill=b, outline=None, amp=0.4)
        hx, hy = 242, 96
    else:
        pen.ell(104, 186, 66, 46, rot=-10, fill=d, w=5, amp=0.6)                                    # folded thigh
        pen.poly([(60, 226), (150, 228), (176, 246), (60, 250)], d, w=4, amp=0.4)                    # foot
        pen.ell(150, 156, 104, 70, rot=-14, fill=c, w=5, amp=0.6)                                   # body
        pen.ell(176, 186, 66, 38, rot=-8, fill=b, outline=None, amp=0.4)                            # belly
        pen.line([(70, 140), (140, 108), (210, 104)], d, 6, amp=0.4)                                 # back ridge
        hx, hy = 238, 120
    pen.ell(hx, hy, 66, 50, rot=-6 if pose == 'sit' else 12, fill=c, w=5, amp=0.5)                   # head
    pen.ell(hx + 10, hy + 22, 46, 20, fill=b, outline=None, amp=0.3)                                 # throat
    pen.poly([(hx - 60, hy + 4), (hx - 20, hy - 18), (hx + 50, hy - 8), (hx + 52, hy - 2), (hx - 18, hy - 6), (hx - 56, hy + 18)], m, outline=None, amp=0.3)  # thin dark mask through the eye
    pen.ell(hx - 6, hy - 30, 24, 22, fill=c, w=4, amp=0.3)                                          # eye bump
    if eye == 'white':
        pen.ell(hx - 4, hy - 32, 15, 14, fill=(250, 252, 255), w=3, amp=0.2)
    elif eye == 'shut':
        pen.line([(hx - 18, hy - 30), (hx + 10, hy - 30)], OUT, 5, amp=0.1)
    else:
        pen.ell(hx - 4, hy - 32, 15, 14, fill=(232, 190, 90), w=3, amp=0.2)
        pen.ell(hx - 2, hy - 32, 12, 6, fill=(16, 12, 14), outline=None, amp=0.1)
        pen.dot(hx + 2, hy - 36, 4, (255, 255, 255))
    pen.line([(hx + 30, hy + 10), (hx + 58, hy + 6)], OUT, 3, amp=0.2)                               # smile
    if pose == 'sit':
        pen.line([(222, 170), (236, 228), (256, 236)], d, 9, amp=0.3)                               # front leg
        pen.line([(236, 228), (226, 240)], d, 6, amp=0.2)
    else:
        pen.line([(232, 150), (276, 180), (300, 176)], d, 9, amp=0.3)
    if ice:
        for (x, y) in ((110, 120), (170, 108), (250, 90), (90, 190), (200, 200)):
            pen.line([(x - 8, y), (x + 8, y)], (255, 255, 255), 3, amp=0.1)
            pen.line([(x, y - 8), (x, y + 8)], (255, 255, 255), 3, amp=0.1)
def fset(**kw):
    return [make_sprite(360, 280, lambda p: frog(p, **kw), seed=s) for s in (1, 2, 3)]
F_ICE = fset(ice=True, eye='white')
F_ICE_O = fset(ice=True)
F_OK, F_BLINK, F_HOP = fset(), fset(eye='shut'), fset(pose='hop')

def cell_spr(pen, gold=False):      # canvas 300x300
    pen.ell(150, 150, 128, 120, fill=(255, 214, 120) if gold else CELL, w=6, amp=1.0)
    pen.ell(160, 140, 46, 40, fill=(214, 150, 60) if gold else CELL_D, w=4, amp=0.5)
    for (x, y) in ((80, 200), (210, 220), (90, 100)):
        pen.ell(x, y, 12, 8, fill=(240, 170, 90) if gold else (236, 170, 186), w=2, amp=0.3)
CELL_S = [make_sprite(300, 300, cell_spr, seed=s) for s in (1, 2, 3)]
CELL_G = [make_sprite(300, 300, lambda p: cell_spr(p, True), seed=s) for s in (1, 2, 3)]

def crystal(pen):                   # canvas 200x200, a spiky ice crystal
    pts = []
    for i in range(12):
        a = math.pi / 6 * i
        r = 92 if i % 2 == 0 else 34
        pts.append((100 + r * math.cos(a), 100 + r * math.sin(a)))
    pen.poly(pts, (214, 238, 255), w=5, amp=0.4)
    for i in range(6):
        a = math.pi / 3 * i
        pen.line([(100, 100), (100 + 70 * math.cos(a), 100 + 70 * math.sin(a))], (255, 255, 255), 3, amp=0.2)
CRYS = [make_sprite(200, 200, crystal, seed=s) for s in (1, 2, 3)]

def liver_spr(pen):                 # canvas 380x260, a cute cartoon liver
    pen.poly([(30, 120), (90, 40), (240, 30), (350, 70), (340, 140), (220, 220), (80, 220)], LIVER, w=6, amp=1.0)
    pen.line([(210, 50), (190, 200)], (120, 44, 44), 5, amp=0.5)
    pen.dot(140, 120, 11, OUT); pen.dot(260, 112, 11, OUT)
    pen.dot(144, 116, 4, (255, 255, 255)); pen.dot(264, 108, 4, (255, 255, 255))
    pen.line([(180, 150), (200, 162), (220, 150)], OUT, 5, amp=0.2)
LIVER_S = [make_sprite(380, 260, liver_spr, seed=s) for s in (1, 2, 3)]

def heart_pts(cx, cy, s):
    pts = []
    for i in range(40):
        t = i / 40 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s, cy - y * s))
    return pts
def heart_spr(pen):                 # canvas 220x220
    pen.poly(heart_pts(110, 104, 5.6), HEART, w=6, amp=0.5)
    pen.ell(80, 80, 18, 12, rot=-30, fill=(255, 140, 150), outline=None, amp=0.2)
HEART_S = [make_sprite(220, 220, heart_spr, seed=s) for s in (1, 2, 3)]

FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def snowfall(img, t, n=30, seed=1, ymax=GROUND_Y - 40):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for k in range(n):
        x0, sp, ph = rng.uniform(0, W), rng.uniform(60, 130), rng.uniform(0, ymax)
        y = (ph + sp * t) % ymax
        x = x0 + 18 * math.sin(t * 1.2 + k)
        r = rng.uniform(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(248, 248, 255))

def monitor(img, t, beating, x=820, y=1060, alpha_u=1.0):
    """A little heart monitor: flat line (winter) or beats (spring)."""
    if alpha_u <= 0.02: return
    d = ImageDraw.Draw(img)
    w, h = 210, 120
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 16, fill=(16, 24, 30), outline=OUT, width=6)
    pts = []
    for i in range(61):
        u = i / 60
        px = x - w / 2 + 14 + u * (w - 28)
        py = y + 10
        if beating:
            ph = (u * 2 - t * 1.6) % 1
            if 0.40 < ph < 0.46: py -= 46 * math.sin((ph - 0.40) / 0.06 * math.pi)
            elif 0.46 < ph < 0.50: py += 16 * math.sin((ph - 0.46) / 0.04 * math.pi)
        pts.append((px, py))
    d.line(pts, fill=MONITOR_G, width=5)
    if not beating and (t * 2) % 1 < 0.5:
        d.ellipse([x + w / 2 - 30, y - h / 2 + 12, x + w / 2 - 16, y - h / 2 + 26], fill=(255, 80, 80))

def frost(img, t, cx, cy, r, n=10, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0.3, 1.0) * r
        s = 10 + 10 * (0.5 + 0.5 * math.sin(t * 5 + k * 1.7))
        sparkle(img, cx + rr * math.cos(a), cy + rr * 0.55 * math.sin(a), s, color=(220, 240, 255))

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in (2, 3, 4, 5, 6, 7, 8)] + [DUR]
FX, FY = 620, 890                          # frog spot in the cutaway

def s1(tl, frame, sd):        # FRAME ONE (v2): frozen frog in its leaf pocket under the snow, eyes white, flat line, snow falling
    img = CUT_W.copy()
    paste(img, F_ICE[boil(frame)], FX, FY + 3 * math.sin(tl * 2), 1.3)
    frost(img, tl, FX, FY, 200)
    glow(img, FX, FY, 260, (170, 210, 255), 0.18 + 0.06 * math.sin(tl * 3))
    monitor(img, tl, False, x=840, y=1080)
    snowfall(img, tl)
    return camera(img, lerp(1.22, 1.12, ease(seg(tl, 0, sd))), 600, 860)

def s2(tl, frame, sd):        # WOOD FROG: moonlit snowy spruce forest, the leaf pile glows; zoom toward it
    img = FOREST.copy()
    glow(img, 560, 1080, 200, (255, 220, 150), 0.25 + 0.1 * math.sin(tl * 4))
    paste(img, F_ICE[boil(frame)], 560, 1030, 0.55 * ease_back(seg(tl, 0.2, 0.6)))
    snowfall(img, tl, ymax=1150, seed=4)
    overlay(img, 'WOOD FROG', ease_back(seg(tl, 0.1, 0.4)), y=300)
    ImageDraw.Draw(img).text((540, 420), 'ALASKA + CANADA', font=font(FONT_CAP, int(56 * ease_back(seg(tl, 0.5, 0.8)))),
                             fill=(252, 248, 240), anchor='mm', stroke_width=7, stroke_fill=OUT) if tl > 0.5 else None
    return camera(img, lerp(1.0, 1.18, ease(seg(tl, 0, sd))), 560, 1000)

def s3(tl, frame, sd):        # ICE INSIDE: x-ray frog, ice crystals spread through the belly and under the skin; eyes frost white
    img = XRAY.copy()
    white = tl > sd * 0.55
    paste(img, (F_ICE if white else F_ICE_O)[boil(frame)], 560, 880, 2.3, alpha=0.95)
    u = ease(seg(tl, 0.1, sd * 0.6))
    rng = random.Random(5)
    for k in range(14):
        a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0, 1)
        g = seg(u, k / 16, k / 16 + 0.25)
        if g > 0.02:
            paste(img, CRYS[boil(frame, off=k)], 520 + 180 * rr * math.cos(a), 920 + 100 * rr * math.sin(a), 0.45 * g, rot=tl * 30 + k * 20)
    if white:
        sparkle(img, 590, 700, 40 * (1 - seg(tl, sd * 0.55, sd * 0.55 + 0.5)), color=(255, 255, 255))
    overlay(img, 'ICE INSIDE', ease_back(seg(tl, 0.15, 0.45)), y=300)
    return img

def s4(tl, frame, sd):        # BUT: one round cell; a spiky ice crystal creeps toward it; red warning flash
    img = CELLBG.copy()
    tremble = 6 * math.sin(tl * 40) * seg(tl, 0.6, 1.0)
    paste(img, CELL_S[boil(frame)], 600 + tremble, 900, 2.0)
    u = ease_out(seg(tl, 0.0, sd * 0.8))
    paste(img, CRYS[boil(frame)], lerp(-120, 300, u), 900, 1.2, rot=tl * 60)
    if tl > 0.7 and (tl * 4) % 1 < 0.5:
        glow(img, 540, 900, 560, (255, 40, 40), 0.35)
    overlay(img, 'NOT THE CELLS', ease_back(seg(tl, 0.1, 0.4)), y=300, size=104)
    return shake(img, 6 * seg(tl, 0.7, 1.0), frame)

CELL_SPOTS = [(420, 640), (660, 600), (900, 720), (560, 860), (800, 960), (960, 1060)]
def s5(tl, frame, sd):        # SUGAR SHIELD: a cartoon liver pumps golden sugar into every cell; ice bounces off
    img = CELLBG_W.copy()
    for k, (x, y) in enumerate(CELL_SPOTS):
        g = seg(tl, 0.4 + k * 0.22, 0.7 + k * 0.22)
        paste(img, (CELL_G if g > 0.5 else CELL_S)[boil(frame, off=k)], x, y, 0.85 + 0.06 * math.sin(tl * 4 + k))
        if 0.3 < g < 0.9:
            sparkle(img, x + 60, y - 60, 30, color=(255, 230, 140))
    pump = 1 + 0.07 * math.sin(tl * 9)
    paste(img, LIVER_S[boil(frame)], 230, 930, 0.8 * pump)
    for k in range(18):                                                                        # sugar bubbles streaming out
        u = (tl * 0.7 + k / 18) % 1
        tx, ty = CELL_SPOTS[k % len(CELL_SPOTS)]
        x, y = lerp(280, tx, u), lerp(900, ty, u) - 80 * math.sin(math.pi * u)
        ImageDraw.Draw(img).ellipse([x - 13, y - 13, x + 13, y + 13], fill=SUGAR, outline=OUT, width=3)
    b = seg(tl, sd * 0.55, sd)                                                                 # an ice crystal bounces off a gold cell
    if b > 0:
        bx = lerp(1150, 940, ease_out(seg(b, 0, 0.4))) + 260 * ease_in(seg(b, 0.4, 1))
        by = 820 - 300 * ease_out(seg(b, 0.4, 1))
        paste(img, CRYS[boil(frame)], bx, by, 0.6, rot=tl * 200)
    overlay(img, 'SUGAR SHIELD', ease_back(seg(tl, 0.15, 0.45)), y=300)
    return img

def s6(tl, frame, sd):        # INSIDE OUT: spring sun on the cutaway; the frog thaws from its middle outward
    img = CUT_S.copy()
    u = ease(seg(tl, 0.1, sd))
    paste(img, F_OK[boil(frame)], FX, FY, 1.3)
    paste(img, F_ICE_O[boil(frame)], FX, FY, 1.3, alpha=1 - u)
    glow(img, FX, FY + 20, 80 + 260 * u, (255, 200, 120), 0.4 * (1 - u * 0.5))
    d = ImageDraw.Draw(img)
    for k in range(8):                                                                         # meltwater drips through the soil
        y = (GROUND_Y + 30 + ((tl * 260 + k * 70) % 220))
        x = 180 + k * 110
        d.ellipse([x - 7, y - 10, x + 7, y + 10], fill=(140, 200, 255), outline=OUT, width=2)
    overlay(img, 'INSIDE OUT', ease_back(seg(tl, 0.15, 0.45)), y=300)
    return camera(img, lerp(1.12, 1.2, ease(seg(tl, 0, sd))), 600, 860)

def s7(tl, frame, sd):        # HEART FIRST: a glowing heart thumps inside the frog; monitor beats; blink; it hops off
    img = CUT_S.copy()
    hop = seg(tl, sd - 1.0, sd)
    if hop <= 0:
        blink = sd - 1.6 < tl < sd - 1.35
        paste(img, (F_BLINK if blink else F_OK)[boil(frame)], FX, FY, 1.3)
        beat = 1 + 0.18 * max(0, math.sin(tl * 2 * math.pi * 1.3)) ** 6
        glow(img, FX - 10, FY + 10, 120 * beat, (255, 80, 100), 0.45)
        paste(img, HEART_S[boil(frame)], FX - 10, FY + 10, 0.42 * beat * ease_back(seg(tl, 0.0, 0.3)))
    else:
        x = FX + 520 * ease_in(hop)
        y = FY - 260 * math.sin(math.pi * min(1, hop * 1.4))
        paste(img, F_HOP[boil(frame)], x, y, 1.3, rot=10)
    monitor(img, tl, True, x=240, y=1080)
    overlay(img, 'HEART FIRST', ease_back(seg(tl, 0.15, 0.45)), y=300)
    return img

def s8(tl, frame, sd):        # PAYOFF + Fuzz reacts: spring pond, frog on a lily pad, a "?" over its glowing heart
    img = POND.copy()
    land = ease_back(seg(tl, 0.0, 0.4))
    fy = lerp(700, 1050, land)
    paste(img, F_OK[boil(frame)], 400, fy, 0.95)
    if tl > 0.4:
        beat = 1 + 0.15 * max(0, math.sin(tl * 2 * math.pi * 1.3)) ** 6
        glow(img, 392, 1055, 60 * beat, (255, 80, 100), 0.5)
        q = ease_back(seg(tl, 0.5, 0.9))
        ImageDraw.Draw(img).text((400, 860 - 10 * math.sin(tl * 3)), '?', font=font(FONT_CAP, int(170 * q)), fill=HL,
                                 anchor='mm', stroke_width=10, stroke_fill=OUT) if q > 0.02 else None
    shock = tl < 1.0
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], 900, 850 - abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.0, 1.4), 0.95)
    for k in range(4):
        u = ((tl * 0.6 + k / 4) % 1)
        d = ImageDraw.Draw(img)
        r = 20 + 120 * u
        d.ellipse([600 + (k - 1.5) * 120 - r, 1110 - r * 0.3, 600 + (k - 1.5) * 120 + r, 1110 + r * 0.3], outline=(220, 240, 255), width=3)
    overlay(img, 'STILL A MYSTERY', ease_back(seg(tl, 0.25, 0.55)), y=300, size=104)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0, sd))), 540, 960)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7, s8])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.12, 0), (A.tick(1400, 0.06), 0.4, 0.25, 0.4), (A.tick(1400, 0.06), 1.4, 0.25, 0.4),
           (A.sparkles(), 0.2, 0.15, -0.2), (A.tick(1400, 0.06), 2.4, 0.25, 0.4)]
    sfx += [(A.wind(2.0), B[1], 0.1, 0), (A.chime(659.3), B[1] + 0.5, 0.25, 0)]
    sfx += [(A.scribble(), B[2] + 0.2, 0.2, 0), (A.sparkles(), B[2] + (B[3] - B[2]) * 0.55, 0.25, 0.2)]
    sfx += [(A.whoosh(0.5), B[3] + 0.05, 0.3, -0.3), (A.thud(), B[3] + 0.8, 0.4, 0)]
    sfx += [(A.slurp(), B[4] + 0.3, 0.3, -0.3), (A.pop(), B[4] + 0.7, 0.25, 0.2), (A.pop(), B[4] + 1.1, 0.25, -0.2),
            (A.pop(), B[4] + 1.5, 0.25, 0.3), (A.boing(), B[4] + (B[5] - B[4]) * 0.75, 0.25, 0.3)]
    sfx += [(A.splash(), B[5] + 0.3, 0.2, 0), (A.sparkles(), B[5] + 0.8, 0.2, 0)]
    for k in range(3):
        sfx += [(A.thud(), B[6] + 0.25 + k / 1.3, 0.35, 0)]
    sfx += [(A.boing(), B[7] - 0.95, 0.35, 0.3)]
    sfx += [(A.splash(), B[7] + 0.3, 0.3, -0.2), (A.sparkles(), B[7] + 0.6, 0.25, 0), (A.chime(1046.5), B[7] + 1.4, 0.3, 0)]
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
