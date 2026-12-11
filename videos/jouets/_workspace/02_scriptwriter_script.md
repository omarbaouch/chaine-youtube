# Prix de fabrication d'un jouet : ce que tu paies vraiment

> Durée estimée : **9:48** (voix seule ≈ 8:30 : 1 276 mots à 2,5 mots/s ; + pauses écrites, 7 comptes à rebours de 3 s, 2 s de silence, cartes de 2,8 s) · **140 plans** · Ton : copain qui a lu les rapports à ta place, neutre, jamais complotiste.
> Écrit le 08/12/2026 (mode automatique) par le scénariste à partir de `01_strategist_brief.md`, `01b_recherche.md` (corrections du documentaliste
> appliquées : Lego a six usines dont la Chine et le Vietnam ; moules à 0,004 mm ; douane 3 € par catégorie + 2 € de frais depuis le 01/11/2026,
> redevables = plateformes ; 0 % de droit pour un jouet en conteneur ; « +13 % » écarté ; DGCCRF = 332 jouets ciblés, 40 % dangereux ;
> décomposition des 30 € = estimation dite comme telle), `00_lecons_analytics.md`, règles 1, 6, 7, 7 bis, 7 ter, 11, 13, 16, 20, 21, 22
> de `monteur-chaine` et skill `voix-off-emotion`.
> Voix n°2 (Qwen3-TTS clonée), sobre : l'émotion vient de l'écriture, des pauses et de la musique. Nombres, sigles et dates écrits comme ils se disent.

## Contrôles bloquants pour le montage (à relire avant `montage.json`)
1. **0:00-0:30 : images réelles plein écran uniquement** (`rush` et `mosaique`). Aucun schéma, aucune carte titre, aucune annonce de plan.
   La devinette D1 = trois GROS chiffres posés sur la peluche réelle, lettrés A/B/C, aucune case allumée (règle 20). Exception assumée à la
   règle 6 (« 3 formats sur 6 plans ») dans ces 30 s, la règle 7 bis/5 quinquies étant prioritaire.
2. **Aucun chiffre-réponse avant sa révélation** : ni « 5 € » pour l'usine, ni « 1 centime », ni « 60 centimes », ni la barre remplie
   avant p121 (la barre vide p119 n'affiche que « ? »). Le « 0,70 $ » de Labubu n'est jamais dit ni montré (description seulement) : il dévoilerait la part des ouvriers.
3. **Marques sous licence** (Lego, Labubu, Ariel, Pop Mart, Temu) : NOMMÉES à la voix seulement. À l'image : usines, jouets GÉNÉRIQUES sans
   logo, captures de documents sources recadrées sur le texte. Aucune figurine Labubu, aucune poupée Ariel, aucune boîte Lego reconnaissable.
4. **Pas de témoignage vidéo** (aucun clip libre) : citations écrites à l'écran, avec la source (règle 13), jamais entre guillemets à la voix
   sans source. Aucun visage de mineur (p059 : mains seulement).
5. **Devinettes** : compte à rebours 3 s APRÈS la question ; `bonne` absente au plan de question ; la bonne case s'allume au plan réponse
   (D1 : `bonne: 1` = B au plan p127). Regarder l'image de FIN de chaque plan devinette.
6. **Formats** : jamais deux plans consécutifs du même format sauf `rush` ; sur toute fenêtre de 6 plans après 0:30, au moins 3 formats
   (vérifié par script sur ce fichier).
7. **Sources à l'écran** (24 px mini) sur chaque chiffre : colonne `couche`, numéros = `episodes/jouets/sources.md`.

---

## A. Courbe des émotions (règle 21)

| Séquence | Temps estimé | Émotion visée | Comment on la provoque | Image + musique (`ambiance`) + ton de voix |
|---|---|---|---|---|
| 00 Accroche | 0:00-0:46 (46 s) | **suspense** (mystère, deux questions qui brûlent) | le jouet sous TON sapin, la devinette sur l'objet, le jouet à 3 € « qui coûte le plus cher », une femme entre dans une usine | peluche réelle sous le sapin, usine, colis ; `tension` (pulsation grave) ; voix posée, intime, questions qui montent |
| 01 Jouets fabriqués en Chine | 0:46-1:36 (50 s) | **surprise / curiosité** | « retourne ton jouet », devinette 8 sur 10, la fausse évidence « la brique, elle, est danoise » renversée | ports, conteneurs, jouets en vrac ; `enquete` ; voix complice, légèrement amusée sur « Pas tout à fait » |
| 02 Comment on fabrique une brique Lego (et une peluche) | 1:36-2:59 (83 s) | **émerveillement** | la machine (230 °C, tonnes, 10 s), la précision « moins qu'un cheveu », 2 s de silence pour regarder, puis la peluche cousue à l'envers et retournée « comme une chaussette » | presse à injection, briques qui tombent, couture ; `emerveillement` (montée) ; voix lente, admirative, se tait 2 s |
| 03 Labubu : qui fabrique les peluches ? | 2:59-4:29 (90 s) | **injustice (colère juste)** | 182 000 par jour, journées de 7 h 50 à 20 h 30 au moins, ados de 16 ans, contrats en blanc, la scène des toilettes, la journée non payée | ateliers immenses, horloges, mains ; `colere` (cordes tendues, rythme) ; voix sèche, phrases courtes |
| 04 Poupée : combien gagne l'ouvrière ? | 4:29-5:42 (73 s) | **suspense + injustice**, touche courte de tristesse (vacances) | retour de l'héroïne, usine « certifiée éthique », devinette 175 h, « un seul jour de repos en août » | ligne de poupées, calendrier, plage ; `tension` (thème de l'héroïne) ; voix plus basse, une pause après « un seul jour de repos » |
| 05 Jouets Temu, Shein : dangereux ? | 5:42-7:04 (82 s) | **peur pour ton enfant** | contrôles DGCCRF, devinette 4 sur 10, petites pièces, aimants, garçon opéré, conseil du ministre | labo, petites pièces, aimants, hôpital ; `peur` (nappe grave) ; voix plus rapide, inquiète, jamais alarmiste (« testés », « ciblés ») |
| 06 Taxe de 3 € sur les colis | 7:04-8:13 (69 s) | **amusement** | la taxe plus chère que le jouet, « zéro » en conteneur, « voyager en groupe coûte moins cher » | colis, conteneurs ; `humour` (pizzicati légers) ; sourire dans la voix |
| 07 Pourquoi les jouets sont si chers ? | 8:13-9:27 (74 s) | **suspense → révélation** puis **indignation finale** | la barre qui se remplit case par case, « Et là… », 5 €, les mains à 60 c, le retour de l'enquêtrice et « un centime » | schéma qui se construit, usine, poupée en rayon ; `revelation` (riser, coupure 0,5 s, impact) ; voix ralentie sur chaque chiffre |
| 08 Fin : 3 réflexes | 9:27-9:48 (21 s) | **espoir / pouvoir rendu** | ce que TU peux faire avant d'offrir, question ouverte, abonnement, annonce | mains qui vérifient la boîte, enfant qui ouvre un cadeau ; `espoir` ; voix chaleureuse, plus rapide |

Leviers couverts (6/6) : héroïne (l'enquêtrice 2018), peur pour ton argent ET ton enfant, injustice, émerveillement, amusement, suspense.
Ambiances utilisées : tension, enquete, emerveillement, colere, peur, humour, revelation, espoir (8). Aucune séquence > 90 s dans la même émotion
(voir minutage ; la séquence 03 est la plus longue).

---

## B. Script plan par plan

Colonnes : `id` · `début` (estimé : 2,5 mots/s + pauses écrites + comptes à rebours 3 s + cartes 2,8 s mini) · `texte` (narration exacte)
· `visuel` · `recherche` (Pixabay / Wikimedia, anglais) · `format` · `ambiance` · `couche`.
Repères dans `couche` : **D** = devinette, **RH** = re-hook, **H** = héroïne, **Q** = question ouverte, **R** = réponse.

### 00 — Accroche (chapitre YouTube 0:00 « Prix de fabrication d'un jouet : combien pour l'usine ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p001 | 0:00 | Ce jouet, sous ton sapin, coûte trente euros. | Une main d'adulte pose une peluche générique (ours, sans marque) au pied d'un sapin illuminé ; une étiquette de prix pend au ruban | hand placing teddy bear under christmas tree ; teddy bear christmas tree lights ; christmas presents under tree close up | rush | tension | IMAGE DE LA MINIATURE dès la frame 0 ; pastille orange « 30 € » posée sur l'étiquette réelle ; punch « 30 € » |
| p002 | 0:03 | Mais l'usine qui l'a fabriqué, elle touche combien ? | Usine de jouets, plan large : une longue ligne d'ouvrières penchées sur des jouets | toy factory assembly line workers ; toy factory production line china ; workers assembling toys factory | rush | tension | **GRANDE QUESTION** (avant 0:08) ; gros « ? » orange sur l'usine |
| p003 | 0:07 | Dix euros, cinq euros, ou cinquante centimes ? | Retour sur la même peluche, gros plan, lumières du sapin floues | teddy bear close up christmas bokeh ; plush toy face close up ; soft toy gift ribbon close up | rush | tension | **D1** : trois GROS chiffres posés SUR la peluche au rythme de la voix, « A · 10 € » « B · 5 € » « C · 0,50 € » (120 px, contour noir) ; AUCUNE case allumée ; compte à rebours 3 s ; pas de panneau. Réponse p127 |
| p004 | 0:13 | Et le jouet à trois euros, | Pouce qui fait défiler une appli d'achat (écran flou, aucun logo), petit jouet à « 3 € » | scrolling shopping app phone close up ; online shopping smartphone toys ; phone shopping app scroll | mosaique | tension | étiquette « 3 € » |
| p005 | 0:16 | commandé sur une appli… | Sachet de colis gris posé devant une porte | plastic parcel bag doorstep ; delivery package at front door ; parcel on doormat | rush | tension | — |
| p006 | 0:18 | pourquoi c'est peut-être lui | Petit jouet en plastique bon marché sorti du sachet, sur une table | cheap plastic toy unboxing ; plastic toy unboxing table ; small cheap toy close up | rush | tension | **2e fossé (0:13-0:22, pile dans le creux habituel)** ; réponse p101 |
| p007 | 0:20 | qui te coûte le plus cher ? | Petites pièces de ce jouet éparpillées, gros plan | cheap plastic toy small parts table ; small plastic toy pieces close up ; tiny plastic parts macro | rush | tension | annotation « ? » sur une petite pièce ; punch « LE PLUS CHER ? » |
| p008 | 0:23 | Été deux mille dix-huit. | Zone industrielle chinoise, toits d'usines, plan aérien | china factory district aerial ; guangdong industrial zone aerial ; chinese factory buildings aerial | rush | tension | surtitre « Heyuan, Chine · été 2018 » |
| p009 | 0:25 | Dans le sud de la Chine, | Rue d'une ville industrielle chinoise, ouvriers à vélo | chinese industrial town street ; workers bicycles china factory ; china factory town morning | rush | tension | — |
| p010 | 0:27 | une femme se fait embaucher | Silhouette de femme vue de dos qui franchit le portail d'une usine au petit matin (visage invisible) | woman walking into factory gate ; female worker entering factory morning ; workers arriving factory gate | rush | tension | **H** présentée (0:27) ; cercle bleu acier qui suit la silhouette |
| p011 | 0:30 | dans une usine de jouets. | 3 plans : mains qui assemblent des poupées génériques ; bac de têtes de poupées ; poupées alignées sur un tapis | doll factory assembly hands ; doll heads factory ; dolls on conveyor belt factory | mosaique | tension | étiquette « une usine de poupées » |
| p012 | 0:32 | Mais elle n'est pas là pour le salaire. | Gros plan sur des mains d'ouvrière qui travaillent vite | factory worker hands close up ; woman hands assembly line ; hands assembling small parts factory | rush | tension | — |
| p013 | 0:35 | C'est une enquêtrice. | Une ouvrière de dos sur la ligne, travelling lent qui la suit | woman worker back view factory ; female factory worker walking line ; assembly line worker from behind | rush | tension | surtitre « Enquêtrice · Solidar Suisse et China Labor Watch » [10][11] |
| p014 | 0:37 | Elle va y rester un mois. | 2 plans : pages d'un calendrier qui tournent ; la ligne de poupées qui avance | calendar pages turning ; desk calendar close up ; dolls assembly line moving | mosaique | tension | — |
| p015 | 0:40 | À la fin, je te dirai | Poupée générique dans sa boîte, en rayon de magasin | doll box toy store shelf ; dolls in boxes store aisle ; toy shop doll display | rush | tension | **Q / boucle H** |
| p016 | 0:42 | ce qu'elle touchait, pour chaque poupée. | À gauche : gros plan sur l'étiquette de prix de la boîte ; à droite : grosse pastille « ? € par poupée » | price tag toy box close up ; toy price label ; doll box price sticker | ecran_partage | tension | pastille « ? € par poupée » ; réponse p134. Fin de séquence : pause 1,1 s, la musique change |

### 01 — Jouets fabriqués en Chine (chapitre « Jouets fabriqués en Chine : pourquoi presque tous ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p017 | 0:46 | Avant ça, retourne un jouet et lis l'étiquette. | Mains qui retournent une boîte de jouet et cherchent la mention d'origine | hands turning toy box ; reading label toy packaging ; back of toy box close up | rush | enquete | **RH** : nouvelle question AVANT toute explication (leçon 0:40-1:00) |
| p018 | 0:49 | Sur dix jouets qui arrivent en Europe… | Carte chapitre sur fond de port à conteneurs flouté | container port aerial ; container terminal cranes ; shipping containers stacked | titre | enquete | CARTE 01 « Jouets fabriqués en Chine » (1re carte, après 0:30) |
| p019 | 0:52 | combien viennent de Chine ? Cinq, huit, ou neuf ? | Porte-conteneurs qui entre au port, flouté en fond | container ship entering port ; cargo ship aerial sea ; container ship close | schema | enquete | **D2** schéma `devine` : « 5 » · « 8 » · « 9 » sur 10, compte à rebours 3 s, aucune case allumée |
| p020 | 0:59 | Huit. Huit sur dix, en valeur, selon Eurostat. | Grue qui décharge un conteneur au port | crane unloading container port ; container terminal crane ; port cargo unloading | rush | enquete | **R D2** : rappel des 3 cases en coin, « 8 » allumé (`bonne: 1`) ; punch « 8 SUR 10 » ; source « Eurostat 2024, en valeur » [12][13] |
| p021 | 1:02 | Des peluches, des poupées, des petites voitures, par conteneurs entiers. | 3 plans : peluches en vrac en usine ; poupées en cartons ; petites voitures sur une ligne | pile of plush toys factory ; toy cars production line ; boxes of toys warehouse | mosaique | enquete | légendes « peluches » · « poupées » · « voitures » |
| p022 | 1:07 | Et parmi eux, il y a peut-être ceux de ton sapin. | Sapin de Noël avec des paquets, plan large dans un salon | christmas tree living room gifts ; decorated christmas tree presents ; christmas tree home wide | rush | enquete | — |
| p023 | 1:11 | Ce n'est pas nouveau : en deux mille onze, une ONG suisse disait déjà pareil. | À gauche : couverture du dossier « Jouets » de la Déclaration de Berne (2011) recadrée ; à droite : « 2011 : 80 % des jouets produits en Chine » | old report document ; archive document pages ; printed brochure close up | ecran_partage | enquete | source [3] |
| p024 | 1:17 | Tu te dis : la petite brique danoise, elle, est faite au Danemark. | Briques de construction en plastique génériques en vrac (aucun logo visible) | colorful plastic toy bricks pile ; building blocks close up ; toy bricks child hands | rush | enquete | pensée du spectateur dite à voix haute ; surtitre « Danemark ? » |
| p025 | 1:22 | Pas tout à fait. Lego a six usines dans le monde. | À gauche : capture de la page « From Production to Play » (avril 2025) recadrée sur le texte, sans logo ; à droite : liste | injection molding factory interior ; modern toy factory interior ; plastic factory production hall | ecran_partage | enquete | liste `liste` qui s'écrit pays par pays : Danemark, Hongrie, Tchéquie, Mexique, Chine, Vietnam ; source [16] |
| p026 | 1:27 | Dont une en Chine. Et une autre, ouverte l'an dernier, au Vietnam. | 2 plans : zone industrielle en Chine ; grande usine moderne au Vietnam, vue aérienne | modern factory aerial ; large industrial building aerial ; vietnam industrial park aerial | mosaique | enquete | « Chine » puis « Vietnam » en orange ; surtitre « Vietnam · avril 2025 » ; source [17] |
| p027 | 1:32 | Et à l'intérieur, attends de voir la machine. | Presse à injection industrielle en marche, plan large | plastic injection molding machine factory ; injection molding machine working ; industrial plastic machine | rush | enquete | **RH** ; fin de séquence : pause 1,1 s, musique qui change |

### 02 — Comment on fabrique un jouet (chapitre « Comment on fabrique une brique Lego, et une peluche »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p028 | 1:36 | Au départ, il n'y a que ça : des granulés de plastique. | Carte chapitre sur gros plan de granulés qui coulent | plastic pellets close up ; plastic granules pouring ; abs pellets macro | titre | emerveillement | CARTE 02 « Comment on fabrique une brique Lego » |
| p029 | 1:41 | Ce plastique a un nom : l'A B S. | Main qui prend une poignée de granulés colorés | hand holding plastic pellets ; colorful plastic granules hand ; plastic resin pellets palm | rush | emerveillement | étiquette « ABS » ; source [19] |
| p030 | 1:45 | Ils glissent dans une machine, et fondent à deux cent trente degrés. | Trémie d'une presse à injection qui avale les granulés | injection molding machine hopper ; pellets feeding injection machine ; plastic extruder barrel | rush | emerveillement | annotation « 230 °C » sur le fourreau ; source [15] |
| p031 | 1:50 | Une presse pousse le plastique fondu dans un moule en acier. | À gauche : presse qui se referme ; à droite : schéma | injection molding machine closing ; plastic injection press close up ; mold clamping machine | ecran_partage | emerveillement | schéma `processus` qui se construit : 01 granulés · 02 fonte · 03 moule (actif) · 04 éjection ; étiquette « Schéma : le moulage par injection » |
| p032 | 1:54 | Sous des centaines de tonnes de pression. | Gros plan sur le bloc de moule qui serre | steel mold close up machine ; injection mold clamp ; metal mould factory | rush | emerveillement | Visée HUD sur le moule ; secousse légère + impact discret |
| p033 | 1:58 | Une dizaine de secondes plus tard, le moule s'ouvre… | 2 plans : le moule qui s'ouvre ; les pièces éjectées | injection mold opening parts ; plastic parts ejected mold ; mold open close up | mosaique | emerveillement | compteur « 10 s » qui défile ; source [15] |
| p034 | 2:02 | et les briques tombent dans un bac, toutes pareilles. | Pièces en plastique qui tombent dans un bac | plastic parts falling into bin ; injection molded parts conveyor ; plastic pieces dropping box | rush | emerveillement | — |
| p035 | 2:05 | Pour qu'elles s'emboîtent toutes, le moule doit être d'une précision folle. | Macro sur l'empreinte d'un moule en acier poli | steel mold cavity macro ; precision mould close up ; polished metal mold detail | rush | emerveillement | annotation « l'empreinte de la brique » |
| p036 | 2:10 | Devine : à combien près ? | Machine d'usinage qui taille un moule en acier, étincelles de lubrifiant | precision machining close up ; cnc milling steel mold ; micrometer measuring metal | rush | emerveillement | **D3** (question) |
| p037 | 2:12 | Quatre dixièmes de millimètre, quatre centièmes, ou quatre millièmes ? | Main qui tient une brique générique, floutée en fond | hand holding toy brick close up ; plastic brick macro ; fingers holding small plastic block | schema | emerveillement | schéma `devine` « 0,4 mm » · « 0,04 mm » · « 0,004 mm », aucune case allumée ; compte à rebours 3 s |
| p038 | 2:19 | Quatre millièmes. Moins que l'épaisseur d'un cheveu. | À gauche : macro d'un cheveu ; à droite : chiffre | human hair macro ; single hair strand close up ; hair under microscope | ecran_partage | emerveillement | **R D3** : schéma `chiffre` « 0,004 mm » (héros orange), comparaison « moins qu'un cheveu » ; source « Lego, 2019 » [14] |
| p039 | 2:23 | Déjà en mille neuf cent soixante-trois, la marque moulait à cinq millièmes près. | Photo d'archive d'usine de jouets des années soixante (Wikimedia Commons, noir et blanc) | 1960s toy factory ; vintage plastic factory workers ; old factory black and white | rush | emerveillement | surtitre « 1963 » ; source [20] |
| p040 | 2:27 | (silence 2 s : la voix se tait, on regarde) | Bras robotisé qui emporte un bac de pièces, plan large | robotic arm factory boxes ; automated factory robot ; robot carrying bin factory | mosaique | emerveillement | silence de voix 2 s ; la musique monte |
| p041 | 2:30 | Mais une peluche, elle, passe entre des mains. | Machine à coudre industrielle, mains qui guident un tissu duveteux | sewing plush fabric machine ; industrial sewing machine hands ; seamstress sewing fur fabric | rush | emerveillement | — |
| p042 | 2:33 | On découpe le tissu au gabarit, dans le sens du poil. | Découpe de tissu peluche sur une table d'atelier | cutting fabric pattern table ; cutting plush fabric scissors ; fabric pattern cutting workshop | ecran_partage | emerveillement | schéma `processus` peluche qui se construit : 01 découpe (actif) · 02 couture · 03 retournement · 04 rembourrage · 05 yeux et nez ; source [38] |
| p043 | 2:38 | On la coud à l'envers… puis on la retourne, comme une chaussette. | Mains qui retournent l'enveloppe cousue d'une peluche | turning sewn fabric inside out ; sewing stuffed toy hands ; handmade plush toy sewing | rush | emerveillement | punch « COMME UNE CHAUSSETTE » |
| p044 | 2:43 | On la rembourre, petit à petit. | Rembourrage d'un ours en peluche | stuffing teddy bear ; filling plush toy stuffing ; teddy bear stuffing hands | mosaique | emerveillement | étape 04 allumée en coin |
| p045 | 2:45 | Les yeux sont cousus, et noués derrière la tête. | Gros plan aiguille et œil de peluche | teddy bear eyes sewing ; needle sewing toy eye ; plush toy face sewing close up | rush | emerveillement | annotation « nœud derrière la tête » |
| p046 | 2:49 | Et le nez est brodé à la main. | Broderie du nez d'un ours | embroidering teddy bear nose ; hand embroidery thread close up ; teddy bear nose stitching | rush | emerveillement | source « méthode d'un fabricant de peluches, Steiff » [38] |
| p047 | 2:53 | Imagine ces gestes, dans une usine de quatre mille cinq cents personnes. | Atelier immense : rangées de machines à coudre, plan large | rows of sewing machines factory ; large garment factory workers ; textile factory hall | mosaique | emerveillement | **RH** ; fin de séquence : pause 1,1 s, la musique bascule (colère) |

### 03 — Labubu (chapitre « Labubu : qui fabrique les peluches ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p048 | 2:59 | Celle d'une peluche que tout le monde s'arrache : Labubu. | Carte chapitre sur un tas de peluches génériques flouté | pile of plush toys ; stuffed toys heap ; plush toys factory pile | titre | colere | CARTE 03 « Labubu : qui fabrique les peluches ? » ; aucune figurine Labubu à l'image |
| p049 | 3:03 | En boutique, entre quinze et vingt-cinq euros. | Rayon de peluches génériques en boutique, étiquettes de prix | plush toys store shelf ; stuffed animals shop display ; toy store plush aisle | rush | colere | surtitre « 15 à 25 € en boutique » ; source [9] |
| p050 | 3:06 | Une ONG, China Labor Watch, a enquêté dans une usine qui la fabrique. | À gauche : couverture du rapport « Labubu, Unboxed » recadrée sur le titre et la date (sans la figurine) ; à droite : date | report document close up ; reading printed report ; documents on desk close up | ecran_partage | colere | « China Labor Watch · 17/01/2026 » ; surtitre « Sud de la Chine · usine ouverte en juillet 2024 » ; source [5][6] |
| p051 | 3:11 | Surtout des femmes de la campagne, souvent de plus de cinquante ans. | Ouvrière d'âge mûr à sa machine à coudre, de dos ou de profil | older woman sewing machine factory ; middle aged female worker sewing ; woman sewing machine factory side | mosaique | colere | source [5] |
| p052 | 3:16 | Combien de jouets sortent de cette usine, chaque jour ? | Tapis roulant chargé de peluches | plush toys conveyor belt ; stuffed toys production line ; toy factory conveyor | rush | colere | **D4** (question) |
| p053 | 3:21 | Dix-huit mille, cent quatre-vingt-deux mille, ou un million huit cent mille ? | Fond flouté de l'atelier | toy factory blurred ; factory workers sewing wide ; plush factory hall | schema | colere | schéma `devine` « 18 000 » · « 182 000 » · « 1 800 000 », aucune case allumée ; compte à rebours 3 s |
| p054 | 3:28 | Cent quatre-vingt-deux mille. Par jour, selon l'estimation de l'ONG. | Montagne de peluches dans un entrepôt d'usine | mountain of stuffed toys factory ; huge pile plush toys ; plush toys warehouse pile | rush | colere | **R D4** : punch « 182 000 / JOUR » ; source « estimation China Labor Watch » [5] |
| p055 | 3:32 | Pour tenir ce rythme, l'embauche est à huit heures moins dix. | À gauche : horloge d'usine / pointeuse ; à droite : frise horaire | factory time clock ; worker punching time card ; clock on factory wall | ecran_partage | colere | frise qui démarre à « 7 h 50 » ; source [6] p. 12 |
| p056 | 3:37 | Avec une réunion… qui n'est pas payée. | Ouvriers alignés pour une réunion du matin dans l'atelier | factory morning meeting workers ; workers standing line factory ; team briefing factory floor | rush | colere | annotation « non payée » |
| p057 | 3:40 | Avec les heures sup, on finit au moins à huit heures et demie du soir. | Fenêtres d'usine éclairées dans la nuit | factory at night lights ; factory windows night ; industrial building night | rush | colere | la frise s'allonge jusqu'à « 20 h 30 – 21 h 30 » en coin ; source [6] p. 12 |
| p058 | 3:44 | Six jours sur sept. Parfois plus de quatorze jours d'affilée. | 2 plans : pages de calendrier qui tournent ; mains fatiguées sur une machine | calendar pages flipping ; tired worker hands ; worker resting hands factory | mosaique | colere | source [6] p. 12 |
| p059 | 3:48 | Sur la ligne, l'ONG a aussi trouvé des ados de seize ans. | Jeunes mains qui cousent (mains seulement, aucun visage) | young hands sewing ; hands sewing fabric close up ; sewing machine hands close | rush | colere | **RH** (« et ce n'est pas tout ») ; surtitre « 16 ans » ; source [6] p. 8-9 |
| p060 | 3:53 | Mêmes horaires, mêmes cadences que les adultes. | 2 plans : tapis roulant rapide ; mains qui suivent le rythme | fast conveyor belt factory ; production line speed ; assembly line fast motion | mosaique | colere | — |
| p061 | 3:56 | Les contrats ? Signés en cinq minutes. Avec des cases laissées en blanc. | À gauche : main qui signe une feuille vierge ; à droite : extrait du rapport | hand signing blank paper ; signing contract close up ; pen signing document | ecran_partage | colere | punch « 5 MINUTES » ; source [6] p. 9 |
| p062 | 4:00 | Une ouvrière raconte qu'on l'a grondée… | Couloir d'usine vide, lumière froide | empty factory corridor ; factory hallway ; industrial corridor fluorescent | rush | colere | — |
| p063 | 4:03 | parce qu'elle était allée deux fois aux toilettes, dans la matinée. | À gauche : même couloir ; à droite : citation écrite | factory restroom sign ; factory corridor door ; workplace hallway door | ecran_partage | colere | citation à l'écran « On m'a grondée juste parce que je suis allée deux fois aux toilettes le matin. » · Ouvrière anonyme · China Labor Watch, rapport janvier 2026, p. 15 (traduction) [6] |
| p064 | 4:08 | Une autre fait sa journée, plus trois heures supplémentaires. | Ouvrière qui travaille, lumière du soir | woman working factory evening ; worker sewing late ; factory worker overtime | mosaique | colere | source [6] p. 17 |
| p065 | 4:12 | Puis on lui dit de ne pas revenir. Sans la payer. | Poste de travail vide, chaise repoussée | empty workstation factory ; empty sewing machine chair ; abandoned work station | rush | colere | punch « SANS LA PAYER » |
| p066 | 4:17 | Pop Mart, la marque, dit prendre très au sérieux le bien-être des ouvriers, et enquêter. | À gauche : capture de l'article (BBC, 15/01/2026) recadrée sur le titre ; à droite : réponse | newspaper article screen ; reading news on laptop ; news website scrolling | ecran_partage | colere | réponse de la marque en clair ; source [7][8] (équilibre) |
| p067 | 4:22 | Ça, c'est en deux mille vingt-cinq. | Atelier de couture vu d'en haut, lumière du soir | sewing factory overhead view ; garment workshop from above ; factory floor overhead | rush | colere | surtitre « 2025 » |
| p068 | 4:25 | Et notre enquêtrice, sept ans plus tôt ? | Retour de la silhouette de dos sur la ligne de poupées | woman worker back view doll factory ; female worker assembly line back ; factory line worker from behind | rush | colere | **RH + retour H** ; fin de séquence : pause 1,1 s, la musique repasse sur le thème de l'héroïne |

### 04 — La poupée (chapitre « Poupée : combien gagne l'ouvrière ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p069 | 4:29 | Sa ligne fabrique des poupées pour de grandes marques. | Carte chapitre sur une ligne de poupées floutée | doll factory production ; dolls assembly line ; doll manufacturing | titre | tension | CARTE 04 « Poupée : combien gagne l'ouvrière ? » |
| p070 | 4:33 | Dont la poupée Ariel, vendue trente-cinq euros. | Poupée sirène générique (sans marque) dans sa boîte, en rayon | mermaid doll toy box ; doll in packaging store ; fashion doll box shelf | rush | tension | surtitre « Poupée Ariel · 34,99 € · 2018 » ; source [10][11] ; aucune poupée Disney à l'image |
| p071 | 4:36 | Et l'usine affiche un label : certifiée éthique. | À gauche : façade d'usine ; à droite : tampon « CERTIFIÉE » qui tombe | factory facade china ; factory building entrance ; toy factory exterior | ecran_partage | tension | tampon « CERTIFIÉE ÉTHIQUE (ICTI) » ; source [10] |
| p072 | 4:39 | Deux mille ouvriers. Huit sur dix sont des femmes. | 3 plans : rangées d'ouvrières en blouse | women workers factory line ; female workers assembly ; factory workers uniforms | mosaique | tension | source [10] |
| p073 | 4:43 | Sur sa ligne, trente-six femmes. Elle est l'une d'elles. | Plan large d'une ligne d'assemblage, une silhouette cerclée de bleu acier (de dos) | assembly line women workers wide ; factory line workers row ; production line female workers | rush | tension | **H** au milieu ; cercle bleu acier ; source [10] |
| p074 | 4:47 | En fin d'été, jusqu'à deux mille quatre cents poupées par jour. | Tapis roulant de poupées | dolls conveyor belt ; dolls production line ; many dolls factory | rush | tension | surtitre « jusqu'à 2 400 / jour » ; source [10] |
| p075 | 4:51 | Pour suivre, les heures supplémentaires s'empilent. | Horloge murale d'atelier, aiguilles qui tournent vite | factory wall clock time lapse ; clock hands spinning ; clock factory wall | rush | tension | — |
| p076 | 4:54 | La loi chinoise en autorise trente-six par mois. | À gauche : page d'un code du travail ; à droite : chiffre | law book pages ; legal document close up ; reading law text | ecran_partage | tension | « limite légale : 36 h / mois » (gris, pas en héros) ; source [10] |
| p077 | 4:57 | Sur cette ligne, jusqu'à combien ? Cinquante, cent, ou cent soixante-quinze heures ? | Fond flouté de la ligne de poupées | doll factory blurred ; assembly line blurred ; factory hall blurred | schema | tension | **D5** schéma `devine` « 50 h » · « 100 h » · « 175 h », aucune case allumée ; compte à rebours 3 s |
| p078 | 5:05 | Cent soixante-quinze. Presque cinq fois la limite. | Ouvrière penchée sur la ligne, lumière de nuit | worker night shift factory ; tired factory worker night ; night shift assembly line | rush | tension | **R D5** : punch « 175 h » ; source « Solidar Suisse / China Labor Watch, 2018 » [10][11] |
| p079 | 5:09 | Son salaire horaire est légal. Ses heures, elles, ne le sont pas. | À gauche : fiche de paie floue ; à droite : « salaire : légal ✔ · heures : non ✘ » | payslip close up ; salary slip paper ; pay stub document | ecran_partage | tension | source [10] (7,5 yuans de l'heure, légal : en description, non lu) |
| p080 | 5:14 | Et en août, un seul jour de repos. | Calendrier du mois d'août, un seul jour entouré | august calendar page ; calendar circled day ; wall calendar close up | rush | tension | pause 0,8 s après (touche de tristesse) |
| p081 | 5:18 | Le mois où, chez nous, beaucoup partent en vacances. | 2 plans : plage française en été ; valises dans un coffre de voiture | french beach summer ; packing car trunk holiday ; summer holiday beach crowd | mosaique | tension | — |
| p082 | 5:22 | Après le rapport, l'organisme qui délivre le label a ouvert une enquête. | À gauche : capture du titre de l'article (Irish Times / Guardian, 06/12/2018) ; à droite : réponse | newspaper headline close up ; reading newspaper ; printed newspaper pages | ecran_partage | tension | source [11] |
| p083 | 5:27 | Disney renvoie au programme éthique du secteur. Mattel dit ne plus produire là-bas. | Rayon de poupées dans un grand magasin (aucune marque lisible) | doll aisle department store ; toy store dolls shelf ; dolls display shop | rush | tension | réponses des marques (équilibre) ; source [11] |
| p084 | 5:32 | Ce qu'elle touchait par poupée, tu le sauras à la fin. | Retour sur la poupée en boîte, en rayon (autre plan que p015) | doll box closeup store ; toy doll packaging ; toy aisle dolls | rush | tension | **boucle H maintenue** : pastille « ? € par poupée » |
| p085 | 5:37 | Parce que le jouet à trois euros, lui, peut faire peur. | Sachet de colis ouvert sur un canapé, petit jouet à côté | opened parcel on sofa ; plastic package opened ; small toy from parcel | rush | tension | **RH** ; fin de séquence : pause 1,1 s, nappe grave (peur) |

### 05 — Dangereux ? (chapitre « Jouets Temu, Shein : sont-ils dangereux ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p086 | 5:42 | Fin novembre, la D G C C R F a publié son bilan. | Carte chapitre sur un labo de tests flouté | laboratory testing toys ; lab technician testing product ; quality control laboratory | titre | peur | CARTE 05 « Jouets Temu, Shein : dangereux ? » |
| p087 | 5:48 | Ses enquêteurs ont prélevé trois cent trente-deux jouets vendus sur des plateformes. | À gauche : capture de l'article (Clubic, 27/11/2026) recadrée ; à droite : colis | parcels pile ; online order boxes ; stack of delivery parcels | ecran_partage | peur | source [21][22] |
| p088 | 5:53 | Et ils les ont envoyés au laboratoire. | Technicienne en blouse qui teste un petit jouet | lab technician testing toy ; laboratory product testing ; scientist examining plastic toy | rush | peur | — |
| p089 | 5:56 | Pas n'importe lesquels : des jouets ciblés, parmi les plus à risque. | Pince qui tire sur une petite pièce de jouet | pulling small part toy test ; toy safety test ; testing toy durability | rush | peur | mention « contrôles ciblés » (Bercy) [21] |
| p090 | 6:01 | Combien étaient dangereux ? Un sur dix, deux sur dix, ou quatre sur dix ? | Fond flouté du labo | laboratory blurred ; lab equipment blurred ; testing lab interior | schema | peur | **D6** schéma `devine` « 1/10 » · « 2/10 » · « 4/10 », aucune case allumée ; compte à rebours 3 s |
| p091 | 6:09 | Quatre sur dix. Dangereux. | Petit jouet bon marché cassé, pièces à côté, éclairage dur | broken cheap toy ; plastic toy pieces broken ; toy parts on white table | rush | peur | **R D6** : punch « 4 SUR 10 » ; source « DGCCRF, bilan 2025 publié en novembre 2026 · 332 jouets ciblés » [21][22] |
| p092 | 6:11 | Partout en Europe, l'an dernier, les alertes ont battu leur record. | À gauche : capture de la page Safety Gate de la Commission (09/03/2026) recadrée sur le titre ; à droite : jouets et cosmétiques en tête | warning sign product ; product recall warning ; danger label close up | ecran_partage | peur | « jouets et cosmétiques : plus de la moitié des alertes » ; source [29][30] |
| p093 | 6:16 | Aux Pays-Bas, les contrôleurs ont trouvé des petites pièces qui se détachent… | 2 plans : petite pièce qui se détache d'un jouet ; pièces dans une paume | small toy parts detaching ; choking hazard small parts ; tiny plastic pieces in hand | mosaique | peur | source « NVWA, 17/11/2026 » [28] |
| p094 | 6:21 | et des aimants trop puissants. | Billes aimantées qui s'assemblent, macro | magnetic balls macro ; neodymium magnets close up ; magnet balls toy | rush | peur | annotation « aimants » |
| p095 | 6:24 | En Nouvelle-Zélande, un garçon de treize ans en a avalé près de cent. | Poignée de billes aimantées dans une main | handful magnetic balls ; magnets in hand ; small magnets palm | rush | peur | surtitre « Nouvelle-Zélande · 2025 » ; source « AFP, 24/10/2025 » [31] |
| p096 | 6:29 | Il a fallu l'opérer. Huit jours d'hôpital. | 2 plans : couloir d'hôpital, chariot qui passe ; bloc opératoire, lampe qui s'allume | hospital corridor ; hospital hallway stretcher ; operating room lamp | mosaique | peur | — |
| p097 | 6:32 | Si un enfant avale un aimant : appelle tout de suite un centre antipoison. En urgence, le quinze. | Main qui compose un numéro sur un téléphone | dialing phone emergency ; hand dialing smartphone ; calling on mobile phone | rush | peur | « centre antipoison » puis « urgence vitale : 15 ou 112 » ; source « Santé publique France » [41] (utilité) |
| p098 | 6:38 | En mai, la Commission européenne a sanctionné Temu. En cause, notamment : des jouets pour bébés. | À gauche : capture du communiqué de la Commission (28/05/2026) recadrée sur le titre ; à droite : jouet de bébé | baby toy close up ; baby rattle toy ; infant toy plastic | ecran_partage | peur | source « Commission européenne, 28/05/2026 » [25][26] (montant en description, non lu) |
| p099 | 6:43 | Et sur la photo du produit, rien de tout ça ne se voit. | Pouce qui fait défiler des photos de jouets sur un téléphone (flou, aucun logo) | scrolling phone product photos ; online shopping phone scroll ; smartphone shopping app | rush | peur | — |
| p100 | 6:48 | Le ministre du Commerce, Serge Papin, le dit lui-même : tournez-vous vers les commerces physiques. | Vitrine de magasin de jouets dans une rue française | toy shop window street ; toy store storefront ; shop window toys christmas | rush | peur | citation à l'écran « Tournez-vous vers les commerces physiques » · Serge Papin, ministre du Commerce · via Clubic, 27/11/2026 et Économie Matin, 26/11/2026 [21][22] |
| p101 | 6:53 | Voilà pourquoi le jouet à trois euros peut te coûter le plus cher. | Petit jouet bon marché dans une main d'adulte | cheap toy in hand ; small plastic toy hand ; holding plastic toy | mosaique | peur | **R du 2e fossé** (p005) |
| p102 | 6:59 | Et aujourd'hui, il déclenche des taxes… plus chères que lui. | Colis qui défilent sur un tapis de tri | parcels conveyor sorting ; parcel sorting center ; packages on conveyor | rush | peur | **RH** ; fin de séquence : pause 1,1 s, la musique devient légère |

### 06 — La taxe (chapitre « Taxe de 3 € sur les colis : combien pour ton jouet ? »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p103 | 7:04 | Chaque petit colis venu de hors d'Europe paie désormais trois euros de douane. | Carte chapitre sur un centre de tri flouté | parcel sorting warehouse ; logistics center parcels ; mail sorting facility | titre | humour | CARTE 06 « Taxe de 3 € sur les colis : combien pour ton jouet ? » ; source [32] |
| p104 | 7:10 | Par type d'article, depuis le premier juillet. | Agent qui scanne un colis | scanning parcel barcode ; customs parcel check ; worker scanning package | rush | humour | surtitre « depuis le 1er juillet 2026 » ; source [32][34] |
| p105 | 7:13 | Et depuis novembre, deux euros de frais en plus. | À gauche : capture du tableau d'exemples de douane.gouv.fr ; à droite : « 3 € + 2 € » | customs documents ; parcel customs label ; shipping label close up | ecran_partage | humour | source « douane.gouv.fr » [33] ; mention « mesure temporaire » [32] (date de fin non confirmée par la douane : ne pas l'écrire) |
| p106 | 7:17 | Ton jouet à trois euros déclenche donc cinq euros de taxes et de frais. | Fond flouté d'un colis | parcel blurred background ; package close up blur ; delivery box blur | schema | humour | schéma `comparaison` : a « jouet 3 € » / b « taxes et frais 5 € » (héros) |
| p107 | 7:23 | Plus que le jouet lui-même. | Petit jouet posé à côté de pièces d'euros (vrais euros) | small toy next to euro coins ; euro coins table ; toy and coins | rush | humour | punch « 5 € > 3 € » ; zoom comique |
| p108 | 7:25 | Rassure-toi, la douane ne te les demande pas : c'est la plateforme ou le vendeur qui paie. | Entrepôt logistique, chariots de colis | logistics warehouse parcels ; warehouse workers packages ; parcel cart warehouse | rush | humour | source [33] |
| p109 | 7:31 | Libre à elle, ensuite, de les glisser dans ton prix. | 2 plans : étiquette de prix qui change ; doigt qui valide un panier (écran flou) | price tag close up ; finger tapping phone checkout ; online payment phone | mosaique | humour | — |
| p110 | 7:35 | Et l'an dernier, des centaines de millions d'articles sont arrivés comme ça en France. | Montagne de colis dans un hangar | huge pile of parcels ; warehouse full of packages ; mountain of boxes | rush | humour | source [33] (« 826 millions » en petit, non lu) |
| p111 | 7:41 | Maintenant, le même jouet arrive en conteneur, chez un grossiste. | Conteneur ouvert qu'on décharge, palettes de cartons | unloading shipping container ; container pallets warehouse ; forklift container boxes | ecran_partage | humour | à droite : étiquette « grossiste · conteneur » |
| p112 | 7:45 | Combien de droits de douane ? Zéro, cinq, ou douze pour cent ? | Fond flouté du conteneur | container blurred ; shipping container interior ; container doors open | schema | humour | **D7** schéma `devine` « 0 % » · « 5 % » · « 12 % », aucune case allumée ; compte à rebours 3 s |
| p113 | 7:53 | Zéro. Pour la plupart des jouets, c'est zéro pour cent. | Cartons de jouets empilés sur palettes | toy boxes pallets ; cardboard boxes warehouse ; stacked boxes pallet | rush | humour | **R D7** : punch « 0 % » ; source « TARIC 9503 00 99 » [4] |
| p114 | 7:57 | Seul dans un sachet : cinq euros. Avec des milliers d'autres dans un conteneur : rien. | 2 plans : un sachet seul sur un tapis ; un porte-conteneurs chargé | single parcel conveyor ; container ship loaded aerial ; one package on belt | mosaique | humour | « 5 € » contre « 0 € » |
| p115 | 8:03 | En douane aussi, voyager en groupe coûte moins cher. | Porte-conteneurs en mer, plan aérien | container ship sea aerial ; cargo ship ocean ; container vessel sailing | rush | humour | sourire dans la voix |
| p116 | 8:07 | Bon. Tu as tous les morceaux. | Mains qui posent des pièces de puzzle sur une table (jouet générique) | hands putting puzzle pieces ; jigsaw puzzle pieces table ; completing puzzle close up | rush | humour | — |
| p117 | 8:10 | Maintenant, la barre entière. | Retour sur la peluche sous le sapin (autre plan que p001) | teddy bear under christmas tree ; plush toy gifts tree ; christmas tree presents toy | rush | humour | **RH** ; fin de séquence : riser, pause 1,1 s |

### 07 — La révélation (chapitre « Pourquoi les jouets sont si chers ? Où partent tes 30 € »)

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p118 | 8:13 | Retour à ton jouet à trente euros. | Carte chapitre sur la peluche floutée | teddy bear blur ; plush toy bokeh ; christmas toy blurred | titre | revelation | CARTE 07 « Pourquoi les jouets sont si chers ? » |
| p119 | 8:16 | Voilà où partent tes trente euros, en ordres de grandeur. | Peluche floutée en fond | christmas teddy bear background ; soft toy blurred lights ; gift toy background | schema | revelation | schéma `decomposition` VIDE : barre « 30 € » entièrement « ? » ; mention « estimation, ordres de grandeur » |
| p120 | 8:20 | D'après un reportage de la B B C, et des rapports d'O N G. | À gauche : captures des sources (BBC 14/10/2026, China Labor Watch, Solidar Suisse) ; à droite : la barre vide | reading documents desk ; report pages close up ; newspaper and reports | ecran_partage | revelation | sources [1][2][5][10] |
| p121 | 8:26 | D'abord, l'État : cinq euros de T V A. | Barre plein écran, 1re case | — | schema | revelation | case « TVA 5 € » qui se remplit (blanc) ; « certain » |
| p122 | 8:29 | Le magasin qui te le vend : près de neuf euros. | À gauche : caisse d'un magasin de jouets, client qui paie ; à droite : la barre | toy store checkout ; cashier toy shop ; paying at store counter | ecran_partage | revelation | case « magasin ≈ 9 € » qui se remplit ; source [1] |
| p123 | 8:34 | La marque, pour le design, la licence et la pub : près de neuf aussi. | Barre, 3e case | — | schema | revelation | case « marque ≈ 9 € » |
| p124 | 8:40 | Le bateau, les entrepôts, la livraison : un peu moins de trois. | 3 plans au rythme des mots : porte-conteneurs à quai ; entrepôt ; camionnette de livraison | container ship docked cranes ; warehouse shelves boxes ; delivery van street | mosaique | revelation | mini-barre en coin, case « transport ≈ 3 € » |
| p125 | 8:44 | Reste la case de l'usine. Toi, tu avais dit combien ? | Barre, dernière case « ? » qui pulse ; rappel des 3 choix A/B/C de p003 | — | schema | revelation | rappel D1 « A 10 € · B 5 € · C 0,50 € », aucune case allumée ; riser |
| p126 | 8:49 | Et là… | Ouvrière qui pose un jouet fini dans un carton (plan neuf) | worker packing toy box ; factory packing toys ; hands placing toy in box | rush | revelation | musique coupée net à la fin du mot ; pause 1,0 s |
| p127 | 8:50 | Cinq euros. Réponse B. | Barre complète, case usine en orange | — | schema | revelation | **R D1** : « 5 € » géant + case « B » allumée (`bonne: 1`) ; impact ; pause 0,8 s |
| p128 | 8:53 | Avec ça, l'usine paie la matière, l'énergie, les machines… et garde son bénéfice. | À gauche : presse et ateliers ; à droite : zoom sur la case usine | factory machines working ; plastic factory hall ; injection machines row | ecran_partage | revelation | case usine découpée : matière · énergie · machines · bénéfice ; source [1] |
| p129 | 8:58 | Mais dans ces cinq euros, il y a aussi des mains. | Gros plan de mains qui assemblent un jouet | hands assembling toy close up ; worker hands toy assembly ; hands sewing toy | rush | revelation | — |
| p130 | 9:03 | Toutes les ouvrières qui l'ont assemblé se partagent… | Rangées d'ouvrières, plan large en lent travelling | rows of factory workers wide ; large factory workforce ; assembly hall workers | rush | revelation | pause 0,9 s |
| p131 | 9:08 | une soixantaine de centimes. | Case usine zoomée, un mince trait orange à l'intérieur | — | schema | revelation | chiffre « ≈ 0,60 € » (héros orange) ; mention « estimation · Ariel 2018, Labubu 2025 » [5][10] ; impact |
| p132 | 9:09 | Et notre enquêtrice ? Après son mois sur la ligne, l'ONG a fait le calcul. | Silhouette de dos qui sort de l'usine au crépuscule | woman leaving factory dusk ; worker walking out factory evening ; factory gate sunset | rush | revelation | **retour H (fin)** |
| p133 | 9:15 | Pour chaque poupée vendue trente-cinq euros, une ouvrière de sa ligne touchait… | Main qui prend une poupée en boîte dans un rayon | hand taking doll box shelf ; shopper picking toy ; toy aisle hand | mosaique | revelation | musique coupée ; pause 1,0 s |
| p134 | 9:21 | un centime. | Chiffre géant sur la poupée en boîte floutée | — | schema | revelation | **PIC** : « 1 centime » géant orange, comparaison « sur 35 € » ; source « Solidar Suisse / China Labor Watch, 2018 ; Guardian 06/12/2018 » [10][11] ; impact ; pause 0,8 s |
| p135 | 9:23 | Même pas le prix du ruban autour du paquet. | Ruban doré qu'on noue sur un cadeau, gros plan | tying ribbon gift close up ; gold ribbon present ; wrapping gift ribbon hands | rush | revelation | **R boucle H** ; fin de séquence : pause 1,1 s |

### 08 — Fin (chapitre « Jouet sûr : 3 réflexes avant d'acheter ») — 20 s maximum

| id | début | texte | visuel | recherche | format | ambiance | couche |
|---|---|---|---|---|---|---|---|
| p136 | 9:27 | Avant d'offrir, cherche le C E et l'âge sur la boîte. | Mains qui inspectent l'arrière d'une boîte de jouet, logo CE visible | CE mark toy box ; checking toy packaging label ; hands reading toy box | rush | espoir | réflexe 01 ; source [39] |
| p137 | 9:32 | Tape son nom sur Rappel Conso. Préfère un vendeur européen. | À gauche : capture de rappel.conso.gouv.fr ; à droite : réflexes 02 et 03 | typing on phone ; searching website phone ; person using smartphone | ecran_partage | espoir | réflexes 02 · 03 ; sources [40][21] |
| p138 | 9:36 | Et toi, ton jouet, il vient d'où ? | Mains d'enfant qui déballent un cadeau sous le sapin (aucun visage) | child unwrapping christmas gift ; kids hands opening present ; christmas morning gift | rush | espoir | **Q ouverte** (commentaire épinglé) |
| p139 | 9:40 | Abonne-toi : chaque semaine, le vrai prix d'un truc que tu achètes. | 3 plans : rayon de supermarché, ticket de caisse, pièces d'euros | supermarket aisle ; receipt close up ; euro coins hand | mosaique | espoir | bouton abonnement (une seule fois dans la vidéo) |
| p140 | 9:44 | Mardi prochain : le vrai prix du repas de Noël. | Table de Noël dressée, plats fumants | christmas dinner table ; festive dinner table ; christmas feast food | titre | espoir | carte de fin « Mardi : le vrai prix du repas de Noël » ; écran de fin (Studio) |

---

## C. Pauses fortes et silences (partition `voix-off-emotion`)

| Plan | Pause écrite | Musique / son |
|---|---|---|
| p002, p007, p052, p125, p138 (questions) | 0,5-0,6 s | baissée |
| p003 (D1), p019 (D2), p037 (D3), p053 (D4), p077 (D5), p090 (D6), p112 (D7) | compte à rebours 3 s après la question | tic discret, musique à 85 % |
| p016, p027, p047, p068, p085, p102, p117, p135 (fins de séquence) | 1,1 s | **changement d'ambiance ici**, jamais au milieu d'une phrase |
| p040 | 2 s de silence de voix | montée `emerveillement` (on regarde la machine) |
| p054 « Cent quatre-vingt-deux mille. » | 0,8 s après | impact discret |
| p056 « Avec une réunion… » | 0,4 s sur les points de suspension | — |
| p062 « …crié dessus… » | 0,5 s | musique très basse |
| p078 « Cent soixante-quinze. » | 0,8 s après | impact discret |
| p080 « un seul jour de repos. » | 0,8 s | musique très basse (touche de tristesse, courte) |
| p091 « Quatre sur dix. Dangereux. » | 0,8 s après | nappe grave seule |
| p102 « une taxe… » | 0,5 s | — |
| **p126 « Et là… »** | **1,0 s, musique coupée net** | puis `impact` sur p127 |
| p127 « Cinq euros. Réponse B. » | 0,8 s après | la barre se complète |
| **p130 « …se partagent… »** | **0,9 s, musique coupée** | `impact` sur p131 |
| **p133 « …touchait… »** | **1,0 s, musique coupée net** | `impact` sur p134 « un centime » (PIC de la vidéo) |
| p134 « un centime. » | 0,8 s après | la musique revient, douce |

## D. Chiffres utilisés et leurs sources (`episodes/jouets/sources.md`)

| Chiffre (plans) | Source | Remarque |
|---|---|---|
| 8 jouets importés dans l'UE sur 10 viennent de Chine, EN VALEUR (p019-p020) | [12][13] Eurostat 2024 (5,6 Md€ sur 7,1 Md€) | dire « en valeur » (corrigé par le fact-checker) |
| 2011 : « 80 % des jouets produits en Chine » (p023) | [3] Déclaration de Berne 2011 | à l'écran seulement |
| Lego : 6 usines (Danemark, Hongrie, Tchéquie, Mexique, Chine, Vietnam) ; Vietnam ouverte en avril 2025 (p025-p026) | [16][17] | retournement corrigé par le documentaliste |
| Matière ABS (p029) | [19] | — |
| 230 °C, centaines de tonnes de pression, ~10 s (p030-p033) | [15] | « une dizaine de secondes » |
| Précision des moules 0,004 mm, moins qu'un cheveu (p036-p038) | [14] Lego 2019 | 0,002 mm écarté |
| 1963 : cinq millièmes (1/200 mm) (p039) | [20] | — |
| Peluche : gabarit dans le sens du poil, cousue à l'envers, retournée, rembourrée, yeux noués derrière la tête, nez brodé main (p041-p046) | [38] Steiff | méthode d'UN fabricant, dite comme telle à l'écran |
| Usine Labubu : 4 500+ ouvriers (p047), ouverte en juillet 2024, sud de la Chine (p050, écran), femmes de la campagne souvent 50 ans et + (p051) | [5] | « sud de la Chine » (province discutée) |
| Prix d'un Labubu en boutique : 15 à 25 € (p049) | [9] | — |
| 182 000 jouets par jour (p052-p054) | [5] | toujours « estimation de l'ONG » |
| Embauche 7 h 50, réunion non payée, fin vers 21 h, 6 j/7, jusqu'à 14 jours d'affilée (p055-p058) | [6] p. 12 | — |
| Ados de 16 ans, mêmes horaires et cadences (p059-p060) | [6] p. 8-9 | pas de « travail d'enfants » |
| Contrats signés en 5 minutes max, cases laissées en blanc (p061) | [6] p. 9 | corrigé : pas « signés en blanc » tout court |
| Citation des toilettes (p062-p063) ; journée + 3 h sup puis renvoyée sans paie (p064-p065) | [6] p. 15, p. 17 | anonymes ; citation traduite, écrite à l'écran |
| Réponse de Pop Mart (p066) | [7][8] | équilibre |
| Poupée Ariel 34,99 € (p070) ; usine certifiée ICTI (p071) ; 2 000 ouvriers, 80 % de femmes (p072) ; 36 femmes sur la ligne (p073) ; jusqu'à 2 400 poupées/jour (p074) ; 36 h légales, jusqu'à 175 h (p076-p078) ; salaire légal (p079) ; 1 jour de repos en août (p080) ; enquête ICTI, réponses Disney et Mattel (p082-p083) | [10][11] 2018 | toujours daté 2018 |
| DGCCRF : 332 jouets des plateformes, ciblés, 4 sur 10 dangereux (p086-p091) | [21][22] bilan publié fin novembre 2026 | « testés », « ciblés » |
| Safety Gate 2025 : record d'alertes, jouets et cosmétiques en tête (p092) | [29][30] | 4 671 à l'écran seulement si besoin, non lu |
| Pays-Bas : petites pièces, aimants trop puissants (p093-p094) | [28] NVWA 17/11/2026 | — |
| Garçon de 13 ans, ~100 aimants, opéré, 8 jours d'hôpital, Nouvelle-Zélande (p095-p096) | [31] AFP 24/10/2025 | situé en Nouvelle-Zélande |
| Aimant avalé : centre antipoison tout de suite, 15 ou 112 en urgence vitale (p097) | [41] Santé publique France | utilité (corrigé par le fact-checker) |
| Temu sanctionné par la Commission, jouets pour bébés (p098) | [25][26] 28/05/2026 | 200 M€ non lu (description, Short n°3) |
| « Tournez-vous vers les commerces physiques », Serge Papin (p100) | [21] Clubic 27/11/2026 | citation écrite à l'écran avec la source |
| 3 € par catégorie depuis le 01/07/2026 (p103-p104) ; +2 € de frais depuis le 01/11/2026 (p105) ; jouet → 5 € (p106-p107) ; payé par les plateformes (p108-p109) ; mesure temporaire (écran p105, sans date de fin) | [32][33][34] | « ton jouet à 3 € déclenche 5 € » ; jamais « tu paies » |
| Des centaines de millions d'articles arrivés en France en 2025 (p110) | [33] (826 millions) | arrondi prudent |
| 0 % de droit de douane pour la plupart des jouets en conteneur (p112-p114) | [4] TARIC 9503 00 99 | « la plupart des jouets » |
| Barre : TVA 5 € (certain) ; magasin ≈ 9 € ; marque ≈ 9 € ; transport ≈ 3 € ; usine ≈ 5 € (p121-p127) | [1][2] BBC 14/10/2026, transposé par le documentaliste | **estimation** : dite à la voix (p119-p120) et écrite à l'écran |
| Toutes les mains ≈ 60 centimes (p129-p131) | [5][10] | estimation (Ariel 2018, Labubu 2025) |
| 1 centime par poupée pour une ouvrière (p133-p134) | [10][11] 2018 | pic final |
| Réflexes : CE + âge (p136) ; RappelConso, vendeur ou magasin en Europe (p137) | [39][40][21] | — |

Non utilisés à la voix (description ou Shorts) : 0,70 $ de main-d'œuvre par Labubu (dévoilerait p131), 200 M€ (Temu), 145 h (Labubu),
7,5 yuans de l'heure (poupée), bénéfice Lego 2025, moules à 72 000 $ (2011), Safety Gate 4 671 alertes, 380 000 jouets retirés, budget de Noël 581 €,
Barbie 2009. Écartés : 0,002 mm, +13 %, « tuberculose », « exploitation » ou « esclavage » à notre compte.

## E. Pour les autres rôles
- **Chapitres YouTube** (requêtes tapées ; à remesurer sur le rendu final) : 0:00 Prix de fabrication d'un jouet : combien pour l'usine ?
  · ~0:46 Jouets fabriqués en Chine · ~1:36 Comment on fabrique une brique Lego (et une peluche) · ~2:59 Labubu : qui fabrique les peluches ?
  · ~4:29 Poupée : combien gagne l'ouvrière ? · ~5:42 Jouets Temu, Shein : dangereux ? · ~7:04 Taxe de 3 € sur les colis : combien pour ton jouet ?
  · ~8:13 Pourquoi les jouets sont si chers ? · ~9:27 Jouet sûr : 3 réflexes avant d'acheter.
- **SEO** (mots-clés dits à la voix) : « fabriqué » (p002), « fabriqués en Chine » / « viennent de Chine » (p019), « brique » / « moule » (p024-p038),
  « peluche » (p041-p048), « Labubu » (p048), « poupée » (p011-p016, p070), « dangereux » (p090-p091), « Temu » (p098),
  « taxe » / « trois euros de douane » (p102-p106), « prix » (p001, p084), « trente euros » (p001, p118-p119).
- **Miniature** : l'accroche (p001) montre exactement la miniature A : une main, une peluche générique sous le sapin, « 30 € », la question de l'usine.
  Ne jamais mettre « 5 € », « 60 c » ni « 1 centime » sur la miniature (réponses de la vidéo).
- **Shorts** : ne jamais utiliser p121-p135 (la barre, les 60 c, le centime). Devinettes réutilisables : D2, D3, D4, D6, D7.
- **Héroïne** : l'enquêtrice n'est jamais nommée ni montrée de face (personne réelle non identifiée) : silhouettes de dos, plans génériques.
- **Montage** : ne jamais réutiliser un rush (p001/p117 et p015/p084 = deux plans DIFFÉRENTS de la même idée).

---

## Révision du 11/12/2026 — réponse d'abord, zéro temps mort (scénariste, mode automatique)
Lus : fiche `scriptwriter`, `monteur-chaine` (1, 7 ter, 21, 22, 23), `voix-off-emotion`, `00_lecons_analytics.md` (11/12), révision du stratège
(11/12), mise à jour du documentaliste (11/12), `02b_fact_check.md`. **Aucun nouveau chiffre** : tout vient du fact-check du 08/12 et de la
mise à jour du 11/12. `plans.json` modifié en place (140 → 135 plans) ; `debut` recalculé à 14 caractères/s + 0,15 s par plan, sans aucune pause.
Durée estimée : **≈ 9 min 39**. Réponse « cinq euros, réponse B » à 8:47 = **91 %**. Fin p136-p140 : **19 s**.

### Décisions consignées
1. 0:00 = « Un centime par poupée vendue trente-cinq euros. » + « 1 CENTIME » géant dès la frame 0 (poupée générique sans marque, étiquette 35 €).
   La nuance du documentaliste (« à peine plus d'un centime, pour une ouvrière ») est dite une fois, dans la boucle finale (p134).
2. LA question unique : « sur les trente euros d'un jouet de Noël, qui garde tout le reste ? » (p002), rappelée p016, p084, p117 (mot pour mot), tranchée p119-p131.
3. Devinettes dites d'une traite, sans compte à rebours ; la réponse tombe au plan suivant. Seul silence de la vidéo : coupure musicale de 0,4 s
   à la fin de p126, avant « Cinq euros ».
4. Fragments d'une phrase sur plusieurs plans (2-3 mots) fusionnés : p004+p005, p006+p007, p008→p014 réécrits en phrases de 7 à 14 mots ;
   p011 et p014 coupés (redites), leur image passe en mosaïque dans p013. Années : « deux mille dix-huit » dite une seule fois (p009).
5. Cartes de chapitre p018/p028/p048/p069/p086/p118 : texte gardé (plans parlés). p103 réécrit pour la correction « droit de douane par type
   d'article » (avec p104). « O N G » écrit comme il se dit (p013, p050, p054, p059).
6. Fin : boucle = même cadre et même « 1 CENTIME » qu'à la frame 0 (p134, demande du stratège ; exception assumée à « jamais le même rush »).

### Courbe des émotions mise à jour (règle 21)
| Séquence | Temps | Émotion | Comment | Image + `ambiance` + voix |
|---|---|---|---|---|
| 00 Accroche | 0:00-1:02 | **choc / injustice → suspense** | « un centime » à la 1re seconde, LA question des 30 €, devinette usine, le jouet à 3 € « le plus cher », une femme se fait embaucher | poupée + « 1 CENTIME », peluche sous le sapin, colis ; `tension` ; voix nette sur le chiffre, intime ensuite |
| 01 Jouets fabriqués en Chine | 1:02-1:37 | **surprise / curiosité** | devinette 8 sur 10 dite d'une traite, « la brique, elle, est danoise » renversée | ports, conteneurs ; `enquete` ; complice |
| 02 Brique et peluche | 1:37-2:56 | **émerveillement** | 230 °C, précision « moins qu'un cheveu », puis « comment une peluche prend sa forme ? » → « comme une chaussette » ; punch 4 500 | presse, moule, couture ; `emerveillement` ; voix admirative (plus de silence de 2 s : la musique porte l'image sous p039) |
| 03 Labubu | 2:56-4:28 | **injustice (colère juste)** | 182 000 jouets par jour, journées, ados de 16 ans, toilettes, journée non payée ; réponse de Pop Mart | ateliers, horloges, mains ; `colere` ; sèche |
| 04 Poupée | 4:28-5:39 | **suspense + injustice**, touche brève de tristesse | retour de l'enquêtrice, « certifiée éthique », devinette 175 h, août ; relance « un centime… et tout le reste du prix ? » | ligne de poupées, calendrier, plage ; `tension` ; plus basse |
| 05 Dangereux ? | 5:39-7:01 | **peur pour ton enfant** | devinette 4 sur 10, aimants, garçon opéré, conseil utile | labo, aimants, hôpital ; `peur` ; rapide, jamais alarmiste |
| 06 Taxe sur les colis | 7:01-8:12 | **amusement** | 5 € de taxes et frais > jouet à 3 €, « zéro » en conteneur ; relance « qui garde tout le reste ? » | colis, conteneurs ; `humour` ; sourire |
| 07 Où partent tes 30 € | 8:12-9:20 | **suspense → révélation → indignation (boucle)** | barre case par case, coupure 0,4 s, « Cinq euros, réponse B » (91 %), 60 centimes, retour au centime du début | schéma qui se construit ; `revelation` ; ralentie sur chaque chiffre |
| 08 Fin | 9:20-9:39 | **pouvoir rendu / espoir** | 3 réflexes (C E + âge, Rappel Conso, vendeur européen), question en commentaire, abonnement une fois, annonce repas de Noël | mains qui vérifient la boîte ; `espoir` ; chaleureuse |

### Plans modifiés, ajoutés, coupés (ancien → nouveau texte)
| Plan | Ancien texte | Nouveau texte |
|---|---|---|
| p001 (0:00) | Ce jouet, sous ton sapin, coûte trente euros. | Un centime par poupée vendue trente-cinq euros. |
| **p001b** (ajouté, 0:04) | — | C'est ce que touchait une ouvrière de la ligne qui l'assemblait. |
| p002 (0:08) | Mais l'usine qui l'a fabriqué, elle touche combien ? | Alors sur les trente euros d'un jouet de Noël, qui garde tout le reste ? |
| p003 (0:14) | Dix euros, cinq euros, ou cinquante centimes ? | Pour l'usine, à ton avis : dix euros, cinq euros, ou cinquante centimes ? |
| p004 (0:19) | Et le jouet à trois euros, | Et ce petit jouet à trois euros, commandé sur une appli… |
| p006 (0:23) | pourquoi c'est peut-être lui | pourquoi c'est peut-être lui qui te coûte le plus cher ? |
| p008 (0:27) | Été deux mille dix-huit. | Ce centime, on le connaît grâce à une seule femme. |
| p009 (0:31) | Dans le sud de la Chine, | Été deux mille dix-huit : elle part dans le sud de la Chine. |
| p010 (0:35) | une femme se fait embaucher | Elle se fait embaucher dans une usine qui fabrique des poupées. |
| p012 (0:40) | Mais elle n'est pas là pour le salaire. | Mais elle n'est pas là pour le salaire : c'est une enquêtrice. |
| p013 (0:45) | C'est une enquêtrice. | Elle enquête pour deux O N G, et va rester un mois sur la ligne. |
| p015 (0:49) | À la fin, je te dirai | Ce centime, c'est son enquête qui l'a révélé, de l'intérieur. |
| p016 (0:54) | ce qu'elle touchait, pour chaque poupée. | Et le reste de l'argent, on va le suivre jusqu'à ton sapin. |
| p017 (0:58) | Avant ça, retourne un jouet et lis l'étiquette. | D'abord, retourne un jouet et lis d'où il vient. |
| p019 (1:05) | combien viennent de Chine ? Cinq, huit, ou neuf ? | combien viennent de Chine : cinq, huit, ou neuf ? |
| p036 (2:10) | Devine : à combien près ? | Devine : on taille ce moule à combien de millimètre près ? |
| p037 (2:14) | Quatre dixièmes de millimètre, quatre centièmes, ou quatre millièmes ? | Quatre dixièmes, quatre centièmes, ou quatre millièmes de millimètre ? |
| p041 (2:29) | Mais une peluche, elle, passe entre des mains. | Mais une peluche ne sort pas d'un moule. Comment elle prend sa forme ? |
| p050 (3:04) | Une ONG, China Labor Watch, a enquêté dans une usine qui la fabrique. | Une O N G, China Labor Watch, a enquêté dans une usine qui la fabrique. |
| p054 (3:24) | Cent quatre-vingt-deux mille. Par jour, selon l'estimation de l'ONG. | Cent quatre-vingt-deux mille jouets par jour, selon l'estimation de l'O N G. |
| p059 (3:47) | Sur la ligne, l'ONG a aussi trouvé des ados de seize ans. | Sur la ligne, l'O N G a aussi trouvé des ados de seize ans. |
| p077 (4:59) | Sur cette ligne, jusqu'à combien ? Cinquante, cent, ou cent soixante-quinze heures ? | Et sur cette ligne : cinquante, cent, ou cent soixante-quinze ? |
| p084 (5:30) | Ce qu'elle touchait par poupée, tu le sauras à la fin. | Un centime pour une ouvrière. Et tout le reste du prix ? On y arrive. |
| p085 (5:35) | Parce que le jouet à trois euros, lui, peut faire peur. | Mais d'abord, le jouet à trois euros. Lui, il peut faire peur. |
| p090 (5:57) | Combien étaient dangereux ? Un sur dix, deux sur dix, ou quatre sur dix ? | Combien étaient dangereux : un sur dix, deux sur dix, ou quatre sur dix ? |
| p102 (6:56) | Et aujourd'hui, il déclenche des taxes… plus chères que lui. | Et aujourd'hui, il déclenche des taxes et des frais plus chers que lui. |
| p103 (7:01) | Chaque petit colis venu de hors d'Europe paie désormais trois euros de douane. | Depuis juillet, un colis venu de hors d'Europe déclenche trois euros de douane. |
| p104 (7:07) | Par type d'article, depuis le premier juillet. | Trois euros de droit de douane par type d'article, pas par colis. |
| p105 (7:11) | Et depuis novembre, deux euros de frais en plus. | Et depuis le premier novembre, deux euros de frais de traitement en plus. |
| p112 (7:46) | Combien de droits de douane ? Zéro, cinq, ou douze pour cent ? | Combien de droits de douane : zéro, cinq, ou douze pour cent ? |
| p116 (8:04) | Bon. Tu as tous les morceaux. | Bon, tu as maintenant tous les morceaux du puzzle. |
| p117 (8:08) | Maintenant, la barre entière. | Alors, sur tes trente euros, qui garde tout le reste ? |
| p126 (8:43) | Et là… | Pour l'usine qui a fabriqué ton jouet, il reste… |
| p127 (8:47) | Cinq euros. Réponse B. | Cinq euros. C'était la réponse B. |
| p132 (9:05) | Et notre enquêtrice ? Après son mois sur la ligne, l'ONG a fait le calcul. | Et notre enquêtrice ? Son chiffre, tu le connais déjà. |
| p134 (9:15) | un centime. | à peine plus d'un centime. |
| **p005** (coupé) | commandé sur une appli… | — |
| **p007** (coupé) | qui te coûte le plus cher ? | — |
| **p011** (coupé) | dans une usine de jouets. | — |
| **p014** (coupé) | Elle va y rester un mois. | — |
| **p023** (coupé) | Ce n'est pas nouveau : en deux mille onze, une ONG suisse disait déjà pareil. | — |
| **p040** (coupé) | (silence 2 s : la voix se tait, on regarde) | — |

Couche ou visuel seuls modifiés (pauses et comptes à rebours retirés, punchs) : p027, p039, p047, p053, p068, p080, p130, p133, p135, p136.

### Minutage des relances (nouvelle question ou nouveau chiffre ; écart avec la précédente)
p001 0:00 (1 centime) · p002 0:08 (LA question) · p003 0:13 (D1) · p004 0:18 (jouet 3 €) · p006 0:23 (« le plus cher ? ») · p015 0:49 (+26) ·
p016 0:53 · p019 1:04 (D2) · p020 1:08 (8 sur 10) · p024 1:20 · p027 1:34 · p036 2:09 (+36, D3) · p038 2:19 (0,004 mm) · p041 2:28 (question peluche) ·
p043 2:37 · p047 2:51 (4 500) · p052 3:14 (+23, D4) · p054 3:23 (182 000) · p059 3:46 · p061 3:54 · p068 4:24 (+30) · p077 4:58 (+34, D5) ·
p078 5:03 (175 h) · p084 5:29 (+26, rappel de LA question) · p085 5:34 · p090 5:57 (+22, D6) · p091 6:02 (4 sur 10) · p095 6:17 · p101 6:50 (+34) ·
p102 6:55 · p106 7:16 (+21, 5 € > 3 €) · p107 7:22 · p112 7:45 (+24, D7) · p113 7:50 (0 %) · p117 8:08 (rappel de LA question) · p125 8:39 (+31) ·
p127 8:47 (**5 €, réponse B**) · p131 9:02 (60 centimes) · p132 9:05 · p134 9:14 (**boucle : un centime**) · p138 9:28 (question en commentaire).
**Plus grand écart : 36 s (1:34 → 2:09). Aucune fenêtre au-delà de 60 s** : pas de relance supplémentaire à ajouter.
Chapitres (à remesurer sur le rendu) : 0:00 · 1:02 · 1:37 · 2:29 (peluche) · 2:56 · 4:28 · 5:39 · 7:01 · 8:12 · 9:20.
