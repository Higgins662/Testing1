"""Ep 59 Just Once (standard): at dozens of nests in western Oregon, red-winged blackbirds struck model gopher snakes
more than 80 times but a model rattlesnake just once. Rattlesnakes were largely wiped out west of the Cascades in the
1800s, so these birds have likely never met one. They still swooped at the rattler models; why they held back is unknown.
Source: Lawson et al., Behavioral Ecology (Jul 29, 2026), doi 10.1093/beheco/arag089; OSU release on EurekAlert (Aug 11, 2026)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep59'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.2, 1: 0.34, 2: 0.26, 3: 0.3, 4: 0.34, 5: 0.36}, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['80'], 1: ['JUST', 'ONCE.'], 2: ['DIVE-BOMB'],
                                                    3: ['FAKE', 'SNAKES'], 4: ['1800S,', 'NEVER'], 5: ['SWOOPED', "WOULDN'T"],
                                                    6: ['NOBODY', 'RATTLE.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = '80 HITS VS. 1'
SERIES = None

BIRD = (34, 32, 40)
BIRD_L = (70, 68, 80)
RED = (220, 40, 40)
YEL = (250, 210, 90)
BEAK = (90, 90, 100)
GOPH = (214, 178, 112)
GOPH_D = (140, 96, 56)
RATT = (176, 164, 120)
RATT_D = (96, 84, 60)
RATTLE = (222, 204, 160)
NEST = (150, 112, 70)
NEST_D = (110, 80, 48)
EGG = (170, 214, 232)
REED = (98, 132, 64)
CAT = (120, 80, 50)
DENIM = (78, 110, 160)
PAPER = (252, 244, 226)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
GY = 900                                             # ground / water line
def _marsh():
    img = bg_canvas([(0, (120, 180, 230)), (0.4, (190, 222, 240)), (0.58, (236, 238, 214)), (1, (120, 150, 90))],
                    glows=[(220, 360, 300, (255, 246, 200), 0.5)])
    def fn(pen):
        pen.ell(220, 360, 70, 70, fill=(255, 226, 120), w=5, amp=0.5)
        pen.ell(760, 300, 120, 40, fill=(252, 252, 252), w=4, amp=1.2)
        pen.ell(860, 280, 80, 34, fill=(252, 252, 252), w=4, amp=1.2)
        pen.poly([(-40, 660), (260, 610), (600, 640), (1120, 600), (1120, 760), (-40, 760)], (130, 160, 120), w=5, amp=1.5)  # far trees
        pen.poly([(-40, 760), (1120, 740), (1120, GY + 10), (-40, GY + 10)], (110, 150, 170), w=5, amp=1.2)                  # pond
        pen.poly([(-40, GY), (300, GY - 20), (700, GY), (1120, GY - 16), (1120, 1960), (-40, 1960)], (116, 150, 76), w=6, amp=1.4)
        rng = random.Random(6)
        for _ in range(80):
            x, y = rng.uniform(0, 1080), rng.uniform(GY + 20, 1900)
            pen.line([(x, y), (x + rng.uniform(-8, 8), y - rng.uniform(16, 34))], (88, 124, 56), 3, amp=0.3)
        for k in range(9):                                                         # background cattails
            x = 40 + k * 125 + rng.uniform(-20, 20)
            top = rng.uniform(540, 640)
            pen.line([(x, GY + 10), (x + 6, top)], REED, 7, amp=0.6)
            pen.ell(x + 6, top + 30, 12, 36, fill=CAT, w=4, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=img)
MARSH = _marsh()

def _map():
    img = bg_canvas([(0, (230, 220, 190)), (1, (210, 196, 160))])
    def fn(pen):
        pen.poly([(140, 520), (900, 480), (940, 1300), (160, 1340)], (190, 214, 160), w=6, amp=2)                  # land
        pen.poly([(140, 520), (240, 520), (260, 1340), (160, 1340)], (150, 196, 220), w=5, amp=1.6)                # coast
        pen.line([(560, 500), (600, 760), (580, 1000), (620, 1320)], (130, 110, 90), 10, amp=1.2)                 # mountains line
        for k in range(6):
            y = 560 + k * 130
            pen.poly([(570 + 10 * math.sin(k), y + 40), (600, y - 30), (630, y + 40)], (150, 130, 110), w=4, amp=0.5)
    return make_sprite(W, H, fn, seed=4, base=img)
MAP = _map()

# ------------------------------------------------------------ sprites
def bird(pen, wing='down', puff=False, head='fwd'):
    """red-winged blackbird facing right, canvas 340x280; body centre (160, 150)"""
    pen.poly([(70, 150), (10, 120), (14, 180)], BIRD, w=5, amp=0.5)                         # tail
    pen.ell(160, 150, 96 if puff else 86, 58 if puff else 50, fill=BIRD, w=5)
    pen.ell(246, 112, 46, 42, fill=BIRD, w=5)                                               # head
    if head == 'tilt':
        pen.poly([(284, 112), (326, 124), (284, 134)], BEAK, w=4, amp=0.3)
    else:
        pen.poly([(284, 104), (330, 114), (284, 126)], BEAK, w=4, amp=0.3)
    pen.dot(258, 104, 8, (250, 250, 250)); pen.dot(260, 104, 4, BIRD)
    if wing == 'up':
        pen.poly([(110, 146), (130, 90), (170, 40), (220, 14), (236, 40), (214, 96), (196, 146)], BIRD_L, w=5, amp=0.6)
        pen.ell(178, 104, 26 if puff else 20, 17 if puff else 13, rot=-50, fill=RED, w=3, amp=0.3)
        pen.line([(160, 126), (190, 132)], YEL, 6, amp=0.2)
    else:
        pen.ell(150, 140, 66, 32, rot=-8, fill=BIRD_L, w=5, amp=0.6)
        pen.ell(160, 128, 30 if puff else 22, 18 if puff else 13, fill=RED, w=3, amp=0.3)
        pen.line([(136, 142), (184, 144)], YEL, 6, amp=0.2)
    pen.line([(150, 200), (146, 236)], BEAK, 4, amp=0.2); pen.line([(176, 200), (180, 236)], BEAK, 4, amp=0.2)
def bset(**kw):
    return [make_sprite(340, 280, lambda p: bird(p, **kw), seed=s) for s in (1, 2, 3)]
B_UP, B_DOWN = bset(wing='up'), bset(wing='down')
B_PUFF_UP, B_PUFF = bset(wing='up', puff=True), bset(wing='down', puff=True)
B_TILT = bset(wing='down', head='tilt')

def snake(pen, kind='gopher', wheels=False):
    """stitched toy snake, head right, canvas 600x220"""
    col, dark = (GOPH, GOPH_D) if kind == 'gopher' else (RATT, RATT_D)
    pts = [(40 + i * 25, 120 + 34 * math.sin(i * 0.55)) for i in range(20)]
    for i, (x, y) in enumerate(pts):
        r = 22 + 6 * math.sin(math.pi * i / 19)
        pen.ell(x, y, r, r, fill=col, outline=None, amp=0.3)
    pen.line(pts, OUT, 3, amp=0.4)
    for i, (x, y) in enumerate(pts[2:-2:2]):                                                  # pattern
        if kind == 'gopher':
            pen.ell(x, y, 12, 10, fill=dark, outline=None, amp=0.3)
        else:
            pen.poly([(x - 12, y), (x, y - 14), (x + 12, y), (x, y + 14)], dark, outline=None, amp=0.3)
    for (x, y) in pts[1::3]:                                                                   # stitches
        pen.line([(x - 6, y - 26), (x + 6, y - 20)], (250, 240, 220), 3, amp=0.2)
    hx, hy = pts[-1]
    if kind == 'gopher':
        pen.ell(hx + 34, hy - 4, 40, 28, fill=col, w=5, amp=0.5)
    else:
        pen.poly([(hx + 4, hy - 30), (hx + 74, hy - 8), (hx + 74, hy + 4), (hx + 4, hy + 26)], col, w=5, amp=0.5)
    pen.dot(hx + 44, hy - 10, 9, (250, 250, 250)); pen.line([(hx + 38, hy - 14), (hx + 50, hy - 6)], OUT, 3, amp=0.1)
    pen.line([(hx + 38, hy - 6), (hx + 50, hy - 14)], OUT, 3, amp=0.1)                         # button eye (stitched x)
    tx, ty = pts[0]
    if kind == 'rattler':
        for k in range(4):
            pen.ell(tx - 14 - k * 16, ty - 6 - k * 6, 12 - k, 10, fill=RATTLE, w=4, amp=0.3)
    if wheels:
        for (x, y) in (pts[3], pts[16]):
            pen.ell(x, y + 40, 18, 18, fill=(80, 80, 90), w=4, amp=0.3)
            pen.dot(x, y + 40, 5, (200, 200, 210))
def sset(**kw):
    return [make_sprite(600, 220, lambda p: snake(p, **kw), seed=s) for s in (1, 2, 3)]
GOPHER, RATTLER = sset(kind='gopher'), sset(kind='rattler')
GOPHER_W, RATTLER_W = sset(kind='gopher', wheels=True), sset(kind='rattler', wheels=True)

def silhouette(pen):                                  # real-rattlesnake silhouette for the 1800s beat, canvas 600x220
    pts = [(40 + i * 25, 120 + 34 * math.sin(i * 0.55)) for i in range(20)]
    for i, (x, y) in enumerate(pts):
        pen.ell(x, y, 22, 22, fill=(70, 60, 60), outline=None, amp=0.3)
    hx, hy = pts[-1]
    pen.poly([(hx + 4, hy - 30), (hx + 74, hy - 8), (hx + 74, hy + 4), (hx + 4, hy + 26)], (70, 60, 60), outline=None, amp=0.5)
    for k in range(4):
        pen.ell(pts[0][0] - 14 - k * 16, pts[0][1] - 6 - k * 6, 12 - k, 10, fill=(70, 60, 60), outline=None, amp=0.3)
SIL = [make_sprite(600, 220, silhouette, seed=s) for s in (1, 2, 3)]

def nest(pen):                                        # reed nest with blue eggs, canvas 360x320
    pen.line([(60, 318), (80, 20)], REED, 9, amp=0.6); pen.line([(300, 318), (280, 30)], REED, 9, amp=0.6)
    pen.ell(180, 150, 130, 50, fill=NEST_D, w=5, amp=0.8)
    for k in range(3):
        pen.ell(140 + k * 40, 140, 24, 30, fill=EGG, w=4, amp=0.3)
        pen.dot(136 + k * 40, 132, 4, (90, 110, 140))
    pen.poly([(50, 150), (310, 150), (280, 240), (80, 240)], NEST, w=5, amp=1.0)
    for k in range(6):
        pen.line([(70 + k * 40, 160), (100 + k * 36, 232)], NEST_D, 3, amp=0.5)
NEST_S = [make_sprite(360, 320, nest, seed=s) for s in (1, 2, 3)]

def cattail_pocket(pen):                              # canvas 260x700: tall cattail with a denim pocket tied on
    pen.line([(130, 700), (134, 60)], REED, 10, amp=0.5)
    pen.ell(134, 100, 20, 60, fill=CAT, w=5, amp=0.4)
    pen.line([(70, 300), (190, 300)], (214, 184, 120), 5, amp=0.3)
    pen.poly([(40, 300), (220, 300), (212, 430), (130, 456), (48, 430)], DENIM, w=5)
    pen.line([(44, 326), (216, 326)], (226, 180, 100), 3, amp=0.4)
CATPOCK = [make_sprite(260, 700, cattail_pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def signpost(pen):                                    # canvas 520x420
    pen.poly([(240, 160), (280, 160), (284, 420), (236, 420)], (140, 100, 70), w=5, amp=0.5)
    pen.poly([(20, 40), (460, 40), (510, 110), (460, 180), (20, 180)], (250, 236, 200), w=6, amp=0.6)
    pen.text((240, 84), 'WESTERN', 58, (60, 90, 60))
    pen.text((240, 140), 'OREGON', 58, (60, 90, 60))
SIGN = [make_sprite(520, 420, signpost, seed=s) for s in (1, 2, 3)]

def cal(pen):                                         # calendar page, canvas 340x360
    pen.poly(rrect(20, 30, 320, 340, 18), (252, 248, 240), w=6, amp=0.6)
    pen.poly([(20, 30), (320, 30), (320, 110), (20, 110)], (180, 90, 60), w=6, amp=0.4)
    pen.text((170, 230), '1800s', 92, (60, 50, 60))
CAL = [make_sprite(340, 360, cal, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ helpers
def fuzz_cat(img, frame, t, x=960, y=640, shock=False, bounce=0.0):
    paste(img, CATPOCK[boil(frame)], x, y + 230, 0.9)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y + 4 * math.sin(t * 5) - bounce, 0.42)
    d = ImageDraw.Draw(img)
    s = 0.9; px, py = x, y + 230 - 350 * s + 300 * s
    d.polygon([(px - 81, py + 4), (px + 81, py + 4), (px + 74, py + 117), (px, py + 140), (px - 74, py + 117)], fill=DENIM, outline=OUT)
    d.line([(px - 78, py + 28), (px + 78, py + 28)], fill=(226, 180, 100), width=3)

def tally(img, x, y, n, u=1.0, col=(255, 255, 255)):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((x, y), n, font=font(FONT_CAP, int(92 * u)), fill=col, anchor='mm', stroke_width=9, stroke_fill=OUT)

def flap(frame):
    return (frame // 3) % 2 == 0

def puff(img, x, y, u):
    if u <= 0 or u >= 1: return
    d = ImageDraw.Draw(img)
    for k in range(7):
        a = k * 2 * math.pi / 7
        r = 30 + 90 * u
        rr = 26 * (1 - u)
        d.ellipse([x + r * math.cos(a) - rr, y + r * math.sin(a) - rr, x + r * math.cos(a) + rr, y + r * math.sin(a) + rr],
                  fill=(236, 232, 226), outline=OUT, width=3)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: bird bonks the toy gopher snake again and again; one tally on the rattler
    img = MARSH.copy()
    fuzz_cat(img, frame, tl, x=960, y=470, shock=tl < 1.8)
    paste(img, GOPHER[boil(frame)], 280, GY + 130, 0.84)
    paste(img, RATTLER[boil(frame)], 800, GY + 130, 0.84, flip=True)
    per = 0.42
    ph = (tl % per) / per
    bx, by = 330 + 30 * math.sin(tl * 2), GY - 110 + 150 * (1 - abs(math.cos(math.pi * ph)))
    paste(img, (B_UP if flap(frame) else B_DOWN)[boil(frame)], bx, by, 1.1, rot=-25 * math.sin(math.pi * ph))
    d = ImageDraw.Draw(img)
    if ph > 0.8:
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.5
            d.line([(400 + 40 * math.cos(a), GY + 90 + 40 * math.sin(a)), (400 + 80 * math.cos(a), GY + 90 + 80 * math.sin(a))],
                   fill=(255, 240, 190), width=6)
    count = min(80, int(4 + tl * 34))
    tally(img, 280, GY + 235, f'x{count}' + ('+' if count >= 80 else ''))
    tally(img, 800, GY + 235, 'x1', ease_back(seg(tl, 0.6, 0.9)), col=HL)
    return camera(img, lerp(1.1, 1.0, ease(seg(tl, 0, sd))), 540, 900)

def s2(tl, frame, sd):        # NEST GUARD: close-up, bird puffs its red shoulders beside the nest and scolds
    img = MARSH.copy()
    paste(img, NEST_S[boil(frame)], 330, 900, 1.6)
    puffed = tl > 0.4
    fr = (B_PUFF_UP if flap(frame) else B_PUFF) if puffed else B_DOWN
    paste(img, fr[boil(frame)], 720, 740 + 10 * math.sin(tl * 6), 1.6, rot=4 * math.sin(tl * 8))
    if puffed:
        d = ImageDraw.Draw(img)
        for k in range(3):
            u = seg((tl - 0.4) % 0.6, 0, 0.6)
            d.arc([930 - 40 - k * 30 - 40 * u, 610 - 40 - k * 30, 930 + 40 + k * 30 + 40 * u, 610 + 40 + k * 30], -40, 40,
                  fill=OUT, width=5)
    overlay(img, 'NEST GUARD', ease_back(seg(tl, 0.15, 0.45)))
    return camera(img, lerp(1.0, 1.08, ease(seg(tl, 0, sd))), 540, 800)

def s3(tl, frame, sd):        # FAKE SNAKES: signpost pops up; toy snakes on wheels roll in beside nests
    img = MARSH.copy()
    u = ease_back(seg(tl, 0.1, 0.5))
    paste(img, SIGN[boil(frame)], 540, lerp(1400, 640, u), 0.95)
    for k, (frames, x1, y) in enumerate([(GOPHER_W, 290, GY + 110), (RATTLER_W, 790, GY + 250)]):
        v = ease_out(seg(tl, 0.5 + k * 0.5, 1.4 + k * 0.5))
        x = lerp(-400 if k == 0 else 1500, x1, v)
        paste(img, frames[boil(frame)], x, y + 4 * math.sin(tl * 12), 0.72, flip=k == 1)
    for x in (140, 940):
        paste(img, NEST_S[boil(frame)], x, GY - 40, 0.7)
    overlay(img, 'FAKE SNAKES', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # NEVER MET ONE: 1800s calendar, a rattlesnake silhouette poofs; bird tilts its head
    img = MARSH.copy()
    half = sd * 0.5
    if tl < half:
        paste(img, CAL[boil(frame)], 540, 580, lerp(0.6, 1.0, ease_back(seg(tl, 0.05, 0.4))), rot=3 * math.sin(tl * 3))
        a = 1.0 - seg(tl, half - 0.9, half - 0.5)
        paste(img, SIL[boil(frame)], 540, GY + 140, 1.0, alpha=a)
        puff(img, 540, GY + 130, seg(tl, half - 0.9, half - 0.2))
    else:
        paste(img, RATTLER[boil(frame)], 700, GY + 150, 0.9, flip=True)
        paste(img, B_TILT[boil(frame)], 300, GY - 40, 1.4, rot=-14 + 6 * math.sin(tl * 2))
        q = ease_back(seg(tl, half + 0.2, half + 0.5))
        if q > 0.02:
            ImageDraw.Draw(img).text((440, GY - 280), '?', font=font(FONT_CAP, int(170 * q)), fill=HL, anchor='mm',
                                     stroke_width=10, stroke_fill=OUT)
    overlay(img, 'NEVER MET ONE', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # WON'T HIT -> MAYBE THE RATTLE?: swoop, pull up, again; question mark over the rattle
    img = MARSH.copy()
    t6 = starts[6] - B[4]
    paste(img, RATTLER[boil(frame)], 560, GY + 150, 1.0, flip=True)
    rx, ry = 560 + 270, GY + 150 - 20                     # rattle end (flipped: tail on the right)
    per = 1.6
    ph = (tl % per) / per
    bx = lerp(-100, 1180, ph)
    by = GY - 380 + 330 * math.sin(math.pi * ph) ** 2
    if 0.42 < ph < 0.58:
        by -= 60 * math.sin(math.pi * seg(ph, 0.42, 0.58))
    paste(img, (B_UP if flap(frame) else B_DOWN)[boil(frame)], bx, by, 1.2, rot=-30 * math.cos(math.pi * ph))
    d = ImageDraw.Draw(img)
    if 0.45 < ph < 0.6:                                                          # near-miss whoosh lines
        for k in range(3):
            d.line([(bx - 180 - k * 30, by + 20 + k * 30), (bx - 80 - k * 30, by + 20 + k * 30)], fill=(250, 250, 250), width=6)
    if tl < t6:
        overlay(img, "WON'T HIT IT", ease_back(seg(tl, 0.15, 0.45)))
    else:
        q = ease_back(seg(tl, t6 + 0.6, t6 + 0.9))
        if q > 0.02:
            d.text((rx, ry - 160 + 10 * math.sin(tl * 4)), '?', font=font(FONT_CAP, int(160 * q)), fill=HL, anchor='mm',
                   stroke_width=10, stroke_fill=OUT)
        overlay(img, 'MAYBE THE RATTLE?', ease_back(seg(tl, t6 + 0.1, t6 + 0.4)), size=96)
    fuzz_cat(img, frame, tl, x=960, y=470, bounce=abs(math.sin(tl * 4.4)) * 24 * seg(tl, t6 + 1.2, t6 + 1.5))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.5), 0.05, 0.3, 0.5)]
    for k in range(int(B[1] / 0.42)):
        sfx.append((A.boing(), 0.42 * k + 0.36, 0.12, -0.3))
    sfx += [(A.flutter(1.0), 0.1, 0.25, -0.3), (A.tick(1200), 0.75, 0.4, 0.3)]
    sfx += [(A.flutter(1.2), B[1] + 0.3, 0.3, 0.2), (A.honk(900, 0.18), B[1] + 0.5, 0.25, 0.3), (A.honk(950, 0.18), B[1] + 1.1, 0.25, 0.3)]
    sfx += [(A.pop(), B[2] + 0.4, 0.4, 0), (A.tick(), B[2] + 1.0, 0.3, -0.4), (A.tick(), B[2] + 1.5, 0.3, 0.4)]
    half = (B[4] - B[3]) * 0.5
    sfx += [(A.whoosh(0.5), B[3] + 0.1, 0.3, 0), (A.pop(), B[3] + half - 0.85, 0.4, 0), (A.chime(784), B[3] + half + 0.3, 0.3, 0)]
    for k in range(int((DUR - B[4]) / 1.6) + 1):
        sfx.append((A.whoosh(0.4), B[4] + 1.6 * k + 0.6, 0.3, -0.5 + 0.3 * k))
    t6 = starts[6]
    sfx += [(A.tick(1400), t6 + 0.65, 0.35, 0.3), (A.pop(), END_TAG, 0.4, 0), (A.sparkles(), END_TAG + 0.3, 0.2, 0)]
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
