#!/usr/bin/env python3
"""Fabrique un YouTube Short vertical (1080x1920) autonome à partir d'une fiche JSON.

    python3 scripts/short_vertical.py videos/_shorts/lot1/01-plein.json [--test]

Fiche :
  id, titre (YouTube), accroche (bandeau du haut, visible tout le Short),
  plans: [{texte, recherche: [mots-clés anglais...], chiffre?: "≈ 50 €", pixabay_id?: [...]}],
  fin (ANCIEN : phrase d'abonnement lue ; ne plus l'utiliser, règle n°23), fin_ecran (texte d'abonnement à l'écran sur
  la dernière 1,2 s, par défaut « ABONNE-TOI »), description, commentaire, sources.
  quiz (facultatif, format « Devine le prix ») : {"choix": ["5 €", "13 €", "30 €"], "bonne": 1, "revele_plan": 3}.

Chaîne : voix Edge Vivienne lue d'un seul souffle (minutage mot à mot) → rushes Pixabay plein écran (un plan toutes
les ~3 s, léger zoom) → sous-titres mot à mot, chiffre choc, bandeau → bruitages + musique → -14 LUFS.
--test : sans réseau (voix muette, faux rushes) pour vérifier la mise en page.
"""
import json, os, re, subprocess, sys, tempfile, random, math, shutil, urllib.parse
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
VOIX = "fr-FR-VivienneMultilingualNeural"
POLICE = "Poppins"
DOSSIER_POLICES = RACINE / "fonts"
MAX_PLAN = 3.4  # secondes max sur un même rush

TEST = "--test" in sys.argv
fiche_chemin = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
fiche = json.loads(fiche_chemin.read_text(encoding="utf-8"))
sortie_dir = RACINE / "out" / "shorts"
sortie_dir.mkdir(parents=True, exist_ok=True)
SORTIE = sortie_dir / f"{fiche['id']}.mp4"
tmp = Path(tempfile.mkdtemp(prefix=f"short-{fiche['id']}-"))


def sh(*cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=600)
    if r.returncode:
        raise RuntimeError(f"{cmd[0]} a échoué :\n{r.stderr[-3000:]}")
    return r.stdout


def duree(f):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f).strip())


def _norm(t):
    return re.sub(r"[\W_]+", "", t.lower())


# ---------- 0. Règle n°23 (11/12/2026) : le chiffre choc dès la 1re seconde ----------
# La 1re phrase dit le résultat (le chiffre le plus surprenant), pas une question ni une mise en place.
# Le titre YouTube peut rester une question, pas la vidéo. Le quiz « Devine le prix » est la seule exception.
_p0 = fiche["plans"][0]
if not fiche.get("quiz"):
    if "?" in _p0["texte"]:
        print(f"  ⚠ règle n°23 : la 1re phrase est une question (« {_p0['texte']} ») : ouvrir sur le chiffre choc", flush=True)
    if not _p0.get("chiffre"):
        print("  ⚠ règle n°23 : le 1er plan n'affiche pas de chiffre en gros (champ \"chiffre\")", flush=True)
if fiche.get("fin"):
    print("  ⚠ règle n°23 : \"fin\" lue (≈ 3 s d'appel à l'abonnement) : préférer \"fin_ecran\" (texte 1,2 s, non lu)", flush=True)

# ---------- 1. Voix ----------
morceaux = [p["texte"] for p in fiche["plans"]] + ([fiche["fin"]] if fiche.get("fin") else [])
texte_complet = " ".join(morceaux)
voix_mp3 = tmp / "voix.mp3"
VOIX_OMAR = fiche_chemin.parent / fiche["voix_fichier"] if fiche.get("voix_fichier") else None
if not VOIX_OMAR and fiche.get("voix_moteur") == "qwen":
    # voix n°2 (Qwen3-TTS clonée, choix d'Omar du 06/12/2026), fabriquée avant par scripts/voix_qwen_shorts.py
    VOIX_OMAR = fiche_chemin.parent / "voix" / fiche["id"]
    if TEST and not VOIX_OMAR.with_suffix(".mp3").exists():
        VOIX_OMAR = None
if VOIX_OMAR and VOIX_OMAR.with_suffix(".mp3").exists():
    # voix préparée à part (Omar via scripts/voix_omar*.py, ou voix n°2 via scripts/voix_qwen_shorts.py) :
    # MP3 + minutage mot à mot avec les mots de la fiche
    shutil.copy(VOIX_OMAR.with_suffix(".mp3"), voix_mp3)
    mots = json.loads(VOIX_OMAR.with_suffix(".mots.json").read_text(encoding="utf-8"))
    print(f"  voix préparée : {VOIX_OMAR.with_suffix('.mp3').name}", flush=True)
elif VOIX_OMAR and not TEST:
    raise RuntimeError(f"voix d'Omar introuvable : {VOIX_OMAR}.mp3 (lancer scripts/voix_omar.py)")
elif TEST:
    mots, t = [], 0.15
    for w in texte_complet.split():
        d = 0.12 + 0.045 * len(w)
        mots.append({"texte": w, "debut": t, "fin": t + d}); t += d + 0.05
    sh("ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", f"{t + 0.3:.2f}", voix_mp3)
else:
    sys.path.insert(0, str(RACINE / "scripts"))
    from voix_edge import dire_avec_mots
    mots = dire_avec_mots(texte_complet, VOIX, str(voix_mp3), debit=fiche.get("debit", "+10%"), lang=False)
if mots and mots[0]["debut"] > 0.06:
    decal = mots[0]["debut"] - 0.03
    brut = tmp / "voix-brute.mp3"; voix_mp3.rename(brut)
    sh("ffmpeg", "-y", "-ss", f"{decal:.3f}", "-i", brut, "-c:a", "libmp3lame", "-q:a", "2", voix_mp3)
    for w in mots:
        w["debut"] -= decal; w["fin"] -= decal
duree_voix = duree(voix_mp3)
# « ? », « ! », « : » isolés : collés au mot précédent (sinon la ponctuation s'affiche seule en sous-titre)
_m = []
for w in mots:
    if _m and not _norm(w["texte"]):
        _m[-1]["texte"] += "\u00a0" + w["texte"]; _m[-1]["fin"] = w["fin"]
    else:
        _m.append(w)
mots = _m

# bornes de chaque morceau (par le compte des lettres, comme scripts/voix.py)
cibles, acc = [], 0
for m in morceaux:
    acc += len(_norm(m)); cibles.append(acc)
bornes, avant, k = [[None, None] for _ in morceaux], 0, 0
for w in mots:
    while k < len(cibles) - 1 and avant >= cibles[k]:
        k += 1
    if bornes[k][0] is None:
        bornes[k][0] = w["debut"]
    bornes[k][1] = w["fin"]
    w["plan"] = k
    avant += len(_norm(w["texte"]))
for i, b in enumerate(bornes):  # repli : morceau sans mot reconnu
    if b[0] is None:
        b[0] = bornes[i - 1][1] if i else 0.0
        b[1] = b[0] + 0.5
TOTAL = duree_voix + 0.6
# découpe temporelle : le plan i va du début de sa voix (0 pour le 1er) au début du suivant
debuts = [0.0] + [bornes[i][0] - 0.05 for i in range(1, len(morceaux))]
fins = debuts[1:] + [TOTAL]


# ---------- 2. Rushes ----------
EXCLUS = ("green screen", "greenscreen", "chroma", "cartoon", "animated", "animation", "3d", "ai generated",
          "illustration", "drawing", "render", "clipart", "background loop")
MOTS_VIDES = {"close", "up", "of", "the", "a", "an", "in", "on", "with", "and", "shot", "view", "4k", "hd"}


def pixabay(requete, deja):
    """Rush le plus PERTINENT (règle n°1 : ce qu'on voit = ce qu'on dit) : on garde l'ordre de pertinence de Pixabay
    et on exige que les mots-clés du sujet figurent dans les tags du rush. Vertical = simple départage."""
    cle = os.environ.get("PIXABAY_API_KEY")
    if not cle:
        raise RuntimeError("PIXABAY_API_KEY manquante")
    import requests
    mots_q = [m for m in re.findall(r"[a-z]+", requete.lower()) if m not in MOTS_VIDES]
    r = requests.get("https://pixabay.com/api/videos/", params={"key": cle, "q": requete, "per_page": 40,
                                                                "safesearch": "true"}, timeout=30)
    r.raise_for_status()
    meilleurs = []
    for rang, h in enumerate(r.json().get("hits", [])):
        tags = h.get("tags", "").lower()
        if h["id"] in deja or any(x in tags for x in EXCLUS):
            continue
        score = sum(1 for m in mots_q if m in tags or m.rstrip("s") in tags)
        vertical = h["videos"]["medium"]["height"] > h["videos"]["medium"]["width"]
        meilleurs.append((-score, rang - (2 if vertical else 0), h))
    meilleurs.sort(key=lambda x: (x[0], x[1]))
    if not meilleurs or -meilleurs[0][0] < len(mots_q):  # tous les mots-clés doivent être dans les tags
        return None
    h = meilleurs[0][2]
    v = h["videos"].get("large") if h["videos"].get("large", {}).get("url") else h["videos"]["medium"]
    print(f"  rush « {requete} » → {h['id']} ({h.get('tags')})", flush=True)
    return h["id"], v["url"], f"Pixabay {h['id']} — {h.get('user', '')} — {h.get('pageURL', '')}"


def media_choisi(ref, f):
    """Média repéré à la main : "pv:<id>" vidéo Pixabay, "pi:<id>" photo Pixabay, "wc:File:…" Wikimedia Commons.
    Renvoie (fichier, est_image, crédit)."""
    import requests
    if ref.startswith("fi:"):
        # visuel du dépôt (capture de preuve 16:9) : posé entier, sans rogner le texte, sur son propre fond flouté.
        # Carte de 920 px de large centrée à y = 860 (sous le bandeau, au-dessus des sous-titres ; le zoom lent ne la rogne pas).
        from PIL import Image, ImageFilter, ImageEnhance
        src = Image.open(RACINE / ref[3:]).convert("RGB")
        # on recadre sur le contenu utile (cartes claires, textes, barres) pour qu'il reste lisible sur un téléphone
        boite = src.convert("L").point(lambda v: 255 if v > 150 else 0).getbbox()
        if boite:
            m = 36
            x0, y0, x1, y1 = max(boite[0] - m, 0), max(boite[1] - m, 0), min(boite[2] + m, src.width), min(boite[3] + m, src.height)
            if (x1 - x0) > 300 and (y1 - y0) > 120:
                src = src.crop((x0, y0, x1, y1))
        fond = src.copy()
        k = max(W / fond.width, H / fond.height)
        fond = fond.resize((int(fond.width * k) + 1, int(fond.height * k) + 1))
        fond = fond.crop(((fond.width - W) // 2, (fond.height - H) // 2, (fond.width - W) // 2 + W, (fond.height - H) // 2 + H))
        fond = ImageEnhance.Brightness(fond.filter(ImageFilter.GaussianBlur(40))).enhance(0.45)
        lw = 860
        carte = src.resize((lw, int(src.height * lw / src.width)), Image.LANCZOS)
        if carte.height > 760:  # carte haute : on la limite pour garder le bandeau et les sous-titres libres
            carte = src.resize((int(src.width * 760 / src.height), 760), Image.LANCZOS)
        fond.paste(carte, ((W - carte.width) // 2, 820 - carte.height // 2))
        f = f.with_suffix(".jpg")
        fond.save(f, quality=95)
        return f, True, f"Capture : {Path(ref[3:]).stem}"
    if ref.startswith(("pv:", "pi:")):
        cle = os.environ.get("PIXABAY_API_KEY")
        api = "videos/" if ref.startswith("pv:") else ""
        h = requests.get(f"https://pixabay.com/api/{api}", params={"key": cle, "id": ref[3:]}, timeout=30).json()["hits"][0]
        if ref.startswith("pv:"):
            v = h["videos"].get("large") if h["videos"].get("large", {}).get("url") else h["videos"]["medium"]
            url, image = v["url"], False
        else:
            url, image = h.get("largeImageURL") or h["webformatURL"], True
        cred = f"Pixabay {h['id']} — {h.get('user', '')} — {h.get('pageURL', '')}"
    else:
        titre = ref[3:]
        import time
        for essai in range(6):  # Commons renvoie parfois une page d'erreur (limite de débit) : on réessaie
            rep = requests.get("https://commons.wikimedia.org/w/api.php", timeout=30,
                               headers={"User-Agent": "chaine-youtube-shorts/1.0 (github.com/omarbaouch/chaine-youtube)"},
                               params={"action": "query", "titles": titre, "prop": "imageinfo", "iiprop": "url|extmetadata",
                                       "iiurlwidth": 1600, "format": "json"})
            try:
                r = rep.json(); break
            except ValueError:
                time.sleep(5 * 2 ** essai)
        else:
            raise RuntimeError(f"Commons injoignable pour {titre}")
        info = next(iter(r["query"]["pages"].values()))["imageinfo"][0]
        url, image = info.get("thumburl") or info["url"], True
        meta = info.get("extmetadata", {})
        cred = f"Wikimedia Commons — {titre} — {meta.get('Artist', {}).get('value', '')[:80]} — {meta.get('LicenseShortName', {}).get('value', '')}"
    f = f.with_suffix(".jpg" if image else ".mp4")
    import time
    for essai in range(8):  # upload.wikimedia.org répond parfois 429 (trop de requêtes) : on attend (longtemps) et on réessaie
        with requests.get(url, stream=True, timeout=120,
                          headers={"User-Agent": "chaine-youtube-shorts/1.0 (github.com/omarbaouch/chaine-youtube)"}) as r:
            if r.status_code == 429 and essai < 7:
                attente = max(int(r.headers.get("Retry-After", 0) or 0), min(300, 20 * 2 ** essai))
                print(f"  429 sur {url[:80]}… attente {attente} s", flush=True)
                time.sleep(attente)
                continue
            r.raise_for_status()
            with open(f, "wb") as o:
                for b in r.iter_content(1 << 20):
                    o.write(b)
            break
    print(f"  média choisi {ref}", flush=True)
    return f, image, cred


segments, credits, deja = [], [], set()
for i, p in enumerate(fiche["plans"] + ([{"recherche": fiche.get("recherche_fin", fiche["plans"][0].get("recherche", [])),
                                           "medias": fiche.get("medias_fin", [])}] if fiche.get("fin") else [])):
    d = fins[i] - debuts[i]
    n = max(1, math.ceil(d / MAX_PLAN))
    req = p.get("recherche") or []
    req = req if isinstance(req, list) else [req]
    for j in range(n):
        q = req[j % len(req)] if req else None
        f = tmp / f"rush-{i}-{j}.mp4"
        if p.get("medias"):
            if TEST and not p["medias"][j % len(p["medias"])].startswith("fi:"):
                f = f.with_suffix(".jpg"); est_image, cred = True, "test"
                sh("ffmpeg", "-y", "-f", "lavfi", "-i", "testsrc2=size=1280x853", "-frames:v", "1", f)
            else:
                f, est_image, cred = media_choisi(p["medias"][j % len(p["medias"])], f)
            credits.append(cred)
            segments.append({"fichier": f, "image": est_image, "debut": debuts[i] + j * d / n, "duree": d / n, "plan": i})
            continue
        if TEST:
            teinte = (i * 3 + j) * 37 % 360
            sh("ffmpeg", "-y", "-f", "lavfi", "-i", f"testsrc2=size=1280x720:rate=30:duration=6", "-vf",
               f"hue=h={teinte}", "-pix_fmt", "yuv420p", f)
        else:
            trouve = None
            for essai in [q] + [x for x in req if x != q]:
                trouve = pixabay(essai, deja)
                if trouve:
                    break
            if not trouve and segments:  # rien de pertinent : on prolonge le plan précédent plutôt que d'en montrer un hors sujet
                segments[-1]["duree"] += d / n
                continue
            if not trouve:
                raise RuntimeError(f"Aucun rush pertinent pour {req}")
            pid, url, cred = trouve
            deja.add(pid); credits.append(cred)
            import requests
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(f, "wb") as o:
                    for b in r.iter_content(1 << 20):
                        o.write(b)
        segments.append({"fichier": f, "debut": debuts[i] + j * d / n, "duree": d / n, "plan": i})

# ---------- 3. Image : chaque segment recadré plein écran, léger zoom, coupé net ----------
parts = []
for s_i, s in enumerate(segments):
    out = tmp / f"seg-{s_i}.mp4"
    dr = s["duree"]
    if s.get("image"):
        src_d, ss, vitesse = dr, 0.0, "1"
        entree = ["-loop", "1", "-framerate", str(FPS), "-i", s["fichier"]]
    else:
        src_d = duree(s["fichier"])
        ss = max(0.0, min(src_d - dr - 0.1, src_d * 0.25))
        vitesse = "1" if src_d - ss >= dr else f"{(src_d - ss) / dr:.3f}"
        entree = ["-ss", f"{ss:.2f}", "-i", s["fichier"]]
    sens = 1 if s_i % 2 == 0 else -1
    z0, z1 = ((1.0, 1.08) if sens > 0 else (1.08, 1.0)) if not s.get("image") else ((1.0, 1.15) if sens > 0 else (1.15, 1.0))
    vf = (f"setpts=PTS/{vitesse},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
          f"scale=w='{W}*({z0}+({z1}-{z0})*t/{dr:.3f})':h=-2:eval=frame,crop={W}:{H},"
          f"eq=contrast=1.06:saturation=1.12,fps={FPS},format=yuv420p")
    sh("ffmpeg", "-y", *entree, "-frames:v", str(max(1, round(dr * FPS))), "-an", "-vf", vf,
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-video_track_timescale", "15360", "-r", str(FPS), out)
    parts.append(out)
image = tmp / "image.mp4"
# filtre concat (et pas le démuxeur) : photos et vidéos n'ont pas toujours les mêmes paramètres (plage de couleurs, SAR),
# le démuxeur s'arrêtait alors au premier changement
entrees_img = []
for p_ in parts:
    entrees_img += ["-i", str(p_)]
graphe = "".join(f"[{k}:v]setsar=1,format=yuv420p,fps={FPS}[s{k}];" for k in range(len(parts)))
graphe += "".join(f"[s{k}]" for k in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=0[v]"
sh("ffmpeg", "-y", *entrees_img, "-filter_complex", graphe, "-map", "[v]", "-r", str(FPS),
   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", image)


# ---------- 4. Texte à l'écran (ASS) ----------
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def esc(t):
    return t.replace("\\", "").replace("{", "(").replace("}", ")")


ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline,"
    " StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    f"Style: Sous,{POLICE},100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,90,90,0,1",
    f"Style: Bandeau,{POLICE},82,&H00000000,&H00000000,&H0000D7FF,&H0000D7FF,-1,0,0,0,100,100,0,0,3,22,0,8,90,90,240,1",
    f"Style: Chiffre,{POLICE},210,&H0000D7FF,&H0000D7FF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,10,6,5,60,60,0,1",
    f"Style: Accroche,{POLICE},112,&H00000000,&H00000000,&H0000D7FF,&H0000D7FF,-1,0,0,0,100,100,0,0,3,30,0,5,70,70,0,1",
    f"Style: Choix,{POLICE},86,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,18,0,5,40,40,0,1",
    f"Style: ChoixBon,{POLICE},86,&H00FFFFFF,&H00FFFFFF,&H0071CC2E,&H0071CC2E,-1,0,0,0,100,100,0,0,3,18,0,5,40,40,0,1",
    f"Style: Fin,{POLICE},90,&H00FFFFFF,&H00FFFFFF,&H000000FF,&H000000FF,-1,0,0,0,100,100,0,0,3,22,0,5,80,80,0,1",
    "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
# bandeau du haut : visible dès la 1re image, tout le Short
# "carte_accroche": false (test T7-D, 30/11/2026) : pas de grande carte jaune au centre, l'objet reste dégagé dès 0 s,
# seul le bandeau du haut porte la question
# règle n°23 : si le 1er plan affiche son chiffre choc, pas de carte jaune par-dessus (elle le cacherait)
FIN_ACCROCHE = min(1.6, fins[0] - 0.2) if fiche.get("carte_accroche", not fiche["plans"][0].get("chiffre")) else 0.0
if FIN_ACCROCHE > 0:
    ass.append(f"Dialogue: 4,{ts(0)},{ts(FIN_ACCROCHE)},Accroche,,0,0,0,,"
               f"{{\\pos({W // 2},820)\\fscx118\\fscy118\\t(0,120,\\fscx100\\fscy100)}}{esc(fiche['accroche'])}")
ass.append(f"Dialogue: 2,{ts(FIN_ACCROCHE)},{ts(TOTAL)},Bandeau,,0,0,0,,{esc(fiche['accroche'])}")
# chiffres chocs : apparaissent quand la voix dit le nombre (premier mot-nombre du plan, ou "chiffre_mot")
NOMBRES = re.compile(r"^(z[ée]ro|une?|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|"
                     r"vingt|trente|quarante|cinquante|soixante|cent|cents|mille|moiti[ée]|quart|tiers|\d)", re.I)


def moment_chiffre(i, p):
    cle = _norm(p["chiffre_mot"]) if p.get("chiffre_mot") else None
    for w in mots:
        if w.get("plan") == i and ((cle and _norm(w["texte"]).startswith(cle)) or (not cle and NOMBRES.match(w["texte"]))):
            return w["debut"]
    return bornes[i][0] + 0.35


for i, p in enumerate(fiche["plans"]):
    p["_chiffre_t"] = moment_chiffre(i, p) if p.get("chiffre") else None
    if p.get("chiffre"):
        a = p["_chiffre_t"]
        ass.append(f"Dialogue: 3,{ts(a)},{ts(fins[i])},Chiffre,,0,0,0,,"
                   f"{{\\pos({W // 2},780)\\fscx150\\fscy150\\t(0,140,\\fscx100\\fscy100)}}{esc(p['chiffre'])}")
# « Devine le prix » (format quiz, décision d'Omar du 05/12/2026) : "quiz": {"choix": ["5 €", "13 €", "30 €"], "bonne": 1,
# "revele_plan": 3}. Trois réponses A/B/C posées sous les sous-titres dès 0,3 s (le spectateur joue, donc il reste) ;
# au plan "revele_plan" (au chiffre de ce plan s'il en a un), la bonne passe en vert et les autres s'effacent.
# Zone sûre : rangée centrée à y = 1400, bord droit ≤ 960 px (boutons YouTube à droite, titre en bas).
QUIZ = fiche.get("quiz")
if QUIZ:
    ip = int(QUIZ["revele_plan"])
    t_rev = fiche["plans"][ip]["_chiffre_t"] if fiche["plans"][ip].get("chiffre") else bornes[ip][0] + 0.3
    xs = [220, 500, 780]
    for c_i, (x, c) in enumerate(zip(xs, QUIZ["choix"][:3])):
        lib = f"{'ABC'[c_i]} · {esc(c)}"
        ass.append(f"Dialogue: 5,{ts(0.3 + 0.12 * c_i)},{ts(t_rev)},Choix,,0,0,0,,"
                   f"{{\\pos({x},1400)\\fscx70\\fscy70\\t(0,140,\\fscx100\\fscy100)}}{lib}")
        if c_i == int(QUIZ["bonne"]):
            ass.append(f"Dialogue: 6,{ts(t_rev)},{ts(TOTAL)},ChoixBon,,0,0,0,,"
                       f"{{\\pos({x},1400)\\fscx130\\fscy130\\t(0,180,\\fscx112\\fscy112)}}{lib} ✓".replace(" ✓", ""))
        else:
            ass.append(f"Dialogue: 5,{ts(t_rev)},{ts(min(TOTAL, t_rev + 0.5))},Choix,,0,0,0,,"
                       f"{{\\pos({x},1400)\\alpha&H00&\\t(0,500,\\alpha&HFF&)}}{lib}")
# fin : appel à l'abonnement. Ancien format : phrase lue ("fin"). Règle n°23 : texte seul sur la dernière 1,2 s, pas lu
# (un long « abonne-toi » parlé fait chuter le visionnage complet) ; placé en bas du centre pour ne pas cacher le chiffre.
if fiche.get("fin"):
    ass.append(f"Dialogue: 3,{ts(bornes[-1][0])},{ts(TOTAL)},Fin,,0,0,0,,"
               f"{{\\pos({W // 2},780)\\fscx80\\fscy80\\t(0,160,\\fscx100\\fscy100)}}ABONNE-TOI 🔔".replace(" 🔔", ""))
elif fiche.get("fin_ecran", "ABONNE-TOI"):
    ass.append(f"Dialogue: 7,{ts(max(0, TOTAL - 1.2))},{ts(TOTAL)},Fin,,0,0,0,,"
               f"{{\\pos({W // 2},980)\\fscx80\\fscy80\\t(0,140,\\fscx100\\fscy100)}}{esc(fiche.get('fin_ecran', 'ABONNE-TOI'))}")
# sous-titres : 3 mots max, le mot dit en jaune, petit rebond
coupures, n_l = set(), 0
for tok in texte_complet.split():
    n_l += len(_norm(tok))
    if re.search(r"[.!?,:;…]$", tok):
        coupures.add(n_l)
groupes, cur, n_l = [], [], 0
for w in mots:
    cur.append(w)
    n_l += len(_norm(w["texte"]))
    if len(cur) == 3 or n_l in coupures:
        groupes.append(cur); cur = []
if cur:
    groupes.append(cur)
for g_i, g in enumerate(groupes):
    fin_g = groupes[g_i + 1][0]["debut"] if g_i + 1 < len(groupes) else g[-1]["fin"] + 0.4
    for k_i, w in enumerate(g):
        a = w["debut"]
        b = g[k_i + 1]["debut"] if k_i + 1 < len(g) else fin_g
        txt = " ".join(("{\\c&H0000D7FF&}" + esc(x["texte"]).upper() + "{\\c&H00FFFFFF&}") if x is w
                       else esc(x["texte"]).upper() for x in g)
        pop = "\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)" if k_i == 0 else ""
        ass.append(f"Dialogue: 1,{ts(a)},{ts(b)},Sous,,0,0,0,,{{\\pos({W // 2},1180){pop}}}{txt}")
fichier_ass = tmp / "texte.ass"
fichier_ass.write_text("\n".join(ass) + "\n", encoding="utf-8")

# ---------- 5. Son : voix + whoosh aux coupes + pop aux chiffres + musique ----------
sfx = RACINE / "public" / "sfx"
musique = RACINE / "public" / "sfx" / "musique-enquete.wav"
entrees = ["-i", str(image), "-i", str(voix_mp3)]
filtres, mix, n_in = [], ["[1:a]volume=1.0,adelay=0|0[v]"], 2
labels = ["[v]"]
if (sfx / "impact.wav").exists():  # impact dès la 1re image, avec la carte d'accroche
    entrees += ["-i", str(sfx / "impact.wav")]
    mix.append(f"[{n_in}:a]volume=0.45[i{n_in}]"); labels.append(f"[i{n_in}]"); n_in += 1
for s in segments[1:]:
    if (sfx / "whoosh.wav").exists():
        entrees += ["-i", str(sfx / "whoosh.wav")]
        mix.append(f"[{n_in}:a]volume=0.22,adelay={int(max(0, s['debut'] - 0.12) * 1000)}:all=1[w{n_in}]")
        labels.append(f"[w{n_in}]"); n_in += 1
for i, p in enumerate(fiche["plans"]):
    if p.get("chiffre") and (sfx / "impact.wav").exists():
        entrees += ["-i", str(sfx / "impact.wav")]
        mix.append(f"[{n_in}:a]volume=0.35,adelay={int(p['_chiffre_t'] * 1000)}:all=1[c{n_in}]")
        labels.append(f"[c{n_in}]"); n_in += 1
if musique.exists():
    entrees += ["-stream_loop", "-1", "-i", str(musique)]
    mix.append(f"[{n_in}:a]volume=0.10,atrim=0:{TOTAL:.2f}[m]")
    labels.append("[m]"); n_in += 1
mix.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOTAL:.2f},"
           "loudnorm=I=-14:TP=-1.5:LRA=9[a]")
polices = str(DOSSIER_POLICES).replace(":", "\\:")
vf = f"[0:v]subtitles='{fichier_ass}':fontsdir='{polices}'[vo]"
sh("ffmpeg", "-y", *entrees, "-filter_complex", vf + ";" + ";".join(mix), "-map", "[vo]", "-map", "[a]",
   "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
   "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", SORTIE)

d_img = float(sh("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", SORTIE).strip().replace(",", "\n").split()[0])
if d_img < TOTAL - 0.5:
    raise RuntimeError(f"Image trop courte : {d_img:.1f} s pour {TOTAL:.1f} s de son")
(sortie_dir / f"{fiche['id']}-credits.txt").write_text("\n".join(credits) + "\n", encoding="utf-8")
# planche : 6 images pour le contrôle
planche = sortie_dir / f"{fiche['id']}-planche.jpg"
pas = TOTAL / 6
sh("ffmpeg", "-y", "-i", SORTIE, "-vf", f"fps=1/{pas:.3f},scale=270:480,tile=6x1", "-frames:v", "1", planche)
print(f"✔ {SORTIE} ({TOTAL:.1f} s, {len(segments)} plans)")
shutil.rmtree(tmp, ignore_errors=True)
