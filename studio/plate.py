"""Blender background job for original object studies. No external assets."""
import math
import sys
import bpy
from mathutils import Vector

kind, dest = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 6
scene.cycles.use_denoising = False
scene.render.resolution_x, scene.render.resolution_y = 960, 540
scene.render.resolution_percentage = 100
scene.render.filepath = dest
scene.render.image_settings.file_format = "PNG"


def object3d(shape, pos, size, color, **kwargs):
    getattr(bpy.ops.mesh, "primitive_" + shape + "_add")(location=pos, **kwargs)
    obj = bpy.context.object
    obj.scale = size
    mat = bpy.data.materials.new(shape)
    mat.diffuse_color = (*color, 1)
    mat.roughness = 0.38
    obj.data.materials.append(mat)
    return obj


gold = (0.85, 0.45, 0.08)
red = (0.38, 0.012, 0.018)
object3d("cube", (0, 0, -0.1), (40, 40, 0.1), (0.035, 0.052, 0.045))
if kind == "crown":
    for z in (0.12, 0.26, 0.4):
        object3d("torus", (0, 0, z), (1, 1, 1), gold, minor_radius=0.09)
    for i in range(12):
        a = math.tau * i / 12
        x, y = math.cos(a), math.sin(a)
        object3d("cone", (x, y, 0.65), (0.23, 0.23, 0.32), gold)
        object3d("uv_sphere", (x, y, 0.94), (0.09,) * 3, red)
elif kind == "record":
    object3d("cube", (0, 0, 0.05), (1.65, 1.1, 0.04), (0.78, 0.59, 0.34))
    for i in range(8):
        object3d("cube", (-0.2, i * 0.16 - 0.45, 0.095), (1, 0.012, 0.003), (0.08,) * 3)
    object3d("cylinder", (1, -0.7, 0.14), (0.35, 0.35, 0.07), red)
elif kind == "field":
    for i in range(11):
        x, y = (i % 4 - 1.5) * 1.5, i * 0.7
        object3d("cylinder", (x, y, 1), (0.026, 0.026, 1), gold)
        object3d("cube", (x + 0.38, y, 1.62), (0.38, 0.02, 0.31), red if i % 2 else gold)
else:
    raise ValueError(kind)

bpy.ops.object.light_add(type="AREA", location=(-2, -2, 5))
light = bpy.context.object.data
light.energy, light.size, light.color = 660, 4, (1, 0.81, 0.64)
bpy.ops.object.camera_add(location=(2, -6, 5 if kind == "record" else 2.7))
cam = scene.camera = bpy.context.object
target = Vector((0, 0, 1 if kind == "field" else 0.36))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.render.render(write_still=True)
