"""Ep 49 Wet Paws (standard): raccoons dunk and rub food in water, but washing has never been documented in wild raccoons
(NWF); their front paws are very sensitive and more so underwater (PBS Nature), so the dunk-and-rub is likely about
touch. The species name lotor means "the washer" (San Diego Zoo). Sources: National Wildlife Federation, "Raccoons: A League
of Their Own" (2014); PBS Nature, "Raccoon Nation: Raccoon Fact Sheet" (2012); San Diego Zoo Wildlife Alliance."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep49'
STYLE = 'folk'
FORMAT = 'standard'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.26, gaps={0: 0.14, 1: 0.32, 2: 0.3, 3: 0.3, 4: 0.3, 5: 0.36},
                                    tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ["AREN'T", 'WASHING'], 1: ['FEEL'], 2: ['"THE', 'WASHER."'],
                                                    3: ['NEVER'], 4: ['SENSITIVE,', 'WATER.'], 5: ['FEELING'], 6: ['PAT-DOWN.']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.52
HOOK = 'NOT WASHING IT'

FUR = (156, 154, 164)
FUR_D = (112, 110, 124)
FUR_L = (206, 204, 210)
MASK = (40, 36, 46)
WHITE = (240, 236, 228)
PAWC = (72, 64, 74)
PINK = (222, 150, 160)
GRAPE = (130, 80, 150)
WATER = (70, 110, 150)
BANK = (92, 110, 70)
BANK_D = (70, 86, 56)
DENIM = (78, 110, 160)
PAPER = (248, 238, 214)
CRAY = (204, 90, 70)

def overlay(img, text, u, y=270, size=104):
    if u <= 0.02: return
    ImageDraw.Draw(img).text((540, y), text, font=font(FONT_CAP, int(size * u)), fill=HL,
                             anchor='mm', stroke_width=11, stroke_fill=OUT)

# ------------------------------------------------------------ backgrounds
WL = 1060                                            # water line
def _creek():
    img = bg_canvas([(0, (24, 30, 64)), (0.4, (56, 62, 108)), (0.55, (90, 90, 130)), (1, (40, 56, 80))],
                    glows=[(800, 330, 300, (220, 226, 255), 0.35)])
    def fn(pen):
        rng = random.Random(3)
        for _ in range(40):
            pen.dot(rng.uniform(10, 1070), rng.uniform(40, 700), rng.uniform(2, 5), (240, 240, 220))
        pen.ell(800, 330, 70, 70, fill=(246, 240, 214), outline=None, amp=0.4)                            # moon
        for x in range(-40, 1140, 150):                                                                    # far trees
            h = 200 + 80 * math.sin(x * 0.7)
            pen.poly([(x - 90, 900), (x, 900 - h), (x + 90, 900)], (40, 54, 66), w=0, amp=1.2)
        pen.poly([(-20, 880), (300, 860), (700, 880), (1100, 860), (1100, WL + 20), (-20, WL + 20)], BANK, w=6, amp=2)
        for _ in range(30):
            x = rng.uniform(0, 1080); y = rng.uniform(890, WL - 10)
            pen.line([(x, y), (x + rng.uniform(-8, 8), y - rng.uniform(16, 30))], BANK_D, 4, amp=0.3)
        pen.poly([(-20, WL), (1100, WL), (1100, 1940), (-20, 1940)], WATER, w=6, amp=1.5)
        for k in range(10):
            y = WL + 60 + k * 85
            x = rng.uniform(80, 900)
            pen.line([(x, y), (x + rng.uniform(80, 180), y)], (110, 150, 186), 4, amp=0.6)
        for x in (930, 980):                                                                               # reeds
            pen.line([(x, WL + 40), (x + 10, 760)], (90, 120, 60), 8, amp=0.8)
            pen.ell(x + 10, 760, 14, 40, fill=(120, 84, 54), w=4, amp=0.4)
    return make_sprite(W, H, fn, seed=5, base=img)
CREEK = _creek()

def water_front():                                   # translucent water band drawn over dunked paws
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, WL, W, H], fill=WATER + (150,))
    d.line([(0, WL), (W, WL)], fill=(150, 190, 220, 255), width=5)
    return lay
WFRONT = water_front()

# ------------------------------------------------------------ sprites
def raccoon(pen, mood='sky'):                        # facing right, canvas 480x440; shoulder at (300, 270)
    rng_rings = [(110, 330), (78, 300), (52, 262), (36, 220), (30, 178)]
    for i, (x, y) in enumerate(rng_rings):            # ringed tail
        pen.ell(x, y, 40, 34, fill=FUR if i % 2 == 0 else MASK, w=5, amp=0.8)
    pen.ell(30, 150, 30, 26, fill=MASK, w=5, amp=0.6)
    pen.ell(210, 320, 130, 92, fill=FUR, w=5)                                  # body
    pen.ell(250, 345, 72, 48, fill=FUR_L, outline=None, amp=0.6)
    pen.ell(150, 400, 54, 26, fill=FUR_D, w=5, amp=0.6)                        # hind foot
    pen.poly([(286, 110), (302, 52), (330, 108)], FUR_D, w=5, amp=0.5)        # ears
    pen.poly([(358, 106), (386, 54), (404, 116)], FUR_D, w=5, amp=0.5)
    pen.poly([(296, 100), (304, 72), (318, 102)], PINK, outline=None, amp=0.3)
    pen.poly([(368, 102), (384, 74), (394, 108)], PINK, outline=None, amp=0.3)
    pen.ell(345, 180, 92, 78, fill=FUR, w=5)                                   # head
    pen.ell(352, 196, 70, 44, fill=WHITE, outline=None, amp=0.6)               # white face
    pen.poly([(270, 150), (420, 146), (430, 186), (360, 196), (345, 210), (330, 196), (262, 190)], MASK, w=4, amp=0.6)  # mask
    pen.ell(432, 228, 42, 26, rot=-8, fill=FUR_L, w=5, amp=0.4)               # muzzle
    pen.dot(470, 222, 12, MASK); pen.dot(466, 218, 4, (255, 255, 255))
    if mood == 'content':
        for ex in (310, 388):
            pen.line([(ex - 18, 172), (ex, 180), (ex + 18, 172)], WHITE, 6, amp=0.2)
        pen.line([(420, 250), (438, 256)], OUT, 4, amp=0.2)
    else:
        for ex in (310, 388):
            pen.dot(ex, 170, 15, WHITE); pen.dot(ex + 2, 162, 8, MASK); pen.dot(ex + 4, 160, 3, (255, 255, 255))
RAC = [make_sprite(480, 440, raccoon, seed=s) for s in (1, 2, 3)]
RACC = [make_sprite(480, 440, lambda p: raccoon(p, 'content'), seed=s) for s in (1, 2, 3)]

def paw(pen):                                        # front paw, canvas 120x110, fingers pointing down
    pen.ell(60, 40, 38, 30, fill=PAWC, w=5, amp=0.5)
    for k in range(5):
        a = math.radians(-60 + k * 30)
        x0, y0 = 60 + 22 * math.sin(a), 52 + 10 * math.cos(a)
        x1, y1 = 60 + 46 * math.sin(a), 52 + 40 * math.cos(a)
        pen.poly(capsule(x0, y0, x1, y1, 8), PAWC, w=4, amp=0.3)
PAW = [make_sprite(120, 110, paw, seed=s) for s in (1, 2, 3)]

def bigpaw(pen):                                     # close-up palm with pads, canvas 600x620
    pen.ell(300, 380, 170, 150, fill=PAWC, w=8, amp=1)
    pen.ell(300, 400, 110, 80, fill=(120, 106, 116), w=5, amp=0.8)            # palm pad
    for k in range(5):
        a = math.radians(-64 + k * 32)
        x0, y0 = 300 + 120 * math.sin(a), 330 - 110 * math.cos(a)
        x1, y1 = 300 + 230 * math.sin(a), 330 - 230 * math.cos(a)
        pen.poly(capsule(x0, y0, x1, y1, 38), PAWC, w=6, amp=0.6)
        pen.ell(x1 - 12 * math.sin(a), y1 + 12 * math.cos(a), 24, 24, fill=(120, 106, 116), w=4, amp=0.4)
    pen.poly([(180, 520), (420, 520), (440, 640), (160, 640)], FUR, w=6, amp=0.8)
BIGPAW = [make_sprite(600, 620, bigpaw, seed=s) for s in (1, 2, 3)]
PAD_PTS = [(300, 400)] + [(300 + 218 * math.sin(math.radians(-64 + k * 32)), 330 - 218 * math.cos(math.radians(-64 + k * 32))) for k in range(5)]

def crayfish(pen):                                   # canvas 260x140, facing left
    pen.ell(140, 80, 70, 26, fill=CRAY, w=5, amp=0.6)
    for k in range(3):
        pen.line([(170 + k * 22, 60), (172 + k * 22, 100)], (170, 66, 54), 3, amp=0.2)
    pen.poly([(200, 70), (250, 56), (250, 104), (200, 92)], CRAY, w=5, amp=0.4)
    pen.line([(80, 70), (30, 40), (10, 44)], CRAY, 7, amp=0.4)
    pen.line([(80, 90), (30, 110), (10, 104)], CRAY, 7, amp=0.4)
    pen.ell(16, 36, 16, 10, fill=CRAY, w=4, amp=0.3); pen.ell(16, 110, 16, 10, fill=CRAY, w=4, amp=0.3)
    pen.dot(84, 66, 6, OUT)
    for k in range(4):
        pen.line([(110 + k * 18, 100), (104 + k * 18, 124)], (170, 66, 54), 3, amp=0.2)
CRAYS = [make_sprite(260, 140, crayfish, seed=s) for s in (1, 2, 3)]

def pocket(pen):
    pen.poly([(20, 30), (260, 30), (250, 190), (140, 224), (30, 190)], DENIM, w=5)
    pen.line([(24, 64), (256, 64)], (226, 180, 100), 3, amp=0.4)
POCKET = [make_sprite(280, 240, pocket, seed=s) for s in (1, 2, 3)]
FUZZ = fuzz_sprites('happy')
FUZZ_W = fuzz_sprites('shock')

def fuzz_pocket(img, x, y, frame, t, shock=False, bounce=0.0, s=0.4):
    paste(img, (FUZZ_W if shock else FUZZ)[boil(frame)], x, y - 40 * s / 0.42 + 5 * math.sin(t * 5) - bounce, s)
    paste(img, POCKET[boil(frame)], x, y + 20 * s / 0.42, s * 0.55 / 0.42)

def bubble(d, x, y, r, a=255):
    d.ellipse([x - r, y - r, x + r, y + r], outline=(236, 246, 255, a), width=4)
    d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=(255, 255, 255, a))

def raccoon_at(img, cx, cy, s, frame, tl, sprites, dunk=1.0, paw_dx=0.0):
    """raccoon body + arms reaching to paws near the water line; dunk 0..1 = how far the paws go under"""
    paste(img, sprites[boil(frame)], cx, cy, s)
    shx, shy = cx + (300 - 240) * s, cy + (270 - 220) * s
    d = ImageDraw.Draw(img)
    pts = []
    for k, ph in enumerate((0.0, 1.7)):
        px = cx + 230 * s + 60 * k * s + paw_dx + 18 * math.sin(tl * 6.5 + ph)
        py = WL - 30 + dunk * (70 + 14 * math.sin(tl * 6.5 + ph + 1))
        d.line([(shx + 20 * k, shy), (px, py - 20)], fill=OUT, width=int(46 * s))
        d.line([(shx + 20 * k, shy), (px, py - 20)], fill=FUR_D, width=int(34 * s))
        pts.append((px, py))
    return pts

def paws_and_water(img, pts, frame, snack=True, tl=0.0):
    for k, (px, py) in enumerate(pts):
        paste(img, PAW[boil(frame, off=k)], px, py, 0.9)
    if snack:
        mx = (pts[0][0] + pts[1][0]) / 2; my = (pts[0][1] + pts[1][1]) / 2 + 30
        d = ImageDraw.Draw(img)
        d.ellipse([mx - 22, my - 18, mx + 22, my + 18], fill=GRAPE, outline=OUT, width=4)
        d.ellipse([mx - 10, my - 10, mx - 2, my - 4], fill=(200, 170, 220))
    img.alpha_composite(WFRONT)
    d = ImageDraw.Draw(img)
    for k in range(3):                                # ripples around the paws
        ph = (tl * 1.2 + k / 3) % 1.0
        r = 40 + 160 * ph
        cx = (pts[0][0] + pts[1][0]) / 2
        d.ellipse([cx - r, WL + 20 - r * 0.22, cx + r, WL + 20 + r * 0.22], outline=(170, 210, 236, int(220 * (1 - ph))), width=4)

# ------------------------------------------------------------ scenes
B = [0, starts[2] - 0.12, starts[3] - 0.12, starts[4] - 0.12, starts[5] - 0.12, DUR]

def reed_pocket(img, frame, tl, shock=False, bounce=0.0):
    fuzz_pocket(img, 950, 880, frame, tl, shock=shock, bounce=bounce)

def s1(tl, frame, sd):        # HOOK: raccoon at the moonlit creek dunking and rubbing a grape, eyes on the sky
    img = CREEK.copy()
    reed_pocket(img, frame, tl, shock=tl < 1.8)
    pts = raccoon_at(img, 400, 850, 1.25, frame, tl, RAC)
    paws_and_water(img, pts, frame, tl=tl)
    return camera(img, lerp(1.08, 1.0, ease(seg(tl, 0, sd))), 520, 950)

def s2(tl, frame, sd):        # THE NAME: a tag swings in, LOTOR = "THE WASHER", soap bubbles; the raccoon shrugs
    img = CREEK.copy()
    shrug = 14 * math.sin(math.pi * seg(tl, 1.0, 1.8))
    pts = raccoon_at(img, 300, 880 - shrug, 1.0, frame, tl, RAC, dunk=0.2)
    paws_and_water(img, pts, frame, tl=tl)
    d = ImageDraw.Draw(img, 'RGBA')
    for k in range(7):
        ph = (tl * 0.5 + k / 7) % 1.0
        x = 300 + k * 90 + 20 * math.sin(tl * 3 + k)
        bubble(d, x, 1000 - 420 * ph, 16 + 10 * (k % 3), int(255 * math.sin(math.pi * ph)))
    u = ease_back(seg(tl, 0.0, 0.5))
    lay = Image.new('RGBA', (620, 300), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([10, 40, 610, 290], 30, fill=PAPER, outline=OUT, width=7)
    dl.ellipse([40, 70, 80, 110], fill=(90, 90, 100), outline=OUT, width=4)
    dl.text((320, 110), 'PROCYON LOTOR', font=font(FONT_HAND, 54), fill=(90, 80, 90), anchor='mm')
    dl.text((320, 200), 'LOTOR = "THE WASHER"', font=font(FONT_CAP, 52), fill=OUT, anchor='mm')
    lay = lay.rotate(6 * math.sin(tl * 2.4) * (1 - seg(tl, 0.5, 2.0)) + 3, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(lerp(1200, 600 - lay.width / 2, u)), 370))
    overlay(img, '"THE WASHER"', ease_back(seg(tl, 0.3, 0.6)))
    return img

def s3(tl, frame, sd):        # NEVER DOCUMENTED: a clipboard with an empty checkbox; a crayfish scuttles past
    img = CREEK.copy()
    pts = raccoon_at(img, 220, 900, 0.85, frame, tl, RAC, dunk=0.5)
    paws_and_water(img, pts, frame, snack=False, tl=tl)
    cx = lerp(1150, -150, seg(tl, 0.2, sd))
    paste(img, CRAYS[boil(frame)], cx, 1150 + 6 * math.sin(tl * 12), 1.0)
    u = ease_back(seg(tl, 0.1, 0.5))
    bx, by = 650, lerp(-300, 640, u)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([bx - 230, by - 260, bx + 230, by + 260], 24, fill=(170, 120, 70), outline=OUT, width=7)
    d.rectangle([bx - 190, by - 210, bx + 190, by + 230], fill=PAPER, outline=OUT, width=5)
    d.rounded_rectangle([bx - 80, by - 285, bx + 80, by - 225], 12, fill=(170, 170, 184), outline=OUT, width=6)
    d.text((bx, by - 140), 'WASHING SEEN', font=font(FONT_CAP, 48), fill=OUT, anchor='mm')
    d.text((bx, by - 82), 'IN THE WILD', font=font(FONT_CAP, 48), fill=OUT, anchor='mm')
    d.rectangle([bx - 60, by - 10, bx + 60, by + 110], outline=OUT, width=8)                # the empty box
    for k in range(3):
        d.line([(bx - 150, by + 160 + k * 24), (bx + 150 - 60 * k, by + 160 + k * 24)], fill=(190, 180, 170), width=5)
    q = ease_back(seg(tl, 1.4, 1.8))
    if q > 0.02:
        d.text((bx, by + 50), '?', font=font(FONT_CAP, int(110 * q)), fill=(200, 70, 70), anchor='mm')
    overlay(img, 'NEVER DOCUMENTED', ease_back(seg(tl, 0.3, 0.6)), size=94)
    return img

def s4(tl, frame, sd):        # EXTRA SENSITIVE: a paw close-up; the pads light up, brighter as it dips into water
    img = CREEK.copy()
    img = camera(img, 1.6, 540, 1060)
    dip = ease(seg(tl, 1.4, 2.6))
    py = lerp(820, 980, dip)
    paste(img, BIGPAW[boil(frame)], 540, py, 1.05)
    for k, (x, y) in enumerate(PAD_PTS):
        wx, wy = 540 + (x - 300) * 1.05, py + (y - 310) * 1.05
        on = seg(tl, 0.3 + k * 0.15, 0.6 + k * 0.15)
        a = on * (0.55 + 0.45 * dip) * (0.85 + 0.15 * math.sin(tl * 6 + k))
        glow(img, wx, wy, 60 + 40 * dip, (255, 236, 150), a)
        sparkle(img, wx, wy, (14 + 14 * dip) * on)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    wl = lerp(1300, 980, dip)
    d.rectangle([0, wl, W, H], fill=WATER + (120,))
    d.line([(0, wl), (W, wl)], fill=(170, 210, 236, 255), width=6)
    img.alpha_composite(lay)
    overlay(img, 'EXTRA SENSITIVE', ease_back(seg(tl, 0.3, 0.6)), size=96)
    return img

def s5(tl, frame, sd):        # PAYOFF: eyes half closed, it pats and rolls the grape underwater; ? turns to !; the Fuzz bounces
    img = CREEK.copy()
    bounce = abs(math.sin(tl * 4.4)) * 26 * seg(tl, 1.0, 1.4)
    reed_pocket(img, frame, tl, bounce=bounce)
    pts = raccoon_at(img, 400, 850, 1.25, frame, tl, RACC, dunk=1.0)
    paws_and_water(img, pts, frame, tl=tl)
    d = ImageDraw.Draw(img)
    mark = '?' if tl < 1.6 else '!'
    u = ease_back(seg(tl, 0.2, 0.5)) if tl < 1.6 else ease_back(seg(tl, 1.6, 1.9))
    if u > 0.05:
        d.text((560, 590 - 8 * math.sin(tl * 5)), mark, font=font(FONT_CAP, max(8, int(140 * u))), fill=HL, anchor='mm', stroke_width=10, stroke_fill=OUT)
    if tl > 1.6:
        for k in range(4):
            sparkle(img, 470 + k * 60, 560 + 30 * (k % 2), 20 * math.sin(math.pi * seg(tl, 1.6 + k * 0.08, 2.3 + k * 0.08)))
    overlay(img, 'A PAT-DOWN', ease_back(seg(tl, starts[6] - B[4] - 0.05, starts[6] - B[4] + 0.25)))
    return img

SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s5])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK)

def audio_plan():
    import pf_audio as A
    sfx = [(A.rustle(0.4), 0.05, 0.45, 0.5), (A.splash(), 0.3, 0.35, 0), (A.splash(), 1.5, 0.25, 0.2), (A.wind(2.0), 0.1, 0.12, 0)]
    sfx += [(A.pop(), B[1] + 0.3, 0.4, 0.2), (A.boing(), B[1] + 1.1, 0.25, -0.3)]
    for k in range(4):
        sfx.append((A.pop(), B[1] + 0.6 + k * 0.4, 0.15, -0.3 + k * 0.2))
    sfx += [(A.whoosh(0.4), B[2] + 0.1, 0.35, 0), (A.scribble(0.5), B[2] + 0.6, 0.25, 0.2), (A.tick(900, 0.06, 0.5), B[2] + 1.45, 0.4, 0)]
    for k in range(5):
        sfx.append((A.tick(1500, 0.03, 0.3), B[2] + 0.4 + k * 0.5, 0.15, -0.4))
    sfx += [(A.sparkles(), B[3] + 0.3, 0.35, 0), (A.splash(), B[3] + 1.6, 0.4, 0), (A.sparkles(), B[3] + 2.4, 0.3, 0)]
    sfx += [(A.splash(), B[4] + 0.2, 0.3, 0), (A.slurp(), B[4] + 0.8, 0.2, 0), (A.pop(), B[4] + 1.6, 0.45, 0.2),
            (A.chime(1046.5), B[4] + 1.7, 0.3, 0), (A.boing(), B[4] + 2.2, 0.25, 0.4)]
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
