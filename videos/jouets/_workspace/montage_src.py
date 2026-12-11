#!/usr/bin/env python3
"""Fabrique episodes/jouets/montage.json à partir du script (plans.json) + couches écrites ici + rushes choisis (choix_rushes.json).
    python3 videos/jouets/_workspace/montage_src.py
"""
import json, os, re
ICI = os.path.dirname(os.path.abspath(__file__))
plans = json.load(open(os.path.join(ICI, "plans.json"), encoding="utf-8"))
choix_f = os.path.join(ICI, "choix_rushes.json")
choix = json.load(open(choix_f, encoding="utf-8")) if os.path.exists(choix_f) else {}


def est(texte, mot):
    """Seconde estimée où tombe `mot` dans le plan (voix n°2 ≈ 14 caractères/s)."""
    i = texte.lower().find(mot.lower())
    return round(max(0.2, (i if i >= 0 else 0) / 14.0), 1)


DEVINE = lambda q, c, bonne=None: {"type": "devine", "question": q, "choix": c, "secondes": 0, **({"bonne": bonne} if bonne is not None else {})}
TIC = [{"nom": "tick", "a": 0.2, "volume": 0.3}]
SRC = lambda t: {"type": "source", "texte": t}
MOTS = lambda t, a=0.2, pos="centre", heros=None: {"type": "mots", "texte": t, "position": pos, "a": a, **({"heros": heros} if heros else {})}
BARRE = lambda parts, src="estimation Le Vrai Prix, ordres de grandeur, d'après BBC (14/10/2026) et rapports d'ONG": {
    "type": "decomposition", "titre": "Ton jouet à 30 €", "total": 30, "unite": " €", "decimales": 0, "parts": parts, "source": src}

X = {
 "p001": {"punch": {"a": 1.8, "texte": "30 €"}, "zoom": "avant"},
 "p002": {"couches": [MOTS("?", 1.6)]},
 "p003": {"couches": [MOTS("A · 10 €   B · 5 €   C · 0,50 €", 0.1, "centre", "B · 5 €" if False else None)], "respiration": 3.2,
          "sons": [{"nom": "tick", "a": 3.0, "volume": 0.5}, {"nom": "tick", "a": 4.0, "volume": 0.5}, {"nom": "tick", "a": 5.0, "volume": 0.5}]},
 "p004": {"couches": [{"type": "etiquette", "texte": "3 €", "a": 0.3}]},
 "p007": {"punch": {"a": 0.6, "texte": "LE PLUS CHER ?"}},
 "p008": {"surtitre": "Heyuan, Chine · été 2018"},
 "p011": {"couches": [{"type": "etiquette", "texte": "Une usine de poupées", "a": 0.3}]},
 "p013": {"surtitre": "Enquêtrice · Solidar Suisse et China Labor Watch"},
 "p016": {"schema": {"type": "chiffre", "valeur": 0, "prefixe": "? ", "suffixe": "", "legende": "par poupée", "revele_a": 99},
          "etiquette_schema": "Ce qu'elle touchait", "pause_apres": 1.1},
 "p017": {"zoom": "avant"},
 "p019": {"schema": DEVINE("Sur 10 jouets importés en Europe, combien de Chine ?", ["5", "8", "9"]), "sons": TIC},
 "p020": {"punch": {"a": 0.9, "texte": "8 SUR 10"}, "couches": [SRC("Eurostat, 2024 · part en valeur des jouets importés dans l'UE")]},
 "p021": {"legendes": ["Peluches", "Poupées", "Petites voitures"]},
 "p023": {"schema": {"type": "liste", "titre": "Déjà en 2011", "elements": [{"texte": "Jouets fabriqués en Chine", "valeur": "la majorité", "heros": True}]},
          "etiquette_schema": "Une ONG suisse", "cote": "droite", "couches": [SRC("Solidar Suisse, 2011")]},
 "p024": {"surtitre": "Fabriquée au Danemark ?"},
 "p025": {"schema": {"type": "liste", "titre": "Les 6 usines Lego", "elements": [{"texte": "Danemark"}, {"texte": "Hongrie"}, {"texte": "Tchéquie"},
          {"texte": "Mexique"}, {"texte": "Chine", "heros": True}, {"texte": "Vietnam"}], "source": "Groupe Lego"}, "etiquette_schema": "Où naissent les briques"},
 "p026": {"surtitre": "Vietnam · avril 2025", "couches": [SRC("Groupe Lego, 2025")]},
 "p027": {"pause_apres": 1.1},
 "p029": {"couches": [{"type": "etiquette", "texte": "ABS", "a": 0.8}]},
 "p030": {"punch": {"a": 2.4, "texte": "230 °C"}, "couches": [SRC("Groupe Lego")]},
 "p031": {"schema": {"type": "processus", "titre": "Schéma : le moulage par injection", "etapes": ["Granulés", "Fonte", "Moule", "Éjection"], "actif": 2},
          "etiquette_schema": "Le moulage par injection"},
 "p032": {"couches": [{"type": "flash", "a": 0.8}], "sons": [{"nom": "impact", "a": 0.8, "volume": 0.35}]},
 "p033": {"couches": [MOTS("≈ 10 secondes", 0.6, "haut")]},
 "p036": {"zoom": "avant"},
 "p037": {"schema": DEVINE("La précision du moule ?", ["0,4 mm", "0,04 mm", "0,004 mm"]), "sons": TIC},
 "p038": {"schema": {"type": "chiffre", "valeur": 0.004, "decimales": 3, "suffixe": " mm", "legende": "précision des moules", "comparaison": "Moins que l'épaisseur d'un cheveu",
          "revele_a": 0.3, "source": "Groupe Lego, 2019"}, "etiquette_schema": "Réponse : C"},
 "p039": {"surtitre": "1963"},
 "p040": {"duree_min": 2.2},
 "p042": {"schema": {"type": "processus", "titre": "Une peluche", "etapes": ["Découpe", "Couture", "Retournement", "Rembourrage", "Yeux et nez"], "actif": 0},
          "etiquette_schema": "Comment on fait une peluche"},
 "p043": {"punch": {"a": 2.6, "texte": "COMME UNE CHAUSSETTE"}},
 "p044": {"couches": [{"type": "etiquette", "numero": "04", "texte": "Rembourrage", "a": 0.3}]},
 "p045": {"couches": [MOTS("nœud derrière la tête", 1.6, "bas")]},
 "p046": {"couches": [SRC("méthode de fabrication d'un fabricant de peluches (Steiff)")]},
 "p047": {"pause_apres": 1.1},
 "p049": {"surtitre": "15 à 25 € en boutique"},
 "p050": {"schema": {"type": "liste", "titre": "L'enquête", "elements": [{"texte": "China Labor Watch", "valeur": "17/01/2026", "heros": True},
          {"texte": "Usine du sud de la Chine", "valeur": "ouverte en 2024"}, {"texte": "Ouvriers", "valeur": "+ de 4 500"}]}, "etiquette_schema": "Le rapport"},
 "p051": {"couches": [SRC("China Labor Watch, janvier 2026")]},
 "p052": {"zoom": "avant"},
 "p053": {"schema": DEVINE("Jouets sortis de l'usine, chaque jour ?", ["18 000", "182 000", "1 800 000"]), "sons": TIC},
 "p054": {"punch": {"a": 0.8, "texte": "182 000 / JOUR"}, "couches": [SRC("estimation de China Labor Watch, janvier 2026")]},
 "p055": {"schema": {"type": "processus", "titre": "Une journée", "etapes": ["7 h 50", "Réunion", "Midi", "Soir"], "actif": 0, "source": "China Labor Watch, 2026"},
          "etiquette_schema": "L'embauche"},
 "p056": {"couches": [MOTS("NON PAYÉE", 1.2, "haut", "NON PAYÉE")]},
 "p057": {"couches": [MOTS("jusqu'à 20 h 30", 2.4, "haut")]},
 "p058": {"couches": [MOTS("6 jours sur 7", 0.3, "haut")]},
 "p059": {"surtitre": "16 ans", "couches": [SRC("China Labor Watch, janvier 2026")]},
 "p061": {"schema": {"type": "chiffre", "valeur": 5, "suffixe": " min", "legende": "pour signer un contrat", "comparaison": "avec des cases en blanc", "revele_a": 1.2,
          "source": "China Labor Watch, 2026"}, "etiquette_schema": "Les contrats"},
 "p063": {"schema": {"type": "liste", "titre": "Ce qu'elle raconte", "elements": [{"texte": "« On m'a grondée juste parce que je suis allée deux fois aux toilettes le matin. »", "heros": True},
          {"texte": "Ouvrière anonyme · China Labor Watch, janvier 2026"}]}, "etiquette_schema": "Citation"},
 "p065": {"punch": {"a": 1.6, "texte": "SANS LA PAYER"}},
 "p066": {"schema": {"type": "liste", "titre": "La réponse de la marque", "elements": [{"texte": "« Nous prenons très au sérieux le bien-être des ouvriers »"},
          {"texte": "Pop Mart dit enquêter", "heros": True}]}, "etiquette_schema": "Pop Mart"},
 "p067": {"surtitre": "2025"},
 "p068": {"pause_apres": 1.1},
 "p070": {"surtitre": "Poupée Ariel · 34,99 € · 2018"},
 "p071": {"schema": {"type": "liste", "titre": "Le label de l'usine", "elements": [{"texte": "« Certifiée éthique »", "heros": True}, {"texte": "programme ICTI"}],
          "source": "Solidar Suisse / China Labor Watch, 2018"}, "etiquette_schema": "Sur le papier"},
 "p072": {"couches": [MOTS("2 000 ouvriers · 8 sur 10 sont des femmes", 0.3, "haut")]},
 "p073": {"couches": [{"type": "etiquette", "texte": "36 femmes sur sa ligne", "a": 0.4}]},
 "p074": {"surtitre": "jusqu'à 2 400 poupées / jour"},
 "p076": {"schema": {"type": "chiffre", "valeur": 36, "suffixe": " h", "legende": "heures sup autorisées par mois", "revele_a": 1.6, "source": "droit du travail chinois"},
          "etiquette_schema": "La loi"},
 "p077": {"schema": DEVINE("Heures sup par mois, sur cette ligne ?", ["50 h", "100 h", "175 h"]), "sons": TIC},
 "p078": {"punch": {"a": 0.7, "texte": "175 h"}, "couches": [SRC("Solidar Suisse / China Labor Watch, 2018")]},
 "p079": {"schema": {"type": "comparaison", "titre": "Heures sup par mois", "unite": " h", "decimales": 0, "heros": "b",
          "a": {"label": "Limite légale", "valeur": 36}, "b": {"label": "Sur sa ligne", "valeur": 175}, "source": "Solidar Suisse / China Labor Watch, 2018"},
          "etiquette_schema": "Légal ?"},
 "p080": {"pause_apres": 0.8},
 "p082": {"schema": {"type": "liste", "titre": "Après le rapport", "elements": [{"texte": "Le label ouvre une enquête", "heros": True}], "source": "The Guardian, 06/12/2018"},
          "etiquette_schema": "La suite"},
 "p083": {"couches": [SRC("The Guardian, 06/12/2018")]},
 "p084": {"couches": [{"type": "etiquette", "texte": "? € par poupée", "a": 0.4}]},
 "p085": {"pause_apres": 1.1},
 "p087": {"schema": {"type": "chiffre", "valeur": 332, "suffixe": " jouets", "legende": "prélevés sur des plateformes", "revele_a": 1.8, "source": "DGCCRF, bilan publié en novembre 2026"},
          "etiquette_schema": "Le contrôle"},
 "p089": {"couches": [MOTS("contrôles ciblés", 1.2, "haut")]},
 "p090": {"schema": DEVINE("Combien étaient dangereux ?", ["1 sur 10", "2 sur 10", "4 sur 10"]), "sons": TIC},
 "p091": {"punch": {"a": 0.5, "texte": "4 SUR 10"}, "couches": [SRC("DGCCRF, bilan 2025 publié en novembre 2026 · 332 jouets ciblés")]},
 "p092": {"schema": {"type": "liste", "titre": "Alertes Safety Gate", "elements": [{"texte": "2025", "valeur": "record", "heros": True},
          {"texte": "Jouets et cosmétiques", "valeur": "+ de la moitié"}], "source": "Commission européenne, Safety Gate"}, "etiquette_schema": "En Europe"},
 "p093": {"couches": [SRC("NVWA (Pays-Bas), 17/11/2026")]},
 "p094": {"couches": [MOTS("AIMANTS", 0.4, "haut", "AIMANTS")]},
 "p095": {"surtitre": "Nouvelle-Zélande · 2025", "couches": [SRC("AFP, 24/10/2025")]},
 "p097": {"couches": [MOTS("Centre antipoison · urgence : 15", 0.5, "haut"), SRC("Santé publique France")]},
 "p098": {"schema": {"type": "liste", "titre": "Commission européenne", "elements": [{"texte": "Temu sanctionné", "valeur": "28/05/2026", "heros": True},
          {"texte": "En cause, notamment", "valeur": "jouets pour bébés"}]}, "etiquette_schema": "La sanction"},
 "p100": {"couches": [MOTS("« Tournez-vous vers les commerces physiques »", 2.8, "haut"), SRC("Serge Papin, ministre du Commerce · Clubic, 27/11/2026")]},
 "p102": {"pause_apres": 1.1},
 "p104": {"surtitre": "depuis le 1er juillet 2026", "couches": [SRC("Conseil de l'UE · douane.gouv.fr")]},
 "p105": {"schema": {"type": "liste", "titre": "Par type d'article", "elements": [{"texte": "Droit de douane", "valeur": "3 €"}, {"texte": "Frais (depuis le 1er novembre)", "valeur": "2 €", "heros": True}],
          "source": "douane.gouv.fr"}, "etiquette_schema": "La nouvelle taxe"},
 "p106": {"schema": {"type": "comparaison", "titre": "Ton jouet à 3 €", "unite": " €", "decimales": 0, "heros": "b",
          "a": {"label": "Le jouet", "valeur": 3}, "b": {"label": "Taxes et frais", "valeur": 5}, "source": "douane.gouv.fr"}, "etiquette_schema": "Plus cher que lui"},
 "p107": {"punch": {"a": 0.5, "texte": "5 € > 3 €"}, "zoom": "avant"},
 "p108": {"couches": [SRC("douane.gouv.fr")]},
 "p110": {"couches": [SRC("douane.gouv.fr · 826 millions d'articles en 2025")]},
 "p111": {"schema": {"type": "liste", "titre": "Le même jouet", "elements": [{"texte": "En conteneur"}, {"texte": "Chez un grossiste"}, {"texte": "Droit de douane", "valeur": "?", "heros": True}]},
          "etiquette_schema": "Par bateau"},
 "p112": {"schema": DEVINE("Droit de douane, en conteneur ?", ["0 %", "5 %", "12 %"]), "sons": TIC},
 "p113": {"punch": {"a": 0.4, "texte": "0 %"}, "couches": [SRC("Tarif douanier de l'UE (TARIC 9503 00 99)")]},
 "p114": {"couches": [MOTS("Seul : 5 €   ·   En conteneur : 0 €", 0.3, "haut", "5 €")]},
 "p117": {"pause_apres": 1.1, "sons": [{"nom": "riser", "a": 0.2, "volume": 0.35}]},
 "p119": {"schema": BARRE([{"label": "?", "valeur": 30}]), "etiquette_schema": "Estimation · ordres de grandeur"},
 "p120": {"schema": {"type": "liste", "titre": "D'où viennent ces chiffres", "elements": [{"texte": "Reportage de la BBC", "valeur": "14/10/2026"},
          {"texte": "China Labor Watch", "valeur": "2018 · 2026"}, {"texte": "Solidar Suisse", "valeur": "2018"}]}, "etiquette_schema": "Les sources"},
 "p121": {"schema": BARRE([{"label": "TVA", "valeur": 5, "heros": True}, {"label": "?", "valeur": 25}]), "etiquette_schema": "Où partent tes 30 €"},
 "p122": {"schema": BARRE([{"label": "TVA", "valeur": 5}, {"label": "Magasin ≈", "valeur": 9, "heros": True}, {"label": "?", "valeur": 16}]),
          "etiquette_schema": "Où partent tes 30 €"},
 "p123": {"schema": BARRE([{"label": "TVA", "valeur": 5}, {"label": "Magasin ≈", "valeur": 9}, {"label": "Marque ≈", "valeur": 9, "heros": True}, {"label": "?", "valeur": 7}]),
          "etiquette_schema": "Où partent tes 30 €"},
 "p124": {"couches": [MOTS("Transport ≈ 3 €", 1.4, "haut", "≈ 3 €")]},
 "p125": {"schema": DEVINE("La part de l'usine ?", ["10 €", "5 €", "0,50 €"]), "sons": [{"nom": "riser", "a": 0.4, "volume": 0.35}]},
 "p126": {"pause_apres": 1.0},
 "p127": {"schema": DEVINE("La part de l'usine ?", ["10 €", "5 €", "0,50 €"], 1), "sons": [{"nom": "impact", "a": 0.1, "volume": 0.5}], "pause_apres": 0.8},
 "p128": {"schema": {"type": "processus", "titre": "Les 5 € de l'usine", "etapes": ["Matière", "Énergie", "Machines", "Bénéfice", "Mains ?"], "actif": 4},
          "etiquette_schema": "Dans la case usine"},
 "p130": {"pause_apres": 0.9},
 "p131": {"schema": {"type": "chiffre", "valeur": 0.6, "decimales": 2, "prefixe": "≈ ", "suffixe": " €", "legende": "pour toute la main-d'œuvre", "revele_a": 0.2,
          "comparaison": "estimation · Ariel 2018, Labubu 2026", "source": "Solidar Suisse / China Labor Watch"}, "etiquette_schema": "Les mains",
          "sons": [{"nom": "impact", "a": 0.2, "volume": 0.45}]},
 "p133": {"pause_apres": 1.0},
 "p134": {"schema": {"type": "chiffre", "valeur": 1, "suffixe": " centime", "legende": "pour une ouvrière, par poupée", "comparaison": "sur une poupée vendue 34,99 €", "revele_a": 0.1,
          "source": "Solidar Suisse / China Labor Watch, 2018 · The Guardian, 06/12/2018"}, "etiquette_schema": "Ce qu'elle touchait",
          "sons": [{"nom": "impact", "a": 0.1, "volume": 0.55}], "pause_apres": 0.8},
 "p135": {"pause_apres": 1.1},
 "p136": {"couches": [{"type": "etiquette", "numero": "01", "texte": "Le CE et l'âge", "a": 0.3}]},
 "p137": {"schema": {"type": "liste", "titre": "Avant d'offrir", "elements": [{"texte": "Le CE et l'âge sur la boîte"}, {"texte": "Son nom sur Rappel Conso", "heros": True},
          {"texte": "Un vendeur européen"}], "source": "DGCCRF · rappel.conso.gouv.fr"}, "etiquette_schema": "3 réflexes"},
 "p138": {"zoom": "avant"},
}
# ---- Révision du 11/12/2026 (nouvelle stratégie : chiffre choc à 0 s, zéro temps mort) ----
for _k in list(X):
    X[_k].pop("pause_apres", None); X[_k].pop("respiration", None)
    if X[_k].get("sons") == TIC: X[_k].pop("sons")
X["p001"] = {"couches": [MOTS("1 CENTIME", 0.0, "centre", "1 CENTIME"), {"type": "etiquette", "texte": "Poupée vendue 35 €", "a": 0.6}],
             "sons": [{"nom": "impact", "a": 0.03, "volume": 0.45}], "zoom": "avant"}
X["p001b"] = {"couches": [{"type": "etiquette", "texte": "Une ouvrière · par poupée", "a": 0.4}]}
X["p002"] = {"couches": [{"type": "etiquette", "texte": "30 €", "a": 0.4}, MOTS("QUI GARDE LE RESTE ?", 1.8, "bas", "LE RESTE")]}
X["p003"] = {"couches": [MOTS("A · 10 €   B · 5 €   C · 0,50 €", 0.3, "centre")]}
X["p006"] = {"punch": {"a": 0.8, "texte": "LE PLUS CHER ?"}}
X["p008"] = {"surtitre": "Heyuan, Chine"}
X["p009"] = {"surtitre": "Été 2018"}
X["p015"] = {"couches": [{"type": "etiquette", "texte": "1 centime par poupée", "a": 0.3}]}
X["p016"] = {"schema": {"type": "chiffre", "valeur": 30, "suffixe": " €", "legende": "qui garde le reste ?", "revele_a": 0.1}, "etiquette_schema": "La question"}
X["p047"] = {**X.get("p047", {}), "punch": {"a": 2.4, "texte": "4 500"}}
X["p084"] = {"couches": [{"type": "etiquette", "texte": "1 centime · et le reste ?", "a": 0.3}]}
X["p117"] = {"sons": [{"nom": "riser", "a": 0.2, "volume": 0.35}]}
X["p126"] = {"pause_apres": 0.4}
_P = lambda *v: [dict(zip(("label", "valeur", "heros"), x)) for x in v]
X["p119"]["schema"] = BARRE([{"label": "?", "valeur": 30}]); X["p119"]["schema"]["decimales"] = 2
X["p121"]["schema"] = {**BARRE([{"label": "TVA", "valeur": 5, "heros": True}, {"label": "?", "valeur": 25}]), "decimales": 2}
X["p122"]["schema"] = {**BARRE([{"label": "TVA", "valeur": 5}, {"label": "Magasin", "valeur": 8.65, "heros": True}, {"label": "?", "valeur": 16.35}]), "decimales": 2}
X["p123"]["schema"] = {**BARRE([{"label": "TVA", "valeur": 5}, {"label": "Magasin", "valeur": 8.65}, {"label": "Marque", "valeur": 8.65, "heros": True}, {"label": "?", "valeur": 7.7}]), "decimales": 2}
X["p124"] = {"couches": [MOTS("Transport ≈ 2,70 €", 1.4, "haut", "≈ 2,70 €")]}
X["p134"].pop("pause_apres", None)
# Captures de sources (release captures-jouets-4), vérifiées à l'œil le 11/12
FICHIERS = {"p050": "medias/cap05_clw_rapport_p1.png", "p066": "medias/cap04_clw_labubu.png", "p070": "medias/cap08b_ariel_titre.png",
            "p087": "medias/cap09_clubic_dgccrf.png", "p100": "medias/cap15_clubic_papin.png", "p104": "medias/cap12_douane_petits_colis.png",
            "p137": "medias/cap14_rappelconso.png", "p129": "medias/cap07b_usine_jouets_2018.png", "p082": "medias/cap07_solidar_fairtoys_2018.png"}
for _k, _f in FICHIERS.items():
    choix.setdefault(_k, {}); choix[_k].pop("media_ref", None); choix[_k]["fichier"] = _f
SCHEMA_SEUL = {"p025", "p120", "p034", "p035", "p039", "p043", "p052", "p054", "p056", "p091", "p136"}  # pas d'image libre exacte : schéma étiqueté seul (règle 2, dernier recours)
# Cartes de chapitre : la carte (sans voix) PUIS un plan qui porte la voix du plan de script
CARTES_SURTITRES = {"p018": ("01", "Jouets fabriqués en Chine"), "p028": ("02", "Comment on fabrique une brique Lego"),
          "p048": ("03", "Labubu : qui fabrique les peluches ?"), "p069": ("04", "Poupée : combien gagne l'ouvrière ?"),
          "p086": ("05", "Jouets Temu, Shein : dangereux ?"), "p103": ("06", "Taxe de 3 € sur les colis"),
          "p118": ("07", "Pourquoi les jouets sont si chers ?")}
CARTES = {}
AMB = {"enquete": "suspense"}

scenes = []
for p in plans:
    sid, fmt = p["id"], p["format"]
    c = choix.get(sid, {})
    amb = AMB.get(p["ambiance"], p["ambiance"])
    texte = "" if p["texte"].startswith("(") else p["texte"]
    if sid in CARTES:
        num, titre = CARTES[sid]
        sc = {"id": sid + "t", "format": "titre", "type": "titre", "numero": num, "titre": titre, "texte": "", "duree_min": 2.6,
              "transition": "fondu", "ambiance": amb}
        if c.get("carte"): sc["media_ref"] = c["carte"]
        scenes.append(sc)
        fmt = "rush"
    if sid in CARTES_SURTITRES and fmt == "titre":
        fmt = "rush"
    if sid in SCHEMA_SEUL:
        fmt = "schema"
    if sid == "p140":
        sc = {"id": sid, "format": "titre", "type": "titre", "numero": "→", "titre": "Mardi prochain : le vrai prix du repas de Noël", "texte": texte,
              "duree_min": 3.0, "ambiance": amb}
        if c.get("media_ref"): sc["media_ref"] = c["media_ref"]
        scenes.append(sc); continue
    sc = {"id": sid, "format": fmt, "texte": texte, "ambiance": amb}
    sc.update({k: v for k, v in X.get(sid, {}).items() if k != "legendes"})
    if sid in CARTES_SURTITRES:
        num, titre = CARTES_SURTITRES[sid]
        sc["surtitre"] = f"{num} · {titre}"
        sc["transition"] = "fondu"
    if fmt == "mosaique":
        meds = c.get("medias") or []
        leg = X.get(sid, {}).get("legendes", [])
        sc["medias"] = [dict(m, **({"legende": leg[i]} if i < len(leg) else {})) for i, m in enumerate(meds)]
    elif fmt == "ecran_partage":
        sc.setdefault("cote", "gauche")
        if c.get("media_ref"): sc["media_ref"] = c["media_ref"]
        if c.get("fichier"): sc["fichier"] = c["fichier"]
        if "schema" not in sc:  # écran partagé sans schéma défini : la phrase clé en liste
            sc["schema"] = {"type": "liste", "titre": "", "elements": [{"texte": texte, "heros": True}]}
    else:
        if c.get("media_ref"): sc["media_ref"] = c["media_ref"]
        if c.get("fichier"): sc["fichier"] = c["fichier"]
        if c.get("debut_media") is not None: sc["debut_media"] = c["debut_media"]
    if "schema" in sc and fmt == "rush":
        sc["format"] = "schema"
    if fmt == "schema" and "schema" not in sc:
        sc["schema"] = {"type": "liste", "titre": "", "elements": [{"texte": texte, "heros": True}]}
    if not texte:
        sc["duree_min"] = sc.get("duree_min", 2.0)
    scenes.append(sc)

montage = {
    "titre": "Prix de fabrication d'un jouet : ce que tu paies vraiment",
    "format": {"largeur": 1920, "hauteur": 1080, "fps": 30},
    "transition_defaut": "coupe", "duree_transition": 8,
    "voix": {"moteur": "qwen"},
    "musique": {"fichier": "../../public/sfx/musique-enquete.wav", "volume": 0.2},
    "musiques": {a: f"public/musique/{a}.mp3" for a in ["suspense", "tension", "peur", "colere", "emerveillement", "humour", "revelation", "espoir"]},
    "musiques_titres": {
        "suspense": ["Hitman", "Hidden Agenda", "Investigations"], "tension": ["Lightless Dawn", "Long Note Four", "Dark Times"],
        "peur": ["Unseen Horrors", "Darkest Child", "Long Note Four"], "colere": ["Volatile Reaction", "The Escalation", "Crusade - Heavy Industry"],
        "emerveillement": ["Ascending the Vale", "Heroic Age", "Inspired"], "humour": ["Monkeys Spinning Monkeys", "Fluffing a Duck", "Sneaky Snitch"],
        "revelation": ["Five Armies", "Volatile Reaction", "Heroic Age"], "espoir": ["Lasting Hope", "Wholesome", "Carefree"]},
    "etalonnage": {"contraste": 1.06, "saturation": 1.08, "luminosite": 1}, "grain": True,
    "sous_titres": {"actifs": True, "mots_par_ligne": 4}, "respiration": 0.15,
    "scenes": scenes,
}
dest = os.path.join(ICI, "..", "..", "..", "episodes", "jouets", "montage.json")
json.dump(montage, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
manque = [s["id"] for s in scenes if s["format"] != "mosaique" and not s.get("media_ref") and not s.get("fichier") and s["format"] not in ("schema", "titre")]
print(f"{len(scenes)} scènes · sans média : {len(manque)}")
