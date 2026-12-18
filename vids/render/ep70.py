"""Ep 70 Blame Your Parents (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 12: why Brussels sprouts taste
worse to some people. TAS2R38 builds a bitter-taste receptor; everyone has two copies. People with two sensitive copies
rated glucosinolate vegetables (sprouts included) about 60% more bitter. Breeders made sprouts less bitter in the 1990s.
Sources: Sandell & Breslin, Current Biology 2006 (Monell release, Nature News); UQ IMB 2023; The Scientist; CBS News
(Nov 22 2026); Mental Floss 2022; plant defense: Max Planck Chemical Ecology 2003, Liu et al., Plants 2021."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
from pf import *

NAME = 'ep70'
STYLE = 'folk'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.6)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['WORSE', 'NOT', 'PICKY.'], 1: ['BITTER', 'BUGS.'], 2: ['BUT', 'TONGUE'],
                                                    3: ['ONE', 'GENE.', 'TWO', 'COPIES,'], 4: ['STRONG', '60%', 'BITTER'],
                                                    5: ['GOOD', 'NEWS,', 'LESS'], 6: ['GROSS?', 'BLAME', 'PARENTS.']})
def split_chunk(chunks, i, head, at):   # long lines: show the caption in two parts so it never covers the art
    c = chunks[i]; tail = c['text'][len(head):].strip()
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
T_PICKY, T_COPIES, T_TASTED, T_NINE, T_GROSS, T_BLAME = 3.06, 1.76, 2.43, 1.08, 1.92, 2.76
CHUNKS = split_chunk(CHUNKS, 6, 'So try one more this Christmas.', T_GROSS)
CHUNKS = split_chunk(CHUNKS, 7, 'Still gross?', T_BLAME - T_GROSS)
CHUNKS = split_chunk(CHUNKS, 5, 'Good news, though.', T_NINE)
CHUNKS = split_chunk(CHUNKS, 4, 'With two strong copies, veggies like sprouts', T_TASTED)
CHUNKS = split_chunk(CHUNKS, 3, 'A big reason is one gene.', T_COPIES)
CHUNKS = split_chunk(CHUNKS, 0, 'Brussels sprouts really do taste worse to some people.', T_PICKY)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.5
HOOK = "YOU'RE NOT PICKY!"
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 12, 12)

SP, SP_D, SP_L = (126, 182, 74), (84, 136, 52), (176, 216, 112)          # sprout greens
OLD, OLD_D, OLD_L = (92, 124, 62), (60, 88, 44), (128, 158, 88)          # grumpy old sprout
BIT, BIT_D = (162, 92, 214), (110, 54, 160)                              # bitter = purple everywhere in this episode
RED = (206, 50, 58); GOLD = (255, 206, 90); CREAM = (252, 246, 234)
def mix(a, b, u): return tuple(int(lerp(x, y, u)) for x, y in zip(a, b))
def three(w, h, fn): return [make_sprite(w, h, fn, seed=s) for s in (1, 2, 3)]

def overlay(img, text, u, y=290, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ sprout, drop, veggies
def sprout(pen, mood='plain', old=False, bitten=False, cx=170, cy=170, r=116):
    c, d, l = (OLD, OLD_D, OLD_L) if old else (SP, SP_D, SP_L)
    pen.poly([(cx - 30, cy + r - 22), (cx + 30, cy + r - 22), (cx + 24, cy + r + 26), (cx - 24, cy + r + 26)], (226, 226, 176), w=6, amp=.5)
    pen.ell(cx, cy, r, r * .98, fill=d, w=7, amp=1.4)
    for s in (-1, 1):                                                                           # wrapped outer leaves
        leaf = [(cx + s * 6, cy + r - 8), (cx + s * r * .62, cy + r * .74), (cx + s * r * .98, cy + r * .1), (cx + s * r * .84, cy - r * .56),
                (cx + s * r * .42, cy - r * .66), (cx + s * r * .1, cy - r * .1), (cx - s * r * .06, cy + r * .5)]
        pen.poly(leaf, c if s < 0 else mix(c, l, .35), w=5, amp=1.4)
        rib = [(cx + s * 8, cy + r - 14), (cx + s * r * .46, cy + r * .3), (cx + s * r * .6, cy - r * .4)]
        pen.line(rib, l, 8, amp=.6)
        pen.line([(cx + s * r * .46, cy + r * .3), (cx + s * r * .84, cy + r * .08)], l, 5, amp=.4)
        pen.line([(cx + s * r * .54, cy - r * .06), (cx + s * r * .82, cy - r * .32)], l, 5, amp=.4)
    pen.poly([(cx - r * .62, cy - r * .74), (cx - r * .2, cy - r * .98), (cx + r * .3, cy - r * .96), (cx + r * .66, cy - r * .7), (cx + r * .1, cy - r * .56)], l, w=5, amp=1)
    if bitten:
        for x, y, q in ((cx + r * .8, cy - r * .72, 40), (cx + r * .42, cy - r * .9, 32), (cx + r * .98, cy - r * .26, 28)): pen.dot(x, y, q, (0, 0, 0, 0))
    ey = cy + 4
    if mood in ('angry', 'happy', 'scared', 'awe'):
        for s in (-1, 1):
            x = cx + s * 40
            if mood == 'happy': pen.line(ellpts(x, ey + 6, 18, 18, a0=190, a1=350), OUT, 8, amp=.2); pen.dot(x + s * 24, ey + 30, 13, (240, 150, 150))
            else:
                R = 24 if mood != 'angry' else 21
                pen.ell(x, ey, R, R, fill=(255, 255, 255), w=4, amp=.3); pen.dot(x, ey + (3 if mood == 'angry' else -4 if mood == 'awe' else 0), 10, (20, 16, 24))
                if mood == 'angry': pen.line([(x - s * 20, ey - 14), (x + s * 26, ey - 36)], OUT, 11, amp=.2)
        if mood == 'happy': pen.poly(ellpts(cx, cy + 40, 30, 26, a0=0, a1=180), (120, 40, 50), w=5, amp=.3)
        elif mood == 'angry': pen.line(ellpts(cx, cy + 62, 26, 16, a0=200, a1=340), OUT, 8, amp=.3)
        else: pen.ell(cx, cy + 52, 13, 17, fill=(80, 30, 40), w=4, amp=.3)
SPR = {m: three(340, 340, lambda p, m=m: sprout(p, m)) for m in ('plain', 'happy', 'angry', 'awe', 'scared')}
SPR_OLD = three(340, 340, lambda p: sprout(p, 'angry', old=True))

def drop(pen, face=True):
    pts = [(60, 12), (84, 58), (100, 96)] + ellpts(60, 104, 42, 42, a0=0, a1=180) + [(20, 96), (36, 58)]
    pen.poly(pts, BIT, w=6, amp=.4); pen.ell(42, 108, 9, 16, rot=-14, fill=(214, 170, 246), outline=None, amp=.2)
    if face:
        for s in (-1, 1): pen.dot(60 + s * 15, 102, 6, OUT); pen.line([(60 + s * 6, 92), (60 + s * 24, 84)], OUT, 5, amp=.1)
        pen.line(ellpts(60, 130, 11, 7, a0=200, a1=340), OUT, 4, amp=.1)
DROP = three(120, 160, drop)

def broccoli(pen):
    pen.poly([(130, 190), (210, 190), (224, 320), (116, 320)], (170, 206, 120), w=6, amp=.6)
    for x, y, r in ((90, 150, 58), (250, 150, 58), (170, 168, 62), (120, 96, 56), (220, 96, 56), (170, 66, 52)): pen.ell(x, y, r, r * .9, fill=(70, 140, 70), w=6, amp=2)
    for x, y, r in ((110, 110, 40), (220, 108, 40), (168, 92, 44), (170, 150, 46), (110, 150, 34), (236, 152, 34)): pen.ell(x, y, r, r * .9, fill=(84, 158, 82), outline=None, amp=2)
    for s in (-1, 1): pen.ell(170 + s * 24, 236, 19, 19, fill=(255, 255, 255), w=4, amp=.2); pen.dot(170 + s * 24, 231, 8, OUT)
    pen.ell(170, 276, 10, 13, fill=(80, 30, 40), w=4, amp=.2)
def kale(pen):
    e = []
    for k in range(46):
        a = math.radians(140 + k / 45 * 260); R = 1 + .12 * (k % 2)
        e.append((150 + 108 * R * math.cos(a), 160 + 138 * R * math.sin(a)))
    pen.poly(e + [(166, 330), (134, 330)], (58, 120, 84), w=6, amp=1)
    pen.line([(150, 326), (150, 60)], (170, 206, 150), 13, amp=.6)
    for k in range(4):
        for s in (-1, 1): pen.line([(150, 250 - k * 48), (150 + s * 74, 206 - k * 46)], (120, 176, 120), 7, amp=.5)
    for s in (-1, 1): pen.ell(150 + s * 32, 176, 19, 19, fill=(255, 255, 255), w=4, amp=.2); pen.dot(150 + s * 32, 171, 8, OUT)
    pen.ell(150, 218, 10, 13, fill=(80, 30, 40), w=4, amp=.2)
BROC, KALE = three(340, 340, broccoli), three(300, 340, kale)

# ------------------------------------------------------------ dinner guests (invented, two siblings in paper crowns). 540x1600, face at (270, 420)
SKIN, SICK, HAIR = (238, 188, 150), (160, 196, 104), (84, 52, 44)
def guest(pen, who, state):
    sick = who == 'a' and state == 'yuck'; sk = SICK if sick else (SKIN if who == 'b' else mix(SKIN, SICK, .45)); cx, cy = 270, 420
    sw, sw2 = ((60, 110, 150), (232, 240, 248)) if who == 'a' else ((200, 60, 66), (255, 236, 214))
    pen.poly([(cx - 64, 560), (cx + 64, 560), (cx + 74, 700), (cx - 74, 700)], mix(sk, (120, 70, 60), .2), w=6, amp=.6)
    pen.poly([(cx - 96, 660), (cx + 96, 660), (cx + 226, 740), (cx + 262, 1620), (cx - 262, 1620), (cx - 226, 740)], sw, w=7, amp=1.2)
    pen.poly([(cx - 104, 640), (cx + 104, 640), (cx + 112, 712), (cx - 112, 712)], mix(sw, sw2, .3), w=6, amp=.8)
    for k in range(6): pen.line([(cx - 84 + k * 34, 650), (cx - 86 + k * 35, 704)], sw, 5, amp=.3)
    for j in range(5):
        y = 800 + j * 130
        pen.line([(cx - 214 + k * 36, y + (18 if k % 2 else -18)) for k in range(13)], sw2, 9, amp=.5)
        for k in range(6): pen.ell(cx - 190 + k * 76, y + 62, 10, 10, fill=sw2, outline=None, amp=.3)
    if who == 'b':
        for s in (-1, 1): pen.ell(cx + s * 148, 262, 62, 58, fill=HAIR, w=6, amp=2)                    # space buns
    pen.ell(cx, cy - 46, 190, 176, fill=HAIR, w=7, amp=2)
    for s in (-1, 1): pen.ell(cx + s * 172, cy + 18, 32, 42, fill=sk, w=6, amp=.6)
    pen.silhouette([ellpts(cx, cy, 170, 160), ellpts(cx + (0 if state != 'chew' else 10), cy + 58, 154, 124)], sk, w=7, amp=1)
    fr = [(cx - 168, cy - 40), (cx - 150, cy - 128), (cx, cy - 170), (cx + 150, cy - 128), (cx + 168, cy - 40), (cx + 96, cy - 92), (cx + 30, cy - 70), (cx - 40, cy - 100), (cx - 110, cy - 72)]
    pen.poly(fr, HAIR, w=6, amp=1.6)
    cr, cd = ((250, 196, 70), (222, 150, 40)) if who == 'b' else ((232, 84, 120), (186, 52, 92))        # paper crown
    top = []
    for k in range(5): top += [(cx - 176 + k * 88, cy - 196), (cx - 132 + k * 88, cy - 290 + 12 * (k % 2))] if k < 4 else [(cx + 176, cy - 196)]
    pen.poly([(cx - 170, cy - 118)] + top + [(cx + 170, cy - 118), (cx, cy - 140)], cr, w=7, amp=.8)
    pen.line([(cx - 168, cy - 146), (cx, cy - 166), (cx + 168, cy - 146)], cd, 9, amp=.5)
    ey = cy + 4
    if state == 'yuck':
        for s in (-1, 1):
            x = cx + s * 72
            pen.line([(x + s * 34, ey - 28), (x - s * 22, ey), (x + s * 34, ey + 26)], OUT, 13, amp=.3)
            pen.line([(x - s * 40, ey - 44), (x + s * 40, ey - 78)], HAIR, 17, amp=.4)
        pen.poly([(cx - 92, cy + 92), (cx - 50, cy + 66), (cx, cy + 82), (cx + 50, cy + 66), (cx + 92, cy + 92), (cx + 70, cy + 142), (cx, cy + 154), (cx - 70, cy + 142)], (96, 34, 46), w=7, amp=1)
        pen.poly([(cx - 44, cy + 112), (cx + 44, cy + 112), (cx + 54, cy + 206), (cx + 26, cy + 246), (cx - 24, cy + 244), (cx - 52, cy + 204)], (240, 120, 136), w=7, amp=1)
        pen.line([(cx, cy + 122), (cx + 2, cy + 206)], (200, 80, 102), 7, amp=.4)
        for s in (-1, 1): pen.line(ellpts(cx + s * 130, cy + 66, 18, 30, a0=110 if s > 0 else 290, a1=250 if s > 0 else 430), mix(sk, OUT, .3), 6, amp=.2)
    elif state == 'joy':
        for s in (-1, 1):
            x = cx + s * 72
            pen.line(ellpts(x, ey + 12, 34, 34, a0=195, a1=345), OUT, 13, amp=.3); pen.line(ellpts(x, ey - 34, 34, 18, a0=205, a1=335), HAIR, 14, amp=.4)
            pen.ell(x + s * 46, cy + 66, 34, 22, fill=(246, 150, 140), outline=None, amp=.5)
        pen.poly(ellpts(cx, cy + 76, 70, 62, a0=0, a1=180), (120, 40, 50), w=7, amp=.5); pen.poly(ellpts(cx, cy + 116, 36, 20), (240, 120, 136), w=0, outline=None, amp=.4)
        pen.poly([(cx - 56, cy + 80), (cx + 56, cy + 80), (cx + 48, cy + 96), (cx - 48, cy + 96)], (255, 255, 255), w=0, outline=None, amp=.2)
    else:                                                                                              # chewing, eyes open
        for s in (-1, 1):
            x = cx + s * 70
            pen.ell(x, ey, 34, 36, fill=(255, 255, 255), w=6, amp=.4); pen.dot(x, ey + 8, 16, OUT); pen.dot(x + 6, ey + 2, 5, (255, 255, 255))
            pen.line([(x - 36, ey - 62), (x + 36, ey - 62)], HAIR, 14, amp=.6)
        pen.ell(cx + 92, cy + 84, 54, 48, fill=mix(sk, (255, 255, 255), .12), outline=None, amp=.5); pen.line(ellpts(cx + 92, cy + 84, 56, 50, a0=-60, a1=70), mix(sk, OUT, .45), 6, amp=.3)
        pen.line([(cx - 40, cy + 94), (cx - 8, cy + 100), (cx + 28, cy + 92)], OUT, 10, amp=.6)
    pen.line(ellpts(cx, cy + 40, 17, 13, a0=20, a1=160), mix(sk, OUT, .5), 7, amp=.2)
G = {(w, s): three(540, 1600, lambda p, w=w, s=s: guest(p, w, s)) for w, s in (('a', 'yuck'), ('a', 'chew'), ('b', 'joy'), ('b', 'chew'))}
def forked(pen):                    # a bitten sprout on a fork, 340x760, sprout centre (170, 170)
    pen.line([(170, 300), (170, 740)], OUT, 40, amp=.3); pen.line([(170, 300), (170, 740)], (206, 212, 226), 26, amp=.3)
    pen.poly([(112, 250), (228, 250), (222, 330), (186, 366), (154, 366), (118, 330)], (206, 212, 226), w=7, amp=.4)
    sprout(pen, 'plain')
def forked_b(pen):
    forked(pen)
    for x, y, r in ((258, 84, 40), (222, 62, 36), (276, 130, 32)): pen.ell(x, y, r, r, fill=(236, 240, 180), outline=None, amp=.6)
    pen.line([(188, 74), (206, 100), (230, 104), (238, 128), (262, 138), (258, 164)], OUT, 6, amp=.6)
FORK = three(340, 760, forked_b)
def heart(pen): pen.poly([(60, 104), (14, 56), (18, 24), (44, 16), (60, 36), (76, 16), (102, 24), (106, 56)], (250, 96, 120), w=6, amp=.5)
HEART = three(120, 120, heart)
def check(pen): pen.ell(110, 110, 96, 96, fill=(88, 190, 100), w=8, amp=.8); pen.line([(62, 114), (98, 150), (160, 76)], (255, 255, 255), 24, amp=.4)
CHECK = three(220, 220, check)

# ------------------------------------------------------------ s2: stalk + caterpillar
def stalk(pen):                     # 640x1100, stem centre x=320
    pen.poly([(280, 160), (360, 160), (376, 1080), (264, 1080)], (170, 196, 112), w=7, amp=1)
    for k in range(9):
        a = math.radians(200 + k * 17.5); L = 250 if k % 2 else 210
        tip = (320 + L * math.cos(a), 190 + L * .72 * math.sin(a)); n = (-math.sin(a), math.cos(a)); m = (320 + L * .6 * math.cos(a), 190 + L * .5 * math.sin(a))
        pen.poly([(320, 200), (m[0] + n[0] * 54, m[1] + n[1] * 54), tip, (m[0] - n[0] * 54, m[1] - n[1] * 54)], SP_D if k % 2 else (98, 154, 70), w=6, amp=1.4)
        pen.line([(320, 200), m, tip], SP_L, 7, amp=.5)
    for j in range(5):
        for x in ((170, 320, 470) if j % 2 == 0 else (236, 404)):
            y = 330 + j * 150
            pen.ell(x, y, 80, 78, fill=SP_D if x != 320 else SP, w=7, amp=1.2)
            for s in (-1, 1): pen.poly([(x, y + 70), (x + s * 58, y + 36), (x + s * 70, y - 24), (x + s * 34, y - 56), (x + s * 6, y - 6)], SP if s < 0 else mix(SP, SP_L, .4), w=4, amp=.8)
            pen.line([(x - 4, y + 60), (x - 40, y - 10)], SP_L, 5, amp=.3); pen.line([(x + 4, y + 60), (x + 42, y - 10)], SP_L, 5, amp=.3)
STALK = three(640, 1100, stalk)
def pillar(pen, mood, ph=0.0):      # orange caterpillar facing left, 560x300
    for k in range(5, 0, -1):
        x, y = 120 + k * 76, 180 + 20 * math.sin(ph + k * 1.3)
        for s in (-14, 14): pen.line([(x + s, y + 46), (x + s * 1.3, y + 74)], OUT, 12, amp=.2)
        pen.ell(x, y, 56, 58, fill=(250, 160, 60) if k % 2 else (255, 206, 96), w=6, amp=.8)
    for s in (-1, 1): pen.line([(112 + s * 20, 100), (104 + s * 44, 40)], OUT, 8, amp=.4); pen.dot(104 + s * 44, 36, 12, (236, 80, 80))
    sick = mood == 'sick'
    pen.ell(116, 158, 76, 72, fill=(190, 206, 96) if sick else (250, 160, 60), w=7, amp=.8)
    for s in (-1, 1):
        x = 96 + s * 30
        if sick:
            pen.line([(x - 14, 128), (x + 14, 156)], OUT, 8, amp=.2); pen.line([(x + 14, 128), (x - 14, 156)], OUT, 8, amp=.2)
        else: pen.ell(x, 142, 21, 23, fill=(255, 255, 255), w=4, amp=.2); pen.dot(x - 5, 144, 9, OUT)
    if sick:
        pen.ell(92, 192, 24, 16, fill=(96, 34, 46), w=5, amp=.3); pen.poly([(80, 194), (106, 194), (108, 236), (92, 248), (78, 234)], (240, 120, 136), w=5, amp=.3)
    elif mood == 'open': pen.ell(82, 192, 28, 24, fill=(96, 34, 46), w=5, amp=.3); pen.poly([(66, 174), (96, 174), (81, 190)], (255, 255, 255), w=3, amp=.1)
    else: pen.ell(60, 190, 24, 18, fill=(250, 190, 110), w=4, amp=.3); pen.line([(70, 200), (100, 200)], OUT, 6, amp=.2)
CRAWL = [make_sprite(560, 300, lambda p: pillar(p, 'ok', k / 6 * 2 * math.pi), seed=1 + k % 3) for k in range(6)]
C_OPEN, C_SICK = three(560, 300, lambda p: pillar(p, 'open')), three(560, 300, lambda p: pillar(p, 'sick'))

# ------------------------------------------------------------ s3: tongues with taste-bud characters
BUDS = [(110, 190), (250, 120), (390, 190), (170, 330), (330, 330)]
def tongue(pen, awake):             # 500x900
    c, d = ((236, 112, 130), (204, 78, 100))
    pen.poly([(20, 1400), (14, 420)] + ellpts(250, 300, 238, 258, a0=180, a1=360) + [(486, 420), (480, 1400)], c, w=9, amp=1.2)
    pen.line([(250, 420), (248, 620), (250, 1390)], d, 14, amp=1)
    rng = random.Random(4)
    for _ in range(70):
        x, y = rng.uniform(50, 450), rng.uniform(440, 1380); pen.ell(x, y, 11, 8, fill=(246, 148, 158), outline=None, amp=.3)
    for x, y in BUDS: pen.ell(x, y + 46, 66, 22, fill=d, outline=None, amp=.6)
TONGUE = three(500, 1400, lambda p: tongue(p, True))
def bud(pen, mood):                 # 170x190 little taste-bud character
    c = (255, 176, 178) if mood != 'yell' else (206, 140, 240)
    pen.poly([(22, 168), (26, 90), (52, 40), (85, 28), (118, 40), (144, 90), (148, 168), (85, 180)], c, w=6, amp=.8)
    if mood == 'sleep':
        for s in (-1, 1): pen.line(ellpts(85 + s * 26, 96, 15, 9, a0=10, a1=170), OUT, 7, amp=.2)
        pen.ell(85, 130, 9, 8, fill=(120, 50, 60), w=4, amp=.2)
        pen.poly([(36, 60), (74, 12), (140, 4), (164, 46), (128, 32), (134, 62)], (96, 120, 214), w=6, amp=.5); pen.ell(162, 54, 15, 15, fill=CREAM, w=5, amp=.4); pen.poly([(32, 56), (138, 56), (140, 76), (30, 76)], CREAM, w=5, amp=.4)
    else:
        for s in (-1, 1): pen.ell(85 + s * 26, 88, 21, 23, fill=(255, 255, 255), w=4, amp=.2); pen.dot(85 + s * 26, 88, 8, OUT)
        if mood == 'yell': pen.ell(85, 138, 24, 24, fill=(96, 34, 46), w=5, amp=.3)
        else: pen.line([(72, 134), (98, 134)], OUT, 6, amp=.2)
BUD = {m: three(170, 190, lambda p, m=m: bud(p, m)) for m in ('ok', 'yell', 'sleep')}

# ------------------------------------------------------------ s4: DNA
NH = 16
def helix(pen, ph, col, gene=True):  # 300x900
    ys = list(range(30, 871, 12)); A = lambda y, o: 150 + 104 * math.sin(y / 118 + ph + o)
    cols = ((240, 100, 110), (90, 190, 140), (90, 150, 240), (250, 200, 90))
    for k, y in enumerate(range(54, 860, 42)):
        x0, x1 = A(y, 0), A(y, math.pi); g = gene and 330 < y < 570
        if abs(x0 - x1) > 26:
            pen.line([(x0, y), (x1, y)], OUT, 22, amp=.2); pen.line([(x0, y), ((x0 + x1) / 2, y)], GOLD if g else cols[k % 4], 13, amp=.2); pen.line([((x0 + x1) / 2, y), (x1, y)], (255, 236, 150) if g else cols[(k + 2) % 4], 13, amp=.2)
    for o in (0, math.pi):
        for (a, b) in zip(ys, ys[1:]):
            pass
        pts = [(A(y, o), y) for y in ys]; pen.line(pts, OUT, 38, amp=.3); pen.line(pts, col if o else mix(col, (255, 255, 255), .35), 25, amp=.3)
        if gene:
            gp = [(A(y, o), y) for y in ys if 330 <= y <= 570]; pen.line(gp, GOLD, 25, amp=.3)
HEL = {n: [make_sprite(300, 900, lambda p: helix(p, k / NH * 2 * math.pi, c), seed=1 + k % 3) for k in range(NH)]
       for n, c in (('one', (120, 170, 240)), ('mom', (244, 130, 170)), ('dad', (96, 190, 220)))}
def tag(pen, text, col): pen.poly(rrect(14, 14, 286, 126, 30), col, w=8, amp=.8); pen.text((150, 74), text, 82, (255, 255, 255), stroke=5, stroke_fill=OUT)
TAG = {t: three(300, 140, lambda p, t=t, c=c: tag(p, t, c)) for t, c in (('MOM', (226, 92, 140)), ('DAD', (60, 140, 190)))}

# ------------------------------------------------------------ s5: bitter meter
def tube(pen):                      # 260x760: open-top glass tube, inside x 40-220, floor y 720
    pen.line([(34, 30), (34, 660), (60, 716), (130, 734), (200, 716), (226, 660), (226, 30)], OUT, 22, amp=.5)
    pen.line([(34, 30), (34, 660), (60, 716), (130, 734), (200, 716), (226, 660), (226, 30)], (220, 238, 250), 10, amp=.5)
    pen.line([(12, 30), (56, 30)], OUT, 22, amp=.3); pen.line([(204, 30), (248, 30)], OUT, 22, amp=.3)
    for k in range(8): pen.line([(170, 640 - k * 72), (206, 640 - k * 72)], OUT, 7, amp=.2)
TUBE = three(260, 760, tube)

# ------------------------------------------------------------ s6: greenhouse
def house(pen):                     # 620x720
    pen.poly([(50, 700), (50, 300), (310, 110), (570, 300), (570, 700)], (176, 220, 226), w=10, amp=1)
    for x in (150, 470): pen.line([(x, 232 if x == 150 else 232), (x, 700)], (250, 252, 255), 12, amp=.5)
    pen.line([(50, 430), (570, 430)], (250, 252, 255), 12, amp=.5); pen.line([(34, 312), (310, 106), (586, 312)], OUT, 34, amp=.6); pen.line([(34, 312), (310, 106), (586, 312)], (236, 90, 130), 20, amp=.6)
    rng = random.Random(3)
    for k in range(9): pen.ell(80 + k * 58, 670 - rng.uniform(0, 30), 44, 40, fill=rng.choice([SP, SP_D, (98, 154, 70)]), w=5, amp=1.4)
    pen.poly(rrect(140, 440, 480, 712, 60), (56, 48, 78), w=9, amp=.8)                                  # doorway
    for k, c in enumerate(((255, 120, 170), (255, 214, 90), (90, 210, 220), (170, 130, 240), (255, 150, 90), (120, 220, 130))):   # streamer curtain
        pen.line([(168 + k * 56, 452), (162 + k * 57, 560 + 18 * (k % 2))], c, 30, amp=2)
    pen.poly(rrect(120, 252, 500, 398, 22), (90, 60, 170), w=9, amp=.8)
    pen.text((310, 332), "THE '90s", 92, (255, 226, 90), stroke=6, stroke_fill=OUT)
HOUSE = three(620, 720, house)

# ------------------------------------------------------------ s7: the Fuzz and its parents
def fur(pen, cx, cy, r, base):
    rng = random.Random(pen.seed * 31 + 9); pen.ell(cx, cy, r, r, fill=base, outline=None, amp=2)
    sh = [mix(base, (40, 50, 80), .22), mix(base, (255, 255, 255), .25), mix(base, (40, 50, 80), .35), base]
    for i in range(100):
        a = 2 * math.pi * i / 100 + rng.uniform(-.03, .03); r0, r1 = r - rng.uniform(4, 14), r + rng.uniform(6, 17)
        pen.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], rng.choice(sh), 4.5, amp=.6)
    for i in range(50):
        a, q, b = rng.uniform(0, 6.28), rng.uniform(0, r - 18), rng.uniform(0, 6.28); x, y = cx + q * math.cos(a), cy + q * math.sin(a)
        pen.line([(x, y), (x + 9 * math.cos(b), y + 9 * math.sin(b))], rng.choice(sh[:2]), 3, amp=.3)
def portrait(pen, guilty):          # 660x460 framed picture of two parent Fuzzes
    pen.poly(rrect(10, 10, 650, 450, 20), (214, 160, 70), w=9, amp=.8); pen.poly(rrect(28, 28, 632, 432, 12), (246, 208, 120), w=5, amp=.5)
    pen.poly([(56, 56), (604, 56), (604, 404), (56, 404)], (120, 70, 90), w=7, amp=.4); pen.ell(330, 220, 250, 150, fill=(150, 92, 108), outline=None, amp=1)
    for who, cx, base in (('mom', 212, (176, 160, 206)), ('dad', 448, (112, 138, 170))):
        cy = 262; fur(pen, cx, cy, 92, base); dx = (-13 if who == 'mom' else 13) if guilty else 0
        for s in (-1, 1):
            x = cx + s * 33
            pen.ell(x, cy - 16, 23, 24, fill=(250, 248, 240), w=4, amp=.3); pen.dot(x + dx, cy - 16 - (9 if guilty else 0), 10, (14, 14, 20))
            pen.dot(cx + s * 56, cy + 18, 12, (236, 130, 144) if guilty else (214, 150, 160))
            if guilty: pen.line([(x - 20, cy - 54), (x + 20, cy - 54)], mix(base, OUT, .6), 8, amp=.2)
        if guilty: pen.ell(cx, cy + 36, 9, 10, fill=(40, 24, 36), w=4, amp=.2)
        else: pen.line(ellpts(cx, cy + 22, 28, 20, a0=10, a1=170), (30, 24, 36), 6, amp=.3)
        if who == 'mom':
            for s in (-1, 1): pen.poly([(cx + 40, cy - 92), (cx + 40 + s * 46, cy - 122), (cx + 40 + s * 46, cy - 64)], (236, 80, 110), w=5, amp=.4)
            pen.ell(cx + 40, cy - 93, 13, 13, fill=(255, 130, 150), w=4, amp=.2)
            for k in range(7): pen.ell(cx - 54 + k * 18, cy + 72 + 14 * math.sin(math.pi * k / 6), 10, 10, fill=CREAM, w=3, amp=.1)
        else:
            for s in (-1, 1): pen.poly([(cx, cy + 12), (cx + s * 34, cy + 4), (cx + s * 62, cy + 14), (cx + s * 36, cy + 28), (cx, cy + 22)], (70, 50, 50), w=4, amp=.3)
            for s in (-1, 1): pen.poly([(cx, cy + 88), (cx + s * 40, cy + 68), (cx + s * 40, cy + 110)], RED, w=5, amp=.3)
PORT, PORT_G = three(660, 460, lambda p: portrait(p, False)), three(660, 460, lambda p: portrait(p, True))
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')
def note(pen): pen.ell(34, 96, 24, 18, rot=-18, fill=HL, w=5, amp=.2); pen.line([(55, 92), (55, 20), (92, 34)], OUT, 14, amp=.2); pen.line([(55, 92), (55, 20), (92, 34)], HL, 7, amp=.2)
NOTE = three(110, 130, note)

# ------------------------------------------------------------ backgrounds
def _half(stops, seed, bad):
    img = bg_canvas(stops, glows=[(540, 800, 620, (206, 232, 120) if bad else (255, 238, 170), .5)])
    def fn(pen):
        rng = random.Random(seed)
        if bad:
            for k in range(9): pen.line([(x, 150 + k * 210 + 34 * math.sin(x / 70 + k)) for x in range(-20, 1110, 22)], (120, 132, 92), 12, amp=1)
        else:
            for k in range(26): x, y = rng.uniform(0, 1080), rng.uniform(80, 1700); pen.ell(x, y, 16, 16, fill=rng.choice([(255, 226, 130), (255, 190, 120), (250, 246, 220)]), outline=None, amp=.6)
    return make_sprite(W, H, fn, seed=seed, base=img)
BAD = _half([(0, (96, 92, 110)), (1, (120, 140, 92))], 3, True); GOOD = _half([(0, (206, 82, 74)), (1, (250, 170, 96))], 5, False)
def _garden():
    img = bg_canvas([(0, (134, 196, 236)), (.6, (226, 240, 250)), (1, (206, 224, 236))], glows=[(860, 320, 420, (255, 250, 214), .8)])
    def fn(pen):
        pen.poly([(-40, 900), (260, 800), (560, 880), (860, 790), (1120, 880), (1120, 1960), (-40, 1960)], (176, 208, 196), w=6)
        for k in range(8): x = -20 + k * 150; pen.poly([(x - 16, 1080), (x - 16, 850), (x, 826), (x + 16, 850), (x + 16, 1080)], (250, 250, 250), w=6, amp=.6)
        pen.line([(-20, 920), (1100, 920)], (250, 250, 250), 22, amp=1); pen.line([(-20, 1000), (1100, 1000)], (250, 250, 250), 22, amp=1)
        pen.poly([(-40, 1070), (1120, 1060), (1120, 1960), (-40, 1960)], (128, 92, 74), w=7)
        for j in range(7): pen.line([(-20, 1130 + j * 110), (540, 1116 + j * 112), (1100, 1134 + j * 110)], (104, 72, 60), 12, amp=2)
        rng = random.Random(2)
        for _ in range(60): pen.ell(rng.uniform(0, 1080), rng.uniform(1080, 1880), 26, 9, fill=(238, 244, 250), outline=None, amp=.6)
    return make_sprite(W, H, fn, seed=5, base=img)
GARDEN = _garden()
MOUTH = downsample(bg_canvas([(0, (74, 24, 48)), (.5, (126, 42, 66)), (1, (90, 28, 50))], glows=[(540, 520, 520, (200, 90, 110), .5)]), W, H)
def _teeth(pen):
    for k in range(7): pen.poly(rrect(-70 + k * 176, -60, 96 + k * 176, 150 + 26 * math.sin(math.pi * k / 6) * -1, 46), (250, 248, 238), w=8, amp=.8)
MOUTH.alpha_composite(make_sprite(W, H, _teeth, seed=2))
LAB = downsample(bg_canvas([(0, (26, 34, 84)), (1, (66, 66, 140))], glows=[(540, 780, 720, (120, 150, 230), .6)]), W, H)
def _kitchen():
    img = bg_canvas([(0, (250, 214, 150)), (1, (244, 186, 120))])
    def fn(pen):
        for k in range(14):
            for j in range(16):
                if (k + j) % 2: pen.poly([(k * 80, j * 80), (k * 80 + 80, j * 80), (k * 80 + 80, j * 80 + 80), (k * 80, j * 80 + 80)], (255, 226, 172), outline=None, w=0, amp=.4)
        pen.poly([(-40, 1120), (1120, 1120), (1120, 1960), (-40, 1960)], (150, 96, 70), w=8); pen.poly([(-40, 1120), (1120, 1120), (1120, 1176), (-40, 1176)], (190, 128, 90), w=8)
    return make_sprite(W, H, fn, seed=3, base=img)
KITCH = _kitchen()
def _field():
    img = bg_canvas([(0, (90, 180, 230)), (.55, (200, 236, 240)), (1, (150, 200, 110))], glows=[(240, 340, 380, (255, 250, 200), .8)])
    def fn(pen):
        pen.poly([(-40, 860), (300, 780), (700, 850), (1120, 770), (1120, 1960), (-40, 1960)], (146, 196, 100), w=6)
        pen.poly([(-40, 1060), (1120, 1050), (1120, 1960), (-40, 1960)], (120, 172, 82), w=7)
        for j in range(5):
            for k in range(8): pen.ell(60 + k * 150 + (70 if j % 2 else 0), 1190 + j * 150, 46, 36, fill=SP_D if (j + k) % 3 else SP, w=5, amp=1.4)
    return make_sprite(W, H, fn, seed=7, base=img)
FIELD = _field()
def _dining():
    img = bg_canvas([(0, (96, 40, 60)), (1, (140, 62, 70))], glows=[(540, 620, 640, (255, 200, 130), .55)])
    def fn(pen):
        for k in range(12): pen.line([(k * 100 - 10, 0), (k * 100 - 10, 1100)], (124, 54, 70), 16, amp=.8)
        for k in range(23):                                                                            # garland
            x = k * 50 - 10; y = 130 + 70 * abs(math.sin(x / 1080 * 2 * math.pi)); pen.ell(x, y, 42, 32, fill=(44, 110, 76), w=5, amp=2.4)
            if k % 2: pen.ell(x, y + 26, 15, 18, fill=[(255, 90, 90), GOLD, (110, 170, 255)][k % 3], w=4, amp=.2)
        pen.poly([(-40, 1060), (1120, 1060), (1120, 1960), (-40, 1960)], (248, 244, 236), w=8)            # tablecloth
        for k in range(8):
            pen.poly([(k * 160 - 20, 1066), (k * 160 + 30, 1066), (k * 160 + 30, 1920), (k * 160 - 20, 1920)], (220, 74, 80), outline=None, w=0, amp=.6)
        pen.line([(-20, 1060), (1100, 1060)], OUT, 9, amp=1)
        for x in (96, 984):                                                                            # candles
            pen.poly([(x - 24, 850), (x + 24, 850), (x + 24, 1070), (x - 24, 1070)], CREAM, w=6, amp=.4); pen.ell(x, 1076, 62, 18, fill=GOLD, w=6, amp=.4)
            pen.poly([(x, 770), (x + 20, 816), (x, 846), (x - 20, 816)], (255, 190, 70), w=5, amp=.4)
    return make_sprite(W, H, fn, seed=4, base=img)
DINING = _dining()
def plate(pen):                     # 560x220 with a heap of sprouts drawn on top separately
    pen.ell(280, 130, 262, 74, fill=(246, 248, 252), w=8, amp=.8); pen.ell(280, 120, 190, 46, fill=(222, 230, 240), w=4, amp=.5)
PLATE = three(560, 220, plate)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE: the same sprout, two siblings: one green and gagging, one in heaven; both bite again
    t_b = 1.55                # second bite
    img = BAD.copy()
    def person(side):
        who = 'a' if side == 0 else 'b'; x = 270 + 540 * side; chew = t_b < tl < t_b + .62
        st = 'chew' if chew else ('yuck' if side == 0 else 'joy'); lay = (BAD if side == 0 else GOOD).copy()
        k = 1 + .02 * math.sin(tl * 22) if chew else 1.0
        jx = 9 * math.sin(tl * 46) * (1 if not chew else 0) if side == 0 else 12 * math.sin(tl * 5.2)
        paste(lay, G[(who, st)][boil(frame)], x + jx, 1162 + (6 * math.sin(tl * 7) if side else 0), 1.0, rot=(2.2 if side else 0) * math.sin(tl * 5.2), sy=k)
        near = math.sin(math.pi * seg(tl, t_b - .28, t_b + .3))
        paste(lay, FORK[boil(frame, off=side)], x + lerp(150, 46, near), lerp(1278, 1096, near) + 12 * math.sin(tl * 6 + side), .9, rot=-9 + 8 * near)
        if side == 0 and not chew:
            for j in range(4):
                q = (tl * .9 + j / 4) % 1; paste(lay, DROP[boil(frame, off=j)], x + (-1 if j % 2 else 1) * (120 + 100 * q), 690 - 120 * math.sin(math.pi * q) + 180 * q, .5 * math.sin(math.pi * min(1, q + .15)), rot=40 * (1 if j % 2 else -1))
        if side == 1 and not chew:
            for j in range(4):
                q = (tl * .55 + j / 4) % 1; paste(lay, HEART[boil(frame, off=j)], x + (-1 if j % 2 else 1) * (186 + 14 * math.sin(tl * 4 + j)), 900 - 400 * q, .72 * math.sin(math.pi * min(1, q * 1.1 + .1)), rot=14 * math.sin(tl * 3 + j))
        return lay
    L, R = person(0), person(1)
    img.paste(L.crop((0, 0, 540, H)), (0, 0)); img.paste(R.crop((540, 0, W, H)), (540, 0))
    ImageDraw.Draw(img).line([(540, 0), (540, H)], fill=(255, 255, 255), width=12)
    u = ease_back(seg(tl, T_PICKY + .2, T_PICKY + .5), 2)
    if u > 0: paste(img, CHECK[boil(frame)], 130, 560, .95 * u, rot=-8); sparkle(img, 210, 470, 54 * math.sin(math.pi * seg(tl, T_PICKY + .3, T_PICKY + .9)))
    return img

T_BITE = 1.0
def s2(tl, frame, sd):        # BUG REPELLENT: a caterpillar takes a bite, gets a mouthful of bitter, falls off
    img = GARDEN.copy(); a = tl - T_BITE
    paste(img, STALK[boil(frame)], 380, 892, 1.0, rot=.8 * math.sin(tl * 2) + (3 * math.exp(-a * 4) * math.sin(a * 24) if a > 0 else 0))
    bx, by = 544, 826
    if a > .12:                                                                                        # bite mark + ooze
        d = ImageDraw.Draw(img)
        for x, y, r in ((bx + 12, by - 34, 26), (bx + 22, by + 4, 28), (bx + 8, by + 38, 24)): d.ellipse([x - r, y - r, x + r, y + r], fill=(236, 240, 180), outline=OUT, width=6)
        d.ellipse([bx - 2, by - 24, bx + 30, by + 24], fill=(236, 240, 180))
        for j in range(7):
            q = (a * 1.15 + j * .37) % 1; go = seg(a, .12 + j * .06, .3 + j * .06)
            paste(img, DROP[boil(frame, off=j)], bx + 26 + (30 + 24 * (j % 3)) * q, by - 60 * math.sin(math.pi * min(1, q * 1.4)) + 300 * q * q, .66 * go * (1 - seg(q, .85, 1)), rot=-20)
    fall = seg(tl, 2.35, 3.1)
    if a < 0:
        paste(img, (C_OPEN if a > -.2 else CRAWL)[boil(frame) if a > -.2 else int(tl * 12) % 6], lerp(1240, 812, ease_out(seg(tl, 0, T_BITE - .15))) - 18 * seg(a, -.2, 0), 856, .98)
    else:
        sp = C_SICK if a > .5 else CRAWL
        paste(img, sp[boil(frame) if a > .5 else int(tl * 16) % 6], 806 + 50 * seg(a, .4, .7) + 60 * fall + (7 * math.sin(tl * 50) if .5 < a and fall == 0 else 0), 856 + 200 * ease_in(fall), .98, rot=-168 * ease(fall) if fall < 1 else -168)
        if a > .5:
            for j in range(3): q = tl * 5 + j * 2.1; sparkle(img, 780 + 110 * fall + 90 * math.cos(q), 746 + 200 * ease_in(fall) + 22 * math.sin(q), 24, color=(220, 180, 255))
    overlay(img, 'BUG REPELLENT?', ease_back(seg(a, .45, .75)), size=104)
    return shake(img, 8 * (1 - seg(a, .1, .35)) if a > .1 else 0, frame)

def s3(tl, frame, sd):        # SAME SPROUT: bitter drops land on two tongues; one set of taste buds freaks out, the other sleeps through it
    img = MOUTH.copy(); t_hit = .5
    for side in (0, 1):
        x0 = 272 + 536 * side; y0 = 1180 + 4 * math.sin(tl * 5 + side)
        hot = side == 0 and tl > t_hit
        paste(img, TONGUE[boil(frame, off=side)], x0 + (6 * math.sin(tl * 44) if hot else 0), y0 + 255, 1.02)
        for j, (bx, by) in enumerate(BUDS):
            x, y = x0 + (bx - 250) * 1.02, y0 + (by - 450) * 1.02
            if side == 0:
                go = seg(tl, t_hit + j * .07, t_hit + .1 + j * .07); jump = abs(math.sin(tl * 13 + j * 1.7)) * 22 * go
                if go > 0: glow(img, x, y, 130, (214, 120, 255), .7 * go)
                paste(img, BUD['yell' if go > 0 else 'ok'][boil(frame, off=j)], x, y - 18 - jump, .86)
            else: paste(img, BUD['sleep'][boil(frame, rate=8, off=j)], x, y - 18 + 4 * math.sin(tl * 3 + j), .86, sy=1 + .03 * math.sin(tl * 3 + j))
    for side in (0, 1):
        for j in range(6):
            t0 = .12 + j * .33 ; a = tl - t0
            if a < 0: continue
            bx, by = BUDS[(j * 2 + side) % 5]; tx, ty = 272 + 536 * side + (bx - 250), 1180 + (by - 450) - 90; q = a / .38; sx = 540 + (-60 if side == 0 else 60)
            if q < 1: paste(img, DROP[boil(frame, off=j)], lerp(sx, tx, q), lerp(590, ty, q * q) - 80 * math.sin(math.pi * q), .62)
            elif side == 1 and q < 2.2:                                                                 # bounces off the sleepers
                b = q - 1; paste(img, DROP[boil(frame, off=j)], tx + (200 if j % 2 else 120) * b, ty - 170 * math.sin(math.pi * min(1, b)) + 260 * max(0, b - .6), .62 * (1 - seg(b, .8, 1.2)), rot=-200 * b)
            elif side == 0 and q < 1.5: sparkle(img, tx, ty + 30, 60 * math.sin(math.pi * (q - 1) * 2), color=(226, 170, 255))
    paste(img, SPR['angry'][boil(frame)], 540, 520 + 10 * math.sin(tl * 6), .86, rot=5 * math.sin(tl * 9))
    for j in range(3):                                                                                  # Zzz
        q = (tl * .55 + j / 3) % 1; ImageDraw.Draw(img).text((930 + 40 * math.sin(q * 5), 800 - 230 * q), 'Z', font=font(FONT_CAP, int(40 + 50 * q)), fill=(220, 230, 255), anchor='mm', stroke_width=6, stroke_fill=OUT)
    overlay(img, 'SAME SPROUT', ease_back(seg(tl, .2, .5)), size=118)
    return img

def s4(tl, frame, sd):        # ONE GENE, then TWO COPIES: mom's and dad's strands slide in and click side by side
    img = LAB.copy(); k = int(tl * 11) % NH; c = tl - T_COPIES + .12
    rng = random.Random(5); d = ImageDraw.Draw(img)
    for j in range(40): x, y = rng.uniform(0, W), (rng.uniform(0, 1300) - 30 * tl) % 1300; r = rng.uniform(2, 6); d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 170, 240))
    if c < .22:
        s = ease_back(seg(tl, 0, .3), 1.4) * (1 - ease_in(seg(c, 0, .22)) * .9); z = lerp(.84, .96, ease(seg(tl, .5, 1.3)))
        glow(img, 540, 800, 330 + 20 * math.sin(tl * 6), (255, 214, 110), .75 * seg(tl, .5, .9) * (1 if c < 0 else 0)); paste(img, HEL['one'][k], 540, 800, s * z)
        if c < 0:
            v = seg(tl, .8, 1.5)
            for j in range(4): sparkle(img, 540 + (150 if j % 2 else -150), 700 + j * 60, 50 * math.sin(math.pi * seg(v, j * .12, .6 + j * .12)))
    if c > 0:
        u = ease_out(seg(c, .05, .55)); gap = lerp(0, 1, 0); hit = seg(c, .5, .9)
        for side, n, t in ((-1, 'mom', 'MOM'), (1, 'dad', 'DAD')):
            x = 540 + side * lerp(820, 196, u); glow(img, x, 780, 220, (255, 214, 110), .5 * u)
            paste(img, HEL[n][(k + (0 if side < 0 else 5)) % NH], x, 780, .88, rot=side * -4 * (1 - u))
            v = ease_back(seg(c, .55 + (.25 if side > 0 else 0), .8 + (.25 if side > 0 else 0)), 2)
            paste(img, TAG[t][boil(frame)], x, 1110, .9 * v, rot=side * 4)
        sparkle(img, 540, 780, 110 * math.sin(math.pi * hit))
    if c < 0: overlay(img, 'ONE GENE', ease_back(seg(tl, .7, 1.0)), size=128)
    else: overlay(img, 'TWO COPIES', ease_back(seg(c, .1, .4)), size=124)
    return shake(img, 8 * (1 - seg(c, .5, .75)) if c > .5 else 0, frame)

def liquid(img, cx, floor, h, t, col=BIT, w=178):
    if h < 4: return
    d = ImageDraw.Draw(img); y = floor - h
    top = [(cx - w / 2 + i * w / 18, y + 9 * math.sin(t * 7 + i * .7)) for i in range(19)]
    d.polygon(top + [(cx + w / 2, floor - 60), (cx + w / 2 - 26, floor - 12), (cx, floor), (cx - w / 2 + 26, floor - 12), (cx - w / 2, floor - 60)], fill=col)
    d.line(top, fill=(216, 168, 250), width=12)
    rng = random.Random(int(cx))
    for j in range(9):
        q = (t * rng.uniform(.5, 1.1) + rng.random()) % 1; r = rng.uniform(5, 12); x = cx + rng.uniform(-.4, .4) * w
        if q * h < h - 20: d.ellipse([x - r, floor - 20 - q * (h - 30) - r, x + r, floor - 20 - q * (h - 30) + r], outline=(216, 168, 250), width=4)

def s5(tl, frame, sd):        # +60% BITTER: same veggies, two meters; the strong-copies one climbs 60% higher
    img = KITCH.copy(); fl = 1012; unit = 330
    h1 = unit * ease_out(seg(tl, .5, 1.5)); h2 = unit * ease_out(seg(tl, .5, 1.4)) * 1.0 + unit * .6 * ease_back(seg(tl, T_TASTED + .1, T_TASTED + 1.0), 1.2)
    for x, h, lab in ((300, h1, 'WEAK COPIES'), (780, h2, 'STRONG COPIES')):
        jig = 5 * math.sin(tl * 40) * seg(tl, T_TASTED + .1, T_TASTED + .3) * (1 - seg(tl, T_TASTED + 1.2, T_TASTED + 1.6)) if x > 540 else 0
        paste(img, TUBE[0], x, 660, 1.0, alpha=.0); ImageDraw.Draw(img).rectangle([x - 96, 320, x + 96, fl - 40], fill=(255, 244, 220))
        ImageDraw.Draw(img).polygon([(x - 96, fl - 50), (x + 96, fl - 50), (x + 66, fl - 8), (x, fl), (x - 66, fl - 8)], fill=(255, 244, 220))
        liquid(img, x + jig, fl, h, tl, w=186); paste(img, TUBE[boil(frame)], x + jig, 660)
        ImageDraw.Draw(img).text((x, 1076), lab, font=font(FONT_CAP, 50), fill=CREAM, anchor='mm', stroke_width=8, stroke_fill=OUT)
    if tl > 1.5:                                                                                        # dashed line carries the first level across
        u = ease(seg(tl, 1.5, 2.0)); y = fl - unit; d = ImageDraw.Draw(img)
        for j in range(int(24 * u)): x = 212 + j * 28; d.line([(x, y), (x + 16, y)], fill=(255, 255, 255), width=10) if not 690 < x < 0 else None
    v = seg(tl, T_TASTED + .6, T_TASTED + 1.0)
    if v > 0:
        for j in range(8):
            q = (tl * .9 + j / 8) % 1; paste(img, DROP[boil(frame, off=j)], 780 + (120 + 70 * (j % 3) * .5) * (1 if j % 2 else -1) * q, 480 - 150 * math.sin(math.pi * min(1, q * 1.2)) + 300 * q * q, .46 * v * (1 - seg(q, .8, 1)))
    for j, (sp, x, s) in enumerate(((BROC, 540, .62),)):
        hop = abs(math.sin(tl * 6 + j)) * 16; paste(img, sp[boil(frame, off=j)], x, 1000 - hop, s)
    paste(img, SPR['awe'][boil(frame)], 540, 790 - abs(math.sin(tl * 6 + 1)) * 14, .5); paste(img, KALE[boil(frame, off=1)], 540, 640 - abs(math.sin(tl * 6 + 2)) * 12, .5)
    overlay(img, '+60% BITTER', ease_back(seg(tl, T_TASTED + .35, T_TASTED + .65), 2.2), y=222, size=124)
    return img

def s6(tl, frame, sd):        # LESS BITTER: a grumpy sprout rolls into the '90s greenhouse and comes out sweet(er)
    img = FIELD.copy(); hx = 590; t_in, t_out = T_NINE + .75, T_NINE + 1.3
    busy = t_in - .1 < tl < t_out + .1; hop = abs(math.sin(tl * 18)) * 18 if busy else 0
    paste(img, HOUSE[boil(frame)], hx, 760 - hop, 1.0, rot=(2.5 * math.sin(tl * 26) if busy else 0), sy=1 + (.03 * math.sin(tl * 30) if busy else 0))
    g = Image.new('RGBA', img.size, (0, 0, 0, 0)); gy = 1010
    if tl < t_in:
        u = ease_in(seg(tl, T_NINE - .1, t_in)); x = lerp(190, hx, u) + (5 * math.sin(tl * 40) if u == 0 else 0)
        paste(img, SPR_OLD[boil(frame)], x, lerp(gy, 985, u), lerp(1.0, .62, u), rot=-300 * u)
        if u < .1:
            for j in range(6):
                q = (tl * .95 + j / 6) % 1; paste(img, DROP[boil(frame, off=j)], x + (60 + 60 * q + 12 * (j % 3)) * (1 if j % 2 else -1), gy - 120 - 70 * math.sin(math.pi * q) + 230 * q * q, .6 * math.sin(math.pi * min(1, q + .1)))
    if busy:
        for j in range(6): q = (tl * 2 + j / 6) % 1; sparkle(img, hx + 280 * math.cos(j * 1.1), 520 - 200 * q + 60 * math.sin(j * 2), 60 * math.sin(math.pi * q), color=(255, 236, 160))
    if tl > t_out:
        u = ease_out(seg(tl, t_out, t_out + .6)); x = lerp(hx, 330, u); b = tl - t_out - .6
        y = lerp(985, 985, u) - 150 * math.sin(math.pi * seg(tl, t_out, t_out + .6)) - (abs(math.sin(b * 6)) * 46 if b > 0 else 0)
        glow(img, x, y, 270, (255, 246, 170), .7 * u); paste(img, SPR['happy'][boil(frame)], x, y, lerp(.6, 1.22, u), rot=-360 * (1 - u))
        for j in range(5): sparkle(img, x + 210 * math.cos(j * 1.3 + tl), y + 180 * math.sin(j * 1.3 + tl), 34 + 18 * math.sin(tl * 6 + j))
        q = (tl * .7) % 1; paste(img, DROP[boil(frame)], x + 120, y - 40 + 190 * q * q, .42 * math.sin(math.pi * min(1, q + .1)))   # one little drop left: less, not zero
    overlay(img, 'LESS BITTER', ease_back(seg(tl, t_out + .35, t_out + .65)), size=122)
    return img

def s7(tl, frame, sd):        # PAYOFF: the Fuzz tries one, hates it, and looks up at the family portrait; mom and dad whistle innocently
    img = DINING.copy(); fx, fy = 540, 905; t_h, t_e = .5, 1.0; bl = tl - T_BLAME
    for x in (96, 984): glow(img, x, 806, 150 + 12 * math.sin(tl * 13 + x), (255, 190, 90), .6)
    if bl > 0: glow(img, 540, 560, 460, (255, 226, 140), .7 * seg(bl, 0, .3))
    paste(img, (PORT_G if bl > -.05 else PORT)[boil(frame)], 540, 545, 1.0 + .05 * ease_back(seg(bl, 0, .3), 2), rot=(2.5 * math.exp(-bl * 2.5) * math.sin(bl * 16) if bl > 0 else 0))
    mood = FUZZ_W if t_h < tl < t_e or tl > T_GROSS - .05 else FUZZ_H
    chew = t_e <= tl < T_GROSS - .05; gross = tl > T_GROSS - .05
    sy = 1 + (.07 * math.sin(tl * 24) if chew else 0); sx = 1 - (.05 * math.sin(tl * 24) if chew else 0)
    if gross: glow(img, fx, fy, 230, (150, 220, 80), .75 * seg(tl, T_GROSS - .05, T_GROSS + .2))
    late = tl > END_TAG - B[6] + .2
    paste(img, (FUZZ_W if not late else FUZZ_H)[boil(frame)] if gross else mood[boil(frame)], fx + (8 * math.sin(tl * 50) if gross and tl < T_GROSS + .6 else 0), fy - (abs(math.sin(tl * 5.5)) * 24 if late else 0), 1.12, sx=sx, sy=sy)
    if gross and tl < T_BLAME + .5:
        for j in range(6): q = ((tl - T_GROSS) * 1.1 + j / 6) % 1; paste(img, DROP[boil(frame, off=j)], fx + (1 if j % 2 else -1) * (130 + 150 * q), fy - 130 * math.sin(math.pi * q) + 150 * q * q, .55 * math.sin(math.pi * min(1, q + .12)))
    paste(img, PLATE[boil(frame)], 540, 1096, 1.0)
    for x, y, s in ((430, 1060, .42), (650, 1062, .42), (500, 1078, .46), (584, 1076, .46)): paste(img, SPR['scared' if not late else 'plain'][boil(frame, off=x)], x, y, s)
    if tl < t_e:                                                                                         # one volunteers
        u = seg(tl, t_h - .1, t_e); x, y = lerp(300, fx, u), lerp(1060, fy + 30, u) - 210 * math.sin(math.pi * u)
        paste(img, SPR['happy' if u < .5 else 'scared'][boil(frame)], x, y, lerp(.5, .2, seg(u, .55, 1)) , rot=-360 * u)
    if t_e < tl < t_e + .6:
        for j in range(8): a = j * .8; q = seg(tl, t_e, t_e + .6); ImageDraw.Draw(img).ellipse([fx + 150 * q * math.cos(a) - 8, fy + 40 + 110 * q * math.sin(a) + 120 * q * q - 8, fx + 150 * q * math.cos(a) + 8, fy + 40 + 110 * q * math.sin(a) + 120 * q * q + 8], fill=SP_L, outline=OUT, width=3)
    if bl > .1:
        for j in range(4): q = (bl * .6 + j / 4) % 1; paste(img, NOTE[boil(frame, off=j)], 540 + (1 if j % 2 else -1) * (350 + 40 * math.sin(q * 6)), 640 - 250 * q, .62 * math.sin(math.pi * min(1, q + .1)) * seg(bl, .1, .3), rot=12 * math.sin(tl * 4 + j))
    overlay(img, 'BLAME THEM!', ease_back(seg(bl, .05, .3), 2.2), y=268, size=122)
    return shake(img, 9 * (1 - seg(tl, T_GROSS, T_GROSS + .35)) if tl > T_GROSS else 0, frame)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    crunch = lambda: A.rustle(0.18)
    sfx = [(A.boing(), 0.02, 0.35, -0.5), (A.chime(1318.5), 0.1, 0.22, 0.5), (A.slurp(), 0.45, 0.25, -0.5)] + [(crunch(), 1.55 + k * .15, 0.45, (-.3, .3)[k % 2]) for k in range(4)]
    sfx += [(A.boing(), 2.2, 0.4, -0.5), (A.chime(1568), 2.25, 0.22, 0.5), (A.stamp(), .15 + T_PICKY + .2, 0.4, -0.6), (A.sparkles(), .15 + T_PICKY + .3, 0.22, -0.4)]
    b = B[1]; sfx += [(A.tick(500 + 60 * (k % 2), 0.05), b + .1 + k * .12, 0.25, .5) for k in range(6)] + [(crunch(), b + T_BITE, 0.6, 0.2), (A.slurp(), b + T_BITE + .2, 0.4, 0.2), (A.boing(), b + T_BITE + .5, 0.35, 0.3), (A.whoosh(0.5, False), b + 2.4, 0.3, 0.4), (A.thud(), b + 3.02, 0.5, 0.4)]
    b = B[2]; sfx += [(A.pop(), b + .5 + k * .33, 0.35, -.5) for k in range(5)] + [(A.boing(), b + .52 + k * .66, 0.16, .5) for k in range(3)] + [(A.crowd(1.6), b + .55, 0.18, -.5), (A.chime(880), b + .55, 0.2, -.4)]
    b = B[3]; sfx += [(A.whoosh(0.4), b + .02, 0.3, 0), (A.sparkles(), b + .7, 0.25, 0), (A.whoosh(0.5), b + T_COPIES - .08, 0.4, 0), (A.stamp(), b + T_COPIES + .4, 0.45, 0), (A.pop(), b + T_COPIES + .5, 0.3, -.5), (A.pop(), b + T_COPIES + .75, 0.3, .5)]
    b = B[4]; sfx += [(A.slurp(), b + .5, 0.3, 0), (A.whoosh(0.9), b + .5, 0.18, 0)] + [(A.tick(700 + 70 * k, 0.05), b + T_TASTED + .1 + k * .09, 0.3, .5) for k in range(9)] + [(A.whoosh(0.8), b + T_TASTED + .1, 0.35, .4), (A.splash(), b + T_TASTED + .95, 0.35, .5), (A.chime(1046.5), b + T_TASTED + .4, 0.2, 0)]
    b = B[5]; sfx += [(A.thud(), b + .05, 0.3, -.5), (A.slurp(), b + .4, 0.2, -.5), (A.whoosh(0.6), b + T_NINE, 0.35, -.2), (A.rustle(0.4), b + T_NINE + .7, 0.5, 0), (A.boing(), b + T_NINE + .85, 0.35, 0), (A.boing(), b + T_NINE + 1.05, 0.3, .2), (A.sparkles(), b + T_NINE + 1.3, 0.3, 0), (A.pop(), b + T_NINE + 1.32, 0.4, 0), (A.chime(1318.5), b + T_NINE + 1.9, 0.25, 0)]
    b = B[6]; sfx += [(A.pop(), b + .4, 0.35, -.3), (A.whoosh(0.4), b + .45, 0.25, 0)] + [(crunch(), b + 1.0 + k * .2, 0.5, 0) for k in range(4)] + [(A.boing(), b + T_GROSS, 0.45, 0), (A.slurp(), b + T_GROSS + .1, 0.25, 0), (A.stamp(), b + T_BLAME + .05, 0.4, 0), (A.whistle(0.5), b + T_BLAME + .95, 0.2, -.4), (A.whistle(0.6), b + T_BLAME + 1.6, 0.18, .4), (A.sparkles(), b + T_BLAME + 1.5, 0.15, 0)]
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
