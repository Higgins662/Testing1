"""Ep 47 Cheetah Chirp (loop): cheetahs can't roar; they belong to the purring cats, purr, and make bird-like chirps;
moms and cubs chirp when separated, and cheetahs may recognize each other's chirps. Sources: Smithsonian's National Zoo,
SeaWorld (cheetah communication), PBS Nature cheetah fact sheet, Cleveland Zoological Society; International Cheetah Day
is Dec 4 (Cheetah Conservation Fund)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep47'
STYLE = 'bossa'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.14, 1: 0.32, 2: 0.3, 3: 0.32, 4: 0.28, 5: 0.32},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["ROAR."], 1: ['CHIRP,', 'BIRDS.'], 2: ['PURRING'], 3: ['FASTEST', 'PURRS.'],
                                                    4: ['CHIRP'], 5: ['RECOGNIZE'], 6: ['BIRD', 'TWICE:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "CHEETAHS CAN'T ROAR"

BODY = (232, 184, 100)
BODY_D = (204, 150, 72)
BELLY = (248, 234, 204)
SPOT = (50, 36, 28)
AMBER = (236, 176, 52)
CUBGREY = (196, 188, 176)
MOUND = (176, 104, 70)
MOUND_D = (140, 80, 56)
NOTE = (255, 246, 214)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
SKY_STOPS = [(0, (122, 104, 150)), (0.3, (232, 150, 110)), (0.52, (250, 206, 128)), (0.6, (236, 190, 110)), (1, (150, 120, 60))]
def _grass_field(pen, y0, seed, cols=((196, 160, 80), (170, 136, 64), (214, 182, 100))):
    rng = random.Random(seed)
    pen.poly([(-20, y0), (1100, y0 - 10), (1100, 1940), (-20, 1940)], (198, 160, 82), w=5, amp=2)
    for _ in range(260):
        x = rng.uniform(-10, 1090); y = rng.uniform(y0 + 10, 1930)
        h = rng.uniform(26, 60) * (0.6 + (y - y0) / 900)
        pen.line([(x, y), (x + rng.uniform(-10, 10), y - h)], rng.choice(cols), 4, amp=0.6)

def _savanna():
    img = bg_canvas(SKY_STOPS, glows=[(560, 1000, 520, (255, 232, 170), 0.7)])
    def fn(pen):
        pen.ell(560, 1040, 150, 150, fill=(255, 226, 150), outline=None, amp=0.5)                  # low sun
        pen.poly([(-20, 1080), (260, 1050), (520, 1075), (800, 1040), (1100, 1070), (1100, 1160), (-20, 1160)],
                 (170, 120, 90), w=4, amp=2)                                                         # far hills
        _grass_field(pen, 1140, 3)
        # acacia on the right
        pen.poly([(880, 1180), (900, 900), (930, 760), (950, 760), (930, 900), (920, 1180)], (96, 66, 50), w=5, amp=1)
        pen.line([(925, 840), (1010, 740)], (96, 66, 50), 12, amp=0.8)
        pen.line([(915, 860), (770, 770)], (96, 66, 50), 12, amp=0.8)
        pen.ell(930, 690, 210, 62, fill=(92, 110, 62), w=6, amp=2.5)
        pen.ell(800, 730, 120, 40, fill=(104, 124, 70), w=5, amp=2)
        pen.ell(1040, 712, 110, 38, fill=(100, 118, 66), w=5, amp=2)
        # termite mound
        pen.poly([(300, 1290), (350, 1160), (390, 1080), (420, 1020), (470, 1000), (520, 1018), (560, 1080), (600, 1170),
                  (650, 1290)], MOUND, w=6, amp=1.6)
        for (x0, y0, x1, y1) in ((400, 1100, 380, 1250), (470, 1040, 470, 1270), (540, 1100, 560, 1250)):
            pen.line([(x0, y0), (x1, y1)], MOUND_D, 5, amp=1.2)
        rng = random.Random(9)
        for _ in range(70):                                                                       # foreground tufts
            x = rng.uniform(-10, 1090); y = rng.uniform(1260, 1340)
            pen.line([(x, y + 40), (x + rng.uniform(-14, 14), y - rng.uniform(30, 70))], (182, 146, 70), 5, amp=0.6)
    return make_sprite(W, H, fn, seed=4, base=img)
SAVANNA = _savanna()

def _plain():
    img = bg_canvas(SKY_STOPS, glows=[(540, 1000, 600, (255, 232, 170), 0.6)])
    def fn(pen):
        pen.poly([(-20, 1100), (300, 1075), (700, 1095), (1100, 1070), (1100, 1170), (-20, 1170)], (170, 120, 90), w=4, amp=2)
        _grass_field(pen, 1150, 5)
    return make_sprite(W, H, fn, seed=5, base=img)
PLAIN = _plain()

def _tall_front():                         # tall-grass layer drawn in front of the cubs
    def fn(pen):
        rng = random.Random(11)
        for _ in range(160):
            x = rng.uniform(-10, 1090); y = rng.uniform(1190, 1330)
            h = rng.uniform(120, 230)
            pen.line([(x, y), (x + rng.uniform(-24, 24), y - h * 0.55), (x + rng.uniform(-30, 30), y - h)],
                     rng.choice([(206, 170, 88), (184, 148, 70), (222, 192, 110)]), 6, amp=0.8)
        pen.poly([(-20, 1250), (1100, 1250), (1100, 1940), (-20, 1940)], (196, 158, 80), outline=None, amp=1)
    return make_sprite(W, H, fn, seed=12)
TALL = _tall_front()

# ------------------------------------------------------------ sprites
def spots(pen, rng, regions, n, r=(5, 9)):
    for _ in range(n):
        cx, cy, rx, ry = rng.choice(regions)
        a = rng.uniform(0, 6.283); d = math.sqrt(rng.uniform(0, 1))
        pen.dot(cx + rx * d * math.cos(a), cy + ry * d * math.sin(a), rng.uniform(*r), SPOT)

def cheetah_sit(pen, mouth='closed'):        # sitting cheetah facing right, canvas 520x600
    rng = random.Random(pen.seed * 17 + 3)
    tail = [(180, 540), (110, 566), (52, 540), (34, 470), (52, 420)]
    pen.line(tail, OUT, 34, amp=0.8); pen.line(tail, BODY, 24, amp=0.8)
    for k, (x, y) in enumerate(((56, 440), (40, 476), (50, 512))):
        pen.line([(x - 14, y), (x + 14, y + 4)], SPOT, 7, amp=0.3)
    pen.dot(54, 418, 13, BELLY)
    pen.ell(205, 470, 112, 98, fill=BODY, w=5)                                     # haunch
    pen.poly([(150, 420), (240, 280), (330, 240), (385, 300), (370, 420), (335, 560), (170, 570)], BODY, w=5)   # torso
    pen.poly([(330, 300), (385, 310), (372, 430), (340, 470)], BELLY, outline=None, amp=0.8)                   # chest
    for x0, x1 in ((298, 300), (348, 354)):                                       # front legs
        pen.poly(capsule(x0, 380, x1, 568, 22), BODY, w=5, amp=0.8)
        pen.ell(x1 + 10, 574, 30, 16, fill=BODY, w=5, amp=0.6)
    pen.ell(150, 566, 50, 18, fill=BODY, w=5, amp=0.6)                            # hind paw
    spots(pen, rng, [(205, 470, 85, 75), (270, 360, 60, 80), (300, 480, 25, 70), (352, 480, 20, 60)], 70)
    # head
    pen.ell(300, 150, 24, 22, fill=BODY, w=5, amp=0.6); pen.dot(300, 152, 10, (120, 80, 60))   # ears
    pen.ell(358, 136, 22, 20, fill=BODY, w=5, amp=0.6); pen.dot(358, 138, 9, (120, 80, 60))
    pen.ell(348, 196, 74, 64, fill=BODY, w=5)
    spots(pen, rng, [(320, 170, 30, 22)], 9, (3, 5))
    pen.ell(398, 228, 40, 30, fill=BELLY, w=4, amp=0.6)                            # muzzle
    if mouth == 'open':
        pen.ell(404, 262, 22, 20, fill=(70, 26, 34), w=4, amp=0.4)
        pen.ell(404, 270, 13, 8, fill=(226, 120, 130), outline=None, amp=0.2)
    else:
        pen.line([(392, 250), (404, 258), (418, 250)], OUT, 4, amp=0.3)
    pen.poly([(410, 210), (432, 206), (424, 224)], (40, 28, 30), w=3, amp=0.2)       # nose
    if mouth == 'purr':                                                            # eyes closed, content
        for ex in (356, 396):
            pen.line([(ex - 13, 184), (ex, 192), (ex + 13, 184)], OUT, 5, amp=0.3)
    else:
        for ex in (356, 396):
            pen.ell(ex, 182, 14, 12, fill=AMBER, w=3, amp=0.3)
            pen.dot(ex + 3, 182, 6, (14, 12, 16)); pen.dot(ex + 6, 178, 2.5, (255, 255, 255))
    for ex, ex2 in ((350, 368), (390, 392)):                                       # tear marks
        pen.line([(ex, 196), (ex2 - 4, 222), (ex2 + 4, 250)], SPOT, 6, amp=0.4)
CH_SIT = {m: [make_sprite(520, 600, lambda p, m=m: cheetah_sit(p, m), seed=s) for s in (1, 2, 3)] for m in ('closed', 'open', 'purr')}

def cheetah_run(pen, phase):                  # running cheetah facing right, canvas 760x400
    rng = random.Random(pen.seed * 19 + phase)
    tail = [(170, 180), (90, 160), (30, 190), (10, 150)]
    pen.line(tail, OUT, 26, amp=0.8); pen.line(tail, BODY, 17, amp=0.8)
    pen.dot(12, 150, 10, BELLY)
    if phase == 0:     # extended
        legs = [((520, 220), (690, 300)), ((480, 230), (640, 330)), ((250, 220), (80, 290)), ((280, 230), (120, 330))]
    else:              # gathered
        legs = [((520, 220), (420, 340)), ((490, 230), (380, 320)), ((250, 220), (360, 340)), ((280, 230), (400, 320))]
    for (a, b) in legs[1::2]:
        pen.poly(capsule(a[0], a[1], b[0], b[1], 17), BODY_D, w=5, amp=0.6)
    pen.ell(380, 190, 230, 64, rot=-3, fill=BODY, w=5)
    pen.poly([(300, 230), (520, 222), (480, 250), (330, 252)], BELLY, outline=None, amp=0.6)
    for (a, b) in legs[0::2]:
        pen.poly(capsule(a[0], a[1], b[0], b[1], 18), BODY, w=5, amp=0.6)
    spots(pen, rng, [(380, 180, 200, 44)], 60)
    pen.ell(600, 128, 20, 18, fill=BODY, w=4, amp=0.5)
    pen.ell(640, 160, 62, 50, fill=BODY, w=5)
    pen.ell(688, 182, 32, 22, fill=BELLY, w=4, amp=0.5)
    pen.poly([(700, 166), (718, 164), (712, 178)], (40, 28, 30), w=3, amp=0.2)
    pen.ell(660, 148, 11, 9, fill=AMBER, w=3, amp=0.3); pen.dot(664, 148, 5, (14, 12, 16))
    pen.line([(656, 160), (668, 186), (676, 202)], SPOT, 5, amp=0.3)
CH_RUN = [[make_sprite(760, 400, lambda p, ph=ph: cheetah_run(p, ph), seed=s) for s in (1, 2, 3)] for ph in (0, 1)]

def lion(pen):                               # roaring lion silhouette facing right, canvas 520x560
    col, mane = (124, 86, 92), (96, 64, 74)
    pen.ell(200, 400, 150, 110, fill=col, w=5)
    for x in (150, 300):
        pen.poly(capsule(x, 420, x + 6, 540, 26), col, w=5, amp=0.6)
    pts = []
    for i in range(28):
        a = 2 * math.pi * i / 28; r = 170 if i % 2 == 0 else 128
        pts.append((330 + r * math.cos(a), 230 + r * 0.92 * math.sin(a)))
    pen.poly(pts, mane, w=5, amp=1.5)
    pen.ell(350, 230, 90, 84, fill=col, w=5)
    pen.ell(400, 280, 46, 40, fill=(70, 30, 40), w=4, amp=0.5)                     # roaring mouth
    pen.poly([(388, 252), (398, 270), (406, 252)], (250, 244, 230), w=2, amp=0.2)
    pen.poly([(412, 300), (420, 284), (428, 300)], (250, 244, 230), w=2, amp=0.2)
    pen.line([(340, 196), (366, 204)], OUT, 6, amp=0.3); pen.line([(392, 196), (416, 190)], OUT, 6, amp=0.3)
LION = [make_sprite(520, 560, lion, seed=s) for s in (1, 2, 3)]

def housecat(pen):                           # curled sleepy house cat, canvas 320x220
    col, dk = (176, 170, 168), (128, 122, 124)
    pen.ell(160, 140, 130, 62, fill=col, w=5)
    pen.line([(40, 160), (90, 196), (200, 200), (260, 178)], OUT, 26, amp=0.6)
    pen.line([(40, 160), (90, 196), (200, 200), (260, 178)], col, 17, amp=0.6)
    for x in (110, 150, 190):
        pen.line([(x, 92), (x + 6, 120)], dk, 6, amp=0.3)
    pen.poly([(206, 80), (222, 40), (240, 84)], col, w=4, amp=0.4)
    pen.poly([(250, 86), (276, 50), (284, 98)], col, w=4, amp=0.4)
    pen.ell(248, 118, 50, 42, fill=col, w=5, amp=0.8)
    for ex in (232, 266):
        pen.line([(ex - 9, 114), (ex, 120), (ex + 9, 114)], OUT, 4, amp=0.2)
    pen.poly([(246, 132), (256, 132), (251, 138)], (220, 140, 150), w=2, amp=0.1)
HCAT = [make_sprite(320, 220, housecat, seed=s) for s in (1, 2, 3)]

def cub(pen, mouth='closed'):                # sitting cheetah cub with a fluffy grey mantle, canvas 240x280
    rng = random.Random(pen.seed * 23 + 1)
    pen.ell(120, 200, 70, 66, fill=(214, 190, 140), w=5)
    pen.poly(capsule(96, 210, 96, 270, 15), (214, 190, 140), w=4, amp=0.5)
    pen.poly(capsule(144, 210, 144, 270, 15), (214, 190, 140), w=4, amp=0.5)
    spots(pen, rng, [(120, 210, 50, 40)], 16, (3, 5))
    pen.ell(78, 62, 18, 16, fill=(214, 190, 140), w=4, amp=0.4); pen.ell(162, 62, 18, 16, fill=(214, 190, 140), w=4, amp=0.4)
    pen.ell(120, 108, 66, 58, fill=(214, 190, 140), w=5)
    fluff = [(120 + 70 * math.cos(a) * (1 if i % 2 else 0.82), 80 + 50 * math.sin(a) * (1 if i % 2 else 0.82))
             for i, a in enumerate([math.pi + k * math.pi / 14 for k in range(15)])]
    pen.poly(fluff + [(190, 96), (50, 96)], CUBGREY, w=4, amp=1.4)                  # grey mantle on top
    pen.ell(120, 134, 28, 20, fill=BELLY, w=3, amp=0.4)
    pen.poly([(112, 124), (128, 124), (120, 134)], (40, 28, 30), w=2, amp=0.1)
    for ex in (96, 144):
        pen.ell(ex, 104, 14, 14, fill=AMBER, w=3, amp=0.3)
        pen.dot(ex, 106, 7, (14, 12, 16)); pen.dot(ex + 4, 101, 3, (255, 255, 255))
        pen.line([(ex + (6 if ex < 120 else -6), 118), (ex + (12 if ex < 120 else -12), 138)], SPOT, 4, amp=0.2)
    if mouth == 'open':
        pen.ell(120, 152, 11, 10, fill=(70, 26, 34), w=3, amp=0.2)
    else:
        pen.line([(110, 146), (120, 150), (130, 146)], OUT, 3, amp=0.2)
CUB = {m: [make_sprite(240, 280, lambda p, m=m: cub(p, m), seed=s) for s in (1, 2, 3)] for m in ('closed', 'open')}

def bird(pen):                               # small roller-ish bird, canvas 160x140, facing left
    pen.poly([(120, 80), (156, 100), (150, 112), (112, 96)], (70, 110, 170), w=4, amp=0.4)   # tail
    pen.ell(84, 80, 46, 36, fill=(120, 170, 210), w=4)
    pen.ell(70, 92, 26, 18, fill=(200, 160, 200), outline=None, amp=0.4)           # lilac breast
    pen.ell(54, 52, 28, 26, fill=(150, 196, 150), w=4)
    pen.poly([(30, 50), (8, 58), (30, 62)], (50, 40, 36), w=3, amp=0.2)
    pen.dot(48, 46, 6, (14, 12, 16)); pen.dot(46, 44, 2, (255, 255, 255))
    pen.line([(80, 114), (76, 130)], OUT, 4, amp=0.2); pen.line([(96, 114), (98, 130)], OUT, 4, amp=0.2)
BIRD = [make_sprite(160, 140, bird, seed=s) for s in (1, 2, 3)]

def pocket(pen):                             # denim pocket snagged on a thorn, canvas 280x240
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], (78, 110, 160), w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
    pen.line([(40, 180), (140, 210), (240, 180)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ little drawn things
def note(img, x, y, s, alpha=1.0, flip=False):
    if s <= 0.05 or alpha <= 0.02: return
    lay = Image.new('RGBA', (int(120 * s) + 8, int(150 * s) + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    hx, hy = 34 * s + 4, 118 * s + 4
    d.ellipse([hx - 26 * s, hy - 19 * s, hx + 26 * s, hy + 19 * s], fill=NOTE + (255,), outline=OUT, width=max(2, int(6 * s)))
    d.line([(hx + 22 * s, hy - 4 * s), (hx + 22 * s, 12 * s + 4)], fill=OUT, width=max(3, int(9 * s)))
    d.line([(hx + 22 * s, 12 * s + 4), (hx + 66 * s, 44 * s + 4)], fill=OUT, width=max(3, int(11 * s)))
    d.line([(hx + 22 * s, 13 * s + 4), (hx + 62 * s, 42 * s + 4)], fill=NOTE + (255,), width=max(1, int(4 * s)))
    if flip: lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
    if alpha < 1:
        a = lay.getchannel('A').point(lambda v: int(v * alpha)); lay.putalpha(a)
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def waves(img, x, y, t, n=3, s=1.0, col=(255, 246, 214), alpha=1.0):        # purr waves "~~~"
    d = ImageDraw.Draw(img)
    for k in range(n):
        ph = (t * 1.4 + k / n) % 1.0
        r = (30 + 90 * ph) * s
        a = int(255 * alpha * (1 - ph))
        if a < 10: continue
        pts = [(x + r + 10 * math.sin(i * 0.9 + t * 8) * s, y - r * 0.6 + i * r * 0.12) for i in range(11)]
        d.line(pts, fill=col + (a,), width=max(2, int(7 * s)), joint='curve')

def rings(img, x, y, t, alpha=1.0):          # roar rings
    d = ImageDraw.Draw(img)
    for k in range(3):
        ph = (t * 1.6 + k / 3) % 1.0
        r = 60 + 300 * ph
        a = int(220 * alpha * (1 - ph))
        if a > 10:
            d.arc([x - r * 0.6, y - r, x + r * 0.6 + r * 0.6, y + r], -60, 60, fill=(255, 236, 200, a), width=10)

# ------------------------------------------------------------ the loop pose (hook scene)
CX, CY = 470, 790                 # cheetah centre on the mound top
MOUTH = (CX - 260 + 404, CY - 300 + 262)
BX, BY = 800, 712                 # bird on the acacia
CHIRPS = [-2.1, -0.25, starts[1] + 0.12]
def chirp_age(p):
    ages = [p - c for c in CHIRPS if -0.05 <= p - c <= 1.4]
    return ages

def hook_scene(p, frame, cubs=0.0):
    img = SAVANNA.copy()
    ages = chirp_age(p)
    open_ = any(-0.05 <= a <= 0.5 for a in ages)
    hop = max([math.sin(math.pi * seg(a, 0.15, 0.45)) for a in ages] + [0])
    paste(img, BIRD[boil(frame)], BX, BY - 26 * hop, 0.9, rot=10 * hop)
    for a in ages:
        if 0.15 < a < 0.95:
            u = ease_back(seg(a, 0.15, 0.35))
            ImageDraw.Draw(img).text((BX - 10, BY - 120), '!', font=font(FONT_CAP, max(8, int(80 * u))), fill=HL,
                                     anchor='mm', stroke_width=8, stroke_fill=OUT)
    # the Fuzz in a denim pocket snagged on the acacia trunk
    paste(img, FUZZ[boil(frame)], 905, 948 + 5 * math.sin(p * 5) - 10 * hop, 0.38)
    paste(img, POCKET[boil(frame)], 905, 1010, 0.5)
    if cubs > 0.02:
        for k, (x, y) in enumerate(((300, 1170), (650, 1180))):
            paste(img, CUB['closed'][boil(frame, off=k)], x, y - 10 * math.sin(p * 4 + k), 0.75, alpha=cubs)
    mood = 'open' if open_ else 'closed'
    paste(img, CH_SIT[mood][boil(frame)], CX, CY + 3 * math.sin(p * 2.2), 1.0, rot=2 * math.sin(p * 1.3))
    for a in ages:
        for j in range(2):
            b = a - j * 0.14
            if 0 <= b <= 1.3:
                x = MOUTH[0] + 50 + 120 * b + 18 * j
                y = MOUTH[1] - 40 - 230 * b + 16 * math.sin(b * 8 + j)
                note(img, x, y, 0.85 * ease_back(seg(b, 0, 0.25)) * (1 - 0.3 * j), 1 - seg(b, 0.95, 1.3), flip=bool(j))
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[6] - 0.12, DUR]
SD1 = B[1]

def s1(tl, frame, sd):        # HOOK: the cheetah opens up to roar... and chirps; the bird does a double take
    img = hook_scene(tl, frame)
    return camera(img, lerp(1.0, 1.07, ease(seg(tl, 0.6, sd))), 520, 900)

T_CH2 = starts[2] - B[1] + 1.15        # "But cheetahs belong to the purring cats" starts about here
def s2(tl, frame, sd):        # PURRING CATS: a lion booms; the cheetah and a house cat purr side by side
    img = PLAIN.copy()
    la = 1 - 0.55 * ease(seg(tl, T_CH2 - 0.2, T_CH2 + 0.3))
    lx = lerp(330, 220, ease(seg(tl, T_CH2 - 0.2, T_CH2 + 0.4)))
    paste(img, LION[boil(frame)], lx, 900, 1.0, alpha=la)
    rings(img, lx + 160, 860, tl, alpha=1 - ease(seg(tl, T_CH2 - 0.3, T_CH2 + 0.1)))
    cu = ease_back(seg(tl, T_CH2, T_CH2 + 0.35), 1.6)
    if cu > 0.02:
        paste(img, CH_SIT['purr'][boil(frame)], 730, 900, 0.82 * cu)
        paste(img, HCAT[boil(frame)], 900, 1150, 0.95 * cu)
        if tl > T_CH2 + 0.3:
            waves(img, 760, 820, tl, s=0.9)
            waves(img, 960, 1110, tl + 0.3, s=0.6)
    overlay(img, 'PURRING CATS', ease_back(seg(tl, T_CH2 + 0.1, T_CH2 + 0.4)))
    if tl < T_CH2:
        overlay(img, 'ROAR', ease_back(seg(tl, 0.1, 0.35)) * (1 - ease(seg(tl, T_CH2 - 0.35, T_CH2 - 0.05))))
    return img

def s3(tl, frame, sd):        # FASTEST... PURRS: a blur of speed, a skid, then a purr
    img = PLAIN.copy()
    run = seg(tl, 0.0, 1.6)
    d = ImageDraw.Draw(img)
    if tl < 1.9:
        x = lerp(-360, 560, ease_out(run))
        ph = (frame // 3) % 2 if run < 1 else 0
        for k in range(6):                                                    # speed lines
            yy = 820 + k * 38
            ln = 260 * (1 - run) + 60
            d.line([(x - 320 - ln - 30 * (k % 3), yy), (x - 320 - 30 * (k % 3), yy)], fill=(255, 246, 214), width=8)
        paste(img, CH_RUN[ph][boil(frame)], x, 900 + (8 * math.sin(tl * 30) if run < 1 else 0), 1.0)
        if run >= 0.85:                                                       # skid dust
            for k in range(5):
                u = seg(tl, 1.35 + k * 0.05, 1.9)
                if 0 < u < 1:
                    r = 30 + 60 * u
                    d.ellipse([x - 240 - k * 50 - r, 1080 - r * 0.6, x - 240 - k * 50 + r, 1080 + r * 0.6], fill=(236, 214, 170, int(200 * (1 - u))))
    else:
        u = ease_back(seg(tl, 1.9, 2.15), 1.5)
        paste(img, CH_SIT['purr'][boil(frame)], 560, 860 + 40 * (1 - u), 0.95)
        waves(img, 650, 760, tl, s=1.0)
    overlay(img, 'FASTEST', ease_back(seg(tl, 0.15, 0.45)) * (1 - ease(seg(tl, 1.8, 2.0))))
    overlay(img, '...PURRS', ease_back(seg(tl, 2.1, 2.4)))
    return img

CUBX = [690, 840, 970]
def s4(tl, frame, sd):        # CHIRP CHIRP: mom chirps; cubs pop up from the tall grass, chirp back and tumble over
    img = PLAIN.copy()
    mom_chirps = [0.35, 1.55, 2.6]
    ma = [tl - c for c in mom_chirps if -0.05 <= tl - c <= 1.3]
    open_ = any(a <= 0.45 for a in ma)
    paste(img, CH_SIT['open' if open_ else 'closed'][boil(frame)], 300, 880, 0.88)
    for a in ma:
        note(img, 400 + 110 * a, 760 - 200 * a, 0.75 * ease_back(seg(a, 0, 0.25)), 1 - seg(a, 0.9, 1.3))
    tmeet = starts[5] - B[3] - 0.6
    for k in range(3):
        up = ease_back(seg(tl, 0.95 + 0.35 * k, 1.3 + 0.35 * k), 1.6)
        go = ease(seg(tl, tmeet - 1.3 + 0.12 * k, tmeet + 0.12 * k))
        x = lerp(CUBX[k], 420 + 70 * k, go)
        y = lerp(1330, 1060, up) - 40 * abs(math.sin(go * math.pi * 3)) * (go < 1)
        ca = tl - (1.05 + 0.35 * k)
        cm = 'open' if 0 <= ca <= 0.4 or (0 <= tl - 2.9 - 0.2 * k <= 0.35) else 'closed'
        paste(img, CUB[cm][boil(frame, off=k)], x, y, 0.95, rot=8 * math.sin(go * math.pi * 3) * (go < 1))
        if 0 <= ca <= 1.0:
            note(img, x + 40, y - 150 - 120 * ca, 0.45 * ease_back(seg(ca, 0, 0.2)), 1 - seg(ca, 0.7, 1.0), flip=True)
    if go >= 1:
        for k in range(4):
            sparkle(img, 330 + k * 110, 640 + 40 * (k % 2), 22 * math.sin(math.pi * seg(tl, tmeet + 0.2 + k * 0.12, tmeet + 0.9 + k * 0.12)))
    img.alpha_composite(TALL)
    overlay(img, 'CHIRP CHIRP', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s5(tl, frame, sd):        # LOOK TWICE: back to the mound; cubs duck into the grass; the cheetah chirps into frame 0
    p = tl - sd
    cubs = 1 - ease(seg(tl, sd - 1.6, sd - 0.9))
    img = hook_scene(p, frame, cubs=cubs)
    overlay(img, 'LOOK TWICE', ease_back(seg(tl, 0.2, 0.5)) * (1 - ease(seg(tl, sd - 1.0, sd - 0.65))))
    return camera(img, lerp(1.22, 1.0, ease(seg(tl, 0.0, sd - 0.5))), 480, 1000)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

# ------------------------------------------------------------ sound
def chirp_sfx(n=2, f0=2300, f1=3500):
    import numpy as np, pf_audio as A
    out = []
    for k in range(n):
        m = int(0.085 * A.SR); t = np.arange(m) / A.SR
        f = f0 + (f1 - f0) * (t / t[-1]) ** 0.7
        x = np.sin(2 * np.pi * np.cumsum(f) / A.SR) * np.sin(np.pi * t / t[-1]) ** 1.5 * 0.22
        out.append(x); out.append(np.zeros(int(0.045 * A.SR)))
    return np.concatenate(out)

def purr_sfx(dur=1.6):
    import numpy as np, pf_audio as A
    m = int(dur * A.SR); t = np.arange(m) / A.SR
    x = A.lp(A.rng.normal(0, 1, m), 220) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * t)) ** 2
    return x * np.sin(np.pi * t / dur) * 0.9

def roar_sfx():
    import numpy as np, pf_audio as A
    return A.engine(1.0, f=48) * 1.2 + A.whoosh(1.0, False) * 0.6

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.4, 0.5), (A.wind(2.4), 0.0, 0.18, 0)]
    for c in CHIRPS:                                   # hook chirps (the -2.1/-0.25 ones land in s5 and wrap)
        sfx.append((chirp_sfx(), (c if c >= 0 else DUR + c), 0.55, -0.1))
    sfx += [(roar_sfx(), B[1] + 0.05, 0.45, -0.3), (A.pop(), B[1] + T_CH2, 0.4, 0.3), (purr_sfx(2.2), B[1] + T_CH2 + 0.3, 0.7, 0.3)]
    sfx += [(A.whoosh(1.0), B[2] + 0.0, 0.45, -0.4), (A.whoosh(0.6, False), B[2] + 1.35, 0.35, 0.2),
            (A.pop(), B[2] + 1.95, 0.4, 0), (purr_sfx(1.4), B[2] + 2.1, 0.75, 0)]
    for c in (0.35, 1.55, 2.6):
        sfx.append((chirp_sfx(), B[3] + c, 0.5, -0.3))
    for k in range(3):
        sfx += [(A.rustle(0.3), B[3] + 0.95 + 0.35 * k, 0.35, 0.4), (A.pop(), B[3] + 1.0 + 0.35 * k, 0.3, 0.4),
                (chirp_sfx(1, 3000, 4200), B[3] + 1.05 + 0.35 * k, 0.4, 0.5)]
    tmeet = starts[5] - B[3] - 0.6
    sfx += [(A.rustle(1.0), B[3] + tmeet - 1.2, 0.3, 0), (A.sparkles(), B[3] + tmeet + 0.2, 0.3, 0)]
    sfx += [(A.chime(1318.5), B[4] + 0.25, 0.25, 0), (A.rustle(0.5), B[4] + (B[5] - B[4]) - 1.5, 0.3, 0)]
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
