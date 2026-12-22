#!/usr/bin/env python3
"""Fabrique episodes/cigarettes/montage.json : plans.json (texte vérifié) + images choisies à l'œil sur les planches de repérage + couches.
Aucune marque à l'image (loi Évin) : planches regardées une par une, paquets à logo refusés."""
import json,os,glob
ICI=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(ICI,"..","..","..")
P=json.load(open(ICI+"/plans.json"))
CAND=json.load(open(ICI+"/candidats.json"))
def ref(k):
    s,c=k.split(":"); return next(x["ref"] for x in CAND[s] if x["code"]==c)
SEG=json.load(open(ICI+"/voix_segments.json")) if os.path.exists(ICI+"/voix_segments.json") else {}
V=0.93
def t(i,mot):
    """Seconde (dans le plan) où la voix dit `mot` (segments réels de la voix n°2, sinon estimation au prorata des lettres)."""
    if i in SEG:
        for g in SEG[i]:
            k=g["texte"].lower().find(mot.lower())
            if k>=0: return round(0.06+(g["debut"]+(g["fin"]-g["debut"])*k/max(1,len(g["texte"])))/V,2)
    tx=next(p["texte"] for p in P if p["id"]==i); k=tx.lower().find(mot.lower())
    if k<0: raise SystemExit((i,mot))
    return round(0.06+k/14.5/V,2)
def mots(x,a=0.2,pos="haut",h=None,taille=None): return {"type":"mots","texte":x,"position":pos,"a":a,"fond":True,"taille":taille or (190 if pos=="centre" else 120),**({"heros":h} if h else {})}
def rush(m,**k): return {"format":"rush","m":m,**k}
def punch(i,x,mot): return {"a":t(i,mot),"texte":x}
def ep(m,lab,sch,cote="gauche",**k): return {"format":"ecran_partage","m":m,"etiquette_schema":lab,"schema":sch,"cote":cote,**k}
def sc(lab,sch,m=None,**k): return {"format":"schema","m":m,"etiquette_schema":lab,"schema":sch,**k}
def mos(*ms,**k): return {"format":"mosaique","ms":ms,**k}
def ch(v,leg,**k): return {"type":"chiffre","valeur":v,"legende":leg,**k}
def cmp(ti,a,va,b,vb,u,d,h="b",**k): return {"type":"comparaison","titre":ti,"unite":u,"decimales":d,"heros":h,"a":{"label":a,"valeur":va},"b":{"label":b,"valeur":vb},**k}
def li(ti,*e,**k): return {"type":"liste","titre":ti,"elements":[dict(zip(("texte","valeur","heros"),x)) for x in e],**k}
def dv(q,*c): return {"type":"devine","question":q,"choix":list(c),"secondes":0}
def de(ti,total,*e,d=2,u=" €"): return {"type":"decomposition","titre":ti,"total":total,"unite":u,"decimales":d,"parts":[dict(zip(("label","valeur","heros"),x)) for x in e]}
X={
# 1. Le ticket (0:00-0:35) : images réelles plein écran, chiffres sur pastille
"p001":rush("paquet1:I6",surtitre="Le paquet de cigarettes",couches=[{**mots("0,97 €",-0.3,"centre","0,97 €"),"taille":330}],sons=[{"nom":"impact","a":0.03,"volume":0.45}],zoom="avant"),
"p002":rush("tabacfr:I1",punch=punch("p002","1,39 €","un euro trente")),
"p003":rush("calendrier:I7",couches=[mots("+ 0,50 € : QUI LES TOUCHE ?",t("p003","cinquante"),"haut","QUI LES TOUCHE ?")]),
"p004":rush("centimes:I8",surtitre="0,97 € : pas un bénéfice"),
"p005":mos(("feuille2:I3","Le tabac"),("usine1:C3","L'usine"),("camion:V1","Les camions")),
"p006":rush("neutre:I7",couches=[mots("OÙ PARTENT LES 12,53 € ?",t("p006","Où"),"haut","12,53 €")]),
"p007":rush("bureau:I2",surtitre="Exemple officiel des Douanes · barème 2026",punch=punch("p007","13,50 €","Treize")),
"p008":rush("tabacfr:I6",surtitre="Béatrice Fréchou, buraliste en Ariège"),
# 2. L'État
"p009":rush("assemblee:I1",couches=[mots("L'ÉTAT PREND COMBIEN ?",0.6,"haut","COMBIEN ?")]),
"p010":sc("À toi de jouer",dv("Sur 13,50 €, l'État prend…","6 €","9 €","11 € ou +"),m="euros2:I7"),
"p011":rush("ticket:I3"),
"p012":ep("euros2:I6","Ton paquet à 13,50 €",ch(11.14,"pour l'État, barème 2026",decimales=2,suffixe=" €",comparaison="82,5 % du prix",revele_a=0.1)),
"p013":rush("euros2:V3",punch=punch("p013","8 € SUR 10","huit")),
"p014":sc("Taxe n° 1 : la part fixe",ch(1.47,"par paquet, quel que soit le prix",decimales=2,suffixe=" €",revele_a=t("p014","un euro"))),
"p015":rush("tabacfr:C1",punch=punch("p015","+ 55 % DU PRIX","cinquante-cinq")),
"p016":rush("comptoir:I8",surtitre="TVA : 1/6 du prix final"),
"p017":rush("ticket:I7",couches=[mots("TVA SUR LA TAXE",t("p017","T V A"),"haut","SUR LA TAXE")]),
"p018":ep("cig1:C3","Ton paquet à 13,50 €",de("",13.5,("Taxe tabac",8.89,True),("TVA",2.25),("Buraliste",1.39),("Fabricant",0.97))),
"p019":rush("telephone:V4",surtitre="11,40 € ?"),
"p020":rush("centimes:V5",surtitre="11,14 € + 0,26 € reversés par le buraliste = 11,40 €"),
# 3. Le buraliste
"p021":rush("euros1:I8",couches=[mots("RICHE ?",0.8,"centre","RICHE ?")]),
"p022":rush("euros1:V2"),
"p023":rush("comptoir:I6"),
"p024":ep("euros1:I7","Sa remise",ch(10.29,"du prix du paquet",decimales=2,suffixe=" %",comparaison="= 1,39 € sur 13,50 €",revele_a=t("p024","dix virgule"))),
"p025":rush("journal:C4",surtitre="Droit de licence : 1,78 %"),
"p026":rush("centimes:I2",punch=punch("p026","NET : 1,13 €","un euro treize"),surtitre="+ cotisation retraite : 0,16 %"),
"p027":mos(("comptoir:I3","Le loyer"),("ticket:C6","Les factures")),
"p028":rush("bureau:I7",couches=[mots("NET APRÈS FRAIS : NON PUBLIÉ",t("p028","Personne"),"haut","NON PUBLIÉ")]),
"p029":rush("portem:I6",punch=punch("p029","1,13 € / PAQUET","Un euro")),
"p030":rush("tabacfr:C3"),
"p031":ep("tabacfr:C2","Les buralistes",ch(32850,"en France en 2002",revele_a=t("p031","trente-deux"))),
"p032":sc("À toi de jouer",dv("Et en 2025 ?","28 000","22 000","15 000"),m="rue:I7"),
"p033":rush("rue:V1"),
"p034":rush("rue:C7",punch=punch("p034","− 1 SUR 3","Un bureau"),surtitre="2025 : ≈ 22 800 buralistes"),
"p035":rush("euros1:V4",surtitre="Remise : 8 % → 10,29 %"),
"p036":rush("casse:I7"),
"p037":rush("rue:C5",surtitre="Chiffre de la profession : 22 500"),
"p038":rush("comptoir2:I5",surtitre="Béatrice, buraliste en Ariège"),
"p039":rush("journal:V2",surtitre="La Gazette France, 07/09/2026",couches=[mots("LA CLÉ : SE DIVERSIFIER",t("p039","la clé"),"haut","SE DIVERSIFIER")]),
"p040":rush("comptoir:I2"),
# 4. Le fabricant
"p041":rush("entrepot:I8",couches=[mots("LE FABRICANT ?",1.4,"haut","FABRICANT ?")]),
"p042":rush("champ:I2",zoom="avant"),
"p043":mos(("planteur:C2","La cueillette"),("feuille2:I1","Le séchage")),
"p044":rush("rouler:C1",surtitre="Hacher · rouler · couper · emballer"),
"p045":rush("usine2:V2"),
"p046":ep("euros1:I2","Il reste au fabricant",ch(0.97,"tabac, usine, transport, bénéfice",decimales=2,suffixe=" €",revele_a=0.1)),
"p047":sc("Ton paquet à 13,50 €",de("",13.5,("Taxe tabac",8.89),("TVA",2.25),("Buraliste",1.39),("Fabricant ≈ 7 %",0.97,True)),m="feuille2:I4"),
"p048":rush("cig1:I7",couches=[mots("COÛT DE FABRICATION : NON PUBLIÉ",t("p048","Je n'ai"),"haut","NON PUBLIÉ")]),
"p049":rush("entrepot:V7"),
"p050":rush("entrepot:V1",punch=punch("p050","23 MILLIARDS","vingt-trois"),surtitre="Cigarettes vendues par les buralistes, 2025"),
"p051":rush("camion:C6",surtitre="Plus d'un milliard de paquets"),
"p052":rush("paquet1:I3",couches=[mots("11,50 €",t("p052","onze euros"),"centre","11,50 €")]),
"p053":rush("euros1:C6",punch=punch("p053","0,61 €","soixante")),
"p054":sc("Ce qui reste au fabricant",cmp("","Paquet à 11,50 €",0.61,"Paquet à 13,50 €",0.97," €",2),m="cendrier:C1"),
"p055":rush("cendrier:V6"),
# 5. L'État encaisse… et paie
"p056":rush("assemblee:C7",couches=[mots("DES MILLIARDS ?",t("p056","milliards"),"haut","MILLIARDS ?")]),
"p057":rush("assemblee:I3",couches=[mots("COMBIEN PAR AN ?",t("p057","Combien"),"haut","PAR AN ?")]),
"p058":sc("À toi de jouer",dv("La taxe tabac rapporte, par an…","5 milliards","13 milliards","40 milliards"),m="euros2:I2"),
"p059":rush("rue:V4"),
"p060":rush("euros2:V6",punch=punch("p060","12,74 MILLIARDS","Douze"),surtitre="Taxe tabac, 2025"),
"p061":rush("ticket:I5",surtitre="+ la TVA"),
"p062":rush("casse:I3"),
"p063":rush("hopital:I2"),
"p064":rush("hopital:C5",punch=punch("p064","156 MILLIARDS","cent cinquante"),surtitre="Coût social du tabac, année 2019"),
"p065":sc("Taxes contre coût social",cmp("","Taxe tabac (2025)",12.74,"Coût social (2019)",156," Md €",0),m="hopital:I5"),
"p066":rush("medecin:I5",surtitre="Coût social ≠ coût pour l'État"),
"p067":rush("poumons:V1"),
"p068":ep("poumons:I1","Décès liés au tabac, 2023",ch(68000,"plus de",prefixe="> ",comparaison="11 % des décès en France",revele_a=0.1)),
"p069":rush("rue:I1",punch=punch("p069","− 4 MILLIONS","quatre millions")),
"p070":rush("rue:C8",surtitre="Fumeurs quotidiens, 18-75 ans, 2024"),
"p071":sc("Fumeurs quotidiens (18-75 ans)",cmp("","2021",25,"2024",18," %",0),m="rue:V8"),
"p072":rush("hausse:I5"),
# 6. L'escalier des prix
"p073":rush("calendrier:I2",couches=[mots("EN 2000 ?",0.8,"haut","2000 ?")]),
"p074":sc("À toi de jouer",dv("En 2000, le paquet coûtait…","3 €","5 €","7 €"),m="euros1:I3"),
"p075":rush("francs:I3"),
"p076":ep("tirelire:I1","En 2000 (converti en euros)",ch(3.20,"le paquet le plus vendu",decimales=2,suffixe=" €",comparaison="¼ du prix d'aujourd'hui",revele_a=0.1)),
"p077":rush("calendrier:I5",punch=punch("p077","14 €","quatorze")),
"p078":rush("hausse:V8",punch=punch("p078","× 4,4","Quatre virgule")),
"p079":rush("calendrier:V6",surtitre="2027 : 1er fév. · 1er mars · 1er juin · 1er sept. · 1er nov."),
"p080":rush("assemblee:C2"),
"p081":rush("euros2:V8",punch=punch("p081","14,35 MILLIARDS","quatorze"),surtitre="Taxe tabac, 2020"),
"p082":rush("euros2:V4",surtitre="2025 : 12,74 Md € (− 1,6 Md)"),
"p083":sc("Tabac vendu, 2025 contre 2024",ch(8,"de tabac vendu en moins, en un an",prefixe="− ",suffixe=" %",revele_a=t("p083","Huit")),m="neutre:C3"),
"p084":rush("douane2:C5"),
"p085":rush("douane2:C1",punch=punch("p085","17,7 %","dix-huit"),surtitre="Tabac fumé en France hors taxes françaises, 2023"),
"p086":sc("Le manque pour l'État",ch(4.3,"de taxes en moins (estimation)",prefixe="− ",suffixe=" Md €",decimales=1,revele_a=t("p086","quatre milliards")),m="douane2:C8"),
"p087":rush("casse:I6",couches=[mots("QUI DÉCIDE ?",t("p087","qui décide"),"haut","QUI DÉCIDE ?")]),
"p088":mos(("usine2:I1","Le fabricant propose"),("douane1:I1","Les Douanes valident")),
"p089":sc("1er janvier 2027, selon la presse",ch(286,"références de cigarettes en hausse",revele_a=t("p089","deux cent")),m="neutre2:C7"),
"p090":sc("Au 1er janvier (selon la presse)",li("",("Références en hausse","286 / 441",True),("Références en baisse","0"),("Hausse moyenne","+ 0,28 €")),m="cendrier:I4"),
"p091":rush("journal:C2",surtitre="Arrêté du 25/11/2026 · Journal officiel du 04/12/2026"),
"p092":rush("hausse:I4",punch=punch("p092","JUSQU'À + 1,40 €","un euro quarante")),
"p093":ep("cendrier:I5","Notre paquet",ch(14,"au 1er janvier, selon la presse",decimales=2,suffixe=" €",comparaison="contre 13,50 € aujourd'hui",revele_a=t("p093","quatorze"))),
"p094":rush("calendrier:V2",punch=punch("p094","+ 182,50 € / AN","Cent quatre")),
"p095":rush("centimes:I4",couches=[mots("0,50 € : QUI ?",t("p095","L'État"),"haut","QUI ?")]),
# 7. La réponse
"p096":rush("journal:C5",surtitre="Barème 2027 : pas encore publié"),
"p097":rush("bureau:I5",surtitre="Calcul avec le barème 2026 (Douanes, 05/01/2026)"),
"p098":rush("bureau:V3",surtitre="Le barème 2027 sera publié en janvier"),
"p099":sc("Sur les 50 centimes",li("",("TVA","8 c"),("Taxe tabac","27,5 c",True)),m="centimes:V2"),
"p100":ep("euros2:V2","Sur les 50 centimes",ch(36,"pour l'État",suffixe=" c",comparaison="la part fixe ne bouge pas",revele_a=t("p100","trente-six")),sons=[{"nom":"impact","a":t("p100","trente-six"),"volume":0.4}]),
"p101":ep("comptoir:I1","Sur les 50 centimes",ch(5,"pour le buraliste",suffixe=" c",comparaison="4 c une fois reversé ce qu'il doit",revele_a=t("p101","Cinq")),cote="droite"),
"p102":ep("usine1:I1","Sur les 50 centimes",ch(9,"pour le fabricant",suffixe=" c",comparaison="presque 2 × le buraliste",revele_a=t("p102","Neuf"))),
"p103":rush("tirelire:V2",surtitre="Béatrice : 4 c sur 50 (avant ses frais)"),
"p104":rush("tirelire:I5",punch=punch("p104","5 110 € / AN","cinq mille")),
"p105":rush("telephone:I3",couches=[mots("TABAC INFO SERVICE : 39 89",0.4,"haut","39 89")]),
"p106":rush("journal:I8",surtitre="Abonne-toi",couches=[mots("MARDI PROCHAIN : LE LIVRE",0.6,"centre","LE LIVRE",taille=150)],respiration=1.2),
}
SUB=json.load(open(ICI+"/substitutions.json")) if os.path.exists(ICI+"/substitutions.json") else {}
PA={"p011":0.6,"p059":0.6,"p075":0.5,"p099":0.6}
scenes=[]; vus={}
for p in P:
    i=p["id"]; x=dict(X[i]); s={"id":i,"format":x.pop("format"),"texte":p["texte"],"ambiance":p["ambiance"]}
    m=x.pop("m",None); ms=x.pop("ms",None)
    if m: m=SUB.get(m,m); s["media_ref"]=ref(m)
    if ms: s["medias"]=[{"media_ref":ref(SUB.get(k,k) if isinstance(k,str) else SUB.get(k[0],k[0])),**({} if isinstance(k,str) else {"legende":k[1]})} for k in ms]
    for r in ([s["media_ref"]] if m else [])+[z["media_ref"] for z in s.get("medias",[])]:
        if r in vus: print("DOUBLON",r,vus[r],i)
        vus[r]=i
    s.update(x)
    if p["source"]:
        if "schema" in s and s["schema"]["type"] not in ("devine","processus"): s["schema"]["source"]=p["source"]
        else: s.setdefault("couches",[]).append({"type":"source","texte":p["source"],"a":0.2})
    if i in PA: s["pause_apres"]=PA[i]
    s["avant_voix"]=0.03 if i=="p001" else 0.06
    fin=p["texte"][-1]; k=P.index(p); nx=P[k+1] if k+1<len(P) else None
    change=nx is not None and nx["ambiance"]!=p["ambiance"]
    s.setdefault("respiration",0.08 if fin=="," else 0.1 if fin=="…" else 0.8 if change else 0.5 if fin=="?" else 0.34)
    scenes.append(s)
amb=["suspense","tension","colere","emerveillement","humour","revelation","espoir"]
B=json.load(open(R+"/episodes/beurre/montage.json"))
M={"titre":"Prix des cigarettes 2027 : qui touche quoi ?",**{k:B[k] for k in ("format","transition_defaut","duree_transition","voix","musique","etalonnage","grain","sous_titres","respiration")},
 "musiques":{a:B["musiques"][a] for a in amb},"musiques_titres":{a:B["musiques_titres"][a] for a in amb},"scenes":scenes}
json.dump(M,open(R+"/episodes/cigarettes/montage.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(len(scenes),Counter(s["format"] for s in scenes),len(vus),"médias, Commons:",sum(r.startswith("wc") for r in vus),"vidéos:",sum(r.startswith("pv") for r in vus))
