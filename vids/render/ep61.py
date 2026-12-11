"""Ep 61 Rolled-Up Tree (standard) · 12 Days of Weird Christmas, Day 5: cinnamon is the dried inner bark of
Cinnamomum trees; true cinnamon's tree is native to Sri Lanka; farmers cut young shoots, scrape off the outer bark and
peel the thin inner layer in strips, which curl up into quills as they dry.
Sources: Britannica "cinnamon"; Al Jazeera "Harvesting 'true cinnamon'" (Oct 18, 2021); Institute of Making materials
library; Birmingham Botanical Gardens."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep61'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['TREE', 'BARK.'], 1: ['PEELED,', 'ROLLED', 'DRIED.'], 2: ['SRI', 'LANKA.'],
                                                    3: ['SCRAPE', 'PEEL', 'INNER'], 4: ['CURL', 'QUILLS.'],
                                                    5: ['ROLLED-UP', 'TREE.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'CINNAMON IS TREE BARK'
SERIES = ('12 Days of Weird Christmas', 5, 12)

BARK = (176, 104, 60)        # cinnamon / inner bark
BARK_L = (214, 146, 92)
OUTER = (120, 104, 92)       # rough outer bark
COCOA = (110, 66, 44)
MUG = (190, 70, 64)
DENIM = (78, 110, 160)
LEAF = (70, 140, 80)
LEAF_D = (46, 104, 60)
LEAF_R = (196, 96, 80)       # young cinnamon leaves are reddish
CREAMC = (246, 236, 214)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _kitchen():
    img = bg_canvas([(0, (70, 56, 90)), (0.55, (110, 84, 110)), (1, (80, 60, 70))], glows=[(300, 420, 420, (255, 214, 150), 0.45)])
    def fn(pen):
        pen.poly([(-20, 1080), (1100, 1060), (1100, 1960), (-20, 1960)], (150, 100, 70), w=6, amp=1.2)    # table
        for k in range(5):
            pen.line([(-20, 1140 + k * 70), (1100, 1120 + k * 70)], (130, 86, 60), 4, amp=1.5)
        pen.poly([(700, 560), (1100, 560), (1100, 600), (700, 600)], (120, 84, 64), w=5, amp=0.6)      # shelf
        for k in range(3):                                                                          # fairy lights
            for j in range(6):
                x = 60 + j * 170 + k * 20; y = 120 + 30 * math.sin(j * 1.3) + k * 6
                if k == 0: pen.dot(x, y, 12, [(255, 214, 120), (240, 120, 110), (140, 200, 140)][j % 3])
        pen.line([(20, 110), (200, 150), (400, 120), (600, 155), (800, 115), (1060, 140)], (60, 50, 50), 3, amp=1)
    return make_sprite(W, H, fn, seed=2, base=img)
KITCHEN = _kitchen()

def _hill():
    img = bg_canvas([(0, (130, 196, 236)), (0.55, (214, 236, 236)), (1, (230, 230, 200))], glows=[(820, 330, 300, (255, 246, 210), 0.6)])
    def fn(pen):
        pen.ell(820, 330, 70, 70, fill=(255, 236, 160), w=5, amp=0.4)
        pen.poly([(-40, 980), (300, 820), (640, 900), (1120, 780), (1120, 1960), (-40, 1960)], (110, 170, 100), w=6, amp=1.6)
        pen.poly([(-40, 1120), (500, 1040), (1120, 1100), (1120, 1960), (-40, 1960)], (96, 156, 88), w=6, amp=1.6)
    return make_sprite(W, H, fn, seed=3, base=img)
HILL = _hill()

def _shed():
    img = bg_canvas([(0, (96, 80, 66)), (1, (150, 120, 90))], glows=[(540, 700, 500, (255, 220, 160), 0.3)])
    def fn(pen):
        pen.poly([(-40, -20), (1120, -20), (1120, 300), (540, 380), (-40, 300)], (176, 146, 90), w=6, amp=2)    # thatch
        for k in range(16):
            pen.line([(k * 72, 0), (k * 72 + 20, 330)], (150, 120, 70), 4, amp=2)
        pen.poly([(60, 380), (90, 380), (90, 1200), (60, 1200)], (110, 80, 56), w=5, amp=0.8)
        pen.poly([(990, 380), (1020, 380), (1020, 1200), (990, 1200)], (110, 80, 56), w=5, amp=0.8)
        pen.poly([(-40, 1180), (1120, 1180), (1120, 1960), (-40, 1960)], (130, 104, 76), w=6, amp=1)
    return make_sprite(W, H, fn, seed=4, base=img)
SHED = _shed()

def _work():
    return downsample(bg_canvas([(0, (236, 224, 196)), (1, (206, 186, 150))], glows=[(540, 760, 500, (255, 246, 220), 0.4)]), W, H)
WORK = _work()

# ------------------------------------------------------------ sprites
def mug(pen):                                           # front-view mug of cocoa, canvas 420x400
    pen.ell(330, 210, 70, 80, fill=None, w=24, amp=0.6, outline=OUT)
    pen.ell(330, 210, 70, 80, fill=None, w=14, amp=0.6, outline=MUG)
    pen.poly([(60, 110), (330, 110), (310, 360), (80, 360)], MUG, w=6, amp=0.8)
    pen.ell(195, 110, 135, 34, fill=COCOA, w=6, amp=0.6)
    pen.ell(160, 104, 40, 12, fill=(150, 100, 70), w=0, amp=0.3)
    for k in range(5): pen.dot(110 + k * 40, 250 + 14 * math.sin(k), 9, (240, 230, 220))          # little snowflake dots
MUG_S = [make_sprite(420, 400, mug, seed=s) for s in (1, 2, 3)]

def quill(pen):                                         # a cinnamon stick, lying horizontally, canvas 460x130
    pen.poly(rrect(30, 30, 430, 100, 30), BARK, w=6, amp=0.8)
    pen.line([(60, 50), (400, 48)], BARK_L, 5, amp=0.8)
    pen.line([(60, 84), (400, 86)], (140, 80, 46), 4, amp=0.8)
    pen.ell(410, 65, 26, 34, fill=BARK_L, w=5, amp=0.4)                       # rolled end
    pen.line([(410 + 14 * math.cos(a) * a / 9, 65 + 18 * math.sin(a) * a / 9) for a in [k * 0.3 for k in range(30)]], (120, 66, 40), 3.5, amp=0.1)
QUILL = [make_sprite(460, 130, quill, seed=s) for s in (1, 2, 3)]

def tree(pen):                                          # leafy cinnamon tree, canvas 640x760
    pen.poly([(290, 760), (300, 420), (250, 300), (280, 290), (320, 380), (360, 280), (390, 292), (340, 430), (350, 760)], (120, 84, 60), w=6, amp=1)
    rng = random.Random(4)
    for k in range(60):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 1) ** 0.6
        x, y = 320 + 250 * r * math.cos(a), 270 + 190 * r * math.sin(a)
        col = LEAF_R if rng.random() < 0.18 else rng.choice([LEAF, LEAF_D, (90, 160, 96)])
        pen.ell(x, y, 46, 22, rot=rng.uniform(0, 180), fill=col, w=4, amp=0.5)
TREE = [make_sprite(640, 760, tree, seed=s) for s in (1, 2, 3)]

def blade(pen):                                         # curved peeling blade, canvas 260x200
    pts = [(30 + 200 * k / 20, 150 - 90 * math.sin(math.pi * k / 20)) for k in range(21)]
    pts2 = [(230 - 200 * k / 20, 150 - 50 * math.sin(math.pi * k / 20)) for k in range(21)]
    pen.poly(pts + pts2, (210, 216, 226), w=5, amp=0.4)
    pen.line([(60, 120), (200, 110)], (255, 255, 255), 4, amp=0.2)
    pen.poly(rrect(110, 150, 150, 196, 10), (120, 84, 60), w=4, amp=0.3)
BLADE = [make_sprite(260, 200, blade, seed=s) for s in (1, 2, 3)]

def stocking(pen):                                      # denim stocking pocket hanging from a hook, canvas 260x300
    pen.line([(130, 10), (130, 50)], (90, 90, 100), 5, amp=0.2)
    pen.poly([(50, 50), (210, 50), (200, 200), (130, 240), (60, 200)], DENIM, w=5)
    pen.poly([(44, 40), (216, 40), (216, 80), (44, 80)], CREAMC, w=5, amp=0.5)
STOCK = [make_sprite(260, 300, stocking, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def tag(pen):
    pen.poly(rrect(20, 20, 420, 150, 24), (252, 240, 214), w=6, amp=0.6)
    pen.poly([(80, 46), (104, 60), (112, 96), (100, 128), (82, 132), (66, 104), (64, 70)], (110, 170, 100), w=4, amp=0.4)   # island
    pen.text((260, 88), 'SRI LANKA', 54, (120, 84, 60), stroke=3, stroke_fill=OUT)
TAG = [make_sprite(440, 170, tag, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ helpers
def curl_strip(img, x0, y0, L, c, width=36, ang0=0.0, col=BARK, edge=OUT):
    """a bark strip anchored at (x0,y0) going right; c=0 flat, c=1 curled into a roll at its free end (side view)"""
    pts = []; x, y = x0, y0; th = ang0; n = 60; ds = L / n
    for i in range(n + 1):
        pts.append((x, y))
        s = i / n
        th = ang0 + c * 3.6 * math.pi * s ** 2.2
        x += ds * math.cos(th); y -= ds * math.sin(th)
    d = ImageDraw.Draw(img)
    d.line(pts, fill=edge, width=width + 10, joint='curve')
    d.line(pts, fill=col, width=width, joint='curve')
    d.line([(px, py - width * 0.18) for px, py in pts[: int(n * (1 - 0.6 * c))]], fill=BARK_L, width=max(2, width // 6))
    return pts

def fuzz_stock(img, frame, t, x=880, y=640, shock=False, bounce=0.0):
    paste(img, STOCK[boil(frame)], x, y + 90, 0.8)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y + 4 + 4 * math.sin(t * 5) - bounce, 0.4)
    d = ImageDraw.Draw(img)
    s = 0.8; px, py = x, y + 90 - 150 * s + 80 * s
    d.polygon([(px - 64, py + 6), (px + 64, py + 6), (px + 56, py + 120), (px, py + 152), (px - 56, py + 120)], fill=DENIM, outline=OUT)
    d.rectangle([px - 69, py - 10, px + 69, py + 18], fill=CREAMC, outline=OUT, width=3)

def steam(img, t, x, y, n=3):
    d = ImageDraw.Draw(img)
    for k in range(n):
        u = (t * 0.5 + k / n) % 1
        pts = [(x - 60 + k * 60 + 18 * math.sin(i * 0.7 + t * 3 + k), y - 40 * i * (0.3 + 0.7 * u) / 3) for i in range(8)]
        d.line(pts, fill=(255, 255, 255), width=int(10 * (1 - u)) + 2, joint='curve')

def leaves_on(img, x, y, u, frame):
    """a leafy twig sprouting at (x,y), u = growth 0..1"""
    if u <= 0: return
    d = ImageDraw.Draw(img)
    d.line([(x, y), (x + 60 * u, y - 90 * u)], fill=OUT, width=12); d.line([(x, y), (x + 60 * u, y - 90 * u)], fill=(120, 84, 60), width=7)
    for k, (dx, dy, rot) in enumerate([(20, -40, 30), (50, -80, -20), (70, -60, 50)]):
        v = seg(u, 0.3 + k * 0.2, 0.7 + k * 0.2)
        if v <= 0: continue
        lay = Image.new('RGBA', (140, 80), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        dd.ellipse([6, 14, 134, 66], fill=LEAF_R if k == 2 else LEAF, outline=OUT, width=5)
        dd.line([(14, 40), (126, 40)], fill=LEAF_D, width=3)
        paste(img, lay, x + dx * u, y + dy * u, 0.8 * ease_back(v), rot=rot)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]
MX, MY = 400, 990            # mug position

def s1(tl, frame, sd):        # HOOK: a cinnamon stick spins over cocoa, unrolls into a curl of bark and sprouts leaves
    img = KITCHEN.copy()
    paste(img, MUG_S[boil(frame)], MX, MY, 1.0)
    steam(img, tl, MX - 20, MY - 140)
    fuzz_stock(img, frame, tl, shock=tl > starts[1])
    un = ease(seg(tl, starts[1] - 0.1, starts[1] + 0.9))       # unroll on "Peeled, rolled and dried."
    cx, cy = 450, 660 + 10 * math.sin(tl * 3)
    if un < 0.5:
        paste(img, QUILL[boil(frame)], cx, cy, 1.0, rot=lerp(-12, 8, seg(tl, 0, 1.5)) + 6 * math.sin(tl * 4), alpha=1 - seg(un, 0.3, 0.5))
    if un > 0.3:
        a = seg(un, 0.3, 0.6)
        pts = curl_strip(img, 240, 700, 420, lerp(0.8, 0.2, ease(seg(un, 0.3, 1))), width=46, ang0=0.04)
        leaves_on(img, pts[0][0] + 6, pts[0][1] - 6, ease(seg(tl, starts[1] + 0.4, starts[1] + 1.4)), frame)
        if a < 1:
            img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 0)))
    for k in range(4):
        sparkle(img, 300 + k * 110, 580 + 30 * (k % 2), 22 * abs(math.sin(tl * 3 + k)))
    return img

def s2(tl, frame, sd):        # SRI LANKA: a leafy cinnamon tree on a sunny hill; a map tag pops on
    img = HILL.copy()
    paste(img, TREE[boil(frame)], 500, 740 + 6 * math.sin(tl * 1.5), 1.0, rot=1.5 * math.sin(tl * 1.3))
    paste(img, TAG[boil(frame)], 540, 1080, 0.95 * ease_back(seg(tl, 0.5, 0.85)), rot=3 * math.sin(tl * 2))
    overlay(img, 'SRI LANKA', ease_back(seg(tl, 0.15, 0.45)))
    d = ImageDraw.Draw(img)
    for k in range(2):                                       # two little birds
        bx = (tl * 120 + k * 300) % 1200 - 60; by = 560 + k * 50
        w = 20 * math.sin(tl * 10 + k)
        d.line([(bx - 24, by - w), (bx, by), (bx + 24, by - w)], fill=OUT, width=6)
    return img

def s3(tl, frame, sd):        # PEEL THIN: a blade scrapes off the rough outer bark, then the inner layer peels in a strip
    img = WORK.copy()
    d = ImageDraw.Draw(img)
    X0, X1, Y = 120, 960, 820
    scrape = ease(seg(tl, 0.3, 2.6))
    bx = lerp(X0 - 40, X1 + 20, scrape)
    d.rounded_rectangle([X0, Y - 50, X1, Y + 50], 40, fill=(230, 214, 170), outline=OUT, width=6)       # pale wood core
    peel = ease(seg(tl, 2.9, sd - 0.3))
    if peel < 1:                                              # inner layer (still on the shoot, except where it's lifting)
        d.rounded_rectangle([X0 + 4, Y - 46, X1 - 4, Y + 10], 30, fill=BARK)
    if bx < X1:                                               # rough outer bark not yet scraped
        d.rounded_rectangle([max(X0, bx), Y - 50, X1, Y + 50], 40, fill=OUTER, outline=OUT, width=6)
        rng = random.Random(1)
        for k in range(24):
            x = rng.uniform(X0, X1)
            if x > bx: d.line([(x, Y - 40), (x + 20, Y + 30)], fill=(96, 82, 72), width=5)
    rng = random.Random(2)                                    # flying flakes behind the blade
    if 0 < scrape < 1:
        for k in range(10):
            v = (tl * 2 + rng.uniform(0, 1)) % 1
            fx, fy = bx - 40 - 200 * v, Y - 60 - 160 * v + 300 * v * v
            d.polygon([(fx, fy), (fx + 18, fy + 6), (fx + 6, fy + 16)], fill=OUTER, outline=OUT)
        paste(img, BLADE[boil(frame)], bx, Y - 100, 0.9, rot=-15)
    if peel > 0:                                              # the inner strip lifts away from the left end
        pts = []
        for i in range(41):
            s = i / 40
            x = lerp(X0 + 20, X1 - 20, s)
            lift = min(380, max(0, peel * 1.25 - s) ** 1.6 * 520)
            pts.append((x + lift * 0.15, Y - 20 - lift))
        d.line(pts, fill=OUT, width=40, joint='curve'); d.line(pts, fill=BARK, width=30, joint='curve')
        d.line([(x, y - 6) for x, y in pts], fill=BARK_L, width=5)
    overlay(img, 'PEEL THIN', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # IT CURLS UP: strips on a rope rack in the shade curl into quills by themselves
    img = SHED.copy()
    d = ImageDraw.Draw(img)
    for ry in (560, 860):
        d.line([(60, ry), (1020, ry + 10)], fill=OUT, width=12); d.line([(60, ry), (1020, ry + 10)], fill=(200, 170, 110), width=6)
    for k in range(4):
        row, col = k // 2, k % 2
        x0 = 150 + col * 440; y0 = 560 + row * 300 + 10 * col / 2 - 24
        c = ease_out(seg(tl, 0.3 + k * 0.5, 1.4 + k * 0.5))
        curl_strip(img, x0, y0, 360, c, width=40, ang0=0.0)
    overlay(img, 'IT CURLS UP', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # ROLLED-UP TREE: a quill drops into the cocoa with a plop; the Fuzz bounces; DAY 5 end card
    img = KITCHEN.copy()
    paste(img, MUG_S[boil(frame)], MX, MY, 1.0)
    steam(img, tl, MX - 20, MY - 140)
    fall = ease_in(seg(tl, 0.2, 0.75))
    if fall < 1:
        paste(img, QUILL[boil(frame)], MX - 10, lerp(420, MY - 120, fall), 0.8, rot=lerp(20, 70, fall))
    else:                                                     # stick standing in the mug
        paste(img, QUILL[boil(frame)], MX - 30, MY - 150, 0.75, rot=72 + 2 * math.sin(tl * 3))
        d = ImageDraw.Draw(img)
        v = seg(tl, 0.75, 1.2)
        if v < 1:
            for k in range(8):
                a = math.pi * (0.1 + 0.8 * k / 7)
                r = 40 + 120 * v
                d.ellipse([MX - 10 + r * math.cos(a) - 9, MY - 130 - r * math.sin(a) * 0.8 - 9,
                           MX - 10 + r * math.cos(a) + 9, MY - 130 - r * math.sin(a) * 0.8 + 9], fill=COCOA, outline=OUT)
    fuzz_stock(img, frame, tl, bounce=abs(math.sin(tl * 4.4)) * 24 * seg(tl, 0.8, 1.1))
    overlay(img, 'ROLLED-UP TREE', ease_back(seg(tl, 0.2, 0.5)), size=96)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.sparkles(9, 1.2, 2400), 0.1, 0.3, 0), (A.rustle(0.5), 0.3, 0.3, 0.5), (A.rustle(0.6), starts[1], 0.35, 0),
           (A.chime(1318.5), starts[1] + 0.5, 0.3, 0)]
    sfx += [(A.flutter(0.8), B[1] + 0.3, 0.25, -0.3), (A.chime(1046.5), B[1] + 0.6, 0.3, 0.3)]
    sfx += [(A.scribble(0.6), B[2] + 0.4 + k * 0.7, 0.3, -0.4 + 0.3 * k) for k in range(3)]
    sfx += [(A.rustle(0.8), B[2] + 2.9, 0.4, 0), (A.whoosh(0.6, True), B[2] + 3.2, 0.3, 0)]
    sfx += [(A.boing(), B[3] + 0.6 + k * 0.5, 0.3, -0.5 + 0.33 * k) for k in range(4)]
    sfx += [(A.whoosh(0.5, False), B[4] + 0.2, 0.3, 0), (A.splash(), B[4] + 0.75, 0.4, 0), (A.sparkles(), B[4] + 1.0, 0.3, 0)]
    sfx += [(A.pop(), END_TAG, 0.4, 0), (A.sparkles(), END_TAG + 0.3, 0.2, 0)]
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
