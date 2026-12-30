"""Ep 80 Rock Thief (daily run Dec 25, 2026, for Dec 30): penguins steal pebbles, template v2 loop.
Adelie penguins build nests out of pebbles on dry land; a sloping, well-built pile lets snowmelt run away and keeps
the eggs dry (Australian Antarctic Division, Adelie penguin page; AAD "Penguin heaven", 2022: "Eggs are lost if nests
aren't high enough to protect them from snowmelt or rainfall"). Adelies often steal stones from neighbours' nests
(AAD: "Stealing rocks from other penguins, that's a major thing that they do"; Polar Journal, Nov 23, 2021, and
The Antarctic Sun on Morandini's Cape Crozier study): it is more convenient to steal from next door than to walk out of
the colony for a fresh stone, and edge nests are closer to fresh stones.
Guardrails: Adelie penguins (not all penguins); no stones-per-nest or trip numbers; never say rocks are scarce;
"just closer" (the sources' "more convenient"); owners peck and chase thieves, so keep it cartoon, nobody hurt."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont
from pf import *

NAME = 'ep80'
STYLE = 'bossa'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['STEALS', 'ROCKS.', 'NEIGHBORS.'], 1: ['ADÉLIE', 'PEBBLES.'],
                                                    2: ['TALL', 'ABOVE', 'MELTING', 'SNOW.'], 3: ['FRESH', 'ROCKS', 'OUTSIDE'],
                                                    4: ['NEXT', 'DOOR', 'CLOSER.'], 5: ['NEST', 'SMALLER', 'TODAY:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'ROCK THIEF?!'
CORNER_FUZZ = 'shock'
SERIES = None
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None   # follow prompt while the answer line plays

INK = (34, 36, 50)          # penguin black
INK_L = (62, 66, 86)
WHITE = (250, 250, 252)
BEAK = (210, 96, 70)
FEET = (238, 162, 150)
SNOW = (244, 248, 252)
SNOW_D = (206, 220, 236)
GRAVEL = (150, 146, 150)
GRAVEL_D = (118, 114, 122)
PEB = [(160, 158, 166), (128, 126, 138), (188, 184, 186), (142, 132, 126), (110, 112, 124)]
SEA = (70, 120, 168)
WATER = (120, 190, 232)
EGG = (246, 240, 222)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(2, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

def pebble(d, x, y, r, i, outline=5):
    c = PEB[i % len(PEB)]
    d.ellipse([x - r, y - r * 0.78, x + r, y + r * 0.78], fill=c, outline=OUT, width=outline)
    d.ellipse([x - r * 0.5, y - r * 0.52, x - r * 0.05, y - r * 0.22], fill=tuple(min(255, v + 34) for v in c))

def pile_pts(cx, base_y, width, height, n, seed):
    """pebble centres for a solid heap: packed rows, each resting on the one below, drawn back (top) to front (bottom).
    n sets how fine the stones are; radii are returned so neighbours overlap and nothing hangs in the air."""
    rng = random.Random(seed)
    r = max(13.0, min(24.0, math.sqrt(width * height * 0.9 / max(1, n)) * 0.62))
    pts, y, k = [], base_y, 0
    while y > base_y - height + r * 0.4 or k == 0:
        h = (base_y - y) / max(1.0, height)
        half = max(0.0, width / 2 * (1 - h) ** 0.62 - r * 0.5)
        m = max(1, int(round(2 * half / (r * 1.5))) + 1)
        for j in range(m):
            x = cx + (0 if m == 1 else lerp(-half, half, j / (m - 1))) + (r * 0.35 if k % 2 and m > 1 else 0)
            pts.append((x + rng.uniform(-0.18, 0.18) * r, y + rng.uniform(-0.12, 0.12) * r, r * rng.uniform(0.92, 1.12)))
        y -= r * 1.02; k += 1
    pts.sort(key=lambda p: p[1])
    return pts

# ------------------------------------------------------------ the penguin (canvas 440x600, facing right, feet at y = 584)
def penguin(pose):
    def fn(pen):
        pen.poly([(98, 500), (40, 566), (128, 540)], INK, w=5, amp=0.6)                                     # tail
        pen.ell(186, 582, 46, 16, fill=FEET, w=4, amp=0.4); pen.ell(252, 586, 46, 16, fill=FEET, w=4, amp=0.4)
        pen.silhouette([ellpts(200, 376, 136, 200, rot=-6), ellpts(258, 160, 92, 86), ellpts(232, 240, 104, 96)], INK, w=5, amp=0.8)
        pen.ell(248, 404, 98, 168, rot=-8, fill=WHITE, outline=None, amp=0.6)                               # belly
        pen.ell(276, 252, 58, 34, rot=-14, fill=WHITE, outline=None, amp=0.4)
        pen.ell(150, 150, 24, 16, rot=-20, fill=INK_L, outline=None, amp=0.3)                                # head shine
        # beak: dark with a red base
        if pose in ('shock', 'drop'):
            pen.poly([(330, 150), (398, 138), (340, 168)], OUT, w=4, amp=0.3)
            pen.poly([(330, 172), (392, 196), (334, 190)], OUT, w=4, amp=0.3)
            pen.poly([(330, 150), (352, 146), (350, 186), (330, 190)], BEAK, outline=None, amp=0.2)
            pen.ell(352, 176, 14, 9, fill=(170, 60, 70), outline=None, amp=0.2)
        else:
            pen.poly([(328, 150), (400, 168), (330, 186)], OUT, w=4, amp=0.3)
            pen.poly([(328, 152), (352, 158), (352, 180), (328, 184)], BEAK, outline=None, amp=0.2)
        # eye with the white ring
        big = pose == 'shock'
        pen.ell(292, 134, 26 if big else 21, 26 if big else 21, fill=WHITE, w=4, amp=0.3)
        px = {'carry': 282, 'look': 298, 'shock': 294, 'drop': 300, 'proud': 296}[pose]
        if pose == 'proud':
            pen.line([(280, 138), (292, 128), (304, 138)], OUT, 6, amp=0.3)
        else:
            pen.dot(px, 136, 11 if big else 10, OUT)
            pen.dot(px + 3, 132, 3, WHITE)
        if pose == 'carry':                                                                                  # sneaky brow
            pen.line([(268, 104), (310, 114)], OUT, 6, amp=0.3)
        # flipper
        if pose == 'shock':
            pen.silhouette([capsule(172, 250, 70, 150, 26)], INK, w=5, amp=0.5)
        elif pose == 'drop':
            pen.silhouette([capsule(176, 262, 120, 420, 26)], INK, w=5, amp=0.5)
        else:
            pen.silhouette([capsule(176, 262, 104, 440, 26)], INK, w=5, amp=0.5)
        if pose == 'carry':                                                                                  # the stolen pebble
            pen.ell(410, 180, 32, 25, fill=(176, 170, 178), w=6, amp=0.3)
            pen.ell(400, 170, 12, 7, fill=(226, 222, 230), outline=None, amp=0.2)
    return [make_sprite(440, 600, fn, seed=s) for s in (1, 2, 3)]
PG = {p: penguin(p) for p in ('carry', 'look', 'shock', 'drop', 'proud')}

def put_pg(img, frame, pose, x, foot_y, s=1.0, bob=0.0, rot=0.0, flip=False, off=0):
    sy = 1 - 0.05 * bob; sx = 1 + 0.04 * bob
    paste(img, PG[pose][boil(frame, off=off)], x + (-10 if flip else 10) * s, foot_y - 284 * s * sy, s, rot=rot, flip=flip, sx=sx, sy=sy)

# ------------------------------------------------------------ nest sprite (canvas 520x220, base at y = 200)
def nest_fn(pen, n=46, h=110, seed=3):
    rng = random.Random(seed)
    for x, y, r in pile_pts(260, 196, 440, h, n, seed):
        c = PEB[rng.randrange(len(PEB))]
        pen.ell(x, y, r, r * 0.78, fill=c, w=4, amp=0.3)
NEST = [make_sprite(520, 220, nest_fn, seed=s) for s in (1, 2, 3)]
NEST_S = [make_sprite(520, 220, lambda p: nest_fn(p, 40, 90, 8), seed=s) for s in (1, 2, 3)]

def paste_cut(dst, spr, cx, cy, scale, flip, cut_y):
    """paste a sprite centred at (cx, cy), keeping only the rows above cut_y"""
    s_ = spr.transpose(Image.FLIP_LEFT_RIGHT) if flip else spr
    s_ = s_.convert('RGBa').resize((max(1, int(s_.width * scale)), max(1, int(s_.height * scale))), Image.BICUBIC).convert('RGBA')
    x, y = int(round(cx - s_.width / 2)), int(round(cy - s_.height / 2))
    keep = int(cut_y - y)
    if keep <= 0: return
    s_ = s_.crop((0, 0, s_.width, min(s_.height, keep)))
    if x >= dst.width or y >= dst.height or x + s_.width <= 0: return
    dst.alpha_composite(s_, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))

def sitter(img, frame, x, base_y, s, flip, tau, off=0):
    """a penguin lying in its nest: only the part above the pile's rim shows, then the pile goes on top"""
    bob = 4 * s * math.sin(tau * 2 + off)
    cy = base_y + 110 * s - 284 * s + bob
    paste_cut(img, PG['look'][boil(frame, off=off)], x + (-20 if flip else 20) * s, cy, s, flip, base_y - 120 * s)
    paste(img, NEST[boil(frame, off=off)], x, base_y - 100 * s * 1.15, s * 1.15)

# ------------------------------------------------------------ backgrounds
GY = 760                                           # the colony's horizon
def _colony():
    img = bg_canvas([(0, (150, 200, 236)), (0.33, (214, 232, 244)), (0.39, (236, 240, 244)), (0.4, SEA), (1, GRAVEL)],
                    glows=[(820, 260, 380, (255, 244, 214), 0.5)])
    def fn(pen):
        rng = random.Random(4)
        pen.poly([(-40, 760), (120, 560), (240, 620), (380, 520), (520, 640), (-40, 700)], SNOW, w=6, amp=2)          # far ice hills
        pen.poly([(620, 700), (760, 610), (880, 650), (1000, 580), (1120, 640), (1120, 720)], SNOW_D, w=6, amp=2)
        pen.poly([(-40, 760), (1120, 750), (1120, 778), (-40, 790)], SEA, w=5, amp=0.8)
        for k in range(3):                                                                                          # floating ice
            pen.poly([(560 + k * 160, 770), (600 + k * 160, 756), (650 + k * 160, 770)], SNOW, w=4, amp=0.5)
        pen.poly([(-40, 790), (1120, 778), (1120, 1960), (-40, 1960)], GRAVEL, w=6, amp=1.2)
        for _ in range(240):                                                                                        # gravel
            x, y = rng.uniform(-10, 1090), rng.uniform(800, 1900)
            r = rng.uniform(4, 10) * (0.6 + 0.6 * (y - 800) / 1100)
            pen.ell(x, y, r, r * 0.7, fill=rng.choice([GRAVEL_D, (166, 162, 166), (136, 132, 140)]), outline=None, amp=0.3)
        for _ in range(6):                                                                                          # snow patches
            x, y = rng.uniform(0, 1080), rng.uniform(1150, 1750)
            pen.poly([(x - 90, y), (x - 40, y - 16), (x + 30, y - 12), (x + 100, y + 4), (x + 20, y + 16), (x - 60, y + 12)],
                     (226, 232, 240), outline=None, amp=2)
        pen.silhouette([ellpts(150, 960, 170, 120), ellpts(270, 990, 120, 90)], (120, 116, 128), w=6, amp=1.4)       # the boulder
        pen.poly([(10, 900), (80, 850), (180, 840), (290, 880), (350, 940), (250, 910), (130, 905)], SNOW, w=5, amp=1)
    base = make_sprite(W, H, fn, seed=2, base=img)
    return base
COLONY = _colony()

FAR = [(110, 850, 0.34, False), (330, 830, 0.30, True), (560, 845, 0.32, False), (800, 832, 0.30, True), (980, 860, 0.34, False)]
def colony_scene(img, frame, tau):
    for i, (x, y, s, fl) in enumerate(FAR):        # distant neighbours on their nests
        if x < 330 and y > 840: continue
        sitter(img, frame, x, y, s, fl, tau, off=i)
    # the neighbour, facing away (left), on its tall pile
    sitter(img, frame, NBX, NBY, 0.78, True, tau, off=7)
    # the thief tiptoes right with the pebble, glancing back
    step = math.sin(tau * 2 * math.pi / 1.0)
    put_pg(img, frame, 'carry', THX + 14 * math.sin(tau * math.pi), THY - 18 * abs(step), 0.96, bob=0.6 * step,
           rot=4 * step)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for j in range(3):                             # little tiptoe puffs behind its feet
        u = frac(tau * 1.0 + j / 3)
        x, y, q = THX - 90 - 70 * u, THY - 10 - 30 * u, 10 + 16 * u
        d.ellipse([x - q, y - q * 0.7, x + q, y + q * 0.7], fill=(250, 250, 252, int(210 * (1 - u))))
    img.alpha_composite(lay)
NBX, NBY = 400, 1000
THX, THY = 800, 1110

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 6)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the thief tiptoes off with a neighbour's pebble
    img = COLONY.copy()
    colony_scene(img, frame, tl)
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0.2, sd))), 760, 960)

def _beach():
    img = bg_canvas([(0, (156, 206, 238)), (0.45, (226, 238, 246)), (1, (196, 206, 214))], glows=[(540, 820, 560, (255, 246, 220), 0.5)])
    return downsample(img, W, H)
CLOSE = _beach()
NEST_PTS = pile_pts(500, 1060, 540, 290, 80, 11)
NEST_UP = sorted(NEST_PTS, key=lambda p: -p[1])        # laid from the ground up
_g = random.Random(21); GRIT = [(_g.uniform(0, 1080), _g.uniform(1020, 1900), _g.uniform(3, 8)) for _ in range(90)]

def s2(tl, frame, sd):        # PEBBLE NESTS: a penguin drops pebble after pebble and the pile grows
    img = CLOSE.copy()
    d = ImageDraw.Draw(img)
    d.rectangle([-10, 1000, 1090, 1930], fill=GRAVEL); d.line([(-10, 1000), (1090, 1000)], fill=OUT, width=6)
    for gx, gy, gr in GRIT: d.ellipse([gx - gr, gy - gr * 0.6, gx + gr, gy + gr * 0.6], fill=GRAVEL_D)
    n_in = int(lerp(14, len(NEST_UP), ease(seg(tl, 0.0, sd - 0.3))))
    here = NEST_UP[:n_in]
    for i, (x, y, r) in sorted(enumerate(here), key=lambda q: q[1][1]):
        pebble(d, x, y, r * 1.12, i)
    top_y = min(y for x, y, r in here if abs(x - 560) < 60) - 26
    cyc = frac(tl / 0.7)                           # one pebble every 0.7s
    put_pg(img, frame, 'drop' if cyc > 0.45 else 'carry', 860, 1120, 0.9, bob=0.5 * math.sin(tl * 9), flip=True)
    if cyc > 0.45:                                 # the pebble falls from the beak onto the pile
        u = ease_in(seg(cyc, 0.45, 0.9))
        pebble(d, lerp(706, 560, u), lerp(812, top_y, u), 24, 1)
    if cyc > 0.88:
        sparkle(img, 560, top_y, 30 * math.sin(math.pi * seg(cyc, 0.88, 1)))
    tag(img, 400, 700, 'ADÉLIE PENGUIN', col=HL, s=1.0 * ease_back(seg(tl, 0.15, 0.4)))
    overlay(img, 'PEBBLE NESTS', ease_back(seg(tl, 0.05, 0.35)))
    return img

def _melt():
    img = bg_canvas([(0, (150, 200, 236)), (0.5, (230, 240, 248)), (0.52, SNOW), (1, SNOW_D)], glows=[(760, 600, 420, (255, 246, 220), 0.5)])
    return downsample(img, W, H)
MELT = _melt()
LOW_PTS = pile_pts(280, 1040, 360, 50, 20, 5)
TALL_PTS = pile_pts(780, 1040, 400, 250, 60, 6)

def s3(tl, frame, sd):        # HIGH AND DRY: snowmelt rises; the egg on the low pile gets wet, the tall pile's stays dry
    img = MELT.copy()
    d = ImageDraw.Draw(img)
    for i, (x, y, r) in enumerate(LOW_PTS): pebble(d, x, y, r * 1.12, i)
    for i, (x, y, r) in enumerate(TALL_PTS): pebble(d, x, y, r * 1.12, i + 2)
    d.ellipse([235, 918, 325, 1000], fill=EGG, outline=OUT, width=6)                         # low egg
    d.ellipse([735, 698, 825, 790], fill=EGG, outline=OUT, width=6)                          # tall egg
    lvl = lerp(1080, 985, ease(seg(tl, 0.15, 1.3)))
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    top = [(x, lvl + 8 * math.sin(x / 60 + tl * 5)) for x in range(-20, 1110, 30)]
    ld.polygon(top + [(1100, 1960), (-20, 1960)], fill=WATER + (190,))
    ld.line(top, fill=(255, 255, 255, 230), width=7)
    img.alpha_composite(lay)
    if lvl < 1030:                                 # drips sliding off the snow
        for j in range(4):
            u = frac(tl * 1.4 + j / 4)
            sparkle(img, 120 + j * 260, lerp(lvl - 160, lvl, u), 12 * (1 - u), color=(200, 236, 255))
    wet = seg(tl, 0.9, 1.25)
    if wet > 0:
        tag(img, 280, 820, 'BRR!', col=(176, 220, 246), s=ease_back(wet))
        tag(img, 780, 600, 'DRY!', col=HL, s=ease_back(seg(tl, 1.1, 1.4)))
        for j in range(3):
            sparkle(img, 700 + j * 80, 690 + 20 * math.sin(j), 22 * math.sin(math.pi * frac(tl * 1.2 + j / 3)))
    overlay(img, 'HIGH AND DRY', ease_back(seg(tl, 0.05, 0.35)))
    return img

def _wide():
    img = bg_canvas([(0, (150, 200, 236)), (0.36, (220, 236, 246)), (0.37, SEA), (0.44, SEA), (0.45, GRAVEL), (1, GRAVEL_D)],
                    glows=[(860, 860, 380, (255, 246, 220), 0.5)])
    def fn(pen):
        rng = random.Random(12)
        pen.poly([(-40, 710), (160, 560), (320, 640), (460, 590), (600, 700)], SNOW, w=6, amp=2)
        pen.poly([(-40, 860), (1120, 850), (1120, 1960), (-40, 1960)], GRAVEL, w=6, amp=1)
        pen.poly([(760, 850), (1120, 842), (1120, 1130), (900, 1080), (780, 980)], (226, 214, 188), w=6, amp=1.2)  # the open beach, outside the colony
        for x, y, r in pile_pts(960, 1010, 230, 90, 34, 9): pen.ell(x, y, r, r * 0.78, fill=rng.choice(PEB), w=4, amp=0.3)   # heap of fresh pebbles
        for _ in range(26):
            x, y = rng.uniform(850, 1080), rng.uniform(870, 1040)
            pen.ell(x, y, 9, 7, fill=rng.choice(PEB), w=3, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
WIDE = _wide()
SMALL = [(75 + (k % 4) * 135 + (k // 4) % 2 * 50, 960 + (k // 4) * 150) for k in range(12)]

def s4(tl, frame, sd):        # FRESH ROCKS: wide view; a crowded colony on the left, an open pebble beach outside it
    img = WIDE.copy()
    for k, (x, y) in enumerate(SMALL):
        put_pg(img, frame, 'look', x, y - 6, 0.27, bob=0.4 * math.sin(tl * 3 + k), flip=k % 2 == 0, off=k)
        paste(img, NEST_S[boil(frame, off=k)], x, y - 18, 0.27)              # each on its own pebble nest
    d = ImageDraw.Draw(img)
    u = ease(seg(tl, 0.25, 1.2))
    pts = [(lerp(560, 930, v), lerp(900, 915, v) - 230 * math.sin(math.pi * v)) for v in [i / 24 for i in range(int(24 * u) + 1)]]
    for i in range(0, len(pts) - 1, 2):            # a dotted path out of the colony
        d.line([pts[i], pts[i + 1]], fill=OUT, width=14); d.line([pts[i], pts[i + 1]], fill=(255, 255, 255), width=8)
    for j in range(5):
        sparkle(img, 870 + j * 45, 930 + 30 * math.sin(j * 2), 24 * abs(math.sin(tl * 3 + j)))
    tag(img, 900, 1130, 'FRESH ROCKS', col=HL, s=ease_back(seg(tl, 0.8, 1.1)))
    overlay(img, 'OUT THERE!', ease_back(seg(tl, 0.05, 0.35)))
    return camera(img, lerp(1.0, 1.08, ease(seg(tl, 0.0, sd))), 760, 960)

def s5(tl, frame, sd):        # JUST CLOSER: far rocks vs the nest next door; it snatches from next door
    img = COLONY.copy()
    d = ImageDraw.Draw(img)
    for j in range(4):                             # the far beach, way out by the sea
        pebble(d, 930 + j * 26, 812 + (j % 2) * 8, 9, j, outline=3)
    sitter(img, frame, NBX, NBY, 0.78, True, tl, off=7)
    look_far = tl < 0.75
    snatch = seg(tl, 1.0, 1.45)
    x = 790
    pose = 'look' if tl < 1.45 else 'carry'
    put_pg(img, frame, pose, x, THY, 0.96, bob=0.4 * math.sin(tl * 8), flip=not look_far, rot=(-8 * math.sin(math.pi * snatch)))
    if 0 < snatch < 1:                             # the pebble hops from the pile to the beak
        u = ease(snatch)
        pebble(d, lerp(470, 610, u), lerp(860, 720, u) - 60 * math.sin(math.pi * u), 24, 1)
    tag(img, 820, 700, 'WAY OVER THERE', s=0.85 * ease_back(seg(tl, 0.1, 0.35)) * (1 - seg(tl, 0.9, 1.1)))
    tag(img, 400, 700, 'RIGHT HERE!', col=HL, s=1.0 * ease_back(seg(tl, 0.8, 1.05)))
    overlay(img, 'JUST CLOSER', ease_back(seg(tl, 0.05, 0.35)))
    return camera(img, lerp(1.04, 1.0, ease(seg(tl, 0.0, sd))), 640, 960)

FUZZ_S = fuzz_sprites('shock')
def s_last(tl, frame, sd):    # SO IF A NEST LOOKS SMALLER: the Fuzz pops up behind the boulder, gapes, ducks: frame one
    img = COLONY.copy()
    f = ease_back(seg(tl, 0.25, 0.6)) * (1 - ease(seg(tl, sd - 0.75, sd - 0.4)))
    if f > 0.01:                                   # behind the boulder: draw the Fuzz, then put the boulder back over it
        paste(img, FUZZ_S[boil(frame)], 190, lerp(1020, 790, f) - 8 * abs(math.sin(tl * 8)), 0.62)
        img.paste(COLONY.crop((0, 880, 420, 1100)), (0, 880))
    colony_scene(img, frame, tl - sd)
    q = ease_back(seg(tl, 0.5, 0.75)) * (1 - seg(tl, sd - 0.5, sd - 0.3))
    if q > 0.02:
        ImageDraw.Draw(img).text((NBX - 60, NBY - 260), '?', font=font(FONT_CAP, int(130 * q)), fill=HL, anchor='mm', stroke_width=9, stroke_fill=OUT)
    k = lerp(1.06, 1.0, ease(seg(tl, 0.0, 0.6)))
    return camera(img, k, 760, 960)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = [(A.tick(900, 0.05, 0.4), 0.05 + k * 0.5, 0.18, 0.3) for k in range(5)]                 # tiptoe ticks
    sfx += [(A.pop(), B[1] + 0.35 + k * 0.7, 0.24, -0.2 + 0.1 * k) for k in range(4)]             # pebbles land
    sfx += [(A.splash(), B[2] + 0.3, 0.22, -0.3), (A.boing(), B[2] + 0.95, 0.2, -0.4), (A.chime(), B[2] + 1.15, 0.25, 0.4)]
    sfx += [(A.whoosh(0.6), B[3] + 0.25, 0.25, 0.3), (A.sparkles(), B[3] + 0.8, 0.28, 0.4)]
    sfx += [(A.whoosh(0.3), B[4] + 0.75, 0.25, -0.3), (A.pop(), B[4] + 1.4, 0.3, -0.2)]
    sfx += [(A.pop(), B[5] + 0.3, 0.25, -0.5), (A.boing(), B[5] + 0.55, 0.2, -0.3)]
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
