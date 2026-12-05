---
name: voix-off-emotion
description: Méthode de la chaîne « Le Vrai Prix » pour écrire et mettre en son une narration qui fait ressentir quelque chose (choix d'Omar du 06/12/2026) — écriture pour l'oreille, pauses écrites, musique qui suit l'émotion, bruitages, voix n°2 (Qwen3-TTS clonée). À charger AVEC monteur-chaine avant d'écrire un script, une fiche de Short ou de toucher à la voix ou à la musique.
---

# Voix off avec émotion — la méthode

Omar (05-06/12/2026) : « Les vidéos sont trop informatives. On n'est pas dans un cours, c'est du divertissement. L'écriture, la musique,
les pauses : tout doit être réfléchi. » Ce skill applique les règles 21 et 22 de `monteur-chaine` au niveau de chaque phrase.

## 1. La voix : n°2, choisie par Omar le 06/12/2026
- Moteur : **Qwen3-TTS** (Alibaba, licence Apache 2.0, usage commercial permis), modèle `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, en **clonage**
  de la voix de référence `assets/voix/narratrice-ref.wav` (+ texte exact `narratrice-ref.txt`). Cette référence est la narratrice
  n°2 du test voix E (inventée par VoiceDesign : « femme française d'une trentaine d'années, chaleureuse et complice, ton de conversation »).
  Ne jamais la remplacer sans l'accord d'Omar ; ne jamais cloner une vraie personne.
- Omar a préféré la n°2 **sobre** à la version « jouée » (n°6) : l'émotion vient de l'écriture, des pauses et de la musique,
  pas d'une voix qui surjoue. Ne pas ajouter d'instruction de jeu exagérée.
- Une phrase (ou un bout de phrase) par appel, puis on retire les silences du moteur : **les pauses sont celles écrites dans la partition**.
- Rejetées : Edge Vivienne (« pas naturelle »), Pocket, Piper, Kokoro, Chatterbox (robot), version jouée n°6 ; exclues : Voxtral,
  Phonon français (non commerciales), ElevenLabs (payant). Omar ne veut pas enregistrer sa voix : ne plus le proposer.
- Vitesse : ~6,5 s de calcul par seconde de voix sur un processeur GitHub Actions → répartir une vidéo longue sur plusieurs machines.

## 2. Écrire pour l'oreille (la partition)
Chaque séquence de 20 à 60 s a **une émotion** (règle 21 : mystère, peur pour ton argent, injustice, émerveillement, rire, suspense, espoir).
1. **Commencer par une scène, pas par une info** : un lieu, une date, une personne, un geste (« Printemps deux mille vingt-quatre.
   Dans les Yvelines, un couple ouvre sa facture. »). Le chiffre arrive comme un coup de théâtre, pas comme une donnée.
2. **Phrases courtes au moment fort** (2 à 5 mots : « Et là… » / « Quatre mille euros. » / « Pour un seul mois. »), plus longues pour
   expliquer. Alterner. Jamais deux phrases longues de suite.
3. **Le « tu »** et la pensée du spectateur dite à voix haute (« Tu te dis : ça ne m'arrivera jamais. »), puis le retournement (« Sauf que… »).
4. **Un seul chiffre fort par séquence.** Les autres partent en description ou à l'écran sans être lus.
5. **Relances émotionnelles** courtes : « Le pire ? », « Et là… », « Sauf que… », « Tu vas être surpris. », « Attends. »
6. **Rien d'inventé** : une phrase d'émotion ne crée jamais un fait (« et ils ne le savaient pas » est interdit sans source) ;
   préférer une hypothèse qui vise le spectateur (« Et parmi eux, il y a peut-être toi. »).
7. Nombres et sigles écrits comme ils se disent (« cinq cent quatre-vingt-onze », « la C R E »).

## 3. Les pauses (écrites, jamais laissées au hasard)
| Moment | Pause après |
|---|---|
| Entre deux phrases d'un même souffle | 0,3 – 0,4 s |
| Après une question au spectateur | 0,5 – 0,6 s |
| Avant un chiffre choc (« Et là… ») | 0,9 – 1,0 s, **musique coupée** |
| Après un chiffre choc | 0,8 s (laisser l'image parler) |
| Fin de séquence / changement d'émotion | 1,0 – 1,2 s (la musique change ici) |

## 4. Musique et bruitages
- Une ambiance par émotion (`scripts/musique_libre.py`, Kevin MacLeod CC BY 4.0, crédit en description) : `tension`/`peur` (mystère,
  danger), `enquete`/`suspense`, `colere` (injustice), `emerveillement`/`revelation` (comment c'est fait, promesse), `humour`, `espoir` (fin).
- La musique **change avec l'émotion**, jamais au milieu d'une phrase ; fondu d'entrée 0,4 s, de sortie 0,5 s.
- **Silence avant le choc** : la musique s'arrête net (0,08 s) à la fin de « Et là… », le chiffre tombe avec un `impact`, la musique
  repart sur l'émotion suivante.
- `riser` qui se termine pile au début d'une promesse ou d'une révélation.
- Musique baissée sous la voix (≈ 30 %), plus présente dans les pauses (≈ 85 %) : c'est elle qui porte l'émotion entre les mots.

## 5. Format de la partition (repris de `tests/maquette-a/maquette.json`)
```json
{"musiques": {"tension": ["Lightless Dawn"], "enquete": ["Investigations"], "revelation": ["Ascending the Vale"]},
 "segments": [
  {"texte": "Et là...", "musique": "tension", "pause_apres": 1.0, "coupe_musique_apres": true},
  {"texte": "Quatre mille euros.", "musique": null, "son": "impact", "pause_apres": 0.8, "emotion": "choc"}]}
```
`tests/maquette-a/fabriquer.py` fabrique l'audio (voix clonée + pauses + musique par émotion + baisse automatique + bruitages, -16 LUFS) ;
workflow « Maquette sonore ». **À faire avant la prochaine vidéo longue** : brancher ce moteur dans `scripts/voix.py`
(`"voix": {"moteur": "qwen"}`) et lire `pause_apres`, `coupe_musique_apres`, `son` dans `montage.json` (mêmes noms de champs).

## 6. Contrôle avant d'envoyer
Écouter la partition en lisant le texte : chaque séquence a une émotion nommée ; au moins une pause ≥ 0,9 s avant chaque chiffre choc ;
la musique change au moins 3 fois par minute de vidéo longue… mais jamais pendant une phrase ; aucun fait ajouté par l'écriture
(comparer au fact-check) ; WAV envoyé à Omar pour les tests d'écoute.
