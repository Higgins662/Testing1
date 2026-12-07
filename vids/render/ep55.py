"""Ep 55 Singing Cocoa (standard): stir powder into hot cocoa and tap the mug, and the note starts low and climbs
as the trapped air bubbles rise out (sound is slower in bubbly liquid). Stir again and it drops. The hot chocolate effect.
Source: Crawford, "The hot chocolate effect," Am. J. Phys. 50, 398 (1982); Rossing (ASA 143rd meeting release);
Univ. of Cambridge Engineering coffee-cup page (Hugh Hunt)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep55'
STYLE = 'jazz'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.16},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['TAP'], 1: ['CLIMBING.'], 2: ['AIR', 'BUBBLES.'],
                                                    3: ['SLOWER', 'LOW.'], 4: ['CLIMBS,', 'OCTAVE.'], 5: ['DROPS.'],
                                                    6: ['HOT', 'CHOCOLATE', 'EFFECT.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'TAP IT. THE NOTE RISES.'

COCOA = (112, 66, 40)
COCOA_L = (150, 96, 60)
COCOA_D = (78, 44, 28)
FOAM = (196, 150, 110)
MUG = (206, 78, 66)
MUG_L = (236, 214, 190)
WOOD = (150, 98, 62)
WOOD_D = (112, 72, 46)
DENIM = (78, 110, 160)
STEEL = (196, 204, 214)
STEEL_D = (130, 140, 156)
NOTE_C = [(255, 211, 107), (255, 170, 120), (170, 220, 255), (200, 170, 255), (160, 230, 170), (255, 150, 190)]

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _kitchen():
    img = bg_canvas([(0, (58, 44, 64)), (0.55, (92, 66, 72)), (1, (70, 50, 52))],
                    glows=[(300, 520, 520, (255, 214, 150), 0.45), (540, 1000, 600, (255, 190, 130), 0.25)])
    def fn(pen):
        # window with a snowy night
        pen.poly(rrect(110, 260, 470, 720, 18), (40, 52, 96), w=7, amp=0.8)
        pen.line([(290, 262), (290, 718)], (210, 170, 130), 10, amp=0.4)
        pen.line([(112, 490), (468, 490)], (210, 170, 130), 10, amp=0.4)
        rng = random.Random(3)
        for _ in range(26):
            pen.dot(rng.uniform(130, 450), rng.uniform(280, 700), rng.uniform(2.5, 5), (230, 236, 250))
        # tiles behind the counter
        for r in range(4):
            for c in range(9):
                x = c * 124 - (62 if r % 2 else 0)
                y = 820 + r * 70
                pen.poly(rrect(x + 4, y + 4, x + 120, y + 66, 8), (104, 84, 98) if (r + c) % 2 else (96, 78, 92),
                         outline=(70, 56, 70), w=2, amp=0.4)
        # counter
        pen.poly([(-40, 1110), (1120, 1110), (1120, 1960), (-40, 1960)], WOOD, w=6, amp=1.0)
        pen.poly([(-40, 1110), (1120, 1110), (1120, 1150), (-40, 1150)], (176, 122, 80), w=6, amp=0.8)
        for k in range(6):
            pen.line([(-20, 1220 + k * 110), (1100, 1214 + k * 110)], WOOD_D, 3, amp=1.4)
        # wall hook
        pen.ell(640, 380, 16, 16, fill=(180, 150, 110), w=4, amp=0.3)
    return make_sprite(W, H, fn, seed=2, base=img)
KITCHEN = _kitchen()

def _plain(seed=4):
    img = bg_canvas([(0, (64, 46, 62)), (0.5, (96, 68, 74)), (1, (60, 42, 48))],
                    glows=[(460, 900, 620, (255, 200, 140), 0.32)])
    def fn(pen):
        rng = random.Random(seed)
        for _ in range(40):
            pen.dot(rng.uniform(0, 1080), rng.uniform(0, 1920), rng.uniform(2, 4), (120, 92, 104))
    return make_sprite(W, H, fn, seed=seed, base=img)
PLAIN = _plain()

# ------------------------------------------------------------ sprites
def mug(pen, face='happy'):                     # canvas 520x520, body x 80-400, y 120-470, handle on the right
    pen.ell(452, 300, 70, 92, fill=None, w=26, amp=0.6, outline=OUT)
    pen.ell(452, 300, 70, 92, fill=None, w=14, amp=0.6, outline=MUG)
    pen.poly([(80, 130), (400, 130), (390, 450), (360, 476), (120, 476), (90, 450)], MUG, w=7, amp=1.0)
    pen.poly([(84, 330), (396, 330), (394, 380), (86, 380)], MUG_L, outline=None, amp=0.6)        # stripe
    pen.ell(240, 130, 160, 34, fill=COCOA, w=6, amp=0.6)
    pen.ell(220, 124, 90, 14, fill=COCOA_L, outline=None, amp=0.4)
    if face == 'happy':
        pen.dot(196, 250, 12, OUT); pen.dot(284, 250, 12, OUT)
        pen.dot(200, 246, 4, (255, 255, 255)); pen.dot(288, 246, 4, (255, 255, 255))
        pen.line([(212, 288), (240, 302), (268, 288)], OUT, 6, amp=0.3)
        pen.ell(168, 290, 18, 10, fill=(240, 130, 120), outline=None, amp=0.2)
        pen.ell(312, 290, 18, 10, fill=(240, 130, 120), outline=None, amp=0.2)
    else:                                       # singing: round open mouth
        pen.line([(184, 244), (208, 236)], OUT, 6, amp=0.2); pen.line([(272, 236), (296, 244)], OUT, 6, amp=0.2)
        pen.ell(240, 294, 22, 26, fill=OUT, outline=None, amp=0.3)
        pen.ell(240, 304, 12, 10, fill=(230, 110, 110), outline=None, amp=0.2)
MUG_S = [make_sprite(560, 520, mug, seed=s) for s in (1, 2, 3)]
MUG_SING = [make_sprite(560, 520, lambda p: mug(p, 'sing'), seed=s) for s in (1, 2, 3)]

def spoon(pen):                                 # canvas 120x460, bowl at the bottom, handle up
    pen.poly(capsule(60, 30, 60, 300, 14), STEEL, w=5, amp=0.4)
    pen.ell(60, 370, 44, 64, fill=STEEL, w=5, amp=0.5)
    pen.ell(50, 352, 14, 28, fill=(236, 240, 246), outline=None, amp=0.3)
    pen.line([(60, 60), (60, 270)], STEEL_D, 3, amp=0.2)
SPOON = [make_sprite(120, 460, spoon, seed=s) for s in (1, 2, 3)]

def note(pen, col):                             # canvas 140x200: eighth note
    pen.ell(54, 152, 36, 28, rot=-20, fill=col, w=5, amp=0.4)
    pen.line([(86, 146), (88, 26)], OUT, 8, amp=0.2)
    pen.poly([(88, 26), (124, 60), (118, 92), (90, 70)], col, w=5, amp=0.4)
NOTES = [[make_sprite(140, 200, lambda p, c=c: note(p, c), seed=s) for s in (1, 2, 3)] for c in NOTE_C]

def ladder(pen):                                # canvas 300x620, six steps rising to the right-top
    for k in range(6):
        x0 = 12 + k * 30
        y0 = 560 - k * 90
        pen.poly([(x0, y0), (x0 + 130, y0), (x0 + 130, y0 + 30), (x0, y0 + 30)], (236, 214, 176) if k % 2 else (220, 196, 160),
                 w=5, amp=0.5)
    pen.text((78, 618), 'LOW', 42, (220, 200, 180), stroke=4, stroke_fill=OUT)
    pen.text((228, 50), 'HIGH', 42, (255, 230, 170), stroke=4, stroke_fill=OUT)
LADDER = [make_sprite(300, 640, ladder, seed=s) for s in (1, 2, 3)]
LAD_X, LAD_Y, LAD_S = 890, 930, 1.0
def step_xy(k):                                 # where a note sits on step k (0 low .. 5 high), in frame coords
    cx = 12 + k * 30 + 65
    cy = 560 - k * 90 - 52
    return LAD_X + (cx - 150) * LAD_S, LAD_Y + (cy - 320) * LAD_S

def hook_pocket(pen):                           # canvas 280x300: loop strap from a wall hook + denim pocket
    pen.line([(140, 10), (110, 70)], (214, 184, 120), 6, amp=0.3)
    pen.line([(140, 10), (170, 70)], (214, 184, 120), 6, amp=0.3)
    pen.poly([(20, 70), (260, 70), (250, 230), (140, 264), (30, 230)], DENIM, w=5)
    pen.line([(24, 104), (256, 104)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 300, hook_pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_hook(img, frame, t, shock=False, bounce=0.0):
    x, y = 640, 470
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 20 + 5 * math.sin(t * 5) - bounce, 0.42)
    paste(img, POCKET[boil(frame)], x, y + 50, 0.62)

def badge(pen):                                 # canvas 560x170 ribbon label for the mug
    pen.poly([(10, 40), (60, 85), (10, 130), (80, 130), (80, 40)], (190, 60, 60), w=5, amp=0.5)
    pen.poly([(550, 40), (500, 85), (550, 130), (480, 130), (480, 40)], (190, 60, 60), w=5, amp=0.5)
    pen.poly(rrect(60, 22, 500, 148, 24), (252, 240, 214), w=6, amp=0.6)
    pen.text((280, 66), 'THE HOT CHOCOLATE', 44, OUT)
    pen.text((280, 112), 'EFFECT', 50, (190, 60, 60))
BADGE = [make_sprite(560, 170, badge, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ helpers
def steam(img, x, y, t, n=3, h=200):
    d = ImageDraw.Draw(img)
    for k in range(n):
        ph = (t * 0.5 + k / n) % 1
        a = 0.5 * math.sin(math.pi * ph)
        pts = [(x + (k - 1) * 60 + 18 * math.sin(j * 0.5 + t * 3 + k), y - ph * 120 - j * 14) for j in range(int(h / 14))]
        c = tuple(int(lerp(90, 240, a)) for _ in range(3))
        d.line(pts, fill=c, width=8, joint='curve')

def mug_scene(img, frame, t, x=470, y=880, s=1.15, sing=False):
    steam(img, x - 20, y - 190 * s, t)
    paste(img, (MUG_SING if sing else MUG_S)[boil(frame)], x, y, s)

def notes_on_ladder(img, frame, levels, pops=None):
    """levels: list of (step position float, alpha); notes hop between steps"""
    for i, (lv, al) in enumerate(levels):
        if al <= 0.02: continue
        k0 = int(math.floor(lv)); f = lv - k0
        x0, y0 = step_xy(max(0, min(5, k0)))
        x1, y1 = step_xy(max(0, min(5, k0 + 1)))
        x, y = lerp(x0, x1, f), lerp(y0, y1, f) - 60 * math.sin(math.pi * f)
        paste(img, NOTES[i % len(NOTES)][boil(frame, off=i)], x, y, 0.78, alpha=al)

# cutaway mug geometry
CX0, CX1, CY0, CY1 = 150, 760, 600, 1230
LIQ_TOP = 660
def cutaway(img, t, bubbles=1.0, rise=0.0, swirl=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([CX0 - 26, CY0 - 30, CX1 + 26, CY1 + 26], 46, fill=MUG, outline=OUT, width=7)
    d.rounded_rectangle([CX0, CY0, CX1, CY1], 34, fill=(60, 36, 26), outline=OUT, width=5)
    wob = [(x, LIQ_TOP + 8 * math.sin(x * 0.02 + t * 3) * (0.4 + swirl)) for x in range(CX0 + 4, CX1 - 3, 12)]
    d.polygon(wob + [(CX1 - 4, CY1 - 10), (CX0 + 4, CY1 - 10)], fill=COCOA)
    d.line(wob, fill=COCOA_L, width=8)
    # bubbles
    rng = random.Random(7)
    n = 90
    for i in range(n):
        if i / n > bubbles: continue
        bx = rng.uniform(CX0 + 30, CX1 - 30)
        by0 = rng.uniform(LIQ_TOP + 40, CY1 - 40)
        r = rng.uniform(6, 15)
        sp = rng.uniform(0.6, 1.4)
        by = by0 - rise * sp * (by0 - LIQ_TOP + 60)
        if swirl > 0:
            ang = t * 2.2 * swirl + i
            bx += 26 * math.cos(ang) * swirl
            by += 10 * math.sin(ang) * swirl
        bx += 4 * math.sin(t * 3 + i)
        if by < LIQ_TOP + 6:
            if by > LIQ_TOP - 40:
                sparkle(img, bx, LIQ_TOP - 6, 14 * (1 - (LIQ_TOP - by) / 46), color=(255, 236, 210))
            continue
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(176, 128, 96), outline=(238, 214, 190), width=3)
        d.ellipse([bx - r * 0.45, by - r * 0.55, bx - r * 0.05, by - r * 0.15], fill=(250, 236, 220))

def wave(img, t, x0, x1, y, head, speed_col, amp=26, wl=70, bump=0.0):
    """a sound squiggle from x0 to the head position"""
    d = ImageDraw.Draw(img)
    xh = lerp(x0, x1, head)
    pts = []
    x = x0
    while x <= xh:
        jig = bump * 18 * math.sin(x * 0.11 + t * 9) * math.sin(x * 0.037)
        pts.append((x, y + amp * math.sin((x - t * 200) / wl * 2 * math.pi) + jig))
        x += 6
    if len(pts) > 1:
        d.line(pts, fill=OUT, width=16, joint='curve')
        d.line(pts, fill=speed_col, width=9, joint='curve')
        glow(img, pts[-1][0], pts[-1][1], 40, speed_col, 0.6)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]
TAPS = [0.0, 0.6, 1.2, 1.8, 2.4, 3.0]

def tap_spoon(img, frame, tl, taps, x=190, y=1010):
    """spoon swings in and taps the mug's side at each tap time (no hand)"""
    k = max([0] + [1 for tp in taps if tl >= tp])
    last = max([tp for tp in taps if tl >= tp], default=-9)
    sw = seg(tl - last, 0, 0.12) if tl - last < 0.12 else 1 - seg(tl - last, 0.12, 0.4)
    ang = lerp(35, 10, 1 - sw) if last > -9 else 35
    paste(img, SPOON[boil(frame)], x - 40 * (1 - sw), y - 40, 0.75, rot=ang)
    if 0 <= tl - last < 0.22:
        a = 1 - (tl - last) / 0.22
        d = ImageDraw.Draw(img)
        for r in (30, 54):
            d.arc([x + 60 - r, y + 60 - r, x + 60 + r, y + 60 + r], 120, 240, fill=(255, 236, 180), width=max(1, int(6 * a)))

def s1(tl, frame, sd):        # HOOK: a spoon taps a steaming mug and notes climb the steps
    img = KITCHEN.copy()
    mug_scene(img, frame, tl, sing=any(0 <= tl - tp < 0.3 for tp in TAPS))
    paste(img, LADDER[boil(frame)], LAD_X, LAD_Y, LAD_S)
    levels = []
    for i, tp in enumerate(TAPS):
        if tl >= tp:
            u = ease_out(seg(tl, tp, tp + 0.35))
            levels.append((lerp(max(0, i - 1), i, u) if i else 0, 1.0 if i == 0 else min(1, (tl - tp) / 0.12)))
    notes_on_ladder(img, frame, levels[-3:] if len(levels) > 3 else levels)
    tap_spoon(img, frame, tl, TAPS)
    fuzz_hook(img, frame, tl, shock=tl < 1.6)
    return camera(img, lerp(1.08, 1.0, ease(seg(tl, 0, sd))), 540, 900)

def s2(tl, frame, sd):        # AIR BUBBLES: cutaway, powder pours in, spoon swirls, bubbles fill the drink
    img = PLAIN.copy()
    b = ease(seg(tl, 0.3, sd - 0.3))
    cutaway(img, tl, bubbles=b, swirl=1.0)
    # powder stream from a floating scoop
    pu = seg(tl, 0.0, sd * 0.6)
    if pu < 1:
        d = ImageDraw.Draw(img)
        d.polygon([(380, 430), (520, 440), (540, 500), (400, 500)], fill=STEEL, outline=OUT)
        for k in range(26):
            yy = 500 + ((tl * 600 + k * 23) % 170)
            d.ellipse([450 + 10 * math.sin(k) - 5, yy - 5, 450 + 10 * math.sin(k) + 5, yy + 5], fill=COCOA_L)
    a = tl * 3.4
    paste(img, SPOON[boil(frame)], 455 + 130 * math.cos(a), 690 + 30 * math.sin(a), 1.0, rot=12 * math.sin(a))
    overlay(img, 'AIR BUBBLES', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # SLOWER SOUND: a squiggle crawls through the bubbly cocoa; a fat low note on the bottom step
    img = PLAIN.copy()
    cutaway(img, tl, bubbles=1.0)
    wave(img, tl * 0.35, CX0 + 20, CX1 - 20, 960, ease(seg(tl, 0.0, sd * 0.85)) * 0.8, (150, 200, 255), amp=24, wl=90, bump=1.0)
    paste(img, LADDER[boil(frame)], LAD_X, LAD_Y, LAD_S)
    u = ease_back(seg(tl, sd * 0.55, sd * 0.55 + 0.4))
    if u > 0.02:
        x, y = step_xy(0)
        paste(img, NOTES[0][boil(frame)], x, y + 4 * math.sin(tl * 3), 0.95 * u)
    overlay(img, 'SLOWER SOUND', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # UP AN OCTAVE: bubbles rise and pop, the squiggle speeds up, notes hop to the top
    img = PLAIN.copy()
    r = ease_in(seg(tl, 0.0, sd * 0.8)) * 1.05
    cutaway(img, tl, bubbles=1.0, rise=r)
    wave(img, tl * lerp(0.4, 2.4, seg(tl, 0, sd)), CX0 + 20, CX1 - 20, 960, min(1, 0.75 + 0.4 * seg(tl, 0, 1.2)),
         (255, 211, 107), amp=lerp(24, 30, seg(tl, 0, sd)), wl=lerp(90, 45, seg(tl, 0, sd)), bump=1 - seg(tl, 0, sd * 0.7))
    paste(img, LADDER[boil(frame)], LAD_X, LAD_Y, LAD_S)
    lv = 5 * ease(seg(tl, 0.3, sd * 0.85))
    notes_on_ladder(img, frame, [(lv, 1.0)])
    if lv > 4.95:
        x, y = step_xy(5)
        for k in range(3):
            sparkle(img, x + 60 * math.cos(k * 2.1 + tl * 2), y - 50 + 30 * math.sin(k * 1.7 + tl * 3), 18)
    overlay(img, 'UP AN OCTAVE', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s5(tl, frame, sd):        # STIR = RESET, then the name: spoon stirs, notes tumble down; badge on the mug; the Fuzz bounces
    img = KITCHEN.copy()
    t6 = starts[6] - B[4]
    stirring = tl < t6 - 0.1
    mug_scene(img, frame, tl, sing=not stirring and tl < t6 + 1.2)
    paste(img, LADDER[boil(frame)], LAD_X, LAD_Y, LAD_S)
    if stirring:
        a = tl * 5
        paste(img, SPOON[boil(frame)], 470 + 90 * math.cos(a), 700 + 16 * math.sin(a), 0.85, rot=10 * math.sin(a))
        lv = 5 * (1 - ease_in(seg(tl, 0.15, t6 - 0.3)))
        notes_on_ladder(img, frame, [(lv, 1.0)])
        overlay(img, 'STIR = RESET', ease_back(seg(tl, 0.15, 0.45)))
    else:
        x, y = step_xy(0)
        paste(img, NOTES[0][boil(frame)], x, y, 0.78)
        b = ease_back(seg(tl, t6, t6 + 0.4))
        if b > 0.02:
            paste(img, BADGE[boil(frame)], 540, 290, 1.45 * b, rot=-3 + 2 * math.sin(tl * 2))
    fuzz_hook(img, frame, tl, bounce=abs(math.sin(tl * 4.4)) * 26 * seg(tl, t6 + 0.3, t6 + 0.6))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.1, 0.3, 0.5)]
    for k, tp in enumerate(TAPS):                                   # rising taps on the mug
        sfx.append((A.tick(520 * (2 ** (k / 6)), 0.12, 0.6), tp, 0.38, 0.2))
    sfx += [(A.whoosh(0.5), B[1] + 0.05, 0.3, 0), (A.slurp(), B[1] + 0.4, 0.3, 0), (A.sparkles(9, 1.2, 1800), B[1] + 0.6, 0.2, 0)]
    sfx += [(A.tick(260, 0.25, 0.5), B[2] + 0.4, 0.4, 0), (A.tick(250, 0.25, 0.5), B[2] + 1.6, 0.35, 0.3)]
    for k in range(6):
        sfx.append((A.pop(), B[3] + 0.4 + k * 0.42, 0.22, -0.5 + k * 0.2))
    for k in range(6):
        sfx.append((A.tick(520 * (2 ** (k / 5)), 0.1, 0.5), B[3] + 0.5 + k * 0.5, 0.3, 0.4))
    sfx += [(A.chime(1046.5), B[4] - 0.3, 0.25, 0.4)]
    sfx += [(A.whoosh(0.6, False), B[4] + 0.05, 0.3, 0)]
    for k in range(5):
        sfx.append((A.tick(1040 / (2 ** (k / 5)), 0.08, 0.5), B[4] + 0.2 + k * 0.2, 0.25, 0.3))
    t6 = starts[6]
    sfx += [(A.pop(), t6 + 0.1, 0.4, 0), (A.chime(1318.5), t6 + 0.2, 0.25, 0), (A.sparkles(), t6 + 0.5, 0.25, 0.3)]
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
