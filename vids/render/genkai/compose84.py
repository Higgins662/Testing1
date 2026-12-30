"""Put Ep 84's Genkai picture back together with captions, hook card, labels, follow prompt, watermark and sound.
usage: compose84.py <voice> <part> <nparts>   |   compose84.py <voice> still t1,t2,..."""
import sys, json, math, subprocess
import numpy as np, cv2
from PIL import Image
import ep84 as E
from pf import (W, H, FPS, HL, seg, ease, ease_back, lerp, draw_hook, draw_follow_chip, draw_caption, WATERMARK, hook_visibility,
                corner_fuzz_sprites, CORNER_FUZZ_POS, CORNER_FUZZ_SIZE)
SRC = 'hf84/gf/{:04d}.png'
CH0, CH1 = 369, 409                                        # Genkai's closing chase (source frames)
SPR = 0.8                                                  # the spring into the chase before the loop point
v = sys.argv[1]; T = json.load(open(f'hf84/t_{v}.json')); DUR, B, ph = T['dur'], T['B'], T['phrases']
N = int(round(DUR * FPS))
k_open = B[1] / 3.0                                        # three opening shots of equal length
nb = int(round(SPR * 24))
_c = {}
def src(f):
    f = int(max(0, min(408, f)))
    if f not in _c:
        if len(_c) > 40: _c.clear()
        im = cv2.cvtColor(cv2.imread(SRC.format(f + 1)), cv2.COLOR_BGR2RGB)
        im = cv2.resize(im, (1088, 1922), interpolation=cv2.INTER_CUBIC)
        bl = cv2.GaussianBlur(im, (0, 0), 2.2); _c[f] = cv2.addWeighted(im, 1.45, bl, -0.45, 0)[1:1921, 4:1084]
    return _c[f]
def up(im, dy):                                            # lift the picture above the captions; the bottom is filled with mirrored grass
    dy = int(dy)
    return np.concatenate([im[dy:], im[-dy:][::-1]], 0) if dy else im
def crop(im, z, cx, cy):
    w, h = W / z, H / z; x0, y0 = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    return cv2.warpAffine(im, np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]]), (W, H), flags=cv2.INTER_CUBIC)
def picture(t):
    if t < B[1]:                                           # wide chase, then close on the vole, then close on the squirrel
        i = min(2, int(t / k_open)); u = (t - i * k_open) / k_open
        if i == 0: return up(src(CH0 + nb + u * (CH1 - CH0 - nb)), 150)
        if i == 1: return crop(up(src(8 + u * 21.9), 150), lerp(1.5, 1.58, u), 830, 1010)
        return crop(up(src(379 + u * 29), 150), lerp(1.4, 1.48, u), 420, 960)
    if t < B[2]: return src(30 + seg(t, B[1], B[2]) * 84)
    if t < B[3]:
        m = ph[5] - 0.1                                    # the vole pops up on "like chubby little mice"
        return src(126 + seg(t, B[2], m) * 66 if t < m else 193 + seg(t, m, B[3]) * 28)
    if t < B[4]: return up(src(243 + seg(t, B[3], B[4]) * 62), 190)
    if t < DUR - SPR: return up(src(314 + seg(t, B[4], DUR - SPR) * (CH0 - 1 - 314)), 170)
    return up(src(CH0 + (t - (DUR - SPR)) * 24), 150)
P = [('This squirrel is hunting.', ['SQUIRREL', 'HUNTING.']), ("And it's not after nuts.", ['NOT', 'NUTS.']), ('California ground squirrels mostly eat seeds and plants.', ['SEEDS', 'PLANTS.']),
     ('But in one park, they were caught chasing voles.', ['CHASING', 'VOLES.']), ('Like chubby little mice.', ['CHUBBY']),
     ('Probably because voles were everywhere that summer.', ['VOLES', 'EVERYWHERE']), ('So why is this one crouching in the grass?', ['CROUCHING'])]
st = [ph[0], ph[1], ph[2], ph[3], ph[5], ph[6], ph[7]]; en = [ph[1] - .22, T['ends'][0], T['ends'][1], ph[5] - .2, T['ends'][2], T['ends'][3], T['ends'][4]]
CH = [dict(t0=max(0, s - 0.05), t1=(st[i + 1] - 0.06 if i + 1 < len(st) else DUR), text=x, vs=s, vd=en[i] - s, emph=e) for i, ((x, e), s) in enumerate(zip(P, st))]
FOLLOW = B[3] + 0.4
def frame(f):
    t = f / FPS; img = Image.fromarray(picture(t)).convert('RGBA')
    if B[1] <= t < B[2]: E.overlay(img, 'SEED EATERS', ease_back(seg(t, B[1] + .3, B[1] + .6)))
    if B[2] <= t < B[3]:
        E.overlay(img, 'BUT... VOLES?!', ease_back(seg(t, B[2] + .05, B[2] + .35)))
        E.tag(img, 905, 860, 'VOLE', col=HL, s=ease_back(seg(t, ph[5] + .25, ph[5] + .5)))
    if B[3] <= t < B[4]: E.overlay(img, 'SO MANY VOLES', ease_back(seg(t, B[3] + .05, B[3] + .35)))
    u = hook_visibility(t, DUR, True)
    if u > 0.02:
        sp = corner_fuzz_sprites('shock')[(f // 4) % 3]; k = max(.3, u)
        if k < .999: sp = sp.resize((max(1, int(CORNER_FUZZ_SIZE * k)),) * 2, Image.LANCZOS)
        img.alpha_composite(sp, (int(CORNER_FUZZ_POS[0] - sp.width / 2), int(770 - sp.height / 2 + 6 * math.sin(t * 6))))
    draw_hook(img, E.HOOK, t, DUR, True); draw_follow_chip(img, t, FOLLOW); draw_caption(img, t, CH, DUR + 99); img.alpha_composite(WATERMARK)
    return img.convert('RGB')
if sys.argv[2] == 'still':
    ims = [frame(min(N - 1, int(float(x) * FPS))).resize((360, 640), Image.LANCZOS) for x in sys.argv[3].split(',')]
    S = Image.new('RGB', (360 * 6, 640 * (-(-len(ims) // 6))))
    for i, im in enumerate(ims): S.paste(im, (360 * (i % 6), 640 * (i // 6)))
    S.save(f'hf84/still_{v}.jpg', quality=86)
else:
    i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'hf84/c_{v}_{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(np.asarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
