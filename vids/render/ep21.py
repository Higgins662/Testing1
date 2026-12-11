"""Ep 21 Ceiling Car (loop): an F1 car's wings and body work like an upside-down airplane wing, so the air pushes it
down; go fast enough and that downforce outweighs the car (maybe 3-4x at top speed), so in theory it could drive on a
tunnel ceiling. The catch: its fuel and oil systems need gravity, so nobody's tried.
Sources: Mercedes-AMG F1 "Downforce in Formula One explained"; PlanetF1 (Jul 20, 2023); BBC Science Focus;
Leicester Physics Special Topics "Ceiling It" (2025)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep21'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
# explicit beats: a held pause after "In theory." and after "nobody's tried it."
lines, durs, starts, DUR = timeline(NAME, first=0.3, gaps={0: 0.3, 1: 0.55, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.55},
                                    tail=0.6 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['CEILING.'], 1: ['THEORY.'], 2: ['UPSIDE-DOWN', 'DOWN,'],
                                                    3: ['DOWNFORCE,', 'OUTWEIGHS'], 4: ['THREE', 'FOUR'],
                                                    5: ['GRAVITY,', "NOBODY'S"], 6: ['LOOK', 'UP:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'IT COULD DRIVE UPSIDE DOWN'
SERIES = None

TEAL = (64, 158, 160)
TEAL_D = (40, 110, 116)
CREAM = (242, 228, 192)
TIRE = (38, 36, 44)
HUB = (150, 150, 160)
DENIM = (78, 110, 160)
WALL = (70, 74, 96)
WALL_D = (52, 54, 74)
CEIL = (96, 98, 120)
ROAD = (58, 58, 70)
LAMP = (255, 206, 120)
SKY_A = (140, 196, 232)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ sprites
def car(pen):
    """generic open-wheel race car, side view facing right. canvas 720x280, wheel bottoms at y=250"""
    pen.poly([(40, 40), (150, 40), (150, 72), (40, 72)], TEAL_D, w=5, amp=0.5)                      # rear wing
    pen.line([(80, 72), (96, 150)], OUT, 8, amp=0.3)
    pen.poly([(60, 140), (210, 118), (300, 104), (380, 100), (470, 128), (600, 170), (700, 200), (700, 216),
              (560, 222), (220, 222), (60, 212)], TEAL, w=6, amp=0.8)                                 # body
    pen.poly([(200, 170), (600, 190), (690, 206), (220, 206)], CREAM, w=0, amp=0.6)                  # stripe
    pen.poly([(610, 232), (712, 232), (712, 246), (610, 246)], TEAL_D, w=5, amp=0.4)                  # front wing
    pen.ell(320, 96, 40, 36, fill=CREAM, w=5, amp=0.5)                                                # helmet
    pen.poly([(326, 84), (360, 86), (358, 102), (326, 100)], (40, 60, 80), w=3, amp=0.3)             # visor
    pen.poly([(250, 118), (420, 112), (430, 126), (250, 132)], TEAL_D, w=4, amp=0.4)                 # cockpit rim
    for cx, r in ((170, 66), (560, 56)):
        pen.ell(cx, 250 - r, r, r, fill=TIRE, w=5, amp=0.6)
        pen.ell(cx, 250 - r, r * 0.45, r * 0.45, fill=HUB, w=4, amp=0.4)
        pen.line([(cx - r * 0.7, 250 - r - r * 0.2), (cx - r * 0.3, 250 - r - r * 0.6)], (90, 90, 100), 4, amp=0.2)
CAR = [make_sprite(720, 280, car, seed=s) for s in (1, 2, 3)]
CAR_UD = [c.transpose(Image.FLIP_TOP_BOTTOM) for c in CAR]          # upside down, still facing right

def airfoil(pen):
    """airplane wing cross-section, canvas 520x200, flat-ish bottom at y~120, curved top"""
    def th(u): return 1.9 * (0.2969 * math.sqrt(u) - 0.126 * u - 0.3516 * u ** 2 + 0.2843 * u ** 3 - 0.1036 * u ** 4)
    top = [(20 + 480 * u, 120 - 480 * (th(u) + 0.04 * math.sin(math.pi * u))) for u in [(k / 40) ** 2 for k in range(41)]]
    bot = [(20 + 480 * u, 120 + 480 * (th(u) * 0.35 - 0.04 * math.sin(math.pi * u))) for u in [(k / 40) ** 2 for k in range(40, -1, -1)]]
    pen.poly(top + bot, (176, 196, 214), w=6, amp=0.6)
    pen.line([(80, 92), (300, 62)], (230, 240, 250), 6, amp=0.3)
AIRFOIL = [make_sprite(520, 200, airfoil, seed=s) for s in (1, 2, 3)]

def pocket(pen):                                                    # denim pocket bag on a hook, canvas 260x300
    pen.line([(130, 6), (130, 46)], (120, 120, 130), 5, amp=0.2)
    pen.poly([(40, 46), (220, 46), (210, 210), (130, 250), (50, 210)], DENIM, w=5)
    pen.line([(48, 78), (212, 78)], (210, 170, 90), 4, amp=0.5)
    for k in range(6):
        pen.line([(60 + k * 28, 86), (72 + k * 28, 86)], (210, 170, 90), 3, amp=0.2)
POCKET = [make_sprite(260, 300, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def drop(pen):
    pen.poly([(40, 6), (64, 50), (60, 68), (40, 78), (20, 68), (16, 50)], (60, 50, 40), w=4, amp=0.4)
    pen.line([(30, 48), (34, 38)], (200, 190, 160), 3, amp=0.1)
DROP = [make_sprite(80, 90, drop, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ backgrounds
CY = 560                       # ceiling surface (the upside-down car's wheels touch it)
RY = 1500                      # road surface
def _tunnel():
    img = bg_canvas([(0, (40, 40, 56)), (0.3, WALL), (0.75, WALL), (1, (40, 40, 54))],
                    glows=[(540, 900, 700, (120, 110, 130), 0.25)])
    def fn(pen):
        pen.poly([(-20, -20), (1100, -20), (1100, CY), (-20, CY)], CEIL, w=6, amp=0.8)
        pen.poly([(-20, RY), (1100, RY), (1100, 1960), (-20, 1960)], ROAD, w=6, amp=0.8)
        pen.poly([(-20, CY), (1100, CY), (1100, CY + 40), (-20, CY + 40)], WALL_D, w=0, amp=0.4)
        pen.poly([(-20, RY - 40), (1100, RY - 40), (1100, RY), (-20, RY)], WALL_D, w=0, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=img)
TUNNEL = _tunnel()

def _outside():
    img = bg_canvas([(0, SKY_A), (0.55, (214, 232, 240)), (1, (200, 210, 190))],
                    glows=[(820, 380, 300, (255, 246, 214), 0.5)])
    def fn(pen):
        pen.ell(820, 380, 70, 70, fill=(255, 238, 170), w=5, amp=0.4)
        pen.poly([(-40, 760), (260, 560), (520, 640), (820, 500), (1120, 600), (1120, 1960), (-40, 1960)], (120, 160, 110), w=6, amp=1.6)
        pen.poly([(330, 1120), (330, 700), (380, 620), (540, 570), (700, 620), (750, 700), (750, 1120)], (150, 146, 156), w=6, amp=1)
        pen.poly([(400, 1120), (400, 740), (450, 680), (540, 655), (630, 680), (680, 740), (680, 1120)], (24, 22, 32), w=5, amp=0.8)
        pen.poly([(-40, 1100), (1120, 1100), (1120, 1960), (-40, 1960)], ROAD, w=6, amp=0.8)
        for k in range(7):
            pen.poly([(k * 170 - 20, 1300), (k * 170 + 70, 1300), (k * 170 + 70, 1316), (k * 170 - 20, 1316)], CREAM, w=0, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
OUTSIDE = _outside()

def _road():
    img = bg_canvas([(0, SKY_A), (0.6, (222, 236, 242)), (1, (210, 220, 200))])
    def fn(pen):
        pen.poly([(-40, 900), (1120, 900), (1120, 1960), (-40, 1960)], (150, 180, 120), w=6, amp=1)
        pen.poly([(-40, 940), (1120, 940), (1120, 1180), (-40, 1180)], ROAD, w=6, amp=0.8)
    return make_sprite(W, H, fn, seed=4, base=img)
ROADBG = _road()

def _lab():
    return downsample(bg_canvas([(0, (34, 40, 64)), (1, (60, 56, 90))], glows=[(540, 800, 600, (90, 110, 170), 0.35)]), W, H)
LAB = _lab()

# ------------------------------------------------------------ helpers
SPEED = 900.0                  # px/s that the tunnel scrolls past
def tunnel_frame(T, frame, fuzz_shock=False, show_fuzz=True):
    """the hook picture: the car upside down on the ceiling, tunnel lamps streaming past. T = phase time (0 = frame 0)."""
    img = TUNNEL.copy()
    d = ImageDraw.Draw(img)
    off = (T * SPEED) % 360
    for k in range(-1, 5):                                  # wall lamps
        x = k * 360 - off + 180
        glow(img, x, 900, 120, LAMP, 0.35)
        d.rounded_rectangle([x - 50, 880, x + 50, 916], 10, fill=LAMP, outline=OUT, width=4)
    for k in range(-1, 8):                                  # ceiling and road panel seams
        x = k * 180 - (T * SPEED) % 180
        d.line([(x, CY - 120), (x - 30, CY)], fill=(80, 82, 104), width=5)
        d.line([(x, RY + 10), (x - 40, RY + 160)], fill=(76, 76, 90), width=5)
    for k in range(-1, 6):                                  # dashes on the ceiling (it's a road up there too)
        x = k * 240 - (T * SPEED * 1.0) % 240
        d.rectangle([x, CY - 30, x + 110, CY - 20], fill=(210, 200, 160))
    rng = random.Random(7)                                  # speed lines
    for i in range(10):
        y = rng.uniform(CY + 30, CY + 260)
        x = (rng.uniform(0, 1400) - T * SPEED * 1.6) % 1400 - 200
        d.line([(x, y), (x + rng.uniform(90, 200), y)], fill=(220, 226, 240), width=4)
    bob = 3 * math.sin(T * 9)
    paste(img, CAR_UD[boil(frame)], 500, CY + 172 + bob, 1.3)
    if show_fuzz:
        paste(img, POCKET[boil(frame)], 900, 1170, 0.85)
        paste(img, (FUZZ_W if fuzz_shock else FUZZ)[boil(frame)], 900, 1040 + 4 * math.sin(T * 5), 0.42)
        d = ImageDraw.Draw(img)                             # front of the pocket over the Fuzz
        s = 0.85; px, py = 900, 1170 - 150 * s + 46 * s
        d.polygon([(px - 77, py + 8), (px + 77, py + 8), (px + 68, py + 130), (px, py + 170), (px - 68, py + 130)],
                  fill=DENIM, outline=OUT)
        d.line([(px - 70, py + 30), (px + 70, py + 30)], fill=(210, 170, 90), width=3)
    return img

def fat_arrow(img, x, y, length, ang, col, width=46, alpha=1.0):
    """arrow from (x,y) pointing along ang (radians), length px"""
    if alpha <= 0.02 or length < 10: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    ca, sa = math.cos(ang), math.sin(ang)
    hl = min(length * 0.45, width * 1.4)
    bx, by = x + ca * (length - hl), y + sa * (length - hl)
    px, py = -sa, ca
    pts = [(x + px * width / 2, y + py * width / 2), (bx + px * width / 2, by + py * width / 2),
           (bx + px * width, by + py * width), (x + ca * length, y + sa * length),
           (bx - px * width, by - py * width), (bx - px * width / 2, by - py * width / 2),
           (x - px * width / 2, y - py * width / 2)]
    a = int(255 * alpha)
    d.polygon(pts, fill=col + (a,), outline=OUT + (a,))
    d.line(pts + [pts[0]], fill=OUT + (a,), width=6)
    img.alpha_composite(lay)

def gauge(img, cx, cy, v):
    """speedometer, v in 0..1"""
    d = ImageDraw.Draw(img)
    r = 120
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(250, 244, 226), outline=OUT, width=7)
    for k in range(9):
        a = math.pi + math.pi * k / 8
        d.line([(cx + 0.78 * r * math.cos(a), cy + 0.78 * r * math.sin(a)), (cx + 0.94 * r * math.cos(a), cy + 0.94 * r * math.sin(a))],
               fill=(220, 80, 70) if k >= 7 else OUT, width=6)
    a = math.pi + math.pi * clamp(v, 0, 1)
    d.line([(cx, cy), (cx + 0.82 * r * math.cos(a), cy + 0.82 * r * math.sin(a))], fill=(220, 70, 60), width=9)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=OUT)

def block(d, x, y, w, h, col, label=None, size=34):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 12, fill=col, outline=OUT, width=6)
    if label:
        d.text((x, y), label, font=font(FONT_CAP, size), fill=OUT, anchor='mm')

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: upside down on the tunnel ceiling
    img = tunnel_frame(tl, frame, fuzz_shock=tl > starts[1] - 0.1)
    return img

def s2(tl, frame, sd):        # FLIPPED WING: airplane wing lifts; flip it and it pushes down onto the car
    img = LAB.copy()
    d = ImageDraw.Draw(img)
    flip = ease(seg(tl, 1.0, 1.7))
    drop_u = ease(seg(tl, 1.7, 2.5))
    wy = lerp(640, 840, drop_u)
    wx = lerp(540, 560, drop_u)
    # the car waits below
    paste(img, CAR[boil(frame)], 540, 1000, 1.1)
    paste(img, AIRFOIL[boil(frame)], wx, wy, lerp(1.3, 0.75, drop_u), rot=180 * flip)
    if flip < 0.05:                                       # lift arrows up
        for k in range(3):
            u = seg(tl, 0.2 + k * 0.12, 0.6 + k * 0.12)
            fat_arrow(img, 380 + k * 140, 560, 160 * ease_out(u), -math.pi / 2, (150, 220, 160), 40, u)
        d.text((540, 780), 'PLANE: LIFT', font=font(FONT_CAP, 64), fill=(220, 240, 255), anchor='mm', stroke_width=6, stroke_fill=OUT)
    if drop_u > 0.5:                                      # push arrows down onto the car
        for k in range(4):
            u = seg(tl, 2.3 + k * 0.1, 2.8 + k * 0.1)
            y0 = 480 + 20 * math.sin(tl * 6 + k)
            fat_arrow(img, 300 + k * 160, y0, 200 * ease_out(u), math.pi / 2, (240, 170, 90), 40, u)
        d.text((540, 770), 'CAR: PUSH DOWN', font=font(FONT_CAP, 64), fill=(255, 226, 180), anchor='mm', stroke_width=6, stroke_fill=OUT)
    overlay(img, 'FLIPPED WING', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # PUSH > WEIGHT: speed builds, the air's push outweighs the car, then 3-4x at top speed
    img = ROADBG.copy()
    d = ImageDraw.Draw(img)
    v = ease(seg(tl, 0.2, sd - 0.5))
    for k in range(-1, 8):                                # road dashes rush past
        x = k * 200 - (tl * (300 + 1400 * v)) % 200
        d.rectangle([x, 1100, x + 110, 1116], fill=CREAM)
    rng = random.Random(3)
    for i in range(int(4 + 10 * v)):
        y = rng.uniform(860, 1060)
        x = (rng.uniform(0, 1300) - tl * 1600) % 1300 - 150
        d.line([(x, y), (x + 160 * v + 40, y)], fill=(255, 255, 255), width=4)
    squash = 1 - 0.05 * v
    paste(img, CAR[boil(frame)], 520, 990 + 10 * v, 1.0, sy=squash)
    for k in range(4):                                    # air presses down
        fat_arrow(img, 280 + k * 160, 760 - 30 * v, 50 + 80 * v, math.pi / 2, (240, 170, 90), 30 + 10 * v, min(1, v * 3))
    gauge(img, 190, 560, v)
    # seesaw: AIR PUSH blocks (left) vs the car (right)
    t4 = starts[4] - B[2]
    nblk = 1 + sum(1 for k in range(3) if tl > t4 + 0.35 + k * 0.45)
    pre = ease(seg(tl, 0.8, t4 - 0.4))
    tilt = lerp(-8, 10, pre) + (4 * (nblk - 1))
    fx, fy = 740, 560
    d.polygon([(fx - 40, fy + 70), (fx + 40, fy + 70), (fx, fy)], fill=(160, 150, 170), outline=OUT)
    a = math.radians(tilt)
    L = 200
    lx, ly = fx - L * math.cos(a), fy - L * math.sin(a) * -1
    rx, ry = fx + L * math.cos(a), fy + L * math.sin(a) * -1
    ly, ry = fy + L * math.sin(a), fy - L * math.sin(a)
    d.line([(lx, ly), (rx, ry)], fill=OUT, width=14)
    for k in range(nblk):
        pop_u = ease_back(seg(tl, (t4 + 0.35 + (k - 1) * 0.45) if k else 0.6, (t4 + 0.6 + (k - 1) * 0.45) if k else 0.9))
        if pop_u <= 0: continue
        block(d, lx, ly - 40 - k * 58, 130 * pop_u, 52 * pop_u, (240, 170, 90), 'AIR' if pop_u > 0.8 else None)
    paste(img, CAR[boil(frame)], rx, ry - 50, 0.32)
    if nblk > 1:
        d.text((lx - 130, ly - 40 - (nblk - 1) * 58), f'x{nblk}', font=font(FONT_CAP, 70), fill=HL, anchor='mm', stroke_width=7, stroke_fill=OUT)
    overlay(img, 'PUSH > WEIGHT', ease_back(seg(tl, 0.15, 0.45)))
    return shake(img, 3 * v, frame)

def s4(tl, frame, sd):        # NEEDS GRAVITY: flipped car, fuel and oil drip the wrong way; the Fuzz shakes "no"
    img = LAB.copy()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 520, W, 560], fill=CEIL, outline=OUT)
    paste(img, CAR_UD[boil(frame)], 540, 700, 1.15)
    tx, ty = 470, 640                                      # a little fuel tank drawn on the car
    d.rounded_rectangle([tx - 70, ty - 36, tx + 70, ty + 36], 14, fill=(250, 220, 120), outline=OUT, width=5)
    lvl = ease(seg(tl, 0.3, 1.2))
    d.rounded_rectangle([tx - 64, ty - 30 + 60 * (1 - 0.5 * lvl) - 30 + 30 * lvl, tx + 64, ty + 30], 10, fill=(200, 120, 60))
    d.text((tx, ty - 60), 'FUEL', font=font(FONT_CAP, 40), fill=(255, 240, 200), anchor='mm', stroke_width=5, stroke_fill=OUT)
    for k in range(5):                                     # oil drips fall toward the floor
        u = ((tl - 0.6 - k * 0.35) % 1.4) / 1.4 if tl > 0.6 + k * 0.35 else -1
        if u < 0: continue
        paste(img, DROP[boil(frame)], 380 + k * 70, lerp(790, 1120, ease_in(u)), 0.7, alpha=1 - seg(u, 0.85, 1))
    wob = 14 * math.sin(tl * 16) * seg(tl, 0.8, 1.0)
    paste(img, FUZZ_W[boil(frame)], 840 + wob, 1020, 0.55)
    overlay(img, 'NEEDS GRAVITY', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # LOOK UP: the car speeds into a tunnel; the camera tilts up and lands on frame 0
    p = tl - sd                                            # reaches 0 at the final frame
    cut = sd * 0.42
    if tl < cut:
        img = OUTSIDE.copy()
        u = ease_in(seg(tl, 0, cut))
        paste(img, CAR[boil(frame)], lerp(120, 540, u), lerp(1180, 1080, u), lerp(0.9, 0.35, u), alpha=1 - seg(u, 0.85, 1))
        img = camera(img, lerp(1.0, 2.4, ease_in(seg(tl, cut * 0.5, cut))), 540, 900)
        overlay(img, 'LOOK UP', ease_back(seg(tl, 0.1, 0.4)))
        return img
    img = tunnel_frame(p, frame)
    tilt = ease_out(seg(tl, cut, sd - 0.5))                # tilt up: picture slides down into place
    dy = int(lerp(-700, 0, tilt))
    if dy:
        out = Image.new('RGBA', (W, H), (40, 40, 56, 255))
        out.alpha_composite(img, (0, max(0, dy)), (0, max(0, -dy)))
        img = out
    overlay(img, 'LOOK UP', ease_back(seg(tl, cut - 0.2, cut + 0.1)) * (1 - seg(tl, sd - 1.1, sd - 0.7)))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.engine(2.4, 90), 0.0, 0.35, 0), (A.whoosh(0.5), 0.2, 0.3, 0.4), (A.pop(), starts[1] + 0.1, 0.3, 0.5)]
    sfx += [(A.whoosh(0.6, True), B[1] + 0.3, 0.35, -0.3), (A.whoosh(0.6, False), B[1] + 1.1, 0.35, 0.3),
            (A.thud(), B[1] + 2.45, 0.4, 0)]
    t4 = starts[4]
    sfx += [(A.engine(2.5, 110), B[2] + 0.3, 0.3, 0), (A.pop(), B[2] + 0.7, 0.3, -0.4)]
    sfx += [(A.pop(), t4 + 0.4 + k * 0.45, 0.35, -0.3) for k in range(3)] + [(A.thud(), t4 + 1.6, 0.35, 0)]
    sfx += [(A.splash(), B[3] + 0.8, 0.2, 0), (A.boing(), B[3] + 1.0, 0.35, 0.4)]
    sfx += [(A.tick(500, 0.06, 0.4), B[3] + 0.9 + k * 0.35, 0.25, -0.2) for k in range(5)]
    sfx += [(A.engine(1.6, 100), B[4] + 0.1, 0.3, 0), (A.whoosh(1.0, True), B[4] + 0.9, 0.35, 0)]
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
