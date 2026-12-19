"""Ep 71 Pruney Fingers (standard, template v2, Fenrir): bath-wrinkled fingers aren't waterlogged. Nerves tell blood vessels
under the fingertips to narrow, and the skin on top is pulled into wrinkles; a finger with a damaged nerve doesn't wrinkle
(known since the 1930s); the pattern repeats every time; why is still argued (a 2013 grip study vs a 2014 one that found no
difference). Sources: Scientific American / Nature News (Jan 2013, Kareklas, Nettle & Smulders, Biology Letters);
Smithsonian "Ask Smithsonian"; PLOS ONE 2014 (Haseleu et al.) and Science News; Binghamton University (German & Laytin, 2025)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep71'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.6)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['PRUNEY', "AREN'T", 'WRINKLES'], 1: ['BLOOD', 'VESSELS', 'SQUEEZE'],
                                                    2: ['SINKS', 'TENT'], 3: ['BUT', 'NERVES', 'SMOOTH.'], 4: ['SAME', 'PATTERN,'],
                                                    5: ['WHY?', 'ARGUE.', 'GRIP'], 6: ['NERVOUS', 'SYSTEM,', 'NOT']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.5
HOOK = 'NOT THE WATER?!'
CORNER_FUZZ = 'shock'
SERIES = None

SKIN, SKIN_D, SKIN_L = (246, 196, 158), (206, 146, 112), (255, 220, 190)
FLESH = (238, 160, 150); VEIN, VEIN_D = (214, 58, 70), (150, 30, 44)
NERVE = (255, 214, 70); WATER, WATER_D = (120, 196, 236), (70, 150, 210)
WHITE = (252, 250, 246); GREEN = (88, 190, 100); RED = (220, 60, 60)
def three(w, h, fn): return [make_sprite(w, h, fn, seed=s) for s in (1, 2, 3)]

def overlay(img, text, u, y=290, size=108):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def bubbles(img, t, n=10, x0=80, x1=1000, y0=1240, y1=700, seed=3, alpha=180):
    d = ImageDraw.Draw(img, 'RGBA'); rng = random.Random(seed)
    for j in range(n):
        sp = rng.uniform(.25, .55); q = (t * sp + rng.random()) % 1; r = rng.uniform(10, 30)
        x = lerp(x0, x1, rng.random()) + 18 * math.sin(t * 2 + j); y = lerp(y0, y1, q)
        if q < .92:
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 60), outline=(255, 255, 255, alpha), width=4)
            d.ellipse([x - r * .5, y - r * .6, x - r * .15, y - r * .25], fill=(255, 255, 255, alpha))

# ------------------------------------------------------------ hand (600x900): palm low, fingers up
FINGERS = [(205, 175, 34), (290, 130, 36), (375, 160, 35), (452, 245, 30)]   # (x, top y, half width)
def finger_wrinkles(pen, x, top, hw, n=4, col=SKIN_D):
    for k in range(n):
        y = top + 34 + k * 26
        pen.line([(x - hw + 8, y + 6), (x - hw * .3, y - 4), (x + hw * .3, y + 5), (x + hw - 8, y - 3)], col, 5, amp=.8)

def hand(pen, wrinkly=True, wet=True):
    pen.poly(capsule(150, 650, 40, 470, 40), SKIN, w=7, amp=.9)                                     # thumb
    if wrinkly: pen.line([(40, 470), (62, 494), (40, 512)], SKIN_D, 5, amp=.5)
    for x, top, hw in FINGERS:
        pen.poly(capsule(x, 520, x, top, hw), SKIN, w=7, amp=.9)
        if wrinkly: finger_wrinkles(pen, x, top - hw, hw)
        pen.ell(x, top - hw + 16, hw * .5, 9, fill=SKIN_L, outline=None)                               # nail shine
    pen.poly(rrect(150, 430, 490, 850, 95), SKIN, w=7, amp=.9)
    pen.line([(200, 560), (300, 600), (420, 570)], SKIN_D, 5, amp=.6); pen.line([(190, 640), (330, 700)], SKIN_D, 5, amp=.6)
    if wet:
        for x, y in ((120, 520), (470, 300), (250, 400), (520, 640)):
            pen.poly([(x, y - 26), (x + 14, y), (x + 10, y + 14), (x - 10, y + 14), (x - 14, y)], WATER, w=4, amp=.4)

# ------------------------------------------------------------ fingertip cross-section (900x760), squeeze k 0..1
def section(pen, k, nerve_on=True):
    pen.poly([(0, 300), (900, 300), (900, 760), (0, 760)], FLESH, outline=None)
    depth = lerp(3, 26, k); top = []
    for i in range(91):
        x = i * 10; top.append((x, 210 + depth * (math.sin(x * .05) * .7 + math.sin(x * .021 + 1) * .3)))
    pen.poly(top + [(900, 300), (0, 300)], SKIN, w=6, amp=.4)
    pen.line([(0, 300), (900, 300)], SKIN_D, 4, amp=.3)
    for y in (390, 480, 570):                                                                        # blood vessels narrow
        r = lerp(32, 9, k)
        pen.poly(capsule(40, y, 860, y, r), VEIN, w=5, amp=.6)
        if r > 14: pen.line([(70, y - r * .4), (830, y - r * .4)], (240, 120, 120), 5, amp=.4)
    pts = [(i * 30, 680 + 10 * math.sin(i * .9)) for i in range(31)]
    pen.line(pts, NERVE if nerve_on else (150, 140, 120), 12, amp=.5)
    for x in (150, 450, 750): pen.line([(x, 680), (x + 20, 620), (x + 10, 600)], NERVE if nerve_on else (150, 140, 120), 7, amp=.5)

# ------------------------------------------------------------ tent (700x560), sag k 0..1
def tent(pen, k):
    ax, ay = 350, lerp(70, 300, k)
    lx, rx, by = 60, 640, 520
    left = [(lx, by)]; right = [(rx, by)]
    for i in range(1, 6):
        u = i / 6
        left.append((lerp(lx, ax, u), lerp(by, ay, u) + k * 40 * math.sin(u * math.pi * 3)))
        right.append((lerp(rx, ax, u), lerp(by, ay, u) + k * 40 * math.sin(u * math.pi * 3 + 1)))
    pen.poly(left + [(ax, ay)] + right[::-1], (246, 140, 70), w=7, amp=.8)
    pen.poly([(ax - 70, by), (ax, lerp(ay + 120, ay + 60, k)), (ax + 70, by)], (176, 84, 40), w=6, amp=.6)
    if k < .5:
        pen.line([(ax, ay), (ax, by)], (120, 120, 130), 9, amp=.3)
    pen.line([(20, by + 10), (680, by + 10)], (70, 120, 60), 8, amp=.5)

def pole(pen): pen.poly(capsule(20, 20, 20, 300, 8), (150, 150, 160), w=4, amp=.3)

# ------------------------------------------------------------ single finger with nerve (300x880)
def finger_n(pen, nerve_ok):
    pen.poly(capsule(150, 860, 150, 120, 95), SKIN, w=7, amp=.9)
    pen.ell(150, 170, 52, 22, fill=SKIN_L, outline=None)
    if nerve_ok:
        pen.line([(150, 840), (140, 640), (160, 460), (146, 260)], NERVE, 12, amp=.5)
        finger_wrinkles(pen, 150, 30, 95, n=5)
    else:
        pen.line([(150, 840), (140, 640), (152, 540)], (170, 160, 130), 12, amp=.5)
        pen.line([(156, 420), (146, 260)], (170, 160, 130), 12, amp=.5)
        pen.line([(120, 450), (184, 510)], RED, 14, amp=.3); pen.line([(184, 450), (120, 510)], RED, 14, amp=.3)

# ------------------------------------------------------------ fingertip print (360x460), the SAME pattern each time
def tip_print(pen, label):
    pen.ell(180, 200, 150, 190, fill=SKIN, w=7, amp=.9)
    rng = random.Random(71)                                                                          # fixed seed = identical pattern
    for k in range(7):
        y = 70 + k * 36; ph = rng.uniform(0, 6); a = rng.uniform(6, 14)
        xs = [70 + j * 22 for j in range(11)]
        pts = [(x, y + a * math.sin(x * .05 + ph)) for x in xs if (x - 180) ** 2 / 140 ** 2 + (y - 200) ** 2 / 180 ** 2 < 1]
        if len(pts) > 1: pen.line(pts, SKIN_D, 6, amp=.3)
    pen.poly(rrect(100, 400, 260, 452, 20), (60, 70, 110), w=5, amp=.4)
    pen.text((180, 427), label, 40, WHITE)

def check(pen): pen.ell(110, 110, 96, 96, fill=GREEN, w=8, amp=.8); pen.line([(62, 114), (98, 150), (160, 76)], (255, 255, 255), 24, amp=.4)
def qmark(pen): pen.text((60, 70), '?', 110, HL, stroke=8, stroke_fill=OUT)
def soap(pen):
    pen.poly(rrect(20, 30, 300, 170, 60), (250, 200, 220), w=7, amp=.8)
    pen.line([(70, 70), (180, 62)], (255, 236, 244), 10, amp=.4)
    for x, y, r in ((60, 30, 18), (110, 18, 12), (250, 32, 16)): pen.ell(x, y, r, r, fill=(255, 255, 255, 120), outline=(255, 255, 255), w=3, amp=.2)

def tub(pen):                         # 820x460 bathtub, rim at y 120
    pen.poly([(30, 120), (790, 120), (740, 400), (80, 400)], WHITE, w=8, amp=.8)
    pen.poly(rrect(10, 96, 810, 140, 22), (236, 240, 246), w=7, amp=.6)
    for x in (140, 680): pen.poly([(x - 30, 396), (x + 30, 396), (x + 20, 450), (x - 20, 450)], (200, 170, 90), w=6, amp=.4)
def foam(pen):                        # 820x200 bubble foam on top of the water
    for i in range(16):
        x = 40 + i * 50; r = 38 + (i * 37 % 17)
        pen.ell(x, 140 - (i * 23 % 40), r, r * .8, fill=(255, 255, 255), outline=(196, 220, 236), w=4, amp=.6)
def duck(pen):
    pen.ell(120, 150, 90, 60, fill=(255, 214, 60), w=6, amp=.6); pen.ell(170, 80, 50, 48, fill=(255, 214, 60), w=6, amp=.6)
    pen.poly([(212, 80), (258, 92), (212, 104)], (246, 140, 50), w=5, amp=.4); pen.dot(182, 70, 8, OUT)

HAND, HAND_DRY = three(600, 900, lambda p: hand(p, True, True)), three(600, 900, lambda p: hand(p, False, False))
SECT = [three(900, 760, lambda p, k=k: section(p, k)) for k in (0, .25, .5, .75, 1)]
TENT = [three(700, 560, lambda p, k=k: tent(p, k)) for k in (0, .33, .66, 1)]
POLE = three(60, 320, pole)
FING_OK, FING_BAD = three(300, 880, lambda p: finger_n(p, True)), three(300, 880, lambda p: finger_n(p, False))
PRINT_A, PRINT_B = three(360, 460, lambda p: tip_print(p, 'MON')), three(360, 460, lambda p: tip_print(p, 'TUE'))
CHECK, QM, SOAP = three(220, 220, check), three(140, 140, qmark), three(320, 200, soap)
TUB, FOAM, DUCK = three(820, 460, tub), three(820, 200, foam), three(280, 220, duck)
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def _bath():
    img = bg_canvas([(0, (178, 222, 236)), (1, (140, 196, 220))], glows=[(540, 600, 640, (240, 252, 255), .6)])
    d = ImageDraw.Draw(img)
    for y in range(0, img.height, 180):
        d.line([(0, y), (img.width, y)], fill=(160, 206, 224), width=6)
    for x in range(0, img.width, 180):
        d.line([(x, 0), (x, img.height)], fill=(160, 206, 224), width=6)
    return downsample(img, W, H)
BATH = _bath()
LAB = downsample(bg_canvas([(0, (26, 34, 84)), (1, (66, 66, 140))], glows=[(540, 760, 700, (120, 150, 230), .6)]), W, H)
NIGHT = downsample(bg_canvas([(0, (30, 40, 90)), (.7, (70, 90, 150)), (1, (60, 110, 70))], glows=[(820, 300, 200, (255, 250, 210), .7)]), W, H)
def water(img, y, t, a=170):
    d = ImageDraw.Draw(img, 'RGBA'); pts = [(x, y + 12 * math.sin(x * .012 + t * 2.2)) for x in range(0, W + 30, 30)]
    d.polygon(pts + [(W, H), (0, H)], fill=WATER + (a,)); d.line(pts, fill=(235, 248, 255, 230), width=7)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE: a pruney hand already rising out of the bath, dripping, a big "?" over it
    img = BATH.copy()
    y = 760 - 40 * ease_out(seg(tl, 0, 1.2)) + 8 * math.sin(tl * 3)
    paste(img, HAND[boil(frame)], 560, y, 1.05, rot=-6 + 3 * math.sin(tl * 1.6))
    for j in range(4):
        q = (tl * .9 + j / 4) % 1; x = 380 + j * 90
        ImageDraw.Draw(img).ellipse([x - 9, 520 + 560 * q - 14, x + 9, 520 + 560 * q + 14], fill=WATER, outline=OUT, width=3)
    water(img, 1120, tl); bubbles(img, tl, n=8, y0=1250, y1=1110)
    u = ease_back(seg(tl, 1.0, 1.4), 2)
    if u > 0: paste(img, QM[boil(frame)], 820, 560 - 10 * math.sin(tl * 4), 1.3 * u, rot=10 * math.sin(tl * 3))
    return img

def s2(tl, frame, sd):        # SQUEEZE: inside the fingertip, a nerve fires, the blood vessels narrow, the skin on top puckers
    img = LAB.copy(); k = ease(seg(tl, 1.0, 3.4))
    z = lerp(.9, 1.0, ease_out(seg(tl, 0, .6)))
    paste(img, SECT[min(4, int(k * 4.999))][boil(frame)], 540, 760, z)
    for j in range(3):                                                                               # nerve sparks travel up
        q = (tl * 1.4 + j / 3) % 1
        if tl > .6: sparkle(img, 240 + 300 * j, lerp(1060, 940, q), 30 * math.sin(math.pi * q), color=(255, 230, 120))
    overlay(img, 'SQUEEZE!', ease_back(seg(tl, 1.2, 1.5)), y=330, size=122)
    return img

def s3(tl, frame, sd):        # TENT: pull the poles out and the fabric sags into folds
    img = NIGHT.copy(); k = ease(seg(tl, .8, 2.6))
    paste(img, TENT[min(3, int(k * 3.999))][boil(frame)], 540, 900, 1.15)
    if .6 < tl < 2.8:
        u = seg(tl, .6, 2.4); paste(img, POLE[boil(frame)], 540 + 260 * ease(u), 840 + 200 * ease(u), 1.2, rot=-70 * ease(u))
    overlay(img, 'SAGGY SKIN', ease_back(seg(tl, 2.2, 2.5)), y=330)
    return img

def s4(tl, frame, sd):        # NERVE CHECK: working nerve = wrinkled tip; damaged nerve = still smooth
    img = LAB.copy(); u = ease_back(seg(tl, 0, .45), 1.6)
    paste(img, FING_OK[boil(frame)], 330, 870, .85 * u, rot=-4)
    paste(img, FING_BAD[boil(frame)], 750, 870, .85 * u, rot=4)
    if tl > 1.2:
        glow(img, 330, 560, 160, (255, 230, 120), .5 + .2 * math.sin(tl * 6))
        for j in range(3):
            q = (tl * 1.2 + j / 3) % 1; sparkle(img, 330 + 10 * math.sin(j), lerp(1180, 520, q), 26 * math.sin(math.pi * q), color=(255, 230, 120))
    ImageDraw.Draw(img).text((330, 420), 'WRINKLY', font=font(FONT_CAP, 54), fill=HL, anchor='mm', stroke_width=7, stroke_fill=OUT) if tl > 2.4 else None
    ImageDraw.Draw(img).text((750, 420), 'SMOOTH', font=font(FONT_CAP, 54), fill=WHITE, anchor='mm', stroke_width=7, stroke_fill=OUT) if tl > 2.8 else None
    overlay(img, 'NERVE = WRINKLES', ease_back(seg(tl, 1.4, 1.7)), y=290, size=96)
    return img

def s5(tl, frame, sd):        # SAME PATTERN: Monday's tip and Tuesday's tip slide together and match exactly
    img = LAB.copy(); m = ease(seg(tl, 1.0, 2.2))
    paste(img, PRINT_A[boil(frame)], lerp(300, 540, m), 800, 1.3)
    paste(img, PRINT_B[boil(frame, off=1)], lerp(780, 540, m), 800, 1.3, alpha=lerp(1, .6, m))
    u = ease_back(seg(tl, 2.3, 2.6), 2)
    if u > 0: paste(img, CHECK[boil(frame)], 800, 560, .9 * u); sparkle(img, 860, 500, 50 * math.sin(math.pi * seg(tl, 2.4, 3.0)))
    overlay(img, 'SAME EVERY TIME', ease_back(seg(tl, 2.4, 2.7)), y=310, size=100)
    return img

def s6(tl, frame, sd):        # WHY? a wrinkly hand reaches for a wet soap bar; question marks pop, still debated
    img = BATH.copy(); water(img, 1180, tl, a=120)
    slip = seg(tl, 1.6, 2.6)
    paste(img, SOAP[boil(frame)], 560 + 120 * math.sin(math.pi * slip) , 1000 - 60 * math.sin(math.pi * slip), 1.1, rot=30 * math.sin(slip * 6))
    paste(img, HAND[boil(frame)], 520, lerp(560, 640, ease(seg(tl, 0, 1.4))), .9, rot=180 - 8 * math.sin(tl * 2))
    for j, (x, y) in enumerate(((260, 620), (840, 560), (820, 900))):
        u = ease_back(seg(tl, .4 + .35 * j, .7 + .35 * j), 2)
        if u > 0: paste(img, QM[boil(frame, off=j)], x, y + 10 * math.sin(tl * 4 + j), .9 * u, rot=12 * math.sin(tl * 3 + j))
    overlay(img, 'STILL DEBATED', ease_back(seg(tl, 2.0, 2.3)), y=290)
    return img

def s7(tl, frame, sd):        # PAYOFF: the Fuzz in a bubble bath, shocked at the reveal, then happy; it's the nerves, not the water
    img = BATH.copy(); fx, fy = 560, 780
    paste(img, (FUZZ_W if tl < 1.6 else FUZZ_H)[boil(frame)], fx, fy - abs(math.sin(tl * 4)) * (16 if tl > 1.6 else 0), 1.15)
    paste(img, TUB[boil(frame)], 540, 1090, 1.15)
    paste(img, FOAM[boil(frame)], 540, 960, 1.15)
    paste(img, DUCK[boil(frame)], 300 + 30 * math.sin(tl * 1.3), 930 + 8 * math.sin(tl * 2.4), .7, rot=6 * math.sin(tl * 2))
    bubbles(img, tl, n=12, x0=160, x1=920, y0=980, y1=520, seed=9)
    if tl > .7: glow(img, fx, fy - 260, 140, (255, 230, 120), .45 + .2 * math.sin(tl * 7)); sparkle(img, fx + 120, fy - 300, 40 + 14 * math.sin(tl * 8), color=(255, 230, 120))
    overlay(img, "IT'S YOUR NERVES", ease_back(seg(tl, .5, .8), 2), y=300, size=104)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.splash(), 0.05, 0.4, -0.3), (A.pop(), 1.1, 0.35, 0.4), (A.boing(), 1.15, 0.3, 0.4)]
    sfx += [(A.pop(), 0.6 + k * .55, 0.18, (-.4, .4)[k % 2]) for k in range(5)]
    b = B[1]; sfx += [(A.whoosh(0.5), b, 0.3, 0), (A.tick(900, 0.05), b + .7, 0.3, -.3), (A.slurp(), b + 1.2, 0.35, 0), (A.stamp(), b + 1.25, 0.35, 0)]
    b = B[2]; sfx += [(A.whoosh(0.5), b, 0.3, 0), (A.whistle(0.5), b + .7, 0.25, .3), (A.thud(), b + 2.3, 0.45, 0), (A.boing(), b + 2.4, 0.3, 0)]
    b = B[3]; sfx += [(A.pop(), b + .1, 0.3, -.4), (A.pop(), b + .25, 0.3, .4), (A.sparkles(), b + 1.3, 0.25, -.4), (A.stamp(), b + 1.45, 0.35, 0)]
    b = B[4]; sfx += [(A.whoosh(0.8), b + 1.0, 0.35, 0), (A.chime(1318.5), b + 2.3, 0.3, .4), (A.sparkles(), b + 2.35, 0.25, .4)]
    b = B[5]; sfx += [(A.splash(), b + .2, 0.25, 0), (A.boing(), b + .45, 0.3, -.4), (A.boing(), b + .8, 0.3, .4), (A.boing(), b + 1.15, 0.3, .4), (A.slurp(), b + 1.7, 0.35, 0)]
    b = B[6]; sfx += [(A.splash(), b + .05, 0.4, 0), (A.stamp(), b + .55, 0.4, 0), (A.sparkles(), b + .9, 0.25, 0)] + [(A.pop(), b + 1.0 + k * .4, 0.2, (-.3, .3)[k % 2]) for k in range(5)]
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
