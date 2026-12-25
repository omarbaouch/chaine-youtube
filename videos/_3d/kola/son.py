"""Bande-son de « Kola », entièrement synthétisée (aucun droit) + voix. python son.py voix.mp3 sortie.wav"""
import numpy as np, json, sys, subprocess, os
from scipy.signal import butter, sosfilt, fftconvolve
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; SR = 48000; n = int(FIN*SR); t = np.arange(n)/SR
rg = np.random.default_rng(3); PLONGE = P[3]+.25; NOIR = P[8]-.35; mots = json.load(open(ICI + '/voix/kola.mots.json')); CASSE = [m['fin'] for m in mots if m['texte'].startswith('cassé')][0]
def f(x, k, a, o=2): return sosfilt(butter(o, a, k, fs=SR, output='sos'), x)
def env(*kv): assert all(a[0] < b[0] for a, b in zip(kv, kv[1:])), kv; return np.interp(t, [k for k, _ in kv], [v for _, v in kv])
M = np.zeros((n, 2)); S = lambda d: np.arange(int(d*SR))/SR; nz = lambda d: rg.standard_normal(int(d*SR))
def pose(x, a, g=1., pan=0.):
    i = int(a*SR); x = x[:max(n-i, 0)]
    if i < 0: x = x[-i:]; i = 0
    M[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.41; M[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.41
# vent polaire dehors, puis souffle du tube (il suit la vitesse de chute)
W_ = rg.standard_normal((n, 2)); v1 = f(W_.T, 'bandpass', [300, 900]).T; v2 = f(W_.T, 'bandpass', [900, 2600]).T; ra = .5+.5*np.sin(t*1.1+np.sin(t*.37)*2); dehors = env((0, 1), (PLONGE+.4, 1), (PLONGE+1.1, 0), (P[8]+1.8, 0), (P[8]+3.6, 1), (FIN, 1))
M += (v1*(.05+.07*ra)[:, None] + v2*(.012+.03*ra**3)[:, None])*dehors[:, None]
vit = env((0, 0), (PLONGE+.3, 0), (PLONGE+.9, 1), (P[4]+.4, .9), (P[4]+1.6, .05), (P[5]-.7, .04), (P[5]-.1, .8), (P[5]+1.0, .12), (P[5]+2.8, .12), (P[6]-.4, 1), (P[6]+1, .12), (NOIR-.1, .10), (NOIR, 0), (FIN, 0))
so = f(W_.T, 'bandpass', [90, 420]).T; si = f(W_.T, 'bandpass', [1500, 5000]).T; M += so*(vit*.42)[:, None] + si*(vit**2*.09)[:, None]
# bourdon qui descend avec nous
coupe = env((0, 1), (NOIR-.05, 1), (NOIR, 0), (P[8]+.5, 0), (P[8]+2, .35), (FIN, .6)); ph = 2*np.pi*np.cumsum(env((0, 73.4), (PLONGE, 73.4), (P[4]+1.5, 55), (P[6], 41.2), (P[7]+1, 36.7), (P[8]+.4, 73.4), (FIN, 73.4)))/SR
M += ((np.sin(ph) + .5*np.sin(ph*1.498+np.sin(t*.7)) + .3*np.sin(2*ph+1.3*np.sin(t*.4)))*env((0, .07), (PLONGE, .07), (P[4], .12), (P[6], .17), (NOIR, .22), (FIN, .07))*coupe)[:, None]
def note(fq, d, att=.8, br=1.):
    s = S(d); x = sum(np.sin(2*np.pi*fq*k*s*(1+dt)+k)/k**1.6 for k in (1, 2, 3, 4) for dt in (-.0018, .0021)); return x*np.minimum(s/att, 1)*np.minimum((d-s)/(d*.45), 1)*br
s = S(.7); pose((np.sin(2*np.pi*(34*s+30*(1-np.exp(-s*18))/18))*np.exp(-s*5)), 0, .75)                                  # impact de la 1re image
RES = np.zeros((n, 2)); M0 = M; M = RES                                                                              # ce qui suit passe dans la réverbération
for a, ac in ((.05, (146.8, 220, 293.7)), (P[2]-.2, (174.6, 261.6, 349.2, 523.3)), (P[2]+2., (146.8, 220, 329.6))):
    for i, q in enumerate(ac): pose(note(q, 4.2, .9), a, .040, (i-1)/2.5)
for k in range(8): pose(note([880, 1046, 1318, 1174][k % 4], 2., .01)*np.exp(-S(2.)*2.4), P[2]+.5+k*.33, .016, rg.uniform(-.8, .8))   # aurore
def clac(g=1.): s = S(.35); return g*(f(nz(.35), 'bandpass', [1500, 5200])*np.exp(-s*90) + .5*np.sin(2*np.pi*2310*s)*np.exp(-s*45) + .6*np.sin(2*np.pi*180*s)*np.exp(-s*40))
def acier(fq, d, dec): s = S(d); return sum(np.sin(2*np.pi*fq*r*s+r)*np.exp(-s*dec*r**.6)/r**.5 for r in (1, 2.76, 5.4, 8.93, 13.3))
for k in range(5): pose(acier(310-18*k, .5, 9), PLONGE+.80+k*.075, .06, (-1)**k*.4)                                   # anneaux d'acier qui passent
s = S(1.3); pose(f(nz(1.3), 'bandpass', [180, 2200])*np.sin(np.pi*s/1.3)**2.2, PLONGE+.05, .50)                       # souffle du plongeon
for k, q in enumerate([1174.7, 1396.9, 1760, 1568, 1396.9, 1174.7, 1046.5, 1174.7]): pose(note(q, 1.8, .004)*np.exp(-S(1.8)*3), P[4]+1.55+k*.36, .034, .4*(-1)**k)
for i, q in enumerate((146.8, 220, 349.2)): pose(note(q, 3.4, .7), P[4]+1.4, .036, (i-1)/2)
# le tube casse : détente, coup énorme, longue résonance, gémissement
pose(clac(), CASSE-.02, .9); pose(acier(118, 3.2, 1.5), CASSE, .40, -.15); pose(acier(173, 2.6, 2.2), CASSE+.05, .22, .3); s = S(1.6); pose(np.sin(2*np.pi*(38*s+20*(1-np.exp(-s*12))/12))*np.exp(-s*2.6), CASSE, .85)
for k in range(7): pose(clac(), CASSE+.25+k*.16+rg.random()*.05, .22*np.exp(-k*.35), rg.uniform(-.6, .6))
def grince(d, f0): s = S(d); vib = 1+.10*np.sin(2*np.pi*.8*s+1)+.3*f(nz(d), 'low', 14); p = 2*np.pi*np.cumsum(f0*vib)/SR; x = np.sign(np.sin(p))*.25+np.sin(p*2.76)*.5+np.sin(p*5.4)*.25; return f(x, 'bandpass', [120, 1500])*np.sin(np.pi*s/d)**1.5
for a, d, f0, g in ((CASSE+1.0, 2.4, 92, .26), (P[6]+1.2, 2.6, 61, .30), (P[6]+3.0, 2.8, 54, .34), (P[7]-.2, 2.6, 47, .42)): pose(grince(d, f0), a, g, rg.uniform(-.4, .4))
# la roche se referme : montée puis plus rien
d = NOIR-P[6]-2.2; s = S(d); pose(f(nz(d), 'bandpass', [120, 1400])*(s/d)**2.6, P[6]+2.2, .30); pose(np.sin(2*np.pi*np.cumsum(41+70*(s/d)**2.2)/SR)*(s/d)**2.2, P[6]+2.2, .26)
# la pomme : petite goutte, puis accord chaud qui s'ouvre avec le recul
s = S(.16); pose(np.sin(2*np.pi*(520*s+2600*s*s))*np.sin(np.pi*s/.16)**2, P[8]+.55, .16)
for a, ac in ((P[8]+.7, (146.8, 220, 370, 440)), (P[9]-.1, (196, 293.7, 370, 587.3)), (P[9]+2.2, (146.8, 220, 293.7, 440))):
    for i, q in enumerate(ac): pose(note(q, 4., .8), a, .040, (i-1.5)/3)
for k, q in enumerate([740, 587.3, 880, 740, 1174.7]): pose(note(q, 2.2, .005)*np.exp(-S(2.2)*2.2), P[9]+.1+k*.55, .045, .3*(-1)**k)
ir = np.stack([rg.standard_normal(int(3.0*SR))*np.exp(-S(3.0)*2.3) for _ in (0, 1)]); ir = f(ir, 'low', 3800); ir /= np.sqrt((ir**2).sum(1))[:, None]
wet = np.stack([fftconvolve(RES[:, i], ir[i])[:n] for i in (0, 1)], 1); gate = env((0, 1), (NOIR-.02, 1), (NOIR+.06, 0), (P[8]+.45, 0), (P[8]+.6, 1), (FIN, 1)); M = M0 + (RES+.55*wet)*gate[:, None]
def coeur(): s = S(.4); p = 2*np.pi*(46*s+30*(1-np.exp(-s*30))/30); return (np.sin(p)+.55*np.sin(2*p)+.3*np.sin(3*p))*np.exp(-s*13)
a = P[6]+.4
while a < P[8]+.35: g = .55+.35*(a > P[7]); pose(coeur(), a, g); pose(coeur(), a+.2, g*.6); a += .86
# voix + mélange
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float) if sys.argv[1] != '-' else np.zeros(n)
v = np.pad(v, (0, max(0, n - len(v))))[:n]; e = np.sqrt(np.convolve(v ** 2, np.ones(9600) / 9600, 'same')); d = 1 - .45 * np.clip(e / .05, 0, 1)
M = np.tanh(M * .95) * d[:, None]; X = M * .62 + 1.05 * v[:, None]; X[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
import wave
X = X / max(1, np.abs(X).max() / .97); w = wave.open('/tmp/kola-brut.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype('<i2').tobytes()); w.close()
# niveau : gain fixe + limiteur (le loudnorm dynamique remontait les silences)
def lufs(x):
    r = subprocess.run(['ffmpeg', '-i', x, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(r.rsplit('I:', 1)[1].split('LUFS')[0])
g = -14 - lufs('/tmp/kola-brut.wav')
for _ in range(3):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/kola-brut.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=false,aresample=48000', sys.argv[2]], check=True); g += -14 - lufs(sys.argv[2])
