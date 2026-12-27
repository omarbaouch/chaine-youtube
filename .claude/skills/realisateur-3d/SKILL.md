---
name: realisateur-3d
description: Direction artistique de la chaîne depuis le 25/12/2026 (décision d'Omar) — toutes les vidéos sont des plans-séquences en 3D Blender dans l'esprit de « La chute ». À charger AVANT de choisir un sujet, d'écrire un script, une scène Blender, un son ou une miniature. Contient la signature visuelle, la méthode de réalisation, les contrôles et les temps de calcul.
---

# Réalisateur 3D — « un seul plan »

Omar, 25/12/2026 : « On va changer notre direction artistique, on va faire que ce genre de vidéo. Blender. Sois créatif. »
« Ce genre » = « La chute » (`videos/_3d/chute/`). Modèle à utiliser pour écrire et réaliser : **Claude Opus 5.6** (demande d'Omar).
Ce skill passe avant `monteur-chaine` pour l'image ; restent valables là-bas : n°1 (on voit ce qu'on dit), n°14 (publication),
n°21-22 (émotion), n°23 (choc dès la 1re seconde), n°24 (on sait de quoi on parle). La voix et la musique : `voix-off-emotion`.

## 1. La signature (ce qui rend une vidéo reconnaissable sans logo)
1. **Un seul plan, jamais de coupe.** La caméra tombe, rapetisse, recule ou entre dans l'objet. Le voyage EST l'histoire.
2. **Un compteur** en haut de l'image, qui mesure le voyage : mètres, degrés, millimètres, euros, années. Une seule unité par film.
3. **Un objet banal au bout** (sac plastique, assiette, silhouette humaine) : c'est lui qui donne l'échelle et la claque finale.
4. **Une couleur par film**, tenue du début à la fin (rouge sang, bleu glace, or au couchant…). Deux films de suite n'ont pas la même.
5. **Tout est vrai** : chaque arrêt du voyage a une source. « Image de synthèse. Histoire vraie » à l'écran.

## 2. Choisir un sujet
Un sujet passe s'il coche les 5 :
- la fin se dit en 5 mots et surprend (« Un sac plastique. » / « Grand comme une assiette. ») ;
- le voyage a une direction évidente (descendre, rapetisser, reculer, entrer) ;
- la première image arrête le pouce sans texte ;
- 3 à 5 arrêts reconnaissables, chacun modélisable avec une silhouette nette ;
- au moins 2 sources solides par arrêt.
Réserve d'idées : `videos/_strategie/brainstorm-3d.md`.

## 3. Écrire
- 0 à 3 s : le choc ET le sujet nommé (n°23 + n°24), à la voix et à l'écran.
- Un arrêt toutes les 4 à 6 s ; entre deux arrêts, quelque chose d'éclairé traverse l'image.
- 70 à 90 mots pour 35 s. Le silence le plus long est juste avant la révélation.
- La dernière phrase et la dernière image raccordent sur la première (boucle).

## 4. Réaliser : la boucle regarder → critiquer → refaire
C'est ici que se joue la qualité. Ne jamais lancer un rendu complet sans avoir REGARDÉ les images (outil Read).
1. **Image d'ambiance** : une seule image fixe par film, le moment le plus fort (`videos/_3d/_atelier/planches.py`, 15 à 45 s de calcul
   en 270×480). Si elle n'arrête pas le pouce, changer de sujet ou de cadre, pas de matière.
2. **Planche** : 12 images réparties sur le film, petit format (`scene.py --only … --scale 25 --spp 8`, ou workflow « Short 3D », étape `planche`).
   Pour chaque image, écrire ce qu'on voit sans lire le texte. Si la réponse est « du noir » ou « une forme », refaire.
3. **Animatique** : le film entier à 25 % et 10 i/s avec la voix, pour juger le rythme.
4. **Rendu final**, puis `python videos/_3d/_atelier/noir.py film.mp4`, puis une planche du MP4 fini.

Grille de critique (tout doit être vrai) :
- [ ] sujet reconnaissable en moins d'une seconde à la taille d'un timbre ;
- [ ] silhouette détachée du fond (contre-jour, liseré ou brume derrière) ;
- [ ] trois lumières qui ont un rôle : principale, contre, ambiance ; aucune plaque blanche brûlée sur le métal ou la peau mouillée ;
- [ ] un repère d'échelle connu (humain, assiette, pièce) ;
- [ ] de la matière à deux échelles (grand bruit + petit relief), jamais une surface unie ;
- [ ] de l'air : poussière, neige, bulles, brume ;
- [ ] pas de trou noir de plus de 1,5 s, sauf le silence voulu avant la révélation ;
- [ ] rien d'important sous le compteur (haut 20 %) ni sous les boutons (bas 20 %, droite 12 %).

## 5. Ce que « La chute » nous apprend
- À garder : la première image, le compteur, le noir total avant le sac, le sac à la fin.
- À corriger : 11 s presque noires sur 36 (mesuré avec `noir.py` : 8,2 à 11,8 s et 23,5 à 26 s) ; le cachalot est une tache grise qu'on ne reconnaît pas ; le sujet n'est pas annoncé.
- Un animal se montre par sa partie la plus lisible (l'œil, la mâchoire, la queue), pas en entier dans le noir.

## 6. Technique
- `pip install bpy==5.3.1` (Python 3.13), moteur Cycles, processeur seul. Point de départ : `videos/_3d/chute/scene.py` (courbes, matières
  dans l'eau, caméra, lampe) et `_atelier/planches.py` (matières, lumières, tunnel, neige, œil, métal, silhouette humaine).
- Tout est modélisé par code : aucun modèle téléchargé sans licence vérifiée (CC0 seulement), aucune marque, aucun personnage connu.
- Un piège vu : une lampe `AREA` trop petite se reflète en carré blanc sur l'or et la peau mouillée → l'agrandir ou baisser `Coat Weight`.
- **Temps de calcul mesuré** (« La chute », 1080×1920, 20 échantillons) : 15,3 h de machine pour 36 s, soit ≈ 25 min de machine par seconde
  de film ; 2 h réelles sur 20 machines. Estimation pour 5 min de film : 6 à 7 h réelles. Un job GitHub s'arrête à 6 h : découper en vagues.
- Un décor sert deux fois : version verticale (Short) et horizontale (film long) avec un autre cadrage, pas un recadrage de l'image.

## 7. Règles YouTube à ne pas perdre
- « Contenu inauthentique » : YouTube refuse de rémunérer ce qui semble fabriqué au moule. Garder la signature, mais changer à chaque film
  le monde, la couleur, le mouvement de caméra et la construction du récit.
- Cocher « contenu modifié ou synthétique » quand une scène peut passer pour une vraie image.
- Pas de choc gratuit : la peur vient de la vérité, jamais du gore.

## 8. Leçons de « Kola » (film n°1, 25/12/2026)
- Partir de `_atelier/outils.py` (courbes, matières, formes, lumières, caméra continue même à la verticale) et de `kola/scene.py`.
- **Sortie par changement d'échelle** : la caméra finit dans le noir, puis recule de façon exponentielle hors d'un détail minuscule (0,3 mm → 60 cm)
  jusqu'au cadre de la 1re image. C'est la boucle parfaite, à réinventer à chaque film, pas à recopier.
- Faire vérifier le script AVANT la voix : l'agent fact-checker a trouvé une phrase fausse (la peau de la pomme) et trois à nuancer.
- Taches blanches sur la roche = reflet du vernis (`Coat`) non relié au relief : brancher le relief sur `Coat Normal` ou mettre `coat=0`.
- Deux maillages qui se suivent dans le même plan doivent partager la même fonction de relief à la jonction, sinon une couture apparaît :
  regarder 8 images serrées autour de CHAQUE jonction avant le rendu complet.
- Rendu à 75 % avec 22 échantillons, agrandi au montage. 987 images : 2 h 10 réelles sur 20 machines. Correction d'une seule plage :
  entrée `plage` du workflow (`--de 505 --a 670`), 25 min. ATTENTION : elle remplace les images-*.tar de la Release, télécharger d'abord les premières.
- `temps.py` calcule `temps.json` depuis la voix. Un score de fidélité bas sur la 1re phrase = la réécrire, pas seulement la relancer.

## 9. Leçons de « L'or » (film n°2, 27/12/2026)
- **Le métal ne montre que ce qu'il reflète.** Un or éclairé mais sans rien à refléter = paille, brique ou contreplaqué. Recette : lueurs dorées dans le ciel
  (visibles seulement dans les reflets, `Is Camera Ray`), multipliées par de gros nuages sombres ; couleur de l'or (1, .67-.77, .18-.29) ; jamais de lueur
  uniforme et forte, qui vire au beige.
- Un maillage créé avec `polygons.add` est lissé par défaut : appeler `me.shade_flat()` sur les objets à facettes, sinon effet panier tressé et scintillement
  (mesuré : 17 contre 4 sur 255 entre deux images).
- **Voyage d'échelle** : décrire la caméra « en distances » (log de la distance, azimut, hauteur, cible divisée par la distance). Le même cadrage marche de 5 cm
  à 28 m, sans à-coup, et la boucle retombe exactement sur la 1re image.
- **Cacher la réponse dans le décor dès la 1re image** (le mur doré flou), puis la révéler : compteur sur « ? », silence de 0,35 s, recul brutal.
- Tache inexpliquée dans un reflet : chercher quel objet hors champ s'y reflète, puis couper son `visible_glossy` tant que la caméra est près.
- Écouter la 1re phrase comme un inconnu : « c'est ta part » s'entend « c'est à part ». Whisper avait raison.
- Sous-titres à y = 1340 : aucun visage ni objet clé entre 1290 et 1390.
