"""Ep 88 Innocent Doorknob (daily run Jan 2, 2027, for Jan 7, 2027): why doorknobs zap you in winter, template v2 loop, Bella.
The Conversation (Jan 5, 2017): electrons flow "from where they've built up - like on you after walking across a wool rug" to an
object "such as a doorknob"; "Dry air is an electrical insulator, whereas moist air acts as a conductor". Alaska Science Forum
(1985): in damp air "static electricity need not build up very far". Live Science: on humid days "a thin layer of water
molecules coats most surfaces". McGill OSS (2020): in dry air the charge stays on the skin until you touch a conductor.
Guardrails: "charge", never which way electrons jump; no voltage (sources differ); "mostly" on humid days; no fuel, no babies,
no electronics advice; the yellow bolts on the body are cartoon charge, and the knob's face and halo are for fun."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep88'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['DOORKNOB', 'INNOCENT.'], 1: ['STATIC.', 'CARPET,', 'CHARGE'], 2: ['HUMID', 'LEAKS'],
                                                    3: ['DRY,', 'METAL.'], 4: ['YELL']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'WHO ZAPPED WHO?!'
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

SKIN = (240, 184, 138); SKIN_D = (222, 150, 112); HAIR = (92, 52, 40); HAIR_L = (142, 84, 58)
SWEAT = (255, 128, 84); SWEAT_L = (255, 196, 120); PANTS = (70, 92, 160); SOCK = (250, 246, 236)
BRASS = (222, 160, 66); BRASS_L = (255, 236, 176); BRASS_D = (164, 104, 40); ZAP = (255, 236, 90); WHITE = (255, 255, 255)
DOOR = (164, 74, 66); DOOR_D = (126, 52, 52)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(4, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)
def tag(img, x, y, text, col=(252, 246, 230), s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img); f = font(FONT_CAP, max(2, int(46 * s))); w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=OUT, anchor='mm')
def frac(x): return x - math.floor(x)

def glow_spr(r, col):
    yy, xx = np.mgrid[0:2 * r, 0:2 * r]; q = np.clip(1 - np.hypot(xx - r, yy - r) / r, 0, 1) ** 2
    a = np.zeros((2 * r, 2 * r, 4), np.uint8); a[..., 0], a[..., 1], a[..., 2] = col; a[..., 3] = q * 255
    return Image.fromarray(a, 'RGBA')
GLOW = glow_spr(430, (255, 236, 130)); GLOW_S = glow_spr(210, (255, 236, 130))

# ------------------------------------------------------------ hair and face, shared by the close-up and the full figure
def hair(pen, cx, cy, r, level, seed):
    """level 0 flat, 1 lifting, 2 standing straight out"""
    rng = random.Random(40 + seed)
    if level == 0:
        pen.poly([(cx - r * 1.06, cy + r * 0.1)] + ellpts(cx, cy - r * 0.12, r * 1.09, r * 1.0, a0=185, a1=355) +
                 [(cx + r * 1.02, cy + r * 0.05), (cx + r * 0.75, cy - r * 0.42), (cx + r * 0.2, cy - r * 0.3), (cx - r * 0.35, cy - r * 0.45),
                  (cx - r * 0.8, cy - r * 0.15)], HAIR, w=6, amp=0.8)
        return
    L = (0.34, 0.86)[level - 1]; n = 15; pts = []
    for i in range(n):
        a = math.radians(lerp(172, 368, i / (n - 1))); g = math.radians(7.2)
        q = r * (1 + L * rng.uniform(0.8, 1.15))
        b = a + rng.uniform(-0.05, 0.05)
        pts += [(cx + r * 0.98 * math.cos(a - g), cy + r * 0.98 * math.sin(a - g)), (cx + q * math.cos(b), cy + q * math.sin(b))]
    pts.append((cx + r * 0.98 * math.cos(math.radians(372)), cy + r * 0.98 * math.sin(math.radians(372))))
    pts += [(cx + r * 0.7, cy - r * 0.45), (cx, cy - r * 0.34), (cx - r * 0.7, cy - r * 0.45)]
    pen.poly(pts, HAIR, w=max(4, r * 0.05), amp=0.6)
    for i in range(1, n - 1, 2):
        a = math.radians(lerp(172, 368, i / (n - 1)))
        pen.line([(cx + r * 1.0 * math.cos(a), cy + r * 1.0 * math.sin(a)), (cx + r * (1 + L * 0.6) * math.cos(a), cy + r * (1 + L * 0.6) * math.sin(a))],
                 HAIR_L, max(3, r * 0.04), amp=0.3)

def face(pen, cx, cy, r, mood, look=0.35):
    k = r / 150
    pen.ell(cx + r * 0.1, cy + r * 0.18, r * 0.13, r * 0.1, fill=SKIN_D, outline=None, amp=0.2)
    if mood == 'zap':
        for s, R in ((-1, 46), (1, 50)):
            x = cx + s * 62 * k + 14 * k
            pen.ell(x, cy - 18 * k, R * k, (R + 8) * k, fill=WHITE, w=5 * k, amp=0.4); pen.dot(x + 12 * k, cy - 14 * k, 12 * k, OUT)
        pen.poly([(cx - 62 * k, cy + 74 * k), (cx - 34 * k, cy + 56 * k), (cx - 6 * k, cy + 74 * k), (cx + 24 * k, cy + 56 * k), (cx + 52 * k, cy + 74 * k), (cx + 84 * k, cy + 56 * k),
                  (cx + 84 * k, cy + 96 * k), (cx + 52 * k, cy + 112 * k), (cx + 24 * k, cy + 96 * k), (cx - 6 * k, cy + 112 * k), (cx - 34 * k, cy + 96 * k), (cx - 62 * k, cy + 112 * k)], WHITE, w=5 * k, amp=0.4)
    elif mood == 'angry':
        for s in (-1, 1):
            x = cx + s * 58 * k + 16 * k
            pen.ell(x, cy - 10 * k, 34 * k, 34 * k, fill=WHITE, w=5 * k, amp=0.4); pen.dot(x + 12 * k, cy - 4 * k, 12 * k, OUT)
            pen.line([(x - s * 40 * k, cy - 26 * k), (x + s * 40 * k, cy - 62 * k)], HAIR, 15 * k, amp=0.4)
        pen.ell(cx + 26 * k, cy + 84 * k, 54 * k, 38 * k, fill=(120, 34, 48), w=5 * k, amp=0.5)
        pen.ell(cx + 30 * k, cy + 104 * k, 30 * k, 14 * k, fill=(236, 110, 110), outline=None, amp=0.3)
    else:
        for s in (-1, 1):
            x = cx + s * 54 * k + 16 * k
            pen.dot(x, cy - 12 * k, 17 * k, OUT); pen.dot(x + 6 * k, cy - 18 * k, 6 * k, WHITE)
        if mood == 'uneasy':
            pen.line([(cx - 30 * k, cy + 84 * k), (cx, cy + 72 * k), (cx + 30 * k, cy + 84 * k), (cx + 60 * k, cy + 72 * k)], OUT, 8 * k, amp=0.3)
        else:
            pen.line([(cx - 40 * k, cy + 66 * k), (cx + 10 * k, cy + 92 * k), (cx + 64 * k, cy + 64 * k)], OUT, 8 * k, amp=0.4)
    for s in (-1, 1): pen.ell(cx + s * 98 * k + 8 * k, cy + 40 * k, 20 * k, 13 * k, fill=(240, 140, 120), outline=None, amp=0.3)

# close-up bust: canvas 720x1600, head centre (330, 400)
def bust(mood, level):
    def fn(pen):
        pen.poly([(92, 1640), (104, 760), (180, 644), (330, 600), (480, 644), (556, 760), (568, 1640)], SWEAT, w=7, amp=0.8)
        for y in range(780, 1600, 110): pen.line([(108, y), (330, y + 18), (552, y)], SWEAT_L, 26, amp=0.8)
        pen.poly([(280, 540), (380, 540), (386, 616), (330, 640), (274, 616)], SKIN_D, w=6, amp=0.4)
        pen.ell(330, 400, 166, 172, fill=SKIN, w=7, amp=0.8)
        pen.ell(168, 420, 26, 36, fill=SKIN, w=6, amp=0.4); pen.ell(168, 420, 12, 18, fill=SKIN_D, outline=None, amp=0.2)
        hair(pen, 330, 388, 166, level, pen.seed)
        face(pen, 340, 410, 160, mood)
    return [make_sprite(720, 1600, fn, seed=s) for s in (1, 2, 3)]
BUST = {'zap': bust('zap', 2), 'angry': bust('angry', 1)}
def _arm(pen):                                             # canvas 900x240, shoulder at (450,120), fingertip at (850,104)
    pen.poly(capsule(450, 130, 690, 120, 58), SWEAT, w=7, amp=0.7)
    for x in (540, 620): pen.line([(x, 70), (x + 8, 180)], SWEAT_L, 20, amp=0.6)
    pen.poly(rrect(672, 64, 716, 176, 18), SWEAT_L, w=6, amp=0.4)
    pen.silhouette([ellpts(752, 126, 50, 46), capsule(760, 104, 836, 104, 19)], SKIN, w=6, amp=0.4)
    for y in (122, 146): pen.line([(762, y), (796, y + 2), (790, y + 14)], OUT, 5, amp=0.3)
ARM = [make_sprite(900, 240, _arm, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ the doorknob: canvas 480x640, knob centre (240, 340), r 150
def knob(mood):
    def fn(pen):
        pen.poly(rrect(120, 110, 360, 590, 60), BRASS_D, w=7, amp=0.6)
        pen.poly(rrect(142, 132, 338, 568, 46), (198, 138, 56), w=4, amp=0.5)
        pen.ell(240, 530, 19, 19, fill=OUT, outline=None, amp=0.2); pen.poly([(233, 530), (247, 530), (255, 572), (225, 572)], OUT, w=2, amp=0.2)   # keyhole
        for y in (148,): pen.ell(240, y, 11, 11, fill=BRASS_L, w=4, amp=0.2)
        pen.ell(240, 340, 168, 168, fill=BRASS_D, w=7, amp=0.6)
        pen.ell(240, 340, 152, 152, fill=BRASS, w=8, amp=0.8)
        pen.ell(228, 326, 122, 120, fill=(238, 184, 88), outline=None, amp=0.6)
        pen.ell(176, 262, 46, 24, rot=-40, fill=BRASS_L, outline=None, amp=0.4); pen.dot(134, 312, 10, BRASS_L)
        if mood == 'innocent':
            for x in (186, 290):
                pen.ell(x, 330, 40, 48, fill=WHITE, w=5, amp=0.4); pen.dot(x - 6, 342, 25, OUT); pen.dot(x - 14, 328, 10, WHITE); pen.dot(x + 4, 354, 5, WHITE)
            pen.line([(146, 272), (176, 258), (206, 266)], BRASS_D, 10, amp=0.3); pen.line([(270, 266), (300, 258), (330, 272)], BRASS_D, 10, amp=0.3)
            pen.line([(212, 412), (238, 424), (264, 412)], OUT, 8, amp=0.3)
        else:
            for x in (186, 290):
                pen.ell(x, 334, 38, 42, fill=WHITE, w=5, amp=0.4); pen.dot(x - 14, 340, 22, OUT); pen.dot(x - 20, 330, 9, WHITE)
            pen.line([(144, 286), (204, 258)], BRASS_D, 12, amp=0.3); pen.line([(272, 258), (332, 286)], BRASS_D, 12, amp=0.3)
            pen.line([(208, 428), (238, 410), (268, 428)], OUT, 9, amp=0.3)
            pen.poly([(326, 372), (344, 410), (326, 424), (308, 410)], (150, 214, 255), w=4, amp=0.3)
        for x in (136, 342): pen.ell(x, 388, 20, 12, fill=(244, 150, 90), outline=None, amp=0.3)
    return [make_sprite(480, 640, fn, seed=s) for s in (1, 2, 3)]
KN = {m: knob(m) for m in ('innocent', 'sad')}
def _halo(pen):
    pen.ell(130, 50, 108, 32, fill=None, outline=OUT, w=30, amp=0.4); pen.ell(130, 50, 108, 32, fill=None, outline=(255, 246, 170), w=17, amp=0.4)
HALO = [make_sprite(260, 100, _halo, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ rooms
def door_shape(pen, x0, x1, y0, y1):
    pen.poly([(x0 - 44, y0 - 46), (x1 + 44, y0 - 46), (x1 + 44, y1), (x0 - 44, y1)], (236, 214, 184), w=7, amp=0.8)
    pen.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], DOOR, w=7, amp=0.8)
def _close():
    img = bg_canvas([(0, (30, 40, 86)), (0.6, (58, 74, 138)), (1, (34, 42, 92))])
    def fn(pen):
        rng = random.Random(3)
        for i in range(8):
            for j in range(13):
                x, y = 40 + i * 92, 40 + j * 150 + (75 if i % 2 else 0)
                if x < 560: pen.ell(x, y, 13, 20, fill=(70, 90, 158), outline=None, amp=0.5)
        pen.poly([(560, -40), (640, -40), (640, 1960), (560, 1960)], (232, 206, 176), w=8, amp=0.8)
        pen.poly([(640, -40), (1130, -40), (1130, 1960), (640, 1960)], DOOR, w=8, amp=0.8)
        pen.poly(rrect(716, 60, 1160, 520, 14), DOOR_D, w=7, amp=0.8); pen.poly(rrect(716, 1230, 1160, 1860, 14), DOOR_D, w=7, amp=0.8)
        for _ in range(16):
            x, y = rng.uniform(660, 1040), rng.uniform(540, 1210); pen.line([(x, y), (x + 3, y + rng.uniform(40, 110))], DOOR_D, 5, amp=1)
    return make_sprite(W, H, fn, seed=2, base=img)
CLOSE = _close()

FLOOR = 1090
def _room(wall, wall2, sky, kind):                          # wide room, 1080 wide; window at left
    img = bg_canvas([(0, wall), (0.56, wall2), (1, wall2)])
    def fn(pen):
        for i in range(13):
            x = i * 90; pen.line([(x, 0), (x, FLOOR)], tuple(int(c * 0.93) for c in wall2), 8, amp=0.6)
        pen.poly(rrect(66, 440, 356, 830, 10), (250, 242, 226), w=7, amp=0.8); pen.poly(rrect(92, 466, 330, 804, 6), sky, w=5, amp=0.5)
        if kind == 'summer':
            pen.ell(250, 560, 46, 46, fill=(255, 226, 110), w=5, amp=0.6)
            for k in range(8):
                a = k * math.pi / 4; pen.line([(250 + 60 * math.cos(a), 560 + 60 * math.sin(a)), (250 + 82 * math.cos(a), 560 + 82 * math.sin(a))], (255, 226, 110), 9, amp=0.3)
            pen.poly([(94, 802), (94, 740), (170, 706), (250, 742), (328, 716), (328, 802)], (120, 196, 110), w=5, amp=0.8)
        if kind == 'winter':
            pen.poly([(94, 802), (94, 742), (180, 722), (260, 746), (328, 726), (328, 802)], (244, 250, 255), w=5, amp=0.8)
            pen.poly([(230, 748), (262, 650), (296, 748)], (70, 130, 120), w=5, amp=0.5); pen.poly([(246, 700), (262, 650), (279, 700)], WHITE, w=4, amp=0.4)
        pen.line([(211, 466), (211, 804)], (250, 242, 226), 14, amp=0.5); pen.line([(92, 634), (330, 634)], (250, 242, 226), 14, amp=0.5)
        pen.poly([(-40, FLOOR - 46), (1130, FLOOR - 46), (1130, FLOOR), (-40, FLOOR)], (250, 242, 226), w=6, amp=0.8)
        pen.poly([(-40, FLOOR), (1130, FLOOR), (1130, 1960), (-40, 1960)], (196, 92, 104), w=7, amp=0.8)
        rng = random.Random(6)
        for _ in range(260):                                 # shaggy carpet tufts
            x, y = rng.uniform(-10, 1090), rng.uniform(FLOOR + 14, 1900)
            pen.line([(x, y), (x + rng.uniform(-8, 8), y - 22)], rng.choice([(222, 122, 128), (168, 70, 86), (236, 150, 146)]), 7, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
R_IN = _room((250, 214, 150), (246, 196, 138), (160, 210, 240), 'plain')
R_SUM = _room((150, 214, 196), (120, 196, 190), (140, 210, 250), 'summer')
def _wdoor(pen):
    door_shape(pen, 800, 1120, 380, FLOOR)
    pen.poly(rrect(846, 430, 1130, 640, 10), DOOR_D, w=6, amp=0.6); pen.poly(rrect(846, 850, 1130, 1050, 10), DOOR_D, w=6, amp=0.6)
R_WIN = make_sprite(W, H, _wdoor, seed=4, base=_room((176, 190, 226), (150, 166, 212), (110, 140, 200), 'winter').resize((W * 2, H * 2), Image.BICUBIC))

# ------------------------------------------------------------ full figure: canvas 460x860, head (230,210) r 104, feet at y = 840
def figure(mood, level, ph):
    def fn(pen):
        a = [0.0, 0.5, 0.0, -0.5][ph]; lift = [0, 0, 1, 0][ph]
        for s in (-1, 1):
            off = s * a * 110; up = 26 if (ph == 0 and s < 0) or (ph == 2 and s > 0) else 0
            hx, fx = 230 + s * 34, 230 + s * 34 + off; fy = 806 - up
            pen.poly(capsule(hx, 600, fx, fy - 30, 36), PANTS, w=6, amp=0.5)
            pen.silhouette([capsule(fx, fy - 40, fx, fy, 27), capsule(fx, fy + 4, fx + 46, fy + 8, 25)], SOCK, w=6, amp=0.4)
            pen.line([(fx - 26, fy - 44), (fx + 26, fy - 44)], (236, 90, 100), 9, amp=0.3)
        pen.poly(capsule(168, 400, 118, 530, 30), SWEAT, w=6, amp=0.5); pen.ell(112, 560, 27, 27, fill=SKIN, w=5, amp=0.4)
        pen.poly([(146, 620), (138, 420), (176, 342), (230, 322), (284, 342), (322, 420), (314, 620)], SWEAT, w=6, amp=0.7)
        for y in (430, 500, 570): pen.line([(146, y), (230, y + 10), (314, y)], SWEAT_L, 17, amp=0.6)
        pen.ell(230, 210, 104, 108, fill=SKIN, w=6, amp=0.7)
        hair(pen, 230, 203, 104, level, pen.seed); face(pen, 238, 216, 100, mood)
    return [make_sprite(460, 860, fn, seed=s) for s in (1, 2, 3)]
FIG = {(m, l, p): figure(m, l, p) for m, l in (('happy', 0), ('happy', 1), ('uneasy', 2)) for p in range(4)}
FIG[('zap', 2, 1)] = figure('zap', 2, 1)
def _warm(pen):                                            # canvas 480x480, shoulder in the middle
    pen.poly(capsule(240, 240, 356, 240, 30), SWEAT, w=6, amp=0.5)
    pen.silhouette([ellpts(392, 240, 26, 26), capsule(396, 230, 436, 230, 11)], SKIN, w=5, amp=0.3)
WARM_ARM = [make_sprite(480, 480, _warm, seed=s) for s in (1, 2, 3)]

def _bolt(pen): pen.poly([(36, 6), (12, 44), (30, 44), (22, 80), (56, 34), (37, 34), (50, 6)], ZAP, w=5, amp=0.3)
BOLT = [make_sprite(66, 88, _bolt, seed=s) for s in (1, 2, 3)]
_r = random.Random(12)
SLOTS = [(0, -370), (-118, -210), (122, -200), (0, -120), (-60, 20), (64, -10), (0, -40), (-36, 130), (40, 140), (-96, -60), (96, -130),
         (0, 60), (-110, 60), (-84, -345), (84, -350), (-40, 250), (48, 260), (100, 70), (-100, -400), (100, -410), (0, -480), (-150, -250), (150, -270), (0, 190)]
_r.shuffle(SLOTS)
def zzt(img, x0, y0, x1, y1, seed, w=20, jag=46, n=7):       # a fat cartoon arc
    rng = random.Random(seed); L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = [(x0, y0)] + [(lerp(x0, x1, i / n) + nx * (jag * (1 if i % 2 else -1) * rng.uniform(0.5, 1.2)),
                         lerp(y0, y1, i / n) + ny * (jag * (1 if i % 2 else -1) * rng.uniform(0.5, 1.2))) for i in range(1, n)] + [(x1, y1)]
    d = ImageDraw.Draw(img)
    for c, ww in ((OUT, w + 16), (ZAP, w), (WHITE, max(3, w // 3))): d.line(pts, fill=c, width=ww, joint='curve')
def star(img, x, y, r, seed, col=ZAP, rot=0.0):
    rng = random.Random(seed); d = ImageDraw.Draw(img); n = 24
    for q, c in ((1.1, OUT), (1.0, col), (0.62, WHITE)):
        rng = random.Random(seed)
        pts = [(x + r * q * (rng.uniform(0.85, 1.2) if i % 2 == 0 else 0.52) * math.cos(rot + i * math.pi * 2 / n),
                y + r * q * (rng.uniform(0.85, 1.2) if i % 2 == 0 else 0.52) * math.sin(rot + i * math.pi * 2 / n)) for i in range(n)]
        d.polygon(pts, fill=c)

# ------------------------------------------------------------ the close-up: you, the arc, and one very innocent doorknob
KX, KY = 842, 900
def hero(img, frame, tau, zap=1.0, mood='zap', arm=1.0, km='innocent'):
    b = frame // 3
    jit = (4 * math.sin(tau * 53), 4 * math.cos(tau * 47)) if zap > 0.5 else (0, 0)
    if zap > 0.02: paste(img, GLOW, 610, 930, 1.15 + 0.12 * math.sin(tau * 31), alpha=zap * 0.85)
    paste(img, KN[km][boil(frame)], KX + jit[1] * 0.5, KY - 20, 1.0)
    paste(img, HALO[boil(frame)], KX, KY - 222 + 8 * math.sin(tau * 3), 1.0)
    bx, by = 318 + jit[0], 1120 + (6 * math.sin(tau * 26) if mood == 'angry' else jit[1])      # head centre ~ (288, 720)
    paste(img, BUST[mood][boil(frame)], bx, by, 1.0)
    ax = lerp(30, 118, arm); wag = 7 * math.sin(tau * 15) if mood == 'angry' else 0
    paste(img, ARM[boil(frame)], ax + 30 + jit[0], lerp(1050, 1010, arm) + jit[1], 0.86, rot=lerp(4, 8, arm) + wag)
    if zap > 0.02:
        tipx, tipy = 494 + jit[0], 950 + jit[1]; ex, ey = KX - 160, KY + 16
        star(img, tipx + 6, tipy, 84 * zap, b * 5, rot=b * 0.4)
        zzt(img, tipx, tipy, ex, ey, b * 7 + 1, w=int(34 * zap), jag=50, n=4)
        zzt(img, tipx, tipy, ex + 20, ey - 80, b * 7 + 3, w=int(13 * zap), jag=34, n=5)
        star(img, ex, ey, 62 * zap, b * 5 + 2, rot=-b * 0.5)

def s1(tl, frame, sd):        # FRAME ONE: the zap, mid-crackle
    img = CLOSE.copy(); hero(img, frame, tl)
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0.3, sd))), 600, 940)

def charges(img, frame, x, y, n, tl, s=1.0):
    for i, (dx, dy) in enumerate(SLOTS):
        u = clamp(n - i, 0, 1)
        if u > 0: paste(img, BOLT[boil(frame, off=i)], x + dx * s + 5 * math.sin(tl * 9 + i), y + dy * s + 5 * math.cos(tl * 8 + i * 2), 0.78 * ease_back(u), rot=18 * math.sin(tl * 6 + i))

def s2(tl, frame, sd):        # CHARGING UP: every shuffle on the shag carpet sticks another little bolt on you
    img = R_IN.copy()
    x = lerp(330, 660, tl / sd); ph = int(tl / 0.16) % 4; y = 800 - (10 if ph % 2 == 0 else 0)
    n = 24 * ease_in(seg(tl, 0.2, sd) ** 0.55)
    lv = 0 if n < 5 else 1 if n < 13 else 2
    if n > 8: paste(img, GLOW, x, 760, 0.95, alpha=0.55 * seg(n, 8, 24))
    paste(img, FIG[('happy' if lv < 2 else 'uneasy', lv, ph)][boil(frame)], x, y, 0.9)
    for k in range(5):                                       # bolts leaping out of the carpet onto the body
        u = frac(tl * 1.7 + k / 5); q = ease(u); sx = x + (k - 2) * 90
        paste(img, BOLT[boil(frame, off=k)], lerp(sx, x + (k - 2) * 26, q), lerp(FLOOR + 50, 900, q), 0.9 * math.sin(math.pi * min(1, u + 0.15)), rot=u * 200)
    charges(img, frame, x, 800, n, tl, 0.9)
    img = camera(img, lerp(1.0, 1.08, ease(seg(tl, 0.6, sd))), x, 1130)
    overlay(img, 'CHARGING UP', ease_back(seg(tl, 0.05, 0.35)))
    return img

DROPS = [(_r.uniform(40, 1040), _r.uniform(420, 1100), _r.uniform(0.5, 1.1), _r.uniform(0, 6)) for _ in range(22)]
def _drop(pen):
    pen.poly([(50, 8)] + ellpts(50, 74, 34, 34, a0=-40, a1=220), (126, 206, 250), w=5, amp=0.3); pen.ell(38, 70, 8, 14, rot=20, fill=WHITE, outline=None, amp=0.2)
DROP = [make_sprite(100, 120, _drop, seed=s) for s in (1, 2, 3)]
def s3(tl, frame, sd):        # IT LEAKS AWAY: damp summer air carries the little bolts off
    img = R_SUM.copy(); x = 560
    for (dx, dy, s, p) in DROPS: paste(img, DROP[boil(frame)], dx + 22 * math.sin(tl * 1.6 + p), dy + 16 * math.cos(tl * 1.3 + p), s * 0.62, alpha=0.75)
    n = 24 * (1 - ease(seg(tl, 0.25, sd - 0.7)))
    lv = 2 if n > 19 else 1 if n > 9 else 0
    paste(img, FIG[('uneasy' if lv == 2 else 'happy', lv, 1)][boil(frame)], x, 800 + 5 * math.sin(tl * 4), 0.9)
    for i, (dx, dy) in enumerate(SLOTS):                     # each bolt rides away on a droplet
        t0 = 0.25 + (len(SLOTS) - i) / len(SLOTS) * (sd - 1.0); u = seg(tl, t0, t0 + 0.75)
        bx, by = x + dx * 0.9, 800 + dy * 0.9; a = math.atan2(dy + 60, dx or (1 if i % 2 else -1))
        if u >= 1: continue
        q = ease_in(u) * 560; px, py = bx + q * math.cos(a), by + q * 0.7 * math.sin(a) - 60 * u
        if u > 0: paste(img, DROP[boil(frame, off=i)], px, py, 1.05 * min(1, u * 5), alpha=1 - u ** 3)
        paste(img, BOLT[boil(frame, off=i)], px, py + 8 * (u > 0), 0.72 - 0.2 * u, alpha=1 - u ** 3)
    tag(img, 860, 560, 'HUMID', col=(176, 226, 250), s=1.15 * ease_back(seg(tl, 0.1, 0.4)))
    overlay(img, 'IT LEAKS AWAY', ease_back(seg(tl, 0.05, 0.35)))
    return img

FL = [(_r.uniform(96, 326), _r.random(), _r.uniform(4, 8)) for _ in range(20)]
def s4(tl, frame, sd):        # DRY AIR, then ZAP: nothing drains it, so it waits for the first metal you touch
    img = R_WIN.copy(); d = ImageDraw.Draw(img)
    for fx, p, r in FL:
        fy = 470 + frac(p + tl * 0.35) * 325
        if abs(fx - 211) > 12 and abs(fy - 634) > 12: d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=WHITE)
    hit = starts[3] + durs[3] * 0.845 - B[3]                 # on the word "metal"
    kx, ky = 866, 790
    paste(img, KN['innocent'][boil(frame)], kx, ky - 8, 0.42); paste(img, HALO[boil(frame)], kx, ky - 100, 0.42)
    x = lerp(250, 560, ease(seg(tl, 0.1, hit - 0.55))); walking = tl < hit - 0.6; zap = tl >= hit
    z = (1 - ease(seg(tl, hit + 0.75, hit + 1.0))) if zap else 0
    ph = int(tl / 0.17) % 4 if walking else 1
    jx = 7 * math.sin(tl * 60) * (z > 0.1)
    paste(img, GLOW, x, 760, 1.0 + 0.5 * (z > 0), alpha=0.6)
    paste(img, FIG[('zap', 2, 1) if zap else ('uneasy', 2, ph)][boil(frame)], x + jx, 836 - (10 if walking and ph % 2 == 0 else 0), 0.84)
    an = lerp(-70, 3, ease_back(seg(tl, hit - 0.55, hit - 0.05), 1.2)) + (4 * math.sin(tl * 20) if walking else 0)
    paste(img, WARM_ARM[boil(frame)], x + 58 + jx, 802, 0.84, rot=an)
    n = 24 if not zap else 24 * (1 - ease(seg(tl, hit, hit + 0.5)))
    charges(img, frame, x, 836, n, tl, 0.84)
    if z > 0.02:
        b = frame // 3; tx, ty = x + 58 + 166, 794
        star(img, tx + 4, ty, 84 * z, b, rot=b * 0.4); zzt(img, tx, ty, kx - 50, ky, b * 3, w=int(20 * z), jag=26, n=4)
        star(img, kx - 46, ky, 52 * z, b + 9, rot=-b * 0.4)
        if tl < hit + 0.09: img.alpha_composite(Image.new('RGBA', img.size, (255, 250, 210, 120)))
    if tl > hit - 0.7: img = camera(img, lerp(1.0, 1.08, ease(seg(tl, hit - 0.7, hit))), 720, 760)
    if zap: img = shake(img, 14 * (1 - seg(tl, hit, hit + 0.5)), frame); img = camera(img, 1.032, 540, 960); overlay(img, 'ZAP!', ease_back(seg(tl, hit, hit + 0.18)), size=150)
    else: overlay(img, 'DRY AIR', ease_back(seg(tl, 0.05, 0.35)))
    return img

FZ = fuzz_sprites('shock')
def s_last(tl, frame, sd):    # you yell at the knob, the Fuzz pops up frizzed; then the finger goes in and it all zaps again (loop seam)
    img = CLOSE.copy(); z0 = sd - 0.62
    f = ease_back(seg(tl, 0.1, 0.4)) * (1 - ease(seg(tl, sd - 0.75, sd - 0.5)))
    if f > 0.02: paste(img, FZ[boil(frame)], 606, lerp(1230, 1120, f), 0.74 * f, rot=5 * math.sin(tl * 12))
    if tl < z0: hero(img, frame, tl - sd, zap=0, mood='angry', arm=0.55 + 0.1 * math.sin(tl * 11), km='sad')
    else: hero(img, frame, tl - sd, zap=min(1, ease_back(seg(tl, z0, z0 + 0.2))), arm=lerp(0.55, 1, ease_out(seg(tl, z0, z0 + 0.15))))
    return img

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    def zaps(t, n=12, g=0.3, pan=0.1, span=0.6):
        r = random.Random(int(t * 100)); return [(A.tick(r.uniform(2200, 5200), 0.05, 0.9), t + span * i / n + r.uniform(0, 0.03), g * (1 - 0.5 * i / n), pan) for i in range(n)]
    hit = starts[3] + durs[3] * 0.845
    sfx = zaps(0.0, 12, 0.2, 0.1, 0.9) + [(A.boing(), 0.05, 0.2, -0.2)]
    sfx += [(A.rustle(0.25), B[1] + 0.15 + k * 0.32, 0.3, -0.4 + 0.06 * k) for k in range(12)]
    sfx += [(A.tick(1500 + 120 * k, 0.05, 0.7), B[1] + 0.5 + k * 0.28, 0.16, 0.2) for k in range(12)]
    sfx += [(A.pop(), B[2] + 0.35 + k * 0.24, 0.16, -0.5 + 0.14 * k) for k in range(7)] + [(A.sparkles(), B[2] + 1.2, 0.14, 0)]
    sfx += [(A.wind(2.4), B[3], 0.16, -0.6)] + [(A.rustle(0.25), B[3] + 0.15 + k * 0.34, 0.24, -0.3 + 0.1 * k) for k in range(7)]
    sfx += [(A.whoosh(0.35), hit - 0.4, 0.22, 0.2), (A.thud(), hit, 0.3, 0.2)] + zaps(hit, 16, 0.42, 0.3, 0.7)
    sfx += [(A.pop(), B[4] + 0.12, 0.25, 0.5), (A.boing(), B[4] + 0.2, 0.16, 0.5)] + zaps(DUR - 0.62, 9, 0.28, 0.1, 0.6)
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
