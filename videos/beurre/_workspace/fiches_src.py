"""Fiches bmo-studio-link de l'épisode beurre. Usage : python3 videos/beurre/_workspace/fiches_src.py <tag de la release vidéo> <credits.txt>"""
import json,subprocess,sys
tag,cred=sys.argv[1:3]
def credits():
    """Crédits condensés (description YouTube < 5 000 octets) : musique en une ligne, Pixabay sans liste (crédit facultatif)."""
    t=open(W+"06_publication_credits-resume.txt").read(); import re
    m=list(dict.fromkeys(re.findall(r'- "([^"]+)" Kevin',t)))
    c=[l for l in t.splitlines() if l.startswith(("- CC BY","- GFDL"))]
    return "Musique : Kevin MacLeod (incompetech.com), CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ : "+", ".join(m)+"\n\nImages Wikimedia Commons :\n"+"\n".join(c)+"\nEt Pixabay (licence Pixabay), domaine public. Liens de chaque image : release de la vidéo sur GitHub (omarbaouch/chaine-youtube)."
W="videos/beurre/_workspace/"; D=W+"publication/"
subprocess.run(["python3","scripts/credits_resume.py","beurre",cred,W+"06_publication_credits"],check=True)
desc=open(W+"06_publication_description.txt").read().replace("[CREDITS]",credits()).strip()
assert len(desc.encode())<5000,len(desc.encode())
R="https://github.com/omarbaouch/chaine-youtube/releases/download/"
tags=[x.strip() for x in open(W+"06_publication_tags.txt").read().split(",")]
PL="Le vrai prix — la série"
def ecrire(n,d): json.dump(d,open(D+n,"w"),ensure_ascii=False,indent=1); print(n)
ecrire("2026-12-15-video-beurre.json",{"chaine":"LEVRAIPRIX","video_url":f"{R}{tag}/beurre.mp4",
 "miniature_url":"https://raw.githubusercontent.com/omarbaouch/chaine-youtube/main/videos/beurre/_workspace/miniature_secours.jpg",
 "titre":"Pourquoi le beurre est si cher ?","description":desc,"tags":tags,"categorie":27,
 "commentaire":open(W+"06_publication_commentaire.txt").read().strip(),"publier_le":"2026-12-15T18:00:00+01:00","playlist":PL})
for i,(j,jour) in enumerate((("b1-litres","2026-12-16"),("b2-treize","2026-12-18"),("b3-divise","2026-12-20")),1):
    f=json.load(open(f"videos/_shorts/beurre/{j}.json"))
    ecrire(f"{jour}-short-{j}.json",{"chaine":"LEVRAIPRIX","video_url":f"{R}shorts-beurre/{j}.mp4","titre":f["titre"],
     "description":f"{f['titre'].replace(' #shorts','')}\n▶ L'épisode complet, qui touche quoi sur ta plaquette : LIEN_VIDEO\n\nSources :\n"+"\n".join("• "+s for s in f["sources"])
      +"\n\nVoix off générée par synthèse vocale.\n\nChaque semaine, le vrai prix d'un truc que tu achètes. Abonne-toi !",
     "tags":f["tags"],"categorie":27,"commentaire":f["commentaire"]+" L'épisode complet : LIEN_VIDEO","publier_le":f"{jour}T18:00:00+01:00","forcer_heure":True,"format":"short","playlist":PL})
