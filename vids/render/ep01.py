"""Ep 01 The Magpie Myth (loop): in a University of Exeter study, magpies avoided both shiny and matt-painted objects
placed next to their food; in 64 field tests they touched a shiny object twice and dropped it at once. The researchers
think we only notice the rare shiny pickup.
Source: Shephard, Lea & Hempel de Ibarra, Animal Cognition (2014); Exeter release Aug 16, 2014; Science News Aug 26, 2014."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep01'
STYLE = 'lofi'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, gaps={0: 0.12},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["DON'T", 'STEAL'], 1: ['SCARED'], 2: ['SHINY', 'PAINTED'],
                                                    3: ['BOTH.', 'NEW'], 4: ['64', 'TWICE,'], 5: ['NOTICE'],
                                                    6: ['RELAX:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NOT A THIEF.'

BLK = (34, 32, 42)
WHT = (246, 244, 238)
TEAL = (52, 120, 130)
TEAL_L = (90, 170, 170)
BEAK = (40, 38, 46)
MOSS = (104, 140, 84)
MOSS_D = (70, 104, 62)
BARK = (110, 82, 62)
BARK_D = (82, 60, 46)
SILVER = (214, 220, 230)
SILVER_D = (150, 160, 176)
BLUE = (70, 110, 190)
NUT = (190, 140, 84)
NUT_D = (150, 104, 60)
DENIM = (78, 110, 160)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _forest():
    img = bg_canvas([(0, (150, 186, 170)), (0.55, (196, 210, 176)), (1, (150, 170, 120))],
                    glows=[(820, 380, 520, (255, 240, 200), 0.5)])
    def fn(pen):
        for x, w_ in ((80, 120), (980, 150), (700, 70)):
            pen.poly([(x - w_ / 2, -20), (x + w_ / 2, -20), (x + w_ / 2 + 10, 1300), (x - w_ / 2 - 10, 1300)],
                     (120, 140, 120), outline=(90, 108, 92), w=4, amp=1.0)              # far trunks
        pen.poly([(-40, 1180), (300, 1140), (700, 1170), (1120, 1130), (1120, 1960), (-40, 1960)], MOSS, w=6, amp=1.6)
        rng = random.Random(5)
        for _ in range(60):
            x, y = rng.uniform(0, 1080), rng.uniform(1170, 1900)
            pen.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(14, 30))], MOSS_D, 3, amp=0.3)
        # mossy branch
        pen.poly([(-40, 760), (420, 800), (820, 790), (840, 830), (420, 850), (-40, 830)], BARK, w=6, amp=1.2)
        for x in (60, 200, 340, 520, 680):
            pen.ell(x, 790, 60, 18, fill=MOSS, w=4, amp=0.8)
        pen.line([(620, 800), (720, 720), (760, 690)], BARK_D, 9, amp=0.6)
    return make_sprite(W, H, fn, seed=3, base=img)
FOREST = _forest()

def _clearing():
    img = bg_canvas([(0, (170, 200, 180)), (0.5, (206, 220, 186)), (1, (150, 176, 120))],
                    glows=[(540, 600, 600, (255, 246, 210), 0.45)])
    def fn(pen):
        pen.poly([(-40, 900), (400, 870), (800, 890), (1120, 860), (1120, 1960), (-40, 1960)], (126, 160, 96), w=6, amp=1.6)
        rng = random.Random(8)
        for _ in range(80):
            x, y = rng.uniform(0, 1080), rng.uniform(900, 1900)
            pen.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(14, 30))], MOSS_D, 3, amp=0.3)
        for x in (120, 960):
            pen.poly([(x - 60, -20), (x + 60, -20), (x + 70, 900), (x - 70, 900)], (120, 140, 120), outline=(90, 108, 92), w=4)
    return make_sprite(W, H, fn, seed=4, base=img)
CLEARING = _clearing()

STAGE_L = downsample(bg_canvas([(0, (60, 40, 50)), (1, (40, 28, 36))], glows=[(270, 900, 420, (255, 222, 150), 0.65)]), W, H)
DARK = downsample(bg_canvas([(0, (18, 20, 30)), (1, (12, 14, 22))]), W, H)

# ------------------------------------------------------------ sprites
def magpie(pen, mood='calm', carry=None):        # canvas 560x440, facing right; feet around y 400
    # long tail to the left
    pen.poly([(220, 250), (40, 330), (20, 360), (60, 360), (240, 290)], TEAL, w=5, amp=0.8)
    pen.line([(200, 270), (50, 340)], TEAL_L, 4, amp=0.4)
    # body
    pen.ell(270, 250, 120, 86, fill=BLK, w=6, amp=0.8)
    pen.ell(300, 290, 84, 54, fill=WHT, outline=None, amp=0.6)                 # white belly
    if mood == 'flap':                                                           # wings up, startled
        pen.poly([(230, 220), (130, 70), (190, 90), (250, 60), (290, 200)], BLK, w=5, amp=0.8)
        pen.poly([(200, 170), (160, 100), (230, 110)], WHT, outline=None, amp=0.4)
        pen.poly([(300, 210), (400, 60), (400, 120), (440, 110), (340, 230)], BLK, w=5, amp=0.8)
        pen.poly([(350, 170), (395, 100), (400, 150)], TEAL, outline=None, amp=0.3)
    else:
        pen.poly([(180, 230), (330, 210), (320, 270), (190, 280)], BLK, w=5, amp=0.6)   # folded wing
        pen.poly([(200, 236), (300, 222), (296, 248), (206, 254)], WHT, outline=None, amp=0.4)
        pen.poly([(240, 268), (316, 260), (312, 276), (246, 282)], TEAL, outline=None, amp=0.3)
    # head
    pen.ell(390, 180, 62, 58, fill=BLK, w=6, amp=0.6)
    pen.poly([(440, 170), (510, 186), (442, 200)], BEAK, w=5, amp=0.3)
    if mood in ('flap', 'nervous'):
        pen.ell(404, 166, 20, 20, fill=(255, 255, 255), w=3, amp=0.2); pen.dot(408, 168, 8, OUT)
        pen.line([(384, 136), (420, 128)], (200, 200, 210), 4, amp=0.2)
    else:
        pen.ell(404, 168, 15, 15, fill=(255, 255, 255), w=3, amp=0.2); pen.dot(408, 168, 7, OUT)
        pen.dot(411, 164, 3, (255, 255, 255))
    # legs
    pen.line([(260, 330), (250, 400)], BLK, 6, amp=0.2); pen.line([(300, 330), (306, 400)], BLK, 6, amp=0.2)
    pen.line([(232, 402), (270, 402)], BLK, 5, amp=0.2); pen.line([(290, 402), (326, 402)], BLK, 5, amp=0.2)
    if carry == 'ring':
        pen.ell(520, 206, 26, 26, fill=None, outline=OUT, w=13, amp=0.2)
        pen.ell(520, 206, 26, 26, fill=None, outline=SILVER, w=7, amp=0.2)
    elif carry == 'twig':
        pen.line([(470, 196), (550, 180)], BARK, 8, amp=0.4); pen.line([(530, 184), (548, 160)], BARK, 6, amp=0.3)
MAG = [make_sprite(560, 440, magpie, seed=s) for s in (1, 2, 3)]
MAG_N = [make_sprite(560, 440, lambda p: magpie(p, 'nervous'), seed=s) for s in (1, 2, 3)]
MAG_F = [make_sprite(560, 440, lambda p: magpie(p, 'flap'), seed=s) for s in (1, 2, 3)]
MAG_R = [make_sprite(560, 440, lambda p: magpie(p, 'calm', 'ring'), seed=s) for s in (1, 2, 3)]
MAG_T = [make_sprite(560, 440, lambda p: magpie(p, 'calm', 'twig'), seed=s) for s in (1, 2, 3)]

def ring(pen):                                    # canvas 160x120, silver band lying at an angle
    pen.ell(80, 64, 56, 30, fill=None, outline=OUT, w=20, amp=0.3)
    pen.ell(80, 64, 56, 30, fill=None, outline=SILVER, w=11, amp=0.3)
    pen.line([(40, 50), (70, 38)], (255, 255, 255), 5, amp=0.1)
RING = [make_sprite(160, 120, ring, seed=s) for s in (1, 2, 3)]

def pile(pen, kind):                              # canvas 300x180
    rng = random.Random({'nuts': 1, 'shiny': 2, 'blue': 3}[kind])
    for i in range(14):
        x = 150 + rng.uniform(-110, 110) * (1 - i / 20)
        y = 150 - (i // 4) * 26 + rng.uniform(-6, 6)
        if kind == 'nuts':
            pen.ell(x, y, 22, 16, rot=rng.uniform(-30, 30), fill=NUT, w=4, amp=0.4)
            pen.line([(x - 8, y), (x + 8, y)], NUT_D, 3, amp=0.2)
        else:
            c, cd = (SILVER, SILVER_D) if kind == 'shiny' else (BLUE, (50, 80, 150))
            if i % 2:
                pen.ell(x, y, 18, 12, fill=None, outline=OUT, w=10, amp=0.2)
                pen.ell(x, y, 18, 12, fill=None, outline=c, w=5, amp=0.2)
            else:
                a = rng.uniform(-0.6, 0.6)
                pen.line([(x - 22 * math.cos(a), y - 22 * math.sin(a)), (x + 22 * math.cos(a), y + 22 * math.sin(a))], OUT, 13, amp=0.1)
                pen.line([(x - 22 * math.cos(a), y - 22 * math.sin(a)), (x + 22 * math.cos(a), y + 22 * math.sin(a))], c, 7, amp=0.1)
                pen.dot(x + 24 * math.cos(a), y + 24 * math.sin(a), 9, cd)
NUTS = [make_sprite(300, 180, lambda p: pile(p, 'nuts'), seed=s) for s in (1, 2, 3)]
SHINY = [make_sprite(300, 180, lambda p: pile(p, 'shiny'), seed=s) for s in (1, 2, 3)]
BLUEP = [make_sprite(300, 180, lambda p: pile(p, 'blue'), seed=s) for s in (1, 2, 3)]

def board(pen):                                   # canvas 620x420 chalkboard
    pen.poly(rrect(20, 20, 600, 400, 18), (150, 108, 70), w=6, amp=0.6)
    pen.poly(rrect(50, 50, 570, 370, 10), (46, 62, 58), w=4, amp=0.5)
    pen.text((310, 110), '64 TESTS', 70, (236, 236, 226))
    for k in range(13):                                                         # faint tally: 12 groups of 5 + 4 = 64
        row, col = divmod(k, 7)
        x = 84 + col * 66
        y = 160 + row * 70
        n = 4 if k == 12 else 4
        for j in range(n):
            pen.line([(x + j * 9, y), (x + j * 9, y + 50)], (150, 166, 160), 3, amp=0.4)
        if k < 12:
            pen.line([(x - 6, y + 42), (x + 34, y + 6)], (150, 166, 160), 3, amp=0.4)
    pen.text((200, 330), 'SHINY TOUCHED:', 40, (236, 236, 226))
BOARD = [make_sprite(620, 420, board, seed=s) for s in (1, 2, 3)]

def critter(pen, col):                            # canvas 120x120: tiny round forest mouse, gasping
    pen.ell(36, 30, 18, 18, fill=col, w=4, amp=0.3); pen.ell(84, 30, 18, 18, fill=col, w=4, amp=0.3)
    pen.ell(60, 70, 44, 40, fill=col, w=5, amp=0.4)
    pen.dot(46, 62, 6, OUT); pen.dot(74, 62, 6, OUT)
    pen.ell(60, 88, 8, 10, fill=OUT, outline=None, amp=0.1)
CRIT = [[make_sprite(120, 120, lambda p, c=c: critter(p, c), seed=s) for s in (1, 2, 3)]
        for c in ((200, 170, 150), (170, 150, 140), (220, 190, 160))]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def cricket(img, x, y, t):
    d = ImageDraw.Draw(img)
    a = 0.5 + 0.5 * math.sin(t * 12)
    d.text((x, y), '~', font=font(FONT_CAP, 46), fill=(120, 130, 160), anchor='mm')
    if a > 0.6:
        d.text((x + 30, y - 20), 'chirp', font=font(FONT_HAND, 40), fill=(130, 140, 170), anchor='mm')

# ------------------------------------------------------------ the loop pose (hook scene)
MX, MY = 400, 640
RX, RY = 720, 1150
def hook_scene(p, frame):
    img = FOREST.copy()
    lean = 6 * math.sin(p * 1.7)                                  # leaning back from the ring, nervous bob
    paste(img, RING[boil(frame)], RX, RY, 1.35)
    glow(img, RX, RY - 6, 60, (255, 250, 220), 0.35 + 0.15 * math.sin(p * 3))
    sparkle(img, RX - 34, RY - 22, 22 * abs(math.sin(p * 2.3)))
    sparkle(img, RX + 40, RY - 4, 16 * abs(math.sin(p * 2.3 + 1.3)))
    paste(img, MAG_N[boil(frame)], MX - 6 * abs(math.sin(p * 1.7)), MY + 4 * math.sin(p * 3.1), 1.15, rot=lean - 4)
    paste(img, FUZZ_W[boil(frame)], 920, 1110 + 6 * math.sin(p * 4.5), 0.46)
    paste(img, POCKET[boil(frame)], 920, 1180, 0.62)
    return img

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, starts[6] - 0.12, DUR]

def s1(tl, frame, sd):        # HOOK: a magpie on a mossy branch eyes a glittering ring below and leans away
    img = hook_scene(tl, frame)
    return camera(img, 1.0 + 0.06 * ease(seg(tl, 1.0, sd)), 540, 900)

def s2(tl, frame, sd):        # SHINY VS PAINTED: nuts in the middle, shiny pile one side, blue pile the other; a magpie hops in
    img = CLEARING.copy()
    paste(img, SHINY[boil(frame)], 230, 1080, 1.0)
    paste(img, NUTS[boil(frame)], 540, 1100, 1.0)
    paste(img, BLUEP[boil(frame)], 850, 1080, 1.0)
    for k in range(3):
        sparkle(img, 180 + k * 50, 1050 - 20 * k, 16 * abs(math.sin(tl * 3 + k)))
    hop = seg(tl, 0.4, sd - 0.2)
    x = lerp(-200, 500, ease_out(hop))
    y = 900 - 60 * abs(math.sin(hop * math.pi * 3))
    paste(img, MAG[boil(frame)], x, y, 0.85)
    overlay(img, 'SHINY VS PAINTED', ease_back(seg(tl, 0.15, 0.45)), size=92)
    return img

def s3(tl, frame, sd):        # AVOIDED BOTH: leans to the shiny pile, flaps back; then the blue pile, same
    img = CLEARING.copy()
    paste(img, SHINY[boil(frame)], 230, 1080, 1.0)
    paste(img, NUTS[boil(frame)], 540, 1100, 1.0)
    paste(img, BLUEP[boil(frame)], 850, 1080, 1.0)
    half = sd / 2
    side = 0 if tl < half else 1
    lt = tl - side * half
    toward = ease(seg(lt, 0.0, half * 0.45))
    back = ease_out(seg(lt, half * 0.45, half * 0.75))
    flap = half * 0.45 < lt < half * 0.85
    tx = 330 if side == 0 else 700
    x = lerp(540, tx, toward * (1 - back))
    spr = MAG_F if flap else MAG_N
    paste(img, spr[boil(frame)], x, 900 - 50 * back * (1 - seg(lt, half * 0.75, half)), 0.85, flip=(side == 0))
    if flap:
        img = shake(img, 4, frame)
    overlay(img, 'AVOIDED BOTH', ease_back(seg(tl, 0.15, 0.45)))
    return img

def s4(tl, frame, sd):        # 2 IN 64: tally board, two ring marks pop on; the magpie picks up a ring and drops it
    img = CLEARING.copy()
    paste(img, BOARD[boil(frame)], 540, 640, 1.2)
    for k in range(2):
        u = ease_back(seg(tl, 0.6 + k * 0.5, 0.9 + k * 0.5))
        if u > 0.02:
            paste(img, RING[boil(frame, off=k)], 730 + k * 90, 640 + (330 - 210) * 1.2, 0.6 * u)
    # pick up, then drop
    up = seg(tl, 1.4, 2.0)
    drop = seg(tl, 2.2, 2.6)
    holding = 1.4 < tl < 2.2
    paste(img, (MAG_R if holding else MAG)[boil(frame)], 420, 1040, 0.85)
    if not holding:
        ry = 1135 if tl < 1.4 else lerp(1000, 1135, ease_in(drop))
        paste(img, RING[boil(frame)], 690, ry, 0.7, rot=40 * drop)
    overlay(img, '2 IN 64', ease_back(seg(tl, 0.15, 0.45)), size=120)
    return img

def s5(tl, frame, sd):        # WE NOTICE SHINY: split frame, spotlight + gasping critters vs twig in the dark
    img = DARK.copy()
    left = STAGE_L.crop((0, 0, 540, H))
    img.paste(left, (0, 0))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon([(200, 300), (340, 300), (520, 1180), (20, 1180)], fill=(255, 240, 190, 50))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.line([(540, 0), (540, H)], fill=OUT, width=8)
    paste(img, MAG_R[boil(frame)], 260, 960, 0.8)
    sparkle(img, 420, 880, 26 * abs(math.sin(tl * 3)))
    for k in range(3):
        g = ease_back(seg(tl, 0.3 + k * 0.15, 0.6 + k * 0.15))
        paste(img, CRIT[k][boil(frame, off=k)], 90 + k * 160, 1180 - 20 * abs(math.sin(tl * 5 + k)), 0.9 * max(0.05, g))
    paste(img, MAG_T[boil(frame)], 800, 960, 0.8, alpha=0.72)
    cricket(img, 820, 1170, tl)
    overlay(img, 'WE NOTICE SHINY', ease_back(seg(tl, 0.15, 0.45)), size=96)
    return img

def s6(tl, frame, sd):        # RELAX: back on the mossy branch; settles onto exactly frame 0
    p = tl - sd
    img = hook_scene(p, frame)
    overlay(img, 'RELAX', ease_back(seg(tl, 0.15, 0.45)) * (1 - ease(seg(tl, sd - 0.9, sd - 0.55))), size=120)
    return camera(img, lerp(1.12, 1.0, ease(seg(tl, 0.0, sd - 0.3))), 540, 900)

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.35, 0.5), (A.sparkles(), 0.2, 0.25, 0.3), (A.flutter(0.5), 1.4, 0.25, -0.2)]
    sfx += [(A.sparkles(), B[1] + 0.3, 0.2, -0.4)]
    for k in range(3):
        sfx.append((A.tick(420, 0.06, 0.5), B[1] + 0.6 + k * 0.45, 0.3, -0.4 + k * 0.2))
    h = (B[3] - B[2]) / 2
    sfx += [(A.flutter(0.8), B[2] + h * 0.45, 0.45, -0.3), (A.flutter(0.8), B[2] + h * 1.45, 0.45, 0.3)]
    sfx += [(A.scribble(0.5), B[3] + 0.6, 0.3, 0.3), (A.scribble(0.5), B[3] + 1.1, 0.3, 0.4),
            (A.tick(1800, 0.05, 0.5), B[3] + 2.6, 0.35, 0.2), (A.tick(1500, 0.05, 0.4), B[3] + 2.7, 0.25, 0.2)]
    sfx += [(A.crowd(1.2), B[4] + 0.3, 0.25, -0.5), (A.tick(4200, 0.03, 0.3), B[4] + 1.0, 0.15, 0.6),
            (A.tick(4200, 0.03, 0.3), B[4] + 1.15, 0.15, 0.6), (A.tick(4200, 0.03, 0.3), B[4] + 1.9, 0.15, 0.6)]
    sfx += [(A.rustle(0.5), B[5] + 0.1, 0.3, 0.2), (A.sparkles(), DUR - 0.4, 0.2, 0.3)]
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
