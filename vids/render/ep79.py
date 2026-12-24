"""Ep 79 Sailor Clock (daily run Dec 24, 2026): template v2 standard, Fenrir, lo-fi, for Dec 29.
The New Year's Eve ball drop came from time balls: a ball dropped down a pole at a set time each day so ship captains
could set their chronometers (first at Greenwich, 1833, at 1 p.m.). New York's New Year's party at the Times tower
ended in fireworks until the city banned them; on Dec 31, 1907 a 700-pound iron-and-wood ball lit with bulbs was
lowered from the tower's flagpole instead (Times Square Alliance history page; NPR Dec 31, 2024; NYPL blog;
Britannica; Smithsonian Magazine Dec 31, 2024). No hour, ban year or bulb count on screen."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep79'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["YEAR'S", 'BALL', 'DROP', 'SAILORS.', 'WHY'], 1: ['FIREWORKS.'],
                                                    2: ['BUT', 'BANNED', 'NEW', 'TRICK.'], 3: ['TIME', 'BALL.'],
                                                    4: ['EVERY', 'DAY', 'SAME', 'TIME.'], 5: ['CAPTAINS', 'CLOCKS'],
                                                    6: ['1907,', 'GLOWING', 'BALL', 'MIDNIGHT.'], 7: ['IRON', 'WOOD,', '700', 'POUNDS.'],
                                                    8: ['SAILORS', 'COUNTDOWN', 'EVERYONE.']})
def split_chunk(chunks, i, head, frac):  # long lines: two short captions, so they never cover the art
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 6, 'So in 1907, New York dropped a glowing ball of its own.', .74)
CHUNKS = split_chunk(CHUNKS, 2, 'But the city banned them.', .45)
CHUNKS = split_chunk(CHUNKS, 0, "The New Year's Eve ball drop was borrowed from sailors.", .66)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'SAILOR TRICK?!'
CORNER_FUZZ = 'shock'
SERIES = None

RED, RED_D = (226, 72, 58), (168, 44, 40)
STONE, STONE_D = (190, 176, 160), (142, 128, 116)
NAVY = (44, 60, 104)
GULL, GULL_G = (250, 250, 246), (170, 180, 196)
BEAK = (250, 186, 60)
HULL, HULL_D = (150, 92, 60), (110, 64, 42)
SAIL = (250, 240, 214)
GOLD = (250, 206, 90)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(8, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0, size=46):
    if s <= 0.02: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(8, int(size * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s * size / 46, x + w / 2, y + 34 * s * size / 46], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

# ------------------------------------------------------------ backgrounds
SEA_Y = 1000
TOWER_X, POLE_TOP, BALL_TOP, BALL_BOT, TOWER_TOP = 380, 430, 500, 720, 790

def _harbor():
    img = bg_canvas([(0, (78, 70, 128)), (0.28, (196, 120, 140)), (0.47, (252, 186, 120)), (0.52, (96, 150, 180)),
                     (1, (40, 80, 120))], glows=[(820, 900, 380, (255, 226, 160), 0.6)])
    def fn(pen):
        pen.ell(820, 960, 120, 120, fill=(255, 214, 140), outline=None, amp=0.5)               # setting sun
        pen.poly([(-20, SEA_Y), (1100, SEA_Y), (1100, 1940), (-20, 1940)], (70, 128, 168), w=6, amp=0.6)
        for k in range(9):                                                               # wave lines
            y = SEA_Y + 50 + k * k * 12
            for x0 in range(-40 + (k % 2) * 70, 1100, 150):
                pen.line([(x0, y), (x0 + 30, y - 10), (x0 + 60, y)], (150, 196, 220), 4, amp=0.3)
        pen.poly([(-20, 1110), (520, 1110), (520, 1170), (-20, 1170)], STONE_D, w=6, amp=0.6)  # quay
        # stone tower
        pen.poly([(TOWER_X - 110, 1130), (TOWER_X - 86, TOWER_TOP), (TOWER_X + 86, TOWER_TOP), (TOWER_X + 110, 1130)], STONE, w=7, amp=0.8)
        for k in range(7):
            y = TOWER_TOP + 40 + k * 48
            pen.line([(TOWER_X - 92 - k * 2.5, y), (TOWER_X + 92 + k * 2.5, y)], STONE_D, 4, amp=0.5)
        pen.poly(rrect(TOWER_X - 30, 950, TOWER_X + 30, 1060, 26), (60, 52, 70), w=5, amp=0.4)   # door
        pen.poly([(TOWER_X - 110, TOWER_TOP + 6), (TOWER_X - 110, TOWER_TOP - 34), (TOWER_X + 110, TOWER_TOP - 34),
                  (TOWER_X + 110, TOWER_TOP + 6)], STONE_D, w=6, amp=0.5)
        pen.poly([(TOWER_X - 9, TOWER_TOP - 30), (TOWER_X - 9, POLE_TOP), (TOWER_X + 9, POLE_TOP), (TOWER_X + 9, TOWER_TOP - 30)],
                 (120, 110, 104), w=4, amp=0.2)                                           # pole
        pen.line([(TOWER_X - 40, POLE_TOP + 10), (TOWER_X + 40, POLE_TOP + 10)], OUT, 8, amp=0.2)
        for x in (TOWER_X - 40, TOWER_X + 40):
            pen.line([(x, POLE_TOP + 10), (TOWER_X, TOWER_TOP - 34)], (90, 84, 80), 3, amp=0.3)
    return make_sprite(W, H, fn, seed=2, base=img)
HARBOR = _harbor()

def _city():
    img = bg_canvas([(0, (16, 18, 52)), (0.45, (44, 40, 98)), (0.6, (70, 56, 110)), (1, (30, 26, 60))],
                    glows=[(540, 600, 520, (120, 90, 170), 0.4)])
    def fn(pen):
        rng = random.Random(7)
        for k in range(40):
            pen.dot(rng.uniform(0, 1080), rng.uniform(60, 560), rng.uniform(2, 4), (250, 246, 220))
        xs = [(-20, 150, 860), (130, 280, 760), (260, 400, 900), (680, 820, 880), (800, 950, 740), (930, 1100, 830)]
        for x0, x1, top in xs:                                                                 # generic skyline
            pen.poly([(x0, 1180), (x0, top), (x1, top), (x1, 1180)], (34, 34, 70), w=5, amp=0.5)
            for wy in range(top + 40, 1160, 70):
                for wx in range(int(x0) + 26, int(x1) - 20, 46):
                    if rng.random() < 0.45:
                        pen.poly(rrect(wx, wy, wx + 20, wy + 30, 3), (250, 220, 120), outline=None, amp=0.1)
        # center tower: a narrow generic wedge (no real building)
        pen.poly([(440, 1180), (470, 600), (610, 600), (640, 1180)], (88, 82, 120), w=7, amp=0.7)
        pen.poly([(460, 600), (500, 540), (580, 540), (620, 600)], (110, 100, 140), w=6, amp=0.5)
        for wy in range(640, 1150, 60):
            pen.line([(480, wy), (600, wy)], (130, 120, 160), 4, amp=0.4)
        pen.poly([(-20, 1100), (1100, 1100), (1100, 1940), (-20, 1940)], (52, 44, 80), w=6, amp=0.5)   # street
    return make_sprite(W, H, fn, seed=3, base=img)
CITY = _city()
CITY_POLE_TOP, CITY_TOWER_TOP = 300, 540

def _panel(col1, col2):
    return downsample(bg_canvas([(0, col1), (1, col2)]), W // 2, H)
PANEL_L, PANEL_R = _panel((250, 188, 130), (90, 140, 176)), _panel((40, 38, 96), (24, 22, 58))

# ------------------------------------------------------------ sprites
def timeball(pen):                                   # 180x180 red time ball with a band
    pen.ell(90, 90, 74, 74, fill=RED, w=7)
    pen.ell(90, 90, 74, 22, fill=None, outline=RED_D, w=6, amp=0.4)
    pen.ell(64, 62, 18, 12, rot=-30, fill=(255, 180, 160), outline=None, amp=0.2)
    pen.line([(90, 14), (90, 166)], RED_D, 5, amp=0.3)
TBALL = [make_sprite(180, 180, timeball, seed=s) for s in (1, 2, 3)]

def glowball(pen):                                   # 220x220 night ball covered in little bulbs
    pen.ell(110, 110, 92, 92, fill=(120, 96, 76), w=7)
    for ring in range(-3, 4):
        yy = 110 + ring * 24
        half = math.sqrt(max(0, 92 ** 2 - (ring * 24) ** 2)) - 12
        n = max(1, int(half / 18))
        for k in range(-n, n + 1):
            pen.dot(110 + k * (half / max(1, n)), yy, 7, (255, 236, 150))
    pen.ell(80, 76, 20, 12, rot=-30, fill=(255, 250, 220), outline=None, amp=0.2)
GBALL = [make_sprite(220, 220, glowball, seed=s) for s in (1, 2, 3)]

def gull(mood):                                      # 300x320 seagull in a captain's hat, facing left
    def fn(pen):
        pen.poly([(150, 250), (130, 300), (160, 300)], BEAK, w=4, amp=0.3)
        pen.poly([(186, 250), (176, 300), (206, 300)], BEAK, w=4, amp=0.3)
        pen.ell(170, 200, 90, 74, rot=8, fill=GULL, w=6)                                     # body
        pen.poly([(200, 170), (286, 196), (250, 240), (170, 236)], GULL_G, w=5, amp=0.6)      # wing
        pen.line([(240, 214), (284, 200)], OUT, 4, amp=0.3)
        pen.poly([(250, 214), (296, 230), (254, 248)], GULL_G, w=4, amp=0.4)                 # tail
        pen.ell(110, 112, 62, 58, fill=GULL, w=6)                                            # head
        pen.poly([(54, 118), (2, 128), (54, 140)], BEAK, w=5, amp=0.3)                       # beak
        pen.dot(36, 130, 4, (220, 80, 60))
        if mood == 'up':
            pen.ell(90, 100, 15, 17, fill=(255, 255, 255), w=4, amp=0.2); pen.dot(86, 92, 8, OUT)
        else:
            pen.ell(90, 106, 14, 15, fill=(255, 255, 255), w=4, amp=0.2); pen.dot(86, 108, 7, OUT)
        pen.poly([(62, 72), (158, 66), (164, 46), (60, 50)], NAVY, w=5, amp=0.4)             # cap crown
        pen.poly([(56, 72), (166, 66), (170, 80), (52, 86)], (250, 250, 250), w=4, amp=0.3)  # white band
        pen.poly([(48, 84), (100, 78), (60, 98), (24, 96)], OUT, outline=None, amp=0.2)      # peak
        pen.ell(110, 60, 10, 8, fill=GOLD, w=3, amp=0.1)
        pen.line([(80, 170), (110, 196), (130, 220)], GOLD, 4, amp=0.3)                      # watch chain
    return fn
GULLS = {m: [make_sprite(300, 320, gull(m), seed=s) for s in (1, 2, 3)] for m in ('norm', 'up')}

def ship(pen):                                       # 560x560 small ship, bow to the left
    pen.line([(300, 40), (300, 420)], (110, 80, 60), 12, amp=0.3)                            # mast
    pen.poly([(310, 60), (500, 380), (310, 380)], SAIL, w=6, amp=0.8)
    pen.poly([(290, 90), (140, 380), (290, 380)], SAIL, w=6, amp=0.8)
    pen.poly([(300, 30), (360, 46), (300, 62)], RED, w=4, amp=0.3)                           # pennant
    pen.poly([(30, 400), (540, 400), (480, 520), (100, 520)], HULL, w=7, amp=0.8)
    pen.line([(70, 440), (510, 440)], HULL_D, 5, amp=0.4)
    for x in (150, 250, 350, 450):
        pen.ell(x, 476, 14, 14, fill=(240, 220, 170), w=4, amp=0.2)
SHIP = [make_sprite(560, 560, ship, seed=s) for s in (1, 2, 3)]

def clockface(pen):                                  # 300x300 clock without hands
    pen.ell(150, 150, 130, 130, fill=(252, 248, 236), w=9)
    pen.ell(150, 150, 112, 112, fill=None, outline=(200, 190, 170), w=4, amp=0.3)
    for k in range(12):
        a = k * math.pi / 6
        r0 = 92 if k % 3 else 80
        pen.line([(150 + r0 * math.sin(a), 150 - r0 * math.cos(a)), (150 + 106 * math.sin(a), 150 - 106 * math.cos(a))], OUT, 6 if k % 3 == 0 else 4, amp=0.1)
CLOCK = [make_sprite(300, 300, clockface, seed=s) for s in (1, 2, 3)]

def draw_hands(img, cx, cy, s, hour_a, min_a):
    d = ImageDraw.Draw(img)
    for a, L, w in ((hour_a, 60, 14), (min_a, 92, 9)):
        x1, y1 = cx + L * s * math.sin(a), cy - L * s * math.cos(a)
        d.line([(cx, cy), (x1, y1)], fill=OUT, width=max(2, int(w * s)))
    d.ellipse([cx - 12 * s, cy - 12 * s, cx + 12 * s, cy + 12 * s], fill=RED, outline=OUT, width=3)

def watch(pen):                                      # 200x240 open pocket watch
    pen.ell(100, 40, 22, 18, fill=None, outline=GOLD, w=8, amp=0.2)
    pen.ell(100, 140, 88, 88, fill=GOLD, w=7)
    pen.ell(100, 140, 70, 70, fill=(252, 248, 236), w=5, amp=0.3)
    for k in range(12):
        a = k * math.pi / 6
        pen.line([(100 + 56 * math.sin(a), 140 - 56 * math.cos(a)), (100 + 66 * math.sin(a), 140 - 66 * math.cos(a))], OUT, 4, amp=0.1)
WATCH = [make_sprite(200, 240, watch, seed=s) for s in (1, 2, 3)]

HAT_COLS = [(240, 90, 120), (90, 190, 230), (250, 200, 70), (130, 210, 120), (190, 120, 230)]
def party_hat(col):
    def fn(pen):                                     # 120x180 cone party hat over a round blob (no faces)
        pen.ell(60, 150, 50, 34, fill=(120, 104, 150), w=5, amp=0.4)
        pen.poly([(20, 126), (60, 20), (100, 126)], col, w=5, amp=0.4)
        for k in range(3):
            y = 50 + k * 26
            pen.line([(60 - (y - 20) * 0.38, y + 10), (60 + (y - 20) * 0.38, y + 10)], (255, 255, 255), 5, amp=0.3)
        pen.ell(60, 18, 14, 14, fill=(255, 255, 255), w=4, amp=0.2)
    return fn
HATS = [[make_sprite(120, 180, party_hat(c), seed=s) for s in (1, 2, 3)] for c in HAT_COLS]

def stamp(pen):                                      # 760x300 BANNED stamp
    pen.poly(rrect(20, 30, 740, 270, 40), None, outline=(220, 40, 40), w=18, amp=1.2)
    pen.poly(rrect(48, 56, 712, 244, 28), None, outline=(220, 40, 40), w=7, amp=1.0)
    pen.text((380, 152), 'BANNED', 150, (220, 40, 40))
STAMP = make_sprite(760, 300, stamp, seed=4)

def weight(pen):                                     # 300x260 cartoon weight block
    pen.poly([(50, 250), (80, 80), (220, 80), (250, 250)], (90, 92, 104), w=7, amp=0.6)
    pen.ell(150, 60, 46, 40, fill=None, outline=(90, 92, 104), w=18, amp=0.3)
    pen.ell(150, 60, 46, 40, fill=None, outline=OUT, w=4, amp=0.3)
    pen.text((150, 176), '700 LB', 62, (252, 248, 240), stroke=5, stroke_fill=OUT)
WEIGHT = [make_sprite(300, 260, weight, seed=s) for s in (1, 2, 3)]

def smoke(pen):
    for (x, y, r) in ((60, 60, 36), (96, 44, 30), (40, 34, 24), (90, 80, 26)):
        pen.ell(x, y, r, r, fill=(150, 146, 170), outline=None, amp=0.6)
SMOKE = make_sprite(140, 120, smoke, seed=5)
FUZZ_H, FUZZ_W = fuzz_sprites('happy'), fuzz_sprites('shock')

# ------------------------------------------------------------ helpers
def firework(img, cx, cy, u, col, n=14, r=150):
    """burst: u 0..1 expands then fades"""
    if not (0 < u < 1): return
    d = ImageDraw.Draw(img)
    rr = r * ease_out(u)
    a_ = int(255 * (1 - u ** 2))
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(n):
        a = 2 * math.pi * k / n
        x0, y0 = cx + rr * 0.55 * math.cos(a), cy + rr * 0.55 * math.sin(a)
        x1, y1 = cx + rr * math.cos(a), cy + rr * math.sin(a) + 30 * u * u
        dl.line([(x0, y0), (x1, y1)], fill=col + (a_,), width=9)
        dl.ellipse([x1 - 8, y1 - 8, x1 + 8, y1 + 8], fill=(255, 255, 240, a_))
    img.alpha_composite(lay)
    glow(img, cx, cy, r * 0.9, col, 0.35 * (1 - u))

def speed_lines(img, x, y, u):
    if u <= 0.02: return
    d = ImageDraw.Draw(img)
    for k in (-1, 0, 1):
        d.line([(x + 46 * k, y - 84), (x + 46 * k, y - 180)], fill=(255, 255, 255), width=7)

def ball_y(p):                                       # p 0..1 along the harbor pole
    return lerp(BALL_TOP, BALL_BOT, p)

def harbor_base(frame, bp, gull_mood='norm', cam=1.0):
    img = HARBOR.copy()
    paste(img, TBALL[boil(frame)], TOWER_X, ball_y(bp), 1.0)
    paste(img, SHIP[boil(frame)], 790, 870 + 6 * math.sin(frame / 12), 1.0, rot=1.5 * math.sin(frame / 15))
    return img

def crowd(img, frame, t, y=1130, n=9, bounce=1.0):
    for k in range(n):
        x = 60 + k * (960 / (n - 1))
        b = bounce * 14 * abs(math.sin(t * 6 + k * 1.3))
        paste(img, HATS[k % 5][boil(frame, off=k)], x, y - b + 20 * (k % 2), 0.95)

# scene starts at lines 0,1,2,3,4,6,7,8 (lines 4-5 share the clock scene)
IDX = [0, 1, 2, 3, 4, 6, 7, 8]
B = [0] + [starts[i] - 0.12 for i in IDX[1:]] + [DUR]

# ------------------------------------------------------------ scenes
def s1(tl, frame, sd):        # FRAME ONE: the red time ball already sliding down; the gull captain clicks his watch
    p = lerp(0.35, 1.0, ease_in(seg(tl, 0.0, 0.9)))
    img = harbor_base(frame, p)
    if tl < 0.9: speed_lines(img, TOWER_X, ball_y(p), 1 - seg(tl, 0.6, 0.9))
    if tl >= 0.9:
        sh = 1 - seg(tl, 0.9, 1.2)
        for j in range(3):
            sparkle(img, TOWER_X - 90 + 90 * j, BALL_BOT + 90, 30 * math.sin(math.pi * seg(tl, 0.9 + j * 0.05, 1.5 + j * 0.05)))
    up = tl < 2.4
    paste(img, GULLS['up' if up else 'norm'][boil(frame)], 690, 860, 0.9, rot=12 if up else 0)
    w = ease_back(seg(tl, 1.0, 1.3))
    if w > 0.02:
        paste(img, WATCH[boil(frame)], 900, 690, 0.95 * w)
        draw_hands(img, 900, 690 + 24 * 0.95, 0.62 * w, math.radians(30), math.radians(lerp(330, 360, ease(seg(tl, 1.2, 1.6)))))
        if seg(tl, 1.5, 1.7) > 0 and tl < 2.2: tag(img, 900, 560, 'CLICK!', col=HL, s=ease_back(seg(tl, 1.5, 1.7)))
    if tl > 3.0:
        overlay(img, 'WHY A BALL?', ease_back(seg(tl, 3.05, 3.35)))
    return img

def s2(tl, frame, sd):        # FIREWORKS: the city's old New Year's party
    img = CITY.copy()
    for k, (fx, fy, c, t0) in enumerate([(300, 380, (255, 120, 150), 0.1), (760, 330, (120, 220, 255), 0.5),
                                         (540, 240, (255, 220, 100), 0.9), (220, 600, (160, 255, 160), 1.4),
                                         (860, 560, (255, 160, 90), 1.8), (520, 420, (240, 140, 255), 2.3)]):
        for rep in range(2):
            firework(img, fx, fy, seg(tl, t0 + rep * 1.6, t0 + rep * 1.6 + 1.1), c)
    crowd(img, frame, tl)
    tag(img, 540, 1000, "NEW YEAR'S", col=(252, 246, 230), s=ease_back(seg(tl, 0.2, 0.5)))
    overlay(img, 'FIREWORKS!', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s3(tl, frame, sd):        # THE BUT: BANNED stamp slams; the sparks fizzle; a ? pops
    img = CITY.copy()
    fz = seg(tl, 0.0, 0.5)
    firework(img, 540, 400, 0.55 + 0.4 * fz, (255, 200, 110))
    for k in range(4):
        u = seg(tl, 0.5 + k * 0.15, 2.4 + k * 0.15)
        if 0 < u < 1: paste(img, SMOKE, 300 + 160 * k, 520 - 140 * u, 0.9 + 0.5 * u, alpha=0.8 * (1 - u))
    crowd(img, frame, tl, bounce=1 - seg(tl, 0.4, 0.8))
    st = seg(tl, 0.25, 0.5)
    if st > 0:
        sc = lerp(2.2, 1.1, ease_in(st)) if st < 1 else 1.1
        paste(img, STAMP, 540, 700, sc, rot=-12, alpha=min(1, st * 2))
    q = ease_back(seg(tl, 1.6, 1.9))
    if q > 0.02:
        ImageDraw.Draw(img).text((540, 940), '?', font=font(FONT_CAP, int(200 * q)), fill=HL, anchor='mm', stroke_width=12, stroke_fill=OUT)
    img = shake(img, 18 * (1 - seg(tl, 0.5, 0.8)) if tl > 0.5 else 0, frame)
    overlay(img, 'BANNED!' if tl < 1.5 else 'NEW TRICK?', ease_back(seg(tl, 0.5, 0.8)) if tl < 1.5 else ease_back(seg(tl, 1.5, 1.8)))
    return img

def s4(tl, frame, sd):        # TIME BALL: back at the harbor, the ball sits ready at the top; tag points at it
    p = 0.0 if tl > 0.6 else lerp(1.0, 0.0, ease(seg(tl, 0.0, 0.6)))
    img = harbor_base(frame, p)
    paste(img, GULLS['up'][boil(frame)], 690, 860, 0.9, rot=12)
    z = lerp(1.0, 1.35, ease(seg(tl, 0.3, sd)))
    t_ = ease_back(seg(tl, 0.6, 0.9))
    if t_ > 0.02:
        tag(img, TOWER_X + 230, BALL_TOP - 10, 'TIME BALL', col=HL, s=t_, size=52)
    glow(img, TOWER_X, BALL_TOP, 130, (255, 230, 170), 0.35 * t_)
    return camera(img, z, TOWER_X + 120, BALL_TOP + 220)

def s5(tl, frame, sd):        # EVERY DAY + SET CLOCKS: days flip and the ball drops each day; then the captain matches his clock
    img = HARBOR.copy()
    split = starts[5] - B[4]
    paste(img, SHIP[boil(frame)], 790, 870 + 6 * math.sin(frame / 12), 1.0, rot=1.5 * math.sin(frame / 15))
    if tl < split:
        per = split / 3
        k = min(2, int(tl / per)); u = (tl - k * per) / per
        p = ease_in(seg(u, 0.45, 0.75))
        paste(img, TBALL[boil(frame)], TOWER_X, ball_y(p), 1.0)
        if 0.45 < u < 0.8: speed_lines(img, TOWER_X, ball_y(p), 1)
        paste(img, GULLS['up'][boil(frame)], 690, 860, 0.9, rot=12)
        day = ['MON', 'TUE', 'WED'][k]
        tag(img, 820, 470, day, col=(252, 246, 230), s=ease_back(seg(u, 0.0, 0.2)), size=56)
        overlay(img, 'EVERY DAY', ease_back(seg(tl, 0.1, 0.4)))
        if u > 0.7:
            for j in range(3):
                sparkle(img, TOWER_X - 80 + 80 * j, BALL_BOT + 90, 26 * math.sin(math.pi * seg(u, 0.72 + j * 0.03, 0.98)))
    else:
        tu = tl - split
        paste(img, TBALL[boil(frame)], TOWER_X, ball_y(1.0), 1.0)
        paste(img, GULLS['norm'][boil(frame)], 300, 1000, 0.8, flip=True)
        cs = ease_back(seg(tu, 0.0, 0.35))
        if cs > 0.02:
            paste(img, CLOCK[boil(frame)], 700, 700, 1.25 * cs)
            spin = 1 - ease(seg(tu, 0.6, 1.6))
            draw_hands(img, 700, 700, 1.25 * cs, math.radians(30 + 200 * spin), math.radians(360 * 3 * spin))
            if tu > 1.6:
                tag(img, 700, 930, 'MATCH!', col=HL, s=ease_back(seg(tu, 1.6, 1.9)))
                for j in range(4):
                    sparkle(img, 560 + 90 * j, 520, 26 * math.sin(math.pi * seg(tu, 1.6 + j * 0.06, 2.3 + j * 0.06)))
        paste(img, WATCH[boil(frame)], 300, 790, 0.7)
        draw_hands(img, 300, 790 + 17, 0.45, math.radians(30), 0)
        overlay(img, 'SET THE CLOCK', ease_back(seg(tu, 0.1, 0.4)), size=96)
    return img

def s6(tl, frame, sd):        # 1907: the city tower gets a pole and lowers a glowing ball; the clock hits 12; confetti
    img = CITY.copy()
    d = ImageDraw.Draw(img)
    d.line([(540, CITY_TOWER_TOP), (540, CITY_POLE_TOP)], fill=(200, 190, 210), width=16)
    d.line([(540, CITY_TOWER_TOP), (540, CITY_POLE_TOP)], fill=OUT, width=4)
    drop = ease(seg(tl, 0.4, sd - 1.0))
    by = lerp(CITY_POLE_TOP + 20, CITY_TOWER_TOP - 90, drop)
    glow(img, 540, by, 260, (255, 220, 120), 0.55)
    paste(img, GBALL[boil(frame)], 540, by, 1.0)
    tag(img, 230, 420, '1907', col=(252, 246, 230), s=ease_back(seg(tl, 0.2, 0.5)), size=60)
    paste(img, CLOCK[boil(frame)], 850, 470, 0.7)
    mins = lerp(300, 360, ease(seg(tl, 0.4, sd - 1.0)))
    draw_hands(img, 850, 470, 0.7, 0, math.radians(mins))
    crowd(img, frame, tl, bounce=0.3 + seg(tl, sd - 1.0, sd - 0.8))
    if tl > sd - 1.0:
        rng = random.Random(3)
        cu = seg(tl, sd - 1.0, sd + 0.6)
        for k in range(40):
            x = rng.uniform(40, 1040); y = 240 + rng.uniform(0, 300) + 700 * cu * rng.uniform(0.6, 1.2)
            c = rng.choice([(255, 120, 150), (120, 220, 255), (255, 220, 100), (160, 255, 160)])
            d.rectangle([x, y, x + 16, y + 10], fill=c)
    overlay(img, 'MIDNIGHT!', ease_back(seg(tl, sd - 1.0, sd - 0.7)), y=200)
    return img

def s7(tl, frame, sd):        # IRON + WOOD, 700 LB: close on the ball; a weight block thuds down beside it
    img = CITY.copy()
    d = ImageDraw.Draw(img)
    d.line([(540, CITY_TOWER_TOP), (540, CITY_POLE_TOP)], fill=(200, 190, 210), width=16)
    by = CITY_TOWER_TOP - 90
    glow(img, 540, by, 260, (255, 220, 120), 0.45)
    paste(img, GBALL[boil(frame)], 540, by, 1.0)
    z = lerp(1.25, 1.45, ease(seg(tl, 0, sd)))
    tag(img, 330, 330, 'IRON', col=(190, 196, 210), s=ease_back(seg(tl, 0.2, 0.5)), size=52)
    tag(img, 750, 330, 'WOOD', col=(214, 164, 110), s=ease_back(seg(tl, 0.7, 1.0)), size=52)
    wd = seg(tl, 1.7, 2.0)
    if wd > 0:
        paste(img, WEIGHT[boil(frame)], 790, lerp(-100, 560, ease_in(wd)), 0.95)
    img = camera(img, z, 560, 560)
    if 2.0 < tl < 2.35: img = shake(img, 20, frame)
    return img

def s_last(tl, frame, sd):    # PAYOFF: split screen, gull captain and party crowd both watch a ball fall; the Fuzz grins
    img = Image.new('RGBA', (W, H))
    img.paste(PANEL_L, (0, 0)); img.paste(PANEL_R, (W // 2, 0))
    d = ImageDraw.Draw(img)
    p = ease_in(seg(tl, 0.3, 1.3))
    for cx, ball in ((350, TBALL), (810, GBALL)):
        d.line([(cx, 420), (cx, 900)], fill=(200, 190, 200), width=16); d.line([(cx, 420), (cx, 900)], fill=OUT, width=3)
        if ball is GBALL: glow(img, cx, lerp(500, 820, p), 230, (255, 220, 120), 0.5)
        paste(img, ball[boil(frame)], cx, lerp(500, 820, p), 1.05 if ball is TBALL else 0.9)
        if p < 0.95 and tl > 0.3: speed_lines(img, cx, lerp(500, 820, p), 1)
    d.line([(W // 2, 0), (W // 2, H)], fill=OUT, width=8)
    paste(img, GULLS['up'][boil(frame)], 150, 1040, 0.9, rot=14, flip=True)
    for k in range(4):
        b = 14 * abs(math.sin(tl * 6 + k)) * seg(tl, 1.2, 1.5)
        paste(img, HATS[k % 5][boil(frame, off=k)], 620 + k * 120, 1060 - b + 18 * (k % 2), 1.05)
    if tl > 1.3:
        for j in range(5):
            sparkle(img, 120 + j * 210, 880, 30 * math.sin(math.pi * seg(tl, 1.3 + j * 0.05, 2.0 + j * 0.05)))
    f = ease_back(seg(tl, 1.6, 2.0))
    if f > 0.02:
        paste(img, (FUZZ_W if tl < 2.4 else FUZZ_H)[boil(frame)], 540, lerp(1300, 1000, f) - 10 * abs(math.sin(tl * 6)), 0.6)
    overlay(img, 'COUNTDOWN', ease_back(seg(tl, 0.1, 0.4)), y=220, size=110)
    overlay(img, 'FOR ALL', ease_back(seg(tl, 0.25, 0.55)), y=330, size=110)
    return img

FNS = [s1, s2, s3, s4, s5, s6, s7, s_last]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate(FNS)]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.whoosh(0.5), 0.05, 0.3, -0.2), (A.thud(), 0.9, 0.35, -0.3), (A.tick(1400, 0.06, 0.5), 1.5, 0.3, 0.4)]
    sfx += [(A.whoosh(0.6), B[1], 0.25, 0)] + [(A.pop(), B[1] + 0.25 + k * 0.42, 0.25, -0.5 + k * 0.2) for k in range(6)]
    sfx += [(A.crowd(), B[1] + 0.3, 0.15, 0)]
    sfx += [(A.stamp(), B[2] + 0.45, 0.5, 0), (A.boing(), B[2] + 1.6, 0.25, 0)]
    sfx += [(A.chime(), B[3] + 0.6, 0.25, -0.2)]
    per = (starts[5] - B[4]) / 3
    sfx += [(A.whoosh(0.4), B[4] + k * per + per * 0.45, 0.25, -0.3) for k in range(3)]
    sfx += [(A.tick(1200, 0.08, 0.6), starts[5] - 0.1 + 0.6, 0.3, 0.2), (A.chime(), starts[5] + 1.5, 0.3, 0)]
    sfx += [(A.tick(1300, 0.08, 0.8), B[5] + 0.4, 0.25, 0.3), (A.whoosh(0.8, False), B[5] + 0.5, 0.25, 0),
            (A.crowd(), B[6] - 1.0, 0.25, 0), (A.sparkles(), B[6] - 1.0, 0.3, 0)]
    sfx += [(A.pop(), B[6] + 0.25, 0.25, -0.3), (A.pop(), B[6] + 0.75, 0.25, 0.3), (A.thud(), B[6] + 2.0, 0.5, 0.2)]
    sfx += [(A.whoosh(0.6), B[7] + 0.3, 0.3, 0), (A.sparkles(), B[7] + 1.3, 0.3, 0), (A.pop(), B[7] + 1.7, 0.3, 0),
            (A.chime(), B[7] + 2.2, 0.3, 0.2)]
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
