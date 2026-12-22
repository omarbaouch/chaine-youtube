# Rapport du relecteur final : « Prix des cigarettes 2027 : qui touche quoi ? » (22/12/2026)

## Verdict
- **Prêt pour la production** : ORANGE. On corrige et on publie. Les 5 ROUGES sont des changements d'image ou de texte de 2 minutes, sans nouveau calcul.
- **Résumé** : le fond est solide. Les chiffres sont identiques partout (voix = écran = source = description), aucun nom de marque n'est écrit, le barème 2027 n'est jamais présenté comme officiel, la réponse 36 / 5 / 9 c arrive à 92-95 % et n'apparaît dans aucun Short, ni dans le titre, ni dans la miniature. Il reste deux types de problèmes. D'abord, 3 plans montrent des paquets neutres étrangers en plein écran : un paquet neutre porte quand même le nom de la marque (loi Évin). Ensuite, 2 plans montrent une autre usine que celle dont parle la voix (règle n°1). S'y ajoutent 2 erreurs dans la bande-annonce s1.
- Durée calculée sur les segments réels de la voix n°2 : **7 min 46 s** (466 s), plus courte que les 8 min 42 s prévues par le script.

## ROUGE : bloquant, à corriger avant le rendu final
Attention : `episodes/cigarettes/montage.json` est **généré** par `videos/cigarettes/_workspace/montage_src.py`. Chaque correction du montage doit aussi être faite dans `montage_src.py`, sinon le prochain lancement l'efface.

**R1. Loi Évin : paquets neutres étrangers lisibles en plein écran (p083, p089, Short s2 plan 1)**
Un paquet neutre (en Australie, en Belgique, en France) porte toujours le **nom de la marque** en police standard. Le repérage a refusé les « paquets à logo », mais pas les noms écrits. Ces images de 3 800 à 4 100 px passent en plein écran 1080p ou 1920 px de haut : les noms sont lisibles. p086 (cartons bosniaques) est déjà flouté par le format `schema` : rien à faire.
- `episodes/cigarettes/montage.json`, scène **p083** : `"format": "rush"`, `"punch": {"a": 2.47, "texte": "− 8 %"}`, `"surtitre": "Tabac vendu, 2025 contre 2024"` →
  `"format": "schema"`, `"etiquette_schema": "Tabac vendu, 2025 contre 2024"`, `"schema": {"type": "chiffre", "valeur": 8, "prefixe": "− ", "suffixe": " %", "decimales": 0, "legende": "de tabac vendu en un an", "revele_a": 2.47, "source": "C. Hill, 2026 (d'après les Douanes)"}` (supprimer `punch` et `surtitre` ; le rush garde sa place, mais flouté et assombri en fond).
  `montage_src.py` ligne 121 : `rush("neutre:C3",punch=punch("p083","− 8 %","Huit pour cent"),surtitre="Tabac vendu, 2025 contre 2024")` → `sc("Tabac vendu, 2025 contre 2024",ch(8,"de tabac vendu en un an",prefixe="− ",suffixe=" %",decimales=0,revele_a=t("p083","Huit pour cent")),m="neutre:C3")`
- Scène **p089** : `"format": "rush"`, `"surtitre": "1er janvier 2027, selon la presse"` →
  `"format": "schema"`, `"etiquette_schema": "1er janvier 2027, selon la presse"`, `"schema": {"type": "chiffre", "valeur": 286, "decimales": 0, "legende": "références en hausse", "revele_a": 2.9, "source": "jechange, 05/12/2026"}` (supprimer `surtitre`).
  `montage_src.py` ligne 127 : `rush("neutre2:C7",surtitre="1er janvier 2027, selon la presse")` → `sc("1er janvier 2027, selon la presse",ch(286,"références en hausse",decimales=0,revele_a=t("p089","deux cent")),m="neutre2:C7")`
- `videos/_shorts/cigarettes/s2-hausse.json`, plans[0].medias : `"wc:File:Cigarettes plain packaging in Australia, 2024 mi.jpg"` → `"pi:4862981"` (paquet ouvert, déjà vérifié à l'œil pour le plan p052). Le script des Shorts ne sait pas flouter : il faut changer l'image.

**R2. Règle n°1 : p005, la vignette « L'usine » montre un atelier de liquide pour cigarette électronique**
pi:5044036 = « e cigarette, liquid, bottle, vape, laboratory ». La voix parle de l'usine de cigarettes.
- `montage.json`, p005, medias[1] : `{"media_ref": "pi:5044036", "legende": "L'usine"}` → `{"media_ref": "wc:File:Industries of War - Tobacco & Ciagrettes - Manufacturing cigarette paper books - NARA - 45489983.jpg", "legende": "L'usine"}` (domaine public, vraie fabrication de cigarettes ; vérifier sur la planche qu'aucun nom de marque ne se lit).
- `montage_src.py` ligne 38 : `("usine1:I3","L'usine")` → `("usine1:C3","L'usine")`.

**R3. Règle n°1 au pic de la vidéo : p102 « Et le fabricant ? Neuf centimes. » sur un opérateur de machine textile**
pv:267359 = « textile worker, textile machine, fabric ». C'est la révélation (95 %), le moment dont on se souvient (règle 7 ter, pic et fin). En plus, c'est le seul visage humain de la séquence.
- `montage.json`, p102 : `"media_ref": "pv:267359"` → `"media_ref": "pi:8818051"` (atelier de fabrication de cigarettes, ouvriers, feuilles de tabac ; il n'est pas encore utilisé).
- `montage_src.py` ligne 141 : `ep("usine2:V1",` → `ep("usine1:I1",`.

**R4. Bande-annonce s1 : la source publiée est fausse**
`fiches_src.py` recopie `sources` dans la description du Short. Le fait-check (02b, p031/p034) a établi que 32 850 → 22 800 vient de C. Hill. La Cour des comptes n'apparaît nulle part dans `01b_recherche.md`.
- `videos/_shorts/cigarettes/s1-buraliste.json`, `sources[1]` : `"Cour des comptes / Douanes : nombre de buralistes 2002 et 2025"` → `"C. Hill (Gustave-Roussy), mise à jour 2026 : nombre de buralistes 2002 et 2025"`.

**R5. Bande-annonce s1 : la hausse est présentée comme un fait, sans « selon la presse »**
Règle du fait-check : la hausse du 1er janvier se dit toujours « selon la presse ». En plus, « le paquet » laisse croire que tous les paquets prennent 50 centimes, alors que la hausse moyenne est de 28 centimes.
- `s1-buraliste.json`, plans[5].texte : `"Le premier janvier, le paquet prend cinquante centimes. Qui les touche ? Réponse dans l'épisode."` → `"Le premier janvier, selon la presse, ce paquet prend cinquante centimes. Qui les touche ? Réponse dans l'épisode."`

## ORANGE : à corriger si possible avant le rendu
1. **Durée de 7 min 46 s**, alors que la stratégie vise 8 à 12 min. Les pauses de 0,9 s avant les 5 révélations et de 0,5 s après les devinettes, écrites dans le script, n'apparaissent pas dans `montage.json` (`respiration` de 0,08 à 0,8 s). Les poser ajoute environ 5 s. Pour dépasser 8 min, il faut plutôt ajouter du fond (voir l'ORANGE 6).
2. **p054 : « trente-six centimes de plus pour lui » (le fabricant, à 4:15)**. Le même nombre revient à 8:05 pour l'État (« trente-six centimes »), ce qui peut embrouiller. Et la règle de trois (+2 € → +36 c) donne déjà les 9 c du fabricant. → `"Deux euros de plus sur le prix, trente-six centimes de plus pour lui."` devient `"Deux euros de plus sur le prix : plus d'un tiers d'euro en plus pour lui."` (dans `plans.json`, `02_scriptwriter_script.md` et la voix du plan p054).
3. **Devinette 1 devinable avant d'être posée** : à 0:04 on entend 1,39 €, puis à 0:22 on lit « OÙ PARTENT LES 12,53 € ? ». Il suffit de soustraire pour trouver 11,14 € avant la question de 0:36. → p006, couche mots : `"OÙ PARTENT LES 12,53 € ?"` devient `"ET LE RESTE ?"` (héros `"LE RESTE ?"`).
4. **Trop de chiffres forts dans une même séquence (règle 21 : 1 seul)** : la colère de 0:50 à 1:45 enchaîne 8 chiffres, la tension de 6:08 à 7:04 en enchaîne 9. Le plus simple : couper p019-p020 (« onze euros quarante ailleurs », environ 8 s de digression). Cette nuance passe dans la description, sous « À savoir » : « D'autres calculs donnent 11,40 € : ils comptent aussi ce que le buraliste reverse ensuite. »
5. **Béatrice illustrée par des lieux réels qui ne sont pas les siens** : p038, « son village de l'Ariège », passe sur Saint-Jean-Pied-de-Port (Pays basque, reconnaissable). p008 met « Béatrice Fréchou » sur la façade d'un vrai tabac. → p038 : prendre un plan sans lieu identifiable (une main au comptoir, par exemple). p008 et p038 : ajouter une couche source `"Image d'illustration"`.
6. **Le dénouement du héros est plat** (règle 21, 1). Sa fin se limite à « elle en garde quatre, avant ses frais ». Le fait est vérifié (02b, d) : elle a ouvert cette année un tabac-salon de thé. → p103 : `"Et Béatrice ? Sur ces cinquante centimes, elle en garde quatre, avant ses frais. Elle, elle a choisi : cette année, elle a ouvert un salon de thé dans son tabac."` (environ 4 s, ce qui aide aussi l'ORANGE 1). Ne pas parler d'Andorre.
7. **Plans à revérifier sur la planche en pleine taille** (nom de marque lisible ou fumée) : p001 pi:3796607 (étiqueté « smoke, smoker » ; c'est aussi l'image de la miniature de secours et du plan 2 de s1), p084 (contrôle douanier des années 1950), p085 (cigarettes dans un bloc de béton), p093 pi:9273430 (cigare et cendre). Si un nom se lit, passer le plan en `format: "schema"` comme en R1. Si p001 n'est pas un paquet neutre olive bien net, la miniature de secours ne peut pas en être tirée (03, §1) : prévenir au lieu de bricoler.
8. **p044** : la voix dit « des machines hachent, roulent, coupent et emballent », mais l'image est une photo fixe de tabac à rouler. Il n'y a pas de machine. Si un rush de machine libre existe, le préférer.
9. **Bande-annonce s2, plans[3].chiffre** : `"+ 182 €/AN"` → `"+ 182,50 €/AN"` (comme p094). **s1** : la dernière phrase ne reprend pas le chiffre du début (règle 23.4). Proposition : `"Un euro trente-neuf aujourd'hui. Et sur les cinquante centimes de janvier ? Réponse dans l'épisode."`
10. **p098, surtitre** : `"Le barème 2027 sera publié en janvier"` → `"Le barème 2027 n'est pas encore connu"`. Aucune source ne donne cette date. Même chose dans la description : « (les Douanes le publient en janvier) » → supprimer la parenthèse.

## VERT : conforme
1. **Chiffres** : tous identiques entre la voix, l'écran et la source, recalculés (0,97 / 1,39 / 12,53 / 11,14 / 82,5 % / 1,47 / 55 % / 8,89 / 2,25 / 10,29 % / 1,13 / 22 800 / 0,61 / 12,74 / 156 / 68 000 / 3,20 / ×4,4 / 14,35 / −1,6 / 17,7 % / 4,3 / 182,50 / 36-5-4-9 c / 5 110). La barre de p018 fait bien 13,50 €.
2. **Loi Évin, textes** : aucune marque dans la voix, à l'écran, dans le titre, les tags, la description (le lien jechange qui contient un nom de marque a bien été retiré) ni dans les Shorts. Pas de « bon plan ». La fraude est présentée comme un manque pour l'État. 39 89 est dit à la voix, écrit à l'écran et donné dans la description.
3. **Barème 2027** : toujours « pas encore publié », calcul « avec les règles de deux mille vingt-six », hausse dite « selon la presse » dans l'épisode.
4. **Réponse finale** : 36 / 5 / 9 c arrive à p099-p102 (91,8 à 94,8 % de la durée). Elle n'apparaît nulle part avant, ni dans les 2 Shorts, le titre, la miniature, la description, les chapitres ou le commentaire. Le chapitre T7 reste une question.
5. **Règle 24** : le sujet est dit dans la 1re phrase (« Sur un paquet de cigarettes à treize euros cinquante ») et écrit dès 0 s (surtitre « Le paquet de cigarettes » + « 0,97 € » en 330 px). Dans les Shorts, le bandeau d'accroche nomme le sujet tout au long et la 1re phrase le dit.
6. **Triangle titre, miniature, accroche** : le titre « qui touche quoi ? », la miniature « 0,97 € » et la voix à 0 s « Quatre-vingt-dix-sept centimes… ce qui reste au fabricant » se complètent sans se répéter. La recette T10 n'a pas changé : seul le titre est testé (T11).
7. **Shorts (règle 23)** : chiffre dit et affiché dès la 1re seconde, pas de question en ouverture, angles différents (buraliste / hausse), ni « 82 % » ni la réponse. Pas de Short le mercredi (« La chute »). `07_videos_associees.md` est complet.
8. **Prononciation** : nombres, dates, « T V A » et « trente-neuf quatre-vingt-neuf » sont écrits comme ils se disent.

## Contrôle 7 bis (5 points)
| # | Point | État |
|---|---|---|
| 1 | Aucune réponse chiffrée avant sa révélation | OK pour la grande question (à 92 %). Petite fuite sur la devinette 1 (ORANGE 3) et sur le fabricant (ORANGE 2) |
| 2 | Frame 0 non noire | OK : rush p001, « 0,97 € » déjà affiché (a = −0,3), voix à 0,03 s, impact |
| 3 | Pas de carte avant 30 s | OK : aucune carte titre dans tout le montage |
| 4 | Au moins 2 questions ouvertes à 30 s | OK : « Qui va les toucher ? » (≈ 12 s), « Où part le reste ? » (≈ 23 s), Béatrice « on la retrouvera » (≈ 31 s) |
| 5 | Aucune séquence de plus de 6 s sans changement d'image | OK : 106 plans, le plus long dure 5,6 s |

## Contrôle règle 7 ter et leçons analytics
| Point | État |
|---|---|
| Grande question dans les 8 premières secondes | Posée à environ 12 s (p003). C'est conforme à `00_lecons_analytics` (2e chiffre neuf à 7 s, puis la question). Acceptable |
| 2e chiffre neuf entre 0:06 et 0:12 | OK : « 1,39 € » à 7,0 s |
| Devinette avant 0:40, une toutes les 2 min environ | OK : 0:35, 2:11, 4:03, 5:12 (temps réels). Pas de compte à rebours (`secondes: 0`), comme pour le beurre (53 % regardé) : on garde |
| Un retournement par partie, relance au moins toutes les 60 s | OK : 6 retournements ; l'écart maximal entre deux relances est de 38 s |
| Réponse après 85 %, fin de 20 s au plus | OK : réponse de 92 à 95 %, fin de 19 s (p103-p106) |
| Miniature visible dans les 5 premières secondes | À confirmer sur la planche (ORANGE 7) |
| Une ambiance par partie, coupure avant les chiffres clés | 7 ambiances ; les coupures de 0,9 s écrites dans le script ne sont pas dans le montage (ORANGE 1) |
| Visage humain aux moments clés | Faible : ouvriers au champ (p043). Au pic, R3 remplace l'ouvrier textile par des ouvriers du tabac |

## Contrôle règle 21
| Point | État |
|---|---|
| La courbe des émotions existe | OK (02, 17 séquences) |
| Aucune minute sans émotion nommée | OK (champ `ambiance` sur les 106 plans, au plus 60 s dans une même ambiance) |
| 1 chiffre fort par séquence au plus | NON pour 0:50-1:45 et 6:08-7:04 (ORANGE 4) |
| Au moins un héros humain | OK : Béatrice Fréchou (source vérifiée), présentée à 0:31, revue au milieu, retrouvée à la fin. Dénouement à enrichir (ORANGE 6) |
| La fin donne un pouvoir au spectateur | OK : coût annuel (5 110 €) + « Si tu veux arrêter, Tabac info service : 39 89 », sur une ambiance d'espoir. La tristesse (les décès) ne dure que 10 s et l'espoir suit |

## Matrice de cohérence
| Point vérifié | État | Note |
|---|---|---|
| Stratégie ↔ script | OK | Angle « qui touche quoi », barème 2026, accroche « 97 centimes », devinette sur les recettes corrigée (13 Md et non 15) |
| Script ↔ écran | À corriger | Chiffres OK ; images R2, R3 (règle n°1) et R1 (loi Évin) |
| Script ↔ miniature | OK | « 0,97 € » dit et affiché à 0 s ; p001 à confirmer comme paquet olive |
| Script ↔ SEO | OK | « prix des cigarettes », « paquet de cigarettes » dits dans les 30 premières secondes ; 7 chapitres calqués sur les parties |
| Titre, miniature, accroche | OK | Ils se complètent, sans redite |
| Shorts ↔ épisode | À corriger | R1 (s2), R4, R5 (s1) |

## Liste finale des livrables
- [x] Script complet et vérifié (02, 02b)
- [ ] Miniature : `miniature_secours.jpg` absente du dépôt pour l'instant (`fiches_src.py` pointe dessus). À composer après le rendu (03, §1), ou image générée avec la case « contenu modifié ou synthétique » cochée
- [x] Titre, description, tags, commentaire (06_*)
- [ ] Chapitres : `chapitres.json` à produire depuis la timeline du rendu final (T1 à T7, T1 = 0:00)
- [x] Sous-titres : incrustés (`sous_titres.actifs`), 4 mots par ligne
- [x] Vidéos associées (07), à poser par Omar

Relu le 22/12/2026. Fichiers lus : CLAUDE.md, monteur-chaine (règles 1, 7 bis, 7 ter, 21, 23, 24), 00 à 07, plans.json, montage.json (106 plans), montage_src.py, fiches_src.py, candidats.json, voix_segments.json, les 2 fiches de Shorts.
