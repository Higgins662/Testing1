"""Ep 86 Cold Side (daily run Dec 31, 2026, for Jan 5, 2027): how an emperor penguin huddle turns over, template v2 loop, Bella.
Zitterbart, Wienecke, Butler & Fabry, PLoS ONE 6(6):e20260 (2011): huddled birds are jammed ("do not force their way in or
out of a huddle"); "every 30-60 seconds" small 5-10 cm steps travel through the huddle as a wave (~12 cm/s) and move it
forward; penguins "tend to join a huddle at its rear (trailing) end and leave it at the front". ScienceDaily/PLoS release:
"This movement allows animals from the outside to enter the tightly packed huddle and to warm up." Australian Antarctic
Division: birds shuffle down the flanks, rejoin on the leeward side and pass "through the warm centre".
Guardrails: emperor penguins only; "every minute or so" = 30-60 s; slow (hours), so "slowly"; no equal turns, no claim that
they take turns on purpose; no inside temperature (sources range 21-37 C); the drawn steps and flow are sped up."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep86'
STYLE = 'bossa'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['PENGUIN', 'COLD'], 1: ['EMPEROR', 'TIGHT,'], 2: ['TINY', 'STEPS'],
                                                    3: ['BACK,', 'WARM', 'MIDDLE.'], 4: ['END:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'STUCK IN THE COLD?!'
CORNER_FUZZ = 'shock'
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None
SERIES = None

INK = (32, 34, 48); BACK = (74, 86, 116); BACK_L = (104, 120, 154)
WHITE = (250, 250, 252); GOLD = (250, 190, 70); CREAM = (252, 236, 190); PINK = (236, 128, 96)
ICE = (196, 230, 250); COLD_T = (112, 170, 226)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, max(4, int(size * u))), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

def tag(img, x, y, text, col=(252, 246, 230), tcol=OUT, s=1.0):
    if s <= 0.2: return
    d = ImageDraw.Draw(img)
    f = font(FONT_CAP, max(2, int(46 * s)))
    w = d.textlength(text, font=f) + 50 * s
    d.rounded_rectangle([x - w / 2, y - 34 * s, x + w / 2, y + 34 * s], 14, fill=col, outline=OUT, width=5)
    d.text((x, y), text, font=f, fill=tcol, anchor='mm')

def frac(x): return x - math.floor(x)

# ------------------------------------------------------------ side-view emperor (canvas 460x740, facing right, feet at y = 716)
def penguin(pose):
    cold = pose in ('cold', 'ram', 'dizzy')
    back, backl = ((66, 98, 150), (120, 160, 210)) if cold else (BACK, BACK_L)
    def fn(pen):
        pen.poly([(96, 620), (44, 706), (136, 672)], INK, w=6, amp=0.6)                                   # tail
        pen.ell(186, 712, 54, 17, fill=INK, w=5, amp=0.4); pen.ell(262, 716, 54, 17, fill=INK, w=5, amp=0.4)
        pen.silhouette([ellpts(204, 455, 136, 246), ellpts(214, 262, 100, 110)], back, w=6, amp=0.8)      # body
        pen.ell(258, 478, 92, 206, fill=WHITE, outline=None, amp=0.6)                                     # belly
        pen.ell(262, 318, 60, 66, fill=CREAM, outline=None, amp=0.4)                                      # yellow-washed chest
        pen.ell(268, 288, 44, 34, fill=GOLD if not cold else (238, 206, 120), outline=None, amp=0.4)
        hx, hy = (240, 140)
        pen.silhouette([ellpts(hx, hy, 92, 84), ellpts(224, 212, 84, 56)], INK, w=6, amp=0.7)             # head
        pen.ell(204, 204, 26, 46, rot=24, fill=GOLD, outline=None, amp=0.4)                               # ear patch
        pen.ell(196, 104, 30, 16, rot=24, fill=(66, 70, 92), outline=None, amp=0.3)                       # shine
        if pose in ('cold', 'dizzy'):                                                                     # chattering beak
            pen.poly([(316, 128), (372, 124), (424, 152), (330, 156)], OUT, w=5, amp=0.3)
            pen.poly([(320, 166), (408, 180), (328, 186)], OUT, w=5, amp=0.3)
            pen.poly([(330, 170), (384, 178), (332, 181)], PINK, outline=None, amp=0.2)
        else:
            pen.poly([(316, 126), (376, 132), (428, 172), (326, 180)], OUT, w=5, amp=0.3)
            pen.poly([(330, 160), (404, 168), (332, 174)], PINK, outline=None, amp=0.2)
        ex, ey = 282, 124
        if pose == 'calm':
            pen.line([(ex - 22, ey), (ex - 8, ey + 12), (ex + 8, ey + 12), (ex + 22, ey)], WHITE, 7, amp=0.3)
        elif pose == 'ram':
            pen.line([(ex - 20, ey - 14), (ex + 14, ey), (ex - 20, ey + 14)], WHITE, 8, amp=0.3)
        elif pose == 'dizzy':
            pen.line([(ex - 18, ey - 16), (ex + 18, ey + 16)], WHITE, 8, amp=0.3)
            pen.line([(ex + 18, ey - 16), (ex - 18, ey + 16)], WHITE, 8, amp=0.3)
        else:
            pen.ell(ex, ey, 28, 28, fill=WHITE, w=4, amp=0.3)
            pen.dot(ex + 6, ey + 4, 11, OUT); pen.dot(ex + 10, ey, 4, WHITE)
            pen.line([(ex - 30, ey - 46), (ex + 24, ey - 36)], WHITE, 7, amp=0.3)                         # worried brow
        if pose == 'ram':
            pen.silhouette([capsule(196, 330, 330, 400, 27)], back, w=6, amp=0.5)
        elif pose == 'cold':                                                                              # hugging itself
            pen.silhouette([capsule(170, 340, 200, 470, 28), capsule(200, 470, 300, 456, 25)], back, w=6, amp=0.5)
        else:
            pen.silhouette([capsule(172, 336, 128, 540, 29)], back, w=6, amp=0.5)
        if cold:                                                                                          # frost cap + icicles
            pen.poly([(158, 92), (180, 60), (222, 44), (268, 46), (306, 66), (322, 92), (296, 84), (282, 104), (262, 80),
                      (242, 100), (222, 80), (200, 108), (184, 88)], (240, 250, 255), w=5, amp=0.6)
            for x, y, h in ((350, 188, 34), (376, 184, 24)):
                pen.poly([(x - 9, y), (x + 9, y), (x, y + h)], ICE, w=4, amp=0.2)
            for x, y, h in ((330, 402, 0),): pass
            pen.line([(104, 420), (92, 470)], backl, 9, amp=0.4)
    return [make_sprite(460, 740, fn, seed=s) for s in (1, 2, 3)]
PG = {p: penguin(p) for p in ('cold', 'calm', 'ram', 'dizzy')}

def put(img, frame, pose, x, foot_y, s=1.0, rot=0.0, sq=0.0, flip=False, off=0):
    sx, sy = 1 - sq, 1 + sq * 0.6
    paste(img, PG[pose][boil(frame, off=off)], x, foot_y - 346 * s * sy, s, rot=rot, sx=sx, sy=sy, flip=flip)

# ------------------------------------------------------------ side-view backgrounds
GY = 860
def _ice():
    img = bg_canvas([(0, (22, 34, 84)), (0.28, (52, 88, 150)), (0.44, (130, 178, 216)), (0.46, (196, 220, 238)), (1, (150, 186, 220))],
                    glows=[(840, 860, 620, (255, 176, 92), 0.75)])
    def fn(pen):
        rng = random.Random(5)
        for _ in range(60):
            pen.dot(rng.uniform(0, 1080), rng.uniform(20, 560), rng.uniform(1.5, 4), (226, 236, 255))
        pen.poly([(-40, 868), (-40, 720), (90, 640), (190, 700), (300, 620), (430, 740), (560, 690), (700, 868)], (166, 200, 228), w=6, amp=2)
        pen.poly([(600, 868), (740, 700), (880, 650), (1000, 730), (1130, 680), (1130, 868)], (184, 206, 226), w=6, amp=2)
        pen.poly([(-40, 868), (1130, 860), (1130, 1960), (-40, 1960)], (222, 236, 246), w=6, amp=1.5)
        for _ in range(26):
            x, y = rng.uniform(-20, 1100), rng.uniform(920, 1880); w = rng.uniform(50, 150)
            pen.line([(x, y), (x + w * 0.5, y - 8), (x + w, y)], (176, 204, 228), 6, amp=1)
    base = make_sprite(W, H, fn, seed=2, base=img)
    glow(base, 880, 1010, 540, (255, 160, 70), 0.5); glow(base, 900, 660, 480, (255, 166, 76), 0.8)
    return base
ICE_BG = _ice()

_r = random.Random(9)
FLAKES = [(_r.random(), _r.uniform(380, 1500), _r.choice((1, 1, 2)), _r.uniform(3, 9), _r.uniform(0, 6)) for _ in range(90)]
def snow(img, tau, xmax=1080, strength=1.0):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for a, y, v, r, ph in FLAKES:
        x = frac(a + tau * 0.62 * v) * 1240 - 80
        yy = y + 34 * math.sin(tau * 2 + ph) + 0.12 * x
        al = 235 * strength * clamp((xmax - x) / 260, 0, 1)
        if al < 8: continue
        d.line([(x - 26 * v, yy - 4 * v), (x, yy)], fill=(255, 255, 255, int(al * 0.55)), width=max(2, int(r * 0.7)))
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 255, 255, int(al)))
    img.alpha_composite(lay)

def heat(img, tau, x0, x1, y):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for j in range(4):                                       # little warm steam curls
        u = frac(tau * 0.5 + j / 4)
        x = lerp(x0, x1, (j + 0.5) / 4)
        pts = [(x + 14 * math.sin(k * 0.9 + tau * 4 + j), y - 130 * u - k * 9) for k in range(8)]
        d.line(pts, fill=(255, 226, 180, int(210 * math.sin(math.pi * u))), width=9, joint='curve')
    img.alpha_composite(lay)

HUD = []                                                     # (x, foot_y, scale), back rows first, each row left to right
for r_, (y_, s_, x0_) in enumerate(((905, 0.60, 715), (975, 0.70, 690), (1055, 0.80, 730))):
    for k_ in range(6): HUD.append((r_, x0_ + k_ * 178 * s_, y_, s_))
def huddle(img, frame, tau, fuzz=0.0):
    for i, (r_, x, y, s) in enumerate(HUD):
        if r_ == 2 and fuzz > 0.01 and i == 12:              # the Fuzz peeks out between the rows
            paste(img, (FUZZ_S if fuzz < 0.99 else FUZZ_H)[boil(frame)], 862, lerp(760, 470, fuzz), 0.72)
        put(img, frame, 'calm', x, y + 4 * math.sin(tau * 2.2 + i * 0.9), s, off=i)
FUZZ_S = fuzz_sprites('shock'); FUZZ_H = fuzz_sprites('happy')

def hero(img, frame, tau, fuzz=0.0):
    heat(img, tau, 700, 1080, 470)
    huddle(img, frame, tau, fuzz)
    sh = 5 * math.sin(tau * 46)                              # shiver
    put(img, frame, 'cold', 395 + sh, 1150, 0.98, rot=1.2 * math.sin(tau * 23), sq=0.012 * math.sin(tau * 40))
    d = ImageDraw.Draw(img)
    for sx_, y0 in ((-1, 640), (-1, 720), (1, 660)):         # shiver marks
        x = 395 + sx_ * (178 if sx_ < 0 else 150) + sh
        if sx_ > 0: continue
        d.line([(x, y0), (x - 16, y0 + 16), (x, y0 + 32), (x - 16, y0 + 48)], fill=WHITE, width=8, joint='curve')
    snow(img, tau, xmax=760)

def s1(tl, frame, sd):        # FRAME ONE: one frozen penguin outside a warm, glowing huddle
    img = ICE_BG.copy()
    hero(img, frame, tl)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0.3, sd))), 440, 1150)

def s2(tl, frame, sd):        # PACKED TIGHT: it charges the wall of backs and bounces off
    img = ICE_BG.copy()
    hit = 1.05
    u = seg(tl, 0.35, hit); v = seg(tl, hit, hit + 0.55)
    jolt = 26 * math.sin(math.pi * seg(tl, hit, hit + 0.22))
    for r_, (y, s, x0) in enumerate(((960, 0.86, 640), (1100, 1.0, 610))):
        for k in range(4):
            put(img, frame, 'calm', x0 + k * 168 * s + jolt * (1 - k * 0.3), y + 3 * math.sin(tl * 2.2 + k + r_ * 2), s, off=k + r_)
    if tl < hit:
        x = lerp(205, 360, ease_in(u)); hop = abs(math.sin(tl * 13)) * 24 * (0 < u < 1)
        put(img, frame, 'ram' if u > 0 else 'cold', x, 1140 - hop, 0.88, rot=-9 * u)
    else:
        x = lerp(360, 215, ease_out(v)); hop = 90 * math.sin(math.pi * v)
        sq = -0.0 + 0.22 * (1 - seg(tl, hit, hit + 0.16))
        put(img, frame, 'dizzy', x, 1140 - hop, 0.88, rot=14 * math.sin(math.pi * v), sq=sq)
        if v > 0.3:
            for j in range(4):
                a = tl * 5 + j * math.pi / 2
                sparkle(img, x + 20 + 110 * math.cos(a), 520 + 26 * math.sin(a) - hop, 24, color=(255, 226, 120))
        if tl < hit + 0.3:
            for j in range(6):
                a = math.pi * (0.6 + j * 0.16); q = 60 + 260 * (tl - hit)
                sparkle(img, 480 + q * math.cos(a), 760 - q * math.sin(a) + 40, 30)
    snow(img, tl + 3, xmax=560, strength=0.8)
    tag(img, 760, 1010, 'NO GAPS!', col=HL, s=1.15 * ease_back(seg(tl, hit + 0.15, hit + 0.45)))
    overlay(img, 'PACKED TIGHT', ease_back(seg(tl, 0.05, 0.35)))
    return img

# ------------------------------------------------------------ the huddle from above
def topbird(kind):
    c = {'n': (BACK, INK), 'w': ((236, 150, 74), (150, 74, 40)), 'c': ((92, 168, 236), (34, 74, 138))}[kind]
    def fn(pen):                                             # canvas 130x110, facing right
        pen.silhouette([capsule(52, 22, 30, 12, 9), capsule(52, 88, 30, 98, 9)], c[0], w=4, amp=0.3)
        pen.ell(56, 55, 44, 36, fill=c[0], w=5, amp=0.5)
        pen.ell(44, 55, 24, 18, fill=tuple(min(255, v + 26) for v in c[0]), outline=None, amp=0.3)
        pen.poly([(98, 48), (124, 55), (98, 62)], PINK, w=3, amp=0.2)
        pen.ell(84, 55, 22, 21, fill=c[1], w=4, amp=0.3)
        pen.ell(78, 38, 9, 6, rot=20, fill=GOLD, outline=None, amp=0.2); pen.ell(78, 72, 9, 6, rot=-20, fill=GOLD, outline=None, amp=0.2)
        if kind == 'c': pen.ell(84, 55, 12, 11, fill=(240, 250, 255), outline=None, amp=0.4)
    return [make_sprite(130, 110, fn, seed=s) for s in (1, 2, 3)]
TB = {k: topbird(k) for k in 'nwc'}
CX, CY, RX, RY = 540, 790, 372, 268
SX, SY = 88, 70                                              # lattice spacing
def _top():
    img = bg_canvas([(0, (178, 212, 238)), (0.5, (214, 232, 246)), (1, (170, 206, 234))])
    def fn(pen):
        rng = random.Random(8)
        for _ in range(46):
            x, y, w = rng.uniform(-20, 1100), rng.uniform(20, 1890), rng.uniform(50, 160)
            pen.line([(x, y), (x + w * 0.5, y - 10), (x + w, y)], (150, 188, 220), 6, amp=1)
    return make_sprite(W, H, fn, seed=4, base=img)
TOP = _top()
WARM_TOP = TOP.copy(); glow(WARM_TOP, CX, CY, 470, (255, 150, 60), 0.85)
ROWS = range(-4, 5)
def half(y):
    q = 1 - ((y - CY) / (RY + 30)) ** 2
    return RX * math.sqrt(q) if q > 0 else 0

def s3(tl, frame, sd):        # TINY STEPS: a ripple of little steps crosses the huddle, back to front
    img = WARM_TOP.copy()
    period = 1.25
    for j in ROWS:
        y = CY + j * SY; hw = half(y)
        n = int(hw * 2 / SX); 
        for k in range(n + 1):
            x = CX - n * SX / 2 + k * SX + (SX / 2 if j % 2 else 0) - (SX / 4)
            ph = (tl - 0.15) / period - (x - (CX - RX)) / (2 * RX) * 0.8
            steps = max(0, math.floor(ph)) if ph > 0 else 0
            f = clamp(frac(ph) / 0.22, 0, 1) if ph > 0 else 0
            dx = 24 * (steps + ease(f)) if ph > 0 else 0
            on = math.sin(math.pi * f) if ph > 0 and f < 1 else 0
            spr = TB['w' if on > 0.25 else 'n'][boil(frame, off=k + j * 2)]
            paste(img, spr, x + dx - 26, y - 12 * on, 0.82 * (1 + 0.16 * on), rot=7 * on * (1 if (k + j) % 2 else -1))
    # a small clock whose hand sweeps once per ripple
    d = ImageDraw.Draw(img); u = ease_back(seg(tl, 0.1, 0.4)); q = 62 * u
    if q > 8:
        x, y = 150, 505
        d.ellipse([x - q, y - q, x + q, y + q], fill=(252, 246, 230), outline=OUT, width=7)
        a = 2 * math.pi * frac(max(0, tl - 0.15) / period) - math.pi / 2
        d.line([(x, y), (x + q * 0.7 * math.cos(a), y + q * 0.7 * math.sin(a))], fill=(214, 70, 60), width=9)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=OUT)
    tag(img, 860, 505, 'FROM ABOVE', s=0.9 * ease_back(seg(tl, 0.1, 0.4)))
    overlay(img, 'TINY STEPS', ease_back(seg(tl, 0.05, 0.35)))
    return img

def s4(tl, frame, sd):        # WARM MIDDLE: the huddle turns over; our cold bird joins at the back and ends up in the middle
    img = WARM_TOP.copy()
    T = ease(seg(tl, 0.1, sd - 0.7))
    travel = lerp(-1.1 * SX, RX - 4, T)                      # where our bird is, measured from the back edge (row 0)
    hero_x = CX - RX + travel
    wob = tl * 9
    for j in ROWS:
        y = CY + j * SY; hw = half(y); xl, xr = CX - hw, CX + hw
        base = hero_x + (SX / 2 if j % 2 else 0)
        for k in range(-11, 12):
            x = base + k * SX
            a = 1.0
            if x < xl:                                       # walking up to the back
                g = (xl - x) / SX
                if g > 1.3: continue
                x = xl - g * SX * 1.7; a = clamp((1.3 - g) / 0.35, 0, 1)
            elif x > xr:                                     # leaving at the front
                g = (x - xr) / SX
                if g > 1.3: continue
                x = xr + g * SX * 1.7; a = clamp((1.3 - g) / 0.35, 0, 1)
            if j == 0 and k == 0: continue
            moving = 1 - seg(tl, sd - 0.8, sd - 0.6)
            paste(img, TB['n'][boil(frame, off=k + j * 2)], x, y, 0.82, rot=4 * moving * math.sin(wob + k * 2 + j), alpha=a)
    hx = hero_x if travel > 0 else CX - RX + travel * 1.7
    warm = seg(T, 0.72, 0.80)
    big = 1.12 + 0.2 * warm + 0.25 * math.sin(math.pi * seg(T, 0.72, 0.95))
    glow(img, hx, CY, 110, (255, 214, 110) if warm > 0.5 else (170, 220, 255), 0.8)
    if warm < 1: paste(img, TB['c'][boil(frame)], hx, CY, big, rot=5 * math.sin(wob) * (1 - warm))
    if warm > 0: paste(img, TB['w'][boil(frame)], hx, CY, big, alpha=warm)
    if warm > 0.9:
        for j in range(4):
            a = tl * 2.5 + j * math.pi / 2
            sparkle(img, hx + 100 * math.cos(a), CY + 78 * math.sin(a), 24 * abs(math.sin(tl * 5 + j)))
    img = camera(img, lerp(1.0, 1.08, ease(seg(tl, 0.9, sd))), CX, CY)
    tag(img, 170, 1040, 'THE BACK', col=(176, 220, 250), s=ease_back(seg(tl, 0.1, 0.4)) * (1 - seg(tl, 1.35, 1.55)))
    tag(img, 540, 925, 'TOASTY!', col=HL, s=1.15 * ease_back(seg(tl, sd - 0.95, sd - 0.65)))
    overlay(img, 'WARM MIDDLE', ease_back(seg(tl, 0.9, 1.2)))
    return img

def s_last(tl, frame, sd):    # frame one again; the Fuzz pops up inside the huddle, then snuggles back down (loop seam)
    img = ICE_BG.copy()
    f = min(1.0, ease_back(seg(tl, 0.2, 0.55))) * (1 - ease(seg(tl, sd - 0.8, sd - 0.45)))
    hero(img, frame, tl - sd, fuzz=f)
    return camera(img, lerp(1.06, 1.0, ease(seg(tl, 0.0, 0.6))), 640, 820)

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(3.0), 0.0, 0.22, -0.4)]
    sfx += [(A.tick(1500, 0.03, 0.4), 0.1 + k * 0.11, 0.10, -0.2) for k in range(14)]                       # chattering beak
    sfx += [(A.whoosh(0.5), B[1] + 0.5, 0.25, -0.3), (A.thud(), B[1] + 1.05, 0.35, 0), (A.boing(), B[1] + 1.12, 0.28, -0.3)]
    for w in range(2):                                                                                       # the ripple, left to right
        sfx += [(A.tick(620 + 40 * k, 0.05, 0.4), B[2] + 0.15 + w * 1.25 + k * 0.12, 0.16, -0.7 + 0.18 * k) for k in range(8)]
    sfx += [(A.pop(), B[3] + 0.15, 0.25, -0.5), (A.whoosh(1.2), B[3] + 0.5, 0.16, 0), (A.chime(), B[3] + B[4] * 0 + (B[4] - B[3]) - 0.9, 0.26, 0),
            (A.sparkles(), B[4] - 0.8, 0.22, 0)]
    sfx += [(A.pop(), B[4] + 0.25, 0.26, 0.5), (A.wind(2.0), B[4], 0.16, -0.4)]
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
