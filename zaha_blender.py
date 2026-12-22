# Renkli OBJ/GLB, renderlar ve .blend sahnesi
# Once:     python <ad>.py <klasor>        (renksiz_STL ve _katman olusur)
# Sonra:    blender --background --factory-startup --python <ad>_blender.py -- <klasor>
# 1 Blender birimi = 1 mm. Burun +X'e bakar.
import bpy, math, sys, os, json, shutil
from mathutils import Vector, Euler

OUT = os.path.abspath(sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.dirname(__file__))
LAY = os.path.join(OUT, "_katman"); RENK_DIR = os.path.join(OUT, "renkli_OBJ"); GLB_DIR = os.path.join(OUT, "renkli_GLB")
for d in (RENK_DIR, GLB_DIR):
    os.makedirs(d, exist_ok=True)
P = json.load(open(os.path.join(LAY, "yerlesim.json")))
AD = P["ad"]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 0.001
sc.unit_settings.length_unit = 'MILLIMETERS'

def mat(name, rgb, metal=0.0, rough=0.6):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1); m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    return m

MATS = {k: mat(k, v[:3], v[3], v[4]) for k, v in P["rgb"].items()}

def load(path, name, m):
    bpy.ops.wm.stl_import(filepath=path)
    o = bpy.context.selected_objects[0]
    o.name = name; o.data.name = name
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = False
    return o

PARTS, STAND, MONTAJ = {}, [], []
for grup, part, col, f in P["layers"]:
    m = MATS[col] if col != "k" else mat(f"kesit_{grup}_{part}", P["parca_renk"][part], 0, 0.7)
    o = load(os.path.join(LAY, f), f"{grup}_{part}_{col}", m)
    if grup == "m": PARTS.setdefault(part, []).append(o)
    elif grup == "s": STAND.append(o)
    else: MONTAJ.append(o)
ALL = [o for v in PARTS.values() for o in v]

def export(fname, objs):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.wm.obj_export(filepath=os.path.join(RENK_DIR, fname + ".obj"), export_selected_objects=True, export_materials=True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(GLB_DIR, fname + ".glb"), export_format='GLB', use_selection=True)

export(f"0_{AD}_tamami", ALL)
for pn, objs in PARTS.items():
    export(pn, objs)

world = bpy.data.worlds.new("W"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.62, 0.65, 0.69, 1)
bg.inputs["Strength"].default_value = 0.85
sc.render.engine = 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'
for nm, rot, en in (("Gunes", (45, 10, -35), 3.0), ("Gunes2", (50, -15, 140), 1.6), ("Dolgu", (70, 0, 60), 0.9)):
    L = bpy.data.objects.new(nm, bpy.data.lights.new(nm, 'SUN')); L.data.energy = en
    L.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(L)
bpy.ops.mesh.primitive_plane_add(size=4000, location=(60, 0, -0.02))
zemin = bpy.context.active_object; zemin.name = "Zemin"
zemin.data.materials.append(mat("Zemin", (0.45, 0.45, 0.43), 0.0, 0.9))

cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.clip_start, cam.data.clip_end = 1, 20000

def shot(fname, loc, target, lens, ortho, res, ground):
    zemin.hide_render = not ground
    sc.render.resolution_x, sc.render.resolution_y = res
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if ortho: cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    else: cam.data.type = 'PERSP'; cam.data.lens = lens
    sc.render.filepath = os.path.join(OUT, fname); bpy.ops.render.render(write_still=True)

def goster(objs):
    for o in ALL + STAND + MONTAJ:
        o.hide_render = o not in objs

for ad, loc, tgt, lens, ortho, res, ground, stand in P["shots"]:
    goster(ALL + (STAND if stand else []))
    zemin.location.z = P.get("stand_alt", -4.02) if stand else -0.02
    shot(ad, loc, tgt, lens, ortho, res, ground)
zemin.location.z = -0.02
# patlatilmis gorunum
goster(ALL)
for pn, objs in PARTS.items():
    for o in objs: o.location = P["explode"][pn]
loc, tgt, lens = P["parcalar_cam"]
shot("render_parcalar.png", loc, tgt, lens, 0, (1800, 1300), False)
for o in ALL: o.location = (0, 0, 0)
# montaj kesitleri
goster(MONTAJ)
loc, tgt, ortho = P["montaj_cam"]
sc.view_settings.view_transform = 'Standard'
shot("render_montaj.png", loc, tgt, 0, ortho, (2000, 850), False)

# .blend: monte model + stand
for o in MONTAJ: bpy.data.objects.remove(o)
for o in ALL + STAND:
    o.hide_render = False
zemin.hide_render = False
for scr in bpy.data.screens:
    for area in scr.areas:
        if area.type != 'VIEW_3D': continue
        for s in area.spaces:
            if s.type != 'VIEW_3D': continue
            s.clip_start, s.clip_end = 1, 20000
            s.shading.type = 'SOLID'; s.shading.color_type = 'MATERIAL'
            s.region_3d.view_location = P["merkez"]; s.region_3d.view_distance = 260
            s.region_3d.view_rotation = Euler((math.radians(65), 0.0, math.radians(135)), 'XYZ').to_quaternion()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, AD + ".blend"), compress=True)
if os.path.exists(os.path.join(OUT, AD + ".blend1")): os.remove(os.path.join(OUT, AD + ".blend1"))
shutil.rmtree(LAY, ignore_errors=True)
print("BITTI")
