"""Test voix E (05/12/2026) — Ming-3.0-tts-0.5B (Ant Group, octobre 2026, licence MIT, 1er au classement des voix
ouvertes d'Artificial Analysis). En français, Ming clone une voix de référence : on lui donne la phrase courte dite par
la narratrice Qwen (voix inventée, libre de droits), pour garder une voix cohérente sans cloner personne de réel.
Usage : python ming.py <dossier du dépôt Ming-3.0-tts> <dossier des poids>"""
import os, sys, time
depot, poids = sys.argv[1], sys.argv[2]
sys.path.insert(0, depot)
import torch
torch.set_num_threads(os.cpu_count() or 4)
from ming_tts import MingTTS

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath("out/voix"); os.makedirs(OUT, exist_ok=True)
TEXTE = open(os.path.join(ICI, "texte.txt"), encoding="utf-8").read().strip()
REF_TXT = open(os.path.join(ICI, "reference.txt"), encoding="utf-8").read().strip()
model = MingTTS(poids)
for nom, num in (("narratrice", 4), ("narrateur", 5)):
    ref = os.path.join(OUT, f"ref-{nom}.wav")
    if not os.path.exists(ref):
        print(f"pas de référence {ref}", flush=True); continue
    t0 = time.time()
    model.synthesize(task="MULTILINGUAL", text=TEXTE, language_id="French", prompt_wav_path=ref, prompt_text=REF_TXT,
                     use_spk_emb=True, output_path=os.path.join(OUT, f"{num}-ming-{nom}.wav"))
    print(f"{num}-ming-{nom}.wav en {time.time() - t0:.0f} s", flush=True)
