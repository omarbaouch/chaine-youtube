"""Bande-son de « La chute », entièrement synthétisée (aucun droit) + voix. python son.py voix.mp3 sortie.wav"""
import numpy as np, json, sys, subprocess, os
from scipy.signal import butter, sosfilt, fftconvolve
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; SR = 48000; n = int(FIN * SR); t = np.arange(n) / SR
rg = np.random.default_rng(3); LAMPE = P[4] - .55; NOIR = P[10] - T.get('noir', .95)
def f(x, k, a, o=2): return sosfilt(butter(o, a, k, fs=SR, output='sos'), x)
def env(*kv): return np.interp(t, [k for k, _ in kv], [v for _, v in kv])
M = np.zeros((n, 2))
def pose(x, a, g=1., pan=0.):
    i = int(a * SR); x = x[:max(n - i, 0)]
    if i < 0: x = x[-i:]; i = 0
    M[i:i+len(x), 0] += x * g * np.sqrt((1 - pan) / 2) * 1.41; M[i:i+len(x), 1] += x * g * np.sqrt((1 + pan) / 2) * 1.41
S = lambda d: np.arange(int(d * SR)) / SR
nz = lambda d: rg.standard_normal(int(d * SR))
coupe = np.interp(t, [0, NOIR, NOIR + .03, P[10] - .05, P[10] + .6, P[11], FIN], [1, 1, 0, 0, .12, .30, .2])
# eau : grondement qui s'assombrit
b = np.cumsum(rg.standard_normal((n, 2)), axis=0); b -= np.stack([np.convolve(b[:, i], np.ones(4800) / 4800, 'same') for i in (0, 1)], 1); b /= b.std()
sourd = f(b.T, 'low', 160).T; clair = f(b.T, 'bandpass', [250, 1400]).T
M += (sourd * env((0, .05), (P[3], .07), (P[6], .09), (FIN, .10))[:, None] + clair * env((0, .16), (P[2], .07), (P[3], .015), (FIN, .01))[:, None]) * coupe[:, None]
# bourdon grave
ph = 2 * np.pi * np.cumsum(env((0, 58), (P[3], 46), (P[9], 34.6), (FIN, 36.7))) / SR
M += ((np.sin(ph) + .5 * np.sin(ph * 1.498 + np.sin(t * .7)) + .35 * np.sin(2 * ph + 1.3 * np.sin(t * .4))) * env((0, 0), (P[2], .05), (P[4], .12), (P[9], .17), (FIN, .16)) * coupe)[:, None]
# plongeon + bulles
s = S(1.6); pose(f(nz(1.6), 'low', 900) * np.exp(-s * 3.2), 0, .5); pose(f(nz(.5), 'high', 1500) * np.exp(-S(.5) * 14), 0, .18)
for _ in range(70):
    a = rg.random() ** 1.5 * 5; d = .05 + .06 * rg.random(); s = S(d); f0 = 350 + 900 * rg.random(); pose(np.sin(2 * np.pi * (f0 * s + f0 * 3 * s * s)) * np.sin(np.pi * s / d) ** 2, a, .05 * (1 - a / 6), rg.uniform(-.8, .8))
# nappe des méduses
def note(fq, d, att=.8, br=1.):
    s = S(d); x = sum(np.sin(2 * np.pi * fq * k * s * (1 + dt) + k) / k ** 1.6 for k in (1, 2, 3, 4) for dt in (-.0018, .0021)); return x * np.minimum(s / att, 1) * np.minimum((d - s) / (d * .45), 1) * br
RES = np.zeros((n, 2)); M0 = M; M = RES                     # tout ce qui suit passe dans la réverbération
for k, (a, ac) in enumerate([(.3, (146.8, 220, 329.6)), (P[1] + .2, (130.8, 196, 311.1)), (P[2], (116.5, 174.6, 293.7)), ((P[2] + P[3]) / 2 + .4, (110, 164.8, 261.6)), (P[3] + .3, (98, 146.8, 233.1))]):
    for i, q in enumerate(ac): pose(note(q, 4.6), a, .040, (-.5, .5, 0)[i])
for k in range(9): pose(note([587, 698, 880, 1046][k % 4], 2.2, .01) * np.exp(-S(2.2) * 2.2), P[2] + .2 + k * .62, .022, rg.uniform(-.7, .7))
# lampe : clacs métalliques
def clac(g=1.): s = S(.35); return g * (f(nz(.35), 'bandpass', [1500, 5200]) * np.exp(-s * 90) + .5 * np.sin(2 * np.pi * 2310 * s) * np.exp(-s * 45) + .6 * np.sin(2 * np.pi * 180 * s) * np.exp(-s * 40))
for a, g in ((0, .5), (.19, .35), (.36, .8)): pose(clac(), LAMPE + a, g * .5)
pose(clac(), NOIR, .35); pose(clac(), NOIR + .08, .3)
# clics du cachalot : sonar lent qui s'accélère à l'approche
a = LAMPE + .5; pas = .52
while a < P[5] + 1.9:
    s = S(.05); pose(f(nz(.05), 'bandpass', [2200, 9000]) * np.exp(-s * 260), a, .20 + .5 * np.exp(-((a - P[4] - 1.9) / .9) ** 2), .5 * np.sin(a * 1.3)); a += pas; pas = max(pas * .90, .045) if a < P[4] + 2.2 else pas * 1.12
s = S(4); pose(np.sin(2 * np.pi * (31 * s + 3 * np.sin(s * 1.5))) * np.sin(np.pi * s / 4) ** 2, P[4] + .3, .42)      # masse d'eau déplacée
pose(f(nz(3.4), 'low', 240) * np.sin(np.pi * S(3.4) / 3.4) ** 2, P[4] + .5, .8)
# grincements d'épave
for a, d, f0, g in ((P[6] - .1, 2.6, 92, .5), (P[6] + 1.5, 2.2, 128, .34), (P[6] + 2.7, 1.9, 74, .4)):
    s = S(d); vib = 1 + .10 * np.sin(2 * np.pi * .8 * s + 1) + .025 * f(nz(d), 'low', 14) * 12; p = 2 * np.pi * np.cumsum(f0 * vib) / SR; x = np.sign(np.sin(p)) * .25 + np.sin(p * 2.76) * .5 + np.sin(p * 5.4) * .25; pose(f(x, 'bandpass', [120, 1500]) * np.sin(np.pi * s / d) ** 1.5, a, g * .5, rg.uniform(-.4, .4))
s = S(2.5); pose(np.sin(2 * np.pi * 40 * s) * np.exp(-s * 1.8), P[6], .6)
# petite boîte à musique pour le poisson
for k, q in enumerate([587.3, 698.5, 880, 784, 698.5, 587.3, 523.3, 587.3]): pose(note(q, 1.6, .006) * np.exp(-S(1.6) * 3), P[7] + .3 + k * .52, .05, .3 * (-1) ** k)
# montée vers le fond, puis plus rien
d = NOIR - P[8] - .4; s = S(d); pose(f(nz(d), 'bandpass', [200, 2600]) * (s / d) ** 3, P[8] + .4, .20); pose(np.sin(2 * np.pi * np.cumsum(55 + 110 * (s / d) ** 2) / SR) * (s / d) ** 2.5, P[8] + .4, .22)
# révélation
pose(clac(), P[10] - .06, .55); s = S(3.5); pose(np.sin(2 * np.pi * (36 * s + 14 * (1 - np.exp(-s * 9)) / 9 * 2)) * np.exp(-s * 1.4), P[10] + .02, .62)
for a, ac in ((P[10] + 1.2, (146.8, 220, 261.6, 349.2)), (P[11] + 1.5, (116.5, 174.6, 293.7, 349.2)), (P[12], (110, 164.8, 220, 329.6))):
    for i, q in enumerate(ac): pose(note(q, 4.4, 1.1), a, .034, (i - 1.5) / 3)
for k, q in enumerate([698.5, 587.3, 440, 523.3, 440, 349.2]): pose(note(q, 2.4, .005) * np.exp(-S(2.4) * 1.9), P[11] + k * .92, .075, .2 * (-1) ** k)
ir = np.stack([rg.standard_normal(int(3.2 * SR)) * np.exp(-S(3.2) * 2.1) for _ in (0, 1)]); ir = f(ir, 'low', 3800); ir /= np.sqrt((ir ** 2).sum(1))[:, None]
wet = np.stack([fftconvolve(RES[:, i], ir[i])[:n] for i in (0, 1)], 1); gate = np.interp(t, [0, NOIR + .15, NOIR + .45, P[10] - .06, P[10], FIN], [1, 1, 0, 0, 1, 1])
M = M0 + (RES + .55 * wet) * np.where((t > NOIR + .12) & (t < P[10] - .07), np.minimum(gate, 1), gate)[:, None]
# battements de cœur (secs) : ils restent seuls dans le noir
a = LAMPE + .9; 
def coeur(): s = S(.4); p = 2 * np.pi * (46 * s + 30 * (1 - np.exp(-s * 30)) / 30); return (np.sin(p) + .55 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.exp(-s * 13)
while a < P[10] - .15:
    if not (P[6] - .3 < a < P[7] + .4): g = .5 if a < P[8] else .85; pose(coeur(), a, g); pose(coeur(), a + .2, g * .6)
    a += .98 if a < P[8] else .74
# voix + mélange
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float) if sys.argv[1] != '-' else np.zeros(n)
v = np.pad(v, (0, max(0, n - len(v))))[:n]; e = np.sqrt(np.convolve(v ** 2, np.ones(9600) / 9600, 'same')); d = 1 - .42 * np.clip(e / .05, 0, 1)
M = np.tanh(M * .95) * d[:, None]; X = M * .62 + 1.05 * v[:, None]; X[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
import wave
X = X / max(1, np.abs(X).max() / .97); w = wave.open('/tmp/chute-brut.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype('<i2').tobytes()); w.close()
# niveau : gain fixe + limiteur (le loudnorm dynamique remontait les silences)
def lufs(x):
    r = subprocess.run(['ffmpeg', '-i', x, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(r.rsplit('I:', 1)[1].split('LUFS')[0])
g = -14 - lufs('/tmp/chute-brut.wav')
for _ in range(3):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/chute-brut.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=false,aresample=48000', sys.argv[2]], check=True); g += -14 - lufs(sys.argv[2])
