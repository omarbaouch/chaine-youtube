"""Maquette sonore (06/12/2026) : voix n°2 (Qwen3-TTS clonée depuis assets/voix/narratrice-ref.wav) + pauses écrites
+ musique qui suit l'émotion (Kevin MacLeod, CC-BY) + bruitages, mixés comme dans une vraie vidéo.
Usage : python tests/maquette-a/fabriquer.py tests/maquette-a/maquette.json out/maquette-a.wav
Sur GitHub Actions (processeur seulement)."""
import json, os, subprocess, sys, tempfile, urllib.parse, urllib.request
import numpy as np
import soundfile as sf

SR = 48000
RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
fiche = json.load(open(sys.argv[1], encoding="utf-8"))
sortie = sys.argv[2]
tmp = tempfile.mkdtemp(prefix="maquette-")


def charger(chemin):
    """N'importe quel fichier audio → tableau mono 48 kHz (float32)."""
    dest = os.path.join(tmp, "conv.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", chemin, "-ac", "1", "-ar", str(SR), dest], check=True)
    a, _ = sf.read(dest, dtype="float32")
    return a


def charger_tableau(w, sr):
    f = os.path.join(tmp, "brut.wav")
    sf.write(f, w, sr)
    return charger(f)


def rogner(a):
    """Retire les silences de début et de fin d'une phrase : les pauses sont celles écrites dans le script, pas celles du moteur.
    Seuil RELATIF (4 % du maximum) : un seuil fixe coupait les fins de mots prononcées doucement."""
    env = np.convolve(np.abs(a), np.ones(480) / 480, mode="same")
    idx = np.where(env > 0.04 * env.max())[0]
    if not len(idx):
        return a
    d, f = max(0, idx[0] - 960), min(len(a), idx[-1] + 2400)
    return a[d:f]


# ---------- 1. Voix (une phrase à la fois, même timbre grâce au clonage) ----------
import torch
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count() or 4)
# MODE (variable d'environnement), essai du 06/12 après l'échec du clonage court (Whisper entendait du charabia) :
#   xvec   = clonage par l'empreinte de la voix seule (pas de texte de référence, rien ne « déborde »)
#   long   = clonage avec la phrase n°2 complète (43 s, texte exact)
#   design = la description de la n°2 rejouée à chaque phrase, graine fixe
MODE = os.environ.get("MODE", "xvec")
DESCRIPTION_N2 = ("Voix de femme française d'une trentaine d'années, accent parisien neutre, chaleureuse et complice, "
                  "ton de conversation comme une amie qui raconte une histoire étonnante, débit vif mais posé, "
                  "intonation vivante qui monte sur les questions, légère surprise sur les chiffres. Pas une lecture.")
modele = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign" if MODE == "design" else "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
try:
    tts = Qwen3TTSModel.from_pretrained(modele, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except TypeError:
    tts = Qwen3TTSModel.from_pretrained(modele, device_map="cpu", dtype=torch.float32)
if MODE == "xvec":
    prompt = tts.create_voice_clone_prompt(ref_audio=os.path.join(RACINE, "assets/voix/narratrice-ref-long.wav"),
                                           x_vector_only_mode=True)
elif MODE == "long":
    prompt = tts.create_voice_clone_prompt(
        ref_audio=os.path.join(RACINE, "assets/voix/narratrice-ref-long.wav"),
        ref_text=open(os.path.join(RACINE, "assets/voix/narratrice-ref-long.txt"), encoding="utf-8").read().strip(),
        x_vector_only_mode=False)


def dire(texte, limite, essai):
    if MODE == "design":
        torch.manual_seed(1234 + essai)
        return tts.generate_voice_design(text=texte, language="French", instruct=DESCRIPTION_N2, max_new_tokens=limite)
    return tts.generate_voice_clone(text=texte, language="French", voice_clone_prompt=prompt, max_new_tokens=limite)


# Contrôle automatique de chaque phrase : Whisper la réécoute ; si un mot manque, est coupé ou si la voix « continue à parler »,
# on refait la phrase (3 essais max) et on garde la plus fidèle au texte.
import difflib, re, unicodedata
from faster_whisper import WhisperModel
oreille = WhisperModel("small", device="cpu", compute_type="int8")


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9 ]+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn")).split()


def fidelite(a, texte):
    # tableau 16 kHz passé directement (pas de décodage de fichier : la version de PyAV installée le refuse)
    a16 = a[: len(a) // 3 * 3].reshape(-1, 3).mean(axis=1).astype(np.float32)
    segs, _ = oreille.transcribe(a16, language="fr", beam_size=5)
    entendu = " ".join(x.text for x in segs)
    return difflib.SequenceMatcher(None, norm(entendu), norm(texte)).ratio(), entendu.strip()


phrases, scores = [], []
for i, s in enumerate(fiche["segments"]):
    # garde-fou : le clonage peut « continuer à parler » jusqu'à 2 048 jetons (≈ 170 s) ; on borne à la durée attendue
    limite = int(12 * (0.09 * len(s["texte"]) + 2.5))
    meilleur = None
    for essai in range(3):
        wavs, sr = dire(s["texte"], limite, essai)
        a = rogner(charger_tableau(wavs[0], sr))
        f = os.path.join(tmp, f"v{i}-{essai}.wav")
        sf.write(f, a, SR)
        score, entendu = fidelite(a, s["texte"])
        print(f"    essai {essai + 1} : fidélité {score:.2f} — entendu « {entendu} »", flush=True)
        if not meilleur or score > meilleur[0]:
            meilleur = (score, a)
        if score >= 0.92:
            break
    phrases.append(meilleur[1]); scores.append(meilleur[0])
    print(f"  voix {i + 1}/{len(fiche['segments'])} ({len(phrases[-1]) / SR:.1f} s) : {s['texte']}", flush=True)

# ---------- 2. Placement : phrase + pause écrite ----------
t, debuts = 0.35, []
for s, a in zip(fiche["segments"], phrases):
    debuts.append(t)
    t += len(a) / SR + float(s.get("pause_apres", 0.35))
total = int((t + 0.8) * SR)
voix = np.zeros(total, dtype=np.float32)
for d, a in zip(debuts, phrases):
    i = int(d * SR); voix[i:i + len(a)] += a

# ---------- 3. Musique par émotion (blocs contigus de même ambiance) ----------
UA = {"User-Agent": "Mozilla/5.0 (chaine-youtube maquette)"}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
pieces = {p.get("title", "").lower(): p for p in json.loads(get("https://incompetech.com/music/royalty-free/pieces.json"))}
pistes, credits = {}, []
for amb, titres in fiche["musiques"].items():
    for titre in titres:
        p = pieces.get(titre.lower())
        if not p:
            continue
        fn = p.get("filename") or f"{p['title']}.mp3"
        dest = os.path.join(tmp, f"{amb}.mp3")
        try:
            open(dest, "wb").write(get("https://incompetech.com/music/royalty-free/mp3-royaltyfree/" + urllib.parse.quote(fn)))
        except Exception:
            continue
        a = charger(dest)
        a = a / (np.sqrt(np.mean(a[: SR * 30] ** 2)) + 1e-9) * 0.1  # même niveau de départ pour toutes les musiques
        pistes[amb] = a
        credits.append(f'« {p["title"]} » Kevin MacLeod (incompetech.com), CC BY 4.0')
        print(f"  musique {amb} : {p['title']}", flush=True)
        break
musique = np.zeros(total, dtype=np.float32)
blocs, cour = [], None
for i, s in enumerate(fiche["segments"]):
    amb = s.get("musique")
    if cour and cour["amb"] == amb and not fiche["segments"][i - 1].get("coupe_musique_apres"):
        cour["fin"] = i
    else:
        cour = {"amb": amb, "debut": i, "fin": i}
        blocs.append(cour)
position = {}
for b in blocs:
    if not b["amb"] or b["amb"] not in pistes:
        continue
    d = debuts[b["debut"]] - (0.35 if b["debut"] == 0 else 0.15)
    seg_fin = fiche["segments"][b["fin"]]
    if seg_fin.get("coupe_musique_apres"):
        f = debuts[b["fin"]] + len(phrases[b["fin"]]) / SR + 0.1  # la musique s'arrête net : silence avant le choc
    else:
        f = (debuts[b["fin"] + 1] if b["fin"] + 1 < len(debuts) else total / SR)
    n = int((f - d) * SR)
    src = pistes[b["amb"]]
    p0 = position.get(b["amb"], 0)
    morceau = np.resize(src[p0:], n) if len(src) - p0 >= n else np.resize(src, n)
    position[b["amb"]] = (p0 + n) % len(src)
    fi = int(0.4 * SR) if b["debut"] else int(0.05 * SR)
    fo = int((0.08 if seg_fin.get("coupe_musique_apres") else 0.5) * SR)
    env = np.ones(n, dtype=np.float32)
    env[:fi] = np.linspace(0, 1, fi); env[-fo:] = np.linspace(1, 0, fo)
    i0 = max(0, int(d * SR))
    musique[i0:i0 + n] += (morceau * env)[: total - i0]

# baisse automatique de la musique sous la voix (plus forte dans les silences, discrète sous la parole)
rms = np.sqrt(np.convolve(voix ** 2, np.ones(2400) / 2400, mode="same"))
cible = np.where(rms > 0.01, 0.30, 0.85).astype(np.float32)
lisse = np.empty_like(cible); g = cible[0]
a_att, a_rel = np.exp(-1 / (0.04 * SR)), np.exp(-1 / (0.35 * SR))
for k in range(len(cible)):  # attaque rapide quand la voix arrive, retour lent
    c = a_att if cible[k] < g else a_rel
    g = c * g + (1 - c) * cible[k]; lisse[k] = g
musique *= lisse

# ---------- 4. Bruitages (impact au choc, riser qui finit sur la phrase) ----------
sfx = np.zeros(total, dtype=np.float32)
for s, d in zip(fiche["segments"], debuts):
    if s.get("son"):
        a = charger(os.path.join(RACINE, "public/sfx", s["son"] + ".wav")) * (0.5 if s["son"] == "impact" else 0.35)
        i = int(d * SR) - (len(a) if s["son"] == "riser" else int(0.03 * SR))
        i = max(0, i); sfx[i:i + len(a)] += a[: total - i]

# ---------- 5. Mixage et volume final (-16 LUFS) ----------
mix = voix + musique + sfx
brut = os.path.join(tmp, "mix.wav")
sf.write(brut, mix / max(1.0, np.max(np.abs(mix))), SR)
os.makedirs(os.path.dirname(sortie) or ".", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", brut, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), sortie], check=True)
open(os.path.splitext(sortie)[0] + "-credits.txt", "w", encoding="utf-8").write("\n".join(credits) + "\n")
print(f"✔ {sortie} ({total / SR:.1f} s) — mode {MODE}, fidélité moyenne {np.mean(scores):.2f}")
open(os.path.splitext(sortie)[0] + "-fidelite.txt", "w").write(f"{np.mean(scores):.3f}\n")
