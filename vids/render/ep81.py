"""Ep 81 Crab Conga (daily run Dec 26, 2026, for Dec 31): hermit crabs line up by size to swap shells, template v2 standard.
Hermit crabs live in the abandoned shells of snails and move through a series of shells as they grow (Tufts Journal,
May 26, 2010, on Rotjan & Lewis, Behavioral Ecology 2010: purple-clawed hermit crabs, Belize). When a too-big shell turns
up, "waiters" hang around it; in a synchronous vacancy chain they "arrange themselves into a line of decreasing size,
starting with the largest crab holding onto the empty shell", a process that "can take hours". Then they swap one after
another, "within seconds" (Scientific American, Pagurus longicarpus on Long Island). Discover (Mar 9, 2015): "a conga
line ordered from largest to smallest crab"; swapping "continues down the line until everyone has upgraded".
Guardrails: some species, and the lined-up chain is the special case; no crab count said or shown as a number;
no fighting or pulling; the smallest old shell is simply left over."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont
from pf import *

NAME = 'ep81'
STYLE = 'synth'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, tail=0.42 if LOOP else 2.5)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['HERMIT', 'CRABS', 'LINE.', 'BIGGEST', 'SMALLEST.', 'WHAT?'],
                                                    1: ['CAN\'T', 'GROW', 'BORROW', 'SNAIL', 'OUTGROW'],
                                                    2: ['BIG,', 'EMPTY', 'BIG', 'DEAL.'],
                                                    3: ['BUT', 'TOO', 'SMALL.', 'WAITS.', 'HOURS.'],
                                                    4: ['MORE', 'CRABS', 'BIGGEST', 'SMALLEST.'],
                                                    5: ['RIGHT', 'SIZE', 'EVERYONE', 'SWAPS,', 'SECONDS.'],
                                                    6: ['EACH', 'GRABS', 'AHEAD'],
                                                    7: ['ONE', 'NEW', 'SHELL,', 'WHOLE', 'LINE', 'MOVES', 'UP']})
def split_chunk(chunks, i, head, frac):  # long lines: two short captions, so they never cover the art
    c = chunks[i]; tail = c['text'][len(head):].strip(); at = c['vd'] * frac
    a = dict(c, text=head, t1=c['vs'] + at - 0.04, vd=at - 0.1)
    b = dict(c, text=tail, t0=c['vs'] + at - 0.04, vs=c['vs'] + at, vd=c['vd'] - at)
    return chunks[:i] + [a, b] + chunks[i + 1:]
CHUNKS = split_chunk(CHUNKS, 5, 'Then a crab the right size moves in.', .44)
CHUNKS = split_chunk(CHUNKS, 3, 'But the crab that finds it is often too small.', .56)
CHUNKS = split_chunk(CHUNKS, 1, "Hermit crabs can't grow their own shells.", .5)
CHUNKS = split_chunk(CHUNKS, 0, 'These hermit crabs are waiting in line.', .55)
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'WAITING IN LINE?!'
CORNER_FUZZ = 'shock'
SERIES = None

CRAB = (236, 112, 70)
CRAB_D = (196, 78, 52)
CLAW = (142, 86, 170)        # purple claw
CLAW_L = (178, 128, 204)
SOFT = (246, 176, 168)       # soft abdomen
EYE = (252, 250, 244)
SAND = (242, 218, 166)
SAND_D = (222, 192, 138)
SAND_W = (232, 206, 156)
SEA = (64, 170, 200)
SEA_L = (120, 208, 222)
SHELLS = [((250, 236, 206), (196, 140, 92)), ((238, 206, 176), (172, 108, 84)), ((226, 222, 214), (132, 128, 136)),
          ((246, 214, 200), (204, 128, 130)), ((236, 222, 160), (170, 136, 70)), ((214, 230, 236), (110, 140, 160))]
GROUND = 1080

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(2, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

# ------------------------------------------------------------ the shell (canvas 400x340, aperture at (318, 236), bottom y 330)
def shell_fn(pen, col, line):
    pen.silhouette([ellpts(214, 214, 150, 112, rot=-8), ellpts(112, 150, 82, 64, rot=-24), ellpts(52, 104, 42, 34, rot=-30),
                    ellpts(22, 78, 18, 15)], col, w=6, amp=0.9)
    for (cx, cy, rx, ry, rot) in ((214, 214, 118, 84, -8), (112, 150, 60, 46, -24), (52, 104, 28, 22, -30)):  # whorl lines
        pts = ellpts(cx, cy, rx, ry, rot=rot, a0=150, a1=330)
        pen.line(pts, line, 6, amp=0.5)
    for k in range(5):                                                                                       # growth stripes
        a = math.radians(200 + k * 26)
        pen.line([(214 + 70 * math.cos(a), 214 + 52 * math.sin(a)), (214 + 140 * math.cos(a), 214 + 104 * math.sin(a))], line, 5, amp=0.6)
    pen.ell(316, 236, 56, 74, rot=-8, fill=(92, 60, 58), w=6, amp=0.5)                                       # aperture
    pen.ell(306, 228, 36, 52, rot=-8, fill=(62, 38, 40), outline=None, amp=0.3)
    pen.ell(160, 150, 34, 14, rot=-24, fill=(255, 255, 255), outline=None, amp=0.4)                         # shine
SHELL = [[make_sprite(400, 340, lambda p, c=c: shell_fn(p, c[0], c[1]), seed=s) for s in (1, 2, 3)] for c in SHELLS]

# ------------------------------------------------------------ the crab (canvas 360x260; body enters the shell at (160, 150))
def crab_fn(pen, pose, naked=False):
    if naked:                                                                                                # soft curly abdomen
        pen.silhouette([ellpts(96, 150, 78, 50, rot=12), ellpts(40, 176, 34, 30)], SOFT, w=5, amp=0.8)
        pen.line(ellpts(52, 172, 20, 16, a0=0, a1=300), (214, 130, 128), 5, amp=0.3)
        for k in range(3):
            pen.line([(80 + k * 26, 112 + k * 4), (88 + k * 26, 190 - k * 4)], (226, 150, 146), 4, amp=0.4)
    for k in range(3):                                                                                       # walking legs
        x0 = 196 + k * 22
        pen.line([(x0, 168), (x0 + 30 + k * 8, 196), (x0 + 20 + k * 12, 250)], CRAB_D, 15, amp=0.4)
        pen.line([(x0, 168), (x0 + 30 + k * 8, 196), (x0 + 20 + k * 12, 250)], CRAB, 9, amp=0.4)
    pen.ell(206, 142, 58, 46, rot=-6, fill=CRAB, w=5, amp=0.6)                                               # head
    pen.ell(196, 128, 22, 10, rot=-10, fill=(252, 160, 120), outline=None, amp=0.3)
    pen.line([(236, 108), (300, 30)], OUT, 4, amp=0.4); pen.line([(244, 112), (330, 56)], OUT, 4, amp=0.4)   # antennae
    big = pose == 'shock'
    for ex, ey in ((224, 62), (262, 72)):                                                                    # eye stalks
        pen.line([(ex - 8, 118), (ex, ey + 14)], CRAB_D, 12, amp=0.3)
        if pose == 'happy':
            pen.ell(ex, ey, 17, 17, fill=EYE, w=4, amp=0.3)
            pen.line([(ex - 9, ey + 2), (ex, ey - 7), (ex + 9, ey + 2)], OUT, 5, amp=0.2)
        else:
            r = 20 if big else 16
            pen.ell(ex, ey, r, r, fill=EYE, w=4, amp=0.3)
            pen.dot(ex + 4, ey + 2, 9 if big else 8, OUT); pen.dot(ex + 6, ey - 1, 3, EYE)
    pen.silhouette([capsule(232, 176, 262, 214, 14)], CRAB, w=4, amp=0.4)                                    # small claw
    pen.ell(276, 206, 22, 16, fill=CRAB, w=4, amp=0.3)
    pen.silhouette([capsule(220, 160, 266, 186, 18)], CLAW, w=5, amp=0.4)                                    # big purple claw
    pen.silhouette([ellpts(300, 178, 50, 34, rot=-10), ellpts(336, 160, 22, 14, rot=-30)], CLAW, w=5, amp=0.5)
    pen.ell(292, 168, 22, 9, rot=-10, fill=CLAW_L, outline=None, amp=0.3)
    pen.line([(318, 186), (344, 178)], OUT, 4, amp=0.2)
    if pose == 'shock':
        pen.ell(250, 150, 10, 12, fill=(70, 30, 30), w=3, amp=0.2)
    elif pose == 'happy':
        pen.line([(238, 148), (250, 158), (262, 148)], OUT, 4, amp=0.2)
CRABS = {p: [make_sprite(360, 260, lambda pen, p=p: crab_fn(pen, p), seed=s) for s in (1, 2, 3)] for p in ('look', 'shock', 'happy')}
NAKED = [make_sprite(360, 260, lambda pen: crab_fn(pen, 'shock', naked=True), seed=s) for s in (1, 2, 3)]

def put_shell(img, frame, k, x, ground, ss, rot=0.0, off=0):
    """a shell sitting on the ground at x; returns where its aperture is"""
    cy = ground - 160 * ss
    paste(img, SHELL[k % len(SHELL)][boil(frame, off=off)], x, cy, ss, rot=rot)
    return x + 116 * ss, cy + 66 * ss

def put_crab(img, frame, ax, ay, cs, pose='look', bob=0.0, off=0, rot=0.0):
    paste(img, CRABS[pose][boil(frame, off=off)], ax + 20 * cs, ay - 20 * cs - bob, cs, rot=rot)

def hermit(img, frame, k, x, ground, ss, cs=None, pose='look', bob=0.0, off=0, rot=0.0):
    ax, ay = put_shell(img, frame, k, x, ground, ss, rot=rot, off=off)
    put_crab(img, frame, ax, ay, cs if cs else ss * 0.9, pose, bob, off)

def put_naked(img, frame, x, y, cs, rot=0.0, off=0, flip=False):
    paste(img, NAKED[boil(frame, off=off)], x, y, cs, rot=rot, flip=flip)

# ------------------------------------------------------------ the beach
def _beach():
    img = bg_canvas([(0, (120, 190, 236)), (0.24, (196, 228, 246)), (0.30, (230, 240, 240)), (0.305, SEA), (0.40, SEA_L),
                     (0.41, SAND_W), (1, SAND_D)], glows=[(930, 460, 300, (255, 244, 210), 0.5)])
    def fn(pen):
        rng = random.Random(7)
        pen.poly([(-40, 586), (1120, 586), (1120, 790), (-40, 790)], SEA, w=5, amp=1.0)
        pen.poly([(-40, 780), (1120, 770), (1120, 1960), (-40, 1960)], SAND, w=6, amp=1.2)
        for _ in range(160):                                                                                     # sand speckles
            x, y = rng.uniform(-10, 1090), rng.uniform(820, 1900)
            r = rng.uniform(2, 5)
            pen.ell(x, y, r, r, fill=rng.choice([SAND_D, (250, 230, 186)]), outline=None, amp=0.2)
        for x0 in (60, 940):                                                                                      # a little seaweed
            pen.line([(x0, 1120), (x0 + 20, 1060), (x0 - 10, 1010)], (96, 150, 90), 10, amp=1)
            pen.line([(x0 + 10, 1120), (x0 + 50, 1070)], (96, 150, 90), 10, amp=1)
        pen.poly([(-40, 1110), (1120, 1100), (1120, 1130), (-40, 1140)], SAND_D, outline=None, amp=1.5)          # ground shadow band
    return make_sprite(W, H, fn, seed=2, base=img)
BEACH = _beach()

def sun(img, x=930, y=450, r=66):
    ImageDraw.Draw(img).ellipse([x - r, y - r, x + r, y + r], fill=(255, 236, 160), outline=OUT, width=5)

def draw_items(img, frame, items):
    """items: dicts with k (shell style), x, ss, cs (crab scale or None), pose, bob, off, rot, g (ground).
    Shells first, biggest first, then every crab on top, so a crab can sit in front of the next shell up the line."""
    aps = []
    for it in sorted(items, key=lambda i: -i['ss']):
        ap = put_shell(img, frame, it['k'], it['x'], it.get('g', GROUND), it['ss'], rot=it.get('rot', 0.0), off=it.get('off', 0))
        if it.get('cs'): aps.append((ap, it))
    for ap, it in sorted(aps, key=lambda a: a[1]['ss']):
        put_crab(img, frame, ap[0], ap[1], it['cs'], it.get('pose', 'look'), it.get('bob', 0.0), it.get('off', 0))

def foam(img, tl, y=770):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    u = 0.5 + 0.5 * math.sin(tl * 1.6)
    yy = y + 26 * u
    pts = [(x, yy + 10 * math.sin(x / 50 + tl * 3)) for x in range(-20, 1110, 24)]
    d.polygon(pts + [(1100, y - 30), (-20, y - 30)], fill=(150, 220, 232, 140))
    d.line(pts, fill=(255, 255, 255, 235), width=12)
    img.alpha_composite(lay)

# the line: slot 0 is the big new shell, then the line from biggest to smallest (facing right, toward the new shell)
SX = [800, 627, 486, 375, 290]
SS = [0.85, 0.66, 0.54, 0.44, 0.36]
SK = [0, 1, 2, 3, 4]
def line_scene(img, frame, tl, occ, hops=(), poses=None, shuffle=1.0):
    """occ[k] = crab j in slot k (or None); hops = [(j, from_slot, to_slot, u)] crabs in mid-air"""
    items = []
    for k in range(5):
        j = occ[k]
        wig = shuffle * 6 * math.sin(tl * 7 + k * 1.3)
        if j is None:
            items.append(dict(k=SK[k], x=SX[k], ss=SS[k], cs=None, off=k))
        else:
            items.append(dict(k=SK[k], x=SX[k] + wig, ss=SS[k], cs=SS[j] * 0.95, pose=(poses or {}).get(j, 'look'),
                              bob=abs(wig) * 0.6, off=k))
    draw_items(img, frame, items)
    for (j, a, b, u) in hops:
        x = lerp(SX[a] + 60 * SS[a], SX[b] + 60 * SS[b], ease(u))
        y = lerp(GROUND - 120 * SS[a], GROUND - 120 * SS[b], ease(u)) - 180 * math.sin(math.pi * u)
        put_naked(img, frame, x, y, SS[j] * 0.9, rot=-30 * math.sin(math.pi * u), off=j)
        speed_lines(img, x - 90, y, 1) if 0.1 < u < 0.8 else None

def speed_lines(img, x, y, s):
    d = ImageDraw.Draw(img)
    for k in range(3):
        d.line([(x - 60 * s, y - 30 + k * 30), (x - 130 * s, y - 30 + k * 30)], fill=(255, 255, 255), width=8)

# ------------------------------------------------------------ scenes
B = [0] + [starts[i] - 0.12 for i in range(1, 8)] + [DUR]

def s1(tl, frame, sd):        # FRAME ONE (payoff): the line waits, biggest to smallest, beside the big empty shell
    img = BEACH.copy(); sun(img); foam(img, tl)
    line_scene(img, frame, tl, [None, 1, 2, 3, 4], poses={1: 'look', 4: 'shock'}, shuffle=1.0)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(1, 5):                                     # sand puffs under the shuffling feet
        u = frac(tl * 1.6 + k * 0.27)
        x, y, q = SX[k] + 130 * SS[k] + 40 * u, GROUND + 4 - 26 * u, 8 + 14 * u
        d.ellipse([x - q, y - q * 0.7, x + q, y + q * 0.7], fill=(255, 246, 220, int(200 * (1 - u))))
    img.alpha_composite(lay)
    if tl > 3.0:
        overlay(img, 'FOR WHAT?', ease_back(seg(tl, 3.0, 3.3)))
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0.2, sd))), 560, 900)

def s2(tl, frame, sd):        # BORROWED SHELLS, then TOO TIGHT!
    img = BEACH.copy(); sun(img); foam(img, tl)
    half = sd * 0.5
    if tl < half * 0.95:
        p = ease(seg(tl, 0.35, half * 0.9))
        shiver = 4 * math.sin(tl * 40) * (1 - p)
        put_shell(img, frame, 1, 640, GROUND, 1.0)
        put_naked(img, frame, lerp(320, 560, p) + shiver, GROUND - 120, 0.95, rot=lerp(0, 12, p))
        if p > 0.95:
            sparkle(img, 700, 860, 40)
        tag(img, 330, 640, 'HERMIT CRAB', col=HL, s=ease_back(seg(tl, 0.15, 0.45)) * (1 - seg(tl, half * 0.8, half * 0.95)))
        overlay(img, 'BORROWED SHELLS', ease_back(seg(tl, 0.05, 0.35)), size=96)
    else:
        u = tl - half
        g = min(3, int(seg(u, 0.1, half - 0.3) * 3.99))        # grows in three quick steps
        pop_ = 1 + 0.08 * math.sin(math.pi * frac(seg(u, 0.1, half - 0.3) * 3.99)) if g < 3 else 1
        cs = (0.9 + 0.22 * g) * pop_
        put_shell(img, frame, 1, 500, GROUND, 1.0, rot=2 * math.sin(u * 20) * (g > 1))
        put_crab(img, frame, 500 + 116, GROUND - 160 + 66, cs, 'shock' if g >= 2 else 'look')
        if g >= 2:
            tag(img, 820, 640, 'SNUG!', col=HL, s=ease_back(seg(u, 0.9, 1.2)))
        overlay(img, 'TOO TIGHT!', ease_back(seg(u, 0.05, 0.35)))
    return img

def s3(tl, frame, sd):        # BIG DEAL: a big empty shell rolls in on a wave and lands with sparkles
    img = BEACH.copy(); sun(img); foam(img, tl * 1.6, y=lerp(860, 770, ease(seg(tl, 0.2, 1.2))))
    p = ease_out(seg(tl, 0.0, 1.1))
    x = lerp(-200, 540, p)
    bounce = abs(math.sin(math.pi * seg(tl, 0.0, 1.1) * 2)) * 60 * (1 - p)
    put_shell(img, frame, 0, x, GROUND - bounce, 1.3, rot=lerp(-540, 0, p))
    if tl > 1.0:
        for j in range(5):
            sparkle(img, 380 + j * 80, 700 + 30 * math.sin(j * 2), 34 * math.sin(math.pi * seg(tl, 1.0 + j * 0.06, 1.8 + j * 0.06)))
    overlay(img, 'BIG DEAL', ease_back(seg(tl, 0.05, 0.35)))
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0.8, sd))), 540, 880)

def s4(tl, frame, sd):        # the but: TOO BIG! the small crab rattles around inside, climbs out, and waits for hours
    img = BEACH.copy()
    d = ImageDraw.Draw(img)
    sp = seg(tl, 2.5, sd)                                      # the sun slides across the sky
    globals()['sun'](img, lerp(930, 150, sp), 470 - 110 * math.sin(math.pi * sp))
    foam(img, tl)
    inside = 0.7 < tl < 2.0
    rattle = 8 * math.sin(tl * 34) if inside else 0
    put_shell(img, frame, 0, 680, GROUND, 1.1, rot=rattle * 0.6)
    if tl < 0.7:
        hermit(img, frame, 4, lerp(160, 300, ease(seg(tl, 0, 0.6))), GROUND, 0.5, pose='look')
    elif inside:
        tag(img, 640, 640, 'RATTLE', s=0.8 * ease_back(seg(tl, 0.8, 1.0)) * (1 - seg(tl, 1.8, 2.0)))
    else:
        p = ease_back(seg(tl, 2.0, 2.3))
        hermit(img, frame, 4, lerp(420, 300, p), GROUND, 0.5, pose='shock' if tl < 2.8 else 'look',
               bob=4 * abs(math.sin(tl * 3)))
    if tl > 2.6:                                               # waiting: a little clock spins, HOURS tag
        cx, cy, r = 300, 700, 70
        q = ease_back(seg(tl, 2.6, 2.9))
        d.ellipse([cx - r * q, cy - r * q, cx + r * q, cy + r * q], fill=(252, 248, 236), outline=OUT, width=6)
        a = tl * 7
        d.line([(cx, cy), (cx + 50 * q * math.cos(a), cy + 50 * q * math.sin(a))], fill=OUT, width=7)
        d.line([(cx, cy), (cx + 30 * q * math.cos(a / 12), cy + 30 * q * math.sin(a / 12))], fill=OUT, width=9)
        tag(img, 300, 820, 'HOURS', col=HL, s=ease_back(seg(tl, 3.0, 3.3)))
    if tl < 2.4:
        overlay(img, 'TOO BIG!', ease_back(seg(tl, 0.9, 1.2)))
    else:
        overlay(img, 'IT WAITS', ease_back(seg(tl, 2.5, 2.8)))
    return img

def s5(tl, frame, sd):        # BY SIZE: more crabs scuttle in and line up from biggest to smallest
    img = BEACH.copy(); sun(img); foam(img, tl)
    items = [dict(k=0, x=SX[0], ss=SS[0], cs=None)]
    for k in range(1, 5):
        arrive = ease_out(seg(tl, 0.1 + 0.35 * (k - 1), 0.9 + 0.35 * (k - 1)))
        x = lerp(-260 - 120 * k, SX[k], arrive) if k != 4 else lerp(SX[4] + 40, SX[4], arrive)   # the finder is already there
        wig = 8 * math.sin(tl * 12 + k) * (1 - arrive) + 3 * math.sin(tl * 6 + k)
        items.append(dict(k=SK[k], x=x + wig, ss=SS[k], cs=SS[k] * 0.95, bob=abs(wig) * 0.5, off=k))
    draw_items(img, frame, items)
    d = ImageDraw.Draw(img)
    u = ease(seg(tl, 1.6, 2.4))
    if u > 0:                                                  # size arrow under the line (big end on the right)
        x0, x1 = 760, lerp(760, 200, u)
        d.polygon([(x0, GROUND + 42), (x1 + 40, GROUND + 58), (x1 + 40, GROUND + 26)], fill=HL, outline=OUT)
        d.line([(x0, GROUND + 26), (x1 + 40, GROUND + 26)], fill=OUT, width=1)
        tag(img, 760, 740, 'BIG', s=0.8 * ease_back(seg(tl, 1.8, 2.0)))
        tag(img, 290, 800, 'SMALL', s=0.8 * ease_back(seg(tl, 2.2, 2.4)))
    overlay(img, 'BY SIZE!', ease_back(seg(tl, 0.05, 0.35)))
    return camera(img, lerp(1.06, 1.0, ease(seg(tl, 0.0, sd))), 520, 920)

SWAP_T = None
def s6(tl, frame, sd):        # SWAP!: the right-size crab moves in, then the swap runs down the line in seconds
    img = BEACH.copy(); sun(img); foam(img, tl)
    t0 = 0.35                                                  # crab 1 moves into the new shell
    ts = [t0, sd * 0.5, sd * 0.5 + 0.42, sd * 0.5 + 0.84]       # then crabs 2, 3, 4, one after another
    HOP = 0.4
    occ = [None, 1, 2, 3, 4]; hops = []
    for j, t in zip((1, 2, 3, 4), ts):
        if tl >= t + HOP:
            occ[j - 1] = j; occ[j] = None
        elif tl >= t:
            occ[j] = None; hops.append((j, j, j - 1, (tl - t) / HOP))
    poses = {j: ('happy' if occ.index(j) == j - 1 else 'look') for j in occ if j}
    line_scene(img, frame, tl, occ, hops, poses=poses, shuffle=0.5)
    for j, t in zip((1, 2, 3, 4), ts):                         # a pop as each one lands
        if t + HOP <= tl < t + HOP + 0.3:
            sparkle(img, SX[j - 1] + 60 * SS[j - 1], GROUND - 260 * SS[j - 1], 40 * math.sin(math.pi * (tl - t - HOP) / 0.3))
    if tl < sd * 0.48:
        overlay(img, 'RIGHT SIZE!', ease_back(seg(tl, 0.05, 0.35)))
    else:
        overlay(img, 'SWAP!', ease_back(seg(tl, sd * 0.48, sd * 0.48 + 0.3)), size=130)
        tag(img, 540, 520, 'IN SECONDS', col=HL, s=ease_back(seg(tl, sd * 0.5 + 0.9, sd * 0.5 + 1.2)))
    return camera(img, 1.0 + 0.02 * math.sin(math.pi * seg(tl, sd * 0.5, sd)), 540, 920)

FINAL = [1, 2, 3, 4, None]
def arrows(img, tl, u_all):
    d = ImageDraw.Draw(img)
    for k in range(1, 5):                                      # curved arrows: each shell's crab went one shell up the line
        u = ease(seg(u_all, (k - 1) * 0.18, (k - 1) * 0.18 + 0.4))
        if u <= 0: continue
        a, b = SX[k] + 40 * SS[k], SX[k - 1] - 20 * SS[k - 1]
        top = GROUND - 420 * SS[k - 1] - 40
        pts = [(lerp(a, b, v), lerp(GROUND - 300 * SS[k], GROUND - 300 * SS[k - 1], v) - (top - 0) * 0 - 120 * math.sin(math.pi * v))
               for v in [i / 20 * u for i in range(21)]]
        d.line(pts, fill=OUT, width=16); d.line(pts, fill=HL, width=9)
        if u > 0.95:
            ex, ey = pts[-1]
            d.polygon([(ex + 22, ey + 10), (ex - 14, ey - 18), (ex - 6, ey + 24)], fill=HL, outline=OUT)

def s7(tl, frame, sd):        # ONE UP: each crab took the shell just ahead (arrows)
    img = BEACH.copy(); sun(img); foam(img, tl)
    line_scene(img, frame, tl, FINAL, poses={1: 'happy', 2: 'happy', 3: 'happy', 4: 'happy'}, shuffle=0.4)
    arrows(img, tl, seg(tl, 0.15, sd - 0.4))
    overlay(img, 'ONE SHELL UP', ease_back(seg(tl, 0.05, 0.35)))
    return camera(img, lerp(1.0, 1.03, ease(seg(tl, 0.0, sd))), 520, 900)

FUZZ_SH = fuzz_sprites('shock'); FUZZ_HA = fuzz_sprites('happy')
def s_last(tl, frame, sd):    # payoff: everyone in a roomier shell, the smallest shell left over; the Fuzz pops up
    img = BEACH.copy(); sun(img); foam(img, tl)
    f = ease_back(seg(tl, 1.2, 1.6))
    if f > 0.02:                                               # the Fuzz pops up from behind the big shell
        paste(img, (FUZZ_SH if tl < 2.1 else FUZZ_HA)[boil(frame)], 930, lerp(1000, 690, f) - 10 * abs(math.sin(tl * 6)), 0.62)
    items = []
    for k in range(5):
        j = FINAL[k]
        h = 18 * abs(math.sin(tl * 5 + k)) * seg(tl, 0.3, 0.6) if j else 0
        items.append(dict(k=SK[k], x=SX[k], ss=SS[k], cs=SS[j] * 0.95 if j else None, pose='happy', off=k, g=GROUND - h))
    draw_items(img, frame, items)
    if tl > 0.6:
        sparkle(img, SX[4] + 40, GROUND - 160, 30 * abs(math.sin(tl * 4)))
        tag(img, 275, 820, 'LEFT OVER', s=0.75 * ease_back(seg(tl, 0.9, 1.2)))
    tag(img, 540, 520, 'VACANCY CHAIN', col=HL, s=ease_back(seg(tl, 0.5, 0.8)))
    overlay(img, 'EVERYONE', ease_back(seg(tl, 0.1, 0.4)), y=230, size=110)
    overlay(img, 'MOVES UP', ease_back(seg(tl, 0.25, 0.55)), y=340, size=110)
    return camera(img, lerp(1.04, 1.0, ease(seg(tl, 0.0, 1.0))), 540, 900)

FNS = [s1, s2, s3, s4, s5, s6, s7, s_last]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate(FNS)]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ)

def audio_plan():
    import pf_audio as A
    sfx = [(A.tick(700, 0.05, 0.35), 0.1 + k * 0.45, 0.16, -0.3 + 0.15 * k) for k in range(7)]       # shuffling feet
    sfx += [(A.wind(2.0), 0.0, 0.10, 0.0)]                                                            # surf
    sfx += [(A.rustle(), B[1] + 0.4, 0.22, -0.3), (A.pop(), B[1] + (B[2] - B[1]) * 0.45, 0.3, 0.1)]
    sfx += [(A.boing(), B[1] + (B[2] - B[1]) * 0.5 + 0.4 + k * 0.55, 0.16, 0.2) for k in range(3)]
    sfx += [(A.whoosh(0.7), B[2] + 0.05, 0.25, -0.4), (A.thud(), B[2] + 1.05, 0.25, 0.0), (A.sparkles(), B[2] + 1.05, 0.28, 0.3)]
    sfx += [(A.tick(1200, 0.04, 0.3), B[3] + 0.75 + k * 0.12, 0.14, 0.2) for k in range(10)]           # rattle inside
    sfx += [(A.boing(), B[3] + 2.0, 0.22, -0.2)]
    sfx += [(A.tick(900, 0.06, 0.4), B[3] + 2.7 + k * 0.5, 0.18, -0.4) for k in range(4)]             # clock
    sfx += [(A.tick(700, 0.05, 0.35), B[4] + 0.2 + k * 0.25, 0.16, -0.5 + 0.1 * k) for k in range(8)]
    sfx += [(A.pop(), B[4] + 1.8, 0.2, 0.3), (A.pop(), B[4] + 2.25, 0.2, -0.4)]
    sd6 = B[6] - B[5]
    for k, t in enumerate([0.35, sd6 * 0.5, sd6 * 0.5 + 0.42, sd6 * 0.5 + 0.84]):
        sfx += [(A.whoosh(0.3), B[5] + t, 0.18, 0.3 - 0.2 * k), (A.chime(523.3 * 2 ** (k * 4 / 12)), B[5] + t + 0.4, 0.22, 0.3 - 0.2 * k)]
    sfx += [(A.whoosh(0.4), B[6] + 0.3 + k * 0.4, 0.14, 0.0) for k in range(4)]
    sfx += [(A.crowd(1.6), B[7] + 0.3, 0.16, 0.0), (A.sparkles(), B[7] + 0.6, 0.25, 0.0), (A.pop(), B[7] + 1.3, 0.3, 0.5),
            (A.chime(), B[7] + 2.1, 0.25, 0.4)]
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
