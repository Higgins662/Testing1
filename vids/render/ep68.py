"""Ep 68 Hidden Shrew (loop, template v2, Fenrir): America has a new land mammal, a three-inch Colorado shrew lighter
than a nickel (Sorex miipuvuchi, the Miipuvuchi shrew; the name comes from the Ute word for "tiny").
Sources: CU Boulder Today (Dec 15 2026) on McCain et al., Journal of Mammalogy (Dec 14 2026), doi 10.1093/jmammal/gyag112;
Gizmodo, New Atlas, CASRAI (Dec 15 2026). 88 years = since the 1938 pocket mouse, newly collected specimens only."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep68'
STYLE = 'synth'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['NEW', 'LAND', 'MAMMAL.', 'NICKEL.'], 1: ['SHREW', 'COLORADO.'], 2: ['BUT', 'HID', 'SMALLER.'],
                                                    3: ['SKULL', 'HALF', 'INCH'], 4: ['DNA', 'NEW.'], 5: ['88', 'YEARS:']})
def split_chunk(chunks, i, head, frac):
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 2, 'But it hid in plain sight.', .44)
CHUNKS = split_chunk(CHUNKS, 0, 'America has a new land mammal.', .52)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'BRAND-NEW MAMMAL?!'
CORNER_FUZZ = 'shock'
SERIES = None

FUR, FUR_D, BEL = (150, 116, 92), (112, 84, 68), (216, 194, 170)
PINK = (238, 160, 160); BRASS, BRASS_D = (232, 184, 88), (176, 126, 52)
BONE = (248, 240, 218)

def overlay(img, text, u, y=300, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL, anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ sprites
def shrew(pen, step=None, tw=0, blink=False):
    """Generic small brown shrew facing right, canvas 460x280, feet at y 244."""
    ph = step if step is not None else 0
    tail = [(96, 176), (60, 196 + 8 * math.sin(ph)), (28, 180 + 16 * math.sin(ph + 1)), (8, 150 + 18 * math.sin(ph + 1.6))]
    pen.line(tail, OUT, 19, amp=0.3); pen.line(tail, PINK, 9, amp=0.3)
    for x, p, c in ((148, 1.5, FUR_D), (270, 4.4, FUR_D), (128, 0, FUR), (288, 3.1, FUR)):
        dx = 22 * math.sin(ph + p) if step is not None else 0
        pen.line([(x, 204), (x + dx, 240)], OUT, 20, amp=0.2); pen.line([(x, 204), (x + dx, 240)], PINK, 11, amp=0.2)
        pen.ell(x + dx + 8, 243, 17, 8, fill=PINK, w=4, amp=0.2)
    head = [(258, 96), (310, 86), (356, 118), (414, 154 + tw), (424, 168 + tw), (412, 180 + tw), (350, 190), (286, 208)]
    pen.silhouette([ellpts(190, 158, 112, 70, 4), head], FUR, w=6, amp=0.6)
    pen.ell(196, 198, 84, 24, fill=BEL, outline=None, amp=0.4)
    rng = random.Random(pen.seed)
    for _ in range(26):
        x, y = rng.uniform(98, 280), rng.uniform(102, 176); pen.line([(x, y), (x - 15, y + 5)], FUR_D, 4, amp=0.2)
    pen.ell(290, 100, 27, 25, fill=FUR_D, w=5, amp=0.3); pen.ell(293, 103, 14, 13, fill=PINK, outline=None, amp=0.2)
    if blink: pen.line([(328, 138), (340, 143), (352, 139)], OUT, 6, amp=0.1)
    else: pen.ell(340, 138, 13, 14, fill=(20, 16, 22), w=3, amp=0.1); pen.dot(345, 133, 5, (255, 255, 255))
    pen.ell(422, 166 + tw, 13, 12, fill=PINK, w=4, amp=0.2)
    pen.line([(366, 182), (384, 178)], OUT, 4, amp=0.2)
    for dy in (-16, 0, 16): pen.line([(388, 168 + tw), (430, 190 + dy + tw * 1.5), (448, 206 + dy * 1.6 + tw * 2)], (60, 46, 44), 3, amp=0.3)
    pen.dot(330, 164, 10, (232, 150, 140))
SH = {(t, b): [make_sprite(460, 280, lambda p, t=t, b=b: shrew(p, None, t, b), seed=s) for s in (1, 2, 3)] for t in (0, -7) for b in (0, 1)}
RUN = [make_sprite(460, 280, lambda p, k=k: shrew(p, k / 8 * 2 * math.pi, -4 * (k % 2)), seed=1 + k % 3) for k in range(8)]
def sh(tl, frame, off=0): return SH[(-7 if math.sin(tl * 17 + off) > 0 else 0, int((tl * .7 + off * .37) % 1 > .93))][boil(frame, off=off)]

def coin(pen):                       # an invented five-cent coin: no portrait, no building, no motto
    pen.ell(120, 120, 108, 108, fill=(184, 192, 204), w=7, amp=0.5); pen.ell(120, 120, 88, 88, fill=(206, 214, 224), outline=(140, 148, 162), w=5, amp=0.4)
    pen.text((120, 124), '5¢', 100, (92, 100, 116))
    pen.line([(58, 74), (80, 52), (104, 42)], (250, 252, 255), 9, amp=0.3)
COIN = [make_sprite(240, 240, coin, seed=s) for s in (1, 2, 3)]
def pan(pen):
    for x in (40, 300): pen.line([(170, 8), (x, 210)], OUT, 7, amp=0.3)
    pen.poly([(14, 206), (326, 206), (286, 254), (220, 274), (120, 274), (54, 254)], BRASS, w=7, amp=0.5); pen.line([(60, 226), (270, 226)], (255, 226, 150), 7, amp=0.3)
    pen.dot(170, 10, 9, OUT)
PAN = [make_sprite(340, 290, pan, seed=s) for s in (1, 2, 3)]
def post(pen):
    pen.poly([(188, 90), (212, 90), (222, 640), (178, 640)], BRASS, w=7, amp=0.5)
    pen.poly([(70, 690), (90, 640), (310, 640), (330, 690)], BRASS_D, w=7, amp=0.5); pen.ell(200, 66, 34, 34, fill=BRASS, w=7, amp=0.4)
POST = [make_sprite(400, 700, post, seed=s) for s in (1, 2, 3)]

def skull(pen):                      # tiny cartoon shrew skull, 340x170, nose right
    pen.silhouette([ellpts(108, 84, 84, 56), [(150, 40), (300, 76), (322, 92), (306, 108), (160, 126)]], BONE, w=6, amp=0.5)
    pen.ell(184, 78, 20, 17, fill=(70, 56, 60), w=4, amp=0.3); pen.ell(300, 90, 8, 6, fill=(70, 56, 60), w=2, amp=0.1)
    for k in range(7): pen.poly([(186 + k * 18, 108 - k * .6), (202 + k * 18, 107 - k * .6), (194 + k * 18, 122 - k * .6)], (255, 255, 250), w=3, amp=0.1)
    pen.poly([(96, 128), (280, 118), (296, 130), (110, 150)], BONE, w=5, amp=0.4); pen.line([(60, 60), (90, 48)], (206, 192, 164), 5, amp=0.2)
SKULL = [make_sprite(340, 170, skull, seed=s) for s in (1, 2, 3)]

def lens_frame(pen):
    for c, w in ((OUT, 54), ((110, 70, 48), 38)): pen.line([(330, 330), (470, 470)], c, w, amp=0.2)
    for c, w in ((OUT, 40), (BRASS, 24)): pen.ell(200, 200, 168, 168, fill=None, outline=c, w=w, amp=0.3)
LENS = [make_sprite(510, 510, lens_frame, seed=s) for s in (1, 2, 3)]
def magnify(img, x, y, frame, r=158, z=1.65):
    b = (x - r / z, y - r / z, x + r / z, y + r / z)
    x0, y0, x1, y1 = [int(v) for v in b]
    crop = img.crop((x0, y0, x1, y1)).resize((2 * r, 2 * r), Image.BICUBIC)
    tint = Image.new('RGBA', crop.size, (214, 240, 255, 34)); crop.alpha_composite(tint)
    m = Image.new('L', crop.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    img.paste(crop, (int(x - r), int(y - r)), m)
    ImageDraw.Draw(img).arc([x - r + 26, y - r + 26, x + r - 26, y + r - 26], 195, 250, fill=(255, 255, 255), width=12)
    paste(img, LENS[boil(frame)], x + 55, y + 55)

def ruler(pen, n=3, label='3 INCHES', w=660):
    pen.poly([(8, 12), (w - 8, 12), (w - 8, 112), (8, 112)], (250, 214, 110), w=7, amp=0.5)
    for k in range(n * 8 + 1):
        x = 24 + k * (w - 48) / (n * 8); pen.line([(x, 14), (x, 56 if k % 8 == 0 else 42 if k % 4 == 0 else 30)], OUT, 5 if k % 8 == 0 else 3, amp=0.1)
    pen.text((w / 2, 84), label, 42, OUT)
RULER = [make_sprite(660, 124, ruler, seed=s) for s in (1, 2, 3)]
RULER_S = [make_sprite(360, 124, lambda p: ruler(p, 1, '1/2 INCH', 360), seed=s) for s in (1, 2, 3)]

def stamp(pen):
    c = (214, 50, 56)
    pen.poly(rrect(12, 12, 688, 208, 22), None, c, 15, amp=0.8); pen.poly(rrect(34, 34, 666, 186, 14), (255, 246, 232), c, 6, amp=0.6)
    pen.text((350, 112), 'NEW SPECIES', 106, c)
STAMP = make_sprite(700, 220, stamp, seed=1)
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def aspen(pen, x, base, h, gold):
    pen.poly([(x - 9, base), (x + 9, base), (x + 6, base - h), (x - 6, base - h)], (240, 236, 226), w=4, amp=0.4)
    for j in range(3): pen.line([(x - 8, base - h * (.2 + j * .2)), (x + 2, base - h * (.2 + j * .2))], (70, 60, 60), 4, amp=0.1)
    for dx, dy, r in ((-28, -.82, 44), (26, -.86, 42), (0, -1.08, 50)): pen.ell(x + dx, base + h * dy, r, r * .92, fill=gold, w=4, amp=1.2)

def _meadow(dusk=False):
    st = [(0, (250, 168, 110)), (0.4, (255, 220, 160)), (1, (220, 190, 120))] if dusk else [(0, (104, 182, 234)), (0.5, (212, 236, 244)), (1, (170, 200, 130))]
    img = bg_canvas(st, glows=[(860, 420, 420, (255, 246, 200), 0.6)])
    def fn(pen):
        a, b = ((160, 110, 140), (126, 84, 122)) if dusk else ((128, 146, 178), (100, 122, 158))
        pen.poly([(-40, 960), (90, 620), (190, 720), (360, 470), (520, 700), (640, 590), (800, 760), (930, 540), (1120, 800), (1120, 1000)], a, w=7)
        for x, y, r in ((360, 470, 76), (90, 620, 52), (640, 590, 46), (930, 540, 66)):
            pen.poly([(x, y), (x + r, y + r * 1.15), (x + r * .34, y + r * .9), (x, y + r * 1.3), (x - r * .4, y + r * .95), (x - r * .92, y + r * 1.25)], (248, 250, 255), w=5, amp=0.5)
        pen.poly([(-40, 960), (200, 840), (480, 930), (760, 850), (1120, 950), (1120, 1100), (-40, 1100)], b, w=6)
        for k in range(9): aspen(pen, 20 + k * 130, 1060 + (k % 3) * 12, 130 + (k * 37) % 60, [(250, 196, 70), (240, 170, 60), (252, 214, 96)][k % 3])
        pen.poly([(-40, 1060), (300, 1034), (720, 1062), (1120, 1036), (1120, 1960), (-40, 1960)], (206, 172, 88) if dusk else (142, 180, 92), w=7)
        rng = random.Random(6)
        for _ in range(90):
            x, y = rng.uniform(0, 1080), rng.uniform(1090, 1900); pen.line([(x, y), (x + rng.uniform(-7, 7), y - 26)], (160, 126, 60) if dusk else (98, 140, 66), 5, amp=0.2)
            if rng.random() < .25: pen.ell(x + 20, y - 16, 9, 9, fill=rng.choice([(255, 255, 255), (250, 210, 90), (200, 130, 210)]), w=3, amp=0.2)
    return make_sprite(W, H, fn, seed=3, base=img)
MEADOW, DUSK = _meadow(), _meadow(True)

def log(pen):
    pen.poly(rrect(10, 40, 560, 250, 60), (126, 84, 62), w=8, amp=1.2)
    for y in (90, 140, 200): pen.line([(60, y), (240, y + 10), (430, y - 6)], (92, 58, 44), 6, amp=1.0)
    pen.ell(540, 146, 62, 104, fill=(206, 160, 112), w=8, amp=0.8); pen.ell(540, 150, 44, 76, fill=(46, 28, 30), w=6, amp=0.6)
    for x, r in ((90, 46), (170, 36), (300, 42)): pen.ell(x, 40, r, r * .6, fill=(120, 160, 80), w=5, amp=0.8)
LOG = [make_sprite(620, 280, log, seed=s) for s in (1, 2, 3)]

def _lineup():
    img = bg_canvas([(0, (90, 110, 136)), (0.6, (164, 182, 198)), (1, (90, 106, 128))], glows=[(540, 800, 600, (250, 250, 240), 0.55)])
    def fn(pen):
        for k in range(7):
            y = 1040 - k * 90; pen.line([(0, y), (1080, y)], (110, 126, 148), 7 if k % 2 == 0 else 4, amp=0.2)
        pen.poly([(-30, 776), (1110, 776), (1110, 820), (-30, 820)], (116, 134, 158), w=6)
        pen.poly([(-30, 1066), (1110, 1066), (1110, 1960), (-30, 1960)], (70, 84, 106), w=8)
        pen.poly([(-30, 1066), (1110, 1066), (1110, 1110), (-30, 1110)], (116, 134, 158), w=6)
    return make_sprite(W, H, fn, seed=4, base=img)
LINEUP = _lineup()

CELLS = [(250, 620), (620, 620), (250, 840), (620, 840), (250, 1060), (620, 1060)]
def _drawer():
    img = bg_canvas([(0, (74, 48, 42)), (1, (110, 72, 54))], glows=[(540, 780, 700, (230, 180, 120), 0.5)])
    def fn(pen):
        pen.poly([(40, 480), (1040, 480), (1040, 1170), (40, 1170)], (164, 112, 74), w=10); pen.poly([(76, 512), (1004, 512), (1004, 1140), (76, 1140)], (244, 236, 216), w=7)
        for y in (722, 932): pen.line([(78, y), (1002, y)], (164, 112, 74), 14, amp=0.3)
        pen.line([(540, 514), (540, 1138)], (164, 112, 74), 14, amp=0.3)
        for x in (440, 900):
            for y in (560, 770, 980): pen.poly([(x, y + 80), (x + 78, y + 80), (x + 78, y + 124), (x, y + 124)], (255, 252, 240), w=4, amp=0.4); pen.line([(x + 12, y + 96), (x + 62, y + 96)], (150, 140, 130), 4, amp=0.2); pen.line([(x + 12, y + 110), (x + 48, y + 110)], (150, 140, 130), 4, amp=0.2)
    return make_sprite(W, H, fn, seed=5, base=img)
DRAWER = _drawer()
LAB = downsample(bg_canvas([(0, (16, 22, 60)), (0.6, (40, 44, 110)), (1, (20, 22, 62))], glows=[(540, 760, 640, (90, 200, 230), 0.5)]), W, H)
RETRO = downsample(bg_canvas([(0, (70, 34, 92)), (0.6, (190, 80, 120)), (1, (80, 34, 88))], glows=[(540, 760, 640, (255, 200, 130), 0.6)]), W, H)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 6)] + [DUR]

def scale_frame(p, frame):           # p = 0 at frame 0 and at the last frame
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    a = math.radians(15 + 2.6 * math.sin(p * 2.6)); cx, cy, L = 602, 620, 272
    paste(img, POST[boil(frame)], cx, 878, 1.0)
    lx, ly = cx - L * math.cos(a), cy + L * math.sin(a); rx, ry = cx + L * math.cos(a), cy - L * math.sin(a)
    for col, w in ((OUT, 36), (BRASS, 22)): d.line([(lx, ly), (rx, ry)], fill=col, width=w)
    for x, y in ((lx, ly), (rx, ry), (cx, cy)): d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=BRASS, outline=OUT, width=6)
    sw = 2.5 * math.sin(p * 2.6 + 1)
    paste(img, COIN[boil(frame)], lx, ly + 136, 0.72); paste(img, PAN[boil(frame)], lx, ly + 150, 0.94, rot=sw)
    sy = ry + 132 - 8 * abs(math.sin(p * 5))
    paste(img, PAN[boil(frame)], rx, ry + 150, 0.94, rot=-sw)
    paste(img, sh(p + .5, frame), rx - 8, sy, 0.8, flip=True, rot=3 * math.sin(p * 4))
    for k in range(4): sparkle(img, rx - 150 + k * 100, ry + 60 - (k % 2) * 60, 32 * max(0, math.sin(p * 3.2 + k * 1.5 + .7)))
    return img

def s1(tl, frame, sd): return camera(scale_frame(tl, frame), lerp(1.0, 1.08, ease(seg(tl, 0, sd))), 620, 800)

def s2(tl, frame, sd):        # COLORADO: out from under the log, along the ruler
    img = DUSK.copy()
    paste(img, RULER[boil(frame)], 620, 1150, 1.0 * ease_back(seg(tl, .5, .85)) + .001)
    u = ease_out(seg(tl, .1, 1.15)); x = lerp(130, 640, u)
    paste(img, RUN[int(tl * 18) % 8] if u < .97 else sh(tl, frame), x, 985, 1.22)
    paste(img, LOG[boil(frame)], 90, 985, 0.95)
    for k in range(4):
        q = seg(tl, .15 + k * .16, .6 + k * .16)
        if 0 < q < 1: ImageDraw.Draw(img).ellipse([260 + k * 90 - 26 * q, 1086 - 30 * q, 260 + k * 90 + 26 * q, 1086 + 12 * q], fill=(236, 210, 150), outline=(170, 130, 70), width=3)
    overlay(img, '3 INCHES', ease_back(seg(tl, .85, 1.15)), size=124)
    return camera(img, lerp(1.0, 1.07, ease(seg(tl, 0, sd))), 600, 950)

def s3(tl, frame, sd):        # BUT: the lineup; the lens slides past the small one, then swings back
    img = LINEUP.copy()
    ORDER = ((190, 780, .76), (545, 780, .76), (900, 780, .76), (185, 1084, .76), (560, 1084, .52), (905, 1084, .76))
    for k, (x, fy, s) in enumerate(ORDER):
        u = ease_back(seg(tl, k * .07, .28 + k * .07)); hop = 26 * abs(math.sin(tl * 9)) if k == 4 and tl > sd - .95 else 0
        paste(img, sh(tl, frame, k), x, fy - 104 * s + lerp(120, 0, u) - hop, s * u + .001)
    q = tl - .35
    if q < 1.6: u = ease(seg(q, 0, 1.55)); x, y = lerp(-240, 930, u), 700
    else: u = ease(seg(q, 1.6, 2.1)); x, y = lerp(930, 568, u), lerp(700, 1010, u)
    magnify(img, x, y + 8 * math.sin(tl * 4), frame)
    if tl > sd - 1.05:
        for k in range(5): a = math.pi + k * math.pi / 4; sparkle(img, 568 + 230 * math.cos(a), 1000 + 230 * math.sin(a), 40 * math.sin(math.pi * seg(tl, sd - 1.05 + k * .05, sd - .35 + k * .05)))
    overlay(img, 'SPOT THE NEW ONE', ease_back(seg(tl, .25, .55)), size=94)
    return img

def s4(tl, frame, sd):        # SKULL: a drawer of them; the lens stops on the smallest
    img = DRAWER.copy()
    for k, (x, y) in enumerate(CELLS):
        if k != 3: paste(img, SKULL[boil(frame, off=k)], x - 10 + (60 if x > 500 else 0), y, 0.74)
    tx, ty = 740, 834
    paste(img, SKULL[boil(frame)], tx, ty, 0.46)
    u = ease(seg(tl, .15, .75)); v = ease(seg(tl, .85, 1.3))
    x = lerp(lerp(-260, 240, u), tx, v); y = lerp(lerp(1300, 640, u), ty, v)
    r = ease_back(seg(tl, 1.35, 1.65))
    if r > 0: paste(img, RULER_S[boil(frame)], 650, 1072, 1.0 * r, rot=-3)
    magnify(img, x, y + 5 * math.sin(tl * 5), frame, z=1.9)
    overlay(img, 'HALF AN INCH', ease_back(seg(tl, 1.35, 1.65)), size=112)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, .8, sd))), 640, 900)

T_ST = 1.05
def s5(tl, frame, sd):        # DNA: a glowing helix turns behind the shrew, then the stamp lands
    img = LAB.copy(); d = ImageDraw.Draw(img)
    ys = range(420, 1170, 46)
    for y in ys:
        ph = y * .0125 + tl * 4.5; x1, x2 = 540 + 250 * math.sin(ph), 540 - 250 * math.sin(ph)
        d.line([(x1, y), (540, y)], fill=[(255, 130, 130), (255, 214, 110)][(y // 46) % 2], width=15); d.line([(540, y), (x2, y)], fill=[(120, 220, 160), (130, 180, 255)][(y // 46) % 2], width=15)
    for s in (1, -1):
        pts = [(540 + s * 250 * math.sin(y * .0125 + tl * 4.5), y) for y in range(400, 1190, 10)]
        d.line(pts, fill=OUT, width=40, joint='curve'); d.line(pts, fill=(110, 226, 240) if s > 0 else (190, 150, 255), width=26, joint='curve')
    glow(img, 540, 800, 330, (20, 30, 80), .75)
    paste(img, sh(tl, frame), 545, 800 - 14 * abs(math.sin(tl * 6)), 1.45 * ease_back(seg(tl, 0, .3)) + .001)
    u = seg(tl, T_ST - .18, T_ST)
    if u > 0: paste(img, STAMP, 540, 1080, lerp(2.4, 1.0, ease_in(u)), rot=7, alpha=min(1, 2 * u))
    overlay(img, 'IN THE DNA', ease_back(seg(tl, .15, .45)), size=118)
    return shake(img, 10 * (1 - seg(tl, T_ST, T_ST + .3)) if tl > T_ST else 0, frame)

def s6(tl, frame, sd):        # 88 YEARS, then settle back on the scale: the loop
    T = sd - 1.15
    back = ease(seg(tl, T, T + .4))
    if back >= 1: return scale_frame(tl - sd, frame)
    img = RETRO.copy(); d = ImageDraw.Draw(img)
    for k in range(18):
        a = k / 18 * 2 * math.pi + tl * .5; d.polygon([(540, 780), (540 + 1500 * math.cos(a), 780 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a + .17), 780 + 1500 * math.sin(a + .17))], fill=(214, 100, 124))
    yr = int(lerp(1938, 2026, ease(seg(tl, .1, 1.0))))
    d.rounded_rectangle([196, 580, 884, 900], 34, fill=(40, 36, 50), outline=OUT, width=10)
    for k, ch in enumerate(str(yr)):
        x = 222 + k * 162; j = 10 * math.sin(tl * 60 + k) if tl < .95 else 0
        d.rounded_rectangle([x, 610, x + 148, 870], 18, fill=(250, 246, 234), outline=OUT, width=6); d.text((x + 74, 744 + j), ch, font=font(FONT_CAP, 210), fill=(40, 36, 50), anchor='mm')
        d.line([(x, 740), (x + 148, 740)], fill=(170, 164, 154), width=6)
    paste(img, FUZZ_W[boil(frame)], 540, 1060 - 30 * abs(math.sin(tl * 7)), 0.95)
    overlay(img, '88 YEARS', ease_back(seg(tl, .15, .45)), size=130)
    if back > 0: img = Image.blend(img.convert('RGB'), scale_frame(tl - sd, frame).convert('RGB'), back).convert('RGBA')
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    squeak = lambda f=2600: A.tick(f, 0.06)
    L3, L6 = B[3] - B[2], B[6] - B[5]
    sfx = [(A.chime(880), .05, .3, -.3), (A.whoosh(.5), 0.0, .25, 0), (squeak(), .5, .3, .4), (squeak(3000), .62, .3, .4), (squeak(2800), 2.0, .25, .4)]
    sfx += [(A.rustle(.6), B[1] + .1, .4, -.4), (A.pop(), B[1] + .6, .3, 0)] + [(A.tick(700, .05), B[1] + .2 + k * .12, .25, -.3 + k * .08) for k in range(8)]
    sfx += [(A.pop(), B[2] + .05 + k * .1, .25, -.5 + k * .33) for k in range(4)] + [(A.whoosh(1.2), B[2] + .5, .2, 0), (A.boing(), B[2] + L3 - 1.0, .3, .2), (squeak(), B[2] + L3 - .8, .3, .2)]
    sfx += [(A.whoosh(.6), B[3] + .15, .25, 0), (A.whoosh(.4), B[3] + .85, .25, .2), (A.chime(1318.5), B[3] + 1.35, .3, .2), (A.pop(), B[3] + 1.4, .3, 0)]
    sfx += [(A.sparkles(), B[4] + .1, .3, 0), (A.stamp(), B[4] + T_ST, .6, 0), (A.thud(), B[4] + T_ST, .4, 0)]
    sfx += [(A.tick(900, .05), B[5] + .1 + k * .075, .35, 0) for k in range(12)] + [(A.chime(1046.5), B[5] + 1.0, .3, 0), (A.whoosh(.6, False), B[5] + L6 - 1.15, .3, 0)]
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
