"""Ep 87 Jumping Specks (daily run Jan 1, 2027, for Jan 6, 2027): how snow fleas jump, template v2 loop, Fenrir.
Univ. of Minnesota Entomology ("Snow flea"): a forked appendage under the abdomen (the furcula), held by a clasp, "propels the
snow flea up and forward"; "can jump up to several inches"; about 1/10 inch long; dark blue-gray; harmless to people; found
around the base of trees. SDSU Extension: a springtail, "completely harmless"; "a spring-like appendage on their hind ends".
Colorado State Extension fact sheet 5.602: the furcula folds under the body; masses on snow look "like dirt".
Guardrails: springtails, not fleas; never call them insects (sources disagree); "a few inches", no record; harmless to people;
lens view and the flea's face are cartoon; the jump is slowed down."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep87'
STYLE = 'synth'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SNOW', 'JUMPING.', 'FLEAS.'], 1: ['SNOW', 'FLEAS.', 'RICE.'],
                                                    2: ['LEGS.'], 3: ['SPRING,', 'SNAPS', 'FLINGS'], 4: ['DIRTY?', 'CLOSER:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'THE SNOW IS JUMPING?!'
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

BODY = (84, 98, 158); BODY_D = (54, 64, 112); BODY_L = (132, 148, 206); GOLD = (255, 196, 64); CREAM = (250, 240, 214)
RED = (226, 66, 58); WHITE = (252, 252, 255); SPECK = (38, 42, 74)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(4, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(2, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

# ------------------------------------------------------------ the snow flea (canvas 680x640, facing right, feet at y = 470, body centre ~ (330, 260))
def flea(pose):
    jump = pose in ('jump', 'hop')                             # 'hop' keeps the fork plain: it only turns gold at the answer
    def fn(pen):
        fork = GOLD if pose in ('spring', 'jump') else (BODY if jump else BODY_L)
        fw = 7 if pose in ('spring', 'jump') else 5
        # far legs
        for x, k in ((300, -1), (372, 0), (440, 1)):
            if jump: pts = [(x, 320), (x + 16 * k - 24, 384), (x - 56 + 18 * k, 420)]
            elif pose == 'strain': pts = [(x, 320), (x + 44 * k + 22, 372), (x + 22 * k + 26, 462)]
            else: pts = [(x, 320), (x + 26 * k + 24, 388), (x + 30 * k + 20, 462)]
            pen.line(pts, OUT, 30, amp=0.4); pen.line(pts, BODY_D, 19, amp=0.4)
        # fork: folded under the belly, or snapped down and back
        if jump:
            pen.silhouette([capsule(176, 318, 140, 440, 20), capsule(140, 440, 84, 590, 13), capsule(140, 440, 176, 600, 13)], fork, w=fw, amp=0.5)
        else:
            dy = 14 if pose == 'spring' else 0
            pen.silhouette([capsule(168, 322 + dy, 262, 372 + dy, 19), capsule(262, 372 + dy, 418, 352 + dy, 12), capsule(262, 372 + dy, 424, 388 + dy, 12)], fork, w=fw, amp=0.5)
        # antennae
        for dx, tip in ((0, (610, 62)), (-44, (540, 40))):
            a = (520 + dx, 150); m = (566 + dx * 0.9, 104)
            pen.line([a, m, tip], OUT, 27, amp=0.5); pen.line([a, m, tip], BODY_L if dx == 0 else BODY, 16, amp=0.5)
            pen.ell(tip[0], tip[1], 16, 16, fill=BODY_L, w=4, amp=0.3)
        pen.silhouette([ellpts(168, 262, 104, 88), ellpts(276, 240, 118, 104), ellpts(388, 244, 96, 94), ellpts(496, 222, 104, 98)], BODY, w=7, amp=0.9)
        for x, y, rx, ry in ((190, 312, 62, 24), (290, 312, 76, 26), (392, 308, 60, 22)):
            pen.ell(x, y, rx, ry, fill=BODY_L, outline=None, amp=0.4)
        for cx, cy, rx, ry in ((158, 262, 74, 88), (236, 246, 88, 100), (330, 242, 78, 94)):                # plump segments
            pen.line(ellpts(cx, cy, rx, ry * 0.94, a0=-62, a1=52), BODY_D, 6, amp=0.5)
        pen.ell(250, 172, 46, 13, rot=-6, fill=(158, 172, 224), outline=None, amp=0.3)
        pen.ell(146, 200, 28, 10, rot=-26, fill=(158, 172, 224), outline=None, amp=0.3)
        for x, y in ((92, 196), (128, 168), (72, 250)):                                                      # a few bristles
            pen.line([(x + 12, y + 8), (x - 14, y - 12)], OUT, 5, amp=0.3)
        # near legs
        for x, k in ((322, -1), (394, 0), (458, 1)):
            if jump: pts = [(x, 322), (x + 16 * k - 6, 392), (x - 34 + 20 * k, 440)]
            elif pose == 'strain': pts = [(x, 322), (x + 56 * k + 8, 376), (x + 26 * k, 470)]
            else: pts = [(x, 322), (x + 30 * k + 4, 396), (x + 36 * k, 470)]
            pen.line(pts, OUT, 34, amp=0.4); pen.line(pts, BODY if pose != 'strain' else (226, 120, 120), 22, amp=0.4)
        # face
        ex, ey = 520, 206
        if pose == 'strain':
            pen.line([(ex - 32, ey - 20), (ex + 8, ey), (ex - 32, ey + 20)], WHITE, 11, amp=0.3)
            pen.poly(rrect(504, 250, 578, 282, 10), WHITE, w=5, amp=0.3)
            for x in (528, 554): pen.line([(x, 251), (x, 281)], OUT, 4, amp=0.2)
            pen.ell(450, 250, 22, 14, fill=(236, 130, 150), outline=None, amp=0.3)
        else:
            pen.ell(ex, ey, 46, 48, fill=WHITE, w=5, amp=0.4)
            pen.dot(ex + 12, ey + 2, 25, (18, 18, 30)); pen.dot(ex + 21, ey - 8, 9, WHITE)
            pen.ell(462, 258, 22, 14, fill=(214, 130, 176), outline=None, amp=0.3)
            if jump: pen.poly([(524, 264), (580, 254), (566, 292), (540, 294)], (120, 36, 56), w=5, amp=0.3)
            else: pen.line([(524, 268), (548, 280), (574, 264)], OUT, 8, amp=0.3)
    return [make_sprite(680, 640, fn, seed=s) for s in (1, 2, 3)]
FL = {p: flea(p) for p in ('stand', 'jump', 'hop', 'strain', 'spring')}

def put(img, frame, pose, x, foot_y, s=1.0, rot=0.0, sq=0.0, off=0, flip=False):
    """foot_y = where the feet (sprite y 470) land; sq > 0 squashes."""
    sx, sy = 1 + sq * 0.5, 1 - sq
    paste(img, FL[pose][boil(frame, off=off)], x, foot_y - 150 * s * sy, s, rot=rot, sx=sx, sy=sy, flip=flip)

# ------------------------------------------------------------ backgrounds
GY = 640
def _wide():
    img = bg_canvas([(0, (104, 176, 232)), (0.24, (176, 218, 244)), (0.34, (246, 226, 206)), (1, (224, 234, 248))],
                    glows=[(880, 470, 420, (255, 232, 180), 0.7)])
    def fn(pen):
        rng = random.Random(4)
        for x, s in ((-10, 1.0), (130, 0.7), (420, 0.62), (560, 0.9), (720, 0.66), (1010, 1.05)):           # far pines
            for k in range(3):
                w = (110 - k * 26) * s; y = GY - (30 + k * 72) * s
                pen.poly([(x - w, y), (x + w, y), (x, y - 120 * s)], (70, 116, 126), w=5, amp=1)
                pen.poly([(x - w * 0.42, y - 62 * s), (x + w * 0.42, y - 62 * s), (x, y - 118 * s)], (238, 246, 252), outline=None, amp=1)
        pen.poly([(-40, GY + 10), (200, GY - 26), (520, GY + 6), (800, GY - 20), (1130, GY + 8), (1130, 1960), (-40, 1960)], (240, 246, 254), w=6, amp=1.5)
        pen.poly([(-40, 830), (300, 780), (760, 840), (1130, 790), (1130, 1960), (-40, 1960)], (230, 239, 251), outline=None, amp=1.5)
        pen.poly([(-60, -40), (150, -40), (164, 560), (196, 780), (250, 842), (120, 866), (-60, 850)], (128, 92, 74), w=7, amp=2)   # tree base
        for x in (20, 66, 112): pen.line([(x, -20), (x + 8, 300), (x - 6, 560), (x + 14, 800)], (94, 64, 54), 7, amp=3)
        pen.poly([(-60, 800), (60, 776), (190, 800), (290, 856), (-60, 890)], (248, 251, 255), w=6, amp=1.5)
        for _ in range(30):
            x, y = rng.uniform(-20, 1100), rng.uniform(890, 1880); w = rng.uniform(50, 150)
            pen.line([(x, y), (x + w * 0.5, y - 9), (x + w, y)], (198, 214, 238), 6, amp=1)
    return make_sprite(W, H, fn, seed=2, base=img)
WIDE = _wide()
def _close():                                                # snow seen from a flea's height: big crystals
    img = bg_canvas([(0, (134, 190, 236)), (0.30, (198, 224, 246)), (0.5, (238, 232, 236)), (1, (196, 216, 242))],
                    glows=[(820, 420, 480, (255, 240, 200), 0.55)])
    def fn(pen):
        rng = random.Random(11)
        pen.poly([(-40, 860), (160, 800), (420, 850), (700, 796), (940, 850), (1130, 810), (1130, 1960), (-40, 1960)], (214, 228, 248), w=6, amp=2)
        pen.poly([(-40, 1120), (200, 1086), (560, 1112), (880, 1080), (1130, 1110), (1130, 1960), (-40, 1960)], (242, 247, 255), w=6, amp=2)
        for _ in range(34):
            x, y, r = rng.uniform(-10, 1090), rng.uniform(1180, 1880), rng.uniform(16, 40)
            pen.ell(x, y, r, r * 0.8, fill=rng.choice([(226, 236, 251), (252, 253, 255), (212, 226, 247)]), outline=(184, 204, 234), w=4, amp=1)
        for _ in range(9):
            x, y, r = rng.uniform(40, 1040), rng.uniform(880, 1060), rng.uniform(20, 42)                       # six-armed crystals
            for k in range(3):
                a = k * math.pi / 3 + 0.3
                pen.line([(x - r * math.cos(a), y - r * math.sin(a) * 0.7), (x + r * math.cos(a), y + r * math.sin(a) * 0.7)], WHITE, 7, amp=0.4)
    return make_sprite(W, H, fn, seed=3, base=img)
CLOSE = _close()

# ------------------------------------------------------------ the jumping specks and the magnifying glass
_r = random.Random(21)
DOTS = []
while len(DOTS) < 190:
    a, q = _r.uniform(0, 6.283), math.sqrt(_r.random())
    x, y = 560 + 540 * q * math.cos(a), 1030 + 260 * q * math.sin(a)
    if 10 < x < 1070 and y > 780: DOTS.append((x, y, _r.uniform(5, 10), _r.random(), _r.uniform(60, 190), _r.uniform(-50, 50), _r.choice((1, 1, 2))))
DOTS.sort(key=lambda d: d[1])
def specks(img, tau, lively=1.0):
    d = ImageDraw.Draw(img)
    for x, y, r, ph, h, dx, v in DOTS:
        u = frac(tau * 0.55 * v + ph)
        if u < 0.42:
            k = u / 0.42; hop = h * 4 * k * (1 - k) * lively; xx = x + dx * (k - 0.5)
        else: hop = 0; xx = x + dx * (0.5 - (u - 0.42) / 0.58)
        if hop > 4: d.ellipse([xx - r, y - 3, xx + r, y + 4], fill=(196, 210, 234))
        d.ellipse([xx - r * 1.25, y - hop - r, xx + r * 1.25, y - hop + r], fill=SPECK)

LX, LY, LR = 590, 850, 318
_mask = Image.new('L', (LR * 2, LR * 2), 0); ImageDraw.Draw(_mask).ellipse([0, 0, LR * 2 - 1, LR * 2 - 1], fill=255)
_lens_bg = CLOSE.resize((int(W * 0.8), int(H * 0.8)), Image.LANCZOS).crop((110, 500, 110 + LR * 2, 500 + LR * 2)).convert('RGBA')
_lens_bg.putalpha(_mask)
def _ring():
    def fn(pen):
        c = LR + 60
        pen.poly(xform(rrect(-44, LR + 14, 44, LR + 470, 34), c, c, 1, -38), (214, 74, 66), w=8, amp=0.8)
        pen.poly(xform(rrect(-52, LR + 6, 52, LR + 74, 14), c, c, 1, -38), GOLD, w=7, amp=0.6)
    return [make_sprite(LR * 2 + 560, LR * 2 + 560, fn, seed=s) for s in (1, 2, 3)]
RING = _ring()
def _band():                                                 # the gold rim, drawn big and shrunk so it stays clean
    n = 2 * LR + 120; im = Image.new('RGBA', (n * 3, n * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n * 1.5
    for rad, w, col in ((LR + 37, 50, OUT), (LR + 29, 34, GOLD)):
        q = rad * 3; d.ellipse([c - q, c - q, c + q, c + q], outline=col, width=w * 3)
    q = (LR + 23) * 3; d.arc([c - q, c - q, c + q, c + q], 190, 262, fill=(255, 232, 160), width=27)
    return im.resize((n, n), Image.LANCZOS)
BAND = _band()

def hero_state(tau):
    """the hop, periodic; tau = 0 is mid-air on the way up (frame one)."""
    u = frac(tau / 1.15 + 0.48)
    if u < 0.26: return 'stand', 0.0, 0.26 * math.sin(math.pi * u / 0.26), 0
    k = (u - 0.26) / 0.74
    return 'hop', 4 * k * (1 - k), 0.0, lerp(16, -12, k)

def lens(img, frame, tau, x=LX, y=LY, s=1.0):
    lay = Image.new('RGBA', (1400, 1500), (0, 0, 0, 0)); cx, cy = 480, 620
    lay.alpha_composite(_lens_bg, (cx - LR, cy - LR))
    d = ImageDraw.Draw(lay)
    pose, h, sq, rot = hero_state(tau)
    w = lerp(210, 110, h)
    d.ellipse([cx - w, cy + 204, cx + w, cy + 244], fill=(178, 200, 232))
    rg = RING[boil(frame)]
    lay.alpha_composite(rg, (cx - LR - 60, cy - LR - 60))
    lay.alpha_composite(BAND, (cx - LR - 60, cy - LR - 60))
    d.arc([cx - LR + 34, cy - LR + 34, cx + LR - 34, cy + LR - 34], 198, 246, fill=(255, 255, 255, 220), width=14)
    put(lay, frame, pose, cx - 6, cy + 224 - 190 * h, 0.86, rot=rot, sq=sq)
    if pose == 'hop' and h > 0.05:
        k = frac(tau / 1.15 + 0.48)
        if k < 0.55:
            for j in range(6):
                a = math.pi * (0.1 + 0.16 * j); q = 90 + 420 * (k - 0.26)
                d.ellipse([cx - 60 + q * math.cos(a) - 11, cy + 226 - q * 0.42 * math.sin(a) - 11, cx - 60 + q * math.cos(a) + 11, cy + 226 - q * 0.42 * math.sin(a) + 11], fill=WHITE, outline=(150, 176, 216), width=3)
    if s != 1.0: lay = lay.resize((max(1, int(1400 * s)), max(1, int(1500 * s))), Image.BICUBIC)
    ox, oy = int(x - cx * s), int(y - cy * s)
    img.alpha_composite(lay, (max(0, ox), max(0, oy)), (max(0, -ox), max(0, -oy)))

FUZZ_S = fuzz_sprites('shock'); FUZZ_H = fuzz_sprites('happy')

def s1(tl, frame, sd):        # FRAME ONE: specks hop all over the snow; the lens shows one huge, springy snow flea mid-leap
    img = WIDE.copy()
    specks(img, tl)
    lens(img, frame, tl)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0.3, sd))), LX, LY + 60)

def rice(pen):
    pen.ell(340, 120, 320, 96, rot=-3, fill=CREAM, w=7, amp=1.4)
    pen.ell(300, 92, 210, 34, rot=-4, fill=(255, 252, 240), outline=None, amp=1)
    pen.line([(70, 150), (240, 176), (470, 172), (600, 140)], (222, 204, 164), 7, amp=1)
RICE = [make_sprite(680, 240, rice, seed=s) for s in (1, 2, 3)]

def s2(tl, frame, sd):        # SNOW FLEAS: harmless, and smaller than a grain of rice
    img = CLOSE.copy()
    d = ImageDraw.Draw(img)
    drop = ease_out(seg(tl, 1.9, 2.2)); ry = lerp(300, 1040, ease_in(seg(tl, 1.75, 2.1)))
    bump = math.sin(math.pi * seg(tl, 2.1, 2.45))
    tiny = ease(seg(tl, 1.55, 2.0))
    s = lerp(0.92, 0.37, tiny)
    if tl > 1.75:
        d.ellipse([300, 1110, 960, 1160], fill=(190, 210, 238))
        paste(img, RICE[boil(frame)], 640, ry + 14 * bump, 1.0, sy=1 - 0.12 * bump, sx=1)
    fx = lerp(540, 196, tiny); hop = 46 * abs(math.sin(tl * 5)) * (1 - tiny) + 240 * bump
    d.ellipse([fx - 230 * s, 1130, fx + 230 * s, 1162], fill=(190, 210, 238))
    put(img, frame, 'hop' if bump > 0.1 else 'stand', fx, 1146 - hop, s, rot=8 * math.sin(tl * 5) * (1 - tiny))
    if tl < 1.75:                                            # harmless: little hearts
        for j in range(3):
            u = frac(tl * 0.6 + j / 3); x, y = 860 + 60 * math.sin(j * 2 + tl * 3), 800 - 230 * u; q = 44 * math.sin(math.pi * u) * seg(tl, 0.9, 1.1)
            if q > 4:
                d.ellipse([x - q, y - q * 0.8, x + 2, y + q * 0.3], fill=(240, 96, 120)); d.ellipse([x - 2, y - q * 0.8, x + q, y + q * 0.3], fill=(240, 96, 120))
                d.polygon([(x - q * 0.94, y), (x + q * 0.94, y), (x, y + q * 1.1)], fill=(240, 96, 120))
    if tl > 2.5:                                             # a friend lands on top of the grain
        u = seg(tl, 2.5, 3.1); h = 4 * u * (1 - u)
        put(img, frame, 'hop' if u < 1 else 'stand', lerp(1120, 700, u), lerp(1100, 962, u) - 260 * h, 0.37, rot=lerp(-360, 0, u), off=1, flip=True)
    tag(img, 640, 1046, 'GRAIN OF RICE', s=ease_back(seg(tl, 2.3, 2.6)))
    tag(img, 210, 930, 'FLEA', col=HL, s=0.9 * ease_back(seg(tl, 2.5, 2.8)))
    overlay(img, 'SNOW FLEAS' if tl < 1.75 else 'TINY!', ease_back(seg(tl, 0.05, 0.35)) if tl < 1.75 else ease_back(seg(tl, 1.95, 2.25)))
    return img

def s3(tl, frame, sd):        # NOT THE LEGS: it pushes as hard as it can and goes nowhere
    img = CLOSE.copy()
    d = ImageDraw.Draw(img)
    d.ellipse([250, 1120, 830, 1166], fill=(190, 210, 238))
    sh = 7 * math.sin(tl * 62)
    sq = 0.16 * (0.5 + 0.5 * math.sin(tl * 11))
    put(img, frame, 'strain', 530 + sh, 1146, 1.12, sq=sq)
    for j in range(3):                                       # sweat
        u = frac(tl * 1.6 + j / 3); x, y = 760 + 70 * u + j * 18, 760 - 90 * math.sin(math.pi * u) + 40 * j
        d.ellipse([x - 11, y - 15, x + 11, y + 15], fill=(120, 196, 246), outline=OUT, width=4)
    u = ease_back(seg(tl, 0.55, 0.8))
    if u > 0.05:
        x, y, q = 590, 1075, 105 * u
        for c, w in ((OUT, 52), (RED, 34)):
            d.line([(x - q, y - q), (x + q, y + q)], fill=c, width=w); d.line([(x - q, y + q), (x + q, y - q)], fill=c, width=w)
    overlay(img, 'NOT THE LEGS', ease_back(seg(tl, 0.0, 0.25)), size=100)
    return camera(shake(img, 9 * (1 - seg(tl, 0.8, 1.05)) if tl > 0.66 else 0, frame), 1.03, 540, 960)

SNAP = 2.22
def s4(tl, frame, sd):        # HIDDEN SPRING: the gold fork is folded under the belly, then snaps down and flings it
    img = CLOSE.copy()
    d = ImageDraw.Draw(img)
    gy = 1146; fx = 470
    if tl < SNAP:
        wind = ease(seg(tl, SNAP - 0.45, SNAP))
        d.ellipse([fx - 300, 1120, fx + 300, 1166], fill=(190, 210, 238))
        glow(img, fx - 40, 1060, 250, (255, 214, 90), 0.55 + 0.25 * math.sin(tl * 8))
        put(img, frame, 'spring', fx + 4 * wind * math.sin(tl * 70), gy, 1.12, sq=0.12 * wind)
        a = ease_back(seg(tl, 0.55, 0.85))
        if a > 0.2:
            d.line([(760, 1118), (606, 1094 + 8 * math.sin(tl * 7))], fill=OUT, width=18, joint='curve')
            d.line([(760, 1118), (606, 1094 + 8 * math.sin(tl * 7))], fill=HL, width=9, joint='curve')
        tag(img, 850, 1120, 'THE SPRING', col=HL, s=0.95 * a)
        img = camera(img, lerp(1.0, 1.10, ease(seg(tl, 0.2, 1.3))), 540, 1000)
    else:
        q = tl - SNAP; u = ease_out(seg(q, 0, 0.95)) ; fall = ease_in(seg(q, 0.95, 1.9))
        y = gy - 370 * u + 130 * fall; x = lerp(fx, 640, seg(q, 0, 1.5))
        for j in range(9):                                   # snow puff
            a = math.pi * (0.06 + 0.11 * j); r = 60 + 300 * ease_out(seg(q, 0, 0.5)); z = 26 * (1 - seg(q, 0.25, 0.75))
            if z > 2: d.ellipse([fx - 60 + r * math.cos(a) - z, gy - r * 0.5 * math.sin(a) - z, fx - 60 + r * math.cos(a) + z, gy - r * 0.5 * math.sin(a) + z], fill=WHITE, outline=(150, 176, 216), width=4)
        for k in range(1, 8):                                # dotted trail
            yy = gy - 30 - 62 * k
            if yy > y + 130: d.ellipse([lerp(fx, x, k / 9) - 60 - 9, yy - 9, lerp(fx, x, k / 9) - 60 + 9, yy + 9], fill=(120, 150, 204))
        w = lerp(300, 130, u); d.ellipse([x - w, 1130, x + w, 1160], fill=(190, 210, 238))
        put(img, frame, 'jump', x, y, lerp(1.12, 0.78, u), rot=-360 * ease(seg(q, 0.18, 1.35)) + 10)
        tag(img, 800, 1085, 'A FEW INCHES!', col=HL, s=1.0 * ease_back(seg(q, 0.55, 0.85)))
        img = camera(shake(img, 14 * (1 - seg(q, 0, 0.3)), frame), 1.04, 540, 960)
    if tl < SNAP: overlay(img, 'HIDDEN SPRING', ease_back(seg(tl, 0.05, 0.35)), size=98)
    else: overlay(img, 'SNAP!', ease_back(seg(tl, SNAP, SNAP + 0.18)), size=150)
    return img

def s_last(tl, frame, sd):    # dirty-looking snow; the lens swings in over it and the Fuzz gasps, then frame one again (loop seam)
    img = WIDE.copy()
    p = tl - sd
    specks(img, p)
    f = min(1.0, ease_back(seg(tl, 0.1, 0.4))) * (1 - ease(seg(tl, sd - 0.62, sd - 0.38)))
    if f > 0.01:                                             # the Fuzz leans in from the right edge
        paste(img, (FUZZ_H if tl < 1.05 else FUZZ_S)[boil(frame)], lerp(1260, 905, f), 690 + 8 * math.sin(tl * 7), 1.0, rot=lerp(0, 12, f))
    u = ease(seg(tl, 0.75, 1.3))
    if u > 0: lens(img, frame, p, x=lerp(1500, LX, u), y=lerp(1750, LY, u), s=lerp(0.8, 1.0, u))
    return img

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = [(A.pop(), 0.12 + k * 0.33 + 0.07 * (k % 3), 0.14, -0.6 + 0.4 * (k % 4)) for k in range(9)]       # specks popping
    sfx += [(A.boing(), 0.9, 0.22, 0), (A.boing(), 2.05, 0.18, 0)]
    sfx += [(A.pop(), B[1] + 0.1, 0.26, 0), (A.chime(), B[1] + 0.95, 0.16, 0.3), (A.whoosh(0.4, False), B[1] + 1.7, 0.24, 0),
            (A.thud(), B[1] + 2.1, 0.36, 0.1), (A.boing(), B[1] + 2.5, 0.20, 0.5), (A.pop(), B[1] + 3.1, 0.22, 0.2)]
    sfx += [(A.tick(300 + 40 * k, 0.05, 0.4), B[2] + 0.05 + k * 0.08, 0.14, 0) for k in range(7)] + [(A.stamp(), B[2] + 0.66, 0.34, 0)]
    sfx += [(A.chime(1318.5), B[3] + 0.55, 0.20, 0.3)]
    sfx += [(A.tick(500 + 70 * k, 0.04, 0.4), B[3] + SNAP - 0.45 + k * 0.06, 0.13, 0) for k in range(7)]
    sfx += [(A.boing(), B[3] + SNAP, 0.46, 0), (A.whoosh(0.8), B[3] + SNAP + 0.02, 0.28, 0), (A.sparkles(), B[3] + SNAP + 0.6, 0.16, 0.2)]
    sfx += [(A.pop(), B[4] + 0.15, 0.24, 0.6), (A.whoosh(0.5), B[4] + 0.78, 0.26, 0.4), (A.pop(), B[4] + 0.4, 0.13, -0.5), (A.pop(), B[4] + 1.5, 0.13, 0.3)]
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
