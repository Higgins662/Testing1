"""Ep 84 final: the 1080p Genkai picture (job 10922bd5) + Jasper. Runs at Genkai's own 24 fps so the chase stays smooth.
usage: compose84f.py <part> <nparts> | compose84f.py still t1,t2,... | compose84f.py mix"""
import sys, json, math, subprocess
import numpy as np
FPS = 24; N = 386; DUR = N / FPS; SPR = 19 / 24
T = json.load(open('hf84/t_jasper.json')); ph = T['phrases']; B = T['B'][:-1] + [DUR]
CR0, SP0, OP0 = 250, 289, 308                              # crouch starts, spring starts, frame one (source frames)
M = ph[5] - 0.02                                           # the vole pops out on "like chubby little mice"
seg = lambda t, a, b: max(0.0, min(1.0, (t - a) / max(1e-6, b - a)))
if sys.argv[1] == 'mix':
    import soundfile as sf
    import mix84 as X
    A, SR = X.A, X.SR
    ref = X.pf_music.render('jazz', 8.0, fades=False); lvl = float(np.sqrt((ref ** 2).mean()))
    m = X.load('hf84/music.mp3', f'atrim=0:16,asetpts=PTS-STARTPTS,atempo={16 / DUR:.6f}', 2); n = int(SR * DUR)
    m = m[:n] if len(m) >= n else np.pad(m, ((0, n - len(m)), (0, 0))); m = m * (lvl / np.sqrt((m ** 2).mean())); tiled = np.concatenate([m, m])
    X.pf_music.render = lambda style, d, fades=True: tiled[:int(d * SR)]
    run, munch, dive = (X.norm(X.load(f'hf84/sfx_{k}.wav'), 0.9) for k in ('run', 'munch', 'dive'))
    at = lambda f: B[2] + (f - 96) / 74 * (M - B[2])       # time of a source frame inside the burrow shot
    sfx = [(X.fade(run[:int(2.98 * SR)], 0.005, 0.12), 0.0, 0.34, 0.1), (X.fade(run[int(0.5 * SR):int(0.95 * SR)], 0.05, 0.12), 2.9, 0.26, 0.1), (A.whoosh(0.5), 0.05, 0.12, 0)]
    sfx += [(X.fade(munch[:int(2.7 * SR)], 0.03, 0.2), B[1] + 0.3, 0.36, 0), (A.pop(), B[1] + 1.9, 0.18, 0)]
    sfx += [(A.rustle(), at(98), 0.24, -0.4), (A.whoosh(0.5), at(110), 0.2, -0.3), (X.fade(dive, 0.005, 0.3), at(115), 0.42, 0), (A.pop(), M + 0.05, 0.32, 0.5), (A.chime(), M + 0.3, 0.12, 0.5)]
    sfx += [(A.rustle(), B[3] + 0.2, 0.24, 0)] + [(A.pop(), B[3] + 0.52 + 0.045 * k, 0.17, 0.5 * math.sin(k * 2.1)) for k in range(10)]
    sfx += [(A.rustle(), B[4] + 0.3, 0.24, -0.3), (A.pop(), B[4] + 0.42, 0.16, 0.2), (A.whoosh(0.6), DUR - SPR - 0.04, 0.32, 0), (X.fade(run[int(1.4 * SR):int(1.4 * SR) + int((SPR - 0.42) * SR)], 0.02, 0.01), DUR - SPR + 0.42, 0.34, 0.1)]
    A.build(DUR, [('hf84/vo_jasper.wav', 0.0)], sfx, 'hf84/mix_final.wav', style='jazz', loop=True); sys.exit()
import cv2
from PIL import Image
import ep84 as E
from pf import W, H, HL, ease_back, lerp, draw_hook, draw_follow_chip, draw_caption, WATERMARK, hook_visibility, corner_fuzz_sprites, CORNER_FUZZ_SIZE
def src(f, z=1.0, cx=540):                                 # zoom keeps the bottom edge, so it lifts the picture clear of the captions
    im = cv2.cvtColor(cv2.imread(f'hf84/gh/{int(max(0, min(408, round(f)))) + 1:04d}.jpg'), cv2.COLOR_BGR2RGB)
    k = z * 1920 / 1912; x0 = min(max(cx * k - 540, 0), 1080 * k - 1080); y0 = 1912 * k - 1920
    return cv2.warpAffine(im, np.float32([[k, 0, -x0], [0, k, -y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def picture(i, t):
    if t < B[1]: return src(OP0 + i, 1.05)
    if t < B[2]: return src(2 + seg(t, B[1], B[2]) * 84)
    if t < M: return src(96 + seg(t, B[2], M) * 74)
    if t < B[3]:
        k = 171 + (t - M) * 24                             # then the tail swishes back and forth
        if k > 191: k = 191 - abs((k - 191) % 18 - 9) if (k - 191) >= 9 else 191 - (k - 191)
        return src(k)
    if t < B[4]: return src(194 + seg(t, B[3], B[4]) * 55, 1.1)
    j = N - i                                              # frames left before the loop point
    if j <= OP0 - SP0: return src(OP0 - j, 1.05)
    return src(CR0 + seg(t, B[4], DUR - SPR) * (SP0 - 1 - CR0), 1.05)
P = [('This squirrel is hunting.', ['SQUIRREL', 'HUNTING.']), ("And it's not after nuts.", ['NOT', 'NUTS.']), ('California ground squirrels mostly eat seeds and plants.', ['SEEDS', 'PLANTS.']),
     ('But in one park, they were caught chasing voles.', ['CHASING', 'VOLES.']), ('Like chubby little mice.', ['CHUBBY']),
     ('Probably because voles were everywhere that summer.', ['VOLES', 'EVERYWHERE']), ('So why is this one crouching in the grass?', ['CROUCHING'])]
st = [ph[0], ph[1], ph[2], ph[3], ph[5], ph[6], ph[7]]; en = [ph[1] - .22, T['ends'][0], T['ends'][1], ph[5] - .2, T['ends'][2], T['ends'][3], T['ends'][4]]
CH = [dict(t0=max(0, s - 0.05), t1=(st[i + 1] - 0.06 if i + 1 < len(st) else DUR), text=x, vs=s, vd=en[i] - s, emph=e) for i, ((x, e), s) in enumerate(zip(P, st))]
def frame(i):
    t = i / FPS; img = Image.fromarray(picture(i, t)).convert('RGBA')
    if B[1] <= t < B[2]: E.overlay(img, 'SEED EATERS', ease_back(seg(t, B[1] + .3, B[1] + .6)))
    if B[2] <= t < B[3]:
        E.overlay(img, 'BUT... VOLES?!', ease_back(seg(t, B[2] + .05, B[2] + .35)))
        E.tag(img, 850, 905, 'VOLE', col=HL, s=ease_back(seg(t, M + .2, M + .45)))
    if B[3] <= t < B[4]: E.overlay(img, 'SO MANY VOLES', ease_back(seg(t, B[3] + .05, B[3] + .35)))
    u = hook_visibility(t, DUR, True)
    if u > 0.02:
        sp = corner_fuzz_sprites('shock')[(i // 3) % 3]; k = max(.3, u)
        if k < .999: sp = sp.resize((max(1, int(CORNER_FUZZ_SIZE * k)),) * 2, Image.LANCZOS)
        img.alpha_composite(sp, (int(112 - sp.width / 2), int(800 - sp.height / 2 + 6 * math.sin(t * 6))))
    draw_hook(img, E.HOOK, t, DUR, True); draw_follow_chip(img, t, B[3] + 0.3); draw_caption(img, t, CH, DUR + 99); img.alpha_composite(WATERMARK)
    return img.convert('RGB')
if sys.argv[1] == 'still':
    ims = [frame(min(N - 1, int(float(x) * FPS))).resize((360, 640), Image.LANCZOS) for x in sys.argv[2].split(',')]
    S = Image.new('RGB', (360 * 6, 640 * (-(-len(ims) // 6))))
    for i, im in enumerate(ims): S.paste(im, (360 * (i % 6), 640 * (i // 6)))
    S.save('hf84/still_final.jpg', quality=86)
else:
    a, n = int(sys.argv[1]), int(sys.argv[2])
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264',
                          '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'hf84/f{a}.mp4'], stdin=subprocess.PIPE)
    for i in range(N * a // n, N * (a + 1) // n): p.stdin.write(np.asarray(frame(i)).tobytes())
    p.stdin.close(); p.wait()
