# Rechnet den Tennisball der Startseite: Filz, Naht und Licht.
# Aufruf: blender -b --python-exit-code 1 -P skripte/ball.py -- seite/medien/ball.webp
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
from mathutils.kdtree import KDTree

ziel = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
zufall = random.Random(9)
bpy.ops.wm.read_factory_settings(use_empty=True)
sz = bpy.context.scene

def lin(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]

def material(farbe):
    m = bpy.data.materials.new(farbe); m.use_nodes = True
    b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*lin(farbe), 1)
    b.inputs['Roughness'].default_value = .95
    b.inputs['Specular IOR Level'].default_value = .1
    return m

# Die Naht eines Tennisballs als geschlossene Kurve auf der Einheitskugel (a + b = 1, c = 2 * Wurzel(a*b))
a, b = .7, .3
c = 2 * math.sqrt(a * b)
drehung = Vector((math.radians(28), math.radians(-22), math.radians(35)))
from mathutils import Euler
dreh = Euler(drehung).to_matrix()
naht = [dreh @ Vector((a * math.cos(t) + b * math.cos(3 * t), a * math.sin(t) - b * math.sin(3 * t), c * math.sin(2 * t)))
        for t in (2 * math.pi * i / 2000 for i in range(2000))]
baum = KDTree(len(naht))
for i, p in enumerate(naht): baum.insert(p, i)
baum.balance()
BREITE = .055
abstand = lambda p: baum.find(p)[2]

gelb, weiss = material('#cfe62f'), material('#f4f6ea')

# Kugel, an der Naht leicht vertieft
netz = bmesh.new()
bmesh.ops.create_icosphere(netz, subdivisions=7, radius=1)
for v in netz.verts:
    d = abstand(v.co)
    v.co *= 1 - .022 * max(0, 1 - (d / (BREITE * 1.5)) ** 2)
for f in netz.faces:
    f.smooth = True
    f.material_index = 1 if abstand(f.calc_center_median().normalized()) < BREITE else 0
form = bpy.data.meshes.new('ball'); netz.to_mesh(form); netz.free()
form.materials.append(gelb); form.materials.append(weiss)
sz.collection.objects.link(bpy.data.objects.new('ball', form))

# Filz: viele kurze, kreuz und quer liegende Fasern
for farbe, mat, nahtfasern in (('gelb', gelb, False), ('weiss', weiss, True)):
    faser = bpy.data.curves.new(farbe, 'CURVE'); faser.dimensions = '3D'; faser.bevel_depth = .0022; faser.bevel_resolution = 0
    n = 0
    while n < (2500 if nahtfasern else 26000):
        p = Vector((zufall.gauss(0, 1), zufall.gauss(0, 1), zufall.gauss(0, 1))).normalized()
        if (abstand(p) < BREITE) != nahtfasern: continue
        n += 1
        quer = p.orthogonal().normalized()
        quer.rotate(__import__('mathutils').Quaternion(p, zufall.uniform(0, 6.283)))
        fuss = p * (.975 if nahtfasern else .995)
        punkte = (fuss, fuss + p * zufall.uniform(.012, .03) + quer * .018, fuss + p * zufall.uniform(.012, .045) + quer * .045)
        s = faser.splines.new('POLY'); s.points.add(2)
        for i, q in enumerate(punkte): s.points[i].co = (*q, 1); s.points[i].radius = 1 - i * .4
    faser.materials.append(mat)
    sz.collection.objects.link(bpy.data.objects.new(farbe, faser))

kamera = bpy.data.objects.new('kamera', bpy.data.cameras.new('kamera'))
kamera.data.type = 'ORTHO'; kamera.data.ortho_scale = 2.16
kamera.location = (0, -5, 0); kamera.rotation_euler = (math.pi / 2, 0, 0)
sz.collection.objects.link(kamera); sz.camera = kamera
for ort, staerke, groesse in (((-3, -3, 3), 260, 2), ((3.5, -2, -.5), 60, 3), ((1, 2.5, 2.5), 200, 1.5)):
    l = bpy.data.lights.new('licht', 'AREA'); l.energy = staerke; l.size = groesse
    o = bpy.data.objects.new('licht', l); o.location = ort
    o.rotation_euler = (-Vector(ort)).to_track_quat('-Z', 'Y').to_euler()
    sz.collection.objects.link(o)
welt = bpy.data.worlds.new('welt'); sz.world = welt; welt.use_nodes = True
hg = welt.node_tree.nodes['Background']; hg.inputs['Color'].default_value = (.8, .86, 1, 1); hg.inputs['Strength'].default_value = .35

sz.render.engine = 'CYCLES'; sz.cycles.samples = 96
sz.render.film_transparent = True
sz.view_settings.view_transform = 'Standard'
sz.render.resolution_x = sz.render.resolution_y = 600
sz.render.image_settings.file_format = 'WEBP'; sz.render.image_settings.color_mode = 'RGBA'; sz.render.image_settings.quality = 90
sz.render.filepath = ziel
bpy.ops.render.render(write_still=True)
