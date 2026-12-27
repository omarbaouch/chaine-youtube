"""« Ta part de tout l'or du monde » : un seul recul, de 11 mm à 22,6 m, puis on replonge (boucle). Tout est à l'échelle réelle, en mètres.
python scene.py --part 0 --parts 20 --images 1000 --out out   |   --only 12,300 --scale 33 --spp 12 pour un essai"""
import sys, os, json, argparse
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI + '/../_atelier')
from outils import *
A = argparse.ArgumentParser(); A.add_argument('--part', type=int, default=0); A.add_argument('--parts', type=int, default=1); A.add_argument('--images', type=int, default=0); A.add_argument('--out', default='out')
A.add_argument('--only', default=''); A.add_argument('--scale', type=int, default=100); A.add_argument('--spp', type=int, default=20); A.add_argument('--de', type=int, default=0); A.add_argument('--a', type=int, default=10**6); A = A.parse_args()
FPS = 30; T_ = json.load(open(ICI + '/temps.json')); P = T_['p']; FIN = T_['fin']; random.seed(4); np.random.seed(4); S = neuf(); C = S.collection
HOR = (1.0, .64, .33)                                                  # brume orange de l'horizon

# ================= CIEL =================
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; N.clear(); bg = N.new('ShaderNodeBackground'); wo = N.new('ShaderNodeOutputWorld'); L.new(bg.outputs[0], wo.inputs[0])
t = N.new('ShaderNodeTexCoord'); z = N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Generated'], z.inputs[0])
ci = rampe(N, L, z.outputs[2], [(0, HOR), (.08, (.86, .42, .24)), (.22, (.30, .23, .33)), (.48, (.055, .095, .23)), (1, (.018, .035, .12))])
mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.3, 1.3, 7); L.new(t.outputs['Generated'], mp.inputs[0]); nu = rampe(N, L, bruit(N, L, 2.2, 9, .5, vec=mp.outputs[0]), [(.50, 0.), (.72, .60)])
ha_ = rampe(N, L, z.outputs[2], [(.02, 0.), (.10, 1.), (.42, .8), (.65, 0.)]); ciel = melange(N, L, ma(N, L, 'MULTIPLY', nu, ha_), ci, (1.0, .42, .22)); V_ = t.outputs['Generated']
def lueur(d, a, b_):
    q = N.new('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; L.new(V_, q.inputs[0]); q.inputs[1].default_value = Vector(d).normalized(); return rampe(N, L, q.outputs['Value'], [(a, 0.), (b_, 1.)])
def ajoute(x, f, coul, force):
    m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'ADD'; m.clamp_result = False; L.new(f, m.inputs[0]); L.new(x, m.inputs[6]); m.inputs[7].default_value = (*[c_*force for c_ in coul], 1); return m.outputs[2]
mn__ = N.new('ShaderNodeMapping'); mn__.inputs['Scale'].default_value = (2.1, 2.1, 3.4); mn__.inputs['Location'].default_value = (.7, .3, .2); L.new(V_, mn__.inputs[0]); tach = rampe(N, L, bruit(N, L, 1.25, 5, .9, vec=mn__.outputs[0]), [(.40, .03), (.50, .42), (.63, 1.)])      # nuages dans les reflets
x = ajoute(ciel, ma(N, L, 'MULTIPLY', tach, lueur((-1, .12, .22), .58, .98)), (1, .72, .30), 1.75); x = ajoute(x, lueur((1, -.55, .50), .60, .97), (1, .74, .38), 1.1); x = ajoute(x, lueur((-.1, -1, .35), .55, 1.), (1, .75, .42), .85)
lp_ = N.new('ShaderNodeLightPath'); L.new(melange(N, L, lp_.outputs['Is Camera Ray'], x, ciel), bg.inputs[0]); bg.inputs[1].default_value = .85

# ================= MATIÈRES =================
def matiere_or(nom, tas=False, petit=False):
    m, N, L, b = mat(nom, (1., .73, .29), .2, metal=1)
    if tas:
        g = N.new('ShaderNodeNewGeometry'); i = g.outputs['Random Per Island']; L.new(rampe(N, L, i, [(0, (1., .67, .18)), (1, (1., .77, .29))]), b.inputs['Base Color'])
        L.new(ma(N, L, 'ADD', .11, ma(N, L, 'MULTIPLY', ma(N, L, 'FRACT', ma(N, L, 'MULTIPLY', i, 37.)), .12)), b.inputs['Roughness'])
    else:
        e = 260 if petit else 26; f = bruit(N, L, e, 7, .3); L.new(rampe(N, L, f, [(.30, .12), (.70, .23)]), b.inputs['Roughness'])
        k = relief(N, L, None, bruit(N, L, e*.6, 3), .16, .5/e*.05); relief(N, L, b, bruit(N, L, e*6, 4, 0, (1, .06, 1)), .10, .05/e*.1, k)
    return m
# sol : pierre sombre mouillée, avec du détail du millimètre à la dizaine de mètres
ms, N, L, b = mat('sol', (.05, .045, .05), .3); f1 = bruit(N, L, .22, 9, .4); f2 = bruit(N, L, 7, 8, .3); f3 = bruit(N, L, 260, 6)
mo = ma(N, L, 'ADD', ma(N, L, 'MULTIPLY', f1, .6), ma(N, L, 'MULTIPLY', f2, .4)); L.new(rampe(N, L, ma(N, L, 'ADD', ma(N, L, 'MULTIPLY', mo, .6), ma(N, L, 'MULTIPLY', f3, .4)), [(.34, (.014, .013, .017)), (.55, (.045, .039, .042)), (.68, (.10, .085, .08))]), b.inputs['Base Color'])
L.new(rampe(N, L, mo, [(.44, .025), (.57, .36)]), b.inputs['Roughness']); relief(N, L, b, f3, .30, .0007, relief(N, L, None, f2, .16, .012)); brume(ms, HOR, .0030)
obj('sol', bme(lambda q: bmesh.ops.create_grid(q, x_segments=1, y_segments=1, size=900)), ms)
def boite_uv(cote):
    me = bme(lambda q: bmesh.ops.create_cube(q, size=cote)); uv = me.uv_layers.new(name='uv')
    for p in me.polygons:
        for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; n = p.normal; uv.data[li].uv = ((v.y if abs(n.x) > .5 else v.x) + cote/2, (v.z if abs(n.z) < .5 else v.y) + cote/2)
    return me

# ================= LES QUATRE TAS D'OR =================
c = .0111; mpa = matiere_or('or_part', petit=True); RP = Euler((0, 0, math.radians(27))); o = obj('part', boite_uv(c), mpa, (0, 0, c/2), RP, doux=False); biseau(o, .0007, 4)          # 27 g
RL = Euler((0, 0, math.radians(-24))); LO = Vector((.315, .20, 0)); ml = matiere_or('or_lingot')                                                               # 12,5 kg : 25 x 7 x 3,6 cm
def tronc(q):
    a, b_, h = (.127, .040), (.119, .0335), .0365; V = [q.verts.new((sx*r[0], sy*r[1], z_)) for z_, r in ((0, a), (h, b_)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): q.faces.new([V[i] for i in f])
o = obj('lingot', bme(tronc), ml, LO, RL, doux=False); biseau(o, .004, 4)
def grave(s, ma_, pos, rot, h, ep):
    cu = bpy.data.curves.new('g', 'FONT'); cu.body = s; cu.size = h; cu.extrude = ep; cu.bevel_depth = ep*.4; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(ma_); g = bpy.data.objects.new('g', cu); C.objects.link(g); g.location = pos; g.rotation_euler = rot
grave('OR 999,9', ml, LO + RL.to_matrix() @ Vector((0, .012, .0366)), RL, .024, .0005); grave('12,5 kg', ml, LO + RL.to_matrix() @ Vector((0, -.015, .0366)), RL, .020, .0005)
for s_, z_, h_ in (('27', .62, .0062), ('GRAMMES', .25, .00165)): grave(s_, mpa, RP.to_matrix() @ Vector((0, -c/2, 0)) + Vector((0, 0, c*z_)), (RP.to_matrix() @ Euler((math.pi/2, 0, 0)).to_matrix()).to_euler(), h_, .00012)
def tas(nom, cote, centre, rot, m, graine):
    """les deux faces tournées vers nous, faites de vrais lingots (25 x 7 x 3,65 cm) rangés par blocs de 4 x 10, plus un noyau plein"""
    rg = np.random.default_rng(graine); hau = .0365; nb = int(round(cote/2.27)); pas = cote/nb; nq = int(round(pas/.25)); jeu = .035; lon = (pas-jeu)/nq; nr = int(round(cote/1.03)); ph = cote/nr; nk = int((ph-.010)/hau); hk = (ph-.012)/nk; VV = []
    for fa in (0, 1):                                                   # rangées décalées d'un demi-lingot, comme un mur bien monté
        I_, J, K_, Q = [x.ravel() for x in np.meshgrid(np.arange(nb), np.arange(nr), np.arange(nk), np.arange(nq+1), indexing='ij')]; imp = K_ % 2; ok = (imp == 1) | (Q < nq); I_, J, K_, Q, imp = [x[ok] for x in (I_, J, K_, Q, imp)]; n = len(I_)
        g_ = np.where(imp == 1, np.clip(Q*lon - lon/2, 0, None), Q*lon); d_ = np.where(imp == 1, np.clip(Q*lon + lon/2, None, nq*lon), (Q+1)*lon); L2 = (d_-g_)/2; u = -cote/2 + I_*pas + jeu/2 + (g_+d_)/2; z_ = J*ph + .004 + K_*hk
        av = rg.uniform(-1, 1, (nb, nr))[I_, J]*.006 + rg.uniform(-.0030, .0030, n); an = rg.normal(0, .007, n) + rg.normal(0, .004, (nb, nr))[I_, J]; ti = rg.normal(0, .016, n) + rg.normal(0, .012, (nb, nr))[I_, J]
        V = np.zeros((n, 8, 3))
        for k_, (sx, dy, zz) in enumerate(((-1, 0, 0), (1, 0, 0), (1, .075, 0), (-1, .075, 0), (-1, .0050, 1), (1, .0050, 1), (1, .07, 1), (-1, .07, 1))):
            x = sx*(L2 - .0010 - .003*zz); y = -cote/2 + av + dy + an*x + ti*zz*hau; V[:, k_] = np.stack([u + x, y, z_ + zz*hk*.985], 1)
        if fa: V = np.stack([V[..., 1], -V[..., 0], V[..., 2]], -1)          # 2e face : quart de tour
        VV.append(V)
    V = np.concatenate(VV); n = len(V); F = (np.arange(n)[:, None, None]*8 + np.array([[0, 1, 5, 4], [4, 5, 6, 7], [1, 2, 6, 5], [3, 0, 4, 7]])[None]).reshape(-1, 4)
    me = bpy.data.meshes.new(nom); me.vertices.add(n*8); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.update(calc_edges=True); me.validate(); me.shade_flat()
    obj(nom, me, m, centre, rot, doux=False); q = cote - .16; obj(nom+'_n', boite_uv(1), mnoy, Vector(centre) + Vector((0, 0, q/2 + .02)), rot, (q, q, q+.10), doux=False); print(nom, n, 'lingots', flush=True)
mnoy = matiere_or('or_noyau')
mta = matiere_or('or_tas', tas=True); tas('france', 5.01, (-10.8, 3.2, 0), (0, 0, math.radians(20)), mta, 1); tas('monde', 22.6, (5.0, 21.5, 0), (0, 0, math.radians(37)), mta, 2)

# dé de 16 mm, à côté de la part
md, *_ = mat('de', (.86, .84, .80), .22, sss=.15, coat=.6, rayon=(.002, .0015, .001)); mn2, *_ = mat('point', (.015, .013, .015), .3)
RD = Euler((0, 0, math.radians(-17))); PD = Vector((.0350, .0030, .008)); o = obj('de', bme(lambda q: bmesh.ops.create_cube(q, size=.016)), md, PD, RD, doux=False); biseau(o, .0019, 5)
def points(n, ax, u, v):
    q = .0043; pos = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)]}[n]
    for a, b_ in pos:
        p = Vector(ax)*.00796 + Vector(u)*a*q + Vector(v)*b_*q; sc = [.00150 if not abs(x) else .00022 for x in ax]; o = obj('pt', bille(mn2, 20), None, PD + RD.to_matrix() @ p, RD, sc)
points(5, (0, 0, 1), (1, 0, 0), (0, 1, 0)); points(3, (0, -1, 0), (1, 0, 0), (0, 0, 1)); points(1, (-1, 0, 0), (0, 1, 0), (0, 0, 1)); points(2, (1, 0, 0), (0, 1, 0), (0, 0, 1))

# ================= UN HUMAIN DE 1,75 m, de dos, qui lève la tête =================
H = Vector((1.55, 1.75, 0)); RH = Matrix.Rotation(math.radians(8), 3, 'Z')
def corps(nom, caps, ma_, vox=.009, liss=6):
    def f(q):
        for p0, p1, r0, r1 in caps:
            p0, p1 = Vector(p0), Vector(p1); d = p1-p0; n = max(int(d.length/.012), 1)
            for i in range(n+1): u = i/n; r = r0+(r1-r0)*u; bmesh.ops.create_icosphere(q, subdivisions=2, radius=1, matrix=Matrix.Translation(p0.lerp(p1, u)) @ Matrix.Diagonal((*((r,)*3 if not isinstance(r, Vector) else r), 1)))
    o = obj(nom, bme(f), ma_, H, RH.to_euler()); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True; s_ = o.modifiers.new('s', 'SMOOTH'); s_.iterations = liss; s_.factor = .5; return o
def tissu(nom, col, e=90, rug=.85): m, N, L, b = mat(nom, col, rug); relief(N, L, b, bruit(N, L, 9, 5, .8), .55, .03, relief(N, L, None, bruit(N, L, e*4, 3), .25, .001)); return m
V3 = Vector; mj = tissu('jean', (.020, .032, .070)); mv = tissu('veste', (.42, .030, .022)); mpe, *_ = mat('peau', (.52, .30, .20), .5, sss=.2, rayon=(.01, .004, .002)); mch = tissu('cheveux', (.018, .012, .010), 200, .6); mba, *_ = mat('basket', (.80, .78, .74), .5); mse, *_ = mat('semelle', (.55, .53, .50), .7)
corps('jean', [c_ for s in (-1, 1) for c_ in (((s*.115, 0, .085), (s*.100, .012, .49), .062, .066), ((s*.100, .012, .49), (s*.085, 0, .90), .068, .092))] + [((-.06, 0, .92), (.06, 0, .92), V3((.115, .105, .10)), V3((.115, .105, .10)))], mj)
corps('veste', [((0, 0, .955), (0, .005, 1.15), V3((.186, .142, .10)), V3((.174, .124, .09))), ((0, .005, 1.15), (0, -.005, 1.38), V3((.172, .120, .09)), V3((.195, .118, .075))), ((-.15, -.005, 1.405), (.15, -.005, 1.405), .062, .062), ((0, -.012, 1.44), (0, -.012, 1.475), .075, .062)] + [c_ for s in (-1, 1) for c_ in (((s*.195, -.005, 1.395), (s*.250, -.02, 1.12), .060, .050), ((s*.250, -.02, 1.12), (s*.245, .045, .885), .050, .040))], mv)
corps('peau', [((0, 0, 1.44), (0, -.012, 1.56), .052, .050), ((0, .000, 1.625), (0, .012, 1.645), V3((.074, .088, .098)), V3((.072, .085, .095)))] + [((s*.245, .052, .862), (s*.240, .070, .800), V3((.024, .036, .036)), V3((.018, .030, .032))) for s in (-1, 1)] + [((s*.078, -.004, 1.625), (s*.079, -.008, 1.645), V3((.010, .016, .022)), V3((.010, .018, .022))) for s in (-1, 1)], mpe, .006, 3)
corps('cheveux', [((0, -.026, 1.625), (0, -.012, 1.672), V3((.080, .078, .075)), V3((.083, .092, .078)))], mch, .006, 2)
corps('baskets', [((s*.118, -.055, .052), (s*.128, .120, .042), V3((.040, .045, .045)), V3((.044, .050, .034))) for s in (-1, 1)] + [((s*.116, -.045, .075), (s*.116, -.03, .10), .044, .042) for s in (-1, 1)], mba, .006, 3)
corps('semelles', [((s*.118, -.060, .014), (s*.129, .128, .014), V3((.045, .050, .014)), V3((.049, .054, .014))) for s in (-1, 1)], mse, .005, 1)

# ================= AIR : poussière d'or, dense près du sol, à toutes les échelles =================
mpo, *_ = mat('poud', (1, .7, .3), .4, emi=(1, .62, .22), ef=1.6)
for e, n in ((.05, 170), (.5, 260), (4, 420)):
    PP = []; RR = []
    while len(PP) < n:
        p = Vector((random.uniform(-1, 1)*e*1.6, random.uniform(-.1, 1.6)*e, random.random()**1.4*e*1.7 + .004)); PP.append(p); RR.append(e*random.uniform(.0005, .0014)*(.5 if e > 1 else 1))
    o = poussiere('pp', PP, RR, mpo); o.visible_shadow = False; o['e'] = e
POUD = [o for o in C.objects if 'e' in o.keys()]

# ================= IMMEUBLE DE SEPT ÉTAGES (22,6 m), à droite du grand cube =================
RI_ = Euler((0, 0, math.radians(-22))); PI_ = Vector((26.8, 13.0, 0)); LI, PRI = 15., 11.
def boites(nom, liste, m):
    V = []; F = []
    for (cx, cy, cz), (sx, sy, sz) in liste:
        k = len(V); V += [(cx+a*sx/2, cy+b_*sy/2, cz+c_*sz/2) for c_ in (-1, 1) for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F += [tuple(k+i for i in f) for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    return obj(nom, maille(nom, V, F), m, PI_, RI_, doux=False)
mpi, N, L, b = mat('pierre', (.50, .42, .33), .85); L.new(rampe(N, L, bruit(N, L, .5, 7), [(.3, (.36, .30, .235)), (.7, (.56, .48, .385))]), b.inputs['Base Color']); relief(N, L, b, bruit(N, L, 6, 5), .3, .03)
mvi, *_ = mat('vitre', (.02, .03, .05), .08, coat=1); mal, *_ = mat('allume', (.9, .6, .3), .5, emi=(1, .55, .20), ef=1.25); mfe, *_ = mat('fer', (.03, .03, .035), .5); mvo, *_ = mat('volet', (.62, .60, .56), .7)
mur_ = [((0, 0, 11.2), (LI, PRI, 22.4))]; vit = []; alu = []; fer = []; vol = []; y0 = -PRI/2; niv = [0] + [3.35 + 2.75*k for k in range(7)]
for k, z_ in enumerate(niv):
    if k: mur_.append(((0, y0-.05, z_), (LI+.12, .22, .16)))
    for i in range(7):
        x = (i-3)*2.05; hf = 2.5 if k == 0 else 1.95; lf = 1.45 if k == 0 else 1.05; zc_ = z_ + (hf/2 + (.05 if k == 0 else .25)); (alu if random.random() < .42 else vit).append(((x, y0-.012, zc_), (lf, .04, hf)))
        for sx in (-1, 1): mur_.append(((x+sx*(lf/2+.07), y0-.07, zc_), (.14, .16, hf+.2)))
        mur_.append(((x, y0-.09, zc_+hf/2+.09), (lf+.42, .22, .18)))
        fer += [((x, y0-.045, zc_), (.05, .05, hf)), ((x, y0-.045, zc_+hf*.18), (lf, .05, .05))]
        if k and k not in (2, 5): fer += [((x, y0-.17, z_+.30+.5*h_), (lf+.1, .03, .03)) for h_ in (0, 1)] + [((x+j*.13, y0-.17, z_+.55), (.018, .02, .5)) for j in range(-4, 5)]
    if k in (2, 5): mur_.append(((0, y0-.45, z_), (LI, .9, .16))); fer += [((0, y0-.86, z_+1.0), (LI, .04, .05)), ((0, y0-.86, z_+.2), (LI, .03, .03))] + [((-LI/2+.12*j, y0-.86, z_+.6), (.02, .02, .8)) for j in range(1, int(LI/.12))]
mur_ += [((0, y0-.18, 22.45), (LI+.5, .8, .30)), ((-3.5, 1, 23.0), (1.6, .7, 1.0)), ((4.2, 1, 23.0), (1.6, .7, 1.0))]
IMM = [boites('imm', mur_, mpi), boites('vit', vit, mvi), boites('alu', alu, mal), boites('fer', fer, mfe)]

# ================= OISEAUX autour du sommet : la vie, et l'échelle =================
mo_, *_ = mat('oiseau', (.05, .04, .04), .8); OIS = []
for k in range(10):
    me = maille('ois', [(0, .30, 0), (0, -.30, 0), (-.75, -.05, .1), (.75, -.05, .1), (0, .02, .05)], [(0, 4, 2), (4, 1, 2), (0, 3, 4), (4, 3, 1)]); me.materials.append(mo_); o = obj('ois', me, None, doux=False); OIS.append((o, random.uniform(8, 17), random.uniform(17, 27), random.random()*6.28, random.uniform(.16, .26), random.uniform(7, 10), random.uniform(.34, .48)))
def vole(t):
    for o, r, h, a0, w_, bat, e in OIS:
        a = a0 + w_*t; o.location = (6 + r*math.cos(a), 21 + .8*r*math.sin(a), h + math.sin(t*.7+a0)); o.rotation_euler = (0, .25, a); o.scale = (e,)*3; z = .1 + .35*math.sin(t*bat+a0); me = o.data; me.vertices[2].co.z = z; me.vertices[3].co.z = z; me.update()

# ================= LUMIÈRE =================
so = lampe('SUN', (0, 0, 0), None, 4.2, (1, .80, .50)); so.data.angle = math.radians(1.2); so.rotation_euler = Vector((.38, .84, -.34)).to_track_quat('-Z', 'Y').to_euler()
co = lampe('SUN', (0, 0, 0), None, .8, (.45, .60, 1)); co.data.angle = math.radians(12); co.rotation_euler = Vector((-.75, .15, -.5)).to_track_quat('-Z', 'Y').to_euler()
fo = lampe('AREA', (-34, -42, 26), (0, 6, 9), 5000, (1, .74, .46), 46); fo.visible_glossy = True; fo.visible_camera = False

# ================= CAMÉRA : tout est exprimé en « distances », donc le même cadrage marche de 5 cm à 20 m =================
cam = bpy.data.cameras.new('cam'); CAM = bpy.data.objects.new('cam', cam); C.objects.link(CAM); S.camera = CAM; cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 24; cam.clip_start = .002; cam.clip_end = 3000; cam.dof.use_dof = True
D0 = .060; PLG = P[8] + 1.35                                           # début de la replongée
#      t             distance  azimut (caméra vue de l'objet)  hauteur°  cible (en distances)   focale
CLE = [(0,            .046,    -96, 17, (.02, 0, .10), 27),
       (P[1]+.75,     .049,    -93, 17, (.03, 0, .11), 27),
       (P[1]+1.9,     .076,    -88, 18, (.22, 0, .15), 26),
       (P[2]+.55,     .084,    -86, 18, (.22, 0, .15), 25),
       (P[3]+.30,     .47,     -88, 33, (.56, .20, .055), 21.5),
       (P[4]-.60,     .60,     -89, 28, (.47, .16, .085), 21.5),
       (P[4]+1.05,    11.0,    -92, 6,  (-.42, 0, .16), 20),
       (P[5]-.25,     12.2,    -93, 5.5, (-.40, 0, .18), 20),
       (P[5]+1.35,    12.4,    -98, 4.0, (.10, 0, .105), 47),
       (P[6]-.25,     12.4,    -99, 3.6, (.10, 0, .125), 46),
       (P[6]+1.10,    17.2,    -102, 3.2, (-.11, 0, .33), 20.6),
       (P[7]-.1,      17.8,    -103, 3.1, (-.11, 0, .33), 20.4),
       (P[7]+1.6,     24.0,    -103, 3.3, (.10, 0, .27), 19.6),
       (PLG,          28.5,    -112, 2.6, (.17, 0, .25), 19.6),
       (P[9]+.50,     .056,    -97, 17, (.02, 0, .10), 26.5),
       (FIN,          .046,    -96, 17, (.02, 0, .10), 27)]
q_ = lambda k, fn=lambda x: x: courbe([(c_[0], fn(c_[k])) for c_ in CLE])
cd, ca, ce, ck, cf = q_(1, math.log), q_(2), q_(3), q_(4, Vector), q_(5)
def pose(f):
    t = f/FPS; d = math.exp(cd(t)); a, e = math.radians(ca(t)), math.radians(ce(t)); b_ = lambda k: mn.noise(Vector((t*.45, k*7.3, .5)))*lisse(0, 1.5, t)*(1-lisse(FIN-1.2, FIN, t))
    K = Vector(ck(t))*d; p = Vector((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e)))*d + Vector((b_(1), b_(2), .5*b_(3)))*d*.018; av = K - p; mp_ = d
    return p, av, d
N_ = A.images or int(round(FIN*FPS)); ORD = [int(x) for x in A.only.split(',')] if A.only else [f for i, f in enumerate(range(A.de, min(A.a, N_))) if i % A.parts == A.part] if A.de or A.a < N_ else [f for f in range(N_) if (f*A.parts)//N_ == A.part]
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
for f in sorted({g+d for g in ORD for d in (-1, 0, 1)}):
    p, av, d = pose(max(f, 0)); CAM.location = p; orienter(CAM, av, Vector((0, 0, 1))); CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_quaternion', frame=f)
R = S.render; R.engine = 'CYCLES'; R.resolution_x = 1080; R.resolution_y = 1920; R.resolution_percentage = A.scale; Y = S.cycles; Y.samples = A.spp; Y.use_denoising = True; Y.denoiser = 'OPENIMAGEDENOISE'; Y.max_bounces = 5; Y.diffuse_bounces = 2; Y.glossy_bounces = 4; Y.sample_clamp_indirect = 4; Y.caustics_reflective = False; Y.caustics_refractive = False
R.use_persistent_data = True; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 96; os.makedirs(A.out, exist_ok=True)
import time
for f in ORD:
    t0 = time.time(); t = f/FPS; S.frame_set(f); p, av, d = pose(f); cam.lens = cf(t); mise = d*(1.0 if d < 2 else 1.1); cam.dof.focus_distance = mise
    cam.dof.aperture_fstop = max(cam.lens/1000/(.034*mise) if d < 1.2 else cam.lens/1000/(.006), .02)
    vole(t)
    for nf in ('france', 'france_n'): bpy.data.objects[nf].visible_glossy = d > (3.2 if t < PLG else 14)      # de près, son reflet dans le grand mur faisait une tache orange
    for o in POUD: e = o['e']; o.hide_render = not (.25*e < d < 9*e); o.location = (.05*e*math.sin(t*.22+e), .03*e*math.sin(t*.3), .03*e*math.sin(t*.35+e))
    R.use_motion_blur = 0 < f < N_-1; R.motion_blur_shutter = .35
    R.filepath = f'{os.path.abspath(A.out)}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print('IMG', f, round(time.time()-t0, 1), 's', flush=True)
