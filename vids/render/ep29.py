"""Ep 29 Your Tongue on a Plane (standard): in a simulated airplane cabin, salt tasted up to 30% weaker and sugar up to
20%; smell drops too; to taste like they did on the ground, the test meals needed more salt, sugar and herbs.
Sources: Fraunhofer IBP "Everything tastes different in the air" (for Lufthansa); Fraunhofer IBP paper,
J. Verbr. Lebensm. 6, 95-109 (2011), doi 10.1007/s00003-010-0630-y."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep29'
STYLE = 'folk'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["ISN'T", 'BLAND.'], 1: ['TONGUE'], 2: ['SALT', '30%', 'SUGAR', '20%.'],
                                                    3: ['SMELL'], 4: ['MORE', 'SALT,', 'SUGAR', 'HERBS.'], 5: ['ALTITUDE,', 'CHEF.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'BLAME YOUR TONGUE'
SERIES = None

PINK = (238, 132, 150)
PINK_D = (200, 92, 116)
SEAT = (70, 104, 160)
SEAT_D = (50, 78, 126)
WALLC = (236, 226, 206)
TRAYC = (196, 190, 180)
SKYW = (150, 200, 238)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ sprites
def tongue(pen, mood='frown'):
    """the tongue character, canvas 320x420"""
    pen.poly([(60, 400), (60, 170)] + [(160 + 100 * math.cos(a), 170 - 120 * math.sin(a)) for a in [math.pi * k / 20 for k in range(21)]][::-1] +
             [(260, 400)], PINK, w=6, amp=1.0)
    pen.line([(160, 120), (160, 380)], PINK_D, 6, amp=1.2)                       # middle groove
    for k in range(14):                                                          # taste-bud dots
        rng = random.Random(k * 7 + 3)
        pen.dot(rng.uniform(85, 235), rng.uniform(220, 380), 4, (250, 176, 190))
    if mood == 'happy':
        for ex in (120, 200):
            pen.dot(ex, 150, 16, (14, 14, 20)); pen.dot(ex + 5, 144, 5, (255, 255, 255))
        pen.line([(120 + 4 * i, 196 + 18 * math.sin(math.pi * i / 20)) for i in range(21)], (60, 20, 30), 6, amp=0.3)
    else:
        for ex in (120, 200):
            pen.dot(ex, 156, 15, (14, 14, 20)); pen.dot(ex + 5, 150, 4, (255, 255, 255))
        pen.line([(96, 124), (138, 136)], OUT, 6, amp=0.3); pen.line([(224, 124), (182, 136)], OUT, 6, amp=0.3)
        pen.line([(130 + 3 * i, 210 - 12 * math.sin(math.pi * i / 20)) for i in range(21)], (60, 20, 30), 6, amp=0.3)
TONGUE_F = [make_sprite(320, 420, lambda p: tongue(p, 'frown'), seed=s) for s in (1, 2, 3)]
TONGUE_H = [make_sprite(320, 420, lambda p: tongue(p, 'happy'), seed=s) for s in (1, 2, 3)]

def seat(pen):
    """airplane seat, canvas 480x640: back from y 20 to 470, cushion 440-560"""
    pen.poly(rrect(60, 20, 420, 480, 60), SEAT, w=6, amp=1)
    pen.poly(rrect(110, 10, 370, 110, 30), (236, 236, 240), w=5, amp=0.6)        # headrest cover
    pen.poly(rrect(30, 430, 450, 560, 40), SEAT_D, w=6, amp=1)
    pen.poly(rrect(0, 380, 70, 440, 20), (120, 120, 132), w=5, amp=0.5)           # armrests
    pen.poly(rrect(410, 380, 480, 440, 20), (120, 120, 132), w=5, amp=0.5)
SEATS = [make_sprite(480, 640, seat, seed=s) for s in (1, 2, 3)]

def seatback(pen):
    """the seat in front, seen from behind, with its seat-back pocket. canvas 460x520"""
    pen.poly(rrect(20, 20, 440, 520, 60), SEAT, w=6, amp=1)
    pen.poly(rrect(70, 60, 390, 180, 20), TRAYC, w=5, amp=0.6)                   # folded tray table
    pen.dot(230, 80, 9, (120, 120, 130))
    pen.poly([(70, 300), (390, 300), (380, 470), (80, 470)], SEAT_D, w=5, amp=0.8)    # pocket
SEATBACK = [make_sprite(460, 520, seatback, seed=s) for s in (1, 2, 3)]

def tray(pen):
    """tray table with a sad meal, canvas 560x220"""
    pen.poly([(20, 120), (540, 120), (500, 200), (60, 200)], TRAYC, w=6, amp=0.8)
    pen.ell(220, 110, 110, 40, fill=(250, 250, 246), w=5, amp=0.6)
    pen.ell(220, 100, 70, 22, fill=(200, 190, 150), w=4, amp=0.8)                 # beige mush
    pen.ell(200, 92, 18, 10, fill=(130, 170, 100), w=3, amp=0.5)                  # one pea-ish thing
    pen.poly([(380, 40), (450, 40), (440, 130), (390, 130)], (230, 240, 250), w=5, amp=0.5)   # cup
TRAY = [make_sprite(560, 220, tray, seed=s) for s in (1, 2, 3)]

def shaker(pen):                                       # salt shaker, canvas 160x240
    pen.poly([(40, 80), (120, 80), (130, 230), (30, 230)], (240, 244, 250), w=6, amp=0.6)
    pen.poly(rrect(36, 30, 124, 86, 20), (180, 184, 196), w=6, amp=0.5)
    for x in (62, 80, 98): pen.dot(x, 52, 5, OUT)
    pen.text((80, 160), 'S', 60, (120, 130, 150))
SHAKER = [make_sprite(160, 240, shaker, seed=s) for s in (1, 2, 3)]

def sugar(pen):                                        # sugar cube, canvas 200x200
    pen.poly([(40, 70), (120, 40), (170, 80), (170, 160), (90, 190), (40, 150)], (250, 250, 252), w=6, amp=0.6)
    pen.line([(40, 70), (90, 100), (170, 80)], OUT, 5, amp=0.4); pen.line([(90, 100), (90, 190)], OUT, 5, amp=0.4)
    for k in range(10):
        rng = random.Random(k)
        pen.dot(rng.uniform(55, 160), rng.uniform(90, 170), 3, (220, 220, 230))
SUGAR = [make_sprite(200, 200, sugar, seed=s) for s in (1, 2, 3)]

def jar(pen, col, label):                              # spice jar, canvas 160x220
    pen.poly(rrect(30, 60, 130, 210, 16), col, w=6, amp=0.6)
    pen.poly(rrect(40, 30, 120, 66, 10), (200, 120, 70), w=5, amp=0.4)
    pen.text((80, 140), label, 40, (255, 255, 255), stroke=3, stroke_fill=OUT)
JAR_H = [make_sprite(160, 220, lambda p: jar(p, (110, 160, 90), 'HERB'), seed=s) for s in (1, 2, 3)]
JAR_S = [make_sprite(160, 220, lambda p: jar(p, (230, 230, 236), 'SUGAR'), seed=s) for s in (1, 2, 3)]

def pot(pen):                                          # galley pot, canvas 460x300
    pen.poly([(40, 80), (420, 80), (390, 280), (70, 280)], (150, 156, 170), w=6, amp=0.8)
    pen.poly(rrect(20, 60, 440, 100, 16), (180, 186, 200), w=6, amp=0.6)
    pen.ell(230, 80, 180, 18, fill=(214, 150, 80), w=4, amp=0.8)                  # stew
POT = [make_sprite(460, 300, pot, seed=s) for s in (1, 2, 3)]

def nose(pen):                                         # big cartoon nose, canvas 420x420
    pen.poly([(200, 30), (250, 40), (300, 250), (360, 300), (350, 360), (280, 380), (210, 360), (150, 380),
              (80, 360), (70, 300), (130, 250)], (240, 196, 170), w=6, amp=1.0)
    pen.ell(150, 340, 30, 18, fill=(150, 100, 90), w=4, amp=0.4); pen.ell(280, 340, 30, 18, fill=(150, 100, 90), w=4, amp=0.4)
NOSE = [make_sprite(420, 420, nose, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

# ------------------------------------------------------------ backgrounds
def _cabin():
    img = bg_canvas([(0, (220, 210, 192)), (0.5, WALLC), (1, (196, 188, 176))], glows=[(840, 620, 360, (255, 248, 220), 0.4)])
    def fn(pen):
        pen.poly([(-20, -20), (1100, -20), (1100, 260), (-20, 300)], (210, 204, 196), w=6, amp=1)     # overhead bins
        pen.line([(-20, 220), (1100, 190)], (170, 164, 156), 5, amp=0.8)
        pen.poly(rrect(700, 420, 980, 800, 110), (180, 176, 170), w=6, amp=0.8)    # window frame
        pen.poly([(-20, 1200), (1100, 1200), (1100, 1960), (-20, 1960)], (120, 120, 140), w=6, amp=1)
    return make_sprite(W, H, fn, seed=2, base=img)
CABIN = _cabin()

def window_view(img, t):
    """sky and clouds inside the window"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([724, 444, 956, 776], 96, fill=SKYW + (255,))
    for k in range(4):
        x = 960 - ((t * 120 + k * 120) % 480) + 60
        y = 520 + k * 70
        for dx, r in ((-30, 26), (0, 36), (30, 26)):
            d.ellipse([x + dx - r, y - r * 0.7, x + dx + r, y + r * 0.7], fill=(255, 255, 255, 255))
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([724, 444, 956, 776], 96, fill=255)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', (W, H), 0), mask))
    img.alpha_composite(lay)
    ImageDraw.Draw(img).rounded_rectangle([724, 444, 956, 776], 96, outline=OUT, width=6)

def _lab():
    img = bg_canvas([(0, (200, 220, 230)), (1, (236, 232, 220))])
    def fn(pen):
        pen.poly([(-20, 1180), (1100, 1180), (1100, 1960), (-20, 1960)], (170, 176, 170), w=6, amp=1)
    return make_sprite(W, H, fn, seed=5, base=img)
LAB = _lab()

def _galley():
    img = bg_canvas([(0, (200, 204, 214)), (1, (170, 174, 186))])
    def fn(pen):
        pen.poly([(-20, 900), (1100, 900), (1100, 1960), (-20, 1960)], (140, 144, 158), w=6, amp=1)
        for k in range(4):
            pen.poly(rrect(60 + k * 250, 980, 280 + k * 250, 1150, 14), (170, 176, 190), w=5, amp=0.6)
    return make_sprite(W, H, fn, seed=6, base=img)
GALLEY = _galley()

def _dream():
    return downsample(bg_canvas([(0, (90, 80, 130)), (1, (150, 120, 160))], glows=[(540, 760, 500, (230, 200, 240), 0.3)]), W, H)
DREAM = _dream()

# ------------------------------------------------------------ helpers
def bar(d, x, y, w, h, v, col, label):
    d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(250, 248, 240), outline=OUT, width=6)
    fh = (h - 16) * v
    d.rounded_rectangle([x + 8, y + h - 8 - fh, x + w - 8, y + h - 8], 12, fill=col)
    d.text((x + w / 2, y + h + 46), label, font=font(FONT_CAP, 46), fill=OUT, anchor='mm')
    d.text((x + w / 2, y - 40), f'{int(round(v * 100))}%', font=font(FONT_CAP, 52), fill=(255, 255, 255), anchor='mm',
           stroke_width=6, stroke_fill=OUT)

def seat_scene(tl, frame, happy=False, bounce=0.0):
    img = CABIN.copy()
    window_view(img, tl)
    paste(img, SEATS[boil(frame)], 430, 860, 1.0)
    sp = (TONGUE_H if happy else TONGUE_F)[boil(frame)]
    paste(img, sp, 430, 740 - bounce, 0.95)
    d = ImageDraw.Draw(img)
    d.line([(300, 840), (560, 860)], fill=(60, 60, 70), width=22)                  # seatbelt
    d.rounded_rectangle([400, 832, 460, 870], 8, fill=(200, 200, 210), outline=OUT, width=4)
    paste(img, TRAY[boil(frame)], 450, 1010, 1.0)
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a frowning tongue buckled in, glaring at the tray
    img = seat_scene(tl, frame)
    if tl > starts[1] - 0.1:                                   # "Your tongue is." -> spotlight on the tongue
        glow(img, 430, 740, 260, (255, 240, 180), 0.35 * ease(seg(tl, starts[1] - 0.1, starts[1] + 0.3)))
    return img

def s2(tl, frame, sd):        # 30% WEAKER: test cabin; salt and sugar shrink as their bars drop
    img = LAB.copy()
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, 420, 990, 1140], 60, fill=(236, 230, 214), outline=OUT, width=8)   # the test cabin
    for k in range(4):
        d.rounded_rectangle([150 + k * 210, 470, 260 + k * 210, 560], 40, fill=SKYW, outline=OUT, width=5)
    d.text((330, 650), 'TEST CABIN', font=font(FONT_CAP, 54), fill=(120, 110, 100), anchor='mm')
    u_salt = ease(seg(tl, 0.8, 2.6)); u_sug = ease(seg(tl, 2.4, 4.2))
    paste(img, SHAKER[boil(frame)], 260, 860, lerp(1.1, 0.77, u_salt), alpha=lerp(1, 0.6, u_salt))
    paste(img, SUGAR[boil(frame)], 470, 880, lerp(1.0, 0.8, u_sug), alpha=lerp(1, 0.65, u_sug))
    bar(d, 640, 700, 120, 320, lerp(1, 0.7, u_salt), (150, 180, 220), 'SALT')
    bar(d, 820, 700, 120, 320, lerp(1, 0.8, u_sug), (240, 200, 120), 'SUGAR')
    for k in range(3):                                         # little down arrows as they drop
        if u_salt > 0.1 and u_salt < 1:
            d.polygon([(700, 640 + k * 10), (680, 610 + k * 10), (720, 610 + k * 10)], fill=(220, 80, 70))
    overlay(img, '30% WEAKER', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s3(tl, frame, sd):        # SMELL NAPS TOO: a dozy nose ignores the smell swirls drifting past
    img = DREAM.copy()
    d = ImageDraw.Draw(img)
    for k in range(5):                                         # smell swirls drifting by
        x = 1200 - ((tl * 220 + k * 260) % 1400)
        y = 640 + 60 * math.sin(tl * 2 + k)
        pts = [(x + 14 * i, y + 26 * math.sin(i * 0.6 + tl * 3)) for i in range(16)]
        d.line(pts, fill=(250, 220, 160), width=12)
    paste(img, NOSE[boil(frame)], 540, 860 + 6 * math.sin(tl * 1.5), 1.25, rot=4 * math.sin(tl * 1.2))
    for k in range(3):                                         # zzz
        u = (tl * 0.7 + k / 3) % 1
        d.text((700 + 60 * u, 640 - 200 * u), 'z', font=font(FONT_CAP, int(50 + 40 * u)), fill=(255, 255, 255, int(255 * (1 - u))),
               anchor='mm', stroke_width=5, stroke_fill=OUT)
    overlay(img, 'SMELL NAPS TOO', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s4(tl, frame, sd):        # MORE SALT: floating salt, sugar and herb jars shake into a galley pot
    img = GALLEY.copy()
    d = ImageDraw.Draw(img)
    paste(img, POT[boil(frame)], 540, 1000, 1.2)
    for k in range(3):
        steam = (tl * 0.6 + k / 3) % 1
        d.ellipse([480 + k * 60 - 20, 780 - 200 * steam - 20, 480 + k * 60 + 20, 780 - 200 * steam + 20],
                  fill=(255, 255, 255))
    items = [(SHAKER, 300, 0.0, (250, 250, 255)), (JAR_S, 540, 0.5, (255, 250, 230)), (JAR_H, 780, 1.0, (110, 170, 90))]
    for spr, x, t0, pc in items:
        u = ease_back(seg(tl, t0 * 0.6, t0 * 0.6 + 0.5))
        if u <= 0: continue
        shk = 18 * math.sin(tl * 22 + x) * seg(tl, t0 * 0.6 + 0.4, sd)
        paste(img, spr[boil(frame)], x + shk, 640, 1.0 * u, rot=160 + 10 * math.sin(tl * 22 + x))
        rng = random.Random(int(x))
        for i in range(14):                                    # falling grains
            v = (tl * 1.6 + rng.uniform(0, 1)) % 1
            if tl < t0 * 0.6 + 0.4: break
            gx = x + rng.uniform(-40, 40); gy = lerp(720, 900, v)
            d.ellipse([gx - 6, gy - 6, gx + 6, gy + 6], fill=pc, outline=OUT)
    overlay(img, 'MORE SALT', ease_back(seg(tl, 0.2, 0.5)))
    return shake(img, 3 if tl > 0.8 else 0, frame)

def s5(tl, frame, sd):        # payoff: the tongue tastes it and lights up; the Fuzz pops out of the seat-back pocket
    happy = tl > 0.5
    img = seat_scene(tl, frame, happy=happy, bounce=abs(math.sin(tl * 4)) * 16 * seg(tl, 0.5, 0.8))
    if happy:
        for k in range(6):
            a = k * math.pi / 3 + tl
            sparkle(img, 430 + 230 * math.cos(a), 700 + 200 * math.sin(a), 30 * abs(math.sin(tl * 3 + k)))
    u = ease_back(seg(tl, 0.9, 1.4))
    paste(img, SEATBACK[boil(frame)], 860, 1180, 0.7)
    paste(img, FUZZ[boil(frame)], 856, lerp(1120, 990, u), 0.5)
    d = ImageDraw.Draw(img)                                    # pocket front over the Fuzz
    d.polygon([(860 - 112, 1180 - 182 + 210), (860 + 112, 1180 - 182 + 210), (860 + 105, 1180 - 182 + 329), (860 - 105, 1180 - 182 + 329)],
              fill=SEAT_D, outline=OUT)
    overlay(img, 'BLAME THE ALTITUDE', ease_back(seg(tl, 0.2, 0.5)), size=86)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.chime(880), 0.1, 0.3, 0), (A.chime(1174.7), 0.35, 0.25, 0), (A.engine(2.5, 60), 0.0, 0.15, 0),
           (A.pop(), starts[1] + 0.1, 0.3, 0)]
    sfx += [(A.tick(900 - 80 * k, 0.1, 0.4), B[1] + 1.0 + k * 0.35, 0.25, -0.3) for k in range(5)]
    sfx += [(A.tick(800 - 60 * k, 0.1, 0.4), B[1] + 2.6 + k * 0.35, 0.25, 0.3) for k in range(5)]
    sfx += [(A.whoosh(0.8, False), B[2] + 0.1, 0.25, 0), (A.wind(1.5), B[2] + 0.3, 0.12, 0)]
    sfx += [(A.rustle(0.5), B[3] + 0.4 + k * 0.3, 0.3, -0.5 + 0.5 * k) for k in range(3)]
    sfx += [(A.pop(), B[3] + 0.1 + k * 0.3, 0.3, -0.4 + 0.4 * k) for k in range(3)]
    sfx += [(A.slurp(), B[4] + 0.2, 0.35, 0), (A.sparkles(), B[4] + 0.5, 0.35, 0), (A.pop(), B[4] + 1.0, 0.35, 0.5)]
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
