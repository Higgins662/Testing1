"""Ep 34 The Space Prank (standard) · 12 Days of Weird Christmas, Day 3: on Dec 16, 1965, the Gemini 6 crew reported an
object going north to south in a polar orbit, then played "Jingle Bells" on a tiny Hohner harmonica and five small bells,
the first musical instruments played in space. Mission Control: "You're too much." Both are at the Smithsonian.
Sources: Smithsonian magazine (60th anniversary piece), NASM "Tom Stafford's Jingle Bells and Wally Schirra's Harmonica"
(2014), Smithsonian Music "Harmonica used aboard Gemini 6"."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep34'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.3, 1: 0.3, 3: 0.3, 4: 0.3},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['FIRST', 'INSTRUMENTS', 'PRANK.'], 1: ['1965:', 'NORTH', 'SOUTH,', 'POLAR'],
                                                    2: ['SECRET', 'PLAN:', '"JINGLE', 'BELLS,"'], 3: ['TINY', 'HARMONICA', 'FIVE'],
                                                    4: ['SMITHSONIAN.'], 5: ['"YOU\'RE', 'TOO', 'MUCH."']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'A PRANK IN ORBIT'
SERIES = ('12 Days of Weird Christmas', 3, 12)

HULL = (196, 200, 210)
HULL_D = (120, 126, 140)
EARTH = (70, 130, 200)
LAND = (96, 170, 110)
STOCK = (200, 60, 60)
CONSOLE = (90, 110, 100)
CONSOLE_D = (60, 76, 70)
SCREEN = (30, 60, 40)
GREEN = (120, 240, 150)
BRASS = (230, 190, 90)
HARM = (200, 206, 214)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _space():
    img = bg_canvas([(0, (10, 12, 34)), (0.6, (20, 24, 58)), (1, (30, 40, 80))], glows=[(540, 1700, 900, (90, 150, 230), 0.5)])
    def fn(pen):
        rng = random.Random(5)
        for _ in range(70):
            pen.dot(rng.uniform(0, 1080), rng.uniform(0, 1500), rng.uniform(1.5, 4), (240, 240, 255))
        pen.ell(540, 2050, 900, 640, fill=EARTH, w=7, amp=1)                    # Earth below
        for x, y, rx, ry in ((300, 1560, 160, 60), (700, 1620, 200, 70), (520, 1760, 240, 80)):
            pen.ell(x, y, rx, ry, fill=LAND, w=4, amp=3)
        pen.ell(540, 2050, 912, 652, fill=None, outline=(170, 210, 255), w=6, amp=0.5)
    return make_sprite(W, H, fn, seed=2, base=img)
SPACE = _space()

def _control():
    img = bg_canvas([(0, (46, 52, 60)), (0.6, (66, 72, 80)), (1, (40, 44, 50))], glows=[(540, 700, 520, (160, 230, 180), 0.25)])
    def fn(pen):
        pen.poly([(-40, 1180), (1120, 1180), (1120, 1960), (-40, 1960)], (70, 64, 60), w=6, amp=0.6)   # floor
        pen.poly([(40, 900), (1040, 900), (1080, 1180), (0, 1180)], CONSOLE, w=7, amp=0.6)            # long console
        pen.poly([(40, 860), (1040, 860), (1040, 905), (40, 905)], CONSOLE_D, w=6, amp=0.5)
        for k in range(10):                                         # buttons
            col = [(230, 90, 80), (250, 210, 90), (120, 220, 140)][k % 3]
            pen.ell(110 + k * 95, 1000 + (k % 2) * 50, 16, 12, fill=col, w=3, amp=0.2)
        for x in (180, 900):                                        # empty swivel chairs
            pen.poly(rrect(x - 70, 1080, x + 70, 1240, 20), (130, 70, 60), w=5, amp=0.5)
            pen.line([(x, 1240), (x, 1320)], OUT, 8, amp=0.2)
            pen.line([(x - 60, 1330), (x + 60, 1330)], OUT, 8, amp=0.2)
        pen.ell(540, 560, 240, 240, fill=SCREEN, w=10, amp=0.4)                # radar screen
        pen.ell(540, 560, 160, 160, fill=None, outline=(70, 130, 90), w=3, amp=0.3)
        pen.ell(540, 560, 80, 80, fill=None, outline=(70, 130, 90), w=3, amp=0.3)
        pen.line([(300, 560), (780, 560)], (70, 130, 90), 3, amp=0.2)
        pen.line([(540, 320), (540, 800)], (70, 130, 90), 3, amp=0.2)
        pen.poly(rrect(820, 640, 1000, 820, 20), (40, 40, 44), w=6, amp=0.4)   # speaker grille
        for k in range(5):
            pen.line([(845, 670 + k * 30), (975, 670 + k * 30)], (110, 110, 120), 5, amp=0.2)
    return make_sprite(W, H, fn, seed=3, base=img)
CONTROL = _control()

def _cabin():
    img = bg_canvas([(0, (60, 66, 80)), (1, (40, 44, 56))], glows=[(540, 880, 560, (255, 230, 180), 0.35)])
    def fn(pen):
        pen.poly([(100, 300), (980, 300), (1040, 1260), (40, 1260)], (110, 116, 130), w=7, amp=0.6)   # cabin wall
        pen.ell(540, 640, 170, 150, fill=(14, 16, 40), w=9, amp=0.4)            # window to space
        rng = random.Random(2)
        for _ in range(12):
            pen.dot(rng.uniform(420, 660), rng.uniform(530, 750), rng.uniform(2, 3.5), (240, 240, 255))
        for k in range(6):                                           # dials
            pen.ell(190 + k * 140, 1040, 40, 40, fill=(30, 34, 40), w=5, amp=0.3)
            pen.line([(190 + k * 140, 1040), (190 + k * 140 + 26, 1020)], (250, 210, 90), 4, amp=0.1)
    return make_sprite(W, H, fn, seed=4, base=img)
CABIN = _cabin()
MUSEUM = downsample(bg_canvas([(0, (58, 50, 70)), (1, (36, 30, 44))], glows=[(540, 760, 420, (255, 236, 190), 0.55)]), W, H)

# ------------------------------------------------------------ sprites
def capsule_spr(pen):                             # canvas 520x420: plain two-seat cone capsule, nose up-right
    pen.poly([(60, 330), (200, 90), (330, 70), (470, 300), (420, 380), (110, 390)], HULL, w=7, amp=0.8)
    for k in range(6):                                              # ribbing
        pen.line([(110 + k * 52, 360 - k * 4), (220 + k * 22, 100)], HULL_D, 3, amp=0.5)
    pen.poly([(90, 380), (440, 370), (460, 410), (70, 416)], (90, 70, 60), w=6, amp=0.4)   # heat shield
    pen.ell(220, 240, 44, 40, fill=(20, 24, 50), w=6, amp=0.3)                    # two windows
    pen.ell(330, 230, 44, 40, fill=(20, 24, 50), w=6, amp=0.3)
    pen.line([(300, 80), (330, 10)], OUT, 5, amp=0.2)                              # antenna
    pen.dot(332, 8, 8, (230, 90, 80))
CAP = [make_sprite(520, 420, capsule_spr, seed=s) for s in (1, 2, 3)]

def stocking(pen):                                # canvas 140x170
    pen.poly([(30, 30), (100, 30), (104, 120), (130, 138), (124, 160), (64, 160), (40, 140), (34, 120)], STOCK, w=5, amp=0.7)
    pen.poly(rrect(20, 12, 110, 44, 10), (250, 244, 230), w=4, amp=0.4)
STOCKING = [make_sprite(140, 170, stocking, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def harmonica(pen):                               # canvas 300x120: tiny 4-hole harmonica (no brand)
    pen.poly(rrect(20, 20, 280, 100, 14), HARM, w=6, amp=0.4)
    pen.poly(rrect(20, 48, 280, 72, 6), (90, 70, 60), w=4, amp=0.2)
    for k in range(4):
        pen.poly(rrect(52 + k * 56, 52, 84 + k * 56, 68, 3), (30, 24, 24), w=2, amp=0.1)
HARMO = [make_sprite(300, 120, harmonica, seed=s) for s in (1, 2, 3)]

def bell(pen):                                    # canvas 110x110 sleigh bell
    pen.ell(55, 60, 40, 40, fill=BRASS, w=5, amp=0.4)
    pen.line([(22, 66), (88, 66)], (150, 110, 40), 5, amp=0.2)
    pen.dot(55, 82, 7, OUT)
    pen.ell(55, 18, 10, 8, fill=None, outline=OUT, w=4, amp=0.1)
    pen.line([(36, 44), (46, 36)], (255, 250, 220), 5, amp=0.1)
BELL = [make_sprite(110, 110, bell, seed=s) for s in (1, 2, 3)]

def note(img, x, y, s, a=1.0, col=(255, 240, 200)):
    if a <= 0.02: return
    d = ImageDraw.Draw(img)
    r = 18 * s
    d.ellipse([x - r * 1.2, y - r, x + r * 1.2, y + r], fill=col, outline=OUT, width=4)
    d.line([(x + r * 1.1, y), (x + r * 1.1, y - 70 * s)], fill=OUT, width=int(7 * s))
    d.line([(x + r * 1.1, y - 70 * s), (x + r * 2.4, y - 48 * s)], fill=OUT, width=int(7 * s))

def radio_rings(img, x, y, t, n=3):
    d = ImageDraw.Draw(img)
    for k in range(n):
        ph = (t * 0.9 + k / n) % 1
        r = 30 + 160 * ph
        d.arc([x - r, y - r, x + r, y + r], 200, 340, fill=(160, 220, 255, int(255 * (1 - ph))), width=6)

def fuzz_stock(img, frame, t, x, y, shock=False, bounce=0.0, s=1.0):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 * s + 4 * math.sin(t * 5) - bounce, 0.36 * s)
    paste(img, STOCKING[boil(frame)], x, y + 20 * s, 0.9 * s)

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 0.12, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a capsule giggles above Earth, radio squiggles pop from the antenna
    img = SPACE.copy()
    wob = 4 * math.sin(tl * 9) * (0.5 + 0.5 * math.sin(tl * 1.3))
    cx, cy = 540, 920 + 14 * math.sin(tl * 1.4)
    paste(img, CAP[boil(frame)], cx, cy, 1.55, rot=-8 + wob)
    radio_rings(img, cx + 20, cy - 360, tl)
    fuzz_stock(img, frame, tl, cx - 40, cy - 40, shock=tl > 2.2, s=0.8)
    for k in range(3):                                            # giggle marks
        ph = (tl * 1.2 + k / 3) % 1
        ImageDraw.Draw(img).text((cx + 260 + 30 * k, cy - 120 - 120 * ph), 'ha', font=font(FONT_CAP, 46),
                                 fill=(255, 240, 200), anchor='mm', stroke_width=5, stroke_fill=OUT)
    return camera(img, lerp(1.06, 1.0, ease(seg(tl, 0, sd))), 540, 900)

def s2(tl, frame, sd):        # OBJECT: N -> S on the radar, empty mission control
    img = CONTROL.copy()
    d = ImageDraw.Draw(img)
    ang = tl * 2.2                                                # sweep
    for k in range(10):
        a = ang - k * 0.06
        d.line([(540, 560), (540 + 230 * math.cos(a), 560 + 230 * math.sin(a))], fill=(60, 180, 100, 255 - k * 22), width=5)
    u = ease(seg(tl, 0.3, sd - 0.3))
    by = lerp(360, 760, u)
    glow(img, 540, by, 50, GREEN, 0.6)
    d.ellipse([528, by - 12, 552, by + 12], fill=GREEN, outline=OUT, width=3)
    d.text((540, 300), 'N', font=font(FONT_CAP, 56), fill=GREEN, anchor='mm', stroke_width=5, stroke_fill=OUT)
    d.text((540, 830), 'S', font=font(FONT_CAP, 56), fill=GREEN, anchor='mm', stroke_width=5, stroke_fill=OUT)
    for k in range(3):
        ph = (tl * 0.8 + k / 3) % 1
        d.arc([910 - 40 - 80 * ph, 730 - 40 - 80 * ph, 910 + 40 + 80 * ph, 730 + 40 + 80 * ph], -40, 40, fill=(200, 230, 255), width=5)
    overlay(img, 'NORTH TO SOUTH', ease_back(seg(tl, 0.15, 0.45)), y=200, size=96)
    return img

def s3(tl, frame, sd):        # SECRET PLAN: the speaker crackles, notes burst out, a stamp lands
    img = CONTROL.copy()
    d = ImageDraw.Draw(img)
    rng = random.Random(9)
    for k in range(9):
        ph = (tl * 0.55 + k / 9) % 1
        x = 910 - 700 * ph + 40 * math.sin(k * 2 + tl * 3)
        y = 730 - 300 * math.sin(math.pi * ph) + rng.uniform(-60, 60)
        note(img, x, y, 1.1, a=seg(tl, 0.1 + k * 0.05, 0.3 + k * 0.05),
             col=[(255, 240, 200), (255, 210, 110), (190, 230, 255)][k % 3])
    sh = 6 * math.sin(tl * 40) * (1 - seg(tl, 0, 0.6))
    d.rounded_rectangle([820 + sh, 640, 1000 + sh, 820], 20, outline=(250, 210, 90), width=6)
    st = ease_back(seg(tl, 1.2, 1.5))
    if st > 0.02:
        sc = lerp(1.6, 1.0, st)
        d.rounded_rectangle([200, 940, 560, 1060], 10, fill=(240, 232, 206), outline=OUT, width=5)   # clipboard
        tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((380, 1000), 'SECRET PLAN', font=font(FONT_CAP, int(54 * sc)), fill=(200, 50, 50), anchor='mm')
        img.alpha_composite(tmp.rotate(8, center=(380, 1000)))
    overlay(img, 'SECRET PLAN', ease_back(seg(tl, 0.15, 0.45)), y=200)
    return img

def s4(tl, frame, sd):        # HARMONICA + BELLS: floating and jingling in zero-g
    img = CABIN.copy()
    hx, hy = 540 + 60 * math.sin(tl * 0.9), 860 + 30 * math.sin(tl * 1.3)
    paste(img, HARMO[boil(frame)], hx, hy, 1.4, rot=12 * math.sin(tl * 0.8))
    for k in range(5):
        a = k * 1.256 + tl * 0.7
        bx, by = 540 + 300 * math.cos(a), 880 + 160 * math.sin(a) + 14 * math.sin(tl * 9 + k)
        paste(img, BELL[boil(frame, off=k)], bx, by, 1.0, rot=18 * math.sin(tl * 8 + k))
    for k in range(5):
        ph = (tl * 0.7 + k / 5) % 1
        note(img, hx + 80 + 200 * ph, hy - 80 - 260 * ph, 0.8, a=clamp(1.2 - ph, 0, 1))
    fuzz_stock(img, frame, tl, 860, 520, s=0.8)
    overlay(img, 'HARMONICA + BELLS', ease_back(seg(tl, 0.15, 0.45)), y=230, size=90)
    return img

def s5(tl, frame, sd):        # museum case, then the speaker's reply: YOU'RE TOO MUCH; the Fuzz bounces
    t5 = starts[5] - B[4]
    if tl < t5 - 0.1:
        img = MUSEUM.copy()
        d = ImageDraw.Draw(img)
        d.polygon([(300, 360), (780, 360), (900, 1200), (180, 1200)], fill=(255, 240, 200, 40))
        d.rounded_rectangle([260, 640, 820, 1080], 16, fill=(200, 220, 230, 90), outline=OUT, width=7)   # glass case
        d.rectangle([220, 1080, 860, 1200], fill=(110, 80, 64), outline=OUT, width=7)
        paste(img, HARMO[boil(frame)], 470, 900, 0.9)
        for k in range(5):
            paste(img, BELL[boil(frame, off=k)], 380 + k * 70, 1010, 0.55)
        sparkle(img, 640, 720, 26 * abs(math.sin(tl * 3)))
        d.line([(300, 680), (360, 660)], fill=(255, 255, 255), width=6)
        overlay(img, 'SMITHSONIAN', ease_back(seg(tl, 0.15, 0.45)), y=230)
        return img
    img = CONTROL.copy()
    d = ImageDraw.Draw(img)
    a = ease_back(seg(tl, t5, t5 + 0.35))
    if a > 0.02:
        bw, bh = 640 * a, 170 * a
        cx, cy = 600, 560
        d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], 40, fill=(252, 248, 236), outline=OUT, width=7)
        d.polygon([(cx + 180 * a, cy + bh / 2 - 4), (cx + 270 * a, cy + bh / 2 + 70 * a), (cx + 100 * a, cy + bh / 2 - 4)],
                  fill=(252, 248, 236), outline=OUT)
        d.text((cx, cy), "YOU'RE TOO MUCH.", font=font(FONT_CAP, int(64 * a)), fill=OUT, anchor='mm')
    fuzz_stock(img, frame, tl, 180, 780, bounce=abs(math.sin(tl * 4.4)) * 26 * seg(tl, t5 + 0.6, t5 + 1.0), s=1.0)
    overlay(img, "YOU'RE TOO MUCH", ease_back(seg(tl, t5 + 0.1, t5 + 0.4)), y=230, size=96)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(1.2) * 0.4, 0.05, 0.25, 0), (A.rustle(0.4), 0.3, 0.3, -0.3), (A.whistle(0.4), 1.2, 0.15, 0.3)]
    for k in range(5):
        sfx.append((A.tick(1700, 0.08, 0.5), B[1] + 0.2 + k * 1.2, 0.25, 0))       # radar pings
    sfx += [(A.wind(0.6), B[2] + 0.05, 0.3, 0.5), (A.stamp(), B[2] + 1.22, 0.45, -0.3)]
    for k in range(6):
        sfx.append((A.tick(3200 + 300 * (k % 3), 0.12, 0.6), B[3] + 0.2 + k * 0.42, 0.22, -0.4 + k * 0.16))   # little bells
    sfx += [(A.chime(1318.5), B[3] + 0.3, 0.2, 0), (A.sparkles(), B[4] + 0.3, 0.3, 0.2)]
    t5 = starts[5]
    sfx += [(A.pop(), t5 + 0.05, 0.35, 0), (A.boing(), t5 + 0.7, 0.25, -0.4), (A.pop(), END_TAG, 0.4, 0)]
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
