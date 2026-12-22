# Miniatures : « Prix des cigarettes 2027 : qui touche quoi ? »

**À publier : texte A** (recette T10 du beurre, inchangée : un objet réel + UN chiffre). B et C servent seulement à Test & Compare.
Le titre teste T11 : ne changer **qu'une chose à la fois**. Ne pas toucher à la miniature avant la mesure du titre (48-72 h).

Chiffre : **0,97 €** = ce qui reste au fabricant sur un paquet à 13,50 €, **barème 2026** (Douanes, page du 05/01/2026).
Ce n'est pas un bénéfice : tabac, usine, transport et marge compris. Jamais « il gagne 0,97 € » à côté.
Il est dit et affiché dès 0 s dans la vidéo, sur le même paquet neutre : la miniature tient sa promesse.

Loi Évin (non négociable, sur les 3 versions) : aucune marque, aucun logo, aucun nom de produit, aucun fumeur, aucune cigarette
allumée, aucune fumée. Le paquet est **neutre**, couleur du paquet neutre français (olive brun-vert mat, référence Pantone 448 C,
environ `#4A412A`), fermé, face avant **sans aucun texte lisible**.

---

## 1. Concept A : miniature de secours composée par le studio (1280 × 720)

À utiliser seulement si Omar ne génère pas l'image (règle 14 : l'image générée reste préférée ; règle 16.4 : une capture brute du rendu ne suffit pas, d'où la recomposition ci-dessous).

**Image source**
- Prendre le plan du paquet neutre des 5 premières secondes, **couche vidéo seule** (sans sous-titres, sans l'étiquette
  « PAQUET DE CIGARETTES · 0,97 € », sans annotation). Si on ne peut pas sortir la couche seule : image du rendu 1920 × 1080 prise
  avant l'arrivée du texte, et recadrage **au-dessus de y = 840** (zone des sous-titres exclue).
- Recadrage 16:9 dans cette zone : 1493 × 840 px (x choisi pour garder le paquet à droite), puis mise à l'échelle 1280 × 720.
- Si aucun paquet net n'existe dans le rendu : ne pas faire de miniature de secours avec un autre objet ; prévenir.

**Composition (coordonnées en px sur 1280 × 720)**
- Fond : dégradé uni **bleu nuit** `#0B1F3A` (bords) → `#13335C` (centre gauche), vignette 25 %. Le rush est flouté (12 px) et
  assombri (−35 %) derrière le paquet si le décor est chargé. Pas de rouge, pas de blanc, pas de noir en fond.
- Paquet : à droite, boîte englobante **x 700 → 1180, y 110 → 640** (environ 40 % de la largeur), légère rotation de 6°,
  détouré, ombre portée douce `#000000` à 45 %, lumière latérale chaude depuis la gauche. Accentuation +20 %, contraste +12 %.
- Chiffre : pastille à gauche, **x 48 → 628, y 250 → 470** (580 × 220), coins arrondis 28 px, couleur **orange** `#F26B1D`, opacité 100 %.
  Texte « 0,97 € » centré dans la pastille : **Inter Black** (sinon Montserrat Black), **170 px**, blanc `#FFFFFF`,
  contour noir `#000000` **10 px**, ombre portée `#000000` 50 %, décalage 6 px. Espace insécable entre 97 et €.
  Largeur du texte ≈ 535 px : il tient dans la pastille avec ≈ 22 px de marge de chaque côté.
- Zone interdite : **x > 1080 et y > 610** (durée de la vidéo) : ni texte ni détail important.
- Aucun autre texte, aucun logo de la chaîne, aucune flèche.

**Contrôle à 168 px de large** (échelle ≈ 0,13) : le chiffre fait ≈ 22 px de haut, lisible ; le paquet reste identifiable par sa couleur
olive et sa forme. Vérifier aussi en niveaux de gris : pastille et fond doivent rester bien séparés.

---

## 2. Trois textes pour Test & Compare

| | Texte (3 à 5 mots) | Émotion | Pourquoi / limite |
|---|---|---|---|
| **A** | **0,97 €** | choc | Recette T10. Seul chiffre, aucune explication : la curiosité « 0,97 € de quoi ? » renvoie au titre « qui touche quoi ? ». |
| **B** | **Le fabricant : 0,97 €** | injustice inversée | Le plus clair et le plus honnête : dit à qui va le chiffre. Moins de mystère. |
| **C** | **13,50 € → 0,97 €** | contraste | Contraste visible en 1 s (règle 16, 5 ter). Risque : on peut croire que 0,97 € est le coût de fabrication ; la vidéo dit « ce qui reste au fabricant, coûts compris », donc acceptable, mais dernier choix. |

Le titre ne contient aucun de ces mots : texte et titre se complètent. Interdits sur la miniature : « 82 % » (Short déjà fait),
« 11,14 € » (réponse de la devinette 1 à 0:40), toute répartition 2027, toute marque.

---

## 3. Prompts prêts à coller (ChatGPT ou Gemini)

Après génération : vérifier qu'aucune lettre, marque ou logo n'est apparu sur le paquet (sinon régénérer), que le chiffre est
exactement celui demandé, avec une virgule. À la mise en ligne, cocher dans YouTube Studio **« Contenu modifié ou synthétique »**
(Détails → « Contenu modifié ») : la main et le paquet sont des images réalistes générées par IA.

### Prompt A : « 0,97 € »
```text
Crée une image horizontale 16:9 (1280 x 720), photo hyperréaliste, très nette et très contrastée.
Sujet unique : une main d'adulte, de profil, tient un paquet de cigarettes fermé, en très gros plan, à droite du centre. Le paquet est un paquet neutre français : carton mat couleur olive brun-vert foncé (proche du Pantone 448 C), sous un film plastique transparent qui accroche la lumière. Sa face avant est entièrement unie : aucun texte, aucune lettre, aucun logo, aucune image.
Lumière latérale chaude venant de la gauche, reflets nets sur le film plastique.
Fond bleu nuit uni, sans décor. Garde 35 à 40 % de l'image vide, à gauche.
Dans ce vide, à gauche, sur une pastille orange vif aux coins arrondis, écris en énorme, en blanc, police très épaisse type Inter Black, avec un contour noir épais, sur une seule ligne, avec une virgule : 0,97 €
C'est le seul texte de l'image. Il ne touche ni la main ni le paquet et reste lisible sur un téléphone.
Laisse le coin en bas à droite libre : ni texte ni détail important.
Aucune cigarette sortie du paquet, aucune cigarette allumée, aucune fumée, aucun visage, aucune bouche, aucun cendrier, aucune marque, aucun logo, aucun autre objet.
```
Mention : cocher « Contenu modifié ou synthétique ».

### Prompt B : « Le fabricant : 0,97 € »
```text
Crée une image horizontale 16:9 (1280 x 720), photo hyperréaliste, très nette et très contrastée.
Sujet unique : une main d'adulte tient un paquet de cigarettes fermé, en très gros plan, à droite du centre, légèrement incliné vers le spectateur. C'est un paquet neutre français : carton mat couleur olive brun-vert foncé (proche du Pantone 448 C), film plastique transparent. Sa face avant est entièrement unie : aucun texte, aucune lettre, aucun logo, aucune image.
Lumière latérale chaude venant de la gauche.
Fond bleu pétrole uni, sans décor. Garde 35 à 40 % de l'image vide, à gauche.
Dans ce vide, à gauche, écris sur deux lignes, police très épaisse type Inter Black, avec un contour noir épais :
- première ligne, en blanc, plus petite : Le fabricant :
- deuxième ligne, énorme, en jaune vif, avec une virgule : 0,97 €
C'est le seul texte de l'image. Il ne touche ni la main ni le paquet et reste lisible sur un téléphone.
Laisse le coin en bas à droite libre : ni texte ni détail important.
Aucune cigarette sortie du paquet, aucune cigarette allumée, aucune fumée, aucun visage, aucune bouche, aucun cendrier, aucune usine, aucune marque, aucun logo, aucun autre objet.
```
Mention : cocher « Contenu modifié ou synthétique ».

### Prompt C : « 13,50 € → 0,97 € »
```text
Crée une image horizontale 16:9 (1280 x 720), photo hyperréaliste, très nette et très contrastée.
Sujet unique : une main d'adulte pose un paquet de cigarettes fermé sur un comptoir sombre, en très gros plan, à droite du centre. C'est un paquet neutre français : carton mat couleur olive brun-vert foncé (proche du Pantone 448 C), film plastique transparent. Sa face avant est entièrement unie : aucun texte, aucune lettre, aucun logo, aucune image.
Lumière latérale chaude venant de la gauche.
Fond bleu nuit uni, sans décor. Garde 35 à 40 % de l'image vide, à gauche.
Dans ce vide, à gauche, écris sur une seule ligne, police très épaisse type Inter Black, avec un contour noir épais :
d'abord 13,50 € en blanc, plus petit, barré d'un trait jaune ; puis une flèche épaisse vers la droite ; puis 0,97 € en énorme, en jaune vif. Garde les virgules.
C'est le seul texte de l'image. Il ne touche ni la main ni le paquet et reste lisible sur un téléphone.
Laisse le coin en bas à droite libre : ni texte ni détail important.
Aucune cigarette sortie du paquet, aucune cigarette allumée, aucune fumée, aucun visage, aucune bouche, aucun cendrier, aucun ticket de caisse lisible, aucune marque, aucun logo, aucun autre objet.
```
Mention : cocher « Contenu modifié ou synthétique ».

---

## Contrôle avant mise en ligne
- Chiffre exact « 0,97 € » avec virgule ; aucun autre chiffre que ceux prévus (13,50 € seulement en C).
- Aucune marque, aucun logo, aucune lettre sur le paquet, aucune fumée, aucune cigarette sortie, aucun visage de fumeur.
- Fond ni rouge, ni blanc, ni noir ; lisible à 168 px de large ; coin bas droit libre.
- Le même paquet neutre olive est visible dans les 5 premières secondes de la vidéo.
- Jamais « bénéfice » ni « gagne » à côté du 0,97 €.
- Image générée : case « Contenu modifié ou synthétique » cochée.
