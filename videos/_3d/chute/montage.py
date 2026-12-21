"""Finition de « La chute » : rayons, halo de lampe, grain, compteur de profondeur, sous-titres, son. python montage.py dossier_images son.wav sortie.mp4"""
import cv2, numpy as np, json, sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; FPS = 30; W, H = 1080, 1920
IM, SON, OUT = sys.argv[1:4]; SEULES = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
LAMPE = P[4] - .55; NOIR = P[10] - T['noir']; N = int(round(FIN * FPS))
F_ = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def pol(t, g=900): f = ImageFont.truetype(F_, t); f.set_variation_by_axes([g]); return f
liss = lambda a, b, x: (lambda s: s * s * (3 - 2 * s))(min(max((x - a) / (b - a), 0), 1))
KP = [(0, 0), (P[1], 0), (P[2] + .3, 200), (P[3] + .3, 1000), (P[5], 1150), (P[6] + .4, 3800), (P[7] - .7, 3830), (P[7] + .5, 8336), (P[8] + .6, 8336), (NOIR - .3, 10898), (FIN, 10898)]
prof = lambda t: int(round(np.interp(t, [k[0] for k in KP], [k[1] for k in KP])))
fm = lambda n: f'{n:,}'.replace(',', '\u202f')
# sous-titres : 1 à 4 mots, coupés à la ponctuation
mots = json.load(open(ICI + '/voix/chute.mots.json')); LG = [(3, "TOUT EN BAS"), (5, "IL Y A UNE CHOSE"), (4, "QUI NE DEVRAIT PAS"), (2, "ÊTRE LÀ"), (2, "LAISSE-TOI TOMBER"), (3, "200 MÈTRES"), (3, "LE SOLEIL S'EFFACE"), (2, "1 000 MÈTRES"), (3, "IL FAIT NOIR"),
      (2, "POUR TOUJOURS"), (3, "NE BOUGE PAS"), (2, "UN CACHALOT"), (3, "IL CHASSE ICI"), (5, "3 800 MÈTRES"), (2, "LA PROFONDEUR"), (2, "DU TITANIC"), (4, "8 300 MÈTRES"), (2, "LE POISSON"), (3, "LE PLUS PROFOND"),
      (2, "JAMAIS FILMÉ"), (2, "PLUS BAS"), (5, "ON N'EN A JAMAIS VU"), (2, "ET LÀ"), (3, "TOUT AU FOND…"), (3, "UN SAC PLASTIQUE"), (2, "À L'ÉPOQUE"), (3, "DEUX HUMAINS SEULEMENT"), (2, "ÉTAIENT DESCENDUS"), (2, "AU FOND"),
      (3, "NOTRE SAC, LUI,"), (3, "Y ÉTAIT DÉJÀ")]
assert sum(k for k, _ in LG) == len(mots), (sum(k for k, _ in LG), len(mots)); G = []; i_ = 0
for k, tx in LG: G.append((mots[i_]['debut'], mots[i_ + k - 1]['fin'], tx.replace(' MÈ', '\u00a0MÈ'))); i_ += k
G = [(a, min(b + .30, G[i + 1][0] if i + 1 < len(G) else FIN), tx) for i, (a, b, tx) in enumerate(G)]
def texte(draw_on, xy, s, f, fill=(255, 255, 255), a=1., anchor='mm', ombre=True, esp=0):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if ombre: d.text((xy[0], xy[1] + 4), s, font=f, anchor=anchor, fill=(0, 0, 0, 200)); L = L.filter(ImageFilter.GaussianBlur(12)); d = ImageDraw.Draw(L); d.text((xy[0], xy[1] + 3), s, font=f, anchor=anchor, fill=(0, 0, 0, 150))
    d.text(xy, s, font=f, anchor=anchor, fill=(*fill, 255))
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    draw_on.alpha_composite(L)
f_cap, f_cpt, f_m, f_pt, f_hk = pol(78), pol(104), pol(46, 700), pol(27, 600), pol(196)
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32); R2 = ((xx - W / 8) / (W / 8)) ** 2 + ((yy - H / 8) / (H / 8)) ** 2; vig = cv2.resize(1 - .30 * np.clip(R2 - .35, 0, 1.4), (W, H))[..., None]
halo = np.exp(-(((xx - W / 8) / 95) ** 2 + ((yy - H / 7.6) / 150) ** 2)); rg = np.random.default_rng(1); bn = cv2.GaussianBlur(rg.standard_normal((900, 600)).astype(np.float32), (0, 0), 22); bn = (bn - bn.min()) / np.ptp(bn)
def lampe(t):
    d = t - LAMPE; on = 0 if d < 0 else (1 if d < .07 else 0 if d < .19 else .7 if d < .25 else .15 if d < .36 else 1); x = t - NOIR
    return on * (1 if x < 0 else .1 if x < .08 else .8 if x < .15 else 0 if t < P[10] - .06 else 1 if t < P[10] + .02 else .25 if t < P[10] + .1 else 1)
def lire(f): return cv2.imread(f'{IM}/{f:05d}.jpg').astype(np.float32) / 255
def finir(f):
    t = f / FPS; I = lire(f); q = cv2.resize(I, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    k = 1 - liss(P[1] + .8, P[3] - .6, t)
    if k > 0:                                                        # rayons de lumière depuis le soleil
        g = np.clip(q.min(2) - .62, 0, 1) * 2.4; i = np.unravel_index(cv2.GaussianBlur(q.min(2), (0, 0), 9).argmax(), g.shape); C = (float(i[1]), float(i[0])); s = g
        for z in (1.12, 1.25, 1.5, 1.95, 2.7):
            M = np.float32([[z, 0, C[0] * (1 - z)], [0, z, C[1] * (1 - z)]]); s = .5 * s + .5 * cv2.warpAffine(s, M, (W // 4, H // 4))
        s = cv2.GaussianBlur(s, (0, 0), 1.6); I = I + cv2.resize(s, (W, H))[..., None] * np.float32([1., .95, .62]) * .42 * k
    b = cv2.GaussianBlur(np.clip(q - .55, 0, 1), (0, 0), 9); I = I + cv2.resize(b, (W, H)) * .35
    on = lampe(t)
    if on:                                                           # particules éclairées dans le faisceau
        y0 = int(t * 95) % 400; no = bn[y0:y0 + H // 4, 60:60 + W // 4]; force = np.interp(t, [LAMPE, P[7] - .2, P[7] + .4, P[8] + .6, P[10] - .1, P[10], FIN], [.085, .085, .03, .07, .07, .03, .02])
        I = I + cv2.resize(halo * (.35 + .9 * no), (W, H))[..., None] * np.float32([1., .80, .42]) * force * on
    I = I * vig; I = I + rg.standard_normal((H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None] * .010
    if t > FIN - .30: x = liss(FIN - .30, FIN - .02, t); I = I * (1 - x) + BOUCLE * x
    A = Image.fromarray((np.clip(I, 0, 1)[..., ::-1] * 255).astype(np.uint8)).convert('RGBA')
    fin = 1 - liss(FIN - .35, FIN - .05, t)
    # accroche : la profondeur, énorme, puis elle monte devenir la cible
    u = liss(P[1] - .35, P[1] + .25, t); hk = 1 - u if t < P[1] + .3 else (liss(FIN - .25, FIN, t) if t > FIN - .25 else 0)
    if hk > 0:
        z = 1 + .16 * math.exp(-t * 9) if t < 1 else 1 + .02 * t if t < 5 else 1.16; ff = pol(int(196 * z * (1 - .25 * u if t < 5 else 1))); texte(A, (W // 2, 960), fm(10898), ff, a=hk); texte(A, (W // 2, 1090), 'MÈTRES DE FOND', pol(58, 800), a=hk)
    # compteur
    a = liss(P[1], P[1] + .3, t) * (1 - liss(P[12] - .1, P[12] + .4, t))
    if a > 0:
        on2 = 1. if not NOIR + .15 < t < P[10] - .05 else .55
        texte(A, (W // 2, 262), f'−\u2009{fm(prof(t))} m', f_cpt, a=a * on2)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rounded_rectangle((290, 344, 790, 350), 3, fill=(255, 255, 255, int(70 * a))); d.rounded_rectangle((290, 344, 290 + max(6, int(500 * prof(t) / 10898)), 350), 3, fill=(255, 255, 255, int(235 * a * on2))); A.alpha_composite(L)
    for a0, b0, s in G:
        if a0 - .03 <= t < b0:
            z = 1 + .10 * math.exp(-(t - a0) * 16); y = 1330 if t < P[10] - .5 else 1500; ff = pol(int(78 * z)); s = s.upper()
            while ff.getlength(s) > 930: ff = pol(ff.size - 3)
            texte(A, (W // 2, y), s, ff, a=min(1, (t - a0 + (.05 if a0 > .1 else 1)) / .07) * (fin if t > FIN - .4 else 1))
    b = liss(P[11], P[11] + .4, t) * (1 - liss(P[12] + 1.6, P[12] + 2, t))
    if b > 0: texte(A, (W // 2, 148), 'Image de synthèse. Histoire vraie : sac filmé en 1998,', f_pt, a=b * .9); texte(A, (W // 2, 182), 'fosse des Mariannes (source : JAMSTEC)', f_pt, a=b * .9)
    return np.array(A.convert('RGB'))
BOUCLE = lire(SEULES[0] if SEULES else 0)
if SEULES:
    for f in SEULES: Image.fromarray(finir(f)).save(f'{OUT}-{f:05d}.jpg', quality=92)
    sys.exit()
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', SON, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '12M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-t', str(FIN), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as ex:
    for i in range(0, N, 8):
        for x in ex.map(finir, range(i, min(i + 8, N))): pr.stdin.write(x.tobytes())
pr.stdin.close(); pr.wait(); print('ok', OUT)
