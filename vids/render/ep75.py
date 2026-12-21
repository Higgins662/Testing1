"""Ep 75 Face Backpack (daily run Dec 21, 2026): template v2 loop, Fenrir, synthwave, for Dec 26.
Hamster cheek pouches stretch from the cheeks back toward the shoulders (Merck Vet Manual, pet owner and
professional versions; full pouches "more than double the width of the animal's head and shoulders").
Whole baby carrots disappear into the pouch (National Geographic, Latney). Adult Syrian hamsters don't eat from
the pouch; they put the food on a hoard pile and eat from that (Buckley et al. 2007, J. Exp. Biol. 210:3096).
PBS Nature: pouches carry food back to underground storage chambers."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep75'
STYLE = 'synth'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['WHOLE', 'BABY', 'CARROT', 'WHERE'], 1: ['STRETCHY', 'POUCH', 'SHOULDERS.'],
                                                    2: ["DOESN'T", 'EAT'], 3: ['HOME', 'SECRET', 'PILE.'],
                                                    4: ['TWICE', 'WIDE:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "WHERE'D IT GO?!"
CORNER_FUZZ = 'shock'
SERIES = None

GOLD = (226, 162, 86)
GOLD_D = (184, 120, 58)
CREAM = (252, 238, 210)
PINK = (240, 168, 168)
CARROT = (246, 132, 40)
CARROT_D = (206, 96, 26)
LEAF = (96, 172, 80)
SHAV = (238, 210, 150)
SHAV_D = (204, 168, 104)
XR = (24, 46, 86)
XR_L = (150, 220, 255)
SOIL = (120, 82, 54)
SOIL_D = (92, 60, 40)
TUN = (64, 42, 30)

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

# ------------------------------------------------------------ backgrounds
def _cage():
    img = bg_canvas([(0, (120, 92, 160)), (0.5, (170, 120, 170)), (0.62, (236, 196, 150)), (1, (214, 170, 116))],
                    glows=[(540, 760, 560, (255, 226, 180), 0.45), (860, 400, 240, (255, 170, 220), 0.3)])
    def fn(pen):
        for k in range(12):                                           # cage bars
            x = 40 + k * 92
            pen.line([(x, 120), (x, 1120)], (210, 206, 220), 6, amp=0.4)
        pen.line([(0, 150), (1080, 150)], (210, 206, 220), 8, amp=0.4)
        pen.poly([(-40, 1110), (1120, 1110), (1120, 1960), (-40, 1960)], SHAV, w=6, amp=1.2)   # shavings floor
        rng = random.Random(7)
        for _ in range(70):                                           # curly shavings
            x, y = rng.uniform(0, 1080), rng.uniform(1120, 1900)
            a = rng.uniform(0, 6.28)
            pts = [(x + 26 * math.cos(a + i * 0.5) * (1 - i / 14), y + 12 * math.sin(a + i * 0.5)) for i in range(10)]
            pen.line(pts, rng.choice([SHAV_D, (226, 190, 124), (250, 228, 176)]), 4, amp=0.5)
        pen.ell(880, 1150, 120, 34, fill=(120, 170, 220), w=6, amp=0.5)          # food bowl
        pen.poly([(760, 1150), (1000, 1150), (976, 1220), (784, 1220)], (120, 170, 220), w=6, amp=0.5)
        for k in range(9):
            pen.dot(800 + k * 20, 1146 - (k % 3) * 6, 7, (200, 160, 90))
        pen.ell(180, 1180, 70, 22, fill=(200, 150, 96), w=5, amp=0.5)           # a little log
    return make_sprite(W, H, fn, seed=2, base=img)
CAGE = _cage()

XLAB = downsample(bg_canvas([(0, (18, 26, 52)), (1, (10, 14, 32))], glows=[(540, 860, 640, (40, 90, 160), 0.6)]), W, H)

def _burrow():
    img = bg_canvas([(0, (150, 200, 240)), (0.17, (190, 226, 250)), (0.18, (110, 170, 80)), (0.2, SOIL), (1, SOIL_D)])
    def fn(pen):
        pen.poly([(-40, 340), (1120, 340), (1120, 380), (-40, 380)], (110, 170, 80), w=6, amp=1.5)     # grass edge
        for k in range(16):
            x = k * 72 + 10
            pen.line([(x, 350), (x + 8, 318), (x + 16, 350)], (90, 150, 64), 4, amp=0.4)
        rng = random.Random(3)
        for _ in range(60):                                           # pebbles
            pen.ell(rng.uniform(0, 1080), rng.uniform(420, 1900), rng.uniform(6, 16), rng.uniform(5, 11),
                    fill=rng.choice([(140, 100, 70), (104, 70, 48)]), outline=None, amp=0.4)
        path = TUNNEL
        for i in range(len(path) - 1):                                # tunnel
            pen.line([path[i], path[i + 1]], TUN, 150, amp=0.6)
        pen.ell(720, 900, 280, 160, fill=TUN, outline=None, amp=1)    # stash chamber
        pen.line(path, (74, 50, 36), 6, amp=0.8)
    return make_sprite(W, H, fn, seed=4, base=img)
TUNNEL = [(200, 330), (230, 470), (360, 580), (540, 660), (660, 760), (700, 840)]
BURROW = _burrow()

# ------------------------------------------------------------ sprites
HW, HH = 560, 440                                  # hamster, side view facing right
MOUTH = (486, 248)                                 # in sprite coords
CHEEK = (398, 262)

def hamster(xray=False):
    def fn(pen):
        line = XR_L if xray else OUT
        body = XR if xray else GOLD
        belly = XR if xray else CREAM
        ear = XR if xray else PINK
        foot = XR if xray else PINK
        pen.ell(64, 286, 22, 14, fill=body, outline=line, w=4, amp=0.3)          # stub tail
        pen.ell(250, 270, 196, 146, fill=body, outline=line, w=6, amp=1)         # body
        pen.ell(300, 330, 140, 82, fill=belly, outline=None, amp=0.8)            # belly
        pen.ell(390, 214, 112, 104, fill=body, outline=line, w=6, amp=0.8)       # head
        pen.ell(430, 250, 66, 52, fill=belly, outline=None, amp=0.6)             # muzzle
        for ex, ey in ((316, 112), (392, 104)):                                    # ears
            pen.ell(ex, ey, 34, 32, fill=body, outline=line, w=5, amp=0.4)
            pen.ell(ex, ey + 4, 18, 16, fill=ear, outline=None, amp=0.3)
        pen.dot(446, 196, 15, (20, 16, 20) if not xray else XR_L)                 # eye
        if not xray:
            pen.dot(451, 190, 5, (255, 255, 255))
        pen.ell(490, 226, 12, 10, fill=(232, 120, 140) if not xray else XR, outline=line, w=3, amp=0.2)   # nose
        for k in range(3):                                            # whiskers
            pen.line([(470, 238 + k * 10), (540, 222 + k * 16)], line, 2.5, amp=0.3)
        for fx in (190, 330):                                         # feet
            pen.ell(fx, 408, 30, 14, fill=foot, outline=line, w=4, amp=0.3)
        pen.ell(452, 318, 20, 14, fill=foot, outline=line, w=4, amp=0.3)          # front paw
    return fn
HAM = [make_sprite(HW, HH, hamster(), seed=s) for s in (1, 2, 3)]
HAM_X = [make_sprite(HW, HH, hamster(True), seed=s) for s in (1, 2, 3)]

def cheek(pen):                                    # canvas 240x240: one round, puffed cheek
    pen.ell(120, 120, 104, 98, fill=GOLD, w=6, amp=0.8)
    pen.ell(140, 150, 62, 50, fill=CREAM, outline=None, amp=0.6)
    pen.ell(96, 82, 26, 16, rot=-20, fill=(246, 196, 130), outline=None, amp=0.3)
CHK = [make_sprite(240, 240, cheek, seed=s) for s in (1, 2, 3)]

def carrot(pen):                                   # canvas 320x110: tip on the left, leaves on the right
    pen.poly([(14, 58), (60, 40), (250, 26), (262, 56), (250, 88), (60, 74)], CARROT, w=6, amp=0.6)
    for k in range(5):
        x = 70 + k * 38
        pen.line([(x, 42 - k * 2), (x + 10, 50)], CARROT_D, 3, amp=0.3)
    for k, a in enumerate((-30, 0, 30)):
        r = math.radians(a)
        pen.poly([(258, 56), (258 + 56 * math.cos(r) - 8, 56 + 56 * math.sin(r) - 10),
                  (258 + 60 * math.cos(r) + 6, 56 + 60 * math.sin(r) + 4)], LEAF, w=4, amp=0.3)
CAR = [make_sprite(320, 110, carrot, seed=s) for s in (1, 2, 3)]

def pile(pen):                                     # canvas 460x220: the secret stash
    rng = random.Random(9)
    pen.ell(230, 190, 220, 30, fill=(70, 46, 34), outline=None, amp=0.5)
    for k in range(5):
        x, y, a = 90 + k * 70, 150 - (k % 2) * 30, rng.uniform(-30, 30)
        pen.ell(x, y, 70, 18, rot=a, fill=CARROT, w=5, amp=0.4)
        pen.line([(x + 60 * math.cos(math.radians(a)), y + 60 * math.sin(math.radians(a))),
                  (x + 84 * math.cos(math.radians(a)), y + 84 * math.sin(math.radians(a)) - 14)], LEAF, 7, amp=0.3)
    for _ in range(40):
        pen.ell(rng.uniform(40, 420), rng.uniform(120, 196), 10, 7, rot=rng.uniform(0, 180),
                fill=rng.choice([(220, 190, 120), (90, 80, 70), (240, 220, 160)]), w=2, amp=0.2)
PILE = [make_sprite(460, 220, pile, seed=s) for s in (1, 2, 3)]

def bib(pen):                                      # canvas 220x200
    pen.poly([(30, 20), (190, 20), (200, 120), (110, 186), (20, 120)], (250, 250, 250), w=6, amp=0.6)
    for k in range(4):
        pen.dot(60 + k * 36, 80 + (k % 2) * 30, 11, (240, 120, 130))
BIB = [make_sprite(220, 200, bib, seed=s) for s in (1, 2, 3)]

def fork(pen):                                     # canvas 80x260
    pen.line([(40, 250), (40, 110)], (200, 204, 214), 14, amp=0.2)
    pen.poly([(14, 110), (66, 110), (66, 70), (14, 70)], (200, 204, 214), w=4, amp=0.2)
    for x in (18, 32, 48, 62):
        pen.line([(x, 72), (x, 14)], (200, 204, 214), 7, amp=0.2)
FORK = [make_sprite(80, 260, fork, seed=s) for s in (1, 2, 3)]
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ the hamster at the moment of stuffing
P0 = 0.55                                          # carrot progress at frame 0 (and the final frame)
HX, HY, HS = 520, 990, 1.25                        # hamster center and scale on the cage floor

def sp2img(px, py, x=HX, y=HY, s=HS):
    return x + (px - HW / 2) * s, y + (py - HH / 2) * s

def stuffing(img, frame, p, t, x=HX, y=HY, s=HS, rot=0.0, carrot=True):
    """p: 0 = carrot tip at the lips, cheek empty; 1 = carrot gone, cheek fully puffed"""
    if carrot and p < 0.98:
        mx, my = sp2img(*MOUTH, x, y, s)
        cl = 300 * s * 0.85
        cx = mx + cl / 2 - p * (cl + 20)
        paste(img, CAR[boil(frame, off=1)], cx, my + 4 * math.sin(t * 9), s * 0.85, rot=-3,
              alpha=1.0 if p < 0.9 else (1 - p) * 10)
    chew = 4 * math.sin(t * 16) * (1 if p < 0.98 else 0.3)
    paste(img, HAM[boil(frame)], x, y + chew * 0.3, s, rot=rot)
    c = lerp(0.42, 1.0, ease(p))
    if c > 0.45:
        kx, ky = sp2img(*CHEEK, x, y, s)
        paste(img, CHK[boil(frame, off=2)], kx + 10 * s * c, ky + 8 * s * c + chew, s * c * (1 + 0.04 * math.sin(t * 16)),
              alpha=clamp((c - 0.45) * 8, 0, 1))

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 0.12, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the carrot is already sliding in, the cheek balloons; "?" pops
    img = CAGE.copy()
    p = lerp(P0, 1.0, ease(seg(tl, 0, 1.5)))
    look = math.sin(math.pi * seg(tl, 2.0, 3.2))
    stuffing(img, frame, p, tl, rot=6 * look)
    q = ease_back(seg(tl, 2.2, 2.5))
    if q > 0.02:
        ImageDraw.Draw(img).text((760, 650), '?', font=font(FONT_CAP, int(150 * q)), fill=HL, anchor='mm', stroke_width=10, stroke_fill=OUT)
    return img

def s2(tl, frame, sd):        # TO THE SHOULDERS: x-ray, the pouch glows from cheek back toward the shoulder
    img = XLAB.copy()
    x, y, s = 560, 860, 1.9
    paste(img, HAM_X[boil(frame)], x, y, s)
    g = ease(seg(tl, 0.25, 1.6))
    fx, fy = sp2img(462, 262, x, y, s)                            # front of the pouch (cheek)
    bx, by = sp2img(lerp(462, 262, g), lerp(262, 226, g), x, y, s)  # back end, toward the shoulder
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    n = 24
    for i in range(n + 1):                                        # tapered glowing pouch
        u = i / n
        px, py = lerp(fx, bx, u), lerp(fy, by, u)
        r = (58 - 22 * u) * s * (0.6 + 0.4 * g)
        d.ellipse([px - r, py - r * 0.8, px + r, py + r * 0.8], fill=(255, 200, 120, 120))
    img.alpha_composite(lay)
    glow(img, bx, by, 90, (255, 200, 120), 0.5 * g)
    if g > 0.3:                                                   # the carrot tucked inside
        paste(img, CAR[boil(frame)], lerp(fx, bx, 0.45), lerp(fy, by, 0.45) + 6, s * 0.55, rot=8, alpha=clamp((g - 0.3) * 3, 0, 1))
    d = ImageDraw.Draw(img)                                       # tape measure along it
    ty = max(fy, by) + 120
    d.line([(fx, ty), (lerp(fx, bx, 1), ty)], fill=(255, 220, 80), width=10)
    k = int(abs(bx - fx) / 34)
    for i in range(k + 1):
        tx = fx - i * 34
        d.line([(tx, ty - 14), (tx, ty + (10 if i % 2 else 18))], fill=OUT, width=3)
    tag(img, fx + 30, ty + 70, 'CHEEK', s=0.8 * ease_back(seg(tl, 0.3, 0.6)))
    tag(img, bx - 20, ty + 70, 'SHOULDER', col=HL, s=0.8 * ease_back(seg(tl, 1.5, 1.85)))
    for j in range(3):
        sparkle(img, bx - 60 + j * 60, by - 120 + 20 * math.sin(j), 22 * math.sin(math.pi * seg(tl, 1.6 + j * 0.1, 2.3 + j * 0.1)))
    overlay(img, 'TO THE SHOULDERS!', ease_back(seg(tl, 0.15, 0.45)), size=92)
    return img

def s3(tl, frame, sd):        # the but: a bib and a fork appear; the stuffed hamster shakes its head; fork gets an X
    img = CAGE.copy()
    shake_a = 9 * math.sin(tl * 22) * seg(tl, 0.35, 0.5) * (1 - seg(tl, 1.1, 1.3))
    stuffing(img, frame, 1.0, tl, rot=shake_a, carrot=False)
    bx, by = sp2img(380, 360)
    paste(img, BIB[boil(frame)], bx, by, 0.9 * ease_back(seg(tl, 0.0, 0.25)))
    fx, fy = 860, 900 + 10 * math.sin(tl * 5)
    paste(img, FORK[boil(frame)], fx, fy, 0.9 * ease_back(seg(tl, 0.1, 0.35)), rot=-20)
    x = ease_back(seg(tl, 0.55, 0.8))
    if x > 0.02:
        d = ImageDraw.Draw(img)
        r = 90 * x
        for a, b in (((-r, -r), (r, r)), ((-r, r), (r, -r))):
            d.line([(fx + a[0], fy + a[1]), (fx + b[0], fy + b[1])], fill=OUT, width=int(30 * x))
            d.line([(fx + a[0], fy + a[1]), (fx + b[0], fy + b[1])], fill=(230, 50, 50), width=int(20 * x))
    overlay(img, 'NOT A LUNCHBOX', ease_back(seg(tl, 0.1, 0.4)), size=96)
    return img

def s4(tl, frame, sd):        # SECRET STASH: down the tunnel to the hidden chamber; the carrot pops out onto the pile
    img = BURROW.copy()
    paste(img, PILE[boil(frame)], 760, 960, 1.0)
    path = TUNNEL + [(640, 900)]
    w = ease(seg(tl, 0.0, 1.3))
    L = len(path) - 1
    i = min(L - 1, int(w * L)); f = w * L - i
    hx, hy = lerp(path[i][0], path[i + 1][0], f), lerp(path[i][1], path[i + 1][1], f)
    dump = seg(tl, 1.35, 1.75)
    out = ease_back(seg(tl, 1.4, 1.9))
    if out > 0.02:                                                # the carrot pops out onto the pile
        paste(img, CAR[boil(frame)], lerp(hx + 120, 800, out), lerp(hy - 40, 900, out) - 120 * math.sin(math.pi * out), 0.6, rot=-30 * out)
    stuffing(img, frame, 1.0 - dump, tl, x=hx, y=hy - 40, s=0.62, rot=4 * math.sin(tl * 14) * (1 - w), carrot=False)
    for j in range(3):
        sparkle(img, 660 + j * 110, 800, 24 * math.sin(math.pi * seg(tl, 1.8 + j * 0.1, 2.4 + j * 0.1)))
    overlay(img, 'SECRET STASH', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s_last(tl, frame, sd):    # back on the shavings: the Fuzz pops up and gapes, then a new carrot plays into frame one
    img = CAGE.copy()
    t_end = sd - tl
    p = lerp(0.0, P0, ease(seg(tl, sd - 1.6, sd))) if sd > 0 else P0
    f = ease_back(seg(tl, 0.15, 0.5)) * (1 - ease(seg(tl, sd - 1.1, sd - 0.6)))
    if f > 0.01:                                                  # peeks up over the hamster's back
        paste(img, FUZZ_W[boil(frame)], 340, lerp(1000, 790, f) - 14 * abs(math.sin(tl * 7)), 0.8)
    stuffing(img, frame, p, -t_end)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.slurp(), 0.1, 0.35, 0), (A.boing(), 1.3, 0.25, 0.2), (A.pop(), 2.2, 0.3, 0.3)]
    sfx += [(A.whoosh(0.6), B[1], 0.3, 0)]
    for k in range(5):
        sfx.append((A.tick(1500, 0.06, 0.4), B[1] + 0.4 + k * 0.25, 0.18, -0.2))
    sfx += [(A.sparkles(), B[1] + 1.65, 0.3, -0.3)]
    sfx += [(A.scribble(), B[2] + 0.55, 0.3, 0.4), (A.boing(), B[2] + 0.4, 0.2, 0)]
    sfx += [(A.whoosh(0.6), B[3] + 0.05, 0.3, 0), (A.thud(), B[3] + 1.45, 0.4, 0.2), (A.pop(), B[3] + 1.6, 0.3, 0.3),
            (A.pop(), B[3] + 1.75, 0.25, 0.1)]
    sfx += [(A.whoosh(0.8, False), B[4], 0.3, 0), (A.pop(), B[4] + 0.2, 0.25, 0.4), (A.slurp(), DUR - 1.4, 0.3, 0)]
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
