"""Ep 64 Snout Snorkels (loop, template v2, Fenrir) · when a pond freezes, alligators poke their snouts up through the
ice to breathe; the ice freezes around their noses and holds them while their bodies dangle below; they slow way down
(brumation) and barely use any energy; when it thaws they swim off.
Sources: Live Science (2018, 2019) on Shallotte River Swamp Park, North Carolina; Washington Post via ScienceAlert
(Jan 25, 2019; Adam Rosenblatt, Univ. of North Florida); CBS News (Jan 24, 2019)."""
import sys, math, random, json, os
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep64'
STYLE = 'folk'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['ALLIGATORS', 'FROZEN', 'FINE.'], 1: ['SNOUTS', 'BREATHE.'],
                                                    2: ['BUT', 'LOCKS'], 3: ['SLOW', 'ENERGY.'], 4: ['THAWS,', 'SWIM'],
                                                    5: ['NOSES', 'FROZEN']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'FROZEN ALLIGATORS?!'
CORNER_FUZZ = 'shock'
SERIES = None

GATOR = (92, 118, 72)
GATOR_D = (64, 86, 52)
GATOR_L = (150, 160, 104)
ICE = (214, 232, 244)
ICE_D = (160, 192, 214)
ICE_DD = (120, 156, 184)
SNOW = (236, 242, 250)
WATER = (44, 86, 110)
REED = (150, 120, 80)

def overlay(img, text, u, y=270, size=110):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
SNOUTS = [(330, 1120, 1.0, -10), (575, 1190, 1.15, 4), (800, 1095, 0.9, 12)]   # x, y (ice line), scale, tilt

def _pond():
    img = bg_canvas([(0, (120, 140, 196)), (0.22, (230, 170, 170)), (0.36, (250, 214, 176)), (0.46, (226, 232, 240)), (1, (200, 216, 232))],
                    glows=[(540, 820, 360, (255, 226, 180), 0.5)])
    def fn(pen):
        rng = random.Random(5)
        for k in range(14):                                                    # far treeline
            x = -40 + k * 86 + rng.uniform(-20, 20); h = rng.uniform(160, 260)
            pen.poly([(x, 900 - h), (x - 70, 905), (x + 70, 905)], (70, 92, 104), w=4, amp=0.6)
        pen.poly([(-40, 890), (1120, 890), (1120, 930), (-40, 930)], SNOW, w=4, amp=0.8)
        pen.poly([(-40, 925), (1120, 925), (1120, 1560), (-40, 1560)], ICE, w=5, amp=1.0)   # the frozen pond
        for x0, y0, L in ((80, 1010, 220), (640, 980, 300), (420, 1330, 260), (760, 1380, 220), (120, 1420, 180)):
            pen.line([(x0, y0), (x0 + L, y0 + 8)], ICE_D, 4, amp=1.5)                     # glints/cracks
        pen.poly([(-40, 1520), (260, 1480), (620, 1510), (1120, 1470), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.4)
        for x in (60, 90, 120, 960, 990, 1030):                                            # cattails
            pen.line([(x, 1560), (x + 8, 1330)], REED, 5, amp=0.6)
            pen.ell(x + 8, 1350, 10, 34, fill=(110, 76, 50), w=3, amp=0.3)
    return make_sprite(W, H, fn, seed=3, base=img)
POND = _pond()

def _under(dark=False):
    top = (90, 130, 150) if not dark else (60, 92, 112)
    img = bg_canvas([(0, (196, 214, 236)), (0.27, (220, 230, 244)), (0.28, top), (1, (16, 36, 52) if not dark else (10, 24, 38))])
    def fn(pen):
        pen.poly([(-40, 520), (1120, 520), (1120, 640), (-40, 640)], ICE, w=6, amp=1.0)
        for x in range(30, 1080, 160):
            pen.line([(x, 560), (x + 60, 600)], ICE_D, 4, amp=0.8)
        pen.poly([(-40, 470), (1120, 470), (1120, 525), (-40, 525)], SNOW, w=5, amp=1.2)
        rng = random.Random(7)
        for k in range(5):                                                                # light shafts
            x = rng.uniform(100, 980)
            pen.poly([(x, 642), (x + 50, 642), (x + 160, 1700), (x + 60, 1700)], None if dark else (120, 160, 176), outline=None, amp=0.5)
        for x in range(0, 1100, 110):                                                     # muddy floor + weeds
            pen.line([(x + 30, 1820), (x + 40, 1690), (x + 24, 1600)], (60, 100, 70), 6, amp=1.2)
        pen.poly([(-40, 1800), (1120, 1780), (1120, 1960), (-40, 1960)], (50, 46, 40), w=5, amp=1.0)
    return make_sprite(W, H, fn, seed=4, base=img)
UNDER, UNDER_D = _under(), _under(True)
HOLE_X = 712                                     # where the snout pokes through the ice in the cutaways

def _bank():
    img = bg_canvas([(0, (150, 200, 240)), (0.45, (236, 232, 214)), (0.5, (120, 170, 190)), (0.6, (90, 140, 160)), (1, (70, 120, 140))],
                    glows=[(860, 560, 300, (255, 236, 170), 0.7)])
    def fn(pen):
        pen.ell(860, 560, 90, 90, fill=(255, 226, 120), w=5, amp=0.4)
        for k in range(12):
            x = -40 + k * 96; h = 180 + 60 * math.sin(k * 1.7)
            pen.poly([(x, 960 - h), (x - 70, 965), (x + 70, 965)], (70, 110, 90), w=4, amp=0.6)
        pen.poly([(-40, 960), (1120, 960), (1120, 1000), (-40, 1000)], (210, 214, 190), w=4, amp=0.8)
        pen.poly([(-40, 1180), (300, 1140), (700, 1160), (1120, 1120), (1120, 1960), (-40, 1960)], (176, 160, 110), w=6, amp=1.4)
        pen.poly([(-40, 1260), (380, 1230), (1120, 1220), (1120, 1960), (-40, 1960)], (196, 184, 130), w=5, amp=1.2)
        for x in (60, 100, 1000, 1040):
            pen.line([(x, 1240), (x + 8, 1040)], REED, 5, amp=0.6)
            pen.ell(x + 8, 1060, 10, 34, fill=(110, 76, 50), w=3, amp=0.3)
    return make_sprite(W, H, fn, seed=6, base=img)
BANK = _bank()

# ------------------------------------------------------------ sprites
def snout(pen):                 # canvas 200x320: a long gator snout poking straight up, nostril pad on top, teeth on the jaw line
    pen.poly([(36, 318), (50, 200), (66, 104), (80, 46), (100, 24), (120, 32), (134, 76), (148, 182), (164, 318)], GATOR, w=5, amp=0.5)
    pen.poly([(104, 70), (128, 72), (146, 190), (160, 318), (118, 318), (108, 190)], GATOR_L, outline=None, amp=0.4)   # pale jaw side
    pen.line([(110, 62), (114, 190), (124, 318)], OUT, 4, amp=0.3)                            # jaw line
    for k in range(7):                                                                        # little teeth along the jaw
        y = 96 + k * 32; x = 111 + (y - 62) * 0.05
        pen.poly([(x, y), (x + 16, y + 6), (x, y + 14)], (250, 248, 236), w=2, amp=0.1)
    for x, y in ((66, 160), (80, 220), (60, 270), (86, 290), (76, 120)):
        pen.ell(x, y, 10, 7, fill=GATOR_D, outline=None, amp=0.3)                              # bumpy skin
    pen.ell(100, 40, 30, 18, fill=GATOR_L, w=4, amp=0.3)                                       # nostril pad
    pen.dot(90, 38, 5, OUT); pen.dot(110, 38, 5, OUT)
SNOUT = [make_sprite(200, 320, snout, seed=s) for s in (1, 2, 3)]

def gator(pen, eyes='open', bask=False):   # canvas 820x320, side view facing right, body centre (390, 170)
    pen.poly([(14, 176), (120, 150), (262, 132), (262, 208), (120, 194)], GATOR, w=5, amp=0.6)   # tail
    for k in range(6):
        x = 40 + k * 40
        pen.poly([(x, 168 - k * 4), (x + 14, 150 - k * 5), (x + 28, 166 - k * 4)], GATOR_D, w=3, amp=0.3)
    pen.ell(310, 232, 22, 34, rot=20, fill=GATOR, w=4, amp=0.4)                          # legs
    pen.ell(480, 236, 22, 34, rot=-20, fill=GATOR, w=4, amp=0.4)
    pen.ell(392, 172, 172, 64, fill=GATOR, w=5, amp=0.6)                                  # body
    pen.ell(400, 200, 140, 30, fill=GATOR_L, outline=None, amp=0.4)                       # belly
    for k in range(8):
        x = 260 + k * 34
        pen.poly([(x, 118 + abs(k - 3.5) * 3), (x + 14, 98 + abs(k - 3.5) * 3), (x + 28, 118 + abs(k - 3.5) * 3)], GATOR_D, w=3, amp=0.3)
    pen.poly([(520, 138), (602, 126), (766, 148), (792, 164), (768, 184), (604, 198), (520, 204)], GATOR, w=5, amp=0.6)   # head + snout
    pen.line([(610, 180), (770, 172)], OUT, 4, amp=0.4)                                   # mouth line (a calm smile)
    pen.line([(770, 172), (780, 162)], OUT, 4, amp=0.2)
    pen.ell(770, 152, 16, 10, fill=GATOR_L, w=3, amp=0.2); pen.dot(772, 150, 4, OUT)
    pen.ell(598, 128, 24, 18, fill=GATOR, w=4, amp=0.3)                                   # eye bump
    if eyes == 'open':
        pen.ell(600, 124, 12, 10, fill=(240, 220, 120), w=3, amp=0.1); pen.dot(602, 124, 4, OUT)
    else:
        pen.line([(588, 126), (612, 126)], OUT, 4, amp=0.1)
GATOR_O = [make_sprite(820, 320, gator, seed=s) for s in (1, 2, 3)]
GATOR_Z = [make_sprite(820, 320, lambda p: gator(p, 'shut'), seed=s) for s in (1, 2, 3)]

def padlock(pen):               # canvas 180x220
    pen.line([(48, 110), (48, 60), (70, 30), (110, 30), (132, 60), (132, 110)], (150, 160, 176), 16, amp=0.3)
    pen.poly([(20, 100), (160, 100), (160, 200), (20, 200)], (240, 196, 80), w=5, amp=0.5)
    pen.dot(90, 140, 14, OUT); pen.poly([(84, 146), (96, 146), (100, 178), (80, 178)], OUT, w=2, amp=0.1)
LOCK = [make_sprite(180, 220, padlock, seed=s) for s in (1, 2, 3)]

FUZZ_W = fuzz_sprites('shock')

def snowfall(img, t, n=34, seed=1):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for k in range(n):
        x0, sp, ph = rng.uniform(0, W), rng.uniform(60, 120), rng.uniform(0, H)
        y = (ph + sp * t) % H
        x = x0 + 16 * math.sin(t * 1.1 + k)
        r = rng.uniform(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 250, 255))

def ice_collar(img, x, y, s):
    d = ImageDraw.Draw(img)
    d.ellipse([x - 92 * s, y - 20 * s, x + 92 * s, y + 22 * s], fill=ICE, outline=ICE_DD, width=5)
    d.arc([x - 70 * s, y - 12 * s, x + 70 * s, y + 14 * s], 200, 340, fill=(255, 255, 255), width=4)

def pond_frame(ph, frame, fuzz_u=0.0):
    """THE loop frame: the frozen pond with three snouts. ph = 0 is frame one (and the loop's last frame)."""
    img = POND.copy()
    for k, (x, y, s, tilt) in enumerate(SNOUTS):
        bob = 3 * math.sin(ph * 2.2 + k)
        paste(img, SNOUT[boil(frame, off=k)], x, y - 150 * s + bob, s, rot=tilt)
        ice_collar(img, x, y + 6, s * 0.8)
        for j in range(2):                                                       # breath puffs drift up from the nostrils
            u = ((ph + k * 0.55 + j * 0.9) % 1.8) / 1.8
            nx = x - 270 * s * math.sin(math.radians(tilt)) + 30 * u
            ny = y - 290 * s - 110 * u
            glow(img, nx, ny, 26 + 40 * u, (255, 255, 255), 0.55 * (1 - u) * min(1, u * 5))
    if fuzz_u > 0.02:
        paste(img, FUZZ_W[boil(frame)], 905, 1000 - 150 * fuzz_u, 0.8)
    snowfall(img, ph + 50)
    return camera(img, 1.18 + 0.06 * ease(seg(abs(ph), 0, 3.0)), 565, 1000)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 6)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (v2): the frozen pond, three snouts poking through the ice, puffing breath
    return pond_frame(tl, frame)

HOLE_Y = 440                                     # the nose tip pokes out just above the snow line
def _band(bg):
    band = bg.crop((0, 460, W, 650))
    m = Image.new('L', band.size, 255)
    ImageDraw.Draw(m).polygon([(540, 190), (648, 0), (770, 0), (662, 190)], fill=0)   # slanted hole through snow + ice
    return band, m
BANDS = {id(UNDER): _band(UNDER), id(UNDER_D): _band(UNDER_D)}

def under_gator(img, bg, frame, sleepy=False, sway=0.0):
    rot = 58 + 1.5 * sway
    spr = (GATOR_Z if sleepy else GATOR_O)[boil(frame)]
    a = math.radians(rot); L = 382                 # canvas snout tip (792,164) sits ~382px from the sprite centre
    paste(img, spr, HOLE_X - L * math.cos(a), HOLE_Y + L * math.sin(a), 1.0, rot=rot)
    band, m = BANDS[id(bg)]
    img.paste(band, (0, 460), m)                   # ice and snow back over the body, leaving the hole open

def s2(tl, frame, sd):        # SNOUT UP: cutaway under the ice, the gator hangs at a slant, nose tip up through the hole
    img = UNDER.copy()
    under_gator(img, UNDER, frame, sway=math.sin(tl * 1.6))
    d = ImageDraw.Draw(img)
    for k in range(7):                                                         # bubbles drift up
        u = ((tl * 0.6 + k / 7) % 1)
        x = 260 + k * 60 + 20 * math.sin(tl * 3 + k); y = lerp(1250, 680, u)
        r = 8 + k % 3 * 4
        d.ellipse([x - r, y - r, x + r, y + r], outline=(220, 240, 250), width=4)
    u = (tl % 1.4) / 1.4
    glow(img, HOLE_X + 20 + 20 * u, HOLE_Y - 30 - 80 * u, 26 + 30 * u, (255, 255, 255), 0.6 * (1 - u))
    overlay(img, 'SNOUT UP', ease_back(seg(tl, 0.2, 0.5)), y=300)
    return camera(img, lerp(1.08, 1.0, ease(seg(tl, 0, sd))), 600, 900)

def s3(tl, frame, sd):        # BUT: close-up of one snout; ice crystals spread and lock around it; a padlock clicks shut
    img = POND.copy()
    x, y, s = 540, 1180, 2.6
    paste(img, SNOUT[boil(frame)], x, y - 92 * s, s, rot=2)
    g = ease_out(seg(tl, 0.1, 1.3))
    d = ImageDraw.Draw(img)
    rx = lerp(120, 250, g) ; ry = lerp(24, 54, g)
    d.ellipse([x - rx, y - ry + 10, x + rx, y + ry + 10], fill=ICE, outline=ICE_DD, width=6)
    for k in range(12):                                                        # frost crystals growing outward
        a = k / 12 * 2 * math.pi
        L = 260 * g
        x1, y1 = x + L * math.cos(a), y + 10 + 0.45 * L * math.sin(a)
        d.line([(x + 0.4 * rx * math.cos(a), y + 10 + 0.4 * ry * math.sin(a)), (x1, y1)], fill=(255, 255, 255), width=6)
        for f in (0.5, 0.75):
            bx, by = lerp(x, x1, f), lerp(y + 10, y1, f)
            d.line([(bx, by), (bx + 30 * g * math.cos(a + 0.8), by + 14 * g * math.sin(a + 0.8))], fill=(255, 255, 255), width=4)
    lk = ease_back(seg(tl, 1.25, 1.6))
    if lk > 0.02:
        paste(img, LOCK[boil(frame)], x + 230, y - 40 - 20 * (1 - lk), 1.1 * lk)
    if 1.3 < tl < 1.55:
        sparkle(img, x + 230, y - 60, 60, color=(255, 255, 255))
    overlay(img, 'LOCKED IN', ease_back(seg(tl, 0.2, 0.5)), y=300)
    out = camera(img, 1.0, 540, 1000)
    return shake(out, 6 * (1 - seg(tl, 1.35, 1.7)) if tl > 1.35 else 0, frame)

def s4(tl, frame, sd):        # LOW POWER: the dozing gator under the ice, slow heartbeat, battery drains, Zzz bubbles
    img = UNDER_D.copy()
    under_gator(img, UNDER_D, frame, sleepy=True, sway=0.4 * math.sin(tl * 0.8))
    d = ImageDraw.Draw(img)
    beat = 1 + 0.18 * max(0, math.sin(tl * 2.4)) ** 8                          # slow heartbeat icon
    hx, hy, r = 880, 760, 62 * beat
    d.ellipse([hx - r, hy - r * 0.9, hx, hy + r * 0.1], fill=(226, 70, 80), outline=OUT, width=5)
    d.ellipse([hx, hy - r * 0.9, hx + r, hy + r * 0.1], fill=(226, 70, 80), outline=OUT, width=5)
    d.polygon([(hx - r * 0.97, hy - r * 0.25), (hx + r * 0.97, hy - r * 0.25), (hx, hy + r * 0.95)], fill=(226, 70, 80))
    d.line([(hx - r * 0.97, hy - r * 0.25), (hx, hy + r * 0.95), (hx + r * 0.97, hy - r * 0.25)], fill=OUT, width=5)
    bx, by = 770, 930                                                          # battery
    d.rounded_rectangle([bx, by, bx + 190, by + 92], 14, fill=(30, 40, 52), outline=(240, 240, 240), width=7)
    d.rectangle([bx + 190, by + 28, bx + 206, by + 64], fill=(240, 240, 240))
    bars = 4 - int(3 * ease(seg(tl, 0.3, 1.8)))
    for k in range(bars):
        col = (120, 220, 110) if bars > 1 else (240, 90, 70)
        d.rectangle([bx + 14 + k * 44, by + 14, bx + 50 + k * 44, by + 78], fill=col)
    for k in range(3):                                                          # Zzz
        u = ((tl * 0.5 + k / 3) % 1)
        zx, zy = 500 - 40 * u, 840 - 160 * u
        d.text((zx, zy + 0 * u), 'z', font=font(FONT_CAP, int(40 + 40 * u)), fill=(230, 240, 255), anchor='mm', stroke_width=5, stroke_fill=OUT)
    overlay(img, 'LOW POWER', ease_back(seg(tl, 0.2, 0.5)), y=280)
    return img

def s5(tl, frame, sd):        # SWIM OFF: the sun's up, ice floes melt, the gator slides out onto the bank to bask
    img = BANK.copy()
    d = ImageDraw.Draw(img)
    m = 1 - ease(seg(tl, 0, sd * 0.8))
    for x, y, w in ((160, 1030, 120), (520, 1070, 150), (880, 1020, 110), (700, 1100, 90)):
        ww = w * (0.25 + 0.75 * m)
        d.ellipse([x - ww, y - 20 * (0.4 + 0.6 * m), x + ww, y + 22 * (0.4 + 0.6 * m)], fill=ICE, outline=ICE_DD, width=4)
    for k in range(4):                                                          # drips
        u = ((tl * 1.2 + k / 4) % 1)
        dx = 240 + k * 200
        d.ellipse([dx - 9, 870 + 120 * u - 12, dx + 9, 870 + 120 * u + 12], fill=(150, 200, 236), outline=OUT, width=3)
    u = ease_out(seg(tl, 0.1, sd * 0.75))
    gx, gy = lerp(60, 560, u), lerp(1060, 1120, u)
    paste(img, GATOR_O[boil(frame)], gx, gy, 0.85, rot=lerp(6, -2, u))
    if u > 0.95:
        sparkle(img, gx + 260, gy - 80, 34)
    overlay(img, 'SWIM OFF', ease_back(seg(tl, 0.2, 0.5)), y=300)
    return img

def s6(tl, frame, sd):        # LOOP: the Fuzz pops up on the snowy bank wide-eyed, ducks away, and we settle on frame one
    ph = tl - sd                                                                # runs up to exactly 0 at the seam
    fu = ease_back(seg(tl, 0.05, 0.45)) * (1 - ease(seg(tl, sd - 1.3, sd - 0.75)))
    return pond_frame(ph, frame, fuzz_u=fu)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.14, 0), (A.whoosh(0.4, False), 0.4, 0.15, -0.3), (A.whoosh(0.4, False), 1.6, 0.15, 0.3)]
    sfx += [(A.splash(), B[1] + 0.05, 0.2, 0), (A.rustle(0.8), B[1] + 0.4, 0.2, 0), (A.pop(), B[1] + 1.2, 0.25, 0.2)]
    sfx += [(A.scribble(1.0), B[2] + 0.15, 0.3, 0), (A.tick(1400, 0.06), B[2] + 1.35, 0.6, 0.2), (A.stamp(), B[2] + 1.4, 0.4, 0.2)]
    sfx += [(A.thud(), B[3] + 0.3, 0.3, -0.3), (A.thud(), B[3] + 1.6, 0.25, -0.3), (A.tick(500, 0.1), B[3] + 1.0, 0.3, 0.3)]
    sfx += [(A.chime(784.0), B[4] + 0.2, 0.25, 0.3), (A.splash(), B[4] + 0.6, 0.3, -0.2), (A.sparkles(), B[4] + 1.5, 0.2, 0)]
    sfx += [(A.boing(), B[5] + 0.1, 0.3, 0.3), (A.whoosh(0.4, False), B[5] + 1.6, 0.2, 0.3)]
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
