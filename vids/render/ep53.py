"""Ep 53 Wallaby Boat Trip (standard): about 42,000 years ago, people most likely ferried live wallabies (agile wallaby and a
pademelon) across about 100 km of open sea to Fordata Island in Indonesia's Tanimbar Islands: the oldest known case of people
carrying animals across the sea, by about 20,000 years. Source: Kaharudin et al., Science (Dec 3, 2026),
doi 10.1126/science.aeh5214; ANU release on EurekAlert (Dec 3, 2026); Science News, Live Science (Dec 3); ABC News (Dec 4)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep53'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.14, 1: 0.32, 5: 0.16, 6: 0.32},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['42,000', 'WALLABIES'], 1: ['PURPOSE.'], 2: ['FORDATA,'],
                                                    3: ['HUNDRED', 'KILOMETERS'], 4: ['POOR', 'SWIMMERS.'], 5: ['ALIVE.'],
                                                    6: ['FRIDGE.'], 7: ['OLDEST', '20,000']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'WALLABIES ON A BOAT?!'

FURC = (196, 158, 110)
FUR_D = (140, 104, 74)
BELLY = (236, 214, 176)
LOG = (132, 96, 68)
LOG_D = (96, 68, 50)
ROPE = (214, 184, 120)
SEA = (40, 70, 120)
SEA_L = (70, 110, 160)
FOAM = (220, 232, 240)
SAND = (232, 208, 150)
SAND_D = (206, 178, 120)
ROCK = (120, 110, 118)
ROCK_D = (86, 78, 88)
DIRT = (150, 112, 84)
JUNGLE = (64, 104, 80)
JUNGLE_D = (44, 80, 62)
DENIM = (78, 110, 160)
GOLD = (246, 196, 80)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def rot_pt(cx, cy, dx, dy, deg):
    a = math.radians(-deg)
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)

# ------------------------------------------------------------ backgrounds
def _night():
    img = bg_canvas([(0, (16, 20, 52)), (0.45, (40, 44, 96)), (0.62, (84, 74, 120)), (1, (24, 36, 70))],
                    glows=[(800, 330, 300, (230, 220, 255), 0.35)])
    def fn(pen):
        rng = random.Random(4)
        for _ in range(70):
            pen.dot(rng.uniform(10, 1070), rng.uniform(20, 1050), rng.uniform(2, 4.5), (236, 236, 250))
        pen.ell(800, 330, 70, 70, fill=(244, 240, 222), outline=None, amp=0.4)
        pen.dot(780, 316, 12, (226, 220, 200)); pen.dot(822, 352, 8, (226, 220, 200))
        pen.poly([(-20, 1120), (1100, 1120), (1100, 1960), (-20, 1960)], (30, 50, 96), outline=None, amp=0)
        pen.line([(-20, 1120), (1100, 1120)], (90, 110, 160), 4, amp=0.6)
        for k in range(14):                                                   # moon path on the water
            y = 1140 + k * 26
            pen.line([(800 - 70 + k * 3, y), (800 + 70 - k * 3, y)], (200, 200, 230), 3, amp=0.8)
    return make_sprite(W, H, fn, seed=2, base=img)
NIGHT = _night()

def _day_island():
    img = bg_canvas([(0, (120, 170, 210)), (0.55, (236, 200, 170)), (1, (240, 220, 180))],
                    glows=[(260, 420, 380, (255, 230, 190), 0.5)])
    def fn(pen):
        pen.poly([(-20, 1180), (1100, 1180), (1100, 1960), (-20, 1960)], SEA_L, outline=None, amp=0)
        pen.poly([(-40, 1260), (120, 900), (380, 760), (720, 720), (980, 820), (1120, 980), (1120, 1960), (-40, 1960)],
                 JUNGLE, w=6, amp=1.6)                                        # island hill
        for cx, cy, r in ((200, 900, 110), (420, 790, 120), (700, 760, 130), (930, 850, 120)):
            pen.ell(cx, cy, r, r * 0.7, fill=JUNGLE_D, w=5, amp=1.5)
        pen.poly([(300, 1500), (330, 1020), (480, 900), (760, 900), (900, 1010), (930, 1500)], ROCK, w=6, amp=1.4)   # rock
        pen.poly([(380, 1500), (420, 1180), (520, 1100), (720, 1100), (820, 1190), (850, 1500)], (40, 34, 44), w=5, amp=1.2)  # overhang shade
        for k in range(6):
            pen.line([(360 + k * 90, 960 + (k % 2) * 30), (400 + k * 90, 1000 + (k % 2) * 30)], ROCK_D, 4, amp=0.5)
        pen.poly([(-40, 1440), (1120, 1400), (1120, 1960), (-40, 1960)], DIRT, w=6, amp=1.2)      # dig floor
        rng = random.Random(3)
        for _ in range(60):
            pen.dot(rng.uniform(0, 1080), rng.uniform(1460, 1900), rng.uniform(2, 5), (124, 92, 70))
    return make_sprite(W, H, fn, seed=5, base=img)
ISLAND = _day_island()

def _beach():
    img = bg_canvas([(0, (110, 160, 210)), (0.5, (240, 196, 160)), (1, (250, 226, 184))],
                    glows=[(840, 400, 360, (255, 230, 190), 0.55)])
    def fn(pen):
        pen.poly([(-20, 1000), (1100, 1000), (1100, 1960), (-20, 1960)], SEA_L, outline=None, amp=0)
        pen.line([(-20, 1000), (1100, 1000)], (230, 240, 250), 4, amp=0.6)
        pen.poly([(380, 1010), (520, 800), (760, 700), (1000, 760), (1120, 880), (1120, 1060), (380, 1060)], JUNGLE, w=6, amp=1.5)
        for cx, cy, r in ((560, 820, 100), (760, 740, 120), (980, 790, 110)):
            pen.ell(cx, cy, r, r * 0.65, fill=JUNGLE_D, w=5, amp=1.4)
        pen.poly([(780, 1060), (820, 860), (930, 800), (1080, 840), (1120, 1060)], ROCK, w=6, amp=1.2)
        pen.poly([(850, 1060), (880, 930), (960, 890), (1060, 930), (1080, 1060)], (40, 34, 44), w=5, amp=1.0)
        pen.poly([(-40, 1260), (300, 1180), (700, 1090), (1120, 1040), (1120, 1960), (-40, 1960)], SAND, w=6, amp=1.3)
        pen.line([(-40, 1270), (300, 1190), (700, 1100), (1120, 1050)], FOAM, 6, amp=1.2)
        rng = random.Random(8)
        for _ in range(50):
            pen.dot(rng.uniform(0, 1080), rng.uniform(1200, 1900), rng.uniform(2, 4), SAND_D)
    return make_sprite(W, H, fn, seed=6, base=img)
BEACH = _beach()

def _shore():
    img = bg_canvas([(0, (110, 160, 210)), (0.4, (240, 196, 160)), (1, (60, 100, 150))],
                    glows=[(840, 380, 340, (255, 230, 190), 0.55)])
    def fn(pen):
        pen.poly([(-20, 760), (1100, 760), (1100, 1960), (-20, 1960)], SEA_L, outline=None, amp=0)
        pen.line([(-20, 760), (1100, 760)], (230, 240, 250), 4, amp=0.6)
        pen.poly([(600, 770), (760, 640), (940, 610), (1120, 680), (1120, 770)], JUNGLE, w=5, amp=1.2)
    return make_sprite(W, H, fn, seed=9, base=img)
SHORE = _shore()

def sandbank(pen):                          # left-side beach for the swim scene, canvas 640x1100
    pen.poly([(-20, 120), (140, 140), (290, 230), (420, 420), (540, 760), (600, 1100), (-20, 1100)], SAND, w=6, amp=1.4)
    pen.line([(0, 150), (150, 170), (290, 260), (410, 450), (520, 770)], FOAM, 6, amp=1.0)
    rng = random.Random(4)
    for _ in range(40):
        x = rng.uniform(10, 380); y = rng.uniform(260, 1080)
        if x < 140 + y * 0.4: pen.dot(x, y, rng.uniform(2, 4), SAND_D)
SANDB = make_sprite(640, 1100, sandbank, seed=2)

def _map():
    img = bg_canvas([(0, (178, 206, 222)), (1, (150, 184, 206))], glows=[(540, 900, 700, (220, 236, 240), 0.35)])
    def fn(pen):
        for k in range(9):                                                    # sea hatching
            y = 480 + k * 130
            pen.line([(60 + (k % 2) * 60, y), (180 + (k % 2) * 60, y + 6)], (120, 160, 190), 3, amp=0.8)
            pen.line([(700 - (k % 3) * 40, y + 50), (800 - (k % 3) * 40, y + 54)], (120, 160, 190), 3, amp=0.8)
        # big landmass (stylized, bottom right) and its shelf
        pen.poly([(520, 1960), (480, 1300), (560, 1000), (720, 860), (940, 800), (1140, 820), (1140, 1960)],
                 (150, 190, 210), outline=None, amp=2.5)
        pen.poly([(580, 1960), (560, 1360), (640, 1080), (780, 960), (960, 910), (1140, 930), (1140, 1960)],
                 (214, 196, 150), w=6, amp=2.2)
        for cx, cy in ((820, 1120), (960, 1040), (900, 1560), (1040, 1250)):
            pen.ell(cx, cy, 50, 30, fill=(150, 176, 120), outline=(110, 130, 90), w=3, amp=1.0)
        pen.poly([(225, 630), (280, 570), (350, 585), (370, 660), (300, 705), (230, 690)], (214, 196, 150), w=5, amp=0.8)  # tiny island
        pen.ell(298, 640, 30, 20, fill=(150, 176, 120), outline=None, amp=0.3)
    return make_sprite(W, H, fn, seed=7, base=img)
MAP = _map()
ISL_X, ISL_Y = 300, 650
LAND_X, LAND_Y = 760, 990

# ------------------------------------------------------------ sprites
def wallaby(pen, look_back=False):        # facing right, canvas 360x420, sitting upright; feet at y ~ 395
    pen.poly([(150, 350), (90, 372), (30, 398), (12, 404), (34, 384), (100, 340), (150, 318)], FUR_D, w=5, amp=0.7)   # tail
    pen.ell(150, 330, 68, 70, fill=FURC, w=5, amp=0.8)                        # haunch
    pen.ell(200, 392, 82, 18, fill=FUR_D, w=5, amp=0.6)                       # long foot
    pen.ell(190, 250, 70, 108, rot=-8, fill=FURC, w=5, amp=0.9)               # body
    pen.ell(214, 268, 36, 74, rot=-8, fill=BELLY, outline=None, amp=0.6)      # belly
    pen.line([(236, 228), (262, 262), (256, 282)], FUR_D, 9, amp=0.3)         # little arm
    hx = 236
    pen.ell(hx - 10, 66, 17, 50, rot=-14, fill=FURC, w=5, amp=0.6)            # ears
    pen.ell(hx + 26, 62, 17, 50, rot=12, fill=FURC, w=5, amp=0.6)
    pen.ell(hx - 9, 70, 7, 30, rot=-14, fill=(220, 160, 150), outline=None, amp=0.3)
    pen.ell(hx + 25, 66, 7, 30, rot=12, fill=(220, 160, 150), outline=None, amp=0.3)
    pen.ell(hx + 6, 138, 52, 46, fill=FURC, w=5, amp=0.7)                     # head
    pen.ell(hx + 50, 156, 36, 26, fill=BELLY, w=5, amp=0.5)                   # snout
    pen.dot(hx + 82, 150, 8, OUT)
    pen.dot(hx + 22, 126, 10, OUT); pen.dot(hx + 25, 122, 3.5, (255, 255, 255))
    pen.line([(hx + 60, 170), (hx + 70, 176), (hx + 80, 170)], OUT, 3, amp=0.2)
WALL = [make_sprite(360, 420, wallaby, seed=s) for s in (1, 2, 3)]

def wallaby_head(pen):                    # swimming: head + paws only, canvas 240x200
    hx = 110
    pen.ell(hx - 10, 50, 14, 40, rot=-14, fill=FURC, w=5, amp=0.5)
    pen.ell(hx + 22, 46, 14, 40, rot=12, fill=FURC, w=5, amp=0.5)
    pen.ell(hx + 6, 112, 48, 42, fill=FURC, w=5, amp=0.6)
    pen.ell(hx + 48, 128, 32, 22, fill=BELLY, w=5, amp=0.4)
    pen.dot(hx + 76, 122, 7, OUT)
    pen.ell(hx + 20, 98, 11, 11, fill=(255, 255, 255), w=3, amp=0.2); pen.dot(hx + 22, 100, 6, OUT)   # wide worried eye
    pen.line([(hx + 54, 146), (hx + 64, 140), (hx + 74, 146)], OUT, 3, amp=0.2)                     # worried mouth
HEAD = [make_sprite(240, 200, wallaby_head, seed=s) for s in (1, 2, 3)]

def raft(pen):                             # side view, canvas 720x220; deck top at y ~ 70
    for k, y in enumerate((80, 120, 160)):
        pen.poly(capsule(30 + k * 10, y, 690 - k * 10, y, 26), LOG if k % 2 == 0 else (150, 110, 78), w=5, amp=0.8)
        pen.ell(30 + k * 10, y, 14, 22, fill=(176, 136, 96), w=4, amp=0.3)
        pen.ell(30 + k * 10, y, 6, 10, fill=None, outline=LOG_D, w=3, amp=0.2)
    for x in (130, 360, 590):
        pen.line([(x, 52), (x - 6, 188)], ROPE, 9, amp=0.4)
        pen.line([(x + 14, 52), (x + 8, 188)], ROPE, 9, amp=0.4)
RAFT = [make_sprite(720, 220, raft, seed=s) for s in (1, 2, 3)]

def pole_pocket(pen):                      # a stick with a denim pocket tied on it, canvas 200x480 (pocket at top)
    pen.poly([(92, 70), (108, 70), (112, 470), (90, 470)], (120, 88, 62), w=4, amp=0.5)
    pen.line([(84, 150), (116, 156)], ROPE, 7, amp=0.3); pen.line([(84, 168), (116, 174)], ROPE, 7, amp=0.3)
POLE = [make_sprite(200, 480, pole_pocket, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_pole(img, x, y, frame, t, s=0.4, shock=False, bounce=0.0, rot=0.0):
    """pole planted with its foot at (x, y); pocket + Fuzz near the top"""
    px, py = rot_pt(x, y, 0, -330, rot)
    paste(img, POLE[boil(frame)], *rot_pt(x, y, 0, -210, rot), 1.0, rot=rot)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], px, py - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], px, py + 20 * s / 0.42, s * 0.55 / 0.42, rot=rot)

def bone(pen):                             # canvas 200x80
    pen.poly(capsule(40, 40, 160, 40, 13), (244, 236, 214), w=4, amp=0.4)
    for x in (34, 166):
        pen.ell(x, 28, 18, 16, fill=(244, 236, 214), w=4, amp=0.3)
        pen.ell(x, 52, 18, 16, fill=(244, 236, 214), w=4, amp=0.3)
    pen.poly(capsule(40, 40, 160, 40, 9), (244, 236, 214), outline=None, amp=0.2)
BONE = [make_sprite(200, 80, bone, seed=s) for s in (1, 2, 3)]

def tooth(pen):                            # canvas 90x120
    pen.poly([(20, 20), (70, 20), (74, 60), (60, 110), (48, 70), (40, 110), (18, 60)], (250, 244, 226), w=4, amp=0.4)
TOOTH = [make_sprite(90, 120, tooth, seed=s) for s in (1, 2, 3)]

def fridge(pen):                           # canvas 260x380
    pen.poly(rrect(30, 20, 230, 360, 26), (226, 232, 236), w=6, amp=0.6)
    pen.line([(34, 140), (226, 140)], OUT, 5, amp=0.4)
    pen.poly(rrect(190, 60, 204, 120, 6), (150, 160, 170), w=3, amp=0.2)
    pen.poly(rrect(190, 170, 204, 260, 6), (150, 160, 170), w=3, amp=0.2)
FRIDGE = [make_sprite(260, 380, fridge, seed=s) for s in (1, 2, 3)]

def ribbon(pen):                           # gold record rosette, canvas 320x420
    pen.poly([(110, 220), (60, 400), (110, 370), (140, 410), (160, 240)], (210, 70, 70), w=5, amp=0.6)
    pen.poly([(210, 220), (260, 400), (210, 370), (180, 410), (160, 240)], (210, 70, 70), w=5, amp=0.6)
    pts = []
    for i in range(32):
        a = math.pi * 2 * i / 32
        r = 130 if i % 2 == 0 else 112
        pts.append((160 + r * math.cos(a), 160 + r * math.sin(a)))
    pen.poly(pts, GOLD, w=6, amp=0.4)
    pen.ell(160, 160, 88, 88, fill=(255, 224, 120), w=5, amp=0.4)
    pen.ell(160, 160, 70, 70, fill=None, outline=(200, 150, 50), w=3, amp=0.3)
    pen.text((160, 150), 'OLDEST', 34, OUT)
    pen.text((160, 192), 'KNOWN', 34, OUT)
RIBBON = [make_sprite(320, 420, ribbon, seed=s) for s in (1, 2, 3)]

def boat_icon(pen):                        # tiny raft for the map, canvas 120x70
    pen.poly(capsule(14, 44, 106, 44, 12), LOG, w=4, amp=0.3)
    pen.ell(46, 22, 7, 16, rot=-10, fill=FURC, w=3, amp=0.2); pen.ell(60, 20, 7, 16, rot=10, fill=FURC, w=3, amp=0.2)
    pen.ell(54, 34, 14, 12, fill=FURC, w=3, amp=0.2)
BOAT = [make_sprite(120, 70, boat_icon, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ water helpers
def waves(img, t, y0, col, amp=18, k=0.012, speed=1.4, phase=0.0, foam=True):
    d = ImageDraw.Draw(img)
    pts = [(x, y0 + amp * math.sin(x * k + t * speed + phase) + 0.4 * amp * math.sin(x * 0.031 - t * 2.1 + phase))
           for x in range(-20, W + 40, 20)]
    d.polygon(pts + [(W + 40, H), (-20, H)], fill=col)
    d.line(pts, fill=OUT, width=5, joint='curve')
    if foam:
        for i in range(2, len(pts) - 2, 4):
            x, y = pts[i]
            d.arc([x - 16, y - 10, x + 16, y + 10], 200, 340, fill=FOAM, width=4)

def splash(img, x, y, t, n=7, size=1.0):
    for k in range(n):
        a = math.radians(200 + k * 140 / n)
        r = (40 + 60 * t) * size
        sx, sy = x + r * math.cos(a), y + r * math.sin(a) + 120 * t * t * size
        rr = max(2, 12 * (1 - t) * size)
        ImageDraw.Draw(img).ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(210, 230, 250), outline=OUT, width=3)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[7] - 0.12, DUR]

def raft_scene(img, tl, frame, cx, cy, rot, wobble=1.0, fuzz_shock=False, bounce=0.0, ears=True):
    """raft + two wallabies + pole; (cx, cy) = raft center"""
    for i, (dx, sc, fl) in enumerate(((-160, 0.74, False), (120, 0.68, True))):
        wr = rot + (6 * wobble * math.sin(tl * 3.3 + 0.7) if i == 0 else 2 * math.sin(tl * 2.2))
        wx, wy = rot_pt(cx, cy, dx, -60 - 120 * sc, rot)
        paste(img, WALL[boil(frame, off=i)], wx, wy, sc, rot=wr, flip=fl)
    fuzz_pole(img, *rot_pt(cx, cy, 300, -40, rot), frame, tl, s=0.36, shock=fuzz_shock, bounce=bounce, rot=rot)
    paste(img, RAFT[boil(frame)], cx, cy, 1.0, rot=rot)

def s1(tl, frame, sd):        # HOOK: two wallabies sit up on a little raft at sea at night; one wobbles as a wave rocks it
    img = NIGHT.copy()
    waves(img, tl, 1180, (36, 58, 108), amp=14, phase=1.0, foam=False)
    cx, cy = 560, 1170 + 16 * math.sin(tl * 2.1)
    rot = 4.5 * math.sin(tl * 1.7)
    raft_scene(img, tl, frame, cx, cy, rot, wobble=1.4, fuzz_shock=tl < 1.8)
    waves(img, tl, 1250, SEA, amp=20, phase=0.0)
    if tl > 3.2:
        overlay(img, 'ON PURPOSE', ease_back(seg(tl, starts[1] - 0.05, starts[1] + 0.25)), size=100)
    return camera(img, lerp(1.18, 1.04, ease(seg(tl, 0, sd))), 560, 1000)

def s2(tl, frame, sd):        # FORDATA: under a rock overhang on a tiny island, bones and teeth pop out of the dirt
    img = ISLAND.copy()
    items = [(BONE, 480, 1250, 1.0, -12), (TOOTH, 600, 1200, 0.9, 8), (BONE, 720, 1270, 0.85, 20),
             (TOOTH, 780, 1190, 0.8, -6), (BONE, 560, 1150, 0.9, 6)]
    for k, (spr, x, y, sc, r) in enumerate(items):
        t0 = 0.45 + k * 0.42
        u = ease_back(seg(tl, t0, t0 + 0.35))
        if u > 0.02:
            paste(img, spr[boil(frame, off=k)], x, y - 40 * u, sc * u, rot=r)
            sparkle(img, x + 50, y - 80, 26 * math.sin(math.pi * seg(tl, t0, t0 + 0.6)))
    overlay(img, 'FORDATA ISLAND', ease_back(seg(tl, 0.25, 0.55)), size=100)
    return camera(img, lerp(1.0, 1.08, ease(seg(tl, 0, sd))), 600, 1150)

def s3(tl, frame, sd):        # ~100 KM: a dotted route stretches from the big landmass to the tiny island
    img = MAP.copy()
    d = ImageDraw.Draw(img)
    u = ease(seg(tl, 0.3, sd - 0.8))
    n = 24
    pts = []
    for i in range(n + 1):
        f = i / n
        x = lerp(LAND_X, ISL_X + 40, f)
        y = lerp(LAND_Y, ISL_Y + 30, f) - 120 * math.sin(math.pi * f)
        pts.append((x, y))
    shown = int(u * n)
    for i in range(0, shown, 1):
        if i % 2 == 0:
            d.line([pts[i], pts[i + 1]], fill=OUT, width=8)
    bx, by = pts[min(n, max(0, shown))]
    paste(img, BOAT[boil(frame)], bx, by - 30 + 6 * math.sin(tl * 6), 1.3)
    tag = ease_back(seg(tl, sd * 0.45, sd * 0.45 + 0.35))
    if tag > 0.02:
        mx, my = pts[n // 2]
        paste(img, make_tag(), mx + 60, my - 140, 1.35 * tag, rot=6 * math.sin(tl * 3) * (1 - seg(tl, sd * 0.45, sd * 0.45 + 1.2)))
    for (x, y, r) in ((ISL_X, ISL_Y, 70),):
        glow(img, x, y, r, (255, 240, 200), 0.4 * (0.7 + 0.3 * math.sin(tl * 4)))
    overlay(img, '~100 KM SEA', ease_back(seg(tl, 0.25, 0.55)))
    return img

_TAG = None
def make_tag():
    global _TAG
    if _TAG is None:
        def fn(pen):
            pen.poly(rrect(20, 30, 300, 130, 20), (252, 240, 214), w=6, amp=0.6)
            pen.text((160, 82), '~100 KM', 62, OUT)
        _TAG = make_sprite(320, 160, fn, seed=1)
    return _TAG

def s4(tl, frame, sd):        # POOR SWIMMERS: a wallaby tries to paddle, splashes, and bobs back to shore with a sigh
    img = SHORE.copy()
    waves(img, tl, 900, (84, 124, 172), amp=10, phase=2.0, foam=False)
    go = ease(seg(tl, 0.0, sd * 0.45))
    back = ease(seg(tl, sd * 0.5, sd * 0.9))
    x = lerp(lerp(420, 760, go), 300, back)
    if back < 0.75:
        y = 1000 + 10 * math.sin(tl * 9)
        paste(img, HEAD[boil(frame)], x, y, 1.25, rot=8 * math.sin(tl * 10), flip=back > 0.05)
    waves(img, tl, 1050, SEA_L, amp=12, phase=4.0, foam=True)
    if back < 0.75:
        for k in range(3):
            st = seg((tl * 2.5 + k / 3) % 1, 0, 1)
            splash(img, x + 70 - 140 * (k % 2), 1040, st, n=5, size=1.0)
    paste(img, SANDB, 300, 1410, 1.0)
    if back >= 0.75:
        u = ease(seg(back, 0.75, 1.0))
        paste(img, WALL[boil(frame)], lerp(260, 150, u), 1060, 0.72, flip=True)
        dy = 40 * seg(tl, sd * 0.75, sd)
        ImageDraw.Draw(img).ellipse([170, 900 + dy, 192, 932 + dy], fill=(170, 210, 250), outline=OUT, width=3)   # drip
    overlay(img, 'POOR SWIMMERS', ease_back(seg(tl, 0.2, 0.5)), size=100)
    return img

def beach_crew(img, tl, frame, land_t, hop_t, end=False):
    """raft slides in and bumps the beach at land_t; wallabies hop off from hop_t"""
    rx = lerp(-260, 260, ease_out(seg(tl, 0, land_t))) if not end else 260
    ry = 1200 + (0 if tl > land_t or end else 8 * math.sin(tl * 4))
    rot = 0 if tl > land_t or end else 2 * math.sin(tl * 2.5)
    paste(img, RAFT[boil(frame)], rx, ry, 0.85, rot=rot)
    for i, (sx, ex, sc, fl) in enumerate(((rx - 130, 560, 0.6, False), (rx + 90, 760, 0.55, False))):
        h = seg(tl, hop_t + i * 0.25, hop_t + 0.65 + i * 0.25) if not end else 1.0
        x = lerp(sx, ex, ease(h))
        y = lerp(ry - 100, 1130, h) - 180 * math.sin(math.pi * h)
        paste(img, WALL[boil(frame, off=i)], x, y - 110 * sc, sc, rot=-10 * math.sin(math.pi * h), flip=fl)
    return rx, ry

def s5(tl, frame, sd):        # BROUGHT ALIVE / NO FRIDGE: the raft lands, wallabies hop off; a fridge pops up and gets crossed out
    img = BEACH.copy()
    land = 0.9
    rx, ry = beach_crew(img, tl, frame, land, 1.0)
    t6 = starts[6] - B[4]
    fu = ease_back(seg(tl, t6 - 0.1, t6 + 0.25))
    if fu > 0.02:
        fx, fy = 820, 700
        paste(img, FRIDGE[boil(frame)], fx, fy, 0.62 * fu)
        c = ease(seg(tl, t6 + 0.35, t6 + 0.7))
        if c > 0:
            d = ImageDraw.Draw(img)
            L = 150
            d.line([(fx - L, fy - L), (fx - L + 2 * L * c, fy - L + 2 * L * c)], fill=(220, 60, 60), width=24)
            if c > 0.5:
                c2 = ease(seg(tl, t6 + 0.55, t6 + 0.85))
                d.line([(fx + L, fy - L), (fx + L - 2 * L * c2, fy - L + 2 * L * c2)], fill=(220, 60, 60), width=24)
    if tl < t6 - 0.1:
        overlay(img, 'BROUGHT ALIVE', ease_back(seg(tl, 0.25, 0.55)), size=100)
    else:
        overlay(img, 'NO FRIDGE', ease_back(seg(tl, t6 - 0.05, t6 + 0.25)))
    img = shake(img, 10 * (1 - seg(tl, land, land + 0.3)) if tl > land else 0, frame)
    return img

def s6(tl, frame, sd):        # +20,000 YEARS: a gold "oldest known" rosette stamps down; the Fuzz bounces on its pole
    img = BEACH.copy()
    beach_crew(img, tl, frame, 0, 0, end=True)
    fuzz_pole(img, 430, 1180, frame, tl, s=0.42, bounce=abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.0, 1.4))
    u = seg(tl, 0.35, 0.6)
    if u > 0:
        sc = lerp(2.2, 0.95, ease_out(u))
        paste(img, RIBBON[boil(frame)], 760, 720 - 20 * (1 - u), sc, rot=lerp(-25, -6, ease_out(u)))
        if u >= 1:
            for k in range(6):
                a = k * math.pi / 3
                sparkle(img, 760 + 200 * math.cos(a), 680 + 200 * math.sin(a), 24 * math.sin(math.pi * seg(tl, 0.6 + k * 0.05, 1.2 + k * 0.05)))
    img = shake(img, 12 * (1 - seg(tl, 0.6, 0.85)) if tl > 0.6 else 0, frame)
    overlay(img, '+20,000 YEARS', ease_back(seg(tl, 0.25, 0.55)))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(2.5), 0.0, 0.14, 0), (A.rustle(0.4), 0.05, 0.4, 0.5), (A.whoosh(0.8, False), 0.4, 0.2, -0.3),
           (A.boing(), 1.3, 0.25, -0.2), (A.whoosh(0.8), 2.6, 0.18, 0.3), (A.pop(), starts[1] + 0.05, 0.4, 0)]
    for k in range(5):
        sfx += [(A.scribble(0.3), B[1] + 0.35 + k * 0.42, 0.3, -0.3 + k * 0.15), (A.pop(), B[1] + 0.5 + k * 0.42, 0.3, 0)]
    sfx += [(A.chime(1318.5), B[1] + 0.6, 0.25, 0)]
    sfx += [(A.whoosh(1.4), B[2] + 0.3, 0.3, 0)]
    for k in range(8):
        sfx.append((A.tick(1000 + 40 * k, 0.04, 0.4), B[2] + 0.4 + k * 0.32, 0.18, 0.4 - k * 0.1))
    sfx += [(A.pop(), B[2] + (B[3] - B[2]) * 0.45, 0.35, 0)]
    sfx += [(A.splash(), B[3] + 0.15, 0.4, 0), (A.splash(), B[3] + 0.7, 0.3, 0.2), (A.boing(), B[3] + 1.4, 0.3, -0.2)]
    sfx += [(A.whoosh(0.8), B[4] + 0.05, 0.3, -0.4), (A.thud(), B[4] + 0.9, 0.5, 0), (A.boing(), B[4] + 1.05, 0.25, 0),
            (A.boing(), B[4] + 1.3, 0.22, 0.3), (A.pop(), starts[6], 0.4, 0.3), (A.scribble(0.4), starts[6] + 0.4, 0.35, 0.3)]
    sfx += [(A.stamp(), B[5] + 0.6, 0.5, 0), (A.chime(1046.5), B[5] + 0.7, 0.3, 0), (A.sparkles(), B[5] + 0.75, 0.3, 0.2),
            (A.pop(), B[5] + 1.0, 0.3, -0.4)]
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
