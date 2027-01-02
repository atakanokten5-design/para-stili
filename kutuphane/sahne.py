# Gerçekçi sahne: motorun yazdığı <plaka>/<çekim>.json dosyasını Cycles ile çizer.
#   python sahne.py <plaka klasörü> <çekim> [<çekim>...] [--hizli]
# Çıktı: <çekim>.png/.bin (arka plan + derinlik ızgarası) ve <çekim>_e0.bin ... (eldeki eşyalar, saydam zeminli)
import sys, os, json, time, pathlib, struct; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from gercek import *
import numpy as np; from PIL import Image
P = pathlib.Path(sys.argv[1]); HIZLI = "--hizli" in sys.argv; SHOTS = [a for a in sys.argv[2:] if a[0] != "-"]; W, H = (480, 853) if HIZLI else (1120, 1991); SPP = 14 if HIZLI else 28; PAY = 3.
CV = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); CI = CV.inverted()     # motor (y yukarı) -> Blender (z yukarı)
mm = lambda a: Matrix([[a[c * 4 + r] for c in range(4)] for r in range(4)]); pt = lambda p: V((p[0], -p[2], p[1]))
# ışık: güneş (rengi, gücü, motor yönü), gök (üst, ufuk, güç), pozlama
ISIK = {"cityDay": ((1, .9, .76), 4.2, (.55, .75, .6), (.16, .36, .78), (.62, .74, .88), .95, .85), "country": ((1, .9, .74), 4.2, (-.5, .8, .75), (.15, .36, .8), (.6, .75, .9), .95, .8), "avenueDay": ((1, .92, .8), 4., (-.7, .85, .5), (.16, .38, .8), (.66, .76, .88), 1., .75),
        "taxiDay": ((1, .68, .38), 4.6, (-.75, .42, .62), (.24, .4, .7), (.95, .72, .5), .8, .8), "dawn": ((1, .66, .42), 2.8, (.85, .32, .55), (.3, .42, .66), (.95, .72, .58), .8, 1.2), "dusk": ((1, .5, .3), 1.9, (-.9, .28, .5), (.16, .2, .46), (.9, .5, .42), .6, 1.65),
        "office": ((1, .93, .84), 0, (.3, .8, .6), (.75, .82, .95), (.95, .93, .9), .42, .42), "roomNight": ((1, .8, .6), 0, (.3, .8, .6), (.25, .33, .6), (.4, .42, .6), .22, .9), "gece": ((.55, .68, 1), .5, (-.6, .7, .5), (.01, .018, .05), (.05, .06, .12), .9, .9)}
def gok(w, c1, c2, k, bulut):
    w.use_nodes = True; t = w.node_tree; t.nodes.clear(); n = Nd.__new__(Nd); n.t = t; o = n.n("OutputWorld"); b = n.n("Background"); n.l(b.outputs[0], o.inputs[0]); tc = n.n("TexCoord").outputs["Generated"]; sx = n.n("SeparateXYZ"); n.l(tc, sx.inputs[0]); z = sx.outputs[2]; col = n.mix(n.rng(z, -.02, .55), (*c2, 1), (*c1, 1))
    mp = n.n("Mapping"); n.l(tc, mp.inputs[0]); mp.inputs["Scale"].default_value = (1, 1, 2.6); f = n.noise(mp.outputs[0], 3.1, 9, .58, .35); cl = n.m("MULTIPLY", n.rng(f, .5, .72), n.rng(z, .03, .25)); sh = n.rng(n.noise(mp.outputs[0], 6, 6), .3, .7, .8, 1.08); wh = n.mix(.35, (1, 1, 1, 1), (*c2, 1)); n.l(n.mix(n.m("MULTIPLY", cl, bulut), col, wh), b.inputs[0]); b.inputs[1].default_value = k
def light(ty, name, loc, e, col, **p): L = bpy.data.lights.new(name, ty); L.energy = e; L.color = col; [setattr(L, a, v) for a, v in p.items()]; o = bpy.data.objects.new(name, L); o.location = loc; bpy.context.scene.collection.objects.link(o); return o
def aim(o, at): o.rotation_euler = (V(at) - o.location).to_track_quat("-Z", "Y").to_euler()
def resim_mat(f):
    k = "r" + f
    if k not in MC:
        m = bpy.data.materials.new(k); n = Nd(m); t = n.n("TexImage", image=bpy.data.images.load(str(P / f)), interpolation="Cubic"); n.l(n.n("TexCoord").outputs["UV"], t.inputs[0]); v = n.co(False); a, b = n.noise(v, 9, 8, .68), n.noise(n.co(False, (4, 1, 1)), 14, 7, .7); hs = n.n("HueSaturation"); n.l(t.outputs[0], hs.inputs["Color"]); hs.inputs["Saturation"].default_value = 1.18; hs.inputs["Value"].default_value = .74
        col = n.mix(n.rng(a, .56, .78, 0, .4), hs.outputs[0], (.16, .12, .08, 1)); col = n.mix(n.rng(n.m("ADD", n.m("MULTIPLY", a, .5), n.m("MULTIPLY", b, .5)), .635, .65), col, (.3, .23, .16, 1)); n.set(col=n.mix(n.ao(.05, .2, .8), (.05, .035, .025, 1), col), rough=n.rng(a, .3, .7, .42, .68), normal=n.bump(b, .25, .002)); hafif(m, (.5, .42, .34, 1)); MC[k] = m
    return MC[k]
def ham(d, i):
    a = np.array(d["v"], np.float32).reshape(-1, 5); me = bpy.data.meshes.new(f"ham{i}"); me.from_pydata([(p[0], -p[2], p[1]) for p in a], [], [tuple(d["i"][k:k + 3]) for k in range(0, len(d["i"]), 3)]); u = me.uv_layers.new(); [setattr(u.data[l.index], "uv", (a[l.vertex_index][3], a[l.vertex_index][4])) for l in me.loops]
    for nm, ty in (("tane", "FLOAT_VECTOR"), ("rast", "FLOAT")): me.attributes.new(nm, ty, "POINT")
    if "resim" in d: me.materials.append(resim_mat(d["resim"]))
    else: h = "#" + "".join("%02x" % int(round(255 * (1.055 * max(c, 0) ** (1 / 2.4) - .055 if c > .0031 else c * 12.92))) for c in d["renk"]); c = d["renk"]; sari = c[0] > .7 and c[1] > .4 and c[2] < .1; me.materials.append(special(("taze" if len(a) < 30 else "plastik") if sari else "kumas", "#e0a818" if sari else h))
    return bpy.data.objects.new(me.name, me)
def koy(d, i, ust=None):
    M_ = CV @ mm(d["M"]) @ CI
    if "ham" in d: o = ham(d, i); o.matrix_world = M_; bpy.context.scene.collection.objects.link(o); return o
    return yerlestir(kur(d["esya"], d["boya"]), M_)
def gizle(o, goster=False): o.visible_camera = goster; return o
def golge_kisi(k, C):
    if k["ad"].endswith("@0.01"): return []      # yürüyenin gölgesi kendisiyle gider, başladığı yerde iz kalmasın
    """Karakterin gölgesini ve yansıyan rengini veren, kameraya görünmeyen beden."""
    at = pt(k["yer"]); ad_, _, olc = k["ad"].partition("@"); s = (.94 if ad_ == "gus" else 1.) * float(olc or 1); cl, sk, dk = special("kumas", "#5f6a38"), special("duvarboya", "#e8e2d8"), special("lastik", "#2a2624"); L = []
    for (r, z, sc, m) in ((.17, .88, (1, .62, 1.72), cl), (.285, 1.42, (1, .85, .98), sk), (.30, 1.62, (1, .9, .42), cl)): PARTS.clear(); G["ball"](r * s, at + V((0, 0, z * s)), m, sc); L += PARTS
    for q in (-1, 1): PARTS.clear(); G["tube"]([at + V((q * .07 * s, 0, 0)), at + V((q * .075 * s, 0, .68 * s))], .02, dk, 8, smooth=False); G["ball"](.026, at + V((q * .085, -.02, .03)), dk, (1.5, 1.6, .4)); L += PARTS
    PARTS.clear(); [gizle(o) for o in L]; return L
def yaz(f, img, grid, gx, gy):
    a = np.asarray(img.convert("RGBA"), np.uint16).copy(); a[..., :3] = (a[..., :3] * a[..., 3:] + 127) // 255; a = a.astype(np.uint8); (P / f).write_bytes(struct.pack("<4i", a.shape[1], a.shape[0], gx, gy) + np.asarray(grid, np.float32).tobytes() + a.tobytes())
def motora(p): return (p.x, p.z, -p.y)
def yumusat(GR, K_, gx, gy, s=6):
    """Derinlik ızgarasını yumuşatır: kamera ilerlerken eşya kenarları (lamba, dal) tırtıklanmaz. 1/derinlik üzerinden yapılır, düz zemin ve duvar bozulmaz."""
    from mathutils import Matrix as M_; a = np.array(GR, np.float64); p = np.stack([a[:, 0], -a[:, 2], a[:, 1]], 1); e = np.array(K_.translation); f = -np.array(K_.to_3x3())[:, 2]; v = p - e; z = v @ f; q = (1 / z).reshape(gy, gx); k = np.exp(-.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2); k /= k.sum(); w = 3 * s
    for ax in (0, 1): d = np.pad(q, [(w, w) if i == ax else (0, 0) for i in (0, 1)], mode="reflect", reflect_type="odd"); q = np.apply_along_axis(lambda r: np.convolve(r, k, "valid"), ax, d)
    q = np.maximum(q, 1 / 60.).reshape(-1); n = e + v / z[:, None] / q[:, None]; return [(x, zz, -y) for x, y, zz in n.tolist()]
BV = {}; DUZLEM = {"taksi_on": (0, 0, 1.97), "taksi_yan": (.825, 0, 0), "taksi_tekeri": (0, 0, 0)}     # kartın düzlemi, eşyanın kendi ekseninde (m)
ARABA = ("taksi_arka", "taksi_kabin", "taksi_koltuk", "bebek_koltugu")
ONDE = ("onluk", "cagri_masasi", "mudur_masasi", "okul_sirasi", "ogretmen_masasi", "taksi_on")     # karakterin önünde duran büyük eşya: gölgesini atar, kendi ışığını keser
def bvh(me):
    from mathutils.bvhtree import BVHTree
    if me.name not in BV: n = len(me.vertices); a = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", a); me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", t); BV[me.name] = BVHTree.FromPolygons(a.reshape(-1, 3).tolist(), t.reshape(-1, 3).tolist(), all_triangles=True)
    return BV[me.name]
def dalgalar(ad, s, tur, DO, GR, gx, gy, eye):
    """Denizin kıpırdayan kareleri: yalnız görünen su çizilir (önündeki her şey delik açar), arka plan plakasının derinliğine oturur."""
    for f in P.glob(f"{ad}_d*.*"): f.unlink()
    L = [o for o in s.collection.objects if o.type not in ("LIGHT", "CAMERA") and o != DO and o.visible_camera]; IC = {q for o in L if o.type == "EMPTY" and o.instance_collection for q in o.instance_collection.objects}; eski = s.cycles.samples; s.render.film_transparent = True
    for o in [*L, *IC]: o.is_holdout = True
    f = P / f"{ad}_d.png"; s.render.filepath = str(f); s.render.resolution_percentage = 25; s.cycles.samples = 2; bpy.ops.render.render(write_still=True); a = np.asarray(Image.open(f))[..., 3] > 40; f.unlink(); r = np.flatnonzero(a.mean(1) > .01); s.render.resolution_percentage = 100
    if a.mean() > .006 and len(r):
        j0, j1 = max(0, int(r[0] / a.shape[0] * (gy - 1)) - 1), min(gy - 1, int((r[-1] + 1) / a.shape[0] * (gy - 1)) + 2); s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = 0, 1, 1 - j1 / (gy - 1), 1 - j0 / (gy - 1); s.cycles.samples = max(16, SPP // 3); e = np.array(motora(eye)); g = e + (np.array(GR).reshape(gy, gx, 3)[j0:j1 + 1] - e) * .997
        for i in range(DPOZ): o = deniz(tur, i / DPOZ); me = DO.data; DO.data = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); f = P / f"{ad}_d{i}.png"; s.render.filepath = str(f); bpy.ops.render.render(write_still=True); yaz(f"{ad}_d{i}.bin", Image.open(f), g.reshape(-1, 3), gx, j1 - j0 + 1)
        s.render.use_border = s.render.use_crop_to_border = False
    for o in [*L, *IC]: o.is_holdout = False
    DO.hide_render = True; s.render.film_transparent = False; s.cycles.samples = eski; print("   ", ad, "deniz", round(float(a.mean()), 3), flush=True)
MASAUSTU = ("telefon", "telefon_kapali", "telefon_yatak", "cicek", "kitaplar", "ders_kitabi", "yerkure", "masa_lambasi", "modem", "cay", "saat", "kavanoz", "sehpa", "saksi", "berjer", "ogretmen_masasi", "okul_sirasi", "okul_oturagi", "cagri_masasi", "mudur_masasi", "ofis_koltugu", "su_sebili", "sinif_dolabi", "bank", "cop_kovasi")      # altında yer, masa ya da raf olmalı
IZINLI = {("telefon", "ahize_yatik"), ("telefon_yatak", "ahize_yatakta"), ("cicek", "cerceve"), ("cicek", "tabela"), ("bebek_koltugu", "taksi_kabin"), ("taksi_koltuk", "taksi_arka")}      # bilerek birleşen çiftler
def denetle(ad, J):
    """Çizmeden önce (STYLE 56): küçük eşyalar birbirinin içine girmiş mi, masaüstü eşyanın altı dolu mu? Hata varsa çizim durur."""
    G_, TU = [], []; hata = []
    for kart, L in [(-1, J["duran"])] + list(enumerate(J["elde"])):
        for d in L:
            if "esya" not in d: continue
            C = kur(d["esya"], d["boya"]); o = next((x for x in C.objects if x.type == "MESH"), None)
            if o is None: continue
            M_ = CV @ mm(d["M"]) @ CI; b = bvh(o.data); K = [V(c) for c in o.bound_box]; sc = M_.to_scale(); lo, hi = [min(k[i] for k in K) for i in range(3)], [max(k[i] for k in K) for i in range(3)]; boy = max((hi[i] - lo[i]) * abs(sc[i]) for i in range(3)); G_.append((d["esya"], M_, b, lo, hi, boy, kart, o.data)); TU.append(d.get("tut", 0))
    from mathutils.bvhtree import BVHTree; dun = {}
    def ag(i):
        if i not in dun: n, M_, b, lo, hi, boy, k, me = G_[i]; me.calc_loop_triangles(); dun[i] = BVHTree.FromPolygons([M_ @ v.co for v in me.vertices], [tuple(t.vertices) for t in me.loop_triangles], all_triangles=True)
        return dun[i]
    sabit = [i for i, g in enumerate(G_) if g[6] < 0 or len(J["elde"][g[6]]) > 1 or g[0] in MASAUSTU or TU[i]]; kucuk = [i for i in sabit if G_[i][5] < .95]
    for a_, i in enumerate(kucuk):
        for j in kucuk[a_ + 1:]:
            if {(G_[i][0], G_[j][0]), (G_[j][0], G_[i][0])} & IZINLI: continue
            if G_[i][6] != G_[j][6] and G_[i][0] == G_[j][0]: continue      # aynı eşyanın iki duruşu
            n = len(ag(i).overlap(ag(j)))
            if n > 6: hata.append(f"{G_[i][0]} ile {G_[j][0]} iç içe ({n} üçgen)")
    for i in sabit:
        n, M_, b, lo, hi, boy, k, me = G_[i]
        if n not in MASAUSTU or TU[i]: continue
        t_ = [v.co for v in me.vertices if v.co.z < lo[2] + .03]; tb = min(v.x for v in t_), max(v.x for v in t_), min(v.y for v in t_), max(v.y for v in t_); var = 0     # oturduğu taban
        for fx, fy in ((.5, .5), (.25, .25), (.75, .25), (.25, .75), (.75, .75)):
            p = M_ @ V((tb[0] + (tb[1] - tb[0]) * fx, tb[2] + (tb[3] - tb[2]) * fy, lo[2])); p.z += .03
            if p.z < .06: var += 1; continue
            var += any(j != i and (h := ag(j).ray_cast(p, V((0, 0, -1)), .075))[0] is not None for j in sabit)
        if var < 4: hata.append(f"{n} boşlukta: altının {var}/5 noktası dolu")
    if hata: raise SystemExit(f"Error: DENETİM {ad}: " + "; ".join(hata))
def sokak_f():
    import sokak; return sokak.ORTAK_F
def akis(ad, s, SO, yol, ON, top, K_, kam, tx, ty, gece):
    """Arka katman: sokağın her karesi, yarı çözünürlükte (odak arabada, sokak zaten bulanık). <çekim>_s000.bin ...
    Sabit hızla giden ya da duran çekimler tek bir uzun sokak çekimini paylaşır (plaka/ortak_<gece|gun><hız>/): her çekim başka yerinden başlar, kare kendi kamerasının bakışına çevrilir. Hızı değişen çekim kendi karelerini çizer."""
    for f in P.glob(f"{ad}_s[0-9]*"): f.unlink()
    sn = next(float(l.split()[1]) for l in next(P.parent.glob("*_timing.txt")).read_text().splitlines() if l.split()[:1] == [ad]); n = min(len(yol), round(sn * 30) + 1); n = min(n, int(os.environ.get("AKIS", n))); hiz = (yol[1] - yol[0]) * 30; esit = all(abs(yol[i] - yol[0] - hiz * i / 30) < 1e-3 for i in range(len(yol)))
    [setattr(o, "hide_render", False) for o in SO.o + SO.isik]; SO.goster(True); [setattr(o, "hide_render", True) for o in ON]; [setattr(o, "hide_render", False) or setattr(o, "visible_camera", True) for o in top]; PR = [o for o in s.collection.objects if o.type == "LIGHT" and o.data.name.startswith(("projektor", "tavanlamba"))]; [setattr(o, "hide_render", True) for o in PR]
    c = s.cycles; kd = kam.data; eski = c.samples, s.render.resolution_percentage, s.view_settings.exposure, c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.use_light_tree, kd.angle_y, kd.dof.focus_distance, s.render.resolution_x, s.render.resolution_y; s.render.film_transparent = False; c.samples = 12 if HIZLI else 22; c.use_denoising = True; c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 3, 1, 1; c.use_light_tree = False; s.view_settings.exposure = ISIK["gece" if gece else "cityDay"][6] + (1.15 if gece else .35); g = [motora(K_ @ V(((2 * a - 1) * tx * 60, (2 * b - 1) * ty * 60, -60))) for b in (1, 0) for a in (0, 1)]; t0 = time.time(); OW, OH = (270, 480) if HIZLI else (560, 996)
    if esit:
        D = P / f"ortak_{'gece' if gece else 'gun'}{round(hiz * 10)}{'h' if HIZLI else ''}"; D.mkdir(exist_ok=True); f0 = sum(map(ord, ad)) * 7 % max(1, sokak_f() - n); K2 = Matrix.Translation((.05, -2.5, 1.5)) @ Euler((math.radians(88), 0, 0)).to_matrix().to_4x4(); FY = math.radians(80); kd.angle_y = FY; kd.dof.focus_distance = 2.5; s.render.resolution_x, s.render.resolution_y = (360, 640) if HIZLI else (648, 1152); s.render.resolution_percentage = 100; cizilen = 0
        for i in range(f0, f0 + n):
            f = D / f"{i:03d}.png"; kilit = D / f"{i:03d}.kilit"
            if f.exists(): continue
            try: os.close(os.open(kilit, os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            d = hiz * i / 30; SO.kare(i / 30, d); kam.matrix_world = Matrix.Translation((0, -d, 0)) @ K2; s.render.filepath = str(D / f"{i:03d}_.png"); bpy.ops.render.render(write_still=True); (D / f"{i:03d}_.png").rename(f); kilit.unlink(); cizilen += 1
        uy, ux = np.mgrid[0:OH, 0:OW]; r = np.stack([((ux + .5) / OW * 2 - 1) * tx, (1 - (uy + .5) / OH * 2) * ty, -np.ones_like(ux, float)], -1) @ np.array((K2.to_3x3().inverted() @ K_.to_3x3()).transposed()); T = math.tan(FY / 2); U, W2 = r[..., 0] / -r[..., 2] / (T * W / H), r[..., 1] / -r[..., 2] / T
        for k, i in enumerate(range(f0, f0 + n)):
            f = D / f"{i:03d}.png"; bek = time.time()
            while not f.exists():
                time.sleep(1)
                if time.time() - bek > 900: raise SystemExit(f"Error: ortak sokak karesi gelmedi: {f}")
            a = np.asarray(Image.open(f).convert("RGB"), np.float32); h_, w_ = a.shape[:2]; X = np.clip((U + 1) / 2 * w_ - .5, 0, w_ - 1.001); Y = np.clip((1 - W2) / 2 * h_ - .5, 0, h_ - 1.001); x0, y0 = X.astype(int), Y.astype(int); fx, fy = (X - x0)[..., None], (Y - y0)[..., None]; b = (a[y0, x0] * (1 - fx) + a[y0, x0 + 1] * fx) * (1 - fy) + (a[y0 + 1, x0] * (1 - fx) + a[y0 + 1, x0 + 1] * fx) * fy; yaz(f"{ad}_s{k:03d}.bin", Image.fromarray(b.astype(np.uint8)), g, 2, 2)
        print("   ", ad, "ortak sokak", n, "kare,", cizilen, "yeni", round(time.time() - t0), "sn", flush=True)
    else:
        s.render.resolution_x, s.render.resolution_y = OW, OH; s.render.resolution_percentage = 100
        for i in range(n): d = yol[i] - yol[0]; SO.kare(i / 30, d); kam.matrix_world = Matrix.Translation((0, -d, 0)) @ K_; f = P / f"{ad}_s.png"; s.render.filepath = str(f); bpy.ops.render.render(write_still=True); yaz(f"{ad}_s{i:03d}.bin", Image.open(f), g, 2, 2)
        print("   ", ad, "sokak", n, "kare", round(time.time() - t0), "sn", flush=True)
    c.samples, s.render.resolution_percentage, s.view_settings.exposure, c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.use_light_tree, kd.angle_y, kd.dof.focus_distance, s.render.resolution_x, s.render.resolution_y = eski
    kam.matrix_world = K_; SO.kare(0, 0); [setattr(o, "hide_render", False) for o in ON + PR]; SO.goster(False); [setattr(o, "visible_camera", False) for o in top]
def cek(ad):
    t0 = time.time(); tk = lambda a: print('   ', ad, a, round(time.time() - t0, 1), flush=True); J = json.loads((P / f"{ad}.json").read_text()); s = bpy.context.scene
    for o in list(s.collection.objects): bpy.data.objects.remove(o)
    DU, EE = [d.get("esya") for d in J["duran"]], [d.get("esya") for e in J["elde"] for d in e]; KAB = "taksi_arka" in DU or "taksi_kabin" in DU; SOK = KAB and bool(J.get("yol")); taksi_ek = 0 if J["isik"] != "night" else (.45 if "taksi_on" in EE else .75) if KAB else (.75 if "taksi_yan" in EE else .25) if "cadde" in DU else 0     # gece taksi sahneleri: ortalama parlaklık 0,40 altına inmesin
    s = motor(W, H, SPP, .04); s.render.use_persistent_data = True; dis = any(d.get("esya") in ("kisla", "berber_cephe", "ahsap_evler", "dag_yolu", "tugla_evler", "melas_deposu", "sahil", "guverte", "cadde", "yemekhane") for d in J["duran"]) or SOK; eski = any(d.get("esya") in ("ahsap_evler", "dag_yolu", "tugla_evler", "melas_deposu", "sahil", "guverte") for d in J["duran"]); ayna = any(d.get("esya") == "berber_aynasi" for d in J["duran"]); gece = J["isik"] in ("night", "street") and dis; sun, se, sd, c1, c2, sk, ex = ISIK["gece" if gece else J["isik"]]
    if SOK and not gece: sd = (-.16, .80, .62); ex += .35     # güneş sokağın boyuna vurur, evler taksiyi gölgelemesin
    s.view_settings.exposure = ex + (({"cityDay": .6, "taxiDay": .6, "dusk": 1.25, "night": .8}.get(J["isik"], 0) if eski else 0) + (.7 if any(d.get("esya") == "meclis_duvari" for d in J["duran"]) else 0) + taksi_ek)
    w = s.world or bpy.data.worlds.new("w"); s.world = w; gok(w, c1, c2, sk, .85 if dis and not gece else 0)
    if SOK:     # giden araba: çevresinde akan sokak (sokak.py)
        import sokak; yol = J["yol"]; SO = sokak.Sokak(kur, yerlestir, gece, 40., (yol[1] - yol[0]) * 30)
    KO = [(d, koy(d, i)) for i, d in enumerate(J["duran"])]; DEN = next((d["esya"] for d in J["duran"] if d.get("esya") in DENIZ), None); DO = deniz(DEN) if DEN else None; DO and s.collection.objects.link(DO)
    if dis and not any(d.get("esya") in ("sahil", "guverte") for d in J["duran"]):      # deniz setlerinde alt toprak yok, denizi örterdi
        r = random.Random(3); PARTS.clear(); G["rbox"]((120, 90, .1), (0, 20, -.16), special("toprak", "#5a4a30"), 0); L = list(PARTS); PARTS.clear(); lf = [dusen(i) for i in range(4)]
        for i in range(0 if eski or SOK or any(d.get("esya") == "cadde" for d in J["duran"]) else 70): x, y = r.uniform(-6, 6), r.uniform(.6, 7); o = bpy.data.objects.new("yaprak", r.choice(lf)); o.matrix_world = Matrix.Translation((x, y, .006)) @ Euler((r.uniform(-.25, .25), r.uniform(-.25, .25), r.uniform(0, 6))).to_matrix().to_4x4() @ Matrix.Scale(r.uniform(.7, 1.2), 4); s.collection.objects.link(o)
    if se: o = light("SUN", "gunes", (0, 0, 9), se, sun, angle=.018); o.rotation_euler = pt(sd).to_track_quat("Z", "Y").to_euler()
    if not dis:
        g = J["isik"] == "roomNight"; o = light("AREA", "pencere", (-3.4, -3.4, 4.2), 60 if g else 420, (.55, .66, 1) if g else (1, .95, .88), size=.7); aim(o, (.2, .6, .9)); o = light("AREA", "dolgu", (3.2, -4.6, 2.6), 60 if g else 90, (1, .78, .55) if g else (.8, .88, 1), size=3.); aim(o, (0, .8, 1)); light("POINT", "ampul", (.35, 1.3, 3.4), 150 if g else 50, (1, .74, .45), shadow_soft_size=.1)
    if (J["isik"] == "dusk" or gece) and not eski and not SOK:
        for x in (-5.6, 3.55): light("POINT", "sokak", (x, 6.2, 3.27), 130, (1, .68, .36), shadow_soft_size=.12)
        light("POINT", "kapi", (1.04, 6.9, 2.5), 60, (1, .68, .36), shadow_soft_size=.1)
    if J["isik"] == "dusk":
        for d in J["duran"]:
            if d.get("esya") == "berber_cephe": [light("POINT", "tabela", pt((d["M"][12] + x, 3.8, d["M"][14] + .62)), 45, (1, .68, .36), shadow_soft_size=.07) for x in (-1.75, .85)]
    for d in J["duran"] + [d for e in J["elde"] for d in e]:      # masa lambası gerçekten aydınlatır
        if d.get("esya") == "masa_lambasi": q = CV @ mm(d["M"]) @ CI; light("POINT", "masa", q @ V((-.13, 0, .30)), 16, (1, .70, .38), shadow_soft_size=.04)
    if gece:
        for l in J["lambalar"]: light("POINT", "lamba", pt(l["yer"]), 38 * l["k"], l["renk"][:3], shadow_soft_size=.07)
    if gece and KAB: o = light("AREA", "tavanlamba", (0, .25, 1.72), 26 if "taksi_on" not in EE else 20, (1, .80, .58), size=.7); aim(o, (0, .35, .8)); o.visible_glossy = False     # taksinin tavan lambası
    if gece: o = light("AREA", "projektor", (-2.5, -5, 4.2), 120 if eski else 55 if KAB else 200 if any(d.get("esya") == "cadde" for d in J["duran"]) else 340, (.62, .74, 1) if eski else (1, .84, .62), size=1.2); aim(o, (0, .5, .9))
    if any(d.get('esya') == 'melas_dalgasi' for e in J['elde'] for d in e) and -pt(J['kamera'][12:15]).y > 3.55 and any(d.get('esya') == 'tugla_evler' for d in J['duran']):     # gölgeli caddede dalgaya önden gök ışığı
        for y_, e_ in ((-1.5, 260), (6, 340)): o = light("AREA", "dalga", (0, y_, 5.6), e_, (1, .93, .84), size=3.5); aim(o, (0, y_ + 7, 1))
    K_ = CV @ mm(J["kamera"]); kd = bpy.data.cameras.new("k"); kd.sensor_fit = "VERTICAL"; kd.angle_y = math.radians(J["fov"] + PAY); kd.clip_end = 2000 if DEN else 400; kd.clip_start = .05; kam = bpy.data.objects.new("k", kd); kam.matrix_world = K_; s.collection.objects.link(kam); s.camera = kam; kd.dof.use_dof = True; kd.dof.focus_distance = (-K_.translation.y + .1 if -K_.translation.y > 1.3 or not J["kisiler"] else max(.4, -K_.translation.y - J["kisiler"][0]["yer"][2] + .1)) if J["kisiler"] or not J["elde"] else abs(-K_.translation.y - J["elde"][0][0]["M"][14]); kd.dof.aperture_fstop = 1.6
    tk('kuruldu')
    # derinlik ızgarası (gölge bedenleri ve eldeki eşyalar yokken)
    bpy.context.view_layer.update(); gx, gy = 181, 321; ty = math.tan(kd.angle_y / 2); tx = ty * W / H; R3 = K_.to_3x3(); eye = K_.translation; GR = []; T_ = []; AYRI = SOK     # giden araba: araba ön katman, akan sokak arka katman (kare kare)
    for d, o in KO:
        if AYRI and d.get("esya") not in ARABA: continue
        if d.get("esya") in ("agac", "cimen", "kenar_tasi"): continue
        q = [x for x in o.instance_collection.objects if x.type == "MESH"][-1 if not d.get("esya", "").startswith(("kedi_", "domuz_")) else 0] if o.type == "EMPTY" else o; T_.append((bvh(q.data), o.matrix_world.copy(), o.matrix_world.inverted()))
    for j in range(gy):
        for i in range(gx):
            d = (R3 @ V(((2 * i / (gx - 1) - 1) * tx, (1 - 2 * j / (gy - 1)) * ty, -1))).normalized(); en, yer = (5.5, eye + d * 5.5) if AYRI else (60., eye + d * 60)
            if not AYRI and d.z < -1e-4 and (zd := -eye.z / d.z) < en: en, yer = zd, eye + d * zd
            for b_, m_, mi in T_:
                h = b_.ray_cast(mi @ eye, mi.to_3x3() @ d)[0]
                if h and (l := ((w_ := m_ @ h) - eye).length) < en: en, yer = l, w_
            GR.append(motora(yer))
    GR = yumusat(GR, K_, gx, gy)
    if not J["kisiler"] and not J["elde"]: kd.dof.focus_distance = max(.3, (V((GR[gy // 2 * gx + gx // 2][0], -GR[gy // 2 * gx + gx // 2][2], GR[gy // 2 * gx + gx // 2][1])) - eye).length)      # boş çekimde odak karenin ortasında
    tk('derinlik'); EL = []; OTURAN = []
    for e in J["elde"]: EL.append([koy(d, 900 + i) for i, d in enumerate(e)])
    for L in EL: [gizle(o) for o in L]
    DAL = [e[0].get("esya") == "melas_dalgasi" for e in J["elde"]]; [setattr(o, "hide_render", True) for L, d_ in zip(EL, DAL) if d_ for o in L]
    if len(EL) > 2:     # kelebeğin beş duruşundan biri gölge atsın, kalanı atmasın
        for L, e in list(zip(EL, J["elde"]))[-4:]: e[0].get("esya") in ONDE or [setattr(o, "visible_shadow", False) for o in L]
    if KAB:     # arabada oturanlar: koltuğa düşen gölge için alçak gövde ve baş
        for k in J["kisiler"]:
            b_ = k["ad"].startswith("max"); PARTS.clear(); at = pt((k["yer"][0], 0, k["yer"][2])); G["ball"](.085 if b_ else .14, at + V((0, 0, .98 if b_ else .93)), special("kumas", "#6a7a70"), (1, .5, 1.1 if b_ else 1.4)); G["ball"](.15 if b_ else .22, at + V((0, 0, 1.17 if b_ else 1.43)), special("duvarboya", "#e8e2d8"), (1, .5, 1)); [gizle(o) for o in PARTS]; OTURAN += PARTS; PARTS.clear()
    for k in [] if KAB else [k for k in J["kisiler"] if "taksi_yan" not in EE or k["yer"][1] >= 0]:     # geçen arabadakilerin yola düşen ayak gölgesi olmasın
       
        for o in golge_kisi(k, s):
            ayna and setattr(o, "visible_glossy", False)     # gölge bedeni aynada görünmesin
            if k["yer"][1] < 0: OTURAN.append(o)
    s.render.film_transparent = False; f = P / f"{ad}.png"; s.render.filepath = str(f); bpy.ops.render.render(write_still=True); im_ = Image.open(f); (P / f"{ad}_u.bin").unlink(missing_ok=True)
    if AYRI:
        [setattr(o, "hide_render", True) for o in SO.o + SO.isik]; ON = [o for o in s.collection.objects if o.type in ("MESH", "EMPTY") and o not in SO.o]; top = [o for o in ON if o.name.startswith("p") and o.type == "MESH" and max(o.dimensions) > 60]; [setattr(o, "visible_camera", False) for o in top]; s.render.film_transparent = True; s.cycles.samples = 32; s.cycles.use_denoising = False; fm = P / f"{ad}_m.png"; s.render.filepath = str(fm); bpy.ops.render.render(write_still=True); s.cycles.use_denoising = True
        akis(ad, s, SO, J["yol"], ON, top, K_, kam, tx, ty, gece); im_ = im_.convert("RGB"); im_.putalpha(Image.open(fm).convert("RGBA").getchannel("A"))
    yaz(f"{ad}.bin", im_, GR, gx, gy); t1 = time.time(); DEN and not (HIZLI and os.environ.get("DENIZSIZ")) and dalgalar(ad, s, DEN, DO, GR, gx, gy, eye)
    # eldeki eşyalar tek tek, aynı ışıkta
    hep = [o for o in s.collection.objects if o.type in ("MESH", "EMPTY")]; [gizle(o) for o in hep]; s.render.film_transparent = True; iv = K_.inverted(); s.cycles.samples = SPP * 2
    for o in OTURAN: o.hide_render = True     # oturanın gölge bedeni üstündeki önlüğün yakasını karartmasın
    def kutu(o):
        P_ = [o.matrix_world @ ((q.matrix_world if o.type == "EMPTY" else Matrix()) @ V(c)) for q in (o.instance_collection.objects if o.type == "EMPTY" else [o]) for c in q.bound_box]; return [(min(p[i] for p in P_), max(p[i] for p in P_)) for i in range(3)]
    KT = [[kutu(o) for o in L] for L in EL]; ONL = [e[0].get("esya") in ONDE for e in J["elde"]]; deg = lambda a, b: all(x[0] < y[1] and y[0] < x[1] for x, y in zip(a, b))
    YANZ = 0
    for n, L in enumerate(EL):
        for m_, M2 in enumerate(EL):      # aynı yerde duran öbür duruşlar (açık/kapalı makas, dönen baş) ışığı kesmesin
            es_ = lambda q: (J["elde"][q][0].get("esya"), J["elde"][q][0]["M"]); ic = m_ != n and DAL[m_] or m_ != n and es_(n) == es_(m_) or m_ != n and not ONL[n] and not ONL[m_] and any(deg(a, b) for a in KT[m_] for b in KT[n])
            for o in M2: o.hide_render = ic
        bpy.context.view_layer.update(); pts = []
        for o in L:
            for q in (o.instance_collection.objects if o.type == "EMPTY" else [o]): mw = o.matrix_world @ (q.matrix_world if o.type == "EMPTY" else Matrix()); pts += [iv @ (mw @ V(c)) for c in q.bound_box]
        u = [(-p.x / p.z / tx + 1) / 2 for p in pts]; v = [(-p.y / p.z / ty + 1) / 2 for p in pts]; m_ = .012; u0, u1, v0, v1 = max(0, min(u) - m_), min(1, max(u) + m_), max(0, min(v) - m_), min(1, max(v) + m_)
        KAT = 1.
        if J["elde"][n][0].get("esya") in ("taksi", "taksi_ic", "taksi_yan", "taksi_tekeri"):      # kadrajdan geçen araba: kadraj dışı da çizilir
            KAT = min(3.2, max(1., *(2 * abs(q - .5) + .03 for q in (min(u), max(u), min(v), max(v))))); u, v = [.5 + (q - .5) / KAT for q in u], [.5 + (q - .5) / KAT for q in v]; u0, u1, v0, v1 = max(0, min(u) - m_), min(1, max(u) + m_), max(0, min(v) - m_), min(1, max(v) + m_)
        kd.angle_y = 2 * math.atan(ty * KAT); s.render.resolution_x, s.render.resolution_y = round(W * KAT), round(H * KAT)
        if u1 - u0 < .01 or v1 - v0 < .01: u0, u1, v0, v1 = .4, .6, .4, .6
        [gizle(o, True) for o in L]; s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = u0, u1, v0, v1; buyuk = (u1 - u0) * (v1 - v0) * KAT ** 2 > .18; s.cycles.samples = SPP if buyuk else SPP * 2; s.render.resolution_percentage = 100 if HIZLI or buyuk else 140; f = P / f"{ad}_e{n}.png"; s.render.filepath = str(f); bpy.ops.render.render(write_still=True); [gizle(o) for o in L]; im = Image.open(f)
        pw, ph = round(s.render.resolution_x * s.render.resolution_percentage / 100), round(s.render.resolution_y * s.render.resolution_percentage / 100); a0, b0 = int(u0 * pw) / pw, int(v0 * ph) / ph; a1, b1 = a0 + im.width / pw, b0 + im.height / ph; z = -(iv @ (CV @ (mm(J["elde"][n][0]["M"]) @ V(DUZLEM.get(J["elde"][n][0].get("esya"), (0, 0, 0))).to_4d())).to_3d()).z
        if J["elde"][n][0].get("esya") == "taksi_tekeri" and YANZ: z = YANZ - .045     # teker kartı gövde kartının hemen önünde, ona paralel: gövdeyi kesmez, çamurluktan kaymaz
        if J["elde"][n][0].get("esya") == "taksi_yan": YANZ = z
        if DAL[n] or J["elde"][n][0].get("esya", "").startswith(("kedi_", "domuz_")): z = max(.5, min(-p.z for p in pts) - .1)     # dalganın eteği, hayvanın öndeki patisi zemine gömülmesin: kart en öndeki noktada durur
        yaz(f"{ad}_e{n}.bin", im, [motora(K_ @ V(((2 * a - 1) * tx * KAT * z, (2 * b - 1) * ty * KAT * z, -z))) for b in (b1, b0) for a in (a0, a1)], 2, 2)
    s.render.use_border = s.render.use_crop_to_border = False; s.render.resolution_percentage = 100; s.render.resolution_x, s.render.resolution_y = W, H; print("PLAKA", ad, "plan", round(t1 - t0), "sn, toplam", round(time.time() - t0), "sn", flush=True)
def dusen(i):
    r = random.Random(i); vs, fs, ra = [], [], []; leaf(vs, fs, ra, V((0, 0, .004)), V((0, 1, .05)).normalized(), V((.2, 0, 1)).normalized(), .09, .05, r); return raw(f"dusen{i}", vs, fs, special("yaprak", ("#a8742c", "#8a5a24", "#b8902f", "#6f6a2c")[i]), ra)
temiz(); bpy.context.scene.world = None
for a in SHOTS:      # önce bütün eşyalar boş sahnede kurulur (dolu sahnede kurmak çok yavaş)
    J = json.loads((P / f"{a}.json").read_text()); [kur(d["esya"], d["boya"]) for d in J["duran"] + [d for e in J["elde"] for d in e] if "esya" in d]
    if J.get("yol"): import sokak; sokak.hazirla(kur)
if "--denetle" in sys.argv:      # sahne.py plaka çekim... --denetle : yalnız denetim, çizim yok
    kotu = 0
    for a in SHOTS:
        try: denetle(a, json.loads((P / f"{a}.json").read_text()))
        except SystemExit as e: kotu += 1; print(e, flush=True)
    print(f"DENETİM: {len(SHOTS)} çekim, {kotu} hatalı", flush=True); sys.exit(0)
for a in SHOTS: denetle(a, json.loads((P / f"{a}.json").read_text()))
print("KURULUM", flush=True)
for a in SHOTS: cek(a)
