"""Test voix F (06/12/2026, demande d'Omar : « les voix doivent avoir beaucoup d'émotion »).
Qwen3-TTS VoiceDesign, même passage, mais la description impose une interprétation de conteur très expressive,
avec l'arc émotionnel du passage (intrigue → inquiétude → indignation → choc → mystère). Une seule prise par voix
(timbre stable). Produit 6-qwen-narratrice-emotion.wav et 7-qwen-narrateur-emotion.wav."""
import os, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

ICI = os.path.dirname(__file__)
OUT = "out/voix"; os.makedirs(OUT, exist_ok=True)
TEXTE = open(os.path.join(ICI, "texte.txt"), encoding="utf-8").read().strip()
torch.set_num_threads(os.cpu_count() or 4)
ARC = ("Interprétation de conteuse de documentaire YouTube, très expressive et habitée, jamais une lecture : "
       "commence intriguée et complice, à voix un peu basse ; pose les questions avec une vraie curiosité ; "
       "devient inquiète et pressante sur « l'électricité vient de s'envoler » ; appuie avec indignation sur "
       "« tu paies peut-être trop » ; ralentit et chuchote presque pour « Printemps deux mille vingt-quatre, dans les Yvelines » ; "
       "dit « Quatre mille euros » avec un choc sincère, après un silence ; finit sur un ton de mystère inquiétant. "
       "Pauses dramatiques, variations de rythme et de hauteur marquées.")
VOIX = {
    "narratrice": "Voix de femme française d'une trentaine d'années, accent parisien neutre, chaleureuse. " + ARC,
    "narrateur": "Voix d'homme français d'une trentaine d'années, accent neutre, grave et chaleureuse. " + ARC.replace("conteuse", "conteur").replace("intriguée", "intrigué").replace("inquiète", "inquiet"),
}
try:
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu",
                                          dtype=torch.float32, attn_implementation="sdpa")
except TypeError:
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
for i, (nom, desc) in enumerate(VOIX.items()):
    t0 = time.time()
    wavs, sr = model.generate_voice_design(text=TEXTE, language="French", instruct=desc)
    f = f"{i + 6}-qwen-{nom}-emotion.wav"
    sf.write(os.path.join(OUT, f), wavs[0], sr)
    print(f"{f} : {len(wavs[0]) / sr:.1f} s en {time.time() - t0:.0f} s", flush=True)
