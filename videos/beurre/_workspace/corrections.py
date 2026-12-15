import json,re
f='videos/beurre/_workspace/plans.json'; P=json.load(open(f)); D={p['id']:p for p in P}
def s(i,**k): 
    for a,b in k.items(): D[i][a]=b
C='Calcul d’après '
s('p041',source=C+'Réussir, 05/02/2026 (cotation Atla)'); s('p051',source=C+'Réussir, 05/02/2026 (cotation Atla)')
s('p112',texte="Le dernier coût moyen que j'ai trouvé, c'est quatre cent quatre-vingt-deux, aides déduites.",ecran='dernier coût trouvé : 482 € (aides déduites)')
s('p113',texte="Le lait de juillet était donc payé trente-quatre euros en dessous de ce repère.",ecran='- 34 € les 1 000 litres (périodes différentes)',source=C+'CNIEL et Pleinchamp, 22/09/2026')
s('p114',texte="Le beurre s'envole, le beurre s'écrase. Et cet été, le lait est passé sous ce repère.",source='CNIEL, via Pleinchamp, 22/09/2026')
s('p052',texte="Que s'est-il passé ? Dans la revue Réussir, on relève trois éléments.",ecran='3 éléments')
s('p055',texte="Tu te rends compte ? Du beurre américain peut peser jusque sur le marché européen.")
s('p062',texte="C'est treize centimes de TVA. Le beurre est taxé à cinq et demi pour cent.")
s('p071',texte="En marge brute, la laiterie gardait soixante-neuf centimes. Le magasin, trente-six.")
s('p080',texte="J'ai cherché longtemps. Et je vais être très honnête avec toi.")
s('p024',source=C+'INRAE, STLO Rennes'); s('p044',ecran='- 5,6 % en volume, 2025')
w=C+'WikiAgri (OFPM 2026)'
s('p046',ecran='+ 70 centimes depuis 2021',source=w); s('p047',ecran='+ 70 centimes aussi, depuis 2021',source=w)
s('p056',source='Pleinchamp, conjoncture août 2026')
s('p074',ecran='laiteries : - 15 c depuis 2021',source=w); s('p075',ecran='magasins : + 12 c depuis 2021',source=w)
s('p105',source=C+'FranceAgriMer, lait standard 38/32'); s('p111',source='Pleinchamp, 22/09/2026')
json.dump(P,open(f,'w'),ensure_ascii=False,indent=1)
g='videos/beurre/_workspace/02_scriptwriter_script.md'; t=open(g).read()
parts={}
for p in P: parts.setdefault(p['partie'],[]).append(p['texte'])
open(g,'a').write('\n\n# TEXTE DÉFINITIF (après fact-check, fait foi)\n\n'+'\n\n'.join(f'**Partie {k}** '+' '.join(v) for k,v in parts.items())+'\n')
