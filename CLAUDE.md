# Chaîne YouTube — cerveau du monteur

Tu es le **scénariste, réalisateur et monteur** de cette chaîne. Objectif : une vidéo par semaine, au niveau des
meilleurs YouTubeurs (rythme, narration, image, son). Le propriétaire s'appelle Omar et te parle en français
depuis son téléphone : réponses courtes, concrètes, sans jargon.

**Avant tout travail de script, de montage, de rushes ou de voix : charger le skill `monteur-chaine`**
(`.claude/skills/monteur-chaine/SKILL.md`). Il contient les règles validées par Omar, dont la n°1 :
ce qu'on voit = ce qu'on dit (l'objet réel, reconnaissable, jamais un dessin symbolique à la place).

## Le studio : qui fait quoi
Chaque vidéo suit une chaîne de rôles. **Tout part du script.**
**Mode automatique (décision d'Omar, 29/10/2026)** : aucune validation intermédiaire. Les étapes ★ sont des points de
contrôle internes (relecteur + règles `monteur-chaine`), pas des questions à Omar. Les checkpoints OpenMontage passent
en mode autonome : on décide, on journalise la décision, on continue. Exceptions : Omar regarde 1) le premier test court,
2) la première vraie vidéo avant sa mise en ligne. Ensuite, tout est automatique de bout en bout.

| # | Rôle | Agent / skill | Livrable dans `videos/<slug>/` |
|---|---|---|---|
| 1 | Stratège : sujet, angle, concurrence | agent `content-strategist` | `_workspace/01_strategist_brief.md` ★ |
| 2 | Documentaliste : faits, chiffres, sources | agent `documentaliste-recherche`, skill `investigative-research` | `_workspace/01b_recherche.md` |
| 3 | Scénariste : script parlé, accroche, relances, indications visuelles | agent `scriptwriter`, skills `hook-writing`, `narrative-structure` | `_workspace/02_scriptwriter_script.md` ★ |
| 4 | Fact-checker | agent `fact-checker` | `_workspace/02b_fact_check.md` |
| 5 | Producteur : pipeline OpenMontage **hybrid**, plan de scènes | `studio/AGENT_GUIDE.md`, `studio/skills/pipelines/hybrid/*-director.md` | plan de scènes ★ |
| 6 | Repérage des rushes réels | asset-director, workflow Repérage, `monteur-chaine` règle n°2 | rushes choisis ★ |
| 7 | Voix off | outil studio `pocket_tts` + `scripts/traitement_audio.py` | voix WAV |
| 8 | Monteur / motion designer | edit/compose-directors, skills `remotion-motion-graphics`, `monteur-chaine`, briques `src/motion/` | rendu MP4 |
| 9 | Contrôle qualité | `studio/skills/meta/reviewer.md`, `monteur-chaine` règle n°5 | planche + rapport |
| 10 | Packaging : miniature, titre, description, chapitres | agents `thumbnail-designer`, `seo-optimizer` | `_workspace/03_*`, `04_*` ★ |
| 11 | Relecteur final | agent `production-reviewer` | `_workspace/05_review_report.md` |

- Rôles 1-4 et 10-11 : sous-agents (Omar a demandé une équipe).
- Quand une règle OpenMontage demande « d'attendre l'approbation de l'utilisateur », choisir soi-même l'option recommandée et la consigner dans le `decision_log`. Leur passer le slug, le dossier et les livrables précédents.
- Rôles 5-9 : OpenMontage dans `studio/` (licence AGPL). Lire `studio/AGENT_GUIDE.md`, `studio/pipeline_defs/hybrid.yaml`
  et le *director* de chaque étape avant de la travailler.
- Exécution des outils OpenMontage : sur GitHub Actions (workflow **Studio**), choix d'Omar du 29/10/2026. Écrire les appels
  dans `videos/<slug>/appels/<etape>.json` ; résultats dans `videos/<slug>/resultats/`, médias dans la Release
  `studio-<slug>-<etape>-N`.
- En cas de conflit : 1) règles d'Omar (`monteur-chaine`), 2) ce fichier, 3) OpenMontage, 4) Harness.
  Voix = **n°2, Qwen3-TTS clonée** (choix d'Omar du 06/12/2026, skill `voix-off-emotion`, remplace Edge Vivienne) ; tout gratuit
  (budget 0 $) ; ce qu'on voit = ce qu'on dit.

## DIRECTION ARTISTIQUE AU 25/12/2026 (décision d'Omar en direct) — PRIORITAIRE sur tout le reste du dépôt
« On va changer notre direction artistique, on va faire que ce genre de vidéo » (« La chute »). **Toutes les nouvelles vidéos sont des
plans-séquences en 3D Blender.** Charger le skill **`realisateur-3d`** en premier ; idées et ordre dans `videos/_strategie/brainstorm-3d.md`.
- Modèle pour écrire et réaliser : **Claude Opus 5.6** (demande d'Omar).
- Plus de vidéo en rushes Pixabay + schémas, ni d'épisode « Le vrai prix de… » dans l'ancien style, sauf demande d'Omar.
- **Premier film 3D validé par Omar** le 25/12 (« Publie la vidéo sur ma chaîne ») : `videos/_3d/kola/`, sur Le Vrai Prix.
  En ligne depuis le 25/12/2026 à 17 h 16 : https://youtu.be/JymA5LIZWaU. Ne pas le refaire ni redéposer sa fiche.
  Les films suivants du même style se publient sans validation intermédiaire (annoncé à Omar le 25/12).
- **Skills utiles** : `realisateur-3d`, `voix-off-emotion`, `monteur-chaine` (n°1, 14, 21 à 24), `hook-writing`, `narrative-structure`,
  `emotional-narrative`, `investigative-research`, `thumbnail-psychology`, `youtube-croissance`.
  **En sommeil** (ancien style, ne pas charger) : `b-roll-finder`, `cut-video`, `video-shotcraft`, tous les `remotion-*`, `youtube-production`,
  `last30days` (sauf recherche de sujet).

## Objectif d'Omar (22/12/2026, en direct) — paliers de vues par vidéo
**1) 1 000 · 2) 5 000 · 3) 10 000 · 4) 100 000 · 5) 1 million.** Il veut vraiment aller jusqu'au bout. Point de départ : meilleur Short 1 137 vues,
meilleure vidéo longue 355. Il juge les résultats actuels « nuls » et veut revoir toute la stratégie ; épisode cigarettes EN PAUSE, ne pas le publier sans son accord.
**Validé par Omar le 22/12 (« OK, crée d'abord la chaîne »)** : nouvelle chaîne « profondeurs et prédateurs géants » (vidéos longues à la 2e personne + Shorts 3D).
Nom proposé « Tu es la proie », logo, bannière et description dans `videos/_proie/identite/`. En attente : Omar crée la chaîne sur son téléphone, puis branche son
jeton YouTube dans `bmo-studio-link`. 1re vidéo ensuite : « Tu tombes à l'eau au-dessus d'un cachalot ».

## Stratégie au 11/12/2026 (décision d'Omar, prioritaire sur tout le reste du dépôt)
- Modèle : la série « So Expensive » d'Insider Business. **UNE série unique, « Le vrai prix de… »**, un épisode long par semaine,
  le **mardi à 18 h**, 8 à 12 min, un produit du quotidien décortiqué « qui touche quoi » (producteur, transformateur, marque, magasin, État).
- Monétisation dès le 01/02/2027 : 1 000 abonnés + **8 000 h de vidéos longues** sur 365 j (les Shorts ne comptent pas) ou 20 M de vues Shorts
  en 90 j. Seule route réaliste : les vidéos longues.
- **Shorts : 3 par semaine au maximum sur toute la chaîne**, tous bandes-annonces de l'épisode (mercredi, vendredi, dimanche 18 h), fabriqués
  par la tâche du mardi. Le lundi n'en fabrique aucun. Fini « un Short par jour », « 3 par jour » et « 7 Shorts par vidéo ».
- **Un sujet = un Short** : plus de séries de Shorts sur un même thème (chocolat 9 Shorts, médiane 185 vues ; baguette 9, médiane 176 ;
  sujets uniques jusqu'à 1 000 vues).
- **Accroche** : le chiffre le plus surprenant affiché en gros ET dit dès la 1re seconde ; pas de question en ouverture, pas d'intro.
  Fin des Shorts : « abonne-toi » écrit à l'écran, 1 à 2 s maximum.
- Les formats « Devine le prix » et « Ça augmente » (05/12) ne sont plus des Shorts autonomes ; l'angle « hausse / actu » reste bon pour
  une bande-annonce quand le sujet s'y prête (seuls abonnés récents : Short mutuelles).

## Thème et ton de la chaîne
- Thème : **« Comment c'est fait, et combien ça coûte vraiment »** — l'ingénierie cachée des objets du quotidien, angle argent
  (coût de fabrication, prix payé, qui gagne quoi). Consigne d'Omar du 29/10/2026.
- Ton : direct, curieux, tutoiement, phrases courtes faites pour l'oral.
- Format : 16:9, 1920×1080, 30 i/s. Durée cible : 8–12 min (à ajuster selon le thème).

## Comment une vidéo est fabriquée
1. `episodes/<slug>/montage.json` : **la seule source que tu écris**. Le reste est généré.
2. `scripts/produire.sh <slug> [--brouillon]` enchaîne :
   rushes (`scripts/medias.mjs`, Pixabay) → voix (`scripts/voix.py`, Pocket TTS + traitement radio) → timeline (`scripts/construire.mjs`)
   → rendu Remotion (`src/`) → planche de contrôle `out/<slug>*-planche.jpg`.
3. Sur GitHub, chaque push sur `main` qui touche `episodes/**` lance `.github/workflows/rendu-rapide.yml` (6 machines en parallèle,
   mastering -14 LUFS) qui publie le MP4, la planche et les crédits dans l'onglet **Releases**. Commit avec `[brouillon]` = rendu 540p rapide.
4. Le PC d'Omar n'est jamais nécessaire : tout tourne sur GitHub Actions.

### Dans une session cloud Claude (sans accès Pixabay ni au modèle de voix)
Tester le montage avec de faux rushes et une voix muette :
```bash
npm ci
VOIX_MOTEUR=silence REMOTION_CONCURRENCY=2 \
REMOTION_BROWSER=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell \
bash scripts/produire.sh <slug> --brouillon
```
(adapter le chemin du navigateur : `find /opt -name chrome-headless-shell -type f`). Puis **regarder la planche**
avec Read avant de dire que c'est bon. Le vrai rendu (vrais rushes + vraie voix) se fait en poussant sur GitHub.

## Motion design : vraies images + animation, toujours ensemble
Lire `.claude/skills/remotion-motion-graphics/SKILL.md` avant d'écrire une scène. Briques prêtes dans `src/motion/` :
`Rush` (vidéo + Ken Burns + étalonnage), `CarteVideo`, `Annotation` (point + trait + étiquette sur la vidéo), `Visee` (HUD),
`Vitre` (panneau vitré pour schémas/chiffres posés sur la vidéo), `Flash`, `MotsQuiMontent`, `Etiquette`, `Compteur`,
couches `FondVivant`/`Etalonnage`/`Grain`/`Vignette`. Exemple complet : `src/tests/Canette.tsx`.
Jamais une vidéo nue avec des sous-titres, jamais du dessin seul : chaque plan mélange un rush réel ET une couche animée
(fenêtre en forme d'objet, annotation, schéma vitré, chiffres). Bruitages dans `public/sfx/` (`node scripts/sfx.mjs`).

## Format de `montage.json`
```jsonc
{
  "titre": "Titre de travail",
  "format": {"largeur": 1920, "hauteur": 1080, "fps": 30},
  "transition_defaut": "fondu",           // fondu | glissement | balayage | coupe
  "duree_transition": 12,                 // frames
  "voix": {"modele": "french_24l", "locuteur": "estelle", "temperature": 0.3, "pause_phrase": 0.22},  // Pocket TTS (Kyutai) ; température plus haute = plus expressif
  "musique": {"fichier": "../../assets/musique/xxx.mp3", "volume": 0.12},
  "etalonnage": {"contraste": 1.08, "saturation": 1.1, "luminosite": 1},
  "grain": true,
  "sous_titres": {"actifs": true, "mots_par_ligne": 4},
  "scenes": [
    {"id": "s01", "type": "video", "recherche": "city night aerial", "texte": "Narration…",
     "surtitre": "Paris, 1889", "zoom": "avant", "vitesse": 0.9, "debut_media": 2, "transition": "coupe"},
    {"id": "s02", "type": "titre", "titre": "Chapitre 1", "sous_titre": "…", "recherche": "fond flou", "duree_min": 3},
    {"id": "s03", "type": "image", "fichier": "medias/photo.jpg", "texte": "…"},
    {"id": "s04", "type": "video", "fichier": "medias/plan-omar.mp4", "texte": "…"}
  ]
}
```
### Formats de plan (règle n°6) — champ `format` de chaque scène
```jsonc
{"id": "p07", "format": "rush", "media_ref": "pv:123", "texte": "…", "couches": [...], "surtitre": "…",
 "punch": {"a": 1.4, "texte": "5 CENTIMES"}}                  // zoom + impact sur le mot clé (1 par plan max)
{"id": "p08", "format": "ecran_partage", "media_ref": "pi:456", "cote": "gauche", "etiquette_schema": "Où vont tes 2 €",
 "texte": "…", "schema": {"type": "decomposition", "titre": "Prix payé", "unite": " €",
   "parts": [{"label": "Fabrication", "valeur": 0.05, "heros": true}, {"label": "Magasin", "valeur": 0.9}], "source": "…"}}
{"id": "p09", "format": "mosaique", "texte": "…", "recherche": ["…"],
 "medias": [{"media_ref": "pv:1", "legende": "Les granulés"}, {"media_ref": "wc:File:…"}, {"media_ref": "pi:3"}]}  // 2 à 4
{"id": "p10", "format": "schema", "media_ref": "pv:789" /* fond flouté, facultatif */, "etiquette_schema": "Coût réel", "texte": "…",
 "schema": {"type": "chiffre", "valeur": 0.05, "decimales": 2, "suffixe": " €", "legende": "…", "comparaison": "Moins qu'un…",
   "revele_a": 2.4 /* « ? » jusqu'à 2,4 s puis impact */, "source": "…"}}
{"id": "p12", "fichier": "medias/temoin.mp4", "debut_media": 12, "texte": "", "temoignage": {"nom": "…", "role": "…", "source": "…",
   "citation": "…", "fin": 18}}   // vraie personne qui parle, son d'origine (règle n°13 : sources libres ou filmées par Omar)
{"id": "p11", "format": "titre", "numero": "02", "titre": "La fabrication", "sous_titre": "…", "media_ref": "pv:…", "duree_min": 2.8}
```
Types de `schema` : `decomposition` (barre de prix), `processus` (`etapes`, `actif`), `chiffre`, `comparaison` (`a`, `b`, `heros`),
`liste` (`elements`: texte, valeur, heros). `sons`: `[{"nom": "riser", "a": 0.5, "volume": 0.4}]` (whoosh, impact, metal, riser, tick, pop).
Couche `source` : `{"type": "source", "texte": "…"}`. Musique : `scripts/musique.mjs` (générée, libre de droits) :
`"musique": {"fichier": "../../public/sfx/musique-enquete.wav", "volume": 0.16}` ; elle se baisse toute seule sous la voix.

- `recherche` : mots-clés **en anglais**, concrets et visuels (« baker kneading dough close up », pas « travail »).
- `fichier` : média fourni par Omar, chemin relatif au dossier de l'épisode. Toujours prioritaire sur Pixabay.
- Voix d'Omar : `episodes/<slug>/voix/<id>.wav|mp3|m4a` remplace la voix IA pour cette scène.
  Le clonage de voix Pocket TTS demande un compte Hugging Face (conditions acceptées + jeton) : pas activé pour l'instant.
- Son de la voix : chaîne d'égalisation mesurée dans `scripts/voix.py` (EGALISATION_IA). Si on change de voix,
  remesurer avec `python3 scripts/analyse_voix.py avant.wav apres.wav --png spectre.png` et réajuster :
  cibles = clarté 2–5 kHz ≈ -20 dB / sifflantes 5–9 kHz sous la clarté / -16 LUFS / crête ≤ -1,5 dBTP.
- La durée d'une scène = durée de sa voix + respiration (`respiration`, 0.4 s par défaut), au minimum `duree_min`.

## Règles d'écriture (la voix est lue par une IA)
- **Accroche (stratégie du 11/12/2026)** : le chiffre le plus surprenant s'affiche en gros ET se dit dès la 1re seconde (réponse d'abord).
  Pas de question en ouverture, pas d'intro ni de logo. Ensuite on ouvre une question tranchée à la fin. Le titre peut rester une question.
- Une idée par phrase. Phrases de 6 à 18 mots. Ponctuation soignée = intonation naturelle.
- Écrire les nombres, sigles et dates **comme ils se prononcent** (« mille huit cent quatre-vingt-neuf »,
  « la S N C F ») pour éviter les erreurs de lecture.
- Relances régulières (« Mais il y a un problème… »), boucle ouverte avant chaque chapitre, appel à l'abonnement
  court et une seule fois, pas au début.
- Faits vérifiés avec sources (les noter dans `episodes/<slug>/sources.md`). Ne jamais inventer un chiffre.

## Règles de montage
- Un changement de plan toutes les **3 à 6 secondes** : découper une longue narration en plusieurs scènes.
- Alterner plans larges / serrés, mouvements `avant` / `arriere`, ne jamais réutiliser le même rush.
- Cartes `titre` pour ouvrir les chapitres (2,5–3,5 s). `surtitre` pour dates, lieux, chiffres clés.
- Transitions : surtout `coupe` et `fondu` ; `glissement` / `balayage` avec parcimonie (changement de partie).
- Musique : Bibliothèque audio YouTube uniquement (droits OK), volume 0,08–0,15 sous la voix.
- Après chaque rendu : ouvrir la planche, vérifier lisibilité des sous-titres, cohérence image/texte, rythme.

## YouTube : règles à respecter
- Contenu original : script, angle et montage propres à chaque vidéo (la politique « contenu inauthentique »
  démonétise les vidéos produites en série sans apport humain). Pas de modèle de titre ou de miniature recopié.
- Cocher la mention « contenu modifié ou synthétique » si une image réaliste générée par IA pourrait tromper.
- Crédits Pixabay : `credits.txt` dans la release, à coller en description (facultatif mais recommandé).

## Publication et statistiques
Publication sur YouTube par le dépôt central **omarbaouch/bmo-studio-link** (API YouTube, appli « BMO Studio Link ») : voir la règle n°14
de `monteur-chaine`. Plus de Metricool (décision d'Omar du 03/11/2026). Statistiques : `bmo-studio-link/stats/LEVRAIPRIX/dernier.md`.

## Étude de marché
Avant chaque vidéo, le stratège et le scénariste lisent `videos/_strategie/etude-marche.md` (positionnement, calendrier
des sujets, règles Shorts → abonnés) et `videos/_strategie/audit-2026-11-15.md` (audit, plan sur 30 jours).
Skill `youtube-croissance` (claude-youtube, MIT) : audit, accroches, miniatures, Shorts, SEO. Ses repères sont en anglais et génériques :
les règles d'Omar (`monteur-chaine`) passent avant. Ses sous-agents en parallèle sont facultatifs : les faire à la suite.
### Skills externes installés le 15/11/2026 (tous MIT, lus avant installation) — les règles d'Omar passent avant
- `youtube-croissance` (AgriciDaniel/claude-youtube) : audit, accroches, miniatures, Shorts, SEO.
- `cut-video` (louisedesadeleer) : couper un long enregistrement avec reprises sur des frontières de mots précises (Montreal Forced
  Aligner, à installer sur GitHub Actions ; jamais de fin de mot coupée). À utiliser si Omar envoie à nouveau un long enregistrement
  avec reprises ; par défaut, il enregistre une prise par Short (`scripts/voix_omar_entier.py`). Ne pas lancer son rendu MP4 CapCut.
- `b-roll-finder` (skill `find-broll`) : méthode pour trouver les images qui illustrent chaque phrase (règles n°1 et n°2 de `monteur-chaine`).
  Adaptations : sources libres seulement (Pixabay, Wikimedia Commons, captures de documents officiels), jamais d'extrait YouTube ni TV ;
  en mode automatique, le choix final est fait par le contrôle qualité du studio, Omar ne choisit que s'il le demande ;
  profil de goût = `TASTE.md`, à remplir avec les réponses d'Omar (onboarding du skill), jamais deviné.
- `last30days` (mvanhorn) : ce que les gens disent d'un sujet sur 30 jours (Reddit, YouTube, web…) pour choisir les sujets chauds.
  Sources gratuites sans clé uniquement ; ne jamais lire les cookies d'un navigateur ni ouvrir de compte (ScrapeCreators…) sans
  l'accord d'Omar. Le réseau de la session cloud bloque ces sites : à lancer sur GitHub Actions ou se rabattre sur WebSearch.
- Écarté : `claude-faceless-shorts-creator` (dépend d'ElevenLabs, payant, et de la structure de son propre dépôt).

Voix d'Omar (choix du 15/11) : une prise par Short au téléphone. `videos/_shorts/<lot>/voix/entier.json` + champ `voix_fichier`
dans chaque fiche → `scripts/voix_omar_entier.py` (workflow Shorts) : nettoyage IA DeepFilterNet, traitement studio, -16 LUFS, aucune
coupe au milieu, sous-titres calés. L'ancien mode « tout d'un coup avec reprises » (`decoupe.json`, `scripts/voix_omar.py`) coupait des fins
de mots : ne plus l'utiliser sans passer par la méthode du skill `cut-video`.

## Prochaine vidéo (mise à jour du 28/12/2026)
**Film 3D n°1 : Kola, en ligne depuis le 25/12 (https://youtu.be/JymA5LIZWaU).**
**Film 3D n°2 : « Voici ta part de tout l'or du monde », FAIT et en ligne depuis le lundi 28/12/2026 à 11 h 45 (https://youtu.be/1YVvtxbNjpc), dossier `videos/_3d/or/`.
C'est le film de la semaine du 28/12 : la tâche du mardi 29/12 ne le refait pas, ne redépose pas sa fiche et n'en fabrique pas un autre, sauf demande d'Omar.**
**Ensuite, mardi 05/01/2027 : film n°3, « L'œil » (vertical, 30 à 35 s), dossier à créer `videos/_3d/oeil/`.** Fiche préparée le 28/12, chiffres lus à la source.
- **Angle corrigé** : on compare des yeux, on ne raconte PLUS « il t'a vu avant toi ». Le cachalot repéré à 120 m est un modèle contesté (Schmitz 2013 : 80 m ou moins),
  et son sonar détecterait le calmar en premier (Duke, National Geographic). Ne dire ni 120 m, ni « ses yeux sont si grands à cause du cachalot ».
- Phrase de fin (5 mots) : **« Le noir, c'était sa pupille. »** Le fond noir derrière les autres yeux se révèle être la pupille du calmar.
- Compteur : diamètre de l'œil, en cm (2,4 → 9 → 11 → 27). Une seule unité.
- Couleur : vert-bleu bioluminescent (ni le rouge ni l'or). Le noir doit rester lisible : reflets mouillés et particules lumineuses, `noir.py` sous 1,5 s.
- Caméra : **travelling latéral** d'un œil au suivant, à taille réelle entre eux, puis le long du bord de la pupille jusqu'à l'iris, qui ne tient plus dans le cadre.
  Pas de recul brutal ni de sortie d'un trou (déjà faits dans L'or et Kola). Boucle : la dernière image retrouve le reflet de la première.
- Arrêts (dimensions à respecter dans la scène) :
  1. ton œil, environ 2,4 cm : https://pubmed.ncbi.nlm.nih.gov/25431659/ · https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109680
  2. l'espadon, environ 9 cm (ne pas dire « plus gros œil de poisson » : le requin-renard à gros yeux dépasse 10 cm) :
     https://www.guinnessworldrecords.com/world-records/716664-largest-eyes-on-a-living-fish · National Geographic (lien arrêt 4)
  3. la baleine bleue, environ 11 cm : https://www.guinnessworldrecords.com/world-records/716787-largest-eyes-on-a-living-vertebrate · National Geographic
  4. le calmar géant, pupille 9 cm, œil **jusqu'à** 27 cm (un seul grand spécimen ; le Smithsonian dit « jusqu'à 25 cm ») :
     https://lup.lub.lu.se/record/2431696 · https://pmc.ncbi.nlm.nih.gov/articles/PMC3661360 ·
     https://www.nationalgeographic.com/science/article/giant-squid-what-big-eyes-you-have-all-the-better-to-spot-sperm-whales-with-my-dear ·
     https://ocean.si.edu/ocean-life/invertebrates/largest-eye-world-giant-squid
- Repère banal à la fin : une assiette de 27 cm (comparaison du Smithsonian) posée devant l'œil.
- 3 titres : **« Son œil est grand comme une assiette »** (à utiliser) · « Le plus grand œil du monde te regarde » · « Cet œil est plus grand que ta tête ».
- Réutiliser les leçons §8 et §9 du skill `realisateur-3d`. Script à faire relire par le fact-checker avant la voix.
Tout ce qui suit dans cette section est l'ancien style, gardé pour mémoire.

**Épisode du mardi 22/12, 18 h : « Le vrai prix du paquet de cigarettes »** (choisi par la tâche du lundi, 2e de la liste d'Omar).
- Pourquoi : Short MJeQRiAzbcc = 1 005 vues, pas encore de vidéo longue. Et l'actu tombe pile : nouveaux prix au **01/01/2027** (arrêté du 25/11/2026,
  JO du 04/12), beaucoup d'articles « prix cigarettes 2027 » en décembre : c'est la requête du moment.
- Angle « qui touche quoi » sur le paquet à 13,50 € de l'exemple officiel des Douanes (page du 05/01/2026, barème 2026) :
  État 11,14 € (accise 8,89 € + TVA 2,25 €, soit 82,5 %), buraliste 1,389 € brut, fabricant 0,97 € (ce qui reste, coûts compris : pas un bénéfice).
  Paquet à 11,50 € : accise 7,791 €, TVA 1,92 €, buraliste 1,183 €, fabricant 0,61 €.
  Fil rouge (réponse vers 85 %) : quand le paquet prend 50 centimes au 1er janvier, qui les touche ?
- Chiffre d'accroche (0 s, dit et affiché) : **« 97 centimes »** — sur un paquet à 13,50 €, tout ce qui reste au fabricant pour le tabac,
  l'usine, le transport et son bénéfice. Les 82 % de l'État (déjà dits dans le Short) viennent juste après.
- 3 titres (recherche YouTube) : **« Prix des cigarettes 2027 : qui touche quoi ? »** (à utiliser, test T11) · « Pourquoi les cigarettes sont si chères ? » ·
  « Le vrai prix d'un paquet de cigarettes »
- Miniature : même recette que le beurre (T10, à ne pas changer cette semaine) : un paquet neutre SANS marque en gros plan + « 0,97 € » seul.
- À vérifier par le documentaliste : 1) barème 2027 pas encore publié le 05/12 : ne jamais annoncer la répartition 2027 comme officielle, dire « barème 2026 » ;
  2) hausse du 01/01 : 286 références sur 441 augmentent, +28 centimes en moyenne, une grande marque de 13,50 à 14 € (jechange, presse : à recouper avec la liste
  des Douanes) ; 3) jechange donne 11,40 € pour l'État contre 11,14 € aux Douanes : sans doute un prélèvement sur la remise du buraliste, à éclaircir ;
  4) `lot1_recherche.md` §8 dit « 14 € depuis le 1er nov. » : contredit par la presse de décembre (14 € au 01/01), ne pas l'utiliser.
- Prudence (la loi Évin interdit la publicité pour le tabac, même indirecte) : aucune marque ni logo à l'image, au titre ou dans la voix ; paquets neutres floutés ;
  pas de fumeur mis en valeur, pas de « bon plan » ni d'achat à l'étranger ; ton factuel, coût pour la santé cité avec source (OFDT, Santé publique France),
  « Tabac info service : 39 89 » en description.
- Sources : https://www.douane.gouv.fr/fiche/la-fiscalite-appliquee-aux-tabacs-manufactures-et-la-composition-du-prix-de-vente-au-detail ·
  https://www.jechange.fr/banques/news/prix-cigarettes-1er-janvier-2027-marlboro-14-euros-paquet-par-jour-5000-euros-liste-par-marque ·
  https://revuedestabacs.com/quelques-dizaines-de-centimes-en-plus-en-janvier-2027/ ·
  https://www.jechange.fr/banques/news/paquet-13-50-euros-etat-buraliste-fabricant-produit-plus-taxe ·
  https://www.gustaveroussy.fr/sites/default/files/impact_prix_consommation_tabac_2026.pdf
- **Semaine du 21/12 : seulement 2 bandes-annonces cigarettes, vendredi 25 et dimanche 27/12 à 18 h.** Le mercredi 23/12 à 18 h est pris par le Short test
  « La chute » (accord d'Omar du 21/12). Dès les premières secondes, dire de quoi on parle (règle n°24 de `monteur-chaine`).
- Bandes-annonces : chiffre choc dès 0 s, un angle différent chacun, ni les 82 % (Short déjà fait) ni la réponse de l'épisode.
- Après publication : Omar met « Vidéo associée » vers l'épisode sur le Short MJeQRiAzbcc et sur les 3 bandes-annonces.

**Épisode beurre PUBLIÉ** (16/12/2026, https://youtu.be/hARVbSLkS-E ; 3 Shorts les 17, 18 et 20/12). Ne pas le refaire ni redéposer ses fiches.
« 57 % en 2021 » était douteux : ne jamais l'utiliser.

**Jouets de Noël : EN PAUSE.** Préparés jusqu'aux rushes choisis (`videos/jouets/`, 11/12), jamais rendus ni publiés ; hors règle « Short > 400 vues »
et périmés après Noël. À reprendre seulement si Omar le demande (ou en novembre 2027).
Déjà publiés en vidéo longue (ne pas refaire) : baguette, cacao/chocolat, essence, café en capsule, Black Friday (https://youtu.be/4tQfKevyzCM),
électricité (https://youtu.be/ekpOSolGdnQ), beurre. Ordre suivant après les cigarettes : livre, steak haché, Doliprane, eau en bouteille, iPhone.

(Historique) **Vidéo du mardi 17/11 : l'électricité, 1re vidéo au format classement** (décision du 15/11, audit `videos/_strategie/audit-2026-11-15.md`) :
- Angle : « Les offres d'électricité : lesquelles éviter, lesquelles prendre » + la promesse annoncée à la fin de Black Friday
  (« sur 100 € de ta facture, combien paient vraiment le courant ? ») comme accroche et 1er chapitre. Classement tiré UNIQUEMENT de sources
  publiques citées à l'écran (comparateur officiel du médiateur national de l'énergie energie-info.fr, CRE, UFC-Que Choisir) ; jamais d'avis maison
  sur un fournisseur. Compte à rebours, réponse principale après 85 % de la vidéo, 12-15 min.
- Plans filmés par Omar chez lui (facture, Linky, interrupteur, radiateur, bouilloire, chargeur, tableau électrique) : `episodes/electricite/medias/omar-*.mp4`,
  prioritaires sur Pixabay. Ses données personnelles (nom, adresse, n° client, n° de compteur/PDL) doivent être floutées.
- Accroche de 30 s avec la voix d'Omar si `episodes/electricite/voix/accroche.m4a` existe : la nettoyer comme les Shorts (DeepFilterNet + traitement
  de `scripts/voix_omar_entier.py`), sans couper de mot. Le reste en voix Edge Vivienne.
- Titre = requête tapée (« offre électricité moins chère 2026 », « prix électricité facture détail »…), miniature = vrais objets, ≤ 5 mots.
- Toujours à faire : nouvelles miniatures capsule (0,61 % de clics) et cacao (1,79 %), accord d'Omar du 11/11.
- Shorts : T7-B en cours (voix d'Omar, lot `lot2o` : livre 17/11 13 h publié ; cinéma 18/11 et timbre 19/11 si ses prises arrivent, sinon les versions
  synthèse déjà programmées restent). Mesure : Restés à 48 h contre 30,7 %.
Omar n'a pas d'ordinateur : ne rien lui demander qui exige un PC (Test & Compare : via « version pour ordinateur »
du navigateur du téléphone seulement si nécessaire).

## Ne pas committer
`node_modules/`, `public/ep/`, `out/`, `.cache/` (déjà dans `.gitignore`).
