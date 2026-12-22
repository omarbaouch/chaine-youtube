import json,os
T={ # sujet: requêtes (anglais/français, concrets)
"paquet1":["cigarette pack","pack of cigarettes table"],"paquet2":["cigarettes box close up","open cigarette pack"],
"neutre":["plain packaging cigarettes","paquet neutre cigarettes"],"cig1":["cigarettes close up macro","row of cigarettes"],
"cig2":["single cigarette white background","cigarette filter"],"cendrier":["ashtray cigarette butts","cigarette butts"],
"casse":["broken cigarette","quit smoking"],"fumee":["smoke black background","cigarette smoke close up"],
"tabac1":["bureau de tabac","tabac France"],"tabac2":["tobacconist shop","tobacco shop"],
"comptoir":["shop counter cash register","shopkeeper counter"],"tabacfr":["tabac presse façade","carotte tabac enseigne"],
"feuille1":["tobacco leaves","tobacco leaf close up"],"feuille2":["tobacco drying barn","drying tobacco leaves"],
"champ":["tobacco plantation","tobacco field"],"planteur":["tobacco farmer harvest","tobacco harvest"],
"usine1":["cigarette factory","cigarette manufacturing"],"usine2":["factory production line machine","packaging machine factory"],
"rouler":["rolling tobacco","tobacco shredded"],"entrepot":["logistics warehouse forklift","warehouse pallets boxes"],
"camion":["delivery truck highway","truck road europe"],"douane1":["douane française","customs officers France"],
"douane2":["customs seizure","cigarette smuggling"],"euros1":["euro coins close up","counting euro coins"],
"euros2":["euro banknotes","paying cash euro"],"centimes":["euro cent coins","one euro coin"],
"bercy":["Ministère de l'Économie et des Finances Bercy","Bercy Paris"],"assemblee":["Assemblée nationale hémicycle","Palais Bourbon"],
"hopital":["hospital corridor","hospital France"],"poumons":["lungs x-ray","doctor looking x-ray"],
"medecin":["doctor stethoscope","doctor patient consultation"],"secu":["carte vitale","health insurance card"],
"calendrier":["calendar january","calendar pages"],"nouvelan":["new year fireworks","new year 2027"],
"journal":["journal officiel","reading newspaper"],"ticket":["receipt hand","calculator bills"],
"tirelire":["piggy bank coins","saving money jar"],"portem":["empty wallet","wallet coins hand"],
"hausse":["price increase","rising arrow chart"],"rue":["paris street people walking","french street cafe terrace"],
"telephone":["phone call hand smartphone","calling phone"],"balance":["balance scale","scales weighing coins"],
"frontiere":["border crossing europe","border checkpoint"],"lycee":["teenagers street","young people walking city"],
"chiffres":["stock market numbers screen","financial data screen"],"bureau":["documents desk","stack of papers desk"],
"cigarette_main":["hand holding cigarette","cigarette between fingers"],"briquet":["lighter flame","lighting a cigarette"],
}
k=list(T); n=8
for i in range(0,len(k),n):
    d=f"videos/cig-rep-{i//n+1}"; os.makedirs(d,exist_ok=True)
    json.dump({"titre":os.path.basename(d),"scenes":[{"id":x,"texte":x,"recherche":T[x]} for x in k[i:i+n]]},open(d+"/montage.json","w"),ensure_ascii=False,indent=1)
print(len(k), (len(k)+n-1)//n)
