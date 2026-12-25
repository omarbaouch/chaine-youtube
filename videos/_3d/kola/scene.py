"""« Le trou le plus profond du monde » : un seul plan. Neige -> trou -> 12 262 m -> piqûre dans une pomme -> neige (boucle).
python scene.py --part 0 --parts 20 --images 1170 --out out   |   --only 12,300 --scale 33 --spp 12 pour un essai"""
import sys, os, json, argparse
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI + '/../_atelier')
from outils import *
A = argparse.ArgumentParser(); A.add_argument('--part', type=int, default=0); A.add_argument('--parts', type=int, default=1); A.add_argument('--images', type=int, default=0); A.add_argument('--out', default='out')
A.add_argument('--only', default=''); A.add_argument('--scale', type=int, default=100); A.add_argument('--spp', type=int, default=20); A.add_argument('--de', type=int, default=0); A.add_argument('--a', type=int, default=10**6); A = A.parse_args()
FPS = 30; T_ = json.load(open(ICI + '/temps.json')); P = T_['p']; FIN = T_['fin']; random.seed(4); np.random.seed(4); S = neuf(); C = S.collection
R0 = .115                                                             # rayon du trou (23 cm)
ZFO, ZTU, ZMO = -5.0, -8.0, -12.0                                     # fossiles, tube cassé, roche qui flue
PLONGE = P[3] + .25; NOIR = P[8] - .35; SORT = P[8] + .12              # début du plongeon, noir, sortie de la pomme
BR = (.020, .045, .105)                                               # brume bleu nuit

# ================= SURFACE =================
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; N.clear(); bg = N.new('ShaderNodeBackground'); wo = N.new('ShaderNodeOutputWorld'); L.new(bg.outputs[0], wo.inputs[0])
t = N.new('ShaderNodeTexCoord'); z = N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Generated'], z.inputs[0]); ci = rampe(N, L, z.outputs[2], [(0, BR), (.12, (.012, .030, .085)), (.5, (.004, .010, .035)), (1, (.002, .005, .02))])
et = N.new('ShaderNodeTexVoronoi'); et.inputs['Scale'].default_value = 170; L.new(t.outputs['Generated'], et.inputs[0]); e2 = ma(N, L, 'MULTIPLY', ma(N, L, 'LESS_THAN', et.outputs[0], .045), ma(N, L, 'GREATER_THAN', z.outputs[2], .06))
ad = N.new('ShaderNodeMix'); ad.data_type = 'RGBA'; ad.blend_type = 'ADD'; L.new(ma(N, L, 'MULTIPLY', e2, .8), ad.inputs[0]); L.new(ci, ad.inputs[6]); ad.inputs[7].default_value = (.8, .9, 1, 1); L.new(ad.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = 1.0
SURF = []
def s(o): SURF.append(o); return o
mn_, N, L, b = mat('neige', (.80, .86, .95), .62, sss=.12, rayon=(.02, .025, .03)); relief(N, L, b, bruit(N, L, 160, 5), .5, .004, relief(N, L, None, bruit(N, L, 22, 5), .5, .02)); brume(mn_, BR, .05)
def hs(x, y):
    r = math.hypot(x, y); h = .05*mn.noise(Vector((x*1.6, y*1.6, 2))) + .016*mn.noise(Vector((x*6, y*6, 2))) + .004*mn.noise(Vector((x*25, y*25, 3))) + .5*mn.noise(Vector((x*.22, y*.22, 7)))*min(r/4, 1)
    return h + .035*math.exp(-((r-.42)/.15)**2) - .05*(1-lisse(.2, .33, r))
n = 520; X = np.linspace(-1, 1, n); X = np.sign(X)*abs(X)**2.2*22; V = [(x, y, hs(x, y)) for x in X for y in X]
F = [f[::-1] for f in grille(n, n) if min(math.hypot(V[i][0], V[i][1]) for i in f) > .138]; s(obj('sol', maille('s', V, F), mn_))
mr, N, L, b = mat('rouille', (.3, .1, .04), .75, metal=.5); f = bruit(N, L, 9, 10, .6); f3 = bruit(N, L, 70, 5)
cr = rampe(N, L, f, [(.32, (.05, .024, .016)), (.48, (.28, .085, .03)), (.62, (.50, .19, .065)), (.76, (.12, .09, .08))]); vr = coord(N, L); x = N.new('ShaderNodeSeparateXYZ'); L.new(vr, x.inputs[0]); ry = ma(N, L, 'SQRT', ma(N, L, 'ADD', ma(N, L, 'MULTIPLY', x.outputs[0], x.outputs[0]), ma(N, L, 'MULTIPLY', x.outputs[1], x.outputs[1])))
cr = melange(N, L, ma(N, L, 'MULTIPLY', ma(N, L, 'LESS_THAN', ry, .1195), .80), cr, (.006, .004, .004)); ge = N.new('ShaderNodeNewGeometry'); xn = N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Normal'], xn.inputs[0])
gi = ma(N, L, 'MULTIPLY', ma(N, L, 'GREATER_THAN', xn.outputs[2], .75), rampe(N, L, bruit(N, L, 34, 9, .6), [(.50, 0.), (.60, .92)])); cr = melange(N, L, gi, cr, (.80, .86, .95)); L.new(cr, b.inputs['Base Color']); L.new(ma(N, L, 'MULTIPLY', ma(N, L, 'SUBTRACT', 1., gi), .5), b.inputs['Metallic']); L.new(rampe(N, L, f, [(.4, .85), (.7, .42)]), b.inputs['Roughness']); relief(N, L, b, f3, .6, .004)
RI = .1165
co = s(obj('bride', tour([(RI, -.9), (RI, .098), (RI+.005, .104), (.205, .104), (.212, .097), (.212, .066), (.206, .06), (.152, .06), (.146, .052), (.146, -.3)], 200), mr)); biseau(co, .002)
for k in range(12):
    a = math.tau*(k+.5)/12; p = (.180*math.cos(a), .180*math.sin(a))
    o = s(obj('ec', cone(.0155, .0155, .018, 6), mr, (*p, .113), (0, 0, a+random.random()), doux=False)); biseau(o, .002); o = s(obj('vi', cone(.0085, .008, .026), mr, (*p, .130))); biseau(o, .002)
for k in range(1100):                                                  # givre posé sur la bride
    a = random.random()*math.tau; r = random.uniform(.128, .206); q = .0005 + .0022*random.random()**3; s(obj('gv', bille(mn_, 10), None, (r*math.cos(a), r*math.sin(a), .1042), sc=(q, q, q*.55)))
# assiette de 23 cm et pomme de 8 cm
ASS = Vector((.245, -.205, .052)); RA = Euler((math.radians(20), math.radians(-7), 0)).to_matrix()
ma_, *_ = mat('assiette', (.90, .91, .90), .12, coat=1); ml, *_ = mat('lisere', (.02, .09, .35), .15, coat=1)
s(obj('ass', tour([(.0001, .006), (.062, .006), (.072, .009), (.082, .016), (.112, .0235), (.115, .0245), (.1152, .0235), (.112, .0215), (.082, .012), (.070, .004), (.060, 0), (.0001, .002)], 200), ma_, ASS, RA.to_euler()))
s(obj('lis', tour([(.098, .0212), (.1015, .0223), (.105, .0227), (.1015, .0228), (.098, .0217)], 200), ml, ASS, RA.to_euler()))
RP = .040; nu, nv = 220, 288; V = []                                  # pomme : creux en haut et en bas, cinq lobes légers
for i in range(nu):
    ph = math.pi*i/(nu-1); r = max(math.sin(ph), 1e-5); zz = math.cos(ph)
    for j in range(nv):
        a = math.tau*j/nv; lob = 1 + .022*math.cos(5*a)*(1-zz)*.5 + .02*mn.noise(Vector((math.cos(a), math.sin(a), zz*1.4+4))); rr = r**.86*lob*(1.0 + .06*zz); h = zz*.90 - .42*math.exp(-(r/.33)**2)*(1 if zz > 0 else -.55)
        V.append((RP*rr*math.cos(a), RP*rr*math.sin(a), RP*h))
PO = ASS + RA @ Vector((-.004, .004, .006 + RP*.79)); mp, N, L, b = mat('pomme', (.6, .02, .02), .30, sss=.10, coat=.65, rayon=(.004, .0015, .001)); b.inputs['Coat Roughness'].default_value = .12
pm = maille('pomme', V, grille(nu, nv, True)); bm = bmesh.new(); bm.from_mesh(pm); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(pm); bm.free()
if sum(v.normal.dot(v.co) for v in pm.vertices) < 0: pm.flip_normals()
POMME = s(obj('pomme', pm, mp, PO, (RA.to_4x4() @ Matrix.Rotation(.5, 4, 'Z')).to_euler()))
# ---- caméra de la 1re et de la dernière image
C0 = Vector((.10, -.47, .555)); K0 = Vector((.098, -.040, .055))
bpy.context.view_layer.update(); MW = POMME.matrix_world.copy(); dc = (C0 - PO).normalized(); meil = max(pm.vertices, key=lambda v: (MW.to_3x3() @ v.normal).normalized().dot(Vector((-.45, -.80, .42)).normalized()))
PIQ_L = meil.co.copy(); PIQ = MW @ PIQ_L; NOR = (MW.to_3x3() @ meil.normal).normalized()
if NOR.dot(dc) < 0: NOR = -NOR
v0 = coord(N, L); x = N.new('ShaderNodeSeparateXYZ'); L.new(v0, x.inputs[0]); an = ma(N, L, 'ARCTAN2', x.outputs[1], x.outputs[0]); cv = N.new('ShaderNodeCombineXYZ'); L.new(ma(N, L, 'MULTIPLY', ma(N, L, 'COSINE', an), 1.9), cv.inputs[0]); L.new(ma(N, L, 'MULTIPLY', ma(N, L, 'SINE', an), 1.9), cv.inputs[1]); L.new(ma(N, L, 'MULTIPLY', x.outputs[2], 26), cv.inputs[2])
st = bruit(N, L, 5, 9, .25, vec=cv.outputs[0]); rou = rampe(N, L, st, [(.27, (.78, .40, .07)), (.36, (.60, .11, .03)), (.47, (.44, .014, .012)), (.70, (.20, .004, .010))])
vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 230; L.new(v0, vo.inputs[0]); le = rampe(N, L, vo.outputs[0], [(.05, 1.), (.105, 0.)]); c1 = melange(N, L, le, rou, (.86, .62, .30))
mi = bruit(N, L, 2600, 6, .3, vec=v0); c1 = melange(N, L, rampe(N, L, mi, [(.35, .0), (.7, .38)]), c1, (.75, .16, .05))          # cellules de la peau, visibles de tout près
di = N.new('ShaderNodeVectorMath'); di.operation = 'DISTANCE'; L.new(v0, di.inputs[0]); di.inputs[1].default_value = PIQ_L; dp = ma(N, L, 'ADD', ma(N, L, 'MULTIPLY', di.outputs['Value'], 1000), ma(N, L, 'MULTIPLY', ma(N, L, 'SUBTRACT', mi, .5), .16))   # mm
c1 = melange(N, L, rampe(N, L, ma(N, L, 'MULTIPLY', dp, .5), [(.21, 0.), (.27, .85), (.62, 1.)]), (.17, .05, .012), c1); c1 = melange(N, L, rampe(N, L, ma(N, L, 'MULTIPLY', dp, .5), [(.135, 0.), (.17, 1.)]), (.0, .0, .0), c1); L.new(c1, b.inputs['Base Color'])
ou = rampe(N, L, ma(N, L, 'MULTIPLY', dp, .5), [(.13, 0.), (.19, 1.)]); L.new(ma(N, L, 'MULTIPLY', ou, .65), b.inputs['Coat Weight']); L.new(ma(N, L, 'MULTIPLY', ou, .5), b.inputs['Specular IOR Level']); L.new(ma(N, L, 'MULTIPLY', ou, .10), b.inputs['Subsurface Weight'])
relief(N, L, b, ou, .8, .0002, relief(N, L, None, mi, .35, .00004, relief(N, L, None, le, .25, .0002)))
mt, *_ = mat('tige', (.12, .06, .025), .8); V = []; q_ = 40
for i in range(q_):
    u = i/(q_-1); c_ = Vector((.0018*math.sin(u*4), .0065*u*u, RP*(.44 + .72*u))); r_ = .0011 + .0004*(1-u)**3 + .0010*lisse(.88, 1, u)
    for j in range(24): a = math.tau*j/24; V.append(c_ + Vector((r_*math.cos(a)*(1+.08*math.sin(3*a+u*9)), r_*math.sin(a), 0)))
s(obj('tg', maille('tg', V, grille(q_, 24, True) + [tuple(range((q_-1)*24, q_*24))]), mt)).matrix_world = MW
mg, N, L, b = mat('goutte', (1, 1, 1), 0., trans=1); b.inputs['IOR'].default_value = 1.33
for k in range(26):                                                   # gouttes de neige fondue
    v = pm.vertices[random.randrange(nv*40, nv*150)]; nn = (MW.to_3x3() @ v.normal).normalized(); p = MW @ v.co; nn = nn if nn.dot(p-PO) > 0 else -nn
    if nn.z < .1 or (p-PIQ).length < .0035 or nn.dot(dc) < .1: continue
    q = random.uniform(.0006, .0019); continue; o = s(obj('go', bille(mg, 24), None, p, sc=(q, q, q*.5))); o.rotation_euler = nn.to_track_quat('Z', 'Y').to_euler()
# ruines
mu, *_ = mat('ruine', (.05, .045, .045), .9); brume(mu, BR, .05)
def poutre(p, q, l): p, q = Vector(p), Vector(q); d = q-p; s(obj('pt', cube(), mu, (p+q)/2, d.to_track_quat('Z', 'Y').to_euler(), (l, l, d.length), doux=False))
B = Vector((-1.9, 11, 0)); H = 12
for i in range(H):
    z0, z1 = i*.95, (i+1)*.95; w0, w1 = 1.25-.085*i, 1.25-.085*(i+1); c0 = [B+Vector((a*w0, c*w0, z0)) for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; c1_ = [B+Vector((a*w1, c*w1, z1)) for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    for k in range(4): poutre(c0[k], c1_[k], .08); poutre(c0[k], c1_[(k+1) % 4], .04); poutre(c1_[k], c1_[(k+1) % 4], .045)
for x_, y_, w_, d_, h_ in ((2.9, 11.5, 2.6, 1.5, 1.7), (5.6, 13, 2, 1.7, 2.8), (-6, 14, 3.4, 1.6, 1.6)):
    s(obj('bq', cube(), mu, (x_, y_, h_/2-.1), (0, 0, random.uniform(-.2, .2)), (w_, d_, h_), doux=False)); s(obj('toit', cube(), mn_, (x_, y_, h_-.02), (0, 0, 0), (w_*1.05, d_*1.05, .12)))
mw, *_ = mat('fen', (1, .6, .2), .5, emi=(1, .50, .16), ef=9); s(obj('fen', cube(), mw, (2.55, 10.70, .95), (0, 0, 0), (.42, .06, .34), doux=False))
ma2 = bpy.data.materials.new('aurore'); ma2.use_nodes = True; N, L = ma2.node_tree.nodes, ma2.node_tree.links; N.clear(); uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; x = N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], x.inputs[0])
cv = N.new('ShaderNodeCombineXYZ'); L.new(ma(N, L, 'MULTIPLY', x.outputs[0], 26), cv.inputs[0]); L.new(ma(N, L, 'MULTIPLY', x.outputs[1], .5), cv.inputs[1]); PH = N.new('ShaderNodeValue'); L.new(PH.outputs[0], cv.inputs[2]); ra = bruit(N, L, 1.6, 6, .4, vec=cv.outputs[0])
c = rampe(N, L, x.outputs[1], [(0, (.02, .5, .28)), (.12, (.06, 1., .48)), (.45, (.04, .55, .60)), (1, (.28, .10, .65))]); in_ = ma(N, L, 'MULTIPLY', rampe(N, L, x.outputs[1], [(0, 0.), (.07, 1.), (.3, .45), (1, 0.)]), rampe(N, L, ra, [(.34, 0.), (.72, 1.)]))
em = N.new('ShaderNodeEmission'); L.new(c, em.inputs[0]); em.inputs[1].default_value = 1.5; tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeAddShader'); e3 = ma(N, L, 'MULTIPLY', in_, 1.25); L.new(e3, em.inputs[1]); L.new(em.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); o_ = N.new('ShaderNodeOutputMaterial'); L.new(mx.outputs[0], o_.inputs[0])
for k, (y0, zb, hh) in enumerate(((60, 9, 30), (85, 20, 38))):
    nu = 160; V = []
    for i in range(nu): u = i/(nu-1); x_ = -70+140*u; y_ = y0 + 9*math.sin(u*9+k*2) + 4*math.sin(u*23+k); V += [(x_, y_, zb+5*math.sin(u*5+k)), (x_, y_+3, zb+hh+5*math.sin(u*5+k))]
    me = maille('au', V, grille(nu, 2)); q = me.uv_layers.new(name='uv')
    for l in me.loops: q.data[l.index].uv = ((l.vertex_index//2)/(nu-1) + k*.37, l.vertex_index % 2)
    s(obj('aurore', me, ma2))
FLO = []; mf, *_ = mat('flocon', (.9, .94, 1), .6, emi=(.5, .6, .8), ef=.12)
for k in range(520): FLO.append((s(obj('fl', bille(mf, 8), None)), random.uniform(-2.6, 2.6), random.uniform(-.55, 7), random.uniform(0, 3.4), random.uniform(.0011, .0032), random.random()*9))
def anime_flocons(t):
    for o, x, y, z, r, ph in FLO:
        zz = (z - t*.32 - ph) % 3.4; o.location = (x + .10*math.sin(t*.9+ph*5), y + .08*math.sin(t*.7+ph*3), zz + .10); q = r*(1 if y < 1.5 else 2.6); o.scale = (q,)*3; o.hide_render = y < 1. and (Vector(o.location) - CAM.location).length < .28
s(lampe('SPOT', (-.62, -.95, 1.15), (.10, -.08, .08), 34, (1, .80, .55), .035, 44, .85)); s(lampe('AREA', (3, 7, 6), (0, 0, 0), 520, (.22, .48, 1), 5)); s(lampe('AREA', (-1.7, 17, 5), (-1.7, 9, 3), 1100, (.25, .75, .85), 7)); s(lampe('AREA', (1.4, -.2, .9), (.2, -.2, .05), 5, (.40, .62, 1), .8))

# ================= LE TUBE =================
TUB = []
def u_(o): TUB.append(o); return o
def roche(nom, sombre=1., flue=False):
    m, N, L, b = mat(nom, (.3, .3, .3), .55, coat=.25 if flue else 0); v = coord(N, L); x = N.new('ShaderNodeSeparateXYZ'); L.new(v, x.inputs[0])
    dv = N.new('ShaderNodeCombineXYZ'); fo = bruit(N, L, 7, 6, .6, vec=v); L.new(ma(N, L, 'MULTIPLY', x.outputs[0], 1.6), dv.inputs[0]); L.new(ma(N, L, 'MULTIPLY', x.outputs[1], 1.6), dv.inputs[1]); L.new(ma(N, L, 'ADD', ma(N, L, 'MULTIPLY', x.outputs[2], 5.), ma(N, L, 'MULTIPLY', fo, 1.3)), dv.inputs[2])
    ba = bruit(N, L, 1.5, 9, .3, vec=dv.outputs[0]); g = bruit(N, L, 420, 4, .3, vec=v); qz = bruit(N, L, 260, 3, 0, vec=v); mc = bruit(N, L, 700, 2, 0, vec=v)
    haut = rampe(N, L, ba, [(.30, (.10, .12, .15)), (.42, (.30, .32, .35)), (.50, (.62, .60, .58)), (.56, (.26, .27, .30)), (.70, (.07, .085, .11))]); mil = rampe(N, L, ba, [(.30, (.09, .11, .09)), (.42, (.40, .22, .17)), (.50, (.70, .52, .42)), (.57, (.34, .17, .13)), (.70, (.06, .10, .085))])
    prof_ = rampe(N, L, ba, [(.30, (.020, .035, .035)), (.44, (.07, .12, .11)), (.50, (.24, .30, .27)), (.55, (.06, .10, .10)), (.72, (.015, .025, .03))])
    bas = rampe(N, L, ba, [(.30, (.05, .02, .015)), (.42, (.28, .09, .045)), (.50, (.56, .24, .10)), (.58, (.22, .06, .03)), (.72, (.04, .015, .012))]); zf = ma(N, L, 'MULTIPLY', x.outputs[2], -1/14)
    c = melange(N, L, rampe(N, L, zf, [(.74, 0.), (.86, 1.)]), melange(N, L, rampe(N, L, zf, [(.47, 0.), (.56, 1.)]), melange(N, L, rampe(N, L, zf, [(.12, 0.), (.26, 1.)]), haut, mil), prof_), bas); c = melange(N, L, rampe(N, L, g, [(.35, .55), (.62, 0.)]), c, (.03, .03, .035)); c = melange(N, L, rampe(N, L, qz, [(.60, 0.), (.66, .5)]), c, (.80, .74, .68)); som = ma(N, L, 'ABSOLUTE', ma(N, L, 'ADD', x.outputs[2], -ZFO)); c = melange(N, L, rampe(N, L, som, [(.10, .80), (.60, 0.)]), c, (.012, .013, .020)); L.new(c, b.inputs['Base Color'])
    L.new(rampe(N, L, mc, [(.5, .60), (.70, .20)]), b.inputs['Roughness']); L.new(rampe(N, L, mc, [(.66, 0.), (.70, .8)]), b.inputs['Metallic']); nr = relief(N, L, b, g, .7 if not flue else .35, .0035, relief(N, L, None, ba, .8, .012)); L.new(nr, b.inputs['Coat Normal']); b.inputs['Coat Roughness'].default_value = .22; return m
mro = roche('roche')
def paroi(z0, z1, pas, nv, ray):
    zs = np.arange(z0, z1, -pas); a = np.linspace(0, math.tau, nv, endpoint=False); V = []
    for z in zs:
        ca = .006*mn.noise(Vector((0, 0, z*5))) + .003*mn.noise(Vector((3, 0, z*23)))
        for q in a: c, s_ = math.cos(q), math.sin(q); r = ray(z, q) + ca + .010*mn.noise(Vector((c*1.5, s_*1.5, z*7))) + .0045*mn.noise(Vector((c*5, s_*5, z*28))) + .0016*mn.noise(Vector((c*14, s_*14, z*90))); V.append((r*c, r*s_, z))
    return V, grille(len(zs), nv, True)
AF = math.radians(205)                                                # azimut des fossiles
def rfo(z, a):
    d = math.hypot((z-ZFO), R0*math.remainder(a-AF, math.tau)); return R0 + .002 + .020*(1-lisse(.012, .050, d))
V, F = paroi(-.85, ZMO+.02, .0065, 150, rfo); u_(obj('paroi', maille('pa', V, F), mro))
mac, N, L, b = mat('acier', (.42, .44, .47), .34, metal=1); f = bruit(N, L, 14, 9, .5); L.new(rampe(N, L, f, [(.40, (.50, .52, .56)), (.58, (.34, .24, .18)), (.72, (.24, .10, .05))]), b.inputs['Base Color']); L.new(rampe(N, L, f, [(.4, .22), (.65, .7)]), b.inputs['Roughness']); relief(N, L, b, bruit(N, L, 260, 3, 0, (1, 1, .04)), .25, .001)
for k in range(5): u_(obj('cuv', tour([(R0-.001, -.12-k*.17), (R0-.006, -.123-k*.17), (R0-.006, -.142-k*.17), (R0-.001, -.145-k*.17)], 120), mac))
# fossiles : microscopiques en vrai, montrés grossis (dit à l'écran)
mfo, N, L, b = mat('fossile', (.70, .30, .07), .25, sss=.6, coat=.4, rayon=(.004, .002, .0006)); f = bruit(N, L, 4, 6, .4); relief(N, L, b, f, .5, .06); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .38
L.new(rampe(N, L, lw.outputs['Facing'], [(0, (.30, .10, .02)), (.55, (1, .42, .08)), (1, (1, .80, .42))]), b.inputs['Emission Color']); L.new(ma(N, L, 'MULTIPLY', ma(N, L, 'ADD', ma(N, L, 'POWER', lw.outputs['Facing'], 1.6), .12), ma(N, L, 'ADD', f, .35)), b.inputs['Emission Strength'])
def fibo(n): return [Vector((math.cos(i*2.39996)*math.sqrt(1-(1-2*(i+.5)/n)**2), math.sin(i*2.39996)*math.sqrt(1-(1-2*(i+.5)/n)**2), 1-2*(i+.5)/n)) for i in range(n)]
def acrit(kind, sd):
    rg = random.Random(sd)
    def boule(bm, r, c=(0, 0, 0), sub=4): return bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r, matrix=Matrix.Translation(c))['verts']
    def f(bm):
        if kind == 0:                                                 # sphère hérissée d'épines fines
            boule(bm, .52)
            for d in fibo(46): d = (d + Vector((rg.gauss(0, .06), rg.gauss(0, .06), rg.gauss(0, .06)))).normalized(); h_ = rg.uniform(.34, .52); bmesh.ops.create_cone(bm, segments=8, radius1=.050, radius2=.006, depth=h_, matrix=Matrix.Translation(d*(.50+h_/2)) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        elif kind == 1:                                               # coque en nid d'abeille
            pi = fibo(64)
            for v in boule(bm, 1, sub=5): n_ = v.co.normalized(); q = sorted((n_-p_).length for p_ in pi)[:2]; v.co = n_*(.74 + .16*math.exp(-((q[1]-q[0])/.05)**2)); v.co.z *= 1.18
        elif kind == 2:                                               # chapelet de cellules
            for i in range(5): boule(bm, .30-.02*abs(i-2), (.46*(i-2)*.95, .10*math.sin(i*1.4), 0))
        else:                                                         # disque à collerette
            for v in boule(bm, 1): r_ = math.hypot(v.co.x, v.co.y); v.co = Vector((v.co.x*.95, v.co.y*.95, v.co.z*(.16+.42*math.exp(-(r_/.55)**4)))) * (1 + .05*math.sin(14*math.atan2(v.co.y, v.co.x))*max(0, r_-.6)*2)
    me = bme(f); me.materials.append(mfo); return me
GA = [acrit((0, 1, 3, 0, 2, 0, 1, 3)[k], k) for k in range(8)]; hf, _ = direction(math.degrees(AF), 0); lat = Vector((-hf.y, hf.x, 0)); pos = []; FOS = []; ess = 0
while len(pos) < 34 and ess < 9000:
    ess += 1; r = .050*random.random()**.75; a = random.random()*math.tau; x_, y_ = r*math.cos(a)*.62, r*math.sin(a); q = random.choice((.0085, .0065, .0045, .0035, .0028)) if len(pos) > 4 else (.0125, .0100, .0085, .0085, .0075)[len(pos)]
    if any(math.hypot(x_-c[0], y_-c[1]) < (q+c[2])*1.12 for c in pos): continue
    pos.append((x_, y_, q)); FOS.append((u_(obj('fo', GA[(len(pos)-1) % 8], None, hf*(R0+.019-r*.12-q*.55) + lat*x_ + Vector((0, 0, ZFO+y_)), sc=(q,)*3)), random.random()*6, random.uniform(-.25, .25)))
# tube cassé : tige d'acier déchirée, inclinée, qui disparaît dans la paroi
def tige():
    nv = 96; V = []; F = []; k = 0; prof = []
    for z in np.arange(0, 2.35, .006): prof.append(z)
    for ext in (0, 1):
        for i, z in enumerate(prof if ext == 0 else prof[:60]):
            cx = .050 + .012*z + .30*max(0, z-1.35)**2; j_ = .006*math.exp(-((z % .8 - .38)/.05)**6) if ext == 0 else 0
            for j in range(nv):
                a = math.tau*j/nv; de = (.055*max(0, mn.noise(Vector((math.cos(a)*2.1, math.sin(a)*2.1, 3))) + .22) + .018*abs(mn.noise(Vector((math.cos(a)*9, math.sin(a)*9, 1))))) if i < 14 else 0
                pl = .013*max(0, 1-z/.10)**1.5*mn.noise(Vector((math.cos(a)*2.4, math.sin(a)*2.4, 8))); r = (.046 if ext == 0 else .0395) + j_ + pl; V.append((cx + r*math.cos(a), r*math.sin(a), ZTU - z - de*(1-i/14 if i < 14 else 0)))
    a, b_ = len(prof)*nv, len(V); F = [f for f in grille(len(prof), nv, True)] + [tuple(a+q for q in f[::-1]) for f in grille(60, nv, True)] + [(j, a+j, a+(j+1) % nv, (j+1) % nv) for j in range(nv)]; return maille('tige', V, F)
TIGE = u_(obj('tige', tige(), mac))
# zone qui flue : maillage recalculé à chaque image
NZ, NA_ = 420, 180; zg = np.linspace(ZMO+.04, ZMO-2.2, NZ)[:, None]; ag = np.linspace(0, math.tau, NA_, endpoint=False)[None]; mfl = roche('flue', flue=True); ph0 = np.array([[mn.noise(Vector((math.cos(a)*1.3, math.sin(a)*1.3, z*6))) for a in ag[0]] for z in zg[:, 0]]); ph1 = np.array([[mn.noise(Vector((math.cos(a)*3.2, math.sin(a)*3.2, z*17))) for a in ag[0]] for z in zg[:, 0]])
def mur(z, q): c, s_ = math.cos(q), math.sin(q); return R0 + .002 + .020*(1-lisse(.012, .050, 9)) + .006*mn.noise(Vector((0, 0, z*5))) + .003*mn.noise(Vector((3, 0, z*23))) + .010*mn.noise(Vector((c*1.5, s_*1.5, z*7))) + .0045*mn.noise(Vector((c*5, s_*5, z*28))) + .0016*mn.noise(Vector((c*14, s_*14, z*90)))
RAC = np.array([[mur(z, a) for a in ag[0]] if z > ZMO-.36 else [R0]*NA_ for z in zg[:, 0]])          # même relief que la paroi : raccord invisible
FLUE = u_(obj('flue', maille('fl', np.zeros((NZ*NA_, 3)), grille(NZ, NA_, True)), mfl))
zc = courbe([(0, .60), (PLONGE, .60), (PLONGE+.55, .20), (PLONGE+.95, -.25), (P[4]+.05, -3.5), (P[4]+.95, ZFO+.17), (P[4]+1.6, ZFO+.03), (P[5]-.45, ZFO-.012), (P[5]+.12, ZFO-.9), (P[5]+.75, ZTU+.42), (P[5]+2.0, ZTU+.20), (P[5]+3.0, ZTU-.25), (P[6]-.5, ZTU-2.6), (P[6]+.5, ZMO+.25), (P[6]+1.6, ZMO-.12), (P[7], ZMO-.62), (P[8], ZMO-.80), (FIN, ZMO-.80)])
def anime_flue(t):
    a = lisse(P[6]+.2, P[7]+.5, t); c = lisse(P[6]+3.0, NOIR-.05, t)**1.25; z = zg; e = np.clip((ZMO+.04-z)/.35, 0, 1); e = e*e*(3-2*e); tt = t-P[6]
    r = R0 + .006*ph0 + e*(.020*ph0*(1+a) + .010*ph1 - a*.024*(.5+.5*np.sin(3*ag + z*9 + tt*.9 + 2*ph0)) - a*.012*(.5+.5*np.sin(z*46 + 4*ph0 + tt*1.6)))
    r = r + (1-e)*(RAC - R0 - .006*ph0); zi = zc(t) - .30; g = np.exp(-((z-zi)/.24)**2); r = r*(1-c*g*(1.0+.0*ph1)) ; r = np.maximum(r, .0008); cx = c*g*.0
    V = np.stack([r*np.cos(ag)+cx, r*np.sin(ag), np.broadcast_to(z, r.shape)], -1); FLUE.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); FLUE.data.update()
u_(obj('bouchon', tour([(.0001, ZMO-2.1), (.3, ZMO-2.1)], 24), mro)); mpo, *_ = mat('poud', (.9, .85, .8), .5, emi=(1, .8, .6), ef=.12); PP = []; RR = []
while len(PP) < 9000:
    z = random.uniform(ZMO-1.6, -.2); a = random.random()*math.tau; r = .098*math.sqrt(random.random())
    if abs(z-ZFO) < .30 or (z < ZTU+.02 and r*math.cos(a) > -.012 and z > ZTU-2.3): continue
    PP.append((r*math.cos(a), r*math.sin(a), z)); RR.append(random.uniform(.00008, .00026))
u_(poussiere('pp', PP, RR, mpo))
LD = u_(lampe('POINT', (0, 0, 0), None, 1, (1, .9, .8), .012)); LC = u_(lampe('SPOT', (0, 0, 0), (0, 0, -1), 1, (.9, .95, 1), .006, 120, .9)); LB = u_(lampe('POINT', (0, 0, 0), None, 0, (1, .45, .14), .03)); LF = u_(lampe('POINT', (0, 0, 0), None, 0, (1, .80, .55), .010))

# ================= CAMÉRA =================
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); C.objects.link(CAM); S.camera = CAM; cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 24; cam.clip_start = .00005; cam.clip_end = 400; cam.dof.use_dof = True
a0, p0 = vers(C0, K0); C1 = Vector((-.02, -.92, .74)); C2 = Vector((0, -.34, 1.02)); cp = courbe([(0, C0), (P[1]+.6, C0+Vector((-.045, -.02, .02))), (P[2]+1.7, C1), (P[3]-.35, C1+Vector((0, .04, .06))), (PLONGE-.05, C2), (PLONGE+.50, Vector((0, -.03, .52))), (PLONGE+.75, Vector((0, 0, .20)))])
paz = courbe([(0, a0), (P[1]+.6, a0+2), (P[2]+1.7, 93), (PLONGE, 90), (PLONGE+1.2, 96), (P[4]+.15, 150), (P[4]+1.4, 205), (P[5]-.45, 205), (P[5]+.6, 180), (P[6], 160), (P[8], 215)])
ppi = courbe([(0, p0), (P[1]+.6, p0-1.5), (P[2]+.2, p0-7), (P[2]+1.8, 9), (P[3]-.25, 12), (PLONGE+.35, 82), (PLONGE+.7, 90), (P[4]+.15, 84), (P[4]+1.4, 6), (P[5]-.55, 0), (P[5]+.18, 78), (P[5]+1.4, 85), (P[5]+2.8, 80), (P[6], 84), (P[8], 88)])
pr = courbe([(0, 0), (PLONGE+.8, 0), (P[4]+.1, 0), (P[4]+1.5, .022), (P[5]-.45, .060), (P[5]+.12, .0), (P[5]+1.4, .046), (P[6]-1, .056), (P[6]-.2, .0), (FIN, 0)])      # écart à l'axe, vers l'avant
foc = courbe([(0, 23), (P[2]+1.7, 20), (PLONGE, 19), (PLONGE+1.2, 14.5), (P[4]+.3, 15), (P[4]+1.6, 24), (P[5]-.5, 27), (P[5]+.2, 15), (P[6]-.5, 14), (P[6]+1.2, 16), (P[8], 19), (P[8]+.001, 23), (FIN, 23)])
D1 = (C0 - PIQ).length
def pose(f):
    """(position, avant, haut, distance de mise au point)"""
    t = f/FPS; b = lambda k, w: mn.noise(Vector((t*w, k*7.3, .5)))
    if t >= NOIR + .1:                                                # sortie de la pomme : recul exponentiel jusqu'à la 1re image
        u = min(max((t-SORT)/(FIN-SORT-.12), 0), 1); u = .30*(1-(1-u)**3) + .70*u*u*(3-2*u); d = 3.0e-4*(D1/3.0e-4)**u; k = (d/D1); k1 = k**.5
        dir_ = (NOR*(1-k1) + (C0-PIQ).normalized()*k1).normalized(); p = PIQ + dir_*d; c = PIQ.lerp(K0, k**1.15); av = (c-p).normalized(); return p, av, Vector((0, 0, 1)), d if k < .3 else d
    if t < PLONGE + .75:
        a = .5*(1-lisse(PLONGE-.3, PLONGE+.2, t))*lisse(0, 1.2, t); p = Vector(cp(t)) + Vector((b(1, .5), b(2, .5), b(3, .5)))*.02*a; av, ha = direction(paz(t)+1.5*a*b(4, .5), ppi(t)+1.2*a*b(5, .5)); return p, av, ha, .75 if t < P[2] else .75 + 6*lisse(P[2], P[2]+1.5, t)*(1-lisse(PLONGE-.3, PLONGE+.3, t))
    az = paz(t); av, ha = direction(az, ppi(t)); h, _ = direction(az, 0); q = pr(t); p = h*q + Vector((.006*b(1, 1.1), .006*b(2, 1.1), zc(t))); dw = (R0-q) if ppi(t) < 40 else .34
    return p, av, ha, dw
N_ = A.images or int(round(FIN*FPS)); ORD = [int(x) for x in A.only.split(',')] if A.only else [f for i, f in enumerate(range(A.de, min(A.a, N_))) if i % A.parts == A.part] if A.de or A.a < N_ else [f for f in range(N_) if (f*A.parts)//N_ == A.part]
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
COUPE = int(math.ceil((NOIR+.1)*FPS))                                 # changement de décor, dans le noir complet
for f in sorted({g+d for g in ORD for d in (-1, 0, 1)}):
    p, av, ha, _ = pose(f); CAM.location = p; orienter(CAM, av, ha); CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_quaternion', frame=f)
R = S.render; R.engine = 'CYCLES'; R.resolution_x = 1080; R.resolution_y = 1920; R.resolution_percentage = A.scale; Y = S.cycles; Y.samples = A.spp; Y.use_denoising = True; Y.denoiser = 'OPENIMAGEDENOISE'; Y.max_bounces = 5; Y.diffuse_bounces = 2; Y.glossy_bounces = 2; Y.transmission_bounces = 4; Y.transparent_max_bounces = 8; Y.sample_clamp_indirect = 3; Y.caustics_reflective = False; Y.caustics_refractive = False
R.use_persistent_data = False; R.use_motion_blur = True; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 96; os.makedirs(A.out, exist_ok=True)
ld = courbe([(0, 0), (PLONGE+.3, .0), (PLONGE+.9, .45), (PLONGE+1.3, 1.4), (P[4]+.05, 1.4), (P[4]+1.25, .045), (P[5]-.5, .04), (P[5]+.2, 1.3), (P[5]+1.5, 1.5), (P[6], 1.5), (P[6]+1.5, .55), (P[7], .35), (NOIR-.3, .12), (NOIR, 0), (FIN, 0)])
for f in ORD:
    t = f/FPS; S.frame_set(f); p, av, ha, d = pose(f); dehors = t < PLONGE+1.15 or t >= NOIR+.1; dedans = PLONGE-.6 < t < NOIR+.1
    for o in SURF: o.hide_render = not dehors
    if dehors: anime_flocons(t % FIN if t < FIN-.02 else 0); PH.outputs[0].default_value = t*.10
    for o in TUB: o.hide_render = not dedans
    cam.lens = foc(t); cam.dof.focus_distance = d; cam.dof.aperture_fstop = max(cam.lens/1000/(.0075*d), 1.4)
    if dedans:
        ch = lisse(P[6]-.8, P[6]+1, t); fo = lisse(P[4]+.4, P[4]+1.3, t)*(1-lisse(P[5]-.5, P[5]+.05, t)); LD.data.color = (1, .93-.35*ch, .84-.56*ch); zl = p.z - .34*(1-fo) - .05*fo; tu = lisse(P[5]+.2, P[5]+.9, t)*(1-lisse(P[5]+2.4, P[5]+3.2, t)); LD.location = (p.x*1.25*tu, p.y*1.25*tu, zl + .30*tu); LD.data.energy = ld(t); lat_ = av.cross(ha)
        LC.location = p + lat_*.022 + ha*.016; LC.rotation_mode = 'QUATERNION'; LC.rotation_quaternion = CAM.rotation_quaternion; LC.data.color = (.88, .95-.25*ch, 1-.62*ch); LC.data.energy = .55*lisse(PLONGE+.6, PLONGE+1.9, t)*(1-.80*fo)*(1-lisse(NOIR-.55, NOIR, t))
        LF.location = hf*(R0-.035) + lat*.050 + Vector((0, 0, ZFO+.045)); LF.data.energy = .07*fo; LB.location = (0, 0, zc(t)-.95); LB.data.energy = 5.*lisse(P[6]+.5, P[6]+2, t)*(1-lisse(NOIR-.12, NOIR, t)); anime_flue(t)
        for o, a, v in FOS: o.rotation_euler = (a, a*2+v*t, a*3+.7*v*t)
        TIGE.rotation_euler = (.0009*math.sin(t*90)*math.exp(-max(0, t-P[5]-1.0)*2.2)*(t > P[5]+1.0), 0, 0)
    R.motion_blur_shutter = .35; R.use_motion_blur = f != COUPE and f != COUPE-1 and f < N_-1; S.view_settings.exposure = 0
    R.filepath = f'{os.path.abspath(A.out)}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print('IMG', f, flush=True)
