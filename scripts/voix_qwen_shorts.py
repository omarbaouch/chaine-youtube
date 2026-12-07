#!/usr/bin/env python3
"""Voix n°2 (Qwen3-TTS clonée, choix d'Omar du 06/12/2026) pour les Shorts verticaux.

    python scripts/voix_qwen_shorts.py videos/_shorts/<lot>

Pour chaque fiche du lot qui porte "voix_moteur": "qwen" : une phrase par plan (+ la fin), clonée depuis
assets/voix/narratrice-ref-long.wav, réécoutée par Whisper (3 essais, on garde la plus fidèle), silences du moteur retirés,
puis posée avec les pauses écrites (champ "pause_apres" du plan, 0,25 s par défaut). Écrit dans <lot>/voix/ :
  <id>.mp3        la voix complète (-16 LUFS)
  <id>.mots.json  minutage mot à mot avec les mots EXACTS de la fiche (lu par short_vertical.py pour les sous-titres)
  <id>-fidelite.txt  score Whisper par phrase (contrôle)
Mode de clonage : VOIX_MODE=long (défaut : référence de 43 s + texte exact) | xvec | design (voir tests/maquette-a/fabriquer.py).
"""
import difflib, json, os, re, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000
RACINE = Path(__file__).resolve().parent.parent
lot = Path(sys.argv[1])
dest = lot / "voix"
dest.mkdir(parents=True, exist_ok=True)
tmp = Path(tempfile.mkdtemp(prefix="qwen-"))
fiches = []
for f in sorted(lot.glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    if isinstance(d, dict) and d.get("voix_moteur") == "qwen" and d.get("plans"):
        if os.environ.get("VOIX_IDS") and d["id"] not in os.environ["VOIX_IDS"].split(","):
            continue  # VOIX_IDS="a1-gaz,q1-navigo" : seulement ces fiches (une machine par Short)
        fiches.append(d)
if not fiches:
    print("aucune fiche en voix qwen"); sys.exit(0)


def charger_tableau(w, sr):
    a = tmp / "a.wav"; b = tmp / "b.wav"
    sf.write(a, w, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-ac", "1", "-ar", str(SR), b], check=True)
    x, _ = sf.read(b, dtype="float32")
    return x


def rogner(a):
    env = np.convolve(np.abs(a), np.ones(480) / 480, mode="same")
    idx = np.where(env > 0.04 * env.max())[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - 720): min(len(a), idx[-1] + 2400)]


import torch
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
torch.set_num_threads(os.cpu_count() or 4)
MODE = os.environ.get("VOIX_MODE", "long")
modele = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign" if MODE == "design" else "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
try:
    tts = Qwen3TTSModel.from_pretrained(modele, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except TypeError:
    tts = Qwen3TTSModel.from_pretrained(modele, device_map="cpu", dtype=torch.float32)
REF = RACINE / "assets/voix/narratrice-ref-long.wav"
if MODE == "xvec":
    prompt = tts.create_voice_clone_prompt(ref_audio=str(REF), x_vector_only_mode=True)
elif MODE == "long":
    prompt = tts.create_voice_clone_prompt(ref_audio=str(REF), x_vector_only_mode=False,
                                           ref_text=(RACINE / "assets/voix/narratrice-ref-long.txt").read_text(encoding="utf-8").strip())
DESCRIPTION_N2 = ("Voix de femme française d'une trentaine d'années, accent parisien neutre, chaleureuse et complice, "
                  "ton de conversation comme une amie qui raconte une histoire étonnante, débit vif mais posé.")
oreille = WhisperModel("small", device="cpu", compute_type="int8")


def dire(texte, limite, essai):
    if MODE == "design":
        torch.manual_seed(1234 + essai)
        return tts.generate_voice_design(text=texte, language="French", instruct=DESCRIPTION_N2, max_new_tokens=limite)
    return tts.generate_voice_clone(text=texte, language="French", voice_clone_prompt=prompt, max_new_tokens=limite)


def chiffres_en_lettres(t):
    """Whisper écrit « 130 euros », la fiche « cent trente euros » : on compare tout en lettres."""
    try:
        from num2words import num2words
    except ImportError:
        return t
    t = re.sub(r"(\d)[  .](?=\d{3}\b)", r"\1", t)
    return re.sub(r"\d+(?:,\d+)?", lambda m: num2words(float(m.group().replace(",", ".")) if "," in m.group() else int(m.group()), lang="fr"), t)


def norm(t):
    t = unicodedata.normalize("NFD", chiffres_en_lettres(t).lower())
    return re.sub(r"[^a-z0-9 ]+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn")).split()


def ecouter(a):
    a16 = a[: len(a) // 3 * 3].reshape(-1, 3).mean(axis=1).astype(np.float32)
    segs, _ = oreille.transcribe(a16, language="fr", beam_size=5, word_timestamps=True)
    segs = list(segs)
    mots = [(w.start, w.end, w.word) for s in segs for w in (s.words or [])]
    return " ".join(s.text for s in segs).strip(), mots


def lettres(t):
    return max(1, len(re.sub(r"[\W_]+", "", t)))


for fiche in fiches:
    morceaux = [(p["texte"], float(p.get("pause_apres", 0.25))) for p in fiche["plans"]]
    if fiche.get("fin"):
        morceaux.append((fiche["fin"], 0.0))
    t, voix, mots_sortie, rapport = 0.0, [], [], []
    for i, (texte, pause) in enumerate(morceaux):
        limite = int(12 * (0.09 * len(texte) + 2.5))
        meilleur = None
        for essai in range(3):
            wavs, sr = dire(texte, limite, essai)
            a = rogner(charger_tableau(wavs[0], sr))
            entendu, wmots = ecouter(a)
            score = difflib.SequenceMatcher(None, norm(entendu), norm(texte)).ratio()
            print(f"  {fiche['id']} phrase {i + 1} essai {essai + 1} : {score:.2f} « {entendu} »", flush=True)
            if not meilleur or score > meilleur[0]:
                meilleur = (score, a, wmots, entendu)
            if score >= 0.93:
                break
        score, a, wmots, entendu = meilleur
        rapport.append(f"{score:.2f}\t{texte}\t→ {entendu}")
        duree = len(a) / SR
        # minutage : les mots de la FICHE (sous-titres exacts), calés sur les mots entendus par Whisper quand le compte
        # correspond, sinon répartis au prorata des lettres entre le premier et le dernier mot entendu
        toks = texte.split()
        if len(wmots) == len(toks):
            temps = [(s, e) for s, e, _ in wmots]
        else:
            d0 = wmots[0][0] if wmots else 0.03
            d1 = wmots[-1][1] if wmots else duree - 0.05
            tot = sum(lettres(x) + 2 for x in toks); c = d0
            temps = []
            for x in toks:
                dd = (d1 - d0) * (lettres(x) + 2) / tot
                temps.append((c, c + dd * 0.92)); c += dd
        for x, (s, e) in zip(toks, temps):
            mots_sortie.append({"texte": x, "debut": round(t + s, 3), "fin": round(t + e, 3)})
        voix.append(a)
        if pause > 0:
            voix.append(np.zeros(int(pause * SR), dtype=np.float32))
        t += duree + pause
    brut = tmp / "voix.wav"
    sf.write(brut, np.concatenate(voix), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", brut, "-af",
                    "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9",
                    "-ar", str(SR), "-c:a", "libmp3lame", "-q:a", "2", dest / f"{fiche['id']}.mp3"], check=True)
    (dest / f"{fiche['id']}.mots.json").write_text(json.dumps(mots_sortie, ensure_ascii=False, indent=0), encoding="utf-8")
    (dest / f"{fiche['id']}-fidelite.txt").write_text(f"mode {MODE}\n" + "\n".join(rapport) + "\n", encoding="utf-8")
    print(f"✔ voix {fiche['id']} ({t:.1f} s), fidélité moyenne {np.mean([float(r.split()[0]) for r in rapport]):.2f}", flush=True)
