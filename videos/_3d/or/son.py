"""Bande-son de « L'or », entièrement synthétisée (aucun droit) + voix. python son.py voix.mp3 sortie.wav"""
import numpy as np, json, sys, subprocess, os, tempfile, wave
from scipy.signal import butter, sosfilt, fftconvolve
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; SR = 48000; n = int(FIN*SR); t = np.arange(n)/SR
rg = np.random.default_rng(5); PLG = P[8]+1.35; CHOC = P[6]+.02; ARR = P[9]+.42; mots = json.load(open(ICI + '/voix/or.mots.json')); mot = lambda s, k=0: [m for m in mots if m['texte'].lower().startswith(s)][k]['debut']
def f(x, k, a, o=2): return sosfilt(butter(o, a, k, fs=SR, output='sos'), x)
def env(*kv): assert all(a[0] < b[0] for a, b in zip(kv, kv[1:])), kv; return np.interp(t, [k for k, _ in kv], [v for _, v in kv])
SEC = np.zeros((n, 2)); RES = np.zeros((n, 2)); S = lambda d: np.arange(int(d*SR))/SR; nz = lambda d: rg.standard_normal(int(d*SR))
def pose(x, a, g=1., pan=0., B=None):
    B = SEC if B is None else B; i = int(a*SR); x = x[max(-i, 0):]; i = max(i, 0); x = x[:max(n-i, 0)]; B[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.41; B[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.41
def note(fq, d, att=.8):
    s = S(d); return sum(np.sin(2*np.pi*fq*k*s*(1+dt)+k)/k**1.7 for k in (1, 2, 3, 4) for dt in (-.0018, .0021))*np.minimum(s/att, 1)*np.minimum((d-s)/(d*.45), 1)
def or_(fq, d=2.4, dec=1.6): s = S(d); return sum(np.sin(2*np.pi*fq*r*s+r)*np.exp(-s*dec*r**.75)/r**.8 for r in (1, 2.0, 2.76, 4.07, 5.4, 8.93))*(1-np.exp(-s*2500))          # tintement d'or
def coup(fq=34, d=1.6, dec=2.6, chute=60): s = S(d); return np.sin(2*np.pi*(fq*s + chute*(1-np.exp(-s*16))/16))*np.exp(-s*dec)
def souffle(d, bas, haut, pic=.6): s = S(d)/d; e = np.where(s < pic, (s/pic)**2.4, ((1-s)/(1-pic))**1.6); x = nz(d); a = f(x, 'bandpass', [bas, haut]); b = f(x, 'bandpass', [haut, haut*3.2]); return (a + .35*b*e)*e
# air : presque rien près du cube, un vent large quand on est loin
loin = env((0, .12), (P[3], .15), (P[4]-.4, .2), (P[4]+1.2, .8), (P[5]+1, .7), (P[5]+1.6, .12), (CHOC-.05, .05), (CHOC+.3, 1), (PLG, 1), (ARR, .12), (FIN, .12)); W_ = rg.standard_normal((n, 2)); ra = .55+.45*np.sin(t*.9+np.sin(t*.37)*2)
SEC += f(W_.T, 'bandpass', [180, 700]).T*(loin*(.05+.05*ra))[:, None] + f(W_.T, 'bandpass', [900, 2600]).T*(loin*.014*ra**2)[:, None]
# bourdon : il monte en puissance à chaque échelle, se coupe avant la révélation
ph = 2*np.pi*np.cumsum(env((0, 73.4), (P[3], 73.4), (P[4], 65.4), (P[5], 58.3), (P[5]+1.4, 55), (CHOC, 36.7), (PLG, 36.7), (ARR, 73.4), (FIN, 73.4)))/SR; vb = env((0, .035), (P[2], .05), (P[3], .07), (P[4], .10), (P[5], .13), (P[6]-1.0, .15), (P[6]-.42, .15), (P[6]-.34, 0), (CHOC-.01, 0), (CHOC+.02, .26), (P[7], .17), (PLG, .15), (ARR-.1, .10), (ARR+.05, .03), (FIN, .035))
SEC += ((np.sin(ph)+.5*np.sin(ph*1.498+np.sin(t*.7))+.35*np.sin(2*ph+1.3*np.sin(t*.4)))*vb)[:, None]
def accord(a, notes, d=4., g=.036, att=.7):
    for i, q in enumerate(notes): pose(note(q, d, att), a, g, (i-(len(notes)-1)/2)/len(notes)*1.3, RES)
# 1re image : tintement d'or + petit impact
def ting(a, g=1.): pose(or_(1174.7), a, .13*g, -.1, RES); pose(or_(1760, 1.8, 2.4), a+.07, .07*g, .25, RES)
ting(.0); pose(coup(46, .8, 5, 40), 0, .55); accord(.02, (146.8, 220, 293.7, 370), 3.4, .030, .25); accord(P[1]-.1, (146.8, 246.9, 293.7, 392), 3.6, .030)
s = S(.09); de_ = f(nz(.09), 'bandpass', [900, 5200])*np.exp(-s*70) + .5*np.sin(2*np.pi*640*s)*np.exp(-s*60)                                  # le dé qui se pose
for k, a in enumerate((0, .11, .19, .245)): pose(de_, mot('dé')-.42+a, .30*(.75**k), .35)
# montée en échelle : chaque recul = souffle + coup + accord plus large
pose(souffle(1.5, 140, 1300, .62), P[3]-1.15, .55); pose(coup(42, 1., 4, 50), P[3]-.05, .5); pose(or_(587.3, 3., 1.3), P[3]+.0, .17, -.2, RES); pose(or_(880, 2.4, 1.8), P[3]+.05, .08, .2, RES); accord(P[3]-.1, (130.8, 196, 293.7, 329.6), 4.4, .034)
for k in range(9): pose(or_([1174.7, 1318.5, 1568, 1760][k % 4], 1., 4), mot('million')+k*.055, .022, (-1)**k*.6, RES)                          # pièces
pose(souffle(1.9, 110, 1100, .66), P[4]-1.0, .8); pose(coup(36, 1.6, 2.4, 60), P[4]+.55, .8); accord(P[4]-.1, (116.5, 174.6, 233.1, 349.2), 4.6, .040); pose(or_(293.7, 3.4, 1.1), P[4]+.55, .13, -.4, RES)
# le mur : tout se retire, un battement, une tension qui grimpe, puis RIEN
accord(P[5]-.1, (110, 165, 220, 233.1), 3.6, .036); d = P[6]-.42-(P[5]+.4); s = S(d)/d; pose(f(nz(d), 'bandpass', [300, 3800])*s**3, P[5]+.4, .20); fr = 110*2**(s*1.6); pose((np.sin(2*np.pi*np.cumsum(fr)/SR)+.5*np.sin(2*np.pi*np.cumsum(fr*1.5)/SR))*s**2.4, P[5]+.4, .16)
def coeur(): s = S(.4); p = 2*np.pi*(46*s+30*(1-np.exp(-s*30))/30); return (np.sin(p)+.55*np.sin(2*p)+.3*np.sin(3*p))*np.exp(-s*13)
a = P[5]+.35
while a < P[6]-.6: pose(coeur(), a, .55); pose(coeur(), a+.19, .33); a += .62
# RÉVÉLATION
pose(coup(30, 3.4, 1.15, 95), CHOC, 1.25); s = S(.5); pose(f(nz(.5), 'low', 900)*np.exp(-s*11), CHOC, .8); pose(f(nz(2.6), 'bandpass', [2500, 9000])*np.exp(-S(2.6)*2.2), CHOC, .06, 0, RES); pose(souffle(1.7, 120, 1500, .12), CHOC, .55)
accord(CHOC, (73.4, 146.8, 220, 293.7, 370, 440, 587.3), 5.2, .052, .06); accord(P[7]-.1, (98, 196, 293.7, 392, 493.9), 4.6, .042, .5)
for k, q in enumerate((587.3, 880, 1174.7, 1480)): pose(or_(q, 3.4, 1.1), CHOC+.03*k, .07, (-1)**k*.5, RES)
for k in range(10): pose(or_([1480, 1760, 2349, 1174.7, 1975][k % 5], 1.8, 2.4), CHOC+.9+k*.47+rg.uniform(-.06, .06), .020, rg.uniform(-.8, .8), RES)
pose(coup(38, 1.2, 3.4, 40), mot("c'est", 1)-.02, .5)
# replongée : souffle qui s'aspire vers le petit cube, silence net, tintement (= 1re image)
accord(P[8]-.05, (116.5, 174.6, 293.7, 349.2), PLG-P[8]+1.6, .040); d = ARR-PLG+.05; s = S(d)/d; x = nz(d); pose((f(x, 'bandpass', [150, 1400])*s**1.6 + f(x, 'bandpass', [1400, 6500])*s**3*.6)*np.minimum((1-s)*18, 1), PLG, .75); fr = 90*2**(s*3.2); pose(np.sin(2*np.pi*np.cumsum(fr)/SR)*s**2*np.minimum((1-s)*18, 1), PLG, .20); pose(coup(50, .7, 6, 40), ARR, .6); ting(ARR, .8); accord(ARR, (146.8, 220, 293.7, 370), FIN-ARR+.3, .026, .2)
ir = np.stack([rg.standard_normal(int(3.2*SR))*np.exp(-S(3.2)*2.1) for _ in (0, 1)]); ir = f(ir, 'low', 5200); ir /= np.sqrt((ir**2).sum(1))[:, None]; wet = np.stack([fftconvolve(RES[:, i], ir[i])[:n] for i in (0, 1)], 1)
gate = env((0, 1), (P[6]-.42, 1), (P[6]-.34, .0), (CHOC-.01, .0), (CHOC, 1), (FIN, 1)); M = SEC*np.maximum(gate, .0)[:, None] + (RES+.55*wet)*gate[:, None]
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); v = np.pad(v, (0, max(0, n-len(v))))[:n]; e = np.sqrt(np.convolve(v**2, np.ones(9600)/9600, 'same')); d = 1-.48*np.clip(e/.05, 0, 1)
M = np.tanh(M*.95)*d[:, None]; X = M*.60 + 1.08*v[:, None]; X[-int(.05*SR):] *= np.linspace(1, 0, int(.05*SR))[:, None]
b = tempfile.mktemp('.wav'); X = X/max(1, np.abs(X).max()/.97); w = wave.open(b, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X*32767).astype('<i2').tobytes()); w.close()
def lufs(x): r = subprocess.run(['ffmpeg', '-i', x, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(r.rsplit('I:', 1)[1].split('LUFS')[0])
g = -14-lufs(b)
for _ in range(3): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', b, '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=false,aresample=48000', sys.argv[2]], check=True); g += -14-lufs(sys.argv[2])
rv, rm = [20*np.log10(np.sqrt((x**2)[e > .02].mean())+1e-9) for x in (1.08*v, (M*.60).mean(1))]; print('ok, voix/musique sous la voix :', round(rv-rm, 1), 'dB ; LUFS', lufs(sys.argv[2]))
