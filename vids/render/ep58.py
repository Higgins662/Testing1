"""Ep 58 Four Raptors (loop): a PNAS study (Napoli et al., Dec 7 2026; Stony Brook / AMNH) compared where cranial nerves
and blood vessels ran and how skull bones join in Gobi Desert fossils filed as Velociraptor mongoliensis, and split them
into four species: three Velociraptor (the original plus two new) and one new genus.
Sources: National Geographic (Dec 7 2026), Scientific Frontline (Dec 8 2026), Nature World News (Dec 8 2026)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep58'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.12, 1: 0.3, 4: 0.3, 6: 0.3},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['ONE', 'DINOSAUR.'], 1: ['FOUR.'], 2: ['GOBI', 'ONE', 'SPECIES.'],
                                                    3: ['NERVES', 'BLOOD', 'VESSELS'], 4: ['FOUR', 'WAYS.'],
                                                    5: ['THREE', 'BRAND', 'NEW.'], 6: ['NEW', 'DINOSAUR'], 7: ['LOOK', 'CLOSER:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NOT ONE. FOUR?'
SERIES = None

SP_COLS = [(196, 150, 96), (92, 150, 150), (186, 96, 70), (140, 110, 170)]     # the four "species"
SP_DARK = [(150, 110, 66), (62, 112, 116), (140, 66, 50), (104, 78, 132)]
BONE = (236, 222, 190)
BONE_D = (196, 178, 140)
SAND = (232, 180, 112)
SAND_D = (206, 150, 86)
DENIM = (78, 110, 160)
DENIM_D = (58, 86, 130)
XR = (24, 46, 86)
XR_L = (150, 220, 255)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _hall():
    img = bg_canvas([(0, (40, 46, 74)), (0.55, (62, 66, 96)), (0.7, (86, 70, 70)), (1, (58, 46, 44))],
                    glows=[(470, 820, 560, (255, 214, 150), 0.42), (880, 520, 260, (190, 210, 255), 0.25)])
    def fn(pen):
        for k, x in enumerate((140, 470, 800)):                       # tall arched windows with stars
            pen.poly([(x - 90, 760), (x - 90, 420)] + ellpts(x, 420, 90, 90, a0=180, a1=360)[1:-1] + [(x + 90, 420), (x + 90, 760)],
                     (30, 36, 70), w=6, amp=0.6)
            pen.line([(x, 340), (x, 760)], (90, 90, 120), 6, amp=0.3)
            rng = random.Random(k + 3)
            for _ in range(6):
                pen.dot(rng.uniform(x - 70, x + 70), rng.uniform(380, 740), rng.uniform(2.5, 4), (230, 236, 255))
        for k in range(9):                                            # wall panels
            pen.line([(k * 130 + 20, 880), (k * 130 + 20, 1220)], (70, 66, 90), 4, amp=0.8)
        pen.poly([(-40, 1220), (1120, 1220), (1120, 1960), (-40, 1960)], (120, 86, 64), w=6, amp=0.8)   # floor
        for k in range(8):
            pen.line([(-20, 1290 + k * 85), (1100, 1286 + k * 85)], (96, 68, 50), 3, amp=1.3)
        pen.ell(470, 1260, 330, 44, fill=(98, 70, 54), outline=None, amp=0.5)      # shadow
        pen.poly([(250, 1100), (690, 1100), (720, 1260), (220, 1260)], (176, 160, 150), w=6, amp=0.6)   # plinth
        pen.poly([(230, 1080), (710, 1080), (710, 1110), (230, 1110)], (200, 186, 176), w=6, amp=0.5)
        pen.line([(900, 360), (1010, 360)], (150, 120, 90), 9, amp=0.3)            # coat hook rail
        pen.dot(955, 380, 12, (180, 150, 110))
    return make_sprite(W, H, fn, seed=2, base=img)
HALL = _hall()

def _dunes():
    img = bg_canvas([(0, (250, 196, 140)), (0.45, (252, 220, 170)), (0.55, (236, 184, 120)), (1, (200, 140, 80))],
                    glows=[(800, 420, 260, (255, 250, 220), 0.7)])
    def fn(pen):
        pen.ell(800, 420, 90, 90, fill=(255, 238, 190), w=5, amp=0.5)            # sun
        pen.poly([(-40, 900), (200, 760), (420, 850), (640, 720), (880, 830), (1120, 760), (1120, 1960), (-40, 1960)],
                 (226, 170, 104), w=6, amp=2)
        pen.poly([(-40, 1100), (300, 980), (620, 1060), (900, 960), (1120, 1020), (1120, 1960), (-40, 1960)], SAND, w=6, amp=2)
        for k in range(6):                                            # wind ripples
            y = 1200 + k * 110
            pen.line([(40 + k * 30, y), (300, y - 16), (560, y + 4), (820, y - 14), (1040, y)], SAND_D, 3, amp=1.6)
    return make_sprite(W, H, fn, seed=4, base=img)
DUNES = _dunes()
XLAB = downsample(bg_canvas([(0, (18, 26, 52)), (1, (10, 14, 32))], glows=[(540, 860, 640, (40, 90, 160), 0.6)]), W, H)
BOARD = downsample(bg_canvas([(0, (238, 226, 200)), (1, (210, 192, 160))], glows=[(540, 820, 640, (255, 250, 232), 0.6)]), W, H)

# ------------------------------------------------------------ sprites
RW, RH = 560, 440                                  # feathered raptor, side view facing right, feet at y~410
def raptor(col, dark, variant=0):
    def fn(pen):
        rng = random.Random(variant)
        # tail with feather fringe
        tail = [(170, 190), (60, 150), (8, 140), (6, 160), (60, 186), (176, 246)]
        pen.poly(tail, col, w=6, amp=1)
        for k in range(6):
            x = 20 + k * 26
            pen.line([(x, 150 + k * 6), (x - 18, 132 + k * 5)], dark, 4, amp=0.4)
        # back leg (far)
        pen.poly([(250, 260), (280, 330), (262, 400), (290, 404), (300, 330), (282, 250)], dark, w=5, amp=0.6)
        # body
        pen.ell(250, 216, 110, 64, rot=-8, fill=col, w=6, amp=1)
        # neck + head
        pen.poly([(310, 196), (360, 120), (392, 100), (404, 140), (350, 226)], col, w=6, amp=0.8)
        snout = 470 + variant * 8
        pen.poly([(372, 88), (420, 76), (snout, 96), (snout + 4, 112), (430, 124), (380, 130)], col, w=6, amp=0.7)
        pen.line([(408, 118), (snout - 4, 110)], OUT, 4, amp=0.3)                    # mouth line
        pen.ell(404, 96, 11, 11, fill=(255, 255, 255), w=3, amp=0.2)
        pen.dot(407, 97, 5, OUT)
        if variant % 2 == 0:                                          # crest feathers on species 1 and 3
            for k in range(4):
                pen.line([(370 + k * 8, 86), (350 + k * 6, 56 - k * 4)], dark, 5, amp=0.3)
        else:
            pen.poly([(366, 90), (394, 70), (420, 76), (396, 86)], dark, w=4, amp=0.3)
        # feathered arm/wing
        pen.poly([(300, 210), (352, 236), (360, 292), (340, 286), (330, 300), (312, 284), (296, 296), (286, 240)], dark, w=5, amp=0.7)
        # near leg + sickle claw
        pen.ell(232, 262, 40, 52, fill=col, w=5, amp=0.6)
        pen.poly([(236, 300), (254, 380), (276, 404), (232, 408), (222, 386), (214, 300)], col, w=5, amp=0.6)
        pen.line([(244, 390), (234, 360), (246, 352)], (250, 246, 236), 6, amp=0.2)        # raised claw
        pen.line([(244, 390), (234, 360), (246, 352)], OUT, 2, amp=0.2)
        # belly feather tufts
        for k in range(4):
            pen.line([(180 + k * 34, 268 + rng.uniform(-4, 4)), (174 + k * 34, 290)], dark, 4, amp=0.3)
    return fn
RAP = [[make_sprite(RW, RH, raptor(SP_COLS[i], SP_DARK[i], i), seed=s) for s in (1, 2, 3)] for i in range(4)]

SW, SH = 420, 260                                  # skull, side view facing right
def skull(col, dark, variant=0, xray=False):
    def fn(pen):
        line = XR_L if xray else OUT
        fill = XR if xray else col
        snout = 380 + variant * 10
        pen.poly([(30, 120), (60, 60), (140, 36), (220, 50), (snout, 110), (snout + 6, 130), (300, 150), (180, 168), (70, 170)],
                 fill, outline=line, w=6, amp=0.8)
        hole = (10, 20, 46) if xray else dark
        pen.ell(110, 100, 34, 36, fill=hole, outline=line, w=4, amp=0.5)            # eye socket
        pen.poly([(170, 80), (240, 86), (270, 118), (180, 124)], hole, outline=line, w=4, amp=0.5)   # opening in front of the eye
        pen.ell(snout - 40, 104, 14, 8, fill=hole, outline=line, w=3, amp=0.3)      # nostril
        pen.poly([(70, 176), (300, 160), (360, 156), (300, 186), (90, 200)], fill, outline=line, w=5, amp=0.6)   # jaw
        for k in range(9):                                            # teeth
            x = 120 + k * 24
            if x > snout - 30: break
            pen.poly([(x, 156 - k * 0.8), (x + 8, 174), (x + 14, 154 - k * 0.8)], (250, 248, 236), outline=line, w=2, amp=0.1)
    return fn
SKULL = [[make_sprite(SW, SH, skull(SP_COLS[i], SP_DARK[i], i), seed=s) for s in (1, 2, 3)] for i in range(4)]
FOSSIL = [make_sprite(SW, SH, skull(BONE, BONE_D, 0), seed=s) for s in (1, 2, 3)]
FOSSILS = [[make_sprite(SW, SH, skull(BONE, BONE_D, i), seed=s) for s in (1, 2, 3)] for i in range(4)]
XSK = [make_sprite(SW, SH, skull(BONE, BONE_D, 0, xray=True), seed=s) for s in (1, 2, 3)]

def coat(pen):                                    # canvas 260x420: a denim coat on a hook with a front pocket
    pen.poly([(130, 20), (210, 70), (240, 400), (20, 400), (50, 70)], DENIM, w=6, amp=0.9)
    pen.line([(130, 30), (130, 400)], DENIM_D, 4, amp=0.5)
    pen.poly([(130, 20), (100, 70), (130, 120), (160, 70)], DENIM_D, w=5, amp=0.5)
    for y in (150, 230, 310):
        pen.dot(146, y, 7, (226, 180, 100))
COAT = [make_sprite(260, 420, coat, seed=s) for s in (1, 2, 3)]
def pocket(pen):                                  # canvas 160x120 pocket front
    pen.poly([(10, 10), (150, 10), (146, 100), (80, 114), (14, 100)], DENIM, w=6, amp=0.6)
    pen.line([(16, 24), (144, 24)], (226, 164, 84), 3, amp=0.4)
POCKET = [make_sprite(160, 120, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_coat(img, frame, t, shock=False, bounce=0.0):
    paste(img, COAT[boil(frame)], 955, 560, 0.85)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], 912, 600 + 4 * math.sin(t * 5) - bounce, 0.38)
    paste(img, POCKET[boil(frame)], 912, 652, 0.78)

# ------------------------------------------------------------ raptor group on the plinth
U0 = 0.32                                          # split amount at frame 0 (and the final frame)
OFFS = [(-225, -40), (-75, -6), (75, -6), (225, -40)]

def raptors(img, frame, u, t, scale=0.78):
    """u: 0 = four stacked as one raptor, 1 = fanned out into four"""
    order = [0, 3, 1, 2]
    for i in order:
        dx, dy = OFFS[i]
        x = 520 + dx * u
        y = 900 + dy * u + 6 * math.sin(t * 3 + i * 1.6) * u
        a = 1.0 if i == 1 else clamp(0.25 + u, 0, 1)
        paste(img, RAP[i][boil(frame, off=i)], x, y, scale, rot=2 * math.sin(t * 2 + i) * u, alpha=a)

def hall_scene(tl, frame, u, shock=False, bounce=0.0):
    img = HALL.copy()
    raptors(img, frame, u, tl)
    fuzz_coat(img, frame, tl, shock=shock, bounce=bounce)
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[7] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: one raptor on the plinth wobbles and splits into four
    u = lerp(U0, 1.0, ease_back(seg(tl, 0.9, 2.2), 1.3))
    img = hall_scene(tl, frame, u, shock=tl > 2.2)
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 540, 920)

def s2(tl, frame, sd):        # GOBI DESERT: a row of fossil skulls, ONE SPECIES stamped on them all
    img = DUNES.copy()
    for k in range(4):
        x = 170 + k * 250
        y = 1060 + 12 * math.sin(k * 1.7)
        paste(img, FOSSILS[k][boil(frame, off=k)], x, y, 0.55, rot=-4 + 3 * k)
    rng = random.Random(1)
    for k in range(14):                                       # blowing sand
        ph = (tl * 0.6 + rng.random()) % 1
        ImageDraw.Draw(img).line([(lerp(-60, 1140, ph), 900 + rng.uniform(0, 500)), (lerp(-60, 1140, ph) + 40, 900 + rng.uniform(0, 500))],
                                 fill=(255, 236, 196), width=3)
    st = ease_back(seg(tl, 1.1, 1.5))
    if st > 0.02:                                             # a museum drawer label lands on the row
        d = ImageDraw.Draw(img)
        sc = lerp(1.6, 1.0, st)
        w, h = 560 * sc, 130 * sc
        d.rounded_rectangle([540 - w / 2, 840 - h / 2, 540 + w / 2, 840 + h / 2], 16, fill=(252, 246, 230), outline=OUT, width=7)
        d.text((540, 840), 'ONE SPECIES', font=font(FONT_CAP, int(70 * sc)), fill=(170, 60, 50), anchor='mm')
    overlay(img, 'GOBI DESERT', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # NERVES & VESSELS: x-ray skull, glowing lines trace through it
    img = XLAB.copy()
    cx, cy, sc = 540, 900, 2.1
    paste(img, XSK[boil(frame)], cx, cy, sc)
    d = ImageDraw.Draw(img)
    def P(px, py): return cx + (px - SW / 2) * sc, cy + (py - SH / 2) * sc
    paths = [([(40, 120), (100, 140), (180, 138), (260, 128), (340, 122)], (110, 200, 255)),    # nerve
             ([(60, 150), (140, 152), (220, 146), (300, 142), (370, 128)], (255, 110, 110)),    # vessel
             ([(150, 60), (190, 70), (230, 80), (300, 104)], (255, 110, 110))]
    for k, (pts, col) in enumerate(paths):
        u = ease(seg(tl, 0.3 + k * 0.5, 1.6 + k * 0.5))
        n = max(2, int(len(pts) * u + 0.999))
        sub = [P(*p) for p in pts[:n]]
        if u > 0.02:
            last = sub[-1]
            if n < len(pts) and len(sub) >= 2:
                a, b = P(*pts[n - 2]), P(*pts[n - 1])
                f = (u * len(pts)) % 1 or 1
                sub[-1] = (lerp(a[0], b[0], f), lerp(a[1], b[1], f)); last = sub[-1]
            glow(img, last[0], last[1], 60, col, 0.5)
            d.line(sub, fill=col, width=9, joint='curve')
    for k, (px, py) in enumerate([(140, 50), (220, 52), (300, 112), (80, 172), (200, 166)]):   # bone joints
        a = ease_back(seg(tl, 1.2 + k * 0.25, 1.5 + k * 0.25))
        if a > 0.02:
            x, y = P(px, py)
            d.ellipse([x - 14 * a, y - 14 * a, x + 14 * a, y + 14 * a], fill=HL, outline=OUT, width=3)
    scan = (tl * 0.5) % 1
    d.line([(160 + 760 * scan, 600), (160 + 760 * scan, 1180)], fill=(120, 200, 255), width=4)
    overlay(img, 'NERVES & VESSELS', ease_back(seg(tl, 0.15, 0.45)), size=92)
    return img

def group_pos(k, u):
    rows = [(290, 600), (790, 600), (290, 930), (790, 930)]
    x0, y0 = 540, 780
    return lerp(x0, rows[k][0], u), lerp(y0, rows[k][1], u)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, int(46 * s))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def star(img, x, y, r, a):
    if a <= 0.02: return
    pts = []
    for k in range(10):
        rr = r * a * (1 if k % 2 == 0 else 0.45)
        ang = -math.pi / 2 + k * math.pi / 5
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=HL, outline=OUT)
    d.line(pts + [pts[0]], fill=OUT, width=4)
    if a > 0.6:
        d.text((x, y + 2), 'NEW', font=font(FONT_CAP, int(26 * a)), fill=OUT, anchor='mm')

def s4(tl, frame, sd):        # 4 GROUPS: the skulls slide apart into four colored groups
    img = BOARD.copy()
    u = ease_back(seg(tl, 0.2, 1.2), 1.2)
    for k in range(4):
        x, y = group_pos(k, u)
        col_u = seg(tl, 0.8, 1.6)
        spr = SKULL[k] if col_u > 0.5 else FOSSILS[k]
        paste(img, spr[boil(frame, off=k)], x, y + 4 * math.sin(tl * 3 + k), 0.85)
        if col_u > 0.5:
            tag(img, x, y + 125, str(k + 1), s=0.9)
    overlay(img, '4 GROUPS', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # three RAPTOR tags (two NEW stars), then the fourth gets NEW DINOSAUR and puffs up
    img = BOARD.copy()
    t6 = starts[6] - B[4]
    puff = 1 + 0.18 * ease_back(seg(tl, t6 + 0.2, t6 + 0.6)) * (1 if tl < t6 + 1.6 else lerp(1, 0.6, seg(tl, t6 + 1.6, t6 + 2.0)))
    for k in range(4):
        x, y = group_pos(k, 1.0)
        sc = 0.85 * (puff if k == 3 else 1.0)
        paste(img, SKULL[k][boil(frame, off=k)], x, y + 4 * math.sin(tl * 3 + k), sc)
        if k < 3:
            a = ease_back(seg(tl, 0.2 + k * 0.3, 0.5 + k * 0.3))
            if a > 0.02:
                tag(img, x, y + 125, 'RAPTOR', s=0.9 * a)
            if k in (1, 2):
                star(img, x + 150, y - 90, 62, ease_back(seg(tl, 1.3 + (k - 1) * 0.3, 1.6 + (k - 1) * 0.3)))
        else:
            if tl > t6:
                a = ease_back(seg(tl, t6, t6 + 0.35))
                tag(img, x - 40, y + 125, 'NEW DINOSAUR', col=HL, s=0.85 * a)
                for j in range(4):
                    sparkle(img, x - 160 + j * 110, y - 120 + 30 * math.sin(j), 26 * math.sin(math.pi * seg(tl, t6 + 0.2 + j * 0.1, t6 + 1.0 + j * 0.1)))
    if tl < t6:
        overlay(img, '3 RAPTORS', ease_back(seg(tl, 0.15, 0.45)))
    else:
        overlay(img, 'NEW DINOSAUR', ease_back(seg(tl, t6 + 0.1, t6 + 0.4)))
    return img

def s_last(tl, frame, sd):    # back in the museum hall: the four fold back to the frame-0 pose (loop seam)
    p = tl - sd
    u = lerp(1.0, U0, ease(seg(tl, 0.3, sd - 0.35)))
    img = hall_scene(tl, frame, u, shock=False)
    z = lerp(1.06, 1.0, ease(seg(tl, 0, sd - 0.3)))
    return camera(img, z, 540, 920)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.2, 0.3, 0.6), (A.whoosh(0.7), 0.9, 0.35, 0), (A.boing(), 2.0, 0.2, -0.2)]
    sfx += [(A.wind(2.5), B[1], 0.25, 0), (A.stamp(), B[1] + 1.15, 0.45, 0)]
    for k in range(6):
        sfx.append((A.tick(1500, 0.06, 0.4), B[2] + 0.4 + k * 0.45, 0.2, 0.2))   # scan beeps
    sfx += [(A.chime(880), B[2] + 1.3, 0.2, 0)]
    sfx += [(A.whoosh(0.6), B[3] + 0.2, 0.35, 0)]
    for k in range(4):
        sfx.append((A.pop(), B[3] + 0.9 + k * 0.15, 0.3, -0.4 + k * 0.25))
    for k in range(3):
        sfx.append((A.pop(), B[4] + 0.25 + k * 0.3, 0.3, -0.3 + k * 0.3))
    sfx += [(A.chime(1318.5), B[4] + 1.35, 0.25, 0.2), (A.chime(1568), B[4] + 1.65, 0.25, 0.3)]
    t6 = starts[6]
    sfx += [(A.sparkles(), t6 + 0.2, 0.35, 0.3), (A.boing(), t6 + 0.25, 0.25, 0.3)]
    sfx += [(A.whoosh(0.8, False), B[5], 0.3, 0), (A.rustle(0.4), DUR - 0.4, 0.25, 0.6)]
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
