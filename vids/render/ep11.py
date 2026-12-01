"""Ep 11 The Goblin Metal (standard ending): cobalt is named after the kobold, a mine goblin; nickel after a demon."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep11'
STYLE = 'lofi'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
HOOK = 'CURSED GOBLIN METAL'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.2, gaps={0: 0.28}, tail=2.0)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={})
END_TAG = starts[-1] + durs[-1] + 0.5

ROCK = (70, 62, 72)
ROCK_D = (46, 40, 50)
ORE = (70, 110, 220)
GOB = (132, 156, 110)
GOB_D = (96, 118, 80)
DEMON = (196, 70, 60)
PARCH = (240, 224, 186)

def overlay(img, text, u, y=270, size=100):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
def _mine():
    img = downsample(bg_canvas([(0, (34, 30, 40)), (0.6, (52, 44, 52)), (1, (40, 34, 40))],
                               glows=[(300, 760, 420, (255, 190, 110), 0.35)]), W, H)
    d = ImageDraw.Draw(img)
    rng = random.Random(3)
    d.polygon([(0, 0), (W, 0), (W, 380), (820, 440), (520, 400), (260, 460), (0, 400)], fill=ROCK_D)
    d.polygon([(0, 1260), (300, 1200), (700, 1230), (W, 1190), (W, H), (0, H)], fill=ROCK_D)
    for _ in range(40):
        x, y = rng.uniform(0, W), rng.uniform(420, 1200)
        r = rng.uniform(10, 26)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=ROCK)
    # wooden support beams
    for x in (110, 970):
        d.rectangle([x - 28, 380, x + 28, 1260], fill=(120, 84, 52), outline=OUT, width=5)
    d.rectangle([60, 360, 1020, 410], fill=(120, 84, 52), outline=OUT, width=5)
    return img
MINE = _mine()

def _parchment():
    img = downsample(bg_canvas([(0, (60, 46, 40)), (1, (40, 30, 28))]), W, H)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([90, 470, 990, 1220], 30, fill=PARCH, outline=OUT, width=7)
    for k in range(5):
        y = 520 + k * 150
        d.line([(130, y), (950, y + 6)], fill=(226, 206, 166), width=3)
    return img
PARCHMENT = _parchment()

def _lab():
    img = downsample(bg_canvas([(0, (46, 42, 64)), (1, (30, 28, 44))], glows=[(540, 900, 600, (110, 90, 150), 0.45)]), W, H)
    return img
LAB = _lab()

# ------------------------------------------------------------ sprites
def goblin(pen, grin=True):           # canvas 360x380
    pen.ell(180, 270, 92, 88, fill=GOB, w=5)                                 # body
    pen.poly([(90, 120), (20, 70), (100, 160)], GOB, w=4.5)                   # ears
    pen.poly([(270, 120), (340, 70), (260, 160)], GOB, w=4.5)
    pen.ell(180, 140, 92, 78, fill=GOB, w=5)                                  # head
    pen.ell(146, 128, 20, 22, fill=(250, 236, 120), w=3.5); pen.dot(150, 132, 8, OUT)
    pen.ell(214, 128, 20, 22, fill=(250, 236, 120), w=3.5); pen.dot(210, 132, 8, OUT)
    pen.poly([(166, 150), (180, 176), (194, 150)], GOB_D, w=3)               # nose
    if grin:
        pen.line([(130, 186), (155, 200), (180, 204), (205, 200), (230, 186)], OUT, 5)
        for x in (150, 170, 190, 210):
            pen.poly([(x - 6, 197), (x + 6, 197), (x, 207)], (250, 246, 236), w=2, amp=0.2)
    pen.ell(180, 290, 48, 40, fill=GOB_D, outline=None, amp=0.4)             # belly
    pen.poly(capsule(130, 340, 118, 372, 18), GOB_D, w=4)                     # feet
    pen.poly(capsule(230, 340, 242, 372, 18), GOB_D, w=4)

def demon(pen):                      # canvas 300x320
    pen.poly([(90, 90), (70, 20), (120, 76)], (240, 230, 210), w=4)           # horns
    pen.poly([(210, 90), (230, 20), (180, 76)], (240, 230, 210), w=4)
    pen.ell(150, 210, 80, 82, fill=DEMON, w=5)
    pen.ell(150, 120, 74, 62, fill=DEMON, w=5)
    pen.dot(124, 112, 11, (255, 236, 120)); pen.dot(176, 112, 11, (255, 236, 120))
    pen.dot(126, 114, 5, OUT); pen.dot(174, 114, 5, OUT)
    pen.line([(118, 150), (150, 162), (182, 150)], OUT, 4)
    pen.line([(220, 240), (268, 270), (282, 230)], OUT, 5)
    pen.poly([(272, 222), (296, 224), (284, 244)], DEMON, w=3)

def miner(pen):                      # canvas 320x520
    pen.poly(capsule(160, 230, 160, 420, 78), (120, 86, 60), w=5)            # body (coat)
    pen.ell(160, 140, 66, 70, fill=(236, 196, 160), w=5)                      # face
    pen.poly([(84, 120), (236, 120), (220, 70), (100, 70)], (90, 70, 56), w=5)  # cap
    pen.poly(rrect(146, 30, 174, 72, 6), (250, 240, 220), w=3)                 # candle
    pen.ell(160, 22, 9, 14, fill=(255, 200, 90), outline=None, amp=0.3)
    pen.dot(136, 146, 7, OUT); pen.dot(184, 146, 7, OUT)
    pen.line([(140, 182), (160, 176), (180, 182)], OUT, 4)                     # frown-ish
    pen.poly(capsule(120, 430, 116, 500, 26), (70, 56, 46), w=4)
    pen.poly(capsule(200, 430, 204, 500, 26), (70, 56, 46), w=4)

def pickaxe(pen):                    # canvas 300x300 (pivot near the bottom)
    pen.line([(150, 280), (150, 70)], (140, 100, 66), 14)
    pen.poly([(40, 90), (150, 40), (260, 90), (150, 70)], (170, 176, 190), w=4)

def ore(pen):                        # canvas 220x180
    pen.poly([(20, 120), (60, 40), (140, 20), (200, 70), (190, 150), (90, 165)], (110, 120, 140), w=5)
    for (x, y) in ((80, 70), (130, 60), (150, 120), (100, 120)):
        pen.poly([(x - 14, y), (x, y - 16), (x + 14, y), (x, y + 16)], ORE, w=2.5, amp=0.3)

def furnace(pen):                    # canvas 420x460
    pen.poly([(40, 440), (40, 200), (120, 70), (300, 70), (380, 200), (380, 440)], (160, 92, 70), w=6)
    for y in range(110, 440, 50):
        pen.line([(52, y), (368, y)], (120, 66, 52), 3, amp=0.5)
    pen.poly(rrect(140, 300, 280, 430, 40), (40, 20, 20), w=5)
    pen.ell(210, 380, 50, 36, fill=(255, 150, 60), outline=None, amp=0.8)
    pen.poly(rrect(170, 0, 250, 80, 6), (130, 76, 60), w=5)

GOBLIN = [make_sprite(360, 380, goblin, seed=s) for s in (1, 2, 3)]
DEMON_S = [make_sprite(300, 320, demon, seed=s) for s in (1, 2, 3)]
MINER = [make_sprite(320, 520, miner, seed=s) for s in (1, 2, 3)]
PICK = make_sprite(300, 300, pickaxe, seed=4)
ORE_S = [make_sprite(220, 180, ore, seed=s) for s in (1, 2, 3)]
FURNACE = make_sprite(420, 460, furnace, seed=5)
FUZZ_S = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def ore_vein(img, t, x0=300, y0=1080):
    d = ImageDraw.Draw(img)
    pts = [(x0 - 260, y0 + 40), (x0 - 120, y0 - 10), (x0, y0 + 30), (x0 + 160, y0 - 20), (x0 + 330, y0 + 20)]
    d.line(pts, fill=ORE, width=26)
    glow(img, x0 + 20, y0, 260, (90, 140, 255), 0.35 + 0.1 * math.sin(t * 3))

def smoke(img, t, x, y, n=7, col=(130, 200, 110), a=0.55, spread=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        u = (t * 0.35 + k / n) % 1.0
        r = 60 + 160 * u
        cx = x + spread * 90 * math.sin(k * 1.7 + t) * u
        cy = y - 700 * u
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (int(255 * a * (1 - u)),))
    img.alpha_composite(lay)

B = [0] + [starts[i] - 0.12 for i in (1, 2, 3, 4, 5)] + [DUR]

def s1(tl, frame, sd):                    # goblin grinning on a glowing ore vein (hook)
    img = MINE.copy()
    ore_vein(img, tl)
    swing = math.sin(tl * 5)
    paste(img, GOBLIN[boil(frame)], 560, 900 + 6 * math.sin(tl * 2.5), 1.25, rot=4 * swing)
    for k in range(6):
        u = (tl * 0.5 + k / 6) % 1
        sparkle(img, 200 + k * 140, 1060 + 20 * math.sin(k), 20 * math.sin(math.pi * u))
    return camera(img, lerp(1.0, 1.06, ease(seg(tl, 0, sd))), 560, 950)

def s2(tl, frame, sd):                    # miners swinging picks at a shiny ore
    img = MINE.copy()
    for k, (x, ph) in enumerate(((300, 0.0), (760, 0.5))):
        a = math.sin((tl + ph) * 6)
        paste(img, MINER[(boil(frame) + k) % 3], x, 900, 0.95, flip=k == 1)
        paste(img, PICK, x + (110 if k == 0 else -110), 760, 0.9, rot=(-35 + 45 * a) * (1 if k == 0 else -1))
        if a > 0.92:
            sparkle(img, x + (180 if k == 0 else -180), 1060, 30)
    paste(img, ORE_S[boil(frame)], 540, 1120, 0.9 + 0.05 * math.sin(tl * 4))
    overlay(img, 'GERMAN MINES', ease_back(seg(tl, 0.3, 0.6), 2.0))
    return img

def s3(tl, frame, sd):                    # no silver -> furnace with green fumes, goblin in the smoke
    t_f = starts[2] - B[2] + 1.35
    img = MINE.copy()
    if tl < t_f:
        u = seg(tl, 0.2, 0.9)
        paste(img, ORE_S[boil(frame)], 540, 900 + 40 * u, 1.6, sy=lerp(1.0, 0.5, ease(u)))
        for k in range(8):
            ang = k * 0.8
            paste(img, ORE_S[(boil(frame) + k) % 3], 540 + 200 * u * math.cos(ang), 920 + 120 * u * math.sin(ang) + 300 * u * u, 0.25)
        overlay(img, 'NO SILVER', ease_back(seg(tl, 0.2, 0.5), 2.0))
    else:
        tt = tl - t_f
        paste(img, FURNACE, 540, 1000, 1.2)
        smoke(img, tt, 540, 800, spread=1.4)
        gu = seg(tt, 0.5, 1.2)
        if gu > 0:
            g = GOBLIN[boil(frame)].copy()
            arr = g.split()[3].point(lambda v: int(v * 0.45 * gu))
            g.putalpha(arr)
            paste(img, g, 540 + 30 * math.sin(tt * 2), 560, 1.4)
        overlay(img, 'POISON FUMES', ease_back(seg(tt, 0.1, 0.4), 2.0))
    return img

def s4(tl, frame, sd):                    # the kobold, big
    img = MINE.copy()
    ore_vein(img, tl, 540, 1150)
    u = ease_back(seg(tl, 0.1, 0.6), 1.6)
    paste(img, GOBLIN[boil(frame)], 540, 900, max(0.05, 1.7 * u), rot=3 * math.sin(tl * 4))
    glow(img, 470, 770, 60, (250, 236, 120), 0.4 * u); glow(img, 610, 770, 60, (250, 236, 120), 0.4 * u)
    overlay(img, 'THE KOBOLD', ease_back(seg(tl, 0.9, 1.2), 2.0))
    return img

def s5(tl, frame, sd):                    # parchment: KOBOLD -> COBALT, KUPFERNICKEL -> NICKEL
    img = PARCHMENT.copy()
    d = ImageDraw.Draw(img)
    t2 = starts[4] - B[4] + 1.6
    def write(text, x, y, u, size, col=(60, 40, 30)):
        if u <= 0: return
        n = max(1, int(len(text) * u))
        d.text((x, y), text[:n], font=font(FONT_CAP, size), fill=col, anchor='lm')
    write('KOBOLD', 150, 620, seg(tl, 0.1, 0.6), 84)
    write('>  COBALT', 520, 620, seg(tl, 0.6, 1.0), 84, (40, 80, 190))
    paste(img, GOBLIN[boil(frame)], 860, 820, 0.55 * ease_back(seg(tl, 0.4, 0.8), 1.6) + 0.01)
    write('KUPFERNICKEL', 150, 1000, seg(tl, t2, t2 + 0.6), 64)
    write('>  NICKEL', 640, 1000, seg(tl, t2 + 0.5, t2 + 0.9), 64, (150, 60, 50))
    paste(img, DEMON_S[boil(frame)], 860, 1140, 0.5 * ease_back(seg(tl, t2 + 0.6, t2 + 1.0), 1.6) + 0.01)
    return img

def tile(img, x, y, sym, name, num, col):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 150, y - 170, x + 150, y + 170], 22, fill=col, outline=OUT, width=7)
    d.text((x - 120, y - 140), str(num), font=font(FONT_CAP, 46), fill=OUT, anchor='la')
    d.text((x, y - 10), sym, font=font(FONT_CAP, 170), fill=OUT, anchor='mm')
    d.text((x, y + 120), name, font=font(FONT_CAP, 44), fill=OUT, anchor='mm')

def s6(tl, frame, sd):                    # goblin + demon sitting on their element tiles; the Fuzz backs away
    img = LAB.copy()
    tile(img, 330, 1060, 'Co', 'COBALT', 27, (150, 176, 240))
    tile(img, 750, 1060, 'Ni', 'NICKEL', 28, (230, 170, 150))
    sw = math.sin(tl * 5)
    paste(img, GOBLIN[boil(frame)], 330, 770, 0.85, rot=4 * sw)
    paste(img, DEMON_S[boil(frame)], 750, 790, 0.85, rot=-4 * sw)
    fu = seg(tl, 0.5, 2.0)
    paste(img, (FUZZ_W if fu < 0.9 else FUZZ_S)[boil(frame)], lerp(540, 980, ease(fu)), 600, 0.6, rot=-8 * math.sin(tl * 9) * (1 - fu))
    overlay(img, 'MINING WAS HAUNTED', ease_back(seg(tl, starts[5] - B[5] + 2.6, starts[5] - B[5] + 2.9), 2.0), size=92)
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5, s6])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.tick(900, 0.06, 0.6), 0.4 + k * 1.3, 0.25, 0.3) for k in range(3)]          # drips
    sfx += [(A.rustle(0.3), 0.2, 0.3, -0.3)]
    for k in range(5):
        sfx.append((A.thud(), B[1] + 0.3 + k * 0.52, 0.35, (-1) ** k * 0.4))               # pick clinks
        sfx.append((A.tick(2200, 0.04, 0.5), B[1] + 0.32 + k * 0.52, 0.3, (-1) ** k * 0.4))
    t_f = starts[2] + 1.35 - 0.12
    sfx += [(A.thud(), B[2] + 0.4, 0.4, 0), (A.wind(1.8), t_f, 0.45, 0), (A.whoosh(1.0), t_f + 0.2, 0.4, 0)]
    sfx += [(A.chime(220.0), B[3] + 0.2, 0.3, 0), (A.sparkles(), B[3] + 0.6, 0.3, 0)]
    sfx += [(A.scribble(0.7), B[4] + 0.15, 0.4, -0.2), (A.scribble(0.7), starts[4] + 1.5, 0.4, 0.2)]
    sfx += [(A.pop(), B[5] + 0.3, 0.4, 0), (A.boing(), B[5] + 1.6, 0.35, 0.4)]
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
