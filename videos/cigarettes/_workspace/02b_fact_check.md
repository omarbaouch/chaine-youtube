# Fact-check : Le vrai prix du paquet de cigarettes (22/12/2026)

## Bilan général
- **Prêt pour la production** : VERT, prêt (les corrections ORANGE sont déjà appliquées dans `plans.json` et `02_scriptwriter_script.md`).
- **Résumé** : tous les chiffres tiennent. Ils ont été recalculés ou relus sur la source en ligne (fiche des Douanes, Santé publique France, vie-publique, PDF de C. Hill, La Gazette France). Aucun ROUGE. Il y avait 4 ORANGE (formulations ou sources trop précises) : tous sont corrigés.
- **Exactitude** : 40 affirmations contrôlées, 40 justes sur le fond (100 %). 4 avaient une formulation ou une source à ajuster.
- Loi Évin : aucune marque dans la voix, à l'écran ni dans les mots-clés de recherche (grep fait sur Marlboro, Camel, Gauloises, Winston, Philip, Lucky, Chesterfield). Pas de fumeur ni de fumée à l'image. Aucun achat à l'étranger présenté comme une astuce.
- Barème 2027 : partout, le texte dit « pas encore publié » et « règles de deux mille vingt-six ». Aucune source officielle 2027 n'a été trouvée le 22/12. La hausse du 01/01 est toujours dite « selon la presse ».
- Les nombres écrits pour la voix correspondent tous aux valeurs affichées à l'écran.

## Points signalés par le scénariste
| Point | Vérification | Verdict |
|---|---|---|
| (a) « TVA sur la taxe » | Douanes, fiche du 05/01/2026 : la TVA est « en dedans », assise sur le prix de vente au détail (16,6667 %). Ce prix contient déjà l'accise. | VERT |
| (b) 11,40 € de jechange | 11,14 + 1,94 % × 13,50 (0,262) = 11,40 €. Nuance : la cotisation retraite (0,16 %) va à la caisse des buralistes, pas à l'État. L'écart est négligeable. | VERT |
| (c) Les 50 centimes | TVA 50/6 = 8,33 c. Accise 55 % = 27,5 c (la part fixe ne change pas). État = 35,8 c, arrondi à 36. Buraliste 10,29 % = 5,15 c, arrondi à 5 ; net 8,35 % = 4,2 c, arrondi à 4. Fabricant 50 − 35,83 − 5,15 = 9,02 c, arrondi à 9. « Presque deux fois plus » : 9 / 5 = 1,8. Contrôle à 14 € : 9,166 + 2,333 + 1,441 + 1,06 = 14,00 €. | VERT |
| (d) Béatrice Fréchou | L'article existe : La Gazette France, 07/09/2026 à 22 h 16. Elle a ouvert cette année un tabac-salon de thé à Daumazan (Ariège), une zone où la concurrence d'Andorre est forte. Citation exacte : « La clé (pour les buralistes), c'est la diversification. » Le même article donne « 22.500 buralistes » selon la Confédération. | VERT |
| (e) 3,20 € en 2000 | PDF de Hill : marque la plus vendue, paquet rigide de 20, prix homologués au JO. | VERT |
| (e) 12,74 Md€ en 2025 | Hill, tableau 6 : France continentale, 14,35 Md€ en 2020. Hill ne cite pas de source pour ce tableau : « d'après les Douanes » n'est pas étayé. | ORANGE (source corrigée) |
| (e) Plus de 68 000 morts en 2023 | Santé publique France, 15/10/2025 : « plus de 68 000 décès prématurés en 2023, soit 11 % de la mortalité totale ». | VERT |
| (e) 156 Md€ | vie-publique.fr (OFDT) : coût social du tabac en 2019, à comparer à 13 Md€ de taxes. | VERT |
| (e) 18 % | Santé publique France : 18,2 % des 18-75 ans fument chaque jour en 2024, contre 25 % en 2021, et 4 millions de fumeurs quotidiens en moins depuis 2014. | VERT |
| (e) 22 800 buralistes | Hill : 32 850 en 2002 et 22 800 en 2025. Hill ne cite pas de source pour ce chiffre. | ORANGE (source corrigée) |

## Tableau par plan
| Plan | Affirmation | Verdict | Correction |
|---|---|---|---|
| p001-p002, p004 | 0,97 € au fabricant, 1,39 € au buraliste (sur 13,50 €) | VERT | Le 1,39 € est brut, et c'est précisé dès p020-p026. Rien à changer. |
| p006 | « Où partent les 12,53 € ? » (13,50 − 0,97) | VERT | — |
| p007 | Exemple officiel des Douanes à 13,50 € | VERT | — |
| p012-p013 | 11,14 €, soit 82,5 %, « plus de huit euros sur dix » | VERT | — |
| p014-p016 | 1,47 € de part fixe, 55 %, TVA = 1/6 du prix | VERT | — |
| p017 | La TVA se paie aussi sur la taxe | VERT | — |
| p018 | 8,89 € d'accise et 2,25 € de TVA | VERT | — |
| p019-p020 | 11,40 € = 11,14 € + 0,26 € reversés | VERT | — |
| p024-p026 | 10,29 %, licence 1,78 %, net 1,13 € | VERT | — |
| p028 | Net du buraliste après frais : non publié | VERT | — |
| p031, p034 | 32 850 puis environ 22 800, « un sur trois a disparu » (−30,6 %), en 23 ans | ORANGE | Source remplacée par « C. Hill (Gustave-Roussy), 2026 » : Hill ne s'appuie pas sur les Douanes pour ce chiffre |
| p035 | Remise passée de 8 % à 10,29 % | ORANGE | Source remplacée par « C. Hill (Gustave-Roussy), 2026 · Douanes » |
| p037 | La profession compte 22 500 buralistes | VERT | — |
| p038-p040 | Béatrice, la diversification, La Gazette France en septembre | VERT | Citation conforme, dite en discours indirect |
| p046 | Feuille, usine, camion et bénéfice tiennent dans moins d'un euro | VERT | — |
| p047 | « à peine sept pour cent » : 0,97 / 13,50 = 7,2 %, donc un peu plus de 7 % | ORANGE | Remplacé par « environ sept pour cent » ; écran « Fabricant : ≈ 7 % du prix » |
| p048 | Coût de fabrication non trouvé | VERT | — |
| p050-p051 | 23,3 milliards de cigarettes, plus d'un milliard de paquets (1,165) | VERT | Chiffres Logista publiés par les Douanes : « d'après les Douanes » est acceptable |
| p052-p054 | 11,50 € donne 0,61 € au fabricant ; +2 € de prix = +0,36 € pour lui | VERT | — |
| p060 | Presque 13 Md, 12,74 Md en 2025 | ORANGE | Source remplacée par « C. Hill (Gustave-Roussy), 2026 » |
| p061 | La TVA s'ajoute à ces recettes | VERT | 12,74 Md€ = droit de consommation seul |
| p064-p066 | 156 Md€ (2019), plus de dix fois les taxes (156 / 13 = 12), coût social différent du coût pour l'État | VERT | Note : le nom complet est « Observatoire français des drogues et des tendances addictives ». Le nom court est toléré. |
| p068 | Plus de 68 000 morts en 2023, 11 % des décès | VERT | — |
| p069-p071 | −4 millions en 10 ans ; 18 % en 2024 contre 25 % en 2021 | VERT | La voix dit « des adultes », l'écran précise « 18-75 ans » : c'est suffisant |
| p076 | 3,20 € en 2000, « à peine le quart » (23,7 %) | VERT | — |
| p077-p078 | 14 € au 01/01 (selon la presse), ×4,4 (14 / 3,20 = 4,375), en 27 ans | VERT | — |
| p079 | Cinq autres dates de changement de prix en 2027 | VERT | — |
| p081-p082 | 14,35 Md en 2020, puis 1,6 Md de moins | ORANGE | Source remplacée par « C. Hill (Gustave-Roussy), 2026 » |
| p083 | −8 % de tabac vendu (29,1 → 26,8 milliers de tonnes, soit −7,9 %) | VERT | — |
| p085-p086 | 17,7 % du tabac hors fiscalité française (2023), 4,3 Md€ de manque | VERT | — |
| p088 | Les fabricants proposent les prix, les Douanes les homologuent | VERT | — |
| p089-p092 | 286 références sur 441, +0,28 € en moyenne, arrêté du 25/11 au JO du 04/12, jusqu'à +1,40 € | VERT | Presse, dit « selon la presse » |
| p094, p104 | +182,50 € par an, 5 110 € par an | VERT | — |
| p096-p097 | Barème 2027 pas encore publié, calcul avec les règles 2026 | VERT | — |
| p098 | « Seule réserve : si la taxe fixe monte » : le taux, la remise ou le minimum de perception pourraient aussi changer | ORANGE | Remplacé par « Une réserve : … » |
| p099-p102 | 8 c + 27,5 c, total 36 c ; buraliste 5 c (4 c net) ; fabricant 9 c | VERT | — |
| p103 | « elle en garde quatre » : c'est un montant net de licence mais avant ses frais (loyer, salaires) | ORANGE | Remplacé par « elle en garde quatre, avant ses frais » ; écran « Béatrice : 4 c (avant frais) » |
| p105 | Tabac info service : 39 89 | VERT | — |

Le bilan compte 4 ORANGE par sujet : les sources des chiffres de Hill (p031, p034, p035, p060, p081, p082), p047, p098 et p103. Les quatre sont corrigés.

## Points d'attention (pour information)
1. Béatrice : son tabac est en zone frontalière avec Andorre. Ne pas en faire un sujet (achats à l'étranger, loi Évin), le script ne le fait pas.
2. Ne jamais afficher de photo d'elle. Le texte respecte cette règle.
3. La liste officielle des prix des Douanes au 01/01/2027 n'a pas été lue. Les chiffres 286 / 441, 0,28 € et 14 € restent « selon la presse ».

## Tableau de cohérence
| Point | État |
|---|---|
| Exactitude des faits | PASS |
| Fiabilité des sources | PASS (après correction des mentions de source) |
| Équilibre | PASS |
| Recherche et narration | PASS |
| Juridique (loi Évin, vie privée) | PASS |

Sources consultées le 22/12/2026 : douane.gouv.fr (fiche du 05/01/2026), santepubliquefrance.fr (15/10/2025), vie-publique.fr (28/08/2023), gustaveroussy.fr (PDF de Hill 2026), lagazettefrance.fr (07/09/2026).
