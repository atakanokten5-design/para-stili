# kumas.py : berber önlüğünün kumaş düşüşü. Çalıştırma: blender -b -P kumas.py  ->  kumas/onluk.npy (mekanlar.py onluk() bunu okur)
# Kumaş, koltukta oturan bir bedenin üstüne düşürülür; omuz, kolluktaki kollar, kucak ve dizler örtünün altında belli olur.
import sys, pathlib; H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); sys.argv = [sys.argv[0], "--", "yok"]
import numpy as np; exec(compile((H / "esyalar.py").read_text().split("\nALL")[0], "esyalar.py", "exec"), globals())
bpy.ops.wm.read_factory_settings(use_empty=True)
def dusur():
    c = mat("#2f5f8a"); s = bpy.context.scene; once = set(bpy.data.objects); G = mat("#000000"); cap = lambda a, b, r: tube([a, b], r, G, 16, smooth=False); top = lambda p, r, sc=(1, 1, 1): ball(r, p, G, sc, 4)
    top((0, .09, .84), .17, (1, .72, 1.45)); top((0, .06, .62), .19, (1, .9, .7)); cap((0, .07, .98), (0, .07, 1.09), .075)     # beden
    for q in (-1, 1):
        cap((q * .05, .07, 1.02), (q * .19, .07, .985), .06); top((q * .195, .07, .98), .068); cap((q * .205, .07, .97), (q * .32, .03, .80), .05); top((q * .322, .02, .80), .055); cap((q * .322, .02, .795), (q * .325, -.20, .79), .042); top((q * .325, -.215, .79), .05)     # kol
        cap((q * .10, 0, .635), (q * .125, -.36, .655), .078); top((q * .125, -.37, .655), .082); cap((q * .125, -.38, .64), (q * .135, -.43, .20), .06)     # bacak
        rbox((.09, .40, .30), (q * .335, -.03, .60), G, .03)
    rbox((.56, .48, .2), (0, -.01, .48), G, .05); beden = [o for o in bpy.data.objects if o not in once]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in beden]; bpy.context.view_layer.objects.active = beden[0]; bpy.ops.object.join(); B = bpy.context.view_layer.objects.active
    m = B.modifiers.new("v", "REMESH"); m.mode = "VOXEL"; m.voxel_size = .03; B.modifiers.new("c", "COLLISION"); B.collision.thickness_outer = .008; B.collision.cloth_friction = 12; B.collision.damping = .6
    # kumaş: önde uzun, yanda kısa, arkası açık yelpaze
    bm = bmesh.new(); n, k = 120, 46; R = []; A = 2.25; y0 = .07
    for i in range(k + 1):
        u = i / k; row = []
        for j in range(n + 1):
            a = -A + 2 * A * j / n; f = max(0, math.cos(a)); L = .70 + .36 * f ** 2.2; r = .105 + (L - .0) * u; row.append(bm.verts.new((math.sin(a) * r, y0 - math.cos(a) * r, 1.115 - .03 * min(1, u * 12) - .10 * u)))
        R.append(row)
    for P, Q in zip(R, R[1:]): [bm.faces.new((P[j], P[j + 1], Q[j + 1], Q[j])) for j in range(n)]
    o = ob(fix(bm), c, crease=180); g = o.vertex_groups.new(name="p"); g.add(list(range((n + 1) * 2)), 1, 'REPLACE'); m = o.modifiers.new("k", "CLOTH"); q = m.settings; q.quality = 5; q.mass = .25; q.tension_stiffness = q.compression_stiffness = 18; q.shear_stiffness = 6; q.bending_stiffness = .12; q.air_damping = 1.5; q.vertex_group_mass = "p"; q.pin_stiffness = 1
    z = m.collision_settings; z.collision_quality = 2; z.distance_min = .006; z.use_self_collision = False; z.self_distance_min = .005; z.self_friction = 3; m.point_cache.frame_start, m.point_cache.frame_end = 1, 70; s.frame_start, s.frame_end = 1, 70
    for fr in range(1, 71): s.frame_set(fr); fr % 10 or print('kare', fr, flush=True)
    K = [tuple(v.co) for v in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices]; (H / "kumas").mkdir(exist_ok=True); np.save(H / "kumas" / "onluk.npy", np.array(K, np.float32).reshape(k + 1, n + 1, 3)); print("OK kumas")
dusur()
