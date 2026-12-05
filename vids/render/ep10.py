"""Ep 10 Dust Isn't You (loop): one modeling study of Midwestern U.S. homes estimated that over 60 percent of house dust
originates outdoors (soil tracked in on shoes, airborne particles drifting in); dead skin is in the mix but isn't most of it.
Source: ACS release on Layton & Beamer, Environmental Science & Technology (2009); NPR "The Dirt On Dust" (Nov 16, 2009)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep10'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.12, 1: 0.32, 3: 0.3, 4: 0.3, 5: 0.14, 6: 0.32},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['DEAD', 'SKIN.'], 1: ['MYTH.'], 2: ['MIDWEST'], 3: ['60%', 'OUTSIDE.'],
                                                    4: ['SHOES.', 'DOOR.'], 5: ['TOO.'], 6: ['MAIN', 'CHARACTER.'], 7: ['JUST', 'KNOW:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "IT'S NOT DEAD SKIN"

DUSTC = (190, 180, 170)
DUST_D = (150, 140, 132)
WALL = (214, 196, 170)
WALL_D = (190, 170, 146)
FLOOR = (150, 110, 80)
FLOOR_D = (120, 86, 62)
SOFA = (118, 96, 132)
SOFA_D = (88, 70, 102)
SKIN = (246, 206, 196)
SOIL = (132, 96, 66)
FIBER = (90, 130, 190)
DENIM = (78, 110, 160)
GREEN = (120, 160, 96)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _under_sofa():
    img = bg_canvas([(0, (120, 100, 110)), (0.5, (170, 140, 130)), (1, (110, 80, 64))],
                    glows=[(880, 700, 520, (255, 220, 170), 0.45)])
    def fn(pen):
        pen.poly([(-20, -20), (1100, -20), (1100, 1220), (-20, 1220)], WALL, outline=None, amp=0)
        for k in range(8):
            pen.line([(k * 150 + 40, 0), (k * 150 + 40, 1200)], WALL_D, 3, amp=0.6)            # wallpaper stripes
        pen.poly([(-20, 1160), (1100, 1160), (1100, 1220), (-20, 1220)], (236, 224, 204), w=4, amp=0.6)   # baseboard
        pen.poly([(-20, 1220), (1100, 1220), (1100, 1960), (-20, 1960)], FLOOR, w=5, amp=0.8)
        for k in range(7):
            y = 1260 + k * 100
            pen.line([(-20, y), (1100, y)], FLOOR_D, 4, amp=0.8)
            for j in range(3):
                x = (k * 230 + j * 410) % 1100
                pen.line([(x, y - 100), (x, y)], FLOOR_D, 3, amp=0.4)
        # the sofa: body high up, legs down to the floor, dark gap beneath
        pen.poly([(-60, 380), (1140, 380), (1140, 900), (-60, 900)], SOFA, w=7, amp=1.4)
        pen.poly([(-60, 860), (1140, 860), (1140, 940), (-60, 940)], SOFA_D, w=6, amp=1.0)            # skirt
        for k in range(12):
            x = k * 100 - 30
            pen.line([(x, 870), (x + 50, 930)], (70, 56, 84), 3, amp=0.4)
        pen.poly([(-60, 940), (1140, 940), (1140, 1240), (-60, 1240)], (54, 42, 52), outline=None, amp=0)  # shadow gap
        for x in (60, 1000):
            pen.poly([(x - 26, 936), (x + 26, 936), (x + 18, 1236), (x - 18, 1236)], (96, 70, 52), w=5, amp=0.5)
        for k in range(6):
            pen.ell(150 + k * 160, 640, 70, 18, fill=None, outline=SOFA_D, w=4, amp=0.8)         # tufting
    return make_sprite(W, H, fn, seed=3, base=img)
UNDER = _under_sofa()

def _room():
    img = bg_canvas([(0, (220, 200, 176)), (1, (200, 176, 150))], glows=[(300, 600, 500, (255, 236, 200), 0.4)])
    def fn(pen):
        pen.poly([(-20, 1220), (1100, 1220), (1100, 1960), (-20, 1960)], FLOOR, w=5, amp=0.8)
        for k in range(7):
            pen.line([(-20, 1260 + k * 100), (1100, 1260 + k * 100)], FLOOR_D, 4, amp=0.8)
        pen.poly([(-20, 1160), (1100, 1160), (1100, 1220), (-20, 1220)], (236, 224, 204), w=4, amp=0.6)
        pen.poly(rrect(110, 480, 470, 900, 12), (170, 210, 236), w=8, amp=0.8)                    # window
        pen.line([(290, 480), (290, 900)], OUT, 6, amp=0.4); pen.line([(110, 690), (470, 690)], OUT, 6, amp=0.4)
        pen.ell(220, 580, 50, 30, fill=(246, 246, 250), outline=None, amp=0.8)                    # cloud
        pen.poly([(110, 830), (220, 760), (330, 800), (470, 750), (470, 900), (110, 900)], (140, 180, 120), outline=None, amp=0.8)
        pen.poly(rrect(620, 440, 940, 1200, 10), (156, 112, 84), w=8, amp=0.8)                    # door frame (opening)
        pen.poly(rrect(640, 460, 920, 1200, 6), (190, 220, 200), outline=None, amp=0.4)           # outside through the door
        pen.poly([(640, 1000), (920, 980), (920, 1200), (640, 1200)], (130, 170, 100), outline=None, amp=0.8)
    return make_sprite(W, H, fn, seed=4, base=img)
ROOM = _room()

LAB = downsample(bg_canvas([(0, (236, 226, 206)), (1, (214, 200, 178))], glows=[(540, 820, 600, (255, 246, 222), 0.5)]), W, H)

# ------------------------------------------------------------ sprites
def dust_bunny(pen, mood='huff'):          # canvas 420x360, sits on the floor at y ~ 320
    rng = random.Random(11)
    pts = []
    for i in range(54):
        a = 2 * math.pi * i / 54
        r = (150 if i % 2 == 0 else 128) + rng.uniform(-8, 8)
        pts.append((210 + r * math.cos(a), 210 + 0.78 * r * math.sin(a)))
    for ex in (-1, 1):                     # fluffy bunny ears
        ep = []
        for i in range(18):
            a = 2 * math.pi * i / 18
            r = 1 if i % 2 == 0 else 0.82
            ep.append((210 + ex * 70 + 30 * r * math.cos(a), 70 + 64 * r * math.sin(a)))
        pen.poly(ep, DUSTC, w=5, amp=1.0)
    pen.poly(pts, DUSTC, w=5, amp=1.2)
    for i in range(16):                    # fluff strokes and bits
        x, y = rng.uniform(100, 320), rng.uniform(150, 300)
        pen.line([(x, y), (x + rng.uniform(-14, 14), y + rng.uniform(-10, 10))], DUST_D, 3, amp=0.3)
    for (x, y, c) in ((120, 260, SOIL), (300, 280, SOIL), (250, 300, (110, 150, 200)), (160, 180, SOIL), (330, 210, (230, 200, 190))):
        pen.dot(x, y, 6, c)
    pen.line([(280, 150), (300, 170), (290, 190), (310, 205)], FIBER, 4, amp=0.3)
    # face
    pen.ell(170, 200, 20, 22, fill=(255, 255, 255), w=4, amp=0.3); pen.ell(250, 200, 20, 22, fill=(255, 255, 255), w=4, amp=0.3)
    pen.dot(174, 206, 9, OUT); pen.dot(246, 206, 9, OUT)
    if mood == 'huff':
        pen.line([(146, 168), (190, 182)], OUT, 6, amp=0.2); pen.line([(274, 168), (230, 182)], OUT, 6, amp=0.2)   # cross brows
        pen.line([(194, 252), (210, 244), (226, 252)], OUT, 4, amp=0.2)
    else:
        pen.line([(150, 172), (190, 166)], OUT, 5, amp=0.2); pen.line([(270, 172), (230, 166)], OUT, 5, amp=0.2)
        pen.line([(190, 244), (210, 258), (230, 244)], OUT, 4, amp=0.2)
    pen.ell(150, 238, 14, 8, fill=(230, 170, 170), outline=None, amp=0.2); pen.ell(270, 238, 14, 8, fill=(230, 170, 170), outline=None, amp=0.2)
BUNNY = [make_sprite(420, 360, dust_bunny, seed=s) for s in (1, 2, 3)]
BUNNY_H = [make_sprite(420, 360, lambda p: dust_bunny(p, 'happy'), seed=s) for s in (1, 2, 3)]

def flake(pen):                            # a little skin flake character, canvas 160x140
    pen.poly([(20, 70), (50, 30), (100, 24), (140, 56), (130, 104), (80, 120), (34, 106)], SKIN, w=4, amp=1.0)
    pen.dot(66, 66, 6, OUT); pen.dot(96, 66, 6, OUT)
    pen.line([(70, 90), (82, 86), (94, 90)], OUT, 3, amp=0.2)
FLAKE = [make_sprite(160, 140, flake, seed=s) for s in (1, 2, 3)]

def grain(pen, col=SOIL):                  # soil grain character, canvas 160x150
    pen.poly([(24, 90), (40, 40), (90, 22), (136, 50), (140, 104), (96, 130), (44, 124)], col, w=5, amp=1.2)
    pen.dot(70, 72, 7, OUT); pen.dot(104, 72, 7, OUT)
    pen.line([(74, 98), (88, 106), (102, 98)], OUT, 4, amp=0.2)
GRAIN_S = [make_sprite(160, 150, grain, seed=s) for s in (1, 2, 3)]
SPECK = [make_sprite(160, 150, lambda p: grain(p, (170, 150, 120)), seed=s) for s in (4, 5, 6)]

def fiber(pen):                            # a curly carpet fiber character, canvas 200x160
    pts = [(20 + i * 8, 80 + 34 * math.sin(i * 0.7)) for i in range(21)]
    pen.line(pts, OUT, 16, amp=0.3); pen.line(pts, FIBER, 10, amp=0.3)
    pen.ell(150, 60, 22, 20, fill=FIBER, w=4, amp=0.3)
    pen.dot(144, 56, 4, OUT); pen.dot(158, 56, 4, OUT)
FIBER_S = [make_sprite(200, 160, fiber, seed=s) for s in (1, 2, 3)]

def magnifier(pen):                        # canvas 300x300
    pen.line([(190, 190), (280, 280)], (120, 84, 60), 22, amp=0.3)
    pen.ell(130, 130, 92, 92, fill=(210, 236, 246), w=10, amp=0.5)
    pen.line([(80, 100), (110, 72)], (255, 255, 255), 8, amp=0.2)
MAG = [make_sprite(300, 300, magnifier, seed=s) for s in (1, 2, 3)]

def boot(pen):                             # side view, toe right, canvas 360x320
    pen.poly([(90, 20), (190, 20), (196, 190), (320, 214), (336, 270), (60, 270), (70, 150)], (110, 80, 60), w=6, amp=0.8)
    pen.poly([(56, 262), (340, 262), (340, 296), (56, 296)], (60, 46, 40), w=5, amp=0.6)
    for k in range(4):
        pen.line([(100, 60 + k * 30), (180, 60 + k * 30)], (200, 180, 140), 4, amp=0.3)
    for x in (110, 200, 290):
        pen.ell(x, 286, 22, 10, fill=SOIL, outline=None, amp=0.5)
BOOT = [make_sprite(360, 320, boot, seed=s) for s in (1, 2, 3)]

def frame_spr(pen):                        # photo frame border, canvas 860x700
    pen.poly(rrect(10, 10, 850, 690, 18), None, (150, 110, 70), w=30, amp=0.8)
    pen.poly(rrect(10, 10, 850, 690, 18), None, OUT, w=5, amp=0.8)
    pen.poly(rrect(42, 42, 818, 658, 8), None, OUT, w=4, amp=0.6)
FRAME = [make_sprite(860, 700, frame_spr, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ the loop pose (hook scene)
BX, BY = 480, 1120
MOTES = [(random.Random(i).uniform(560, 1060), random.Random(i + 50).uniform(0, 1), random.Random(i + 90).uniform(0.03, 0.07))
         for i in range(16)]
def hook_scene(p, frame):
    img = UNDER.copy()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon([(1100, 860), (1100, 1240), (500, 1240), (760, 940)], fill=(255, 226, 170, 40))   # lamp light
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for i, (x0, y0, sp) in enumerate(MOTES):                     # dust motes drifting in the light (periodic in p)
        y = 960 + ((y0 + sp * p) % 1.0) * 270
        x = x0 + 14 * math.sin(p * 1.3 + i)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 240, 210))
    puff = 1.0 + 0.05 * math.sin(p * 4.0)
    shake_x = 8 * math.sin(p * 9.0) * (0.5 + 0.5 * math.sin(p * 1.1))
    paste(img, BUNNY[boil(frame)], BX + shake_x, BY - 20 * (puff - 1) * 10 - 20, 1.12 * puff)
    paste(img, FUZZ_W[boil(frame)], 850, 1100 + 6 * math.sin(p * 4.5), 0.46)
    paste(img, POCKET[boil(frame)], 850, 1168, 0.62)
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[7] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: under the sofa, the dust bunny huffs, offended; the Fuzz peeks from a pocket
    img = hook_scene(tl, frame)
    if tl > starts[1] - 0.1:                                       # "That's a myth": a skin-flake sign gets stamped out
        u = ease_back(seg(tl, starts[1] - 0.1, starts[1] + 0.2))
        paste(img, FLAKE[boil(frame)], BX + 170, BY - 190, 0.9 * u)
        c = ease(seg(tl, starts[1] + 0.15, starts[1] + 0.45))
        if c > 0:
            d = ImageDraw.Draw(img)
            cx, cy, L = BX + 170, BY - 190, 70
            d.line([(cx - L, cy - L), (cx - L + 2 * L * c, cy - L + 2 * L * c)], fill=(220, 60, 60), width=16)
            d.line([(cx + L, cy - L), (cx + L - 2 * L * c, cy - L + 2 * L * c)], fill=(220, 60, 60), width=16)
    return camera(img, 1.0 + 0.06 * ease(seg(tl, 1.0, sd)), 540, 1000)

def s2(tl, frame, sd):        # ONE STUDY: a magnifying glass sweeps over a dust pile in a cozy room
    img = ROOM.copy()
    paste(img, BUNNY[boil(frame)], 400, 1130, 0.75)
    a = tl * 1.6
    mx, my = 400 + 170 * math.sin(a), 1040 + 60 * math.sin(a * 2)
    paste(img, MAG[boil(frame)], mx, my, 1.0)
    for k in range(4):
        sparkle(img, mx - 40 + 30 * k, my - 60, 14 * abs(math.sin(tl * 4 + k)))
    overlay(img, 'MIDWEST HOMES', ease_back(seg(tl, 0.25, 0.55)), size=100)
    return img

def s3(tl, frame, sd):        # 60%+ OUTSIDE: a pie chart swirls together from the dust; the OUTSIDE slice grows past 60%
    img = LAB.copy()
    cx, cy, r = 540, 860, 300
    grow = ease(seg(tl, 0.2, 1.6))
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=OUT)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(236, 228, 214))
    out_deg = 360 * 0.62 * grow
    if out_deg > 1:
        d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + out_deg, fill=(150, 116, 80), outline=OUT, width=6)
    rest = 360 - 360 * 0.62
    if grow > 0.95:
        u = seg(tl, 1.6, 2.2)
        d.pieslice([cx - r, cy - r, cx + r, cy + r], -90 + 360 * 0.62, -90 + 360 * 0.62 + rest * 0.6 * u, fill=FIBER, outline=OUT, width=6)
        d.pieslice([cx - r, cy - r, cx + r, cy + r], -90 + 360 * 0.62 + rest * 0.6 * u, -90 + 360 * 0.62 + rest * u, fill=SKIN, outline=OUT, width=6)
    for k in range(12):                                            # dust swirling in
        a = k * 0.52 + tl * 2.2
        rr = lerp(560, 330, ease(seg(tl, 0, 1.4)))
        if tl < 1.6:
            paste(img, SPECK[boil(frame, off=k)], cx + rr * math.cos(a), cy + rr * math.sin(a), 0.35)
    if grow > 0.6:
        la = math.radians(-90 + out_deg / 2)
        tx, ty = cx + 0.55 * r * math.cos(la), cy + 0.55 * r * math.sin(la)
        d.text((tx, ty), 'OUTSIDE', font=font(FONT_CAP, 56), fill=(255, 246, 226), anchor='mm', stroke_width=6, stroke_fill=OUT)
    if tl > 2.0:
        u = ease_back(seg(tl, 2.0, 2.3))
        paste(img, FLAKE[boil(frame)], cx - 230, cy - 270, 0.6 * u)
        paste(img, FIBER_S[boil(frame)], cx - 300, cy - 160, 0.55 * u)
    overlay(img, '60%+ OUTSIDE', ease_back(seg(tl, 0.25, 0.55)))
    return img

def s4(tl, frame, sd):        # SHOES + AIR: a muddy boot steps in through the door; particles drift in on a breeze
    img = ROOM.copy()
    step = ease(seg(tl, 0.2, 1.4))
    bx = lerp(980, 640, step)
    by = 1110 - 70 * math.sin(math.pi * seg(tl, 0.2, 1.4))
    for k in range(int(seg(tl, 0.9, 2.6) * 7)):                    # soil specks left behind
        x = 760 - k * 70
        ImageDraw.Draw(img).ellipse([x - 14, 1206 - 6, x + 14, 1206 + 6], fill=SOIL, outline=OUT, width=2)
    paste(img, BOOT[boil(frame)], bx, by, 0.9, flip=True)
    rng = random.Random(3)
    for k in range(18):                                            # sparkly particles drifting in through door and window
        ph = (tl * 0.35 + k / 18) % 1.0
        sx = (920 if k % 2 else 470) - ph * (700 if k % 2 else 360)
        sy = (700 if k % 2 else 640) + rng.uniform(-200, 200) + 40 * math.sin(ph * 8 + k)
        sparkle(img, sx, sy, 10 + 6 * math.sin(ph * 6), alpha=0.85, color=(255, 236, 200))
    overlay(img, 'SHOES + AIR', ease_back(seg(tl, 0.25, 0.55)))
    return img

def s5(tl, frame, sd):        # NOT THE STAR: a dust family photo; one little skin flake squeezed into the back row; flash
    img = LAB.copy()
    fx, fy = 540, 900
    lay = [(SPECK, 320, 760, 0.8), (FLAKE, 545, 770, 0.55), (FIBER_S, 760, 760, 0.85)]
    fl_y = 770 - 22 * abs(math.sin(tl * 5)) * seg(tl, 0.3, sd)     # the flake hops to be seen
    for i, (spr, x, y, sc) in enumerate(lay):
        paste(img, spr[boil(frame, off=i)], x, fl_y if spr is FLAKE else y, sc)
    front = [(GRAIN_S, 280, 960, 1.15), (BUNNY_H, 540, 960, 0.75), (GRAIN_S, 800, 960, 1.15)]
    for i, (spr, x, y, sc) in enumerate(front):
        paste(img, spr[boil(frame, off=i + 3)], x, y + 6 * math.sin(tl * 3 + i), sc, flip=i == 2)
    paste(img, FRAME[boil(frame)], fx, fy, 1.0)
    flash = seg(tl, 0.55, 0.62) * (1 - seg(tl, 0.62, 1.0))
    if flash > 0:
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * flash))))
    overlay(img, 'NOT THE STAR', ease_back(seg(tl, starts[6] - B[4] - 0.05, starts[6] - B[4] + 0.25)))
    if tl < starts[6] - B[4] - 0.05:
        overlay(img, "SKIN'S IN TOO", ease_back(seg(tl, 0.25, 0.55)) * 0.9, size=96)
    return img

def s6(tl, frame, sd):        # JUST KNOW: back under the sofa; the camera settles onto exactly frame 0
    p = tl - sd
    img = hook_scene(p, frame)
    overlay(img, 'JUST KNOW', ease_back(seg(tl, 0.2, 0.5)) * (1 - ease(seg(tl, sd - 0.9, sd - 0.55))))
    return camera(img, lerp(1.15, 1.0, ease(seg(tl, 0.0, sd - 0.3))), 540, 1000)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.4, 0.5), (A.scribble(0.3), 0.3, 0.25, -0.2), (A.boing(), 1.0, 0.2, -0.1),
           (A.pop(), starts[1] - 0.05, 0.35, 0.2), (A.scribble(0.3), starts[1] + 0.2, 0.3, 0.2)]
    sfx += [(A.whoosh(0.6), B[1] + 0.1, 0.3, 0), (A.sparkles(), B[1] + 0.5, 0.25, -0.2), (A.tick(900, 0.05, 0.4), B[1] + 1.2, 0.25, 0)]
    sfx += [(A.whoosh(1.2), B[2] + 0.05, 0.3, 0)]
    for k in range(6):
        sfx.append((A.tick(800 + 60 * k, 0.04, 0.4), B[2] + 0.3 + k * 0.22, 0.2, -0.3 + k * 0.12))
    sfx += [(A.pop(), B[2] + 1.6, 0.4, 0), (A.chime(1046.5), B[2] + 1.7, 0.3, 0), (A.pop(), B[2] + 2.05, 0.3, -0.3)]
    sfx += [(A.thud(), B[3] + 0.8, 0.45, 0.3), (A.thud(), B[3] + 1.4, 0.35, 0), (A.wind(2.5), B[3] + 0.4, 0.25, -0.3),
            (A.sparkles(8, 0.9, 2600), B[3] + 1.0, 0.25, -0.4)]
    sfx += [(A.tick(1400, 0.05, 0.5), B[4] + 0.5, 0.4, 0), (A.whoosh(0.3, False), B[4] + 0.57, 0.3, 0),
            (A.boing(), B[4] + 1.3, 0.2, 0), (A.pop(), starts[6], 0.35, 0)]
    sfx += [(A.whoosh(0.8, False), B[5] + 0.05, 0.3, 0), (A.rustle(0.4), DUR - 0.5, 0.3, 0.5)]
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
