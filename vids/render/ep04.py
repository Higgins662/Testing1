"""Ep 04 The Pee Museum (standard): packrats haul sticks, seeds, bones and droppings into nests (middens); in dry deserts
their urine crystallizes into amberat that seals it in; scientists soak middens apart to recover plants from tens of
thousands of years ago (up to ~50,000). Sources: U.S. National Park Service, "Studying the Past and Predicting the Future
Using Rat Nests"; Smithsonian Magazine; Packrat Middens: The Last 40,000 Years of Biotic Change (Univ. of Arizona Press)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep04'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.2, 1: 0.32, 2: 0.3, 3: 0.3, 4: 0.36},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['50,000'], 1: ['PEE.'], 2: ['MIDDEN.'], 3: ['AMBERAT,'],
                                                    4: ['THOUSANDS'], 5: ['MUSEUM.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'GLUED WITH PEE'

FUR = (170, 140, 116)
FUR_D = (130, 104, 86)
BELLY = (240, 228, 210)
PINK = (232, 160, 160)
GLOSS = (92, 58, 34)
AMBR = (196, 128, 44)
ROCK = (196, 128, 96)
ROCK_D = (150, 92, 70)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _cliff(stops, glows, seed=3):
    img = bg_canvas(stops, glows=glows)
    def fn(pen):
        pen.poly([(-20, 1040), (180, 980), (420, 1020), (700, 960), (1100, 1000), (1100, 1940), (-20, 1940)], ROCK, w=6, amp=2.5)
        for k in range(6):
            y = 1080 + k * 70
            pen.line([(-20, y), (1100, y + 18 * math.sin(k * 1.7))], ROCK_D, 4, amp=2)
        pen.poly([(260, 1140), (330, 1040), (760, 1030), (840, 1140)], (96, 56, 46), w=6, amp=2)        # crevice shadow
        pen.poly([(200, 1140), (900, 1140), (940, 1200), (160, 1200)], (210, 146, 108), w=6, amp=1.5)    # ledge
    return make_sprite(W, H, fn, seed=seed, base=img)
DUSK = _cliff([(0, (78, 64, 120)), (0.35, (200, 120, 130)), (0.55, (246, 186, 130)), (1, (150, 90, 70))],
              [(780, 760, 380, (255, 214, 160), 0.5)])
SUN = _cliff([(0, (120, 170, 220)), (0.5, (236, 214, 170)), (1, (170, 110, 80))], [(540, 600, 500, (255, 240, 200), 0.6)], seed=6)

def _night():
    img = bg_canvas([(0, (20, 24, 56)), (0.55, (52, 50, 96)), (0.62, (86, 70, 104)), (1, (60, 46, 56))],
                    glows=[(820, 420, 300, (220, 220, 255), 0.25)])
    def fn(pen):
        rng = random.Random(4)
        for _ in range(50):
            pen.dot(rng.uniform(10, 1070), rng.uniform(40, 1000), rng.uniform(2, 5), (240, 240, 220))
        pen.ell(820, 420, 70, 70, fill=(246, 240, 214), outline=None, amp=0.4)
        for (x, h) in ((120, 260), (930, 200)):                                              # saguaro silhouettes
            pen.poly(capsule(x, 1000, x, 1000 - h, 30), (40, 48, 64), w=0, amp=0.8)
            pen.poly(capsule(x - 30, 1000 - h * 0.5, x - 70, 1000 - h * 0.8, 18), (40, 48, 64), w=0, amp=0.8)
        pen.poly([(-20, 1000), (1100, 990), (1100, 1940), (-20, 1940)], (92, 70, 74), w=5, amp=2)
        for _ in range(40):
            x = rng.uniform(0, 1080); y = rng.uniform(1020, 1900)
            pen.dot(x, y, rng.uniform(3, 7), (120, 94, 92))
    return make_sprite(W, H, fn, seed=8, base=img)
NIGHT = _night()

def _lab():
    img = bg_canvas([(0, (206, 214, 200)), (0.6, (226, 230, 214)), (1, (190, 180, 160))])
    def fn(pen):
        pen.poly([(-20, 1160), (1100, 1160), (1100, 1940), (-20, 1940)], (150, 120, 96), w=6, amp=1.5)    # bench
        pen.line([(-20, 1190), (1100, 1190)], (118, 92, 74), 5, amp=1)
        for x, h, col in ((150, 220, (180, 220, 200)), (260, 150, (220, 200, 160)), (900, 190, (200, 190, 230))):
            pen.poly([(x - 40, 1160), (x - 40, 1160 - h), (x - 18, 1160 - h - 40), (x + 18, 1160 - h - 40), (x + 40, 1160 - h), (x + 40, 1160)],
                     (236, 244, 244), w=5, amp=0.8)
            pen.poly([(x - 36, 1156), (x - 36, 1160 - h * 0.5), (x + 36, 1160 - h * 0.5), (x + 36, 1156)], col, outline=None, amp=0.5)
        pen.poly([(60, 300), (1020, 300), (1020, 340), (60, 340)], (170, 150, 120), w=5, amp=1)                # shelf
    return make_sprite(W, H, fn, seed=9, base=img)
LAB = _lab()

def _museum():
    img = bg_canvas([(0, (120, 40, 56)), (0.6, (150, 56, 66)), (0.66, (110, 80, 60)), (1, (80, 56, 44))],
                    glows=[(540, 820, 520, (255, 220, 170), 0.55)])
    def fn(pen):
        pen.poly([(-20, 1180), (1100, 1180), (1100, 1940), (-20, 1940)], (130, 94, 64), w=6, amp=1.5)          # floor
        for k in range(8):
            pen.line([(k * 150 - 40, 1180), (k * 150 - 200, 1940)], (110, 78, 54), 4, amp=1)
        pen.poly([(220, 700), (860, 700), (860, 1060), (220, 1060)], (218, 236, 240), w=6, amp=1)               # case
        pen.poly([(240, 720), (840, 720), (840, 1040), (240, 1040)], (196, 222, 232), outline=None, amp=0.5)
        pen.poly([(200, 1060), (880, 1060), (860, 1180), (220, 1180)], (90, 60, 44), w=6, amp=1)                # plinth
        pen.poly([(420, 1090), (660, 1090), (660, 1150), (420, 1150)], (230, 200, 120), w=4, amp=0.6)           # placard
        for k in range(2):
            pen.line([(450, 1108 + k * 22), (630 - 60 * k, 1108 + k * 22)], (120, 90, 60), 4, amp=0.4)
        pen.line([(290, 760), (360, 760)], (255, 255, 255), 6, amp=0.4); pen.line([(290, 790), (320, 790)], (255, 255, 255), 6, amp=0.4)
    return make_sprite(W, H, fn, seed=10, base=img)
MUSEUM = _museum()

# ------------------------------------------------------------ sprites
def packrat(pen, mood='proud'):          # big-eared packrat facing right, canvas 380x320
    tail = [(110, 230), (60, 200), (30, 150), (40, 110)]
    pen.line(tail, OUT, 46, amp=1.2); pen.line(tail, FUR_D, 34, amp=1.6)                 # bushy tail
    pen.ell(170, 220, 100, 70, fill=FUR, w=5)
    pen.ell(200, 250, 56, 34, fill=BELLY, outline=None, amp=0.6)
    for x in (130, 220):
        pen.ell(x, 286, 26, 12, fill=PINK, w=4, amp=0.4)
    pen.ell(248, 92, 40, 46, fill=FUR, w=5, amp=0.8); pen.ell(248, 94, 24, 30, fill=PINK, outline=None, amp=0.5)  # ears
    pen.ell(306, 98, 36, 42, fill=FUR, w=5, amp=0.8); pen.ell(306, 100, 20, 27, fill=PINK, outline=None, amp=0.5)
    pen.ell(282, 160, 62, 54, fill=FUR, w=5)
    pen.poly([(320, 150), (366, 176), (322, 196)], FUR, w=5, amp=0.6)                      # snout
    pen.dot(364, 176, 9, PINK)
    for a in (-12, 0, 12):
        pen.line([(348, 180), (378, 180 + a * 1.3)], OUT, 2, amp=0.2)
    pen.dot(296, 150, 15, (14, 12, 16)); pen.dot(301, 144, 5, (255, 255, 255))
    if mood == 'proud':
        pen.line([(318, 196), (330, 200)], OUT, 3, amp=0.2)
RAT = [make_sprite(380, 320, packrat, seed=s) for s in (1, 2, 3)]

def midden(pen, glaze=False):            # the nest pile, canvas 520x320
    rng = random.Random(pen.seed * 7 + (1 if glaze else 0))
    base = (110, 80, 56) if not glaze else GLOSS
    pen.poly([(30, 300), (70, 180), (150, 110), (260, 80), (380, 110), (460, 190), (500, 300)], base, w=6, amp=2)
    for _ in range(24):                                                                     # sticks, bones, seeds, droppings
        x = rng.uniform(90, 440); y = rng.uniform(130, 290); a = rng.uniform(0, 3.14); L = rng.uniform(30, 70)
        kind = rng.random()
        if kind < 0.45:
            pen.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a) * 0.4)], (150, 110, 70) if not glaze else (130, 84, 40), 7, amp=0.6)
        elif kind < 0.65:
            pen.line([(x, y), (x + L * 0.7, y + 6)], (236, 226, 204) if not glaze else (210, 170, 110), 8, amp=0.3)
            pen.dot(x, y, 8, (236, 226, 204) if not glaze else (210, 170, 110)); pen.dot(x + L * 0.7, y + 6, 8, (236, 226, 204) if not glaze else (210, 170, 110))
        elif kind < 0.85:
            pen.ell(x, y, 9, 6, fill=(200, 170, 90) if not glaze else (176, 120, 50), w=2, amp=0.2)
        else:
            pen.ell(x, y, 7, 5, fill=(70, 50, 40), w=2, amp=0.2)
    if glaze:
        for (x, y, r) in ((180, 140, 40), (330, 130, 30), (400, 220, 26), (120, 240, 22)):
            pen.ell(x, y, r, r * 0.45, rot=-20, fill=(250, 210, 130), outline=None, amp=0.3)
        pen.poly([(30, 300), (70, 180), (150, 110), (260, 80), (380, 110), (460, 190), (500, 300)], None, w=6, amp=2)
MID = [make_sprite(520, 320, midden, seed=s) for s in (1, 2, 3)]
MIDG = [make_sprite(520, 320, lambda p: midden(p, True), seed=s) for s in (1, 2, 3)]

def item(pen, kind):                     # carried things, canvas 120x80
    if kind == 0: pen.line([(10, 40), (110, 34)], (150, 110, 70), 9, amp=0.6); pen.line([(70, 36), (90, 14)], (150, 110, 70), 6, amp=0.4)
    if kind == 1: pen.ell(60, 40, 22, 15, fill=(214, 180, 96), w=4, amp=0.3)
    if kind == 2:
        pen.line([(24, 40), (96, 40)], (236, 226, 204), 10, amp=0.3)
        for x in (22, 98):
            pen.dot(x, 33, 10, (236, 226, 204)); pen.dot(x, 47, 10, (236, 226, 204))
    if kind == 3: pen.ell(60, 40, 14, 10, fill=(80, 60, 48), w=3, amp=0.3); pen.ell(84, 44, 12, 9, fill=(80, 60, 48), w=3, amp=0.3)
ITEMS = [make_sprite(120, 80, lambda p, k=k: item(p, k), seed=1) for k in range(4)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], (78, 110, 160), w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def bowtie(pen):
    pen.poly([(10, 10), (60, 34), (10, 58)], (200, 40, 60), w=4, amp=0.3)
    pen.poly([(110, 10), (60, 34), (110, 58)], (200, 40, 60), w=4, amp=0.3)
    pen.ell(60, 34, 12, 12, fill=(170, 30, 50), w=4, amp=0.2)
BOW = make_sprite(120, 70, bowtie, seed=1)

def stink(img, x, y, t, alpha=1.0):      # wavy green stink lines
    d = ImageDraw.Draw(img)
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1.0
        a = int(230 * alpha * math.sin(math.pi * ph))
        if a < 10: continue
        pts = [(x + (k - 1) * 46 + 12 * math.sin(i * 0.8 + t * 6), y - ph * 120 - i * 9) for i in range(10)]
        d.line(pts, fill=(150, 200, 90, a), width=8, joint='curve')

def fuzz_pocket(img, x, y, frame, t, shock=False, bounce=0.0):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 + 5 * math.sin(t * 5) - bounce, 0.42)
    paste(img, POCKET[boil(frame)], x, y + 20, 0.55)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a proud packrat on its glossy pile in a desert crevice; the Fuzz gags
    img = DUSK.copy()
    paste(img, MIDG[boil(frame)], 540, 1000, 1.25)
    paste(img, RAT[boil(frame)], 560 + 6 * math.sin(tl * 2), 760 + 4 * math.sin(tl * 5), 1.2, rot=2 * math.sin(tl * 1.7))
    stink(img, 470, 900, tl, alpha=0.9)
    fuzz_pocket(img, 900, 1090, frame, tl, shock=True)
    t1 = starts[1]
    if tl > t1 - 0.1:
        for k in range(4):
            sparkle(img, 380 + k * 110, 930 + 20 * (k % 2), 20 * math.sin(math.pi * seg(tl, t1 + k * 0.1, t1 + 0.7 + k * 0.1)))
    return camera(img, lerp(1.06, 1.14, ease(seg(tl, 0.5, sd))), 560, 900)

def s2(tl, frame, sd):        # night haul: sticks, seeds, bones, droppings onto a growing pile
    img = NIGHT.copy()
    trips = 4
    per = (sd - 0.3) / trips
    k = min(trips - 1, int(tl / per)); u = (tl - k * per) / per
    grow = (k + seg(u, 0.55, 0.75)) / trips
    paste(img, MID[boil(frame)], 560, 1010 - 40 * grow, 0.6 + 0.6 * grow)
    # scurry in from the left with an item, drop it, scurry out to the right
    x = lerp(-150, 420, ease(seg(u, 0, 0.5))) if u < 0.6 else lerp(420, 1250, ease_in(seg(u, 0.6, 1.0)))
    flip = False
    y = 1050 - 10 * abs(math.sin(tl * 18))
    paste(img, RAT[boil(frame)], x, y, 0.95, flip=flip)
    if u < 0.55:
        paste(img, ITEMS[k], x + 140, y - 10, 1.0)
    elif u < 0.75:
        f = seg(u, 0.55, 0.75)
        paste(img, ITEMS[k], lerp(x + 140, 560, f), lerp(y - 10, 930 - 50 * grow, f) - 60 * math.sin(math.pi * f), 1.0)
    overlay(img, ['STICKS', 'SEEDS', 'BONES', 'POOP'][k], ease_back(seg(u, 0.05, 0.25)))
    return img

def s3(tl, frame, sd):        # time-lapse: the sun races, the pile glazes into shiny amberat
    img = SUN.copy()
    sky = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sky)
    for k in range(3):                                        # the sun arcs across, three times
        u = seg(tl, k * sd / 3, (k + 1) * sd / 3)
        if 0 < u < 1:
            x = lerp(-80, 1160, u); y = 760 - 520 * math.sin(math.pi * u)
            d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 236, 150, 255), outline=OUT, width=6)
    img.alpha_composite(sky)
    g = ease(seg(tl, 0.4, sd - 0.6))
    paste(img, MID[boil(frame)], 540, 1000, 1.25)
    paste(img, MIDG[boil(frame)], 540, 1000, 1.25, alpha=g)
    for k in range(4):
        sparkle(img, 380 + k * 100, 920 + 25 * (k % 2), 24 * g * abs(math.sin(tl * 3 + k)))
    # tiny sundial on the ledge
    dd = ImageDraw.Draw(img)
    dd.ellipse([800, 1120, 960, 1170], fill=(220, 210, 190), outline=OUT, width=5)
    dd.polygon([(880, 1145), (880, 1080), (900, 1145)], fill=(120, 110, 100), outline=OUT)
    a = tl * 6
    dd.line([(880, 1145), (880 + 70 * math.cos(a), 1145 + 22 * math.sin(a))], fill=(60, 50, 60), width=7)
    overlay(img, 'AMBERAT', ease_back(seg(tl, starts[3] - B[2] + 2.0, starts[3] - B[2] + 2.3)))
    return img

def s4(tl, frame, sd):        # soak the block: ancient leaves and seeds float free
    img = LAB.copy()
    d = ImageDraw.Draw(img)
    bx, by = 560, 1060
    d.rectangle([bx - 200, by - 150, bx + 200, by + 120], fill=(150, 190, 220))
    lower = ease(seg(tl, 0.2, 1.2))
    cy = lerp(500, by - 40, lower)
    d.line([(bx + 30, 120), (bx + 10, cy - 70)], fill=(120, 120, 130), width=12)          # tongs
    d.line([(bx - 30, 120), (bx - 10, cy - 70)], fill=(120, 120, 130), width=12)
    paste(img, MIDG[boil(frame)], bx, cy, 0.42 * (1 - 0.35 * seg(tl, 1.4, sd)))
    rng = random.Random(5)
    for k in range(9):                                                                     # leaves and seeds float up
        t0 = 1.3 + k * 0.22
        u = seg(tl, t0, t0 + 2.2)
        if u <= 0: continue
        x = bx + rng.uniform(-160, 160) + 20 * math.sin(tl * 3 + k)
        y = lerp(by + 40, by - 130, ease_out(u)) if u < 1 else by - 130 + 4 * math.sin(tl * 4 + k)
        if k % 2:
            d.ellipse([x - 22, y - 10, x + 22, y + 10], fill=(110, 150, 70), outline=OUT, width=3)
            d.line([(x - 18, y), (x + 18, y)], fill=(70, 100, 50), width=2)
        else:
            d.ellipse([x - 9, y - 7, x + 9, y + 7], fill=(214, 180, 96), outline=OUT, width=3)
    for k in range(5):                                                                     # bubbles
        u = (tl * 0.8 + k / 5) % 1.0
        x = bx - 140 + k * 70; y = by + 80 - 200 * u
        if tl > 1.1:
            d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(240, 250, 255), width=3)
    # bucket rim in front of the water
    d.rectangle([bx - 210, by - 160, bx + 210, by - 140], fill=(170, 170, 180), outline=OUT, width=5)
    d.polygon([(bx - 210, by - 140), (bx + 210, by - 140), (bx + 180, by + 140), (bx - 180, by + 140)], outline=OUT, width=6)
    d.rectangle([bx - 210, by - 140, bx + 210, by - 128], fill=(170, 170, 180))
    overlay(img, 'TENS OF THOUSANDS', ease_back(seg(tl, 1.6, 1.9)), size=92)
    return img

def s5(tl, frame, sd):        # payoff: a tiny museum; the packrat in a bow tie; the Fuzz bounces
    img = MUSEUM.copy()
    paste(img, MIDG[boil(frame)], 540, 900, 0.95)
    d = ImageDraw.Draw(img)
    for x in (150, 930):                                                                   # rope posts
        d.rectangle([x - 12, 1150, x + 12, 1420], fill=(214, 176, 80), outline=OUT, width=4)
        d.ellipse([x - 24, 1130, x + 24, 1170], fill=(214, 176, 80), outline=OUT, width=4)
    pts = [(150 + i * 39, 1180 + 60 * math.sin(math.pi * i / 20)) for i in range(21)]
    d.line(pts, fill=(170, 30, 50), width=16, joint='curve')
    u = ease_back(seg(tl, 0.1, 0.5), 1.6)
    rx, ry = 820, 1120 - 40 * (1 - u)
    paste(img, RAT[boil(frame)], rx, ry - 30, 0.95, flip=True)
    paste(img, BOW, rx - 38, ry - 10, 0.75 * ease_back(seg(tl, 0.5, 0.8)))
    bounce = abs(math.sin(tl * 4.4)) * 30 * seg(tl, 0.6, 0.9)
    fuzz_pocket(img, 220, 1110, frame, tl, bounce=bounce)
    for k in range(4):
        sparkle(img, 300 + k * 160, 700 + 30 * (k % 2), 24 * math.sin(math.pi * seg(tl, 0.4 + k * 0.12, 1.2 + k * 0.12)))
    overlay(img, 'HOARD LONG ENOUGH', ease_back(seg(tl, 0.2, 0.5)), size=92)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.45, 0.5), (A.boing(), 0.5, 0.25, 0.4), (A.wind(2.5), 0.2, 0.18, 0),
           (A.pop(), starts[1] + 0.5, 0.45, 0), (A.sparkles(), starts[1] + 0.1, 0.3, 0)]
    per = (B[2] - B[1] - 0.3) / 4
    for k in range(4):
        sfx += [(A.scribble(0.5), B[1] + k * per + 0.05, 0.3, -0.4), (A.tick(700, 0.08, 0.5), B[1] + k * per + per * 0.72, 0.5, 0)]
    sfx += [(A.whoosh(1.2), B[2] + 0.1, 0.35, -0.5), (A.whoosh(1.2), B[2] + 1.5, 0.35, 0), (A.whoosh(1.2), B[2] + 2.9, 0.35, 0.5),
            (A.sparkles(), B[2] + 3.0, 0.3, 0)]
    for k in range(5):
        sfx.append((A.tick(1200, 0.05, 0.3), B[2] + 0.3 + k * 0.7, 0.3, 0.4))
    sfx += [(A.splash(), B[3] + 1.2, 0.5, 0), (A.slurp(), B[3] + 1.6, 0.35, 0), (A.sparkles(), B[3] + 2.0, 0.25, 0)]
    sfx += [(A.chime(1046.5), B[4] + 0.3, 0.3, 0), (A.pop(), B[4] + 0.6, 0.45, 0.3), (A.boing(), B[4] + 0.9, 0.3, -0.4)]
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
