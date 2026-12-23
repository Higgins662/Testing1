"""Ep 78 Accidental Tree (made in chat Dec 23, 2026, for that evening): Ep 05 Accidental Forests rescripted as a template v2 loop.
Gray squirrels store acorns and fail to recover up to 74% of them, which helps oaks spread (Steele & Smallwood, Wilkes
University / University of Richmond; ScienceDaily, Nov 26, 1998; Smithsonian Science Education Center blog). Gray, fox and
other squirrels bite the embryo out of white oak acorns before storing them, which stops them sprouting (PMC3399138, citing
Steele et al. 2001). They scatter-hoard thousands of acorns, one at a time (National Wildlife Federation, 1999).
Guardrails: "up to" 3 in 4 (one urban study found far better recovery); "never get dug up", not "forgotten"; "some" acorns
are bitten; "suspect", since not every seedling is a squirrel's."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep78'
STYLE = 'jazz'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['PLANTED', 'TREE.', 'ACCIDENT.'], 1: ['THOUSANDS', 'ACORNS'],
                                                    2: ["DON'T", 'TREES.', 'BITE', 'SPROUTING'], 3: ['3', '4', 'NEVER'],
                                                    4: ['GROW', 'OAKS.'], 5: ['BABY', 'OAK', 'SUSPECT:']})
_c = CHUNKS[2]                                      # split the long third line into two captions at its full stop
_m = _c['vs'] + _c['vd'] * 0.375
CHUNKS[2:3] = [dict(_c, t1=_m, text="But they don't want trees.", vd=_m - _c['vs'], emph=["DON'T", 'TREES.']),
               dict(_c, t0=_m, text='They bite the sprouting part out of some.', vs=_m, vd=_c['vs'] + _c['vd'] - _m, emph=['BITE', 'SPROUTING'])]
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'OOPS! A TREE?!'
CORNER_FUZZ = 'shock'
SERIES = None

GRAY = (158, 152, 158)
GRAY_D = (116, 110, 122)
TAIL = (178, 172, 178)
TAIL_L = (214, 208, 212)
BELLY = (246, 238, 226)
NUT = (190, 118, 58)
NUT_L = (222, 158, 92)
CAP = (118, 78, 48)
CAP_D = (84, 54, 34)
LEAF = (104, 172, 78)
LEAF_D = (66, 122, 56)
SPROUT = (176, 220, 120)
BARK = (124, 84, 54)
SOIL = (112, 76, 52)
SOIL_D = (84, 56, 40)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(2, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

def leafpts(x, y, L, w, rot):
    """a lobed oak leaf with its stalk end at (x, y), pointing along rot (deg)"""
    a = math.radians(rot); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    side = []
    for i in range(29):
        u = i / 28
        hw = w * (math.sin(math.pi * min(1, u * 0.96 + 0.02)) ** 0.75) * (0.74 + 0.26 * math.cos(2 * math.pi * (3.5 * u - 0.1)))
        side.append((u, hw))
    top = [(x + ux * L * u + nx * h, y + uy * L * u + ny * h) for u, h in side]
    bot = [(x + ux * L * u - nx * h, y + uy * L * u - ny * h) for u, h in reversed(side)]
    return top + bot

# ------------------------------------------------------------ backgrounds
GY = 1020                                          # yard ground line
def _yard():
    img = bg_canvas([(0, (120, 184, 222)), (0.42, (206, 226, 224)), (0.55, (244, 226, 190)), (1, (150, 170, 96))],
                    glows=[(860, 250, 420, (255, 240, 190), 0.55)])
    def fn(pen):
        rng = random.Random(7)
        for x, h in ((-20, 560), (250, 640), (980, 600)):               # soft far trees in fall color
            pen.ell(x, h, 190, 200, fill=rng.choice([(226, 160, 90), (214, 130, 80), (232, 186, 104)]), outline=None, amp=6)
        pen.poly([(560, 560), (960, 560), (960, 900), (560, 900)], (238, 224, 204), w=6, amp=1)          # the house
        pen.poly([(520, 570), (760, 400), (1000, 570)], (176, 84, 70), w=6, amp=1)
        pen.poly([(700, 700), (820, 700), (820, 900), (700, 900)], (96, 130, 150), w=5, amp=0.8)
        pen.poly([(600, 640), (670, 640), (670, 720), (600, 720)], (180, 216, 232), w=5, amp=0.6)
        pen.poly([(850, 640), (920, 640), (920, 720), (850, 720)], (180, 216, 232), w=5, amp=0.6)
        pen.poly([(-20, 850), (1100, 850), (1100, 874), (-20, 874)], (250, 246, 238), w=4, amp=0.8)      # picket fence
        for k in range(15):
            x = -10 + k * 78
            pen.poly([(x, 800), (x + 22, 776), (x + 44, 800), (x + 44, 960), (x, 960)], (252, 248, 240), w=4, amp=0.7)
        pen.poly([(-40, 940), (300, 926), (700, 936), (1120, 924), (1120, 1960), (-40, 1960)], (136, 176, 84), w=6, amp=1.6)
        for _ in range(60):                                               # grass ticks
            x, y = rng.uniform(0, 1080), rng.uniform(970, 1880)
            pen.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(16, 30))], (96, 140, 62), 5, amp=0.4)
        for _ in range(46):                                               # fallen leaves
            x, y = rng.uniform(0, 1080), rng.uniform(980, 1880)
            pen.poly(leafpts(x, y, rng.uniform(34, 50), rng.uniform(9, 13), rng.uniform(0, 360)),
                     rng.choice([(226, 134, 60), (238, 178, 76), (186, 96, 54)]), w=3, amp=0.3)
        pen.ell(850, GY + 14, 120, 30, fill=SOIL, w=5, amp=1)             # the freshly dug patch
        for k in range(9):
            pen.ell(760 + k * 23, GY + 4 + 9 * math.sin(k * 2.3), 13, 9, fill=SOIL_D, w=3, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=img)
YARD = _yard()

def _cut(sy, seed):                                # cutaway: sky and grass on top, soil below the line sy
    img = bg_canvas([(0, (128, 190, 226)), (sy / 1920 * 0.95, (238, 226, 196)), (sy / 1920, SOIL), (1, (62, 42, 34))],
                    glows=[(200, 230, 380, (255, 240, 190), 0.4)])
    def fn(pen):
        rng = random.Random(seed)
        for x in (60, 1010):
            pen.ell(x, sy - 150, 170, 190, fill=(222, 156, 90), outline=None, amp=5)
        pen.poly([(-40, sy), (260, sy - 8), (620, sy + 4), (1120, sy - 6), (1120, sy + 46), (-40, sy + 46)], (126, 166, 78), w=6, amp=1.6)
        pen.poly([(-40, sy + 44), (1120, sy + 40), (1120, 1960), (-40, 1960)], SOIL, w=5, amp=1.2)
        for _ in range(60):
            x, y = rng.uniform(0, 1080), rng.uniform(sy + 80, 1900)
            pen.ell(x, y, rng.uniform(7, 20), rng.uniform(6, 13), rot=rng.uniform(0, 180), fill=rng.choice([SOIL_D, (138, 98, 70), (150, 112, 84)]),
                    outline=None, amp=0.5)
        for _ in range(26):
            x = rng.uniform(0, 1080)
            pen.line([(x, sy + 4), (x + rng.uniform(-8, 8), sy - rng.uniform(18, 34))], (96, 140, 62), 5, amp=0.4)
    return make_sprite(W, H, fn, seed=seed, base=img)
CUTA = _cut(640, 4)
CUTB = _cut(880, 5)
def _close():
    img = bg_canvas([(0, (126, 186, 206)), (0.5, (190, 206, 150)), (1, (126, 150, 84))], glows=[(620, 760, 560, (255, 244, 200), 0.6)])
    return downsample(img, W, H)
CLOSE = _close()

# ------------------------------------------------------------ the squirrel (canvas 640x640, facing right, feet at y = 610)
def squirrel(pose):
    def fn(pen):
        path = [(236, 566), (168, 548), (112, 500), (84, 430), (84, 350), (108, 274), (150, 208), (204, 162), (262, 146), (304, 166)]
        rad = [40, 58, 72, 80, 84, 84, 80, 70, 54, 36]
        pen.silhouette([ellpts(x, y, r, r) for (x, y), r in zip(path, rad)], TAIL, w=4, amp=2.4)
        for (x, y), r in list(zip(path, rad))[2:8]:
            pen.ell(x - r * 0.42, y - r * 0.1, r * 0.34, r * 0.6, rot=16, fill=TAIL_L, outline=None, amp=1.6)
        pen.poly([(346, 200), (352, 128), (396, 176)], GRAY, w=5, amp=0.6)                                 # far ear
        pen.silhouette([ellpts(338, 452, 104, 142, rot=14), ellpts(292, 520, 104, 88), ellpts(408, 268, 94, 82),
                        ellpts(478, 296, 50, 38)], GRAY, w=4, amp=0.8)
        pen.ell(390, 452, 52, 104, rot=8, fill=BELLY, outline=None, amp=0.6)
        pen.ell(478, 312, 36, 22, fill=BELLY, outline=None, amp=0.4)
        pen.line([(232, 470), (300, 440), (366, 486), (372, 548)], GRAY_D, 5, amp=0.6)                     # haunch
        pen.ell(368, 600, 84, 22, fill=GRAY, w=5, amp=0.5)                                                 # foot
        pen.poly([(388, 200), (402, 110), (452, 190)], GRAY, w=5, amp=0.6)                                 # near ear
        pen.poly([(402, 190), (408, 142), (436, 186)], (232, 176, 168), outline=None, amp=0.4)
        pen.ell(524, 284, 13, 10, fill=(70, 48, 52), w=3, amp=0.2)                                         # nose
        if pose == 'shock':
            pen.ell(436, 250, 33, 36, fill=(255, 255, 255), w=5, amp=0.3)
            pen.dot(446, 252, 12, OUT)
            pen.ell(494, 330, 15, 18, fill=(120, 40, 50), w=4, amp=0.3)
            pen.line([(406, 196), (448, 188)], OUT, 6, amp=0.4)
        else:
            pen.ell(436, 256, 19, 23, fill=OUT, outline=None, amp=0.2)
            pen.dot(442, 248, 7, (255, 255, 255))
            if pose == 'whistle':
                pen.ell(520, 314, 9, 9, fill=(120, 40, 50), w=3, amp=0.2)
            else:
                pen.line([(476, 322), (496, 328), (514, 316)], OUT, 4, amp=0.3)
        pen.ell(462, 300, 18, 11, fill=(238, 170, 160), outline=None, amp=0.3)
        if pose == 'pat':
            pen.silhouette([capsule(392, 410, 486, 520, 21), ellpts(494, 530, 25, 19)], GRAY, w=4, amp=0.5)
        elif pose == 'hold':
            pen.silhouette([capsule(384, 418, 470, 436, 21), ellpts(478, 436, 23, 20)], GRAY, w=4, amp=0.5)
        elif pose == 'shock':
            pen.silhouette([capsule(388, 414, 454, 372, 20), ellpts(462, 364, 23, 20)], GRAY, w=4, amp=0.5)
        else:
            pen.silhouette([capsule(384, 420, 430, 480, 20), ellpts(436, 488, 23, 19)], GRAY, w=4, amp=0.5)
    return [make_sprite(640, 640, fn, seed=s) for s in (1, 2, 3)]
SQ = {p: squirrel(p) for p in ('pat', 'hold', 'shock', 'whistle')}

def put_sq(img, frame, pose, x, foot_y, s=1.0, bob=0.0, rot=0.0, flip=False):
    """squirrel with its feet at (x, foot_y); x is the middle of its body"""
    sy = 1 - 0.05 * bob; sx = 1 + 0.05 * bob
    paste(img, SQ[pose][boil(frame)], x - 20 * s, foot_y - (610 - 320) * s * sy, s, rot=rot, flip=flip, sx=sx, sy=sy)

def bighead(open_):                                # canvas 760x980: close-up head, facing right
    def fn(pen):
        pen.poly([(190, 170), (190, 10), (316, 120)], GRAY, w=7, amp=1)
        shapes = [ellpts(290, 340, 240, 210), ellpts(500, 370, 140, 92), capsule(180, 520, -60, 760, 200)]
        if open_:
            shapes.append(ellpts(470, 500, 118, 50, rot=16))
        pen.silhouette(shapes, GRAY, w=6, amp=1)
        if open_:
            pen.poly([(420, 440), (640, 428), (600, 500), (470, 512)], (130, 40, 54), w=5, amp=0.6)
            pen.ell(510, 494, 60, 18, fill=(236, 120, 130), outline=None, amp=0.4)
        pen.ell(500, 416, 118, 38, fill=BELLY, outline=None, amp=0.6)
        th = 66 if open_ else 26
        for k in (0, 1):                                                                                  # buck teeth
            pen.poly([(574 + k * 30, 430), (602 + k * 30, 428), (602 + k * 30, 430 + th), (574 + k * 30, 432 + th)], (255, 252, 236), w=5, amp=0.3)
        if not open_:
            pen.line([(440, 446), (520, 462), (620, 440)], OUT, 6, amp=0.5)
        pen.poly([(270, 160), (300, -4), (404, 150)], GRAY, w=7, amp=1)
        pen.poly([(300, 148), (312, 56), (370, 144)], (232, 176, 168), outline=None, amp=0.5)
        pen.ell(634, 340, 30, 23, fill=(70, 48, 52), w=5, amp=0.3)
        pen.ell(390, 290, 44, 52, fill=OUT, outline=None, amp=0.4)
        pen.dot(406, 270, 17, (255, 255, 255)); pen.dot(380, 312, 8, (255, 255, 255))
        pen.line([(338, 222), (400, 212), (446, 236)], OUT, 9, amp=0.6)                                    # a determined brow
        pen.ell(420, 392, 46, 25, fill=(238, 170, 160), outline=None, amp=0.4)
    return [make_sprite(760, 980, fn, seed=s) for s in (1, 2, 3)]
HEAD_O, HEAD_C = bighead(True), bighead(False)

# ------------------------------------------------------------ acorn, sapling, oak
def acorn(pen):                                    # canvas 200x260, cap up, tip down
    pen.poly([(34, 104), (40, 170), (72, 222), (100, 246), (128, 222), (160, 170), (166, 104)], NUT, w=6, amp=0.8)
    pen.ell(70, 156, 14, 42, rot=8, fill=NUT_L, outline=None, amp=0.5)
    pen.poly([(20, 106), (30, 60), (70, 34), (130, 34), (170, 60), (180, 106), (140, 118), (100, 122), (60, 118)], CAP, w=6, amp=0.8)
    for k in range(4):
        pen.line([(46 + k * 32, 54), (38 + k * 38, 106)], CAP_D, 4, amp=0.4)
    pen.line([(34, 80), (100, 90), (166, 80)], CAP_D, 4, amp=0.4)
    pen.line([(100, 34), (108, 8)], CAP_D, 11, amp=0.3)
ACORN = [make_sprite(200, 260, acorn, seed=s) for s in (1, 2, 3)]

class ScPen:                                       # draws an existing art function k times larger, with crisp lines
    def __init__(self, pen, k): self.p, self.k = pen, k
    def poly(self, pts, fill=None, outline=OUT, w=4, amp=1.2, closed=True):
        return self.p.poly([(x * self.k, y * self.k) for x, y in pts], fill, outline, w * self.k * 0.62, amp * 1.4, closed)
    def line(self, pts, color=OUT, w=4, amp=1.0): return self.poly(pts, None, color, w * 1.3, amp, closed=False)
    def ell(self, cx, cy, rx, ry, rot=0, fill=None, outline=OUT, w=4, amp=1.2): return self.poly(ellpts(cx, cy, rx, ry, rot), fill, outline, w, amp)
ACORN_BIG = [make_sprite(460, 598, lambda pen: acorn(ScPen(pen, 2.3)), seed=s) for s in (1, 2, 3)]

def sapling(pen):                                  # canvas 360x480, base at (180, 470)
    pen.line([(180, 474), (176, 380), (186, 280), (180, 190)], OUT, 21, amp=0.6)
    pen.line([(180, 474), (176, 380), (186, 280), (180, 190)], BARK, 12, amp=0.6)
    for x, y, L, w, r in ((178, 380, 118, 30, -28), (178, 366, 118, 30, 206), (184, 290, 136, 34, -44), (184, 280, 136, 34, 224), (180, 200, 158, 40, -90)):
        pen.poly(leafpts(x, y, L, w, r), LEAF, w=5, amp=0.5)
        a = math.radians(r)
        pen.line([(x, y), (x + L * 0.78 * math.cos(a), y + L * 0.78 * math.sin(a))], LEAF_D, 4, amp=0.4)
SAP = [make_sprite(360, 480, sapling, seed=s) for s in (1, 2, 3)]

def oak(pen):                                      # canvas 900x860, base at (450, 850)
    pen.poly([(396, 856), (416, 700), (400, 560), (300, 470), (330, 450), (440, 520), (450, 400), (480, 400), (484, 520), (580, 440), (606, 466), (506, 570), (494, 700), (516, 856)],
             BARK, w=7, amp=1.2)
    cl = [(450, 210, 190), (270, 290, 160), (630, 290, 160), (170, 400, 120), (730, 400, 120), (350, 400, 130), (560, 400, 130)]
    pen.silhouette([ellpts(x, y, r, r * 0.86) for x, y, r in cl], LEAF, w=5, amp=3.2)
    rng = random.Random(3)
    for _ in range(34):
        x, y, r = rng.choice(cl)
        a, q = rng.uniform(0, 6.28), rng.uniform(0, 0.75)
        px, py = x + r * q * math.cos(a), y + r * 0.8 * q * math.sin(a)
        pen.line(ellpts(px, py, 34, 22, a0=200, a1=340, n=8), LEAF_D, 5, amp=0.6)
    for _ in range(12):
        x, y, r = rng.choice(cl)
        px, py = x + rng.uniform(-0.6, 0.6) * r, y + rng.uniform(-0.4, 0.6) * r
        pen.ell(px, py + 7, 10, 14, fill=NUT_L, w=3, amp=0.3); pen.ell(px, py - 5, 13, 7, fill=CAP, w=3, amp=0.3)
OAK = [make_sprite(900, 860, oak, seed=s) for s in (1, 2, 3)]

FUZZ_W = fuzz_sprites('shock')

def draw_line(d, pts, col, w):
    d.line(pts, fill=OUT, width=w + 8, joint='curve')
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2 - 4, y - w / 2 - 4, x + w / 2 + 4, y + w / 2 + 4], fill=OUT)
    d.line(pts, fill=col, width=w, joint='curve')
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)

LEAFSPR = [make_sprite(90, 60, lambda pen, c=c: pen.poly(leafpts(8, 30, 74, 19, 0), c, w=4, amp=0.3), seed=i) for i, c in
           enumerate([(226, 134, 60), (238, 178, 76), (186, 96, 54)])]
def falling(img, tau, n=7):
    rng = random.Random(9)
    for i in range(n):
        x0, ph, sp = rng.uniform(40, 1040), rng.random(), rng.uniform(0.11, 0.19)
        u = frac(tau * sp + ph)
        paste(img, LEAFSPR[i % 3], x0 + 60 * math.sin(tau * 1.6 + i), lerp(430, 1120, u), 0.8,
              rot=60 * math.sin(tau * 1.9 + i * 2), alpha=min(1, u * 8) * (1 - seg(u, 0.88, 1)))

# ------------------------------------------------------------ the yard (frame one and the loop seam)
CAUGHT = -0.75                                     # the squirrel notices the tree this long before frame one
SQX, SAPX = 492, 850

def yard_scene(img, frame, tau):
    falling(img, tau)
    k = tau - CAUGHT                               # time since it got caught
    spring = 0.0 if k < 0 else 0.22 * math.exp(-k * 2.4) * math.cos(k * 15)
    sway = 3.5 * math.sin(tau * 2.6)
    s = 0.92
    paste(img, SAP[boil(frame)], SAPX + 2 * sway, GY + 22 - 235 * s * (1 + spring), s, rot=-sway, sx=1 - spring * 0.5, sy=1 + spring)
    if k < 0:
        put_sq(img, frame, 'whistle', SQX, GY + 60, 0.92, bob=math.sin(tau * 7), rot=2 * math.sin(tau * 3.5))
        for j in range(2):                         # whistled notes
            u = frac(tau * 0.8 + j * 0.5)
            ImageDraw.Draw(img).text((SQX + 205 + 60 * u + 12 * math.sin(u * 8), GY - 250 - 150 * u), '\u266a', font=NOTE,
                                     fill=(255, 255, 255, int(255 * (1 - u))), anchor='mm', stroke_width=5, stroke_fill=OUT + (int(255 * (1 - u)),))
    else:
        jump = 70 * max(0, math.sin(math.pi * seg(k, 0, 0.34)))
        put_sq(img, frame, 'shock', SQX, GY + 60 - jump, 0.92, bob=0.8 * math.sin(tau * 9), rot=1.6 * math.sin(tau * 22) * math.exp(-max(0, k) * 0.6))
        d = ImageDraw.Draw(img)
        for a in (-62, -40, -18):                  # surprise ticks above its head
            r0, r1 = 150 + 6 * math.sin(tau * 12), 194 + 6 * math.sin(tau * 12)
            cx, cy = SQX + 70, GY - 250 - jump
            p, q = (cx + r0 * math.cos(math.radians(a)), cy + r0 * math.sin(math.radians(a))), (cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)))
            d.line([p, q], fill=OUT, width=18); d.line([p, q], fill=HL, width=10)

try:
    NOTE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 74)
except Exception:
    NOTE = font(FONT_CAP, 70)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 6)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the squirrel gapes at the baby oak that just came up where it was digging
    img = YARD.copy()
    yard_scene(img, frame, tl)
    return camera(img, lerp(1.0, 1.07, ease(seg(tl, 0.2, sd))), 0, 860)      # left edge stays put, clear of the corner Fuzz

_r = random.Random(21)
SPOTS = []
for row, y in enumerate((760, 880, 1000, 1110)):
    for c in range(8):
        SPOTS.append((90 + c * 128 + (64 if row % 2 else 0) - 20 + _r.uniform(-16, 16), y + _r.uniform(-16, 16), _r.uniform(-50, 50)))
ORDER = sorted(range(len(SPOTS)), key=lambda i: SPOTS[i][0] + _r.uniform(-260, 260))

def s2(tl, frame, sd):        # THOUSANDS: it races along the lawn; acorns rain into the soil until it's packed
    img = CUTA.copy()
    run = seg(tl, 0.0, sd)
    x = lerp(120, 940, run)
    for n, i in enumerate(ORDER):
        t0 = 0.05 + (n / len(ORDER)) * (sd - 0.75)
        u = ease_in(seg(tl, t0, t0 + 0.24))
        if tl < t0: continue
        px, py, r = SPOTS[i]
        sq = 0.18 * math.sin(math.pi * seg(tl, t0 + 0.24, t0 + 0.42))
        paste(img, ACORN[boil(frame, off=i)], px, lerp(660, py, u), 0.40, rot=r * u, sx=1 + sq, sy=1 - sq)
    hop = abs(math.sin(tl * 11))
    put_sq(img, frame, 'pat', x, 654 - 34 * hop, 0.52, bob=1 - 2 * hop, rot=-6 * math.cos(tl * 11))
    d = ImageDraw.Draw(img)
    for j in range(5):                             # dirt kicked up behind it
        u = frac(tl * 3 + j * 0.2)
        q = 11 * (1 - u)
        px, py = x - 60 - 90 * u - j * 6, 640 - 70 * math.sin(math.pi * u) * (0.6 + 0.12 * j)
        d.ellipse([px - q, py - q, px + q, py + q], fill=SOIL, outline=OUT, width=3)
    overlay(img, 'THOUSANDS!', ease_back(seg(tl, 0.15, 0.45)))
    return img

BITE = starts[2] + durs[2] * 0.52 - B[2]           # lands on the word "bite"
def s3(tl, frame, sd):        # NO TREES!: a close-up acorn starts to sprout; the squirrel leans in and bites the sprout out
    img = CLOSE.copy()
    ax, ay = 760, 850
    kick = 26 * math.exp(-max(0, tl - BITE) * 7) if tl > BITE else 0
    paste(img, ACORN_BIG[boil(frame)], ax + kick, ay + 6 * math.sin(tl * 3), 0.92, rot=-90 + 3 * math.sin(tl * 3))
    tx, ty = ax - 262, ay + 6 * math.sin(tl * 3)
    d = ImageDraw.Draw(img)
    g = ease(seg(tl, 0.05, BITE - 0.25))
    def sprout(ox, oy, g, r=0.0):
        n = 12; L = 175 * g
        pts = []
        for i in range(n):
            u = i / (n - 1)
            a = math.radians(180 + r - 40 * u * u)
            pts.append((ox + L * u * math.cos(a) , oy + L * u * math.sin(a) + 8 * math.sin(u * 5 + tl * 5) * g))
        draw_line(d, pts, SPROUT, 22)
        ex, ey = pts[-1]
        if g > 0.45:
            for rr in (100, 190):
                lp = leafpts(ex, ey, 76 * g, 19 * g, rr + r + 8 * math.sin(tl * 5))
                d.polygon(lp, fill=LEAF); d.line(lp + [lp[0]], fill=OUT, width=6, joint='curve')
    if tl < BITE:
        sprout(tx + 14, ty, g)
    else:                                          # a neat bite mark where the sprout was
        for k, (dx, dy, r) in enumerate(((6, -30, 26), (-4, 4, 28), (6, 36, 24))):
            d.ellipse([tx + kick + dx - r + 16, ty + dy - r, tx + kick + dx + r + 16, ty + dy + r], fill=(250, 226, 170), outline=OUT, width=5)
    lean = ease_back(seg(tl, BITE - 0.42, BITE - 0.02), 1.0)
    back = ease(seg(tl, BITE + 0.12, BITE + 0.5))
    hx = lerp(-60, 165, lean) - 70 * back
    chew = tl > BITE
    spr = (HEAD_C if (chew and frac((tl - BITE) * 4.5) < 0.6) else HEAD_O)
    paste(img, spr[boil(frame)], hx, 912 + (8 * math.sin((tl - BITE) * 28) if chew else 10 * math.sin(tl * 4)), 0.98, rot=-3 * lean + 3 * back)
    if chew:
        rng = random.Random(5)
        for i in range(12):                        # crumbs fly
            u = seg(tl, BITE, BITE + 0.75)
            if u >= 1: break
            a, v = rng.uniform(-150, -20), rng.uniform(180, 420)
            px, py = tx - 20 + v * u * math.cos(math.radians(a)), ty + v * u * math.sin(math.radians(a)) + 420 * u * u
            q = 13 * (1 - 0.6 * u)
            d.ellipse([px - q, py - q, px + q, py + q], fill=(SPROUT, (250, 226, 170), LEAF)[i % 3], outline=OUT, width=3)
        tag(img, 700, 1120, 'CHOMP!', col=HL, s=1.15 * ease_back(seg(tl, BITE, BITE + 0.22)))
    overlay(img, 'NO TREES!', ease_back(seg(tl, 0.05, 0.35)))
    return shake(img, 14 * math.exp(-max(0, tl - BITE) * 9) if chew else 0, frame)

X4 = (180, 420, 660, 900)
def s4(tl, frame, sd):        # UP TO 3 IN 4: four buried acorns; one gets dug up, three stay behind with question marks
    img = CUTA.copy()
    d = ImageDraw.Draw(img)
    up = ease(seg(tl, 0.55, 0.95))
    hole = seg(tl, 0.15, 0.55)
    if hole > 0:
        d.rounded_rectangle([X4[0] - 62, 662, X4[0] + 62, 662 + 300 * hole], 50, fill=(58, 38, 30), outline=OUT, width=6)
    for k in (1, 2, 3):
        hop = 14 * math.sin(math.pi * seg(tl, 0.95 + k * 0.16, 1.2 + k * 0.16))
        paste(img, ACORN[boil(frame, off=k)], X4[k], 900 - hop, 0.82, rot=(-8, 6, -4)[k - 1])
        q = ease_back(seg(tl, 0.95 + k * 0.16, 1.2 + k * 0.16))
        if q > 0.02:
            d.text((X4[k], 1075 + 6 * math.sin(tl * 6 + k)), '?', font=font(FONT_CAP, int(120 * q)), fill=HL, anchor='mm', stroke_width=9, stroke_fill=OUT)
    dig = tl < 0.55
    bob = math.sin(tl * 30) if dig else 0.6 * math.sin(tl * 8)
    sx = X4[0] + (0 if dig else 30)
    put_sq(img, frame, 'pat' if dig else 'hold', sx + 30, 654, 0.52, bob=bob, rot=3 * bob if dig else 0)
    ax, ay = lerp(X4[0], sx + 118, up), lerp(900, 556, up)
    if tl < 0.95 or True:
        paste(img, ACORN[boil(frame)], ax, ay, lerp(0.82, 0.36, up), rot=20 * up)
    if dig:
        for j in range(6):
            u = frac(tl * 4 + j / 6)
            px, py = X4[0] + 30 + (j - 2.5) * 34 * u, 650 - 120 * math.sin(math.pi * u); q = 12 * (1 - 0.5 * u)
            d.ellipse([px - q, py - q, px + q, py + q], fill=SOIL, outline=OUT, width=3)
    overlay(img, 'UP TO 3 IN 4!', ease_back(seg(tl, 0.05, 0.35)))
    return img

def s5(tl, frame, sd):        # HELLO, OAK!: time-lapse; roots, a stem, then a full oak
    img = CUTB.copy()
    d = ImageDraw.Draw(img)
    ax, ay, sy = 540, 1050, 884
    root = ease(seg(tl, 0.0, 0.7))
    for a, L in ((90, 110), (128, 170), (52, 170), (156, 230), (24, 230)):
        L = L * root * (1 + 0.35 * seg(tl, 0.8, 1.6))
        if L > 8:
            pts = [(ax + L * u / 6 * math.cos(math.radians(a)) + 7 * math.sin(u * 1.7 + a), ay + 24 + L * u / 6 * math.sin(math.radians(a)) * 0.62) for u in range(7)]
            draw_line(d, pts, (206, 170, 128), 9)
    stem = ease(seg(tl, 0.15, 0.6))
    if stem > 0.02:
        draw_line(d, [(ax, ay - 30), (ax + 5, lerp(ay - 30, sy - 10, stem))], SPROUT if tl < 0.8 else BARK, int(lerp(12, 30, seg(tl, 0.7, 1.4))))
    paste(img, ACORN[boil(frame)], ax, ay, 0.62, alpha=1 - 0.7 * seg(tl, 0.9, 1.5))
    sap = ease_back(seg(tl, 0.45, 0.8)) * (1 - ease(seg(tl, 0.85, 1.05)))
    if sap > 0.02:
        paste(img, SAP[boil(frame)], ax, sy - 235 * 0.6 * sap, 0.6 * sap)
    big = ease_back(seg(tl, 0.85, 1.45), 1.4)
    if big > 0.02:
        s = 0.70 * big
        paste(img, OAK[boil(frame)], ax, sy + 6 - 420 * s, s, rot=1.2 * math.sin(tl * 5))
        for j in range(4):
            sparkle(img, ax - 270 + j * 180, 420 + 60 * math.sin(j * 2), 28 * math.sin(math.pi * seg(tl, 1.2 + j * 0.1, 1.9 + j * 0.1)))
    overlay(img, 'HELLO, OAK!', ease_back(seg(tl, 0.8, 1.1)), y=250)
    return img

def s_last(tl, frame, sd):    # MEET YOUR SUSPECT: it whistles beside the baby oak, the Fuzz pops up over the fence, it gets caught: frame one
    img = YARD.copy()
    f = ease_back(seg(tl, 0.35, 0.7)) * (1 - ease(seg(tl, sd - 0.62, sd - 0.25)))
    if f > 0.01:                                   # behind the fence: draw the Fuzz, then put the fence and lawn back over it
        paste(img, FUZZ_W[boil(frame)], 96, lerp(960, 742, f) - 8 * abs(math.sin(tl * 8)), 0.62)
        img.paste(YARD.crop((0, 776, 420, 1100)), (0, 776))
    yard_scene(img, frame, tl - sd)
    t = ease_back(seg(tl, starts[5] + durs[5] * 0.62 - B[5], starts[5] + durs[5] * 0.62 - B[5] + 0.25)) * (1 - seg(tl, sd - 0.16, sd - 0.03))
    tag(img, SQX + 60, 520, 'SUSPECT #1', col=HL, s=1.2 * t)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.pop(), 0.05, 0.28, 0.3), (A.boing(), 0.12, 0.2, 0.2)]
    for k in range(9):
        sfx.append((A.pop(), B[1] + 0.12 + k * 0.24, 0.17, -0.5 + k * 0.12))
    sfx += [(A.rustle(), B[1] + 0.05, 0.28, -0.2), (A.rustle(), B[1] + 1.2, 0.25, 0.3)]
    sfx += [(A.whoosh(0.4), B[2] + BITE - 0.4, 0.28, -0.3), (A.stamp(), B[2] + BITE, 0.38, 0), (A.tick(700, 0.06, 0.4), B[2] + BITE + 0.3, 0.2, -0.2),
            (A.tick(700, 0.06, 0.4), B[2] + BITE + 0.52, 0.2, -0.2)]
    sfx += [(A.rustle(), B[3] + 0.1, 0.3, -0.4), (A.pop(), B[3] + 0.75, 0.3, -0.4)]
    sfx += [(A.boing(), B[3] + 0.95 + k * 0.16, 0.14, -0.2 + k * 0.25) for k in (1, 2, 3)]
    sfx += [(A.whoosh(0.7), B[4] + 0.2, 0.28, 0), (A.sparkles(), B[4] + 1.1, 0.3, 0), (A.chime(), B[4] + 1.0, 0.25, 0.1)]
    sfx += [(A.whistle(), B[5] + 0.1, 0.10, -0.2), (A.pop(), B[5] + 0.4, 0.25, -0.5), (A.boing(), DUR + CAUGHT, 0.25, 0)]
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
