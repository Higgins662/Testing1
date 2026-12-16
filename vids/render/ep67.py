"""Ep 67 Baked Guests (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 10: the first known gingerbread
men were made to look like real people. Elizabeth I kept a royal gingerbread maker, and the story goes her important
guests were served gingerbread versions of themselves. Old gingerbread was often bread crumbs and honey, not dough.
Sources: National Geographic (Dec 24 2015), TIME (Dec 22 2016, historian Carole Levin), Royal Museums Greenwich
(Weir & Clarke, A Tudor Christmas), English Heritage (press release Jun 1 2022: "it is even said"; "5 things")."""
import sys, math, random
from PIL import Image, ImageDraw, ImageChops
from pf import *

NAME = 'ep67'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['GINGERBREAD', 'REAL', 'PEOPLE.'], 1: ['ROYAL', 'GINGERBREAD', 'MAKER.'],
                                                    2: ['GUESTS', 'THEMSELVES.'], 3: ['BUT', 'BREAD', 'CRUMBS,', 'HONEY.'],
                                                    4: ['NO', 'GINGER'], 5: ['IMPRESS'], 6: ['YOUR', 'OWN', 'HEAD.']})
def split_chunk(chunks, i, head, frac):  # long lines: two short captions, so they never cover the art
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 3, "But this wasn't cookie dough.", .36)
CHUNKS = split_chunk(CHUNKS, 4, 'Old gingerbread was often bread crumbs,', .6)
CHUNKS = split_chunk(CHUNKS, 2, 'And the story goes, her important guests', .42)
CHUNKS = split_chunk(CHUNKS, 0, 'The first known gingerbread men looked like real people.', .77)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'COOKIE OF YOU?!'
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 10, 12)

SKIN = [(236, 190, 156), (166, 112, 80), (244, 206, 176)]
GB, GB_D = (196, 122, 62), (150, 86, 40)
ICE, RUFF = (255, 250, 240), (250, 248, 242)
RED, GOLD = (200, 52, 58), (255, 206, 90)

def overlay(img, text, u, y=300, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ the guests (invented people) and their cookies
def ruff(pen, cx, cy, rx, ry, fill, w=4, n=13):
    for i in range(n):
        a = 2 * math.pi * i / n
        pen.ell(cx + rx * .78 * math.cos(a), cy + ry * .74 * math.sin(a), rx * .27, ry * .36, fill=fill, w=w, amp=0.3)
    pen.ell(cx, cy, rx * .76, ry * .7, fill=fill, outline=None)

def hat(pen, cx, y, c, band, feather, w=5):
    pen.poly([(cx - 66, y), (cx - 58, y - 72), (cx - 10, y - 92), (cx + 52, y - 76), (cx + 64, y)], c, w=w, amp=0.6)
    pen.ell(cx, y + 2, 108, 20, fill=c, w=w, amp=0.5)
    pen.poly([(cx - 64, y - 8), (cx + 62, y - 8), (cx + 60, y - 28), (cx - 62, y - 28)], band, w=3, amp=0.2)
    pen.poly([(cx + 44, y - 20), (cx + 74, y - 80), (cx + 124, y - 116), (cx + 150, y - 104), (cx + 128, y - 56), (cx + 84, y - 24)], feather, w=w, amp=0.6)
    pen.line([(cx + 48, y - 20), (cx + 90, y - 66), (cx + 136, y - 100)], OUT, 3, amp=0.3)

def guest(pen, kind, mood='smile'):
    """Bust of an invented banquet guest, canvas 440x600, face centre (220, 250)."""
    sk = SKIN[kind]; cx, cy = 220, 250
    body, trim = [((62, 96, 150), GOLD), ((46, 120, 92), (240, 220, 170)), ((122, 70, 140), (244, 190, 90))][kind]
    pen.poly([(60, 600), (70, 470), (130, 410), (310, 410), (370, 470), (380, 600)], body, w=7, amp=0.8)
    for x in (112, 328): pen.ell(x, 462, 50, 62, rot=0, fill=body, w=6, amp=0.6)
    for x in (95, 112, 129): pen.line([(x, 410), (x - 4, 516)], trim, 6, amp=0.4); pen.line([(440 - x, 410), (444 - x, 516)], trim, 6, amp=0.4)
    for y in (470, 510, 550): pen.ell(220, y, 11, 11, fill=trim, w=4, amp=0.2)
    if kind == 1:                                                                # dark braids pinned up
        for x in (136, 304): pen.ell(x, 250, 36, 74, fill=(62, 38, 34), w=6, amp=0.8)
        pen.ell(220, 160, 108, 74, fill=(62, 38, 34), w=6, amp=0.8)
    ruff(pen, cx, 392, 152, 48, RUFF, w=5)
    pen.ell(cx, cy, 92, 110, fill=sk, w=6, amp=0.6)
    if kind != 1:
        for x in (128, 312): pen.ell(x, 258, 15, 24, fill=sk, w=5, amp=0.3)
    if kind == 1:
        pen.poly([(134, 214), (150, 160), (220, 136), (290, 160), (306, 214), (262, 186), (220, 180), (178, 186)], (62, 38, 34), w=5, amp=0.5)
        for k in range(7): pen.ell(142 + k * 26, 172 - 26 * math.sin(k / 6 * math.pi), 10, 10, fill=RUFF, w=3, amp=0.1)
    eyes = [(184, 246), (256, 246)]
    for x, y in eyes:
        if mood == 'blink': pen.line([(x - 15, y), (x, y + 6), (x + 15, y)], OUT, 6, amp=0.1)
        else:
            r = 24 if mood == 'wow' else 18
            pen.ell(x, y, r, r + 2, fill=(255, 255, 255), w=4, amp=0.2); pen.dot(x + 4, y + 2, r * .5, (26, 20, 28)); pen.dot(x + 7, y - 3, 4, (255, 255, 255))
    by = 208 if mood == 'wow' else 218
    for s in (-1, 1): pen.line([(220 + s * 20, by + 4), (220 + s * 38, by - 5), (220 + s * 58, by + 2)], (62, 38, 34) if kind < 2 else (120, 110, 104), 8, amp=0.2)
    pen.line([(218, 258), (208, 286), (224, 290)], OUT, 5, amp=0.2)
    if mood == 'wow': pen.ell(220, 322, 22, 24, fill=(92, 34, 44), w=5, amp=0.3)
    else: pen.line([(190, 314), (220, 328), (250, 314)], OUT, 6, amp=0.2)
    if kind == 0:
        hc = (96, 58, 40)
        if mood != 'wow': pen.poly([(168, 300), (218, 292), (270, 300), (292, 290), (262, 316), (220, 306), (180, 316), (148, 290)], hc, w=4, amp=0.4)
        else: pen.poly([(156, 292), (218, 284), (284, 292), (262, 302), (220, 296), (178, 302)], hc, w=4, amp=0.4)
        pen.poly([(190, 344), (220, 352), (250, 344), (236, 388), (220, 416), (204, 388)], hc, w=5, amp=0.5)
        hat(pen, cx, 168, (48, 58, 84), RED, (250, 240, 220))
    if kind == 2:
        m = (206, 196, 186)
        yy = 300 if mood != 'wow' else 290
        for s in (-1, 1): pen.poly([(220, yy - 8), (220 + s * 50, yy - 10), (220 + s * 92, yy + 10), (220 + s * 122, yy - 24), (220 + s * 116, yy + 22), (220 + s * 70, yy + 30), (220, yy + 10)], m, w=5, amp=0.5)
        pen.line([(196, 158), (206, 150)], (255, 255, 255), 8, amp=0.2)

def cookie(pen, kind, wave=0.0, blink=False):
    """Gingerbread twin of guest `kind`, icing only. Canvas 440x620, head centre (220, 190)."""
    arm = -46 * wave
    shapes = [ellpts(220, 190, 104, 106), capsule(220, 320, 220, 420, 86), capsule(200, 330, 66, 330 + arm, 40),
              capsule(240, 330, 374, 330 - 46 * (1 - abs(wave)) * .4, 40), capsule(190, 440, 140, 560, 45), capsule(250, 440, 300, 560, 45)]
    if kind == 0: shapes += [[(140, 122), (154, 34), (206, 14), (270, 32), (300, 122)], ellpts(220, 112, 122, 26), [(266, 96), (296, 34), (352, 4), (376, 22), (348, 72), (306, 104)], [(182, 268), (258, 268), (220, 330)]]
    if kind == 1: shapes += [ellpts(130, 190, 38, 70), ellpts(310, 190, 38, 70), ellpts(220, 96, 104, 66)]
    if kind == 2: shapes += [[(220, 214), (330, 224), (354, 190), (350, 250), (280, 262), (160, 262), (90, 250), (86, 190), (110, 224)]]
    pen.silhouette(shapes, GB, w=6, amp=0.6)
    for x, y in ((150, 470), (284, 400), (262, 470), (170, 390), (300, 548), (148, 548)): pen.dot(x, y, 5, GB_D)
    L = lambda pts, w=8: pen.line(pts, ICE, w, amp=0.6)
    for x in (184, 256):
        if blink: L([(x - 14, 178), (x, 184), (x + 14, 178)], 7)
        else: pen.ell(x, 178, 15, 17, fill=ICE, outline=GB_D, w=3, amp=0.2); pen.dot(x + 3, 180, 7, (60, 30, 24))
    L([(186, 228), (220, 244), (254, 228)], 8) if kind != 2 else None
    L([(150, 152), (172, 142), (200, 150)], 7); L([(240, 150), (268, 142), (290, 152)], 7)
    L([(110 + k * 18.4, 298 + (13 if k % 2 else -13)) for k in range(13)], 11)                  # icing ruff
    L([(110 + k * 18.4, 318 + (-9 if k % 2 else 9)) for k in range(13)], 7)
    for j, y in enumerate((356, 396, 436)): pen.ell(220, y, 14, 14, fill=[RED, (90, 170, 110), RED][j], w=4, amp=0.2)
    for (x, y, a) in ((54, 330 + arm, 0), (386, 312, 0)): L([(x + 22 * (1 if x < 200 else -1), y - 30), (x + 14 * (1 if x < 200 else -1), y), (x + 22 * (1 if x < 200 else -1), y + 30)], 7)
    L([(104, 540), (132, 550), (170, 566)], 7); L([(336, 540), (308, 550), (270, 566)], 7)
    if kind == 0:
        L([(150, 112), (162, 44), (208, 26), (264, 42), (290, 112)], 7); L([(108, 112), (332, 112)], 8)
        L([(278, 92), (306, 46), (352, 18)], 7); L([(170, 216), (200, 206), (220, 212), (240, 206), (270, 216)], 9)
        L([(198, 262), (220, 300), (242, 262)], 8)
    if kind == 1:
        for k in range(6): pen.dot(142 + k * 31, 128 - 30 * math.sin(k / 5 * math.pi), 9, ICE)
        for s in (-1, 1): L([(220 + s * (90 + 10 * (k % 2)), 150 + k * 18) for k in range(6)], 7)
        L([(140, 92), (180, 50), (220, 42), (260, 50), (300, 92)], 7)
    if kind == 2:
        for s in (-1, 1): L([(220, 226), (220 + s * 48, 230), (220 + s * 90, 240), (220 + s * 120, 208)], 12)

GUEST = {(k, m): [make_sprite(440, 600, lambda p, k=k, m=m: guest(p, k, m), seed=s) for s in (1, 2, 3)] for k in range(3) for m in ('smile', 'wow', 'blink')}
COOK = {(k, b): [make_sprite(440, 620, lambda p, k=k, b=b: cookie(p, k, .25, b), seed=s) for s in (1, 2, 3)] for k in range(3) for b in (0, 1)}
WAVE = [make_sprite(440, 620, lambda p, v=v, s=s: cookie(p, 0, v), seed=s) for v, s in ((.15, 1), (.6, 2), (1.0, 3), (.6, 1))]

def plate(pen): pen.ell(190, 50, 180, 42, fill=(206, 214, 226), w=6, amp=0.5); pen.ell(190, 44, 128, 25, fill=(232, 238, 246), w=3, amp=0.4)
PLATE = [make_sprite(380, 100, plate, seed=s) for s in (1, 2, 3)]
def cloche(pen):
    pen.ell(200, 34, 22, 20, fill=GOLD, w=5, amp=0.3)
    pen.poly([(24, 310)] + ellpts(200, 310, 176, 258, 0, 30, 180, 360) + [(376, 310)], (196, 206, 222), w=7, amp=0.6)
    pen.line([(76, 260), (90, 180), (136, 110)], (246, 250, 255), 14, amp=0.4)
    pen.poly([(8, 300), (392, 300), (392, 328), (8, 328)], GOLD, w=6, amp=0.3)
CLOCHE = [make_sprite(400, 340, cloche, seed=s) for s in (1, 2, 3)]

def crown(pen):
    pen.poly([(30, 170), (16, 60), (74, 112), (120, 24), (166, 112), (224, 60), (210, 170)], GOLD, w=7, amp=0.6)
    pen.poly([(28, 168), (212, 168), (212, 200), (28, 200)], RED, w=6, amp=0.4)
    for x, y in ((16, 54), (120, 18), (224, 54)): pen.ell(x + (6 if x < 100 else -6 if x > 200 else 0), y, 13, 13, fill=RUFF, w=4, amp=0.2)
CROWN = [make_sprite(240, 210, crown, seed=s) for s in (1, 2, 3)]

def baker(pen, push=0):
    """Invented baker, round and floury. Canvas 520x640."""
    pen.poly([(110, 640), (112, 400), (170, 330), (350, 330), (408, 400), (410, 640)], (214, 120, 84), w=7, amp=0.8)
    pen.poly([(160, 640), (166, 420), (354, 420), (360, 640)], (250, 244, 232), w=6, amp=0.6)
    pen.ell(260, 230, 108, 112, fill=SKIN[2], w=6, amp=0.6)
    for (x, y, r) in ((190, 96, 56), (262, 72, 66), (334, 98, 54)): pen.ell(x, y, r, r, fill=(252, 250, 244), w=6, amp=0.6)
    pen.poly([(158, 112), (362, 112), (358, 162), (162, 162)], (252, 250, 244), w=6, amp=0.4)
    for x in (222, 300): pen.dot(x, 224, 11, OUT); pen.dot(x + 4, 220, 4, (255, 255, 255))
    for x in (190, 332): pen.ell(x, 260, 22, 15, fill=(240, 150, 140), outline=None)
    pen.line([(224, 272), (262, 296), (300, 272)], OUT, 7, amp=0.3); pen.ell(260, 248, 18, 14, fill=(240, 176, 148), w=4, amp=0.2)
    for x0, x1 in ((126, 60), (394, 460)):
        for col, w in ((OUT, 62), ((214, 120, 84), 50)): pen.line([(x0, 420), (x1, 500), ((x1 + 260) / 2, 560)], col, w, amp=0.3)
        pen.ell((x1 + 260) / 2, 560, 30, 28, fill=SKIN[2], w=5, amp=0.3)
BAKER = [make_sprite(520, 640, baker, seed=s) for s in (1, 2, 3)]
def tray(pen): pen.poly([(10, 60), (70, 10), (690, 10), (750, 60), (740, 92), (20, 92)], (120, 126, 140), w=7, amp=0.5); pen.line([(40, 60), (720, 60)], (176, 184, 198), 6, amp=0.3)
TRAY = [make_sprite(760, 105, tray, seed=s) for s in (1, 2, 3)]

def bowl(pen):
    pen.poly([(20, 40), (580, 40), (520, 220), (420, 290), (180, 290), (80, 220)], (214, 150, 96), w=8, amp=0.8)
    pen.ell(300, 44, 282, 46, fill=(150, 96, 60), w=8, amp=0.6)
    for x in (120, 200, 280): pen.line([(x, 140), (x + 70, 180), (x + 140, 140)], (250, 226, 180), 8, amp=0.4)
BOWL = [make_sprite(600, 300, bowl, seed=s) for s in (1, 2, 3)]
def loaf(pen):
    pen.ell(170, 110, 150, 84, fill=(206, 140, 74), w=7, amp=0.8)
    for x in (90, 160, 230): pen.line([(x, 60), (x + 34, 110)], (250, 220, 160), 12, amp=0.4)
LOAF = [make_sprite(340, 210, loaf, seed=s) for s in (1, 2, 3)]
def honey(pen):
    pen.poly([(40, 70), (260, 70), (280, 130), (270, 300), (30, 300), (20, 130)], (248, 176, 50), w=7, amp=0.6)
    pen.poly([(30, 30), (270, 30), (270, 78), (30, 78)], (236, 220, 180), w=6, amp=0.4)
    pen.ell(150, 196, 76, 46, fill=(255, 244, 214), w=5, amp=0.4); pen.text((150, 198), 'HONEY', 44, (150, 80, 20))
HONEY = [make_sprite(300, 320, honey, seed=s) for s in (1, 2, 3)]
def ginger(pen):
    pen.silhouette([ellpts(200, 170, 130, 62, 14), ellpts(110, 110, 52, 74, 30), ellpts(290, 90, 44, 70, -24), ellpts(330, 200, 60, 40, 20), ellpts(120, 226, 44, 52, -10)], (222, 180, 120), w=6, amp=0.8)
    for x, y in ((150, 150), (220, 170), (270, 130), (110, 100), (310, 200)): pen.line([(x - 20, y - 10), (x, y + 6), (x + 22, y - 6)], (178, 130, 80), 5, amp=0.4)
    for x in (180, 226): pen.dot(x, 160, 8, OUT)
    pen.line([(184, 196), (204, 186), (224, 196)], OUT, 5, amp=0.2)
GINGER = [make_sprite(420, 300, ginger, seed=s) for s in (1, 2, 3)]

def fuzz_cookie(pen):
    """Gingerbread Fuzz: round, spiky icing fur, same grin, armless. 340x340."""
    pts = [(170 + (126 + (12 if i % 2 else -5)) * math.cos(i / 44 * 2 * math.pi), 176 + (126 + (12 if i % 2 else -5)) * math.sin(i / 44 * 2 * math.pi)) for i in range(44)]
    pen.poly(pts, GB, w=7, amp=0.5)
    pen.line([(170 + (104 + (8 if i % 2 else -8)) * math.cos(i / 40 * 2 * math.pi), 176 + (104 + (8 if i % 2 else -8)) * math.sin(i / 40 * 2 * math.pi)) for i in range(41)], ICE, 7, amp=0.3)
    for x in (132, 208): pen.ell(x, 156, 17, 19, fill=ICE, outline=GB_D, w=3, amp=0.2); pen.dot(x + 3, 158, 8, (60, 30, 24))
    pen.line([(128, 200), (148, 220), (170, 226), (192, 220), (212, 200)], ICE, 9, amp=0.3)
    for x in (108, 232): pen.ell(x, 192, 12, 12, fill=RED, w=3, amp=0.2)
FZC = [make_sprite(340, 340, fuzz_cookie, seed=s) for s in (1, 2, 3)]
def bitten(spr):
    m = Image.new('L', spr.size, 255); d = ImageDraw.Draw(m)
    for x, y, r in ((96, 60, 46), (160, 40, 60), (232, 62, 50), (120, 92, 34), (196, 96, 36)): d.ellipse([x - r, y - r, x + r, y + r], fill=0)
    s = spr.copy(); s.putalpha(ImageChops.multiply(s.getchannel('A'), m)); return s
FZB = [bitten(s) for s in FZC]
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def _hall(red=False):
    img = bg_canvas([(0, (70, 38, 40)), (0.55, (128, 74, 54)), (1, (84, 46, 40))], glows=[(540, 640, 720, (255, 206, 130), 0.55)])
    def fn(pen):
        for x in range(0, 1200, 180):
            pen.poly([(x + 10, 700), (x + 168, 700), (x + 168, 1080), (x + 10, 1080)], (112, 64, 46), w=5); pen.poly([(x + 36, 730), (x + 142, 730), (x + 142, 1050), (x + 36, 1050)], (132, 78, 54), w=4)
        for x in (70, 770):                                                          # leaded windows, snow outside
            pen.poly([(x, 660), (x, 300), (x + 120, 200), (x + 240, 300), (x + 240, 660)], (52, 66, 120), w=9)
            for k in range(1, 4): pen.line([(x + k * 60, 250 + abs(k - 2) * 30), (x + k * 60, 655)], (30, 26, 40), 5, amp=0.3)
            for k in range(6): pen.line([(x + 4, 330 + k * 60), (x + 236, 330 + k * 60)], (30, 26, 40), 5, amp=0.3)
            rng = random.Random(x)
            for _ in range(26): pen.dot(x + rng.uniform(16, 224), rng.uniform(330, 640), rng.uniform(3, 6), (240, 244, 255))
        for k in range(15):                                                          # garland
            x = 20 + k * 75; y = 150 + 46 * abs(math.sin(k * .42))
            pen.ell(x, y, 52, 30, rot=20 * (-1) ** k, fill=(44, 104, 66), w=4); pen.dot(x + 10, y + 8, 10, RED if k % 2 else GOLD)
        pen.poly([(-30, 1090), (1110, 1090), (1110, 1960), (-30, 1960)], (168, 40, 50) if not red else (44, 96, 84), w=8)     # table
        pen.poly([(-30, 1090), (1110, 1090), (1110, 1150), (-30, 1150)], (250, 244, 230), w=6)
        for k in range(12): pen.poly([(k * 98 - 30, 1150), (k * 98 + 68, 1150), (k * 98 + 19, 1206)], (250, 244, 230), w=5)
    return make_sprite(W, H, fn, seed=2, base=img)
HALL, HALL_G = _hall(), _hall(True)

def _kitchen():
    img = bg_canvas([(0, (92, 62, 58)), (0.6, (150, 98, 74)), (1, (96, 62, 54))], glows=[(770, 800, 560, (255, 170, 80), 0.7)])
    def fn(pen):
        rng = random.Random(4)
        for r in range(17):
            for k in range(9):
                pen.poly(rrect(k * 140 - 70 + (70 if r % 2 else 0), 100 + r * 62, k * 140 + 60 + (70 if r % 2 else 0), 154 + r * 62, 8), rng.choice([(156, 96, 76), (146, 88, 70), (166, 106, 84)]), w=3, amp=0.6)
        pen.poly([(490, 1130), (490, 780), (560, 640), (770, 580), (980, 640), (1050, 780), (1050, 1130)], (110, 100, 104), w=9)
        pen.poly([(560, 1130), (560, 820), (620, 720), (770, 676), (920, 720), (980, 820), (980, 1130)], (44, 22, 24), w=7)
        pen.line([(40, 470), (460, 470)], (80, 48, 38), 24)
        for x, c in ((90, (120, 150, 170)), (190, (200, 130, 80)), (300, (150, 170, 120)), (400, (200, 180, 120))): pen.poly([(x - 34, 458), (x - 28, 380), (x + 28, 380), (x + 34, 458)], c, w=5); pen.ell(x, 378, 30, 9, fill=(70, 50, 46), w=4)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1960), (-30, 1960)], (136, 90, 62), w=8)
        for x in (200, 480, 820): pen.line([(x, 1140), (x - 40, 1900)], (100, 62, 44), 6)
    return make_sprite(W, H, fn, seed=3, base=img)
KITCHEN = _kitchen()

def _mix():
    img = bg_canvas([(0, (70, 118, 112)), (0.7, (120, 170, 150)), (1, (70, 112, 104))], glows=[(540, 760, 640, (236, 250, 220), 0.5)])
    def fn(pen):
        for x in range(0, 1100, 120):
            for y in range(60, 1080, 120): pen.poly([(x + 60, y + 22), (x + 98, y + 60), (x + 60, y + 98), (x + 22, y + 60)], None, (100, 150, 136), 5, amp=0.4)
        pen.poly([(-30, 1130), (1110, 1130), (1110, 1960), (-30, 1960)], (196, 142, 92), w=8)
        for y in (1300, 1500, 1720): pen.line([(-10, y), (1090, y + 14)], (160, 108, 66), 6)
    return make_sprite(W, H, fn, seed=5, base=img)
MIX = _mix()

def scroll(pen):                     # 820x860
    pen.poly([(70, 60), (750, 60), (734, 400), (752, 800), (66, 800), (84, 420)], (244, 226, 180), w=8, amp=1.6)
    for y in (60, 800): pen.poly(rrect(30, y - 34, 790, y + 34, 32), (216, 186, 130), w=8, amp=0.8)
    pen.text((410, 160), 'GINGERBREAD', 84, (110, 56, 36))
    for i, t in enumerate(('bread crumbs', 'honey', 'pepper', 'cinnamon')):
        pen.text((200, 268 + i * 84), t, 72, (84, 52, 40), font=FONT_HAND, anchor='lm'); 
        pen.line([(130, 266 + i * 84), (148, 288 + i * 84), (178, 244 + i * 84)], (60, 140, 80), 10, amp=0.3)
SCROLL = [make_sprite(820, 860, scroll, seed=s) for s in (1, 2, 3)]

def candle(img, x, y, t, s=1.0):
    d = ImageDraw.Draw(img)
    glow(img, x, y - 150 * s, 130 * s, (255, 220, 130), 0.5 + .08 * math.sin(t * 13 + x))
    d.rectangle([x - 17 * s, y - 110 * s, x + 17 * s, y], fill=(250, 240, 214), outline=OUT, width=5)
    d.ellipse([x - 46 * s, y - 12, x + 46 * s, y + 16], fill=GOLD, outline=OUT, width=5)
    f = 6 * math.sin(t * 17 + x)
    d.polygon([(x - 13 * s, y - 120 * s), (x + f, y - 172 * s), (x + 13 * s, y - 120 * s), (x, y - 108 * s)], fill=(255, 170, 60), outline=OUT)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]
def over_table(img, bg, y=1090): img.paste(bg.crop((0, y, W, H)), (0, y))

def s1(tl, frame, sd):        # FRAME ONE: the guest and his gingerbread twin, nodding in step
    img = HALL.copy()
    r = 5 * math.sin(tl * 4.2); bl = 1.5 < tl < 1.64 or 2.6 < tl < 2.72
    paste(img, GUEST[0, 'blink' if bl else 'wow' if tl > 1.75 else 'smile'][boil(frame)], 350, 800 + 6 * math.sin(tl * 8.4), 1.12, rot=-r)
    over_table(img, HALL); candle(img, 560, 1130, tl, 0.9)
    paste(img, PLATE[boil(frame)], 800, 1140, 1.15)
    paste(img, COOK[0, 1][boil(frame)] if bl else WAVE[int(tl * 7) % 4], 800, 846 + 6 * math.sin(tl * 8.4), 0.98, rot=r)
    for k in range(4): sparkle(img, 640 + k * 110, 560 + (k % 2) * 110, 34 * max(0, math.sin(tl * 3 + k * 1.6)))
    return camera(img, lerp(1.0, 1.07, ease(seg(tl, 0, sd))), 560, 860)

def s2(tl, frame, sd):        # ROYAL GINGERBREAD MAKER: the baker swings a tray of little guests out of the oven; a crown drops in
    img = KITCHEN.copy(); d = ImageDraw.Draw(img)
    rng = random.Random(frame // 3)
    for k in range(9): x = 600 + k * 42; h = rng.uniform(70, 190); d.polygon([(x - 34, 1120), (x + rng.uniform(-10, 10), 1120 - h), (x + 34, 1120)], fill=(255, 150 + 12 * (k % 4), 50))
    glow(img, 770, 1000, 330, (255, 170, 70), .45 + .1 * math.sin(tl * 11))
    u = ease_back(seg(tl, .1, .6), 1.2)
    bx = lerp(820, 400, u)
    paste(img, BAKER[boil(frame)], bx, 880 + 5 * math.sin(tl * 5), 0.98)
    over_table(img, KITCHEN, 1134); ty = 1140
    paste(img, TRAY[boil(frame)], bx + 60, ty, 1.0)
    for k in range(3): paste(img, COOK[k, int(1.2 < tl < 1.32)][boil(frame, off=k)], bx + 60 + (k - 1) * 215, ty - 130 - 10 * abs(math.sin(tl * 6 + k)), 0.44, rot=4 * math.sin(tl * 5 + k))
    c = seg(tl, .75, 1.1)
    if c > 0: paste(img, CROWN[boil(frame)], bx - 2, lerp(200, 520, ease_in(c)) - 8 * abs(math.sin(tl * 5)), 0.86, rot=-5)
    for k in range(5): sparkle(img, bx - 170 + k * 85, 470 + (k % 2) * 60, 34 * math.sin(math.pi * seg(tl, 1.1 + k * .07, 1.8 + k * .07)))
    overlay(img, 'ROYAL BAKER', ease_back(seg(tl, 1.05, 1.35)))
    return img

def s3(tl, frame, sd):        # SERVED: three guests, three silver lids; the lids fly off and everyone meets their cookie
    img = HALL_G.copy(); xs = (190, 540, 890); T = [sd * .46 + k * .3 for k in range(3)]
    for k, x in enumerate(xs): paste(img, GUEST[k, 'wow' if tl > T[k] + .12 else 'blink' if .8 < tl - k * .1 < .95 else 'smile'][boil(frame, off=k)], x, 705 - (12 * abs(math.sin(tl * 7)) if tl > T[k] else 0), 0.82)
    over_table(img, HALL_G)
    for k, x in enumerate(xs):
        paste(img, PLATE[boil(frame)], x, 1132, 0.9)
        u = seg(tl, T[k], T[k] + .45)
        if u > 0: paste(img, COOK[k, 0][boil(frame, off=k)], x, 984, 0.46 * ease_back(seg(tl, T[k] - .02, T[k] + .28)) + .001, rot=5 * math.sin(tl * 6 + k))
        if u < 1: paste(img, CLOCHE[boil(frame)], x + 60 * u, lerp(998, 300, ease_out(u)), 0.86, rot=-40 * u, alpha=1 - u ** 3)
        for j in range(3): sparkle(img, x - 100 + j * 100, 900 + (j % 2) * 60, 28 * math.sin(math.pi * seg(tl, T[k] + .1 + j * .06, T[k] + .7 + j * .06)))
    overlay(img, "THAT'S YOU!", ease_back(seg(tl, T[0] + .15, T[0] + .45)))
    return img

def s4(tl, frame, sd):        # BUT: the dough gets an X; a loaf crumbles into a bowl and honey pours over
    img = MIX.copy(); d = ImageDraw.Draw(img); c0 = durs[3] * .36 + .1
    if tl < c0 + .2:
        o = 1 - ease(seg(tl, c0 - .1, c0 + .2))
        y = 800 + (1 - o) * 700
        for k, rr in enumerate((190, 150)): d.ellipse([540 - rr * 1.25, y - rr * .72 + 20 * k - 40, 540 + rr * 1.25, y + rr * .72 + 20 * k - 40], fill=[(236, 204, 150), (246, 220, 170)][k], outline=OUT if k == 0 else None, width=7)
        for j, (x, yy) in enumerate(((440, -60), (560, -90), (640, -10), (500, 30), (600, 60), (410, 10))): d.ellipse([x - 17, y + yy - 15, x + 17, y + yy + 15], fill=(84, 48, 36), outline=OUT, width=4)
        w = ease_back(seg(tl, .5, .75))
        if w > 0:
            for s in (-1, 1): d.line([(540 - 210 * w * s, y - 200 * w), (540 + 210 * w * s, y + 180 * w)], fill=OUT, width=58); 
            for s in (-1, 1): d.line([(540 - 205 * w * s, y - 195 * w), (540 + 205 * w * s, y + 175 * w)], fill=(232, 60, 60), width=38)
        overlay(img, 'NOT DOUGH', ease_back(seg(tl, .1, .4)) * o)
        return shake(img, 8 * (1 - seg(tl, .7, 1.0)) if .7 < tl < 1.0 else 0, frame)
    c = tl - c0
    u = ease_back(seg(c, 0, .35), 1.2)
    lx = 330; wob = 8 * math.sin(tl * 26)
    paste(img, LOAF[boil(frame)], lx + wob, lerp(200, 560, u), 1.0, rot=-12 + wob)
    h = seg(c, .75, 1.1)
    if h > 0:
        paste(img, HONEY[boil(frame)], lerp(1250, 800, ease_back(h, 1.1)), 560, 0.86, rot=lerp(0, 52, ease(seg(c, .9, 1.3))))
        g = seg(c, 1.2, 1.5)
        if g > 0:
            pts = [(672 + 10 * math.sin(yy * .04 + tl * 9), yy) for yy in range(590, int(lerp(600, 930, g)), 14)]
            if len(pts) > 1: d.line(pts, fill=OUT, width=44, joint='curve'); d.line(pts, fill=(250, 184, 56), width=32, joint='curve')
    rng = random.Random(9)
    for k in range(60):                                                                    # crumbs raining
        q = (c * 1.5 + rng.random()) % 1; x = lx + rng.uniform(-110, 130) + 90 * q; y = 640 + 290 * q * q; r = rng.uniform(6, 13)
        if c > .15: d.rectangle([x - r, y - r * .8, x + r, y + r * .8], fill=rng.choice([(222, 168, 100), (240, 196, 130), (190, 126, 70)]), outline=OUT, width=3)
    m = seg(c, .2, 2.2)
    paste(img, BOWL[boil(frame)], 540, 1060, 1.0)
    for k in range(int(46 * m)):
        a = rng.uniform(0, 6.28); rr = rng.uniform(0, 1); x = 540 + 240 * rr * math.cos(a); y = 944 - 46 * m * (1 - rr) + 30 * rr * math.sin(a); r = rng.uniform(9, 17)
        d.rectangle([x - r, y - r * .8, x + r, y + r * .8], fill=rng.choice([(222, 168, 100), (250, 190, 80), (190, 126, 70)]), outline=OUT, width=3)
    overlay(img, 'CRUMBS + HONEY', ease_back(seg(c, .35, .65)), size=100)
    return img

def s5(tl, frame, sd):        # NO GINGER: the old recipe; a ginger root hops up hopefully and gets stamped out
    img = MIX.copy()
    paste(img, SCROLL[boil(frame)], 540, lerp(1500, 790, ease_back(seg(tl, 0, .35), 1.1)), 0.94)
    u = ease_back(seg(tl, .35, .65)); out = ease_in(seg(tl, 1.3, 1.75))
    if u > 0: paste(img, GINGER[boil(frame)], 740 + 700 * out, 980 - 24 * abs(math.sin(tl * 8)), 0.74 * u, rot=6 * math.sin(tl * 6) - 40 * out)
    s = seg(tl, .95, 1.15)
    if s > 0 and out < 1:
        d = ImageDraw.Draw(img); k = lerp(2.2, 1, ease_in(s)); x = 740 + 700 * out
        d.ellipse([x - 146 * k, 980 - 146 * k, x + 146 * k, 980 + 146 * k], outline=(232, 60, 60), width=int(26)); d.line([(x - 103 * k, 980 - 103 * k), (x + 103 * k, 980 + 103 * k)], fill=(232, 60, 60), width=26)
    overlay(img, 'NO GINGER?!', ease_back(seg(tl, .95, 1.25)))
    return shake(img, 8 * (1 - seg(tl, 1.15, 1.4)) if 1.12 < tl < 1.4 else 0, frame)

def s6(tl, frame, sd):        # TO IMPRESS: the cookies take a bow on the table, the guests are star-struck, confetti
    img = HALL.copy()
    for k, x in enumerate((190, 540, 890)): paste(img, GUEST[k, 'wow'][boil(frame, off=k)], x, 700 - 26 * abs(math.sin(tl * 6 + k * .8)), 0.82)
    over_table(img, HALL)
    for k, x in enumerate((250, 540, 830)):
        j = abs(math.sin(tl * 6.5 + k))
        paste(img, COOK[k, int(j > .85)][boil(frame, off=k)], x, 1000 - 50 * j, 0.5, rot=10 * math.sin(tl * 6.5 + k))
    d = ImageDraw.Draw(img); rng = random.Random(3)
    for k in range(44):
        x = rng.uniform(0, W) + 24 * math.sin(tl * 4 + k); y = (rng.uniform(-900, 900) + 620 * tl) % 1250
        d.rectangle([x - 9, y - 6, x + 9, y + 8], fill=rng.choice([GOLD, RED, (110, 200, 140), (120, 170, 250), RUFF]))
    overlay(img, 'SHOWING OFF', ease_back(seg(tl, .55, .85)))
    return img

T_BITE = 1.45
def s7(tl, frame, sd):        # PAYOFF: the Fuzz meets a gingerbread Fuzz, leans in, CHOMP: the top of its own head is gone
    img = HALL_G.copy()
    candle(img, 130, 1130, tl, .9); candle(img, 950, 1130, tl, .9)
    paste(img, PLATE[boil(frame)], 690, 1136, 1.15)
    bit = tl > T_BITE
    lean = ease(seg(tl, T_BITE - .3, T_BITE)) * (1 - ease(seg(tl, T_BITE + .1, T_BITE + .45)))
    cs = 1 - .1 * math.sin(math.pi * seg(tl, T_BITE, T_BITE + .25))
    paste(img, (FZB if bit else FZC)[boil(frame)], 690, 950, 1.1, sy=cs, rot=3 * math.sin(tl * 4))
    q = tl - T_BITE - .7
    sp = FUZZ_H if tl < .25 or .9 < tl < T_BITE or q > 0 else FUZZ_W
    fx = 350 + 210 * lean; fy = 985 - 130 * lean - (26 * abs(math.sin(tl * 6)) if q > 0 else 0)
    paste(img, sp[boil(frame)], fx, fy, 1.05, rot=-16 * lean)
    if 0 < tl - T_BITE < .7:
        g = (tl - T_BITE) / .7; rng = random.Random(5); d = ImageDraw.Draw(img)
        for k in range(16):
            a = rng.uniform(math.pi, 2 * math.pi); v = rng.uniform(90, 260); x = 660 + v * g * math.cos(a); y = 850 + v * g * math.sin(a) + 300 * g * g; r = rng.uniform(7, 15)
            d.rectangle([x - r, y - r, x + r, y + r], fill=GB, outline=OUT, width=3)
    overlay(img, 'CHOMP', ease_back(seg(tl, T_BITE, T_BITE + .25)) if bit else 0, size=150)
    return shake(camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 520, 940), 10 * (1 - seg(tl, T_BITE, T_BITE + .35)) if bit else 0, frame)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    L3 = B[3] - B[2]; c0 = durs[3] * .36 + .1
    sfx = [(A.pop(), 0.05, .3, .3), (A.sparkles(), .3, .22, .2), (A.boing(), 1.75, .22, -.3), (A.crowd(2.6), 0.0, .07, 0)]
    sfx += [(A.whoosh(.5), B[1] + .1, .35, 0), (A.wind(2.2), B[1], .06, .3), (A.thud(), B[1] + 1.08, .35, 0), (A.sparkles(), B[1] + 1.15, .28, 0)]
    for k in range(3): sfx += [(A.chime(1046.5 * (1 + .12 * k)), B[2] + L3 * .46 + k * .3, .25, -.4 + .4 * k), (A.whoosh(.35), B[2] + L3 * .46 + k * .3, .25, -.4 + .4 * k)]
    sfx += [(A.stamp(), B[3] + .6, .5, 0), (A.rustle(.8), B[3] + c0 + .2, .4, -.3), (A.rustle(.8), B[3] + c0 + .9, .35, -.3), (A.slurp(), B[3] + c0 + 1.25, .35, .3)]
    sfx += [(A.rustle(), B[4], .3, 0), (A.boing(), B[4] + .4, .25, .3), (A.stamp(), B[4] + 1.12, .5, .3), (A.whoosh(.4), B[4] + 1.3, .3, .4)]
    sfx += [(A.crowd(1.8), B[5], .16, 0), (A.sparkles(), B[5] + .5, .28, 0), (A.pop(), B[5] + .2, .3, 0)]
    sfx += [(A.pop(), B[6] + .25, .25, -.3), (A.tick(420, .09), B[6] + T_BITE, .7, 0), (A.tick(620, .08), B[6] + T_BITE + .08, .6, 0), (A.rustle(.3), B[6] + T_BITE, .5, 0),
            (A.tick(480, .07), B[6] + T_BITE + .45, .35, -.2), (A.tick(520, .07), B[6] + T_BITE + .62, .3, -.2), (A.boing(), B[6] + T_BITE + .75, .22, -.3)]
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
