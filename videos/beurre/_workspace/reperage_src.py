import json,os
T={ # sujet: requêtes
"beurre1":["butter block knife cutting board","butter slice close up"],"beurre2":["butter dish breakfast table","butter curl"],
"beurre3":["butter package unwrapped","stick of butter wrapper"],"beurre4":["butter cubes bowl dark background","butter knife spreading bread"],
"tartine":["spreading butter on toast","bread and butter slice"],"poele":["butter melting in pan","melting butter skillet"],
"vache1":["dairy cow close up face","holstein cow looking camera"],"vache2":["cows grazing meadow summer","dairy cows pasture"],
"vache3":["cows barn feeding hay","dairy cattle barn stable"],"vache4":["cow herd farm aerial","large dairy farm"],
"traite1":["milking machine cow udder","milking cow"],"traite2":["milking parlour cows","rotary milking parlor"],
"eleveur1":["farmer with cows","farmer petting cow"],"eleveur2":["farmer walking barn","dairy farmer portrait"],
"lait1":["pouring milk glass","milk splash slow motion"],"lait2":["milk bottles glass row","milk bottle table"],
"lait3":["milk tank dairy farm","raw milk cooling tank"],"lait4":["milk can churn","pouring milk bucket farm"],
"camion":["milk tanker truck","milk truck collection"],"laiterie1":["dairy factory stainless steel tanks","dairy plant production"],
"laiterie2":["dairy processing workers","cheese factory vat milk"],"emballage":["butter production factory","butter packaging machine"],
"ecremeuse":["cream separator","milk centrifuge separator dairy"],"creme1":["whipping cream bowl mixer","pouring cream"],
"creme2":["sour cream bowl spoon","thick cream jar"],"baratte1":["butter churn","butter churning"],"baratte2":["making butter buttermilk","homemade butter kneading"],
"poudre1":["milk powder scoop","powdered milk"],"poudre2":["white powder falling spoon","flour sifting slow motion"],"sacs":["sacks of powder pallet warehouse","paper bags stacked warehouse"],
"balance1":["kitchen scale weighing","digital kitchen scale food"],"balance2":["antique balance scale","old scales weighing"],
"entrepot":["cold storage warehouse pallets","warehouse forklift boxes pallets"],"cargo":["container ship aerial sea","cargo ship containers"],
"rayon1":["supermarket dairy aisle refrigerator","supermarket fridge milk shelf"],"rayon2":["woman shopping supermarket dairy","hand taking product supermarket shelf"],
"rayon3":["supermarket shopping cart aisle","pushing shopping cart supermarket"],"rayon4":["supermarket price tags shelf","butter supermarket shelf"],
"caisse":["supermarket checkout conveyor belt","cashier scanning groceries"],"ticket":["grocery receipt hand","receipt supermarket bill"],
"euros1":["euro coins close up","counting euro coins"],"euros2":["euro coins stack table","cent coins euro"],"portem":["empty wallet hands","wallet euro coins hand"],
"bercy":["Ministère de l'Économie et des Finances Bercy","Bercy Paris ministère"],"bureau":["reading documents desk night","stack of papers desk"],
"magasin":["supermarché façade France","supermarket exterior Carrefour France"],"route":["country road sunrise farm","farm sunrise fog"],
"calendrier":["calendar pages turning","calendar 2025"],"miettes":["bread crumbs cutting board","crumbs table bread"],
"tracteur":["tractor feeding cows","hay bales tractor"],"bottes":["rubber boots puddle farm","rubber boots mud"],"famille":["family breakfast table bread","croissant butter breakfast"],
"journal":["reading newspaper coffee table","newspaper magazine coffee"],"employe":["supermarket employee stocking shelves","grocery worker stocking"],
}
k=list(T); n=7
for i in range(0,len(k),n):
    d=f"videos/beurre-rep-{i//n+1}"; os.makedirs(d,exist_ok=True)
    json.dump({"titre":os.path.basename(d),"scenes":[{"id":x,"texte":x,"recherche":T[x]} for x in k[i:i+n]]},open(d+"/montage.json","w"),ensure_ascii=False,indent=1)
print(len(k))
