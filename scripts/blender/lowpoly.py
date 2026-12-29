# Shared low-poly helpers (primitives, checks, review renders).
import bpy, bmesh, math, os, random
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree

MATS = {}
col = scene = None


def setup(name, palette, metal=(), emit=None):
    global col, scene
    emit = emit or {}
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    col = bpy.data.collections.new(name)
    scene.collection.children.link(col)
    MATS.clear()
    for key, hx in palette.items():
        m = bpy.data.materials.new(f"{name}_{key}")
        m.use_nodes = True
        rgb = [((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4))]
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*rgb, 1)
        b.inputs["Roughness"].default_value = .45 if key in metal else .8
        b.inputs["Metallic"].default_value = .35 if key in metal else 0
        if key in emit:
            b.inputs["Emission Color"].default_value = (*rgb, 1)
            b.inputs["Emission Strength"].default_value = emit[key]
        m.diffuse_color = (*rgb, 1)
        MATS[key] = m

def mesh(name, verts, faces, mats, fmat=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    mats = [mats] if isinstance(mats, str) else mats
    for m in mats:
        me.materials.append(MATS[m])
    if fmat:
        for p, i in zip(me.polygons, fmat):
            p.material_index = i
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    return ob


def loft(name, rings, mat, caps=True, band=None):
    n = len(rings[0])
    verts = [v for r in rings for v in r]
    faces, fm = [], []
    for i in range(len(rings) - 1):
        for j in range(n):
            k = (j + 1) % n
            faces.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
            fm.append(band[i] if band else 0)
    if caps:
        faces += [tuple(range(n)), tuple(range((len(rings) - 1) * n, len(rings) * n))]
        fm += [band[0], band[-1]] if band else [0, 0]
    return mesh(name, verts, faces, mat, fm)


def ell(c, rx, ry, n, phase=0):
    c = V(c)
    return [c + V((rx * math.cos(2 * math.pi * (j + phase) / n), ry * math.sin(2 * math.pi * (j + phase) / n), 0)) for j in range(n)]


def tube(name, pts, radii, mat, n=8, band=None, flat=1.0):
    """Tapered tube along a path; flat squashes it along the second frame axis."""
    pts = [V(p) for p in pts]
    rings, side = [], None
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        if side is None:
            side = t.cross(V((0, 1, 0)) if abs(t.y) < .9 else V((1, 0, 0))).normalized()
        side = (side - t * side.dot(t)).normalized()
        up = t.cross(side)
        r = radii[i] if isinstance(radii, (list, tuple)) else radii
        rings.append([p + side * r * math.cos(2 * math.pi * (j + .5) / n) + up * r * flat * math.sin(2 * math.pi * (j + .5) / n) for j in range(n)])
    return loft(name, rings, mat, band=band)


def ico(name, c, r, mat, sub=2, jitter=0.0):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    r = (r, r, r) if not isinstance(r, (tuple, list)) else r
    vs = [V((v.co.x * r[0], v.co.y * r[1], v.co.z * r[2])) * (1 + random.uniform(-jitter, jitter)) + V(c) for v in bm.verts]
    fs = [tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    return mesh(name, vs, fs, mat)


def torus(name, c, R, r, mat, normal=(0, 0, 1), n=14, m=6, ry=None):
    q = V((0, 0, 1)).rotation_difference(V(normal).normalized())
    ry = ry or R
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        for j in range(m):
            b = 2 * math.pi * j / m
            vs.append(V(c) + q @ V(((R + r * math.cos(b)) * math.cos(a), (ry + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
            fs.append((i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m))
    return mesh(name, vs, fs, mat)


def drum(name, c, normal, r, h, mat, n=10):
    d = V(normal).normalized() * h / 2
    return tube(name, [V(c) - d, V(c) + d], r, mat, n)


def check(root):
    """Prints triangle count, open meshes and parts not touching the rest."""
    tris, bad, zs = 0, [], []
    for o in col.objects:
        b = bmesh.new(); b.from_mesh(o.data)
        tris += sum(len(f.verts) - 2 for f in b.faces)
        if any(not e.is_manifold for e in b.edges): bad.append(o.name)
        zs += [v.co.z for v in b.verts]; b.free()
    trees = {o.name: BVHTree.FromPolygons([v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]) for o in col.objects}
    seen, todo = set(), [root]
    while todo:
        a = todo.pop()
        if a in seen: continue
        seen.add(a)
        todo += [b for b in trees if b not in seen and trees[a].overlap(trees[b])]
    print("CHECK parts", len(col.objects), "tris", tris, "z", round(min(zs), 3), round(max(zs), 3), "nonmanifold", bad, "FLOATING", sorted(set(trees) - seen))


def render(out, name, height, sheet_scale):
    """Front/side/back sheet, hero, face and back shots; then saves the editable .blend."""
    scene.collection.children.unlink(col)
    views, gap = [], sheet_scale / 3.05
    for label, x, rot in (("FRONT", -gap, 0), ("SIDE", 0, -90), ("BACK", gap, 180)):
        e = bpy.data.objects.new("View_" + label, None)
        e.instance_type = "COLLECTION"; e.instance_collection = col
        e.location.x = x; e.rotation_euler.z = math.radians(rot)
        scene.collection.objects.link(e); views.append(e)
    extra = []
    me = bpy.data.meshes.new("Floor"); me.from_pydata([(-500, -500, 0), (500, -500, 0), (500, 500, 0), (-500, 500, 0)], [], [(0, 1, 2, 3)])
    g = bpy.data.objects.new("Floor", me); scene.collection.objects.link(g); extra.append(g)
    gm = bpy.data.materials.new("Preview_Floor"); gm.use_nodes = True
    gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.50, .56, .60, 1)
    me.materials.append(gm)
    w = bpy.data.worlds.new("W"); scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.72, .80, .88, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .55
    for rot, en in (((48, 0, -32), 2.6), ((60, 0, 60), .8)):
        ld = bpy.data.lights.new("Sun", "SUN"); ld.energy = en; ld.angle = .15
        lo = bpy.data.objects.new("Sun", ld); lo.rotation_euler = [math.radians(a) for a in rot]; scene.collection.objects.link(lo)
    cd = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cd); scene.collection.objects.link(cam); scene.camera = cam
    scene.render.engine = "CYCLES"; scene.cycles.samples = 40; scene.cycles.use_denoising = True
    scene.view_settings.view_transform = "Standard"

    def shot(tag, loc, target, res, ortho=None, lens=52):
        cam.location = loc
        cam.rotation_euler = (V(target) - V(loc)).to_track_quat("-Z", "Y").to_euler()
        cd.type = "ORTHO" if ortho else "PERSP"
        if ortho: cd.ortho_scale = ortho
        cd.lens = lens
        scene.render.resolution_x, scene.render.resolution_y = res
        scene.render.filepath = os.path.join(out, "renders", f"{name}_{tag}.png")
        bpy.ops.render.render(write_still=True)

    h = height
    shot("sheet", (0, -40, h * .72), (0, 0, h * .49), (1800, 860), ortho=sheet_scale)
    for v in views: v.hide_render = v.name != "View_FRONT"
    views[0].location.x = 0
    shot("hero", (h * .75, -h * 1.75, h * .75), (0, 0, h * .49), (1000, 1100))
    shot("face", (h * .25, -h * .95, h * .78), (0, 0, h * .70), (900, 800))
    views[0].rotation_euler.z = math.pi
    shot("back", (h * .75, -h * 1.75, h * .8), (0, 0, h * .49), (1000, 1100))
    for v in views + extra: bpy.data.objects.remove(v)
    scene.collection.children.link(col)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, name.capitalize() + ".blend"))