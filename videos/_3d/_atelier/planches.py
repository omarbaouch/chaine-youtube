"""Images d'ambiance de la nouvelle direction artistique. python planches.py nom sortie.png [largeur] [spp]"""
import bpy, bmesh, math, random, sys
import numpy as np
from mathutils import Vector, noise as mn
NOM, OUT = sys.argv[1:3]; LG = int(sys.argv[3]) if len(sys.argv) > 3 else 360; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 32
random.seed(7); np.random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
def mat(nom, col=(.5,.5,.5), rug=.5, metal=0, sss=0, emi=None, ef=0, coat=0, trans=0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Transmission Weight'].default_value = trans
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.4,.08,.04)
    if emi: b.inputs['Emission Color'].default_value = (*emi, 1); b.inputs['Emission Strength'].default_value = ef
    return m, m.node_tree.nodes, m.node_tree.links, b
def bruit(N, L, ech, det=8, dist=0, sc=(1,1,1), co='Object'):
    t = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; L.new(t.outputs[co], mp.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = ech; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dist; L.new(mp.outputs[0], n.inputs['Vector']); return n.outputs[0]
def rampe(N, L, f, st):
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(st): e.new(.5)
    for x, (p, c) in zip(e, st): x.position = p; x.color = (*c, 1)
    L.new(f, r.inputs[0]); return r.outputs[0]
def relief(N, L, b, h, force, d):
    k = N.new('ShaderNodeBump'); k.inputs['Strength'].default_value = force; k.inputs['Distance'].default_value = d; L.new(h, k.inputs['Height']); L.new(k.outputs[0], b.inputs['Normal'])
def obj(nom, me, m=None, loc=(0,0,0), rot=(0,0,0), sc=(1,1,1), doux=True):
    if doux: me.shade_smooth()
    if m and not me.materials: me.materials.append(m)
    o = bpy.data.objects.new(nom, me); C.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o
def bme(f):
    bm = bmesh.new(); f(bm); me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); return me
def tour(profil, n=96):
    V = []; F = []; k = len(profil)
    for i in range(n):
        a = math.tau*i/n
        for r, z in profil: V.append((r*math.cos(a), r*math.sin(a), z))
    for i in range(n):
        for j in range(k-1): F.append((i*k+j, ((i+1)%n)*k+j, ((i+1)%n)*k+j+1, i*k+j+1))
    me = bpy.data.meshes.new('t'); me.from_pydata(V, [], F); me.update(); return me
def biseau(o, w, s=3):
    b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = s; b.limit_method = 'ANGLE'
def lampe(ty, loc, cible, en, coul=(1,1,1), taille=1, ang=60, blend=.6):
    l = bpy.data.lights.new('l', ty); l.energy = en; l.color = coul
    if ty == 'AREA': l.size = taille
    else: l.shadow_soft_size = taille
    if ty == 'SPOT': l.spot_size = math.radians(ang); l.spot_blend = blend
    o = bpy.data.objects.new('l', l); C.objects.link(o); o.location = loc; o.rotation_euler = (Vector(cible)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc, cible, foc=35, f=None, dist=None, roul=0):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); C.objects.link(o); o.location = loc
    q = (Vector(cible)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler = q.to_euler(); o.rotation_euler.rotate_axis('Z', math.radians(roul))
    c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 24; c.lens = foc; c.clip_start = .005; c.clip_end = 2000; S.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = dist or (Vector(cible)-Vector(loc)).length
def monde(col, f=1, vol=None, aniso=.3):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    b = N.get('Background') or N.new('ShaderNodeBackground'); b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = f
def brume(loc, dim, dens, coul=(1,1,1), aniso=.4, emi=None):
    m = bpy.data.materials.new('v'); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); L = m.node_tree.links
    v = N.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = dens; v.inputs['Color'].default_value = (*coul, 1); v.inputs['Anisotropy'].default_value = aniso
    o = N.new('ShaderNodeOutputMaterial'); L.new(v.outputs[0], o.inputs['Volume']); obj('brume', bme(lambda b: bmesh.ops.create_cube(b, size=1)), m, loc, sc=dim, doux=False)

def sang():
    monde((.10,.004,.003), 1.0)
    R = 1.0; axe = lambda y: Vector((.55*math.sin(y*.16+.2), y, .5*math.sin(y*.13)))
    m, N, L, b = mat('paroi', (.55,.03,.02), .32, sss=.5, coat=.5); f = bruit(N, L, 2.2, 7, .8, (1,.35,1)); L.new(rampe(N, L, f, [(.3,(.09,.003,.004)),(.55,(.40,.018,.014)),(.78,(.66,.10,.06))]), b.inputs['Base Color']); relief(N, L, b, f, .7, .10)
    nu, nv = 260, 128; V = []; F = []
    for i in range(nu):
        y = -3 + i*.13; c = axe(y)
        for j in range(nv):
            a = math.tau*j/nv; r = 1.45 + .10*math.sin(5*a + 1.2*math.sin(y*.7)) + .10*mn.noise(Vector((math.cos(a)*1.6, y*.8, math.sin(a)*1.6))) + .05*math.sin(y*3.1); V.append(c + Vector((r*math.cos(a), 0, r*math.sin(a))))
    for i in range(nu-1):
        for j in range(nv): F.append((i*nv+j, i*nv+(j+1)%nv, (i+1)*nv+(j+1)%nv, (i+1)*nv+j))
    me = bpy.data.meshes.new('p'); me.from_pydata(V, [], F); me.update(); obj('paroi', me, m)
    m, N, L, b = mat('gr', (.62,.018,.012), .30, sss=.35, coat=.35); f = bruit(N, L, 7, 4); relief(N, L, b, f, .15, .02)
    p = []; 
    for i in range(41):
        x = i/40; r = x*1.0; z = .5*math.sqrt(max(1-r*r, 0))*(.21+2.0*r*r-1.12*r**4)*1.0; p.append((max(r,1e-4), z))
    prof = p + [(r, -z) for r, z in p[::-1]]; g = tour(prof, 64); g.materials.append(m); k = 0; pos = []
    while k < 420:
        y = random.uniform(1.0, 27); a = random.random()*math.tau; r = 1.18*math.sqrt(random.random()); q = axe(y) + Vector((r*math.cos(a), 0, r*math.sin(a))); t = random.uniform(.17,.21)
        if y < 5.6 and (q-(axe(5.0)+Vector((.12,0,-.12)))*(y/5.0)).length < .62*y/5+.12: continue
        if any((q-u).length < .30 for u in pos): continue
        pos.append(q); k += 1; obj('g', g, m, q, (random.random()*6, random.random()*6, random.random()*6), (t,t,t))
    # un globule blanc, en héros
    m, N, L, b = mat('gb', (.86,.80,.70), .38, sss=.6, coat=.3); f = bruit(N, L, 3.2, 5, .3); relief(N, L, b, f, .5, .06)
    def gb(bm):
        bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1)
        for v in bm.verts:
            n = v.co.normalized(); v.co *= 1 + .10*mn.noise(n*2.3) + .11*max(0, mn.noise(n*7+Vector((3,1,2))))*1.6 + .05*mn.noise(n*15)
    c = axe(5.0); obj('gb', bme(gb), m, c + Vector((.12,0,-.12)), sc=(.56,)*3)
    lampe('AREA', axe(25)+Vector((0,0,.2)), axe(8), 1500, (1,.42,.25), 1.6); lampe('SPOT', (-.25,.3,.35), axe(5)+Vector((.12,0,-.12)), 420, (1,.93,.88), .12, 16, 1); lampe('AREA', (-.5,.2,1.0), axe(5), 42, (1,.86,.78), .6); lampe('AREA', (.9,1.5,-.9), axe(5), 25, (1,.25,.3), .5)
    lampe('POINT', axe(9)+Vector((-.2,0,.8)), axe(5), 190, (1,.55,.38), .25)
    camera((.0,0,.0), axe(5.2)+Vector((0,0,-.02)), 17, 2.0, 4.6)

def oeil():
    monde((.0006,.0025,.005), 1)
    # œil : sclère + iris + pupille + cornée
    m, N, L, b = mat('iris', (.5,.3,.1), .35, coat=1); t = N.new('ShaderNodeTexCoord'); g = N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Object'], g.inputs[0])
    def ma(op, a, c=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, x in enumerate((a, c)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: L.new(x, n.inputs[i])
        return n.outputs[0]
    ray = ma('SQRT', ma('ADD', ma('MULTIPLY', g.outputs[0], g.outputs[0]), ma('MULTIPLY', g.outputs[2], g.outputs[2]))); ang = ma('ARCTAN2', g.outputs[2], g.outputs[0])
    cv = N.new('ShaderNodeCombineXYZ'); L.new(ma('MULTIPLY', ma('SINE', ang), 9), cv.inputs[0]); L.new(ma('MULTIPLY', ma('COSINE', ang), 9), cv.inputs[1]); L.new(ma('MULTIPLY', ray, 1.6), cv.inputs[2])
    fi = N.new('ShaderNodeTexNoise'); fi.inputs['Scale'].default_value = 3.0; fi.inputs['Detail'].default_value = 9; fi.inputs['Distortion'].default_value = .5; L.new(cv.outputs[0], fi.inputs['Vector'])
    x = ma('ADD', ray, ma('MULTIPLY', ma('SUBTRACT', fi.outputs[0], .5), .16)); col = rampe(N, L, x, [(.0,(0,0,0)),(.375,(0,0,0)),(.40,(.95,.55,.12)),(.52,(.70,.22,.03)),(.66,(.36,.07,.02)),(.74,(.05,.012,.01)),(.80,(.30,.24,.22)),(1,(.24,.13,.12))]); L.new(col, b.inputs['Base Color'])
    h = ma('MULTIPLY', fi.outputs[0], 1.); relief(N, L, b, h, .8, .06)
    def sp(bm):
        bmesh.ops.create_uvsphere(bm, u_segments=192, v_segments=128, radius=1)
    obj('oeil', bme(sp), m)
    m, N, L, b = mat('cornee', (1,1,1), .0, trans=1); b.inputs['IOR'].default_value = 1.33; obj('cornee', bme(sp), m, sc=(1.03,)*3)
    # peau de calmar : anneau de paupière + masse du corps
    m, N, L, b = mat('peau', (.35,.05,.04), .42, sss=.25, coat=.22); f = bruit(N, L, 2.6, 9, .5); f2 = bruit(N, L, 26, 4, .2)
    L.new(rampe(N, L, f, [(.3,(.10,.008,.010)),(.5,(.42,.05,.04)),(.68,(.68,.22,.17)),(.8,(.80,.50,.42))]), b.inputs['Base Color']); a = N.new('ShaderNodeMath'); a.operation = 'ADD'; L.new(f, a.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = .22; L.new(f2, mu.inputs[0]); L.new(mu.outputs[0], a.inputs[1]); relief(N, L, b, a.outputs[0], .8, .16)
    n = 420; X = np.linspace(-1, 1, n); X = np.sign(X)*abs(X)**1.35*9; V = []
    for x in X:
        for z in X:
            r = math.hypot(x, z*1.12); y = .10 + .045*r*r*.35 if r > 1 else 0
            bord = -.42*math.exp(-((r-1.10)/.17)**2) - .20*math.exp(-((r-1.62)/.22)**2) - .10*math.exp(-((r-2.2)/.25)**2)
            yy = y + bord + .22*mn.noise(Vector((x*.7, 1, z*.7))) + .07*mn.noise(Vector((x*2.4, 4, z*2.4)))
            if r < .97: yy = 1.2 + (0.97-r)*2
            V.append((x, yy - .28, z))
    F = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(n-1) for j in range(n-1)]; me = bpy.data.meshes.new('peau'); me.from_pydata(V, [], F); me.update(); obj('peau', me, m)
    # plongeur minuscule en contre-jour, pour l'échelle : 1 m 80 contre un œil de 27 cm => non. On montre donc une main de lumière : la lampe.
    for k in range(900):
        p = Vector((random.uniform(-3,3), random.uniform(-7.5,-1.2), random.uniform(-5,5))); obj('n', NEI, None, p, sc=(random.uniform(.004,.013),)*3)
    lampe('SPOT', (-1.7,-7.2,2.6), (0,0,0), 2300, (.86,.96,1), .12, 34, 1); lampe('AREA', (5,-6,-5), (0,0,0), 130, (.10,.38,.9), 6); lampe('AREA', (-3,-7,6), (0,0,1), 90, (.35,.6,.8), 5)
    camera((.9,-5.6,-.55), (0.08,0,.12), 27, 2.8, 4.7)

def kola():
    monde((.012,.022,.045), .55)
    # sol enneigé
    m, N, L, b = mat('neige', (.80,.86,.95), .65, sss=.1); f = bruit(N, L, 45, 5); relief(N, L, b, f, .5, .012)
    n = 420; X = np.linspace(-1,1,n); X = np.sign(X)*abs(X)**2.0*14; V = []
    for x in X:
        for y in X:
            r = math.hypot(x, y); z = .055*mn.noise(Vector((x*1.6,y*1.6,2))) + .02*mn.noise(Vector((x*6,y*6,2))) + .35*mn.noise(Vector((x*.25,y*.25,7)))*min(r/3,1)
            z += .045*math.exp(-((r-.42)/.12)**2) - (.09 if r < .30 else 0); V.append((x,y,z))
    F = [(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; me = bpy.data.meshes.new('s'); me.from_pydata(V,[],F); me.update(); obj('sol', me, m)
    m, N, L, b = mat('rouille', (.3,.1,.04), .75, metal=.55); f = bruit(N, L, 9, 10, .6); f3 = bruit(N, L, 60, 4)
    L.new(rampe(N, L, f, [(.32,(.055,.025,.016)),(.48,(.30,.085,.028)),(.62,(.52,.19,.06)),(.76,(.10,.075,.065))]), b.inputs['Base Color']); L.new(rampe(N, L, f, [(.4,(.85,)*3),(.7,(.45,)*3)]), b.inputs['Roughness']); relief(N, L, b, f3, .5, .006)
    # couvercle boulonné : 23 cm de trou -> bride de 42 cm
    c = obj('col', tour([(.0001,.12),(.150,.12),(.158,.128),(.205,.128),(.212,.120),(.212,.085),(.206,.078),(.150,.078),(.145,.07),(.145,-.3)], 160), m); biseau(c, .003)
    for k in range(12):
        a = math.tau*k/12; p = (.182*math.cos(a), .182*math.sin(a), .128)
        o = obj('ec', bme(lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=.0165, radius2=.0165, depth=.02)), m, (p[0],p[1],.138), (0,0,a+random.random()), doux=False); biseau(o, .002)
        o = obj('vi', bme(lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.0085, radius2=.008, depth=.03)), m, (p[0],p[1],.155)); biseau(o,.002)
    # neige posée sur le couvercle
    m2 = bpy.data.materials['neige']
    for k in range(260):
        a = random.random()*math.tau; r = random.uniform(.02,.2); s = random.uniform(.002,.007); obj('fl', NEI, m2, (r*math.cos(a), r*math.sin(a), .122 if r<.15 else .13), sc=(s,s,s*.6))
    # assiette de 23 cm posée contre
    mp, N, L, b = mat('assiette', (.92,.92,.90), .10, coat=1); pr = [(.0001,.006),(.062,.006),(.072,.009),(.082,.016),(.112,.0235),(.115,.0245),(.1152,.0235),(.112,.0215),(.082,.012),(.070,.004),(.060,.0),(.0001,.002)]
    a_ = obj('ass', tour(pr,180), mp, (.265,-.20,.10), (math.radians(62),0,math.radians(24)))
    ml, N, L, b = mat('lis', (.02,.09,.35), .15, coat=1); obj('lis', tour([(.098,.0212),(.1015,.0222),(.105,.0226),(.1015,.0227),(.098,.0217)],180), ml, a_.location, a_.rotation_euler)
    # ruines au loin : pylône et baraques
    mr, *_ = mat('ruine', (.05,.045,.045), .9)
    def poutre(p, q, w=.05):
        p, q = Vector(p), Vector(q); d = q-p; obj('pt', bme(lambda bm: bmesh.ops.create_cube(bm, size=1)), mr, (p+q)/2, d.to_track_quat('Z','Y').to_euler(), (w,w,d.length), doux=False)
    B = Vector((-1.7,9,0)); Ht = 7.2
    for i in range(9):
        z0, z1 = i*.8, (i+1)*.8; w0, w1 = 1.0-.085*i, 1.0-.085*(i+1); c0 = [B+Vector((sx*w0,sy*w0,z0)) for sx,sy in ((1,1),(1,-1),(-1,-1),(-1,1))]; c1 = [B+Vector((sx*w1,sy*w1,z1)) for sx,sy in ((1,1),(1,-1),(-1,-1),(-1,1))]
        for k in range(4): poutre(c0[k],c1[k],.07); poutre(c0[k],c1[(k+1)%4],.035); poutre(c1[k],c1[(k+1)%4],.04)
    for x,y,w,d,h in ((2.6,9.5,2.4,1.4,1.5),(4.8,11,1.8,1.6,2.3),(-5,12,3,1.5,1.4)): obj('bq', bme(lambda bm: bmesh.ops.create_cube(bm,size=1)), mr, (x,y,h/2-.1), (0,0,random.uniform(-.2,.2)), (w,d,h), doux=False)
    for k in range(700): 
        p = (random.uniform(-2.5,2.5), random.uniform(-.7,7), random.uniform(.05,3.4)); s = random.uniform(.0014,.0042)*(1 if p[1]<1.5 else 3); obj('f', NEI, m2, p, sc=(s,s,s))
    brume((0,6,2), (30,22,8), .035, (.7,.8,1), .5)
    lampe('SPOT', (-.65,-1.0,1.15), (.08,-.05,.1), 34, (1,.80,.55), .03, 42, .8); lampe('AREA', (3,7,6), (0,0,0), 420, (.25,.45,1), 5); lampe('AREA', (-1.7,14,3), (-1.7,8,3), 700, (.35,.55,1), 5)
    camera((.07,-.86,.56), (.085,.10,.20), 23, 3.2, .80)

def cube_or():
    monde((.55,.66,.80), .8); w = S.world; N = w.node_tree.nodes; L = w.node_tree.links; b = N['Background'] if 'Background' in N else [x for x in N if x.type=='BACKGROUND'][0]
    t = N.new('ShaderNodeTexCoord'); z = N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Generated'], z.inputs[0]); L.new(rampe(N, L, z.outputs[2], [(0,(1.,.46,.20)),(.10,(.95,.50,.32)),(.30,(.30,.32,.52)),(.75,(.05,.09,.24))]), b.inputs[0])
    m, N, L, b = mat('beton', (.30,.30,.31), .42); f = bruit(N, L, .35, 9, .3); L.new(rampe(N,L,f,[(.3,(.030,.032,.038)),(.7,(.075,.075,.08))]), b.inputs['Base Color']); L.new(rampe(N,L,f,[(.35,(.16,)*3),(.62,(.5,)*3)]), b.inputs['Roughness'])
    obj('sol', bme(lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=400)), m)
    # 22 m de côté : lingots empilés (relief) 
    m, N, L, b = mat('or', (1.0,.62,.17), .17, metal=1); br = N.new('ShaderNodeTexBrick'); t = N.new('ShaderNodeTexCoord'); L.new(t.outputs['UV'], br.inputs['Vector']); br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = .34; br.inputs['Mortar Size'].default_value = .022; br.inputs['Mortar Smooth'].default_value = .6
    br.inputs['Color1'].default_value = (1,.60,.16,1); br.inputs['Color2'].default_value = (.98,.70,.27,1); br.inputs['Mortar'].default_value = (.28,.11,.015,1); L.new(br.outputs[0], b.inputs['Base Color'])
    k = N.new('ShaderNodeBump'); k.invert = True; k.inputs['Strength'].default_value = .9; k.inputs['Distance'].default_value = .08; L.new(br.outputs[1], k.inputs['Height']); L.new(k.outputs[0], b.inputs['Normal']); g = bruit(N,L,.5,5); L.new(rampe(N,L,g,[(.3,(.10,)*3),(.7,(.30,)*3)]), b.inputs['Roughness'])
    me = bme(lambda bm: bmesh.ops.create_cube(bm, size=22.6)); uv = me.uv_layers.new(name='uv')
    for p in me.polygons:
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; n = p.normal; uv.data[li].uv = (v.y if abs(n.x)>.5 else v.x, v.z if abs(n.z)<.5 else v.y)
    o = obj('cube', me, m, (0,0,11.3), (0,0,math.radians(33)), doux=False)
    # humain 1,75 m
    mh, *_ = mat('hum', (.05,.06,.09), .7); mt, *_ = mat('peau', (.55,.33,.22), .6); mv, *_ = mat('veste', (.75,.06,.04), .6)
    def cap(p, q, r, ma, r2=None):
        p, q = Vector(p), Vector(q); d = q-p; h = obj('m', bme(lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=r, radius2=r2 or r, depth=d.length)), ma, (p+q)/2, d.to_track_quat('Z','Y').to_euler())
        for u, rr in ((p,r),(q,r2 or r)): obj('s', NEI, ma, u, sc=(rr,)*3)
    H = Vector((-2.2,-24.5,0)); P = lambda x,y,z: H+Vector((x,y,z))
    for s in (-1,1): cap(P(s*.10,0,.06),P(s*.09,0,.48),.055,mh,.07); cap(P(s*.09,0,.48),P(s*.085,0,.90),.07,mh,.09); cap(P(s*.23,.02,1.40),P(s*.28,.0,1.12),.055,mv,.048); cap(P(s*.28,0,1.12),P(s*.27,.05,.88),.045,mv,.04); obj('ma',NEI,mt,P(s*.27,.05,.82),sc=(.04,.05,.06)); obj('pi',NEI,mh,P(s*.10,.05,.04),sc=(.05,.13,.045))
    cap(P(0,0,.95),P(0,0,1.36),.14,mv,.18); obj('ep',NEI,mv,P(0,0,1.40),sc=(.24,.13,.10)); cap(P(0,0,1.45),P(0,0,1.55),.05,mt); obj('te',NEI,mt,P(0,0,1.655),(-.35,0,0),(.088,.105,.125)); obj('ch',NEI,mh,P(0,-.02,1.685),(-.35,0,0),(.096,.108,.115))
    brume((0,30,20), (400,200,60), .0011, (1,.75,.6), .5)
    lampe('AREA', (-26,-34,34), (0,0,10), 30000, (1,.70,.40), 34).visible_glossy = False; lampe('AREA', (60,-70,30), (0,0,11), 60000, (1,.62,.30), 90); lampe('AREA', (30,-20,20), (0,0,10), 7000, (.45,.6,1), 18).visible_glossy = False; lampe('AREA', (0,-60,3), (0,0,8), 2500, (1,.8,.6), 10)
    camera((-3.3,-33.5,1.15), (-.6,0,10.2), 17.5, None)

NEI = bme(lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=14, radius=1)); 
mn_, *_ = mat('flocon', (.85,.9,.95), .6); 
if NOM in ('oeil',): NEI.materials.append(mn_)
NEI_ = NEI
_obj = obj
def obj(nom, me, m=None, *a, **k):
    if me is NEI_ and m and NOM != 'oeil':                       # maillage partagé : une copie par matière
        cle = 'NEI-' + m.name; me = bpy.data.meshes.get(cle)
        if not me: me = NEI_.copy(); me.name = cle; me.materials.clear(); me.materials.append(m)
    return _obj(nom, me, m, *a, **k)
globals()[NOM]()
R = S.render; R.engine = 'CYCLES'; R.resolution_x = LG; R.resolution_y = LG*16//9; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 7; S.cycles.volume_bounces = 0; S.cycles.sample_clamp_indirect = 6
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; R.filepath = OUT; R.image_settings.file_format = 'PNG'
import time; t0 = time.time(); bpy.ops.render.render(write_still=True); print(NOM, 'ok', round(time.time()-t0), 's')
