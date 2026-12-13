"""Ep 63 Red Coat Robins (standard, template v2, Fenrir) · 12 Days of Weird Christmas, Day 7: robins are all over
Christmas cards; one story goes it's because Victorian mail carriers wore bright red coats and were nicknamed robins,
so card makers drew robins bringing the cards. The uniform turned mostly blue by 1861; the robins stayed.
Sources: The Postal Museum "Postal uniforms"; Google Arts & Culture / The Postal Museum "Christmas through the post"
(first known card 1843); Sussex Wildlife Trust "Festive robin" (2017); Horniman Museum "Specimen of the Month: The Robin"
(2017, one of several theories)."""
import sys, math, random, json, os
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep63'
STYLE = 'ambient'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['ROBINS', 'CHRISTMAS', 'CARDS.', 'MAILMAN.'], 1: ['TOOK', 'OFF', 'MAIL'],
                                                    2: ['FIRST', '1843.'], 3: ['BUT', 'RED', 'COATS.'], 4: ['NICKNAMED', 'ROBINS.'],
                                                    5: ['ROBINS', 'DELIVERED'], 6: ['1861,', 'BLUE.'], 7: ['NEVER', 'LEFT']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'BLAME THE MAILMAN'
CORNER_FUZZ = 'shock'
SERIES = ('12 Days of Weird Christmas', 7, 12)

ROB_BACK = (128, 110, 78)
ROB_BACK_D = (98, 84, 60)
ROB_RED = (236, 112, 52)
ROB_GREY = (170, 180, 190)
ROB_BELLY = (246, 238, 222)
BEAKC = (40, 34, 36)
LEG = (150, 110, 90)
COAT_RED = (204, 40, 46)
COAT_RED_D = (150, 26, 36)
COAT_BLUE = (40, 62, 120)
COAT_BLUE_D = (28, 42, 86)
BRASS = (236, 190, 80)
CARD = (250, 244, 226)
CARD_EDGE = (196, 50, 56)
HOLLY = (52, 120, 70)
SNOW = (236, 242, 250)
DOOR = (40, 96, 74)
DOOR_D = (28, 72, 56)
WALLC = (232, 214, 186)

def overlay(img, text, u, y=270, size=110):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
SLOT = (430, 1000)                       # letter slot centre on the door

def _door():
    img = bg_canvas([(0, (40, 40, 86)), (0.3, (96, 80, 128)), (0.55, (190, 140, 150)), (1, (210, 200, 220))])
    def fn(pen):
        for y in range(300, 1500, 70):                                                   # brick wall
            off = 0 if (y // 70) % 2 else 60
            for x in range(-60 + off, 1140, 120):
                pen.poly([(x, y), (x + 114, y), (x + 114, y + 64), (x, y + 64)], (150, 74, 62), w=3, amp=0.6)
        pen.poly([(150, 420), (710, 420), (710, 1470), (150, 1470)], (230, 226, 214), w=6, amp=0.6)   # door frame
        pen.poly([(190, 460), (670, 460), (670, 1470), (190, 1470)], DOOR, w=6, amp=0.6)
        for x0, y0, x1, y1 in ((230, 510, 410, 860), (450, 510, 630, 860), (230, 1110, 410, 1420), (450, 1110, 630, 1420)):
            pen.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], DOOR_D, w=4, amp=0.5)            # panels
        pen.poly([(SLOT[0] - 120, SLOT[1] - 34), (SLOT[0] + 120, SLOT[1] - 34), (SLOT[0] + 120, SLOT[1] + 34), (SLOT[0] - 120, SLOT[1] + 34)], BRASS, w=5, amp=0.4)
        pen.poly([(SLOT[0] - 96, SLOT[1] - 10), (SLOT[0] + 96, SLOT[1] - 10), (SLOT[0] + 96, SLOT[1] + 10), (SLOT[0] - 96, SLOT[1] + 10)], (40, 30, 30), w=3, amp=0.2)
        pen.ell(610, 1010, 18, 18, fill=BRASS, w=4, amp=0.3)                                     # knob
        pen.ell(430, 640, 120, 120, fill=None, outline=HOLLY, w=26, amp=0.8)                     # wreath
        for k in range(14):
            a = k / 14 * 2 * math.pi
            pen.ell(430 + 120 * math.cos(a), 640 + 120 * math.sin(a), 30, 16, rot=math.degrees(a) + 90, fill=HOLLY, w=3, amp=0.4)
        for k in range(6):
            a = k / 6 * 2 * math.pi + 0.3
            pen.dot(430 + 118 * math.cos(a), 640 + 118 * math.sin(a), 11, (210, 40, 50))
        pen.poly([(760, 820), (1040, 820), (1040, 1120), (760, 1120)], (250, 220, 140), w=6, amp=0.6)   # lit window
        pen.line([(900, 820), (900, 1120)], OUT, 6, amp=0.3); pen.line([(760, 970), (1040, 970)], OUT, 6, amp=0.3)
        pen.poly([(740, 1120), (1060, 1120), (1060, 1160), (740, 1160)], (236, 240, 250), w=5, amp=0.8)    # sill + snow
        pen.poly([(-40, 1470), (1120, 1470), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.2)
    return make_sprite(W, H, fn, seed=2, base=img)
DOORBG = _door()

def _roofs():
    img = bg_canvas([(0, (24, 28, 70)), (0.5, (70, 60, 110)), (0.75, (150, 110, 140)), (1, (60, 50, 80))],
                    glows=[(800, 420, 260, (255, 240, 200), 0.3)])
    def fn(pen):
        rng = random.Random(4)
        for _ in range(50):
            pen.dot(rng.uniform(0, 1080), rng.uniform(60, 900), rng.uniform(1.5, 3.4), (236, 232, 250))
        pen.ell(800, 420, 60, 60, fill=(250, 244, 220), w=5, amp=0.4)
        for k, (x, w_, h) in enumerate(((-40, 300, 1150), (230, 280, 1080), (480, 320, 1180), (770, 360, 1110))):
            pen.poly([(x, h), (x + w_ / 2, h - 170), (x + w_, h), (x + w_, 1960), (x, 1960)], (54, 50, 70), w=5, amp=0.8)
            pen.poly([(x + 10, h - 8), (x + w_ / 2, h - 166), (x + w_ - 10, h - 8), (x + w_ / 2, h - 140)], SNOW, w=4, amp=0.8)
            pen.poly([(x + w_ * 0.7, h - 120), (x + w_ * 0.7 + 50, h - 120), (x + w_ * 0.7 + 50, h - 20), (x + w_ * 0.7, h - 50)], (120, 70, 60), w=4, amp=0.5)
            for j in range(2):
                wx = x + 50 + j * (w_ - 140)
                pen.poly([(wx, h + 90), (wx + 70, h + 90), (wx + 70, h + 180), (wx, h + 180)], (250, 220, 140), w=4, amp=0.4)
    return make_sprite(W, H, fn, seed=3, base=img)
ROOFS = _roofs()

def _wall(cal=False):
    img = bg_canvas([(0, (240, 226, 200)), (1, (214, 192, 160))])
    def fn(pen):
        for x in range(0, 1100, 90):
            pen.line([(x, 0), (x, 1460)], (222, 200, 168), 10, amp=0.4)                   # wallpaper stripes
        pen.poly([(-40, 1460), (1120, 1460), (1120, 1960), (-40, 1960)], (120, 84, 60), w=6, amp=0.8)   # floor
        pen.poly([(-40, 1440), (1120, 1440), (1120, 1475), (-40, 1475)], (240, 236, 226), w=4, amp=0.5)
        pen.line([(160, 420), (920, 420)], (110, 80, 60), 16, amp=0.4)                         # coat rail
        for x in (160, 920):
            pen.ell(x, 420, 18, 18, fill=BRASS, w=4, amp=0.2)
    return make_sprite(W, H, fn, seed=5, base=img)
WALL = _wall()

def _mantel():
    img = bg_canvas([(0, (110, 50, 56)), (1, (70, 30, 40))], glows=[(540, 1230, 380, (255, 170, 80), 0.55)])
    def fn(pen):
        for x in range(0, 1100, 110):
            pen.line([(x, 0), (x, 1500)], (126, 60, 66), 12, amp=0.4)
        pen.poly([(140, 820), (940, 820), (940, 1500), (140, 1500)], (226, 214, 196), w=6, amp=0.6)   # fireplace surround
        pen.poly([(300, 1000), (780, 1000), (780, 1500), (300, 1500)], (40, 26, 30), w=6, amp=0.6)
        pen.poly([(90, 780), (990, 780), (990, 830), (90, 830)], (150, 104, 70), w=6, amp=0.6)       # mantel shelf
        pen.poly([(-40, 1500), (1120, 1500), (1120, 1960), (-40, 1960)], (96, 64, 50), w=6, amp=0.8)
        pen.ell(540, 1620, 330, 90, fill=(170, 60, 60), w=5, amp=0.8)                              # rug
        for k in range(5):                                                                       # logs
            pen.ell(430 + k * 55, 1440, 70, 24, rot=(k - 2) * 8, fill=(120, 80, 50), w=4, amp=0.4)
    return make_sprite(W, H, fn, seed=6, base=img)
MANTEL = _mantel()

# ------------------------------------------------------------ sprites
def robin(pen, wing='down', eye='open', cap=False):   # canvas 300x280, European robin facing right, body centre (140, 160)
    pen.poly([(70, 160), (14, 150), (20, 196), (74, 186)], ROB_BACK_D, w=5, amp=0.4)            # tail
    pen.ell(140, 162, 84, 76, fill=ROB_BACK, w=5, amp=0.5)                                       # body
    pen.ell(150, 186, 62, 50, fill=ROB_BELLY, outline=None, amp=0.4)                             # belly
    pen.ell(178, 130, 62, 60, fill=ROB_GREY, outline=None, amp=0.4)                              # grey edge
    pen.ell(182, 134, 54, 54, fill=ROB_RED, outline=None, amp=0.4)                               # orange-red face and breast
    pen.ell(196, 88, 40, 30, fill=ROB_BACK, outline=None, amp=0.3)                               # crown
    pen.ell(150, 162, 84, 76, fill=None, w=5, amp=0.5)
    pen.poly([(232, 108), (270, 116), (232, 124)], BEAKC, w=3, amp=0.1)                          # thin beak
    if eye == 'open':
        pen.dot(212, 104, 11, (14, 12, 16)); pen.dot(216, 100, 4, (255, 255, 255))
    else:
        pen.line([(202, 104), (222, 104)], OUT, 5, amp=0.1)
    if wing == 'up':
        pen.poly([(96, 140), (110, 60), (160, 20), (190, 40), (170, 110), (150, 146)], ROB_BACK_D, w=5, amp=0.5)
    else:
        pen.ell(118, 160, 56, 30, rot=-12, fill=ROB_BACK_D, w=5, amp=0.5)
    pen.line([(132, 232), (126, 266)], LEG, 4, amp=0.2); pen.line([(158, 232), (162, 266)], LEG, 4, amp=0.2)
    if cap:                                                                                     # tiny peaked cap (no badge)
        pen.poly([(160, 78), (168, 44), (228, 40), (238, 74)], COAT_RED, w=4, amp=0.3)
        pen.poly([(228, 70), (262, 76), (240, 84)], OUT, w=2, amp=0.1)
def rset(**kw):
    return [make_sprite(300, 280, lambda p: robin(p, **kw), seed=s) for s in (1, 2, 3)]
R_DOWN, R_UP, R_WINK = rset(), rset(wing='up'), rset(eye='shut')
R_CAP_D, R_CAP_U = rset(cap=True), rset(cap=True, wing='up')

def card(pen, mark=None):              # canvas 260x200: a Christmas card, red border, holly sprig
    pen.poly([(14, 20), (246, 14), (250, 186), (10, 190)], CARD, w=5, amp=0.5)
    pen.poly([(30, 34), (230, 30), (234, 170), (26, 174)], None, outline=CARD_EDGE, w=6, amp=0.4)
    if mark == 'robin':
        pen.ell(130, 108, 44, 40, fill=ROB_BACK, w=4, amp=0.4); pen.ell(146, 100, 30, 28, fill=ROB_RED, outline=None, amp=0.3)
        pen.dot(154, 88, 5, OUT); pen.poly([(168, 92), (186, 96), (168, 100)], BEAKC, w=2, amp=0.1)
        pen.line([(126, 146), (122, 160)], LEG, 3, amp=0.1); pen.line([(140, 146), (144, 160)], LEG, 3, amp=0.1)
    else:
        for dx in (-18, 18):
            pen.ell(130 + dx, 96, 26, 12, rot=dx * 1.5, fill=HOLLY, w=3, amp=0.3)
        pen.dot(124, 112, 9, (210, 40, 50)); pen.dot(138, 112, 9, (210, 40, 50))
CARD_S = [make_sprite(260, 200, card, seed=s) for s in (1, 2, 3)]
CARD_R = [make_sprite(260, 200, lambda p: card(p, 'robin'), seed=s) for s in (1, 2, 3)]

def bag(pen):                          # canvas 360x340: a plain red mail sack, open at the top
    pen.poly([(60, 90), (300, 90), (330, 300), (30, 300)], COAT_RED, w=6, amp=0.8)
    pen.ell(180, 92, 120, 26, fill=COAT_RED_D, w=5, amp=0.5)
    pen.line([(70, 100), (20, 20), (110, 50)], (120, 84, 60), 8, amp=0.5)                       # strap
    pen.poly([(140, 200), (220, 200), (220, 250), (140, 250)], (250, 230, 190), w=4, amp=0.3)     # blank label
BAG = [make_sprite(360, 340, bag, seed=s) for s in (1, 2, 3)]

def coat(pen, col=COAT_RED, dark=COAT_RED_D, lapel=(40, 62, 120)):   # canvas 460x640, frock coat on a hanger, hook top (230, 20)
    pen.line([(230, 60), (230, 26), (252, 14), (266, 30)], (110, 110, 120), 7, amp=0.2)          # hook
    pen.line([(70, 110), (230, 60), (390, 110)], (140, 100, 70), 12, amp=0.3)                    # hanger
    pen.poly([(80, 110), (180, 80), (230, 120), (280, 80), (380, 110), (420, 380), (370, 390), (350, 220),
              (350, 620), (110, 620), (110, 220), (90, 390), (40, 380)], col, w=6, amp=0.8)        # coat with sleeves
    pen.poly([(180, 80), (230, 120), (280, 80), (260, 300), (230, 330), (200, 300)], lapel, w=5, amp=0.5)   # lapels
    pen.poly([(200, 330), (230, 330), (230, 620), (200, 620)], dark, outline=None, amp=0.3)          # front edge
    pen.line([(230, 330), (230, 620)], OUT, 4, amp=0.3)
    for k in range(5):
        pen.ell(258, 360 + k * 52, 13, 13, fill=BRASS, w=3, amp=0.1)
        pen.ell(202, 360 + k * 52, 13, 13, fill=BRASS, w=3, amp=0.1)
    pen.poly([(40, 380), (90, 390), (88, 430), (36, 420)], lapel, w=4, amp=0.3)                   # cuffs
    pen.poly([(370, 390), (420, 380), (424, 420), (372, 430)], lapel, w=4, amp=0.3)
COAT_R = [make_sprite(460, 640, coat, seed=s) for s in (1, 2, 3)]
COAT_B = [make_sprite(460, 640, lambda p: coat(p, COAT_BLUE, COAT_BLUE_D, (190, 40, 46)), seed=s) for s in (1, 2, 3)]

def tag(pen):                          # canvas 300x120: a name tag reading ROBIN
    pen.poly([(14, 16), (286, 12), (288, 106), (12, 110)], (250, 250, 244), w=5, amp=0.4)
    pen.text((150, 62), 'ROBIN', 64, OUT)
TAG = [make_sprite(300, 120, tag, seed=s) for s in (1, 2, 3)]

def bucket(pen):                       # canvas 320x300: grey pail full of blue paint
    pen.poly([(30, 60), (290, 60), (260, 290), (60, 290)], (170, 176, 186), w=6, amp=0.6)
    pen.ell(160, 62, 130, 30, fill=(60, 90, 190), w=5, amp=0.5)
    pen.line([(40, 70), (160, -20 + 30), (280, 70)], (120, 124, 134), 6, amp=0.3)
BUCKET = [make_sprite(320, 300, bucket, seed=s) for s in (1, 2, 3)]

def envelope(pen):                     # canvas 140x100
    pen.poly([(8, 10), (132, 10), (132, 90), (8, 90)], (250, 246, 236), w=4, amp=0.3)
    pen.line([(8, 10), (70, 56), (132, 10)], OUT, 3, amp=0.2)
ENV = [make_sprite(140, 100, envelope, seed=s) for s in (1, 2, 3)]

FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def snowfall(img, t, n=34, seed=1):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for k in range(n):
        x0, sp, ph = rng.uniform(0, W), rng.uniform(60, 130), rng.uniform(0, H)
        y = (ph + sp * t) % H
        x = x0 + 18 * math.sin(t * 1.2 + k)
        r = rng.uniform(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(248, 248, 255))

def calendar(img, text, flip_u):
    d = ImageDraw.Draw(img)
    x, y = 820, 640
    d.rounded_rectangle([x - 110, y - 120, x + 110, y + 130], 12, fill=(250, 248, 240), outline=OUT, width=6)
    d.rectangle([x - 110, y - 120, x + 110, y - 60], fill=(196, 50, 56), outline=OUT, width=6)
    d.text((x, y + 40), text, font=font(FONT_CAP, 78), fill=OUT, anchor='mm')
    if flip_u < 1:                                                                # the old page flipping up and away
        h = 190 * (1 - flip_u)
        d.polygon([(x - 110, y - 60), (x + 110, y - 60), (x + 110 - 30 * flip_u, y - 60 + h), (x - 110 + 30 * flip_u, y - 60 + h)],
                  fill=(240, 236, 226), outline=OUT)
        if h > 60:
            d.text((x, y - 60 + h * 0.55), '1843', font=font(FONT_CAP, int(60 * (1 - flip_u) + 10)), fill=(120, 110, 110), anchor='mm')

# ------------------------------------------------------------ scenes
B = [0, starts[1] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[6] - 0.12, starts[7] - 0.12, DUR]

def s1(tl, frame, sd):        # FRAME ONE (v2): the payoff already moving: a robin in a tiny cap posts a card through a door
    img = DOORBG.copy()
    cyc = (tl % 1.5) / 1.5
    flap = (frame // 3) % 2
    push = ease(seg(cyc, 0.15, 0.75))
    rx = 800 - 150 * push + 8 * math.sin(tl * 5)
    ry = SLOT[1] - 30 + 10 * math.sin(tl * 7)
    beak_x = rx - 1.25 * 118
    right = beak_x + 40
    left = max(SLOT[0] - 20, right - 230)
    if right - left > 12 and cyc < 0.85:
        d = ImageDraw.Draw(img)
        d.polygon([(left, SLOT[1] - 34), (right, SLOT[1] - 40), (right, SLOT[1] + 36), (left, SLOT[1] + 30)], fill=CARD, outline=OUT)
        d.line([(left + 8, SLOT[1] - 24), (right - 8, SLOT[1] - 28)], fill=CARD_EDGE, width=6)
    paste(img, (R_CAP_U if flap else R_CAP_D)[boil(frame)], rx, ry - 40, 1.25, flip=True)
    if 0.75 < cyc < 0.9:
        sparkle(img, SLOT[0] - 60, SLOT[1] - 50, 34)
    snowfall(img, tl)
    return camera(img, lerp(1.32, 1.24, ease(seg(tl, 0, sd))), 560, 960)

def s2(tl, frame, sd):        # CARDS TOOK OFF: cards pour out of a red mail sack over snowy rooftops; one stamped 1843 pops
    img = ROOFS.copy()
    paste(img, BAG[boil(frame)], 540, 1040, 1.0)
    for k in range(9):
        u = ((tl * 0.55 + k / 9) % 1)
        side = 1 if k % 2 else -1
        x = 540 + side * (60 + 420 * u) + 40 * math.sin(k)
        y = 960 - 640 * math.sin(math.pi * u * 0.85) - 60 * k % 120
        paste(img, CARD_S[boil(frame, off=k)], x, y, 0.55 + 0.2 * (k % 3) / 2, rot=side * (20 + 200 * u))
    t2 = starts[2] - starts[1]
    g = ease_back(seg(tl, t2, t2 + 0.35))
    if g > 0.02:
        paste(img, CARD_S[boil(frame)], 540, 760, 1.9 * g, rot=-6)
        ImageDraw.Draw(img).text((540, 830), '1843', font=font(FONT_CAP, int(84 * g)), fill=(196, 50, 56), anchor='mm', stroke_width=5, stroke_fill=OUT)
        if tl < t2 + 0.6:
            sparkle(img, 700, 640, 50)
    overlay(img, 'CARDS TOOK OFF' if tl < t2 else 'FIRST KNOWN', ease_back(seg(tl, 0.2, 0.5)), y=300, size=104)
    return img

COAT_X, COAT_Y = 540, 760                  # coat centre when hanging (hook at the rail, y 420)
def hang_coat(img, frame, sprites, swing=0.0, dy=0.0, scale=1.25):
    paste(img, sprites[boil(frame)], COAT_X + 340 * math.sin(math.radians(swing)), COAT_Y + dy, scale, rot=swing)

def s3(tl, frame, sd):        # BUT: a bright red coat with brass buttons swings in on a hanger
    img = WALL.copy()
    u = ease_out(seg(tl, 0.0, 0.5))
    sw = lerp(-40, 0, u) + 10 * math.sin(tl * 6) * math.exp(-tl * 1.8) * u
    hang_coat(img, frame, COAT_R, swing=sw, dy=lerp(-500, 0, u))
    if tl > 0.7:
        for k in range(3):
            sparkle(img, 572, 1020 + k * 80, 18 + 10 * math.sin(tl * 8 + k), color=(255, 240, 180))
    overlay(img, 'RED COATS', ease_back(seg(tl, 0.15, 0.45)), y=250)
    return img

def s4(tl, frame, sd):        # "ROBINS": a robin lands on the coat's shoulder; a ROBIN name tag stamps onto the coat
    img = WALL.copy()
    hang_coat(img, frame, COAT_R)
    u = ease_out(seg(tl, 0.0, 0.8))
    bx, by = lerp(1150, 700, u), lerp(380, 560, u)
    paste(img, ((R_UP if (frame // 3) % 2 else R_DOWN) if u < 1 else R_DOWN)[boil(frame)], bx, by, 0.85, flip=True)
    g = ease_back(seg(tl, 1.0, 1.25))
    if g > 0.02:
        paste(img, TAG[boil(frame)], 470, 1060, 1.1 * (2 - g) if g < 1 else 1.1, rot=-6)
    overlay(img, '"ROBINS"', ease_back(seg(tl, 0.15, 0.45)), y=250)
    out = img
    return shake(out, 8 * (1 - seg(tl, 1.25, 1.5)) if tl > 1.2 else 0, frame)

def s5(tl, frame, sd):        # ROBIN MAIL: an old-style card fills the frame; inside, a robin flies a letter to a tiny door
    img = MANTEL.copy()
    g = ease_back(seg(tl, 0.0, 0.35))
    paste(img, CARD_S[boil(frame)], 540, 900, 3.6 * g, rot=-2)
    if g > 0.9:
        d = ImageDraw.Draw(img)
        d.rectangle([700, 940, 790, 1090], fill=DOOR, outline=OUT, width=5)                     # tiny door inside the card
        d.rectangle([724, 1010, 766, 1018], fill=BRASS, outline=OUT, width=2)
        u = ease(seg(tl, 0.3, sd - 0.6))
        rx, ry = lerp(330, 640, u), 860 + 50 * math.sin(math.pi * u * 2)
        paste(img, ENV[boil(frame)], rx + 92, ry + 2, 0.75)
        paste(img, (R_UP if (frame // 3) % 2 else R_DOWN)[boil(frame)], rx, ry, 0.95)
        glow(img, 540, 900, 520, (255, 230, 170), 0.12 + 0.08 * math.sin(tl * 4))
    overlay(img, 'ROBIN MAIL', ease_back(seg(tl, 0.2, 0.5)), y=250)
    return img

def s6(tl, frame, sd):        # TURNED BLUE: the red coat dips into a bucket of paint and comes out blue; calendar flips to 1861
    img = WALL.copy()
    paste(img, BUCKET[boil(frame)], COAT_X, 1340, 1.2)
    dip = math.sin(math.pi * seg(tl, 0.15, 1.35))
    blue = tl > 0.75
    hang_coat(img, frame, COAT_B if blue else COAT_R, dy=380 * dip)
    paste(img, BUCKET[boil(frame)], COAT_X, 1340, 1.2) if dip > 0.6 else None              # bucket in front while dunked
    if 0.6 < tl < 1.1:
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * 0.4
            sparkle(img, COAT_X + 160 * math.cos(a), 1180 + 120 * math.sin(a), 20, color=(120, 160, 255))
    calendar(img, '1861', ease(seg(tl, 0.9, 1.5)))
    overlay(img, 'TURNED BLUE', ease_back(seg(tl, 0.15, 0.45)), y=250)
    return img

CARD_SPOTS = [(210, 700, -8), (390, 690, 5), (560, 700, -3), (730, 690, 6), (890, 700, -5)]
def s7(tl, frame, sd):        # PAYOFF + Fuzz reacts: a mantel lined with cards, a robin on every one; one winks
    img = MANTEL.copy()
    for k, (x, y, r) in enumerate(CARD_SPOTS):
        paste(img, CARD_R[boil(frame, off=k)], x, y, 0.95, rot=r + 2 * math.sin(tl * 2 + k))
    wink = 1.2 < tl < 1.6
    paste(img, (R_WINK if wink else R_DOWN)[boil(frame)], 560, 560 + 6 * math.sin(tl * 3), 0.75)
    shock = tl < 1.0
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], 860, 1150 - abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.0, 1.4), 0.95)
    for k in range(3):
        u = ((tl * 0.8 + k / 3) % 1)
        glow(img, 470 + k * 70, 1400 - 80 * u, 30, (255, 190, 90), 0.4 * (1 - u))                # fire flicker
    overlay(img, 'NEVER LEFT', ease_back(seg(tl, 0.25, 0.55)), y=230, size=116)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0, sd))), 540, 900)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.1, 0), (A.flutter(), 0.05, 0.25, 0.3)]
    for k in range(2):
        t0 = k * 1.5
        sfx += [(A.tick(700, 0.08), t0 + 1.15, 0.5, -0.2), (A.sparkles(), t0 + 1.2, 0.15, -0.2)]
    sfx += [(A.whoosh(0.6), B[1] + 0.1, 0.3, 0), (A.pop(), B[1] + 0.5, 0.25, -0.3), (A.pop(), B[1] + 0.9, 0.25, 0.3),
            (A.pop(), starts[2] - 0.02, 0.4, 0), (A.sparkles(), starts[2] + 0.1, 0.2, 0)]
    sfx += [(A.whoosh(0.5, False), B[2] + 0.0, 0.3, 0), (A.pop(), B[2] + 0.5, 0.3, 0)]
    sfx += [(A.flutter(), B[3] + 0.1, 0.35, 0.4), (A.stamp(), B[3] + 1.05, 0.45, 0)]
    sfx += [(A.flutter(), B[4] + 0.4, 0.3, -0.2), (A.chime(880.0), B[4] + (B[5] - B[4]) - 0.5, 0.3, 0.2)]
    sfx += [(A.splash(), B[5] + 0.6, 0.35, 0), (A.tick(900, 0.08), B[5] + 1.0, 0.4, 0.3), (A.tick(900, 0.08), B[5] + 1.2, 0.4, 0.3)]
    sfx += [(A.sparkles(), B[6] + 0.3, 0.25, 0), (A.boing(), B[6] + 1.0, 0.3, 0.3), (A.chime(1046.5), B[6] + 1.4, 0.3, 0)]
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
