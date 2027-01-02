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
    v, t, n, _ = marching_cubes(F, 0, spacing=(h,) * 3); return (v + A(lo)).astype(np.float32), t[:, ::-1].astype(np.int32)
def normal(v, t): n = np.zeros_like(v); q = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); [np.add.at(n, t[:, i], q) for i in range(3)]; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
yum = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# ------------------------------------------------------------------ domuz (renk gercek.py _DM: pembe deri, açık sarı kıl)
def domuz(ad, egim, bakis, yat=0., cene=0., kuyruk=0., on=(0, 0), h=.0066):
    """egim: başın aşağı açısı, bakis: -y'ye dönüş, yat: yana yatış, cene: ağız açıklığı, on: ön ayakların ileri payı."""
    K0 = A([.47, 0, .585 - .05 * max(0, egim)]); R = rot("z", -bakis) @ rot("y", egim) @ rot("x", yat); bas = lambda p: (p - K0.astype(np.float32)) @ R.astype(np.float32); dis = lambda q: A(q) @ R.T + K0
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
    lo, hi = A([-.80, -.42, .02]), A([1.02, .36, .86]); lo[1] = min(lo[1], dis((.42, 0, 0))[1] - .12); v, t = yuzey(f, lo, hi, h); n = normal(v, t); q = (v - K0) @ R
    # maskeler
    nz = gurultu(v, 7, 5, 3) * .5; ds = yum(.345, .357, q[:, 0]) * (np.abs(q[:, 1]) < .085) * (q[:, 2] > -.125) * (q[:, 2] < .04); kafam = (1 - yum(-.02, .05, np.maximum(elips(v, tuple(dis((.12, 0, -.01))), (.30, .24, .24)), 0))) * (q[:, 0] > -.06)
    ak = np.maximum(1 - yum(.115, .165, v[:, 2] + .035 * nz), yum(.245, .30, q[:, 0] + .03 * nz) * (kafam > .2)); ak = np.maximum(ak, (v[:, 0] < -.70) * 1.); ak = ak * (1 - (v[:, 2] > .17) * (kafam < .2) * (v[:, 0] > -.68))
    pembe = np.maximum(ds, np.exp(-((np.linalg.norm((q * [1, 1, 1]) - 0, axis=1) * 0 + np.abs(q[:, 2] + .086)) / .007) ** 2) * (q[:, 0] > .17) * (kafam > .3) * .35); camur = np.clip(1 - yum(.05, .36, v[:, 2] + .12 * nz + .05 * gurultu(v, 23, 8, 2)), 0, 1); camur = np.maximum(camur, .75 * yum(.30, .37, q[:, 0]) * (kafam > .3) * (egim > .4) * yum(-.2, .5, nz + .2))
    # kıl yönü: gövdede arkaya ve aşağı, bacakta aşağı, yüzde geriye
    yon = np.tile(A([-1., 0, -.28]), (len(v), 1)); yon[:, 2] -= .55 * np.abs(n[:, 1]); bac = (1 - yum(.24, .36, v[:, 2])) * (kafam < .3); yon = yon * (1 - bac[:, None]) + A([-.15, 0, -1.]) * bac[:, None]; yf = (A([-1., 0, .15]) @ R.T); k = kafam[:, None]; yon = yon * (1 - k) + yf * k; yon -= n * (yon * n).sum(1, keepdims=True); yon /= np.maximum(np.linalg.norm(yon, axis=1, keepdims=True), 1e-6)
    boy = .036 * (1 - .45 * bac) * (1 - .55 * kafam); boy *= 1 + .9 * np.exp(-(v[:, 1] / .05) ** 2) * (n[:, 2] > .5) * (kafam < .5); goz = np.minimum(np.linalg.norm(q - [.165, .10, .038], axis=1), np.linalg.norm(q - [.165, -.10, .038], axis=1)); sik = (1 - .96 * ds) * (1 - .9 * (pembe > .4)) * yum(.022, .036, goz); boy = np.where(v[:, 0] < -.71, .05, boy)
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
    v, t = np.vstack([v, KV]), np.vstack([t, KT + N0]); z = np.zeros(len(KV)); ak, pembe, camur = np.r_[ak, z], np.r_[pembe, KI * .55], np.r_[camur, z + .12]; yon = np.vstack([yon, ky]); boy, sik = np.r_[boy, z + .014], np.r_[sik, 1 - .75 * KI]
    gozler = A([dis((.160, s * .0895, .037)) for s in (-1, 1)]); ayak = A([(.338 + on[0], -.134, 0), (.338 + on[1], .134, 0), (-.480, -.136, 0), (-.480, .136, 0)])
    H.mkdir(exist_ok=True); np.savez_compressed(H / f"{ad}.npz", v=v.astype(np.float32), f=t.astype(np.int32), ak=ak.astype(np.float16), pembe=pembe.astype(np.float16), camur=camur.astype(np.float16), yon=yon.astype(np.float16), boy=boy.astype(np.float16), sik=sik.astype(np.float16), goz=gozler.astype(np.float32), bas=R.astype(np.float32), ayak=ayak.astype(np.float32)); print("OK", ad, len(v), "nokta", len(t), "üçgen", flush=True)
HEPSI = {"domuz_yer": lambda: domuz("domuz_yer", .95, .10), "domuz_cigne": lambda: domuz("domuz_cigne", .84, .16, .05, .55, .012), "domuz_bak": lambda: domuz("domuz_bak", .02, .85, -.08, 0, -.01)}
if __name__ == "__main__": [HEPSI[a]() for a in (sys.argv[1:] or HEPSI)]
