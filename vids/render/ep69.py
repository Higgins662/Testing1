"""Ep 69 Winter Blue Eyes (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 11: the mirror layer behind a
reindeer's retina (tapetum lucidum) is gold in summer and deep blue in winter. In the far north the sun stays down about
two months, pupils stay dilated, eye pressure rises and (the authors think) packs the mirror's fibers closer, so it
reflects blue. More sensitive, less sharp. Cats have a tapetum too.
Sources: Stokkan et al., Proc. R. Soc. B 280:20132451 (Oct 30 2013, UCL copy); Royal Society, Science News and UiT
(Oct 30 2013); National Geographic (Yong, Oct 29 2013, with outside doubts about the mechanism)."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
from pf import *

NAME = 'ep69'
STYLE = 'ambient'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['GOLD', 'BLUE.'], 1: ['SECRET', 'MIRROR,'], 2: ['CATS', 'GLOW'],
                                                    3: ['BUT', "DOESN'T", 'RISE'], 4: ['WIDE', 'OPEN,', 'SQUEEZES', 'BLUE.'],
                                                    5: ['DARK.', 'CATCH?', 'BLURRY.'], 6: ['BUMPS', 'ROOF', 'NICE.', 'BEST.']})
def split_chunk(chunks, i, head, at):   # long lines: show the caption in two parts so it never covers the art
    c = chunks[i]; tail = c['text'][len(head):].strip()
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
T_NICE, T_CATCH, T_SQ = 2.1, 1.78, 2.0
CHUNKS = split_chunk(CHUNKS, 6, 'So if something bumps your roof on Christmas Eve,', T_NICE)
CHUNKS = split_chunk(CHUNKS, 5, 'That may help them see in the dark.', T_CATCH)
CHUNKS = split_chunk(CHUNKS, 4, 'So reindeer pupils stay wide open,', T_SQ)
CHUNKS = split_chunk(CHUNKS, 0, 'Reindeer eyes are gold in summer.', 2.03)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'BLUE EYES?!'
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 11, 12)

FUR = (150, 112, 84); FUR_D = (112, 80, 60); RUFF = (232, 220, 200)
BULL = (118, 86, 66); BULL_D = (86, 60, 46)
ANT = (226, 196, 150); ANT_D = (186, 152, 108)
SNOW = (240, 246, 253); SPRUCE = (44, 92, 78); SPRUCE_D = (30, 68, 60)
RED = (206, 50, 58); GOLD = (255, 206, 90)
EYE_G, EYE_B = (255, 196, 60), (44, 110, 255)
def mix(a, b, u): return tuple(int(lerp(x, y, u)) for x, y in zip(a, b))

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
    elif eye == 'blue':
        pen.ell(ex, ey, 20, 21, fill=EYE_B, w=4, amp=0.2); pen.ell(ex, ey, 11, 12, fill=(170, 205, 255), outline=None, amp=0.1)
        pen.dot(ex + 7, ey - 7, 4, (255, 255, 255))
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

TROT = [deer_spr(1 + k % 3, step=0.001 + k / 8 * 2 * math.pi, eye='blue') for k in range(8)]
BONKED, SIDE_B = dset(eye='shut'), dset(eye='blue')
SIDE = dset(collar=False)

def face(pen, eye, night=False, shut=False):      # straight-on reindeer portrait, 900x1100, eyes at y 560
    c, dk, rf = (FUR, FUR_D, RUFF) if not night else ((104, 92, 112), (74, 66, 92), (186, 194, 226))
    an, an_d = (ANT, ANT_D) if not night else ((182, 170, 176), (140, 130, 150))
    pen.poly([(110, 1760), (130, 1330), (210, 1060), (300, 900), (600, 900), (690, 1060), (770, 1330), (790, 1760)], c, w=7, amp=1.4)   # chest runs off the frame
    pen.poly([(250, 980), (320, 880), (580, 880), (650, 980), (668, 1180), (590, 1330), (520, 1280), (450, 1380), (380, 1280), (310, 1330), (232, 1180)], rf, w=7, amp=1.4)
    for k in range(7): pen.line([(300 + k * 50, 1010 + 30 * (k % 2)), (290 + k * 53, 1120 + 30 * (k % 2))], mix(rf, dk, .35), 6, amp=.8)
    for d in (-1, 1):
        x = 450 + d * 78
        beams = [[(x, 400), (x + d * 60, 300), (x + d * 150, 230), (x + d * 210, 130), (x + d * 190, 30)],
                 [(x + d * 24, 360), (x - d * 10, 280), (x + d * 10, 210)], [(x + d * 150, 230), (x + d * 120, 130), (x + d * 80, 80)],
                 [(x + d * 100, 268), (x + d * 220, 270), (x + d * 270, 220)], [(x + d * 206, 140), (x + d * 280, 110)]]
        for b in beams: pen.line(b, OUT, 50, amp=.4)
        for b in beams: pen.line(b, an, 34, amp=.4)
        pen.ell(450 + d * 252, 470, 96, 42, rot=d * -16, fill=dk, w=7, amp=.8)                 # ears
        pen.ell(450 + d * 262, 470, 58, 20, rot=d * -16, fill=mix(rf, (220, 150, 150), .5), outline=None, amp=.4)
    pen.silhouette([ellpts(450, 530, 196, 186), ellpts(450, 730, 132, 160)], c, w=7, amp=1.2)
    pen.ell(450, 450, 54, 90, fill=dk, outline=None, amp=1)
    pen.ell(450, 800, 126, 92, fill=rf, w=6, amp=.8)
    pen.ell(450, 762, 62, 40, fill=(44, 32, 36), w=5, amp=.5); pen.ell(432, 748, 18, 8, fill=(120, 110, 120), outline=None, amp=.2)
    pen.line([(450, 802), (450, 830), (410, 852), (380, 838)], OUT, 7, amp=.3); pen.line([(450, 830), (490, 852), (520, 838)], OUT, 7, amp=.3)
    for d in (-1, 1):
        ex, ey = 450 + d * 118, 560
        if shut:
            pen.line(ellpts(ex, ey - 8, 62, 34, a0=10, a1=170), OUT, 12, amp=.3)
        else:
            pen.ell(ex, ey, 74, 70, fill=(30, 22, 34), w=6, amp=.5)
            pen.ell(ex, ey, 58, 56, fill=eye, outline=None, amp=.5)
            pen.ell(ex, ey + 4, 36, 34, fill=mix(eye, (255, 255, 255), .45), outline=None, amp=.4)
            pen.ell(ex, ey + 4, 22, 9, fill=(22, 18, 34), outline=None, amp=.2)
            pen.dot(ex + 24, ey - 24, 12, (255, 255, 255))
        pen.line([(ex - d * 46, ey - 96), (ex + d * 10, ey - 112), (ex + d * 62, ey - 90)], dk, 14, amp=.4)
FACE_D = [make_sprite(900, 1700, lambda p: face(p, EYE_G), seed=s) for s in (1, 2, 3)]
FACE_N = [make_sprite(900, 1700, lambda p: face(p, EYE_B, True), seed=s) for s in (1, 2, 3)]
FACE_NS = [make_sprite(900, 1700, lambda p: face(p, EYE_B, True, True), seed=s) for s in (1, 2, 3)]

def fronteye(pen, pw, ph):          # the outside of the eye, close up. 1000x800
    pen.ell(500, 400, 400, 300, fill=(60, 40, 44), w=9, amp=1.2)
    pen.ell(500, 400, 292, 272, fill=(140, 84, 46), w=8, amp=.8)
    for k in range(44):
        a = k / 44 * 2 * math.pi
        pen.line([(500 + 170 * math.cos(a), 400 + 160 * math.sin(a)), (500 + 274 * math.cos(a + .04), 400 + 254 * math.sin(a + .04))],
                 (182, 118, 62) if k % 2 else (104, 60, 36), 9, amp=.6)
    pen.ell(500, 400, pw, ph, fill=(14, 12, 22), w=6, amp=.6)
    pen.ell(606, 286, 44, 34, rot=-20, fill=(255, 255, 255), outline=None, amp=.3); pen.dot(400, 500, 15, (255, 240, 220))
    pen.line(ellpts(500, 420, 420, 330, a0=196, a1=344), FUR_D, 46, amp=.8); pen.line(ellpts(500, 396, 408, 310, a0=190, a1=350), OUT, 18, amp=.5)
    for k in range(7):
        a = math.radians(215 + k * 18)
        pen.line([(500 + 420 * math.cos(a), 400 + 318 * math.sin(a)), (500 + 490 * math.cos(a + .06), 400 + 392 * math.sin(a + .06))], OUT, 13, amp=.4)
NP = 9
EYE_F = [make_sprite(1000, 800, lambda p: fronteye(p, lerp(190, 268, k / (NP - 1)), lerp(44, 246, k / (NP - 1))), seed=1 + k % 3) for k in range(NP)]
EYE_F0 = [make_sprite(1000, 800, lambda p: fronteye(p, 190, 44), seed=s) for s in (1, 2, 3)]
EYE_F1 = [make_sprite(1000, 800, lambda p: fronteye(p, 268, 246), seed=s) for s in (1, 2, 3)]

def cutaway(pen, pupil, u):         # eyeball sliced open, light comes in from the left; mirror at the back (right). 900x800
    col = mix(EYE_G, EYE_B, u); C = (470, 400)
    pen.ell(190, 400, 118, 178, fill=(196, 226, 244), w=8, amp=.6)                              # cornea
    pen.ell(*C, 330, 330, fill=(250, 246, 238), w=9, amp=1)
    pen.ell(*C, 296, 296, fill=mix((120, 70, 84), (54, 52, 104), u), w=5, amp=.8)
    n, gap = 5, lerp(17, 10, u)                                                                # mirror fibers pack closer
    pen.line(ellpts(*C, 258, 258, a0=-68, a1=68), OUT, 104, amp=.4)
    pen.line(ellpts(*C, 258, 258, a0=-67, a1=67), mix(col, (20, 16, 40), .35), 88, amp=.4)
    for k in range(n):
        r = 258 + (k - (n - 1) / 2) * gap
        pen.line(ellpts(*C, r, r, a0=-66, a1=66), mix(col, (255, 255, 255), .25 + .12 * (k % 2)), 9, amp=.4)
    pen.line(ellpts(*C, 204, 204, a0=-72, a1=72), (236, 150, 150), 14, amp=.5)                  # retina in front of it
    pen.ell(254, 400, 50, 118, fill=(206, 234, 250), w=7, amp=.6)                               # lens
    for d in (-1, 1):
        pen.line([(232, 400 + d * 232), (172, 400 + d * (pupil + 26))], OUT, 50, amp=.3); pen.line([(232, 400 + d * 232), (172, 400 + d * (pupil + 26))], (140, 84, 46), 34, amp=.3)
CUT = [make_sprite(900, 800, lambda p: cutaway(p, 46, 0), seed=s) for s in (1, 2, 3)]
CUT_SQ = [make_sprite(900, 800, lambda p: cutaway(p, 140, k / 8), seed=1 + k % 3) for k in range(9)]
CUT_B = [make_sprite(900, 800, lambda p: cutaway(p, 140, 1), seed=s) for s in (1, 2, 3)]

def xmark(pen):
    for col, w in ((OUT, 84), ((236, 64, 60), 56)):
        pen.line([(60, 60), (340, 340)], col, w, amp=.6); pen.line([(340, 60), (60, 340)], col, w, amp=.6)
XM = [make_sprite(400, 400, xmark, seed=s) for s in (1, 2, 3)]
def arrow(pen):
    pen.poly([(10, 46), (90, 46), (90, 14), (170, 70), (90, 126), (90, 94), (10, 94)], (255, 120, 90), w=7, amp=.5)
ARW = [make_sprite(180, 140, arrow, seed=s) for s in (1, 2, 3)]

def catbox(pen, shut=False):        # round black cat in a cardboard box, 640x640
    K, KL = (46, 42, 58), (74, 68, 90)
    for d in (-1, 1):
        pen.poly([(320 + d * 60, 120), (320 + d * 168, 20), (320 + d * 176, 190)], K, w=7, amp=.6)
        pen.poly([(320 + d * 100, 118), (320 + d * 150, 66), (320 + d * 154, 150)], (190, 120, 140), w=0, outline=None, amp=.4)
    pen.ell(320, 230, 190, 160, fill=K, w=7, amp=1)
    for d in (-1, 1):
        x = 320 + d * 84
        if shut: pen.line(ellpts(x, 216, 44, 22, a0=10, a1=170), KL, 11, amp=.3)
        else:
            pen.ell(x, 220, 58, 54, fill=(20, 16, 26), w=5, amp=.4); pen.ell(x, 220, 49, 46, fill=(190, 240, 90), outline=None, amp=.4)
            pen.ell(x, 222, 30, 28, fill=(236, 255, 190), outline=None, amp=.3); pen.ell(x, 222, 8, 26, fill=(20, 16, 26), outline=None, amp=.2); pen.dot(x + 18, 202, 8, (255, 255, 255))
        for k in (-1, 0, 1): pen.line([(320 + d * 70, 296 + k * 10), (320 + d * 210, 290 + k * 30)], (210, 206, 220), 4, amp=.4)
    pen.poly([(304, 272), (336, 272), (320, 290)], (236, 150, 160), w=4, amp=.2)
    pen.line([(290, 306), (306, 314), (320, 296), (334, 314), (350, 306)], (210, 206, 220), 5, amp=.2)
    pen.poly([(60, 370), (580, 370), (552, 620), (88, 620)], (196, 146, 92), w=8, amp=.8)
    pen.poly([(60, 370), (0, 450), (40, 470), (100, 400)], (222, 174, 116), w=7, amp=.6); pen.poly([(580, 370), (640, 450), (600, 470), (540, 400)], (222, 174, 116), w=7, amp=.6)
    pen.poly([(286, 372), (354, 372), (350, 618), (290, 618)], (226, 190, 140), w=0, outline=None, amp=.4)
    for x in (220, 420): pen.ell(x, 378, 46, 32, fill=K, w=6, amp=.5); pen.line([(x - 12, 384), (x - 12, 402)], KL, 4, amp=.1); pen.line([(x + 12, 384), (x + 12, 402)], KL, 4, amp=.1)
CAT = [make_sprite(640, 640, catbox, seed=s) for s in (1, 2, 3)]
CAT_S = [make_sprite(640, 640, lambda p: catbox(p, True), seed=s) for s in (1, 2, 3)]
def peepers(pen):                   # just a pair of eyes in the dark, 220x100
    for x in (56, 164):
        pen.ell(x, 50, 40, 34, fill=(206, 236, 96), w=4, amp=.5); pen.ell(x, 50, 8, 26, fill=(20, 20, 26), outline=None, amp=.2)
PEEP = [make_sprite(220, 100, peepers, seed=s) for s in (1, 2, 3)]

def sun(pen, yawn=False):           # sleepy sun in a nightcap, 620x680
    for k in range(14):
        a = k / 14 * 2 * math.pi + .2
        pen.poly([(310 + 196 * math.cos(a - .12), 400 + 196 * math.sin(a - .12)), (310 + 262 * math.cos(a), 400 + 262 * math.sin(a)), (310 + 196 * math.cos(a + .12), 400 + 196 * math.sin(a + .12))], (255, 170, 60), w=6, amp=.5)
    pen.ell(310, 400, 186, 182, fill=(255, 214, 92), w=8, amp=1)
    for d in (-1, 1):
        pen.line(ellpts(310 + d * 72, 388, 36, 18, a0=10, a1=170), OUT, 10, amp=.3); pen.ell(310 + d * 116, 440, 26, 18, fill=(255, 160, 110), outline=None, amp=.4)
    if yawn: pen.ell(310, 470, 34, 44, fill=(120, 40, 50), w=6, amp=.4)
    else: pen.line(ellpts(310, 446, 30, 16, a0=20, a1=160), OUT, 8, amp=.2)
    pen.poly([(140, 310), (200, 190), (330, 110), (480, 120), (560, 220), (470, 196), (450, 260), (482, 316)], (96, 120, 214), w=8, amp=.8)
    for x0, y0, x1, y1 in ((214, 180, 266, 292), (320, 116, 372, 284)): pen.line([(x0, y0), (x1, y1)], (236, 240, 252), 18, amp=.4)
    pen.poly([(122, 296), (498, 296), (502, 342), (118, 342)], (244, 246, 252), w=7, amp=.8); pen.ell(560, 244, 38, 38, fill=(244, 246, 252), w=7, amp=.8)
SUN = [make_sprite(620, 680, sun, seed=s) for s in (1, 2, 3)]
SUN_Y = [make_sprite(620, 680, lambda p: sun(p, True), seed=s) for s in (1, 2, 3)]
def cal(pen, m):
    pen.poly([(20, 30), (240, 30), (240, 240), (20, 240)], (252, 250, 244), w=6, amp=.6); pen.poly([(20, 30), (240, 30), (240, 84), (20, 84)], RED, w=6, amp=.4)
    for x in (80, 180): pen.line([(x, 14), (x, 46)], OUT, 9, amp=.1)
    pen.text((130, 164), m, 92, OUT)
CALS = [[make_sprite(260, 260, lambda p: cal(p, m), seed=s) for s in (1, 2, 3)] for m in ('NOV', 'DEC', 'JAN')]

def bunny(pen):                     # pale snow bunny, 300x320
    SNOW = (232, 216, 206)
    for x, r in ((120, -10), (172, 8)): pen.ell(x, 70, 22, 66, rot=r, fill=SNOW, w=6, amp=.4); pen.ell(x, 76, 9, 44, rot=r, fill=(240, 170, 180), outline=None, amp=.3)
    pen.ell(168, 238, 104, 72, fill=SNOW, w=6, amp=.8); pen.ell(266, 226, 26, 26, fill=(255, 255, 255), w=5, amp=.6)
    pen.ell(136, 160, 68, 58, fill=SNOW, w=6, amp=.6); pen.ell(110, 292, 40, 18, fill=SNOW, w=5, amp=.3)
    for x in (112, 160): pen.dot(x, 154, 9, OUT); pen.dot(x + 3, 150, 3, (255, 255, 255))
    pen.ell(136, 176, 10, 7, fill=(240, 150, 160), w=3, amp=.2)
BUN = [make_sprite(300, 320, bunny, seed=s) for s in (1, 2, 3)]
def star(pen): pen.poly([(50 + (46 if k % 2 == 0 else 20) * math.sin(k * math.pi / 5), 50 - (46 if k % 2 == 0 else 20) * math.cos(k * math.pi / 5)) for k in range(10)], HL, w=5, amp=.3)
STAR = [make_sprite(100, 100, star, seed=s) for s in (1, 2, 3)]
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def spruce(pen, x, base, h, w0=120, dark=False, col=None):
    pen.poly([(x - 14, base), (x + 14, base), (x + 12, base - h * 0.3), (x - 12, base - h * 0.3)], (90, 62, 46), w=4, amp=0.4)
    for j in range(4):
        yb, wd = base - h * 0.14 - j * h / 4.8, w0 * (1 - j * 0.2)
        pen.poly([(x - wd, yb), (x, yb - h / 3), (x + wd, yb)], col or (SPRUCE_D if dark else SPRUCE), w=5, amp=0.7)
        pen.poly([(x - wd * .86, yb - 8), (x, yb - h / 3 + 4), (x + wd * .86, yb - 8), (x + wd * .3, yb - 30), (x, yb - 14), (x - wd * .3, yb - 30)], SNOW, w=3, amp=0.5)

def aurora(img, cols=((90, 240, 170), (90, 190, 255)), y0=420):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); s = img.width / W
    for b, c in enumerate(cols):
        for x in range(0, W, 6):
            y = y0 + b * 150 + 60 * math.sin(x / 170 + b * 2) + 26 * math.sin(x / 60 + b)
            h = 250 + 70 * math.sin(x / 45 + b * 3)
            for j in range(6): d.rectangle([x * s, (y - h * (j + 1) / 6) * s, (x + 6) * s, (y - h * j / 6) * s], fill=c + (int(110 * (1 - j / 6)),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10 * s))); return img

def _summer():
    img = bg_canvas([(0, (120, 190, 232)), (0.5, (255, 232, 170)), (0.56, (206, 186, 92)), (1, (150, 140, 70))], glows=[(200, 560, 560, (255, 236, 150), 0.8)])
    def fn(pen):
        rng = random.Random(8)
        pen.poly([(-40, 1010), (140, 740), (300, 860), (500, 680), (720, 880), (880, 740), (1120, 1010)], (176, 160, 130), w=6)
        pen.poly([(-40, 1000), (380, 970), (760, 1004), (1120, 976), (1120, 1960), (-40, 1960)], (214, 186, 92), w=6)
        for _ in range(70):
            x, y = rng.uniform(0, 1080), rng.uniform(1030, 1880); pen.line([(x, y), (x + 6, y - 26)], (164, 134, 56), 6, amp=.2)
            if rng.random() < .4: pen.ell(x + 22, y - 12, 10, 10, fill=rng.choice([(255, 255, 255), (250, 130, 90), (236, 120, 160)]), w=3, amp=.2)
    return make_sprite(W, H, fn, seed=5, base=img)
def stars(pen, seed=3, n=90, ymax=950):
    rng = random.Random(seed)
    for _ in range(n): pen.dot(rng.uniform(0, 1080), rng.uniform(0, ymax), rng.uniform(1.5, 4), (244, 240, 252))
def _polar():
    img = aurora(bg_canvas([(0, (10, 14, 48)), (0.5, (30, 44, 110)), (0.56, (110, 130, 196)), (1, (78, 96, 168))]))
    def fn(pen):
        stars(pen)
        for k in range(8): spruce(pen, -20 + k * 160, 1010 + (k % 2) * 24, 360 + (k * 71) % 150, col=(24, 44, 78))
        pen.poly([(-40, 1010), (300, 984), (700, 1014), (1120, 988), (1120, 1960), (-40, 1960)], (150, 172, 226), w=6, amp=1.2)
    return make_sprite(W, H, fn, seed=4, base=img)
SUMMER, POLAR = _summer(), _polar()

def _furbg():
    img = bg_canvas([(0, (132, 98, 74)), (1, (170, 130, 98))])
    def fn(pen):
        rng = random.Random(4)
        for _ in range(620):
            x, y = rng.uniform(-20, 1100), rng.uniform(-20, 1930); a = 1.2 + .5 * math.sin(x / 300)
            pen.line([(x, y), (x + 46 * math.cos(a), y + 46 * math.sin(a))], rng.choice([(112, 80, 60), (176, 136, 102), (150, 112, 84), (194, 156, 120)]), 8, amp=.5)
    return make_sprite(W, H, fn, seed=2, base=img)
FURBG = _furbg()
LAB = bg_canvas([(0, (34, 30, 74)), (1, (78, 60, 124))], glows=[(540, 800, 720, (150, 130, 210), .6)]); LAB = downsample(LAB, W, H)

def _garden():
    img = bg_canvas([(0, (12, 18, 44)), (0.6, (30, 44, 80)), (1, (18, 34, 44))])
    def fn(pen):
        stars(pen, 9, 50, 560)
        for k in range(9): pen.poly([(-30 + k * 132, 1040), (-30 + k * 132, 640), (24 + k * 132, 590), (78 + k * 132, 640), (78 + k * 132, 1040)], (54, 58, 92), w=5, amp=.6)
        for x, y, r in ((60, 1000, 210), (330, 1050, 170), (760, 1050, 180), (1030, 990, 220), (540, 1080, 150)):
            for j in range(5): pen.ell(x + (j - 2) * r * .34, y - (j % 2) * r * .25, r * .5, r * .46, fill=(20, 48, 50), w=5, amp=1.5)
        pen.poly([(-40, 1070), (1120, 1060), (1120, 1960), (-40, 1960)], (28, 56, 54), w=6)
    return make_sprite(W, H, fn, seed=7, base=img)
GARDEN = _garden()

DUSK = downsample(bg_canvas([(0, (70, 80, 160)), (0.35, (220, 130, 150)), (0.55, (255, 200, 130)), (1, (255, 220, 160))], glows=[(540, 900, 560, (255, 236, 160), .7)]), W, H)
def _night():
    img = aurora(bg_canvas([(0, (8, 10, 40)), (0.6, (28, 36, 96)), (1, (40, 50, 110))]), y0=560)
    return make_sprite(W, H, lambda p: stars(p, 12, 120, 1000), seed=1, base=img)
NIGHT = _night()
def ridge(pen):                     # foreground snow ridge that the sun hides behind (transparent above)
    for k, x in enumerate((40, 150, 930, 1050)): spruce(pen, x, 1050, 330 + 60 * (k % 2), w0=90, dark=True)
    pen.poly([(-40, 1040), (260, 1000), (620, 1030), (1120, 1000), (1120, 1960), (-40, 1960)], (206, 218, 242), w=7, amp=1.4)
    for x, y in ((160, 1190), (720, 1150), (480, 1300)): pen.line([(x, y), (x + 70, y - 8), (x + 140, y)], (170, 186, 222), 6)
RIDGE = make_sprite(W, H, ridge, seed=3)

def _woods():                       # what the reindeer sees once the mirror is blue
    img = bg_canvas([(0, (60, 90, 180)), (0.52, (150, 190, 246)), (0.56, (214, 230, 255)), (1, (170, 198, 244))], glows=[(760, 420, 300, (240, 246, 255), .7)])
    def fn(pen):
        stars(pen, 5, 50, 700); pen.ell(760, 470, 84, 84, fill=(246, 248, 255), w=5, amp=.4)
        for k in range(7): spruce(pen, 30 + k * 172, 1000 + (k % 2) * 20, 420 + (k * 97) % 200, col=(52, 88, 140) if k % 2 else (70, 112, 160))
        pen.poly([(-40, 1000), (300, 976), (700, 1006), (1120, 980), (1120, 1960), (-40, 1960)], (222, 234, 255), w=6, amp=1.2)
        for x, y, r in ((200, 1120, 60), (880, 1090, 76)): pen.ell(x, y, r * 1.4, r * .7, fill=(246, 250, 255), w=5, amp=.8)
    return make_sprite(W, H, fn, seed=4, base=img)
WOODS = _woods()
DARK = Image.blend(WOODS.convert('RGB'), Image.new('RGB', (W, H), (4, 5, 16)), .9).convert('RGBA')
def _pov():
    m = Image.new('L', (W // 2, H // 2), 255); d = ImageDraw.Draw(m)
    for cx in (330, 750): d.ellipse([(cx - 400) / 2, (790 - 390) / 2, (cx + 400) / 2, (790 + 390) / 2], fill=0)
    m = m.filter(ImageFilter.GaussianBlur(9)).resize((W, H)); lay = Image.new('RGBA', (W, H), (6, 5, 14, 255)); lay.putalpha(m); return lay
POV = _pov()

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
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def portrait(bg, spr, tl, frame, s, x, y, col, glowu=1.0):
    img = bg.copy(); paste(img, spr[boil(frame)], x, y + 300 * s, s, rot=1.2 * math.sin(tl * 2.1))
    for d in (-1, 1): glow(img, x + d * 118 * s, y + 10 * s, (150 + 16 * math.sin(tl * 7)) * s, col, .55 * glowu)
    return img

def s1(tl, frame, sd):        # FRAME ONE: one reindeer, half summer (gold eye), half polar night (blue eye); then winter sweeps over
    t_turn = 2.0
    s = lerp(1.0, 1.2, ease(seg(tl, t_turn, sd))); x, y = 540 + 10 * math.sin(tl * 1.7), lerp(850, 830, seg(tl, t_turn, sd)) + 12 * math.sin(tl * 3.1)
    split = 540 + 16 * math.sin(tl * 4) if tl < t_turn else lerp(540, -30, ease(seg(tl, t_turn, t_turn + .6)))
    blink = 2.75 < tl < 2.9
    n = portrait(POLAR, FACE_NS if blink else FACE_N, tl, frame, s, x, y, EYE_B, 0 if blink else 1)
    snowfall(n, tl, n=60, wind=200)
    if split <= 0: img = n
    else:
        img = portrait(SUMMER, FACE_D, tl, frame, s, x, y, EYE_G)
        rng = random.Random(4)
        for k in range(16): sparkle(img, (rng.uniform(0, 540) + 30 * math.sin(tl * 2 + k)), (rng.uniform(450, 1500) - 60 * tl) , 12 + 8 * math.sin(tl * 5 + k))
        x0 = int(split); img.paste(n.crop((x0, 0, W, H)), (x0, 0))
        ImageDraw.Draw(img).line([(x0, 0), (x0, H)], fill=(255, 255, 255), width=10)
    if tl > t_turn + .4:
        for d in (-1, 1): sparkle(img, x + d * 160 * s, y - 60 * s, 56 * math.sin(math.pi * seg(tl, t_turn + .4, t_turn + 1.1)), color=(200, 225, 255))
    return img

T_IN = 0.92
def beam(img, pts, u, col=(255, 250, 200)):     # light drawn along pts, u = how far along it has travelled
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; go = u * sum(L); path = [pts[0]]
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if go <= 0: break
        k = min(1, go / l); path.append((lerp(a[0], b[0], k), lerp(a[1], b[1], k))); go -= l
    if len(path) < 2: return
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for w, a in ((54, 60), (30, 130), (14, 255)): d.line(path, fill=col + (a,), width=w, joint='curve')
    img.alpha_composite(lay); sparkle(img, path[-1][0], path[-1][1], 44, color=(255, 255, 230))

def s2(tl, frame, sd):        # SECRET MIRROR: not the brown part outside; light goes in and bounces off a gold layer at the back
    if tl < T_IN:
        img = FURBG.copy(); paste(img, EYE_F0[boil(frame)], 540, 800, 1.04)
        u = seg(tl, .22, .42)
        if u > 0: paste(img, XM[boil(frame)], 540, 800, lerp(3.0, 1.5, ease_in(u)), alpha=min(1, u * 2))
        return shake(img, 12 * (1 - seg(tl, .4, .7)) if tl > .4 else 0, frame)
    c = tl - T_IN; img = LAB.copy()
    s = 1.12 * ease_back(seg(c, 0, .3), 1.3); paste(img, CUT[boil(frame)], 560, 800, s)
    P = lambda x, y: (560 + (x - 450) * 1.12, 800 + (y - 400) * 1.12)
    u = seg(c, .3, 1.35)
    if u > 0: beam(img, [(-60, 560), P(172, 384), P(700, 420), P(172, 440), (-60, 1010)], u)
    h = seg(c, .72, 1.5)
    if 0 < h < 1:
        glow(img, *P(716, 410), 260, (255, 220, 110), .7 * math.sin(math.pi * h))
        for k in range(5): sparkle(img, *P(716 + 24 * math.cos(k), 230 + k * 86), 46 * math.sin(math.pi * seg(h, k * .08, .7 + k * .07)))
    overlay(img, 'SECRET MIRROR', ease_back(seg(c, .45, .75)), size=100)
    return img

def s3(tl, frame, sd):        # CATS TOO: eyes blink open in the dark garden, then a flashlight finds a cat in a box
    img = GARDEN.copy(); t_l = .95
    for k, (x, y, s) in enumerate(((190, 830, .8), (860, 880, .9), (560, 960, .7), (960, 760, .55))):
        u = seg(tl, .08 + k * .16, .2 + k * .16); bl = 1.25 + k * .31 < tl < 1.36 + k * .31
        if u > 0 and not bl and not (k == 2 and tl > t_l): paste(img, PEEP[boil(frame, off=k)], x, y, s, sy=max(.1, u))
    u = ease(seg(tl, t_l, t_l + .3))
    if u > 0:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); ax = lerp(1050, 540, u)
        d.polygon([(1120, 1800), (ax - 390, 900), (ax + 330, 640)], fill=(255, 246, 190, 70)); d.ellipse([ax - 400, 520, ax + 400, 1240], fill=(255, 246, 190, 110))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
        v = ease_back(seg(tl, t_l + .05, t_l + .4), 1.5)
        paste(img, (CAT_S if 1.85 < tl < 1.98 else CAT)[boil(frame)], 540, 900, 1.06 * v)
        if not 1.85 < tl < 1.98:
            for dd in (-1, 1): glow(img, 540 + dd * 89, 794, 120 + 14 * math.sin(tl * 9), (200, 255, 110), .55 * u)
    overlay(img, 'CATS TOO', ease_back(seg(tl, t_l + .15, t_l + .45)), size=124)
    return img

def s4(tl, frame, sd):        # NO SUNRISE: the sun in a nightcap peeks, yawns, sinks back down; months flip by in the dark
    dn = ease(seg(tl, 1.15, 1.75)); img = Image.blend(DUSK, NIGHT, dn)
    up = ease_out(seg(tl, 0, .5)); y = lerp(1250, 830, up) + 8 * math.sin(tl * 5) + 560 * ease_in(seg(tl, 1.05, 1.7))
    if y < 1330: paste(img, (SUN_Y if .55 < tl < 1.1 else SUN)[boil(frame)], 610, y, .98, rot=5 * math.sin(tl * 3))
    img.alpha_composite(RIDGE)
    if dn > 0: img = Image.blend(img, Image.composite(Image.new('RGBA', img.size, (14, 18, 60, 255)), img, RIDGE.getchannel('A')), .55 * dn)
    paste(img, SIDE[boil(frame)], 250, 960 + 3 * math.sin(tl * 4), .62)
    if tl > 1.62:
        k = min(2, int((tl - 1.62) / .4)); q = (tl - 1.62) - k * .4
        paste(img, CALS[k][boil(frame)], 760, 760, 1.35 * (ease_back(seg(tl, 1.62, 1.87)) if k == 0 else 1), rot=-5 + 10 * (1 - ease_out(seg(q, 0, .25))), sy=max(.15, ease_out(seg(q, 0, .16))) if k else 1)
        snowfall(img, tl, n=40, seed=6)
    overlay(img, 'NO SUNRISE', ease_back(seg(tl, 1.0, 1.3)), size=120)
    return img

def s5(tl, frame, sd):        # WIDE OPEN, then SQUEEZED: pupil stretches; back inside, pressure packs the mirror and it goes blue
    if tl < T_SQ + .02:
        img = FURBG.copy(); u = ease_back(seg(tl, .55, 1.15), 1.4); k = int(round(clamp(u, 0, 1) * (NP - 1)))
        sp = EYE_F0 if k == 0 else EYE_F1 if k == NP - 1 else [EYE_F[k]] * 3
        paste(img, sp[boil(frame)], 540, 800, 1.04 + .05 * max(0, u))
        img = Image.blend(img, Image.new('RGBA', img.size, (14, 18, 60, 255)), .38 * ease(seg(tl, .1, .8)))
        overlay(img, 'WIDE OPEN', ease_back(seg(tl, .95, 1.25)), size=122)
        return camera(img, lerp(1, 1.1, ease(seg(tl, .5, T_SQ))), 540, 800)
    c = tl - T_SQ; img = LAB.copy(); u = ease(seg(c, 1.15, 2.1)); k = int(round(u * 8))
    sp = CUT_B if k == 8 else [CUT_SQ[k]] * 3 if k else [CUT_SQ[0]] * 3
    thr = math.sin(c * 15) * .012 * seg(c, .6, 1.2) * (1 - seg(c, 2.1, 2.3))
    paste(img, sp[boil(frame)], 560, 800, 1.12 * (1 + thr))
    P = lambda x, y: (560 + (x - 450) * 1.12, 800 + (y - 400) * 1.12)
    for j in range(3):
        a = math.radians(-40 + j * 40); v = ease_back(seg(c, .45 + j * .1, .75 + j * .1)); push = 22 * math.sin(c * 11 - j)
        x, y = P(430 + (95 + push) * math.cos(a), 400 + (120 + push) * math.sin(a)); paste(img, ARW[boil(frame, off=j)], x, y, .8 * v, rot=-math.degrees(a))
    if u > 0:
        glow(img, *P(716, 400), 330, (90, 150, 255), .6 * u)
        for j in range(5): sparkle(img, *P(716 + 24 * math.cos(j), 230 + j * 86), 46 * math.sin(math.pi * seg(c, 1.9 + j * .07, 2.6 + j * .07)), color=(200, 225, 255))
    overlay(img, 'SQUEEZED', ease_back(seg(c, 1.0, 1.3)), size=124)
    return img

def s6(tl, frame, sd):        # MORE LIGHT, then BLURRY: the view through the reindeer's eyes
    u = ease(seg(tl, .35, 1.2)); img = WOODS.copy()
    hop = tl * 1.5 % 1
    paste(img, BUN[boil(frame)], 430 + 60 * tl, 1010 - 70 * math.sin(math.pi * hop), .95, flip=True)
    if u < 1: img = Image.blend(img, Image.blend(DARK, img, .06), 1 - u)
    b = ease(seg(tl, T_CATCH + .45, T_CATCH + .95))
    if b > 0: img = img.convert('RGB').resize((W // 2, H // 2)).filter(ImageFilter.GaussianBlur(11 * b)).resize((W, H), Image.BICUBIC).convert('RGBA')
    img = camera(img, 1.1, 540 + 50 * math.sin(tl * 1.6), 800)
    img.alpha_composite(POV)
    overlay(img, 'MORE LIGHT' if tl < T_CATCH + .3 else 'BLURRY', ease_back(seg(tl, .7, 1.0) if tl < T_CATCH + .3 else seg(tl, T_CATCH + .5, T_CATCH + .8)), size=116)
    return img

T_BONK = 1.05
def s7(tl, frame, sd):        # PAYOFF: a blue-eyed reindeer trots over the roof and bonks into the chimney; the Fuzz pops out
    img = ROOF.copy(); x = lerp(60, 640, ease_in(seg(tl, 0, T_BONK)) * .35 + seg(tl, 0, T_BONK) * .65); s = .88
    a = tl - T_BONK
    if a > 0: # the Fuzz pops up out of the chimney, gasps, then bounces
        h = ease_back(seg(a, .12, .45), 1.6); happy = a > 1.35
        fz = Image.new('RGBA', img.size, (0, 0, 0, 0))
        paste(fz, (FUZZ_H if happy else FUZZ_W)[boil(frame)], 891, lerp(980, 700, h) - (abs(math.sin(a * 4.6)) * 40 if happy else 0), .78)
        fz.paste((0, 0, 0, 0), (0, 792, W, H)); img.alpha_composite(fz)
    if a < 0:
        paste(img, TROT[int(tl * 13) % 8], x, 880 - 12 * abs(math.sin(tl * 10)), s)
        glow(img, x + 152 * s, 880 - 88 * s, 80, (90, 150, 255), .6)
    else:
        k = 34 * math.exp(-a * 5) * math.cos(a * 16); wake = a > 1.45
        paste(img, (SIDE_B if wake else BONKED)[boil(frame)], 622 - abs(k) - 12 * seg(a, 0, .3), 880, s, rot=3 * math.sin(a * 5) * (1 - seg(a, 1.3, 1.6)))
        if wake: glow(img, 610 + 152 * s, 880 - 88 * s, 80, (90, 150, 255), .6)
        if a < 1.5:
            for j in range(5):
                q = a * 4 + j * 2 * math.pi / 5; paste(img, STAR[boil(frame, off=j)], 730 + 130 * math.cos(q), 615 + 34 * math.sin(q), .62 * ease_back(seg(a, .1, .35)) * (1 - seg(a, 1.25, 1.5)))
        rng = random.Random(3); d = ImageDraw.Draw(img)                                       # snow knocked off the chimney
        for j in range(16):
            vx, vy = rng.uniform(-260, 260), rng.uniform(-420, -60); r = rng.uniform(9, 24)
            px, py = 890 + vx * a, 800 + vy * a + 900 * a * a
            if a < 1.3 and py < 1200: d.ellipse([px - r, py - r, px + r, py + r], fill=SNOW, outline=(150, 170, 210), width=4)
    snowfall(img, tl, seed=8)
    overlay(img, 'BONK!', ease_back(seg(a, 0, .22), 2.4) * (1 - seg(a, 1.5, 1.7)), size=150)
    return shake(camera(img, lerp(1.0, 1.05, seg(tl, 0, sd)), 640, 800), 16 * (1 - seg(a, 0, .4)) if a > 0 else 0, frame)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.sparkles(), 0.0, 0.25, -0.2), (A.wind(2.4), 1.8, 0.14, 0), (A.whoosh(0.7), 1.95, 0.4, 0), (A.chime(1318.5), 2.55, 0.25, 0.2), (A.sparkles(), 2.6, 0.22, 0)]
    b = B[1]; sfx += [(A.stamp(), b + .4, 0.5, 0), (A.whoosh(0.4), b + T_IN - .05, 0.3, 0), (A.whoosh(0.5), b + T_IN + .3, 0.25, -0.4), (A.chime(1568), b + T_IN + .75, 0.3, 0.3), (A.sparkles(), b + T_IN + .8, 0.25, 0.2)]
    b = B[2]; sfx += [(A.pop(), b + .1 + k * .16, 0.25, (-.4, .4, 0, .5)[k]) for k in range(4)] + [(A.tick(700), b + .93, 0.4, 0), (A.boing(), b + 1.05, 0.3, 0)]
    b = B[3]; sfx += [(A.chime(880), b + .15, 0.2, 0), (A.whoosh(0.7, False), b + 1.1, 0.4, 0), (A.thud(), b + 1.66, 0.3, 0), (A.wind(1.8), b + 1.4, 0.14, 0)] + [(A.rustle(0.25), b + 1.62 + k * .4, 0.3, .3) for k in range(3)]
    b = B[4]; sfx += [(A.whoosh(0.6), b + .5, 0.35, 0), (A.boing(), b + .95, 0.25, 0), (A.whoosh(0.3), b + T_SQ, 0.25, 0)] + [(A.pop(), b + T_SQ + .45 + k * .1, 0.25, 0) for k in range(3)] + [(A.slurp(), b + T_SQ + 1.2, 0.4, 0), (A.sparkles(), b + T_SQ + 1.95, 0.3, 0.2), (A.chime(1318.5), b + T_SQ + 2.0, 0.22, 0)]
    b = B[5]; sfx += [(A.chime(1046.5), b + .5, 0.25, 0), (A.sparkles(), b + .7, 0.2, 0), (A.slurp(), b + T_CATCH + .45, 0.4, 0)]
    b = B[6]; sfx += [(A.tick(420 + 60 * (k % 2), 0.06), b + .08 + k * .12, 0.35, -.5 + k * .1) for k in range(8)] + [(A.chime(1318.5 + 130 * (k % 2)), b + .05 + k * .24, 0.1, 0) for k in range(5)]
    sfx += [(A.thud(), b + T_BONK, 0.75, 0.3), (A.stamp(), b + T_BONK, 0.3, 0.3), (A.boing(), b + T_BONK + .14, 0.35, 0.4), (A.sparkles(), b + T_BONK + .3, 0.2, 0), (A.boing(), b + T_BONK + 1.4, 0.22, 0.4), (A.wind(2.5), b + 1.5, 0.08, 0)]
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
