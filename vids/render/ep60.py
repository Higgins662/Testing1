"""Ep 60 Clear Snow (standard) · 12 Days of Weird Christmas, Day 4: each snowflake is ice, which is clear; snow looks
white because its many tiny edges and faces scatter sunlight in every direction, and all the colors mixed look white.
Sources: Popular Science, "Snow isn't actually white" (Jan 22, 2026; Mark Serreze, NSIDC); Live Science, "Why is snow
white?" (Kenneth Libbrecht)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep60'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["ISN'T", 'WHITE.'], 1: ['CLEAR.'], 2: ['ICE,', 'SEE-THROUGH,'],
                                                    3: ['TINY', 'EDGES'], 4: ['EVERY', 'DIRECTION.'], 5: ['EVERY', 'COLOR', 'WHITE.'],
                                                    6: ['SEE-THROUGH', 'ICE.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = "SNOW ISN'T WHITE"
SERIES = ('12 Days of Weird Christmas', 4, 12)

SNOW = (240, 244, 252)
SNOW_S = (198, 210, 236)
ICE = (190, 226, 250)
ICE_D = (110, 160, 210)
LAMP = (255, 214, 130)
DENIM = (78, 110, 160)
HOUSE = (70, 60, 90)
RAINBOW = [(236, 70, 70), (246, 150, 60), (250, 220, 80), (100, 200, 100), (80, 140, 236), (150, 90, 210)]

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
GY = 1080
def _street():
    img = bg_canvas([(0, (20, 24, 60)), (0.45, (50, 50, 100)), (0.56, (90, 80, 130)), (1, (60, 66, 110))],
                    glows=[(800, 640, 260, LAMP, 0.45)])
    def fn(pen):
        rng = random.Random(3)
        for _ in range(50):
            pen.dot(rng.uniform(0, 1080), rng.uniform(60, 600), rng.uniform(1.5, 3.5), (236, 232, 250))
        for k, (x, w, h) in enumerate([(-20, 260, 300), (230, 220, 380), (440, 280, 320), (700, 240, 420)]):
            pen.poly([(x, GY), (x, GY - h), (x + w / 2, GY - h - 120), (x + w, GY - h), (x + w, GY)], HOUSE, w=5, amp=1)
            pen.poly([(x - 14, GY - h + 4), (x + w / 2, GY - h - 132), (x + w + 14, GY - h + 4), (x + w / 2, GY - h - 100)], SNOW, w=4, amp=1)
            for j in range(2):
                wx, wy = x + 50 + j * (w - 120), GY - h + 80
                pen.poly(rrect(wx, wy, wx + 60, wy + 80, 6), LAMP, w=4, amp=0.4)
        pen.poly([(-20, GY), (1100, GY - 10), (1100, 1960), (-20, 1960)], SNOW, w=6, amp=1.2)
        for k in range(8):
            pen.line([(rng.uniform(0, 900), GY + 80 + k * 100), (rng.uniform(200, 1080), GY + 90 + k * 100)], SNOW_S, 4, amp=2)
        pen.poly([(880, GY + 20), (900, GY + 20), (896, 600), (884, 600)], (40, 40, 50), w=4, amp=0.4)          # lamp post
        pen.poly([(850, 600), (930, 600), (912, 540), (868, 540)], (40, 40, 50), w=4, amp=0.4)
        pen.ell(890, 620, 34, 30, fill=LAMP, w=4, amp=0.4)
    return make_sprite(W, H, fn, seed=2, base=img)
STREET = _street()

def _hill():
    img = bg_canvas([(0, (120, 180, 236)), (0.5, (200, 226, 246)), (1, (236, 240, 250))],
                    glows=[(800, 360, 300, (255, 250, 220), 0.6)])
    def fn(pen):
        pen.ell(800, 360, 80, 80, fill=(255, 240, 170), w=5, amp=0.4)
        pen.poly([(-40, 900), (300, 720), (620, 820), (900, 700), (1120, 760), (1120, 1960), (-40, 1960)], SNOW, w=6, amp=1.6)
        pen.poly([(-40, 1100), (400, 980), (800, 1060), (1120, 1000), (1120, 1960), (-40, 1960)], (246, 248, 254), w=6, amp=1.6)
        for x in (160, 260, 900):
            pen.poly([(x - 60, 960), (x, 760), (x + 60, 960)], (60, 110, 80), w=5, amp=0.6)
            pen.poly([(x - 40, 880), (x, 770), (x + 40, 880)], SNOW, w=3, amp=0.5)
    return make_sprite(W, H, fn, seed=3, base=img)
HILL = _hill()

def _dark():
    return downsample(bg_canvas([(0, (16, 18, 40)), (1, (36, 30, 70))], glows=[(540, 860, 500, (90, 90, 170), 0.4)]), W, H)
DARK = _dark()

# ------------------------------------------------------------ sprites
def flake(pen, mode='white'):
    """six-armed snowflake, canvas 600x600, centre (300, 300)"""
    col = SNOW if mode == 'white' else ICE
    edge = OUT if mode == 'white' else ICE_D
    wmain = 26 if mode == 'white' else 18
    for k in range(6):
        a = k * math.pi / 3 - math.pi / 2
        ex, ey = 300 + 250 * math.cos(a), 300 + 250 * math.sin(a)
        pen.line([(300, 300), (ex, ey)], edge, wmain + 8, amp=0.4)
        for j, (f, L) in enumerate([(0.45, 80), (0.72, 56)]):
            bx, by = 300 + 250 * f * math.cos(a), 300 + 250 * f * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 3
                pen.line([(bx, by), (bx + L * math.cos(b), by + L * math.sin(b))], edge, wmain, amp=0.3)
    for k in range(6):
        a = k * math.pi / 3 - math.pi / 2
        ex, ey = 300 + 250 * math.cos(a), 300 + 250 * math.sin(a)
        pen.line([(300, 300), (ex, ey)], col, wmain, amp=0.4)
        for j, (f, L) in enumerate([(0.45, 80), (0.72, 56)]):
            bx, by = 300 + 250 * f * math.cos(a), 300 + 250 * f * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 3
                pen.line([(bx, by), (bx + L * math.cos(b), by + L * math.sin(b))], col, wmain - 8, amp=0.3)
    hexp = [(300 + 70 * math.cos(k * math.pi / 3), 300 + 70 * math.sin(k * math.pi / 3)) for k in range(6)]
    pen.poly(hexp, col, outline=edge, w=6, amp=0.4)
    if mode == 'clear':
        pen.line([(270, 260), (320, 240)], (255, 255, 255), 6, amp=0.2)
        pen.line([(300, 120), (310, 90)], (255, 255, 255), 5, amp=0.2)
FLAKE_W = [make_sprite(600, 600, lambda p: flake(p, 'white'), seed=s) for s in (1, 2, 3)]
FLAKE_C = [make_sprite(600, 600, lambda p: flake(p, 'clear'), seed=s) for s in (1, 2, 3)]
EDGE_PTS = []                                         # branch tips/joints used for the "tiny edges" beat (canvas coords)
for k in range(6):
    a = k * math.pi / 3 - math.pi / 2
    EDGE_PTS.append((300 + 250 * math.cos(a), 300 + 250 * math.sin(a)))
    for f, L in [(0.45, 80), (0.72, 56)]:
        bx, by = 300 + 250 * f * math.cos(a), 300 + 250 * f * math.sin(a)
        for s in (-1, 1):
            b = a + s * math.pi / 3
            EDGE_PTS.append((bx + L * math.cos(b), by + L * math.sin(b)))
random.Random(4).shuffle(EDGE_PTS)

def stocking(pen):                                    # denim stocking pocket hanging from a hook, canvas 260x300
    pen.line([(130, 10), (130, 50)], (90, 90, 100), 5, amp=0.2)
    pen.poly([(50, 50), (210, 50), (200, 200), (130, 240), (60, 200)], DENIM, w=5)
    pen.poly([(44, 40), (216, 40), (216, 80), (44, 80)], SNOW, w=5, amp=0.5)                 # fluffy cuff
STOCK = [make_sprite(260, 300, stocking, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def tag(pen):
    pen.poly(rrect(20, 20, 240, 130, 16), (252, 240, 214), w=6, amp=0.6)
    pen.text((130, 76), 'ICE', 70, ICE_D, stroke=4, stroke_fill=OUT)
TAG = [make_sprite(260, 150, tag, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ helpers
def snowfall(img, t, n=70, seed=5, col=(250, 250, 255)):
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    for i in range(n):
        x0, sp, r = rng.uniform(0, 1080), rng.uniform(50, 120), rng.uniform(3, 8)
        y = (rng.uniform(0, 1920) + t * sp) % 1920
        x = x0 + 20 * math.sin(t * 1.2 + i)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def fuzz_lamp(img, frame, t, x=890, y=700, shock=False, bounce=0.0):
    paste(img, STOCK[boil(frame)], x, y + 90, 0.8)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y + 30 + 4 * math.sin(t * 5) - bounce, 0.4)
    d = ImageDraw.Draw(img)
    s = 0.8; px, py = x, y + 90 - 150 * s + 80 * s
    d.polygon([(px - 64, py + 6), (px + 64, py + 6), (px + 56, py + 120), (px, py + 152), (px - 56, py + 120)], fill=DENIM, outline=OUT)
    d.rectangle([px - 69, py - 10, px + 69, py + 18], fill=SNOW, outline=OUT, width=3)

def glass_pane(img, cx, cy, w, h, u=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 18, fill=(200, 230, 250, int(70 * u)),
                        outline=OUT + (int(255 * u),), width=6)
    for k in range(2):
        d.line([(cx - w / 2 + 40 + k * 50, cy + h / 2 - 60), (cx - w / 2 + 160 + k * 50, cy - h / 2 + 60)],
               fill=(255, 255, 255, int(200 * u)), width=10 - k * 4)
    img.alpha_composite(lay)

def arrow(d, x0, y0, x1, y1, col, w=10):
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 22 * math.cos(a), y1 + 22 * math.sin(a)), (x1 + 16 * math.cos(a + 2.2), y1 + 16 * math.sin(a + 2.2)),
               (x1 + 16 * math.cos(a - 2.2), y1 + 16 * math.sin(a - 2.2))], fill=col)

# ------------------------------------------------------------ scenes
B = [0, max(3.0, starts[2] - 0.12), starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]
FX, FY = 520, 820                                      # where the hero flake sits

def s1(tl, frame, sd):        # HOOK: night street, a giant flake spins in and turns glassy; lamp glows through
    img = STREET.copy()
    snowfall(img, tl)
    fuzz_lamp(img, frame, tl, shock=tl < 1.6)
    t1 = starts[1] - 0.1
    u = ease(seg(tl, t1 - 0.2, t1 + 0.5))              # white -> clear on "It's clear."
    s = lerp(0.85, 1.25, ease_out(seg(tl, 0, 1.4)))
    rot = tl * 25
    if u < 1:
        paste(img, FLAKE_W[boil(frame)], FX, FY, s, rot=rot, alpha=1 - u)
    if u > 0:
        glow(img, FX, FY, 260, LAMP, 0.35 * u)
        paste(img, FLAKE_C[boil(frame)], FX, FY, s, rot=rot, alpha=0.75 * u)
        for k in range(3):
            sparkle(img, FX - 120 + k * 120, FY - 160 + 40 * k, 26 * math.sin(math.pi * seg(tl, t1 + k * 0.15, t1 + 0.7 + k * 0.15)))
    return img

def s2(tl, frame, sd):        # CLEAR ICE: the flake beside a pane of glass, both see-through; ICE tag pops on
    img = STREET.copy()
    snowfall(img, tl + 3, n=40)
    glass_pane(img, 790, 820, 360, 500)
    paste(img, FLAKE_C[boil(frame)], 330, 820 + 10 * math.sin(tl * 2), 0.82, rot=tl * 15, alpha=0.8)
    paste(img, TAG[boil(frame)], 330, 1080, 0.9 * ease_back(seg(tl, 0.6, 0.9)), rot=4 * math.sin(tl * 3))
    overlay(img, 'CLEAR ICE', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s3(tl, frame, sd):        # TINY EDGES: zoom in; edges light up one by one
    img = DARK.copy()
    z = lerp(1.1, 1.5, ease(seg(tl, 0, sd)))
    paste(img, FLAKE_C[boil(frame)], FX, FY, z, rot=8, alpha=0.9)
    d = ImageDraw.Draw(img)
    n = len(EDGE_PTS)
    a = math.radians(-8)
    for i, (px, py) in enumerate(EDGE_PTS):
        u = seg(tl, 0.3 + i * (sd - 0.8) / n, 0.5 + i * (sd - 0.8) / n)
        if u <= 0: continue
        x, y = (px - 300) * z, (py - 300) * z
        x, y = FX + x * math.cos(a) - y * math.sin(a), FY + x * math.sin(a) + y * math.cos(a)
        r = 18 * ease_back(u)
        d.ellipse([x - r, y - r, x + r, y + r], outline=HL, width=5)
    overlay(img, 'TINY EDGES', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # BOUNCE!: a rainbow-striped sunbeam hits the flake and splinters into colored arrows
    img = DARK.copy()
    paste(img, FLAKE_C[boil(frame)], FX, FY, 1.1, rot=8 + tl * 6, alpha=0.9)
    d = ImageDraw.Draw(img)
    u = ease(seg(tl, 0.0, 0.6))
    sx, sy = -60, 360
    ex, ey = lerp(sx, FX, u), lerp(sy, FY, u)
    for k, c in enumerate(RAINBOW):
        off = (k - 2.5) * 12
        d.line([(sx, sy + off), (ex, ey + off * 0.3)], fill=c, width=13)
    if tl > 0.6:
        rng = random.Random(8)
        for i in range(30):
            ang = rng.uniform(0, 2 * math.pi)
            c = RAINBOW[i % 6]
            v = seg(tl, 0.6 + rng.uniform(0, 0.8), 2.4 + rng.uniform(0, 0.8))
            if v <= 0: continue
            r0, r1 = 120 + 380 * v, 200 + 380 * v
            arrow(d, FX + r0 * math.cos(ang), FY + r0 * math.sin(ang), FX + r1 * math.cos(ang), FY + r1 * math.sin(ang), c)
    overlay(img, 'BOUNCE!', ease_back(seg(tl, 0.65, 0.95)))
    return shake(img, 5 if 0.6 < tl < 0.75 else 0, frame)

def s5(tl, frame, sd):        # ALL COLORS = WHITE, then the payoff on a sparkling snowy hill; the Fuzz bounces
    t6 = starts[6] - B[4]
    if tl < t6 - 0.15:
        img = DARK.copy()
        paste(img, FLAKE_C[boil(frame)], FX, FY, 1.1, rot=10 + tl * 6, alpha=0.6)
        d = ImageDraw.Draw(img)
        v = ease(seg(tl, 0.1, t6 - 0.6))
        for i in range(36):
            ang = i * 2 * math.pi / 36 + v * 3
            r = lerp(520, 30, v)
            x, y = FX + r * math.cos(ang), FY + r * math.sin(ang)
            rr = 16
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=RAINBOW[i % 6])
        glow(img, FX, FY, 360, (255, 255, 255), 0.9 * seg(tl, t6 - 1.2, t6 - 0.3))
        overlay(img, 'ALL COLORS = WHITE', ease_back(seg(tl, 0.15, 0.45)), size=90)
        flash = seg(tl, t6 - 0.45, t6 - 0.15)
        if flash > 0:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * flash))))
        return img
    img = HILL.copy()
    rng = random.Random(11)
    for i in range(26):
        x, y = rng.uniform(40, 1040), rng.uniform(760, 1200)
        sparkle(img, x, y, 22 * abs(math.sin(tl * 3 + i)), color=(255, 255, 255))
    snowfall(img, tl, n=40, col=(255, 255, 255))
    w = seg(tl, t6 - 0.15, t6 + 0.25)
    if w < 1:
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - w)))))
    paste(img, FLAKE_C[boil(frame)], 540, 560, 0.5, rot=tl * 20, alpha=0.8)
    fuzz_lamp(img, frame, tl, x=860, y=840, bounce=abs(math.sin(tl * 4.4)) * 24 * seg(tl, t6 + 0.6, t6 + 0.9))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES)

def audio_plan():
    import pf_audio as A
    sfx = [(A.sparkles(9, 1.2, 2400), 0.1, 0.3, 0), (A.rustle(0.5), 0.3, 0.3, 0.5), (A.chime(1318.5), starts[1], 0.3, 0)]
    sfx += [(A.chime(1046.5), B[1] + 0.3, 0.3, 0.3), (A.tick(), B[1] + 0.8, 0.35, -0.3)]
    n = len(EDGE_PTS)
    sd3 = B[3] - B[2]
    for i in range(0, n, 3):
        sfx.append((A.tick(1500 + 30 * i, 0.05, 0.4), B[2] + 0.3 + i * (sd3 - 0.8) / n, 0.25, -0.5 + i / n))
    sfx += [(A.whoosh(0.6), B[3] + 0.05, 0.35, -0.4)] + [(A.pop(), B[3] + 0.65 + k * 0.12, 0.25, -0.6 + 0.2 * k) for k in range(7)]
    t6 = starts[6]
    sfx += [(A.whoosh(1.0, False), B[4] + 0.2, 0.3, 0), (A.sparkles(), t6 - 0.4, 0.35, 0), (A.chime(1568), t6 - 0.2, 0.3, 0)]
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
