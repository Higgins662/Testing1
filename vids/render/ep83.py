"""Ep 83 Cube Poop (daily run Dec 28, 2026, for Jan 2, 2027): wombats poop cubes, template v2 loop, Bella.
Packrat follow-up (gross-animal family, TikTok search). Bare-nosed (common) wombats, Vombatus ursinus, leave cube-shaped
droppings (RSC news Jan 2021; PBS NOVA; Smithsonian Feb 8, 2021). The exit is round: RSC "before exiting via its round
anus", "not at the point of exit as previously thought". In the last part of the intestine the wall has stiffer and
more flexible regions around its circumference (RSC: "two stiff and two more flexible regions"; PBS: "Two regions ...
extra stretchy while two were stiffer"); drying in the distal colon plus muscular contractions set the corners (RSC).
Carver (RSC): wombats "place these faeces at prominent points ... to communicate with each other".
Yang, Hu (Georgia Tech), Carver (Univ. of Tasmania) et al., Soft Matter 2021; Ig Nobel 2019 (per RSC).
Guardrails: bare-nosed wombats; "like little signs" = communication at prominent points (why cubes is not settled, so
the VO doesn't claim a reason for the shape); no cube count or size; no gut length or percentages; no dissection,
no road-kill, no real anatomy, no real photos; the bottom is a plain round rump, nothing explicit."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep83'
STYLE = 'folk'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['WOMBAT', 'CUBES.'], 1: ['SQUARE', 'ROCKS', 'SIGNS.'],
                                                    2: ['ROUND.'], 3: ['STIFF', 'STRETCHY', 'DRIES,', 'CORNERS.'],
                                                    4: ['NIGHT,', 'AUSTRALIA:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'CUBE POOP?!'
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

FUR = (150, 122, 98)
FUR_D = (118, 94, 76)
FUR_L = (186, 160, 132)
NOSE = (62, 50, 48)
PINK = (226, 150, 150)
POO = (122, 84, 54)
POO_T = (156, 112, 74)
POO_S = (96, 64, 42)
ROCK = (150, 146, 150)
ROCK_D = (118, 114, 122)
LOG = (150, 104, 70)
LOG_D = (112, 76, 50)
GRASS = (132, 150, 84)
GRASS_D = (104, 122, 66)
LEAF = (92, 120, 88)
STIFF = (176, 84, 92)
STRETCH = (246, 180, 186)

def frac(x): return x - math.floor(x)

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

# ------------------------------------------------------------ backgrounds: Australian bush at dusk
def _bush(seed=3, horizon=1060, trees=True):
    base = bg_canvas([(0, (92, 88, 150)), (0.35, (190, 140, 160)), (0.55, (250, 186, 130)), (1, (250, 210, 150))],
                     glows=[(820, 520, 360, (255, 236, 190), 0.55)])
    def fn(pen):
        rng = random.Random(seed)
        pen.ell(820, 470, 70, 70, fill=(255, 246, 214), w=5, amp=0.8)              # low moon
        for _ in range(26):
            pen.dot(rng.uniform(0, 1080), rng.uniform(40, 420), rng.choice([2, 2.5, 3.2]), (255, 250, 236))
        # far hills
        pen.poly([(0, horizon - 70), (220, horizon - 150), (480, horizon - 100), (760, horizon - 170), (1080, horizon - 90),
                  (1080, horizon + 40), (0, horizon + 40)], (150, 130, 150), w=5, amp=2)
        if trees:
            for tx, th in [(150, 520), (960, 600)]:                                 # gum trees (eucalyptus)
                pen.poly([(tx - 18, horizon), (tx - 10, horizon - th), (tx + 10, horizon - th), (tx + 20, horizon)],
                         (210, 196, 186), w=5, amp=1.5)
                pen.line([(tx, horizon - th * 0.6), (tx - 90, horizon - th * 0.85)], OUT, 9, amp=1)
                pen.line([(tx, horizon - th * 0.7), (tx + 80, horizon - th * 0.95)], OUT, 9, amp=1)
                for k in range(6):
                    a = k * 1.1
                    pen.ell(tx + 110 * math.cos(a), horizon - th - 20 + 60 * math.sin(a), 90, 55, fill=LEAF, w=5, amp=2)
        pen.poly([(0, horizon), (1080, horizon), (1080, 1920), (0, 1920)], GRASS, w=6, amp=1.5)
        for _ in range(60):
            x, y = rng.uniform(0, 1080), rng.uniform(horizon + 20, 1900)
            pen.line([(x, y), (x - 6, y - 26)], GRASS_D, 4, amp=0.6)
            pen.line([(x + 6, y), (x + 12, y - 22)], GRASS_D, 4, amp=0.6)
    return make_sprite(W, H, fn, seed=2, base=base)

# ------------------------------------------------------------ sprites
def wombat_side(pen):
    """side view, facing left. canvas 760x520; body centre ~(400,290); rump on the right ~x 690"""
    pen.ell(470, 450, 70, 50, fill=FUR_D, w=5)                 # back legs
    pen.ell(250, 455, 66, 48, fill=FUR_D, w=5)                 # front legs
    pen.ell(420, 300, 300, 190, fill=FUR, w=6, amp=1.5)        # body: a big furry loaf
    pen.ell(450, 250, 210, 90, fill=FUR_L, outline=None, amp=1.5)
    for k in range(9):                                         # fur ticks
        x = 260 + k * 45
        pen.line([(x, 150 + 6 * (k % 2)), (x + 10, 168)], FUR_D, 3, amp=0.5)
    pen.ell(700, 290, 8, 12, fill=FUR_D, w=3)                  # tiny tail
    pen.ell(175, 300, 150, 118, fill=FUR, w=6, amp=1.2)        # head: broad and flat
    pen.poly([(120, 200), (128, 150), (160, 186)], FUR, w=5, amp=0.6)   # small pointy-round ears
    pen.poly([(196, 186), (222, 140), (240, 196)], FUR, w=5, amp=0.6)
    pen.poly([(128, 194), (131, 166), (150, 188)], PINK, outline=None, amp=0.3)
    pen.poly([(206, 186), (221, 158), (230, 192)], PINK, outline=None, amp=0.3)
    # the big bare wombat nose: a broad dark pad across the front of the face, nostrils as little slits underneath
    pen.poly([(40, 300), (60, 262), (110, 250), (150, 268), (160, 318), (130, 352), (70, 356), (40, 334)], NOSE, w=5, amp=0.8)
    pen.poly([(64, 270), (108, 260), (136, 274), (100, 280)], (110, 96, 92), outline=None, amp=0.4)
    pen.line([(62, 336), (80, 344)], (24, 18, 18), 5, amp=0.2)
    pen.line([(112, 344), (132, 336)], (24, 18, 18), 5, amp=0.2)
    pen.dot(190, 262, 14, OUT); pen.dot(195, 256, 5, (255, 255, 255))   # eye glancing back
    pen.line([(150, 386), (176, 396), (200, 388)], OUT, 5, amp=0.3)     # little smile
    pen.dot(240, 336, 18, (214, 150, 140))                    # blush
WOMB = [make_sprite(760, 520, wombat_side, seed=s) for s in (1, 2, 3)]

def wombat_back(pen):
    """rear view: one round furry rump. canvas 620x620, centre (310,330)"""
    pen.ell(190, 560, 70, 44, fill=FUR_D, w=5)
    pen.ell(430, 560, 70, 44, fill=FUR_D, w=5)
    pen.ell(310, 340, 260, 240, fill=FUR, w=6, amp=1.5)
    pen.ell(310, 260, 190, 120, fill=FUR_L, outline=None, amp=1.5)
    pen.ell(200, 120, 40, 48, rot=-15, fill=FUR, w=5)          # ears peek over the top
    pen.ell(420, 120, 40, 48, rot=15, fill=FUR, w=5)
    for k in range(7):
        x = 160 + k * 50
        pen.line([(x, 470 + 8 * (k % 2)), (x + 8, 450)], FUR_D, 3, amp=0.5)
WBACK = [make_sprite(620, 620, wombat_back, seed=s) for s in (1, 2, 3)]

def cube_fn(pen, face=None):
    """a cartoon poo cube, three faces showing. canvas 200x200, centre (100,108)"""
    a, h = 56, 30
    top = [(100 - a, 70), (100, 70 - h), (100 + a, 70), (100, 70 + h)]
    left = [(100 - a, 70), (100, 70 + h), (100, 170), (100 - a, 140)]
    right = [(100, 70 + h), (100 + a, 70), (100 + a, 140), (100, 170)]
    pen.poly(left, POO, w=5, amp=0.9)
    pen.poly(right, POO_S, w=5, amp=0.9)
    pen.poly(top, POO_T, w=5, amp=0.9)
    pen.dot(84, 64, 5, (190, 150, 110)); pen.dot(118, 76, 4, (190, 150, 110))
    if face:
        pen.dot(76, 118, 7, OUT); pen.dot(122, 118, 7, OUT)
        pen.line([(88, 140), (100, 146), (112, 140)], OUT, 4, amp=0.2)
CUBE = [make_sprite(200, 200, cube_fn, seed=s) for s in (1, 2, 3)]
CUBE_F = [make_sprite(200, 200, lambda p: cube_fn(p, True), seed=s) for s in (1, 2, 3)]

def rock_fn(pen):
    pen.poly([(30, 230), (60, 120), (150, 60), (300, 50), (400, 100), (440, 230)], ROCK, w=6, amp=2)
    pen.poly([(80, 130), (160, 80), (280, 74), (360, 110), (240, 120), (140, 140)], (178, 174, 178), outline=None, amp=1.5)
    pen.line([(200, 160), (240, 210)], ROCK_D, 4, amp=0.8)
ROCKS = [make_sprite(470, 260, rock_fn, seed=s) for s in (1, 2, 3)]

def log_fn(pen):
    pen.poly([(40, 60), (420, 50), (430, 150), (40, 160)], LOG, w=6, amp=1.5)
    pen.ell(430, 100, 40, 52, fill=(210, 170, 120), w=5)
    pen.ell(430, 100, 20, 28, fill=None, outline=LOG_D, w=3)
    for x in (110, 200, 300):
        pen.line([(x, 70), (x + 40, 72)], LOG_D, 4, amp=0.6)
LOGS = [make_sprite(480, 210, log_fn, seed=s) for s in (1, 2, 3)]

FUZZ_S = fuzz_sprites('shock')

# ------------------------------------------------------------ frame one: wombat + a cube mid-drop onto its rock
BUSH1 = _bush(3)
WX, WY = 470, 830
RX, RY = 900, 1010           # rock centre
STACK = [(860, 900), (946, 900), (902, 846)]   # cubes already on the rock
DROP_P = 1.6                 # one cube drop per 1.6s (loops cleanly at the seam via frac)

def hero(img, frame, tau, fuzz=0.0):
    paste(img, ROCKS[boil(frame)], RX, RY, 1.0)
    for i, (x, y) in enumerate(STACK):
        paste(img, CUBE[boil(frame, off=i)], x, y, 0.62)
    if fuzz > 0.01:                                  # the Fuzz peeks up from behind the rock
        paste(img, FUZZ_S[boil(frame)], 1000, lerp(1060, 830, fuzz), 0.6, rot=-8 * math.sin(tau * 3))
        paste(img, ROCKS[boil(frame)], RX, RY, 1.0)
        for i, (x, y) in enumerate(STACK):
            paste(img, CUBE[boil(frame, off=i)], x, y, 0.62)
    bob = 6 * math.sin(tau * 2 * math.pi / DROP_P)
    paste(img, WOMB[boil(frame)], WX, WY + bob, 1.0, rot=1.5 * math.sin(tau * 2 * math.pi / DROP_P))
    # the falling cube: pops out at the rump (behind), arcs onto the ground by the rock, plop, fades for the next one
    u = frac(tau / DROP_P + 0.32)
    x0, y0 = WX + 300, WY + 40
    x1, y1 = 760, 1130
    if u < 0.55:
        k = u / 0.55
        x = lerp(x0, x1, k); y = lerp(y0, y1, k) - 120 * math.sin(math.pi * k) * (1 - k * 0.5)
        paste(img, CUBE[boil(frame)], x, y, 0.58, rot=lerp(0, -40, k))
    else:
        k = (u - 0.55) / 0.45
        sq = 1 + 0.18 * math.exp(-k * 10) * math.sin(k * 30)
        paste(img, CUBE[boil(frame)], x1, y1, 0.58, rot=-40, alpha=1 - ease(seg(k, 0.65, 1.0)), sy=1 / sq, sx=sq)
        if k < 0.35:
            sparkle(img, x1 - 60, y1 - 50, 22 * (1 - k / 0.35)); sparkle(img, x1 + 56, y1 - 40, 16 * (1 - k / 0.35))

def s1(tl, frame, sd):        # FRAME ONE (payoff): a wombat glances back as a cube plops by its rock
    img = BUSH1.copy()
    hero(img, frame, tl)
    return camera(img, lerp(1.0, 1.04, ease(seg(tl, 0.2, sd))), 600, 900)

# ------------------------------------------------------------ rocks and logs like little signs
BUSH2 = _bush(9, horizon=960)
def s2(tl, frame, sd):        # LITTLE SIGNS: a log and a rock topped with cubes; the wombat waddles past
    img = BUSH2.copy()
    paste(img, LOGS[boil(frame)], 260, 960, 0.9)
    paste(img, ROCKS[boil(frame)], 830, 930, 0.85)
    for i, (x, y) in enumerate([(200, 870), (290, 868), (790, 830), (870, 830)]):
        pop = ease_back(seg(tl, 0.25 + 0.18 * i, 0.5 + 0.18 * i))
        paste(img, CUBE[boil(frame, off=i)], x, y, 0.55 * pop)
        if 0.05 < pop < 0.98:
            sparkle(img, x + 40, y - 60, 20)
    for j, (x, y) in enumerate([(245, 780), (830, 740)]):          # little "sign" ! marks
        a = ease_back(seg(tl, 1.1 + 0.2 * j, 1.4 + 0.2 * j))
        if a > 0.05:
            tag(img, x, y, '!', col=HL, s=0.9 * a)
    wx = lerp(-220, 540, ease(seg(tl, 0.0, sd - 0.3)))
    paste(img, WOMB[boil(frame)], wx, 1110 + 8 * abs(math.sin(tl * 9)), 0.5, flip=True, rot=2 * math.sin(tl * 9))
    tag(img, wx + 40, 960, 'WOMBAT', s=0.9 * ease_back(seg(tl, 1.3, 1.6)))
    t3 = HOOK_HOLD - B[1] + 0.05                                      # overlays wait until the hook card is gone
    overlay(img, 'LITTLE SIGNS', ease_back(seg(tl, t3, t3 + 0.3)))
    return img

# ------------------------------------------------------------ the but: the rump is round
BUSH3 = _bush(11, horizon=1120, trees=False)
def s3(tl, frame, sd):        # ROUND?!: rear view; a square outline gets crossed out, a circle rings the round rump
    img = BUSH3.copy()
    k = lerp(1.0, 1.06, ease(seg(tl, 0, sd)))
    paste(img, WBACK[boil(frame)], 540, 900, 1.25 * k, rot=2 * math.sin(tl * 3))
    d = ImageDraw.Draw(img)
    cx, cy = 540, 920
    sq = ease_out(seg(tl, 0.15, 0.6))                                    # dashed square outline draws in...
    if sq > 0.02 and tl < 1.6:
        r = 250
        corners = [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r), (cx - r, cy - r)]
        for i in range(4):
            (ax, ay), (bx, by) = corners[i], corners[i + 1]
            for k2 in range(8):
                t0, t1 = k2 / 8, (k2 + 0.55) / 8
                if t0 > sq: break
                d.line([(lerp(ax, bx, t0), lerp(ay, by, t0)), (lerp(ax, bx, min(t1, sq)), lerp(ay, by, min(t1, sq)))],
                       fill=(255, 255, 255), width=10)
    x_u = ease_back(seg(tl, 0.65, 0.9))                                  # ...and gets a big red X
    if x_u > 0.02 and tl < 1.6:
        L = 120 * x_u
        for sgn in (1, -1):
            d.line([(cx + 260 - L, cy - 260 - sgn * L), (cx + 260 + L, cy - 260 + sgn * L)], fill=(220, 60, 60), width=22)
    c_u = ease(seg(tl, 1.1, 1.7))                                       # a yellow circle rings the round rump
    if c_u > 0.02:
        n = int(80 * c_u)
        pts = [(cx + 290 * math.cos(-math.pi / 2 + 2 * math.pi * i / 80), cy + 270 * math.sin(-math.pi / 2 + 2 * math.pi * i / 80))
               for i in range(n + 1)]
        if len(pts) > 1:
            d.line(pts, fill=HL, width=14, joint='curve')
    tag(img, 540, 1250, 'ROUND!', col=HL, s=ease_back(seg(tl, 1.5, 1.8)))
    overlay(img, 'BUT... ROUND?!', ease_back(seg(tl, 0.05, 0.35)))
    return img

# ------------------------------------------------------------ the answer: the gut squeezes in the corners
def _gut_bg():
    base = bg_canvas([(0, (250, 226, 214)), (1, (240, 196, 190))], glows=[(540, 900, 620, (255, 240, 230), 0.6)])
    def fn(pen):
        rng = random.Random(4)
        for _ in range(30):
            x, y = rng.uniform(0, 1080), rng.uniform(500, 1500)
            pen.ell(x, y, rng.uniform(10, 26), rng.uniform(8, 18), fill=(244, 206, 200), outline=None, amp=0.6)
    return make_sprite(W, H, fn, seed=1, base=base)
GUTBG = _gut_bg()
GC = (540, 860); GR = 250

def superellipse(cx, cy, r, n, rot=0, N=72):
    pts = []
    for i in range(N):
        a = 2 * math.pi * i / N
        c, s = math.cos(a), math.sin(a)
        x = r * (abs(c) ** (2 / n)) * (1 if c >= 0 else -1)
        y = r * (abs(s) ** (2 / n)) * (1 if s >= 0 else -1)
        xr = x * math.cos(rot) - y * math.sin(rot); yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + xr, cy + yr))
    return pts

def s4(tl, frame, sd):        # SQUEEZE!: inside the gut (a cartoon cross-section): 2 stiff + 2 stretchy patches squeeze a
    img = GUTBG.copy()        # round blob, water drops fly off as it dries, the blob gets corners and pops out as a cube
    d = ImageDraw.Draw(img)
    beat = 0.5 + 0.5 * math.sin(tl * 2 * math.pi * 1.1)                 # squeeze rhythm
    squeeze = ease(seg(tl, 0.6, 3.6))
    # the gut wall: a thick ring of four patches (stiff = dark red, stretchy = pale pink, bulging with each squeeze)
    for q in range(4):
        stiff = q % 2 == 0
        a0, a1 = q * 90 - 45, q * 90 + 45
        rr = GR + 70 + (0 if stiff else 26 * beat * (0.4 + squeeze))
        wid = 70 if stiff else 56
        box = [GC[0] - rr, GC[1] - rr, GC[0] + rr, GC[1] + rr]
        d.arc(box, a0 + 1, a1 - 1, fill=OUT, width=wid + 14)
        d.arc([box[0] + 3, box[1] + 3, box[2] - 3, box[3] - 3], a0 + 2, a1 - 2, fill=STIFF if stiff else STRETCH, width=wid)
    # the poop: round at first, corners squeeze in as it dries
    n = lerp(2.0, 9.0, squeeze)
    r = lerp(195, 165, squeeze) * (1 - 0.03 * beat)
    pts = superellipse(GC[0], GC[1], r, n)
    d.polygon(pts, fill=POO, outline=OUT)
    d.line(pts + [pts[0]], fill=OUT, width=8)
    d.polygon(superellipse(GC[0] - 30, GC[1] - 40, r * 0.55, n), fill=POO_T)
    # water drops flying off (drying)
    for j in range(8):
        ph = frac(tl * 0.9 + j / 8)
        if tl < 0.4 or tl > sd - 0.5: continue
        a = 2 * math.pi * j / 8 + 0.4
        dist = lerp(r * 0.6, GR + 220, ph)
        x, y = GC[0] + dist * math.cos(a), GC[1] + dist * math.sin(a)
        s = 26 * math.sin(math.pi * ph) * (1 - squeeze * 0.5)
        if s > 3:
            d.ellipse([x - s * 0.7, y - s, x + s * 0.7, y + s * 0.6], fill=(120, 190, 240), outline=OUT, width=3)
    tag(img, 175, 560, 'STIFF', col=STIFF, tcol=(255, 255, 255), s=ease_back(seg(tl, 0.15, 0.45)))
    tag(img, 540, 492, 'STRETCHY', col=STRETCH, s=ease_back(seg(tl, 0.45, 0.75)))
    tag(img, 900, 560, 'DRYING', col=(176, 216, 246), s=ease_back(seg(tl, 1.6, 1.9)))
    if squeeze > 0.85:
        for j in range(4):                                             # sparkles on the new corners
            a = math.pi / 4 + j * math.pi / 2
            sparkle(img, GC[0] + 1.3 * r * math.cos(a), GC[1] + 1.3 * r * math.sin(a), 30 * abs(math.sin(tl * 6 + j)))
    pu = ease_back(seg(tl, sd - 0.95, sd - 0.6))                      # payoff: out pops a (happy) cube
    if pu > 0.02:
        paste(img, CUBE_F[boil(frame)], GC[0], GC[1] + 10, 2.1 * pu)
        sparkle(img, GC[0] - 190, GC[1] - 150, 34 * pu); sparkle(img, GC[0] + 200, GC[1] - 120, 26 * pu)
    overlay(img, 'SQUEEZE!', ease_back(seg(tl, 0.05, 0.35)))
    return img

# ------------------------------------------------------------ last scene: back to frame one, the Fuzz peeks
def s_last(tl, frame, sd):    # SO EVERY NIGHT, OUT IN AUSTRALIA: frame one; the Fuzz pops up behind the rock, gapes, ducks
    img = BUSH1.copy()
    f = ease_back(seg(tl, 0.15, 0.5)) * (1 - ease(seg(tl, sd - 0.8, sd - 0.4)))
    hero(img, frame, tl - sd, fuzz=f)
    k = lerp(1.04, 1.0, ease(seg(tl, 0.0, 0.5)))
    return camera(img, k, 600, 900)

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = []
    t0 = frac(0.32) * 0                                                  # cube plops in frame one / last scene
    for k in range(3):
        plop = (0.55 - 0.32) * DROP_P + k * DROP_P
        if plop < B[1]:
            sfx.append((A.pop(), plop, 0.22, 0.4))
    sfx += [(A.rustle(), B[1] + 0.1, 0.2, -0.3)]
    sfx += [(A.pop(), B[1] + 0.3 + 0.18 * i, 0.18, 0.2 * i - 0.3) for i in range(4)]
    sfx += [(A.chime(), B[1] + 1.15, 0.18, 0.2)]
    sfx += [(A.scribble(), B[2] + 0.15, 0.2, 0), (A.thud(), B[2] + 0.7, 0.22, 0.3), (A.sparkles(), B[2] + 1.2, 0.2, 0)]
    sfx += [(A.boing(), B[3] + 0.5, 0.18, -0.2), (A.slurp(), B[3] + 1.2, 0.16, 0.2), (A.splash(), B[3] + 1.7, 0.14, 0.3),
            (A.boing(), B[3] + 2.6, 0.16, 0.2), (A.chime(), B[3] + 4.0, 0.22, 0), (A.sparkles(), B[3] + 4.2, 0.2, 0)]
    sfx += [(A.pop(), B[4] + 0.2, 0.22, 0.4), (A.boing(), B[4] + 0.45, 0.16, 0.4)]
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
