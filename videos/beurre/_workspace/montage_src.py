#!/usr/bin/env python3
"""Fabrique episodes/beurre/montage.json : plans.json (texte vérifié) + images choisies à l'œil sur les planches de repérage + couches."""
import json,os,glob
ICI=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(ICI,"..","..","..")
P=json.load(open(ICI+"/plans.json"))
CAND=json.load(open(ICI+"/candidats.json"))
def ref(k):
    s,c=k.split(":"); return next(x["ref"] for x in CAND[s] if x["code"]==c)
T={p["id"]:p["texte"] for p in P}; SRC={p["id"]:p["source"] for p in P}
SEG=json.load(open(ICI+"/voix_segments.json"))
def t(i,mot):
    """Seconde (dans le plan) où la voix dit `mot`, d'après les segments réels de la voix n°2."""
    for g in SEG[i]:
        k=g["texte"].lower().find(mot.lower())
        if k>=0: return round(0.06+(g["debut"]+(g["fin"]-g["debut"])*k/len(g["texte"]))/0.93,2)
    raise SystemExit((i,mot))
def mots(x,a=0.2,pos="haut",h=None): return {"type":"mots","texte":x,"position":pos,"a":a,"fond":True,"taille":190 if pos=="centre" else 120,**({"heros":h} if h else {})}
def rush(m,**k): return {"format":"rush","m":m,**k}
def punch(i,x,mot): return {"a":t(i,mot),"texte":x}
def ep(m,lab,sch,cote="gauche",**k): return {"format":"ecran_partage","m":m,"etiquette_schema":lab,"schema":sch,"cote":cote,**k}
def sc(lab,sch,m=None,**k): return {"format":"schema","m":m,"etiquette_schema":lab,"schema":sch,**k}
def mos(*ms,**k): return {"format":"mosaique","ms":ms,**k}
def ch(v,leg,**k): return {"type":"chiffre","valeur":v,"legende":leg,**k}
def cmp(ti,a,va,b,vb,u,d,h="b",**k): return {"type":"comparaison","titre":ti,"unite":u,"decimales":d,"heros":h,"a":{"label":a,"valeur":va},"b":{"label":b,"valeur":vb},**k}
def li(ti,*e,**k): return {"type":"liste","titre":ti,"elements":[dict(zip(("texte","valeur","heros"),x)) for x in e],**k}
def dv(q,*c): return {"type":"devine","question":q,"choix":list(c),"secondes":0}
def de(ti,*e): return {"type":"decomposition","titre":ti,"total":2.59,"unite":" €","decimales":2,"parts":[dict(zip(("label","valeur","heros"),x)) for x in e]}
pr=lambda a:{"type":"processus","titre":"Du lait au beurre","etapes":["Centrifuger","Pasteuriser","Baratter"],"actif":a}
X={
"p001":rush("beurre3:I1",couches=[{**mots("63 %",-0.3,"centre","63 %"),"taille":330}],sons=[{"nom":"impact","a":0.03,"volume":0.45}],zoom="avant"),
"p002":rush("lait1:V3",surtitre="Hors taxes · année 2025"),
"p003":rush("b5:C2",surtitre="Juillet 2025 → février 2026"),
"p004":rush("b5:C6",punch=punch("p004","÷ 2","divisé")),
"p005":mos("caisse:I5","vache1:V1"),
"p006":rush("traite1:I1",couches=[mots("QUI TOUCHE L'ARGENT ?",1.4,"haut","L'ARGENT")]),
"p007":rush("vache3:V1"),
"p008":rush("rayon1:I3",surtitre="Une plaquette de 250 g"),
"p009":rush("b6:C2",punch=punch("p009","2,59 €","deux euros")),
"p010":ep("b6:C7","Ta plaquette à 2,59 €",de("",("Gras du lait",1.54,True),("Tout le reste",1.05))),
"p011":rush("l1:I4"),"p012":rush("eleveur1:I7",surtitre="L'éleveur gagne tout ça ?"),
"p013":rush("y1:V2",surtitre="Il vend du lait entier"),
"p014":mos("b9:I7","famille:C4"),"p015":rush("b5:C4"),
"p016":rush("l2:I7",couches=[mots("COMBIEN DE LITRES ?",0.3,"haut","LITRES")]),
"p017":sc("À toi de jouer",dv("Combien de lait pour une plaquette ?","1 litre","3 litres","Plus de 5"),m="l1:I2"),
"p018":rush("l2:I1"),
"p019":ep("l2:I8","Le lait d'une plaquette",ch(5.5,"pour 250 g de beurre",decimales=1,suffixe=" litres",prefixe="≈ ",revele_a=0.1)),
"p020":rush("traite1:I2",surtitre="Dans la salle de traite"),
"p021":mos(("camion:C8","La collecte"),("l1:V7","Le lait")),
"p022":ep("e1:C1","La fabrication",pr(0)),
"p023":rush("e1:C2",surtitre="L'écrémeuse : deux sorties"),
"p024":rush("c1:C1",punch=punch("p024","≈ 500 À 700 G","gros bol")),
"p025":ep("m6:C2","La fabrication",pr(1)),
"p026":mos(("baratte1:C3","Baratte en inox"),("baratte1:C5","Baratte en bois")),
"p027":rush("e2:C1"),
"p028":ep("baratte2:I1","Dans la baratte",li("",("Le gras","→ beurre",True),("Le liquide","→ babeurre"))),
"p029":rush("baratte1:I1"),
"p030":ep("b5:C3","Ce qu'il y a dedans",ch(82,"de matière grasse",suffixe=" %",comparaison="+ environ 16 % d'eau",revele_a=0.1),cote="droite"),
"p031":rush("y1:V1"),"p032":rush("lait1:V2",surtitre="Le lait écrémé"),
"p033":rush("p1:C2",surtitre="Lait en poudre"),
"p034":sc("Avec 5,5 litres de lait",cmp("",  "Ta plaquette de beurre",250,"Poudre de lait écrémé (environ)",510," g",0),m="l1:I7"),
"p035":rush("balance2:I1",punch=punch("p035","× 2","deux")),
"p036":mos(("b6:C4","Le beurre"),("p1:C8","La poudre")),
"p037":rush("p1:I2"),"p038":rush("entrepot:V7"),
"p039":rush("b8:C2",surtitre="Juillet 2025 · le sommet de l'année"),
"p040":sc("Le beurre en gros",ch(7640,"la tonne de beurre",suffixe=" €",revele_a=0.2),m="entrepot:V5"),
"p041":ep("b7:C5","Le beurre en gros",ch(1.91,"pour 250 g",decimales=2,suffixe=" €",revele_a=t("p041","un euro"))),
"p042":rush("b5:C5",surtitre="Sans marque · sans magasin · sans taxe"),
"p043":rush("rayon3:V3"),
"p044":rush("b6:C5",punch=punch("p044","− 5,6 %","moins"),surtitre="Beurre doux, volumes 2025"),
"p045":rush("rayon3:C7"),
"p046":ep("b6:I2","Depuis 2021",ch(70,"le gras, par plaquette",prefixe="+ ",suffixe=" c",revele_a=t("p046","soixante"))),
"p047":sc("Depuis 2021, par plaquette",cmp("","Hausse du gras du lait (environ)",0.70,"Hausse du prix en rayon (environ)",0.70," €",2),m="beurre4:I1"),
"p048":rush("poele:V2"),"p049":rush("w6:C2"),
"p050":rush("b6:C3",surtitre="Début février 2026",couches=[{**mots("?",1.6,"centre","?"),"taille":260}]),
"p051":ep("euros2:I6","Le beurre en gros",ch(0.95,"pour 250 g · février 2026",decimales=2,suffixe=" €",comparaison="Contre 1,91 € en juillet 2025",revele_a=0.1)),
"p052":rush("journal:I1",surtitre="3 éléments relevés par Réussir"),
"p053":mos(("camion:C7","1 · Plus de lait"),("laiterie1:I1","2 · Plus de beurre")),
"p054":rush("cargo:V2",surtitre="3 · Le beurre américain"),
"p055":rush("vache4:V5"),"p056":rush("vache1:V6",surtitre="Août 2026 : ≈ 4 200 € la tonne"),
"p057":rush("y2:C1"),
"p058":ep("b6:C1","Ta plaquette à 2,59 €",de("",("Gras du lait",1.54),("Qui d'autre ?",1.05,True))),
"p059":rush("bercy:C7",surtitre="Suspect n° 1 : l'État"),
"p060":sc("À toi de jouer",dv("Combien prend l'État ?","13 c","50 c","1 €"),m="euros1:I8"),
"p061":rush("ticket:I6"),
"p062":ep("ticket:I8","La part de l'État",ch(13,"de TVA par plaquette",suffixe=" c",comparaison="TVA à 5,5 %",revele_a=0.4)),
"p063":rush("miettes:V6"),
"p064":mos(("rayon4:I2","Suspect n° 2 : le magasin"),("m3:C3","N° 3 : la laiterie")),
"p065":ep("euros1:I7","Ce qu'ils se partagent",ch(0.91,"laiterie + magasin",decimales=2,suffixe=" €",revele_a=t("p065","quatre"))),
"p066":mos(("laiterie2:C2","L'usine"),("rayon1:C7","Le froid"),("camion:I2","Les camions")),
"p067":rush("b9:I8",couches=[mots("QUI PREND LE PLUS ?",0.6,"haut","LE PLUS")]),
"p068":rush("caisse:I6"),"p069":rush("bureau:I4",surtitre="Partage 2025 : non trouvé"),
"p070":rush("bureau:V1",surtitre="Dernier partage trouvé : 2023"),
"p071":sc("Marge brute par plaquette, 2023",cmp("","La laiterie",0.69,"Le magasin",0.36," €",2,"a"),m="rayon1:I4"),
"p072":rush("m6:C3"),"p073":rush("balance2:I3"),
"p074":ep("laiterie1:I2","Marge brute depuis 2021",ch(15,"les laiteries",prefixe="− ",suffixe=" c",comparaison="par plaquette",revele_a=t("p074","a perdu"))),
"p075":rush("rayon1:I5",punch=punch("p075","+ 12 CENTIMES","environ"),surtitre="Magasins : marge brute depuis 2021"),
"p076":sc("Marge brute depuis 2021, par plaquette",li("",("Laiteries","− 15 c"),("Magasins","+ 12 c",True)),m="rayon4:I5"),
"p077":rush("rayon1:C8",surtitre="Marge brute : avant les frais"),
"p078":rush("rayon3:C6"),"p079":rush("ticket:I5",couches=[mots("ET TON TICKET ?",1.6,"haut","TICKET")]),
"p080":rush("bureau:V2"),"p081":rush("rayon1:C5",surtitre="Rayon 2026 : aucun relevé public trouvé"),
"p082":rush("caisse:I3"),"p083":mos("ticket:I2","b6:C8"),
"p084":rush("calendrier:I3",surtitre="2025 contre 2024"),
"p085":rush("b5:C1",punch=punch("p085","+ 18,4 %","dix-huit")),
"p086":ep("b5:C7","2025 contre 2024",cmp("","Beurre en gros",18.4,"Plaquette en rayon",5.8," %",1,"b")),
"p087":rush("poele:I2"),
"p088":rush("f1:I7",couches=[mots("ET L'ÉLEVEUR ?",1.8,"haut","L'ÉLEVEUR")]),
"p089":rush("route:V7"),"p090":rush("traite2:C2"),"p091":rush("w1:C6"),
"p092":sc("À toi de jouer",dv("Et le lait payé à l'éleveur ?","+ 18 %","+ 10 %","+ 5 %"),m="f3:I7"),
"p093":rush("p1:C1",surtitre="La poudre de lait"),
"p094":ep("balance2:I7","2025 contre 2024",li("",("Beurre en gros","+ 18,4 %"),("Poudre de lait","− 6 %",True))),
"p095":rush("lait4:I8",surtitre="Beurre et poudre pèsent sur le prix du lait"),
"p096":rush("vache3:V8",surtitre="Juillet 2026"),
"p097":ep("lait4:I4","Avec 1 000 litres de lait",ch(187,"de beurre, en gros",prefixe="≈ ",suffixe=" €",revele_a=t("p097","cent quatre"))),
"p098":rush("p1:C4",punch=punch("p098","≈ 253 € DE POUDRE","deux cent")),
"p099":sc("Avec 1 000 litres de lait, juillet 2026",cmp("","Beurre (en gros)",187,"Poudre (en gros, avant frais)",253," €",0),m="f2:I1"),
"p100":rush("traite1:I3",couches=[mots("?",0.3,"centre","?")]),
"p101":rush("f3:I6",punch=punch("p101","OUI, MAIS AMORTI","mais"),sons=[{"nom":"impact","a":0.1,"volume":0.45}]),
"p102":sc("2025 contre 2024",cmp("","Le beurre en gros",18.4,"Le lait payé à l'éleveur",5.3," %",1),m="f3:I8"),
"p103":rush("bottes:V1"),
"p104":rush("poele:C1",punch=punch("p104","÷ 2","a perdu"),surtitre="Beurre en gros, juillet 2025 → février 2026"),
"p105":rush("f4:I3",punch=punch("p105","− 11 %","onze"),surtitre="Lait : sept. 2025 → févr. 2026"),
"p106":rush("lait1:I1",surtitre="5,5 litres pour une plaquette"),
"p107":rush("euros2:C1",couches=[mots("? €",1.6,"centre","? €")]),
"p108":sc("Moyennes 2025",cmp("","La plaquette au magasin",2.59,"Le lait qu'il a fallu (environ)",2.86," €",2),m="l1:I3"),
"p109":rush("b6:C6",surtitre="1 plaquette + 500 g de poudre"),
"p110":rush("w4:C9"),
"p111":rush("lait3:I1",punch=punch("p111","448 €","environ"),surtitre="Juillet 2026 · 1 000 litres, lait conventionnel"),
"p112":rush("vache3:I1",punch=punch("p112","482 €","quatre cent"),surtitre="Dernier coût moyen trouvé, aides déduites"),
"p113":ep("portem:I1","1 000 litres (périodes différentes)",cmp("","Coût moyen",482,"Payé, juillet 2026",448," €",0)),
"p114":rush("f1:I8"),"p115":rush("rayon4:C4",surtitre="1 · Le prix au kilo"),
"p116":rush("b10:I2",surtitre="2 · Le taux de gras",punch=punch("p116","82 %","quatre-vingt-deux")),
"p117":ep("b10:I4","Le taux de gras",li("",("Beurre","82 %",True),("Allégé","60-62 %"),("Léger","39-41 %"))),
"p118":rush("b10:I7",couches=[{**mots("63 % DU PRIX",t("p118","le gras"),"centre","63 % DU PRIX"),"taille":190}],surtitre="Abonne-toi",respiration=1.2),
}
PA={"p050":0.6,"p100":0.5,"p107":0.6}
PARTIES={}
scenes=[]; prec=None; vus={}
for p in P:
    i=p["id"]; x=dict(X[i]); s={"id":i,"format":x.pop("format"),"texte":p["texte"],"ambiance":p["ambiance"]}
    m=x.pop("m",None); ms=x.pop("ms",None)
    if m: s["media_ref"]=ref(m)
    if ms: s["medias"]=[{"media_ref":ref(k if isinstance(k,str) else k[0]),**({} if isinstance(k,str) else {"legende":k[1]})} for k in ms]
    for r in ([s["media_ref"]] if m else [])+[z["media_ref"] for z in s.get("medias",[])]:
        if r in vus: print("DOUBLON",r,vus[r],i)
        vus[r]=i
    s.update(x)
    if p["source"]:
        if "schema" in s and s["schema"]["type"] not in ("devine","processus"): s["schema"]["source"]=p["source"]
        else: s.setdefault("couches",[]).append({"type":"source","texte":p["source"],"a":0.2})
    if i in PA: s["pause_apres"]=PA[i]
    s["avant_voix"]=0.03 if i=="p001" else 0.06
    fin=p["texte"][-1]; nx=P[P.index(p)+1] if i!="p118" else None
    change=nx is not None and nx["ambiance"]!=p["ambiance"]
    s.setdefault("respiration",0.08 if fin=="," else 0.1 if fin=="…" else 0.8 if change else 0.5 if fin=="?" else 0.34)
    scenes.append(s)
amb=["suspense","tension","colere","emerveillement","humour","revelation","espoir"]
J=json.load(open(R+"/episodes/jouets/montage.json"))
J["voix"]={"moteur":"qwen","vitesse":0.93}
M={"titre":"Pourquoi le beurre est si cher ?",**{k:J[k] for k in ("format","transition_defaut","duree_transition","voix","musique","etalonnage","grain","sous_titres","respiration")},
 "musiques":{a:J["musiques"][a] for a in amb},"musiques_titres":{a:J["musiques_titres"][a] for a in amb},"scenes":scenes}
json.dump(M,open(R+"/episodes/beurre/montage.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(len(scenes),Counter(s["format"] for s in scenes),len(vus),"médias, Commons:",sum(r.startswith("wc") for r in vus),"vidéos:",sum(r.startswith("pv") for r in vus))
