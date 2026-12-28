"""Ep 82 Close But Cold (daily run Dec 27, 2026, for Jan 1, 2027): Earth's perihelion, template v2 loop.
Earth reaches perihelion on Jan 2, 2027 (US evening; 3 UTC Jan 3), 91,406,556 miles from the sun; aphelion is
July 5, 2027 at 94,510,857 miles (timeanddate perihelion/aphelion table, Columbus time; EarthSky agrees on the
perihelion distance), so January is about 3 million miles closer than July. EarthSky: "Earth's distance from the sun
isn't the cause of the seasons"; "the tilt of our world's axis with respect to our orbit causes seasons".
National Geographic (Dec 31, 2025): "Earth's axial tilt is actually the dominant driver of seasons". At perihelion it
is summer in the Southern Hemisphere (EarthSky: the Northern Hemisphere winter and, simultaneously, the Southern
Hemisphere summer).
Guardrails: Northern Hemisphere winter only; "about 3 million miles" (skip EarthSky's 1.5 million figure, it conflicts
with the table); no exact time or date of perihelion on screen; the orbit is drawn nearly round, never a long oval;
no NASA or agency logos, no real Earth photos or satellite images."""
import sys, math, random
from PIL import Image, ImageDraw
from pf import *

NAME = 'ep82'
STYLE = 'ambient'
FORMAT = 'loop'
LOOP = FORMAT == 'loop'
lines, durs, starts, DUR = timeline(NAME, first=0.15, gap=0.24, tail=0.42 if LOOP else 2.3)
CHUNKS = chunks_from(lines, durs, starts, DUR, emph={0: ['CLOSEST', 'SUN', 'JANUARY.', 'COLD?'], 1: ['3', 'MILLION', 'MILES', 'CLOSER'],
                                                    2: ['SOUTH,', 'SUMMER.'], 3: ['TILTED.', 'LEANS', 'AWAY,', 'WEAK.'],
                                                    4: ['WINTER', 'DISTANCE:']})
END_TAG = DUR + 99 if LOOP else starts[-1] + durs[-1] + 0.35
HOOK = 'CLOSE BUT COLD?!'
CORNER_FUZZ = 'shock'
SERIES = None
FOLLOW_AT = starts[-2] + 0.3 if LOOP else None   # follow prompt while the answer line plays

SEA = (70, 150, 220)
SEA_D = (52, 118, 186)
LAND = (112, 186, 110)
LAND_D = (84, 152, 86)
ICE = (244, 248, 252)
SUN = (255, 196, 70)
SUN_L = (255, 232, 140)
HAT = (214, 70, 76)
HAT_D = (170, 48, 60)
STRIPE = (250, 244, 232)
SAND = (240, 214, 150)
UMB = [(240, 90, 90), (252, 244, 230)]
TILT = 23.4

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

# ------------------------------------------------------------ space background
def _space(seed=3, sun=None):
    img = bg_canvas([(0, (20, 22, 52)), (0.5, (36, 34, 78)), (1, (24, 26, 58))],
                    glows=[(sun[0], sun[1], sun[2] * 2.4, (255, 170, 90), 0.55)] if sun else [])
    def fn(pen):
        rng = random.Random(seed)
        for _ in range(140):
            x, y = rng.uniform(0, 1080), rng.uniform(0, 1920)
            r = rng.choice([1.6, 2.2, 3.0, 3.0, 4.2])
            pen.dot(x, y, r, rng.choice([(255, 255, 255), (220, 226, 255), (255, 240, 210)]))
        for _ in range(10):                                   # a few twinkle crosses
            x, y = rng.uniform(0, 1080), rng.uniform(0, 1920)
            pen.line([(x - 9, y), (x + 9, y)], (240, 240, 255), 2, amp=0)
            pen.line([(x, y - 9), (x, y + 9)], (240, 240, 255), 2, amp=0)
    return make_sprite(W, H, fn, seed=2, base=img)

# ------------------------------------------------------------ the sun (canvas 900x900, centre 450,450)
def sun_fn(pen):
    for k in range(16):
        a = 2 * math.pi * k / 16
        r0, r1 = 300, 420 if k % 2 == 0 else 370
        w = 0.12
        pen.poly([(450 + r0 * math.cos(a - w), 450 + r0 * math.sin(a - w)), (450 + r1 * math.cos(a), 450 + r1 * math.sin(a)),
                  (450 + r0 * math.cos(a + w), 450 + r0 * math.sin(a + w))], SUN, w=5, amp=0.8)
    pen.ell(450, 450, 300, 300, fill=SUN, w=6, amp=1.5)
    pen.ell(400, 390, 170, 150, fill=SUN_L, outline=None, amp=1.2)
    for x, y, r in [(560, 520, 22), (340, 560, 16), (520, 330, 12)]:
        pen.ell(x, y, r, r * 0.8, fill=(250, 170, 60), outline=None, amp=0.5)
SUNS = [make_sprite(900, 900, sun_fn, seed=s) for s in (1, 2, 3)]

# ------------------------------------------------------------ the Earth (canvas 600x700, centre 300,380, r 220)
EX, EY, ER = 300, 380, 220
def earth_fn(pen, face='shiver', hat=True, beach=True):
    pen.ell(EX, EY, ER, ER, fill=SEA, w=7, amp=1.0)
    pen.ell(EX + 60, EY + 60, 150, 150, fill=SEA_D, outline=None, amp=1.0)      # shade away from the sun
    pen.ell(EX + 30, EY + 30, 175, 175, fill=SEA, outline=None, amp=1.0)
    # land blobs (made-up continents)
    pen.poly([(140, 300), (210, 240), (300, 250), (330, 300), (270, 340), (200, 350), (150, 340)], LAND, w=5, amp=2)
    pen.poly([(360, 250), (430, 270), (470, 330), (440, 370), (380, 350)], LAND, w=5, amp=2)
    pen.poly([(120, 440), (180, 430), (220, 470), (210, 530), (160, 540), (130, 500)], LAND, w=5, amp=2)
    pen.poly([(410, 440), (470, 450), (480, 500), (430, 520)], LAND, w=5, amp=1.5)
    # snowy north cap (under the hat)
    pen.poly([(150, 230), (220, 190), (300, 178), (380, 186), (450, 226), (400, 246), (300, 236), (200, 250)], ICE, w=5, amp=1.2)
    if beach:                                                                                # sunny south: sand and an umbrella
        pen.poly([(330, 566), (390, 548), (450, 520), (470, 540), (420, 572), (350, 586)], SAND, w=4, amp=0.8)
        pen.line([(410, 556), (420, 484)], OUT, 6, amp=0.3)
        pen.poly([(366, 500), (384, 468), (420, 458), (456, 468), (472, 498)], UMB[0], w=5, amp=0.6)
        pen.poly([(410, 461), (428, 460), (434, 498), (416, 499)], UMB[1], outline=None, amp=0.3)
    # face
    if face == 'shiver':
        for ex in (240, 360):
            pen.ell(ex, 360, 30, 34, fill=(252, 250, 244), w=5, amp=0.4)
            pen.dot(ex + 4, 366, 13, OUT); pen.dot(ex + 8, 360, 4, (255, 255, 255))
        pen.line([(206, 314), (262, 322)], OUT, 6, amp=0.3); pen.line([(394, 314), (338, 322)], OUT, 6, amp=0.3)
        pen.poly([(250, 420), (350, 420), (350, 450), (250, 450)], (252, 250, 244), w=5, amp=0.4)   # chattering teeth
        for x in (275, 300, 325):
            pen.line([(x, 420), (x, 450)], OUT, 3, amp=0.2)
        pen.line([(250, 435), (350, 435)], OUT, 3, amp=0.2)
    else:   # 'calm'
        for ex in (240, 360):
            pen.dot(ex, 364, 14, OUT); pen.dot(ex + 5, 358, 5, (255, 255, 255))
        pen.line([(256, 420), (280, 436), (320, 436), (344, 420)], OUT, 6, amp=0.3)
    pen.dot(200, 404, 16, (232, 150, 160)); pen.dot(400, 404, 16, (232, 150, 160))
    if hat:                                                                                  # knit winter hat on the north pole
        pen.poly([(126, 214), (170, 110), (250, 60), (350, 60), (430, 110), (474, 214)], HAT, w=6, amp=1.0)
        for y in (110, 150):
            pen.line([(160 + (y - 110) * 0.2, y), (440 - (y - 110) * 0.2, y)], STRIPE, 14, amp=0.6)
        pen.poly([(110, 196), (490, 196), (496, 244), (104, 244)], HAT_D, w=6, amp=0.8)          # cuff
        for x in range(130, 480, 34):
            pen.line([(x, 202), (x, 238)], (140, 36, 48), 3, amp=0.3)
        pen.ell(300, 40, 46, 42, fill=STRIPE, w=5, amp=1.4)                                       # pom-pom
EARTH = [make_sprite(600, 700, earth_fn, seed=s) for s in (1, 2, 3)]
EARTH_CALM = [make_sprite(600, 700, lambda p: earth_fn(p, 'calm'), seed=s) for s in (1, 2, 3)]
EARTH_PLAIN = [make_sprite(600, 700, lambda p: earth_fn(p, 'calm', hat=False, beach=False), seed=s) for s in (1, 2, 3)]

def put_earth(img, frame, x, y, s, rot, spr=EARTH, off=0):
    paste(img, spr[boil(frame, off=off)], x, y, s, rot=rot)

def snow(img, tau, cx, cy, spread, n=14, fall=260, seed=5):
    rng = random.Random(seed)
    for j in range(n):
        x0 = cx + rng.uniform(-spread, spread); ph = rng.random(); sp = rng.uniform(0.55, 0.9)
        u = frac(tau * sp + ph)
        x = x0 + 14 * math.sin(tau * 3 + j)
        y = cy + fall * u
        a = math.sin(math.pi * u)
        if a > 0.05:
            sparkle(img, x, y, 13 * a + 3, alpha=min(1, 1.4 * a), color=(236, 244, 255))

# ------------------------------------------------------------ frame one
SUN1 = (-30, 640, 300)
SPACE1 = _space(3, SUN1)
E1 = (650, 800)
def hero(img, frame, tau, face=EARTH):
    """the payoff: the sun right there, the Earth tilted away and shivering in a winter hat"""
    paste(img, SUNS[boil(frame)], SUN1[0], SUN1[1], 0.72, rot=8 * math.sin(tau * 0.8))
    jit = 4 * math.sin(tau * 2 * math.pi * 6)                          # shiver
    bob = 12 * math.sin(tau * 2 * math.pi * 0.5)
    put_earth(img, frame, E1[0] + jit, E1[1] + bob, 1.0, -TILT, spr=face)
    snow(img, tau, E1[0] + 40, E1[1] - 360, 260)
    d = ImageDraw.Draw(img)
    for j in range(3):                                                 # little shiver marks either side
        a = 0.5 + 0.5 * math.sin(tau * 2 * math.pi * 3 + j)
        for sx in (-1, 1):
            x = E1[0] + sx * (275 + 18 * j)
            d.line([(x, E1[1] - 60 + 40 * j), (x + sx * 22, E1[1] - 70 + 40 * j)], fill=(220, 230, 255), width=int(4 + 3 * a))

def s1(tl, frame, sd):        # FRAME ONE (payoff): Earth right next to the sun, shivering in a winter hat
    img = SPACE1.copy()
    hero(img, frame, tl)
    return camera(img, lerp(1.0, 1.05, ease(seg(tl, 0.2, sd))), 560, 900)

# ------------------------------------------------------------ orbit
SPACE2 = _space(7, (470, 880, 90))
OC = (560, 880); ORX, ORY = 420, 360                                   # orbit centre; the sun sits a bit left of it
SUN2 = (470, 880)
def orbit_pt(a):
    return OC[0] + ORX * math.cos(a), OC[1] + ORY * math.sin(a)

def s2(tl, frame, sd):        # CLOSER!: the Earth slides from its July spot to its January spot, nearer the sun
    img = SPACE2.copy()
    d = ImageDraw.Draw(img)
    pts = [orbit_pt(2 * math.pi * k / 120) for k in range(121)]
    for i in range(0, 120, 2):
        d.line([pts[i], pts[i + 1]], fill=(200, 206, 255), width=6)
    paste(img, SUNS[boil(frame)], SUN2[0], SUN2[1], 0.26, rot=10 * tl)
    u = ease(seg(tl, 0.35, sd - 0.6))
    a = lerp(0.0, -math.pi, u)                                          # July (right) to January (left)
    x, y = orbit_pt(a)
    # little faded marker where July was
    d.ellipse([OC[0] + ORX - 18, OC[1] - 18, OC[0] + ORX + 18, OC[1] + 18], outline=(200, 206, 255), width=5)
    tag(img, OC[0] + ORX - 40, OC[1] + 110, 'JULY', s=0.9 * ease_back(seg(tl, 0.05, 0.3)))
    put_earth(img, frame, x, y, 0.28, -TILT, spr=EARTH_CALM)
    if u > 0.98:
        tag(img, OC[0] - ORX + 120, OC[1] + 120, 'JANUARY', col=HL, s=ease_back(seg(tl, sd - 0.65, sd - 0.4)))
        for j in range(3):
            sparkle(img, x + 60 - j * 40, y - 70 + j * 20, 18 * abs(math.sin(tl * 5 + j)))
    tag(img, 540, 1440 - 320, '3 MILLION MILES', col=(196, 226, 255), s=ease_back(seg(tl, 0.6, 0.9)))
    overlay(img, 'CLOSER!', ease_back(seg(tl, 0.05, 0.35)))
    return img

# ------------------------------------------------------------ the but: summer down south
SPACE3 = _space(11)
def s3(tl, frame, sd):        # SUMMER DOWN SOUTH: close-up; snow up top, a sunny beach down below
    img = SPACE3.copy()
    k = lerp(1.2, 1.32, ease(seg(tl, 0, sd)))
    put_earth(img, frame, 540, 860, k, -TILT, spr=EARTH_CALM)
    snow(img, tl, 520, 380, 300, n=16, fall=200, seed=9)
    for j in range(4):                                                  # sunshine sparkles on the beach side
        sparkle(img, 560 + j * 70, 1210 + 20 * math.sin(j * 2), 26 * abs(math.sin(tl * 4 + j)))
    tag(img, 280, 520, 'WINTER', col=(196, 226, 255), s=ease_back(seg(tl, 0.1, 0.35)))
    tag(img, 820, 1080, 'SUMMER!', col=HL, s=ease_back(seg(tl, 0.35, 0.6)))
    overlay(img, 'SUMMER DOWN SOUTH', ease_back(seg(tl, 0.05, 0.3)), size=92)
    return img

# ------------------------------------------------------------ the answer: the tilt
SPACE4 = _space(13, (-80, 860, 260))
E4 = (700, 860); R4 = 220 * 1.05
def s4(tl, frame, sd):        # IT'S THE TILT: the axis draws in, the Earth leans away; sunlight hits the north at a slant
    img = SPACE4.copy()
    paste(img, SUNS[boil(frame)], -80, 860, 0.6, rot=6 * tl)
    tilt = lerp(0, TILT, ease_back(seg(tl, 0.25, 0.9), 1.4))
    # sun beams: three bands of light coming straight from the left
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    bu = ease(seg(tl, 0.9, 1.6))
    xr = lerp(200, E4[0] - 40, bu)
    for j, yy in enumerate((E4[1] - 150, E4[1], E4[1] + 150)):
        ld.rectangle([200, yy - 46, xr, yy + 46], fill=(255, 238, 150, 205))
    img.alpha_composite(lay)
    put_earth(img, frame, E4[0], E4[1], 1.05, -tilt, spr=EARTH_PLAIN)
    d = ImageDraw.Draw(img)
    # the axis (dashed) through the poles
    a = math.radians(tilt)
    ax, ay = math.sin(a), -math.cos(a)
    au = ease(seg(tl, 0.0, 0.4))
    L = (R4 + 120) * au
    for k in range(-10, 10):
        t0, t1 = k / 10, (k + 0.55) / 10
        p0 = (E4[0] + ax * L * t0, E4[1] + 30 + ay * L * t0); p1 = (E4[0] + ax * L * t1, E4[1] + 30 + ay * L * t1)
        d.line([p0, p1], fill=(255, 255, 255), width=8)
    if bu > 0.95:
        g = ease(seg(tl, 1.6, 2.1))
        # where the beams land: a big pale patch up north (spread thin), a small bright patch down south
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse([E4[0] - 200, E4[1] - 230, E4[0] + 10, E4[1] - 40], fill=(255, 236, 160, int(90 * g)))
        ld.ellipse([E4[0] - 230, E4[1] + 60, E4[0] - 110, E4[1] + 200], fill=(255, 220, 90, int(200 * g)))
        img.alpha_composite(lay)
        sparkle(img, E4[0] - 170, E4[1] + 130, 34 * g * (0.8 + 0.2 * math.sin(tl * 8)))
        tag(img, 640, 520, 'SPREAD THIN', col=(196, 226, 255), s=ease_back(seg(tl, 1.8, 2.05)))
        tag(img, 330, 1110, 'STRAIGHT ON', col=HL, s=ease_back(seg(tl, 2.2, 2.45)))
    tag(img, E4[0] + ax * (R4 + 110) + 30, E4[1] + 30 + ay * (R4 + 110), 'NORTH', s=0.8 * ease_back(seg(tl, 0.5, 0.75)))
    overlay(img, "IT'S THE TILT", ease_back(seg(tl, 0.05, 0.35)))
    return img

# ------------------------------------------------------------ last scene: back to frame one, the Fuzz floats by
FUZZ_S = fuzz_sprites('shock')
def s_last(tl, frame, sd):    # SO IF SOMEONE BLAMES WINTER ON DISTANCE: the Fuzz drifts in, gapes, drifts off: frame one
    img = SPACE1.copy()
    hero(img, frame, tl - sd)
    f = ease_back(seg(tl, 0.2, 0.55)) * (1 - ease(seg(tl, sd - 0.85, sd - 0.45)))
    if f > 0.01:
        paste(img, FUZZ_S[boil(frame)], lerp(1240, 930, f), 470 + 10 * math.sin(tl * 4), 0.6, rot=10 * math.sin(tl * 2))
    k = lerp(1.05, 1.0, ease(seg(tl, 0.0, 0.6)))
    return camera(img, k, 560, 900)

B = [0] + [starts[i] - 0.12 for i in range(1, 5)] + [DUR]
SCENES = [(B[i], B[i + 1], fn) for i, fn in enumerate([s1, s2, s3, s4, s_last])]
EP = Episode(NAME, SCENES, CHUNKS, DUR, END_TAG, loop=LOOP, hook=HOOK, series=SERIES, corner_fuzz=CORNER_FUZZ, follow_at=FOLLOW_AT)

def audio_plan():
    import pf_audio as A
    sfx = [(A.wind(1.6), 0.1, 0.18, 0.3), (A.tick(1400, 0.04, 0.35), 0.6, 0.12, 0.2), (A.tick(1400, 0.04, 0.35), 0.75, 0.12, 0.25)]
    sfx += [(A.whoosh(0.9), B[1] + 0.4, 0.24, -0.4), (A.chime(), B[1] + 2.4, 0.24, -0.3)]
    sfx += [(A.splash(), B[2] + 0.3, 0.16, 0.3), (A.sparkles(), B[2] + 0.45, 0.24, 0.4)]
    sfx += [(A.scribble(), B[3] + 0.05, 0.18, 0.2), (A.boing(), B[3] + 0.5, 0.2, 0.3), (A.whoosh(0.6), B[3] + 0.9, 0.22, -0.5),
            (A.chime(), B[3] + 1.7, 0.24, -0.2), (A.sparkles(), B[3] + 2.2, 0.22, -0.3)]
    sfx += [(A.pop(), B[4] + 0.25, 0.24, 0.5), (A.boing(), B[4] + 0.5, 0.18, 0.5)]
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
