"""Ep 73 Four Raptors, remade as a template v2 loop (Dec 19, 2026). Ep 58 (Dec 9) got 0 Instagram views.
A PNAS study (Napoli et al., Dec 7 2026; Stony Brook / AMNH) mapped traits that don't change as an animal grows
(where cranial nerves and blood vessels run, how skull bones join) in Gobi Desert fossils filed as Velociraptor mongoliensis,
and split them into four species: V. mongoliensis, two new Velociraptor (V. galtuul, V. djadokhtari) and a new genus
(Pterolestes fenex). Growth changes skull shape, which is why shape alone misled.
Sources: AMNH press release and news blog (Dec 7 2026), National Geographic (Dec 7 2026), Sci.News (Dec 8 2026)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep73'
STYLE = 'lofi'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['NEVER', 'ONE', 'DINOSAUR.'], 1: ['SKULL', 'SHAPES', 'GROW'],
                                                    2: ['NERVES', 'BLOOD', 'VESSELS', 'SAME.'], 3: ['FOUR', 'WAYS.', 'NEW', 'DINOSAUR.'],
                                                    4: ['LEARNED:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'FOUR RAPTORS?!'
CORNER_FUZZ = 'shock'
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


# ------------------------------------------------------------ raptor group on the plinth
U0 = 0.32                                          # split amount at frame 0 (and the final frame)
OFFS = [(-225, -40), (-75, -6), (75, -6), (225, -40)]

def raptors(img, frame, u, t, scale=0.78):
    """u: 0 = four stacked as one raptor, 1 = fanned out into four"""
    order = [0, 3, 1, 2]
    for i in order:
        dx, dy = OFFS[i]
        x = 520 + dx * u
        y = 952 + dy * u + 6 * math.sin(t * 3 + i * 1.6) * u
        a = 1.0 if i == 1 else clamp(0.25 + u, 0, 1)
        paste(img, RAP[i][boil(frame, off=i)], x, y, scale, rot=2 * math.sin(t * 2 + i) * u, alpha=a)

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 0.12, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, DUR]

def hall_scene(tl, frame, t, z):
    img = HALL.copy()
    raptors(img, frame, 1.22, t, scale=0.68)
    return camera(img, z, 540, 920)

def s1(tl, frame, sd):        # FRAME ONE (payoff): four colored raptors side by side on the plinth, bobbing; "?" pops
    img = hall_scene(tl, frame, tl, lerp(1.0, 1.06, ease(seg(tl, 0, sd))))
    q = ease_back(seg(tl, 2.3, 2.6))
    if q > 0.02:
        ImageDraw.Draw(img).text((540, 640), '?', font=font(FONT_CAP, int(150 * q)), fill=HL, anchor='mm', stroke_width=10, stroke_fill=OUT)
    return img

def s2(tl, frame, sd):        # GROWING UP: a baby skull grows into an adult skull and changes shape on the way
    img = BOARD.copy()
    g = ease(seg(tl, 0.2, sd - 0.4))
    sc = lerp(0.42, 1.05, g)
    x, y = 540, 780 - 30 * g
    if g < 0.98:
        paste(img, FOSSILS[2][boil(frame)], x, y, sc, alpha=1 - g)
    if g > 0.02:
        paste(img, FOSSILS[0][boil(frame)], x, y, sc, alpha=g)
    tag(img, 540, 1010, 'BABY' if g < 0.5 else 'ADULT', s=0.95)
    d = ImageDraw.Draw(img)                                    # growth arrow
    d.line([(200, 1110), (200 + 680 * g, 1110)], fill=OUT, width=10)
    if g > 0.05:
        d.polygon([(200 + 680 * g + 34, 1110), (200 + 680 * g, 1086), (200 + 680 * g, 1134)], fill=OUT)
    overlay(img, 'GROWING UP', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # NERVE MAP: x-ray skull, glowing nerve and vessel lines trace through it
    img = XLAB.copy()
    cx, cy, sc = 540, 850, 1.85
    paste(img, XSK[boil(frame)], cx, cy, sc)
    d = ImageDraw.Draw(img)
    def P(px, py): return cx + (px - SW / 2) * sc, cy + (py - SH / 2) * sc
    paths = [([(40, 120), (100, 140), (180, 138), (260, 128), (340, 122)], (110, 200, 255)),    # nerve
             ([(60, 150), (140, 152), (220, 146), (300, 142), (370, 128)], (255, 110, 110)),    # vessel
             ([(150, 60), (190, 70), (230, 80), (300, 104)], (255, 110, 110))]
    for k, (pts, col) in enumerate(paths):
        u = ease(seg(tl, 0.2 + k * 0.35, 1.3 + k * 0.35))
        n = max(2, int(len(pts) * u + 0.999))
        sub = [P(*p) for p in pts[:n]]
        if u > 0.02:
            if n < len(pts) and len(sub) >= 2:
                a, b = P(*pts[n - 2]), P(*pts[n - 1])
                f = (u * len(pts)) % 1 or 1
                sub[-1] = (lerp(a[0], b[0], f), lerp(a[1], b[1], f))
            glow(img, sub[-1][0], sub[-1][1], 60, col, 0.5)
            d.line(sub, fill=col, width=9, joint='curve')
    lock = ease_back(seg(tl, 1.9, 2.25))                        # a padlock stamp: this map stays the same
    if lock > 0.02:
        tag(img, 540, 1140, 'SAME AT ANY AGE', col=HL, s=0.95 * lock)
    scan = (tl * 0.5) % 1
    d.line([(160 + 760 * scan, 600), (160 + 760 * scan, 1180)], fill=(120, 200, 255), width=4)
    overlay(img, 'NERVE MAP', ease_back(seg(tl, 0.15, 0.45)))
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

def s4(tl, frame, sd):        # 4 WAYS: the skulls split into four colored groups; the fourth is tagged NEW DINOSAUR
    img = BOARD.copy()
    u = ease_back(seg(tl, 0.15, 1.0), 1.2)
    col_u = seg(tl, 0.7, 1.3)
    t6 = 2.35
    puff = 1 + 0.18 * ease_back(seg(tl, t6 + 0.1, t6 + 0.5))
    for k in range(4):
        x, y = group_pos(k, u)
        spr = SKULL[k] if col_u > 0.5 else FOSSILS[k]
        paste(img, spr[boil(frame, off=k)], x, y + 4 * math.sin(tl * 3 + k), 0.85 * (puff if k == 3 else 1.0))
        if col_u > 0.5 and not (k == 3 and tl > t6):
            tag(img, x, y + 125, str(k + 1), s=0.9)
    if tl > t6:
        x, y = group_pos(3, 1.0)
        tag(img, x - 40, y + 125, 'NEW DINOSAUR', col=HL, s=0.85 * ease_back(seg(tl, t6, t6 + 0.35)))
        for j in range(4):
            sparkle(img, x - 160 + j * 110, y - 120 + 30 * math.sin(j), 26 * math.sin(math.pi * seg(tl, t6 + 0.2 + j * 0.1, t6 + 1.0 + j * 0.1)))
    if tl < t6:
        overlay(img, '4 WAYS', ease_back(seg(tl, 0.15, 0.45)))
    else:
        overlay(img, 'NEW DINOSAUR', ease_back(seg(tl, t6 + 0.1, t6 + 0.4)))
    return img

def s_last(tl, frame, sd):    # back on the plinth, playing into the exact frame-0 pose (loop seam)
    t = max(0.0, sd - tl)
    return hall_scene(tl, frame, t, lerp(1.06, 1.0, ease(seg(tl, 0, sd))) if sd > 0 else 1.0)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.pop(), 0.15, 0.3, 0), (A.boing(), 2.35, 0.2, 0)]
    sfx += [(A.whoosh(0.6), B[1], 0.3, 0), (A.slurp(), B[1] + 0.4, 0.2, 0)]
    for k in range(5):
        sfx.append((A.tick(1500, 0.06, 0.4), B[2] + 0.3 + k * 0.35, 0.2, 0.2))   # scan beeps
    sfx += [(A.stamp(), B[2] + 1.95, 0.4, 0)]
    sfx += [(A.whoosh(0.6), B[3] + 0.15, 0.35, 0)]
    for k in range(4):
        sfx.append((A.pop(), B[3] + 0.75 + k * 0.15, 0.3, -0.4 + k * 0.25))
    sfx += [(A.sparkles(), B[3] + 2.55, 0.35, 0.3), (A.chime(1318.5), B[3] + 2.4, 0.25, 0.2)]
    sfx += [(A.whoosh(0.8, False), B[4], 0.3, 0)]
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
