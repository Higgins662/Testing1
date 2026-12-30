"""Ep 84 sound with the Higgsfield voice, music and effects, through the usual ducking and voice-band EQ."""
import sys, json, subprocess, math
import numpy as np, soundfile as sf
import pf_audio as A, pf_music
SR = A.SR
def load(path, af=None, ch=1):
    cmd = ['ffmpeg', '-loglevel', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.check_output(cmd), np.float32).copy()
    return x.reshape(-1, 2) if ch == 2 else x
def norm(x, peak): return x / (np.abs(x).max() + 1e-9) * peak
def fade(x, a=0.01, b=0.08):
    x = x.copy(); i, j = int(a * SR), int(b * SR); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def main(v):
    T = json.load(open(f'hf84/t_{v}.json')); dur, B, st = T['dur'], T['B'], T['starts']
    ref = pf_music.render('jazz', 8.0, fades=False); lvl = float(np.sqrt((ref ** 2).mean()))
    m = load('hf84/music.mp3', f'atrim=0:16,asetpts=PTS-STARTPTS,atempo={16 / dur:.6f}', 2)   # 8 bars at 120 BPM, stretched to the loop length
    N = int(SR * dur); m = m[:N] if len(m) >= N else np.pad(m, ((0, N - len(m)), (0, 0)))
    m = m * (lvl / np.sqrt((m ** 2).mean())); tiled = np.concatenate([m, m])
    pf_music.render = lambda style, d, fades=True: tiled[:int(d * SR)]
    run, munch, dive = norm(load('hf84/sfx_run.wav'), 0.9), norm(load('hf84/sfx_munch.wav'), 0.9), norm(load('hf84/sfx_dive.wav'), 0.9)
    sp = 0.8
    s = lambda k, u: B[k] + u * (B[k + 1] - B[k])                       # a point inside scene k (0..1)
    sfx = [(fade(run[:int((B[1]) * SR)], 0.005, 0.25), 0.0, 0.34, 0.1), (A.whoosh(0.5), 0.05, 0.16, 0)]
    sfx += [(fade(munch[:int(min(2.9, B[2] - B[1] - 0.3) * SR)], 0.03, 0.2), B[1] + 0.35, 0.36, 0)]
    sfx += [(A.pop(), s(1, 0.36), 0.18, -0.4), (A.pop(), s(1, 0.52), 0.18, 0.4)]
    sfx += [(A.whoosh(0.5), B[2] + 0.1, 0.18, -0.4), (fade(dive, 0.005, 0.3), s(2, 0.26), 0.42, 0), (A.pop(), s(2, 0.45), 0.3, 0.5), (A.chime(), s(2, 0.52), 0.12, 0.5)]
    sfx += [(A.pop(), B[3] + 0.1 + 0.11 * k, 0.17, 0.5 * math.sin(k * 2.1)) for k in range(13)]
    sfx += [(A.rustle(), B[4] + 0.3, 0.26, -0.3), (A.rustle(), B[4] + 0.9, 0.2, -0.2), (A.pop(), B[4] + 0.4, 0.16, 0.2), (A.whoosh(0.6), dur - sp - 0.05, 0.3, 0),
            (fade(run[int(1.0 * SR):int((1.0 + sp) * SR)], 0.02, 0.01), dur - sp, 0.34, 0.1)]
    A.build(dur, [(f'hf84/vo_{v}.wav', 0.0)], sfx, f'hf84/mix_{v}.wav', style='jazz', loop=True)
    x, _ = sf.read(f'hf84/mix_{v}.wav'); print(v, 'mix', round(len(x) / SR, 2), 's  rms dB', round(20 * np.log10(np.sqrt((x ** 2).mean())), 1))
if __name__ == "__main__":
    for v in sys.argv[1:]: main(v)
