#!/usr/bin/env python3
"""Logo (1000x1000) et bannière (2560x1440) de la chaîne « Tu es la proie » : dessin original (œil géant, plongeur minuscule)."""
import math,random
from playwright.sync_api import sync_playwright
random.seed(7)
def oeil(cx,cy,r,plongeur=True,op=1):
    f=[]
    for i in range(220):
        a=2*math.pi*i/220+random.uniform(-.01,.01); r1=r*random.uniform(.30,.42); r2=r*random.uniform(.80,.97)
        c=random.choice(["#FFB02E","#FF7A1A","#FFD36B","#C94A06","#7A2A02"])
        f.append(f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="{c}" stroke-width="{r*random.uniform(.006,.022):.1f}" opacity="{random.uniform(.25,.8):.2f}"/>')
    p=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*.30}" ry="{r*.80}" fill="#010409"/>'
    d=""
    if plongeur:
        s=r*.0052; d=f'''<g transform="translate({cx},{cy}) scale({s})">
<path d="M-10,-44 L10,-44 L34,92 L-34,92 Z" fill="url(#faisceau)" opacity=".0"/>
<g fill="#EAF6FF"><circle cx="0" cy="-32" r="9"/><path d="M-10,-22 Q0,-27 10,-22 L8,12 L-8,12 Z"/>
<path d="M-9,-20 L-27,-3 L-23,1 L-7,-11 Z"/><path d="M9,-20 L27,-3 L23,1 L7,-11 Z"/>
<path d="M-8,11 L-1,11 L-6,38 L-14,38 Z"/><path d="M8,11 L1,11 L6,38 L14,38 Z"/>
<path d="M-15,37 L-5,37 L-7,58 L-20,58 Z"/><path d="M15,37 L5,37 L7,58 L20,58 Z"/></g></g>'''
    return f'''<g opacity="{op}"><circle cx="{cx}" cy="{cy}" r="{r*1.35}" fill="url(#halo)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#iris)"/>{"".join(f)}
<circle cx="{cx}" cy="{cy}" r="{r*.985}" fill="none" stroke="#120500" stroke-width="{r*.06}"/>{p}{d}
<ellipse cx="{cx-r*.42}" cy="{cy-r*.48}" rx="{r*.13}" ry="{r*.075}" fill="#fff" opacity=".75" transform="rotate(-38 {cx-r*.42} {cy-r*.48})"/></g>'''
DEFS='''<defs><radialGradient id="iris"><stop offset="0" stop-color="#FFD24D"/><stop offset=".55" stop-color="#F0720F"/><stop offset="1" stop-color="#4A1600"/></radialGradient>
<radialGradient id="halo"><stop offset=".6" stop-color="#FF7A1A" stop-opacity=".38"/><stop offset="1" stop-color="#FF7A1A" stop-opacity="0"/></radialGradient>
<linearGradient id="mer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B5C86"/><stop offset=".38" stop-color="#05253F"/><stop offset=".7" stop-color="#020A14"/><stop offset="1" stop-color="#010307"/></linearGradient>
<radialGradient id="noir"><stop offset="0" stop-color="#06263C"/><stop offset="1" stop-color="#01050B"/></radialGradient>
<linearGradient id="faisceau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'''
def neige(w,h,n): return "".join(f'<circle cx="{random.uniform(0,w):.0f}" cy="{random.uniform(0,h):.0f}" r="{random.uniform(1,4):.1f}" fill="#CFEAFF" opacity="{random.uniform(.08,.45):.2f}"/>' for _ in range(n))
logo=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000">{DEFS}<rect width="1000" height="1000" fill="url(#noir)"/>{neige(1000,1000,60)}{oeil(500,500,385)}</svg>'
W,H=2560,1440
ban=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{DEFS}<rect width="{W}" height="{H}" fill="url(#mer)"/>{neige(W,H,260)}
{oeil(1870,720,150)}
<text x="565" y="742" font-family="Montserrat" font-weight="900" font-size="122" fill="#F2F8FF" letter-spacing="-2">TU ES LA PROIE</text>
<text x="570" y="815" font-family="Montserrat" font-weight="700" font-size="42" fill="#FFB02E">Abysses, géants et prédateurs disparus</text></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,s,w,h in (("logo",logo,1000,1000),("banniere",ban,W,H)):
        pg=b.new_page(viewport={"width":w,"height":h}); pg.set_content(f'<body style="margin:0">{s}</body>'); pg.wait_for_timeout(500); pg.screenshot(path=n+".png")
    b.close()
