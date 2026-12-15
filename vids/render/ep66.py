"""Ep 66 All-Girl Team (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 9: reindeer are the only deer
whose females normally grow antlers. Big males usually drop theirs before Christmas and females keep theirs until
spring, so antlers on Christmas Eve probably mean a girl. Shed antlers on the calving grounds get gnawed by the herd.
Sources: Smithsonian magazine (Kuta, Feb 27 2026, on Gaetano & Miller, Ecology and Evolution 2026); Snopes quoting
Alaska Dept. of Fish and Game and the UAF Reindeer Research Program; Texas A&M-Kingsville CKWRI (DeYoung); Penn State Deer blog."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep66'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['REINDEER', 'ALL', 'GIRLS.'], 1: ['CLUE'], 2: ['ONLY', 'GIRLS', 'ANTLERS'],
                                                    3: ['BUT', 'DROP', 'BALD', 'SNOWMAN.'], 4: ['KEEP', 'SPRING.'],
                                                    5: ['CHRISTMAS', 'EVE,', 'GIRL.'], 6: ['FALL', 'OFF,', 'CHEWS', 'MINERALS.'],
                                                    7: ['CRUNCHY', 'VITAMINS.']})
def split_chunk(chunks, i, head, at):   # long lines: show the caption in two parts so it never covers the art
    c = chunks[i]; tail = c['text'][len(head):].strip()
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 6, 'And when those antlers finally fall off,', 1.85)
CHUNKS = split_chunk(CHUNKS, 3, 'But the big males usually drop theirs before Christmas.', 2.6)
CHUNKS = split_chunk(CHUNKS, 2, 'Reindeer are the only deer', 1.25)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'ALL GIRLS?!'
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 9, 12)

FUR = (150, 112, 84); FUR_D = (112, 80, 60); RUFF = (232, 220, 200)
BULL = (118, 86, 66); BULL_D = (86, 60, 46)
ANT = (226, 196, 150); ANT_D = (186, 152, 108)
SNOW = (240, 246, 253); SPRUCE = (44, 92, 78); SPRUCE_D = (30, 68, 60)
PINK = (255, 120, 170); RED = (206, 50, 58); GOLD = (255, 206, 90)

def overlay(img, text, u, y=290, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ sprites
def antler(pen, x, y, s=1.0, d=1, col=ANT):
    """One branching antler rooted at (x, y), sweeping back (d=1: the deer faces right), then up and forward."""
    P = lambda pts: [(x + d * px * s, y + py * s) for px, py in pts]
    beams = [P([(0, 0), (-34, -46), (-44, -104), (-22, -160), (18, -196)]),          # main beam
             P([(-14, -20), (22, -44), (52, -42)]), P([(-42, -84), (-78, -108), (-84, -138)]),
             P([(-38, -124), (2, -128), (24, -146)]), P([(-24, -158), (-46, -186), (-44, -214)])]
    for b in beams: pen.line(b, OUT, 25 * s ** 0.6, amp=0.3)
    for b in beams: pen.line(b, col, 14 * s ** 0.6, amp=0.3)

def deer(pen, ant=1.0, bull=False, step=0.0, lash=True, head='up', eye='open', collar=True, col=None, muzzle=True, ears=1.0, gallop=False, chew=0):
    """Reindeer facing right. Canvas 600x680; hooves at y ~650."""
    c, dk = (BULL, BULL_D) if bull else (FUR, FUR_D)
    if col: c, dk = col
    hx, hy = {'up': (430, 262), 'down': (500, 560), 'low': (490, 430)}[head]
    def leg(x, ph, far):
        cc = dk if far else c
        if gallop:
            dx = 92 * math.sin(ph)
            k = (x + dx * 0.55, 560); f = (x + dx * 1.35 - 8, 610 - 26 * abs(math.cos(ph)))
        else:
            dx = 34 * math.sin(step + ph) if step else 0
            k = (x + dx * 0.4, 556); f = (x + dx, 640)
        for col_, w in ((OUT, 42), (cc, 31)): pen.line([(x, 470), k, f], col_, w, amp=0.3)
        pen.ell(f[0] + 5, f[1] + 4, 22, 13, fill=(50, 40, 40), w=3, amp=0.2)
    if gallop: far, near = ((330, step + 0.5), (160, step + 3.6)), ((364, step), (126, step + 3.1))
    else: far, near = ((330, 1.6), (170, 4.7)), ((362, 0), (130, 3.1))
    for x, p in far: leg(x, p, True)
    pen.ell(94, 396, 24, 32, rot=24, fill=RUFF, w=4, amp=0.4)                                 # tail
    pen.ell(244, 430, 162, 88, rot=-3, fill=c, w=6, amp=0.8)                                  # body
    pen.ell(232, 474, 112, 36, fill=RUFF if not col else dk, outline=None, amp=0.5)
    for x, p in near: leg(x, p, False)
    nk = [(322, 372), (hx - 52, hy - 6), (hx + 8, hy + 44), (398, 478), (340, 500)] if head == 'up' else \
         [(330, 356), (hx - 30, hy - 46), (hx - 20, hy + 34), (392, 490), (340, 500)]
    pen.poly(nk, RUFF if not col else c, w=6, amp=0.8)                                         # neck ruff
    if ant and not col:                                                                        # far antler
        antler(pen, hx + 22, hy - 38, 0.92 * ant, col=ANT_D)
    rot = {'up': 14, 'down': 40, 'low': 28}[head]
    pen.ell(hx - 40, hy - 34, 34 * ears, 15 * ears, rot=24, fill=dk, w=4, amp=0.3)             # ear
    pen.ell(hx + 12, hy, 70, 48, rot=rot, fill=c, w=6, amp=0.6)                                # head
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    H = lambda u, v: (hx + 12 + u * ca - v * sa, hy + u * sa + v * ca)
    mx, my = H(58, 6)
    pen.ell(mx, my, 38, 30, rot=rot, fill=RUFF if muzzle and not col else dk, w=5, amp=0.4)    # muzzle
    nx, ny = H(84, -8)
    pen.ell(nx, ny, 14, 11, fill=(44, 32, 36), w=3, amp=0.2)                                   # black nose
    a, b = H(44, 20), H(78, 18 + chew)
    pen.line([a, H(62, 25 + chew), b], OUT, 4, amp=0.2)
    ex, ey = H(8, -10)
    if eye == 'shut':
        pen.line([H(-8, -8), H(8, -2), H(22, -8)], OUT, 6, amp=0.1)
    else:
        pen.ell(ex, ey, 15, 17, fill=(255, 255, 255), w=3, amp=0.2)
        pen.dot(ex + 4, ey + 1, 9, (20, 16, 20)); pen.dot(ex + 7, ey - 4, 3.5, (255, 255, 255))
        if eye == 'sad': pen.line([H(-14, -20), H(20, -36)], OUT, 6, amp=0.1)
    if lash:
        for u, v, u2, v2 in ((-2, -24, -12, -38), (8, -27, 5, -43), (18, -25, 22, -40)):
            pen.line([H(u, v), H(u2, v2)], OUT, 5, amp=0.1)
    if ant and not col:
        antler(pen, hx - 14, hy - 36, 1.08 * ant)
    elif bull:
        pen.ell(hx - 6, hy - 44, 13, 8, fill=ANT, w=4, amp=0.2); pen.ell(hx + 18, hy - 42, 11, 7, fill=ANT, w=4, amp=0.2)
    if collar and head == 'up':
        pen.line([(hx - 78, hy + 62), (hx - 30, hy + 102), (hx - 2, hy + 112)], OUT, 30, amp=0.2)
        pen.line([(hx - 78, hy + 62), (hx - 30, hy + 102), (hx - 2, hy + 112)], RED, 20, amp=0.2)
        pen.ell(hx - 8, hy + 132, 19, 19, fill=GOLD, w=4, amp=0.2)
        pen.line([(hx - 18, hy + 136), (hx + 2, hy + 136)], OUT, 4, amp=0.1)

OY = 120                            # headroom above and below so tall antlers never clip (the sprite centre stays put)
def deer_spr(seed, **kw):
    def fn(p):
        wob, dot = p._wob, p.dot
        p._wob = lambda pts, amp, closed: [(x, y + OY * p.ss) for x, y in wob(pts, amp, closed)]
        p.dot = lambda cx, cy, r_, fill: dot(cx, cy + OY, r_, fill)
        deer(p, **kw)
    return make_sprite(600, 680 + 2 * OY, fn, seed=seed)
def dset(**kw): return [deer_spr(s, **kw) for s in (1, 2, 3)]
RUN = [deer_spr(1 + k % 3, step=k / 8 * 2 * math.pi, gallop=True) for k in range(8)]
WALK = [deer_spr(1 + k % 3, step=0.001 + k / 8 * 2 * math.pi, collar=False) for k in range(8)]
STAND, STAND_B = dset(), dset(eye='shut')
PLAIN, PLAIN_BARE = dset(collar=False), dset(collar=False, ant=0)
BULL_A = dset(bull=True, ant=1.42, lash=False, collar=False)
BULL_0 = dset(bull=True, ant=0, lash=False, collar=False, eye='sad')
EAT = [dset(collar=False, ant=0, head='down', chew=c) for c in (0, 9)]
EAT_A = [dset(collar=False, ant=0, head='down', chew=c, eye='shut') for c in (0, 9)]
DOE = dset(ant=0, collar=False, col=((206, 142, 88), (172, 110, 66)), ears=1.35)                # a plain brown doe
MOOSE = dset(ant=0, collar=False, col=((96, 70, 58), (70, 50, 42)), ears=1.2)
ELK = dset(ant=0, collar=False, col=((184, 150, 112), (110, 76, 58)), ears=1.2)

ANTLER = [make_sprite(280, 300, lambda p: antler(p, 170, 260, 1.1), seed=s) for s in (1, 2, 3)]
ANTLER_B = [make_sprite(360, 380, lambda p: antler(p, 220, 340, 1.5), seed=s) for s in (1, 2, 3)]

def badge(pen):                     # female sign on a pink disc, 160x160
    pen.ell(80, 80, 70, 70, fill=PINK, w=6, amp=0.4)
    for col, w in ((OUT, 22), ((255, 255, 255), 12)):
        pen.ell(80, 62, 25, 25, fill=None, outline=col, w=w, amp=0.2)
        pen.line([(80, 88), (80, 128)], col, w, amp=0.1); pen.line([(62, 108), (98, 108)], col, w, amp=0.1)
BADGE = [make_sprite(160, 160, badge, seed=s) for s in (1, 2, 3)]

def sleigh(pen):                    # empty of people: just a sack of presents. 620x420
    for col, w in ((OUT, 26), (GOLD, 15)):
        pen.line([(60, 350), (470, 350), (560, 330), (590, 270), (560, 230)], col, w, amp=0.4)
        pen.line([(160, 350), (170, 270)], col, w, amp=0.2); pen.line([(400, 350), (390, 270)], col, w, amp=0.2)
    pen.ell(210, 110, 110, 100, fill=(122, 160, 92), w=6, amp=1.0)                             # sack
    pen.ell(220, 24, 34, 24, fill=(98, 134, 74), w=5, amp=0.5)
    pen.poly([(300, 60), (390, 60), (390, 170), (300, 170)], (90, 150, 220), w=5, amp=0.5)      # gifts
    pen.line([(345, 60), (345, 170)], (255, 240, 220), 12, amp=0.2)
    pen.poly([(60, 60), (90, 120), (110, 170), (400, 180), (450, 130), (520, 120), (500, 230), (440, 288), (120, 288), (70, 220)], RED, w=7, amp=0.8)
    pen.line([(104, 236), (430, 240), (480, 180)], GOLD, 9, amp=0.4)
SLEIGH = [make_sprite(620, 420, sleigh, seed=s) for s in (1, 2, 3)]

def snowman(pen):                   # 320x480, bald and cheerful
    pen.ell(160, 360, 120, 106, fill=SNOW, w=6, amp=0.8); pen.ell(160, 216, 90, 80, fill=SNOW, w=6, amp=0.8)
    pen.ell(160, 100, 66, 62, fill=SNOW, w=6, amp=0.6)
    for x in (138, 184): pen.dot(x, 88, 8, OUT)
    pen.poly([(158, 100), (214, 112), (158, 118)], (240, 140, 60), w=4, amp=0.2)
    for i in range(5): pen.dot(132 + i * 13, 130 + 7 * math.sin(i / 4 * math.pi), 4, OUT)
    for y in (200, 236): pen.dot(160, y, 8, OUT)
    pen.line([(78, 206), (22, 150)], (90, 62, 46), 9, amp=0.5); pen.line([(242, 206), (298, 156)], (90, 62, 46), 9, amp=0.5)
SNOWMAN = [make_sprite(320, 480, snowman, seed=s) for s in (1, 2, 3)]

def cal(pen):                       # 260x260 wall calendar page
    pen.poly([(20, 30), (240, 30), (240, 240), (20, 240)], (252, 250, 244), w=6, amp=0.6)
    pen.poly([(20, 30), (240, 30), (240, 86), (20, 86)], RED, w=6, amp=0.4)
    pen.text((130, 59), 'DEC', 46, (255, 255, 255)); pen.text((130, 164), '12', 110, OUT)
CAL = [make_sprite(260, 260, cal, seed=s) for s in (1, 2, 3)]

def jar(pen):                       # 300x400 generic vitamin jar with antler bits, no brand
    pen.poly([(40, 110), (260, 110), (268, 380), (32, 380)], (214, 236, 246), w=7, amp=0.6)
    for (x, y, r) in ((90, 180, -20), (190, 170, 30), (140, 148, 80)):
        for col, w in ((OUT, 24), (ANT, 14)):
            a = math.radians(r); pen.line([(x - 34 * math.cos(a), y - 34 * math.sin(a)), (x + 34 * math.cos(a), y + 34 * math.sin(a))], col, w, amp=0.3)
            pen.line([(x, y), (x + 20 * math.sin(a), y - 26 * math.cos(a))], col, w, amp=0.2)
    pen.poly([(34, 220), (266, 220), (267, 340), (33, 340)], (255, 246, 226), w=6, amp=0.4)
    pen.text((150, 258), 'CRUNCHY', 46, RED); pen.text((150, 306), 'MINERALS', 42, OUT)
    pen.poly([(28, 60), (272, 60), (272, 112), (28, 112)], (90, 160, 130), w=7, amp=0.5)
JAR = [make_sprite(300, 400, jar, seed=s) for s in (1, 2, 3)]

FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def spruce(pen, x, base, h, w0=120, snow=True, dark=False):
    pen.poly([(x - 14, base), (x + 14, base), (x + 12, base - h * 0.3), (x - 12, base - h * 0.3)], (90, 62, 46), w=4, amp=0.4)
    for j in range(4):
        yb, wd = base - h * 0.14 - j * h / 4.8, w0 * (1 - j * 0.2)
        pen.poly([(x - wd, yb), (x, yb - h / 3), (x + wd, yb)], SPRUCE_D if dark else SPRUCE, w=5, amp=0.7)
        if snow: pen.poly([(x - wd * .86, yb - 8), (x, yb - h / 3 + 4), (x + wd * .86, yb - 8), (x + wd * .3, yb - 30), (x, yb - 14), (x - wd * .3, yb - 30)], SNOW, w=3, amp=0.5)

def _sky():
    img = bg_canvas([(0, (18, 22, 66)), (0.6, (66, 62, 130)), (0.9, (150, 110, 160)), (1, (190, 140, 160))], glows=[(700, 700, 560, (255, 240, 200), 0.5)])
    def fn(pen):
        rng = random.Random(3)
        for _ in range(90): pen.dot(rng.uniform(0, 1080), rng.uniform(0, 1250), rng.uniform(1.5, 4), (244, 240, 252))
        pen.ell(700, 700, 300, 300, fill=(255, 246, 214), w=6, amp=0.6)
        for x, y, r in ((600, 620, 44), (800, 800, 60), (820, 590, 28)): pen.ell(x, y, r, r * .9, fill=(242, 228, 190), outline=None)
        for k in range(8):                                                                    # sleeping village below
            x, h = 40 + k * 145, 130 + (k * 53) % 90
            pen.poly([(x - 62, 1920), (x - 62, 1660 - h + 120), (x + 62, 1660 - h + 120), (x + 62, 1920)], (50, 44, 86), w=5)
            pen.poly([(x - 84, 1664 - h + 120), (x, 1560 - h + 120), (x + 84, 1664 - h + 120)], SNOW, w=5)
            pen.poly([(x - 18, 1720 - h + 120), (x + 18, 1720 - h + 120), (x + 18, 1762 - h + 120), (x - 18, 1762 - h + 120)], (255, 214, 120), w=4)
    return make_sprite(W, H, fn, seed=2, base=img)
SKY = _sky()

def cloud(pen):
    for x, y, r in ((90, 90, 60), (170, 64, 70), (260, 86, 64), (330, 104, 44)): pen.ell(x, y, r, r * .7, fill=(120, 112, 170), outline=None)
CLOUD = make_sprite(400, 170, cloud, seed=1)

def _snowfield(dusk=False):
    img = bg_canvas([(0, (120, 170, 220) if not dusk else (80, 80, 150)), (0.5, (214, 230, 244) if not dusk else (240, 180, 170)), (0.56, SNOW), (1, (204, 218, 238))],
                    glows=[(860, 420, 340, (255, 244, 214), 0.5)])
    def fn(pen):
        for k in range(8): spruce(pen, -20 + k * 160, 1010 + (k % 2) * 24, 460 + (k * 71) % 190, dark=k % 2 == 0)
        pen.poly([(-40, 1010), (300, 984), (700, 1014), (1120, 988), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.2)
        for x, y in ((160, 1190), (820, 1150), (520, 1260)): pen.line([(x, y), (x + 60, y - 8), (x + 130, y)], (190, 206, 230), 6)
    return make_sprite(W, H, fn, seed=4, base=img)
FIELD, FIELD_D = _snowfield(), _snowfield(True)

def _spring():
    img = bg_canvas([(0, (110, 190, 240)), (0.5, (208, 236, 244)), (0.54, (146, 180, 96)), (1, (106, 146, 74))], glows=[(220, 340, 360, (255, 244, 180), 0.6)])
    def fn(pen):
        rng = random.Random(8)
        pen.ell(220, 340, 74, 74, fill=(255, 226, 110), w=5, amp=0.4)
        pen.poly([(-40, 1010), (140, 700), (260, 800), (470, 560), (690, 820), (830, 680), (1120, 1010)], (126, 146, 178), w=6)      # mountains
        for x, y, r in ((470, 560, 70), (140, 700, 46), (830, 680, 46)): pen.poly([(x, y), (x + r, y + r * 1.15), (x + r * .3, y + r), (x - r * .2, y + r * 1.3), (x - r * .9, y + r * 1.25)], SNOW, w=4, amp=0.5)
        pen.poly([(-40, 1000), (380, 970), (760, 1004), (1120, 976), (1120, 1960), (-40, 1960)], (150, 184, 98), w=6)
        for _ in range(60):
            x, y = rng.uniform(0, 1080), rng.uniform(1040, 1880)
            pen.line([(x, y), (x + 5, y - 22)], (94, 132, 62), 5, amp=0.2)
            if rng.random() < .5: pen.ell(x + 22, y - 12, 9, 9, fill=rng.choice([(255, 255, 255), (250, 200, 90), (230, 140, 190)]), w=3, amp=0.2)
    return make_sprite(W, H, fn, seed=5, base=img)
SPRING = _spring()

def _roof():
    img = bg_canvas([(0, (14, 18, 56)), (0.7, (56, 56, 120)), (1, (80, 70, 130))], glows=[(540, 660, 620, (255, 240, 200), 0.5)])
    def fn(pen):
        rng = random.Random(6)
        for _ in range(80): pen.dot(rng.uniform(0, 1080), rng.uniform(0, 1100), rng.uniform(1.5, 4), (244, 240, 252))
        pen.ell(560, 700, 350, 350, fill=(255, 246, 214), w=6, amp=0.6)
        pen.poly([(820, 1180), (820, 830), (960, 830), (960, 1180)], (150, 76, 70), w=6)        # chimney
        for j in range(5): pen.line([(822, 880 + j * 56), (958, 880 + j * 56)], (110, 50, 50), 5)
        pen.poly([(800, 838), (806, 790), (976, 790), (982, 838)], SNOW, w=6)
        pen.poly([(-40, 1110), (1120, 1110), (1120, 1960), (-40, 1960)], (92, 60, 70), w=6)      # roof
        for r in range(9):
            for k in range(9): pen.ell(-20 + k * 140 + (70 if r % 2 else 0), 1236 + r * 84, 66, 46, fill=(112, 74, 84), w=4, amp=0.4)
        pen.poly([(-40, 1090), (1120, 1086), (1120, 1180), (980, 1216), (800, 1176), (600, 1222), (380, 1180), (170, 1220), (-40, 1180)], SNOW, w=6)
        for k in range(12):
            pen.ell(20 + k * 96, 1236 + 16 * math.sin(k * 1.3), 15, 19, fill=[(255, 90, 90), GOLD, (110, 210, 130), (110, 170, 255)][k % 4], w=4, amp=0.2)
    return make_sprite(W, H, fn, seed=6, base=img)
ROOF = _roof()

def snowfall(img, t, n=46, seed=1, ymax=1700, wind=0):
    d = ImageDraw.Draw(img); rng = random.Random(seed)
    for k in range(n):
        x0, sp, ph, r = rng.uniform(0, W), rng.uniform(80, 170), rng.uniform(0, ymax), rng.uniform(3, 8)
        y = (ph + sp * t) % ymax; x = (x0 + 20 * math.sin(t * 1.2 + k) - wind * t) % W
        d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 250, 255))

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 8)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE: the antlered team gallops past the moon, girl badges popping over each one
    img = SKY.copy()
    for k in range(4): paste(img, CLOUD, (1300 - (tl * 520 + k * 380) % 1600), 560 + k * 190, 1.0 + 0.2 * (k % 2), alpha=0.8)
    team = [(330, 1010, .60), (560, 900, .74), (830, 770, .90)]
    paste(img, SLEIGH[boil(frame)], 70, 1070 + 10 * math.sin(tl * 5), 0.62, rot=14)
    ImageDraw.Draw(img).line([(190, 1030), (330, 1000), (560, 880), (820, 760)], fill=(120, 60, 50), width=9)
    for k, (x, y, s) in enumerate(team):
        yy = y + 14 * math.sin(tl * 6 + k * 1.3)
        paste(img, RUN[int(tl * 13 + k * 3) % 8], x, yy, s, rot=12)
    for k, (x, y) in enumerate([(390, 690), (640, 560), (955, 520)]):
        u = 1.0 if k == 2 else ease_back(seg(tl, 0.15 + (1 - k) * .28, 0.45 + (1 - k) * .28))
        paste(img, BADGE[boil(frame, off=k)], x, y + 8 * math.sin(tl * 5 + k), 0.8 * u * (1 + .05 * math.sin(tl * 8 + k)))
    snowfall(img, tl, wind=260)
    return camera(img, lerp(1.0, 1.08, ease(seg(tl, 0, sd))), 640, 800)

def s2(tl, frame, sd):        # CLUE: push in on one head; spotlight swings up to the antlers
    img = SKY.copy()
    paste(img, (STAND_B if .5 < tl < .7 else STAND)[boil(frame)], 400, 1130, 1.75)
    u = ease(seg(tl, 0.05, 0.6))
    cx, cy = lerp(640, 560, u), lerp(1000, 640, u)
    mask = Image.new('L', img.size, 130); ImageDraw.Draw(mask).ellipse([cx - 290, cy - 250, cx + 290, cy + 250], fill=0)
    dark = Image.new('RGBA', img.size, (8, 8, 30, 255)); dark.putalpha(mask); img.alpha_composite(dark)
    ImageDraw.Draw(img).ellipse([cx - 290, cy - 250, cx + 290, cy + 250], outline=HL, width=10)
    for k in range(5): sparkle(img, 400 + k * 80, 560 + (k % 2) * 130, 30 * math.sin(math.pi * seg(tl, .55 + k * .07, 1.15 + k * .07)))
    return img

def s3(tl, frame, sd):        # ONLY REINDEER: three bare-headed does of other deer, then the reindeer girl jumps in with antlers
    img = FIELD_D.copy()
    for k, (sp, x) in enumerate(((DOE, 190), (MOOSE, 530), (ELK, 870))):
        u = ease_back(seg(tl, 0.02 + k * .13, 0.32 + k * .13))
        paste(img, sp[boil(frame, off=k)], x, lerp(1100, 760, u), 0.56)
    for k, x in enumerate((215, 555, 895)):
        paste(img, BADGE[boil(frame, off=k)], x - 110, 590, 0.55 * ease_back(seg(tl, .45 + k * .1, .7 + k * .1)))
    u = seg(tl, sd * .42, sd * .42 + .4)
    if u > 0:
        y = lerp(1500, 890, ease_back(u, 1.4)); glow(img, 560, 860, 420, (255, 220, 130), .5 * u)
        paste(img, PLAIN[boil(frame)], 520, y, 0.92)
        paste(img, BADGE[boil(frame)], 800, 820, 0.95 * ease_back(seg(tl, sd * .42 + .3, sd * .42 + .6)))
        for k in range(6): sparkle(img, 470 + k * 55, 690 + (k % 2) * 70, 34 * math.sin(math.pi * seg(tl, sd * .5 + k * .06, sd * .5 + .6 + k * .06)))
    overlay(img, 'ONLY REINDEER', ease_back(seg(tl, sd * .42 + .2, sd * .42 + .5)), size=104)
    return img

T_DROP, T_BALD = 1.15, 2.45
def s4(tl, frame, sd):        # BUT: the big bull's antlers drop off in the snow; next to a snowman he's just as bald
    img = FIELD.copy()
    paste(img, CAL[boil(frame)], 200, 560, 1.0 * ease_back(seg(tl, .1, .4)), rot=-6 + 3 * math.sin(tl * 3))
    m = ease_back(seg(tl, T_BALD - .1, T_BALD + .25))
    if m > 0: paste(img, SNOWMAN[boil(frame)], 880, lerp(1300, 920, m), 1.0)
    bx = lerp(560, 440, ease(seg(tl, T_BALD - .4, T_BALD)))
    if tl < T_DROP:
        w = 4 * math.sin(tl * 30) * seg(tl, .6, T_DROP)
        paste(img, BULL_A[boil(frame)], bx + w, 860, 1.0)
    else:
        paste(img, BULL_0[boil(frame)], bx, 860, 1.0)
        g = seg(tl, T_DROP, T_DROP + .5); f = ease_in(g)
        for j, (x0, r) in enumerate(((565, -70), (640, 80))):
            paste(img, ANTLER_B[boil(frame)], x0 + (190 if j else 30) * g, lerp(590, 1130, f), 0.95, rot=r * g, flip=bool(j))
        if .5 < tl - T_DROP < .9:
            for k in range(8):
                a = math.pi + k / 7 * math.pi; q = (tl - T_DROP - .5) / .4
                ImageDraw.Draw(img).ellipse([690 + 190 * q * math.cos(a) - 12, 1150 + 130 * q * math.sin(a) - 12, 690 + 190 * q * math.cos(a) + 12, 1150 + 130 * q * math.sin(a) + 12], fill=(255, 255, 255), outline=(170, 190, 220), width=3)
        if tl > T_BALD:
            q = (tl - T_BALD) % .9
            sparkle(img, bx + 130, 735, 46 * math.sin(math.pi * seg(q, 0, .6)), color=(255, 255, 255))
            sparkle(img, 880 + 20, 760, 46 * math.sin(math.pi * seg(q, .2, .8)), color=(255, 255, 255))
    snowfall(img, tl, n=34, seed=5)
    overlay(img, 'BOYS DROP THEIRS' if tl < T_BALD else 'BALD', ease_back(seg(tl, .15, .45) if tl < T_BALD else seg(tl, T_BALD, T_BALD + .3)), size=92 if tl < T_BALD else 140)
    return shake(img, 9 * (1 - seg(tl, T_DROP + .45, T_DROP + .75)) if tl > T_DROP + .45 else 0, frame)

def s5(tl, frame, sd):        # KEEP THEIRS: she trots along while winter wipes to spring behind her
    img = FIELD.copy()
    x = int(lerp(W + 60, -60, ease(seg(tl, .35, sd - .15))))
    if x < W:
        x0 = max(0, x); img.paste(SPRING.crop((x0, 0, W, H)), (x0, 0))
        if x > 0: ImageDraw.Draw(img).line([(x, 0), (x, H)], fill=HL, width=12)
    paste(img, WALK[int(tl * 12) % 8], 520 + 20 * math.sin(tl * 2), 900 - 8 * abs(math.sin(tl * 9)), 1.2)
    overlay(img, 'GIRLS KEEP THEIRS', ease_back(seg(tl, .08, .35)), size=88)
    return img

def s6(tl, frame, sd):        # CHRISTMAS EVE: antlers against the moon on a snowy roof; the badge stamps on
    img = ROOF.copy()
    sh = STAND if not (1.0 < tl < 1.15) else STAND_B
    paste(img, SLEIGH[boil(frame)], 80, 1030, 0.62)
    paste(img, sh[boil(frame)], 480, 800 + 4 * math.sin(tl * 3), 1.12)
    u = seg(tl, sd * .62, sd * .62 + .22)
    if u > 0: paste(img, BADGE[boil(frame)], 850, 640, lerp(3.2, 1.5, ease_in(u)), alpha=min(1, u * 2), rot=-10)
    snowfall(img, tl, seed=8)
    overlay(img, 'PROBABLY A GIRL', ease_back(seg(tl, sd * .62, sd * .62 + .3)), size=98)
    return shake(camera(img, lerp(1.0, 1.06, seg(tl, 0, sd)), 560, 760), 8 * (1 - seg(tl, sd * .62 + .2, sd * .62 + .5)) if tl > sd * .62 + .2 else 0, frame)

T_FALL, T_CHEW = 0.85, 1.75
def s7(tl, frame, sd):        # SPRING: her antlers plop off; then the herd (and a calf) crunches them
    img = SPRING.copy()
    if tl < T_CHEW:
        paste(img, (PLAIN if tl < T_FALL else PLAIN_BARE)[boil(frame)], 480, 800, 1.1)
        if tl >= T_FALL:
            g = seg(tl, T_FALL, T_FALL + .45)
            for j, (x0, r) in enumerate(((590, -60), (650, 70))):
                paste(img, ANTLER[boil(frame)], x0 + (150 if j else 30) * g, lerp(575, 1060, ease_in(g)), 1.05, rot=r * g, flip=bool(j))
    else:
        c = tl - T_CHEW; u = ease_back(seg(c, 0, .35))
        ch = int(tl * 7) % 2
        paste(img, EAT_A[ch][boil(frame)], lerp(-300, 270, u), 740, 0.98)
        paste(img, EAT[1 - ch][boil(frame, off=1)], lerp(1400, 830, u), 740, 0.98, flip=True)
        paste(img, EAT[ch][boil(frame, off=2)], lerp(-400, 290, ease_out(seg(c, .2, .7))), 950, 0.5)
        for j, (x, r) in enumerate(((490, -62), (610, 64))):
            paste(img, ANTLER[boil(frame)], x, 1020 + 5 * math.sin(tl * 20 + j), 0.95, rot=r, flip=bool(j))
        rng = random.Random(int(tl * 7)); q = (tl * 7) % 1
        for k in range(9):                                                                    # crunch crumbs
            a = rng.uniform(math.pi * 1.05, math.pi * 1.95); r = 40 + 130 * q
            x, y = 550 + r * 1.3 * math.cos(a), 985 + r * math.sin(a) + 60 * q * q
            ImageDraw.Draw(img).ellipse([x - 9, y - 7, x + 9, y + 7], fill=ANT, outline=OUT, width=3)
        overlay(img, 'ANTLER SNACK', ease_back(seg(c, .25, .55)))
    return img

def s8(tl, frame, sd):        # PAYOFF: the antler jar lands; the Fuzz gasps, then bounces
    img = SPRING.copy()
    u = seg(tl, 0, .28)
    paste(img, EAT_A[int(tl * 6) % 2][boil(frame)], 170, 800, 0.92)
    glow(img, 660, 900, 330, (255, 240, 170), .5)
    paste(img, JAR[boil(frame)], 660, lerp(300, 910, ease_in(u)), 1.1, sy=1 - .12 * math.sin(math.pi * seg(tl, .28, .5)))
    for k in range(5): sparkle(img, 520 + k * 70, 670 + (k % 2) * 50, 32 * math.sin(math.pi * seg(tl, .3 + k * .07, .95 + k * .07)))
    shock = tl < 1.1
    paste(img, (FUZZ_W if shock else FUZZ_H)[boil(frame)], 945, 1010 - abs(math.sin(tl * 4.6)) * 34 * seg(tl, 1.1, 1.4), 0.88)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0, sd))), 560, 960)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7, s8])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    L3, L6 = B[3] - B[2], B[6] - B[5]
    sfx = [(A.whoosh(0.8), 0.0, 0.3, -0.3), (A.pop(), 0.2, 0.3, 0), (A.pop(), 0.5, 0.3, -0.3), (A.wind(2.2), 0.0, 0.1, 0)]
    sfx += [(A.chime(1318.5), k * 0.3, 0.1, 0.3) for k in range(6)]                           # sleigh bells
    sfx += [(A.whoosh(0.4), B[1], 0.25, 0), (A.sparkles(), B[1] + 0.5, 0.25, 0)]
    sfx += [(A.pop(), B[2] + 0.1 + k * 0.13, 0.25, -0.4 + k * 0.4) for k in range(3)]
    sfx += [(A.boing(), B[2] + L3 * .42, 0.3, 0), (A.sparkles(), B[2] + L3 * .5, 0.25, 0)]
    sfx += [(A.rustle(), B[3] + 0.6, 0.25, 0), (A.pop(), B[3] + T_DROP, 0.4, 0), (A.thud(), B[3] + T_DROP + .45, 0.5, 0), (A.boing(), B[3] + T_BALD, 0.3, 0.3),
            (A.chime(1568), B[3] + T_BALD + .3, 0.2, 0)]
    sfx += [(A.whoosh(0.9), B[4] + 0.3, 0.3, 0)]
    sfx += [(A.wind(2.0), B[5], 0.1, 0), (A.stamp(), B[5] + L6 * .62 + .2, 0.5, 0.2), (A.chime(1318.5), B[5] + .3, 0.15, 0)]
    sfx += [(A.pop(), B[6] + T_FALL, 0.35, 0), (A.thud(), B[6] + T_FALL + .42, 0.35, 0)]
    sfx += [(A.tick(500 + 90 * (k % 3), 0.07), B[6] + T_CHEW + .3 + k / 7, 0.32, -0.3 + .3 * (k % 3)) for k in range(int((B[7] - B[6] - T_CHEW - .3) * 7))]
    sfx += [(A.thud(), B[7] + .28, 0.4, 0), (A.sparkles(), B[7] + .4, 0.25, 0), (A.boing(), B[7] + 1.2, 0.25, 0.4)]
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
