# GERÇEKÇİ KÜTÜPHANE: aynı eşyalar, Cycles için gerçek malzeme ve ek ayrıntıyla (Blender 5.2, `bpy` paketi).
#   blender5/v/bin/python gercek.py            -> bütün eşyaları blend_gercek/ içine kaydeder
#   from gercek import *; kur("kova")          -> eşyayı koleksiyon olarak döndürür (sahne.py böyle kullanır)
import bpy, bmesh, math, random, pathlib, sys, zlib
from mathutils import Vector as V, Matrix, Euler, noise
HERE = pathlib.Path(__file__).resolve().parent
_src = (HERE / "esyalar.py").read_text(encoding="utf-8").split("# ------------------------------------------------------------------ dışa aktarım")[0]
_src = _src.replace("me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(crease); return o", "me.set_sharp_from_angle(angle=math.radians(crease)); return o")
import numpy as np
G = {"__file__": str(HERE / "esyalar.py"), "__name__": "esyalar"}; exec(compile(_src, "esyalar.py", "exec"), G)
CUR, BOYA = "", {}
PI = math.pi
# ------------------------------------------------------------------ renk
def lin(h): return [((int(h[i:i+2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16) / 255 / 12.92 for i in (1, 3, 5)]
def nat(h, s=.78, v=.86):
    """Çizgi film rengini gerçek boya rengine indirir."""
    c = lin(h); y = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; return tuple(max(.004, (y + (q - y) * s) * v) for q in c) + (1,)
mul = lambda c, k: tuple(min(1, q * k) for q in c[:3]) + (1,)
# ------------------------------------------------------------------ düğüm yardımcısı
class Nd:
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.t.nodes.clear(); s.o = s.n("OutputMaterial"); s.b = s.n("BsdfPrincipled"); s.l(s.b.outputs[0], s.o.inputs[0])
    def n(s, ty, **p): q = s.t.nodes.new("ShaderNode" + ty); [setattr(q, k, v) for k, v in p.items()]; return q
    def l(s, a, b): s.t.links.new(a, b)
    def put(s, sock, v): s.l(v, sock) if isinstance(v, bpy.types.NodeSocket) else setattr(sock, "default_value", v)
    def set(s, **k):
        N = dict(col="Base Color", rough="Roughness", metal="Metallic", normal="Normal", coat="Coat Weight", coatr="Coat Roughness", trans="Transmission Weight", ior="IOR", sss="Subsurface Weight", sheen="Sheen Weight", spec="Specular IOR Level", alpha="Alpha", ecol="Emission Color", emit="Emission Strength")
        for a, v in k.items(): s.put(s.b.inputs[N[a]], v)
    def co(s, own=True, sc=(1, 1, 1)):
        a = s.n("Attribute", attribute_name="tane").outputs["Vector"] if own else s.n("TexCoord").outputs["Object"]
        if sc == (1, 1, 1): return a
        m = s.n("Mapping"); s.l(a, m.inputs[0]); m.inputs["Scale"].default_value = sc; return m.outputs[0]
    def rnd(s): return s.n("Attribute", attribute_name="rast").outputs["Fac"]
    def noise(s, v, sc, det=5, r=.55, dist=0): q = s.n("TexNoise"); s.l(v, q.inputs["Vector"]); q.inputs["Scale"].default_value = sc; q.inputs["Detail"].default_value = det; q.inputs["Roughness"].default_value = r; q.inputs["Distortion"].default_value = dist; return q.outputs[0]
    def voro(s, v, sc, f="F1"): q = s.n("TexVoronoi", feature=f); s.l(v, q.inputs["Vector"]); q.inputs["Scale"].default_value = sc; return q.outputs["Distance"]
    def wave(s, v, sc, d="X", dist=0): q = s.n("TexWave", bands_direction=d); s.l(v, q.inputs["Vector"]); q.inputs["Scale"].default_value = sc; q.inputs["Distortion"].default_value = dist; return q.outputs["Fac"]
    def rng(s, f, a, b, c=0, d=1): q = s.n("MapRange"); s.l(f, q.inputs[0]); [setattr(q.inputs[i + 1], "default_value", x) for i, x in enumerate((a, b, c, d))]; return q.outputs[0]
    def m(s, op, a, b=0): q = s.n("Math", operation=op); s.put(q.inputs[0], a); s.put(q.inputs[1], b); return q.outputs[0]
    def mix(s, f, a, b, bl="MIX"): q = s.n("Mix", data_type="RGBA", blend_type=bl); s.put(q.inputs[0], f); s.put(q.inputs[6], a); s.put(q.inputs[7], b); return q.outputs[2]
    def bump(s, h, k=.3, d=.002, nrm=None): q = s.n("Bump"); q.inputs["Strength"].default_value = k; q.inputs["Distance"].default_value = d; s.l(h, q.inputs["Height"]); nrm and s.l(nrm, q.inputs["Normal"]); return q.outputs[0]
    def ao(s, d=.08, a=.35, b=.9): q = s.n("AmbientOcclusion", samples=2); q.inputs["Distance"].default_value = d; return s.rng(q.outputs["AO"], a, b)            # kuytular 0, açık yüzey 1
    def edge(s, r=.004):       # kenar aşınması maskesi
        b = s.n("Bevel", samples=2); b.inputs[0].default_value = r; g = s.n("NewGeometry"); d = s.n("VectorMath", operation="DOT_PRODUCT"); s.l(b.outputs[0], d.inputs[0]); s.l(g.outputs["Normal"], d.inputs[1]); return s.rng(d.outputs["Value"], .995, .93)
# ------------------------------------------------------------------ gerçek malzemeler
def k_boyalimetal(n, c, wear=.5, rough=.34):
    v = n.co(); big, fine = n.noise(v, 7, 6, .6), n.noise(v, 55, 4); e = n.m("MULTIPLY", n.edge(.0045), n.rng(big, .42, .6)); chip = n.m("MAXIMUM", e, n.rng(n.noise(v, 21, 7, .65), .70 - .05 * wear, .715 - .05 * wear)); dirt = n.ao(.05)
    col = n.mix(n.rng(big, .3, .7), mul(c, .82), mul(c, 1.12)); col = n.mix(n.m("SUBTRACT", 1, dirt), col, n.mix(.5, mul(c, .25), (.05, .035, .025, 1))); rust = n.mix(n.rng(n.noise(v, 40), .4, .6), (.32, .30, .28, 1), (.19, .075, .03, 1)); col = n.mix(chip, col, rust)
    scr = n.noise(n.co(sc=(3, 60, 60)), 6, 3); n.set(col=col, metal=n.m("MULTIPLY", chip, .6), rough=n.m("ADD", n.rng(fine, .3, .7, rough - .08, rough + .14), n.m("MULTIPLY", chip, .25)), coat=.25, coatr=.2, normal=n.bump(n.m("SUBTRACT", n.m("ADD", n.m("MULTIPLY", fine, .12), n.m("MULTIPLY", scr, .1)), n.m("MULTIPLY", chip, .8)), .35, .0016))
def k_celik(n, c, rough=.3):
    v = n.co(); br = n.noise(n.co(sc=(2, 90, 2)), 5, 4); sm = n.noise(v, 9, 6); d = n.ao(.04); col = n.mix(n.rng(sm, .3, .7), mul(c, .8), mul(c, 1.05)); n.set(col=n.mix(d, mul(c, .25), col), metal=1., rough=n.m("ADD", n.rng(sm, .3, .7, rough - .1, rough + .14), n.m("MULTIPLY", br, .08)), normal=n.bump(br, .12, .0008))
def k_pirinc(n, c): v = n.co(); sm = n.noise(v, 14, 6); n.set(col=n.mix(n.m("MULTIPLY", n.ao(.03), n.rng(sm, .3, .55)), (.16, .09, .03, 1), (.78, .52, .2, 1)), metal=1., rough=n.rng(sm, .3, .7, .2, .42), normal=n.bump(n.noise(v, 60), .08, .0008))
def k_ahsap(n, c, rough=.5, old=.4, floor=False):
    v = n.co(sc=(1, 11, 11)); w = n.noise(n.co(sc=(.35, 2.2, 2.2)), 3, 3, .5, .6); ring = n.m("FRACT", n.m("MULTIPLY", w, 9)); ring = n.m("PINGPONG", ring, .5); gr = n.noise(v, 9, 8, .68, .4); pore = n.rng(n.noise(n.co(sc=(1, 45, 45)), 5, 3), .36, .46)
    col = n.mix(n.rng(ring, .0, .5), mul(c, .62), mul(c, 1.18)); col = n.mix(n.rng(gr, .25, .75, .0, .75), col, mul(c, .5)); col = n.mix(pore, mul(c, .3), col); r = n.rng(n.rnd(), 0, 1, .62, 1.25); hs = n.n("HueSaturation"); n.l(col, hs.inputs["Color"]); n.l(r, hs.inputs["Value"]); hs.inputs["Saturation"].default_value = .95
    col = hs.outputs[0]; dirt = n.ao(.06); col = n.mix(dirt, mul(c, .18), col); e = n.m("MULTIPLY", n.edge(.004), n.rng(gr, .4, .6)); col = n.mix(n.m("MULTIPLY", e, old), col, mul(c, 1.7)); sm = n.noise(n.co(False), 2.5, 5)
    n.set(col=col, rough=n.m("ADD", n.rng(sm, .3, .7, rough - .1, rough + .14), n.m("MULTIPLY", gr, .1)), coat=.3 if floor else 0., coatr=.28, normal=n.bump(n.m("ADD", n.m("MULTIPLY", gr, .6), n.m("ADD", n.m("MULTIPLY", ring, .3), pore)), .4, .0018))
def k_boyaliahsap(n, c, wear=.5):
    v = n.co(sc=(1, 9, 9)); gr = n.noise(v, 9, 7, .65); big = n.noise(n.co(), 6, 7, .62); chip = n.m("MAXIMUM", n.m("MULTIPLY", n.edge(.006), n.rng(big, .45, .6)), n.rng(n.m("ADD", n.m("MULTIPLY", big, .7), n.m("MULTIPLY", gr, .3)), .665 - .04 * wear, .68 - .04 * wear)); col = n.mix(n.rng(big, .3, .7), mul(c, .84), mul(c, 1.08)); col = n.mix(chip, col, n.mix(gr, (.30, .2, .12, 1), (.13, .08, .045, 1))); col = n.mix(n.ao(.07, .3, .85), mul(c, .22), col)
    n.set(col=col, rough=n.m("ADD", n.rng(big, .3, .7, .42, .6), n.m("MULTIPLY", chip, .25)), normal=n.bump(n.m("SUBTRACT", n.m("MULTIPLY", gr, .45), n.m("MULTIPLY", chip, .6)), .42, .002))
def k_siva(n, c, k=1.):
    v = n.co(False); big, mid, fine = n.noise(v, .9, 7, .62), n.noise(v, 7, 6, .6), n.noise(v, 90, 4, .7); st = n.noise(n.co(False, (5, 5, .35)), 2.2, 6, .6); col = n.mix(n.rng(big, .3, .7), mul(c, .78), mul(c, 1.1)); col = n.mix(n.rng(st, .5, .78, 0, .5 * k), col, mul(c, .42)); col = n.mix(n.rng(n.noise(v, 2.3, 8, .7), .62, .72, 0, .5 * k), col, mul(c, 1.35)); col = n.mix(n.ao(.3, .2, .85), mul(c, .32), col)
    cr = n.voro(n.co(False, (1, 1, .8)), 1.1, "DISTANCE_TO_EDGE"); crk = n.m("MULTIPLY", n.rng(cr, .006, .0), n.rng(big, .5, .56)); col = n.mix(n.m("MULTIPLY", crk, .7 * k), col, mul(c, .2)); n.set(col=col, rough=.92, normal=n.bump(n.m("SUBTRACT", n.m("ADD", n.m("MULTIPLY", mid, .8), n.m("MULTIPLY", fine, .35)), n.m("MULTIPLY", crk, 1.2 * k)), .5, .005))
def k_duvarboya(n, c): v = n.co(False); rol = n.noise(v, 150, 3, .6); big = n.noise(v, 1.1, 6, .6); col = n.mix(n.rng(big, .3, .7), mul(c, .88), mul(c, 1.05)); col = n.mix(n.rng(n.noise(n.co(False, (3, 3, .5)), 3, 7, .65), .62, .8, 0, .3), col, mul(c, .5)); n.set(col=n.mix(n.ao(.25, .2, .8), mul(c, .4), col), rough=n.rng(big, .3, .7, .62, .8), normal=n.bump(n.m("ADD", n.m("MULTIPLY", rol, .5), n.noise(v, 9, 5)), .22, .003))
def k_tas(n, c, own=True, paint=None):
    v = n.co(own); a, b, f = n.noise(v, 4, 8, .65), n.noise(v, 24, 6, .7), n.noise(v, 140, 3, .7); pit = n.rng(n.voro(v, 48), .05, .2); col = n.mix(n.rng(a, .3, .7), mul(c, .66), mul(c, 1.2)); col = n.mix(n.rng(b, .55, .7, 0, .6), col, mul(c, .55)); col = n.mix(n.rng(f, .6, .72, 0, .6), col, mul(c, 1.7)); hs = n.n("HueSaturation"); n.l(col, hs.inputs["Color"]); n.l(n.rng(n.rnd(), 0, 1, .74, 1.2), hs.inputs["Value"]); col = hs.outputs[0]
    if paint: chip = n.rng(n.noise(v, 13, 8, .68), .5, .54); col = n.mix(chip, paint, col)
    n.set(col=n.mix(n.ao(.1, .25, .85), mul(c, .2), col), rough=n.rng(b, .3, .7, .74, .95), normal=n.bump(n.m("ADD", n.m("ADD", n.m("MULTIPLY", a, 1.2), n.m("MULTIPLY", b, .6)), n.m("ADD", n.m("MULTIPLY", f, .25), n.m("MULTIPLY", pit, .5))), .6, .005))
def k_kiremit(n, c):
    v = n.co(False); a, b = n.noise(v, 3, 7, .65), n.noise(v, 30, 6, .7); col = n.mix(n.rng(a, .3, .7), mul(c, .6), mul(c, 1.25)); hs = n.n("HueSaturation"); n.l(col, hs.inputs["Color"]); n.l(n.rng(n.rnd(), 0, 1, .55, 1.3), hs.inputs["Value"]); hs.inputs["Saturation"].default_value = .9; col = n.mix(n.rng(n.noise(v, 9, 8, .7), .57, .66, 0, .75), hs.outputs[0], (.085, .095, .045, 1)); n.set(col=n.mix(n.ao(.12, .2, .8), (.03, .018, .012, 1), col), rough=.9, normal=n.bump(b, .5, .004))
def k_deri(n, c, rough=.36, coat=.15):
    v = n.co(); cell = n.voro(v, 170, "DISTANCE_TO_EDGE"); cr = n.rng(cell, 0, .16); wr = n.noise(v, 16, 8, .68, .8); big = n.noise(v, 6, 6); col = n.mix(n.rng(big, .3, .7), mul(c, .66), mul(c, 1.15)); col = n.mix(n.m("MULTIPLY", n.edge(.006), n.rng(wr, .4, .6)), col, n.mix(.45, mul(c, 1.9), (.4, .28, .18, 1))); col = n.mix(n.ao(.05), mul(c, .22), col); n.set(col=col, rough=n.rng(wr, .3, .7, rough - .08, rough + .16), coat=coat, coatr=.18, normal=n.bump(n.m("ADD", n.m("MULTIPLY", cr, .35), n.m("MULTIPLY", wr, .9)), .32, .0016))
def k_kumas(n, c, sc=420, fold=.8, dens=1.):
    v = n.co(False); wv = n.m("MAXIMUM", n.wave(v, sc / 20, "X"), n.wave(v, sc / 20, "Z")); wy = n.m("MAXIMUM", wv, n.wave(v, sc / 20, "Y")); wr = n.noise(v, 5, 7, .6, .6); fz = n.noise(v, 190, 3, .7); col = n.mix(n.rng(wr, .3, .7), mul(c, .8), mul(c, 1.1)); col = n.mix(n.m("MULTIPLY", n.rng(fz, .35, .7), .35), col, mul(c, .6)); col = n.mix(n.ao(.1, .2, .85), mul(c, .32), col); n.set(col=col, rough=.95, sheen=.25, spec=.2, normal=n.bump(wr, fold * .5, .014, n.bump(n.m("ADD", n.m("MULTIPLY", wy, .6), fz), .45 * dens, .0012)))
def k_cuval(n, c): v = n.co(False); k_kumas(n, c, 700, .9, 2.2)
def k_kagit(n, c): v = n.co(); f = n.noise(v, 120, 4, .7); a = n.noise(v, 7, 6); n.set(col=n.mix(n.ao(.02), mul(c, .5), n.mix(n.rng(a, .35, .7), mul(c, .88), c)), rough=.88, normal=n.bump(n.m("ADD", n.m("MULTIPLY", f, .3), a), .18, .0015))
def k_seramik(n, c): v = n.co(); n.set(col=n.mix(n.rng(n.noise(v, 300, 2), .7, .74, 0, .5), n.mix(n.ao(.03, .2, .8), mul(c, .55), c), (.2, .15, .1, 1)), rough=.12, coat=.6, coatr=.05, normal=n.bump(n.noise(v, 18, 3), .05, .002))
def k_plastik(n, c, rough=.34): v = n.co(); n.set(col=n.mix(n.ao(.03), mul(c, .3), c), rough=n.rng(n.noise(v, 30, 6), .3, .7, rough - .08, rough + .12), normal=n.bump(n.noise(v, 240, 3), .1, .0006))
def k_lastik(n, c): v = n.co(); n.set(col=n.mix(n.rng(n.noise(v, 20, 6), .4, .7), c, mul(c, 1.9)), rough=.78, normal=n.bump(n.noise(v, 160, 4), .25, .001))
def k_yaprak(n, c):
    r = n.rnd(); v = n.co(); col = n.mix(r, mul(c, .6), mul(c, 1.5)); col = n.mix(n.rng(n.noise(v, 20, 4), .4, .7, 0, .5), col, (c[0] * 1.9, c[1] * 1.15, c[2] * .6, 1)); t = n.n("BsdfTranslucent"); n.l(n.mix(.5, col, (c[0] * 1.6, c[1] * 1.8, c[2] * .4, 1)), t.inputs[0]); mx = n.n("MixShader"); mx.inputs[0].default_value = .32; n.set(col=col, rough=.42, spec=.35); n.l(n.b.outputs[0], mx.inputs[1]); n.l(t.outputs[0], mx.inputs[2]); n.l(mx.outputs[0], n.o.inputs[0])
def k_kabuk(n, c): v = n.co(False, (1, 1, .22)); a = n.voro(v, 26, "DISTANCE_TO_EDGE"); b = n.noise(v, 30, 8, .7); pl = n.rng(a, 0, .2); col = n.mix(pl, mul(c, .16), n.mix(n.rng(b, .3, .7), mul(c, .6), mul(c, 1.35))); n.set(col=n.mix(n.rng(n.noise(n.co(False), 3, 6), .58, .7, 0, .6), col, (.12, .14, .07, 1)), rough=.95, normal=n.bump(n.m("ADD", pl, n.m("MULTIPLY", b, .6)), .9, .012))
def k_cam(n, c): n.set(col=(.9, .95, .96, 1), rough=.02, trans=1., ior=1.45)
def k_camlik(n, c):      # dış pencere: koyu, yansıtan cam
    v = n.co(False); n.set(col=(.012, .016, .02, 1), rough=.04, spec=.9, alpha=.42, normal=n.bump(n.noise(v, 1.6, 2), .06, .02))
def k_cayli(n, c): n.set(col=(.62, .11, .015, 1), rough=.03, trans=.85, ior=1.34, coat=1., coatr=.02)
def k_sulu(n, c, sc=14): v = n.co(False); a = n.noise(v, sc, 7, .65); n.set(col=n.mix(n.rng(a, .3, .7), mul(c, .6), mul(c, 1.25)), rough=n.rng(a, .3, .7, .1, .32), sss=.1, coat=.5, coatr=.08, normal=n.bump(a, .3, .004))
def k_pirinc_tane(n, c): n.set(col=n.mix(n.rnd(), (.8, .74, .6, 1), (.9, .87, .78, 1)), rough=.38, sss=.25, spec=.5)
def k_yiyecek(n, c, rough=.4): v = n.co(); a = n.noise(v, 30, 6); col = n.mix(n.rng(a, .3, .7), mul(c, .7), mul(c, 1.15)); n.set(col=n.mix(n.ao(.02), mul(c, .35), col), rough=rough, sss=.15, normal=n.bump(a, .25, .002))
def k_patates(n, c): v = n.co(); a, b = n.noise(v, 14, 8, .7), n.voro(v, 26); col = n.mix(n.rng(a, .35, .68), (.30, .19, .085, 1), (.52, .37, .2, 1)); n.set(col=n.mix(n.rng(b, .08, .0), n.mix(n.ao(.1), (.06, .035, .018, 1), col), (.1, .06, .03, 1)), rough=.8, normal=n.bump(n.m("ADD", a, n.rng(b, 0, .12)), .4, .004))
def k_taze(n, c):        # duvara yeni sürülmüş ıslak boya: düzensiz kenar, parlak yüzey
    v = n.co(False); uv = n.n("SeparateXYZ"); n.l(n.n("TexCoord").outputs["UV"], uv.inputs[0]); k = lambda q: n.m("SUBTRACT", .5, n.m("ABSOLUTE", n.m("SUBTRACT", q, .5))); d = n.m("MINIMUM", k(uv.outputs[0]), k(uv.outputs[1])); a = n.noise(n.co(False, (6, 6, 1)), 5, 6, .7); f = n.noise(n.co(False, (30, 30, .8)), 2, 5)
    n.set(col=n.mix(n.rng(f, .3, .7), mul(c, .78), mul(c, 1.05)), rough=.22, coat=.7, coatr=.1, alpha=n.rng(n.m("SUBTRACT", d, n.m("MULTIPLY", a, .11)), -.006, .006), normal=n.bump(f, .35, .004))
def k_islak(n, c):       # kalın sürülmüş ıslak boya: rulo dokusu, akma izi, parlak
    v = n.co(False); a = n.noise(v, 130, 4, .65); f = n.noise(n.co(False, (22, 22, .7)), 2, 5); n.set(col=n.mix(n.rng(f, .3, .7), mul(c, .95), mul(c, 1.02)), rough=n.rng(a, .3, .7, .3, .45), coat=.3, coatr=.1, normal=n.bump(n.m("ADD", n.m("MULTIPLY", a, .6), f), .3, .003))
def k_toprak(n, c): v = n.co(False); a = n.noise(v, 40, 8, .75); n.set(col=n.mix(a, (.02, .012, .008, 1), (.1, .06, .035, 1)), rough=.97, normal=n.bump(a, 1., .012))
def k_saman(n, c): v = n.co(); n.set(col=n.mix(n.rnd(), mul(c, .55), mul(c, 1.25)), rough=.6, normal=n.bump(n.noise(n.co(sc=(1, 30, 30)), 30, 3), .3, .001))
def k_ip(n, c): v = n.co(sc=(1, 1, 1)); w = n.wave(v, 60, "DIAGONAL", 1.5); n.set(col=n.mix(w, mul(c, .5), c), rough=.95, normal=n.bump(w, .5, .0016))
def k_isik(n, c, e=6): n.set(col=(0, 0, 0, 1), ecol=c, emit=float(e))
def k_kozalak(n, c): v = n.co(); a = n.noise(v, 50, 6, .7); n.set(col=n.mix(n.ao(.03, .2, .85), (.02, .011, .007, 1), n.mix(a, (.09, .045, .022, 1), (.36, .22, .12, 1))), rough=.8, normal=n.bump(a, .5, .002))
def k_yolcizgi(n, c): v = n.co(False); a = n.noise(v, 16, 9, .72); n.set(col=n.mix(n.noise(v, 50), (.5, .48, .42, 1), (.74, .72, .66, 1)), rough=.85, alpha=n.rng(a, .41, .47), normal=n.bump(a, .3, .002))
def k_catlak(n, c): n.set(col=(.016, .011, .008, 1), rough=1.)
def k_kanat(n, c): v = n.co(False); n.set(col=n.mix(n.rng(n.noise(v, 90, 4), .35, .65), mul(c, .6), mul(c, 1.3)), rough=.45, sheen=.5)
def k_zar(n, c): k_kumas(n, c, 500, .5, .6)
def k_araba(n, c): v = n.co(False); a = n.noise(v, 3, 6, .6); n.set(col=n.mix(n.ao(.05, .2, .8), mul(c, .35), c), rough=n.rng(a, .3, .7, .16, .26), coat=1., coatr=.04, normal=n.bump(n.noise(v, 260, 2), .02, .0004))
def k_asfalt(n, c): v = n.co(False); a, b = n.voro(v, 190), n.noise(v, 1.3, 7, .62); k = n.noise(v, 320, 3); col = n.mix(n.rng(k, .45, .72), mul(c, .55), mul(c, 1.35)); n.set(col=n.mix(n.rng(b, .35, .68), mul(c, .62), col), rough=n.rng(b, .3, .7, .62, .9), normal=n.bump(k, .5, .002))
def k_kure(n, c):      # yerküre: deniz, kıta lekeleri, enlem boylam çizgileri
    v = n.co(False); a = n.noise(v, 9, 8, .58); kara = n.rng(a, .505, .525); k2 = n.mix(n.rng(n.noise(v, 22, 5), .35, .65), (.16, .30, .07, 1), (.52, .40, .16, 1)); n.set(col=n.mix(kara, mul(c, 1.), k2), rough=.28, coat=.5, coatr=.1)
def k_ayna(n, c): v = n.co(False); s = n.noise(v, 7, 6, .6); n.set(col=n.mix(n.ao(.03), mul(c, .3), c), metal=1., rough=n.rng(s, .35, .75, .07, .2))
def k_mermer(n, c): v = n.co(False); a = n.noise(v, 2.2, 9, .62, 1.6); ve = n.rng(n.m("ABSOLUTE", n.m("SUBTRACT", a, .5)), .0, .05); n.set(col=n.mix(ve, mul(c, .42), n.mix(n.rng(n.noise(v, 5, 5), .3, .7), mul(c, .86), c)), rough=.16, coat=.4, coatr=.06)
def k_renklicam(n, c): n.set(col=c, rough=.05, trans=.75, ior=1.4, coat=.6, coatr=.03)
def k_karo(n, c): v = n.co(False); a = n.noise(v, 3, 7, .62); r = n.rng(n.rnd(), 0, 1, .86, 1.12); hs = n.n("HueSaturation"); n.l(n.mix(n.rng(a, .3, .7), mul(c, .8), mul(c, 1.1)), hs.inputs["Color"]); n.l(r, hs.inputs["Value"]); n.set(col=n.mix(n.ao(.03), mul(c, .4), hs.outputs[0]), rough=n.rng(n.noise(v, 9, 7, .7), .3, .7, .14, .42), coat=.3, coatr=.1, normal=n.bump(a, .06, .003))
def k_sac(n, c): v = n.co(sc=(1, 30, 30)); a = n.noise(v, 30, 4); n.set(col=n.mix(a, mul(c, .6), mul(c, 1.9)), rough=.3, coat=.35, coatr=.2, normal=n.bump(a, .5, .001))
def k_melas(n, c): v = n.co(False); a = n.noise(v, 2.4, 4, .5); n.set(col=n.mix(n.rng(a, .3, .7), mul(c, 1.6), mul(c, 3.6)), rough=n.rng(n.noise(v, 9, 4), .3, .7, .09, .2), coat=.35, coatr=.03, sss=.06, ior=1.5, normal=n.bump(a, .25, .02))
def k_cayir(n, c):       # çayır zemini: otlu, lekeli
    v = n.co(False); a, b, f = n.noise(v, .9, 7, .62), n.noise(v, 9, 7, .7), n.noise(n.co(False, (60, 60, 6)), 3, 6, .75); col = n.mix(n.rng(a, .3, .7), mul(c, .62), mul(c, 1.25)); col = n.mix(n.rng(b, .55, .72, 0, .5), col, (c[0] * 1.7, c[1] * 1.25, c[2] * .9, 1)); n.set(col=n.mix(n.rng(f, .3, .6), mul(c, .35), col), rough=.95, spec=.15, normal=n.bump(n.m("ADD", f, n.m("MULTIPLY", b, .5)), .9, .03))
def k_orman(n, c, sc=1.1):   # uzaktaki orman: ağaç tepeleri
    v = n.co(False); q = n.noise(v, 2.2, 5, .6); d = n.voro(v, sc); d2 = n.voro(v, sc * 2.7); h = n.m("SUBTRACT", 1, n.m("ADD", n.m("MULTIPLY", d, .8), n.m("MULTIPLY", d2, .3))); col = n.mix(n.rng(h, .1, .75), mul(c, .3), mul(c, 1.2)); n.set(col=n.mix(n.rng(q, .35, .7, 0, .6), col, mul(c, .6)), rough=1., spec=.05, normal=n.bump(h, 1., .5))
def k_yoltoprak(n, c): v = n.co(False); a, b, f = n.noise(v, 1.6, 7, .6), n.noise(v, 14, 8, .72), n.noise(v, 90, 4, .7); col = n.mix(n.rng(a, .3, .7), mul(c, .6), mul(c, 1.15)); col = n.mix(n.rng(b, .5, .7, 0, .6), col, mul(c, .5)); n.set(col=n.mix(n.rng(f, .6, .74, 0, .6), col, mul(c, 1.6)), rough=.97, spec=.15, normal=n.bump(n.m("ADD", b, n.m("MULTIPLY", f, .4)), .7, .012))
def k_kil(n, c):         # kısa hayvan kılı
    v = n.co(False); f = n.noise(n.co(False, (.35, 1, 1)), 260, 4, .7); a = n.noise(v, 3.5, 6, .6); col = n.mix(n.rng(a, .3, .7), mul(c, .7), mul(c, 1.35)); col = n.mix(n.rng(f, .45, .7, 0, .7), col, mul(c, 2.2)); col = n.mix(n.rng(n.noise(v, 8, 7, .7), .6, .7, 0, .7), col, (.13, .085, .05, 1)); n.set(col=n.mix(n.ao(.07, .2, .85), mul(c, .3), col), rough=.7, sheen=.12, spec=.22, normal=n.bump(f, .6, .003))
def k_yumru(n, c): v = n.co(False); a, b = n.noise(v, 22, 8, .7), n.noise(v, 70, 5, .7); col = n.mix(n.rng(a, .35, .68), mul(c, .5), mul(c, 1.15)); n.set(col=n.mix(n.rng(b, .62, .7), col, (.05, .03, .016, 1)), rough=.85, spec=.2, normal=n.bump(n.m("ADD", a, n.m("MULTIPLY", b, .4)), .5, .004))
def k_ten(n, c): v = n.co(False); a = n.noise(v, 30, 6, .7); n.set(col=n.mix(n.ao(.02), mul(c, .5), n.mix(n.rng(a, .3, .7), mul(c, .82), mul(c, 1.1))), rough=.38, sss=.15, normal=n.bump(a, .3, .002))
K = {k[2:]: v for k, v in globals().items() if k.startswith("k_")}
ahsap = "ahsap"; T = {     # eşya -> renk -> (malzeme, seçenekler) ; "*" eşyanın geri kalanı
 "kova": {"#e0382b": "boyalimetal", "#a81f18": "boyalimetal", "#f2c4ae": ("celik", "#aeb2b2", dict(rough=.42)), "#c98a4a": ahsap}, "kozalak": {"*": "kozalak"},
 "bot": {"#262a34": ("deri", "#17181b", dict(rough=.2, coat=.7)), "#343a48": ("deri", "#1d1f24", dict(rough=.3)), "#7a4a2a": ("lastik", "#2a211b", {}), "#c98f5a": ("deri", "#8f5f38", {}), "#f0d9a0": ("ip", "#b89d6c", {}), "#ffffff": None, "#5a3a2a": ("kumas", "#4a3526", {})},
 "valiz": {"#d23a2a": ("deri", "#8e2c20", dict(rough=.4)), "#a3241b": ("deri", "#5f1c15", {}), "#7a4526": ("deri", "#6a3f22", {}), "#f4e6c0": "kagit", "*": "kagit"}, "takvim": {"*": "kagit", "#8a5a34": "ip"},
 "pano": {"#b8763a": ("ahsap", "#9a6738", dict(rough=.42)), "#9a5f2c": ahsap, "#d8352a": "plastik", "#2f5fb0": "plastik", "#55606a": "kagit", "*": "kagit"}, "pano_bos": {"#b8763a": ("ahsap", "#9a6738", dict(rough=.42)), "#9a5f2c": ahsap, "#d8352a": "plastik", "#2f5fb0": "plastik", "#55606a": "kagit", "*": "kagit"}, "cetvel": {"#f2c43a": ("ahsap", "#c99a50", dict(rough=.35)), "#4a3424": ("kagit", "#1d1512", {})},
 "tabak": {"#f4f0e6": "seramik", "#3f6fb0": "seramik", "#fff6dc": "pirinc_tane", "#f0dcb0": ("yiyecek", "#d9c08c", {}), "#d8502a": ("sulu", "#b8421a", {}), "#4f9a3a": "yaprak"}, "saat": {"#c42a1e": ("boyalimetal", "#a8281e", dict(wear=.1, rough=.2)), "#8f1a12": ("boyalimetal", "#7a1a14", dict(wear=.1, rough=.25)), "#eadfbe": "kagit", "#33261f": ("plastik", "#151210", {}), "#4a7a3a": "plastik"},
 "ranza": {"#3f7088": ("boyalimetal", "#4a6a78", dict(wear=.6)), "#2f5568": ("boyalimetal", "#3a525e", dict(wear=.6)), "#f7efdc": ("kumas", "#dcd6c8", {}), "#fffaf0": ("kumas", "#e6e1d6", dict(fold=1.1)), "#cc3426": ("kumas", "#8e3024", dict(sc=240, fold=1.3, dens=2.)), "#e8cfa0": ("kumas", "#c9b48a", {}), "#b8743f": ahsap}, "fener": {"#d8352a": ("plastik", "#a82a20", {}), "#2f3338": "lastik"},
 "supurge": {"#d08a44": ahsap, "#b8342f": ("ip", "#8a2c28", {}), "#e8c34a": ("saman", "#c9a860", {}), "#cfa030": ("saman", "#a8843f", {})}, "kazan": {"#e2702a": ("sulu", "#c2561c", dict(sc=9)), "#f2d06a": ("yiyecek", "#d8b458", {}), "#5f9a3a": "yaprak"}, "kelebek_kanat": {"*": "kanat"}, "kelebek_govde": {"*": "kumas"},
 "tabela": {"*": ("ahsap", None, dict(rough=.62, old=.7))}, "direk": {"*": ("ahsap", None, dict(rough=.7, old=.7))}, "direk_dip": {"#5f9a2e": "yaprak", "*": "tas"}, "cay": {"#dfeef2": "cam", "#b8401a": "cayli", "#f4f0e6": "seramik", "#d8352a": "seramik", "#ffffff": "pirinc_tane"}, "kavanoz": {"#e0503a": "sulu", "#f7efd6": "kagit", "#5a3a2a": "kagit", "#e8b93a": ("boyalimetal", "#c9a04a", {})},
 "kisla": {"#d9a866": ("siva", "#cfa778", {}), "#4f7f34": ("boyaliahsap", "#4a6a3a", {}), "#416b2b": ("boyaliahsap", "#3a5630", dict(wear=.8)), "#f6f0e0": ("siva", "#d9d0bc", dict(k=.7)), "#d8ccb0": ("siva", "#b8ab90", {}), "#3f74b0": "camlik", "#4a3a2c": ("boyaliahsap", "#3a2c20", dict(wear=.3)), "#5f4a36": ("ahsap", "#5a4028", {}), "#e9dfc8": ("tas", "#b8ac96", {}), "#b0603c": ("kiremit", "#9a5638", {}), "#b8432a": ("kiremit", "#9c4c30", {}), "#c85033": ("kiremit", "#ae5a3a", {}), "#a33a24": ("kiremit", "#84402a", {}), "#7f8a90": ("celik", "#8a8f90", dict(rough=.55)), "#f4e2b8": ("zar", "#d8cdb2", {}), "#b8623a": "kiremit", "#4f8f34": "yaprak", "#6aa83e": "yaprak", "#ffe2a0": ("isik", "#ffd9a0", dict(e=2)), "*": "yaprak"},
 "zemin_tas": {"#5f9a2e": "yaprak", "#4f8426": "yaprak", "#5c4c40": "catlak", "#f3eee2": "yolcizgi", "#7d6a5a": ("tas", "#8f8476", {}), "#87735f": ("tas", "#9a8c7a", {}), "#735f51": ("tas", "#80766a", {})}, "zemin_tahta": {"#222222": ("catlak", None, {}), "*": ("ahsap", None, dict(rough=.4, old=.3, floor=True))},
 "oda_duvar": {"#aaaaaa": "duvarboya", "#efe6cf": "plastik", "*": "boyaliahsap"}, "pencere": {"#a8d8f0": ("isik", None, dict(e=3.2)), "#e0604a": ("kumas", "#a84a38", dict(fold=.5)), "#f2c43a": ("ip", "#c9a04a", {}), "#8a5a34": ahsap, "*": ("boyaliahsap", None, dict(wear=.3))},
 "tezgah": {"#4f8f8a": "boyalimetal", "#3f7672": "boyalimetal", "#3a4448": "boyalimetal"}, "raf": {"#3a3a40": "boyalimetal", "*": "ahsap"}, "ilan_panosu": {"#a89a88": "tas", "#4f7f34": "boyalimetal", "#3f682a": "boyalimetal", "#d8352a": "plastik", "*": ("ahsap", None, dict(rough=.7, old=.7))}, "kenar_tasi": {"#f3eee2": "boyalitas", "#5f9a2e": "yaprak", "#8f8272": "catlak"}, "sokak_lambasi": {"#ffe6a8": ("isik", "#ffe0a8", dict(e=1.2)), "*": ("boyalimetal", "#26302c", dict(wear=.2, rough=.42))},
 "bank": {"#2f4038": ("boyalimetal", "#26302c", {}), "*": ("ahsap", None, dict(rough=.55, old=.8))}, "cop_kovasi": {"#2f3338": "lastik", "*": ("boyalimetal", None, dict(wear=.8, rough=.42))}, "cuval": {"#b98a4e": ("cuval", "#9c7c50", {}), "#9a703a": "ip", "#e0c890": "ip", "*": "patates"}, "rulo": {"#ffd83a": ("kumas", "#d9b040", dict(sc=300, dens=3.)), "*": "plastik"},
 "duvar": {"#a5764a": ("siva", "#8f7a62", {}), "#5d8a3a": ("tas", "#7a8468", {}), "*": ("tas", None, {})}, "radyator": {"*": ("boyalimetal", "#cfc8b8", dict(wear=.35, rough=.36))}, "tavan_lambasi": {"#4f7f34": ("boyalimetal", "#3f5f34", dict(wear=.1, rough=.22)), "#fff8e0": ("boyalimetal", "#e0d8c4", dict(wear=0., rough=.3)), "#fff1b8": ("isik", "#ffd9a0", dict(e=30)), "#2f3338": "lastik"}, "saksi": {"#c8623a": ("kiremit", "#a8603e", {}), "#a84e2c": "kiremit", "#4a3424": "toprak", "*": "yaprak"}, "cam": {"*": "kabuk"}, "agac": {"*": "kabuk"},
 "berber_koltugu": {"#a82c2c": ("deri", "#7a2420", dict(rough=.28, coat=.45)), "#7a1c1e": ("deri", "#571814", dict(rough=.3)), "#f4ecd8": "seramik", "#2f3338": "lastik"}, "berber_aynasi": {"#7a4528": ("ahsap", "#6e4226", dict(rough=.34)), "#5a301c": ("ahsap", "#4a2a18", dict(rough=.4)), "#dfeaee": ("ayna", "#cfdadd", {}), "#fff1b8": ("isik", "#ffdca8", dict(e=5))},
 "berber_tezgahi": {"#8a5230": ("ahsap", "#7c4c2c", dict(rough=.36)), "#5f3820": ("ahsap", "#553520", dict(rough=.42)), "#efe9df": ("mermer", "#e6e0d6", {}), "#2f3338": "plastik", "#dfeef2": "cam", "#3f8fc0": ("renklicam", "#2f86c0", {}), "#d8a23a": ("renklicam", "#d08a20", {}), "#4f9a5a": ("renklicam", "#3f8a4a", {}), "#b84a3a": ("renklicam", "#b03a2a", {}), "#2f7fd0": ("renklicam", "#1f6fd0", {}), "#f4ecd6": "kagit", "#f4e6c0": "kagit", "#f4f0e6": "seramik", "#ffffff": ("kumas", "#f4f2ee", dict(fold=.2)), "#e8cfa0": ("saman", "#d8c090", {}), "#f7efdc": ("kumas", "#e6e1d6", dict(sc=240, dens=2.)), "#a8d0d8": ("kumas", "#8fb4bc", dict(sc=240, dens=2.)), "#e9a0a0": "seramik", "#c8402f": "plastik"},
 "vantilator": {"#6fa8a0": ("boyalimetal", "#6a9c94", dict(wear=.25, rough=.28)), "#4f857e": ("boyalimetal", "#4a7a74", {}), "#2f3338": "lastik", "#c8402f": "plastik"}, "vantilator_ayak": {"#6fa8a0": ("boyalimetal", "#6a9c94", dict(wear=.25, rough=.28)), "#4f857e": ("boyalimetal", "#4a7a74", {}), "#2f3338": "lastik", "#c8402f": "plastik"}, "vantilator_bas": {"#6fa8a0": ("boyalimetal", "#6a9c94", dict(wear=.25, rough=.28)), "#4f857e": ("boyalimetal", "#4a7a74", {}), "#2f3338": "lastik", "#c8402f": "plastik"}, "vantilator_kanat": {"#8ec4bc": ("plastik", "#86b8b0", dict(rough=.24))}, "vantilator_kafes": {}, "berber_diregi": {"#f4ecd8": "seramik", "#d8352a": "seramik", "#2f5fb0": "seramik", "#4a3a2c": "ahsap"},
 "makas_acik": {"#2f3338": "plastik"}, "makas_kapali": {"#2f3338": "plastik"}, "tarak": {"#a8622e": ("plastik", "#8a4a20", dict(rough=.2))}, "el_aynasi": {"#7a4528": ("ahsap", "#6e4226", dict(rough=.3)), "#dfeaee": ("ayna", "#cfdadd", {})}, "peruk": {"#1f1a1c": ("sac", "#1a1516", {}), "#3a3034": ("sac", "#2c2426", {}), "#c9a888": "kumas"},
 "onluk": {"#1f4468": ("kumas", "#1c3f63", dict(sc=300, fold=.1, dens=.7)), "#2f5f8a": ("kumas", "#2c5f8c", dict(sc=300, fold=.35, dens=.7)), "#f4ecd6": "kumas"}, "kasket": {"*": ("kumas", None, dict(sc=260, fold=.5, dens=2.4))}, "bez": {"#f2c43a": ("kumas", "#dca828", dict(sc=260, dens=2.5)), "#d8502a": "ip"}, "para": {"*": "kagit"}, "zemin_dama": {"#efe6d4": ("karo", "#ddd3c0", {}), "#3a3436": ("karo", "#2c2829", {}), "#8a8074": "tas"},
 "berber_cephe": {"#a85a3c": ("tas", "#93513a", {}), "#b8674a": ("tas", "#a36048", {}), "#94492f": ("tas", "#7d412e", {}), "#8f8272": ("tas", "#9a8e7e", {}), "#2f6a5a": "boyaliahsap", "#24523f": "boyaliahsap", "#3f74b0": "camlik", "#c9bda8": ("tas", "#b8ac96", {}), "#d8352a": ("kumas", "#b8342a", {}), "#f4ecd6": ("kumas", "#e6dcc4", {}), "#2f3338": ("boyalimetal", "#26302c", {}), "#fff1b8": ("isik", "#ffd9a0", dict(e=8))}}
MC = {}
_dem, _mes, _mes2 = ("boyalimetal", "#26282a", dict(wear=.3, rough=.45)), ("ahsap", "#6e4226", dict(rough=.42, old=.5)), ("ahsap", "#4f2e1a", dict(rough=.45, old=.5))
T.update({
 "ahsap_evler": {"#e9d7ae": ("siva", "#d8c594", {}), "#d9a98a": ("siva", "#c98f6c", {}), "#cfd3b4": ("siva", "#b9bd98", {}), "#4b3222": ("ahsap", "#4a3020", dict(rough=.72, old=.8)), "#5d4230": ("ahsap", "#5c402c", dict(rough=.72, old=.8)), "#a89a88": "tas", "#8f8272": "tas", "#3f74b0": "camlik", "#55606a": ("celik", "#6a7074", dict(rough=.5)), "#2f3338": _dem, "#5f7a4a": ("boyaliahsap", "#56703f", dict(wear=.9)), "#8a3f2f": ("boyaliahsap", "#7c382a", dict(wear=.9)), "#4a6478": ("boyaliahsap", "#43596a", dict(wear=.9)), "#b8432a": ("kiremit", "#9c4c30", {}), "#a33a24": ("kiremit", "#84402a", {}), "#c85033": ("kiremit", "#ae5a3a", {}), "#b8623a": "kiremit", "#6b4428": ("ahsap", "#6a4226", dict(rough=.6, old=.7)), "#ffe6a8": ("isik", "#ffd9a0", dict(e=1.5)), "*": "yaprak"},
 "arnavut_kaldirimi": {"#4a3a2c": "toprak", "#5f9a2e": "yaprak", "#d8b45a": "saman", "*": ("tas", None, {})},
 "tahta_sahne": {"#7a5232": ("ahsap", "#74502f", dict(rough=.7)), "#3a3a40": _dem, "#cdb488": "ip", "#e0a92e": ("kumas", "#d09a24", dict(fold=.4)), "#3a6ea5": ("kumas", "#2f5f94", dict(fold=.4)), "#f0e6cc": ("kumas", "#e6dabc", dict(fold=.4)), "*": ("ahsap", None, dict(rough=.66, old=.6))},
 "trampet": {"#a8622e": ("ahsap", "#9a5828", dict(rough=.3)), "#8f2f26": ("boyaliahsap", "#9a2f24", dict(wear=.5)), "#f2e6c8": ("deri", "#e2d2aa", dict(rough=.5, coat=0)), "#e6d6a8": "ip", "#5a3a24": ("deri", "#5a3a24", {})}, "tokmak": {"#c98a4a": ahsap, "#ead9b4": ("kumas", "#e0cfa8", {}), "#8f2f26": "ip"},
 "zurna": {"#8a4a24": ("ahsap", "#7c4220", dict(rough=.28)), "#e6d29a": "saman", "#1f1512": "catlak"}, "kepce": {"#9a6738": ahsap, "#d8862f": ("sulu", "#c8742a", {})}, "cekic": {"#3a3a40": _dem, "*": ("ahsap", None, {})}, "ekmek": {"#b9793a": ("yiyecek", "#a86a30", dict(rough=.8)), "*": ("kumas", None, {})}, "fici": {"#3a3a40": _dem, "*": ("ahsap", None, dict(rough=.6, old=.6))},
 "mese_masa": {"#7a4a2a": _mes, "#5f3820": _mes2, "#8f2f26": "deri", "#a83a2a": "deri", "#2f4a6a": "deri", "#1f1a1c": "plastik", "#efe0b8": "kagit", "#f0e4c4": "kagit", "#fff1b8": ("isik", "#ffcf80", dict(e=14))},
 "meclis_duvari": {"#dccba0": ("siva", "#cdb98a", dict(k=.5)), "#7a4a2a": _mes, "#5f3820": _mes2, "#b8ab96": ("tas", "#b0a48e", {}), "#a8d8f0": ("isik", "#dfeaf0", dict(e=2.4)), "#3a3f46": ("celik", "#3a3f46", dict(rough=.6)), "#2f3338": _dem, "#f0e4c4": "kagit", "#fff1b8": ("isik", "#ffcf80", dict(e=14)), "*": ("deri", None, {})},
 "tahta_araba": {"#3a3a40": _dem, "#e0bd62": ("saman", "#d2ae58", {}), "*": ("ahsap", None, dict(rough=.72, old=.8))}, "araba_tekeri": {"#3a3a40": _dem, "*": ("ahsap", None, dict(rough=.66, old=.7))},
 "dag_yolu": {"#6f8f3f": ("cayir", "#66853a", {}), "#a98559": ("yoltoprak", "#a07c52", {}), "#4f6f3a": ("orman", "#48683a", {}), "#5f7f5a": ("orman", "#587858", dict(sc=.7)), "#7f97a0": ("orman", "#8299a4", dict(sc=.4)), "#a89a88": "tas", "*": ("ahsap", None, dict(rough=.8, old=.9))}})
T.update({
 "tugla_evler": {"#9a8e80": "tas", "#bdb09a": ("tas", "#b0a48e", {}), "#3f74b0": "camlik", "#e8e0cc": ("boyaliahsap", "#d8d0ba", dict(wear=.6)), "#2f5a4a": ("boyaliahsap", "#2c5244", dict(wear=.6)), "#2f3338": ("boyalimetal", "#26282a", dict(wear=.5, rough=.5)), "#efe4c8": ("kumas", "#d8ccac", dict(fold=.3)), "#3f5f4a": ("boyaliahsap", "#385642", dict(wear=.5)), "#6b2f26": ("boyaliahsap", "#642a22", dict(wear=.5)), "*": ("tas", None, {})},
 "melas_deposu": {"#8a9298": ("boyalimetal", "#66707a", dict(wear=.9, rough=.5)), "#747c82": ("boyalimetal", "#545d66", dict(wear=.9, rough=.45)), "#5f3a22": ("boyalimetal", "#3c2010", dict(wear=.1, rough=.4)), "#4f2f1a": ("boyalimetal", "#301a0c", dict(wear=.15, rough=.34)), "#2a1208": "melas", "#2f3338": _dem, "#a8342a": ("boyalimetal", "#9c2e24", dict(wear=.6))},
 "boyaci_iskelesi": {"#b8864f": ("ahsap", None, dict(rough=.7, old=.7)), "#cdb488": "ip", "#8b949c": "celik", "#4a2a16": ("sulu", "#4a2a16", {})}, "boya_fircasi": {"#c98a4a": ahsap, "#d8c49a": "saman", "#4a2a16": ("sulu", "#4a2a16", {})}, "melas_bakraci": {"#2a1208": "melas", "#6e767c": "celik", "#aeb7bd": ("celik", "#a8aeb0", dict(rough=.4))},
 "melas_dalgasi": {"#2a1208": "melas", "#a8743f": ("ahsap", None, dict(rough=.6)), "#9a4f38": "tas", "#8a9298": ("boyalimetal", "#7e8890", dict(wear=.9))}, "melas_golu": {"#2a1208": "melas", "#a8743f": ("ahsap", None, dict(rough=.6)), "#9a4f38": "tas", "#8a9298": ("boyalimetal", "#7e8890", dict(wear=.9)), "#2c2624": ("kumas", "#2c2624", dict(fold=.3)), "#6b2f26": "ip"},
 "kursu": {"#7a4a2a": _mes, "#5f3820": _mes2, "#efe0b8": "kagit"}, "gazete": {"*": "kagit"}, "percin_parca": {"*": ("celik", "#9aa0a2", {})}, "sac_levha": {"#2a1208": "melas", "*": ("boyalimetal", "#7e8890", dict(wear=.9))}, "buyutec": {"#5f3820": _mes2, "#dfeef2": "cam"}})
_hay = {"#3a3236": ("kil", "#1f191b", {}), "#2a2428": ("kil", "#2a2326", {}), "#d89a92": ("ten", "#cf8d84", {}), "#a85f5c": ("ten", "#9c5450", {}), "#4a3c34": ("plastik", "#3a2e28", {}), "#14100f": ("plastik", "#0c0909", dict(rough=.12)), "#f4ecd8": ("plastik", "#efe6d2", dict(rough=.15)), "#ffffff": "plastik"}; _ada = {"#2f5f74": None, "#4f6f3a": ("orman", "#45633a", dict(sc=.5)), "#5f7f6a": ("orman", "#4c6a5c", dict(sc=.3)), "#8aa0aa": ("orman", "#8ba0aa", dict(sc=.12))}
T.update({"domuz_yer": _hay, "domuz_cigne": _hay, "domuz_bak": _hay, "patates": {"#a9824a": ("yumru", "#8a6334", {}), "#5f4430": "toprak"}, "patates_bahcesi": {"#4a3424": "toprak", "#a9824a": ("yumru", "#8a6334", {}), "*": ("ahsap", None, dict(rough=.8, old=.9))},
 "kutuk_ev": {"#3f74b0": "camlik", "#9a8e80": "tas", "#2f3338": _dem, "*": ("ahsap", None, dict(rough=.78, old=.8))}, "sahil": {**_ada, "#6f8f3f": ("cayir", "#6a8a3c", {}), "#c2ab7c": ("yoltoprak", "#b8a070", {}), "#a89a88": "tas"},
 "cadir": {"#e9e0c8": ("kumas", "#ddd3ba", dict(fold=.35)), "#cfc4a8": ("kumas", "#c9bea2", dict(fold=.35)), "#8a5a34": ahsap, "#cdb488": "ip", "#8f7a52": "saman"}, "top": {"#4f6a52": ("boyaliahsap", "#4a644c", dict(wear=.7)), "#3f5643": ("boyaliahsap", "#3c5240", dict(wear=.7)), "#3a3a40": _dem, "*": ahsap},
 "savas_gemisi": {"#2a2624": ("boyaliahsap", "#25211f", dict(wear=.2)), "#e6dcc2": ("boyaliahsap", "#dccfae", dict(wear=.3)), "#e9e0c8": ("kumas", "#e2d8be", dict(fold=.2)), "#3a2f28": "ip", "#14100f": ("plastik", "#0c0a09", dict(rough=.7)), "#3a3a40": _dem, "*": ahsap},
 "guverte": {**_ada, "#b08a5c": ("ahsap", "#a9855a", dict(rough=.62, old=.6)), "#6e4628": ("ahsap", "#6a4226", dict(rough=.45)), "#e6dcc2": ("boyaliahsap", "#dccfae", dict(wear=.5)), "#2a2624": ("boyaliahsap", "#25211f", dict(wear=.4)), "#cdb488": "ip", "#3a3a40": _dem}})
_kirmizi = {"#c8402f": ("plastik", "#b8331f", dict(rough=.22)), "#8f2a20": ("plastik", "#7a2016", {}), "#2f3338": "plastik"}; _kdem = ("boyalimetal", "#3f464e", dict(wear=.15, rough=.4))
T.update({
 "telefon": {**_kirmizi, "#f4ecd6": ("plastik", "#e6dcc4", {}), "#8fc8a0": ("isik", "#8fd8a0", dict(e=1.2))}, "telefon_yatak": {**_kirmizi, "#f4ecd6": ("plastik", "#e6dcc4", {}), "#8fc8a0": ("isik", "#8fd8a0", dict(e=1.2))}, "ahize": _kirmizi, "ahize_sade": _kirmizi, "ahize_ev": _kirmizi, "ahize_yatik": _kirmizi,
 "cagri_masasi": {"#d8b07a": ("ahsap", "#c89a62", dict(rough=.35, old=.1)), "#a8804c": "plastik", "#4f5660": _kdem, "#3f7f9a": ("kumas", "#3a7892", dict(sc=240, dens=2.)), "#2f6278": "ip", "#2f3338": ("plastik", "#1c1f22", {}), "#f2c43a": "kagit", "#e9a0a0": "kagit", "#f4ecd6": "kagit"},
 "ofis_koltugu": {"#3a4650": ("kumas", "#37444e", dict(sc=240, dens=2.)), "#2b353d": "lastik", "#2f3338": ("plastik", "#1c1f22", {})},
 "cicek": {"#c8623a": ("siva", "#b8603a", dict(k=.25)), "#a84e2c": ("siva", "#98502e", dict(k=.25)), "#4a3424": "toprak", "#4f9a3a": ("yaprak", "#4c8a34", {}), "#3f8230": ("yaprak", "#3a7428", {}), "#6fa84a": ("yaprak", "#6a9a44", {}), "#e0302a": ("yaprak", "#d8281e", {}), "#c8221f": ("yaprak", "#b81c18", {}), "#f2c43a": "kagit"},
 "sulama_kabi": {"#6fa8a0": ("boyalimetal", "#6a9c94", dict(wear=.5, rough=.3)), "#4f857e": ("boyalimetal", "#4a7a74", {}), "#3f7fa8": ("renklicam", "#3f7fa8", {})}, "ahize_yatakta": _kirmizi, "telefon_kapali": {**_kirmizi, "#f4ecd6": ("plastik", "#e6dcc4", {}), "#8fc8a0": ("isik", "#8fd8a0", dict(e=1.2))}, "ahize": _kirmizi, "ahize_sade": _kirmizi, "ahize_ev": _kirmizi, "ahize_yatik": _kirmizi,
 "cagri_masasi": {"#d8b07a": ("ahsap", "#c89a62", dict(rough=.35, old=.1)), "#a8804c": "plastik", "#4f5660": _kdem, "#3f7f9a": ("kumas", "#3a7892", dict(sc=240, dens=2.)), "#2f6278": "ip", "#2f3338": ("plastik", "#1c1f22", {}), "#f2c43a": "kagit", "#e9a0a0": "kagit", "#f4ecd6": "kagit"},
 "ofis_koltugu": {"#3a4650": ("kumas", "#37444e", dict(sc=240, dens=2.)), "#2b353d": "lastik", "#2f3338": ("plastik", "#1c1f22", {})},
 "cicek": {"#c8623a": ("siva", "#b8603a", dict(k=.25)), "#a84e2c": ("siva", "#98502e", dict(k=.25)), "#4a3424": "toprak", "#4f9a3a": ("yaprak", "#4c8a34", {}), "#3f8230": ("yaprak", "#3a7428", {}), "#6fa84a": ("yaprak", "#6a9a44", {}), "#e0302a": ("yaprak", "#d8281e", {}), "#c8221f": ("yaprak", "#b81c18", {}), "#f2c43a": "kagit"},
 "sulama_kabi": {"#6fa8a0": ("boyalimetal", "#6a9c94", dict(wear=.5, rough=.3)), "#4f857e": ("boyalimetal", "#4a7a74", {}), "#3f7fa8": ("renklicam", "#3f7fa8", {})}, "cerceve": {"#a87f28": "pirinc", "#4a3424": "ahsap", "#f4ecd6": "kagit"},
 "zemin_hali": {"#3a444e": "lastik", "*": ("kumas", None, dict(sc=120, fold=.1, dens=3.))}, "su_sebili": {"#a8d0e8": ("renklicam", "#9cc8e4", {}), "#5f9fd0": ("renklicam", "#4f94cc", {}), "#f4ecd6": "kagit"},
 "bolme_sirasi": {"#8fa8a8": ("kumas", "#869e9e", dict(sc=240, dens=2., fold=.1)), "#7a9494": ("kumas", "#748c8c", dict(sc=240, dens=2., fold=.1)), "#d8dde0": ("boyalimetal", "#c4c8ca", dict(wear=.1)), "#d8352a": "plastik", "#2f5fb0": "plastik", "#2f3338": "plastik", "*": "kagit"},
 "modem": {"#2f3338": "plastik", "#7a2a24": "plastik"}, "priz": {}, "fis": {}, "fis_ucu": {}, "berjer": {"#c98a6a": ("kumas", "#b87858", dict(sc=200, fold=.3, dens=2.)), "#a86a4c": "ip", "#8f5238": "deri", "#7a4528": "ahsap"}, "sehpa": {"#f7f2e6": ("kumas", "#ece4d2", {}), "*": ("ahsap", None, dict(rough=.3))}})
_sira = ("ahsap", "#c08c50", dict(rough=.34, old=.45)); _sira2 = ("ahsap", "#a87440", dict(rough=.36, old=.5)); _boru = ("boyalimetal", "#48746e", dict(wear=.45, rough=.36)); _kap = lambda c: ("deri", c, dict(rough=.45))
_cilt = {c: _kap(c) for c in ("#8f2f26", "#2f5f8a", "#c9a24a", "#3f7a52", "#7a4a8a", "#c8622e", "#4a8a8a", "#1f4468")}
T.update({
 "okul_sirasi": {"#d09a5a": _sira, "#b57f44": _sira2, "#8f5f30": ("ahsap", "#855628", {}), "#4f7f78": _boru, "#2f3338": "lastik", "#f4ecd6": "kagit", "#8a94a0": "kagit"}, "okul_oturagi": {"#d09a5a": _sira, "#b57f44": _sira2, "#4f7f78": _boru},
 "kara_tahta": {"#2f5f4a": ("duvarboya", "#2c5a46", {}), "#9a6738": ("ahsap", "#8f5f34", {}), "#7a4f2a": ("ahsap", "#7a4f2a", {}), "#4a4f56": "kumas", "*": ("siva", None, dict(k=.3))},
 "ogretmen_masasi": {"#9a5f34": ("ahsap", "#8f5630", dict(rough=.32, old=.3)), "#7a4828": ("ahsap", "#6e4024", dict(rough=.36, old=.3)), "#b5763f": ("ahsap", "#a86c3a", dict(rough=.32, old=.3))}, "kitaplar": {**_cilt, "#f0e4c4": "kagit", "#f4ecd6": "kagit", "#d8352a": "kumas"}, "ders_kitabi": {**_cilt, "*": "kagit"}, "kagit": {"*": "kagit"},
 "kalem": {"#e0b888": "ahsap"}, "masa_lambasi": {"#c8402f": ("boyalimetal", "#b03426", dict(wear=.15, rough=.25)), "#fff1b8": ("isik", "#ffd9a0", dict(e=9))}, "yerkure": {"#3f7fa8": ("kure", "#2f6f9c", {}), "#7a4828": "ahsap"},
 "askilik": {"#9a6738": "ahsap", "#c8402f": ("kumas", "#b03a2a", dict(sc=260, dens=2., fold=.5)), "#8f2a20": ("kumas", "#802a20", dict(sc=260, dens=2., fold=.5)), "#3f7a9a": ("kumas", "#3a708e", dict(sc=260, dens=2., fold=.5)), "#2c5670": ("kumas", "#2a5068", dict(sc=260, dens=2., fold=.5)), "#6a4a2e": "deri", "#e0a92e": ("kumas", "#d09a28", dict(fold=1.2)), "#b8831c": ("kumas", "#b8831c", dict(fold=1.2)), "#2f3338": "plastik", "*": ("kumas", None, dict(sc=180, dens=3., fold=.4))},
 "sinif_dolabi": {"#d09a5a": _sira, "#a8743c": _sira2, "#dfeef2": "cam", "#f4ecd6": "kagit", **_cilt}})
_taksi = {"#f2b51e": ("araba", "#e09400", {}), "#c98f12": ("boyalimetal", "#8a5f0c", dict(wear=0.)), "#22262a": ("plastik", "#16181a", dict(rough=.5)), "#2f3338": "lastik", "#1d2024": "lastik", "#f7f2e6": ("plastik", "#ece6d6", {}), "#d8352a": ("renklicam", "#c8281e", {}), "#f2a53a": ("renklicam", "#f0962a", {}), "#7a4a34": ("deri", "#744430", dict(rough=.42)), "#5c3424": ("deri", "#573020", dict(rough=.42)), "#fff1b8": ("isik", "#fff0d0", dict(e=3)), "#ffe9a0": ("isik", "#ffe2a0", dict(e=2.4)), "#f4ecd6": ("lastik", "#d8d2c4", {}),
  "#e4e6e4": ("celik", "#d2d6d8", dict(rough=.34)), "#b5764e": ("deri", "#a3623e", dict(rough=.42)), "#efe0bc": ("deri", "#e0cfa8", dict(rough=.5)), "#d9c8a4": ("kumas", "#cbb88f", dict(sc=260, dens=2.)), "#4a3f3a": ("kumas", "#4c3f38", dict(sc=130, dens=2.)), "#8a5a34": ("ahsap", "#7c4a28", dict(rough=.3, old=.1)), "#2b2b2e": ("kumas", "#2c2c30", dict(sc=300, dens=2.)), "#6fa8c8": ("plastik", "#5b9abd", dict(rough=.35)), "#4f86a6": ("plastik", "#3f7898", dict(rough=.4)), "#f3ead6": ("kumas", "#e9dec6", dict(sc=260, dens=2.))}
_apt = {"#d8b48a": ("siva", "#cfa672", dict(k=.5)), "#b98f66": ("siva", "#a87e52", {}), "#f0e6d2": ("tas", "#d8ccb4", {}), "#f7f2e6": ("boyaliahsap", "#e8e0ce", dict(wear=.2)), "#3f74b0": "camlik", "#ffe2a0": ("isik", "#ffca7a", dict(e=1.5)), "#ffe9b0": ("isik", "#ffe0a0", dict(e=3.)), "#c8503a": ("kumas", "#b8442e", dict(fold=.3)), "#e8dcc2": ("kumas", "#dccfb0", dict(fold=.3)), "#2f3338": ("boyalimetal", "#22262a", dict(wear=.2, rough=.45)), "#a8482f": ("tas", "#9c452c", {}), "#8a5a34": ("ahsap", None, dict(rough=.5)), "#b0a89a": ("tas", "#a59c8c", {}), "#4f8f3a": ("kumas", "#4a8236", {}), "#5a3a28": ("boyaliahsap", "#4e2f20", dict(wear=.3)), "#2f5f6a": ("boyaliahsap", "#2a5662", dict(wear=.3)), "#aeb7bd": "celik"}
def _aptr(duvar, d2, dograma): return {**_apt, "#d8b48a": ("siva", duvar, dict(k=.5)), "#b98f66": ("siva", d2, {}), "#2f5f6a": ("boyaliahsap", dograma, dict(wear=.3))}
_pen = {**_apt, "#f2c43a": ("kumas", "#e0b030", {}), "#6fa8c8": ("kumas", "#5f94b4", dict(fold=.3))}
T.update({"cephe_penceresi": _pen, "cephe_penceresi_b": _pen, "cephe_penceresi_c": _pen, "apartman_a": _apt, "apartman_b": _aptr("#b87468", "#96584e", "#3a5a34"), "apartman_c": _aptr("#8fa67c", "#6f865e", "#7a2f26"), "apartman_d": _aptr("#8fa3b0", "#6e8290", "#8a5a24"), "sokak_yolu": {"#4a4c50": ("asfalt", "#4c4d50", {}), "#f3eee2": "yolcizgi", "#5c4c40": "catlak", "#2f3338": "celik", "*": ("tas", None, {})},
 "araba": {**_taksi, "#ff3a2a": ("isik", "#ff2414", dict(e=3.5)), "#fff1b8": ("isik", "#ffedc4", dict(e=9)), "#3f74b0": ("plastik", "#0d1318", dict(rough=.08))}})
T.update({"taksi": _taksi, "taksi_ic": _taksi, "taksi_on": _taksi, "taksi_arka": _taksi, "taksi_kabin": _taksi, "bebek_koltugu": _taksi, "taksi_koltuk": _taksi, "taksi_yan": _taksi, "taksi_tekeri": _taksi, "direksiyon": _taksi, "taksimetre": {"#2f3338": ("plastik", "#1c1f22", {}), "#101a14": ("plastik", "#0c140f", dict(rough=.12))}, "cadde": {"#4a4c50": ("asfalt", "#4c4d50", {}), "#f3eee2": "yolcizgi", "#5c4c40": "catlak", "#3a3a40": _dem, "#2f3338": "lastik", "*": ("tas", None, {})}})
T["mudur_masasi"] = T["cagri_masasi"]
_ciz = ("ahsap", "#6a4024", dict(rough=.34)); _ciz2 = ("ahsap", "#4c2c18", dict(rough=.38)); _dos = ("boyalimetal", "#6f7a72", dict(wear=.35, rough=.42))
T.update({"buro_masa": {"#7a4a2a": _ciz, "#5f3820": _ciz2, "#2f3338": _dem}, "banker_lambasi": {"#2f6a4a": ("renklicam", "#1f5a38", {}), "#fff1b8": ("isik", "#ffdca0", dict(e=14))}, "makara_teyp": {"#6a7370": ("boyalimetal", "#5d6664", dict(wear=.3, rough=.45)), "#2f3338": ("plastik", "#16181a", {}), "#5f3820": _ciz2, "#5a3a24": ("plastik", "#2c1a10", dict(rough=.2)), "#f0e4c4": "plastik", "#a8342a": "plastik"},
 "dosya_dolabi": {"#7f8a82": _dos, "#6a756d": ("boyalimetal", "#657068", dict(wear=.45, rough=.4)), "#f0e4c4": "kagit", "#2f3338": _dem}, "ayakli_tahta": {"#8a5a34": ("ahsap", "#7a4c2a", dict(rough=.45)), "#26382f": ("duvarboya", "#1f3028", {}), "#f4f0e6": "kagit", "#5f3820": _ciz2, "#2f3338": "lastik"},
 "minibus": {"#4f6f7a": ("boyalimetal", "#3f6470", dict(wear=.25, rough=.28)), "#e6dcc2": ("boyalimetal", "#dccfae", dict(wear=.25, rough=.3)), "#3f74b0": "camlik", "#262a30": "lastik", "#fff1b8": ("renklicam", "#f4ecd0", {}), "#a8342a": ("renklicam", "#a82018", {}), "#3a342e": ("kumas", "#2a2622", {}), "#8a7a5a": ("kumas", "#8a7650", dict(fold=.3)), "#f4f0e6": ("boyalimetal", "#e6dfc8", dict(wear=.2)), "#d98a2a": ("renklicam", "#d07a18", {})}, "kedi_sepeti": {"#b08a5c": ("saman", "#a9824e", {}), "#8a6a48": ("saman", "#8a6640", {}), "#a8342a": ("kumas", "#8e2e28", dict(fold=.8))}, "dosya": {"#c9a46a": "kagit", "#f4f0e6": "kagit"}, "mama_kabi": {"#8a5230": ("yiyecek", "#7a4426", {})}})
_sb = {"#ffd83a": ("islak", "#ffc400", {}), "#f2c42a": ("islak", "#fabc00", {})}
T.update({"yemekhane": {"#d9cfae": ("siva", "#c9bd9a", {}), "#b0603c": ("kiremit", "#9a5638", {}), "#a89a88": ("tas", "#a2957f", {}), "#8f8272": ("tas", "#8b7f6c", {}), "#f6f0e0": ("boyaliahsap", "#d9d0bc", dict(wear=.5)), "#4f7f34": ("boyaliahsap", "#4a6a3a", dict(wear=.6)), "#3a4a3c": ("boyalimetal", "#33422f", dict(wear=.5)), "#3f74b0": "camlik", "#8a9298": ("boyalimetal", "#7e868a", dict(wear=.7, rough=.45)), "#f4e2b8": ("zar", "#d8cdb2", {}), "*": ("kiremit", None, {})},
 "islak_boya": _sb, "boya_kovasi": {**T["kova"], **_sb}, "soyacak": {"#d8352a": ("plastik", "#b8301f", {})}, "patates_yigini": {"#a9824a": ("yumru", "#8a6334", {}), "#8a6a3c": ("yumru", "#7a5830", {}), "#ead9a0": ("sulu", "#dcc888", {})},
 "el_arabasi": {"#4f7f34": ("boyalimetal", "#44703a", dict(wear=.7)), "#2f3338": ("boyalimetal", "#26282a", dict(wear=.5)), "#1d2024": "lastik", "#c98a4a": ahsap, "#8a9298": "celik", "#b98a4e": ("cuval", "#9c7c50", {}), "#a87c44": ("cuval", "#8c6e46", {}), "#e0c890": "ip"}})
def hafif(m, c):
    """Ayrıntılı yüzey yalnız kameranın gördüğü ışında hesaplanır; sekme ışınları sade renk görür (4-5 kat hız)."""
    t = m.node_tree; o = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL"); a = o.inputs[0].links[0].from_socket; lp = t.nodes.new("ShaderNodeLightPath"); d = t.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = c; x = t.nodes.new("ShaderNodeMixShader"); t.links.new(lp.outputs["Is Camera Ray"], x.inputs[0]); t.links.new(d.outputs[0], x.inputs[1]); t.links.new(a, x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0])
AGIR = {"melas", "taze", "isik", "cam", "camlik", "cayli", "ayna", "renklicam", "yolcizgi"}
def gmat(col, rough=.92, metal=0, env=0, emit=0, two=0):
    """esyalar.py içindeki mat() yerine geçer: renk + eşya adı -> gerçek malzeme."""
    src = col; col = BOYA.get(col, col); glow = col.endswith("!"); col = col.rstrip("!"); t = T.get(CUR, {}); r = t.get(src, 0)
    if r == 0:
        if src == "#e8b93a" and (env or metal): r = "pirinc"
        elif env and rough < .6 and src in ("#c9ced2", "#b9c0c6", "#8b949c", "#aeb7bd", "#87929a", "#d5dbde", "#d8dde0", "#9aa4aa"): r = ("celik", "#b4b6b6", dict(rough=max(.22, rough - .1)))
        elif src in ("#c9ced2", "#8b949c", "#9aa4aa"): r = ("celik", "#b4b6b6", {})
        elif emit > .5: r = ("isik", None, dict(e=4))
        else: r = t.get("*", "plastik")
    if r is None: return None
    if isinstance(r, str): r = (r, None, {})
    kind, c2, opt = r; c2 = None if src != col else c2
    if glow: kind, opt = "isik", dict(e=3.)
    if kind == "boyalitas": kind, opt, c2 = "tas", dict(paint=nat(col, .8, .8)), "#a89c8c"
    key = f"{kind}|{c2 or col}|{sorted((a, str(b)) for a, b in opt.items())}"
    if key not in MC: m = bpy.data.materials.new(key[:60]); K[kind](Nd(m), nat(c2 or col), **opt); kind in AGIR or hafif(m, mul(nat(c2 or col), .85)); m["k"] = src; MC[key] = m
    return MC[key]
_ob = G["ob"]; PARTS = []
def gob(me, m, loc=(0, 0, 0), rot=(0, 0, 0), crease=38):
    if m is None: return bpy.data.objects.new("yok", bpy.data.meshes.new("yok")) if 0 else _bos(me)
    o = _ob(me, m, loc, rot, crease); PARTS.append(o); return o
def _bos(me): o = bpy.data.objects.new("yok", me); me.materials.clear(); me.materials.append(None); return o
G["mat"], G["ob"] = gmat, gob
_rb = G["rbox"]
def join(name):
    """Parçaları tek ağda birleştirir; her parçaya kendi damar yönü (tane) ve rastgele tonu (rast) yazılır."""
    import numpy as np
    verts, loops, lt, mats, mi, sh, tane, rast, smooth = [], [], [], [], [], [], [], [], []; off = 0; R = random.Random(zlib.crc32(name.encode())); eoff = 0; SE = []
    for o in PARTS:
        me = o.data; n = len(me.vertices)
        if n == 0 or len(me.polygons) == 0: continue
        co = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3); M_ = np.array(o.matrix_basis); d = co.max(0) - co.min(0); ax = int(d.argmax()); tc = np.roll(co, -ax, 1) + [R.uniform(0, 40), R.uniform(0, 40), R.uniform(0, 40)]
        verts.append(co @ M_[:3, :3].T + M_[:3, 3]); tane.append(tc); rast.append(np.full(n, R.random(), np.float32)); nl = len(me.loops); q = np.empty(nl, np.int32); me.loops.foreach_get("vertex_index", q); loops.append(q + off); t = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get("loop_total", t); lt.append(t)
        m = me.materials[0]
        if m not in mats: mats.append(m)
        mi.append(np.full(len(t), mats.index(m), np.int32)); ev = np.empty(len(me.edges) * 2, np.int32); me.edges.foreach_get("vertices", ev); at = me.attributes.get("sharp_edge"); s = np.zeros(len(me.edges), bool)
        if at: at.data.foreach_get("value", s)
        SE.append(ev.reshape(-1, 2)[s] + off); off += n
    for o in PARTS: bpy.data.objects.remove(o)
    PARTS.clear(); v = np.concatenate(verts); lp = np.concatenate(loops); t = np.concatenate(lt); me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.astype(np.float32).ravel()); me.loops.add(len(lp)); me.loops.foreach_set("vertex_index", lp); me.polygons.add(len(t)); me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(t)[:-1]]).astype(np.int32)); me.polygons.foreach_set("material_index", np.concatenate(mi)); [me.materials.append(m) for m in mats]; me.update(calc_edges=True); me.polygons.foreach_set("use_smooth", [True] * len(t))
    se = np.concatenate(SE)
    if len(se):
        E = np.empty(len(me.edges) * 2, np.int32); me.edges.foreach_get("vertices", E); E = np.sort(E.reshape(-1, 2), 1).astype(np.int64); key = E[:, 0] * off + E[:, 1]; se = np.sort(se, 1).astype(np.int64); a = me.attributes.new("sharp_edge", "BOOLEAN", "EDGE"); a.data.foreach_set("value", np.isin(key, se[:, 0] * off + se[:, 1]))
    a = me.attributes.new("tane", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", np.concatenate(tane).astype(np.float32).ravel()); a = me.attributes.new("rast", "FLOAT", "POINT"); a.data.foreach_set("value", np.concatenate(rast)); return bpy.data.objects.new(name, me)
# ------------------------------------------------------------------ bitkiler: gerçek yaprak ve iğne
def raw(name, vs, fs, m, rast=None):
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); a = me.attributes.new("rast", "FLOAT", "POINT"); a.data.foreach_set("value", rast or [.5] * len(vs)); b = me.attributes.new("tane", "FLOAT_VECTOR", "POINT"); b.data.foreach_set("vector", [q for v in vs for q in v]); me.polygons.foreach_set("use_smooth", [True] * len(fs)); return me
def special(kind, col, **o): k = "x" + kind + col; MC.setdefault(k, None); MC[k] = MC[k] or (lambda m: (K[kind](Nd(m), nat(col, 1, 1), **o), kind in AGIR or hafif(m, mul(nat(col, 1, 1), .85)), m)[-1])(bpy.data.materials.new(k)); return MC[k]
def frame(d, up=V((0, 0, 1))): d = d.normalized(); s = d.cross(up); s = s.normalized() if s.length > 1e-3 else V((1, 0, 0)); return Matrix((s, s.cross(d) * -1, d)).transposed() if 0 else Matrix((s, d, s.cross(d))).transposed()
def igne(seed):
    r = random.Random(seed); vs, fs, ra = [], [], []; L = .2
    for i in range(130):
        u = r.random(); a = r.uniform(0, 2 * PI); p = V((0, u * L, 0)); d = V((math.cos(a) * .8, .75 + u * .5, math.sin(a) * .8)).normalized(); ln = r.uniform(.035, .058) * (1.05 - .35 * u); s = d.cross(V((math.sin(a), 0, -math.cos(a)))).normalized() * .0011; b = len(vs); g = V((0, 0, -.004)); vs += [p - s, p + s, p + d * ln * .6 + s * .9, p + d * ln + g, p + d * ln * .6 - s * .9]; fs.append((b, b + 1, b + 2, b + 3, b + 4)); ra += [r.random()] * 5
    b = len(vs); vs += [(-.003, 0, 0), (.003, 0, 0), (0, L, 0), (0, 0, .004)]; fs += [(b, b + 1, b + 2), (b, b + 3, b + 2), (b + 1, b + 3, b + 2)]; ra += [0] * 4; return raw(f"igne{seed}", vs, fs, special("yaprak", "#527a42"), ra)
def leaf(vs, fs, ra, p, d, n, L, W, r):
    s = d.cross(n).normalized(); q = r.random(); b = len(vs); prof = [(0, .08), (.25, .8), (.5, 1), (.78, .62), (1, 0)]
    for u, w in prof: c = p + d * L * u + n * L * (.16 * math.sin(u * PI)) - V((0, 0, L * .2 * u * u)); vs += [c - s * W * w / 2 + n * W * .12 * w, c, c + s * W * w / 2 + n * W * .12 * w]; ra += [q] * 3
    for i in range(4): k = b + i * 3; fs += [(k, k + 1, k + 4, k + 3), (k + 1, k + 2, k + 5, k + 4)]
def dalcik(seed, col="#4f7f34"):
    r = random.Random(seed); vs, fs, ra = [], [], []
    for i in range(26): u = r.random(); a = r.uniform(0, 2 * PI); leaf(vs, fs, ra, V((math.cos(a) * .02, u * .2, math.sin(a) * .02)), V((math.cos(a), .5, math.sin(a) * .8)).normalized(), V((-math.sin(a) * .2, .2, 1)).normalized(), r.uniform(.055, .085), r.uniform(.034, .046), r)
    return raw(f"dalcik{seed}", vs, fs, special("yaprak", col), ra)
def tutam(seed, h=.12):
    r = random.Random(seed); vs, fs, ra = [], [], []
    for i in range(46):
        a = r.uniform(0, 2 * PI); q = .055 * math.sqrt(r.random()); p = V((q * math.cos(a), q * math.sin(a), 0)); b = r.uniform(0, 2 * PI); H = h * r.uniform(.5, 1.25); bend = H * r.uniform(.2, .75); d = V((math.cos(b), math.sin(b), 0)); s = V((-d.y, d.x, 0)) * .0022; k = len(vs)
        for u in (0, .4, .75): c = p + d * bend * u * u + V((0, 0, H * (u - .12 * u * u))); vs += [c - s * (1 - u * .6), c + s * (1 - u * .6)]
        vs.append(p + d * bend + V((0, 0, H * .88))); fs += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4), (k + 4, k + 5, k + 6)]; ra += [r.random()] * 7
    return raw(f"tutam{seed}", vs, fs, special("yaprak", "#5a7a30"), ra)
def inst(C, me, M_): o = bpy.data.objects.new(me.name, me); o.matrix_world = M_; C.objects.link(o)
def tf(p, d, s=1, roll=0): return Matrix.Translation(p) @ frame(V(d)).to_4x4() @ Matrix.Rotation(roll, 4, "Y") @ Matrix.Scale(s, 4)
def trunk(H, r0, r1, z0=0, seed=1, flare=.5):
    f = lambda a, r, z: r * (1 + flare * max(0, .22 - z) / .22 * (.5 + .5 * math.cos(5 * a + 1)) + .07 * noise.noise(V((math.cos(a) * 1.6, math.sin(a) * 1.6, z * 1.1 + seed))) + .03 * noise.noise(V((math.cos(a) * 7, math.sin(a) * 7, z * 2)))); n = 70; return G["lathe"]([(r0 + (r1 - r0) * (i / n) ** .9, z0 + H * i / n) for i in range(n + 1)], gmat("#8a5230" if CUR == "cam" else "#7a5f48"), (0, 0, 0), (0, 0, 0), 72, f, 60)
def cam_gercek(C):
    r = random.Random(4); S = [igne(i) for i in range(5)]; trunk(4.85, .105, .012); tb = G["tube"]; bark = gmat("#8a5230"); z = 2.32
    for a, h in ((2.6, 1.62), (5.4, 1.9), (.9, .95)): d = V((math.cos(a), math.sin(a), .25)); tb([d * .05 + V((0, 0, h)), d * .12 + V((0, 0, h)), d * .2 + V((0, 0, h + .01))], .016, bark, 8)
    while z < 4.78:
        R = (4.98 - z) * .43 + .1; n = r.randint(7, 9); ph = r.uniform(0, 6)
        for i in range(n):
            a = ph + 2 * PI * i / n + r.uniform(-.2, .2); L = R * r.uniform(.8, 1.12); up = .18 + (z - 2.3) * .16; d = V((math.cos(a), math.sin(a), 0)); P = [V((0, 0, z)) + d * L * u + V((0, 0, L * (up * u - .48 * u * u + .1 * u ** 3))) for u in (0, .25, .5, .75, 1)]; tb(P, .0075 + .004 * R, bark, 6)
            k = max(4, int(L / .052))
            for j in range(k):
                u = .12 + .88 * (j + .5) / k; q = u * 4; f = min(3, int(q)); p = P[f].lerp(P[f + 1], q - f); dd = (P[f + 1] - P[f]).normalized(); sd = V((-d.y, d.x, 0)); w = (1 - u * .7) * L * .42
                for s in (-1, 1):
                    m = max(1, int(w / .13)); e = (dd * .75 + sd * s + V((0, 0, -.12))).normalized()
                    for t in range(m): inst(C, r.choice(S), tf(p + e * .13 * t, e + V((0, 0, r.uniform(-.12, .1))), r.uniform(.85, 1.2), r.uniform(0, 6)))
                inst(C, r.choice(S), tf(p, dd + V((r.uniform(-.2, .2), r.uniform(-.2, .2), .25)), r.uniform(.8, 1.1), r.uniform(0, 6)))
        z += .135 + .02 * r.random()
    for i in range(5): inst(C, S[0], tf(V((0, 0, 4.72 + i * .03)), (r.uniform(-.3, .3), r.uniform(-.3, .3), 1), .9, i))
def agac_gercek(C):
    r = random.Random(8); S = [dalcik(i, c) for i, c in enumerate(("#4f7f34", "#5a8a38", "#456f30", "#6a9440"))]; trunk(2.3, .17, .085, seed=3); tb = G["tube"]; bark = gmat("#7a5f48")
    Cn = [(0, 0, 3.15, 1.0)] + [(.78 * math.cos(a), .78 * math.sin(a), 2.65 + .2 * (i % 2), .66) for i, a in enumerate([2 * PI * i / 7 for i in range(7)])] + [(.5 * math.cos(a), .5 * math.sin(a), 3.6, .6) for a in (0, 2.1, 4.2)]; core = special("yaprak", "#22361a")
    for x, y, z, q in Cn:
        tb([(0, 0, 1.5), (x * .35, y * .35, 1.5 + (z - 1.5) * .5), (x * .8, y * .8, z)], .032, bark, 8); G["ball"](q * .72, (x, y, z), core, (1, 1, .85), 3, .4, 2.4)
        for i in range(int(330 * q * q)): n = V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(.1, 1))).normalized(); k = r.uniform(.72, 1.05); p = V((x, y, z)) + V((n.x, n.y, n.z * .88)) * q * k; inst(C, r.choice(S), tf(p, n + V((r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(-.2, .7))), r.uniform(.8, 1.35), r.uniform(0, 6)))
def cimen_gercek(C, w=24, d=1.1, n=2600):
    r = random.Random(17); S = [tutam(i) for i in range(6)]; G["rbox"]((w, d, .05), (0, 0, -.02), special("toprak", "#4a3a24"), .01); pet, yel, red, st = special("kagit", "#f4f0e6"), special("kagit", "#e0b030"), special("kagit", "#c8301e"), special("yaprak", "#4c7030")
    for i in range(n): inst(C, r.choice(S), Matrix.Translation((r.uniform(-w / 2, w / 2), r.uniform(-d / 2, d / 2), 0)) @ Matrix.Rotation(r.uniform(0, 6), 4, "Z") @ Matrix.Scale(r.uniform(.7, 1.5), 4))
    for i in range(110):
        x, q, h = r.uniform(-w / 2, w / 2), r.uniform(-d / 2, d / 3), r.uniform(.14, .24); G["tube"]([(x, q, 0), (x + .01, q, h)], .0022, st, 4, smooth=False); t0 = r.uniform(0, 1)
        vs, fs, ra = [], [], []; [leaf(vs, fs, ra, V((x + .01, q, h)), V((math.cos(t), -.35, math.sin(t))).normalized(), V((0, -1, .2)).normalized(), .024 if i % 3 else .032, .009 if i % 3 else .034, r) for t in [t0 + 2 * PI * k / (13 if i % 3 else 5) for k in range(13 if i % 3 else 5)]]; C.objects.link(bpy.data.objects.new("cicek", raw("cicek", vs, fs, pet if i % 3 else red, ra))); G["ball"](.007, (x + .01, q - .004, h), yel if i % 3 else special("plastik", "#1a1414"), sub=1)
def bahce_gercek(C):
    """Patates tarlası: karıklar ve çit modelden, fideler gerçek yapraktan."""
    G["patates_bahcesi"](); r = random.Random(66); S = [dalcik(30 + i, c) for i, c in enumerate(("#4a7434", "#557f3a", "#3f662e"))]; st = special("yaprak", "#5a7a3a")
    for j in range(5):
        for i in range(15):
            x, y = -3.0 + i * .43 + r.uniform(-.06, .06), -1.28 + j * .64 + r.uniform(-.05, .05)
            if abs(y) > 1.5 or (x > -.75 and x < 1.35 and j < 2): continue       # domuzun söktüğü yer
            for k in range(r.randint(6, 9)): a = r.uniform(0, 6.28); d = V((math.cos(a) * .8, math.sin(a) * .8, r.uniform(.6, 1.3))).normalized(); q = r.uniform(.1, .2); G["tube"]([(x, y, .06), tuple(V((x, y, .07)) + d * q)], .005, st, 5, smooth=False); [inst(C, r.choice(S), tf(V((x, y, .07)) + d * q * t, d + V((r.uniform(-.5, .5), r.uniform(-.5, .5), .1)), r.uniform(.75, 1.15), r.uniform(0, 6))) for t in (.55, .95)]
def sahil_gercek(C):
    """Ada kıyısı ve çayırın öne yakın ot tutamları."""
    G["sahil"](); r = random.Random(67); S = [tutam(50 + i, .1) for i in range(6)]
    for i in range(5200): x, y = r.uniform(-7.5, 7.5), r.uniform(-4.2, 9) if i % 2 else r.uniform(-4, 3); inst(C, r.choice(S), Matrix.Translation((x, y, -.03)) @ Matrix.Rotation(r.uniform(0, 6), 4, "Z") @ Matrix.Scale(r.uniform(.45, 1.15), 4))
# ------------------------------------------------------------------ hayvanlar: hayvan.py gövdesi + deri + tek tek kıl
def _ham_ag(ad, v, f, oz):
    me = bpy.data.meshes.new(ad); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.astype(np.float32).ravel()); me.loops.add(len(f) * 3); me.loops.foreach_set("vertex_index", f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, len(f) * 3, 3, dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set("use_smooth", [True] * len(f))
    for k, a in oz.items(): q = me.attributes.new(k, "FLOAT", "POINT"); q.data.foreach_set("value", np.asarray(a, np.float32))
    return me
def hayvan_deri(koyu, acik, ten, camur=(.115, .072, .038, 1), kab=.55):
    """Deri: ince kırışık, gözenek, kılın altından görünen ton; pembe (burun, kulak içi), ak ve çamur maskeleri."""
    k = "xderi" + str(koyu) + str(kab)
    if MC.get(k): return MC[k]
    m = bpy.data.materials.new(k); n = Nd(m); at = lambda a: n.n("Attribute", attribute_name=a).outputs["Fac"]; v = n.co(False); big, mid, fine = n.noise(v, 9, 6, .6), n.noise(v, 55, 6, .7), n.noise(v, 260, 3, .7); w1, w2 = n.voro(n.co(False, (1, 1, 1.7)), 120, "DISTANCE_TO_EDGE"), n.voro(v, 340, "DISTANCE_TO_EDGE"); kr = n.m("ADD", n.rng(w1, 0, .22), n.m("MULTIPLY", n.rng(w2, 0, .25), .5))
    col = n.mix(n.rng(big, .3, .7), mul(koyu, .7), mul(koyu, 1.3)); col = n.mix(at("ak"), col, n.mix(n.rng(mid, .35, .65), mul(acik, .8), acik)); col = n.mix(at("pembe"), col, n.mix(n.rng(n.m("ADD", n.m("MULTIPLY", big, .5), n.m("MULTIPLY", mid, .5)), .42, .6), ten, mul(ten, .38))); col = n.mix(n.m("MULTIPLY", n.m("SUBTRACT", 1.5, kr), .32), col, mul(koyu, .6)); col = n.mix(n.m("SUBTRACT", 1, n.ao(.06, .15, .8)), col, mul(koyu, .35))
    cm = n.rng(n.m("ADD", n.m("MULTIPLY", at("camur"), 1.), n.m("MULTIPLY", n.m("ADD", mid, big), .5)), .86, 1.06); col = n.mix(cm, col, n.mix(n.rng(fine, .3, .7), mul(camur, .55), mul(camur, 1.25))); ro = n.m("ADD", n.m("SUBTRACT", n.rng(big, .3, .7, .46, .6), n.m("MULTIPLY", at("pembe"), .2)), n.m("MULTIPLY", cm, .3))
    n.set(col=col, rough=ro, spec=.42, sss=.07, normal=n.bump(n.m("ADD", n.m("ADD", n.m("MULTIPLY", kr, .55), n.m("MULTIPLY", mid, .5)), n.m("ADD", n.m("MULTIPLY", fine, .25), n.m("MULTIPLY", cm, .8))), kab, .0028)); hafif(m, mul(koyu, 1.2)); MC[k] = m; return m
def kil_malzeme():
    k = "xkil"
    if MC.get(k): return MC[k]
    m = bpy.data.materials.new(k); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new("ShaderNodeOutputMaterial"); h = t.nodes.new("ShaderNodeBsdfHairPrincipled"); a = t.nodes.new("ShaderNodeAttribute"); a.attribute_name = "renk"; t.links.new(a.outputs["Color"], h.inputs["Color"]); h.inputs["Roughness"].default_value = .32; h.inputs["Radial Roughness"].default_value = .45; h.inputs["Coat"].default_value = .1; h.inputs["Random Roughness"].default_value = .3; t.links.new(h.outputs[0], o.inputs[0]); MC[k] = m; return m
def kil(C, D, adet, koyu, acik, kalin=.00042, kabar=.3, seed=5, serit=None):
    """Yüzeye alan ağırlıklı tek tek kıl eker; yatış yönü, boy ve sıklık hayvan.py maskelerinden gelir."""
    r = np.random.default_rng(seed); v, f = D["v"], D["f"]; a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; cr = np.cross(b - a, c - a); al = np.linalg.norm(cr, axis=1); nn = cr / np.maximum(al, 1e-12)[:, None]; sk = D["sik"].astype(np.float32)[f].mean(1); ow = al * sk; i = r.choice(len(f), adet, p=ow / ow.sum()); u, w = r.random((2, adet)); z = u + w > 1; u[z], w[z] = 1 - u[z], 1 - w[z]
    ba = np.stack([1 - u - w, u, w], 1)[..., None]; al_ = lambda q: (q.astype(np.float32)[f[i]] * ba).sum(1) if q.ndim > 1 else (q.astype(np.float32)[f[i]] * ba[..., 0]).sum(1); p, y, L, ak, cm = al_(v), al_(D["yon"]), al_(D["boy"]) * r.uniform(.55, 1.25, adet), al_(D["ak"]), al_(D["camur"]); n = nn[i]; tu = gurl(p * 14, 3); y = y + np.cross(n, y) * (tu * .45 + r.normal(0, .16, adet))[:, None]; y /= np.maximum(np.linalg.norm(y, axis=1, keepdims=True), 1e-6)
    kb = (kabar * r.uniform(.5, 1.6, adet))[:, None]; L = L[:, None]; P_ = np.stack([p - n * .001, p + (y * .36 + n * kb * .40) * L, p + (y * .72 + n * kb * .58) * L + [0, 0, -.02] * L, p + (y * 1. + n * kb * .55) * L + [0, 0, -.07] * L], 1)
    cu = bpy.data.hair_curves.new("kil"); cu.add_curves([4] * adet); cu.attributes["position"].data.foreach_set("vector", P_.astype(np.float32).ravel()) if "position" in cu.attributes else cu.attributes.new("position", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", P_.astype(np.float32).ravel())
    q = cu.attributes.get("radius") or cu.attributes.new("radius", "FLOAT", "POINT"); q.data.foreach_set("value", (np.tile([1., .85, .6, .12], adet) * np.repeat(kalin * r.uniform(.7, 1.25, adet), 4)).astype(np.float32))
    akm = (ak + r.normal(0, .12, adet) > .5)[:, None]; k = np.where(akm, np.array(acik[:3]) * r.uniform(.75, 1.1, (adet, 1)), np.array(koyu[:3]) * r.uniform(.6, 1.9 if koyu[0] < .2 else 1.1, (adet, 1)) + (r.random((adet, 1)) < .07) * np.array([.05, .028, .014])); k = k if serit is None else np.where((al_(D["serit"]) + r.normal(0, .16, adet) > .5)[:, None] & ~akm, np.array(serit) * r.uniform(.6, 1.6, (adet, 1)), k); ck = np.clip(cm + tu * .3 - .45, 0, 1)[:, None] * .8; k = k * (1 - ck) + np.array([.16, .105, .06]) * ck; q = cu.attributes.new("renk", "FLOAT_COLOR", "CURVE"); q.data.foreach_set("color", np.c_[np.clip(k, .002, .95), np.ones(adet)].astype(np.float32).ravel())
    cu.materials.append(kil_malzeme()); C.objects.link(bpy.data.objects.new("kil", cu))
def gurl(p, s): g = np.random.default_rng(s); o = 0; [o := o + np.sin(p @ g.normal(size=3) + g.uniform(0, 6)) for _ in range(5)]; return o / 2.6
def hayvan_gercek(ad, koyu, acik, ten, adet, kalin=.00042, kabar=.3, goz=(.0205, "#2a160c"), toynak="#4a3a2e", kilr=None, serit=None, ceki=False):
    def kurucu(C):
        D = np.load(HERE / "hayvan" / f"{ad}.npz"); me = _ham_ag(ad, D["v"], D["f"], {k: D[k].astype(np.float32) for k in ("ak", "pembe", "camur")}); me.materials.append(hayvan_deri(koyu, acik, ten, kab=.12 if ceki else .55)); C.objects.link(bpy.data.objects.new(ad, me)); kil(C, D, adet, *(kilr or (koyu, acik)), kalin, kabar, serit=serit); "biyik" in D and biyik_teli(C, D["biyik"]); R = D["bas"]; ball = G["ball"]; r0 = goz[0]
        if ceki:      # kedi gözü: yeşil iris, dikey gözbebeği
            for g, s in zip(D["goz"], (-1, 1)):
                di = R @ np.array([.97, s * .16, .04]); di /= np.linalg.norm(di); up = R @ np.array([-.10, 0, 1.]); up -= di * (up @ di); up /= np.linalg.norm(up); sg = np.cross(up, di); B = Matrix(np.c_[di, sg, up].tolist()).to_4x4(); ball(r0, tuple(g), special("iris", goz[1]), sub=5); o = ball(1, (0, 0, 0), special("goz", "#030303"), (r0 * .30, r0 * .26, r0 * .70), 4); o.matrix_basis = Matrix.Translation(g + di * r0 * .80) @ B; ball(r0 * .13, tuple(g + di * r0 * .96 + up * r0 * .30 + sg * r0 * .24), special("isik", "#ffffff", e=1.6), sub=2)
        for g, s in zip([] if ceki else D["goz"], (-1, 1)):
            di = R @ np.array([.42, s * .88, .12]); di /= np.linalg.norm(di); ball(r0, tuple(g), special("goz", "#d8c8b4"), sub=4); ball(r0 * .93, tuple(g + di * r0 * .13), special("goz", goz[1]), sub=4); ball(r0 * .62, tuple(g + di * r0 * .50), special("goz", "#050404"), sub=4)
        for x, y, z in D["ayak"]:
            for q in (-1, 1): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); [setattr(w, "co", V((w.co.x * .034 * (1.18 - .3 * max(-.6, w.co.z)) - .012 * w.co.z + .006, w.co.y * .019 * (1.12 - .12 * w.co.z) * (1 - .35 * max(0, w.co.x) ** 2), max(-.55, w.co.z) * .046 + .0253))) for w in bm.verts]; gob(fix_(bm), special("toynak", toynak), (x, y + q * .0185, 0), (0, 0, q * .10), 180)
            [ball(.011, (x - .052, y + q * .020, .068), special("toynak", toynak), (1, .8, 1.3), 3) for q in (-1, 1)]
    return kurucu
fix_ = G["fix"]
def biyik_teli(C, T):
    """Bıyık ve kaş telleri: kökten uca incelen, hafif aşağı kıvrılan ak kıllar."""
    r = random.Random(3); cu = bpy.data.hair_curves.new("biyik"); cu.add_curves([7] * len(T)); P_, Ra = [], []
    for p in T.tolist():
        a, d, L = V(p[:3]), V([q + r.uniform(-.07, .07) for q in p[3:6]]).normalized(), p[6] * r.uniform(.85, 1.15)
        for i in range(7): u = i / 6; P_ += list(a + d * L * u + V((0, 0, -.22 * L * u * u))); Ra.append(.00042 * (1 - .85 * u))
    (cu.attributes.get("position") or cu.attributes.new("position", "FLOAT_VECTOR", "POINT")).data.foreach_set("vector", P_); (cu.attributes.get("radius") or cu.attributes.new("radius", "FLOAT", "POINT")).data.foreach_set("value", Ra); q = cu.attributes.new("renk", "FLOAT_COLOR", "CURVE"); q.data.foreach_set("color", [.9, .88, .84, 1] * len(T)); cu.materials.append(kil_malzeme()); C.objects.link(bpy.data.objects.new("biyik", cu))
def k_iris(n, c): v = n.co(False); a = n.noise(v, 900, 4, .7); n.set(col=n.mix(n.rng(a, .3, .7), mul(c, .6), mul(c, 1.5)), rough=.04, coat=1., coatr=.01, spec=.6)
def k_goz(n, c): n.set(col=c, rough=.05, coat=1., coatr=.02, spec=.6)
def k_toynak(n, c): v = n.co(False, (1, 1, 5)); a = n.noise(v, 60, 5, .6); n.set(col=n.mix(n.rng(n.noise(n.co(False), 30, 5), .42, .6), n.mix(a, mul(c, .6), mul(c, 1.4)), (.11, .07, .04, 1)), rough=.55, spec=.35, normal=n.bump(a, .4, .002))
K.update(iris=k_iris, goz=k_goz, toynak=k_toynak); _DM = ((.60, .235, .20, 1), (.64, .28, .24, 1), (.55, .17, .165, 1)); _DK = dict(kalin=.00033, kabar=.30, toynak="#b89a78", kilr=((.74, .42, .31), (.80, .52, .40)))     # pembe domuz (kullanıcı, 2027-01-02)
# ------------------------------------------------------------------ deniz: gerçek dalga geometrisi (düz mavi zemin yasak)
DENIZ = {"sahil": dict(y0=11., z=-.98, g=.16, kiyi=14.5), "guverte": dict(y0=2.6, z=-3.4, g=.26, kiyi=None)}; DPOZ, DKARE = 16, 3
def deniz_malzeme():
    k = "xdeniz"
    if MC.get(k): return MC[k]
    m = bpy.data.materials.new(k); n = Nd(m); at = lambda a: n.n("Attribute", attribute_name=a).outputs["Fac"]; co = n.n("Attribute", attribute_name="akis").outputs["Vector"]; a, b, f = n.noise(co, 2.6, 6, .62), n.noise(co, 9, 5, .65), n.noise(co, 1.1, 8, .72, .6); uz = at("uzak"); h = at("tepe")
    col = n.mix(n.rng(h, .25, .95), (.008, .075, .115, 1), (.03, .25, .27, 1)); col = n.mix(at("sig"), col, (.11, .36, .33, 1)); kp = n.m("MAXIMUM", n.m("MULTIPLY", at("kopuk"), n.rng(f, .42, .56)), n.m("MULTIPLY", at("serpinti"), n.rng(b, .5, .6))); col = n.mix(kp, col, (.82, .87, .88, 1))
    n.set(col=col, rough=n.m("ADD", n.m("ADD", .07, n.m("MULTIPLY", uz, .12)), n.m("MULTIPLY", kp, .6)), spec=.5, ior=1.33, normal=n.bump(n.m("ADD", n.m("MULTIPLY", a, .8), n.m("ADD", n.m("MULTIPLY", b, .35), n.m("MULTIPLY", kp, .3))), .5, .09)); hafif(m, (.03, .16, .2, 1)); MC[k] = m; return m
def deniz(tur, faz=0., genis=.95):
    """Kameradan uzaklaştıkça seyrelen örgüde Gerstner dalgaları. faz 0..1: dikişsiz döngü (DPOZ duruş x DKARE kare)."""
    d = DENIZ[tur]; T = DPOZ * DKARE / 30.; nx, ny = 420, 620; r = np.random.default_rng(21); ty = np.linspace(0, 1, ny); Y = d["y0"] * (900 / d["y0"]) ** ty; X = np.linspace(-1, 1, nx)[None, :] * (genis * (Y[:, None] + 5)); Y = np.repeat(Y[:, None], nx, 1); X = X.copy(); ar = np.gradient(Y[:, 0])[:, None]; Z = np.zeros_like(X); DX, DY, J = Z.copy(), Z.copy(), Z.copy(); g = 9.81
    for i in range(64):
        lam = .55 * 2 ** r.uniform(0, 5.6); k = 2 * np.pi / lam; om = np.sqrt(g * k); q = max(1, round(om * T / (2 * np.pi))); th = r.normal(-1.95, .55); kx, ky = k * np.cos(th), k * np.sin(th); A_ = d["g"] * .118 * lam ** .62 * r.uniform(.6, 1.3); so = np.clip(lam / (ar * 2.6) - 1, 0, 1); ph = kx * X + ky * Y - 2 * np.pi * q * faz + r.uniform(0, 6.3); s, c = np.sin(ph), np.cos(ph); Z += A_ * so * c; DX -= .85 * A_ * so * kx / k * s; DY -= .85 * A_ * so * ky / k * s; J += .85 * A_ * k * so * c
    yak = np.clip(1 - (Y - d["y0"]) / 9, 0, 1) if d["kiyi"] else np.zeros_like(Y); Z *= 1 - .6 * yak; tepe = np.clip(Z / (d["g"] * 1.9) * .5 + .5, 0, 1); kop = np.clip((J - .62) / .5, 0, 1); ser = np.clip((J - .42) / .5, 0, 1) * .5; sig = np.zeros_like(Y)
    if d["kiyi"]:       # kumsala vuran köpüklü dalga sıraları
        kk = d["kiyi"] + .9 * np.sin(X * .31 + 1) + .4 * np.sin(X * .9); sig = np.clip(1 - (Y - kk) / 7, 0, 1) * .8
        for o in (0, .5): u = (faz + o) % 1; yc = kk + 2.6 * (1 - u) + .5; e = np.sin(np.pi * u) ** .6; w = np.exp(-((Y - yc) / .33) ** 2) * e; Z += .17 * w; kop = np.maximum(kop, np.clip(1.5 * np.exp(-((Y - yc + .12) / .30) ** 2) * e, 0, 1)); kop = np.maximum(kop, .85 * np.exp(-np.clip(Y - yc, 0, 9) / .8) * (Y > yc) * e * .8)
    v = np.stack([X + DX, Y + DY, d["z"] + Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(ny - 1), np.arange(nx - 1), indexing="ij"); a = (i * nx + j).ravel(); f = np.concatenate([np.stack([a, a + 1, a + nx + 1], 1), np.stack([a, a + nx + 1, a + nx], 1)]); me = _ham_ag("deniz", v, f, dict(tepe=tepe.ravel(), kopuk=kop.ravel(), serpinti=ser.ravel(), sig=sig.ravel(), uzak=np.clip(Y / 120, 0, 1).ravel()))
    fa = 2 * np.pi * faz; q = me.attributes.new("akis", "FLOAT_VECTOR", "POINT"); oc = 1 / np.maximum(1, Y / 30); q.data.foreach_set("vector", np.stack([X * oc + .22 * np.cos(fa), Y * oc * .6 + .22 * np.sin(fa), Z * 1.5 + .25 * np.sin(fa + 1)], -1).astype(np.float32).ravel()); me.materials.append(deniz_malzeme()); return bpy.data.objects.new("deniz", me)
def guverte_gercek(C): G["guverte"]()
_KD = dict(kalin=.00017, kabar=.62, kilr=((.235, .150, .088), (.86, .80, .71)), serit=(.030, .021, .015), goz=(.0112, "#7f9a3c"), ceki=True)
_pt = {"#a9824a": ("yumru", "#8a6334", {}), "#ead9a0": ("sulu", "#dcc888", {}), "#6a4d2c": ("yumru", "#5f4426", {})}; T.update({**{a: _pt for a in ("patates_soyuk", "patates_zar", "patates_copu", "kabuk_serit", "kabuk_kalin", "kabuk_dagi", "kabuk_tepesi")}, "kazan_bos": {**T["kazan"], **_pt}, "kazan_kapak": T["kazan"]})
OZEL = {**{"kedi_" + a: hayvan_gercek("kedi_" + a, (.10, .065, .045, 1), (.60, .45, .38, 1), (.58, .27, .25, 1), 420000, **_KD) for a in ("otur", "bak", "bak2", "uyur", "yuru1", "yuru2", "yuru3", "yuru4")}, "domuz_yer": hayvan_gercek("domuz_yer", *_DM, 150000, **_DK), "domuz_cigne": hayvan_gercek("domuz_cigne", *_DM, 150000, **_DK), "domuz_bak": hayvan_gercek("domuz_bak", *_DM, 150000, **_DK), "patates_bahcesi": bahce_gercek, "sahil": sahil_gercek, "cam": cam_gercek, "agac": agac_gercek, "cimen": cimen_gercek}; HAZIR = {}
def kur(name, boya=None):
    """Eşyayı gerçek malzemeyle kurar, koleksiyon döndürür (bir kez kurulur, sonra hazırı verilir)."""
    global CUR, BOYA
    key = name + str(sorted((boya or {}).items()))
    if key in HAZIR: return HAZIR[key]
    CUR, BOYA = name, dict(boya or {}); PARTS.clear(); C = bpy.data.collections.new(key[:50])
    if name in OZEL: OZEL[name](C)
    else: G[name]()
    for o in list(bpy.data.objects):
        if o.name.startswith("yok") and not o.users_collection: bpy.data.objects.remove(o)
    PARTS and C.objects.link(join(name)); HAZIR[key] = C; return C
def yerlestir(C, M_=None): e = bpy.data.objects.new(C.name, None); e.instance_type = "COLLECTION"; e.instance_collection = C; e.matrix_world = M_ or Matrix(); bpy.context.scene.collection.objects.link(e); return e
def temiz(): bpy.ops.wm.read_factory_settings(use_empty=True); MC.clear(); HAZIR.clear(); PARTS.clear()
ADLAR = ["kova", "cam", "kozalak", "bot", "valiz", "takvim", "pano", "pano_bos", "cetvel", "tabak", "saat", "ranza", "fener", "supurge", "kazan", "kelebek_kanat", "kelebek_govde", "tabela", "direk", "direk_dip", "cay", "kavanoz", "agac", "kisla", "zemin_tas", "zemin_tahta", "oda_duvar", "pencere", "tezgah", "raf", "ilan_panosu", "kenar_tasi", "sokak_lambasi", "bank", "cop_kovasi", "cuval", "rulo", "duvar", "radyator", "tavan_lambasi", "saksi", "cimen",
         "berber_koltugu", "berber_aynasi", "berber_tezgahi", "vantilator", "vantilator_kanat", "vantilator_kafes", "berber_diregi", "makas_acik", "makas_kapali", "tarak", "el_aynasi", "peruk", "bez", "para", "zemin_dama", "berber_cephe", "onluk", "kasket", "vantilator_ayak", "vantilator_bas",
         "ahsap_evler", "arnavut_kaldirimi", "tahta_sahne", "trampet", "tokmak", "zurna", "kepce", "cekic", "ekmek", "fici", "mese_masa", "meclis_duvari", "tahta_araba", "araba_tekeri", "dag_yolu",
         "tugla_evler", "melas_deposu", "boyaci_iskelesi", "boya_fircasi", "melas_bakraci", "melas_dalgasi", "melas_golu", "kursu", "gazete", "percin_parca", "sac_levha", "buyutec",
         "kedi_otur", "kedi_bak", "kedi_bak2", "kedi_uyur", "kedi_yuru1", "kedi_yuru2", "kedi_yuru3", "kedi_yuru4", "domuz_yer", "domuz_cigne", "domuz_bak", "patates", "patates_bahcesi", "kutuk_ev", "sahil", "cadir", "top", "savas_gemisi", "guverte",
         "telefon", "telefon_kapali", "ahize", "ahize_sade", "ahize_yatakta", "telefon_yatak", "ahize_ev", "ahize_yatik", "mudur_masasi", "cagri_masasi", "ofis_koltugu", "cicek", "sulama_kabi", "cerceve", "zemin_hali", "su_sebili", "bolme_sirasi", "modem", "priz", "fis", "fis_ucu", "berjer", "sehpa",
         "okul_sirasi", "okul_oturagi", "kara_tahta", "ogretmen_masasi", "kitaplar", "ders_kitabi", "kagit", "kalem", "masa_lambasi", "yerkure", "askilik", "sinif_dolabi",
         "araba", "apartman_a", "apartman_b", "apartman_c", "apartman_d", "cephe_penceresi", "cephe_penceresi_b", "cephe_penceresi_c", "sokak_yolu", "taksi", "taksi_ic", "taksi_on", "taksi_arka", "taksi_kabin", "bebek_koltugu", "taksi_koltuk", "taksi_yan", "taksi_tekeri", "direksiyon", "taksimetre", "cadde",
         "buro_masa", "banker_lambasi", "makara_teyp", "dosya_dolabi", "ayakli_tahta", "minibus", "kedi_sepeti", "dosya", "mama_kabi",
         "yemekhane", "islak_boya", "boya_kovasi", "el_arabasi", "soyacak", "patates_yigini",
         "patates_soyuk", "patates_zar", "patates_copu", "kabuk_serit", "kabuk_kalin", "kabuk_dagi", "kabuk_tepesi", "kazan_bos", "kazan_kapak"]
def motor(w, h, samples=64, thr=.03):
    s = bpy.context.scene; s.render.engine = "CYCLES"; c = s.cycles; c.device = "CPU"; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = thr; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; s.render.use_persistent_data = False; return s
if __name__ == "__main__":
    for n in (sys.argv[1:] or ADLAR): temiz(); C = kur(n); yerlestir(C); (HERE / "blend_gercek").mkdir(exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=str(HERE / "blend_gercek" / f"{n}.blend"), compress=True); print("OK", n, flush=True)
