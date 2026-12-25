"""Finition : halo, grain, compteur, sous-titres, son. python montage.py dossier_images son.wav sortie.mp4 [images,à,tester]"""
import cv2, numpy as np, json, sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; FPS = 30; W, H = 1080, 1920
IM, SON, OUT = sys.argv[1:4]; SEULES = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; N = int(round(FIN*FPS)); PLONGE = P[3]+.25; NOIR = P[8]-.35
F_ = [f for f in ('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf', ICI + '/Montserrat.ttf') if os.path.exists(f)][0]
def pol(t, g=900): f = ImageFont.truetype(F_, t); f.set_variation_by_axes([g]); return f
liss = lambda a, b, x: (lambda s: s*s*(3-2*s))(min(max((x-a)/(b-a), 0), 1)); fm = lambda n: f'{n:,}'.replace(',', '\u202f')
KP = [(PLONGE+.75, 0), (P[4]+.2, 5200), (P[4]+1.5, 6700), (P[5]-.4, 6700), (P[5]+.5, 7000), (P[5]+2.4, 7000), (P[6]-.6, 10600), (P[6]+.5, 12000), (P[7]-.4, 12000), (P[7]+.5, 12262)]
prof = lambda t: int(round(np.interp(t, [k[0] for k in KP], [k[1] for k in KP])))
mots = json.load(open(ICI + '/voix/kola.mots.json'))
LG = [(2, 'DOUZE KILOMÈTRES'), (2, 'DE PROFONDEUR'), (3, "ET C'EST LARGE"), (3, 'COMME UNE ASSIETTE'), (5, "C'EST LE TROU LE PLUS"), (3, 'PROFOND DU MONDE'), (2, 'EN RUSSIE'), (2, 'ON DESCEND'), (5, 'PLUS DE 6 000 MÈTRES'), (4, 'DES FOSSILES DE PLANCTON'), (5, "VIEUX DE 2 MILLIARDS D'ANNÉES"),
      (3, '7 000 MÈTRES'), (4, 'LE TUBE A CASSÉ'), (4, '5 KM DE MÉTAL'), (3, 'SONT COINCÉS DESSOUS'), (3, '12 000 MÈTRES'), (4, 'ENVIRON 200 °C'), (4, 'LA ROCHE SE DÉFORME'), (3, 'COMME DU PLASTIQUE'), (5, 'APRÈS PLUS DE 20 ANS'), (2, 'ILS ABANDONNENT'), (5, 'MAIS SI LA TERRE ÉTAIT'), (2, 'UNE POMME…'), (4, 'ILS AURAIENT À PEINE'), (3, 'ENTAMÉ LA PEAU')]
assert sum(k for k, _ in LG) == len(mots), (sum(k for k, _ in LG), len(mots)); G = []; i_ = 0
for k, tx in LG: G.append((mots[i_]['debut'], mots[i_+k-1]['fin'], tx)); i_ += k
G = [(a, min(b+.30, G[i+1][0] if i+1 < len(G) else FIN), tx) for i, (a, b, tx) in enumerate(G)]
def texte(sur, xy, s, f, fill=(255, 255, 255), a=1.):
    if a <= 0: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.text((xy[0], xy[1]+4), s, font=f, anchor='mm', fill=(0, 0, 0, 210)); L = L.filter(ImageFilter.GaussianBlur(13)); d = ImageDraw.Draw(L); d.text((xy[0], xy[1]+3), s, font=f, anchor='mm', fill=(0, 0, 0, 160)); d.text(xy, s, font=f, anchor='mm', fill=(*fill, 255))
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v*a)))
    sur.alpha_composite(L)
f_cpt, f_pt, f_su, f_mi = pol(104), pol(27, 600), pol(47, 800), pol(38, 700)
yy, xx = np.mgrid[0:H//4, 0:W//4].astype(np.float32); R2 = ((xx-W/8)/(W/8))**2 + ((yy-H/8)/(H/8))**2; vig = cv2.resize(1-.26*np.clip(R2-.35, 0, 1.4), (W, H))[..., None]; rg = np.random.default_rng(1)
OMB = (.48*np.exp(-(np.maximum(np.arange(H)-290, 0)/190)**2)).astype(np.float32)[:, None, None]                        # ombre derrière le compteur, seulement si l'image est claire
def lire(f): return cv2.resize(cv2.imread(f'{IM}/{f:05d}.jpg'), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
def finir(f):
    t = f/FPS; I = lire(f); q = cv2.resize(I, (W//4, H//4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(q-.60, 0, 1), (0, 0), 10); I = I + cv2.resize(b, (W, H))*.38
    I = I*(vig if P[3] < t < P[8] else .5+.5*vig); I = I + rg.standard_normal((H//2, W//2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None]*.010
    I = I*(1 - OMB*min(1, max(0, float(I[180:360, 200:880].mean())-.42)*2.2)); x = liss(FIN-.22, FIN-.02, t); I = I*(1-x) + BOUCLE*x if x > 0 else I
    A = Image.fromarray((np.clip(I, 0, 1)[..., ::-1]*255).astype(np.uint8)).convert('RGBA'); fin = 1-liss(FIN-.45, FIN-.15, t)
    # accroche : la profondeur et le sujet, dès la 1re image (et au raccord de boucle)
    hk = 1-liss(P[2]+.3, P[2]+.65, t) if t < P[3] else liss(FIN-.18, FIN-.02, t)
    if hk > 0: z = 1+.14*math.exp(-t*9) if t < 1 else 1; texte(A, (W//2, 300), 'LE TROU LE PLUS PROFOND DU MONDE', f_su, a=hk); texte(A, (W//2, 425), f'{fm(12262)} m', pol(int(178*z)), a=hk)
    a = liss(PLONGE+.6, PLONGE+.9, t)*(1-liss(NOIR-.1, NOIR+.2, t))
    if a > 0:
        texte(A, (W//2, 262), f'−\u2009{fm(prof(t))} m', f_cpt, a=a); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rounded_rectangle((290, 344, 790, 350), 3, fill=(255, 255, 255, int(70*a))); d.rounded_rectangle((290, 344, 290+max(6, int(500*prof(t)/12262)), 350), 3, fill=(255, 255, 255, int(235*a))); A.alpha_composite(L)
    a = liss(P[4]+1.4, P[4]+1.7, t)*(1-liss(P[5]-.6, P[5]-.35, t)); texte(A, (W//2, 1440), 'Vus au microscope', f_mi, a=a*.95)
    a = liss(P[9]-.1, P[9]+.25, t)*fin; texte(A, (W//2, 262), '−\u20090,08 mm', f_cpt, a=a); texte(A, (W//2, 350), 'le même trou, à l\'échelle d\'une pomme', f_mi, a=a)
    for k_, (a0, b0, s) in enumerate(G):
        if a0-.03 <= t < min(b0, G[k_+1][0]-.03 if k_+1 < len(G) else 99):
            z = 1+.10*math.exp(-(t-a0)*16); ff = pol(int(76*z))
            while ff.getlength(s) > 930: ff = pol(ff.size-3)
            texte(A, (W//2, 1330), s, ff, a=min(1, (t-a0+(.05 if a0 > .1 else 1))/.07)*(fin if t > FIN-.5 else 1))
    b = liss(P[2]+1.6, P[2]+1.9, t)*(1-liss(PLONGE+.1, PLONGE+.5, t))
    texte(A, (W//2, 1560), 'Image de synthèse. Histoire vraie : forage de Kola, 1970-1992.', f_pt, a=b*.9); texte(A, (W//2, 1596), "Aujourd'hui, le trou est fermé par un couvercle soudé.", f_pt, a=b*.9)
    return np.array(A.convert('RGB'))
BOUCLE = lire(SEULES[0] if SEULES else 0)
if SEULES:
    for f in SEULES: Image.fromarray(finir(f)).save(f'{OUT}-{f:05d}.jpg', quality=92)
    sys.exit()
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', SON, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '14M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-t', str(N/FPS), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as ex:
    for i in range(0, N, 8):
        for x in ex.map(finir, range(i, min(i+8, N))): pr.stdin.write(x.tobytes())
pr.stdin.close(); assert pr.wait() == 0; print('ok', OUT)
