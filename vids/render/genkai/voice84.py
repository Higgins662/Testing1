"""Cut each Higgsfield take at its pauses, tighten the pauses, and time Ep 84's scenes to that voice."""
import json, subprocess, sys
import numpy as np, soundfile as sf
SEGS = {
 'jasper': (1.04, [(0,1.556),(2.167,3.593),(4.333,7.341),(7.939,8.773),(9.234,11.028),(11.483,12.925),(13.617,15.974),(16.958,19.184)]),
 'miles':  (1.10, [(0,1.770),(2.225,3.863),(4.587,7.911),(8.471,9.398),(9.757,11.786),(12.234,14.128),(14.800,17.690),(18.440,20.983)]),
 'juno':   (1.15, [(0.488,2.075),(2.637,4.132),(4.624,8.213),(8.626,9.579),(9.987,12.293),(12.629,14.464),(15.173,18.057),(18.608,21.802)]),
}
GAPS = [0.22, 0.24, 0.24, 0.10, 0.20, 0.24, 0.24]
FIRST, TAIL = 0.15, 0.42
for v, (tempo, segs) in SEGS.items():
    a, sr = sf.read(f'hf84/v_{v}.wav'); a = a.mean(1) if a.ndim > 1 else a
    parts = []
    for k, (s, e) in enumerate(segs):
        x = a[max(0, int((s - 0.045) * sr)): int((e + 0.07) * sr)].copy()
        f1, f2 = int(0.012 * sr), int(0.03 * sr)
        x[:f1] *= np.linspace(0, 1, f1); x[-f2:] *= np.linspace(1, 0, f2)
        sf.write('hf84/t.wav', x, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'hf84/t.wav', '-af', f'atempo={tempo}', '-ar', '44100', 'hf84/t2.wav'], check=True)
        y, _ = sf.read('hf84/t2.wav'); parts.append(y)
        if k == len(segs) - 1:                           # trim any quiet tail on the last word
            env = np.convolve(np.abs(y), np.ones(882) / 882, 'same'); last = np.where(env > 0.012)[0].max(); parts[-1] = y[:min(len(y), last + 2600)]
    t = FIRST; st = []
    for k, y in enumerate(parts):
        st.append(t); t += len(y) / 44100 - 0.115 / tempo + (GAPS[k] if k < len(GAPS) else 0)
    end = t; dur = round((end + TAIL) * 30) / 30
    out = np.zeros(int(dur * 44100) + 4410)
    for y, s in zip(parts, st):
        i = max(0, int((s - 0.045 / tempo) * 44100)); out[i:i + len(y)] += y[:len(out) - i]
    out = out[:int(dur * 44100)]
    sf.write(f'hf84/vo_{v}.wav', out / np.abs(out).max() * 0.9, 44100)
    L = [st[0], st[2], st[3], st[6], st[7]]              # line starts; phrases 1a+1b, 2, 3a+3b+3c, 4, 5
    ends = [st[1] + (segs[1][1]-segs[1][0])/tempo, st[2]+(segs[2][1]-segs[2][0])/tempo, st[5]+(segs[5][1]-segs[5][0])/tempo, st[6]+(segs[6][1]-segs[6][0])/tempo, end]
    json.dump(dict(voice=v, starts=L, ends=ends, phrases=st, dur=dur, B=[0] + [x - 0.12 for x in L[1:]] + [dur]), open(f'hf84/t_{v}.json', 'w'))
    print(v, 'dur', round(dur, 2), 'lines', [round(x, 2) for x in L], 'phrases', [round(x, 2) for x in st])
