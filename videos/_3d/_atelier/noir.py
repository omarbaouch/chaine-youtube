"""Contrôle « pas de trou noir » : python noir.py video.mp4 [seuil_s]. Liste les passages où moins de 3 % de l'image est éclairée
(compteur et sous-titres exclus) pendant plus de 1,5 s. Sur « La chute » : 11 s presque noires sur 36, deux trous (8,2-11,8 s et 23,5-26 s)."""
import subprocess, sys
import numpy as np
SEUIL = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
brut = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'fps=4,scale=108:192,format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(brut, np.uint8).reshape(-1, 192, 108); z = np.concatenate([a[:, 40:125], a[:, 155:]], 1); noir = (z > 60).mean((1, 2)) < .03
print(f'{noir.sum() / 4:.1f} s presque noires sur {len(a) / 4:.1f} s'); debut = None; trop = 0
for i, n in enumerate([*noir, False]):
    if n and debut is None: debut = i
    if not n and debut is not None:
        if (i - debut) / 4 > SEUIL: trop += 1; print(f'  TROU NOIR de {debut / 4:.1f} à {i / 4:.1f} s')
        debut = None
sys.exit(1 if trop else 0)
