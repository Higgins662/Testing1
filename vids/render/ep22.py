"""Ep 22 Slime Engineer (standard): a brainless slime mold (Physarum polycephalum) grew a network between oat
flakes placed like the cities around Tokyo that looked remarkably like the real rail system, in about 26 hours
(Tero et al., Science 2010)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep22'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.2, gaps={0: 0.1, 1: 0.3, 3: 0.26, 5: 0.24, 6: 0.3},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['NO', 'BRAIN'], 1: ['DAY.'], 2: ['OATS'], 3: ['SLIME', 'MOLD'],
                                                    4: ['EVERY', 'OAT,'], 5: ['EFFICIENT'], 6: ['REMARKABLY'],
                                                    7: ['DECADES.'], 8: ['26', 'HOURS.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NO BRAIN. BUILT A RAILWAY.'

SLIME = (250, 214, 48)
SLIME_D = (214, 160, 24)
SLIME_L = (255, 238, 140)
AGAR = (240, 232, 204)
AGAR_D = (220, 208, 176)
GLASS = (210, 230, 240)
WATER = (120, 176, 214)
WATER_D = (92, 146, 190)
OAT = (226, 196, 140)
OAT_D = (190, 156, 100)
NEON = (255, 92, 170)
NEON_C = (90, 230, 255)
RAIL = (255, 255, 255)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ the dish geometry (screen coordinates)
DX, DY, DR = 540, 790, 390          # petri dish centre and radius
HUB = (560, 780)                      # where the slime starts ("Tokyo")
CITIES = [(560, 780), (380, 610), (520, 530), (700, 580), (300, 790), (420, 920), (340, 1010), (720, 730),
          (810, 860), (640, 990), (480, 1070), (260, 660), (800, 670)]

def _in_water(x, y):                  # a generic bay cut into the lower right of the dish
    return (x - 860) ** 2 / 260 ** 2 + (y - 1130) ** 2 / 210 ** 2 < 1

def _mst(pts):
    n = len(pts); used = {0}; edges = []
    while len(used) < n:
        best = None
        for i in used:
            for j in range(n):
                if j in used: continue
                d = math.dist(pts[i], pts[j])
                if best is None or d < best[0]: best = (d, i, j)
        edges.append((best[1], best[2])); used.add(best[2])
    return edges
EDGES = _mst(CITIES) + [(0, 7), (0, 5), (2, 3), (4, 11), (8, 9)]   # a few loops, like a real network
# the "rail map" is the same idea drawn slightly differently, so it lines up "remarkably", not exactly
RAILS = [((CITIES[i][0] + 6, CITIES[i][1] - 5), (CITIES[j][0] - 4, CITIES[j][1] + 6)) for i, j in EDGES if (i + j) % 5]

# ------------------------------------------------------------ backgrounds
def _bench():
    img = bg_canvas([(0, (64, 40, 96)), (0.45, (150, 86, 140)), (0.7, (238, 150, 130)), (1, (60, 46, 84))],
                    glows=[(540, 900, 700, (255, 200, 170), 0.45)])
    def fn(pen):
        pen.poly([(-20, 1250), (1100, 1250), (1100, 1940), (-20, 1940)], (70, 56, 96), w=6, amp=1.5)   # bench
        for k in range(8):                                                                            # neon grid
            y = 1290 + k * k * 12
            pen.line([(-20, y), (1100, y)], (160, 80, 170), 3, amp=0.3)
        for k in range(-6, 7):
            pen.line([(540 + k * 40, 1250), (540 + k * 260, 1940)], (160, 80, 170), 3, amp=0.3)
    return make_sprite(W, H, fn, seed=2, base=img)
BENCH = _bench()

def _dish(img):
    d = ImageDraw.Draw(img)
    d.ellipse([DX - DR - 26, DY - DR - 26, DX + DR + 26, DY + DR + 26], fill=GLASS, outline=OUT, width=7)
    d.ellipse([DX - DR, DY - DR, DX + DR, DY + DR], fill=AGAR, outline=OUT, width=4)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.ellipse([600, 880, 1120, 1300], fill=WATER + (255,))
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).ellipse([DX - DR, DY - DR, DX + DR, DY + DR], fill=255)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', img.size, 0), mask))
    img.alpha_composite(lay)
    for k in range(4):                                                     # little waves in the bay
        x, y = 760 + k * 60, 1010 + k * 25
        d.arc([x - 22, y - 10, x + 22, y + 10], 200, 340, fill=WATER_D, width=4)
    d.arc([DX - DR + 30, DY - DR + 30, DX + DR - 30, DY + DR - 30], 200, 250, fill=(255, 255, 255), width=10)   # glint
    return img
DISH = _dish(BENCH.copy())

def _oat(pen):            # canvas 90x70
    pen.ell(45, 35, 34, 22, rot=-18, fill=OAT, w=4)
    pen.line([(22, 40), (66, 28)], OAT_D, 3, amp=0.6)
OATS = [make_sprite(90, 70, _oat, seed=s) for s in (1, 2, 3)]

def slime_char(pen, hat='hard'):      # canvas 420x380: a veiny yellow blob with eyes
    pen.poly([(40, 330), (60, 220), (120, 140), (210, 110), (300, 140), (360, 220), (380, 330), (300, 350), (210, 340), (120, 352)],
             SLIME, w=6, amp=3)
    rng = random.Random(pen.seed + 9)
    for k in range(9):
        a = rng.uniform(0.2, 2.9); r = rng.uniform(60, 140)
        pen.line([(210, 260), (210 + r * math.cos(a) * 1.2, 260 - r * math.sin(a) * 0.8 + 60)], SLIME_D, 5, amp=1.5)
    pen.ell(160, 210, 30, 36, fill=(255, 255, 250), w=4); pen.ell(260, 210, 30, 36, fill=(255, 255, 250), w=4)
    pen.dot(166, 216, 14, OUT); pen.dot(254, 216, 14, OUT)
    pen.dot(172, 208, 5, (255, 255, 255)); pen.dot(260, 208, 5, (255, 255, 255))
    pen.line([(180, 270), (210, 286), (240, 270)], OUT, 5, amp=0.5)
    if hat == 'hard':
        pen.poly([(130, 130), (150, 70), (210, 50), (270, 70), (290, 130)], (255, 170, 40), w=5)
        pen.poly([(110, 128), (310, 128), (310, 146), (110, 146)], (240, 150, 30), w=5)
        pen.line([(210, 56), (210, 126)], (220, 130, 20), 5)
    elif hat == 'conductor':
        pen.poly([(140, 128), (150, 60), (270, 60), (280, 128)], (60, 70, 130), w=5)
        pen.poly([(120, 124), (300, 124), (310, 150), (110, 150)], (40, 46, 90), w=5)
        pen.poly([(196, 76), (224, 76), (224, 104), (196, 104)], HL, w=3)
SL_HARD = [make_sprite(420, 380, slime_char, seed=s) for s in (1, 2, 3)]
SL_COND = [make_sprite(420, 380, lambda p: slime_char(p, 'conductor'), seed=s) for s in (1, 2, 3)]

def horn(pen):            # canvas 200x120, a tiny brass horn
    pen.poly([(10, 50), (120, 40), (190, 10), (190, 110), (120, 80), (10, 70)], (240, 196, 80), w=4)
    pen.ell(190, 60, 12, 50, fill=(210, 160, 50), w=4)
HORN = make_sprite(200, 120, horn, seed=3)

def tweezers(pen):        # canvas 160x700, tips at the bottom
    pen.poly([(40, 0), (70, 0), (84, 690), (74, 690)], (200, 206, 216), w=4, amp=0.6)
    pen.poly([(120, 0), (90, 0), (86, 690), (96, 690)], (180, 186, 200), w=4, amp=0.6)
TWEEZ = make_sprite(160, 700, tweezers, seed=1)

def calendar(pen):        # canvas 240x260
    pen.poly([(10, 30), (230, 30), (230, 250), (10, 250)], (252, 248, 236), w=5)
    pen.poly([(10, 30), (230, 30), (230, 80), (10, 80)], (226, 80, 90), w=5)
    for x in (60, 180):
        pen.line([(x, 10), (x, 50)], OUT, 8)
    for r in range(3):
        for c in range(4):
            pen.dot(45 + c * 50, 120 + r * 45, 9, (180, 170, 160))
CAL = [make_sprite(240, 260, calendar, seed=s) for s in (1, 2, 3)]

FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ slime drawing helpers
def _dish_mask(size):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).ellipse([DX - DR + 4, DY - DR + 4, DX + DR - 4, DY + DR - 4], fill=255)
    return m
MASK = _dish_mask((W, H))

def tube(d, a, b, w, col, wob=0.0, t=0.0):
    pts = []
    for k in range(9):
        f = k / 8
        nx, ny = -(b[1] - a[1]), b[0] - a[0]
        L = math.hypot(nx, ny) or 1
        off = wob * math.sin(f * math.pi) * math.sin(t * 2 + a[0] * 0.01)
        pts.append((lerp(a[0], b[0], f) + nx / L * off, lerp(a[1], b[1], f) + ny / L * off))
    d.line(pts, fill=col, width=int(w), joint='curve')

def slime_layer(img, spread, prune, t, pulse=True):
    """spread 0..1: the fan grows from HUB to every oat; prune 0..1: the fan pulls back into tubes"""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    R = lerp(20, 470, ease_out(spread))
    fan_a = int(220 * (1 - ease(prune)))
    if fan_a > 0 and spread > 0:
        pts = [(HUB[0] + R * (1 + 0.08 * math.sin(k * 0.9 + t * 3)) * math.cos(2 * math.pi * k / 48),
                HUB[1] + R * (1 + 0.08 * math.sin(k * 0.9 + t * 3)) * math.sin(2 * math.pi * k / 48)) for k in range(48)]
        d.polygon(pts, fill=SLIME_L + (fan_a,))
        rng = random.Random(4)
        for k in range(70):                                             # fine veins in the fan
            a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.3, 1.0) * R
            tube(d, HUB, (HUB[0] + r * math.cos(a), HUB[1] + r * math.sin(a)), 4, SLIME_D + (fan_a,), wob=18, t=t + k)
    # tubes: present during spread (thin) and thicken while pruning
    w = lerp(5, 22, ease(prune))
    th = 0.85 + 0.15 * math.sin(t * 6) if pulse else 1
    for i, j in EDGES:
        a, b = CITIES[i], CITIES[j]
        reach = max(math.dist(HUB, a), math.dist(HUB, b))
        if R < reach * 0.98 and prune <= 0: continue
        if prune <= 0:
            tube(d, a, b, 7, SLIME_D + (255,), wob=10, t=t); continue
        tube(d, a, b, w * th + 8, OUT + (int(255 * ease(seg(prune, 0, 0.5))),), wob=6, t=t)
        tube(d, a, b, w * th, SLIME + (255,), wob=6, t=t)
    d.ellipse([HUB[0] - 40, HUB[1] - 34, HUB[0] + 40, HUB[1] + 34], fill=SLIME + (255,), outline=OUT, width=5)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', img.size, 0), MASK))
    img.alpha_composite(lay)
    return R

def oats(img, frame, n=len(CITIES), lit=None, t=0.0):
    for k, (x, y) in enumerate(CITIES[:n]):
        if lit and lit[k]:
            glow(img, x, y, 60, (255, 240, 150), 0.6)
        paste(img, OATS[boil(frame, off=k)], x, y, 1.0, rot=10 * math.sin(k))

def rails(img, u, t):
    if u <= 0.02: return
    d = ImageDraw.Draw(img)
    for (a, b) in RAILS:
        L = math.dist(a, b); n = max(2, int(L / 26))
        for k in range(0, n, 2):
            f0, f1 = k / n, min(1, (k + 1) / n)
            if f0 > u * 1.2: break
            d.line([(lerp(a[0], b[0], f0), lerp(a[1], b[1], f0)), (lerp(a[0], b[0], f1), lerp(a[1], b[1], f1))],
                   fill=NEON_C, width=7)
    for (x, y) in CITIES:
        r = 13 * u
        d.ellipse([x + 6 - r, y - 5 - r, x + 6 + r, y - 5 + r], fill=RAIL, outline=OUT, width=3)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[7] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a hard-hat slime blob in the dish, its yellow network already pulsing out
    img = DISH.copy()
    oats(img, frame, lit=[True] * len(CITIES))
    slime_layer(img, 1.0, 0.75 + 0.1 * math.sin(tl * 2), tl)
    bob = 12 * math.sin(tl * 3.5)
    paste(img, SL_HARD[boil(frame)], HUB[0], HUB[1] - 60 + bob, 0.95, rot=4 * math.sin(tl * 2.2))
    for k in range(4):                                                    # little train blips along the tubes
        i, j = EDGES[(k * 3 + int(tl * 0.8)) % len(EDGES)]
        f = (tl * 0.7 + k * 0.25) % 1
        x = lerp(CITIES[i][0], CITIES[j][0], f); y = lerp(CITIES[i][1], CITIES[j][1], f)
        glow(img, x, y, 26, (255, 120, 190), 0.8)
    return camera(img, lerp(1.12, 1.0, ease(tl / sd)), 540, 780)

def s2(tl, frame, sd):        # OATS = CITIES, then the slime drops in the middle
    img = DISH.copy()
    per = 0.16
    n = min(len(CITIES), int(tl / per) + 1)
    oats(img, frame, n=n)
    k = min(n - 1, len(CITIES) - 1)
    f = (tl % per) / per if n < len(CITIES) else 1
    if n < len(CITIES) or tl < len(CITIES) * per + 0.3:
        x, y = CITIES[k]
        paste(img, TWEEZ, x + 10, y - 340 - 60 * math.sin(math.pi * f), 1.0, rot=-8)
    t_drop = starts[3] - B[1]
    if tl > t_drop - 0.2:
        u = seg(tl, t_drop - 0.2, t_drop + 0.25)
        y = lerp(200, HUB[1] - 40, ease_in(u))
        if u < 1:
            paste(img, SL_HARD[boil(frame)], HUB[0], y, 0.6)
        else:
            sq = 1 + 0.25 * math.exp(-(tl - t_drop - 0.25) * 6) * math.sin((tl - t_drop) * 30)
            paste(img, SL_HARD[boil(frame)], HUB[0], HUB[1] - 40, 0.6, sx=0.6 * sq, sy=0.6 / sq)
    overlay(img, 'OATS = CITIES', ease_back(seg(tl, 0.3, 0.6)))
    if tl > t_drop + 0.3:
        overlay(img, 'GO, SLIME', ease_back(seg(tl, t_drop + 0.3, t_drop + 0.6)), y=400, size=80)
    return img

def s3(tl, frame, sd):        # EVERY OAT: the golden fan spreads and lights up each oat it reaches
    img = DISH.copy()
    sp = seg(tl, 0, sd * 0.95)
    R = lerp(20, 470, ease_out(sp))
    lit = [math.dist(HUB, c) < R for c in CITIES]
    oats(img, frame, lit=lit)
    slime_layer(img, sp, 0, tl)
    for k, c in enumerate(CITIES):
        dd = R - math.dist(HUB, c)
        if 0 < dd < 40:
            sparkle(img, c[0], c[1] - 30, 26 * math.sin(math.pi * dd / 40))
    overlay(img, 'EVERY OAT', ease_back(seg(tl, 0.3, 0.6)))
    return camera(img, lerp(1.0, 1.06, ease(tl / sd)), 540, 780)

def s4(tl, frame, sd):        # ONLY THE BEST TUBES, then a dashed rail map fades in and lines up
    img = DISH.copy()
    oats(img, frame, lit=[True] * len(CITIES))
    pr = ease(seg(tl, 0.0, 1.6))
    slime_layer(img, 1.0, pr, tl)
    t_map = starts[6] - B[3]
    rails(img, ease(seg(tl, t_map + 0.2, t_map + 1.8)), tl)
    if tl < t_map:
        overlay(img, 'BEST TUBES ONLY', ease_back(seg(tl, 0.3, 0.6)), size=96)
    else:
        overlay(img, "LIKE TOKYO'S RAILS", ease_back(seg(tl, t_map + 0.05, t_map + 0.35)), size=92)
    return img

def s5(tl, frame, sd):        # DECADES vs 26 HOURS: calendars flutter by; the slime in a conductor cap toots; Fuzz rides
    img = BENCH.copy()
    t_sl = starts[8] - B[4]
    d = ImageDraw.Draw(img)
    # left card: engineers, decades of calendar pages flipping
    paste(img, CAL[boil(frame)], 280, 700, 1.1, rot=-4)
    for k in range(6):
        u = (tl * 1.3 + k / 6) % 1
        if tl < t_sl + 0.6:
            paste(img, CAL[boil(frame, off=k)], 280 - 200 * u, 700 - 260 * u, 1.1 * (1 - 0.5 * u), rot=-4 - 70 * u,
                  alpha=1 - u)
    d.text((280, 900), 'DECADES', font=font(FONT_CAP, 74), fill=(252, 240, 214), anchor='mm', stroke_width=8, stroke_fill=OUT)
    # right: the slime conductor, honking, Fuzz on top
    a = ease_back(seg(tl, t_sl - 0.1, t_sl + 0.4))
    hop = abs(math.sin(tl * 4)) * 26 * seg(tl, t_sl, t_sl + 0.3)
    paste(img, SL_COND[boil(frame)], 780, 1000 - hop, 0.9)
    toot = seg(tl, t_sl + 0.5, t_sl + 0.8)
    paste(img, HORN, 620, 1040 - hop, 0.8, rot=10 - 8 * math.sin(math.pi * toot), flip=True)
    if 0 < toot < 1 or tl > END_TAG - B[4]:
        for k in range(3):
            r = 30 + 40 * k + 40 * ((tl * 2) % 1)
            d.arc([520 - r, 1020 - r, 520 + r, 1020 + r], 140, 220, fill=HL, width=6)
    paste(img, (FUZZ_W if tl < t_sl else FUZZ)[boil(frame)], 790, 840 - hop + 6 * math.sin(tl * 5), 0.55)
    if a > 0.02:
        d.text((780, 650), '26 HOURS', font=font(FONT_CAP, int(84 * a)), fill=HL, anchor='mm', stroke_width=9, stroke_fill=OUT)
        sparkle(img, 900, 600, 24 * a)
    overlay(img, 'SLIME WINS', ease_back(seg(tl, t_sl + 0.6, t_sl + 0.9)))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.slurp() if hasattr(A, 'slurp') else A.pop(), 0.05, 0.45, 0), (A.honk(660, 0.12), 1.0, 0.3, 0.3),
           (A.sparkles(6, 0.5), 2.2, 0.25, 0)]
    per = 0.16
    for k in range(len(CITIES)):
        sfx.append((A.tick(1500 + 40 * k, 0.04, 0.5), B[1] + k * per + 0.08, 0.35, -0.3 + 0.05 * k))
    sfx += [(A.whoosh(0.5, False), starts[3] - 0.2, 0.5, 0), (A.splash() if hasattr(A, 'splash') else A.thud(), starts[3] + 0.1, 0.45, 0)]
    sfx += [(A.rustle(1.2), B[2] + 0.1, 0.45, 0), (A.sparkles(8, 0.8), B[2] + 0.6, 0.35, 0.2)]
    sfx += [(A.whoosh(0.6), B[3] + 0.1, 0.4, 0), (A.chime(784), starts[6] + 0.4, 0.35, 0), (A.whistle() if hasattr(A, 'whistle') else A.chime(988), starts[6] + 1.2, 0.35, 0.3)]
    sfx += [(A.flutter() if hasattr(A, 'flutter') else A.rustle(0.8), B[4] + 0.1, 0.4, -0.4),
            (A.honk(520, 0.25), starts[8] + 0.5, 0.5, -0.2), (A.pop(), starts[8] + 1.0, 0.45, 0.3),
            (A.pop(), END_TAG, 0.6, 0), (A.chime(1318.5), END_TAG + 0.05, 0.35, 0)]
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
