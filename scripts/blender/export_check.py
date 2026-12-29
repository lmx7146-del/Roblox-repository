"""Exports a .blend to GLB beside it, then reimports every GLB and checks it.
One GLB per parent empty (named after it, moved to the origin); a .blend without empties gives a single GLB.
blender -b --factory-startup --python export_check.py -- Model.blend"""
import bpy, os, sys
src = os.path.abspath(sys.argv[sys.argv.index("--") + 1]); here = os.path.dirname(src)
def stats(obs):
    bpy.context.view_layer.update()
    return {o.name: (sum(len(p.vertices) - 2 for p in o.data.polygons), [round(v, 2) for v in o.matrix_world.translation], [round(v, 2) for v in o.dimensions],
                     [round(x, 1) for x in o.data.color_attributes[0].data[0].color[:3]]) for o in obs if o.type == "MESH"}
def close(a, b): return a.keys() == b.keys() and all(a[k][0] == b[k][0] and all(abs(x-y) < .11 for i in (1, 2, 3) for x, y in zip(a[k][i], b[k][i])) for k in a)
bpy.ops.wm.open_mainfile(filepath=src)
for o in bpy.data.objects:                      # glTF only writes the active colour layer
    if o.type == "MESH": o.data.color_attributes.active_color_index = o.data.color_attributes.render_color_index = 0
empties = [o for o in bpy.data.objects if o.type == "EMPTY"]
groups = [(e.name, [e, *e.children]) for e in empties] or [(os.path.splitext(os.path.basename(src))[0], list(bpy.data.objects))]
want = {}
for name, obs in groups:
    for o in bpy.data.objects: o.select_set(o in obs)
    if empties: obs[0].location = (0, 0, 0)
    want[name] = stats(obs)
    bpy.ops.export_scene.gltf(filepath=os.path.join(here, name + ".glb"), export_format="GLB", use_selection=True, export_apply=True,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_animations=False)
for name, a in want.items():
    glb = os.path.join(here, name + ".glb")
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=glb)
    b = stats(bpy.data.objects); assert close(a, b), (name, a, b)
    print("OK", name, len(b), "meshes", sum(v[0] for v in b.values()), "tris", os.path.getsize(glb)//1024, "KB")
