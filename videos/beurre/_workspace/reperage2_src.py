import json,os
T={"b5":["butter","beurre plaquette"],"b6":["beurre demi-sel","butter block"],"b7":["sliced butter","butter stick"],"b8":["motte de beurre","butter packaging supermarket"],
"b9":["bread butter","butter croissant"],"b10":["butter knife","butter ball"],
"e1":["milk separator","écrémeuse"],"e2":["buttermaking","fabrication du beurre"],"e3":["Butterei","butter factory"],"e4":["creamery butter","butter making machine"],
"c1":["cream","crème fraîche"],"c2":["whipped cream","cream jar milk"],"p1":["milk powder","lait en poudre"],"p2":["flour bowl","flour heap hands"],"p3":["baking flour falling","white powder spoon"],
"l1":["milk","milk bottle"],"l2":["glass bottles milk","milk carton"],"l3":["milk jug pour","milk pouring dark"],
"f1":["farmer milking cow machine","salle de traite"],"f2":["éleveur vache laitière","dairy farmer"],"f3":["vache normande","vache Prim'Holstein"],"f4":["milk tank farm cooling","tank à lait"],
"y1":["laiterie","fromagerie usine"],"y2":["dairy","milk factory bottling"],"y3":["collecte du lait camion","milk tanker"]}
k=list(T)
for i in range(0,len(k),7):
    d=f"videos/beurre-rep-{9+i//7}"; os.makedirs(d,exist_ok=True)
    json.dump({"titre":d,"scenes":[{"id":x,"texte":x,"recherche":T[x]} for x in k[i:i+7]]},open(d+"/montage.json","w"),ensure_ascii=False,indent=1)
