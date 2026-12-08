#!/usr/bin/env python3
"""Voix n°2 (Qwen3-TTS clonée, choix d'Omar du 06/12/2026) pour une VIDÉO LONGUE, répartie sur plusieurs machines.

    VOIX_PART=k VOIX_PARTS=N python scripts/voix_qwen_episode.py <slug> <dossier de sortie>

Chaque machine prend une scène sur N (équilibrage par longueur de texte). Pour chaque scène : une phrase par appel, clonée depuis
assets/voix/narratrice-ref-long.wav (+ texte exact), réécoutée par Whisper (3 essais, on garde la plus fidèle), silences du moteur
retirés, puis les PAUSES ÉCRITES (skill voix-off-emotion) :
  entre deux phrases 0,35 s · après une question 0,55 s · après « … » 0,9 s · champ "pause_apres" de la scène = silence ajouté à la fin.
Sortie : <sid>.wav (48 kHz mono, brut, sans traitement) + <sid>.json {"texte", "segments": [{texte, debut, fin}], "fidelite"}.
scripts/voix.py (moteur "qwen") traite ensuite ces fichiers (égalisation, -16 LUFS) au moment du rendu.
"""
import difflib, json, os, re, subprocess, sys, tempfile, unicodedata
from pathlib import Path
import numpy as np
import soundfile as sf

SR = 48000
RACINE = Path(__file__).resolve().parent.parent
slug, sortie = sys.argv[1], Path(sys.argv[2])
sortie.mkdir(parents=True, exist_ok=True)
part, parts = int(os.environ.get("VOIX_PART", 0)), int(os.environ.get("VOIX_PARTS", 1))
montage = json.loads((RACINE / "episodes" / slug / "montage.json").read_text(encoding="utf-8"))
scenes = [s for s in montage["scenes"] if (s.get("texte") or "").strip() and not s.get("temoignage")]
# équilibrage glouton par nombre de lettres : chaque scène va à la machine la moins chargée
charges, a_moi = [0] * parts, []
for s in sorted(scenes, key=lambda s: -len(s["texte"])):
    k = charges.index(min(charges))
    charges[k] += len(s["texte"])
    if k == part:
        a_moi.append(s)
if os.environ.get("VOIX_IDS"):
    a_moi = [s for s in scenes if s["id"] in os.environ["VOIX_IDS"].split(",")]
print(f"machine {part}/{parts} : {len(a_moi)} scènes, {sum(len(s['texte']) for s in a_moi)} lettres", flush=True)
tmp = Path(tempfile.mkdtemp(prefix="qwen-ep-"))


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


def chiffres_en_lettres(t):
    try:
        from num2words import num2words
    except ImportError:
        return t
    t = re.sub(r"(\d)[  .](?=\d{3}\b)", r"\1", t)
    return re.sub(r"\d+(?:,\d+)?", lambda m: num2words(float(m.group().replace(",", ".")) if "," in m.group() else int(m.group()), lang="fr"), t)


def norm(t):
    t = unicodedata.normalize("NFD", chiffres_en_lettres(t).lower())
    return re.sub(r"[^a-z0-9 ]+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn")).split()


def phrases(texte):
    morceaux = [m for m in re.split(r"(?<=[.!?…])\s+", texte.strip()) if m]
    res = []
    for m in morceaux:  # phrases très longues coupées sur une virgule (le clonage reste plus stable)
        while len(m) > 200 and "," in m[:200]:
            i = m[:200].rfind(",") + 1
            res.append(m[:i].strip()); m = m[i:].strip()
        if m:
            res.append(m)
    return res


def pause_apres(p):
    p = p.rstrip()
    if p.endswith("…") or p.endswith("..."):
        return 0.9
    if p.endswith("?"):
        return 0.55
    if p.endswith(","):
        return 0.2
    return 0.35


if not a_moi:
    sys.exit(0)
import torch
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
torch.set_num_threads(os.cpu_count() or 4)
try:
    tts = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
except TypeError:
    tts = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
REF = RACINE / "assets/voix/narratrice-ref-long.wav"
prompt = tts.create_voice_clone_prompt(ref_audio=str(REF), x_vector_only_mode=False,
                                       ref_text=(RACINE / "assets/voix/narratrice-ref-long.txt").read_text(encoding="utf-8").strip())
oreille = WhisperModel("small", device="cpu", compute_type="int8")


def ecouter(a):
    a16 = a[: len(a) // 3 * 3].reshape(-1, 3).mean(axis=1).astype(np.float32)
    segs, _ = oreille.transcribe(a16, language="fr", beam_size=5)
    return " ".join(s.text for s in segs).strip()


for s in a_moi:
    texte = s["texte"].strip()
    morceaux = phrases(texte)
    t, voix, segments, scores = 0.0, [], [], []
    for i, p in enumerate(morceaux):
        limite = int(12 * (0.09 * len(p) + 2.5))
        meilleur = None
        for essai in range(3):
            wavs, sr = tts.generate_voice_clone(text=p, language="French", voice_clone_prompt=prompt, max_new_tokens=limite)
            a = rogner(charger_tableau(wavs[0], sr))
            entendu = ecouter(a)
            score = difflib.SequenceMatcher(None, norm(entendu), norm(p)).ratio()
            # une phrase trop longue pour son texte (le modèle « déborde ») est pénalisée
            if len(a) / SR > 0.16 * len(p) + 2.5:
                score -= 0.3
            print(f"  {s['id']} phrase {i + 1} essai {essai + 1} : {score:.2f} « {entendu} »", flush=True)
            if not meilleur or score > meilleur[0]:
                meilleur = (score, a)
            if score >= 0.93:
                break
        score, a = meilleur
        scores.append(round(score, 2))
        d = len(a) / SR
        segments.append({"texte": p, "debut": round(t, 3), "fin": round(t + d, 3)})
        voix.append(a)
        if i < len(morceaux) - 1:
            pz = pause_apres(p)
            voix.append(np.zeros(int(pz * SR), dtype=np.float32)); t += d + pz
        else:
            t += d
    fin = float(s.get("pause_apres", 0) or 0)
    if fin > 0:
        voix.append(np.zeros(int(fin * SR), dtype=np.float32))
    sf.write(sortie / f"{s['id']}.wav", np.concatenate(voix), SR, subtype="PCM_16")
    (sortie / f"{s['id']}.json").write_text(json.dumps({"texte": texte, "segments": segments, "fidelite": scores}, ensure_ascii=False), encoding="utf-8")
    print(f"✔ {s['id']} ({t:.1f} s) fidélité {min(scores):.2f}", flush=True)
