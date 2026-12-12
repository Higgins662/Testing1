"""Ep 54 Rock Crumbs (standard, template v2, re-made Dec 12 with Puck): the Geminid meteor shower comes from a rocky asteroid, 3200 Phaethon (about 5 km wide),
not from an icy comet like most showers. Phaethon swings much closer to the sun than Mercury and bakes past 1,000°F;
scientists think that heat may crack bits loose. Peak night Dec 13-14, 2026.
Source: NASA Science "Geminids"; Li & Jewitt 2013 (arXiv 1304.1430); EarthSky / The Conversation (Suttle, Sep 2024);
Space.com (Dec 4, 2026)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep54'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
import json as _json, os as _os
_gp = _os.path.join(HERE, f'{NAME}_gaps.json')
_g = {int(k): v for k, v in _json.load(open(_gp)).items()} if _os.path.exists(_gp) else {}
_g[2] = _g.get(2, 0.2) + 0.3                     # a beat before the "but"
lines, durs, starts, DUR = timeline(NAME, first=0.15, gaps=_g, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['GEMINID', "ISN'T", 'STRANGER.'], 1: ['COMETS.'],
                                                    2: ['ROCKY', 'ASTEROID'], 3: ['BUT', 'ROCK'], 4: ['MERCURY,', 'THOUSAND'],
                                                    5: ['MAY', 'CRACK'], 6: ['BAKED', 'ROCK.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "GEMINIDS AREN'T COMET DUST"
CORNER_FUZZ = 'shock'

ROCKC = (138, 128, 132)
ROCK_D = (98, 90, 98)
ROCK_L = (172, 164, 166)
HOT = (236, 120, 60)
HOT_L = (255, 186, 96)
SNOW = (226, 234, 248)
SNOW_S = (180, 196, 226)
PINE = (34, 58, 70)
POST = (110, 80, 60)
DENIM = (78, 110, 160)
ICE = (196, 230, 250)
ICE_D = (130, 186, 226)
YEL = (255, 236, 150)
SUN = (255, 204, 90)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _stars(pen, seed, n, ymax):
    rng = random.Random(seed)
    for _ in range(n):
        pen.dot(rng.uniform(10, 1070), rng.uniform(20, ymax), rng.uniform(1.8, 4.2), (236, 236, 250))

def _snow_night():
    img = bg_canvas([(0, (10, 14, 40)), (0.4, (28, 34, 82)), (0.62, (60, 62, 116)), (1, (30, 40, 80))],
                    glows=[(540, 1100, 500, (120, 120, 190), 0.25)])
    def fn(pen):
        _stars(pen, 4, 90, 1080)
        pen.poly([(-40, 1220), (200, 1120), (420, 1150), (620, 1080), (860, 1110), (1120, 1060), (1120, 1960), (-40, 1960)],
                 SNOW_S, w=6, amp=1.6)                                              # far hill
        for x, y, s in ((120, 1150, 1.0), (300, 1150, 0.8), (700, 1090, 0.9), (980, 1080, 1.1), (1040, 1090, 0.8)):
            pen.poly([(x, y - 150 * s), (x - 52 * s, y), (x + 52 * s, y)], PINE, w=4, amp=0.6)   # pines
        pen.poly([(-40, 1360), (260, 1270), (560, 1300), (860, 1240), (1120, 1280), (1120, 1960), (-40, 1960)],
                 SNOW, w=6, amp=1.6)                                                # near hill
        rng = random.Random(9)
        for _ in range(30):
            pen.dot(rng.uniform(0, 1080), rng.uniform(1340, 1900), rng.uniform(2, 4), (200, 212, 236))
    return make_sprite(W, H, fn, seed=2, base=img)
SNOWN = _snow_night()

def _space(seed=5):
    img = bg_canvas([(0, (8, 10, 30)), (0.5, (22, 22, 60)), (1, (12, 14, 40))],
                    glows=[(300, 700, 500, (70, 60, 140), 0.25), (860, 1300, 420, (40, 70, 130), 0.25)])
    def fn(pen):
        _stars(pen, seed, 130, 1880)
    return make_sprite(W, H, fn, seed=seed, base=img)
SPACE = _space(5)
SPACE2 = _space(11)

# orbit geometry (not to scale): sun focus, Mercury circle, Phaethon's long oval swooping inside it
SUNX, SUNY = 600, 1060
MERC_R = 200
PER, APH = 74, 1200
A_ = (PER + APH) / 2; C_ = A_ - PER; B_ = math.sqrt(A_ * A_ - C_ * C_)
UX, UY = math.cos(math.radians(28)), math.sin(math.radians(28))     # unit vector toward perihelion
VX, VY = -UY, UX
CX0, CY0 = SUNX - C_ * UX, SUNY - C_ * UY
def orbit_pt(E):
    return CX0 + A_ * math.cos(E) * UX + B_ * math.sin(E) * VX, CY0 + A_ * math.cos(E) * UY + B_ * math.sin(E) * VY

def _orbit_bg():
    img = SPACE2.copy()
    d = ImageDraw.Draw(img)
    pts = [orbit_pt(-math.pi + 2 * math.pi * i / 400) for i in range(401)]
    for i in range(0, 400, 2):
        d.line([pts[i], pts[i + 1]], fill=(230, 170, 120), width=6)                # Phaethon's dotted oval
    d.ellipse([SUNX - MERC_R, SUNY - MERC_R, SUNX + MERC_R, SUNY + MERC_R], outline=(150, 170, 200), width=5)
    glow(img, SUNX, SUNY, 230, (255, 200, 110), 0.55)
    return img
ORBIT = _orbit_bg()

# ------------------------------------------------------------ sprites
ROCK_PTS = [(60, 170), (80, 100), (140, 56), (210, 50), (270, 80), (310, 140), (300, 210), (260, 262), (190, 284),
            (120, 270), (74, 230)]
def rock(pen, hot=0, cracks=False, face='happy'):        # canvas 360x320, lumpy asteroid with a face
    body = ROCKC if not hot else HOT
    pen.poly(ROCK_PTS, body, w=6, amp=1.6)
    pen.poly([(90, 120), (140, 76), (200, 70), (150, 110)], ROCK_L if not hot else HOT_L, outline=None, amp=0.8)
    for cx, cy, r in ((110, 200, 26), (250, 120, 20), (230, 230, 16), (170, 250, 12)):
        pen.ell(cx, cy, r, r * 0.8, fill=ROCK_D if not hot else (196, 86, 44), w=3, amp=0.5)
    if cracks:
        pen.line([(200, 54), (190, 100), (214, 130), (196, 170)], OUT, 5, amp=0.6)
        pen.line([(300, 170), (262, 186), (250, 220)], OUT, 5, amp=0.6)
        pen.line([(70, 160), (110, 156), (126, 180)], OUT, 4, amp=0.5)
    if face == 'happy':
        pen.dot(160, 160, 11, OUT); pen.dot(222, 156, 11, OUT)
        pen.dot(163, 156, 4, (255, 255, 255)); pen.dot(225, 152, 4, (255, 255, 255))
        pen.line([(172, 192), (192, 202), (212, 190)], OUT, 5, amp=0.3)
    else:                                                   # sweaty / hot face
        pen.ell(160, 160, 14, 14, fill=(255, 255, 255), w=3, amp=0.2); pen.dot(160, 162, 6, OUT)
        pen.ell(222, 156, 14, 14, fill=(255, 255, 255), w=3, amp=0.2); pen.dot(222, 158, 6, OUT)
        pen.ell(192, 204, 14, 10, fill=OUT, outline=None, amp=0.2)
        pen.poly([(270, 110), (262, 130), (270, 140), (278, 130)], (150, 210, 250), w=3, amp=0.2)   # sweat drop
ROCK = [make_sprite(360, 320, rock, seed=s) for s in (1, 2, 3)]
ROCK_HOT = [make_sprite(360, 320, lambda p: rock(p, hot=1, face='hot'), seed=s) for s in (1, 2, 3)]
ROCK_CR = [make_sprite(360, 320, lambda p: rock(p, hot=1, cracks=True, face='hot'), seed=s) for s in (1, 2, 3)]

def comet(pen):                                    # canvas 760x300: fluffy icy head on the right, tail to the left
    pen.poly([(560, 110), (40, 40), (120, 150), (20, 250), (560, 200)], (150, 200, 240), w=5, amp=2.0)   # tail
    pen.poly([(560, 125), (160, 100), (220, 150), (150, 200), (560, 180)], (210, 236, 252), outline=None, amp=1.4)
    for k in range(9):                                                   # fluffy head
        a = 2 * math.pi * k / 9
        pen.ell(600 + 56 * math.cos(a), 150 + 56 * math.sin(a), 44, 40, fill=ICE, w=4, amp=0.8)
    pen.ell(600, 150, 72, 68, fill=ICE, outline=None, amp=0.6)
    pen.dot(584, 140, 9, OUT); pen.dot(628, 138, 9, OUT)
    pen.line([(592, 170), (606, 178), (620, 170)], OUT, 4, amp=0.2)
COMET = [make_sprite(760, 300, comet, seed=s) for s in (1, 2, 3)]

def post_pocket(pen):                              # fence post with a denim pocket tied on, canvas 200x460
    pen.poly([(78, 60), (122, 52), (126, 450), (74, 450)], POST, w=5, amp=0.6)
    pen.poly([(70, 60), (100, 30), (130, 52)], SNOW, w=4, amp=0.5)          # snow cap
    pen.line([(70, 150), (130, 156)], (214, 184, 120), 7, amp=0.3)
POST_S = [make_sprite(200, 460, post_pocket, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_post(img, x, y, frame, t, s=0.4, shock=False, bounce=0.0):
    """post foot at (x, y); pocket + Fuzz near the top"""
    paste(img, POST_S[boil(frame)], x, y - 230, 1.0)
    px, py = x, y - 330
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], px, py - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], px, py + 20 * s / 0.42, s * 0.55 / 0.42)

def ruler(pen):                                    # canvas 620x150
    pen.poly(rrect(20, 30, 600, 110, 14), (250, 228, 150), w=5, amp=0.6)
    for k in range(13):
        x = 50 + k * 43
        pen.line([(x, 34), (x, 34 + (34 if k % 4 == 0 else 18))], OUT, 4, amp=0.2)
    pen.text((310, 86), '~5 KM', 44, OUT)
RULER = [make_sprite(620, 150, ruler, seed=s) for s in (1, 2, 3)]

def thermo(pen):                                   # empty thermometer, canvas 180x620; tube x 70-110, y 40-500, bulb at 540
    pen.poly(capsule(90, 60, 90, 500, 34), (240, 244, 250), w=6, amp=0.5)
    pen.ell(90, 540, 62, 62, fill=(240, 244, 250), w=6, amp=0.5)
    for k in range(8):
        pen.line([(124, 90 + k * 52), (146, 90 + k * 52)], OUT, 4, amp=0.2)
THERMO = [make_sprite(180, 620, thermo, seed=s) for s in (1, 2, 3)]

def tag(pen, text='MAYBE', col=(252, 240, 214)):   # canvas 340x160
    pen.poly(rrect(20, 30, 320, 130, 20), col, w=6, amp=0.6)
    pen.ell(50, 80, 10, 10, fill=(60, 60, 70), w=3, amp=0.2)
    pen.text((180, 82), text, 58, OUT)
MAYBE = [make_sprite(340, 160, tag, seed=s) for s in (1, 2, 3)]

def calendar(pen):                                 # canvas 300x340
    pen.poly(rrect(20, 40, 280, 320, 22), (252, 248, 240), w=6, amp=0.6)
    pen.poly([(22, 40), (278, 40), (278, 120), (22, 120)], (214, 72, 72), w=6, amp=0.5)
    for x in (90, 210):
        pen.poly(rrect(x - 10, 16, x + 10, 64, 8), (90, 90, 100), w=4, amp=0.2)
    pen.text((150, 84), 'DEC', 56, (255, 255, 255))
    pen.text((150, 214), '13', 130, OUT)
CAL = [make_sprite(300, 340, calendar, seed=s) for s in (1, 2, 3)]

def crumb(pen):                                    # canvas 60x60
    pen.poly([(14, 30), (24, 12), (44, 14), (50, 34), (34, 50), (16, 46)], ROCKC, w=3, amp=0.6)
CRUMB = [make_sprite(60, 60, crumb, seed=s) for s in (1, 2, 3)]
def hot_crumb(pen):
    pen.poly([(14, 30), (24, 12), (44, 14), (50, 34), (34, 50), (16, 46)], HOT_L, w=3, amp=0.6)
HCRUMB = [make_sprite(60, 60, hot_crumb, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ helpers
def meteor(img, x, y, ang, length, u, width=7, col=YEL):
    """streak whose head is at (x, y) moving along ang (deg); u in 0..1 is its life (fades at both ends)"""
    if u <= 0 or u >= 1: return
    a = math.radians(ang)
    fade = math.sin(math.pi * u)
    L = length * fade
    d = ImageDraw.Draw(img)
    n = 10
    for i in range(n):
        f0, f1 = i / n, (i + 1) / n
        x0, y0 = x - math.cos(a) * L * (1 - f0), y - math.sin(a) * L * (1 - f0)
        x1, y1 = x - math.cos(a) * L * (1 - f1), y - math.sin(a) * L * (1 - f1)
        k = f1 * fade
        c = tuple(int(lerp(60, cc, k)) for cc in col)
        d.line([(x0, y0), (x1, y1)], fill=c, width=max(1, int(width * (0.3 + 0.7 * f1))))
    glow(img, x, y, 26, (255, 246, 210), 0.7 * fade)

SHOWER = [(random.Random(i).uniform(0, 1.0), random.Random(i * 7 + 1).uniform(120, 1000),
           random.Random(i * 13 + 2).uniform(380, 900)) for i in range(40)]
def shower(img, t, rate=1.0, ang=128, period=1.1, length=300):
    """a stream of meteors radiating down-left across the sky"""
    for i, (ph, x0, y0) in enumerate(SHOWER):
        if (i % 3) >= rate * 3: continue
        life = ((t / period + ph * 3.0) % 3.0)
        if life > 1: continue
        a = math.radians(ang)
        x = x0 - math.cos(a) * 60 + math.cos(a) * 320 * life
        y = y0 - math.sin(a) * 60 + math.sin(a) * 320 * life
        meteor(img, x, y, ang, length, life, width=6)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 7)] + [DUR]

def snow_scene(img, tl, frame, rate=1.0, fuzz_shock=False, bounce=0.0):
    shower(img, tl, rate)
    fuzz_post(img, 880, 1330, frame, tl, s=0.4, shock=fuzz_shock, bounce=bounce)

def s1(tl, frame, sd):        # FRAME ONE (v2): the payoff already moving: a baked, cracking rock sheds glowing crumbs
    img = SNOWN.copy()              # that streak down as shooting stars over the snowy hills; the corner Fuzz is added by pf
    rx, ry = 360 + 40 * math.sin(tl * 0.8), 700 + 16 * math.sin(tl * 1.3)
    glow(img, rx, ry, 200, (255, 140, 60), 0.4 + 0.08 * math.sin(tl * 5))
    for k in range(9):                                                  # hot crumbs falling off and becoming streaks
        f = ((tl * 0.55 + k / 9) % 1)
        cx, cy = rx + 90 + 420 * f + 30 * math.sin(k), ry + 70 + 420 * f
        if f < 0.45:
            paste(img, HCRUMB[boil(frame, off=k)], cx, cy, 1.0 * (1 - 0.8 * f), rot=260 * f)
        else:
            meteor(img, cx, cy, 45, 220, (f - 0.45) / 0.55, width=6)
    shower(img, tl, 0.67)
    paste(img, ROCK_CR[boil(frame)], rx, ry, 1.05, rot=10 * math.sin(tl * 1.1) + tl * 6)
    return camera(img, lerp(1.1, 1.0, ease(seg(tl, 0, sd))), 540, 900)

def s2(tl, frame, sd):        # MOST = COMETS: a fluffy icy comet drifts past sprinkling glitter
    img = SPACE.copy()
    u = seg(tl, 0, sd)
    cx = lerp(-200, 900, ease(u))
    cy = lerp(1050, 820, ease(u))
    for k in range(10):                                                 # glitter dust left behind
        age = (tl * 1.4 + k / 10) % 1
        gx = cx - 220 - 380 * age + 30 * math.sin(k * 2.1)
        gy = cy + 40 * math.sin(k * 1.7) + 90 * age
        sparkle(img, gx, gy, 18 * (1 - age), color=(200, 230, 255))
    paste(img, COMET[boil(frame)], cx, cy, 1.0, rot=-8)
    overlay(img, 'MOST = COMETS', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s3(tl, frame, sd):        # ROCKY, 5 KM: the lumpy rock spins slowly, a ruler slides in under it
    img = SPACE2.copy()
    zoom_u = ease_back(seg(tl, 0.0, 0.45))
    paste(img, ROCK[boil(frame)], 540, 720, 1.95 * max(0.05, zoom_u), rot=tl * 14)
    r = ease_out(seg(tl, sd * 0.45, sd * 0.45 + 0.5))
    if r > 0:
        paste(img, RULER[boil(frame)], lerp(-400, 540, r), 1065, 1.15)
    overlay(img, 'ROCKY · 5 KM', ease_back(seg(tl, 0.25, 0.55)))
    return img

def s5o(tl, frame, sd):       # CLOSER THAN MERCURY, 1,000°F+: the rock swoops in along its oval, glows, thermometer shoots up
    img = ORBIT.copy()
    d = ImageDraw.Draw(img)
    t5 = (starts[4] - B[4]) + durs[4] * 0.5                            # "and bakes..." about halfway through line 4
    E = lerp(-2.0, 0.25, ease(seg(tl, 0.0, t5 + 0.2)))
    E += 0.06 * math.sin(tl * 2) * seg(tl, t5 + 0.2, sd)
    x, y = orbit_pt(E)
    # sun with a face
    d.ellipse([SUNX - 80, SUNY - 80, SUNX + 80, SUNY + 80], fill=SUN, outline=OUT, width=6)
    for k in range(12):
        a = 2 * math.pi * k / 12 + tl * 0.4
        d.line([(SUNX + 96 * math.cos(a), SUNY + 96 * math.sin(a)), (SUNX + 128 * math.cos(a), SUNY + 128 * math.sin(a))],
               fill=SUN, width=10)
    d.ellipse([SUNX - 26, SUNY - 16, SUNX - 12, SUNY - 2], fill=OUT); d.ellipse([SUNX + 12, SUNY - 16, SUNX + 26, SUNY - 2], fill=OUT)
    d.arc([SUNX - 26, SUNY - 6, SUNX + 26, SUNY + 34], 20, 160, fill=OUT, width=5)
    # Mercury on its circle
    ma = -1.2 + tl * 0.5
    mx, my = SUNX + MERC_R * math.cos(ma), SUNY + MERC_R * math.sin(ma)
    d.ellipse([mx - 24, my - 24, mx + 24, my + 24], fill=(170, 160, 150), outline=OUT, width=4)
    lab = font(FONT_CAP, 40)
    d.text((mx, my - 52), 'MERCURY', font=lab, fill=(220, 230, 245), anchor='mm', stroke_width=5, stroke_fill=OUT)
    hot = seg(tl, t5, t5 + 0.6)
    if hot > 0:
        glow(img, x, y, 120, (255, 140, 60), 0.6 * hot)
    paste(img, (ROCK_HOT if hot > 0.5 else ROCK)[boil(frame)], x, y, 0.55, rot=tl * 30)
    # thermometer on the right, filling during line 5
    th = ease_back(seg(tl, t5 - 0.2, t5 + 0.15))
    if th > 0.02:
        tx, ty = 940, 960
        paste(img, THERMO[boil(frame)], tx, ty, 0.95 * th)
        if th > 0.9:
            f = ease_out(seg(tl, t5 + 0.15, t5 + 1.3))
            top = ty + (500 - 310) * 0.95 - (460 * 0.95) * f
            d.rounded_rectangle([tx - 13, top, tx + 13, ty + (500 - 310) * 0.95 + 10], 12, fill=(226, 64, 52))
            d.ellipse([tx - 46, ty + (540 - 310) * 0.95 - 46, tx + 46, ty + (540 - 310) * 0.95 + 46], fill=(226, 64, 52))
            if f > 0.95:
                for k in range(3):
                    sparkle(img, tx + 50 * math.cos(k * 2.1 + tl), ty - 250 + 30 * math.sin(k * 1.7 + tl * 2), 18)
    if tl < t5 - 0.05:
        overlay(img, 'CLOSER THAN MERCURY', ease_back(seg(tl, 0.2, 0.5)), size=88)
    else:
        overlay(img, '1,000°F+', ease_back(seg(tl, t5 - 0.02, t5 + 0.28)), size=120)
    return img

def s6c(tl, frame, sd):       # MAY CRACK: the glowing rock gets cracks and crumbs pop off; a MAYBE tag swings in
    img = SPACE.copy()
    glow(img, 540, 880, 330, (255, 130, 60), 0.45 + 0.1 * math.sin(tl * 6))
    cr = tl > 0.5
    img = img
    paste(img, (ROCK_CR if cr else ROCK_HOT)[boil(frame)], 540, 880, 2.0, rot=-6 + 3 * math.sin(tl * 1.5))
    for k in range(8):                                                  # crumbs popping off in arcs
        t0 = 0.6 + k * 0.22
        u = seg(tl, t0, t0 + 1.4)
        if 0 < u < 1:
            a = math.radians(-160 + k * 47)
            px = 540 + math.cos(a) * (220 + 380 * u)
            py = 880 + math.sin(a) * (200 + 300 * u) + 160 * u * u
            paste(img, HCRUMB[boil(frame, off=k)], px, py, 1.2 * (1 - 0.5 * u), rot=360 * u)
    m = ease_back(seg(tl, sd * 0.4, sd * 0.4 + 0.35))
    if m > 0.02:
        sw = 8 * math.sin(tl * 4) * (1 - seg(tl, sd * 0.4, sd * 0.4 + 1.4))
        paste(img, MAYBE[boil(frame)], 830, 1170, 1.0 * m, rot=sw - 6)
    img = shake(img, 6 if 0.5 < tl < 0.75 else 0, frame)
    overlay(img, 'MAY CRACK', ease_back(seg(tl, 0.2, 0.5)))
    return img

def s4(tl, frame, sd):        # BUT: comets leave dusty trails; a plain rock shouldn't. The rock looks puzzled, a ? pops
    img = SPACE.copy()
    u = seg(tl, 0, sd)
    cx = lerp(-160, 1250, ease(u)); cy = 520
    for k in range(10):
        age = (tl * 1.4 + k / 10) % 1
        sparkle(img, cx - 220 - 360 * age, cy + 40 * math.sin(k * 1.7) + 70 * age, 16 * (1 - age), color=(200, 230, 255))
    paste(img, COMET[boil(frame)], cx, cy, 0.7, rot=-4)
    paste(img, ROCK[boil(frame)], 540, 1040 + 10 * math.sin(tl * 2), 1.5, rot=4 * math.sin(tl * 1.4))
    q = ease_back(seg(tl, 0.5, 0.85))
    if q > 0.02:
        ImageDraw.Draw(img).text((820, 830), '?', font=font(FONT_CAP, int(190 * q)), fill=HL, anchor='mm',
                                 stroke_width=10, stroke_fill=OUT)
    overlay(img, "ROCKS DON'T SHED", ease_back(seg(tl, 0.15, 0.45)), size=96)
    return img

def s7(tl, frame, sd):        # PAYOFF + Fuzz reacts: DEC 13: back to the snowy night, the crumbs streak down as shooting stars; the Fuzz bounces
    img = SNOWN.copy()
    shower(img, tl * 1.1, 1.0, length=360)
    c = ease_back(seg(tl, 0.9, 1.25))
    if c > 0.02:
        paste(img, CAL[boil(frame)], 330, 1010, 1.0 * c, rot=-6)
    fuzz_post(img, 860, 1340, frame, tl, s=0.56, shock=tl < 1.0, bounce=abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.0, 1.4))
    overlay(img, 'ROCK CRUMBS', ease_back(seg(tl, 0.25, 0.55)), size=116)
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 540, 1000)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5o, s6c, s7])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.12, 0), (A.sparkles(), 0.1, 0.3, 0.2), (A.whoosh(0.6), 0.3, 0.3, 0.3),
           (A.pop(), 0.6, 0.25, -0.2), (A.whoosh(0.6, False), 1.4, 0.22, 0.3), (A.pop(), 1.9, 0.22, 0.1),
           (A.whoosh(0.6), 2.5, 0.2, -0.2)]
    sfx += [(A.wind(2.0), B[1] + 0.1, 0.22, -0.3), (A.chime(1318.5), B[1] + 0.4, 0.25, 0)]
    sfx += [(A.pop(), B[2] + 0.2, 0.4, 0), (A.thud(), B[2] + 0.35, 0.35, 0)]
    rt = B[2] + (B[3] - B[2]) * 0.45
    for k in range(6):
        sfx.append((A.tick(1000 + 60 * k, 0.04, 0.4), rt + 0.05 + k * 0.08, 0.18, -0.4 + k * 0.15))
    sfx += [(A.whoosh(1.2), B[3] + 0.05, 0.28, -0.4), (A.boing(), B[3] + 0.55, 0.4, 0.3)]
    t5 = starts[4] + durs[4] * 0.5
    sfx += [(A.whoosh(1.4), B[4] + 0.2, 0.3, -0.3)]
    for k in range(8):
        sfx.append((A.tick(900 + 90 * k, 0.04, 0.4), t5 + 0.15 + k * 0.13, 0.18, 0.4))
    sfx += [(A.chime(1568.0), t5 + 1.3, 0.25, 0.4)]
    sfx += [(A.thud(), B[5] + 0.5, 0.45, 0)]
    for k in range(6):
        sfx.append((A.pop(), B[5] + 0.6 + k * 0.22, 0.25, -0.5 + k * 0.2))
    sfx += [(A.whoosh(0.6), B[6] + 0.1, 0.25, -0.2), (A.sparkles(), B[6] + 0.3, 0.3, 0), (A.pop(), B[6] + 0.95, 0.4, -0.3),
            (A.chime(1046.5), B[6] + 1.0, 0.3, 0), (A.sparkles(), B[6] + 1.8, 0.25, 0.3)]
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
