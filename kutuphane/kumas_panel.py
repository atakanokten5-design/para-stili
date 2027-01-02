# kumas_panel.py : gergin kumaş parçaları (yelken, çadır bezi) Blender'ın kumaş benzetimiyle. Çalıştırma: blender -b -P kumas_panel.py  ->  kumas/yelken.npy, kumas/cadir.npy
import sys, pathlib; H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); sys.argv = [sys.argv[0], "--", "yok"]
import numpy as np; exec(compile((H / "esyalar.py").read_text().split("\nALL")[0], "esyalar.py", "exec"), globals())
def benzet(ad, n, k, yer, tut, ruzgar=(0, 0, 0), guc=0, kare=60, kutle=.3, bol=1.03):
    """yer(u, v) -> başlangıç noktası (bol: kumaş payı), tut(j, i) -> bu düğüm sabit mi."""
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); s = bpy.context.scene; s.gravity = (0, 0, -9.8); bm = bmesh.new(); R = [[bm.verts.new(yer(j / n, i / k)) for j in range(n + 1)] for i in range(k + 1)]
    for P, Q in zip(R, R[1:]): [bm.faces.new((P[j], P[j + 1], Q[j + 1], Q[j])) for j in range(n)]
    o = ob(fix(bm), mat("#ffffff"), crease=180); g = o.vertex_groups.new(name="p"); g.add([i * (n + 1) + j for i in range(k + 1) for j in range(n + 1) if tut(j, i)], 1, 'REPLACE'); m = o.modifiers.new("k", "CLOTH"); q = m.settings; q.quality = 8; q.mass = kutle; q.tension_stiffness = q.compression_stiffness = 40; q.shear_stiffness = 20; q.bending_stiffness = .8; q.air_damping = 2; q.vertex_group_mass = "p"; q.pin_stiffness = 1; q.use_dynamic_mesh = False
    q.shrink_min = 1 - bol; m.collision_settings.use_collision = False; m.point_cache.frame_start, m.point_cache.frame_end = 1, kare; s.frame_start, s.frame_end = 1, kare
    if guc: bpy.ops.object.effector_add(type='WIND', location=(0, 0, 0)); w = bpy.context.object; w.rotation_euler = V(ruzgar).to_track_quat('Z', 'Y').to_euler(); w.field.strength = guc; w.field.noise = 1; w.field.flow = .3
    for fr in range(1, kare + 1): s.frame_set(fr)
    K = np.array([tuple(v.co) for v in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices], np.float32).reshape(k + 1, n + 1, 3); np.save(H / "kumas" / f"{ad}.npy", K); print("OK", ad, K.min((0, 1)), K.max((0, 1)), flush=True)
# yelken: 2 x 1.5 m, üst kenar serende, alt iki köşe iskotada; rüzgâr -y yönüne üfler
benzet("yelken", 44, 32, lambda u, v: (2 * u - 1, 0, 1.5 * (1 - v)), lambda j, i: i == 0 or i == 32 and j in (0, 1, 43, 44), (0, -1, 0), 260, bol=1.08)
# çadır yanı: sırttan (x = 0, z = 2.1) eteğe (x = 1.45, z = .28); sırt sabit, etek halkalardan gergin
benzet("cadir", 48, 30, lambda u, v: (1.45 * v, 3 * u, 2.1 - 1.82 * v), lambda j, i: i == 0 or i == 30 and j % 8 == 0 or j in (0, 48) and i % 10 == 0, bol=1.02, kutle=.5)
