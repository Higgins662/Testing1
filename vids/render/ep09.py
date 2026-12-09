"""Ep 09 503 Samples (standard): chemist Georg Steinhauser spent three years collecting 503 samples of navel lint,
including his own. Belly hairs' tiny scales scrape fibers off clothing and the hairs steer them into the navel; shaving
stopped the lint only until the hair grew back.
Sources: Steinhauser, Medical Hypotheses 2009; Fox News (Mar 4 2009); NBC DFW (Mar 9 2009); Mental Floss (Aug 3 2015)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep09'
STYLE = 'folk'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.2, 1: 0.3, 4: 0.3, 5: 0.3},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['3', 'YEARS', 'LINT.'], 1: ['503', 'HIS', 'OWN.'], 2: ['BELLY', 'HAIR.'],
                                                    3: ['SCALES', 'SCRAPE'], 4: ['STEER', 'NAVEL.'], 5: ['SHAVED', 'STOPPED,', 'GREW', 'BACK.'],
                                                    6: ['HERDING', 'SHIRT']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = '503 LINT SAMPLES'
SERIES = None

LINT = (128, 150, 190)
LINT_D = (96, 116, 156)
GLASS = (214, 232, 240)
SKIN = (238, 196, 166)
SKIN_D = (204, 156, 126)
HAIR = (70, 54, 48)
DENIM = (78, 110, 160)
DENIM_D = (58, 86, 130)
WOOD = (150, 104, 70)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _lab():
    img = bg_canvas([(0, (70, 86, 92)), (0.6, (100, 116, 112)), (0.66, (120, 92, 70)), (1, (86, 62, 46))],
                    glows=[(470, 760, 520, (255, 220, 160), 0.5)])
    def fn(pen):
        for k in range(8):                                            # tiles
            pen.line([(0, 300 + k * 110), (1080, 296 + k * 110)], (88, 104, 106), 3, amp=1)
        for k in range(9):
            pen.line([(k * 130 + 40, 300), (k * 130 + 40, 1150)], (88, 104, 106), 3, amp=1)
        pen.poly([(330, 230), (610, 230), (560, 360), (380, 360)], (240, 200, 110), w=6, amp=0.6)   # lamp shade
        pen.line([(470, 0), (470, 230)], OUT, 5, amp=0.3)
        pen.poly([(-40, 1150), (1120, 1150), (1120, 1210), (-40, 1210)], (176, 124, 84), w=6, amp=0.6)   # bench top
        pen.poly([(-40, 1210), (1120, 1210), (1120, 1960), (-40, 1960)], WOOD, w=6, amp=0.8)
        for k in range(6):
            pen.line([(-20, 1290 + k * 110), (1100, 1286 + k * 110)], (120, 82, 54), 3, amp=1.3)
        pen.line([(880, 400), (990, 400)], (150, 120, 90), 9, amp=0.3)        # coat hook
    return make_sprite(W, H, fn, seed=2, base=img)
LAB = _lab()

def _shelves():
    img = bg_canvas([(0, (90, 76, 70)), (1, (60, 50, 46))], glows=[(540, 800, 620, (255, 214, 160), 0.35)])
    def fn(pen):
        for r in range(3):
            y = 700 + r * 230
            pen.poly([(-40, y), (1120, y), (1120, y + 26), (-40, y + 26)], (176, 124, 84), w=5, amp=0.6)
    return make_sprite(W, H, fn, seed=3, base=img)
SHELVES = _shelves()
MICRO = downsample(bg_canvas([(0, (230, 236, 222)), (1, (190, 206, 190))], glows=[(540, 860, 600, (255, 255, 240), 0.6)]), W, H)
SKY = downsample(bg_canvas([(0, (246, 222, 196)), (1, (226, 190, 160))], glows=[(540, 760, 600, (255, 244, 226), 0.6)]), W, H)

# ------------------------------------------------------------ sprites
def jar(pen, label=True):                         # canvas 220x260: glass jar with blue-grey fluff
    pen.poly(rrect(30, 60, 190, 240, 26), GLASS, w=6, amp=0.6)
    pen.poly(rrect(44, 30, 176, 70, 10), (180, 150, 110), w=5, amp=0.5)
    for k in range(7):
        pen.ell(70 + (k % 4) * 28, 196 - (k // 4) * 30 + 6 * math.sin(k), 30, 22, fill=LINT if k % 2 else LINT_D, w=3, amp=2.5)
    pen.line([(56, 90), (56, 200)], (255, 255, 255), 6, amp=0.3)
    if label:
        pen.poly(rrect(62, 110, 158, 150, 6), (252, 246, 226), w=3, amp=0.3)
JAR = [make_sprite(220, 260, jar, seed=s) for s in (1, 2, 3)]
SJAR = [make_sprite(220, 260, lambda p: jar(p, True), seed=s) for s in (4, 5, 6)]

def mag(pen):                                     # canvas 300x300 magnifying glass, no hands
    pen.line([(190, 190), (280, 280)], (120, 80, 50), 22, amp=0.3)
    pen.ell(120, 120, 96, 96, fill=(210, 236, 250), w=10, amp=0.4)
    pen.line([(70, 80), (100, 60)], (255, 255, 255), 8, amp=0.2)
MAG = [make_sprite(300, 300, mag, seed=s) for s in (1, 2, 3)]

def coat(pen):                                    # lab coat on a hook, canvas 260x420
    pen.poly([(130, 20), (210, 70), (240, 400), (20, 400), (50, 70)], (244, 244, 238), w=6, amp=0.9)
    pen.line([(130, 30), (130, 400)], (200, 200, 196), 4, amp=0.5)
    pen.poly([(130, 20), (100, 70), (130, 120), (160, 70)], (220, 220, 214), w=5, amp=0.5)
COAT = [make_sprite(260, 420, coat, seed=s) for s in (1, 2, 3)]
def pocket(pen):
    pen.poly([(10, 10), (150, 10), (146, 100), (80, 114), (14, 100)], DENIM, w=6, amp=0.6)
    pen.line([(16, 24), (144, 24)], (226, 164, 84), 3, amp=0.4)
POCKET = [make_sprite(160, 120, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_coat(img, frame, t, shock=False, bounce=0.0, x=935, y=620):
    paste(img, COAT[boil(frame)], x, y, 0.9)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x - 40, y + 40 + 4 * math.sin(t * 5) - bounce, 0.4)
    paste(img, POCKET[boil(frame)], x - 40, y + 94, 0.8)

def fluff(img, x, y, r, col=LINT, a=1.0):
    if a <= 0.02: return
    d = ImageDraw.Draw(img)
    for k in range(6):
        ang = k * 1.05
        cx, cy = x + r * 0.55 * math.cos(ang), y + r * 0.45 * math.sin(ang)
        d.ellipse([cx - r * 0.55 * a, cy - r * 0.5 * a, cx + r * 0.55 * a, cy + r * 0.5 * a], fill=OUT)
    for k in range(6):
        ang = k * 1.05
        cx, cy = x + r * 0.55 * math.cos(ang), y + r * 0.45 * math.sin(ang)
        d.ellipse([cx - r * 0.5 * a, cy - r * 0.45 * a, cx + r * 0.5 * a, cy + r * 0.45 * a], fill=col)

# belly: a big cartoon tummy with a navel at (540, 900)
NX, NY = 540, 880
def belly(pen, hairs=True):
    pen.ell(540, 1000, 560, 520, fill=SKIN, w=7, amp=1.5)
    pen.ell(NX, NY, 46, 30, fill=(150, 96, 80), w=5, amp=0.5)
    pen.ell(NX, NY + 6, 28, 14, fill=(110, 66, 56), outline=None, amp=0.3)
    if hairs:
        rng = random.Random(4)
        for ring in range(3):
            n = 10 + ring * 6
            rr = 130 + ring * 110
            for k in range(n):
                a = k / n * 6.283 + ring * 0.3
                x, y = NX + rr * math.cos(a), NY + rr * 0.7 * math.sin(a)
                ta = a + math.pi / 2 + 0.6                         # curl toward the navel (spiral)
                pen.line([(x, y), (x + 26 * math.cos(ta) - 10 * math.cos(a), y + 26 * math.sin(ta) * 0.7 - 10 * math.sin(a) * 0.7)],
                         HAIR, 4, amp=0.4)
BELLY = [make_sprite(W, H, belly, seed=s) for s in (1, 2, 3)]
BELLY0 = [make_sprite(W, H, lambda p: belly(p, False), seed=s) for s in (1, 2, 3)]

def razor(pen):                                   # canvas 300x160, no hands
    pen.poly(rrect(10, 60, 200, 100, 16), (90, 150, 200), w=5, amp=0.4)
    pen.poly(rrect(190, 20, 240, 140, 10), (220, 226, 236), w=5, amp=0.4)
    pen.line([(244, 30), (244, 130)], (160, 166, 176), 4, amp=0.2)
RAZOR = [make_sprite(300, 160, razor, seed=s) for s in (1, 2, 3)]

def dog(pen):                                     # tiny sheepdog-hair: canvas 160x130
    pen.ell(80, 80, 56, 36, fill=(250, 248, 240), w=5, amp=1)
    pen.ell(64, 70, 22, 18, fill=HAIR, outline=None, amp=0.5)
    pen.ell(128, 60, 26, 24, fill=(250, 248, 240), w=5, amp=0.6)
    pen.ell(142, 50, 10, 14, fill=HAIR, w=3, amp=0.3)
    pen.dot(132, 58, 4, OUT); pen.dot(152, 66, 5, OUT)
    for x in (50, 74, 96, 114):
        pen.line([(x, 108), (x, 124)], OUT, 6, amp=0.2)
    pen.line([(24, 76), (8, 60)], HAIR, 8, amp=0.3)
DOG = [make_sprite(160, 130, dog, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 0.12, starts[2] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a jar of lint spins under a swinging magnifying glass
    img = LAB.copy()
    paste(img, JAR[boil(frame)], 470, 980 - 12 * abs(math.sin(tl * 3)), 1.7, rot=6 * math.sin(tl * 2.6))
    a = math.sin(tl * 1.8)
    paste(img, MAG[boil(frame)], 470 + 170 * a, 700 + 24 * math.cos(tl * 3.6), 1.15, rot=-20 * a)
    sparkle(img, 470 + 170 * a - 40, 660, 24 * abs(math.sin(tl * 4)))
    for k in range(3):                                         # little jars lined up
        paste(img, JAR[boil(frame, off=k)], 120 + k * 120 if k < 2 else 760, 1100, 0.5)
    fuzz_coat(img, frame, tl, shock=True)
    return camera(img, lerp(1.08, 1.0, ease(seg(tl, 0, sd))), 520, 900)

def s2(tl, frame, sd):        # 503 SAMPLES: shelves fill with jars as a counter ticks up
    img = SHELVES.copy()
    n_show = int(ease(seg(tl, 0.0, sd - 0.4)) * 30)
    k = 0
    for r in range(3):
        y = 700 + r * 230 - 92
        for c in range(10):
            if k < n_show:
                paste(img, SJAR[(k + boil(frame)) % 3], 70 + c * 105, y, 0.42)
            k += 1
    cnt = int(ease(seg(tl, 0.0, sd - 0.3)) * 503)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([340, 400, 740, 530], 22, fill=(36, 30, 34), outline=OUT, width=7)
    d.text((540, 466), f'{cnt:03d}', font=font(FONT_CAP, 104), fill=(255, 120, 90), anchor='mm')
    overlay(img, '503 SAMPLES', ease_back(seg(tl, 0.15, 0.45)), y=250)
    return img

def scale_hair(img, x0, y0, x1, y1, t, w=70):
    d = ImageDraw.Draw(img)
    d.line([(x0, y0), (x1, y1)], fill=OUT, width=w + 10)
    d.line([(x0, y0), (x1, y1)], fill=(96, 74, 64), width=w)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    px, py = -uy, ux
    for k in range(int(L / 46)):                               # scales like shingles
        cx, cy = x0 + ux * (k * 46 + 20), y0 + uy * (k * 46 + 20)
        d.line([(cx + px * w * 0.45, cy + py * w * 0.45), (cx + ux * 24, cy + uy * 24), (cx - px * w * 0.45, cy - py * w * 0.45)],
               fill=(150, 118, 100), width=6)

def s3(tl, frame, sd):        # BELLY HAIR: microscope view, a scaly hair scrapes fibers off the shirt weave
    img = MICRO.copy()
    d = ImageDraw.Draw(img)
    for k in range(9):                                         # fabric weave
        y = 980 + k * 40
        d.line([(0, y), (1080, y + 6 * math.sin(k))], fill=(110, 140, 196), width=22)
    for k in range(14):
        x = 40 + k * 76
        d.line([(x, 960), (x + 4, 1320)], fill=(90, 120, 176), width=14)
    swing = math.sin(tl * 2.4)
    hx = 540 + 180 * swing
    scale_hair(img, 540, 420, hx, 980, tl)
    rng = random.Random(7)
    for k in range(10):                                        # scraped fibers drifting up
        ph = (tl * 0.6 + rng.random()) % 1
        if tl < 0.5: continue
        x = hx + rng.uniform(-200, 200) + 40 * math.sin(ph * 6 + k)
        y = lerp(960, 560, ph)
        d.line([(x, y), (x + 30 * math.cos(k), y - 24 * math.sin(k + 1))], fill=(110, 140, 196), width=7)
    d.ellipse([20, 360, 1060, 1400], outline=(40, 40, 40), width=34)     # microscope ring
    overlay(img, 'BELLY HAIR', ease_back(seg(tl, 0.15, 0.45)))
    return img

def swirl_fibers(img, tl, active=1.0, n=14, r0=420):
    for k in range(n):
        ph = (tl * 0.35 + k / n) % 1
        ang = k * 2.4 + ph * 5
        rr = r0 * (1 - ph)
        fluff(img, NX + rr * math.cos(ang), NY + rr * 0.7 * math.sin(ang), 20 + 8 * (1 - ph), a=active * clamp(1.4 - ph, 0, 1))

def s4(tl, frame, sd):        # INTO THE NAVEL: hairs in rings steer the fibers in
    img = SKY.copy()
    paste(img, BELLY[boil(frame)], 540, 960, 1.0)
    swirl_fibers(img, tl)
    overlay(img, 'INTO THE NAVEL', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # SHAVED: NO LINT, until the hair boings back
    img = SKY.copy()
    sweep = seg(tl, 0.2, 1.3)
    grow = seg(tl, sd - 1.1, sd - 0.5)
    shaved = sweep >= 1 and grow <= 0
    if sweep < 1:
        paste(img, BELLY[boil(frame)], 540, 960, 1.0)
        x = lerp(-150, 1230, sweep)
        cover = ImageDraw.Draw(img)
        # shaved strip behind the razor: redraw clean belly on the left of x
        clean = BELLY0[boil(frame)].crop((0, 0, int(clamp(x, 0, W)), H))
        img.alpha_composite(clean, (0, int(960 - H / 2)) if False else (0, 0))
        paste(img, RAZOR[boil(frame)], x, 900 + 40 * math.sin(tl * 9), 1.3)
    elif grow <= 0:
        paste(img, BELLY0[boil(frame)], 540, 960, 1.0)
        sparkle(img, NX + 60, NY - 40, 26 * abs(math.sin(tl * 4)))
    else:
        paste(img, BELLY0[boil(frame)], 540, 960, 1.0)
        b = ease_back(grow, 2.5)
        tmp = BELLY[boil(frame)].copy()
        img.alpha_composite(tmp) if b >= 0.98 else img.alpha_composite(Image.blend(BELLY0[boil(frame)], tmp, clamp(b, 0, 1)))
        swirl_fibers(img, tl, active=b, n=8)
    if tl < sd - 1.1:
        overlay(img, 'SHAVED: NO LINT', ease_back(seg(tl, 0.15, 0.45)), size=96)
    else:
        overlay(img, 'GREW BACK', ease_back(seg(tl, sd - 1.0, sd - 0.7)))
    return img

def s6(tl, frame, sd):        # HERDING YOUR SHIRT: sheepdog hairs herd fluff into the navel; the Fuzz bounces
    img = SKY.copy()
    paste(img, BELLY0[boil(frame)], 540, 960, 1.0)
    for k in range(5):
        ph = (tl * 0.3 + k / 5) % 1
        ang = 0.4 + k * 1.25
        rr = lerp(380, 40, ease(ph))
        fx, fy = NX + rr * math.cos(ang), NY + rr * 0.7 * math.sin(ang)
        fluff(img, fx, fy, 34, a=clamp(1.3 - ph, 0, 1))
        dx, dy = NX + (rr + 120) * math.cos(ang + 0.25), NY + (rr + 120) * 0.7 * math.sin(ang + 0.25)
        paste(img, DOG[boil(frame, off=k)], dx, dy - 10 * abs(math.sin(tl * 9 + k)), 0.75, flip=math.cos(ang) > 0)
    fuzz_coat(img, frame, tl, shock=False, bounce=abs(math.sin(tl * 4.4)) * 24 * seg(tl, 1.0, 1.4), x=935, y=470)
    overlay(img, 'HERDING YOUR SHIRT', ease_back(seg(tl, 0.15, 0.45)), size=88)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.2, 0.35, 0.6), (A.whoosh(0.5), 0.6, 0.25, 0), (A.boing(), 2.4, 0.2, 0.4)]
    for k in range(14):
        sfx.append((A.tick(1000 + k * 20, 0.05, 0.4), B[1] + 0.1 + k * 0.28, 0.2, -0.2))     # counter
    sfx += [(A.chime(1046.5), B[2] - 0.3, 0.25, 0)]
    sfx += [(A.scribble(1.2), B[2] + 0.4, 0.25, 0), (A.scribble(1.0), B[2] + 2.0, 0.2, 0)]
    sfx += [(A.whoosh(0.8), B[3] + 0.1, 0.3, 0)]
    sfx += [(A.engine(1.2, 140), B[4] + 0.2, 0.2, 0), (A.sparkles(), B[4] + 1.5, 0.3, 0.3), (A.boing(), B[5] - 1.05, 0.35, 0)]
    sfx += [(A.flutter(0.6), B[5] + 0.3, 0.25, -0.3), (A.pop(), END_TAG, 0.4, 0)]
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
