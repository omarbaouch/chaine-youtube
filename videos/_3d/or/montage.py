"""Finition : halo, grain, compteur, sous-titres, son. python montage.py dossier_images son.wav sortie.mp4 [images,à,tester]"""
import cv2, numpy as np, json, sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(ICI + '/temps.json')); P = T['p']; FIN = T['fin']; FPS = 30; W, H = 1080, 1920
IM, SON, OUT = sys.argv[1:4]; SEULES = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; N = int(round(FIN*FPS)); PLG = P[8]+1.35; CHOC = P[6]+.02
F_ = [f for f in ('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf', ICI + '/Montserrat.ttf') if os.path.exists(f)][0]
def pol(t, g=900): f = ImageFont.truetype(F_, t); f.set_variation_by_axes([g]); return f
liss = lambda a, b, x: (lambda s: s*s*(3-2*s))(min(max((x-a)/(b-a), 0), 1)); fm = lambda n: f'{n:,}'.replace(',', '\u202f'); OR = (255, 214, 120)
# compteur : la masse d'or, de 27 g à 222 600 t (progression logarithmique)
LK = [(P[3]-.55, 27), (P[3]+.35, 12500), (P[4]-.45, 12500), (P[4]+.95, 2.437e9), (P[5]+.2, 2.437e9), (P[6]-.12, 2.437e9), (P[6]+.40, 2.226e11), (PLG+.25, 2.226e11), (P[9]+.45, 27)]
def masse(t):
    g = math.exp(np.interp(t, [k for k, _ in LK], [math.log(v) for _, v in LK]))
    if g < 1000: return f'{round(g)} g'
    if g < 1e6: k = g/1000; return (f'{k:.1f}'.replace('.', ',') if k < 100 and abs(k-round(k)) > .04 else f'{round(k)}') + ' kg'
    t_ = g/1e6; return fm(int(round(t_ if t_ < 1000 else (round(t_) if abs(t_-2437) < 1 or t_ > 222500 else round(t_, -1))))) + ' t'
mots = json.load(open(ICI + '/voix/or.mots.json'))
LG = [(3, 'VOICI TA PART'), (3, "DE TOUT L'OR"), (2, 'DU MONDE'), (2, '27 GRAMMES'), (4, "PLUS PETIT QU'UN DÉ"), (4, 'ET LE RESTE ?'), (2, 'ON RECULE'), (4, 'UN LINGOT DE BANQUE'), (4, '12 KILOS ET DEMI'), (4, "PLUS D'UN MILLION D'EUROS"), (2, "TOUT L'OR"), (5, 'DE LA BANQUE DE FRANCE'), (2, 'UN CUBE'), (3, 'DE 5 MÈTRES'),
      (4, 'ET CE MUR DORÉ'), (1, 'DERRIÈRE'), (4, 'DEPUIS LE DÉBUT ?'), (3, "C'EST TOUT L'OR"), (2, "QUE L'HUMANITÉ"), (4, 'A SORTI DE TERRE'), (4, 'IL EST HAUT COMME'), (2, 'UN IMMEUBLE'), (3, 'DE 7 ÉTAGES'), (2, "C'EST TOUT"), (1, 'PARTAGE-LE'), (5, 'ENTRE 8 MILLIARDS DE PERSONNES'), (5, 'ET IL TE RESTE ÇA')]
assert sum(k for k, _ in LG) == len(mots), (sum(k for k, _ in LG), len(mots)); G = []; i_ = 0
for k, tx in LG: G.append((mots[i_]['debut'], mots[i_+k-1]['fin'], tx)); i_ += k
G = [(a, min(b+.30, G[i+1][0] if i+1 < len(G) else FIN), tx) for i, (a, b, tx) in enumerate(G)]
def texte(sur, xy, s, f, fill=(255, 255, 255), a=1.):
    if a <= 0: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.text((xy[0], xy[1]+4), s, font=f, anchor='mm', fill=(0, 0, 0, 235)); L = L.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(L); d.text((xy[0], xy[1]+3), s, font=f, anchor='mm', fill=(0, 0, 0, 170)); d.text(xy, s, font=f, anchor='mm', fill=(*fill, 255))
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v*a)))
    sur.alpha_composite(L)
f_cpt, f_pt, f_su, f_mi = pol(118), pol(27, 600), pol(50, 800), pol(38, 700)
yy, xx = np.mgrid[0:H//4, 0:W//4].astype(np.float32); R2 = ((xx-W/8)/(W/8))**2 + ((yy-H/8)/(H/8))**2; vig = cv2.resize(1-.24*np.clip(R2-.35, 0, 1.4), (W, H))[..., None]; rg = np.random.default_rng(1)
OMB = (np.exp(-(np.maximum(np.abs(np.arange(H)-330)-90, 0)/150)**2)*.46).astype(np.float32)[:, None, None]
def lire(f): return cv2.resize(cv2.imread(f'{IM}/{f:05d}.jpg'), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
SOUS = [(P[1]+.15, P[2]+.75, '≈ 2 950 € au cours du 25 décembre 2026'), (P[3]+.2, P[4]-.35, 'le lingot des banques · ≈ 1,37 million d\'euros'), (P[4]+.7, P[5]+.15, "tout l'or de la Banque de France"), (P[6]+.35, PLG-.1, "tout l'or extrait depuis toujours : un cube de 22,6 m"), (P[9]-.05, FIN-.35, '222 600 t ÷ 8,3 milliards de personnes')]
def finir(f):
    t = f/FPS; I = lire(f); q = cv2.resize(I, (W//4, H//4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(q-.62, 0, 1), (0, 0), 9) + .6*cv2.GaussianBlur(np.clip(q-.80, 0, 1), (0, 0), 26); I = I + cv2.resize(b, (W, H))*.42
    I = np.clip(I, 0, 1.2); I = I + .10*(I-.5)*np.clip(I, 0, 1)*(1-np.clip(I, 0, 1))*4; m_ = I.mean(2, keepdims=True); I = m_ + (I-m_)*1.04; ch_ = np.clip((I[..., 2]-I[..., 0])*1.6, 0, 1); I[..., 1] *= 1+.036*ch_; I[..., 2] *= 1-.025*ch_      # l'or tire vers le jaune, pas vers le cuivre
   
    ch = math.exp(-max(t-CHOC, 0)*6)*(t >= CHOC); I = I*(1+.35*ch)                                                       # éclat au moment de la révélation
    I = I*vig + rg.standard_normal((H//2, W//2)).astype(np.float32).repeat(2, 0).repeat(2, 1)[..., None]*.009
    I = I*(1 - OMB*min(1, max(0, float(I[210:460, 160:920].mean())-.30)*2.6)); x = liss(FIN-.20, FIN-.02, t); I = I*(1-x) + BOUCLE*x if x > 0 else I
    A = Image.fromarray((np.clip(I, 0, 1)[..., ::-1]*255).astype(np.uint8)).convert('RGBA'); fin = 1-liss(FIN-.40, FIN-.12, t)
    hk = 1-liss(P[1]-.25, P[1]+.05, t) if t < P[1]+.1 else liss(FIN-.16, FIN-.02, t)                                     # accroche écrite dès la 1re image
    if hk > 0: texte(A, (W//2, 262), 'TA PART DE TOUT', pol(66, 800), a=hk); texte(A, (W//2, 372), "L'OR DU MONDE", pol(int(103*(1+.08*math.exp(-t*9) if t < 1 else 1))), fill=OR, a=hk)
    a = liss(P[1]-.05, P[1]+.15, t)*fin
    if a > 0:
        mur = P[5]+.25 < t < CHOC; s_ = '? tonnes' if mur else masse(t); z = 1 + (.34*math.exp(-(t-CHOC)*7) if t >= CHOC else 0) + (.10*math.exp(-(t-P[1])*9)); texte(A, (W//2, 300), s_, pol(int(118*z)), fill=OR, a=a)
    for a0, b0, s in SOUS:
        a = liss(a0, a0+.25, t)*(1-liss(b0-.2, b0, t)); ff = pol(38, 700)
        while ff.getlength(s) > 960: ff = pol(ff.size-1, 700)
        texte(A, (W//2, 392), s, ff, a=a)
    for k_, (a0, b0, s) in enumerate(G):
        if a0-.03 <= t < min(b0, G[k_+1][0]-.03 if k_+1 < len(G) else 99):
            if t < P[1]-.2: continue                                                                                  # l'accroche écrite en haut suffit
            z = 1+.10*math.exp(-(t-a0)*16); ff = pol(int(78*z))
            while ff.getlength(s) > 930: ff = pol(ff.size-3)
            texte(A, (W//2, 1340), s, ff, a=min(1, (t-a0+.05)/.07)*(fin if t > FIN-.5 else 1))
    b = liss(P[7]+.3, P[7]+.6, t)*(1-liss(P[8]-.3, P[8], t)); texte(A, (W//2, 1560), 'Image de synthèse, chiffres réels (World Gold Council, novembre 2026).', f_pt, a=b*.9)
    return np.array(A.convert('RGB'))
BOUCLE = lire(SEULES[0] if SEULES else 0)
if SEULES:
    for f in SEULES: Image.fromarray(finir(f)).save(f'{OUT}-{f:05d}.jpg', quality=92)
    sys.exit()
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', SON, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '16M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-t', str(N/FPS), '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as ex:
    for i in range(0, N, 8):
        for x in ex.map(finir, range(i, min(i+8, N))): pr.stdin.write(x.tobytes())
pr.stdin.close(); assert pr.wait() == 0; print('ok', OUT)
