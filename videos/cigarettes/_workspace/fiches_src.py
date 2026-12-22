#!/usr/bin/env python3
"""Fiches bmo-studio-link de l'épisode cigarettes et de ses 2 bandes-annonces.
Usage : python3 fiches_src.py <tag_release_rendu> [lien_youtube_episode]
Chapitres mesurés sur la timeline du rendu final (public/ep/cigarettes/props.json ou chapitres.json)."""
import json,os,sys
ICI=os.path.dirname(os.path.abspath(__file__))
tag=sys.argv[1]; lien=sys.argv[2] if len(sys.argv)>2 else "LIEN_EPISODE"
CH=json.load(open(ICI+"/chapitres.json"))  # {"T1":"0:00",...}
desc=open(ICI+"/06_publication_description.txt").read()
for k,v in CH.items(): desc=desc.replace("{"+k+"}",v)
cred=open(ICI+"/06_publication_credits-resume.txt").read().strip() if os.path.exists(ICI+"/06_publication_credits-resume.txt") else ""
desc=desc.replace("{CREDITS}",cred)
assert len(desc)<5000,len(desc)
tags=[t.strip() for t in open(ICI+"/06_publication_tags.txt").read().split(",") if t.strip()]
titre=open(ICI+"/06_publication_titre.txt").read().splitlines()[0].strip()
O=os.path.join(ICI,"publication"); os.makedirs(O,exist_ok=True)
base=f"https://github.com/omarbaouch/chaine-youtube/releases/download/{tag}"
ep={"chaine":"LEVRAIPRIX","video_url":f"{base}/cigarettes.mp4",
 "miniature_url":"https://raw.githubusercontent.com/omarbaouch/chaine-youtube/main/videos/cigarettes/_workspace/miniature_secours.jpg",
 "titre":titre,"description":desc,"tags":tags,"categorie":27,
 "commentaire":open(ICI+"/06_publication_commentaire.txt").read().strip(),
 "publier_le":"2026-12-22T18:00:00+01:00","playlist":"Le vrai prix — la série"}
json.dump(ep,open(O+"/2026-12-22-video-cigarettes.json","w"),ensure_ascii=False,indent=1)
FIN="Chaque semaine, le vrai prix d'un truc que tu achètes. Abonne-toi !"
for sid,date,acc in (("s1-buraliste","2026-12-25","Qui touche les 50 centimes de la hausse ?"),("s2-hausse","2026-12-27","Qui garde les 50 centimes de plus ?")):
    f=json.load(open(os.path.join(ICI,"..","..","_shorts","cigarettes",sid+".json")))
    d=(f["titre"].replace(" #shorts","")+"\n▶ "+acc+" L'épisode complet : "+lien+"\n"
       +"Sources : "+" ; ".join(f["sources"])+"\nArrêter de fumer : Tabac info service, 39 89.\nVoix off générée par synthèse vocale.\n"+FIN)
    s={"chaine":"LEVRAIPRIX","video_url":f"https://github.com/omarbaouch/chaine-youtube/releases/download/shorts-cigarettes/{sid}.mp4",
       "titre":f["titre"],"description":d,"tags":f["tags"],"categorie":27,
       "commentaire":f["commentaire"]+" L'épisode complet : "+lien,
       "publier_le":f"{date}T18:00:00+01:00","forcer_heure":True,"format":"short","playlist":"Le vrai prix — la série"}
    json.dump(s,open(f"{O}/{date}-short-{sid}.json","w"),ensure_ascii=False,indent=1)
print(sorted(os.listdir(O)))
