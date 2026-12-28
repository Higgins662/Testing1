"""Ep 77 Tongue Nose (daily run Dec 23, 2026): template v2 loop, Fenrir, folk, for Dec 28.
Snakes flick their tongues to pick up scent molecules and carry them to the vomeronasal (Jacobson's) organs, which open
into the mouth through tiny holes in the palate; the tongue itself doesn't smell, and snakes have no taste buds on it
(Kurt Schwenk, UConn, in The Conversation / EarthSky, Jul 9, 2021; KQED Deep Look, May 9, 2023). Each tip of the fork
delivers to its own organ, so the brain can tell which side smells stronger: "smelling in stereo" (Schwenk; Science
1994, doi 10.1126/science.263.5153.1573)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep77'
STYLE = 'folk'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SMELLING', 'TONGUE.'], 1: ['FLICK', 'SCENT'],
                                                    2: ["CAN'T", 'SMELL'], 3: ['ROOF', 'MOUTH.'],
                                                    4: ['TWO', 'TIPS', 'STRONGER.'], 5: ['RUDE.', 'CLOSER:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "SMELLING YOU?!"
CORNER_FUZZ = 'shock'
SERIES = None
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None   # follow prompt while the answer line plays

GRN = (112, 184, 92)
GRN_D = (70, 132, 62)
SPOT = (54, 104, 50)
BELLY = (236, 222, 146)
TONGUE = (222, 44, 76)
TONGUE_D = (160, 24, 52)
MOUTH = (120, 30, 46)
LOGC = (150, 98, 60)
LOGC_D = (110, 70, 44)
SCENTS = [(255, 150, 200), (160, 230, 255), (255, 226, 120), (190, 255, 170)]
XR = (16, 30, 44)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.02: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, int(46 * s))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

# ------------------------------------------------------------ backgrounds
def _forest():
    img = bg_canvas([(0, (70, 140, 130)), (0.45, (120, 180, 140)), (0.6, (150, 170, 110)), (1, (110, 86, 60))],
                    glows=[(700, 700, 520, (255, 240, 190), 0.45), (200, 300, 260, (200, 255, 220), 0.25)])
    def fn(pen):
        for k, x in enumerate((60, 300, 980)):                       # tree trunks far back
            pen.poly([(x - 50, -20), (x + 50, -20), (x + 70, 1100), (x - 70, 1100)], (96, 120, 96), w=0, outline=None, amp=1)
        rng = random.Random(5)
        for _ in range(16):                                           # ferns
            x, y = rng.uniform(0, 1080), rng.uniform(980, 1120)
            for j in range(5):
                a = math.radians(-150 + j * 30)
                pen.line([(x, y), (x + 90 * math.cos(a), y + 70 * math.sin(a))], (70, 140, 80), 7, amp=0.8)
        pen.poly([(-40, 1080), (1120, 1080), (1120, 1960), (-40, 1960)], (124, 94, 64), w=6, amp=1.2)   # forest floor
        for _ in range(60):                                           # fallen leaves
            x, y = rng.uniform(0, 1080), rng.uniform(1100, 1900)
            pen.ell(x, y, rng.uniform(14, 24), rng.uniform(7, 11), rot=rng.uniform(0, 180),
                    fill=rng.choice([(206, 120, 60), (230, 170, 70), (160, 90, 50)]), w=3, amp=0.4)
        # the mossy log
        pen.poly(capsule(-60, 1090, 1000, 1090, 92), LOGC, w=7, amp=1.4)
        pen.ell(1000, 1090, 56, 92, fill=(214, 170, 120), w=6, amp=0.8)
        for r in (40, 24, 10):
            pen.ell(1000, 1090, r * 0.6, r, fill=None, outline=LOGC_D, w=3, amp=0.4)
        for k in range(9):
            x = 40 + k * 110
            pen.line([(x, 1060), (x + 70, 1070)], LOGC_D, 4, amp=0.5)
        for k in range(7):                                            # moss
            pen.ell(80 + k * 140, 1006, 60, 18, fill=(110, 170, 80), w=4, amp=0.6)
        pen.ell(120, 1170, 36, 18, fill=(230, 80, 70), w=4, amp=0.4)   # a little mushroom
        pen.poly([(112, 1172), (128, 1172), (130, 1210), (110, 1210)], (250, 240, 220), w=4, amp=0.3)
    return make_sprite(W, H, fn, seed=2, base=img)
FOREST = _forest()

XLAB = downsample(bg_canvas([(0, (20, 34, 50)), (1, (10, 18, 30))], glows=[(540, 820, 620, (40, 110, 140), 0.6)]), W, H)

def _ground():                                    # top view, for the stereo scene
    img = bg_canvas([(0, (150, 120, 84)), (1, (118, 90, 62))], glows=[(540, 800, 600, (255, 230, 180), 0.3)])
    def fn(pen):
        rng = random.Random(11)
        for _ in range(80):
            x, y = rng.uniform(0, 1080), rng.uniform(0, 1920)
            pen.ell(x, y, rng.uniform(12, 22), rng.uniform(6, 10), rot=rng.uniform(0, 180),
                    fill=rng.choice([(206, 120, 60), (230, 170, 70), (160, 110, 70)]), w=3, amp=0.4)
        for _ in range(40):
            pen.ell(rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(5, 10), rng.uniform(4, 8),
                    fill=(100, 76, 54), outline=None, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
GROUND = _ground()

# ------------------------------------------------------------ sprites
SW, SH = 760, 620                                  # snake, side view, head up and facing right
SNOUT = (690, 214)

def snake(pen):
    pts = []
    for i in range(60):                            # body path: tail coil on the left, up the neck to the head
        u = i / 59
        x = lerp(80, 560, u) + 60 * math.sin(u * 7.0) * (1 - u)
        y = lerp(560, 250, ease(u ** 1.4)) + 40 * math.cos(u * 6.0) * (1 - u) ** 2
        pts.append((x, y))
    shapes = [ellpts(x, y, lerp(22, 54, min(1, i / 20)) * (1 if i < 50 else lerp(1, 0.85, (i - 50) / 9)),
                     lerp(22, 54, min(1, i / 20)) * (1 if i < 50 else lerp(1, 0.85, (i - 50) / 9)), n=24)
              for i, (x, y) in enumerate(pts) if i % 2 == 0]
    shapes.append(ellpts(604, 214, 98, 60, rot=-8))
    pen.silhouette(shapes, GRN, w=4, amp=0.8)
    for i in range(6, 56, 6):                      # belly stripe
        x, y = pts[i]
        r = lerp(22, 54, min(1, i / 20))
        pen.ell(x + 8, y + r * 0.55, r * 0.7, r * 0.32, fill=BELLY, outline=None, amp=0.3)
    for i in range(4, 56, 5):                      # back diamonds
        x, y = pts[i]
        r = lerp(22, 54, min(1, i / 20))
        pen.poly([(x, y - r * 0.75), (x + r * 0.35, y - r * 0.35), (x, y + r * 0.05), (x - r * 0.35, y - r * 0.35)],
                 SPOT, outline=None, amp=0.3)
    pen.ell(590, 188, 46, 22, rot=-8, fill=GRN_D, outline=None, amp=0.4)      # brow
    pen.ell(616, 192, 22, 22, fill=(255, 236, 120), w=4, amp=0.3)              # eye
    pen.ell(618, 192, 6, 18, fill=OUT, outline=None, amp=0.1)
    pen.dot(612, 184, 5, (255, 255, 255))
    pen.dot(676, 196, 5, OUT)                                                  # nostril
    pen.line([(540, 236), (600, 244), (688, 222)], OUT, 4, amp=0.3)            # smiling mouth line
SNAKE = [make_sprite(SW, SH, snake, seed=s) for s in (1, 2, 3)]

def headtop(pen):                                  # canvas 400x620: top view, pointing up, neck to the bottom
    pen.silhouette([capsule(200, 300, 200, 640, 70), ellpts(200, 230, 120, 150)], GRN, w=4, amp=0.8)
    for k in range(5):
        pen.poly([(200, 330 + k * 60), (226, 356 + k * 60), (200, 382 + k * 60), (174, 356 + k * 60)], SPOT, outline=None, amp=0.3)
    for ex in (100, 300):
        pen.ell(ex, 190, 26, 30, fill=(255, 236, 120), w=4, amp=0.3)
        pen.ell(ex, 190, 6, 20, fill=OUT, outline=None, amp=0.1)
    pen.dot(176, 100, 6, OUT); pen.dot(224, 100, 6, OUT)
    pen.ell(200, 200, 60, 26, fill=GRN_D, outline=None, amp=0.4)
HEADTOP = [make_sprite(400, 620, headtop, seed=s) for s in (1, 2, 3)]

def mouse(pen):                                    # canvas 240x180
    pen.ell(132, 108, 80, 54, fill=(180, 180, 190), w=5, amp=0.6)
    pen.ell(70, 70, 34, 34, fill=(180, 180, 190), w=5, amp=0.4)
    pen.ell(70, 70, 18, 18, fill=(250, 180, 190), outline=None, amp=0.3)
    pen.ell(46, 112, 36, 28, fill=(190, 190, 200), w=5, amp=0.4)
    pen.dot(36, 106, 6, OUT); pen.dot(12, 116, 6, (240, 130, 150))
    pen.line([(210, 120), (236, 150), (226, 172)], (240, 160, 170), 5, amp=0.4)
MOUSE = [make_sprite(240, 180, mouse, seed=s) for s in (1, 2, 3)]

def nose(pen):                                     # canvas 260x240: a cartoon nose, the "no nose here" icon
    pen.poly([(130, 20), (170, 140), (220, 170), (200, 214), (60, 214), (40, 170), (90, 140)], (250, 196, 170), w=6, amp=0.8)
    pen.ell(96, 196, 20, 12, fill=(140, 80, 70), outline=None, amp=0.2)
    pen.ell(164, 196, 20, 12, fill=(140, 80, 70), outline=None, amp=0.2)
NOSE = [make_sprite(260, 240, nose, seed=s) for s in (1, 2, 3)]

def cutaway(pen):                                  # canvas 1000x700: side cutaway of the head, snout to the right, mouth open
    pen.silhouette([ellpts(430, 330, 380, 230), capsule(80, 380, -60, 420, 160)], GRN, w=5, amp=1)
    pen.poly([(980, 300), (330, 330), (980, 440)], OUT, outline=None, amp=0.3)              # gap of the open mouth
    pen.poly([(960, 312), (350, 338), (960, 428)], MOUTH, w=5, amp=0.6)                     # mouth inside
    pen.line([(350, 338), (960, 312)], (240, 170, 170), 8, amp=0.4)                         # palate edge
    pen.ell(470, 250, 42, 42, fill=(255, 236, 120), w=5, amp=0.3)                           # eye
    pen.ell(472, 250, 10, 32, fill=OUT, outline=None, amp=0.1)
    pen.dot(860, 270, 9, OUT)                                                               # nostril
    pen.ell(430, 160, 180, 40, fill=GRN_D, outline=None, amp=0.5)
CUT = [make_sprite(1000, 700, cutaway, seed=s) for s in (1, 2, 3)]
CUT_ORGAN = (720, 300)                             # smell spot just above the palate, in sprite coords
CUT_MOUTH = (880, 372)

FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ tongue
def draw_tongue(img, x, y, length, spread, wave, scale=1.0, ang=0.0, width=9):
    """forked tongue from (x, y) along angle ang (deg, 0 = right): stem, then two tips that spread apart"""
    if length < 4: return None
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    stem = length * 0.68
    pts = []
    for i in range(9):
        u = i / 8
        off = wave * 18 * scale * math.sin(u * 3.0) * u
        pts.append((x + ux * stem * u + nx * off, y + uy * stem * u + ny * off))
    d = ImageDraw.Draw(img)
    fx, fy = pts[-1]
    tips = []
    for sgn in (-1, 1):
        tl = length * 0.36
        tx = fx + ux * tl + nx * sgn * spread * scale
        ty = fy + uy * tl + ny * sgn * spread * scale
        tips.append((tx, ty))
    w = max(3, int(width * scale))
    d.line(pts, fill=OUT, width=w + 6, joint='curve')
    for tx, ty in tips:
        d.line([(fx, fy), (tx, ty)], fill=OUT, width=int(w * 0.8) + 6)
    d.line(pts, fill=TONGUE, width=w, joint='curve')
    for tx, ty in tips:
        d.line([(fx, fy), (tx, ty)], fill=TONGUE, width=int(w * 0.8))
        d.ellipse([tx - w * 0.4, ty - w * 0.4, tx + w * 0.4, ty + w * 0.4], fill=TONGUE)
    return tips

PER = 1.1                                          # one flick cycle (s)
def flick(tau):
    """tongue length 0..1, tip spread and wave for a time tau; frame 0 (tau = 0) is mid-flick, tongue out"""
    c = frac(tau / PER + 0.42)
    out = ease(seg(c, 0.0, 0.16)) * (1 - ease(seg(c, 0.72, 0.86)))
    wave = math.sin(c * 2 * math.pi * 4.0) * out
    spread = lerp(10, 34, out) + 8 * math.sin(c * 2 * math.pi * 4.0 + 1.2) * out
    return out, spread, wave

def scent_dots(img, tx, ty, tau, n=16, src=(1140, 640), strength=1.0, size=11):
    """scent specks drift in from src and disappear onto the tongue tip at (tx, ty)"""
    rng = random.Random(4)
    for i in range(n):
        ph = rng.random(); sy = rng.uniform(-260, 260); col = SCENTS[i % 4]; r = size * rng.uniform(0.7, 1.3)
        u = frac(tau / 2.4 + ph)
        x = lerp(src[0], tx, ease(u)) + 20 * math.sin(u * 9 + i)
        y = lerp(src[1] + sy, ty, ease(u)) + 16 * math.cos(u * 7 + i)
        a = strength * min(1, u * 5) * (1 - seg(u, 0.9, 1.0))
        if a > 0.05:
            ImageDraw.Draw(img).ellipse([x - r, y - r, x + r, y + r], fill=col + (int(220 * a),), outline=OUT + (int(160 * a),), width=2)

# ------------------------------------------------------------ the snake on its log (frame one and the loop seam)
SX, SY, SS = 430, 710, 1.25

def forest_scene(img, frame, tau):
    sway = 6 * math.sin(tau * 2.2)
    paste(img, SNAKE[boil(frame)], SX, SY + sway * 0.4, SS, rot=sway * 0.25)
    dx, dy = (SNOUT[0] - SW / 2) * SS, (SNOUT[1] - SH / 2) * SS
    r = math.radians(sway * 0.25)                                  # PIL rotates counterclockwise
    hx = SX + dx * math.cos(r) + dy * math.sin(r)
    hy = SY + sway * 0.4 - dx * math.sin(r) + dy * math.cos(r)
    out, spread, wave = flick(tau)
    tips = draw_tongue(img, hx - 6 * SS, hy + 6 * SS, 150 * SS * out, spread, wave, scale=SS)
    tx, ty = (tips[0][0] + tips[1][0]) / 2 if tips else hx + 160, (tips[0][1] + tips[1][1]) / 2 if tips else hy
    scent_dots(img, tx, ty, tau)
    return tx, ty

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the snake on a log flicks its tongue into drifting scent; then zoom on the tips
    img = FOREST.copy()
    tx, ty = forest_scene(img, frame, tl)
    z = ease(seg(tl, starts[1] - 0.1, starts[1] + 1.0))
    if z > 0:
        for j in range(3):
            sparkle(img, tx + 30 + j * 26, ty - 40 + j * 34, 16 * math.sin(math.pi * frac(tl * 1.3 + j * 0.3)))
        img = camera(img, lerp(1.0, 1.7, z), lerp(540, tx - 40, z), lerp(960, ty + 120, z))
    overlay(img, 'SCENT GRAB!', ease_back(seg(tl, 3.15, 3.45)))
    return img

def s2(tl, frame, sd):        # the but: the tongue on its own, a nose icon pops up and gets a big red X
    img = XLAB.copy()
    out, spread, wave = 1.0, 30 + 6 * math.sin(tl * 9), 0.4 * math.sin(tl * 10)
    tips = draw_tongue(img, 40, 900, 760, spread, wave, scale=2.6, width=12)
    if tips:
        for k, (tx, ty) in enumerate(tips):                       # scent specks stuck on the tips
            for j in range(4):
                c = SCENTS[(k + j) % 4]
                px, py = tx - 10 + 22 * math.cos(j * 1.7), ty + 22 * math.sin(j * 1.7)
                ImageDraw.Draw(img).ellipse([px - 12, py - 12, px + 12, py + 12], fill=c, outline=OUT, width=2)
    n = ease_back(seg(tl, 0.15, 0.45))
    paste(img, NOSE[boil(frame)], 540, 600, 1.0 * n, rot=6 * math.sin(tl * 6))
    x = ease_back(seg(tl, 0.7, 0.95))
    if x > 0.02:
        d = ImageDraw.Draw(img)
        r = 130 * x
        for a, b in (((-r, -r), (r, r)), ((-r, r), (r, -r))):
            d.line([(540 + a[0], 600 + a[1]), (540 + b[0], 600 + b[1])], fill=OUT, width=int(38 * x))
            d.line([(540 + a[0], 600 + a[1]), (540 + b[0], 600 + b[1])], fill=(230, 50, 50), width=int(26 * x))
    overlay(img, "CAN'T SMELL?!", ease_back(seg(tl, 0.05, 0.35)), y=300)
    return img

def s3(tl, frame, sd):        # IN THE ROOF: cutaway head; the tongue pulls in and the specks fly up to the smell spot
    img = XLAB.copy()
    cx, cy, s = 470, 800, 1.0
    paste(img, CUT[boil(frame)], cx, cy, s)
    mx, my = cx + (CUT_MOUTH[0] - 500) * s, cy + (CUT_MOUTH[1] - 350) * s
    ox, oy = cx + (CUT_ORGAN[0] - 500) * s, cy + (CUT_ORGAN[1] - 350) * s
    back = ease(seg(tl, 0.1, 0.9))
    draw_tongue(img, mx - 360 * back, my, lerp(300, 120, back), 26, 0.2 * math.sin(tl * 8), scale=1.2)
    g = ease(seg(tl, 0.9, 1.7))
    glow(img, ox, oy, 110, (255, 220, 120), 0.2 + 0.7 * g)
    rng = random.Random(8)
    for i in range(10):                                           # specks rise from the tongue to the spot
        u = clamp((tl - 0.6 - i * 0.08) / 0.8, 0, 1)
        if 0 < u < 1:
            sx0, sy0 = mx - 360 * back + lerp(260, 60, back) + rng.uniform(-30, 30), my + rng.uniform(-20, 20)
            px, py = lerp(sx0, ox, ease(u)), lerp(sy0, oy, ease(u)) - 50 * math.sin(math.pi * u)
            c = SCENTS[i % 4]
            ImageDraw.Draw(img).ellipse([px - 11, py - 11, px + 11, py + 11], fill=c, outline=OUT, width=2)
    d = ImageDraw.Draw(img)
    a = ease_back(seg(tl, 1.0, 1.3))
    if a > 0.02:
        d.line([(ox + 20, oy - 40), (ox + 120 * a, oy - 230 * a)], fill=OUT, width=10)
        d.line([(ox + 20, oy - 40), (ox + 120 * a, oy - 230 * a)], fill=HL, width=6)
    tag(img, ox + 140, oy - 270, 'SMELL SPOT', col=HL, s=0.95 * a)
    for j in range(3):
        sparkle(img, ox - 50 + j * 50, oy - 30 + 20 * math.sin(j), 22 * math.sin(math.pi * seg(tl, 1.4 + j * 0.1, 2.2 + j * 0.1)))
    overlay(img, 'IN THE ROOF!', ease_back(seg(tl, 0.05, 0.35)), y=300)
    return img

def s4(tl, frame, sd):        # SMELL IN STEREO: top view; the left tip picks up more scent, the meter tips left, the head turns
    img = GROUND.copy()
    turn = ease(seg(tl, 1.5, 2.2))
    hx, hy = 540, 1000                                            # head center; nose 130 px above it
    paste(img, HEADTOP[boil(frame)], hx, hy + 70 * 0.85, 0.85, rot=22 * turn)
    a = math.radians(-90 - 22 * turn)
    tbx, tby = hx + 150 * math.cos(a), hy + 150 * math.sin(a)
    tips = draw_tongue(img, tbx, tby, 300, 70 + 10 * math.sin(tl * 10), 0.3 * math.sin(tl * 9), scale=1.0,
                       ang=-90 - 22 * turn, width=12)
    paste(img, MOUSE[boil(frame)], 170 + 12 * math.sin(tl * 3), 522, 0.9)   # below the follow prompt
    if tips:
        (lx, ly), (rx, ry) = sorted(tips)
        scent_dots(img, lx, ly, tl * 1.4, n=14, src=(170, 522), strength=1.0, size=12)
        scent_dots(img, rx, ry, tl * 1.4 + 0.5, n=3, src=(1000, 380), strength=0.8, size=9)
    d = ImageDraw.Draw(img)                                       # left / right scent meters
    fillL = ease(seg(tl, 0.3, 1.4)) * 0.9
    fillR = ease(seg(tl, 0.3, 1.4)) * 0.3
    for x, f, lab in ((110, fillL, 'L'), (970, fillR, 'R')):
        d.rounded_rectangle([x - 40, 700, x + 40, 1060], 18, fill=(250, 244, 230), outline=OUT, width=5)
        d.rounded_rectangle([x - 30, 1050 - 340 * f, x + 30, 1050], 12, fill=(255, 150, 200) if lab == 'L' else (160, 230, 255))
        d.text((x, 650), lab, font=font(FONT_CAP, 70), fill=HL, anchor='mm', stroke_width=8, stroke_fill=OUT)
    if turn > 0.6:
        for j in range(3):
            sparkle(img, 200 + j * 40, 462 + j * 30, 20 * math.sin(math.pi * seg(tl, 2.0 + j * 0.1, 2.6 + j * 0.1)))
    overlay(img, 'SMELL IN STEREO', ease_back(seg(tl, 0.05, 0.35)), y=270, size=96)
    return img

def s_last(tl, frame, sd):    # back on the log: the Fuzz pops up behind it, gapes at the tongue, ducks, and the scene plays into frame one
    img = FOREST.copy()
    f = ease_back(seg(tl, 0.15, 0.5)) * (1 - ease(seg(tl, sd - 1.0, sd - 0.55)))
    if f > 0.01:
        paste(img, FUZZ_W[boil(frame)], 860, lerp(1120, 900, f) - 12 * abs(math.sin(tl * 7)), 0.75)
    forest_scene(img, frame, tl - sd)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = []
    t = 0.0
    while t < DUR:                                                # a soft flick on every tongue cycle in the log scenes
        c0 = (math.floor(t / PER + 0.42) - 0.42) * PER
        ft = c0 + PER if c0 < t else c0
        if ft < B[1] or ft > B[4]:
            sfx.append((A.whoosh(0.25), ft, 0.14, 0.3))
        t = ft + 0.01
    sfx += [(A.sparkles(), starts[1] + 0.4, 0.25, 0.3)]
    sfx += [(A.pop(), B[1] + 0.2, 0.3, 0), (A.scribble(), B[1] + 0.75, 0.3, 0.3), (A.boing(), B[1] + 0.85, 0.22, 0)]
    sfx += [(A.whoosh(0.6), B[2] + 0.1, 0.3, -0.2), (A.chime(), B[2] + 1.1, 0.3, 0.2), (A.sparkles(), B[2] + 1.5, 0.25, 0)]
    sfx += [(A.tick(1400, 0.06, 0.4), B[3] + 0.4 + k * 0.22, 0.16, -0.3) for k in range(5)]
    sfx += [(A.whoosh(0.5, False), B[3] + 1.5, 0.25, -0.4), (A.pop(), B[3] + 2.0, 0.25, -0.4)]
    sfx += [(A.pop(), B[4] + 0.2, 0.3, 0.4)]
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
