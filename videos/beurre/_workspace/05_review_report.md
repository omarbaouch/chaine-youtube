# Relecture finale : « Pourquoi le beurre est si cher ? » (15/12/2026)

**Verdict : à publier après 3 corrections ROUGE.** Chiffres, dates et calculs concordent entre voix, écran, miniature, description et Shorts. Les 4 ROUGE du fact-check sont bien appliqués. Planches vues sur le rendu précédent ; p005, p044, p046, p047 et p074 contrôlés dans `montage.json` seulement, à revoir sur le rendu final.

## Règle 7 bis, 5 points
|Contrôle|État|Constat|
|---|---|---|
|1. Pas de réponse avant sa révélation|OK|63 % dès 0 s, voulu (stratégie du 11/12). La réponse finale, « oui, mais amorti », arrive vers 6:48 (84 %)|
|2. Image 0 non noire|OK|plaquette et 63 % visibles, même photo que la miniature|
|3. Pas de carte avant 30 s|OK|aucune carte titre|
|4. Deux questions ouvertes à 30 s|OK|p006 (l'argent arrive-t-il à l'éleveur ?) et p007 (la réponse facile est fausse)|
|5. Pas plus de 6 s sans changement|Limite|p114 seul : un peu plus de 6 s, acceptable|

## Courbe des émotions (règle 21)
|Temps|Émotion|
|---|---|
|0:00|tension|
|0:47|suspense|
|1:11|émerveillement|
|2:02|suspense|
|2:36|tension|
|3:15|suspense|
|3:58|humour|
|4:42|colère|
|5:27|suspense|
|6:02|émerveillement|
|6:44|révélation|
|7:29|colère|
|7:50|espoir|

Aucune émotion au-delà de 90 s. La fin donne un pouvoir au spectateur. **Écart aux règles 7 ter et 21 :** pas de personne réelle suivie. Choix prudent : source unique.

## Cohérence
|Lien|État|
|---|---|
|63 % / part de l'éleveur|OK : p012-p013 démontent la confusion, la description aussi|
|Hors taxes|OK en ouverture et en description ; p118 à corriger|
|Marges brutes|OK : datées 2023 ou « depuis 2021 », expliquées en p077|
|Titre / miniature / accroche|OK. La vidéo explique le prix par le gras, pas pourquoi le gras a monté|
|Shorts|Aucun ne donne la réponse principale ; le 3 en dit un peu trop|

## ROUGE
|Où|Problème|Remplacement exact|
|---|---|---|
|p118, voix|« le gras, c'est soixante-trois pour cent **de ton beurre** » : faux, c'est 63 % du **prix**. Juste après « 82 % de gras », c'est contradictoire|Voix : `Car dans le prix de ton beurre, hors taxes, le gras pèse soixante-trois pour cent.` Texte central : `63 % DU PRIX` (réduire la taille, recaler l'apparition)|
|Description, chapitre 02:36|« Pourquoi le prix du beurre a flambé » : la vidéo n'explique que la chute, la recherche n'a aucune cause sourcée de la hausse|`02:36 Beurre en gros : la flambée, puis la chute`|
|p024 et Short 1, plan 3|La « crème » du lait est le fichier `Vegan whipped cream.jpg` : une crème végétale, et le nom sera lisible dans les crédits|Essayer `wc:File:Cream in round container.jpg` (dans `candidats.json`, image à regarder avant). Short 1 : sinon `wc:File:Cream Drop.jpg`|

## ORANGE
|Où|Problème|Remplacement exact|
|---|---|---|
|p114, voix|« cet été, le lait **est passé** sous ce repère » : il était déjà plus bas avant (427 € en février, lait standard)|`Le beurre s'envole, le beurre s'écrase. Et cet été, le lait était sous ce repère.`|
|p105, voix|« depuis septembre », entendu en décembre 2026, fait penser à septembre 2026|`Le lait, lui, a perdu onze pour cent entre septembre et février.`|
|Short 3, plan 5|L'écran promet des euros, l'épisode répond en % ; la dernière phrase dévoile une partie de la réponse|Voix : `Et le lait de l'éleveur, il a baissé de combien ? Réponse dans l'épisode.` Écran : `? %`|
|p086, source|Le + 18,4 % vient de l'OFPM, pas de FranceAgriMer|`OFPM 2026 et FranceAgriMer, consommation 2025`|
|p037, p093, p098|Boîtes « whole milk », « full cream » et même « whole eggs », alors qu'on parle de lait **écrémé**|Poudre sans étiquette lisible|
|p051|Pièce de 20 centimes à côté de « 0,95 € »|Beurre nu, ou pièces totalisant 95 centimes|
|p058, source|1,54 et 1,05 € sont des calculs|`Calcul d’après OFPM 2026`|
|p115|Étiquette de muesli au chocolat pour parler du beurre|Étiquette du rayon beurre|
|Description, 2e paragraphe|« 63 % de ce prix » suit un prix TTC ; l'État n'est pas dans le reste hors taxes|`Hors taxes, 63 % du prix paie une seule chose : le gras du lait. Le reste va à la laiterie et au magasin. La TVA s'ajoute : 13 centimes.`|
|Description, sources|OFPM 2024 (partage 2023) cité sans lien|`- OFPM, rapport 2024, section lait : https://observatoire-prixmarges.franceagrimer.fr/sites/default/files/pictures/10_2024_section_5_lait_de_vache_v7.docx_.pdf`|
|Short 2, titre|13 centimes = TVA seule|`Beurre : 13 centimes de TVA. Et les autres ? #shorts`|

## Avant mise en ligne
- Remplacer `[CREDITS]` par les crédits du rendu final.
- Recaler les chapitres si la durée change.

## Suite donnée (rendu final `beurre-final-rapide-41`, contrôlé plan par plan)
- Les 3 ROUGE sont corrigés (p118 redite : « dans le prix de ton beurre » ; chapitre 02:35 ; vraie crème). ORANGE 1 à 4 appliqués ; le 5 en partie
  (p037 sans étiquette ; p093 et p098 gardent une boîte de lait en poudre entier).
- Son -14,0 LUFS, crête -1,5 dBTP ; aucun écran noir ; « 63 % » visible dès l'image 0 ; 488,7 s.
- Restent, jugés acceptables : étiquette de prix au kilo sur des céréales (p115), tableau de beurre pour « en gros » (p085).
