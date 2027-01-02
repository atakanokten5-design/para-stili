# Gerçekçi katalog: her eşyanın fotoğraf gibi önizlemesi. python katalog_gercek.py kova cam ...
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); from gercek import *
import time
OUT = pathlib.Path(__file__).resolve().parent / "gercek"; OUT.mkdir(exist_ok=True)
for n in (sys.argv[1:] or ADLAR):
    t = time.time(); temiz(); C = kur(n); e = yerlestir(C); bpy.context.view_layer.update(); lo, hi = V((1e9,) * 3), V((-1e9,) * 3)
    for o in C.objects:
        for c in o.bound_box: p = o.matrix_world @ V(c); lo = V(map(min, lo, p)); hi = V(map(max, hi, p))
    if n == "kisla": lo, hi = V((-2.2, -1.4, 0)), V((5, 0, 7))
    if n in ("zemin_tas", "zemin_tahta", "cimen", "zemin_hali"): lo, hi = V((-1.4, -1, 0)), V((1.4, .5, .3))
    c = (lo + hi) / 2; d = max(hi.x - lo.x, hi.z - lo.z, (hi.y - lo.y)); 
    fl = bpy.data.objects.new("z", bpy.data.meshes.new("z")); fl.data.from_pydata([(-99, -99, 0), (99, -99, 0), (99, 99, 0), (-99, 99, 0)], [], [(0, 1, 2, 3)]); fl.data.materials.append(special("duvarboya", "#b0a89c")); fl.location.z = lo.z - .002 * d; n in ("zemin_tas",) or bpy.context.scene.collection.objects.link(fl)
    s = motor(420, 460, 64); w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.55, .65, .8, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
    L = bpy.data.lights.new("s", "SUN"); L.energy = 3.4; L.angle = .06; L.color = (1, .9, .76); lo_ = bpy.data.objects.new("s", L); lo_.rotation_euler = (.75, -.35, -.5); s.collection.objects.link(lo_)
    k = bpy.data.cameras.new("c"); k.lens = 60; k.sensor_width = 36; ca = bpy.data.objects.new("c", k); v = V((.38, -1, .42)).normalized(); ca.location = c + v * d * 2.25; ca.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler(); k.clip_end = 999; k.clip_start = d / 100; s.collection.objects.link(ca); s.camera = ca
    s.render.filepath = str(OUT / f"{n}.png"); bpy.ops.render.render(write_still=True); print("KAT", n, round(time.time() - t, 1), flush=True)
