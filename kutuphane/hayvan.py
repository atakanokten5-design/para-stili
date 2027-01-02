# hayvan.py : gerçekçi hayvan gövdeleri. Anatomi, yumuşak birleşen hacimlerle (işaretli uzaklık alanı) kurulur, yüzeyi yürüyen küplerle çıkarılır.
# Çalıştırma: python3 hayvan.py [domuz_yer ...]  ->  hayvan/<ad>.npz  (v, f, maskeler, kılın yatış yönü). Kıl ve deri gercek.py içinde (hayvan_gercek) eklenir.
# Eksen: x ileri (baş), y yan, z yukarı; metre. Gerekenler: numpy, scikit-image.
import sys, pathlib, numpy as np
from skimage.measure import marching_cubes
H = pathlib.Path(__file__).resolve().parent / "hayvan"; A = np.array
def rot(ax, a): c, s = np.cos(a), np.sin(a); return {"x": A([[1, 0, 0], [0, c, -s], [0, s, c]]), "y": A([[c, 0, s], [0, 1, 0], [-s, 0, c]]), "z": A([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]
def elips(p, c, r, R=None): q = p - A(c, np.float32); q = q @ R if R is not None else q; r = A(r, np.float32); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def koni(p, a, ra, b, rb): a, b = A(a, np.float32), A(b, np.float32); d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def bir(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)      # yumuşak birleşim
def cik(a, b, k): return -bir(-a, b, k)         # yumuşak çıkarma (a'dan b'yi oyar)
def gurultu(p, f, s=0, n=3):
    """Ucuz düzgün gürültü: eğik sinüslerin toplamı, -1..1 arası."""
    g = np.random.default_rng(s); o = np.zeros(p.shape[:-1], np.float32); w = 0
    for i in range(n * 3): d = g.normal(size=3); d /= np.linalg.norm(d); ff = f * 1.9 ** (i // 3); am = .5 ** (i // 3); o += am * np.sin((p @ (d * ff)) * 6.283 + g.uniform(0, 6.3)); w += am
    return o / w * 1.6
def yuzey(f, lo, hi, h):
    """Alanı bloklar halinde örnekler, üçgen yüzeyi döndürür."""
    ax = [np.arange(l, u, h, np.float32) for l, u in zip(lo, hi)]; F = np.empty([len(a) for a in ax], np.float32); Y, Z = np.meshgrid(ax[1], ax[2], indexing="ij")
    for i, x in enumerate(ax[0]): F[i] = f(np.stack([np.full_like(Y, x), Y, Z], -1))
    v, t, n, _ = marching_cubes(F, 0, spacing=(h,) * 3); v = (v + A(lo)).astype(np.float32); t = t.astype(np.int32); a, b, c = (v[t[:, i]] for i in range(3)); return v, t if (a * np.cross(b, c)).sum() > 0 else t[:, ::-1]      # yüzler dışa baksın
def normal(v, t): n = np.zeros_like(v); q = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); [np.add.at(n, t[:, i], q) for i in range(3)]; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
def duzle(v, t, kez=3):
    """Taubin yumuşatması: küp basamaklarının tırtığını alır, hacmi küçültmez."""
    e = np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); say = np.bincount(e[:, 0], minlength=len(v)) + np.bincount(e[:, 1], minlength=len(v))
    for _ in range(kez):
        for k in (.55, -.57): o = np.stack([np.bincount(e[:, 0], v[e[:, 1], i], len(v)) + np.bincount(e[:, 1], v[e[:, 0], i], len(v)) for i in range(3)], 1) / np.maximum(say, 1)[:, None]; v = v + k * (o - v)
    return v.astype(np.float32)
yum = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# ------------------------------------------------------------------ domuz (renk gercek.py _DM: pembe deri, açık sarı kıl)
def domuz(ad, egim, bakis, yat=0., cene=0., kuyruk=0., on=(0, 0), h=.0066):
    """egim: başın aşağı açısı, bakis: -y'ye dönüş, yat: yana yatış, cene: ağız açıklığı, on: ön ayakların ileri payı."""
    K0 = A([.47 + .02 * max(0, egim), 0, .585 - .125 * max(0, egim)]); R = rot("z", -bakis) @ rot("y", egim) @ rot("x", yat); bas = lambda p: (p - K0.astype(np.float32)) @ R.astype(np.float32); dis = lambda q: A(q) @ R.T + K0
    Rj = rot("y", cene * .28)
    def kafa(q):
        s = q.copy(); s[..., 1] = np.abs(s[..., 1]); d = elips(s, (.07, 0, .0), (.155, .115, .135)); d = bir(d, elips(s, (.10, .035, .062), (.10, .062, .062)), .05); d = bir(d, elips(s, (.065, .076, -.055), (.12, .062, .088)), .05)     # kafatası, alın, yanak
        d = bir(d, koni(s, (.14, 0, -.005), .088, (.335, 0, -.040), .054), .06); d = bir(d, koni(s, (.2, 0, .035), .03, (.33, 0, .004), .026), .05)       # burun köprüsü (hafif çukur)
        d = bir(d, koni(s, (.17, .05, -.045), .04, (.33, .028, -.052), .03), .03)        # üst dudak
        d = bir(d, elips(s, (.155, .083, .06), (.036, .016, .014), rot("y", .25)), .018); d = cik(d, elips(s, (.165, .104, .038), (.028, .018, .017)), .012); d = bir(d, elips(s, (.166, .088, .020), (.030, .014, .008)), .012)      # kaş, göz çukuru, alt kapak
        b = np.maximum(np.sqrt((s[..., 1] / 1.06) ** 2 + (s[..., 2] + .046) ** 2) - .058, np.abs(s[..., 0] - .362 - .12 * (s[..., 2] + .046)) - .011) - .007; d = bir(d, b, .012)          # burun diski
        d = cik(d, elips(s, (.386, .023, -.046), (.03, .0105, .0145), rot("x", .35)), .007)          # burun deliği
        j = (s - A([.06, 0, -.075], np.float32)) @ Rj.astype(np.float32); c = koni(j, (.0, 0, -.018), .07, (.245, 0, -.016), .032); c = bir(c, koni(j, (.05, .04, -.03), .05, (.2, .015, -.02), .03), .04)       # alt çene
        d = np.minimum(bir(d, c, .035 * (1 - .6 * cene)) if cene < .2 else bir(np.maximum(d, -(c - .004)), c, .008 + .0 * cene), d)
        ag = koni(s, (.335, .036, -.088), .0045, (.235, .068, -.083), .005); ag = np.minimum(ag, koni(s, (.235, .068, -.083), .005, (.165, .094, -.060), .004)); d = cik(d, ag, .009)        # ağız çizgisi
        return d
    bb = dis((-.02, 0, -.02)); BA = lambda s: [((.32 + on[0 if s < 0 else 1], s * .125, 0))]
    def govde(p):
        s = p.copy(); s[..., 1] = np.abs(s[..., 1]); sir = .018 * np.cos(np.clip((p[..., 0] + .05) * 2.4, -1.5, 1.5))[..., None] * A([0, 0, 1], np.float32); s = s - sir
        d = elips(s, (-.06, 0, .47), (.47, .232, .235)); d = bir(d, elips(s, (-.41, 0, .475), (.205, .195, .225)), .07); d = bir(d, elips(s, (-.43, .098, .42), (.165, .112, .205), rot("y", .25)), .06); d = bir(d, elips(s, (.25, 0, .50), (.23, .19, .235)), .07); d = bir(d, elips(s, (.27, .108, .42), (.125, .085, .175), rot("y", -.2)), .05)
        d = bir(d, elips(s, (-.06, 0, .32), (.33, .155, .11)), .07); d = bir(d, elips(s, (-.33, .155, .345), (.05, .02, .10), rot("y", -.5)), .035)        # karın, böğür kıvrımı
        d = bir(d, koni(p, (.30, 0, .535), .195, tuple(bb), .142), .07); d = bir(d, koni(p, (.36, 0, .42), .11, tuple(dis((.03, 0, -.085))), .085), .08)      # boyun, gerdan
        for y in (-1, 1):
            o = on[0 if y < 0 else 1]; d = bir(d, koni(p, (.285, y * .125, .36), .088, (.30 + o * .5, y * .132, .205), .05), .05); d = bir(d, koni(p, (.30 + o * .5, y * .132, .205), .049, (.315 + o, y * .134, .085), .033), .02); d = bir(d, elips(p, (.307 + o * .5, y * .133, .198), (.046, .042, .05)), .02); d = bir(d, elips(p, (.325 + o, y * .134, .066), (.038, .033, .028)), .025)
            d = bir(d, koni(p, (-.425, y * .13, .36), .115, (-.525, y * .135, .225), .05), .06); d = bir(d, koni(p, (-.525, y * .135, .225), .047, (-.50, y * .136, .085), .034), .02); d = bir(d, elips(p, (-.552, y * .135, .232), (.026, .024, .04), rot("y", -.3)), .03); d = bir(d, elips(p, (-.492, y * .136, .066), (.039, .034, .028)), .025)
        KU = [(-.60, 0, .60), (-.655, .012, .615), (-.69, .035 + kuyruk, .585), (-.685, .03 + kuyruk, .545), (-.665, -.01, .548), (-.68, -.035, .59), (-.72, -.02 + kuyruk, .60), (-.75, .01 + kuyruk * 2, .565)]
        for i, (a, b) in enumerate(zip(KU, KU[1:])): d = bir(d, koni(p, a, .024 * (1 - i * .09) if i else .034, b, .024 * (1 - (i + 1) * .09)), .012)
        return d
    def f(p):
        q = bas(p); d = bir(govde(p), kafa(q), .05); w = np.exp(-(((p - A(bb, np.float32)) ** 2).sum(-1)) / .022)
        d = d + .0035 * w * np.sin(q[..., 0] * 95 + 3 * q[..., 2]) * (.5 + min(1., abs(bakis) + max(0, egim)))          # boyun kırışıkları
        ic = np.exp(-((q[..., 0] - .30) / .045) ** 2) * (np.abs(q[..., 1]) < .09) * yum(-.05, .0, q[..., 2]) * (q[..., 2] < .08); d = d + .0022 * ic * np.sin(q[..., 0] * 260)       # burun üstü halkalar
        return d + .0035 * gurultu(p, 3.2, 1, 2) + .0011 * gurultu(p, 13, 2, 2)
    lo, hi = A([-.80, -.42, .02]), A([1.02, .36, .86]); lo[1] = min(lo[1], dis((.42, 0, 0))[1] - .12); v, t = yuzey(f, lo, hi, h); v = duzle(v, t, 4); n = normal(v, t); q = (v - K0) @ R
    # maskeler
    nz = gurultu(v, 7, 5, 3) * .5; ds = yum(.345, .357, q[:, 0]) * (np.abs(q[:, 1]) < .085) * (q[:, 2] > -.125) * (q[:, 2] < .04); kafam = (1 - yum(-.02, .05, np.maximum(elips(v, tuple(dis((.12, 0, -.01))), (.30, .24, .24)), 0))) * (q[:, 0] > -.06)
    ak = np.maximum(1 - yum(.115, .165, v[:, 2] + .035 * nz), yum(.245, .30, q[:, 0] + .03 * nz) * (kafam > .2)); ak = np.maximum(ak, (v[:, 0] < -.70) * 1.); ak = ak * (1 - (v[:, 2] > .17) * (kafam < .2) * (v[:, 0] > -.68))
    pembe = np.maximum(ds, np.exp(-((np.linalg.norm((q * [1, 1, 1]) - 0, axis=1) * 0 + np.abs(q[:, 2] + .086)) / .007) ** 2) * (q[:, 0] > .17) * (kafam > .3) * .35); camur = np.clip(1 - yum(.05, .36, v[:, 2] + .12 * nz + .05 * gurultu(v, 23, 8, 2)), 0, 1); camur = np.maximum(camur, .75 * yum(.30, .37, q[:, 0]) * (kafam > .3) * (egim > .4) * yum(-.2, .5, nz + .2))
    # kıl yönü: gövdede arkaya ve aşağı, bacakta aşağı, yüzde geriye
    yon = np.tile(A([-1., 0, -.28]), (len(v), 1)); yon[:, 2] -= .55 * np.abs(n[:, 1]); bac = (1 - yum(.24, .36, v[:, 2])) * (kafam < .3); yon = yon * (1 - bac[:, None]) + A([-.15, 0, -1.]) * bac[:, None]; yf = (A([-1., 0, .15]) @ R.T); k = kafam[:, None]; yon = yon * (1 - k) + yf * k; yon -= n * (yon * n).sum(1, keepdims=True); yon /= np.maximum(np.linalg.norm(yon, axis=1, keepdims=True), 1e-6)
    boy = .021 * (1 - .45 * bac) * (1 - .55 * kafam); boy *= 1 + .9 * np.exp(-(v[:, 1] / .05) ** 2) * (n[:, 2] > .5) * (kafam < .5); goz = np.minimum(np.linalg.norm(q - [.165, .10, .038], axis=1), np.linalg.norm(q - [.165, -.10, .038], axis=1)); sik = (1 - .96 * ds) * (1 - .9 * (pembe > .4)) * yum(.022, .036, goz); boy = np.where(v[:, 0] < -.71, .05, boy)
    # kulaklar: kalınlığı olan, öne doğru çukur yaprak
    KV, KT, KI, KN = [], [], [], []; m, w = 34, 18; o = 0
    for s in (-1, 1):
        ks = (.10 if s * bakis < 0 else 0); G = []
        for i in range(m + 1):
            u = i / m; W = .066 * (np.sin(np.pi * min(1, .18 + .82 * u) ** .9) ** .75) * (1 - .25 * u) + .006 * (1 - u); ort = A([-.005 - .035 * u + .085 * u * u, s * (.072 + .085 * u + .012 * np.sin(3 * u)), .098 + .165 * u - .045 * u * u])
            for j in range(w + 1): a = (j / w * 2 - 1); G.append(ort + A([.030 * (1 - a * a) * -1 * (1 - .3 * u) + .018 * a * s * 0, a * W * .86 * s, -abs(a) * W * .12 - a * .10 * W]) + A([.004 * np.sin(u * 9 + a * 4), 0, 0]))
        G = A(G); gn = normal(G, A([[i * (w + 1) + j, i * (w + 1) + j + 1, (i + 1) * (w + 1) + j] for i in range(m) for j in range(w)] + [[i * (w + 1) + j + 1, (i + 1) * (w + 1) + j + 1, (i + 1) * (w + 1) + j] for i in range(m) for j in range(w)])); gn = gn * np.sign(gn[:, :1].mean() or 1); kal = .0045 * (1 - .6 * np.repeat(np.linspace(0, 1, m + 1), w + 1))[:, None]
        on_, ar = G + gn * kal * .5, G - gn * kal * .5; n0 = len(G); T = []
        for i in range(m):
            for j in range(w): a, b, c, d = i * (w + 1) + j, i * (w + 1) + j + 1, (i + 1) * (w + 1) + j + 1, (i + 1) * (w + 1) + j; T += [[a, b, c], [a, c, d], [n0 + a, n0 + c, n0 + b], [n0 + a, n0 + d, n0 + c]]
        ke = [i * (w + 1) for i in range(m + 1)] + [m * (w + 1) + j for j in range(1, w + 1)] + [i * (w + 1) + w for i in range(m - 1, -1, -1)]; T += [q_ for a, b in zip(ke, ke[1:]) for q_ in ([a, b, n0 + b], [a, n0 + b, n0 + a])]
        KV.append(np.vstack([on_, ar]) @ R.T + K0); KT.append(A(T) + o); KI.append(np.r_[np.ones(n0) * (1 - np.abs(np.tile(np.linspace(-1, 1, w + 1), m + 1)) ** 6), np.zeros(n0)]); o += 2 * n0
    KV, KT, KI = np.vstack(KV), np.vstack(KT), np.concatenate(KI); kn = normal(KV, KT); ky = np.tile((A([-.1, 0, 1.]) @ R.T), (len(KV), 1)); ky -= kn * (ky * kn).sum(1, keepdims=True); ky /= np.maximum(np.linalg.norm(ky, axis=1, keepdims=True), 1e-6); N0 = len(v)
    v, t = np.vstack([v, KV]), np.vstack([t, KT + N0]); z = np.zeros(len(KV)); ak, pembe, camur = np.r_[ak, z], np.r_[pembe, KI * .28], np.r_[camur, z + .12]; yon = np.vstack([yon, ky]); boy, sik = np.r_[boy, z + .014], np.r_[sik, 1 - .75 * KI]
    gozler = A([dis((.160, s * .0895, .037)) for s in (-1, 1)]); ayak = A([(.338 + on[0], -.134, 0), (.338 + on[1], .134, 0), (-.480, -.136, 0), (-.480, .136, 0)])
    H.mkdir(exist_ok=True); np.savez_compressed(H / f"{ad}.npz", v=v.astype(np.float32), f=t.astype(np.int32), ak=ak.astype(np.float16), pembe=pembe.astype(np.float16), camur=camur.astype(np.float16), yon=yon.astype(np.float16), boy=boy.astype(np.float16), sik=sik.astype(np.float16), goz=gozler.astype(np.float32), bas=R.astype(np.float32), ayak=ayak.astype(np.float32)); print("OK", ad, len(v), "nokta", len(t), "üçgen", flush=True)
# ------------------------------------------------------------------ kedi (tekir, ak göğüs ve patiler). Gerçek ölçü: oturunca 0,42 m
def kedi(ad, poz, egim=0., bakis=0., yat=0., faz=0., kuy=0., h=.0024, kapali=False):
    """poz: otur, yuru, uyur. bakis: -y'ye dönüş, faz 0..1 yürüyüş adımı, kuy kuyruk ucu oynaması, kapali: göz kapalı."""
    L, SP = [], []            # gövde parçaları (alan, kaynaşma), omurga noktaları (çizgi deseni için)
    if poz == "otur":
        K0 = A([.086, 0, .358]); SP = A([(-.17, 0, .06), (-.14, 0, .15), (-.06, 0, .235), (.02, 0, .305), (.06, 0, .35)])
        L += [(lambda p, s: elips(s, (-.105, 0, .098), (.098, .086, .098)), .0), (lambda p, s: koni(p, (-.085, 0, .135), .083, (.035, 0, .265), .060), .04), (lambda p, s: elips(s, (.042, 0, .235), (.055, .056, .082)), .03), (lambda p, s: elips(s, (-.045, .066, .082), (.096, .040, .078), rot("y", -.25)), .025), (lambda p, s: elips(s, (.036, .046, .225), (.034, .022, .062), rot("y", .15)), .02), (lambda p, s: koni(s, (-.06, .080, .024), .018, (.045, .082, .017), .0145), .015), (lambda p, s: elips(s, (.062, .083, .0145), (.025, .0165, .0135)), .010),
              (lambda p, s: koni(s, (.050, .034, .20), .025, (.064, .031, .045), .0145), .02), (lambda p, s: elips(s, (.076, .031, .0145), (.026, .0165, .0135)), .010), (lambda p, s: koni(p, (.045, 0, .285), .052, tuple(K0 + [-.012, 0, -.012]), .040), .03)]
        KU = [(-.18, 0, .045), (-.215, -.055, .025), (-.175, -.118, .020), (-.085, -.140, .020), (.01, -.132 + .0 * kuy, .020), (.075 + .01 * kuy, -.105 + .03 * kuy, .021 + .02 * abs(kuy))]; yere = 1; PT = [(.076, .031), (.062, .083)]
    elif poz == "yuru":
        K0 = A([.215, 0, .282]); SP = A([(-.19, 0, .22), (-.09, 0, .262), (.02, 0, .262), (.11, 0, .272), (.19, 0, .30)])
        L += [(lambda p, s: koni(p, (-.13, 0, .205), .060, (.09, 0, .213), .057), 0), (lambda p, s: elips(s, (-.02, 0, .185), (.11, .05, .050)), .03), (lambda p, s: elips(s, (-.125, .03, .19), (.062, .036, .068)), .025), (lambda p, s: elips(s, (.085, .032, .205), (.045, .028, .062)), .025), (lambda p, s: koni(p, (.10, 0, .235), .046, tuple(K0 + [-.018, 0, -.010]), .038), .03)]; PT = []
        for y, x0, f0, arka in ((.034, .092, .0, 0), (-.034, .092, .5, 0), (.036, -.135, .75, 1), (-.036, -.135, .25, 1)):
            f = (faz + f0) % 1; x = .062 * np.cos(2 * np.pi * f); z = .034 * max(0, -np.sin(2 * np.pi * f)); a_ = (x0, y, .165); c_ = (x0 + x, y * .8, .018 + z); d_ = (x0 + x * .5 + (-.022 if arka else .010), y * .9, .088 + z * .7)
            L += [(lambda p, s, a_=a_, d_=d_, k=arka: koni(p, a_, .032 if k else .026, d_, .0165), .02), (lambda p, s, c_=c_, d_=d_: koni(p, d_, .0165, c_, .0125), .012), (lambda p, s, c_=c_: elips(p, (c_[0] + .012, c_[1], c_[2] - .003), (.024, .0155, .013)), .010)]; PT.append((c_[0] + .012, c_[1]))
        KU = [(-.185, 0, .225), (-.225, .005, .245), (-.255, .01 + .01 * kuy, .30), (-.262, .012 + .03 * kuy, .36), (-.245, .012 + .05 * kuy, .41), (-.215, .01 + .07 * kuy, .435)]; yere = 1
    else:
        c = lambda a, R, z: (R * np.cos(a), R * np.sin(a), z); aa = np.radians(np.linspace(-62, 196, 7)); SP = A([c(a, .125, .12) for a in aa]); Q = [c(a, .100, z) for a, z in zip(aa, (.070, .076, .076, .073, .070, .068, .066))]; rr = (.070, .084, .083, .076, .070, .064, .054); K0 = A(c(np.radians(236), .118, .062))
        for i in range(6): L.append((lambda p, s, i=i: koni(p, Q[i], rr[i], Q[i + 1], rr[i + 1]), .03 if i else 0))
        L += [(lambda p, s: koni(p, Q[6], .052, tuple(K0 + [-.02, .035, 0]), .040), .03), (lambda p, s: elips(p, c(np.radians(-25), .135, .055), (.085, .05, .055), rot("z", 1.1)), .03), (lambda p, s: koni(p, c(np.radians(200), .150, .030), .020, c(np.radians(250), .128, .020), .016), .015), (lambda p, s: elips(p, c(np.radians(258), .128, .018), (.026, .017, .014), rot("z", 2.8)), .01)]
        KU = [c(np.radians(a), R, z) for a, R, z in ((-66, .145, .035), (-84, .176, .026), (-102, .186, .024), (-118, .182, .024), (-132, .172, .026), (-144, .160, .030))]; bakis = bakis - np.radians(-20); egim, yat = .32, .25; PT = []
    R = rot("z", -bakis) @ rot("y", egim) @ rot("x", yat); dis = lambda q: A(q) @ R.T + K0
    def kafa(q):
        s = q.copy(); s[..., 1] = np.abs(s[..., 1]); d = elips(s, (-.004, 0, .003), (.050, .0455, .043)); d = bir(d, elips(s, (.014, .024, -.014), (.027, .020, .021)), .014); d = bir(d, koni(s, (.018, 0, .016), .020, (.049, 0, -.001), .0095), .014)
        d = bir(d, elips(s, (.046, .0100, -.0145), (.0150, .0125, .0105)), .008); d = bir(d, elips(s, (.041, 0, -.0265), (.0125, .0125, .0075)), .008); d = bir(d, elips(s, (.0575, 0, -.0040), (.0048, .0070, .0044)), .004)
        d = cik(d, koni(s, (.0635, 0, -.008), .0011, (.058, 0, -.018), .0012), .002); d = cik(d, koni(s, (.0585, .0, -.0185), .0012, (.046, .0165, -.0225), .0012), .002); d = cik(d, elips(s, (.0615, .0042, -.0045), (.0022, .0015, .0012)), .0012)
        e = A([.0420, .0178, .0090]); Re = rot("z", .34) @ rot("x", .30)
        if kapali: d = cik(d, elips(s, tuple(e + [.002, .001, -.002]), (.004, .0105, .0011), Re), .002)
        else: d = bir(d, elips(s, tuple(e + [-.004, 0, .0005]), (.0078, .0142, .0120), Re), .004); d = cik(d, elips(s, tuple(e + [.004, .0010, 0]), (.0105, .0104, .0068), Re), .0018)
        return d
    def f(p):
        s = p.copy(); s[..., 1] = np.abs(s[..., 1]); d = L[0][0](p, s)
        for g, k in L[1:]: d = bir(d, g(p, s), k or 1e-4)
        for i, (a, b) in enumerate(zip(KU, KU[1:])): d = bir(d, koni(p, a, .0185 - .0016 * i, b, .0185 - .0016 * (i + 1)), .018 if i == 0 else .006)
        d = bir(d, kafa((p - K0.astype(np.float32)) @ R.astype(np.float32)), .014)
        for x, y in PT:       # parmak araları
            for yy in ((y, -y) if poz == "otur" else (y,)):
                for q in (-1, 0, 1): d = cik(d, koni(p, (x + .030, yy + q * .0068, .020), .0011, (x + .012, yy + q * .0060, .024), .0009), .003)
        return d + .0011 * gurultu(p, 16, 4, 2)
    AL = np.vstack([SP, KU, [K0]]); lo, hi = AL.min(0) - .13, AL.max(0) + .13; lo[2] = -.004; v, t = yuzey(f, lo, hi, h); n = normal(v, t); q = (v - K0) @ R; kafam = 1 - yum(.0, .018, elips(q, (.004, 0, -.002), (.062, .052, .050)))
    # desen: omurgaya dik tekir çizgileri, alında M, bacak ve kuyrukta halka
    nz = gurultu(v, 9, 5, 3) * .5; nk = gurultu(v, 42, 6, 2) * .5; seg = np.linalg.norm(np.diff(SP, axis=0), axis=1); cu = np.r_[0, np.cumsum(seg)]; bd, bs = np.full(len(v), 9.), np.zeros(len(v))
    for i in range(len(SP) - 1): d = SP[i + 1] - SP[i]; u = np.clip(((v - SP[i]) @ d) / (d @ d), 0, 1); dd = np.linalg.norm(v - SP[i] - u[:, None] * d, axis=1); w = dd < bd; bd[w] = dd[w]; bs[w] = cu[i] + u[w] * seg[i]
    ser = yum(.05, .55, np.sin(bs * 2 * np.pi / .036 + 2.6 * nz + 9 * bd) + .35 * nk) * (1 - .5 * yum(.09, .15, bd)); ser = np.maximum(ser, 1 - yum(.006, .016, bd - (bd.min() + .004)) * 1.) * (kafam < .5)
    kd = np.full(len(v), 9.); ku = np.zeros(len(v)); KA = A(KU); ks = np.linalg.norm(np.diff(KA, axis=0), axis=1); kc = np.r_[0, np.cumsum(ks)]
    for i in range(len(KA) - 1): d = KA[i + 1] - KA[i]; u = np.clip(((v - KA[i]) @ d) / (d @ d), 0, 1); dd = np.linalg.norm(v - KA[i] - u[:, None] * d, axis=1); w = dd < kd; kd[w] = dd[w]; ku[w] = kc[i] + u[w] * ks[i]
    kuym = (kd < .0215) * (ku > .012); ser = np.where(kuym, np.maximum(yum(-.1, .4, np.sin(ku * 2 * np.pi / .032 + nz)), yum(kc[-1] - .03, kc[-1] - .012, ku)), ser)
    aln = np.maximum.reduce([np.exp(-((np.abs(q[:, 1]) - a) / .0026) ** 2) for a in (.004, .0125, .021)]) * yum(.002, .016, q[:, 2]) * (q[:, 0] < .047); yan = np.exp(-((q[:, 2] + .004 + .35 * (np.abs(q[:, 1]) - .03)) / .0030) ** 2) * (np.abs(q[:, 1]) > .030) * (q[:, 0] < .032); ser = np.where(kafam > .4, np.clip(np.maximum(aln, yan) * 1.1 + .2 * nk, 0, 1), ser)
    ak = np.where(kafam > .4, yum(.030, .042, q[:, 0] + .006 * nk) * (1 - yum(-.004, .004, q[:, 2] + .004 * nk)), 0.); ak = np.maximum(ak, 1 - yum(.032, .052, v[:, 2] + .01 * nz) if poz != "uyur" else 0.) * (1 - kuym); ak = np.maximum(ak, 1 - yum(.018, .034, np.linalg.norm(q - [.03, 0, -.040], axis=1)))
    if poz == "otur": ak = np.maximum(ak, yum(.064, .080, v[:, 0] + .010 * nz + .0 * v[:, 2]) * yum(.10, .16, v[:, 2]) * (kafam < .5)); ak = np.maximum(ak, (n[:, 0] > .35) * (np.abs(v[:, 1]) < .036 + .010 * nz) * (v[:, 2] > .08) * (v[:, 2] < .33) * (v[:, 0] > .0) * 1.)
    if poz == "yuru": ak = np.maximum(ak, yum(-.35, -.7, n[:, 2] + .2 * nz) * (v[:, 2] > .10) * (kafam < .5)); ak = np.maximum(ak, (v[:, 0] > .115) * (n[:, 2] < .0) * (kafam < .5) * 1.)
    bur = np.linalg.norm((q - [.0605, 0, -.0045]) / [1.2, 1.35, 1], axis=1); pembe = 1 - yum(.0045, .0062, bur)
    yon = np.zeros_like(v); tg = np.gradient(SP, axis=0); tg = -tg / np.linalg.norm(tg, axis=1, keepdims=True); yon[:] = np.stack([np.interp(bs, cu, tg[:, i]) for i in range(3)], 1) + [0, 0, -.45]; bac = (1 - yum(.09, .15, v[:, 2])) * (poz != "uyur") * (~kuym); yon = yon * (1 - bac[:, None]) + A([-.1, 0, -1.]) * bac[:, None]; kt = np.gradient(KA, axis=0); yon = np.where(kuym[:, None], np.stack([np.interp(ku, kc, kt[:, i] / np.linalg.norm(kt, axis=1)) for i in range(3)], 1), yon)
    yf = (q - [.056, 0, -.002]) * [1, 1, 1]; yf = (yf / np.maximum(np.linalg.norm(yf, axis=1, keepdims=True), 1e-5)) @ R.T; k = kafam[:, None]; yon = yon * (1 - k) + yf * k; yon -= n * (yon * n).sum(1, keepdims=True); yon /= np.maximum(np.linalg.norm(yon, axis=1, keepdims=True), 1e-6)
    boy = .019 * (1 - .5 * bac) * (1 + .5 * kuym); yk = np.linalg.norm(q - [.05, 0, 0], axis=1); boy = boy * (1 - kafam) + kafam * np.clip(.0030 + .20 * np.maximum(0, yk - .018), .003, .0125); boy = np.where((poz == "otur") & (v[:, 0] > .02) & (v[:, 2] > .15) & (kafam < .5), .025, boy); es = A([.0420, .0178, .0090]); goz = np.minimum(np.linalg.norm(q - es, axis=1), np.linalg.norm(q - es * [1, -1, 1], axis=1)); sik = (1 - pembe) * (1 if kapali else yum(.0085, .0125, goz)) * (1 + .6 * kafam); cev = (1 - yum(.0100, .0150, goz)) * (0 if kapali else 1); ser = np.maximum(ser, cev * .9); ak = ak * (1 - cev)
    KV, KT, KI, KE, o = [], [], [], [], 0; m, w = 26, 16         # kulaklar
    for s in (-1, 1):
        G = []
        for i in range(m + 1):
            u = i / m; W = .0205 * (1 - u) ** .72 * (1 - .25 * u * (1 - u)) + .0006
            for j in range(w + 1): a = j / w * 2 - 1; G.append([-.004 - .012 * (1 - a * a) * (1 - .8 * u) + .004 * u - .004 * u * u, s * (.0265 + .010 * u) + a * W * s, .028 + .050 * u - .006 * abs(a) * (1 - u) - a * .005 * (1 - u)])
        G = A(G); T1 = A([x for i in range(m) for j in range(w) for a in [i * (w + 1) + j] for x in ([a, a + 1, a + w + 2], [a, a + w + 2, a + w + 1])]); gn = normal(G, T1); gn *= np.sign(gn[:, 0].mean()); kal = .0014 * (1 - .6 * np.repeat(np.linspace(0, 1, m + 1), w + 1))[:, None]; n0 = len(G); T = np.vstack([T1, T1[:, ::-1] + n0]); ke = [i * (w + 1) for i in range(m + 1)] + [m * (w + 1) + j for j in range(1, w + 1)] + [i * (w + 1) + w for i in range(m - 1, -1, -1)]; T = np.vstack([T, A([x for a, b in zip(ke, ke[1:]) for x in ([a, b, n0 + b], [a, n0 + b, n0 + a])])])
        aa_ = np.abs(np.tile(np.linspace(-1, 1, w + 1), m + 1)); KV.append(np.vstack([G + gn * kal * .5, G - gn * kal * .5]) @ R.T + K0); KT.append(T + o); KI.append(np.r_[1 - aa_ ** 5, np.zeros(n0)]); KE.append(np.r_[np.zeros(n0), np.clip(np.repeat(np.linspace(0, 1, m + 1), w + 1) * 1.1 - .2, 0, 1)]); o += 2 * n0
    KV, KT, KI, KE = np.vstack(KV), np.vstack(KT), np.concatenate(KI), np.concatenate(KE); kn = normal(KV, KT); ky = np.tile(A([-.1, 0, 1.]) @ R.T, (len(KV), 1)); ky -= kn * (ky * kn).sum(1, keepdims=True); ky /= np.maximum(np.linalg.norm(ky, axis=1, keepdims=True), 1e-6); N0 = len(v); z = np.zeros(len(KV))
    v, t = np.vstack([v, KV]), np.vstack([t, KT + N0]); ak, pembe, ser = np.r_[ak, z], np.r_[pembe, KI * .75], np.r_[np.clip(ser, 0, 1), KE]; yon = np.vstack([yon, ky]); boy, sik = np.r_[boy, z + .0065], np.r_[sik, 1.3 - 1.1 * KI]; gz = A([dis((.0317, s * .0160, .0088)) for s in (-1, 1)]) if not kapali else np.zeros((0, 3))
    bk = [(dis((.050 - .004 * (i % 3), s * (.0155 + .0015 * (i % 3)), -.0125 - .0035 * (i // 3))), (A([.25 - .28 * (i % 3), s * 1., .16 - .17 * (i // 3) + .05 * (i % 3)]) @ R.T), .052 + .010 * (i % 3)) for s in (-1, 1) for i in range(9)] + [(dis((.030, s * .020, .024)), A([.5, s * .5, .8]) @ R.T, .030) for s in (-1, 1) for _ in range(2)]
    H.mkdir(exist_ok=True); np.savez_compressed(H / f"{ad}.npz", v=v.astype(np.float32), f=t.astype(np.int32), ak=ak.astype(np.float16), pembe=pembe.astype(np.float16), camur=np.zeros(len(v), np.float16), serit=ser.astype(np.float16), yon=yon.astype(np.float16), boy=boy.astype(np.float16), sik=np.clip(sik, 0, 9).astype(np.float16), goz=gz.astype(np.float32), bas=R.astype(np.float32), ayak=np.zeros((0, 3), np.float32), biyik=A([np.r_[a, b / np.linalg.norm(b), c] for a, b, c in bk], np.float32)); print("OK", ad, len(v), "nokta", len(t), "üçgen", flush=True)
HEPSI = {"kedi_otur": lambda: kedi("kedi_otur", "otur", .05, .0), "kedi_bak": lambda: kedi("kedi_bak", "otur", .0, .75, -.10, kuy=.8), "kedi_bak2": lambda: kedi("kedi_bak2", "otur", .0, -.75, .12, kuy=-.4), "kedi_uyur": lambda: kedi("kedi_uyur", "uyur", kapali=True), **{f"kedi_yuru{i + 1}": (lambda i=i: kedi(f"kedi_yuru{i + 1}", "yuru", .08, 0, faz=i / 4, kuy=(0, .5, 0, -.5)[i])) for i in range(4)},
 "domuz_yer": lambda: domuz("domuz_yer", 1.02, .10), "domuz_cigne": lambda: domuz("domuz_cigne", .92, .16, .05, .55, .012), "domuz_bak": lambda: domuz("domuz_bak", .02, .85, -.08, 0, -.01)}
if __name__ == "__main__": [HEPSI[a]() for a in (sys.argv[1:] or HEPSI)]
