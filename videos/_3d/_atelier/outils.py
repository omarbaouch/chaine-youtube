"""Boîte à outils commune des films 3D (Blender 5.3, pip bpy). Dans scene.py : sys.path.insert(0, '../_atelier') puis from outils import *"""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler, noise as mn

def neuf():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def courbe(keys):
    """interpolation monotone (Hermite de Fritsch-Carlson) entre clés (t, v ou vecteur) : jamais de dépassement"""
    t = np.array([k[0] for k in keys], float); v = np.array([np.atleast_1d(k[1]) for k in keys], float)
    assert (np.diff(t) > 0).all(), ('clés dans le désordre', t)
    d = np.diff(v, axis=0) / np.diff(t)[:, None]; m = np.zeros_like(v)
    m[1:-1] = np.where(d[1:] * d[:-1] > 0, 2 * d[1:] * d[:-1] / np.where(d[1:] + d[:-1] == 0, 1, d[1:] + d[:-1]), 0)
    def f(x):
        x = min(max(x, t[0]), t[-1]); i = max(min(np.searchsorted(t, x, 'right') - 1, len(t) - 2), 0); h = t[i+1] - t[i]; s = (x - t[i]) / h
        r = (2*s**3-3*s**2+1)*v[i] + (s**3-2*s**2+s)*h*m[i] + (-2*s**3+3*s**2)*v[i+1] + (s**3-s**2)*h*m[i+1]
        return r if len(r) > 1 else float(r[0])
    return f
def lisse(a, b, x): x = min(max((x - a) / (b - a), 0), 1); return x * x * (3 - 2 * x)

# ---------- matières ----------
def mat(nom, col=(.5, .5, .5), rug=.5, metal=0, sss=0, emi=None, ef=0, coat=0, trans=0, rayon=(.4, .08, .04)):
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*col, 1); I['Roughness'].default_value = rug; I['Metallic'].default_value = metal; I['Coat Weight'].default_value = coat; I['Transmission Weight'].default_value = trans
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = rayon
    if emi: I['Emission Color'].default_value = (*emi, 1); I['Emission Strength'].default_value = ef
    return m, m.node_tree.nodes, m.node_tree.links, b
def coord(N, L, sc=(1, 1, 1), co='Object'):
    t = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = sc; L.new(t.outputs[co], m.inputs[0]); return m.outputs[0]
def bruit(N, L, ech, det=8, dist=0, sc=(1, 1, 1), vec=None):
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = ech; n.inputs['Detail'].default_value = det; n.inputs['Distortion'].default_value = dist; L.new(vec or coord(N, L, sc), n.inputs['Vector']); return n.outputs[0]
def rampe(N, L, f, st):
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(st): e.new(.5)
    for x, (p, c) in zip(e, st): x.position = p; x.color = (*(c if isinstance(c, tuple) else (c,) * 3), 1)
    L.new(f, r.inputs[0]); return r.outputs[0]
def relief(N, L, b, h, force, d, avant=None):
    k = N.new('ShaderNodeBump'); k.inputs['Strength'].default_value = force; k.inputs['Distance'].default_value = d; L.new(h, k.inputs['Height'])
    if avant: L.new(avant, k.inputs['Normal'])
    if b: L.new(k.outputs[0], b.inputs['Normal'])
    return k.outputs[0]
def ma(N, L, op, a, c=None, e=None):
    n = N.new('ShaderNodeMath'); n.operation = op
    for i, x in enumerate((a, c, e)):
        if x is None: continue
        if isinstance(x, (int, float)): n.inputs[i].default_value = x
        else: L.new(x, n.inputs[i])
    return n.outputs[0]
def melange(N, L, f, a, b):
    m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; L.new(f, m.inputs[0])
    for i, x in ((6, a), (7, b)):
        if isinstance(x, tuple): m.inputs[i].default_value = (*x, 1)
        else: L.new(x, m.inputs[i])
    return m.outputs[2]
def brume(m, coul, dens):
    """noie une matière dans la brume selon la distance à la caméra (sans volume : rapide)"""
    nt = m.node_tree; N, L = nt.nodes, nt.links; o = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; s = o.inputs[0].links[0].from_socket
    c = N.new('ShaderNodeCameraData'); lp = N.new('ShaderNodeLightPath'); f = ma(N, L, 'SUBTRACT', 1., ma(N, L, 'EXPONENT', ma(N, L, 'MULTIPLY', c.outputs['View Distance'], -dens))); f = ma(N, L, 'MULTIPLY', f, lp.outputs['Is Camera Ray'])
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*coul, 1); x = N.new('ShaderNodeMixShader'); L.new(f, x.inputs[0]); L.new(s, x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])

# ---------- formes ----------
def obj(nom, me, m=None, loc=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1), doux=True):
    if doux: me.shade_smooth()
    if m and not me.materials: me.materials.append(m)
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o
def bme(f): bm = bmesh.new(); f(bm); me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); return me
def maille(nom, V, F): me = bpy.data.meshes.new(nom); me.from_pydata([tuple(v) for v in V], [], F); me.update(); return me
def grille(nu, nv, ferme=False): return [(i*nv+j, i*nv+(j+1) % nv, (i+1)*nv+(j+1) % nv, (i+1)*nv+j) for i in range(nu-1) for j in range(nv if ferme else nv-1)]
def tour(profil, n=96):
    k = len(profil); V = [(r*math.cos(math.tau*i/n), r*math.sin(math.tau*i/n), z) for i in range(n) for r, z in profil]
    return maille('t', V, [(i*k+j, ((i+1) % n)*k+j, ((i+1) % n)*k+j+1, i*k+j+1) for i in range(n) for j in range(k-1)])
def bille(m, s=16):
    cle = f'bille-{m.name}-{s}'; me = bpy.data.meshes.get(cle)
    if not me: me = bme(lambda b: bmesh.ops.create_uvsphere(b, u_segments=s, v_segments=max(6, s*2//3), radius=1)); me.name = cle; me.materials.append(m)
    return me
def cone(r1, r2, h, seg=24): return bme(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h))
def cube(): return bme(lambda b: bmesh.ops.create_cube(b, size=1))
def biseau(o, w, s=3): b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = s; b.limit_method = 'ANGLE'
def poussiere(nom, P, R, m):
    """nuage de petits octaèdres dans UN seul objet"""
    V = []; F = []
    for c, r in zip(P, R):
        b = len(V); c = Vector(c)
        for e in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)): V.append(c + Vector(e) * random.uniform(.6, 1.3))
        F += [(b, b+2, b+4), (b+2, b+1, b+4), (b+1, b+3, b+4), (b+3, b, b+4), (b+2, b, b+5), (b+1, b+2, b+5), (b+3, b+1, b+5), (b, b+3, b+5)]
    return obj(nom, maille(nom, V, F), m, doux=False)

# ---------- lumière, caméra ----------
def lampe(ty, loc, cible, en, coul=(1, 1, 1), taille=1, ang=60, blend=.6):
    l = bpy.data.lights.new('l', ty); l.energy = en; l.color = coul
    if ty == 'AREA': l.size = taille
    else: l.shadow_soft_size = taille
    if ty == 'SPOT': l.spot_size = math.radians(ang); l.spot_blend = blend
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc
    if cible is not None: o.rotation_euler = (Vector(cible) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
def direction(az, pi):
    """azimut (°) et plongée (°, 90 = droit vers le bas) -> (avant, haut), continu même à la verticale"""
    a, p = math.radians(az), math.radians(pi); h = Vector((math.cos(a), math.sin(a), 0)); z = Vector((0, 0, 1)); return h*math.cos(p) - z*math.sin(p), h*math.sin(p) + z*math.cos(p)
def orienter(o, av, ha, roulis=0):
    av = av.normalized(); d = av.cross(ha).normalized(); ha = d.cross(av); m = Matrix((d, ha, -av)).transposed()
    o.rotation_mode = 'QUATERNION'; q = (m @ Matrix.Rotation(math.radians(roulis), 3, 'Z')).to_quaternion()
    if o.rotation_quaternion.dot(q) < 0: q.negate()
    o.rotation_quaternion = q
def vers(p, c): d = Vector(c) - Vector(p); return math.degrees(math.atan2(d.y, d.x)), math.degrees(math.atan2(-d.z, math.hypot(d.x, d.y)))
