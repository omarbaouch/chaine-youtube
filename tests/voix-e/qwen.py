"""Test voix E (05/12/2026) — Qwen3-TTS VoiceDesign (Alibaba, janvier 2026, licence Apache 2.0, français).
La voix est décrite en mots (pas de voix de référence). Produit :
  2-qwen-narratrice.wav, 3-qwen-narrateur.wav  (le passage d'accroche de la vidéo électricité)
  ref-narratrice.wav / ref-narrateur.wav        (phrase courte, sert de référence au test Ming)
Sur processeur (GitHub Actions, pas de carte graphique) : lent mais suffisant pour 45 s."""
import os, sys, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

ICI = os.path.dirname(__file__)
OUT = "out/voix"; os.makedirs(OUT, exist_ok=True)
TEXTE = open(os.path.join(ICI, "texte.txt"), encoding="utf-8").read().strip()
REF = open(os.path.join(ICI, "reference.txt"), encoding="utf-8").read().strip()
torch.set_num_threads(os.cpu_count() or 4)

VOIX = {
    "narratrice": ("Voix de femme française d'une trentaine d'années, accent parisien neutre, chaleureuse et complice, "
                   "ton de conversation comme une amie qui raconte une histoire étonnante, débit vif mais posé, "
                   "intonation vivante qui monte sur les questions, légère surprise sur les chiffres. Pas une lecture."),
    "narrateur": ("Voix d'homme français d'une trentaine d'années, accent neutre, grave et chaleureuse, ton de vidéaste "
                  "YouTube qui enquête, curieux et direct, débit dynamique, intonation naturelle et variée, "
                  "insiste sur les chiffres. Pas une lecture."),
}
try:
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu",
                                          dtype=torch.float32, attn_implementation="sdpa")
except TypeError:
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)

for i, (nom, desc) in enumerate(VOIX.items()):
    for texte, fichier in ((REF, f"ref-{nom}.wav"), (TEXTE, f"{i + 2}-qwen-{nom}.wav")):
        t0 = time.time()
        wavs, sr = model.generate_voice_design(text=texte, language="French", instruct=desc)
        sf.write(os.path.join(OUT, fichier), wavs[0], sr)
        print(f"{fichier} : {len(wavs[0]) / sr:.1f} s d'audio en {time.time() - t0:.0f} s", flush=True)
