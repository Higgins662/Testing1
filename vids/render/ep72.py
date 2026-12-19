"""Ep 72 Moon Trick (standard, template v2, Fenrir): the Dec 23, 2026 supermoon (closest full moon since January 2018)
looks huge as it rises, but that's the moon illusion, not the extra closeness. Photos show the same width low and high,
and a fingertip at arm's length covers it. The cause isn't settled; astronauts in orbit see it too.
Sources: NASA Science "The Moon Illusion" (updated Feb 13, 2025); NASA "We Asked a NASA Scientist" ep. 50 (Feb 2025);
Farmers' Almanac, AccuWeather, National Geographic and Discover on the Dec 23 supermoon; National Geographic on the illusion."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep72'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['SUPERMOON', 'GIGANTIC.', 'FINGERTIP'], 1: ['CLOSEST', '2018.'],
                                                    2: ['BUT', 'BARELY'], 3: ['SAME', 'WIDTH.'], 4: ['BRAIN', 'ILLUSION.'],
                                                    5: ['NOBODY', 'ASTRONAUTS'], 6: ['FINGER.', 'NEVER']})
def split_chunk(chunks, i, head, at):   # long lines: show the caption in two parts so it never covers the art
    c = chunks[i]; tail = c['text'][len(head):].strip()
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
for _i, _h, _at in ((6, 'So stretch out your arm, and cover it with one finger.', 2.74), (5, 'And nobody knows exactly why.', 2.04), (4, "It's your brain that blows it up.", 1.8),
                    (3, "Snap a photo when it's low and another when it's high,", 2.5), (0, 'The Christmas supermoon will look gigantic.', 2.54)):
    CHUNKS = split_chunk(CHUNKS, _i, _h, _at)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.5
HOOK = 'GIANT MOON? NOPE!'
CORNER_FUZZ = 'shock'
SERIES = None

MOON_W, MOON_WD = (255, 206, 120), (232, 164, 84)      # low moon: warm orange (a real effect)
MOON_C, MOON_CD = (246, 242, 226), (212, 206, 190)     # high moon: pale
SKIN, SKIN_D, NAIL = (240, 188, 150), (200, 138, 106), (255, 224, 214)
WHITE, RED = (252, 250, 246), (222, 70, 66)
ROOF, WALL, WIN = (44, 40, 84), (62, 56, 110), (255, 214, 120)
SNOW, SNOW_S = (232, 238, 252), (184, 198, 230)
BRAIN, BRAIN_D = (248, 166, 180), (206, 104, 128)
def three(w, h, fn): return [make_sprite(w, h, fn, seed=s) for s in (1, 2, 3)]

def overlay(img, text, u, y=290, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)
def label(img, xy, text, size=54, col=WHITE):
    ImageDraw.Draw(img).text(xy, text, font=font(FONT_CAP, size), fill=col, anchor='mm', stroke_width=7, stroke_fill=OUT)

# ------------------------------------------------------------ the moon (720x720, radius 340)
CRATERS = [(230, 210, 62), (470, 170, 40), (520, 330, 74), (190, 420, 46), (330, 560, 66), (500, 540, 34), (120, 300, 26), (400, 90, 24)]
def moon(pen, col, dark, face=None):
    pen.ell(360, 360, 340, 340, fill=col, w=9, amp=1.6)
    for x, y, r in CRATERS:
        pen.ell(x, y, r, r * .9, fill=dark, outline=None, amp=1.4)
        pen.line(ellpts(x, y, r * .94, r * .86, a0=40, a1=140), tuple(min(255, c + 22) for c in col), 6, amp=.4)
    if face:
        for ex in (270, 450): pen.ell(ex, 350, 26, 32, fill=OUT, outline=None, amp=.4); pen.dot(ex + 9, 338, 9, (255, 255, 255))
        if face == 'smug': pen.line(ellpts(362, 410, 58, 40, a0=15, a1=165), OUT, 12, amp=.4)
        else: pen.ell(360, 446, 22, 26, fill=OUT, outline=None, amp=.4)
        for cx in (216, 504): pen.ell(cx, 410, 30, 18, fill=(244, 150, 110), outline=None, amp=.4)
MOONW = three(720, 720, lambda p: moon(p, MOON_W, MOON_WD, 'smug'))
MOONO = three(720, 720, lambda p: moon(p, MOON_W, MOON_WD, 'oh'))
MOONC = three(720, 720, lambda p: moon(p, MOON_C, MOON_CD))
MOONWP = three(720, 720, lambda p: moon(p, MOON_W, MOON_WD))
def put_moon(img, spr, x, y, r, rot=0): paste(img, spr, x, y, r / 340, rot=rot)

# ------------------------------------------------------------ finger seen from behind (nail side), 560x1300
def finger(pen):
    pen.poly(capsule(280, 1900, 280, 270, 250), SKIN, w=10, amp=1.2)
    pen.poly(rrect(130, 70, 430, 420, 130), NAIL, w=8, amp=.9)
    pen.line([(180, 130), (172, 260)], (255, 248, 244), 16, amp=.4)
    for y in (720, 760, 800): pen.line([(130, y), (280, y + 14 * math.sin(y)), (430, y - 6)], SKIN_D, 9, amp=1)
FINGER = three(560, 1700, finger)

# ------------------------------------------------------------ rooftops (1080x760) with snow and lit windows
def roofs(pen):
    rng = random.Random(5)
    for x, w, h, kind in ((-30, 250, 330, 0), (210, 210, 440, 1), (410, 270, 300, 0), (670, 200, 470, 1), (860, 260, 350, 0)):
        top = 760 - h
        pen.poly([(x, top), (x + w, top), (x + w, 800), (x, 800)], WALL, w=7, amp=.9)
        if kind:
            pen.poly([(x - 24, top), (x + w / 2, top - 120), (x + w + 24, top)], SNOW, w=7, amp=1)
            pen.poly([(x + 4, top), (x + w / 2, top - 74), (x + w - 4, top)], ROOF, w=0, outline=None, amp=.6)
        else:
            pen.poly(rrect(x - 16, top - 34, x + w + 16, top + 16, 22), SNOW, w=7, amp=1)
            pen.poly([(x + w * .7, top - 104), (x + w * .7 + 44, top - 104), (x + w * .7 + 44, top - 30), (x + w * .7, top - 30)], ROOF, w=6, amp=.6)
        for j in range(2):
            for i in range(2):
                wx, wy = x + w * (.18 + .42 * i), top + 60 + 118 * j
                if rng.random() < .8:
                    pen.poly(rrect(wx, wy, wx + 56, wy + 70, 8), WIN, w=5, amp=.5)
                    pen.line([(wx + 28, wy), (wx + 28, wy + 70)], OUT, 4, amp=.2); pen.line([(wx, wy + 34), (wx + 56, wy + 34)], OUT, 4, amp=.2)
    for k in range(22):                                                          # string of holiday lights
        x = k * 52; y = 470 + 34 * math.sin(k * .9) ** 2
        pen.ell(x, y, 11, 14, fill=[(255, 96, 96), (110, 220, 130), (255, 214, 90), (110, 180, 255)][k % 4], w=4, amp=.3)
ROOFS = three(1080, 760, roofs)
def bank(pen):                                    # snowbank along the bottom of the street, 1080x420
    pen.poly([(-40, 70), (180, 40), (420, 76), (640, 46), (880, 80), (1120, 44), (1120, 520), (-40, 520)], SNOW_S, w=7, amp=1.4)
    pen.poly([(-40, 190), (240, 150), (560, 200), (860, 150), (1120, 190), (1120, 520), (-40, 520)], SNOW, w=0, outline=None, amp=1.4)
BANK = three(1080, 480, bank)

# ------------------------------------------------------------ Earth, camera prints, brain + pump, astronaut
def earth(pen):                                   # 420x420
    pen.ell(210, 210, 190, 190, fill=(86, 160, 226), w=8, amp=1)
    for pts in ([(90, 110), (170, 70), (214, 120), (180, 180), (120, 200), (80, 170)], [(300, 170), (350, 180), (368, 250), (320, 330), (290, 280)],
                [(120, 270), (170, 290), (160, 350), (110, 320)]): pen.poly(pts, (112, 200, 120), w=5, amp=1.6)
    pen.poly([(140, 34), (210, 22), (284, 36), (250, 58), (176, 60)], WHITE, w=4, amp=1)
    for ex in (170, 260): pen.ell(ex, 200, 20, 25, fill=OUT, outline=None, amp=.3); pen.dot(ex + 7, 191, 7, (255, 255, 255))
    pen.line([(188, 250), (214, 264), (242, 250)], OUT, 8, amp=.3)
EARTH = three(420, 420, earth)

def print_card(low):                              # 440x560 instant print, same moon radius on both
    def fn(pen):
        pen.poly(rrect(12, 12, 428, 548, 14), WHITE, w=7, amp=.7)
        pen.poly(rrect(42, 42, 398, 430, 6), (70, 60, 130) if low else (20, 26, 66), w=5, amp=.4)
        if not low:
            rng = random.Random(8)
            for _ in range(26): pen.dot(rng.uniform(56, 384), rng.uniform(56, 416), rng.uniform(2, 4), WHITE)
        cx, cy, r = 220, (262 if low else 180), 84
        c, d = (MOON_W, MOON_WD) if low else (MOON_C, MOON_CD)
        pen.ell(cx, cy, r, r, fill=c, w=5, amp=.6)
        for x, y, q in CRATERS[:6]: pen.ell(cx + (x - 360) * r / 340, cy + (y - 360) * r / 340, q * r / 340, q * r / 380, fill=d, outline=None, amp=.2)
        if low:
            for x, w, t in ((44, 90, 350), (134, 80, 326), (214, 96, 356), (310, 86, 336)):
                pen.poly([(x, t), (x + w, t), (x + w, 428), (x, 428)], ROOF, w=4, amp=.4)
                pen.poly(rrect(x + w * .35, t + 22, x + w * .35 + 22, t + 48, 3), WIN, w=3, amp=.2)
        pen.text((220, 490), 'LOW' if low else 'HIGH', 58, (60, 56, 90))
    return fn
PL, PH = three(440, 560, print_card(True)), three(440, 560, print_card(False))

def brain(pen, squash=0):                         # 460x460 brain with legs
    for x in (180, 280):
        pen.line([(x, 320), (x - 6, 400), (x, 430)], OUT, 13, amp=.5); pen.poly(capsule(x - 8, 436, x + 34, 436, 14), (90, 110, 200), w=5, amp=.4)
    pen.silhouette([ellpts(x, y, r, r * .9) for x, y, r in ((130, 180, 80), (200, 120, 84), (290, 120, 80), (340, 190, 76), (290, 260, 84), (180, 264, 84), (235, 190, 110))],
                   BRAIN, w=6, amp=1.4)
    for pts in ([(120, 130), (160, 150), (150, 196), (104, 206)], [(210, 60), (216, 110), (260, 122), (250, 160)], [(330, 110), (306, 146), (350, 176), (376, 166)],
                [(110, 260), (160, 240), (180, 300)], [(300, 310), (330, 270), (376, 262)]): pen.line(pts, BRAIN_D, 9, amp=1)
    for ex in (196, 284): pen.ell(ex, 206, 25, 30, fill=WHITE, w=5, amp=.3); pen.dot(ex + 8, 200, 11, OUT)
    pen.line([(206, 262), (240, 280), (278, 258)], OUT, 8, amp=.4)
BR = three(460, 460, brain)
def pump(pen):                                    # foot pump 240x150, plate at the top
    pen.poly(rrect(20, 100, 220, 136, 14), (90, 96, 130), w=6, amp=.5)
    for k in range(3): pen.poly(rrect(50, 46 + k * 18, 190, 68 + k * 18, 10), (236, 96, 86), w=5, amp=.4)
    pen.poly(rrect(34, 22, 206, 48, 10), (150, 158, 190), w=6, amp=.4)
PUMP = three(240, 150, pump)

def astro(pen):                                   # 520x640, reflective visor, no flags or logos
    pen.poly(rrect(110, 270, 410, 560, 80), (236, 240, 248), w=8, amp=.9)
    pen.poly(capsule(130, 340, 44, 470, 44), (236, 240, 248), w=8, amp=.9); pen.poly(capsule(390, 340, 480, 240, 44), (236, 240, 248), w=8, amp=.9)
    pen.ell(492, 206, 40, 40, fill=(150, 168, 214), w=7, amp=.6); pen.ell(34, 502, 40, 40, fill=(150, 168, 214), w=7, amp=.6)
    pen.poly(capsule(190, 540, 176, 610, 46), (236, 240, 248), w=8, amp=.8); pen.poly(capsule(330, 540, 350, 606, 46), (236, 240, 248), w=8, amp=.8)
    pen.ell(260, 170, 156, 150, fill=(246, 248, 252), w=8, amp=.8)
    pen.ell(260, 176, 118, 106, fill=(40, 50, 110), w=7, amp=.6)
    pen.ell(306, 150, 46, 46, fill=MOON_C, w=4, amp=.4); pen.dot(294, 142, 9, MOON_CD); pen.dot(318, 166, 7, MOON_CD)   # the moon in the visor
    pen.line([(170, 130), (186, 104), (210, 88)], (200, 214, 250), 9, amp=.3)
    pen.poly(rrect(196, 370, 324, 450, 16), (150, 168, 214), w=6, amp=.5)
    for x, c in ((222, RED), (260, (255, 214, 90)), (298, (110, 210, 130))): pen.dot(x, 410, 12, c)
AST = three(520, 640, astro)
def qmark(pen): pen.text((70, 80), '?', 120, HL, stroke=9, stroke_fill=OUT)
def cat(pen):                                     # 300x300 skeptical cat, from the chest up
    c = (70, 66, 96)
    pen.poly([(70, 300), (80, 190), (220, 190), (236, 300)], c, w=7, amp=.8)
    pen.poly([(56, 120), (62, 24), (120, 66), (180, 66), (238, 24), (244, 120), (200, 196), (100, 196)], c, w=7, amp=1)
    for ex in (108, 192): pen.ell(ex, 116, 26, 26, fill=(190, 240, 130), w=5, amp=.3)
    pen.poly([(140, 146), (160, 146), (150, 158)], (246, 150, 160), w=4, amp=.2)
    pen.line([(126, 176), (150, 166), (176, 176)], OUT, 6, amp=.3)
QM, CAT = three(140, 160, qmark), three(300, 300, cat)
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def stars(img, seed, n, ymax=1800):
    d = ImageDraw.Draw(img); rng = random.Random(seed); k = img.width / W
    for _ in range(n):
        x, y, r = rng.uniform(0, W) * k, rng.uniform(0, ymax) * k, rng.uniform(1.6, 4) * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=(238, 236, 252))
    return img
DUSK = downsample(stars(bg_canvas([(0, (24, 24, 74)), (.45, (74, 58, 130)), (.72, (206, 116, 130)), (1, (60, 48, 96))]), 3, 60, 760), W, H)
SPACE = downsample(stars(bg_canvas([(0, (12, 14, 44)), (.6, (34, 34, 92)), (1, (16, 18, 52))], glows=[(300, 700, 620, (80, 70, 170), .35)]), 6, 130), W, H)
TEAL = downsample(stars(bg_canvas([(0, (18, 48, 84)), (1, (30, 92, 120))], glows=[(540, 760, 640, (90, 180, 200), .35)]), 9, 60), W, H)
PLUM = downsample(bg_canvas([(0, (70, 40, 110)), (1, (130, 70, 140))], glows=[(540, 820, 700, (236, 150, 190), .4)]), W, H)
def ground(img):
    d = ImageDraw.Draw(img); d.rectangle([0, 1500, W, H], fill=(38, 34, 74)); return img
def street(img, frame, y=1180): paste(img, ROOFS[boil(frame, rate=8)], 540, y); paste(img, BANK[boil(frame, rate=8)], 540, 1720)
def snow(img, t, n=34, seed=2):
    d = ImageDraw.Draw(img, 'RGBA'); rng = random.Random(seed)
    for j in range(n):
        x = (rng.uniform(0, W) + 30 * math.sin(t * 1.3 + j)) % W; y = (rng.uniform(0, H) + t * rng.uniform(60, 130)) % H; r = rng.uniform(3, 7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 190))

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE: a gigantic smug moon already rising over snowy roofs; then one fingertip slides up and hides it
    img = DUSK.copy(); y = 800 - 26 * tl
    glow(img, 540, y, 560, (255, 200, 130), .55)
    f = ease_back(seg(tl, 3.0, 3.6), 1.2)
    put_moon(img, (MOONO if tl > 2.9 else MOONW)[boil(frame)], 540, y, 350 + 6 * math.sin(tl * 3), rot=2 * math.sin(tl * 1.4))
    street(img, frame); snow(img, tl)
    if tl > 2.9: paste(img, FINGER[boil(frame)], 540 + 10 * math.sin(tl * 5), lerp(2850, 1330, f), 1.46, rot=2 * math.sin(tl * 4))
    return img

def s2(tl, frame, sd):        # CLOSEST SINCE 2018: the moon slides in along a dotted track toward a waving-eyed Earth
    img = SPACE.copy(); u = ease(seg(tl, .3, 2.2)); d = ImageDraw.Draw(img)
    ex, ey = 270, 900; mx, my = lerp(960, 690, u), lerp(560, 690, u)
    for k in range(14):
        q = k / 13; x, y = lerp(ex + 170, 1010, q), lerp(ey - 90, 536, q); d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(190, 196, 236))
    paste(img, EARTH[boil(frame)], ex, ey + 8 * math.sin(tl * 2), 1.0, rot=4 * math.sin(tl * 1.6))
    glow(img, mx, my, 240, (255, 240, 200), .5)
    put_moon(img, MOONC[boil(frame)], mx, my, 132)
    if u > .98: sparkle(img, mx + 130, my - 120, 60 * math.sin(math.pi * seg(tl, 2.2, 3.0)))
    v = ease_back(seg(tl, 1.0, 1.35), 2)
    if v > 0: label(img, (800, 960), 'DEC 23', int(84 * v), HL)
    overlay(img, 'CLOSEST SINCE 2018', ease_back(seg(tl, 2.2, 2.5)), y=300, size=92)
    return img

def s3(tl, frame, sd):        # SPOT THE DIFFERENCE: average full moon vs this one, drawn at the true ratio (about 8% wider); a cat squints
    img = TEAL.copy(); a, b = ease_back(seg(tl, 0, .4), 1.6), ease_back(seg(tl, .2, .6), 1.6)
    put_moon(img, MOONC[boil(frame)], 290, 700, 186 * a); put_moon(img, MOONC[boil(frame, off=1)], 790, 700, 200 * b)
    label(img, (290, 950), 'AVERAGE', 56); label(img, (790, 950), 'SUPER', 56, HL)
    paste(img, CAT[boil(frame)], 540, 1065, .82)
    look = 9 * (1 if math.sin(tl * 5) > 0 else -1); d = ImageDraw.Draw(img)
    for ex in (-34.5, 34.5):
        cx, cy = 540 + ex + look, 1065 - 28; d.ellipse([cx - 7, cy - 15, cx + 7, cy + 15], fill=OUT)
    u = ease_back(seg(tl, 1.8, 2.1), 2)
    if u > 0: paste(img, QM[boil(frame)], 540, 850 + 8 * math.sin(tl * 5), u, rot=10 * math.sin(tl * 4))
    overlay(img, 'SPOT THE DIFFERENCE?', ease_back(seg(tl, 1.8, 2.1)), y=310, size=88)
    return img

def s4(tl, frame, sd):        # SAME WIDTH: a low print and a high print land; dashed lines drop from one moon to the other and match
    img = PLUM.copy(); a, b = ease_back(seg(tl, .15, .55), 1.5), ease_back(seg(tl, 1.3, 1.7), 1.5)
    for st, x in ((.15, 270), (1.3, 810)):                                        # camera flash as each lands
        glow(img, x, 780, 420, (255, 255, 255), .9 * (1 - seg(tl, st, st + .5)) if tl > st else 0)
    paste(img, PL[boil(frame)], lerp(-300, 282, a), 800, 1.08, rot=0); paste(img, PH[boil(frame, off=1)], lerp(1380, 798, b), 800, 1.08, rot=0)
    u = ease(seg(tl, 2.5, 3.1)); d = ImageDraw.Draw(img)
    if u > 0:
        for cx, cy in ((282, 800 + (262 - 280) * 1.08), (798, 800 + (180 - 280) * 1.08)):
            r = 84 * 1.08; y = cy - r - 34
            d.line([(cx - r * u, y), (cx + r * u, y)], fill=HL, width=10)
            for s in (-1, 1): d.line([(cx + s * r * u, y - 20), (cx + s * r * u, y + 20)], fill=HL, width=10)
    if tl > 3.0:
        v = ease_back(seg(tl, 3.0, 3.3), 2); q = 62 * v; d.ellipse([540 - q, 800 - q, 540 + q, 800 + q], fill=HL, outline=OUT, width=8)
        for s in (-13, 13): d.line([(540 - 30 * v, 800 + s), (540 + 30 * v, 800 + s)], fill=OUT, width=12)
    overlay(img, 'SAME WIDTH', ease_back(seg(tl, 3.0, 3.3)), y=310, size=122)
    return img

def s5(tl, frame, sd):        # BRAIN TRICK: your brain stomps a foot pump and blows the moon up like a balloon
    img = PLUM.copy(); ph = tl * 2.2; st = abs(math.sin(ph * math.pi)); n = int(ph)
    r = lerp(110, 272, ease_out(seg(tl, .1, 2.8))) + 8 * st; mx, my = 752, 700
    ImageDraw.Draw(img).line([(350, 1130), (460, 1170), (600, 1120), (680, my + r)], fill=(60, 56, 90), width=14, joint='curve')
    glow(img, mx, my, int(r * 1.5), (255, 220, 150), .45)
    put_moon(img, MOONO[boil(frame)], mx, my, r, rot=4 * math.sin(tl * 5))
    paste(img, PUMP[boil(frame)], 270, 1130, 1.15, sy=lerp(1, .72, 1 - st))
    paste(img, BR[boil(frame)], 262, 900 - 70 * st, .95, rot=5 * math.sin(ph * math.pi))
    overlay(img, 'BRAIN TRICK!', ease_back(seg(tl, .5, .8), 2), y=290, size=122)
    return img

def s6(tl, frame, sd):        # NOBODY KNOWS WHY: an astronaut drifts past, staring at the moon, question marks popping
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    d.ellipse([-260, 1180, 1340, 2780], fill=(70, 140, 210), outline=OUT, width=9)
    for x, y, w, h in ((180, 1330, 260, 50), (640, 1290, 300, 44), (420, 1460, 360, 60)): d.ellipse([x, y, x + w, y + h], fill=(236, 244, 252))
    glow(img, 830, 620, 300, (255, 244, 210), .5); put_moon(img, MOONC[boil(frame)], 830, 620, 160)
    paste(img, AST[boil(frame)], lerp(250, 390, ease(seg(tl, 0, sd))), 870 + 16 * math.sin(tl * 1.7), .98, rot=8 * math.sin(tl * 1.1))
    for j, (x, y) in enumerate(((170, 520), (560, 500), (880, 900))):
        u = ease_back(seg(tl, .3 + .35 * j, .6 + .35 * j), 2)
        if u > 0: paste(img, QM[boil(frame, off=j)], x, y + 10 * math.sin(tl * 4 + j), 1.05 * u, rot=12 * math.sin(tl * 3 + j))
    overlay(img, 'STILL A MYSTERY', ease_back(seg(tl, .7, 1.0)), y=300, size=104)
    return img

COVER = 2.2
def s7(tl, frame, sd):        # PAYOFF: same street as frame one; the finger covers the giant moon, drops, and the moon is tiny. The Fuzz gapes, then grins
    img = DUSK.copy(); tiny = tl > COVER
    mx, my = 540, 700
    r = 60 if tiny else 350
    glow(img, mx, my, 560 if not tiny else 170, (255, 200, 130), .55)
    put_moon(img, MOONW[boil(frame)] if not tiny else MOONWP[boil(frame)], mx, my, r)
    street(img, frame); snow(img, tl, seed=4)
    up, dn = ease_back(seg(tl, .5, 1.2), 1.1), ease_in(seg(tl, 2.6, 3.1))
    fz = ease_back(seg(tl, 2.75, 3.2), 1.6)
    if fz > 0:
        hop = abs(math.sin(tl * 5)) * 14 if tl > 3.9 else 0
        paste(img, (FUZZ_W if tl < 3.9 else FUZZ_H)[boil(frame)], 310, lerp(1330, 985, fz) - hop, 1.05)
        if hop: sparkle(img, 460, 850, 30 + 12 * math.sin(tl * 8))
    if tl > .45 and dn < 1: paste(img, FINGER[boil(frame)], mx + 8 * math.sin(tl * 5), lerp(lerp(2850, 1330, up), 2950, dn), 1.46, rot=2 * math.sin(tl * 4))
    if tl > 3.0: sparkle(img, mx + 70, my - 66, 44 * math.sin(math.pi * seg(tl, 3.0, 3.8)))
    overlay(img, 'NEVER THAT BIG', ease_back(seg(tl, 3.15, 3.45), 2), y=300, size=112)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.chime(523.3), 0.05, 0.35, 0), (A.wind(2.0), 0.1, 0.2, 0), (A.slurp(), 3.0, 0.4, 0), (A.pop(), 3.45, 0.45, 0)]
    b = B[1]; sfx += [(A.whoosh(0.9), b + .4, 0.35, .4), (A.stamp(), b + 1.0, 0.35, .3), (A.sparkles(), b + 2.2, 0.28, .2)]
    b = B[2]; sfx += [(A.pop(), b + .05, 0.35, -.4), (A.pop(), b + .25, 0.35, .4), (A.boing(), b + 1.8, 0.35, 0)]
    b = B[3]; sfx += [(A.tick(1400, 0.05), b + .15, 0.5, -.4), (A.whoosh(0.4), b + .15, 0.25, -.4), (A.tick(1400, 0.05), b + 1.3, 0.5, .4), (A.whoosh(0.4), b + 1.3, 0.25, .4),
                      (A.scribble(0.5), b + 2.5, 0.3, 0), (A.stamp(), b + 3.0, 0.4, 0)]
    b = B[4]; sfx += [(A.slurp(), b + .2 + k * .455, 0.35, -.3) for k in range(6)] + [(A.boing(), b + .5, 0.3, 0)]
    b = B[5]; sfx += [(A.wind(2.0), b, 0.2, 0)] + [(A.pop(), b + .3 + k * .35, 0.35, (-.4, 0, .4)[k]) for k in range(3)]
    b = B[6]; sfx += [(A.slurp(), b + .5, 0.4, 0), (A.thud(), b + 1.1, 0.4, 0), (A.whoosh(0.5, False), b + 2.6, 0.35, 0), (A.pop(), b + 2.85, 0.4, 0),
                      (A.boing(), b + 3.2, 0.35, 0), (A.sparkles(), b + 3.9, 0.28, -.2)]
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
