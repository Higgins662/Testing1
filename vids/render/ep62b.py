"""Ep 62 Bird-Planted (Trial Reel hook B of ep62; only line 0 and HOOK differ) · 12 Days of Weird Christmas, Day 6: mistletoe never touches the
ground. It's a hemiparasite that grows out of tree branches and siphons the tree's water and food; its seeds can't
sprout on the ground, so birds plant it: they eat the berries and poop out the seeds, which a sticky coat (viscin)
glues to a branch; some birds wipe the seeds off their beaks.
Sources: Smithsonian NMNH blog "Five Things You Didn't Know About Mistletoe" (Dec 21, 2021); USGS "Not Just for
Kissing: Mistletoe and Birds, Bees, and Other Beasts" (Dec 7, 2015); Smithsonian Magazine (Modern Farmer reprint, 2017)."""
import sys, math, random, json, os
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep62b'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
_gp = os.path.join(HERE, f'{NAME}_gaps.json')
_g = {int(k): max(0.2, v) for k, v in json.load(open(_gp)).items()} if os.path.exists(_gp) else {}
_g[2] = _g.get(2, 0.2) + 0.25                  # a beat before the "but"
lines, durs, starts, DUR = timeline(NAME, first=0.15, gaps=_g, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['MISTLETOE', 'TREETOPS.'], 1: ['HOW'], 2: ['BRANCHES,', 'WATER', 'FOOD.'],
                                                    3: ['BUT', "CAN'T"], 4: ['BIRDS', 'POOPING'], 5: ['STICKY', 'GLUES'],
                                                    6: ['WIPE', 'BEAKS.'], 7: ["BIRD'S", 'BUTT.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "HOW'D IT GET UP?"
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 6, 12)

BARK = (118, 86, 66)
BARK_D = (86, 62, 50)
BARK_L = (150, 116, 90)
LEAF = (112, 162, 74)
LEAF_D = (78, 128, 56)
BERRY = (248, 246, 228)
BIRDC = (150, 116, 84)
BIRD_L = (196, 164, 120)
BELLY = (244, 228, 196)
BEAK = (226, 170, 70)
POOP = (244, 244, 236)
SNOW = (232, 238, 250)
SNOW_S = (190, 202, 228)
WALL = (196, 92, 80)
WOOD = (150, 104, 70)
RIBBON = (214, 52, 60)
WATER = (110, 180, 250)
FOOD = (255, 210, 90)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
BR_Y0, BR_Y1 = 1010, 900          # main branch runs from the left edge (y0) to the right (y1)
def br_y(x):
    return lerp(BR_Y0, BR_Y1, x / W) + 18 * math.sin(x / 170)

def _dusk(branch=True):
    img = bg_canvas([(0, (30, 34, 80)), (0.35, (80, 66, 120)), (0.6, (196, 130, 140)), (0.72, (236, 186, 160)), (1, (210, 214, 238))],
                    glows=[(260, 520, 300, (255, 236, 200), 0.35)])
    def fn(pen):
        rng = random.Random(3)
        for _ in range(40):
            pen.dot(rng.uniform(0, 1080), rng.uniform(80, 640), rng.uniform(1.5, 3.4), (236, 232, 250))
        pen.ell(260, 520, 64, 64, fill=(250, 244, 220), w=5, amp=0.4)                       # moon
        pen.poly([(-40, 1500), (300, 1440), (700, 1480), (1120, 1420), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.4)
        for x, y, s in ((140, 1470, 1.0), (880, 1430, 1.2), (1000, 1450, 0.8)):
            pen.poly([(x, y - 170 * s), (x - 60 * s, y), (x + 60 * s, y)], (40, 62, 76), w=4, amp=0.6)
        if branch:
            top = [(x, br_y(x) - 34 + 10 * (x / W)) for x in range(-40, 1141, 60)]
            bot = [(x, br_y(x) + 40 - 10 * (x / W)) for x in range(1140, -41, -60)]
            pen.poly(top + bot, BARK, w=6, amp=1.0)
            pen.poly([(700, br_y(700) - 20), (820, 700), (900, 600), (930, 610), (860, 720), (760, br_y(760) - 20)], BARK, w=5, amp=0.8)
            for x in range(40, 1080, 140):
                pen.line([(x, br_y(x) - 6), (x + 50, br_y(x + 50) + 4)], BARK_D, 3, amp=0.6)
            for x in range(0, 1080, 90):
                pen.ell(x + 30, br_y(x + 30) - 34, 40, 12, fill=SNOW, w=3, amp=0.6)        # snow on top of the branch
    return make_sprite(W, H, fn, seed=2, base=img)
DUSK = _dusk(True)

def _ground():
    img = bg_canvas([(0, (60, 60, 110)), (0.45, (150, 120, 150)), (0.5, (220, 226, 244)), (1, (200, 210, 236))])
    def fn(pen):
        pen.poly([(-40, 940), (400, 900), (800, 930), (1120, 900), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.4)
        rng = random.Random(8)
        for k in range(8):
            pen.line([(rng.uniform(0, 900), 1080 + k * 100), (rng.uniform(200, 1080), 1090 + k * 100)], SNOW_S, 4, amp=2)
        pen.poly([(820, 940), (860, 300), (940, 300), (980, 930)], BARK, w=6, amp=0.8)        # tree trunk
    return make_sprite(W, H, fn, seed=4, base=img)
GROUND = _ground()

def _cut():                         # cutaway: thick branch cross-section, close up
    img = bg_canvas([(0, (40, 44, 90)), (0.6, (110, 90, 140)), (1, (70, 60, 100))], glows=[(540, 1000, 500, (255, 220, 180), 0.25)])
    def fn(pen):
        pen.poly([(-40, 1020), (1120, 960), (1120, 1380), (-40, 1440)], BARK, w=7, amp=1.0)
        pen.poly([(-40, 1060), (1120, 1000), (1120, 1340), (-40, 1400)], BARK_L, outline=None, amp=0.8)   # pale wood inside
        for k in range(4):
            y = 1110 + k * 70
            pen.line([(-40, y + 20), (1120, y - 40)], (176, 142, 110), 4, amp=1.2)              # wood grain
    return make_sprite(W, H, fn, seed=6, base=img)
CUT = _cut()

def _door():
    img = bg_canvas([(0, (120, 60, 64)), (1, (90, 44, 50))], glows=[(540, 700, 600, (255, 210, 160), 0.35)])
    def fn(pen):
        pen.poly([(180, 380), (900, 380), (900, 1960), (180, 1960)], WOOD, w=7, amp=0.6)       # door frame
        pen.poly([(250, 450), (830, 450), (830, 1960), (250, 1960)], (70, 96, 84), w=6, amp=0.6)   # green door
        for x0, y0 in ((300, 520), (560, 520), (300, 1000), (560, 1000)):
            pen.poly(rrect(x0, y0, x0 + 220, y0 + 380, 18), (84, 114, 100), w=4, amp=0.4)
        pen.ell(780, 1260, 22, 22, fill=(230, 196, 90), w=4, amp=0.3)                          # knob
        pen.poly([(-40, 1700), (1120, 1700), (1120, 1960), (-40, 1960)], (120, 84, 64), w=6, amp=0.6)
        pen.line([(540, 380), (540, 540)], RIBBON, 9, amp=0.3)                                   # ribbon for the sprig
    return make_sprite(W, H, fn, seed=7, base=img)
DOOR = _door()

# ------------------------------------------------------------ sprites
def mist(pen, berries=True):        # canvas 360x320: base at (180, 300), forked stems with paired leaves
    def stem(x0, y0, ang, L, depth):
        a = math.radians(ang)
        x1, y1 = x0 + L * math.cos(a), y0 - L * math.sin(a)
        pen.line([(x0, y0), (x1, y1)], LEAF_D, 9, amp=0.4)
        if depth == 0:
            for s in (-1, 1):
                b = math.radians(ang + s * 32)
                cx, cy = x1 + 38 * math.cos(b), y1 - 38 * math.sin(b)
                pen.ell(cx, cy, 40, 16, rot=-(ang + s * 32), fill=LEAF, w=4, amp=0.5)
            if berries:
                for k in range(3):
                    pen.ell(x1 - 12 + k * 12, y1 + 4 - (k % 2) * 10, 11, 11, fill=BERRY, w=3, amp=0.2)
        else:
            stem(x1, y1, ang + 28, L * 0.8, depth - 1)
            stem(x1, y1, ang - 28, L * 0.8, depth - 1)
    stem(180, 300, 90, 70, 2)
MIST = [make_sprite(360, 320, mist, seed=s) for s in (1, 2, 3)]
MIST_NB = [make_sprite(360, 320, lambda p: mist(p, False), seed=s) for s in (1, 2, 3)]

def sprout(pen):                    # canvas 160x160: tiny two-leaf sprout, base at (80, 150)
    pen.line([(80, 150), (80, 80)], LEAF_D, 8, amp=0.3)
    pen.ell(54, 74, 30, 12, rot=30, fill=LEAF, w=4, amp=0.3)
    pen.ell(106, 74, 30, 12, rot=-30, fill=LEAF, w=4, amp=0.3)
SPROUT = [make_sprite(160, 160, sprout, seed=s) for s in (1, 2, 3)]

def bird(pen, wing='down', beak='shut'):   # canvas 300x240 songbird facing right, body centre (140, 130)
    pen.poly([(60, 130), (8, 104), (12, 160)], BIRDC, w=5, amp=0.5)
    pen.ell(140, 130, 78, 54, fill=BIRDC, w=5)
    pen.ell(150, 150, 54, 32, fill=BELLY, outline=None, amp=0.5)
    for k in range(7):
        pen.dot(120 + (k % 4) * 22, 140 + (k // 4) * 18, 5, (120, 90, 66))                    # speckles
    pen.ell(214, 96, 42, 38, fill=BIRDC, w=5)
    if beak == 'open':
        pen.poly([(248, 88), (290, 76), (252, 98)], BEAK, w=4, amp=0.2)
        pen.poly([(248, 102), (288, 112), (250, 108)], BEAK, w=4, amp=0.2)
    else:
        pen.poly([(248, 88), (292, 98), (248, 108)], BEAK, w=4, amp=0.2)
    pen.dot(226, 88, 8, (250, 250, 250)); pen.dot(228, 88, 4, OUT)
    if wing == 'up':
        pen.poly([(100, 124), (120, 60), (170, 20), (200, 40), (180, 100), (166, 128)], BIRD_L, w=5, amp=0.5)
    else:
        pen.ell(132, 120, 58, 28, rot=-8, fill=BIRD_L, w=5, amp=0.5)
    pen.line([(130, 180), (124, 214)], BEAK, 4, amp=0.2); pen.line([(156, 180), (160, 214)], BEAK, 4, amp=0.2)
def bset(**kw):
    return [make_sprite(300, 240, lambda p: bird(p, **kw), seed=s) for s in (1, 2, 3)]
B_DOWN, B_UP, B_OPEN = bset(), bset(wing='up'), bset(beak='open')

def poop(pen):                      # canvas 100x80: white splat with a seed inside
    pen.poly([(14, 52), (24, 30), (44, 22), (60, 30), (80, 26), (90, 46), (72, 64), (36, 66)], POOP, w=4, amp=0.8)
    pen.ell(52, 44, 12, 9, fill=(170, 190, 120), w=3, amp=0.2)
POOP_S = [make_sprite(100, 80, poop, seed=s) for s in (1, 2, 3)]

def seed_s(pen, sad=False):         # canvas 120x110: sticky seed with a face
    pen.ell(60, 60, 34, 26, fill=(196, 214, 140), w=4, amp=0.3)
    pen.dot(50, 56, 4, OUT); pen.dot(70, 56, 4, OUT)
    if sad:
        pen.line([(50, 74), (60, 68), (70, 74)], OUT, 3, amp=0.2)
    else:
        pen.line([(50, 68), (60, 74), (70, 68)], OUT, 3, amp=0.2)
SEED = [make_sprite(120, 110, seed_s, seed=s) for s in (1, 2, 3)]
SEED_SAD = [make_sprite(120, 110, lambda p: seed_s(p, True), seed=s) for s in (1, 2, 3)]

def berry(pen):
    pen.ell(30, 30, 20, 20, fill=BERRY, w=4, amp=0.3)
    pen.dot(24, 24, 5, (255, 255, 255))
BERRY_S = [make_sprite(60, 60, berry, seed=s) for s in (1, 2, 3)]

FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def snowfall(img, t, n=36, seed=1):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for k in range(n):
        x0, sp, ph = rng.uniform(0, W), rng.uniform(60, 130), rng.uniform(0, H)
        y = (ph + sp * t) % H
        x = x0 + 18 * math.sin(t * 1.2 + k)
        r = rng.uniform(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(248, 248, 255))

def bird_on(img, frame, x, y, s=1.0, sprites=None, rot=0):
    paste(img, (sprites or B_DOWN)[boil(frame)], x, y - 100 * s, s, rot=rot)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12] + [starts[i] - 0.12 for i in range(3, 8)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (v2): the payoff already moving: a bird on a snowy branch drops a poop-wrapped
    img = DUSK.copy()          # seed beside a big mistletoe clump; the splat lands and a sprout pops up from the bark
    paste(img, MIST[boil(frame)], 300, br_y(300) - 150, 1.25, rot=-4)
    bx = 660
    bird_on(img, frame, bx, br_y(bx) - 20, 1.0, sprites=B_DOWN, rot=-3 + 2 * math.sin(tl * 3))
    cyc = (tl % 2.2) / 2.2                                     # repeat the drop every 2.2s
    px = bx - 120
    if cyc < 0.35:
        u = cyc / 0.35
        paste(img, POOP_S[boil(frame)], px, lerp(br_y(bx) - 90, br_y(px) - 30, ease_in(u)), 1.1)
    else:
        paste(img, POOP_S[boil(frame)], px, br_y(px) - 30, 1.2, rot=-8)
        g = ease_back(seg(cyc, 0.45, 0.8))
        if g > 0.02:
            paste(img, SPROUT[boil(frame)], px + 10, br_y(px) - 40 - 90 * g, 1.4 * g)
    snowfall(img, tl)
    return camera(img, lerp(1.5, 1.32, ease(seg(tl, 0, sd))), 470, 900)

def s2(tl, frame, sd):        # SIPS THE TREE: cutaway, the mistletoe's root wedge goes into the branch; water and food flow up
    img = CUT.copy()
    paste(img, MIST_NB[boil(frame)], 540, 760, 2.0)
    d = ImageDraw.Draw(img)
    g = ease_out(seg(tl, 0.1, 0.8))
    wedge = [(470, 1018), (610, 1012), (560, 1018 + 230 * g), (520, 1020 + 230 * g)]
    d.polygon(wedge, fill=LEAF_D, outline=OUT)
    for k in range(10):                                         # drops travel along the wood, then up into the plant
        f = (tl * 0.7 + k / 10) % 1
        col = WATER if k % 2 else FOOD
        if f < 0.6:
            x = lerp(80 if k % 3 else 1000, 540, f / 0.6); y = 1200 + 40 * math.sin(k)
        else:
            x = 540; y = lerp(1180, 860, (f - 0.6) / 0.4)
        r = 15
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUT, width=3)
    overlay(img, 'SIPS THE TREE', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s3(tl, frame, sd):        # BUT: a berry drops onto the snowy ground; the seed sits there, a red X, nothing grows
    img = GROUND.copy()
    u = seg(tl, 0.0, 0.6)
    y = lerp(500, 1180, ease_in(u))
    paste(img, (SEED_SAD if u >= 1 else BERRY_S if u < 0.98 else SEED)[boil(frame)], 520, y, 3.2 if u >= 1 else 2.4)
    if u >= 1:
        for k in range(5):
            puff_u = seg(tl, 0.6, 1.2)
            sparkle(img, 520 + 80 * math.cos(k * 1.3), 1180 + 40 * math.sin(k * 1.3), 16 * (1 - puff_u), color=(255, 255, 255))
    x = ease_back(seg(tl, 0.75, 1.05))
    if x > 0.02:
        d = ImageDraw.Draw(img)
        L = 130 * x
        for s in (-1, 1):
            d.line([(520 - L, 1180 - s * L), (520 + L, 1180 + s * L)], fill=OUT, width=34)
            d.line([(520 - L, 1180 - s * L), (520 + L, 1180 + s * L)], fill=(226, 64, 52), width=22)
    overlay(img, "NO GROUND", ease_back(seg(tl, 0.15, 0.45)))
    snowfall(img, tl, 20, 4)
    return img

def s4(tl, frame, sd):        # BIRD POOP: the bird gulps a berry, flies right, and a poop with a seed drops onto a branch
    img = DUSK.copy()
    paste(img, MIST[boil(frame)], 220, br_y(220) - 150, 1.1)
    t_eat, t_fly = 0.15, 0.7
    if tl < t_fly:
        bx = 330
        open_ = int(tl * 6) % 2 == 0 and tl > t_eat
        bird_on(img, frame, bx, br_y(bx) - 20, 1.0, sprites=B_OPEN if open_ else B_DOWN)
        if tl < t_eat + 0.3:
            paste(img, BERRY_S[boil(frame)], lerp(250, 420, seg(tl, t_eat, t_eat + 0.3)), br_y(300) - 220, 0.9)
    else:
        u = seg(tl, t_fly, sd - 0.2)
        bx = lerp(330, 900, ease(u)); by = br_y(330) - 140 - 160 * math.sin(math.pi * u)
        paste(img, (B_UP if (frame // 3) % 2 else B_DOWN)[boil(frame)], bx, by, 1.0)
        pu = seg(tl, t_fly + 0.45, t_fly + 0.95)
        if pu > 0:
            px = 700
            py = lerp(br_y(330) - 160, br_y(px) - 30, ease_in(pu))
            paste(img, POOP_S[boil(frame)], px, py, 1.0)
    overlay(img, 'BIRD POOP', ease_back(seg(tl, 0.2, 0.5)), size=116)
    snowfall(img, tl, 24, 2)
    return img

def s5(tl, frame, sd):        # STICKY GOO: close-up, the seed stuck to the bark with stretchy strands; it sprouts
    img = CUT.copy()
    d = ImageDraw.Draw(img)
    cx, cy = 540, 960
    for k in range(5):                                           # stretchy goo strands
        stretch = 30 + 26 * math.sin(tl * 3 + k)
        x0 = cx - 70 + k * 35
        d.line([(x0, cy + 20), (x0 + 8 * math.sin(k), cy + 50 + stretch)], fill=(220, 236, 170), width=8)
    paste(img, SEED[boil(frame)], cx, cy, 2.6)
    g = ease_back(seg(tl, sd * 0.45, sd * 0.85))
    if g > 0.02:
        paste(img, SPROUT[boil(frame)], cx + 20, cy - 60 - 120 * g, 2.0 * g)
    overlay(img, 'STICKY GOO', ease_back(seg(tl, 0.2, 0.5)), size=116)
    return img

def s6(tl, frame, sd):        # BEAK WIPE: the bird scrubs its beak left-right on a branch; a seed stays stuck there
    img = DUSK.copy()
    bx = 520
    wipe = math.sin(tl * 12) * seg(tl, 0.2, 1.4) * (1 - seg(tl, 1.4, 1.6))
    paste(img, B_DOWN[boil(frame)], bx + 22 * wipe, br_y(bx) - 120, 1.25, rot=-22 + 8 * wipe)
    st = seg(tl, 0.7, 0.9)
    if st > 0:
        paste(img, SEED[boil(frame)], bx + 170, br_y(bx + 170) - 36, 0.9 * ease_back(st))
    overlay(img, 'BEAK WIPE', ease_back(seg(tl, 0.2, 0.5)), size=116)
    snowfall(img, tl, 24, 3)
    return camera(img, 1.25, 600, 900)

def s7(tl, frame, sd):        # PAYOFF + Fuzz reacts: mistletoe hanging over a door; a bird lands on the frame; the Fuzz gasps
    img = DOOR.copy()
    paste(img, MIST[boil(frame)], 540, 610 + 6 * math.sin(tl * 1.5), 1.2, rot=180 + 4 * math.sin(tl * 1.2))
    u = seg(tl, 0.3, 1.1)
    bx = lerp(1200, 780, ease_out(u)); by = lerp(160, 290, ease_out(u))
    paste(img, (B_DOWN if u >= 1 else (B_UP if (frame // 3) % 2 else B_DOWN))[boil(frame)], bx, by, 0.8, flip=True)
    shock = tl < 1.6
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], 860, 1200 - abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.6, 2.0), 1.0)
    overlay(img, 'BIRD-PLANTED', ease_back(seg(tl, 0.25, 0.55)), y=200, size=110)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0, sd))), 540, 1000)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.12, 0), (A.flutter(), 0.1, 0.25, 0.3)]
    for k in range(3):                                           # the repeating drop: plop + sprout pop
        t0 = k * 2.2
        if t0 < B[1]:
            sfx += [(A.pop(), t0 + 0.77, 0.4, -0.1), (A.sparkles(), t0 + 1.0, 0.2, 0)]
    sfx += [(A.rustle(0.6), B[1] + 0.2, 0.3, 0), (A.slurp(), B[1] + 0.6, 0.35, 0)]
    sfx += [(A.whoosh(0.5), B[2] + 0.05, 0.3, 0), (A.thud(), B[2] + 0.6, 0.4, 0), (A.boing(), B[2] + 0.95, 0.35, 0.2)]
    sfx += [(A.pop(), B[3] + 0.3, 0.35, -0.2), (A.flutter(), B[3] + 0.75, 0.35, 0.3), (A.pop(), B[3] + 1.6, 0.4, 0.2)]
    sfx += [(A.slurp(), B[4] + 0.1, 0.35, 0), (A.pop(), B[4] + (B[5] - B[4]) * 0.5, 0.4, 0), (A.sparkles(), B[4] + (B[5] - B[4]) * 0.6, 0.25, 0)]
    sfx += [(A.scribble(0.9), B[5] + 0.25, 0.35, 0.2), (A.pop(), B[5] + 0.8, 0.35, 0.2)]
    sfx += [(A.flutter(), B[6] + 0.3, 0.35, 0.4), (A.pop(), B[6] + 1.1, 0.3, 0.3), (A.chime(1046.5), B[6] + 1.7, 0.3, 0),
            (A.sparkles(), B[6] + 2.0, 0.25, 0)]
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
