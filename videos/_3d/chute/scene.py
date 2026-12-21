"""« La chute » : un seul plan continu, de la surface au fond de la fosse des Mariannes. Blender Cycles (pip bpy).
python scene.py --part 0 --parts 20 --images 1230 --out out   |   --only 12,300 --scale 50 --spp 8 pour un essai"""
import bpy, bmesh, math, json, sys, argparse, random, os
import numpy as np
from mathutils import Vector, Euler, noise as mn
A = argparse.ArgumentParser()
A.add_argument('--part', type=int, default=0); A.add_argument('--parts', type=int, default=1)
A.add_argument('--images', type=int, default=0); A.add_argument('--out', default='out')
A.add_argument('--only', default=''); A.add_argument('--scale', type=int, default=100); A.add_argument('--spp', type=int, default=20)
A = A.parse_args()
ICI = os.path.dirname(os.path.abspath(__file__)); FPS = 30
TT = json.load(open(ICI + '/temps.json')); P = TT['p']; FIN = TT['fin']
random.seed(4); np.random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection

# ---------- courbes ----------
def courbe(keys):
    """interpolation monotone (Hermite de Fritsch-Carlson) entre clés (t, v ou vecteur)"""
    t = np.array([k[0] for k in keys], float); v = np.array([np.atleast_1d(k[1]) for k in keys], float)
    d = np.diff(v, axis=0) / np.diff(t)[:, None]; m = np.zeros_like(v)
    m[1:-1] = np.where(d[1:] * d[:-1] > 0, 2 * d[1:] * d[:-1] / np.where(d[1:] + d[:-1] == 0, 1, d[1:] + d[:-1]), 0)
    def f(x):
        x = min(max(x, t[0]), t[-1]); i = min(np.searchsorted(t, x, 'right') - 1, len(t) - 2); i = max(i, 0)
        h = t[i+1] - t[i]; s = (x - t[i]) / h
        r = (2*s**3-3*s**2+1)*v[i] + (s**3-2*s**2+s)*h*m[i] + (-2*s**3+3*s**2)*v[i+1] + (s**3-s**2)*h*m[i+1]
        return r if len(r) > 1 else float(r[0])
    return f
def lisse(a, b, x):
    x = min(max((x - a) / (b - a), 0), 1); return x * x * (3 - 2 * x)

ZW, ZT, ZF, ZB = -150., -236., -300., -340.      # cachalot, Titanic, poisson, fond
LAMPE = P[4] - 0.55; NOIR = P[10] - TT.get('noir', .95)
cz = courbe([(0, -1.1), (.8, -4.4), (P[1], -9.5), (P[2], -30), (P[3], -78), (LAMPE, -122), (P[4] + .6, -139), (P[5], -146), (P[6] - .5, -160),
             (P[6] + .15, ZT + 15.5), (P[6] + 2.2, ZT + 5.6), (P[7] - .5, ZT - 3.5), (P[7] + .25, ZF + 2.2), (P[7] + 1.1, ZF + .25), (P[8] - .1, ZF - .1),
             (P[8] + .9, ZF - 6), (P[9] + .5, ZB + 7), (P[10] - .7, ZB + .62), (P[10] + .6, ZB + .40), (P[11] + 1.5, ZB + .33), (FIN - .7, ZB + .27), (FIN, ZB + .22)])
cy = courbe([(0, 0), (P[6], 0), (P[7], 0), (P[9] + .5, 0), (P[10] - .9, .3), (P[10] - .05, 1.52), (P[10] + 1.2, 1.66), (P[11] + 1.5, 1.87), (FIN - .8, 2.0), (FIN, 2.37)])
cp = courbe([(0, 62), (P[1], 40), (P[2] + .8, -5), (P[3], -22), (LAMPE, -30), (P[4] + .5, -32), (P[5] - .5, 0), (P[6] - .4, 10), (P[6] + .15, -34),
             (P[6] + 2.2, -26), (P[7] - .5, -4), (P[7] + .25, -14), (P[7] + 1.1, -2), (P[8], 0), (P[9], -55), (P[10] - .7, -20), (P[10] + .6, -14), (P[11] + 1.5, -12.5), (FIN - .8, -10), (FIN, -2)])
cyaw = courbe([(0, 6), (P[2], -4), (P[3], 5), (P[4], 0), (P[6], 0), (P[6] + 2, 5), (P[7], 0), (P[8], 4), (P[9] + .8, 14), (P[10] - 1.0, 9), (P[10] - .15, 0), (FIN, 0)])
CX = courbe([(0, 0), (P[9], 0), (P[10] - .8, -.2), (P[10], -.28), (P[11] + 1.5, .02), (FIN - .8, .13), (FIN, 0)])
kd = courbe([(0, .045), (P[2], .05), (P[3], .06), (LAMPE, .10), (P[6] - .7, .10), (P[6] - .1, .045), (P[7] - .4, .055), (P[7] + .5, .12), (FIN, .13)])
haut = courbe([(0, (.03, .36, .52)), (P[1], (.02, .30, .50)), (P[2] + .5, (.012, .17, .42)), (P[3], (.002, .045, .16)), (P[3] + 1.4, (.0004, .008, .034)), (LAMPE - .3, (.0001, .0008, .003)), (LAMPE + .4, (.0004, .0032, .0058)), (P[6]+.5, (.0010, .0062, .0095)), (P[7], (.0004, .0026, .0048)), (FIN, (.0004, .0024, .0040))])
bas = courbe([(0, (.004, .13, .27)), (P[1], (.002, .075, .19)), (P[2] + .5, (.0006, .018, .07)), (P[3], (.0002, .003, .014)), (LAMPE - .3, (.0001, .0005, .0016)), (LAMPE + .4, (.0002, .0016, .0030)), (P[6]+.5, (.0005, .0032, .0052)), (P[7], (.0002, .0014, .0026)), (FIN, (.0003, .0018, .0028))])

# ---------- matières (toutes noyées dans l'eau : brume selon la distance) ----------
def groupe_eau():
    g = bpy.data.node_groups.new('eau', 'ShaderNodeTree'); I = g.interface
    I.new_socket('Haut', in_out='INPUT', socket_type='NodeSocketColor'); I.new_socket('Bas', in_out='INPUT', socket_type='NodeSocketColor')
    I.new_socket('Couleur', in_out='OUTPUT', socket_type='NodeSocketColor')
    n = g.nodes; l = g.links; i = n.new('NodeGroupInput'); o = n.new('NodeGroupOutput'); geo = n.new('ShaderNodeNewGeometry')
    sep = n.new('ShaderNodeSeparateXYZ'); l.new(geo.outputs['Incoming'], sep.inputs[0])
    m = n.new('ShaderNodeMapRange'); m.interpolation_type = 'SMOOTHSTEP'; m.inputs['From Min'].default_value = .95; m.inputs['From Max'].default_value = -.95
    l.new(sep.outputs['Z'], m.inputs['Value']); mix = n.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    l.new(m.outputs[0], mix.inputs[0]); l.new(i.outputs['Bas'], mix.inputs[6]); l.new(i.outputs['Haut'], mix.inputs[7]); l.new(mix.outputs[2], o.inputs[0])
    return g
EAU = groupe_eau()
glob = bpy.data.node_groups.new('params', 'ShaderNodeTree')        # paramètres animés partagés par toutes les matières
glob.interface.new_socket('Haut', in_out='OUTPUT', socket_type='NodeSocketColor'); glob.interface.new_socket('Bas', in_out='OUTPUT', socket_type='NodeSocketColor')
glob.interface.new_socket('k', in_out='OUTPUT', socket_type='NodeSocketFloat')
go = glob.nodes.new('NodeGroupOutput'); gh = glob.nodes.new('ShaderNodeRGB'); gb = glob.nodes.new('ShaderNodeRGB'); gk = glob.nodes.new('ShaderNodeValue')
glob.links.new(gh.outputs[0], go.inputs[0]); glob.links.new(gb.outputs[0], go.inputs[1]); glob.links.new(gk.outputs[0], go.inputs[2])
def eau_dans(nt):
    p = nt.nodes.new('ShaderNodeGroup'); p.node_tree = glob; e = nt.nodes.new('ShaderNodeGroup'); e.node_tree = EAU
    nt.links.new(p.outputs[0], e.inputs[0]); nt.links.new(p.outputs[1], e.inputs[1]); return p, e
def matiere(nom, f, brume=1.0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes; L = nt.links
    surf = f(N, L); p, e = eau_dans(nt); cam = N.new('ShaderNodeCameraData'); lp = N.new('ShaderNodeLightPath')
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; L.new(cam.outputs['View Distance'], a.inputs[0]); L.new(p.outputs[2], a.inputs[1])
    a2 = N.new('ShaderNodeMath'); a2.operation = 'MULTIPLY'; a2.inputs[1].default_value = -brume; L.new(a.outputs[0], a2.inputs[0])
    b = N.new('ShaderNodeMath'); b.operation = 'EXPONENT'; L.new(a2.outputs[0], b.inputs[0])
    c = N.new('ShaderNodeMath'); c.operation = 'SUBTRACT'; c.inputs[0].default_value = 1; L.new(b.outputs[0], c.inputs[1])
    d = N.new('ShaderNodeMath'); d.operation = 'MULTIPLY'; L.new(c.outputs[0], d.inputs[0]); L.new(lp.outputs['Is Camera Ray'], d.inputs[1])
    em = N.new('ShaderNodeEmission'); L.new(e.outputs[0], em.inputs[0]); mx = N.new('ShaderNodeMixShader')
    L.new(d.outputs[0], mx.inputs[0]); L.new(surf, mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    o = N.new('ShaderNodeOutputMaterial'); L.new(mx.outputs[0], o.inputs[0]); return m
def bruit(N, L, ech, det=6, vec=None, dist=0.):
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = ech; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dist
    if vec: L.new(vec, n.inputs['Vector'])
    return n.outputs[0]
def coord(N, L, sc=(1, 1, 1)):
    t = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = sc; L.new(t.outputs['Object'], m.inputs[0]); return m.outputs[0]
def rampe(N, L, fac, stops):
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for x, (p, c) in zip(e, stops): x.position = p; x.color = (*c, 1)
    L.new(fac, r.inputs[0]); return r.outputs[0]
def relief(N, L, h, force, dist=.05, normal=None):
    b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = force; b.inputs['Distance'].default_value = dist; L.new(h, b.inputs['Height'])
    if normal: L.new(normal, b.inputs['Normal'])
    return b.outputs[0]
def pbr(N, L, col, rug=.5, nor=None, metal=0., sss=0., emi=None, ef=0., coat=0., trans=0., alpha=None):
    b = N.new('ShaderNodeBsdfPrincipled')
    if isinstance(col, tuple): b.inputs['Base Color'].default_value = (*col, 1)
    else: L.new(col, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.03, .015, .01)
    if nor: L.new(nor, b.inputs['Normal'])
    if emi: b.inputs['Emission Color'].default_value = (*emi, 1); b.inputs['Emission Strength'].default_value = ef
    return b.outputs[0]
def objet(nom, V, F, mat, doux=True, uv=None):
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); me.update()
    if doux: me.shade_smooth()
    o = bpy.data.objects.new(nom, me); C.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def grille(nu, nv, ferme=False):
    F = []
    for i in range(nu - 1):
        for j in range(nv if ferme else nv - 1): F.append((i*nv+j, i*nv+(j+1) % nv, (i+1)*nv+(j+1) % nv, (i+1)*nv+j))
    return F

# monde
W = bpy.data.worlds.new('eau'); S.world = W; W.use_nodes = True; nt = W.node_tree; nt.nodes.clear(); p_, e_ = eau_dans(nt)
bg = nt.nodes.new('ShaderNodeBackground'); nt.links.new(e_.outputs[0], bg.inputs[0]); wo = nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0], wo.inputs[0])
# le monde lit « Incoming » à l'envers d'une surface : même sens que les matières (vérifié à l'image)

# ---------- surface vue d'en dessous (fenêtre de Snell) ----------
def m_surface(N, L):
    v = coord(N, L); n1 = bruit(N, L, .55, 3, v, .4); n2 = bruit(N, L, 2.6, 4, v, .6)
    nor = relief(N, L, n2, .55, .25, relief(N, L, n1, .8, .9))
    g = N.new('ShaderNodeNewGeometry'); d = N.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; L.new(g.outputs['Incoming'], d.inputs[0]); L.new(nor, d.inputs[1])
    ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(d.outputs['Value'], ab.inputs[0])
    col = rampe(N, L, ab.outputs[0], [(.0, (.002, .06, .13)), (.62, (.004, .13, .24)), (.74, (.02, .34, .50)), (.90, (.10, .62, .74)), (.99, (.35, .85, .88))])
    s = N.new('ShaderNodeVectorMath'); s.operation = 'DOT_PRODUCT'; s.inputs[1].default_value = tuple(Vector((.10, -.36, -1)).normalized())
    ad = N.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; L.new(nor, ad.inputs[0]); ad.inputs[1].default_value = (.35, .35, 0); L.new(g.outputs['Incoming'], ad.inputs[2])
    nn = N.new('ShaderNodeVectorMath'); nn.operation = 'NORMALIZE'; L.new(ad.outputs[0], nn.inputs[0]); L.new(nn.outputs[0], s.inputs[0])
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 160; mx0 = N.new('ShaderNodeMath'); mx0.operation = 'MAXIMUM'; mx0.inputs[1].default_value = 0
    L.new(s.outputs['Value'], mx0.inputs[0]); L.new(mx0.outputs[0], pw.inputs[0])
    st = N.new('ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'; st.inputs[1].default_value = 14; st.inputs[2].default_value = .8; L.new(pw.outputs[0], st.inputs[0])
    e = N.new('ShaderNodeEmission'); L.new(col, e.inputs[0]); L.new(st.outputs[0], e.inputs[1]); return e.outputs[0]
surf = objet('surface', [(-150, -150, 0), (150, -150, 0), (150, 150, 0), (-150, 150, 0)], [(0, 1, 2, 3)], matiere('surface', m_surface, .55))
surf.visible_shadow = False

# ---------- banc de poissons ----------
def maille_poisson(ph):
    nu, nv = 26, 12; V = []
    for i in range(nu):
        u = i / (nu - 1)
        if u < .80: h = .105 * (u / .30) ** .55 * (1 if u < .30 else 0) if u < .30 else .105 * (1 - .84 * ((u - .30) / .50) ** 1.5); w = h * .46
        else: k = (u - .80) / .20; h = .017 + .125 * k ** 1.3; w = .005
        h = max(h, .004); dy = .055 * u * u * math.sin(ph + u * 4.2)
        for j in range(nv):
            a = 2 * math.pi * j / nv; V.append((-(u - .4) - (.0 if u < .8 else .05 * abs(math.sin(a)) * (u - .8) * 5), dy + w * math.cos(a), h * math.sin(a)))
    return V, grille(nu, nv, True)
def m_poisson(N, L):
    t = N.new('ShaderNodeTexCoord'); x = N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Generated'], x.inputs[0])
    return pbr(N, L, rampe(N, L, x.outputs['Z'], [(.40, (.80, .88, .90)), (.60, (.25, .42, .50)), (.72, (.02, .07, .12))]), .25, metal=.55)
m_fish = matiere('poisson', m_poisson)
MF = []
for k in range(8):
    V, F = maille_poisson(k * math.tau / 8); o = objet(f'mf{k}', V, F, m_fish); MF.append(o.data); bpy.data.objects.remove(o)
BANC = []
for i in range(900):
    o = bpy.data.objects.new('f', MF[i % 8]); C.objects.link(o)
    BANC.append((o, random.uniform(0, math.tau), random.gauss(4.6, 1.5), random.gauss(0, 4.2), random.uniform(.32, .44), random.uniform(.85, 1.15), i % 8))
def anime_banc(t):
    vis = t < P[3] - .4
    for o, a, r, h, s, v, k in BANC:
        o.hide_render = not vis
        if not vis: continue
        an = a + .42 * v * t + .25 * math.sin(h + t * .7); rr = max(r + .5 * math.sin(a * 3 + t), 2.3)
        z = -14.5 + h * (1.1 + .25 * math.sin(an * 2 + t * .6)) + 2.2 * math.sin(an + .8)
        o.location = (rr * math.cos(an), 1.5 + rr * math.sin(an), z); o.rotation_euler = (0, .12 * math.cos(an + .8), an + math.pi / 2 + .1); o.scale = (s * 1.4,) * 3
        o.data = MF[int(k + t * 9 * v) % 8]

# ---------- méduses lumineuses ----------
def m_meduse(col, f):
    def g(N, L):
        lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; v = coord(N, L, (1, 1, 1)); nb = bruit(N, L, 7, 3, v)
        e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L.new(lw.outputs['Facing'], mm.inputs[0]); L.new(nb, mm.inputs[1])
        m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY_ADD'; m2.inputs[1].default_value = f; m2.inputs[2].default_value = f * .05; L.new(mm.outputs[0], m2.inputs[0]); L.new(m2.outputs[0], e.inputs[1])
        t = N.new('ShaderNodeBsdfTransparent'); ad = N.new('ShaderNodeAddShader'); L.new(e.outputs[0], ad.inputs[0]); L.new(t.outputs[0], ad.inputs[1]); return ad.outputs[0]
    return g
MED = []
def meduse(loc, taille, col, ph):
    mat = matiere('med', m_meduse(col, 2.6), .8); nu, nv = 20, 48
    cloche = objet('cloche', [(0, 0, 0)] * (nu * nv), grille(nu, nv, True), mat); te = []
    for k in range(18):
        cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .006 if k < 14 else .035; cu.bevel_resolution = 1
        sp = cu.splines.new('POLY'); sp.points.add(27); cu.materials.append(mat); o = bpy.data.objects.new('t', cu); C.objects.link(o); te.append((o, k))
        for i, p in enumerate(sp.points): p.radius = 1 - .8 * i / 27
    MED.append((cloche, te, Vector(loc), taille, ph))
for k_, (x_, y_, z_, s_, c_) in enumerate([(-1.0, 3.6, -31, .8, (.12, .40, 1.)), (1.4, 5.0, -38, 1.3, (.75, .10, .60)), (-1.7, 5.6, -46, 1.2, (.10, .65, .90)), (.7, 3.4, -53, .7, (1., .22, .25)),
    (-.6, 4.4, -62, .95, (.35, .20, 1.)), (1.5, 5.2, -70, 1.2, (.08, .60, 1.)), (-1.5, 4.2, -78, .85, (.95, .12, .55)), (.5, 3.8, -87, .8, (.15, .75, .85)), (-.7, 4.6, -96, 1.0, (.9, .25, .2)), (1.0, 4.4, -105, .9, (.25, .30, 1.))]): meduse((x_, y_, z_), s_, c_, k_ * 1.7)
def anime_med(t):
    for cl, te, loc, s, ph in MED:
        vis = P[1] < t < P[5] and -14 < cz(t) - loc.z < 26
        cl.hide_render = not vis
        for o, _ in te: o.hide_render = not vis
        if not vis: continue
        b = math.sin(t * 2.4 + ph); o_ = 1 + .16 * b; nu, nv = 20, 48; V = []
        for i in range(nu):
            u = i / (nu - 1); r = .5 * math.sin(u * 1.75) ** .8 * (1 + (o_ - 1) * u * 1.4); z = .42 * math.cos(u * 1.75) * (1 - .12 * b)
            for j in range(nv): a = math.tau * j / nv; rr = r * (1 + .05 * u ** 4 * math.cos(a * 12)); V += [rr * math.cos(a), rr * math.sin(a), z]
        cl.data.vertices.foreach_set('co', V); cl.data.update(); cl.location = loc; cl.scale = (s,) * 3; cl.rotation_euler = (.25, .15, 0)
        for o, k in te:
            pts = o.data.splines[0].points; ce = k >= 14; a = math.tau * k / 14; r = .06 if ce else .47 * o_; lg = .9 if ce else 2.1
            for i, p in enumerate(pts):
                q = i / 27; w = .16 * q * math.sin(t * 1.7 + ph + a * 2 - q * 6); p.co = (r * math.cos(a) * (1 - .3 * q) + w, r * math.sin(a) * (1 - .3 * q) + w * .6, -.06 - lg * q, 1)
            o.location = loc; o.scale = (s,) * 3; o.rotation_euler = (.25, .15, 0)

# ---------- cachalot (16 m, vertical, qui remonte devant nous) ----------
def m_whale(N, L):
    v = coord(N, L); lon = coord(N, L, (1, 1, .30)); rides = bruit(N, L, 3.2, 3, lon, .7); pore = bruit(N, L, 60, 3, v); taches = bruit(N, L, .9, 5, v)
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .9; wv = N.new('ShaderNodeVectorMath'); wv.operation = 'ADD'; L.new(v, wv.inputs[0])
    nt_ = N.new('ShaderNodeTexNoise'); nt_.inputs['Scale'].default_value = .8; L.new(v, nt_.inputs[0]); L.new(nt_.outputs[1], wv.inputs[1]); L.new(wv.outputs[0], vo.inputs['Vector'])
    ligne = rampe(N, L, vo.outputs[0], [(.0, (.17, .175, .18)), (.0018, (.09, .095, .10)), (.0045, (0, 0, 0))]); masq = rampe(N, L, bruit(N, L, 1.7, 2, v), [(.52, (0, 0, 0)), (.60, (1, 1, 1))])
    gm = N.new('ShaderNodeMix'); gm.data_type = 'RGBA'; gm.blend_type = 'MULTIPLY'; gm.inputs[0].default_value = 1; L.new(ligne, gm.inputs[6]); L.new(masq, gm.inputs[7]); griff = gm.outputs[2]
    tc = N.new('ShaderNodeSeparateXYZ'); L.new(v, tc.inputs[0]); mr_ = N.new('ShaderNodeMapRange'); mr_.inputs['From Min'].default_value = -5.2; mr_.inputs['From Max'].default_value = -7.5; mr_.inputs['To Min'].default_value = .05; mr_.inputs['To Max'].default_value = .5
    L.new(tc.outputs['Z'], mr_.inputs['Value'])
    c1 = rampe(N, L, taches, [(.35, (.020, .023, .027)), (.60, (.042, .046, .052)), (.80, (.085, .088, .092))]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'ADD'; mx.inputs[0].default_value = .8
    L.new(c1, mx.inputs[6]); L.new(griff, mx.inputs[7]); b = N.new('ShaderNodeBump'); b.inputs['Distance'].default_value = .10; L.new(mr_.outputs[0], b.inputs['Strength']); L.new(rides, b.inputs['Height'])
    return pbr(N, L, mx.outputs[2], .30, relief(N, L, pore, .10, .006, b.outputs[0]), coat=.6)
mb_ = lambda: matiere('blanc', lambda N, L: pbr(N, L, (.40, .39, .37), .35, coat=.5))
mw = matiere('cachalot', m_whale); LW = 16.
hh = courbe([(0, .35), (.012, .85), (.04, 1.25), (.12, 1.55), (.28, 1.62), (.45, 1.60), (.62, 1.22), (.78, .72), (.92, .34), (1, .16)])
ww = courbe([(0, .25), (.012, .62), (.04, .88), (.12, 1.05), (.28, 1.18), (.45, 1.35), (.62, 1.0), (.78, .5), (.92, .19), (1, .06)])
nu, nv = 260, 128; V = []
for i in range(nu):
    u = i / (nu - 1); h, w = hh(u), ww(u); ex = .72 if u < .3 else .72 + .28 * min((u - .3) / .2, 1)
    dos = .22 * math.exp(-((u - .66) / .025) ** 2) + .1 * math.exp(-((u - .72) / .02) ** 2) + .07 * math.exp(-((u - .77) / .018) ** 2)
    for j in range(nv):
        a = math.tau * j / nv; ca, sa = math.cos(a), math.sin(a)
        x = h * math.copysign(abs(ca) ** ex, ca) + (dos if ca > .9 else 0); y = w * math.copysign(abs(sa) ** ex, sa)
        if u < .30 and ca < -.55: y *= 1 - .45 * (-ca - .55) / .45; x += .22 * (1 - u / .3) * (-ca - .55) / .45     # dessous de la tête plus étroit
        k = .035 * mn.noise(Vector((x * 1.3, y * 1.3, u * 34))) * (1 if u > .22 else .35); r = math.hypot(x, y) + 1e-6
        V.append((x * (1 + k / r), y * (1 + k / r), -u * LW))
F = grille(nu, nv, True) + [tuple(range(nv))]
wh = objet('cachalot', V, F, mw); wh.data.shade_smooth()
def ruban(pts_a, pts_b, ep):
    V = []; n = len(pts_a)
    for a, b in zip(pts_a, pts_b):
        for q in np.linspace(0, 1, 7): c = Vector(a).lerp(Vector(b), q); V.append((c, ep * math.sin(math.pi * q)))
    return V, n
def plaque(nom, A_, B_, axe, ep, mat, par):
    n = len(A_); m = 9; V = []
    for sg in (1, -1):
        for k_, (a, b) in enumerate(zip(A_, B_)):
            for q in np.linspace(0, 1, m): c = Vector(a).lerp(Vector(b), q); V.append(c + Vector(axe) * (sg * ep * (1 - (k_ / (n - 1)) ** 3) * math.sqrt(max(4 * q * (1 - q), 0)) * .5))
    g = grille(n, m); F = g + [tuple(x + n * m for x in reversed(f)) for f in g]; o = objet(nom, V, F, mat); o.parent = par; return o
# mâchoire inférieure, nageoire pectorale, caudale
MB = mb_(); JX = lambda u: -1.12 - 1.35 * (1 - u) ** 1.1                     # gueule entrouverte
V = []
for i in range(60):
    u = i / 59; r = (.10 + .20 * u) * (min(u / .06, 1)) ** .5
    for j in range(24): a = math.tau * j / 24; V.append((JX(u) + r * .9 * math.cos(a), r * 1.15 * math.sin(a), -(1.0 + 4.0 * u)))
j_ = objet('machoire', V, grille(60, 24, True), mw); j_.parent = wh
V = []
for i in range(60):
    u = i / 59; r = (.10 + .20 * u) * (min(u / .06, 1)) ** .5
    for j in range(9): a = math.pi * (-.24 + .48 * j / 8); V.append((JX(u) + r * .9 * math.cos(a) + .012, r * 1.17 * math.sin(a), -(1.0 + 4.0 * u)))
o = objet('gencive', V, grille(60, 9), MB); o.parent = wh
for sg in (1, -1):
    for k in range(20):
        u = .03 + .75 * k / 19; r = .10 + .20 * u; bm = bmesh.new(); bmesh.ops.create_cone(bm, segments=12, radius1=.036, radius2=.006, depth=.17); me = bpy.data.meshes.new('d'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(MB)
        o = bpy.data.objects.new('d', me); C.objects.link(o); o.parent = wh; o.location = (JX(u) + r * .75 + .08, sg * r * .62, -(1.0 + 4.0 * u)); o.rotation_euler = (0, math.pi / 2, 0)
n = 14; q = np.linspace(0, 1, n)
pec = plaque('pec', [(-.75 - .25 * x, -1.15 - 1.0 * x, -5.6 - .9 * x - .25 * math.sin(x * 3)) for x in q], [(-.75 - .25 * x, -1.15 - 1.0 * x, -6.9 + .3 * x ** 3) for x in q], (1, 0, 0), .2, mw, wh)
for sg in (1, -1):
    plaque('caud', [(0, sg * 2.2 * x, -15.1 - .9 * x ** 1.6) for x in q], [(0, sg * 2.2 * x, -16.4 + .25 * math.sin(x * math.pi) + .4 * x ** 3) for x in q], (1, 0, 0), .22, mw, wh)
# œil
def m_oeil(N, L): return pbr(N, L, (.012, .008, .006), .03, coat=1.)
YO = Vector((-1.02, -1.08, -4.75)); MP = matiere('paupiere', lambda N, L: pbr(N, L, (.022, .024, .028), .55, relief(N, L, bruit(N, L, 25, 4, coord(N, L)), .5, .02)))
def sph(nom, r, mat, par, loc, ec=(1, 1, 1), seg=48):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(mat)
    o = bpy.data.objects.new(nom, me); C.objects.link(o); o.parent = par; o.location = loc; o.scale = ec; return o
sph('oeil', .085, matiere('oeil', m_oeil), wh, YO)
for k, (r, e) in enumerate([(.104, .034), (.160, .014)]):      # paupières : plis concentriques
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=e, major_segments=64, minor_segments=14); o = bpy.context.object; o.data.shade_smooth(); o.data.materials.append(MP)
    o.parent = wh; o.location = YO + Vector((0, .052 * k + .012, 0)); o.rotation_euler = (math.pi / 2, 0, 0); o.scale = (.72, 1.25, 1)

# ---------- proue d'épave ----------
def m_rouille(N, L):
    v = coord(N, L); coul = bruit(N, L, 1.6, 8, coord(N, L, (1, 1, .12)), .6); g = bruit(N, L, 5, 10, v, .4); f = bruit(N, L, 22, 6, v)
    c = rampe(N, L, coul, [(.28, (.022, .017, .015)), (.45, (.10, .045, .022)), (.58, (.26, .10, .035)), (.72, (.36, .22, .12))]); return pbr(N, L, c, .85, relief(N, L, f, .5, .05, relief(N, L, g, .9, .25)))
mr = matiere('rouille', m_rouille); H = 15.; TI = bpy.data.objects.new('epave', None); C.objects.link(TI)
def demi(s, z): b = 13.5 * (1 - math.exp(-s / 11.)); q = max(z / H, 0) ; return b * (.18 + .82 * q ** .75) * (1 if s > 0 else 0) + .05
def livet(s): return H + 1.4 * math.exp(-s / 16)                     # le pont remonte vers la proue
for sg in (1, -1):
    V = []; ns, nz = 150, 60
    for i in range(ns):
        s = 45 * (i / (ns - 1)) ** 1.7
        for j in range(nz): z = livet(s) * j / (nz - 1); V.append((sg * (demi(s, z) + .05 * mn.noise(Vector((s, z, sg)))), s + .02 * (H - z), z))
    objet('coque', V, grille(ns, nz), mr).parent = TI
V = []; 
for i in range(80):
    s = 45 * (i / 79) ** 1.7
    for j in range(24): x = -1 + 2 * j / 23; V.append((x * (demi(s, livet(s)) - .02), s, livet(s) - 1.05 + .06 * mn.noise(Vector((x * 6, s, 3)))))
objet('pont', V, grille(80, 24), mr).parent = TI
def tube(pts, r, mat, par):
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    cu.materials.append(mat); o = bpy.data.objects.new('tube', cu); C.objects.link(o); o.parent = par; return o
ss = [34 * (i / 60) ** 1.6 for i in range(61)]
for sg in (1, -1):
    for h in (.35, .7, 1.08): tube([(sg * (demi(s, livet(s)) - .03), s + .02, livet(s) + h + .04 * math.sin(s * 3 + h)) for s in ss], .035 if h < 1 else .05, mr, TI)
    for s in np.arange(0, 30, .95):
        x = sg * (demi(s, livet(s)) - .03); tube([(x, s + .02, livet(s) - .1), (x + sg * .03 * math.sin(s * 5), s + .02, livet(s) + 1.1)], .04, mr, TI)
    for k in range(230):                                             # « rusticles » : stalactites de rouille
        s = 26 * random.random() ** 1.6; z = livet(s) - (.02 if random.random() < .55 else random.uniform(1, 9)); l = random.uniform(.3, 1.9); x = sg * (demi(s, z) + .04); r = random.uniform(.03, .09)
        o = tube([(x, s, z), (x + sg * .05, s, z - l * .5), (x + sg * .02, s, z - l)], r, mr, TI)
        for p, q in zip(o.data.splines[0].points, (1, .75, .05)): p.radius = q
    # ancre latérale + écubier
    s, z = 5.2, 10.2; x = demi(s, z); an = bpy.data.objects.new('ancre', None); C.objects.link(an); an.parent = TI; an.location = (sg * (x + .28), s, z); an.rotation_euler = (0, 0, sg * -.75)
    tube([(0, 0, 1.3), (0, 0, -1.3)], .15, mr, an); tube([(0, -1.0, -.5), (0, -.7, -1.15), (0, 0, -1.4), (0, .7, -1.15), (0, 1.0, -.5)], .2, mr, an)
tube([(0, -.02, livet(0) + 1.1), (0, .0, 0)], .11, mr, TI)            # étrave
tube([(0, 5.5, livet(5) - 1), (0, 5.5, livet(5) + 1.6), (0, 2.2, livet(5) + 2.6)], .16, mr, TI)   # bossoir d'ancre
for x in (-1.1, 1.1): tube([(x * (1 + .02 * k), 4 + k, livet(4 + k) - .92 + .03 * (k % 2)) for k in range(18)], .12, mr, TI)     # chaînes
TI.location = (-3.6, 7.2, ZT - 12.); TI.rotation_euler = (math.radians(-5), math.radians(4), math.radians(-24))

# ---------- poisson-limace des abysses ----------
def m_limace(N, L):
    nb = bruit(N, L, 9, 4, coord(N, L)); c = rampe(N, L, nb, [(.3, (.85, .55, .52)), (.7, (.95, .82, .78))]); return pbr(N, L, c, .28, relief(N, L, nb, .15, .01), sss=.9, coat=.6)
ml = matiere('limace', m_limace); NU, NV = 70, 28; LI = objet('limace', [(0, 0, 0)] * (NU * NV), grille(NU, NV, True), ml)
def m_voile(N, L):
    t = N.new('ShaderNodeBsdfTransparent'); d = N.new('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value = (.95, .75, .72, 1); g = N.new('ShaderNodeBsdfDiffuse'); g.inputs[0].default_value = (.9, .7, .68, 1)
    a = N.new('ShaderNodeMixShader'); L.new(d.outputs[0], a.inputs[1]); L.new(g.outputs[0], a.inputs[2]); b = N.new('ShaderNodeMixShader'); b.inputs[0].default_value = .5; L.new(t.outputs[0], b.inputs[1]); L.new(a.outputs[0], b.inputs[2]); return b.outputs[0]
mvo = matiere('voile', m_voile); NA = objet('nageoire', [(0, 0, 0)] * (NU * 6), grille(NU, 6), mvo); PE = [objet('pect', [(0, 0, 0)] * (14 * 8), grille(14, 8), mvo) for _ in (0, 1)]
mo = matiere('oeil2', lambda N, L: pbr(N, L, (.004, .004, .006), .05, coat=1.)); YL = [sph('ol', .0085, mo, None, (0, 0, 0)) for _ in (0, 1)]
lh = courbe([(0, .004), (.03, .022), (.1, .042), (.2, .05), (.3, .042), (.45, .024), (.7, .011), (1, .002)])
def anime_limace(t):
    vis = P[7] - 1.2 < t < P[9] + 1; T = t - (P[7] + .85)
    for o in [LI, NA] + PE + YL: o.hide_render = not vis
    if not vis: return
    LG = .52; ax = lambda u: Vector((LG * (u - .35), .055 * u ** 1.4 * math.sin(t * 5.5 - u * 6.5), .012 * math.sin(t * 2 - u * 4)))
    V = []
    for i in range(NU):
        u = i / (NU - 1); c = ax(u); r = lh(u)
        for j in range(NV): a = math.tau * j / NV; V += [c.x, c.y + r * .82 * math.cos(a), c.z + r * (1.0 if math.sin(a) > 0 else .92) * math.sin(a)]
    LI.data.vertices.foreach_set('co', V); LI.data.update(); V = []
    for i in range(NU):
        u = i / (NU - 1); c = ax(u); h = lh(u) + (.030 * math.sin(math.pi * min(max((u - .2) / .8, 0), 1)) ** .6 if u > .2 else 0)
        for q in np.linspace(-1, 1, 6): V += [c.x, c.y + .004 * math.sin(t * 9 + u * 30) * abs(q), c.z + h * q]
    NA.data.vertices.foreach_set('co', V); NA.data.update()
    for o, sg in zip(PE, (1, -1)):
        V = []; c = ax(.17)
        for i in range(14):
            for k in range(8): x = i / 13; y = k / 7; V += [c.x + .055 * y + .05 * x, c.y + sg * (.035 + .085 * x), c.z - .015 - .05 * x * (.4 + y) + .018 * math.sin(t * 6 + x * 4 + y * 3) * x]
        o.data.vertices.foreach_set('co', V); o.data.update()
    base = Vector((.20 - .115 * T, .86, ZF + .02 - .03 * T)); R = Euler((.1, -.08, .28))
    for o in [LI, NA] + PE: o.location = base; o.rotation_euler = R
    for o, sg in zip(YL, (1, -1)): o.location = base + R.to_matrix() @ (ax(.075) + Vector((0, sg * .0275, .012)))

# ---------- fond + sac ----------
def m_vase(N, L):
    v = coord(N, L); g = bruit(N, L, 1.3, 9, v, .2); f = bruit(N, L, 60, 5, v); return pbr(N, L, rampe(N, L, g, [(.3, (.20, .155, .11)), (.7, (.42, .345, .26))]), .95, relief(N, L, f, .35, .012))
def zf(x, y): return .09 * mn.noise(Vector((x * .55, y * .55, 1))) + .035 * mn.noise(Vector((x * 2.1, y * 2.1, 5))) + .011 * mn.noise(Vector((x * 7, y * 7, 9)))
n = 300; xs = np.linspace(-1, 1, n); xs = np.sign(xs) * abs(xs) ** 1.9 * 16; V = [(x, y + 2.3, zf(x, y + 2.3)) for x in xs for y in xs]
FO = objet('fond', V, [f[::-1] for f in grille(n, n)], matiere('vase', m_vase)); FO.location = (0, 0, ZB)
mc = matiere('caillou', lambda N, L: pbr(N, L, (.05, .045, .042), .8, relief(N, L, bruit(N, L, 30, 6, coord(N, L)), .6, .02)))
for k in range(60):
    x, y = random.uniform(-3, 3), random.uniform(.6, 9)
    if abs(x) < .5 and y < 3.2: continue
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=random.uniform(.015, .07)); sd = random.random() * 99
    for v in bm.verts: v.co *= 1 + .5 * mn.noise(v.co * 18 + Vector((sd, 0, 0)))
    me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(mc); o = bpy.data.objects.new('c', me); C.objects.link(o); o.location = (x, y, ZB + zf(x, y))
SAC = None
if os.path.exists(ICI + '/sac.npz'):
    d = np.load(ICI + '/sac.npz'); SP = d['pos'].astype(np.float32); 
    def m_sac(N, L):
        im = N.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(ICI + '/sac.png'); uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; L.new(uv.outputs[0], im.inputs[0])
        v = coord(N, L); pl = bruit(N, L, 16, 6, v, 1.5); nor = relief(N, L, pl, .55, .02)
        d_ = N.new('ShaderNodeBsdfDiffuse'); tr = N.new('ShaderNodeBsdfTranslucent'); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .16; tp = N.new('ShaderNodeBsdfTransparent')
        for x in (d_, tr): L.new(im.outputs[0], x.inputs['Color'])
        for x in (d_, tr, gl): L.new(nor, x.inputs['Normal'])
        a = N.new('ShaderNodeMixShader'); a.inputs[0].default_value = .55; L.new(d_.outputs[0], a.inputs[1]); L.new(tr.outputs[0], a.inputs[2])
        b = N.new('ShaderNodeMixShader'); b.inputs[0].default_value = .16; L.new(a.outputs[0], b.inputs[1]); L.new(tp.outputs[0], b.inputs[2])
        fr = N.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.4; c = N.new('ShaderNodeMixShader'); L.new(fr.outputs[0], c.inputs[0]); L.new(b.outputs[0], c.inputs[1]); L.new(gl.outputs[0], c.inputs[2]); return c.outputs[0]
    SAC = objet('sac', SP[0], d['faces'].tolist(), matiere('sac', m_sac)); u = SAC.data.uv_layers.new(name='uv')
    vi = np.zeros(len(SAC.data.loops), int); SAC.data.loops.foreach_get('vertex_index', vi); u.data.foreach_set('uv', d['uv'][vi].astype(np.float32).ravel())
    sd = SAC.modifiers.new('s', 'SUBSURF'); sd.levels = sd.render_levels = 2; SAC.location = (0, 2.45, ZB + zf(0, 2.45) - .035); SAC.rotation_euler = (0, 0, math.radians(14))
def anime_sac(t):
    if SAC is None: return
    SAC.hide_render = t < NOIR + .2
    x = max(t - P[9], 0) * 30 * 1.15; i = int(x) % (len(SP) - 1); f = x - int(x); SAC.data.vertices.foreach_set('co', (SP[i] * (1 - f) + SP[i+1] * f).ravel()); SAC.data.update()

# ---------- neige marine ----------
def m_neige(N, L):
    d = N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.85, .88, .9, 1); return d.outputs[0]
no = 110000; V = []; F = []
for i in range(no):
    c = Vector((random.uniform(-3.2, 3.2), random.uniform(-.5, 7), random.uniform(ZB + .1, -2))); r = .0021 + .0032 * random.random() ** 5; b = len(V)
    for e in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)): V.append(c + Vector(e) * random.uniform(.6, 1.3))
    F += [(b, b+2, b+4), (b+2, b+1, b+4), (b+1, b+3, b+4), (b+3, b, b+4), (b+2, b, b+5), (b+1, b+2, b+5), (b+3, b+1, b+5), (b, b+3, b+5)]
objet('neige', V, F, matiere('neige', m_neige), False)

# ---------- bulles du plongeon ----------
def m_bulle(N, L):
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; c = rampe(N, L, lw.outputs['Facing'], [(.0, (.10, .45, .55)), (.72, (.05, .30, .42)), (.95, (.9, 1, 1))]); e = N.new('ShaderNodeEmission'); L.new(c, e.inputs[0]); e.inputs[1].default_value = 1.3
    t = N.new('ShaderNodeBsdfTransparent'); m = N.new('ShaderNodeMixShader'); f = rampe(N, L, lw.outputs['Facing'], [(.35, (.12, .12, .12)), (.95, (1, 1, 1))]); L.new(f, m.inputs[0]); L.new(t.outputs[0], m.inputs[1]); L.new(e.outputs[0], m.inputs[2]); return m.outputs[0]
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1); mbu = bpy.data.meshes.new('bulle'); bm.to_mesh(mbu); bm.free(); mbu.shade_smooth(); mbu.materials.append(matiere('bulle', m_bulle)); BU = []
for k in range(420):
    o = bpy.data.objects.new('b', mbu); C.objects.link(o); BU.append((o, random.gauss(0, .8), random.uniform(.7, 4.5), random.uniform(-4.5, .6), random.uniform(.006, .05) * random.random() ** .6 + .004, random.random() * 9))
def anime_bulles(t):
    for o, x, y, z, r_, ph in BU:
        o.hide_render = t > 4.5
        if t > 4.5: continue
        zz = -3.2 + z + t * (.9 + 14 * r_); w = .12 * math.sin(t * 11 + ph); o.location = (x * (1 + .25 * t) + .06 * math.sin(t * 5 + ph), y, min(zz, -.15)); o.scale = (r_ * (1 + w), r_ * (1 + w), r_ * (1 - 1.6 * w) * .85); o.hide_render = zz > -.2

# ---------- lumières, caméra ----------
so = bpy.data.lights.new('soleil', 'SUN'); SO = bpy.data.objects.new('soleil', so); C.objects.link(SO); SO.rotation_euler = (.3, .1, 0); so.angle = .2; so.color = (.6, .95, 1)
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); C.objects.link(CAM); S.camera = CAM; cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 24; cam.clip_start = .02; cam.clip_end = 600; cam.dof.use_dof = True
def lampe(nom, loc, taille, coul):
    l = bpy.data.lights.new(nom, 'SPOT'); l.spot_size = taille; l.spot_blend = .75; l.shadow_soft_size = .05; l.color = coul; o = bpy.data.objects.new(nom, l); C.objects.link(o); o.parent = CAM; o.location = loc; return l, o
L1, O1 = lampe('l1', (.55, .5, .05), math.radians(78), (.86, .95, 1.)); L2, O2 = lampe('l2', (-.75, -.15, .1), math.radians(95), (.55, .8, 1.))
focale = courbe([(0, 17), (P[3], 20), (P[4], 21), (P[6], 21), (P[6] + .5, 19), (P[7], 22), (P[7] + 1.5, 26), (P[8], 26), (P[9], 21), (P[10], 25), (P[11], 27), (FIN, 27)])
puiss = courbe([(0, 0), (LAMPE, 2600), (P[5] + .5, 2600), (P[6] - .7, 3500), (P[6] - .1, 26000), (P[7] - .5, 17000), (P[7] + .2, 150), (P[8], 110), (P[8] + .8, 900), (P[9] + .6, 1500), (P[10] - .8, 400), (P[10], 80), (P[11] + 1.5, 40), (FIN - .8, 30), (FIN, 60)])
foc = courbe([(0, 6), (P[5], 4), (P[6], 5), (P[6] + .6, 11), (P[7] - .4, 8), (P[7] + .5, .85), (P[8], .82), (P[8] + .8, 5), (P[10] - .8, 2.2), (P[10], .92), (P[11] + 1.5, .57), (FIN - .8, .44), (FIN, .12)])
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
N = A.images or int(round(FIN * FPS))
ORD = [int(x) for x in A.only.split(',')] if A.only else [f for f in range(N) if (f * A.parts) // N == A.part]
zw = courbe([(0, -190), (P[4], -166), (P[4] + 1.4, -143.6), (P[5] + .1, -142.6), (P[5] + 1.5, -139), (P[6], -131), (FIN, -131)])
def pose(f):
    t = f / FPS; a = .5 + .5 * lisse(LAMPE, LAMPE + 2, t); s = lambda k, w: mn.noise(Vector((t * w, k * 7.3, .5)))
    cx = CX(t); ly = math.degrees(math.atan2(cx, max(2.45 - cy(t), .3))) if t > P[10] - .9 else 0; a *= 1 - .6 * lisse(P[10] - .8, P[10], t)
    CAM.location = (cx + .10 * s(1, .8) * (1 if t < P[10] - .8 else .25), cy(t) + .06 * s(2, .7), cz(t)); CAM.rotation_euler = (math.radians(90 + cp(t) + 1.3 * s(3, .9)), math.radians(2.2 * s(5, .5)), math.radians(cyaw(t) + ly + 1.4 * s(4, .8)))
    wh.location = (.95, 6.0 - 1.0 * lisse(P[4], P[5], t), zw(t) + 4.75); wh.rotation_euler = (math.radians(-4 + 3 * math.sin(t * 1.3)), math.radians(4), math.radians(8))
for f in sorted({g + d for g in ORD for d in (-1, 0, 1)}):
    pose(f)
    for o in (CAM, wh): o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
R = S.render; R.engine = 'CYCLES'; R.resolution_x = 1080; R.resolution_y = 1920; R.resolution_percentage = A.scale; S.cycles.samples = A.spp; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'
S.cycles.max_bounces = 4; S.cycles.diffuse_bounces = 1; S.cycles.glossy_bounces = 2; S.cycles.transparent_max_bounces = 10; S.cycles.transmission_bounces = 2; S.cycles.sample_clamp_indirect = 3; S.cycles.caustics_reflective = False
R.use_persistent_data = True; R.use_motion_blur = True; R.motion_blur_shutter = .45; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 96
os.makedirs(A.out, exist_ok=True)
for f in ORD:
    t = f / FPS; S.frame_set(f); gh.outputs[0].default_value = (*haut(t), 1); gb.outputs[0].default_value = (*bas(t), 1); gk.outputs[0].default_value = kd(t)
    so.energy = 3.2 * (1 - lisse(P[1], P[3], t)); cam.lens = focale(t); cam.dof.focus_distance = foc(t); cam.dof.aperture_fstop = 2.0 if P[7] - .3 < t else 5.6
    for o in (O1, O2): o.rotation_euler = (Vector((0, 0, -foc(t))) - o.location).to_track_quat('-Z', 'Y').to_euler()
    R.motion_blur_shutter = .22 if t < P[2] else .4
    # allumage hésitant de la lampe
    d = t - LAMPE; on = 0 if d < 0 else (1 if d < .07 else 0 if d < .19 else .7 if d < .25 else .15 if d < .36 else 1)
    x = t - NOIR; on *= 1 if x < 0 else .1 if x < .08 else .8 if x < .15 else 0 if t < P[10] - .06 else 1 if t < P[10] + .02 else .25 if t < P[10] + .10 else 1
    L1.energy = puiss(t) * on; L2.energy = puiss(t) * .28 * on
    surf.hide_render = t > P[3] + 1; TI.hide_render = False
    ep = P[6] - .6 < t < P[7] + 1.2
    for o in TI.children_recursive: o.hide_render = not ep
    for o in [wh] + list(wh.children): o.hide_render = not (P[3] < t < P[6] + 1)
    S.view_settings.exposure = 0.0
    anime_banc(t); anime_bulles(t); anime_med(t); anime_limace(t); anime_sac(t)
    R.filepath = f'{os.path.abspath(A.out)}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print('IMG', f, flush=True)
