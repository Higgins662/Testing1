"""Ep 46 Miracle Here (loop): most dreidels carry nun, gimel, hei, shin = "Nes gadol haya sham" (a great miracle happened
there); in Israel the shin is replaced by pei = "...haya po" (happened here). Sources: My Jewish Learning, National Library
of Israel blog, Hebcal (Hanukkah 2026: sundown Dec 4 to nightfall Dec 12)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep46'
STYLE = 'folk'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.12, 1: 0.32, 2: 0.3, 3: 0.12, 4: 0.34, 5: 0.3, 6: 0.32},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['ISRAEL,', 'DIFFERENT'], 1: ['"HERE."'], 2: ['FOUR'], 3: ['SHAM:'],
                                                    4: ['THERE.'], 5: ['SHIN', 'PEI.'], 6: ['HERE.'], 7: ['FOURTH', 'SIDE:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "ISRAEL'S DREIDELS ARE DIFFERENT"

HEB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
WOOD = (214, 170, 112)
WOOD_D = (160, 116, 70)
WOOD_L = (236, 204, 150)
INK = (40, 70, 150)
TABLE = (150, 104, 70)
TABLE_D = (118, 80, 54)
WALL = (232, 206, 168)
KNIT = (150, 150, 196)
KNIT_D = (116, 116, 164)
PAPER = (246, 234, 206)
LET = ['נ', 'ג', 'ה', 'ש']          # nun, gimel, hei, shin (faces 0..3)
PEI = 'פ'
NAMES = ['NUN', 'GIMEL', 'HEI', 'SHIN']

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ letters (Hebrew glyphs from DejaVu, cached)
_LC = {}
def glyph(ch, size=150, col=INK):
    key = (ch, size, col)
    if key not in _LC:
        f = font(HEB, size)
        im = Image.new('RGBA', (int(size * 1.4), int(size * 1.5)), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((im.width / 2, im.height / 2), ch, font=f, fill=col, anchor='mm',
                                stroke_width=max(2, size // 22), stroke_fill=OUT)
        _LC[key] = im
    return _LC[key]

# ------------------------------------------------------------ backgrounds
def _kitchen():
    img = bg_canvas([(0, (206, 172, 136)), (0.45, (236, 210, 170)), (0.56, (226, 196, 156)), (1, (120, 82, 56))],
                    glows=[(620, 520, 620, (255, 236, 190), 0.6)])
    def fn(pen):
        pen.poly([(70, 380), (430, 380), (430, 800), (70, 800)], (40, 52, 96), w=10, amp=1.2)          # window, night
        for (x, y, r) in ((140, 450, 5), (250, 520, 4), (360, 440, 6), (190, 650, 4), (330, 610, 5), (400, 700, 3)):
            pen.dot(x, y, r, (250, 244, 210))
        pen.ell(330, 500, 34, 34, fill=(246, 236, 196), outline=None, amp=0.5)                          # moon
        pen.ell(316, 494, 30, 30, fill=(40, 52, 96), outline=None, amp=0.3)
        pen.line([(250, 380), (250, 800)], (120, 84, 58), 10, amp=0.6)
        pen.line([(70, 590), (430, 590)], (120, 84, 58), 10, amp=0.6)
        pen.poly([(50, 800), (450, 800), (470, 830), (30, 830)], (170, 124, 86), w=6, amp=0.8)          # sill
        pen.poly([(780, 520), (980, 520), (990, 1100), (770, 1100)], (130, 90, 60), w=7, amp=1)         # chair back
        for x in (820, 875, 930):
            pen.line([(x, 560), (x, 1090)], (104, 70, 46), 7, amp=0.8)
        pen.poly([(-20, 1080), (1100, 1080), (1100, 1940), (-20, 1940)], TABLE, w=7, amp=1.2)          # table
        for k in range(7):
            y = 1150 + k * 110
            pen.line([(-20, y), (1100, y + 14 * math.sin(k))], TABLE_D, 4, amp=1.5)
        for k, (x, y) in enumerate(((150, 1150), (225, 1172), (120, 1200))):                           # chocolate coins
            pen.ell(x, y, 40, 16, fill=(222, 182, 70), w=4, amp=0.5)
            pen.ell(x, y - 2, 26, 9, fill=None, outline=(170, 130, 40), w=3, amp=0.4)
    return make_sprite(W, H, fn, seed=4, base=img)
KITCHEN = _kitchen()

def _night():
    img = bg_canvas([(0, (30, 36, 80)), (0.55, (74, 70, 128)), (0.75, (150, 120, 150)), (1, (60, 50, 70))],
                    glows=[(540, 1000, 560, (250, 210, 170), 0.45)])
    def fn(pen):
        rng = random.Random(7)
        for _ in range(40):
            pen.dot(rng.uniform(20, 1060), rng.uniform(40, 900), rng.uniform(2, 5), (250, 246, 220))
        pen.poly([(-20, 1120), (220, 1050), (480, 1100), (760, 1030), (1100, 1090), (1100, 1940), (-20, 1940)],
                 (70, 70, 100), w=5, amp=2)
        pen.poly([(-20, 1250), (300, 1190), (640, 1240), (1100, 1180), (1100, 1940), (-20, 1940)], (54, 56, 82), w=5, amp=2)
    return make_sprite(W, H, fn, seed=6, base=img)
NIGHT = _night()

# ------------------------------------------------------------ sprites
def pocket(pen):             # knitted sweater pocket, canvas 300x260
    shape = [(20, 40), (280, 40), (272, 200), (28, 200)]
    pen.poly(shape, KNIT, w=5)
    pen.line([(20, 70), (280, 70)], KNIT_D, 5, amp=0.5)
    for x in range(44, 270, 26):
        for y in range(90, 190, 28):
            pen.line([(x, y), (x + 9, y + 14), (x + 18, y)], KNIT_D, 3, amp=0.3)
POCKET = [make_sprite(300, 260, pocket, seed=s) for s in (1, 2, 3)]

def sweater(pen):            # sweater draped over the chair back, canvas 360x620
    pen.poly([(30, 40), (330, 40), (350, 600), (10, 600)], KNIT, w=6, amp=2)
    pen.poly([(30, 40), (330, 40), (300, 110), (60, 110)], KNIT_D, w=5, amp=1.5)
    for y in range(150, 590, 34):
        pen.line([(26, y), (334, y + 6)], KNIT_D, 3, amp=1.5)
SWEATER = make_sprite(360, 620, sweater, seed=3)

def pin(pen):                # map pin, canvas 120x160
    pen.poly([(60, 150), (14, 64), (30, 20), (90, 20), (106, 64)], (226, 80, 90), w=5)
    pen.dot(60, 58, 18, (252, 248, 236))
PIN = [make_sprite(120, 160, pin, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_chair(img, p, frame, shock=False, bounce=0.0):
    paste(img, SWEATER, 880, 830, 0.82)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], 880, 856 + 5 * math.sin(p * 5) - bounce, 0.42)
    paste(img, POCKET[boil(frame)], 880, 930, 0.6)

# ------------------------------------------------------------ the dreidel, drawn per frame
def draw_dreidel(img, cx, ty, s, theta, tilt=0.0, frame=0, faces=None, speed=0.0, shadow=True):
    """cx, ty: x and y of the tip on the table. theta: spin angle (face k is front at theta = -k*pi/2).
    faces: letter per face (None hides that face's letter). speed: 0..1 motion-line strength."""
    faces = LET if faces is None else faces
    rng = random.Random(boil(frame) * 13 + 1)
    j = lambda: rng.uniform(-1.6, 1.6)
    a, top, bot, tip, e = 100, -340, -140, 0, 22                     # local units, tip at y=0
    tr = math.radians(tilt)
    def P(x, y):                                                     # local -> screen, tilted about the tip
        X = x * math.cos(tr) - y * math.sin(tr); Y = x * math.sin(tr) + y * math.cos(tr)
        return (cx + X * s + j(), ty + Y * s + j())
    if shadow:
        d0 = ImageDraw.Draw(img)
        d0.ellipse([cx - 110 * s, ty - 14 * s, cx + 110 * s, ty + 14 * s], fill=(80, 50, 34, 110))
    d = ImageDraw.Draw(img)
    cs = [theta + k * math.pi / 2 - math.pi / 4 for k in range(5)]
    xs = [a * math.sqrt(2) * math.sin(c) for c in cs]
    zs = [math.cos(c) for c in cs]
    lw = max(3, int(6 * s))
    # lid (top face), seen from slightly above
    d.polygon([P(xs[k], top - zs[k] * e) for k in range(4)], fill=WOOD_L, outline=OUT, width=lw)
    vis = []
    for k in range(4):
        nrm = math.cos(theta + k * math.pi / 2)
        if nrm <= 0.0:
            continue
        sh = 0.62 + 0.38 * nrm
        col = tuple(int(c * sh) for c in WOOD)
        x0, x1, z0, z1 = xs[k], xs[k + 1], zs[k], zs[k + 1]
        d.polygon([P(x0, top - z0 * e), P(x1, top - z1 * e), P(x1, bot - z1 * e), P(x0, bot - z0 * e)], fill=col, outline=OUT, width=lw)
        colp = tuple(int(c * sh * 0.86) for c in WOOD)
        d.polygon([P(x0, bot - z0 * e), P(x1, bot - z1 * e), P(0, tip)], fill=colp, outline=OUT, width=lw)
        vis.append((k, nrm, (x0 + x1) / 2, ((top - z0 * e) + (bot - z1 * e)) / 2 + 4))
    # stem
    sx0, sx1 = -20, 20
    d.polygon([P(sx0, top - 92), P(sx1, top - 92), P(sx1, top - 6), P(sx0, top - 6)], fill=WOOD_D, outline=OUT, width=lw)
    x, y = P(0, top - 96)
    d.ellipse([x - 26 * s, y - 13 * s, x + 26 * s, y + 13 * s], fill=WOOD_L, outline=OUT, width=lw)
    # letters
    for k, nrm, fx, fy in vis:
        ch = faces[k]
        if not ch or nrm < 0.12:
            continue
        g = glyph(ch)
        gw, gh = max(1, int(g.width * s * 0.62 * nrm)), max(1, int(g.height * s * 0.62))
        gi = g.resize((gw, gh), Image.BICUBIC)
        if tilt:
            gi = gi.rotate(-tilt, resample=Image.BICUBIC, expand=True)
        if speed > 0.4:
            a_ = gi.getchannel('A').point(lambda v: int(v * (1 - 0.45 * speed)))
            gi.putalpha(a_)
        X, Y = P(fx, fy)
        img.alpha_composite(gi, (int(X - gi.width / 2), int(Y - gi.height / 2)))
    if speed > 0.05:                                                  # motion lines around the spin
        for k, yy in enumerate((top + 40, bot - 50, bot + 50)):
            ww = (a * 1.75 - k * 22) * s
            X, Y = P(0, yy)
            st = (theta * 57.3 * 1.0 + k * 70) % 360
            d.arc([X - ww, Y - 28 * s, X + ww, Y + 28 * s], st, st + 120, fill=(255, 250, 230, int(220 * speed)), width=lw)

# ------------------------------------------------------------ the loop pose (wide kitchen)
DX, DY, DS = 470, 1200, 1.45            # dreidel tip on the table
OMEGA = 2 * math.pi * 1.6               # spin rate in the hook (rad/s)
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]
SD5 = B[5] - B[4]
TB5 = starts[7] - B[4] - 0.1            # s5 spin-up starts with the lead-in line
R5 = 0.9                                 # spin-up ramp length
THETA_STOP = -3 * math.pi / 2           # pei face front (it sits where the shin was)
def spin_integral(t):
    if t <= TB5: return 0.0
    if t <= TB5 + R5: return (t - TB5) ** 2 / (2 * R5)
    return R5 / 2 + (t - TB5 - R5)
THETA0 = THETA_STOP + OMEGA * spin_integral(SD5)   # where s1 starts, so the seam is seamless
ZOOM = 1.06

def hook_dreidel(img, p, frame, speedmul=1.0, theta=None, faces=None):
    th = THETA0 + OMEGA * p if theta is None else theta
    tilt = 5 * math.sin(p * 3.1) * speedmul
    draw_dreidel(img, DX + 8 * math.sin(p * 2.3) * speedmul, DY, DS, th, tilt, frame, faces=faces, speed=0.9 * speedmul)

FACES_HERE = [LET[0], LET[1], LET[2], PEI]

# ------------------------------------------------------------ scenes
def s1(tl, frame, sd):        # HOOK: the dreidel is already spinning; the Fuzz peeks from the sweater pocket
    img = KITCHEN.copy()
    fuzz_chair(img, tl, frame, shock=1.2 < tl < 2.4)
    hook_dreidel(img, tl, frame, faces=FACES_HERE)
    if tl > starts[1] - 0.1:
        for k in range(3):
            sparkle(img, DX - 120 + k * 120, 600, 22 * math.sin(math.pi * seg(tl, starts[1] + k * 0.15, starts[1] + 0.8 + k * 0.15)))
    return camera(img, lerp(ZOOM, 1.0, ease(seg(tl, 0.6, sd))), 540, 980)

CX2, TY2, S2 = 540, 1190, 1.3
def s2(tl, frame, sd):        # 4 LETTERS: it slows and tips through its sides; each letter gets a card
    img = KITCHEN.copy()
    land = [0.35 + k * (sd - 0.9) / 3.4 for k in range(4)]
    if tl < land[0]:
        th = -2 * math.pi * (1 - ease_out(tl / land[0])) * 1.0
        spd = 0.8 * (1 - tl / land[0])
    else:
        k = sum(1 for L in land if tl >= L) - 1
        if k < 3:
            u = ease(seg(tl, land[k + 1] - 0.4, land[k + 1]))
            th = -(k + u) * math.pi / 2
        else:
            th = -3 * math.pi / 2
        spd = 0.0
    camera_z = 1.0
    # darken background slightly to focus
    lay = Image.new('RGBA', img.size, (30, 20, 20, 60)); img.alpha_composite(lay)
    draw_dreidel(img, CX2, TY2, S2, th, 2 * math.sin(tl * 2) * (1 if tl > land[0] else 3), frame, speed=spd)
    d = ImageDraw.Draw(img)
    for k in range(4):                                                   # letter cards, right to left like Hebrew
        u = ease_back(seg(tl, land[k], land[k] + 0.3), 1.8)
        if u <= 0.02: continue
        x = 870 - k * 230; y = 480
        w, h = 95 * u, 120 * u
        d.rounded_rectangle([x - w, y - h, x + w, y + h], 18, fill=PAPER, outline=OUT, width=6)
        g = glyph(LET[k], int(110 * u) + 1)
        img.alpha_composite(g, (int(x - g.width / 2), int(y - 30 * u - g.height / 2)))
        d.text((x, y + 74 * u), NAMES[k], font=font(FONT_CAP, max(8, int(40 * u))), fill=INK, anchor='mm')
    overlay(img, '4 LETTERS', ease_back(seg(tl, 0.2, 0.5)))
    return camera(img, camera_z, 540, 960)

def s3(tl, frame, sd):        # "THERE": the letters float up into a banner; a pin bobs far away on the horizon
    img = NIGHT.copy()
    d = ImageDraw.Draw(img)
    bu = ease_back(seg(tl, 0.1, 0.5), 1.4)
    if bu > 0.02:                                                        # paper banner
        w = 420 * bu
        d.polygon([(540 - w, 600), (540 + w, 600), (540 + w - 40, 690), (540 + w, 780), (540 - w, 780), (540 - w + 40, 690)],
                  fill=PAPER, outline=OUT)
        d.line([(540 - w, 600), (540 + w, 600), (540 + w - 40, 690), (540 + w, 780), (540 - w, 780), (540 - w + 40, 690), (540 - w, 600)],
               fill=OUT, width=7)
    for k in range(4):                                                   # nun rightmost: Hebrew reads right to left
        u = ease_out(seg(tl, 0.25 + k * 0.18, 0.95 + k * 0.18))
        if u <= 0: continue
        x = 840 - k * 200
        y = lerp(1500, 690, u) + 6 * math.sin(tl * 3 + k)
        g = glyph(LET[k], 130)
        img.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
    t4 = starts[4] - B[2]
    pu = ease_back(seg(tl, t4 - 0.2, t4 + 0.2), 1.6)
    if pu > 0.02:                                                        # a tiny pin far away on the hills
        paste(img, PIN[boil(frame)], 800, 1000 + 8 * math.sin(tl * 4), 0.4 * pu)
        for k in range(6):                                               # dotted path toward it
            a = seg(tl, t4 + k * 0.08, t4 + 0.3 + k * 0.08)
            if a > 0:
                x = lerp(540, 790, (k + 1) / 7); y = lerp(1160, 1040, (k + 1) / 7)
                d.ellipse([x - 7 * a, y - 7 * a, x + 7 * a, y + 7 * a], fill=(250, 240, 200))
    if tl > t4 - 0.1:
        overlay(img, '"THERE"', ease_back(seg(tl, t4 - 0.1, t4 + 0.2)))
    return img

CX4, TY4, S4 = DX, DY, DS
def s4(tl, frame, sd):        # SHIN -> PEI: the shin peels off, the pei slides in, the pin flies in and lands
    img = KITCHEN.copy()
    fuzz_chair(img, tl, frame, shock=0.5 < tl < 1.5)
    th = -3 * math.pi / 2
    peel = seg(tl, 0.5, 1.3)
    slide = ease_out(seg(tl, 1.2, 1.8))
    faces = [LET[0], LET[1], LET[2], None if peel > 0 else LET[3]]
    draw_dreidel(img, CX4, TY4, S4, th, 0, frame, faces=faces)
    fx, fy = CX4, TY4 - 240 * S4                                         # front face centre
    if 0 < peel < 1:                                                     # shin flies off, spinning, fading
        g = glyph(LET[3]).resize((int(210 * S4 * 0.62 * 1.4 / 1.4), int(225 * S4 * 0.62)), Image.BICUBIC)
        g = g.rotate(-260 * ease_in(peel), resample=Image.BICUBIC, expand=True)
        a_ = g.getchannel('A').point(lambda v: int(v * (1 - peel)))
        g.putalpha(a_)
        x = fx + 420 * ease_in(peel); y = fy - 380 * math.sin(math.pi * peel * 0.8)
        img.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
    if slide > 0:                                                        # pei slides in from the left
        g = glyph(PEI).resize((int(210 * S4 * 0.62), int(225 * S4 * 0.62)), Image.BICUBIC)
        x = lerp(fx - 520, fx, slide)
        img.alpha_composite(g, (int(x - g.width / 2), int(fy - g.height / 2)))
        if slide >= 1:
            for k in range(3):
                sparkle(img, fx - 90 + k * 90, fy - 150, 20 * math.sin(math.pi * seg(tl, 1.8 + k * 0.1, 2.5 + k * 0.1)))
    pin_u = seg(tl, 2.0, 2.6)                                            # the far-away pin zooms in and lands here
    if pin_u > 0:
        sc = lerp(0.2, 0.9, ease_in(pin_u))
        y = lerp(500, 1110, ease_in(pin_u)) - (0 if pin_u < 1 else 18 * abs(math.sin((tl - 2.6) * 9)) * max(0, 1 - (tl - 2.6) * 2))
        paste(img, PIN[boil(frame)], 760, y, sc)
    d = ImageDraw.Draw(img)
    u = ease_back(seg(tl, 0.2, 0.5))
    if u > 0.02:                                                         # SHIN -> PEI with a drawn arrow
        f = font(FONT_CAP, int(100 * u))
        d.text((330, 270), 'SHIN', font=f, fill=HL, anchor='mm', stroke_width=11, stroke_fill=OUT)
        d.text((790, 270), 'PEI', font=f, fill=HL, anchor='mm', stroke_width=11, stroke_fill=OUT)
        ax0, ax1 = 500, 650
        d.line([(ax0, 270), (ax1, 270)], fill=OUT, width=int(26 * u))
        d.polygon([(ax1 + 34 * u, 270), (ax1 - 14 * u, 270 - 36 * u), (ax1 - 14 * u, 270 + 36 * u)], fill=OUT)
        d.line([(ax0 + 6, 270), (ax1 - 4, 270)], fill=HL, width=int(12 * u))
        d.polygon([(ax1 + 20 * u, 270), (ax1 - 6 * u, 270 - 22 * u), (ax1 - 6 * u, 270 + 22 * u)], fill=HL)
    return img

def s5(tl, frame, sd):        # "HERE": pei in front, pin beside it, the Fuzz bounces; then it spins up into frame 0 (loop)
    img = KITCHEN.copy()
    p = tl - sd                                                          # reaches 0 at the final frame
    ramp = clamp((tl - TB5) / R5, 0, 1)
    th = THETA_STOP + OMEGA * spin_integral(tl)
    happy = 1 - ease(seg(tl, TB5 - 0.6, TB5))
    bounce = abs(math.sin(tl * 4.4)) * 36 * seg(tl, 0.3, 0.6) * happy
    fuzz_chair(img, p if ramp >= 1 else tl, frame, bounce=bounce)
    pin_a = 1 - ease(seg(tl, TB5 - 0.5, TB5))
    if pin_a > 0.02:
        paste(img, PIN[boil(frame)], 760, 1110 - 30 * (1 - pin_a), 0.9 * pin_a)
    tilt = 5 * math.sin(p * 3.1) * ramp
    draw_dreidel(img, DX + 8 * math.sin(p * 2.3) * ramp, DY, DS, th, tilt, frame, faces=FACES_HERE, speed=0.9 * ramp)
    if tl < TB5:
        for k in range(4):
            sparkle(img, DX - 160 + k * 110, 640 + 30 * (k % 2), 24 * math.sin(math.pi * seg(tl, 0.3 + k * 0.15, 1.2 + k * 0.15)))
        overlay(img, '"HERE"', ease_back(seg(tl, 0.2, 0.5)) * (1 - ease(seg(tl, TB5 - 0.6, TB5 - 0.2))))
    return camera(img, lerp(1.0, ZOOM, ease(seg(tl, TB5, sd))), 540, 980)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.45, 0.5), (A.whoosh(1.2), 0.1, 0.3, -0.1), (A.whoosh(1.2), 1.3, 0.25, 0.1),
           (A.chime(1318.5), starts[1] + 0.1, 0.3, 0), (A.sparkles(), starts[1] + 0.2, 0.25, 0)]
    land = [0.35 + k * ((B[2] - B[1]) - 0.9) / 3.4 for k in range(4)]
    sfx += [(A.whoosh(0.5, False), B[1] + 0.05, 0.35, 0)] + [(A.tick(900 + 120 * k, 0.07, 0.5), B[1] + land[k], 0.45, 0.3 - 0.2 * k)
                                                               for k in range(4)]
    sfx += [(A.wind(2.0), B[2] + 0.1, 0.22, 0)] + [(A.pop(), B[2] + 0.6 + k * 0.18, 0.3, 0.4 - 0.25 * k) for k in range(4)]
    sfx += [(A.chime(1046.5), starts[4] + 0.05, 0.35, 0.3)]
    sfx += [(A.pop(), B[3] + 0.55, 0.45, 0.2), (A.whoosh(0.6), B[3] + 0.6, 0.35, 0.4), (A.whoosh(0.5, False), B[3] + 1.25, 0.35, -0.3),
            (A.sparkles(), B[3] + 1.85, 0.3, 0), (A.whoosh(0.6, False), B[3] + 2.0, 0.3, 0.3), (A.thud(), B[3] + 2.6, 0.45, 0.3)]
    sfx += [(A.chime(1318.5), B[4] + 0.25, 0.3, 0), (A.sparkles(), B[4] + 0.35, 0.3, 0), (A.boing(), B[4] + 0.45, 0.25, 0.5),
            (A.whoosh(1.4), B[4] + TB5, 0.3, 0), (A.whoosh(1.2), B[4] + TB5 + 1.2, 0.25, 0)]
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
