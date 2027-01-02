# Eşya kütüphanesi: her eşya Blender'da modellenir, blend/ içine kaynak, model/ içine motorun okuduğu dosya yazılır.
# Çalıştırma:  blender -b -P esyalar.py            (hepsi)
#              blender -b -P esyalar.py -- kova cam (yalnız bunlar)
# Ölçü metre. Blender'da z yukarı, ön yüz -y. Dışa aktarımda motorun eksenine çevrilir (y yukarı, ön +z).
import bpy, bmesh, math, random, struct, sys, pathlib
from mathutils import Vector as V, Matrix, Euler, noise
HERE = pathlib.Path(__file__).resolve().parent; PI = math.pi
M = {}
def mat(col, rough=.92, metal=0, env=0, emit=0, two=0):
    k = f"{col}|{rough}|{metal}|{env}|{emit}|{two}"
    if k not in M or M[k].name not in bpy.data.materials:
        m = bpy.data.materials.new(k); r, g, b = (int(col[i:i+2], 16) / 255 for i in (1, 3, 5)); m.diffuse_color = (r ** 2.2, g ** 2.2, b ** 2.2, 1); m["k"] = k; M[k] = m
    return M[k]
def ob(me, m, loc=(0, 0, 0), rot=(0, 0, 0), crease=38):
    o = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; me.materials.clear(); me.materials.append(m)
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(crease); return o
def fix(bm): bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); return me
def lathe(pts, m, loc=(0, 0, 0), rot=(0, 0, 0), seg=48, wob=None, crease=38, close=False):
    """Profil (yarıçap, yükseklik) z ekseni çevresinde döner. close: profil kapalı halka. wob(a, r, z) yarıçapı oynatır."""
    bm = bmesh.new(); R = []
    for r, z in pts:
        if r < 1e-6: R.append([bm.verts.new((0, 0, z))]); continue
        R.append([bm.verts.new((math.cos(a) * q, math.sin(a) * q, z)) for a in [2 * PI * i / seg for i in range(seg)] for q in [wob(a, r, z) if wob else r]])
    P = list(zip(R, R[1:])) + ([(R[-1], R[0])] if close else [])
    for A, B in P:
        for i in range(seg):
            j = (i + 1) % seg
            f = [A[i % len(A)], A[j % len(A)], B[j % len(B)], B[i % len(B)]]; f = list(dict.fromkeys(f))
            if len(f) > 2: bm.faces.new(f)
    return ob(fix(bm), m, loc, rot, crease)
def rbox(size, loc, m, b=.01, rot=(0, 0, 0), seg=3, bend=None, cuts=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if b > 0: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(b, min(size) * .49), segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
    if cuts: bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > max(size) * .5], cuts=cuts, use_grid_fill=True)
    if bend:
        for v in bm.verts: v.co = V(bend(v.co))
    return ob(fix(bm), m, loc, rot)
def tube(pts, r, m, seg=10, closed=False, res=6, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True):
    c = bpy.data.curves.new("c", 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = max(1, seg // 4); c.use_fill_caps = True; c.resolution_u = res
    s = c.splines.new('BEZIER' if smooth else 'POLY'); P = s.bezier_points if smooth else s.points; P.add(len(pts) - 1)
    for p, q in zip(P, pts):
        if smooth: p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
        else: p.co = (*q, 1)
    s.use_cyclic_u = closed; t = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(t); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
    bm = bmesh.new(); bm.from_mesh(me); return ob(fix(bm), m, loc, rot)
def ring(R, r, m, loc=(0, 0, 0), rot=(0, 0, 0), seg=40, rs=10): return lathe([(R + r * math.cos(a), r * math.sin(a)) for a in [2 * PI * i / rs for i in range(rs)]], m, loc, rot, seg, close=True, crease=180)
def ball(r, loc, m, s=(1, 1, 1), sub=3, amp=0, f=3, rot=(0, 0, 0), seed=0):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts:
        k = 1 + amp * noise.noise(v.co * f + V((seed * 7.3, seed, 0))); v.co = V((v.co.x * r * s[0] * k, v.co.y * r * s[1] * k, v.co.z * r * s[2] * k))
    return ob(fix(bm), m, loc, rot, 180)
def loft(rings, m, caps=True, crease=38, loc=(0, 0, 0), rot=(0, 0, 0)):
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]; n = len(R[0])
    for A, B in zip(R, R[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
    if caps: bm.faces.new(R[0]); bm.faces.new(R[-1])
    return ob(fix(bm), m, loc, rot, crease)
def pillow(size, loc, m, puff=.5, rot=(0, 0, 0), wr=.012, seed=1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=11, use_grid_fill=True)
    for v in bm.verts:
        x, y, z = v.co; k = (1 - abs(x) ** 3.2) * (1 - abs(y) ** 3.2); t = max(k, 0) ** puff; c = 1 - .06 * (1 - abs(y)) * (abs(x) > .9) - .0
        v.co = V((x * size[0] / 2 * c, y * size[1] / 2 * (1 - .05 * (1 - abs(x))), z * (size[2] / 2 * t + .004) + wr * t * noise.noise(V((x * 2.4, y * 2.4, seed)))))
    return ob(fix(bm), m, loc, rot, 180)
def prism(poly, d, m, loc=(0, 0, 0), rot=(0, 0, 0), b=0):
    """xz düzleminde çokgen, y yönünde d kalınlık."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, -d / 2, z)) for x, z in poly]); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, d, 0), verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)])
    if b: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=b, segments=2, affect='EDGES', clamp_overlap=True)
    return ob(fix(bm), m, loc, rot)
def bolt(loc, m, r=.012, axis='y'): return lathe([(0, r * .7), (r * .55, r * .62), (r, r * .15), (r, 0), (0, 0)], m, loc, (PI / 2, 0, 0) if axis == 'y' else (0, 0, 0), 14)
arc = lambda R, a0, a1, n, f: [f(R * math.cos(a0 + (a1 - a0) * i / n), R * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

# ------------------------------------------------------------------ eşyalar
def kova():
    red, dark, pale = mat("#e0382b", .55), mat("#a81f18", .6), mat("#f2c4ae", .9); st, wood = mat("#c9ced2", .35, 0, .3), mat("#c98a4a")
    w = lambda a, r, z: r * (1 + .012 * math.sin(3 * a + 1) * (z > 0))
    lathe([(0, -.16), (.135, -.16), (.146, -.155), (.148, -.14), (.152, -.13), (.166, -.02), (.172, -.015), (.173, 0), (.169, .005), (.180, .085), (.186, .09), (.187, .103), (.183, .108), (.188, .15)], red, seg=64, wob=w)
    lathe([(.188, .15), (.194, .149), (.199, .155), (.198, .164), (.190, .168), (.182, .164), (.181, .155)], st, seg=64, wob=w)
    lathe([(.181, .155), (.163, 0), (.142, -.145), (.13, -.15), (0, -.15)], pale, seg=64, wob=w)
    lathe([(.150, -.158), (.153, -.15), (.151, -.14), (.147, -.14)], dark, seg=64)
    for s in (-1, 1): rbox((.014, .05, .06), (s * .19, 0, .118), st, .006); bolt((s * .2, 0, .118), dark, .012).rotation_euler = (0, s * PI / 2, 0); ring(.012, .0045, st, (s * .2, 0, .135), (PI / 2, 0, 0), 16, 8)
    tube([(-.2, 0, .135), (-.198, 0, .2), (-.15, 0, .285), (-.06, 0, .335), (.06, 0, .335), (.15, 0, .285), (.198, 0, .2), (.2, 0, .135)], .0065, st, 10)
    lathe([(0, -.06), (.014, -.06), (.018, -.054), (.0155, -.03), (.0165, 0), (.0155, .03), (.018, .054), (.014, .06), (0, .06)], wood, (0, 0, .34), (0, PI / 2, 0), 20)
def cam():
    bark, barkd, cut = mat("#8a5230"), mat("#6b3c22"), mat("#d9a866"); g = [mat("#2c7a3c"), mat("#348a44"), mat("#3f9a4c"), mat("#4aa955"), mat("#58b85f")]; rnd = random.Random(4)
    def w(a, r, z): return r * (1 + .07 * math.sin(9 * a + z * 3) + .05 * math.sin(17 * a - z * 5) + .55 * max(0, .16 - z) / .16 * (.55 + .45 * math.cos(5 * a)))
    lathe([(0, 0), (.11, 0), (.106, .06), (.1, .16), (.096, .5), (.092, 1), (.088, 1.5), (.08, 2.1), (.07, 2.7), (.05, 3.4), (0, 3.45)], bark, seg=54, wob=w, crease=60)
    for i in range(16):   # kabuk çatlakları
        a = rnd.uniform(0, 2 * PI); z = rnd.uniform(.25, 2.1); r = .098 - .008 * z; L = rnd.uniform(.08, .2); tube([(math.cos(a + q * .12) * r, math.sin(a + q * .12) * r, z + L * q) for q in (-.5, 0, .5)], .006, barkd, 6)
    for a, z in ((2.6, 1.62), (5.4, 1.9)):   # kesik dal
        d = V((math.cos(a), math.sin(a), .25)); p = d * .07 + V((0, 0, z)); q = d * .2 + V((0, 0, z)); tube([p, (p + q) / 2, q], .026, bark, 10); ball(.024, q, cut, (1, 1, 1), 2)
    for t in range(6):    # dal katları: uçları sarkan, tırtıklı etekler
        R = .98 - .145 * t; z0 = 2.34 + .4 * t; H = .62 - .035 * t; n = 13 - t; ph = rnd.uniform(0, 6); seg = n * 8
        jit = [rnd.uniform(.86, 1.08) for _ in range(n)]
        def skirt(k, lift, inner):
            bm = bmesh.new(); rows = []
            for s in range(9):
                u = s / 8; row = []
                for i in range(seg):
                    a = 2 * PI * i / seg; lob = abs(math.sin(a * n / 2 + ph)); tip = lob ** .7; j = jit[int((a * n / 2 + ph) / PI) % n]
                    r = R * u ** .82 * (1 + u * u * (.2 * tip * j - .16)) * k; z = z0 + H * (1 - u) ** 1.15 - .13 * u * u * tip * j + .035 * u * math.sin(a * 3 + ph) + lift
                    row.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)) if u > 0 else None)
                rows.append(row)
            top = bm.verts.new((0, 0, z0 + H + lift))
            for A, B in zip(rows, rows[1:]):
                for i in range(seg):
                    j = (i + 1) % seg; bm.faces.new((top, B[i], B[j])) if A[0] is None else bm.faces.new((A[i], B[i], B[j], A[j]))
            if inner:
                c = bm.verts.new((0, 0, z0 + .16)); E = rows[-1]
                for i in range(seg): bm.faces.new((c, E[(i + 1) % seg], E[i]))
            return ob(fix(bm), g[min(t, 4)] if inner else g[min(t + 1, 4)], (0, 0, 0), (0, 0, 0), 55)
        skirt(1, 0, True); o = skirt(.66, .05, True); o.data.materials[0] = g[min(t + 1, 4)]
def kozalak():
    a1, a2, st = mat("#8a5230"), mat("#b8743f"), mat("#5f3a20"); ball(.055, (0, 0, 0), st, (1, 1, 1.5), 2)
    for r in range(9):
        u = r / 8; z = -.085 + .165 * u; R = .066 * math.sin(PI * (.16 + .8 * u)) ** .8; n = 9 if r < 7 else 6
        for i in range(n):
            a = 2 * PI * (i + .5 * (r % 2)) / n; o = ball(.024 - .006 * u, (math.cos(a) * R, math.sin(a) * R, z), a2 if (i + r) % 3 else a1, (1.05, .95, .42), 1, rot=(0, -.75 + .5 * u, a))
    tube([(0, 0, .08), (.004, 0, .1), (.012, 0, .115)], .009, st, 8)
def bot():
    blk, blk2, sole, tan, gold, lace, shine, inn = mat("#262a34", .16, 0, .5), mat("#343a48", .2, 0, .5), mat("#7a4a2a"), mat("#c98f5a"), mat("#e8b93a", .35, 0, .3), mat("#f0d9a0"), mat("#ffffff", .9, 0, 0, .9), mat("#5a3a2a", .9, 0, 0, 0, 1)
    Z = [(.0, .186, .152, .088), (.03, .19, .155, .092), (.065, .186, .152, .092), (.095, .166, .146, .088), (.12, .118, .14, .084), (.145, .082, .134, .08), (.175, .066, .128, .077), (.22, .064, .125, .078), (.28, .07, .128, .082), (.335, .077, .134, .087), (.355, .079, .136, .089)]   # yükseklik, ön uç, arka uç, yarı genişlik
    def rg(z, f, b, w, k=0):
        P = []
        for i in range(40):
            a = 2 * PI * i / 40; c, s = math.cos(a), math.sin(a); L = (f if c > 0 else b * .62) + k; P.append(((w + k) * math.copysign(abs(s) ** .86, s) * (1 + .1 * max(c, 0) * (z < .1)), -L * math.copysign(abs(c) ** .9, c), z))
        return P
    front = lambda z: next((a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip(Z, Z[1:]) if z <= b[0]), .079)
    loft([rg(*q) for q in Z], blk, crease=70); loft([rg(z, .0795, .137, .0895, k) for z, k in ((.335, .002), (.34, .009), (.352, .011), (.364, .008), (.368, .001))], blk2, crease=180); loft([rg(.369, .079, .136, .089, -.008), rg(.362, .079, .136, .089, -.02)], inn)
    loft([rg(-.012, .186, .152, .088, .012), rg(-.002, .186, .152, .088, .018), rg(.008, .186, .152, .088, .016), rg(.014, .186, .152, .088, .004)], tan, crease=50)
    loft([rg(-.034, .186, .152, .088, .008), rg(-.030, .186, .152, .088, .014), rg(-.012, .186, .152, .088, .014)], sole, crease=40)
    for i in range(6): rbox((.17 - .012 * abs(i - 2), .02, .02), (0, -.165 + i * .037, -.04), sole, .005)
    rbox((.175, .085, .034), (0, .06, -.046), sole, .012)
    for i in range(34):   # taban dikişi
        a = 2 * PI * i / 34; c, s = math.cos(a), math.sin(a); L = (.186 if c > 0 else .152 * .62) + .017; rbox((.011, .004, .004), ((.105) * s, -L * c, .0115), lace, .0015, (0, 0, math.atan2(L * s, .105 * c)))
    tube([(x, -front(.07) * math.sqrt(max(0, 1 - (x / .1) ** 2)) * .72 - .018, .052 + .045 * (1 - (x / .098) ** 2)) for x in [-.092 + .184 * i / 12 for i in range(13)]], .0035, blk2, 6)   # burun dikişi
    rows = [.125, .155, .19, .225, .262, .3, .335]
    for i, z in enumerate(rows):
        y = -front(z) * .94 - .004
        for s in (-1, 1): ring(.0075, .0032, gold, (s * .034, y + .007, z), (PI / 2 - (.7 if z < .15 else .1), 0, 0), 14, 6)
        if i < 6:
            z2 = rows[i + 1]; y2 = -front(z2) * .94 - .004
            for s in (-1, 1): tube([(s * .034, y, z), (0, (y + y2) / 2 - .009 - .002 * s, (z + z2) / 2), (-s * .034, y2, z2)], .0048, lace, 8)
    y = -front(.335) * .94 - .012
    for s in (-1, 1): tube([(0, y, .335), (s * .03, y - .018, .36), (s * .06, y - .014, .345), (s * .04, y - .018, .322), (0, y - .002, .335)], .0045, lace, 8); tube([(0, y, .335), (s * .018, y - .016, .3), (s * .03, y - .012, .26)], .0045, lace, 8)
    ball(.010, (0, y - .004, .335), lace, sub=2); tube([(0, .083, .33), (0, .104, .36), (0, .098, .395), (0, .083, .375)], .006, tan, 8)
    for z0, z1, x in ((.19, .325, .0815), (.05, .075, .099)): tube([(x, -.035 if z0 > .1 else -.09, z) for z in (z0, (z0 + z1) / 2, z1)], .006, shine, 8)
def valiz():
    r, d, lea, br, cream = mat("#d23a2a"), mat("#a3241b"), mat("#7a4526"), mat("#e8b93a", .35, 0, .3), mat("#f4e6c0"); blue, grn = mat("#3f6fb0"), mat("#4f8f4a")
    rbox((.52, .16, .36), (0, 0, 0), r, .035, seg=5); loft([[(x * (.2625 + k), y, z * (.1825 + k)) for x, z in [(math.copysign(abs(math.cos(t)) ** .22, math.cos(t)), math.copysign(abs(math.sin(t)) ** .22, math.sin(t))) for t in [2 * PI * i / 64 for i in range(64)]]] for y, k in ((-.012, -.004), (-.008, .003), (.008, .003), (.012, -.004))], d, crease=60)
    for sx in (-1, 1):
        rbox((.045, .17, .37), (sx * .155, 0, 0), lea, .012); rbox((.056, .012, .045), (sx * .155, -.088, .07), br, .005); rbox((.034, .014, .024), (sx * .155, -.09, .07), lea, .003); rbox((.008, .012, .04), (sx * .155, -.096, .066), br, .003)
        for i in range(9):
            for q in (-.016, .016): rbox((.003, .003, .016), (sx * .155 + q, -.0865, -.155 + i * .024), cream, .001) if not 5 < i < 9 or i == 8 else None
        for sz in (-1, 1):
            for sy in (-1, 1): ball(.043, (sx * .232, sy * .052, sz * .152), lea, (1, .85, 1), 3); bolt((sx * .237, -.089 if sy < 0 else .089, sz * .157), br, .007)
        rbox((.05, .014, .036), (sx * .065, -.082, .108), br, .006); rbox((.022, .012, .03), (sx * .065, -.092, .118), mat("#c99a2a", .35, 0, .3), .004); rbox((.035, .05, .012), (sx * .075, 0, .185), br, .004)
    tube([(-.075, 0, .185), (-.078, 0, .225), (-.05, 0, .255), (0, 0, .262), (.05, 0, .255), (.078, 0, .225), (.075, 0, .185)], .0125, lea, 12)
    rbox((.1, .005, .066), (-.03, -.0825, -.04), cream, .002, (0, .16, 0)); rbox((.078, .004, .014), (-.03, -.0855, -.024), d, .001, (0, .16, 0))
    for i in range(2): rbox((.07, .003, .005), (-.032 - i * .002, -.0855, -.047 - i * .014), mat("#5a5048"), .001, (0, .16, 0))
    lathe([(0, .003), (.028, .003), (.03, 0), (0, 0)], blue, (.075, -.0815, -.105), (PI / 2, 0, 0), 28); prism([(.075 + .016 * math.cos(PI / 2 + i * PI / 5) * (1 if i % 2 == 0 else .42), -.105 + .016 * math.sin(PI / 2 + i * PI / 5) * (1 if i % 2 == 0 else .42)) for i in range(10)], .003, cream, (0, -.086, 0))
    rbox((.06, .004, .04), (.08, -.0822, .02), grn, .002, (0, -.2, 0))
def takvim():
    b, pap, pap2, sp, hook = mat("#2f6a8a"), mat("#efe3c2"), mat("#d8c89e"), mat("#c9ced2", .35, 0, .3), mat("#8a5a34"); rnd = random.Random(2)
    rbox((.42, .018, .5), (0, 0, 0), b, .008); rbox((.4, .006, .25), (0, -.011, .085), mat("#3f83a8"), .003)
    for k, q in ((0, pap2), (1, pap), (2, pap2)):   # koparılmış yaprakların dipleri
        x, P = -.17, [(-.17, -.045)]
        while x < .17: x = min(.17, x + rnd.uniform(.012, .026)); P.append((x, -.1 - .035 * (2 - k) / 2 + rnd.uniform(-.03, .03)))
        P.append((.17, -.045)); prism(P, .003, q, (0, -.012 - k * .0035, 0))
    rbox((.36, .014, .02), (0, -.018, -.045), sp, .004)
    for i in range(12): ring(.014, .0035, sp, (-.165 + i * .03, -.004, .248), (0, PI / 2, 0), 18, 8)
    tube([(-.05, 0, .255), (0, 0, .31), (.05, 0, .255)], .003, hook, 6); rbox((.3, .004, .006), (0, -.0105, -.17), mat("#8fc0d8"), .001); rbox((.2, .004, .006), (0, -.0105, -.195), mat("#8fc0d8"), .001)
def pano():
    w, w2, pap, pap2, met, red, ink, pen = mat("#b8763a"), mat("#9a5f2c"), mat("#fff3d2"), mat("#e2d3ac"), mat("#c9ced2", .3, 0, .35), mat("#d8352a"), mat("#55606a"), mat("#2f5fb0")
    rbox((.34, .018, .44), (0, 0, 0), w, .012, seg=4); rbox((.345, .008, .445), (0, .006, 0), w2, .004)
    bend = lambda c: (c.x, c.y - .022 * max(0, (-c.z - .08) / .1) ** 2 * (.4 + .6 * max(0, c.x / .14 + .4)), c.z)
    rbox((.285, .004, .37), (.004, -.012, -.018), pap2, .0008, (0, .018, 0), cuts=10, bend=bend); rbox((.28, .004, .365), (0, -.0165, -.015), pap, .0008, cuts=10, bend=bend)
    for i in range(5):
        z = .09 - i * .047; rbox((.15 - .03 * (i % 2), .003, .007), (.025 - .015 * (i % 2), -.0195, z), ink, .001); rbox((.022, .003, .022), (-.1, -.0195, z), ink, .002); rbox((.016, .004, .016), (-.1, -.0205, z), pap, .001)
        if i < 2: tube([(-.108, -.024, z), (-.1, -.024, z - .008), (-.084, -.024, z + .016)], .003, red, 6, smooth=False)
    rbox((.13, .022, .04), (0, -.016, .2), met, .008); rbox((.15, .012, .018), (0, -.022, .178), met, .005); tube([(-.03, -.016, .215), (-.022, -.02, .245), (.022, -.02, .245), (.03, -.016, .215)], .005, met, 8); lathe([(0, -.05), (.009, -.05), (.009, .05), (0, .05)], red, (0, -.032, .197), (0, PI / 2, 0), 16)
    lathe([(0, -.09), (.0015, -.088), (.007, -.068), (.007, .05), (.0085, .052), (.0085, .075), (0, .08)], pen, (.155, -.02, .07), (0, .06, 0), 14); tube([(.155, -.03, .14), (.155, -.034, .11), (.153, -.03, .085)], .002, met, 6)
def pano_bos():
    """Yakın plan için kıskaçlı altlık: kâğıdı düz ve boş, yazı z yüzüne çıkartmayla gelir."""
    w, w2, pap, pap2, met, red, ink, pen = mat("#b8763a"), mat("#9a5f2c"), mat("#fff3d2"), mat("#e2d3ac"), mat("#c9ced2", .3, 0, .35), mat("#d8352a"), mat("#55606a"), mat("#2f5fb0")
    rbox((.34, .018, .44), (0, 0, 0), w, .012, seg=4); rbox((.345, .008, .445), (0, .006, 0), w2, .004)
    rbox((.285, .004, .37), (.004, -.012, -.018), pap2, .0008, (0, .018, 0)); rbox((.28, .004, .365), (0, -.0165, -.015), pap, .0008)
    rbox((.13, .022, .04), (0, -.016, .2), met, .008); rbox((.15, .012, .018), (0, -.022, .178), met, .005); tube([(-.03, -.016, .215), (-.022, -.02, .245), (.022, -.02, .245), (.03, -.016, .215)], .005, met, 8); lathe([(0, -.05), (.009, -.05), (.009, .05), (0, .05)], red, (0, -.032, .197), (0, PI / 2, 0), 16)
    lathe([(0, -.09), (.0015, -.088), (.007, -.068), (.007, .05), (.0085, .052), (.0085, .075), (0, .08)], pen, (.155, -.02, .07), (0, .06, 0), 14); tube([(.155, -.03, .14), (.155, -.034, .11), (.153, -.03, .085)], .002, met, 6)
def cetvel():
    y, ink, met = mat("#f2c43a"), mat("#4a3424"), mat("#c9ced2", .35, 0, .3); rbox((.056, .012, .62), (0, 0, 0), y, .004); rbox((.006, .014, .615), (-.028, 0, 0), met, .002)
    for i in range(29): L = .03 if i % 5 == 0 else .016; rbox((L, .002, .0035 if i % 5 else .0055), (-.023 + L / 2, -.0065, -.28 + i * .02), ink, .0005)
    ring(.0075, .0025, met, (.012, -.006, .292), (PI / 2, 0, 0), 18, 8); lathe([(0, .001), (.0065, .001), (.0065, 0), (0, 0)], ink, (.012, -.0062, .292), (PI / 2, 0, 0), 16)
def tabak():
    w, blu, rice, bean, sauce, par = mat("#f4f0e6", .5), mat("#3f6fb0", .5), mat("#fff6dc"), mat("#f0dcb0"), mat("#d8502a", .4), mat("#4f9a3a"); rnd = random.Random(7)
    lathe([(0, -.022), (.085, -.022), (.09, -.028), (.1, -.028), (.105, -.02), (.135, -.008), (.185, .018), (.192, .024), (.19, .03), (.182, .029), (.135, .006), (.12, -.006), (0, -.01)], w, seg=64, crease=60)
    lathe([(.17, .0205), (.1715, .0245), (.179, .0275), (.18, .026)], blu, seg=64); ring(.19, .0045, blu, (0, 0, .027), seg=64)
    lathe([(0, .002), (.1, .002), (.118, -.004)], sauce, (.02, 0, .004), seg=40, wob=lambda a, r, z: r * (1 + .05 * math.sin(4 * a)))
    ball(.072, (-.055, 0, .012), rice, (1, 1, .78), 3, .1, 4)
    for i in range(130):
        a, b = rnd.uniform(0, 2 * PI), math.acos(rnd.uniform(.05, 1)); n = V((math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b) * .78)); ball(.0075, V((-.055, 0, .012)) + n * .073, rice, (1.5, .7, .7), 1, rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)))
    for i in range(22):
        a, q = rnd.uniform(-1.75, 1.75), rnd.uniform(.03, .1); ball(.0135, (.02 + q * math.cos(a), q * math.sin(a), .013 + .008 * (i % 2)), bean, (1.35, .85, .7), 2, rot=(0, 0, rnd.uniform(0, 3)))
    for i in range(5): ball(.007, (-.06 + rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), .068), par, (1.3, .8, .3), 1, rot=(0, 0, i))
def saat():
    r, rd, face, ink, br, gr = mat("#c42a1e", .45), mat("#8f1a12", .5), mat("#eadfbe"), mat("#33261f"), mat("#e8b93a", .3, 0, .35), mat("#4a7a3a")
    X = (PI / 2, 0, 0); lathe([(0, -.045), (.13, -.045), (.155, -.035), (.168, -.015), (.17, .015), (.168, .034), (.16, .042), (.148, .044), (.142, .036), (.14, .03), (0, .03)], r, (0, 0, 0), X, 64); lathe([(0, .0315), (.1405, .0315), (.1405, .028)], face, (0, 0, 0), X, 56); ring(.1535, .006, br, (0, -.042, 0), X, 64)
    for i in range(60):
        a = 2 * PI * i / 60; big = i % 5 == 0; L = .018 if i % 15 == 0 else .013 if big else .006; q = .131 - L / 2; rbox((.0065 if big else .0025, .003, L), (q * math.sin(a), -.0335, q * math.cos(a)), ink, .0008, (0, a, 0))
    def hand(a, L, w, c): prism([(-w * .6, -.02), (w * .6, -.02), (w, L * .6), (0, L), (-w, L * .6)], .004, c, (0, -.038, 0), (0, a, 0))
    hand(PI, .11, .006, ink); hand(5.5 / 12 * 2 * PI, .072, .009, ink); hand(2.1, .05, .003, rd); bolt((0, -.038, 0), br, .012)
    for s in (-1, 1):
        o = lathe([(0, .052), (.02, .05), (.042, .036), (.054, .012), (.056, 0), (.05, -.002), (.045, .004), (0, .03)], br, (s * .092, 0, .172), (0, s * .55, 0), 36); tube([(s * .078, 0, .145), (s * .092, 0, .18)], .008, rd, 8, smooth=False); bolt((s * .119, 0, .214), rd, .01, 'z')
        tube([(s * .1, 0, -.13), (s * .125, 0, -.175), (s * .13, 0, -.2)], .012, rd, 10); ball(.019, (s * .132, 0, -.205), ink, (1, 1, .7), 2)
    tube([(0, 0, .165), (0, 0, .225)], .006, rd, 8, smooth=False); rbox((.05, .02, .022), (0, 0, .228), rd, .007); tube([(-.05, .01, .205), (-.03, .01, .27), (.03, .01, .27), (.05, .01, .205)], .006, br, 8)
    for s in (-1, 1): prism([(s * .05 + .018 * math.cos(t), -.03 + .018 * math.sin(t)) for t in [i * PI / 6 for i in range(12)]], .01, br, (0, .05, 0))
def ranza():
    st, std, sh, pil, red, redl, wood = mat("#3f7088"), mat("#2f5568"), mat("#f7efdc"), mat("#fffaf0"), mat("#cc3426"), mat("#e8cfa0"), mat("#b8743f")
    for s in (-1, 1):
        tube([(s, -.42, 0), (s, -.42, 1.88), (s, -.39, 1.95), (s, -.32, 1.98), (s, .32, 1.98), (s, .39, 1.95), (s, .42, 1.88), (s, .42, 0)], .03, st, 14, smooth=False)
        for z in (.3, .74, 1.2, 1.64): tube([(s, -.42, z), (s, .42, z)], .02, st, 10, smooth=False)
        for z0 in (.3, 1.2):
            for y in (-.2, 0, .2): tube([(s, y, z0), (s, y, z0 + .44)], .012, st, 8, smooth=False)
        for y in (-.42, .42):
            lathe([(0, 0), (.042, 0), (.044, .03), (.034, .05), (0, .05)], std, (s, y, 0), seg=20)
            for z in (.36, 1.26): rbox((.075, .075, .07), (s, y, z), std, .012); bolt((s, y - .04, z), mat("#c9ced2", .35, 0, .3), .012)
    for z in (.36, 1.26):
        for y in (-.42, .42): rbox((1.94, .035, .06), (0, y, z), st, .008)
        for i in range(9): rbox((.07, .8, .016), (-.84 + i * .21, 0, z + .01), wood, .004)
        rbox((1.92, .82, .15), (0, 0, z + .1), sh, .045, seg=5)
        for x in (-.6, -.2, .2, .6): ring(.011, .004, redl, (x, -.412, z + .1), (PI / 2, 0, 0), 12, 6)
        w = lambda c: (c.x, c.y, c.z + .007 * noise.noise(V((c.x * 3, c.y * 3, z))) + (.006 * math.sin(c.x * 9) * (c.y < -.43)))
        rbox((1.4, .875, .17), (.27, 0, z + .112), red, .05, seg=5, cuts=16, bend=w); rbox((.17, .885, .04), (-.43, 0, z + .19), sh, .018, seg=4); rbox((.03, .88, .176), (.72, 0, z + .1135), redl, .05, seg=5); rbox((.03, .88, .176), (.8, 0, z + .1135), redl, .05, seg=5)
        pillow((.44, .66, .17), (-.72, 0, z + .235), pil, .42, seed=z)
    for i in range(5): tube([(.72, -.45, .34 + i * .3), (.98, -.45, .34 + i * .3)], .014, std, 8, smooth=False)
    tube([(.72, -.45, .12), (.72, -.45, 1.75)], .017, std, 10, smooth=False)
def fener():
    st, std, red, lens, rub = mat("#b9c0c6", .35, 0, .3), mat("#8b949c", .4, 0, .25), mat("#d8352a", .5), mat("#fff1b8", .9, 0, 0, 1.6), mat("#2f3338"); Y = (0, -PI / 2, 0)
    P = [(0, -.13), (.026, -.13), (.032, -.124), (.032, -.1)]; lathe(P + [(.0, -.1)], red, (0, 0, 0), Y, 32); lathe([(.030, -.1), (.032, .1), (.030, .104)], st, (0, 0, 0), Y, 32)
    for i in range(9): ring(.0315, .0032, std, (.075 - i * .0135, 0, 0), Y, 32, 8)
    lathe([(.031, .1), (.037, .104), (.041, .12), (.056, .16), (.061, .166), (.062, .184), (.058, .188), (.054, .184), (.05, .168)], red, (0, 0, 0), Y, 40); lathe([(0, .181), (.03, .1805), (.0545, .178)], lens, (0, 0, 0), Y, 32); ring(.0585, .0042, st, (-.186, 0, 0), Y, 40)
    rbox((.04, .016, .01), (-.07, 0, .033), rub, .004); rbox((.014, .013, .012), (-.076, 0, .037), red, .004); ring(.014, .003, std, (.142, 0, 0), (PI / 2, 0, 0), 18, 6)
def supurge():
    w, red, st, st2, thr = mat("#d08a44"), mat("#b8342f"), mat("#e8c34a"), mat("#cfa030"), mat("#b8342f"); rnd = random.Random(3)
    tube([(0, 0, .2), (.004, 0, .8), (0, 0, 1.33)], .016, w, 12); ball(.019, (0, 0, 1.335), w, sub=2); ring(.0165, .004, red, (0, 0, 1.24)); ring(.0165, .004, red, (0, 0, 1.21)); tube([(0, 0, 1.33), (.03, 0, 1.38), (0, 0, 1.41), (-.03, 0, 1.38), (0, 0, 1.33)], .004, thr, 6)
    loft([[(x * .16 * k, y * .035, z) for x, y in [(math.cos(t), math.sin(t)) for t in [2 * PI * i / 28 for i in range(28)]]] for z, k in ((.18, 1.02), (.21, 1), (.25, .75), (.29, .3), (.31, .15))], red)
    for i in range(64):
        x = -.155 + .31 * (i % 32) / 31; y = -.018 + .036 * (i // 32); tube([(x, y, .2), (x * 1.06, y * 1.2, .1), (x * 1.16 + rnd.uniform(-.008, .008), y * 1.5 - .004, rnd.uniform(0, .018))], .0062, st if i % 3 else st2, 6, res=3)
    for z in (.165, .135): tube([(1.09 * .157 * math.cos(t), .033 * math.sin(t), z) for t in [2 * PI * i / 24 for i in range(24)]], .0045, thr, 6, closed=True)
def kazan():
    m, md, rim, soup, br, pot = mat("#aeb7bd", .35, 0, .3), mat("#87929a", .4, 0, .25), mat("#d5dbde", .3, 0, .35), mat("#e2702a", .3), mat("#e8b93a", .35, 0, .3), mat("#f2d06a")
    lathe([(0, 0), (.26, 0), (.285, .015), (.292, .04), (.296, .3), (.3, .375), (.31, .385), (.314, .397), (.308, .408), (.296, .406), (.288, .39), (.28, .05), (0, .03)], m, seg=72); ring(.298, .006, md, (0, 0, .07), seg=72); ring(.301, .005, md, (0, 0, .32), seg=72)
    lathe([(0, .362), (.15, .361), (.289, .358)], soup, seg=56, wob=lambda a, r, z: r); rnd = random.Random(5)
    for i in range(16): a, q = rnd.uniform(0, 2 * PI), rnd.uniform(.03, .25); ball(.022, (q * math.cos(a), q * math.sin(a), .36), pot if i % 3 else mat("#5f9a3a"), (1.2, 1, .5), 2, .2, 2, rot=(0, 0, a))
    for s in (-1, 1): tube([(s * .296, -.06, .27), (s * .345, -.055, .285), (s * .36, 0, .29), (s * .345, .055, .285), (s * .296, .06, .27)], .012, br, 10); [rbox((.014, .05, .045), (s * .298, y, .268), md, .005) for y in (-.06, .06)]
    tube([(.1, 0, .36), (.16, .03, .5), (.24, .05, .66), (.27, .055, .7), (.285, .056, .68)], .0095, rim, 10)
def kelebek_kanat():
    a, b, c = mat("#3f5fd8", .9, 0, 0, .15, 1), mat("#1f2a6a", .9, 0, 0, 0, 1), mat("#ffd25a", .9, 0, 0, .2, 1)   # +x yönünde tek kanat çifti, gövde kökende
    def wing(S, m, z): bm = bmesh.new(); bm.faces.new([bm.verts.new((x, y, z)) for x, y in S]); return ob(fix(bm), m)
    up = [(.0, -.005), (.03, -.045), (.075, -.08), (.115, -.088), (.13, -.07), (.122, -.035), (.09, -.002), (.045, .008)]; lo = [(0, .002), (.045, .01), (.082, .018), (.095, .045), (.08, .075), (.055, .085), (.045, .07), (.02, .03)]
    for S in (up, lo):
        cx, cy = sum(p[0] for p in S) / 8, sum(p[1] for p in S) / 8; wing(S, b, 0)
        for s in (1, -1): wing([(cx + (x - cx) * .74, cy + (y - cy) * .74) for x, y in S], a, .0012 * s); wing([(cx + .022 + .012 * math.cos(t), cy + .01 * math.sin(t)) for t in [i * PI / 5 for i in range(10)]], c, .0024 * s)
def kelebek_govde():
    b, y = mat("#2a2430"), mat("#ffd25a"); ball(.011, (0, 0, 0), b, (1, 3.4, 1), 2); ball(.012, (0, -.042, .002), b, sub=2)
    for i in range(3): ring(.0095, .0022, y, (0, .006 + i * .01, 0), (PI / 2, 0, 0), 14, 6)
    for s in (-1, 1): tube([(0, -.048, .006), (s * .016, -.07, .018), (s * .03, -.085, .016)], .0018, b, 6); ball(.0042, (s * .03, -.085, .016), b, sub=1)
def tabela():
    """Çerçeveli tahta tabela: yazı yüzü 1.1 x 0.64, yüzeyi kökenden 3 cm önde (motor -> +z)."""
    f, f2, bk, met = mat("#7a4a2a"), mat("#5f3820"), mat("#a8703f"), mat("#c9ced2", .35, 0, .3); rnd = random.Random(1)
    rbox((1.12, .03, .66), (0, .008, 0), bk, .006); [rbox((1.1, .01, .006), (0, .026, -.16 + i * .16), f2, .002) for i in range(3)]
    for s in (-1, 1):
        rbox((1.24, .065, .075), (0, 0, s * .355), f, .016, (0, rnd.uniform(-.006, .006), 0), seg=4); rbox((.075, .062, .78), (s * .585, 0, 0), f, .016, (0, rnd.uniform(-.008, .008), 0), seg=4)
        for z in (-.355, .355): bolt((s * .585, -.032, z), met, .016)
        for i in range(3): tube([(s * (.1 + i * .16), -.033, .355 * (1 if i % 2 else -1)), (s * (.16 + i * .16), -.0335, .358 * (1 if i % 2 else -1)), (s * (.24 + i * .16), -.033, .353 * (1 if i % 2 else -1))], .0025, f2, 6)
def direk():
    """1 m'lik ahşap direk; motor boyunu y yönünde uzatır. Dibi taş ve çim için ayrı: direk_dip."""
    f, f2 = mat("#7a4a2a"), mat("#5f3820"); rbox((.075, .075, 1), (0, 0, .5), f, .014)
    for x, z in ((-.015, .3), (.016, .6), (-.01, .84)): rbox((.004, .003, .16), (x, -.0375, z), f2, .001)
def direk_dip():
    rnd = random.Random(6); st = [mat("#a89a88"), mat("#8f8272"), mat("#bcae9a")]; g = mat("#5f9a2e")
    for i in range(7): a = 2 * PI * i / 7; ball(.05 + .012 * (i % 3), (.085 * math.cos(a), .085 * math.sin(a), .015), st[i % 3], (1, 1, .7), 2, .3, 2, seed=i)
    for i in range(14): a, q = rnd.uniform(0, 2 * PI), rnd.uniform(.11, .15); tube([(q * math.cos(a), q * math.sin(a), 0), (q * 1.1 * math.cos(a), q * 1.1 * math.sin(a), .04), (q * 1.35 * math.cos(a), q * 1.35 * math.sin(a), rnd.uniform(.05, .08))], .004, g, 4, res=3)
def cay():
    gl, tea, sauc, red, sp, sug = mat("#dfeef2", .2, 0, .3), mat("#b8401a", .25, 0, .1, .15), mat("#f4f0e6", .5), mat("#d8352a"), mat("#c9ced2", .3, 0, .35), mat("#ffffff")
    lathe([(0, .012), (.05, .012), (.08, .024), (.083, .028), (.078, .029), (.045, .016), (0, .016)], sauc, seg=48); ring(.08, .002, red, (0, 0, .029), seg=48)
    lathe([(0, .018), (.03, .018), (.033, .022), (.028, .032), (.035, .048), (.029, .072), (.031, .09), (.035, .098)], tea, seg=40); lathe([(.035, .098), (.0385, .112), (.0365, .112), (.033, .099), (0, .0985)], gl, seg=40); ring(.0375, .0016, mat("#e8b93a", .3, 0, .3), (0, 0, .111), seg=40)
    tube([(.05, .02, .032), (.07, -.02, .034), (.085, -.06, .04)], .003, sp, 8); ball(.011, (.045, .03, .033), sp, (1, 1.4, .4), 2); [rbox((.017, .017, .012), (-.055, -.01 + i * .022, .034), sug, .003, (0, 0, .3 + i)) for i in range(2)]
def kavanoz():
    gl, lid, lab, ink = mat("#e0503a", .3, 0, .2), mat("#e8b93a", .4, 0, .25), mat("#f7efd6"), mat("#5a3a2a")
    lathe([(0, 0), (.07, 0), (.08, .008), (.082, .03), (.082, .15), (.074, .172), (.062, .182), (.062, .192)], gl, seg=40); lathe([(.0, .228), (.064, .228), (.069, .223), (.069, .192), (.064, .19), (0, .19)], lid, seg=40, wob=lambda a, r, z: r * (1 + .012 * math.cos(28 * a) * (r > .065)))
    lathe([(.0828, .05), (.0838, .052), (.0838, .125), (.0828, .127)], lab, seg=40); [lathe([(.084, z), (.0846, z + .001), (.0846, z + .006), (.084, z + .007)], ink, seg=40) for z in (.075, .092)]
def agac():
    bark, bd = mat("#7a5236"), mat("#5f3e28"); G = [mat("#4f8f34"), mat("#5f9f3a"), mat("#72b044"), mat("#86c04e")]; rnd = random.Random(8)
    lathe([(0, 0), (.2, 0), (.17, .12), (.13, .4), (.115, .9), (.11, 1.5), (.09, 2.1), (0, 2.2)], bark, seg=48, wob=lambda a, r, z: r * (1 + .08 * math.sin(7 * a + z * 2) + .4 * max(0, .25 - z) * math.cos(5 * a)), crease=60)
    for a, h, L in ((.3, 1.4, .9), (2.2, 1.55, .85), (4.1, 1.45, .95), (5.3, 1.8, .7)): c, s = math.cos(a), math.sin(a); tube([(.05 * c, .05 * s, h), (.35 * L * c, .35 * L * s, h + .35), (.75 * L * c, .75 * L * s, h + .85)], .05, bark, 10)
    for i in range(18): a = rnd.uniform(0, 2 * PI); z = rnd.uniform(.2, 1.5); tube([(.122 * math.cos(a + q), .122 * math.sin(a + q), z + q * 1.4) for q in (-.06, 0, .06)], .007, bd, 6)
    C = [(0, 0, 3.15, 1.0)] + [(.78 * math.cos(a), .78 * math.sin(a), 2.65 + .2 * (i % 2), .66) for i, a in enumerate([2 * PI * i / 7 for i in range(7)])] + [(.5 * math.cos(a), .5 * math.sin(a), 3.6, .6) for a in (0, 2.1, 4.2)]
    for i, (x, y, z, r) in enumerate(C): ball(r, (x, y, z), G[min(3, int((z - 2.5) * 2.2))], (1, 1, .88), 4, .3, 2.6, seed=i)
    for i in range(420):   # yaprak demetleri
        x, y, z, r = C[rnd.randrange(len(C))]; n = V((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(.25, 1))).normalized(); p = V((x, y, z)) + n * r * 1.0; ball(.075, p, G[min(3, max(0, int((p.z - 2.35) * 2.2)))], (1.5, 1, .5), 1, rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)))

exec(compile((HERE / "mekanlar.py").read_text(encoding="utf-8"), "mekanlar.py", "exec"))

# ------------------------------------------------------------------ dışa aktarım
def export(name):
    parts = {}
    for o in bpy.context.collection.objects:
        me = o.data; me.calc_normals_split(); me.calc_loop_triangles(); mw = o.matrix_basis; nm = mw.to_3x3().inverted().transposed(); k = me.materials[0]["k"]; vs, idx, seen = parts.setdefault(k, ([], [], {}))
        for t in me.loop_triangles:
            for li, vi in zip(t.loops, t.vertices):
                p = mw @ me.vertices[vi].co; n = (nm @ me.loops[li].normal).normalized(); q = (round(p.x, 5), round(p.z, 5), round(-p.y, 5), round(n.x, 3), round(n.z, 3), round(-n.y, 3))
                if q not in seen: seen[q] = len(vs); vs.append(q)
                idx.append(seen[q])
    with open(HERE / "model" / f"{name}.esya", "wb") as f:
        f.write(f"ESYA1 {len(parts)}\n".encode()); tot = 0
        for k, (vs, idx, _) in parts.items(): f.write(f"{k.replace('|', ' ')} {len(vs)} {len(idx)}\n".encode()); f.write(b"".join(struct.pack("<6f", *v) for v in vs)); f.write(struct.pack(f"<{len(idx)}I", *idx)); tot += len(idx) // 3
    print(f"OK {name}: {tot} üçgen, {len(parts)} malzeme")
ALL = [kova, cam, kozalak, bot, valiz, takvim, pano, pano_bos, cetvel, tabak, saat, ranza, fener, supurge, kazan, kelebek_kanat, kelebek_govde, tabela, direk, direk_dip, cay, kavanoz, agac,
       kisla, zemin_tas, zemin_tahta, oda_duvar, pencere, tezgah, raf, ilan_panosu, kenar_tasi, sokak_lambasi, bank, cop_kovasi, cuval, rulo, duvar, radyator, tavan_lambasi, saksi, cimen,
       berber_koltugu, berber_aynasi, berber_tezgahi, vantilator, vantilator_kanat, vantilator_kafes, berber_diregi, makas_acik, makas_kapali, tarak, el_aynasi, peruk, bez, para, zemin_dama, berber_cephe, onluk, kasket, vantilator_ayak, vantilator_bas,
       ahsap_evler, arnavut_kaldirimi, tahta_sahne, trampet, tokmak, zurna, kepce, cekic, ekmek, fici, mese_masa, meclis_duvari, tahta_araba, araba_tekeri, dag_yolu,
       tugla_evler, melas_deposu, boyaci_iskelesi, boya_fircasi, melas_bakraci, melas_dalgasi, melas_golu, kursu, gazete, percin_parca, sac_levha, buyutec,
       kedi_otur, kedi_bak, kedi_bak2, kedi_uyur, kedi_yuru1, kedi_yuru2, kedi_yuru3, kedi_yuru4, domuz_yer, domuz_cigne, domuz_bak, patates, patates_bahcesi, kutuk_ev, sahil, cadir, top, savas_gemisi, guverte,
       telefon, telefon_kapali, ahize, ahize_sade, ahize_yatakta, telefon_yatak, ahize_ev, ahize_yatik, mudur_masasi, cagri_masasi, ofis_koltugu, cicek, sulama_kabi, cerceve, zemin_hali, su_sebili, bolme_sirasi, modem, priz, fis, fis_ucu, berjer, sehpa,
       okul_sirasi, okul_oturagi, kara_tahta, ogretmen_masasi, kitaplar, ders_kitabi, kagit, kalem, masa_lambasi, yerkure, askilik, sinif_dolabi,
       araba, apartman_a, apartman_b, apartman_c, apartman_d, cephe_penceresi, cephe_penceresi_b, cephe_penceresi_c, sokak_yolu, taksi, taksi_ic, taksi_on, taksi_arka, taksi_kabin, bebek_koltugu, taksi_koltuk, taksi_yan, taksi_tekeri, direksiyon, taksimetre, cadde,
       buro_masa, banker_lambasi, makara_teyp, dosya_dolabi, ayakli_tahta, minibus, kedi_sepeti, dosya, mama_kabi,
       yemekhane, islak_boya, boya_kovasi, el_arabasi, soyacak, patates_yigini,
       patates_soyuk, patates_zar, patates_copu, kabuk_serit, kabuk_kalin, kabuk_dagi, kabuk_tepesi, kazan_bos, kazan_kapak]
want = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
for f in ALL:
    if want and f.__name__ not in want: continue
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); f(); bpy.context.view_layer.update(); export(f.__name__); bpy.ops.wm.save_as_mainfile(filepath=str(HERE / "blend" / f"{f.__name__}.blend"), compress=True)
