"""Ep 56 Boy Holly (standard) · 12 Days of Weird Christmas, Day 1: hollies come as separate male and female plants;
both flower in spring, but only females make berries, and only when bees bring pollen from a male nearby.
Source: NC State Extension Plant Toolbox (Ilex opaca); NC Extension Henderson County "Holly Days" (2022);
Penn State Extension "Why Doesn't My Holly Have Berries?"."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep56'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.12, 5: 0.2},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['NEVER', 'BERRY.'], 1: ['BOYS.'], 2: ['BOY', 'GIRL'],
                                                    3: ['FLOWERS.'], 4: ['GIRLS', 'BEES', 'POLLEN'],
                                                    5: ['NO', 'BERRIES?'], 6: ['BOY…', 'NEXT', 'DOOR.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NO BERRIES. EVER.'
SERIES = ('12 Days of Weird Christmas', 1, 12)

LEAF_D = (34, 98, 58)
LEAF_L = (62, 140, 78)
LEAF_X = (46, 118, 66)
BERRY = (214, 36, 48)
BERRY_L = (255, 120, 120)
WOOD = (150, 108, 76)
WOOD_D = (110, 76, 52)
DENIM = (78, 110, 160)
SNOW = (238, 242, 252)
SNOW_S = (196, 208, 232)
TAG = (252, 240, 214)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _fence(pen, col=WOOD):
    pen.poly([(-20, 930), (1100, 930), (1100, 958), (-20, 958)], col, w=5, amp=0.8)
    pen.poly([(-20, 1050), (1100, 1050), (1100, 1078), (-20, 1078)], col, w=5, amp=0.8)
    for k in range(10):
        x = 20 + k * 116
        pen.poly([(x, 1160), (x, 880), (x + 30, 850), (x + 60, 880), (x + 60, 1160)], col, w=5, amp=0.7)
        pen.line([(x + 18, 900), (x + 22, 1120)], WOOD_D, 3, amp=1.0)

def _winter():
    img = bg_canvas([(0, (34, 38, 84)), (0.4, (88, 70, 120)), (0.58, (210, 140, 150)), (0.66, (238, 196, 170)), (1, (200, 210, 236))],
                    glows=[(820, 420, 300, (255, 244, 214), 0.35)])
    def fn(pen):
        pen.ell(820, 420, 70, 70, fill=(250, 244, 220), w=5, amp=0.4)            # moon
        pen.ell(800, 404, 16, 12, fill=(232, 224, 196), outline=None, amp=0.3)
        rng = random.Random(5)
        for _ in range(40):
            pen.dot(rng.uniform(0, 1080), rng.uniform(120, 700), rng.uniform(1.5, 3.5), (236, 232, 250))
        pen.poly([(-40, 760), (300, 700), (640, 740), (1120, 690), (1120, 900), (-40, 900)], (120, 120, 170), w=5, amp=1.5)  # far hills
        _fence(pen, (132, 104, 96))
        for k in range(10):                                                   # snow caps on the pickets
            x = 20 + k * 116
            pen.ell(x + 30, 856, 34, 14, fill=SNOW, w=3, amp=0.6)
        pen.poly([(-40, 1150), (260, 1128), (620, 1150), (1120, 1124), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.4)
        for k in range(7):
            pen.line([(rng.uniform(0, 900), 1240 + k * 90), (rng.uniform(200, 1080), 1250 + k * 90)], SNOW_S, 4, amp=2)
    return make_sprite(W, H, fn, seed=2, base=img)
WINTER = _winter()

def _spring():
    img = bg_canvas([(0, (120, 190, 240)), (0.5, (190, 226, 244)), (0.62, (236, 240, 220)), (1, (150, 196, 120))],
                    glows=[(260, 420, 380, (255, 246, 200), 0.55)])
    def fn(pen):
        pen.ell(260, 420, 80, 80, fill=(255, 224, 120), w=5, amp=0.5)
        for k in range(8):
            a = k * math.pi / 4
            pen.line([(260 + 105 * math.cos(a), 420 + 105 * math.sin(a)), (260 + 140 * math.cos(a), 420 + 140 * math.sin(a))],
                     (255, 214, 110), 7, amp=0.3)
        pen.ell(780, 360, 110, 46, fill=(252, 252, 252), w=4, amp=1.2)
        pen.ell(860, 340, 80, 40, fill=(252, 252, 252), w=4, amp=1.2)
        pen.poly([(-40, 770), (300, 720), (640, 760), (1120, 710), (1120, 900), (-40, 900)], (132, 186, 110), w=5, amp=1.5)
        _fence(pen)
        pen.poly([(-40, 1150), (260, 1128), (620, 1150), (1120, 1124), (1120, 1960), (-40, 1960)], (118, 176, 88), w=6, amp=1.4)
        rng = random.Random(9)
        for _ in range(70):
            x, y = rng.uniform(0, 1080), rng.uniform(1160, 1900)
            pen.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(14, 26))], (88, 148, 70), 3, amp=0.3)
        for _ in range(14):
            pen.dot(rng.uniform(20, 1060), rng.uniform(1200, 1880), 7, rng.choice([(255, 230, 120), (250, 250, 250), (255, 180, 200)]))
    return make_sprite(W, H, fn, seed=3, base=img)
SPRING = _spring()

# ------------------------------------------------------------ sprites
BW, BH = 520, 470
def leaf_pts(cx, cy, L, ang, spikes=3):
    top, bot = [], []
    n = 2 * spikes
    for i in range(n + 1):
        u = i / n
        w = L * 0.23 * math.sin(math.pi * u)
        w *= 1.4 if i % 2 else 0.72
        x = (u - 0.5) * L
        top.append((x, -w)); bot.append((x, w))
    pts = top + bot[::-1][1:-1]
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]

_rng = random.Random(11)
LEAVES = []
for r in range(6):
    yy = 420 - r * 58
    half = 220 * math.sqrt(max(0.05, 1 - ((420 - yy) / 360) ** 2))
    n = max(2, int(half * 2 / 70))
    for k in range(n):
        xx = 260 - half + (k + 0.5) * (2 * half / n) + _rng.uniform(-12, 12)
        LEAVES.append((xx, yy + _rng.uniform(-14, 14), _rng.uniform(70, 96), _rng.uniform(-1.2, 1.2) + (0.6 if xx > 260 else -0.6),
                       _rng.choice([LEAF_D, LEAF_L, LEAF_X])))
BERRY_POS = []
_rng2 = random.Random(21)
while len(BERRY_POS) < 18:
    x, y = _rng2.uniform(90, 430), _rng2.uniform(110, 400)
    if ((x - 260) / 200) ** 2 + ((y - 420) / 330) ** 2 < 0.85 and not (180 < x < 340 and 220 < y < 330):
        if all((x - a) ** 2 + (y - b) ** 2 > 40 ** 2 for a, b in BERRY_POS):
            BERRY_POS.append((x, y))
FLOWER_POS = BERRY_POS[:14]

def bush(pen, mood='happy', snow=False):
    pen.poly([(240, 470), (280, 470), (276, 410), (244, 410)], (110, 76, 52), w=4, amp=0.4)       # trunk stub
    pen.ell(260, 300, 230, 170, fill=LEAF_D, w=6, amp=1.6)
    for (x, y, L, a, c) in LEAVES:
        pen.poly(leaf_pts(x, y, L, a), c, w=4, amp=0.5)
        pen.line([(x - 0.4 * L * math.cos(a), y - 0.4 * L * math.sin(a)), (x + 0.4 * L * math.cos(a), y + 0.4 * L * math.sin(a))],
                 (24, 70, 40), 2, amp=0.2)
    if snow:
        pen.ell(250, 150, 150, 36, fill=SNOW, w=4, amp=1.2)
        pen.ell(150, 190, 60, 22, fill=SNOW, w=3, amp=1.0)
        pen.ell(370, 196, 60, 20, fill=SNOW, w=3, amp=1.0)
    # face, centred low on the bush
    ey = 262
    if mood == 'sad':
        for ex in (222, 298):
            pen.dot(ex, ey + 6, 14, OUT); pen.dot(ex + 4, ey + 2, 4, (255, 255, 255))
        pen.line([(204, ey - 26), (236, ey - 16)], OUT, 6, amp=0.2); pen.line([(284, ey - 16), (316, ey - 26)], OUT, 6, amp=0.2)
        pen.line([(232, ey + 62), (260, ey + 50), (288, ey + 62)], OUT, 6, amp=0.3)
    elif mood == 'flat':
        for ex in (222, 298):
            pen.dot(ex, ey, 14, OUT); pen.dot(ex + 4, ey - 4, 4, (255, 255, 255))
        pen.line([(236, ey + 54), (284, ey + 54)], OUT, 6, amp=0.3)
    else:
        for ex in (222, 298):
            pen.dot(ex, ey, 15, OUT); pen.dot(ex + 5, ey - 5, 5, (255, 255, 255))
        pen.line([(228, ey + 44), (260, ey + 62), (292, ey + 44)], OUT, 6, amp=0.3)
        pen.ell(198, ey + 40, 16, 9, fill=(236, 130, 130), outline=None, amp=0.2)
        pen.ell(322, ey + 40, 16, 9, fill=(236, 130, 130), outline=None, amp=0.2)

def bset(mood, snow):
    return [make_sprite(BW, BH, lambda p: bush(p, mood, snow), seed=s) for s in (1, 2, 3)]
B_WH, B_WF, B_WS = bset('happy', True), bset('flat', True), bset('sad', True)
B_SH, B_SF = bset('happy', False), bset('flat', False)

def tag(pen, word, col):                          # canvas 260x330 garden plant label on a stake
    pen.poly([(122, 130), (138, 130), (134, 322), (126, 322)], (170, 130, 90), w=4, amp=0.3)
    pen.poly(rrect(24, 22, 236, 146, 16), TAG, w=6, amp=0.7)
    pen.text((130, 86), word, 66, col, stroke=4, stroke_fill=OUT)
TAG_BOY = [make_sprite(260, 330, lambda p: tag(p, 'BOY', (90, 150, 230)), seed=s) for s in (1, 2, 3)]
TAG_GIRL = [make_sprite(260, 330, lambda p: tag(p, 'GIRL', (230, 90, 130)), seed=s) for s in (1, 2, 3)]

def bee(pen, up=True):                             # canvas 220x180
    wy = 50 if up else 76
    pen.ell(90, wy, 40, 26, rot=-30 if up else -10, fill=(236, 246, 255), w=4, amp=0.4)
    pen.ell(130, wy, 40, 26, rot=30 if up else 10, fill=(236, 246, 255), w=4, amp=0.4)
    pen.ell(110, 110, 66, 46, fill=(255, 206, 70), w=5, amp=0.6)
    pen.line([(92, 70), (88, 150)], OUT, 10, amp=0.3)
    pen.line([(124, 68), (122, 152)], OUT, 10, amp=0.3)
    pen.poly([(176, 104), (204, 112), (176, 120)], OUT, w=2, amp=0.2)
    pen.dot(62, 100, 9, OUT); pen.dot(64, 97, 3, (255, 255, 255))
    pen.line([(56, 74), (40, 46)], OUT, 4, amp=0.2); pen.dot(40, 46, 5, OUT)
BEE = [make_sprite(220, 180, lambda p: bee(p, s % 2 == 1), seed=s) for s in (1, 2, 3, 4)]

def fence_pocket(pen):                            # canvas 260x260: denim pocket hanging from a nail
    pen.dot(130, 16, 9, (120, 120, 130))
    pen.line([(130, 16), (60, 70)], (214, 184, 120), 5, amp=0.3)
    pen.line([(130, 16), (200, 70)], (214, 184, 120), 5, amp=0.3)
    pen.poly([(30, 70), (230, 70), (220, 210), (130, 240), (40, 210)], DENIM, w=5)
    pen.line([(34, 100), (226, 100)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(260, 260, fence_pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_post(img, frame, t, shock=False, bounce=0.0, x=930, y=930):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 34 + 5 * math.sin(t * 5) - bounce, 0.46)
    paste(img, POCKET[boil(frame)], x, y + 44, 0.66)

# ------------------------------------------------------------ helpers
def to_frame(cx, cy, s, px, py, rot=0.0):
    x, y = (px - BW / 2) * s, (py - BH / 2) * s
    if rot:
        a = math.radians(-rot)
        x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return cx + x, cy + y

def berries(img, cx, cy, s, n=18, t=0.0, pops=None, rot=0.0):
    d = ImageDraw.Draw(img)
    for i, (px, py) in enumerate(BERRY_POS[:n]):
        u = 1.0 if pops is None else pops[i]
        if u <= 0.02: continue
        x, y = to_frame(cx, cy, s, px, py, rot)
        y += 3 * math.sin(t * 3 + i)
        r = 17 * s * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=BERRY, outline=OUT, width=max(2, int(4 * s)))
        d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.05, y - r * 0.15], fill=BERRY_L)

def flowers(img, cx, cy, s, us, t=0.0):
    d = ImageDraw.Draw(img)
    for i, (px, py) in enumerate(FLOWER_POS):
        u = us[i] if isinstance(us, (list, tuple)) else us
        if u <= 0.02: continue
        x, y = to_frame(cx, cy, s, px, py)
        r = 13 * s * u
        for k in range(4):
            a = k * math.pi / 2 + 0.4 + 0.15 * math.sin(t * 2 + i)
            ox, oy = x + r * math.cos(a), y + r * math.sin(a)
            d.ellipse([ox - r * 0.75, oy - r * 0.75, ox + r * 0.75, oy + r * 0.75], fill=(252, 252, 246), outline=OUT, width=2)
        d.ellipse([x - r * 0.45, y - r * 0.45, x + r * 0.45, y + r * 0.45], fill=(250, 214, 90))

def snowfall(img, t, n=60, seed=4):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for i in range(n):
        x0, sp, r = rng.uniform(0, 1080), rng.uniform(50, 110), rng.uniform(3, 7)
        y = (rng.uniform(0, 1920) + t * sp) % 1920
        x = x0 + 18 * math.sin(t * 1.3 + i)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 250, 255))

def bush_at(img, frames, frame, x, y, s, t, sway=1.0, shrug=0.0):
    rot = 2.5 * sway * math.sin(t * 2.2 + x)
    sy = 1.0 + 0.06 * shrug
    paste(img, frames[boil(frame)], x, y - 0.03 * shrug * BH * s, s, rot=rot, sx=s, sy=s * sy)
    return rot

GX, BX, BY, BS = 280, 800, 960, 1.05
TGX, TBX, TY, TS = 110, 970, 1060, 0.78    # stake labels at the bushes' outer sides
def stake(img, frames, frame, x, t, u=1.0):
    if u <= 0.02: return
    paste(img, frames[boil(frame)], x, TY + (1 - u) * 260, TS, rot=2 * math.sin(t * 2 + x))             # girl bush left, boy bush right

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: snowy yard, berry bush sways, bare bush shrugs; the Fuzz on the fence
    img = WINTER.copy()
    r = bush_at(img, B_WH, frame, GX, BY, BS, tl)
    berries(img, GX, BY, BS, t=tl, rot=r)
    shrug = max(0.0, math.sin(tl * 3.2)) if tl > 0.3 else 0.0
    bush_at(img, B_WF, frame, BX, BY, BS, tl + 1, sway=0.4, shrug=shrug)
    fuzz_post(img, frame, tl, shock=tl < 1.5, x=540, y=770)
    snowfall(img, tl)
    return camera(img, lerp(1.08, 1.0, ease(seg(tl, 0, sd))), 540, 1000)

def s2(tl, frame, sd):        # BOYS & GIRLS: tags swing down onto the bushes
    img = WINTER.copy()
    r = bush_at(img, B_WH, frame, GX, BY, BS, tl + 2)
    berries(img, GX, BY, BS, t=tl, rot=r)
    bush_at(img, B_WH, frame, BX, BY, BS, tl + 3, sway=0.6)
    for k, (x, frames) in enumerate([(TGX, TAG_GIRL), (TBX, TAG_BOY)]):
        stake(img, frames, frame, x, tl, ease_back(seg(tl, 0.15 + k * 0.4, 0.5 + k * 0.4)))
    overlay(img, 'BOYS & GIRLS', ease_back(seg(tl, 0.2, 0.5)))
    snowfall(img, tl + 3)
    return img

def s3(tl, frame, sd):        # TINY FLOWERS: spring, both bushes pop tiny white flowers
    img = SPRING.copy()
    bush_at(img, B_SH, frame, GX, BY, BS, tl)
    bush_at(img, B_SH, frame, BX, BY, BS, tl + 1)
    us = [ease_back(seg(tl, 0.2 + i * 0.07, 0.45 + i * 0.07)) for i in range(len(FLOWER_POS))]
    flowers(img, GX, BY, BS, us, tl)
    flowers(img, BX, BY, BS, us[::-1], tl + 1)
    for k in range(4):
        sparkle(img, 200 + k * 230, 820 + 40 * math.sin(k), 20 * math.sin(math.pi * seg(tl, 0.3 + k * 0.15, 1.0 + k * 0.15)))
    stake(img, TAG_GIRL, frame, TGX, tl)
    stake(img, TAG_BOY, frame, TBX, tl)
    overlay(img, 'TINY FLOWERS', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # BEES BRING POLLEN: a bee carries pollen from the boy to the girl; berries pop
    img = SPRING.copy()
    bush_at(img, B_SH, frame, GX, BY, BS, tl)
    bush_at(img, B_SF if tl < 1.0 else B_SH, frame, BX, BY, BS, tl + 1)
    arrive = sd * 0.55
    pops = [ease_back(seg(tl, arrive + i * 0.1, arrive + 0.25 + i * 0.1)) for i in range(len(FLOWER_POS))]
    flowers(img, BX, BY, BS, 1.0, tl + 1)
    flowers(img, GX, BY, BS, [1 - p for p in pops], tl)
    berries(img, GX, BY, BS, n=len(FLOWER_POS), t=tl, pops=pops)
    stake(img, TAG_GIRL, frame, TGX, tl)
    stake(img, TAG_BOY, frame, TBX, tl)
    # bee path: hover at the boy bush, then an arc to the girl bush, trailing pollen
    d = ImageDraw.Draw(img)
    def bee_xy(tt):
        if tt < 0.9:
            return BX + 60 * math.sin(tt * 6), 820 + 30 * math.cos(tt * 5)
        u = ease(seg(tt, 0.9, arrive))
        return lerp(BX + 60 * math.sin(5.4), GX + 40, u), lerp(820, 830, u) - 240 * math.sin(math.pi * u)
    for k in range(18):
        tt = tl - k * 0.06
        if tt < 0.4: break
        x, y = bee_xy(tt)
        r = 7 * (1 - k / 18)
        d.ellipse([x - r, y - r + 10, x + r, y + r + 10], fill=(255, 220, 80))
    x, y = bee_xy(tl)
    if tl > arrive:
        x, y = GX + 40 + 120 * math.sin((tl - arrive) * 3), 790 + 40 * math.sin((tl - arrive) * 5)
    paste(img, BEE[(frame // 2) % 4], x, y, 0.95, flip=tl > 0.9 and tl < arrive)
    if tl > arrive:
        for k in range(4):
            sparkle(img, GX - 120 + k * 80, 860 + 50 * math.sin(k * 1.7), 18 * math.sin(math.pi * seg(tl, arrive + k * 0.2, arrive + 0.8 + k * 0.2)))
    overlay(img, 'BEES BRING POLLEN', ease_back(seg(tl, 0.15, 0.45)), size=96)
    return img

def s5(tl, frame, sd):        # NO BOY = NO BERRIES: winter, a lonely bare girl bush, wind; the Fuzz bounces
    img = WINTER.copy()
    t6 = starts[6] - B[4]
    if tl < t6 + 1.2:          # "So no berries? Might be a boy…": the bare boy bush, tag on
        u = ease_out(seg(tl, 0, 0.4))
        bush_at(img, B_WF, frame, lerp(1300, 500, u), BY, 1.1, tl, sway=0.4, shrug=max(0.0, math.sin(tl * 3)))
        paste(img, TAG_BOY[boil(frame)], lerp(1300, 540, u) + 300, TY, TS, rot=3 * math.sin(tl * 3))
        q = ease_back(seg(tl, 0.1, 0.4))
        if q > 0.02:
            ImageDraw.Draw(img).text((760, 640), '?', font=font(FONT_CAP, int(150 * q)), fill=HL, anchor='mm',
                                     stroke_width=10, stroke_fill=OUT)
    else:                      # "…or a girl with no boy next door": she stands alone, sad, no berries
        u = ease_out(seg(tl, t6 + 1.2, t6 + 1.6))
        x = lerp(-300, 460, u)
        bush_at(img, B_WS, frame, x, BY, 1.0, tl, sway=1.6)
        paste(img, TAG_GIRL[boil(frame)], x - 290, TY, TS, rot=5 * math.sin(tl * 3))
        d = ImageDraw.Draw(img)
        for k in range(5):                        # wind streaks across the empty spot
            ph = (tl * 0.9 + k * 0.23) % 1
            yy = 820 + k * 70
            d.line([(lerp(1100, -100, ph), yy), (lerp(1100, -100, ph) + 120, yy - 6)], fill=(236, 240, 252), width=5)
        overlay(img, 'NO BOY = NO BERRIES', ease_back(seg(tl, t6 + 1.3, t6 + 1.6)), size=92)
    fuzz_post(img, frame, tl, x=900, y=770, bounce=abs(math.sin(tl * 4.4)) * 24 * seg(tl, t6 + 1.8, t6 + 2.1))
    snowfall(img, tl + 7, n=80)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.5), 0.05, 0.35, -0.3), (A.rustle(0.4), 0.9, 0.3, 0.4), (A.boing(), 1.4, 0.25, 0.5)]
    sfx += [(A.whoosh(0.5), B[1] + 0.1, 0.3, 0), (A.pop(), B[1] + 0.6, 0.4, -0.4), (A.pop(), B[1] + 0.95, 0.4, 0.4)]
    sfx += [(A.chime(1046.5), B[2] + 0.3, 0.25, 0), (A.sparkles(9, 1.2, 2000), B[2] + 0.4, 0.25, 0)]
    arrive = (B[4] - B[3]) * 0.55
    sfx += [(A.flutter(1.2), B[3] + 0.2, 0.3, 0.4), (A.flutter(1.6), B[3] + 1.3, 0.3, -0.2)]
    for k in range(8):
        sfx.append((A.pop(), B[3] + arrive + k * 0.2, 0.22, -0.4 + k * 0.05))
    sfx += [(A.chime(1318.5), B[3] + arrive + 1.4, 0.25, 0)]
    t6 = starts[6]
    sfx += [(A.whoosh(0.5), B[4] + 0.05, 0.3, 0), (A.boing(), B[4] + 0.5, 0.3, 0),
            (A.wind(2.6), t6 + 1.0, 0.35, 0), (A.pop(), END_TAG, 0.4, 0), (A.sparkles(), END_TAG + 0.3, 0.2, 0)]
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
