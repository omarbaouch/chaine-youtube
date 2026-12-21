"""Sac plastique à bretelles : simulation de tissu (Blender), exportée dans sac.npz ; impression dans sac.png."""
import bpy, numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
c = .01; nx, ny = 30, 54; idx = {}; V = []; F = []; UV = []
def dedans(i, j):                                   # cellule gardée ? (col en U entre les deux bretelles)
    x = abs((i + .5) * c - .15); y = j * c
    if y < .33: return True
    if y < .37: return x > .085 * (1 - ((.37 - y) / .04) ** 2) ** .5
    return x > .085 - .02 * (y - .37) / .17
def som(i, j, s):
    bord = i in (0, nx) or j == 0 or j == ny
    k = (i, j, 0 if bord else s)
    if k not in idx:
        idx[k] = len(V); gon = .035 * np.sin(np.pi * i / nx) * min(j / 8, 1) * (1 if j < 36 else .4)
        V.append((i * c - .15, (0 if bord else s * gon), j * c)); UV.append((i / nx, j / ny))
    return idx[k]
for s in (1, -1):
    for i in range(nx):
        for j in range(ny):
            if dedans(i, j):
                f = (som(i, j, s), som(i+1, j, s), som(i+1, j+1, s), som(i, j+1, s)); F.append(f if s < 0 else f[::-1])
me = bpy.data.meshes.new('s'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('s', me); S.collection.objects.link(o); bpy.context.view_layer.objects.active = o
vg = o.vertex_groups.new(name='pin')
for k, v in enumerate(V):
    if v[2] < .025: vg.add([k], 1.0, 'REPLACE')
m = o.modifiers.new('c', 'CLOTH'); q = m.settings; q.quality = 8; q.mass = .06; q.air_damping = 2.2; q.tension_stiffness = 25; q.compression_stiffness = 12; q.shear_stiffness = 8; q.bending_stiffness = .06
q.vertex_group_mass = 'pin'; q.use_pressure = True; q.uniform_pressure_force = .28; q.effector_weights.gravity = -.045
m.collision_settings.use_self_collision = True; m.collision_settings.self_distance_min = .004
def champ(t, f, n, rot=(0, 0, 0), **k):
    bpy.ops.object.effector_add(type=t, rotation=rot); e = bpy.context.object.field; e.strength = f; e.noise = n
    for a, b in k.items(): setattr(e, a, b)
champ('TURBULENCE', .55, .3, size=.35, flow=.4); champ('WIND', .16, .8, rot=(0, 1.35, .3))
P = []; NF = 420; m.point_cache.frame_end = NF; S.frame_end = NF
for f in range(1, NF + 1):
    S.frame_set(f)
    if f > 60 and (f % 1 == 0): 
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; a = np.zeros(len(V) * 3); e.vertices.foreach_get('co', a); P.append(a.reshape(-1, 3))
P = np.array(P); print(P.shape, P.min((0, 1)), P.max((0, 1)))
np.savez_compressed(ICI + '/sac.npz', pos=P[::1].astype(np.float16), faces=np.array(F), uv=np.array(UV))
im = Image.new('RGB', (1200, 2160), (236, 240, 242)); d = ImageDraw.Draw(im); y = lambda h: int(2160 * (1 - h / .54)); rouge = (196, 24, 32)
p = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat-Italic[wght].ttf'; ft = ImageFont.truetype(p, 270); ft.set_variation_by_axes([800])
L = Image.new('L', im.size, 0); D = ImageDraw.Draw(L)
for k in range(3): D.text((600, y(.235) + (k - 1) * 330), 'MERCI', font=ft, anchor='mm', fill=int(255 * (.25 if k != 1 else 1)))
L = L.filter(ImageFilter.GaussianBlur(1.5)); use = Image.effect_noise(im.size, 90).filter(ImageFilter.GaussianBlur(5)).point(lambda v: 255 if v > 112 else 95)
from PIL import ImageChops
im.paste(rouge, mask=ImageChops.multiply(L, use)); im.save(ICI + '/sac.png')
