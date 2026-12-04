"""Ep 52 Neon Quills (standard): the Mexican hairy dwarf porcupine (Coendou mexicanus) glows under UV light. All 20 adults
examined at ECOSUR Chetumal glowed; the head was brightest (greenish-blue), quills green with blue tips; a UV flashlight
helped researchers spot them in treetops on night walks; the trait's role is unknown. Source: Perez-Flores et al.,
Neotropical Biology and Conservation 21(4): 377-388 (2026), doi 10.3897/neotropical.21.e210650; Pensoft release (Nov 25, 2026)."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep52'
STYLE = 'bossa'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.16, 1: 0.36, 2: 0.14, 3: 0.34, 4: 0.18, 5: 0.34, 6: 0.36},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['NEON'], 1: ['NOBODY'], 2: ['TWENTY'], 3: ['EVERY'],
                                                    4: ['HEAD', 'GREENISH-BLUE.'], 5: ['GREEN,', 'BLUE'], 6: ['FLASHLIGHT'], 7: ['MYSTERY.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'IT GLOWS NEON'

FUR = (112, 96, 86)
FUR_D = (82, 70, 64)
QUILL = (226, 214, 190)
NOSE = (214, 150, 150)
G_HEAD = (120, 236, 220)
G_QUILL = (130, 255, 150)
G_TIP = (110, 190, 255)
G_BODY = (96, 210, 190)
BARK = (64, 52, 60)
BARK_L = (90, 76, 84)
LEAF_N = (34, 60, 64)
LEAF_N2 = (44, 76, 74)
UV = (170, 110, 255)
DENIM = (78, 110, 160)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _forest(canopy=False):
    img = bg_canvas([(0, (14, 16, 44)), (0.5, (34, 30, 76)), (1, (20, 26, 40))],
                    glows=[(820, 260, 260, (200, 210, 255), 0.3)])
    def fn(pen):
        rng = random.Random(9)
        for _ in range(50):
            pen.dot(rng.uniform(10, 1070), rng.uniform(20, 900), rng.uniform(2, 4.5), (230, 232, 250))
        pen.ell(820, 260, 62, 62, fill=(240, 240, 222), outline=None, amp=0.4)
        for x, w in ((90, 70), (300, 46), (760, 56), (1010, 80)):                                     # trunks
            pen.poly([(x - w, 1940), (x - w * 0.7, 300), (x + w * 0.7, 300), (x + w, 1940)], (30, 30, 46), w=4, amp=1.4)
        for cx, cy, r in ((120, 260, 230), (420, 180, 200), (700, 300, 190), (1000, 200, 240), (300, 420, 170), (880, 470, 160)):
            for k in range(5):
                a = k * 1.3
                pen.ell(cx + r * 0.5 * math.cos(a), cy + r * 0.35 * math.sin(a), r * 0.6, r * 0.45, fill=LEAF_N if k % 2 else LEAF_N2,
                        outline=(16, 26, 34), w=4, amp=1.5)
        if not canopy:
            pen.poly([(-40, 1040), (300, 1010), (700, 1030), (1120, 990), (1120, 1060), (700, 1090), (300, 1072), (-40, 1100)],
                     BARK, w=6, amp=1.2)                                                                # main branch
            for k in range(10):
                x = 40 + k * 110
                pen.line([(x, 1040 + 8 * math.sin(k)), (x + 60, 1046 + 8 * math.sin(k))], BARK_L, 4, amp=0.4)
            pen.poly([(860, 1004), (930, 860), (950, 870), (890, 1010)], BARK, w=5, amp=0.8)            # twig for the pocket
            for lx, ly in ((940, 850), (980, 880), (900, 820)):
                pen.ell(lx, ly, 34, 18, rot=-30, fill=LEAF_N2, outline=(16, 26, 34), w=4, amp=0.6)
    return make_sprite(W, H, fn, seed=3, base=img)
FOREST = _forest()
CANOPY = _forest(True)

GRID_BG = downsample(bg_canvas([(0, (20, 18, 46)), (1, (40, 32, 72))], glows=[(540, 900, 600, (90, 70, 160), 0.4)]), W, H)

# ------------------------------------------------------------ porcupine
QUILLS = []
_r = random.Random(5)
for i in range(46):
    a = math.radians(_r.uniform(150, 395))
    rx, ry = 150, 118
    x0, y0 = 230 + rx * 0.82 * math.cos(a), 260 + ry * 0.82 * math.sin(a)
    if y0 > 300: continue
    L = _r.uniform(46, 70)
    QUILLS.append((x0, y0, x0 + L * math.cos(a + _r.uniform(-0.2, 0.2)), y0 + L * math.sin(a + _r.uniform(-0.2, 0.2))))
for i in range(9):                                                                         # crown quills on the head
    a = math.radians(205 + i * 14)
    x0, y0 = 390 + 60 * math.cos(a), 226 + 56 * math.sin(a)
    QUILLS.append((x0, y0, x0 + 38 * math.cos(a), y0 + 38 * math.sin(a)))

def porcupine(pen, glow=False):                       # facing right, canvas 560x460, sits on a branch at y ~ 360
    body = G_BODY if glow else FUR
    head = G_HEAD if glow else FUR
    pen.line([(80, 330), (40, 380), (60, 420), (110, 410), (100, 380)], G_BODY if glow else FUR_D, 18, amp=0.4)   # curled tail
    for (x0, y0, x1, y1) in QUILLS[:-9]:
        if glow:
            pen.line([(x0, y0), (x1, y1)], OUT, 11, amp=0.2)
            pen.line([(x0, y0), (lerp(x0, x1, 0.72), lerp(y0, y1, 0.72))], G_QUILL, 7, amp=0.2)
            pen.line([(lerp(x0, x1, 0.72), lerp(y0, y1, 0.72)), (x1, y1)], G_TIP, 7, amp=0.2)
        else:
            pen.line([(x0, y0), (x1, y1)], OUT, 10, amp=0.2)
            pen.line([(x0, y0), (x1, y1)], QUILL, 6, amp=0.2)
    pen.ell(230, 260, 150, 118, fill=body, w=5)
    rng = random.Random(pen.seed + 3)
    for _ in range(30):                                                                     # fur ticks
        x = rng.uniform(110, 340); y = rng.uniform(170, 350)
        pen.line([(x, y), (x + rng.uniform(-6, 6), y + 12)], (70, 170, 160) if glow else FUR_D, 3, amp=0.2)
    pen.ell(390, 230, 84, 78, fill=head, w=5)                                               # head
    for (x0, y0, x1, y1) in QUILLS[-9:]:
        if glow:
            pen.line([(x0, y0), (x1, y1)], OUT, 11, amp=0.2)
            pen.line([(x0, y0), (lerp(x0, x1, 0.7), lerp(y0, y1, 0.7))], G_QUILL, 7, amp=0.2)
            pen.line([(lerp(x0, x1, 0.7), lerp(y0, y1, 0.7)), (x1, y1)], G_TIP, 7, amp=0.2)
        else:
            pen.line([(x0, y0), (x1, y1)], OUT, 10, amp=0.2); pen.line([(x0, y0), (x1, y1)], QUILL, 6, amp=0.2)
    pen.ell(468, 250, 34, 30, fill=NOSE, w=5, amp=0.4)                                      # big round nose
    pen.dot(480, 246, 5, OUT); pen.dot(462, 254, 5, OUT)
    pen.dot(420, 214, 11, OUT); pen.dot(423, 210, 4, (255, 255, 255))                       # eye
    pen.ell(350, 186, 18, 14, fill=(70, 150, 150) if glow else FUR_D, w=4, amp=0.3)          # ear
    for fx in (300, 380):                                                                   # feet gripping the branch
        pen.ell(fx, 372, 34, 18, fill=(190, 230, 220) if glow else (150, 120, 110), w=4, amp=0.4)
        for c in (-16, 0, 16):
            pen.line([(fx + c, 380), (fx + c + 2, 394)], OUT, 4, amp=0.1)
PORC = [make_sprite(560, 460, porcupine, seed=s) for s in (1, 2, 3)]
PORC_G = [make_sprite(560, 460, lambda p: porcupine(p, True), seed=s) for s in (1, 2, 3)]

def mini(pen, glow=True):                             # small porcupine silhouette for the 20-count, canvas 220x170
    if glow:
        for k in range(9):
            a = math.radians(170 + k * 22)
            x0, y0 = 100 + 58 * math.cos(a), 100 + 46 * math.sin(a)
            pen.line([(x0, y0), (x0 + 26 * math.cos(a), y0 + 26 * math.sin(a))], G_QUILL, 6, amp=0.2)
            pen.dot(x0 + 26 * math.cos(a), y0 + 26 * math.sin(a), 4, G_TIP)
        pen.ell(100, 100, 62, 48, fill=G_BODY, w=4, amp=0.6)
        pen.ell(160, 92, 34, 32, fill=G_HEAD, w=4, amp=0.5)
        pen.ell(190, 98, 14, 12, fill=NOSE, w=3, amp=0.2); pen.dot(170, 84, 5, OUT)
    else:
        pen.ell(100, 100, 62, 48, fill=(50, 46, 70), outline=(30, 28, 44), w=4, amp=0.6)
        pen.ell(160, 92, 34, 32, fill=(50, 46, 70), outline=(30, 28, 44), w=4, amp=0.5)
MINI_G = [make_sprite(220, 170, mini, seed=s) for s in (1, 2, 3)]
MINI_D = [make_sprite(220, 170, lambda p: mini(p, False), seed=s) for s in (1, 2, 3)]

def flashlight(pen):                                  # canvas 300x140, lens on the right
    pen.poly(rrect(20, 40, 200, 100, 16), (70, 72, 86), w=5)
    pen.poly([(196, 30), (270, 14), (270, 126), (196, 110)], (90, 92, 108), w=5, amp=0.4)
    pen.ell(270, 70, 14, 56, fill=(220, 200, 255), w=4, amp=0.3)
    pen.poly(rrect(80, 30, 120, 48, 6), (190, 80, 90), w=3, amp=0.2)
    for k in range(4):
        pen.line([(40 + k * 12, 48), (40 + k * 12, 92)], (54, 56, 68), 3, amp=0.2)
TORCH = [make_sprite(300, 140, flashlight, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_pocket(img, x, y, frame, t, shock=False, bounce=0.0, s=0.4, glowing=0.0):
    if glowing > 0:
        glow(img, x, y - 40 * s / 0.42, 120 * s / 0.42, G_HEAD, 0.5 * glowing)
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], x, y + 20 * s / 0.42, s * 0.55 / 0.42)

def ppt(cx, cy, s, sx, sy):
    return cx + (sx - 280) * s, cy + (sy - 230) * s

def draw_porc(img, cx, cy, s, frame, g, tl=0.0, rot=0.0):
    """porcupine with glow amount g (0..1): halo + fade from normal to glowing sprite"""
    if g > 0.02:
        hx, hy = ppt(cx, cy, s, 390, 230)
        glow(img, hx, hy, 190 * s, G_HEAD, 0.55 * g * (0.9 + 0.1 * math.sin(tl * 5)))
        bx, by = ppt(cx, cy, s, 230, 220)
        glow(img, bx, by, 260 * s, G_QUILL, 0.32 * g)
    paste(img, PORC[boil(frame)], cx, cy, s, rot=rot)
    if g > 0.02:
        paste(img, PORC_G[boil(frame)], cx, cy, s, rot=rot, alpha=min(1.0, g))

def beam(img, x0, y0, ang, length=1500, spread=0.2, alpha=70):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k, (sp, a) in enumerate(((spread, alpha), (spread * 0.55, alpha + 30))):
        p1 = (x0 + length * math.cos(ang - sp), y0 + length * math.sin(ang - sp))
        p2 = (x0 + length * math.cos(ang + sp), y0 + length * math.sin(ang + sp))
        d.polygon([(x0, y0), p1, p2], fill=UV + (a,))
    img.alpha_composite(lay)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[4] - 0.12, starts[6] - 0.12, starts[7] - 0.12, DUR]
PX, PY, PS = 470, 900, 1.15

def s1(tl, frame, sd):        # HOOK: a UV beam sweeps over the porcupine on its branch and it lights up neon
    img = FOREST.copy()
    tx, ty = -60, 420
    ang = lerp(0.5, 0.74, ease(seg(tl, 0, 0.9))) + 0.03 * math.sin(tl * 2)
    g = lerp(0.55, 1.0, ease(seg(tl, 0, 0.9)))
    fuzz_pocket(img, 935, 800, frame, tl, shock=tl < 2.0)
    draw_porc(img, PX, PY + 4 * math.sin(tl * 2.5), PS, frame, g, tl)
    beam(img, tx, ty, ang, spread=0.16)
    paste(img, TORCH[boil(frame)], tx + 60, ty - 10, 1.0, rot=-math.degrees(ang))
    for k in range(6):
        qx, qy, qx1, qy1 = QUILLS[k * 7]
        wx, wy = ppt(PX, PY, PS, qx1, qy1)
        sparkle(img, wx, wy, 18 * g * abs(math.sin(tl * 3 + k)), color=(200, 255, 230))
    return camera(img, lerp(1.15, 1.0, ease(seg(tl, 0, sd))), 520, 900)

def s2(tl, frame, sd):        # ALL 20: little porcupine silhouettes light up one by one; the counter ticks to 20/20
    img = GRID_BG.copy()
    n_on = int(clamp((tl - 0.3) / max(0.2, (starts[3] - B[1]) - 0.3), 0, 1) * 20 + (1 if tl > 0.3 else 0))
    n_on = min(20, n_on)
    for i in range(20):
        r, c = divmod(i, 4)
        x, y = 210 + c * 220, 440 + r * 140
        if i < n_on:
            age = seg(tl, 0.3 + i * 0.001, 1e9)
            glow(img, x, y, 90, G_HEAD, 0.35)
            paste(img, MINI_G[boil(frame, off=i)], x, y, 0.85 * (1 + 0.15 * math.exp(-8 * max(0, tl - (0.3 + i * (starts[3] - B[1] - 0.3) / 20)))))
        else:
            paste(img, MINI_D[boil(frame, off=i)], x, y, 0.85)
    d = ImageDraw.Draw(img)
    d.text((540, 1120), f'{n_on}/20', font=font(FONT_CAP, 96), fill=G_QUILL if n_on == 20 else (230, 230, 250),
           anchor='mm', stroke_width=9, stroke_fill=OUT)
    if n_on == 20:
        for k in range(5):
            sparkle(img, 380 + k * 80, 1060 + 20 * (k % 2), 22 * math.sin(math.pi * seg(tl, starts[3] - B[1] + k * 0.06, starts[3] - B[1] + 0.7 + k * 0.06)))
    overlay(img, 'ALL 20 GLOWED', ease_back(seg(tl, starts[3] - B[1] - 0.05, starts[3] - B[1] + 0.25)), size=100)
    return img

def s3(tl, frame, sd):        # HEAD, then QUILLS: close-up; the head glows brightest, then the camera slides to the quill tips
    img = FOREST.copy()
    draw_porc(img, PX, PY, PS, frame, 1.0, tl)
    hx, hy = ppt(PX, PY, PS, 400, 236)
    glow(img, hx, hy, 230, G_HEAD, 0.35 * (0.8 + 0.2 * math.sin(tl * 6)))
    t5 = starts[5] - B[2]
    if tl > t5 - 0.2:
        for k, (x0, y0, x1, y1) in enumerate(QUILLS[:30:2]):
            wx, wy = ppt(PX, PY, PS, x1, y1)
            sparkle(img, wx, wy, 20 * abs(math.sin(tl * 4 + k)) * seg(tl, t5 - 0.2 + k * 0.03, t5 + 0.3 + k * 0.03), color=(170, 220, 255))
    qx, qy = ppt(PX, PY, PS, 220, 160)
    u = ease(seg(tl, t5 - 0.3, t5 + 0.5))
    img = camera(img, 1.9, lerp(hx, qx, u), lerp(hy, qy, u) + 60)
    if tl < t5 - 0.1:
        overlay(img, 'HEAD = BRIGHTEST', ease_back(seg(tl, 0.25, 0.55)), size=94)
    else:
        overlay(img, 'GREEN, BLUE TIPS', ease_back(seg(tl, t5 - 0.05, t5 + 0.25)), size=94)
    return img

SPOTS = [(250, 520), (640, 360), (880, 600), (420, 700), (980, 330)]

def s4_ang(t, sd):
    return lerp(-1.95, -0.55, ease(seg(t, 0.1, sd - 0.4)))

def s4(tl, frame, sd):        # UV FLASHLIGHT: a floating flashlight sweeps the dark treetops; glowing spots pop out of the leaves
    img = CANOPY.copy()
    tx, ty = 200, 1180
    ang = s4_ang(tl, sd)
    for k, (sx, sy) in enumerate(SPOTS):
        a = math.atan2(sy - ty, sx - tx)
        hit_t = next((i * 0.02 for i in range(int(sd / 0.02) + 1) if s4_ang(i * 0.02, sd) >= a - 0.12), None)
        if hit_t is not None and tl >= hit_t:
            u = ease_back(seg(tl, hit_t, hit_t + 0.3))
            glow(img, sx, sy, 110, G_HEAD, 0.6)
            paste(img, MINI_G[boil(frame, off=k)], sx, sy, 0.7 * u)
            sparkle(img, sx + 50, sy - 40, 18 * u)
    beam(img, tx, ty + 10 * math.sin(tl * 3), ang, length=1400, spread=0.17, alpha=60)
    paste(img, TORCH[boil(frame)], tx - 60 * math.cos(ang), ty + 10 * math.sin(tl * 3) - 60 * math.sin(ang), 1.1, rot=-math.degrees(ang))
    overlay(img, 'UV FLASHLIGHT', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s5(tl, frame, sd):        # STILL A MYSTERY: the glowing porcupine shrugs under a big glowing "?"; the Fuzz glows a little too
    img = FOREST.copy()
    bounce = abs(math.sin(tl * 4.4)) * 24 * seg(tl, 1.4, 1.8)
    fuzz_pocket(img, 935, 800, frame, tl, bounce=bounce, glowing=seg(tl, 0.8, 1.4))
    shrug = 16 * math.sin(math.pi * seg(tl, 0.4, 1.2))
    draw_porc(img, PX, PY - shrug, PS, frame, 1.0, tl, rot=4 * math.sin(math.pi * seg(tl, 0.4, 1.2)))
    u = ease_back(seg(tl, 0.15, 0.5))
    if u > 0.05:
        qx, qy = 520, 560 + 10 * math.sin(tl * 3)
        glow(img, qx, qy, 160, G_QUILL, 0.5 * u)
        ImageDraw.Draw(img).text((qx, qy), '?', font=font(FONT_CAP, max(8, int(220 * u))), fill=G_QUILL, anchor='mm',
                                 stroke_width=12, stroke_fill=OUT)
    overlay(img, 'STILL A MYSTERY', ease_back(seg(tl, 0.3, 0.6)), size=100)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.whoosh(0.6), 0.02, 0.35, -0.4), (A.sparkles(8, 0.8, 2400), 0.3, 0.35, 0), (A.wind(2.0), 0.1, 0.1, 0),
           (A.rustle(0.4), 1.6, 0.3, 0.5), (A.tick(400, 0.05, 0.4), 0.05, 0.3, -0.4)]
    span = max(0.2, starts[3] - B[1] - 0.3)
    for i in range(20):
        sfx.append((A.tick(1200 + 30 * i, 0.04, 0.4), B[1] + 0.3 + i * span / 20, 0.18, -0.5 + i * 0.05))
    sfx += [(A.chime(1318.5), starts[3], 0.35, 0), (A.sparkles(), starts[3] + 0.1, 0.3, 0)]
    sfx += [(A.whoosh(0.5, False), B[2] + 0.05, 0.3, 0), (A.chime(987.77), B[2] + 0.4, 0.2, 0),
            (A.whoosh(0.5), starts[5] - 0.2, 0.3, 0.2), (A.sparkles(9, 0.9, 2800), starts[5] + 0.1, 0.35, 0)]
    sfx += [(A.tick(500, 0.06, 0.5), B[3] + 0.05, 0.4, -0.5), (A.whoosh(1.2), B[3] + 0.2, 0.3, 0)]
    for k in range(5):
        sfx.append((A.pop(), B[3] + 0.6 + k * 0.6, 0.3, -0.4 + k * 0.2))
    sfx += [(A.pop(), B[4] + 0.2, 0.4, 0), (A.boing(), B[4] + 0.6, 0.25, -0.2), (A.chime(1046.5), B[4] + 1.0, 0.3, 0),
            (A.sparkles(), B[4] + 1.1, 0.25, 0.4)]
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
