# Mekân parçaları (esyalar.py tarafından okunur): kışla, zeminler, oda, dış ve iç mobilya.
def sweep(prof, x0, x1, m, loc=(0, 0, 0), crease=35):
    """Profil (y, z) x boyunca uzatılır: silme, süpürgelik, oluk."""
    return loft([[(x, y, z) for y, z in prof] for x in (x0, x1)], m, crease=crease, loc=loc)
def leafpot(x, y, z, W, rnd, pot, gs, fl):
    rbox((W, .2, .17), (x, y, z), pot, .02); rbox((W + .04, .23, .035), (x, y, z + .085), pot, .01)
    for i in range(int(W * 22)):
        px = x - W / 2 + .05 + rnd.random() * (W - .1); py = y + rnd.uniform(-.08, .06); h = rnd.uniform(.05, .17); ball(.045, (px, py, z + .09 + h * .6), rnd.choice(gs), (1, 1, .7), 1, rot=(rnd.random(), rnd.random(), 0))
        if i % 2: ball(.03, (px, py - .03, z + .11 + h), rnd.choice(fl), (1, 1, .6), 1)
def kisla():
    """Kışla cephesi. Ön duvar y = 0, x motor eksenindeki gibi (-19 .. 15). Kapı x = 1.04."""
    W, O, O2, wh, sh = mat("#d9a866"), mat("#4f7f34"), mat("#416b2b"), mat("#f6f0e0"), mat("#d8ccb0"); gl, dk, dk2, st, br = mat("#3f74b0", .6), mat("#4a3a2c"), mat("#5f4a36"), mat("#e9dfc8"), mat("#b0603c")
    T = [mat("#b8432a"), mat("#c85033"), mat("#a33a24")]; met, cur, brass = mat("#7f8a90", .5, 0, .2), mat("#f4e2b8"), mat("#e8b93a", .35, 0, .3); rnd = random.Random(11); gs = [mat("#4f8f34"), mat("#6aa83e")]; fl = [mat("#e0503a"), mat("#f2c43a"), mat("#f4f0e6")]; pot = mat("#b8623a")
    wins = [(-17.2 + i * 3.04, z, f, i) for f, z in enumerate((2.25, 5.05)) for i in range(11) if not (f == 0 and i == 6)]
    # duvar: pencere boşluklu ön yüz (şeritler), gövde geride
    rbox((34, 6.7, 6.6), (-2, 3.62, 3.3), W, 0)
    xs = sorted([-17.2 + i * 3.04 for i in range(11)])
    for f, zc in enumerate((2.25, 5.05)):
        z0, z1 = (0, 3.45) if f == 0 else (3.45, 6.6); e = [-19.0] + [v for x in xs for v in (x - .64, x + .64)] + [15.0]
        for k in range(0, len(e), 2): rbox((e[k + 1] - e[k], .3, z1 - z0), ((e[k] + e[k + 1]) / 2, .15, (z0 + z1) / 2), W, 0)
        for i, x in enumerate(xs):
            if f == 0 and i == 6: rbox((1.28, .3, 3.45 - 2.72), (x, .15, (3.45 + 2.72) / 2), W, 0); continue
            for a, b in ((z0, zc - .67), (zc + .67, z1)): rbox((1.28, .3, b - a), (x, .15, (a + b) / 2), W, 0)
    # taban kaplaması
    for a, b in ((-19.05, .0), (2.08, 15.05)):
        rbox((b - a, .07, 1.14), ((a + b) / 2, -.03, .57), O, .01); sweep([(-.1, 1.14), (-.12, 1.17), (-.12, 1.21), (-.09, 1.24), (.0, 1.26), (0, 1.14)], a, b, wh); sweep([(-.1, 0), (-.1, .16), (-.075, .2), (0, .2), (0, 0)], a, b, st); x = a + .55
        while x < b - .3: rbox((.96, .03, .7), (x + .0, -.07, .68), O2, .02); rbox((.8, .03, .54), (x, -.082, .68), O, .02); x += 1.14
    # dökülmüş sıva altında tuğla
    for cx, cz in ((-4.05, 1.72), (3.05, 3.05), (-1.55, 4.35), (5.55, 1.75), (-7.2, 3.0), (8.9, 4.4)):
        for r in range(4):
            for c in range(4 - abs(r - 1) % 2):
                if rnd.random() > .15: rbox((.17, .03, .07), (cx + c * .19 + (r % 2) * .09 - .3, -.006, cz + r * .088), br, .012)
    for z in [i * .42 + .3 for i in range(15)]:   # köşe taşları
        for s in (-18.9, 14.9): rbox((.5 if int(z * 10) % 2 else .36, .1, .36), (s, -.03, z), st, .03)
    sweep([(-.05, 3.38), (-.14, 3.42), (-.14, 3.5), (-.18, 3.53), (-.18, 3.58), (0, 3.64), (0, 3.38)], -19.1, 15.1, wh)
    sweep([(-.06, 6.3), (-.06, 6.38), (-.2, 6.46), (-.2, 6.54), (-.34, 6.62), (-.34, 6.72), (0, 6.74), (0, 6.3)], -19.15, 15.15, wh)
    for i in range(85): rbox((.17, .16, .13), (-18.8 + i * .4, -.1, 6.25), sh, .015)
    # pencereler
    for x, z, f, i in wins:
        for s in (-1, 1): rbox((.13, .1, 1.6), (x + s * .69, -.03, z), wh, .018); rbox((.05, .07, 1.26), (x + s * .59, .1, z), wh, .01)
        rbox((1.66, .13, .16), (x, -.04, z + .82), wh, .02); rbox((.2, .17, .24), (x, -.05, z + .83), st, .025); rbox((1.72, .26, .08), (x, -.1, z - .8), wh, .02); [rbox((.1, .14, .16), (x + s * .62, -.06, z - .9), sh, .02) for s in (-1, 1)]
        rbox((1.24, .02, 1.3), (x, .2, z), gl, 0); rbox((1.22, .06, .05), (x, .1, z + .64), wh, .01); rbox((1.22, .06, .07), (x, .1, z - .62), wh, .01); rbox((.08, .07, 1.28), (x, .09, z), wh, .014); rbox((1.2, .05, .045), (x, .1, z + .2), wh, .01); bolt((x + .0, .05, z - .1), brass, .018)
        for s in (-1, 1):   # perde
            rows = [[(x + s * (.56 - q * (.30 - .16 * abs(math.sin(v * PI * .9)))) , .165 + .018 * math.sin(q * 22), z + .6 - v * 1.15) for q in [j / 12 for j in range(13)]] for v in [k / 8 for k in range(9)]]; bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rows]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(12)]; c2 = mat("#f4e2b8", .92, 0, 0, 0, 1); ob(fix(bm), c2, crease=180)
        if f == 1 or i in (2, 9):
            for s in (-1, 1):   # panjur
                X = x + s * 1.02; rbox((.5, .05, 1.5), (X, -.03, z), O2, .012); [rbox((.07, .07, 1.5), (X + q * .215, -.045, z), O, .012) for q in (-1, 1)]; [rbox((.4, .07, .08), (X, -.045, z + q * .71), O, .012) for q in (-1, 0, 1)]; [rbox((.38, .035, .05), (X, -.06, z - .62 + k * .1), O, .008, (.55, 0, 0)) for k in range(13) if abs(-.62 + k * .1) > .06]
        if (f, i) in ((0, 5), (0, 7), (1, 4), (1, 6), (1, 8)): leafpot(x, -.17, z - .68, 1.2, rnd, pot, gs, fl)
    # çatı: oluklu kiremit sıraları
    for r in range(9):
        y0, z0 = -.62 + r * .42, 6.78 + r * .235
        for c in range(118):
            X = -19.4 + c * .295; m = T[rnd.choice((0, 0, 1, 1, 2))]; n = 6; P = [(math.cos(PI * k / n) * .15, math.sin(PI * k / n) * .085) for k in range(n + 1)]
            bm = bmesh.new(); A = [bm.verts.new((X + p, y0, z0 + q)) for p, q in P]; B = [bm.verts.new((X + p * .9, y0 + .5, z0 + .28 + q)) for p, q in P]; C = [bm.verts.new((X + p * .82, y0 + .004, z0 + q * .78 - .004)) for p, q in P]; [bm.faces.new((A[k], A[k + 1], B[k + 1], B[k])) for k in range(n)]; [bm.faces.new((A[k], C[k], C[k + 1], A[k + 1])) for k in range(n)]; ob(fix(bm), mat(m["k"].split("|")[0], .92, 0, 0, 0, 1))
    rbox((34.9, 4.2, .06), (-2, 1.35, 7.72), T[2], 0, (.51, 0, 0)); rbox((34.9, .12, .16), (-2, -.5, 6.74), dk2, .01)
    sweep([(-.72, 6.86), (-.84, 6.84), (-.86, 6.74), (-.8, 6.66), (-.7, 6.64), (-.62, 6.68), (-.62, 6.72), (-.7, 6.69), (-.78, 6.7), (-.82, 6.76), (-.8, 6.82), (-.72, 6.83)], -19.45, 15.45, met)
    for X in (-6.55, 5.62, 11.7):   # iniş borusu
        tube([(X, -.74, 6.68), (X, -.7, 6.45), (X, -.2, 6.1), (X, -.15, 5.9), (X, -.15, .35), (X, -.18, .2), (X, -.34, .1)], .055, met, 12, smooth=False); [ring(.06, .012, dk2, (X, -.15, z), (0, 0, 0), 18, 8) for z in (1.35, 2.9, 4.5, 5.7)]
    for X in (-9, 4.3): rbox((.75, .6, 1.5), (X, 1.9, 8.8), br, .02); rbox((.92, .78, .14), (X, 1.9, 9.55), st, .03); [lathe([(.12, 0), (.11, .32), (.13, .34), (.1, .34)], T[0], (X + s * .18, 1.9, 9.6), seg=18) for s in (-1, 1)]
    # kapı
    X = 1.04; rbox((1.28, .04, 2.7), (X, .24, 1.35), dk, 0)
    for s in (-1, 1):
        rbox((.14, .18, 2.78), (X + s * .71, -.02, 1.39), wh, .025); rbox((.6, .07, 2.02), (X + s * .31, .15, 1.16), dk2, .012); [rbox((.42, .04, h), (X + s * .31, .11, z), dk, .018) for z, h in ((.52, .5), (1.1, .46))]; rbox((.42, .03, .52), (X + s * .31, .118, 1.78), gl, .01); [rbox((.46, .05, .04), (X + s * .31, .105, z), dk2, .008) for z in (1.5, 1.78, 2.06)]; rbox((.03, .05, .54), (X + s * .31, .105, 1.78), dk2, .008)
        tube([(X + s * .06, .1, 1.18), (X + s * .06, .04, 1.2), (X + s * .06, .04, 1.34), (X + s * .06, .1, 1.36)], .012, brass, 8); rbox((.62, .02, .16), (X + s * .31, .1, .22), brass, .006)
    rbox((1.3, .07, .07), (X, .13, 2.22), wh, .012); rbox((1.22, .03, .36), (X, .16, 2.45), gl, .005); [rbox((.035, .05, .36), (X + q, .13, 2.45), wh, .008) for q in (-.3, 0, .3)]; rbox((1.6, .2, .16), (X, -.03, 2.78), wh, .03)
    for k, (w, d, z) in enumerate(((2.5, 1.25, .05), (2.1, .85, .15))): rbox((w, d, .11), (X, -d / 2, z), st, .025)
    sl = lambda c: (c.x, c.y, c.z); rbox((2.7, 1.45, .05), (X, -.7, 3.02), O, .015, (.13, 0, 0)); [rbox((.06, 1.45, .05), (X - 1.3 + i * .325, -.7, 3.06), O2, .012, (.13, 0, 0)) for i in range(9)]
    for i in range(14): lathe([(0, -.012), (.096, -.012), (.096, .012), (0, .012)], O if i % 2 else wh, (X - 1.25 + i * .1923, -1.42, 2.9), (PI / 2, 0, 0), 16)
    for s in (-1, 1): tube([(X + s * 1.2, -.02, 2.35), (X + s * 1.2, -.35, 2.5), (X + s * 1.2, -.8, 2.86), (X + s * 1.2, -1.1, 2.9)], .028, dk, 10); tube([(X + s * 1.2, -.02, 2.9), (X + s * 1.2, -.02, 2.3)], .028, dk, 10, smooth=False)
    for s in (-1, 1): lathe([(0, .17), (.05, .15), (.1, .1), (.13, .06), (.12, .05), (0, .07)], dk, (X + s * 1.12, -.24, 2.02), seg=24); ball(.07, (X + s * 1.12, -.24, 2.03), mat("#ffe2a0", .9, 0, 0, .5), sub=2); tube([(X + s * 1.12, 0, 2.1), (X + s * 1.12, -.1, 2.26), (X + s * 1.12, -.24, 2.19)], .014, dk, 8)
def zemin_tas():
    """Avlu taşı: x -10.8..10.8, z -7.2..7.2 (motor), üst yüzey 0."""
    C = [mat("#7d6a5a"), mat("#87735f"), mat("#735f51")]; g = [mat("#5f9a2e"), mat("#4f8426")]; ck, ln = mat("#5c4c40"), mat("#f3eee2"); rnd = random.Random(21)
    for i in range(18):
        for j in range(12):
            x, y = -10.2 + i * 1.2, -6.6 + j * 1.2; rbox((1.188, 1.188, .1), (x, y, -.05 - rnd.uniform(0, .003)), rnd.choice(C), .012, seg=2)
            if rnd.random() < .16:
                p = V((x + rnd.uniform(-.5, .5), y + .58, .0005)); P = [p.copy()]
                for k in range(5): p = p + V((rnd.uniform(-.13, .13), -rnd.uniform(.08, .2), 0)); P.append(p.copy())
                tube([tuple(q) for q in P], .0035, ck, 4, smooth=False)
            if rnd.random() < .3 and abs(y) > 1.3:
                for k in range(rnd.randint(4, 8)): a = rnd.uniform(0, 2 * PI); q = V((x - .6 + rnd.uniform(-.03, .03), y - .6 + rnd.uniform(-.05, .05), 0)); L = rnd.uniform(.05, .11); tube([q, q + V((math.cos(a) * .015, math.sin(a) * .015, L * .6)), q + V((math.cos(a) * .045, math.sin(a) * .045, L))], .0045, rnd.choice(g), 4, res=3)
            if rnd.random() < .22: ball(.018, (x + rnd.uniform(-.5, .5), y + rnd.uniform(-.5, .5), .006), C[1], (1.3, 1, .6), 1)
    for y in (1.05, -1.25):   # aşınmış boya çizgisi
        x = -10.8
        while x < 10.8:
            L = rnd.uniform(.5, 1.5); n = 7; P = [(x + L * k / n, .045 + rnd.uniform(-.004, .003)) for k in range(n + 1)] + [(x + L - L * k / n, -.045 + rnd.uniform(-.003, .004)) for k in range(n + 1)]
            bm = bmesh.new(); bm.faces.new([bm.verts.new((a, y + b, .003)) for a, b in P]); me = fix(bm); o = ob(me, mat("#f3eee2", .92, 0, 0, 0, 1)); x += L + (rnd.uniform(.006, .03) if rnd.random() < .5 else 0)
def zemin_tahta():
    """Ahşap döşeme, 9.6 x 8.6 m; renkler #555555 açık, #444444 orta, #333333 koyu yerine boyanır."""
    C = [mat("#555555"), mat("#444444"), mat("#444444"), mat("#333333")]; dk = mat("#222222"); rnd = random.Random(5); rbox((9.7, 8.7, .05), (0, -2.1, -.055), dk, 0)
    for j in range(48):
        y = 2.15 - j * .18; x = -4.8 - rnd.uniform(0, 1.2)
        while x < 4.8:
            L = rnd.uniform(1.2, 2.2); a, b = max(x, -4.8), min(x + L, 4.8)
            if b - a > .1:
                rbox((b - a - .006, .174, .04), ((a + b) / 2, y, -.02 - rnd.uniform(0, .0012)), rnd.choice(C), .005, seg=1)
                for e in (a + .05, b - .05): bolt((e, y - .05, -.0012), dk, .006, 'z'); bolt((e, y + .05, -.0012), dk, .006, 'z')
                if rnd.random() < .35: q = rnd.uniform(a + .15, max(a + .16, b - .15)); lathe([(0, .0008), (.012, .0008), (.013, 0), (0, 0)], dk, (q, y + rnd.uniform(-.04, .04), 0), seg=12); tube([(q - .09, y + .02, .0002), (q, y + .032, .0002), (q + .09, y + .018, .0002)], .0014, dk, 4)
            x += L
def oda_duvar():
    """Oda arka duvarı 9.6 x 5.4, yüz z = 0. Renkler: #aaaaaa üst, #666666 alt, #5a5a5a alt gölge."""
    up, lo, lo2, wh, dk, sw = mat("#aaaaaa"), mat("#666666"), mat("#5a5a5a"), mat("#f4ecd6"), mat("#3b2a22"), mat("#efe6cf"); rnd = random.Random(9)
    rbox((9.6, .2, 5.4), (0, .1, 2.7), up, 0); rbox((9.6, .02, 1.15), (0, -.01, .575), lo2, 0)
    for i in range(80): rbox((.113, .022, 1.02), (-4.74 + i * .12, -.022, .64), lo, .01, seg=2)
    sweep([(0, 1.12), (-.045, 1.13), (-.05, 1.16), (-.075, 1.185), (-.075, 1.21), (-.03, 1.225), (-.02, 1.25), (0, 1.25)], -4.8, 4.8, wh); sweep([(0, 0), (-.06, 0), (-.06, .11), (-.05, .135), (-.035, .145), (-.03, .165), (0, .17)], -4.8, 4.8, dk); sweep([(0, 3.5), (-.03, 3.51), (-.045, 3.54), (-.03, 3.57), (0, 3.58)], -4.8, 4.8, wh); sweep([(0, 5.1), (-.05, 5.12), (-.08, 5.2), (-.16, 5.3), (-.2, 5.4), (0, 5.4)], -4.8, 4.8, wh)
    for x, z in ((1.1, 1.45), (-3.2, 1.45)): rbox((.1, .015, .1), (x, -.008, z), sw, .008); rbox((.045, .02, .06), (x, -.018, z), wh, .006, (.12, 0, 0))
    for x in (-2.2, 2.7): rbox((.11, .014, .11), (x, -.04, .36), sw, .01); lathe([(.03, 0), (.03, .008), (.024, .008), (.022, .002), (0, .002)], wh, (x, -.047, .36), (PI / 2, 0, 0), 20); [bolt((x + s * .01, -.05, .36), dk, .004) for s in (-1, 1)]
    for cx, cz in ((-4.1, 2.9), (3.9, 2.2)):
        p = V((cx, -.001, cz)); P = [p]
        for k in range(6): p = p + V((rnd.uniform(-.09, .12), 0, -rnd.uniform(.05, .14))); P.append(p)
        tube([tuple(q) for q in P], .0025, lo2, 4, smooth=False)
def pencere():
    """İç pencere, cam ortası köken, cam #a8d8f0 (ışıklı)."""
    wh, sh, gl, cur, cur2, rod, br = mat("#f6f0e0"), mat("#ddd2b8"), mat("#a8d8f0", .9, 0, 0, .7), mat("#e0604a", .92, 0, 0, 0, 1), mat("#f2c43a", .92, 0, 0, 0, 1), mat("#8a5a34"), mat("#e8b93a", .35, 0, .3)
    rbox((1.22, .02, 1.34), (0, -.01, 0), gl, 0)
    for s in (-1, 1): rbox((.13, .09, 1.6), (s * .68, -.045, 0), wh, .02); rbox((.06, .07, 1.36), (s * .585, -.045, 0), sh, .012); rbox((.05, .06, 1.34), (s * .05, -.045, 0), wh, .012)
    for z in (-.73, .73): rbox((1.48, .09, .12), (0, -.045, z), wh, .02)
    rbox((1.2, .05, .04), (0, -.045, .22), wh, .01); rbox((1.66, .24, .06), (0, -.12, -.78), wh, .02); rbox((1.46, .07, .09), (0, -.05, -.855), sh, .02); tube([(.05, -.08, -.04), (.05, -.13, -.04), (.05, -.13, .06)], .01, br, 8)
    tube([(-1.02, -.2, .93), (1.02, -.2, .93)], .02, rod, 12, smooth=False); [ball(.04, (s * 1.05, -.2, .93), rod, sub=2) for s in (-1, 1)]; [tube([(s * .9, 0, .9), (s * .9, -.2, .91)], .012, rod, 8, smooth=False) for s in (-1, 1)]
    for s in (-1, 1):
        rows = []
        for v in [k / 22 for k in range(23)]:
            pin = math.exp(-((v - .62) / .16) ** 2); w0 = .46 - .24 * pin; xo = s * (.97 - .0 * pin); rows.append([(xo - s * w0 * q, -.19 + .032 * math.cos(q * 30) * (1 - .4 * pin), .91 - v * 1.95) for q in [j / 30 for j in range(31)]])
        bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rows]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(30)]; ob(fix(bm), cur, crease=180)
        tube([(s * .99, -.16, -.3), (s * .87, -.25, -.32), (s * .74, -.2, -.28)], .018, cur2, 8); [ring(.026, .005, br, (s * (.55 + i * .09), -.2, .93), (0, PI / 2, 0), 16, 8) for i in range(5)]
def tezgah():
    """Yemekhane tezgâhı 3.6 m, üst yüzey 0.965, köken zemin ortası. Panel rengi #4f8f8a."""
    p, p2, m, md, k = mat("#4f8f8a"), mat("#3f7672"), mat("#d8dde0", .4, 0, .25), mat("#9aa4aa", .4, 0, .2), mat("#3a4448")
    rbox((3.56, .56, .76), (0, 0, .5), p2, .01); rbox((3.5, .5, .1), (0, .0, .06), k, .01); rbox((3.72, .72, .05), (0, 0, .94), m, .018); rbox((3.72, .03, .09), (0, -.35, .915), m, .012)
    for i in range(6): x = -1.48 + i * .592; rbox((.55, .03, .68), (x, -.285, .5), p, .018); rbox((.43, .02, .54), (x, -.298, .5), p2, .02); rbox((.39, .02, .5), (x, -.304, .5), p, .02); tube([(x - .07, -.31, .69), (x - .07, -.345, .69), (x + .07, -.345, .69), (x + .07, -.31, .69)], .009, m, 8, smooth=False); [bolt((x + s * .25, -.3, z), md, .008) for s in (-1, 1) for z in (.19, .81)]
    for z, y in ((.8, -.47), (.8, -.54), (.8, -.61)): tube([(-1.8, y, z), (1.8, y, z)], .014, m, 10, smooth=False)
    for i in range(5): x = -1.7 + i * .85; tube([(x, -.3, .7), (x, -.42, .76), (x, -.62, .78)], .013, md, 8)
def raf():
    """Duvar rafı 1.7 x 0.34, üst yüzey z = 0.03."""
    w, w2, ir = mat("#7a4a2c"), mat("#5f3820"), mat("#3a3a40", .5, 0, .15); rbox((1.7, .34, .05), (0, 0, .005), w, .012); [tube([(-.8, -.171, z), (-.2, -.172, z + .004), (.3, -.171, z - .003), (.8, -.171, z)], .0018, w2, 4) for z in (-.004, .014)]
    for s in (-.62, .62): tube([(s, .16, -.02), (s, .16, -.26)], .012, ir, 8, smooth=False); tube([(s, .15, -.02), (s, -.13, -.022)], .012, ir, 8, smooth=False); tube([(s, .15, -.24), (s, .08, -.2), (s, -.04, -.1), (s, -.11, -.03)], .01, ir, 8); ring(.035, .007, ir, (s, .07, -.085), (0, PI / 2, 0), 18, 8); bolt((s, .145, -.2), ir, .012)
def ilan_panosu():
    """Çatılı ilan panosu: yazı yüzü 1.86 x 1.02, ortası z = 1.95, yüzey y = -0.05."""
    d, d2, ro, met = mat("#4a3a2c"), mat("#614c39"), mat("#4f7f34"), mat("#c9ced2", .35, 0, .3); rbox((1.94, .05, 1.1), (0, 0, 1.95), d2, .008)
    for s in (-1, 1): rbox((.1, .1, 2.56), (s * .98, 0, 1.28), d, .02); lathe([(0, 0), (.13, 0), (.12, .06), (.07, .1), (0, .1)], mat("#a89a88"), (s * .98, 0, 0), seg=14); rbox((1.96, .09, .08), (0, -.01, 1.95 + s * .56), d, .018); tube([(s * .93, 0, 1.2), (s * .7, 0, 1.38)], .025, d, 8, smooth=False); bolt((s * .98, -.052, 1.45), met, .018); bolt((s * .98, -.052, 2.42), met, .018)
    for s in (-1, 1):
        rbox((2.3, .3, .035), (0, s * .12, 2.66), ro, .01, (-s * .5, 0, 0)); [rbox((.02, .3, .012), (-1.1 + i * .2, s * .125, 2.683), mat("#3f682a"), .003, (-s * .5, 0, 0)) for i in range(12)]
    rbox((2.34, .07, .04), (0, 0, 2.745), mat("#3f682a"), .012); [ball(.013, (sx * .9, -.055, 1.95 + sz * .48), mat("#d8352a"), sub=2) for sx in (-1, 1) for sz in (-1, 1)]
def kenar_tasi():
    """Boyalı kenar taşı; ana renk #f3eee2."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=9, use_grid_fill=True)
    for v in bm.verts: n = (abs(v.co.x) ** 7 + abs(v.co.y) ** 7 + abs(v.co.z) ** 7) ** (1 / 7); v.co = V((v.co.x * .21, v.co.y * .1, v.co.z * .13)) / n; v.co += v.co.normalized() * .012 * noise.noise(v.co * 11)
    ob(fix(bm), mat("#f3eee2"), (0, 0, .1), crease=50); g = mat("#5f9a2e"); rnd = random.Random(2)
    for i in range(7): x = rnd.uniform(-.24, .24); tube([(x, -.11, 0), (x + rnd.uniform(-.02, .02), -.125, .05), (x + rnd.uniform(-.05, .05), -.14, rnd.uniform(.06, .11))], .005, g, 4, res=3)
    for a, b in ((-.1, .17), (.07, .12)): tube([(a, -.103, b), (a + .03, -.104, b - .035), (a + .02, -.103, b - .07)], .003, mat("#8f8272"), 4, smooth=False)
def sokak_lambasi():
    ir, ir2, gl, br = mat("#2f4038", .5, 0, .15), mat("#3d5248", .5, 0, .15), mat("#ffe6a8", .9, 0, 0, .7), mat("#e8b93a", .35, 0, .3)
    lathe([(0, 0), (.2, 0), (.2, .05), (.17, .08), (.17, .2), (.13, .26), (.1, .5), (.075, .56), (.085, .6), (.06, .66), (.05, 1.6), (.062, 1.63), (.062, 1.69), (.046, 1.72), (.04, 2.9), (.06, 2.94), (.05, 3.0), (.03, 3.04), (0, 3.04)], ir, seg=32, wob=lambda a, r, z: r * (1 + .05 * math.cos(8 * a) * (.62 < z < 2.9)))
    for s in (-1, 1): tube([(0, 0, 2.7), (s * .2, 0, 2.66), (s * .3, 0, 2.76), (s * .22, 0, 2.84), (s * .15, 0, 2.77)], .014, ir2, 8)
    lathe([(0, 3.02), (.09, 3.04), (.1, 3.08), (.07, 3.09)], ir2, seg=6); lathe([(.085, 3.09), (.15, 3.42), (0, 3.42)], gl, seg=6, crease=20); lathe([(.19, 3.42), (.2, 3.44), (.12, 3.55), (.05, 3.6), (.055, 3.63), (0, 3.7)], ir, seg=6, crease=20); ball(.03, (0, 0, 3.71), br, sub=2)
    for i in range(6): a = PI / 3 * i; tube([(.087 * math.cos(a), .087 * math.sin(a), 3.09), (.153 * math.cos(a), .153 * math.sin(a), 3.42)], .009, ir, 6, smooth=False)
def bank():
    w, w2, ir, met = mat("#b8743f"), mat("#a5642f"), mat("#2f4038", .5, 0, .15), mat("#c9ced2", .35, 0, .3)
    for i in range(4): rbox((1.7, .1, .035), (0, -.17 + i * .115, .46), w if i % 2 else w2, .012)
    for i in range(3): rbox((1.7, .03, .1), (0, .245 + i * .028, .58 + i * .125), w2 if i % 2 else w, .012, (-.2, 0, 0))
    for s in (-.7, .7):
        tube([(s, -.23, 0), (s, -.2, .2), (s, -.21, .4), (s, -.15, .435), (s, .18, .435), (s, .23, .5), (s, .32, .9)], .022, ir, 10); tube([(s, .19, .43), (s, .16, .2), (s, .24, 0)], .022, ir, 10); tube([(s, -.2, .44), (s, -.23, .6), (s, -.15, .67), (s, .1, .66), (s, .26, .64)], .018, ir, 10); [bolt((s, -.17 + i * .115, .478), met, .009, 'z') for i in range(4)]; [lathe([(0, 0), (.04, 0), (.035, .02), (0, .02)], ir, (s, y, 0), seg=14) for y in (-.23, .24)]
def cop_kovasi():
    g, g2, k, wh = mat("#4f7f34"), mat("#3f682a"), mat("#2f3338"), mat("#f3eee2"); lathe([(0, .04), (.2, .04), (.21, .06), (.245, .62), (.255, .63), (.255, .66), (.24, .66), (.2, .1), (0, .1)], g, seg=48, wob=lambda a, r, z: r * (1 + .018 * math.cos(16 * a) * (.08 < z < .6))); ring(.226, .009, g2, (0, 0, .25)); ring(.24, .009, g2, (0, 0, .48)); lathe([(.262, .66), (.265, .69), (.2, .76), (.06, .8), (0, .8)], g2, seg=48); tube([(-.05, 0, .79), (-.04, 0, .84), (.04, 0, .84), (.05, 0, .79)], .012, k, 8)
    for s in (-1, 1): tube([(s * .24, -.05, .52), (s * .29, -.03, .54), (s * .29, .03, .54), (s * .24, .05, .52)], .009, k, 8)
    rbox((.13, .01, .13), (0, -.236, .37), wh, .01, (-.06, 0, 0)); [rbox((.02, .006, .08), (q, -.243, .37), g2, .003, (-.06, 0, 0)) for q in (-.03, 0, .03)]
def cuval():
    """Patates çuvalı, ağzı açık; dibi köken."""
    j, j2, rope, pt = mat("#b98a4e"), mat("#9a703a"), mat("#e0c890"), [mat("#d8b070"), mat("#c99a58")]; rnd = random.Random(4)
    w = lambda a, r, z: r * (1 + .05 * math.sin(3 * a + z * 7) + .03 * math.sin(7 * a + 1) + .03 * math.cos(11 * a) * (z > .5)); lathe([(0, 0), (.22, 0), (.28, .03), (.31, .12), (.315, .28), (.29, .44), (.26, .54), (.268, .565), (.31, .555), (.325, .585), (.31, .625), (.27, .63), (.245, .57), (0, .52)], j, seg=54, wob=w, crease=70)
    for i in range(15): a, q = rnd.uniform(0, 2 * PI), rnd.uniform(0, .17); ball(.07, (q * math.cos(a), q * math.sin(a), .58 + .07 * (1 - q / .17)), rnd.choice(pt), (1.25, .95, .85), 2, .22, 2, rot=(0, 0, a), seed=i)
    for z, q in ((.28, .317), (.54, .265)): tube([(w(t, q, z) * math.cos(t), w(t, q, z) * math.sin(t), z) for t in [2 * PI * i / 40 for i in range(40)]], .006, rope, 6, closed=True)
    for i in range(6): rbox((.012, .004, .05), (-.07 + i * .028, -.326, .25), rope, .002, (0, .3, 0))
def rulo():
    """Boya rulosu: tüy kısmı kökende, sap aşağı."""
    y, st, red, rd = mat("#ffd83a"), mat("#c9ced2", .35, 0, .3), mat("#d8352a"), mat("#a3241b"); lathe([(0, -.155), (.03, -.155), (.055, -.15), (.066, -.14), (.067, .14), (.055, .15), (.03, .155), (0, .155)], y, rot=(0, PI / 2, 0), seg=40, wob=lambda a, r, z: r * (1 + .025 * math.sin(23 * a + 40 * z) * (r > .06))); tube([(.15, 0, 0), (.195, 0, 0), (.2, -.03, -.03), (.19, -.06, -.1), (.02, -.1, -.19), (0, -.12, -.25), (-.003, -.16, -.34)], .009, st, 10)
    tube([(-.003, -.16, -.33), (-.008, -.25, -.48), (-.014, -.33, -.62), (-.02, -.4, -.74)], .018, red, 12); [ring(.0185, .004, rd, (-.006 - k * .003, -.215 - k * .035, -.43 - k * .062), (-.52, 0, 0), 20, 8) for k in range(5)]; ball(.021, (-.0205, -.405, -.748), rd, sub=2)
def duvar():
    """Sıvasız blok duvar 4.6 x 2.9 x 0.3, ön yüz y = 0, köken dip ortası, üstünde harpuşta."""
    C = [mat("#c98f5a"), mat("#bd824e"), mat("#d39a66")]; mo, cap = mat("#a5764a"), mat("#5d8a3a"); rnd = random.Random(13); rbox((4.58, .28, 2.9), (0, .155, 1.45), mo, 0)
    for r in range(9):
        x = -2.3 - (.36 if r % 2 else 0)
        while x < 2.3:
            a, b = max(x, -2.3), min(x + .72, 2.3); x += .72
            if b - a > .05: rbox((b - a - .014, .06, .308), ((a + b) / 2, .03 - rnd.uniform(0, .004), .162 + r * .322), rnd.choice(C), .012, seg=2)
            if rnd.random() < .2 and b - a > .5: q = (a + b) / 2; z = .162 + r * .322; tube([(q - .1, -.002, z + .1), (q - .03, -.002, z + .03), (q - .05, -.002, z - .04), (q + .03, -.002, z - .1)], .003, mo, 4, smooth=False)
    for i in range(8): rbox((.59, .5, .1), (-2.1 + i * .6, .15, 2.96), cap, .025); rbox((.59, .36, .06), (-2.1 + i * .6, .15, 3.03), cap, .025)
def radyator():
    wh, sh, br = mat("#efe6d2", .5), mat("#d3c8ae", .5), mat("#e8b93a", .35, 0, .3)
    for i in range(11): x = -.5 + i * .1; rbox((.075, .14, .62), (x, 0, .42), wh, .035, seg=4); rbox((.03, .15, .44), (x, 0, .42), sh, .014)
    for z in (.18, .66): tube([(-.55, 0, z), (.55, 0, z)], .028, sh, 10, smooth=False)
    for s in (-.45, .45): rbox((.05, .12, .12), (s, 0, .06), sh, .015)
    tube([(.55, 0, .18), (.64, 0, .18), (.66, 0, .14), (.66, 0, 0)], .018, br, 10); ball(.035, (.62, 0, .22), wh, sub=2)
def tavan_lambasi():
    g, w, b, k = mat("#4f7f34", .5), mat("#fff8e0"), mat("#fff1b8", .9, 0, 0, 1.2), mat("#2f3338"); tube([(0, 0, .25), (0, 0, 1.4)], .008, k, 6, smooth=False); lathe([(0, .26), (.035, .26), (.045, .2), (.07, .17), (.17, .1), (.24, .02), (.25, 0), (.243, .0)], g, seg=48); lathe([(.243, .0), (.232, .02), (.16, .088), (.06, .15), (0, .15)], w, seg=48); ball(.055, (0, 0, .06), b, (1, 1, 1.2), 3)
def saksi():
    """Yapraklı saksı bitkisi, 0.9 m."""
    t, t2, s, G = mat("#c8623a"), mat("#a84e2c"), mat("#4a3424"), [mat("#3f8f4a", .92, 0, 0, 0, 1), mat("#56a854", .92, 0, 0, 0, 1)]; rnd = random.Random(3); lathe([(0, 0), (.12, 0), (.125, .01), (.165, .24), (.185, .245), (.188, .3), (.17, .305), (.158, .26), (0, .26)], t, seg=40); ring(.145, .005, t2, (0, 0, .13)); lathe([(0, .275), (.16, .27)], s, seg=30)
    for i in range(17):
        a = i * 2.4; L = rnd.uniform(.45, .68); up = rnd.uniform(.5, 1.25); bm = bmesh.new(); R = []
        for k in range(10):
            u = k / 9; r = L * (u * .75); z = .27 + up * L * (u - .55 * u * u * (1.5 - up * .6)); w = .07 * math.sin(PI * min(1, u * .94 + .06)) ** .8; c, d = math.cos(a), math.sin(a); R.append([bm.verts.new((r * c - q * w * d, r * d + q * w * c, z + .22 * w * abs(q))) for q in (-1, 0, 1)])
        for A, B in zip(R, R[1:]): bm.faces.new((A[0], A[1], B[1], B[0])); bm.faces.new((A[1], A[2], B[2], B[1]))
        ob(fix(bm), G[i % 2], crease=20)
def cimen():
    """Çim şeridi 24 x 1.1 m: tutamlar, papatya ve gelincik."""
    G = [mat("#5f9a2e"), mat("#74b03a"), mat("#4c8426")]; w, y, rd = mat("#f6f0e0"), mat("#f2c43a"), mat("#e0402e"); rnd = random.Random(17)
    rbox((24, 1.1, .05), (0, 0, -.02), mat("#6a9a34"), .01)
    for i in range(1500):
        x, q, h, a = rnd.uniform(-11.9, 11.9), rnd.uniform(-.5, .5), rnd.uniform(.08, .2), rnd.uniform(0, 2 * PI); m = rnd.choice(G); bm = bmesh.new()
        for k in range(3): b = a + k * 2.1; c, d = math.cos(b), math.sin(b); bm.faces.new([bm.verts.new(p) for p in ((x - d * .014, q + c * .014, 0), (x + d * .014, q - c * .014, 0), (x + c * .05, q + d * .05, h))])
        me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); ob(me, mat(m["k"].split("|")[0], .92, 0, 0, 0, 1))
    for i in range(70):
        x, q, h = rnd.uniform(-11.8, 11.8), rnd.uniform(-.45, .3), rnd.uniform(.14, .26); tube([(x, q, 0), (x + .01, q, h)], .004, G[2], 4, smooth=False)
        if i % 3: [ball(.014, (x + .01 + .02 * math.cos(t), q - .004, h + .02 * math.sin(t)), w, (1, .5, 1), 1) for t in [k * PI / 3 for k in range(6)]]; ball(.011, (x + .01, q - .012, h), y, sub=1)
        else: ball(.03, (x + .01, q, h), rd, (1, 1, .8), 2)
# ------------------------------------------------------------------ berber dükkânı
def _tufted(w, h, d, loc, m, mb, nx, nz, rot=(0, 0, 0)):
    """Düğmeli deri minder: yüz -y, ortası loc. w en, h boy, d kalınlık."""
    R = Euler(rot).to_matrix(); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=27, use_grid_fill=True); B = [((i + .5 * (j % 2) + .5) / (nx + .5) * 2 - 1, (j + .5) / nz * 2 - 1) for j in range(nz) for i in range(nx)]
    for v in bm.verts:
        x, y, z = v.co; e = max(0, (1 - abs(x) ** 6) * (1 - abs(z) ** 6)) ** .5; dp = sum(math.exp(-(((x - a) * w / 2) ** 2 + ((z - b) * h / 2) ** 2) / .00055) for a, b in B) if y < 0 else 0
        v.co = V((x * w / 2 * (1 - .03 * (1 - e)), y * d / 2 * (.45 + .55 * e) + .024 * min(1, dp) * (y < 0), z * h / 2 * (1 - .03 * (1 - e))))
    ob(fix(bm), m, loc, rot, 180)
    for a, b in B: ball(.0085, V(loc) + R @ V((a * w / 2, -d / 2 + .018, b * h / 2)), mb, (1, .6, 1), 2, rot=rot)
def berber_koltugu():
    """Klasik berber koltuğu, yüzü öne. Oturma üstü 0.56, ayaklık üstü 0.20 (z = +0.30 önde), sırt üstü 1.02, başlık 1.22."""
    L, Ld, cr, cr2, wh, dk, br = mat("#a82c2c"), mat("#7a1c1e"), mat("#d8dde0", .3, 0, .3), mat("#b9c0c6", .35, 0, .3), mat("#f4ecd8", .4), mat("#2f3338"), mat("#e8b93a", .35, 0, .3)
    lathe([(0, 0), (.33, 0), (.335, .012), (.33, .026), (.30, .04), (.2, .058), (.13, .075), (.1, .1), (.088, .13), (.088, .2), (0, .2)], cr, (0, 0, 0), seg=72); ring(.315, .008, dk, (0, 0, .004), seg=72); lathe([(0, .2), (.07, .2), (.07, .34), (.11, .36), (.13, .385), (0, .385)], cr2, seg=48); [ring(.072, .004, cr, (0, 0, z)) for z in (.22, .25, .28, .31)]
    for i in range(8): bolt((.27 * math.cos(i * PI / 4 + .3), .27 * math.sin(i * PI / 4 + .3), .046), cr2, .012, 'z')
    rbox((.56, .5, .05), (0, -.01, .405), wh, .018); rbox((.6, .54, .022), (0, -.01, .435), cr, .009); rbox((.50, .47, .13), (0, -.015, .5), L, .05, seg=5, cuts=2); tube([(-.24, -.245, .5), (.24, -.245, .5)], .006, Ld, 8); tube([(-.25, -.24, .455), (.25, -.24, .455)], .005, br, 8)
    for i in range(13): ball(.007, (-.24 + i * .04, -.252, .47), br, (1, .6, 1), 1)
    a = -.14; _tufted(.5, .5, .12, (0, .235, .80), L, Ld, 4, 5, (a, 0, 0)); rbox((.54, .05, .54), (0, .30, .80), wh, .02, (a, 0, 0)); tube([(-.262, .22, .56), (-.262, .285, 1.03), (-.2, .30, 1.075), (.2, .30, 1.075), (.262, .285, 1.03), (.262, .22, .56)], .011, cr, 10)
    for s in (-1, 1): tube([(s * .06, .305, 1.0), (s * .06, .312, 1.14)], .009, cr2, 8)
    _tufted(.27, .13, .085, (0, .288, 1.155), L, Ld, 2, 1, (a, 0, 0))
    for s in (-1, 1):   # kollar: krom dirsek, deri yastık, emaye yan
        x = s * .335; tube([(s * .28, -.17, .42), (x, -.2, .47), (x, -.225, .62), (x, -.15, .70), (x, .05, .70), (x, .2, .69), (s * .29, .26, .6)], .016, cr, 12); rbox((.075, .36, .05), (x, -.03, .725), L, .022, seg=4); tube([(x - .03, -.2, .705), (x + .03, -.2, .705)], .005, br, 6); rbox((.018, .3, .17), (x - s * .02, 0, .56), wh, .008); ring(.05, .006, br, (x - s * .008, 0, .56), (0, PI / 2, 0), 28, 8); bolt((x - s * .004, 0, .56), br, .018).rotation_euler = (0, s * PI / 2, 0)
    for s in (-1, 1): tube([(s * .15, -.2, .40), (s * .16, -.3, .33), (s * .165, -.38, .2), (s * .165, -.42, .17)], .013, cr, 10)   # ayaklık
    rbox((.42, .2, .018), (0, -.43, .178), cr, .007, (.12, 0, 0)); [rbox((.38, .009, .008), (0, -.36 - i * .023, .1915 - i * .0028), dk, .002, (.12, 0, 0)) for i in range(7)]; tube([(-.215, -.34, .195), (-.22, -.53, .172), (.22, -.53, .172), (.215, -.34, .195)], .010, cr2, 8)
    tube([(.1, .02, .30), (.3, .04, .30), (.44, -.02, .34), (.5, -.06, .37)], .010, cr2, 8); ball(.024, (.51, -.066, .375), dk, (1.5, 1, 1), 3); tube([(0, .33, .78), (0, .37, .77), (0, .38, .72)], .008, cr, 8)
def berber_aynasi():
    """Oymalı çerçeveli ayna, 0.92 x 1.24, iki yanı ampullü. Köken cam ortası, duvar arkada."""
    w, w2, g, br, b, gr = mat("#7a4528"), mat("#5a301c"), mat("#dfeaee"), mat("#e8b93a", .35, 0, .3), mat("#fff1b8", .9, 0, 0, 1.2), mat("#c9ced2")
    A = lambda R, H: [(-R, -H)] + [(-R, H * .55)] + [(R * math.cos(t), H * .55 + H * .45 * math.sin(t)) for t in [PI - PI * i / 24 for i in range(25)]] + [(R, H * .55), (R, -H)]
    prism(A(.47, .63), .05, w2, (0, .02, 0), b=.01); prism(A(.37, .53), .006, g, (0, -.014, 0))
    for R, H, r, m in ((.385, .545, .013, br), (.455, .615, .022, w), (.42, .58, .007, w2)): tube([(x, -.02, z) for x, z in A(R, H)], r, m, 10, smooth=False)
    for s in (-1, 1):
        for i in range(4): z = -.42 + i * .26; lathe([(0, 0), (.028, 0), (.03, .006), (.02, .016), (.017, .03), (0, .03)], br, (s * .42, -.012, z), (PI / 2, 0, 0), 24); ball(.03, (s * .42, -.066, z), b, (1, 1, 1), 3)
    for s in (-1, 1): tube([(s * .03, -.03, .66), (s * .12, -.035, .71), (s * .2, -.03, .67), (s * .17, -.03, .63), (s * .13, -.03, .655)], .012, br, 8)
    ball(.04, (0, -.03, .685), br, (1, .5, 1.25), 3); rbox((1.0, .09, .05), (0, -.01, -.645), w, .014)
def _sise(x, y, z, r, h, glass, label, cap):
    lathe([(0, 0), (r, 0), (r * 1.03, .006), (r * 1.03, h * .58), (r * .8, h * .7), (r * .36, h * .78), (r * .34, h * .88), (0, h * .88)], glass, (x, y, z), seg=36); lathe([(r * 1.045, h * .14), (r * 1.045, h * .48)], label, (x, y, z), seg=36); lathe([(0, h * .86), (r * .44, h * .86), (r * .46, h * .97), (r * .36, h), (0, h)], cap, (x, y, z), seg=24)
def berber_tezgahi():
    """Mermer tablalı, çekmeceli berber tezgâhı 2.9 m, üst 0.90; şişeler, fırçalar, havlu. Köken zemin, arka duvar."""
    w, w2, mb, br, dk = mat("#8a5230"), mat("#5f3820"), mat("#efe9df", .3), mat("#e8b93a", .35, 0, .3), mat("#2f3338"); rnd = random.Random(21); H = .90
    rbox((2.84, .44, .74), (0, -.24, .46), w2, .01); rbox((2.8, .4, .09), (0, -.22, .045), dk, .005); rbox((2.96, .52, .045), (0, -.26, H - .022), mb, .014, seg=4); rbox((2.96, .03, .16), (0, -.015, H + .08), mb, .008)
    for i in range(5):
        x = -1.14 + i * .57
        for z, h in ((.72, .2), (.39, .4)): rbox((.53, .025, h), (x, -.465, z), w, .010); rbox((.45, .014, h - .08), (x, -.478, z), w2, .006); rbox((.43, .014, h - .1), (x, -.483, z), w, .007); tube([(x - .05, -.49, z), (x - .045, -.52, z), (x + .045, -.52, z), (x + .05, -.49, z)], .006, br, 8); [bolt((x + s * .05, -.492, z), br, .010) for s in (-1, 1)]
    C = [("#3f8fc0", "#f4ecd6"), ("#d8a23a", "#f4e6c0"), ("#4f9a5a", "#f4ecd6"), ("#b84a3a", "#f4e6c0")]
    for k, x in enumerate((-1.34, -1.22, -1.11, -.99, .98, 1.1, 1.21)): c, l = C[k % 4]; _sise(x, -.13 - .05 * (k % 2), H, rnd.uniform(.034, .044), rnd.uniform(.17, .25), mat(c, .1), mat(l), br if k % 2 else dk)
    lathe([(0, 0), (.05, 0), (.053, .008), (.05, .19), (.046, .19), (.046, .012), (0, .012)], mat("#dfeef2", .05), (1.35, -.17, H), seg=40); lathe([(0, .012), (.045, .012), (.045, .14), (0, .14)], mat("#2f7fd0", .1), (1.35, -.17, H), seg=32)
    for a, c in ((.3, "#2f3338"), (-.35, "#c8402f"), (.05, "#f4ecd6")): rbox((.026, .005, .2), (1.35 + a * .05, -.17, H + .15), mat(c, .4), .002, (0, a, 0))
    lathe([(0, 0), (.05, 0), (.062, .01), (.07, .07), (.066, .07), (.058, .016), (0, .014)], mat("#f4f0e6", .2), (.78, -.25, H), seg=40); ball(.055, (.78, -.25, H + .068), mat("#ffffff"), (1, 1, .5), 3, .12, 5); tube([(.79, -.25, H + .07), (.83, -.27, H + .16)], .016, w, 10); ball(.03, (.795, -.252, H + .09), mat("#e8cfa0"), (1, 1, 1.2), 3, .1, 9)
    for i in range(4): rbox((.3, .2, .035), (-.72 + .006 * (i % 2), -.2, H + .02 + i * .037), mat(("#f7efdc", "#a8d0d8")[i % 2]), .015, (0, 0, .03 * (i % 3 - 1)), seg=4)
    lathe([(0, 0), (.055, 0), (.058, .01), (.05, .02), (.05, .11), (.06, .12), (.045, .15), (.02, .165), (0, .165)], mat("#e9a0a0", .25), (.6, -.14, H), seg=36)
def vantilator_ayak():
    """Vantilatörün ayağı (taban, boru, kablo)."""
    t, t2, cr, dk = mat("#6fa8a0"), mat("#4f857e"), mat("#d8dde0", .3, 0, .3), mat("#2f3338"); lathe([(0, 0), (.21, 0), (.215, .014), (.2, .034), (.09, .055), (.04, .075), (.03, .1), (0, .1)], t, seg=60); lathe([(0, .09), (.019, .09), (.019, .8), (.026, .81), (.026, .86), (.014, .87), (.014, 1.14), (0, 1.14)], cr, seg=24)
    for i in range(3): bolt((-.1 + i * .1, -.155, .046), dk if i != 1 else mat("#c8402f"), .014, 'z')
    tube([(0, .1, .09), (.03, .22, .02), (.2, .3, .008), (.5, .28, .008)], .006, dk, 6)
def vantilator_bas():
    """Vantilatörün dönen başı (motor ve arka kafes), mil z = 1.30, köken zemin."""
    t, t2, cr, dk = mat("#6fa8a0"), mat("#4f857e"), mat("#d8dde0", .3, 0, .3), mat("#2f3338"); rbox((.05, .05, .09), (0, 0, 1.16), t2, .014)
    lathe([(0, .0), (.06, 0), (.078, .02), (.082, .1), (.07, .16), (.035, .19), (0, .195)], t, (0, .02, 1.3), (-PI / 2, 0, 0), 40); [ring(.083, .0035, t2, (0, .05 + i * .022, 1.3), (PI / 2, 0, 0), 36, 8) for i in range(4)]; bolt((.06, .1, 1.385), cr, .012, 'z')
    for R in (.262, .2, .13): ring(R, .0035 if R < .26 else .007, cr, (0, .01 if R > .2 else .03, 1.3), (PI / 2, 0, 0), 60, 8)
    for i in range(28): a = 2 * PI * i / 28; c, s = math.cos(a), math.sin(a); tube([(c * .06, .035, 1.3 + s * .06), (c * .18, .032, 1.3 + s * .18), (c * .262, .008, 1.3 + s * .262)], .0022, cr, 6)

def vantilator():
    """Ayaklı vantilatör gövdesi; pervane ekseni z = 1.30, yüzü -y. Kanat ve ön kafes ayrı: vantilator_kanat, vantilator_kafes."""
    vantilator_ayak(); vantilator_bas()
def vantilator_kanat():
    """Dört kanatlı pervane, ekseni y, ortası köken."""
    b, c = mat("#8ec4bc", .3), mat("#e8b93a", .35, 0, .3)
    for k in range(4):
        bm = bmesh.new(); R = []; a0 = k * PI / 2
        for i in range(33):
            u = i / 32; r = .03 + .2 * u; w = (.12 + .5 * math.sin(PI * min(1, u * .8 + .12)) ** .8) * (1 - .75 * max(0, u - .82) / .18); row = []
            for j in range(17): v = j / 16 * 2 - 1; a = a0 + .25 * u + v * w; row.append(bm.verts.new((r * math.cos(a), v * .03 * (1 - .3 * u) + .008 * v * v, r * math.sin(a))))
            R.append(row)
        for A, B in zip(R, R[1:]): [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for j in range(16)]
        bm.normal_update(); q = bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=.004); ob(fix(bm), b, crease=50)
    lathe([(0, -.03), (.03, -.03), (.042, -.02), (.044, .02), (0, .024)], c, rot=(PI / 2, 0, 0), seg=36)
def vantilator_kafes():
    """Ön tel kafes, ortası köken."""
    cr, br = mat("#d8dde0", .3, 0, .3), mat("#e8b93a", .35, 0, .3); [ring(R, r, cr, (0, y, 0), (PI / 2, 0, 0), 60, 8) for R, r, y in ((.262, .007, 0), (.205, .0032, -.034), (.13, .0032, -.046))]
    for i in range(28): a = 2 * PI * i / 28; c, s = math.cos(a), math.sin(a); tube([(c * .045, -.05, s * .045), (c * .13, -.046, s * .13), (c * .21, -.033, s * .21), (c * .262, 0, s * .262)], .0021, cr, 6)
    lathe([(0, .012), (.03, .01), (.048, 0), (.048, -.006), (0, -.006)], br, (0, -.05, 0), (PI / 2, 0, 0), 36)
def berber_diregi():
    """Dönen çizgili berber direği, duvara asılı, 0.86 m; köken silindir ortası."""
    cr, wh, rd, bl, dk = mat("#d8dde0", .3, 0, .3), mat("#f4ecd8", .3), mat("#d8352a", .3), mat("#2f5fb0", .3), mat("#4a3a2c"); lathe([(0, -.28), (.07, -.28), (.07, .28), (0, .28)], wh, seg=48)
    for k in range(4):
        bm = bmesh.new(); R = []
        for i in range(61): u = i / 60; a = k * PI / 2 + u * 2 * PI * 1.25; R.append([bm.verts.new((.0712 * math.cos(a + j * .11), .0712 * math.sin(a + j * .11), -.28 + .56 * u)) for j in range(5)])
        for A, B in zip(R, R[1:]): [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for j in range(4)]
        ob(fix(bm), rd if k % 2 else bl, crease=180)
    for s in (-1, 1): lathe([(0, .27), (.09, .27), (.094, .285), (.088, .31), (.06, .34), (.03, .365), (0, .37)], cr, rot=(0, 0, 0) if s > 0 else (PI, 0, 0), seg=48); tube([(0, .03, s * .3), (0, .15, s * .3)], .016, cr, 10); rbox((.1, .03, .1), (0, .155, s * .3), dk, .01)
    ball(.045, (0, 0, .4), cr, sub=3)
def _makas(a):
    """Makas, ucu +x yönünde, mil kökende; a: ağız açıklığı (yarım, radyan)."""
    st, dk, br = mat("#d5dbde", .2, 0, .4), mat("#2f3338"), mat("#e8b93a", .35, 0, .3)
    for s in (-1, 1):
        L = [prism([(-.01, -.008), (.03, -.009), (.14, -.0015), (.142, .0005), (.03, .004), (-.01, .007)], .004, st, b=.0008), tube([(-.005, 0, 0), (-.05, 0, .012), (-.082, 0, .022)], .0055, st, 8), ring(.021, .0052, dk, (-.103, 0, .030), (PI / 2, 0, 0), 30, 10)]
        if s > 0: L.append(tube([(-.122, 0, .036), (-.14, 0, .045), (-.15, 0, .042)], .003, st, 6))
        M_ = Matrix.Translation((0, s * .003, 0)) @ Matrix.Rotation(-s * a, 4, 'Y') @ Matrix.Diagonal((1, 1, s, 1))
        for o in L:
            o.data.transform(M_ @ Matrix.LocRotScale(o.location, o.rotation_euler, None)); o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
            if s < 0: o.data.flip_normals()
    bolt((0, -.006, 0), br, .007)
def makas_acik(): _makas(.30)
def makas_kapali(): _makas(.02)
def tarak():
    """Kemik tarak 18 cm, dişleri aşağı, ortası köken."""
    m = mat("#a8622e", .25); rbox((.18, .0055, .014), (0, 0, .012), m, .0026); [rbox((.0016 if x < 0 else .0024, .003, .03), (x, 0, -.008), m, .0006) for x in [-.085 + i * .0034 for i in range(25)] + [.004 + i * .0052 for i in range(16)]]; rbox((.005, .005, .034), (-.0885, 0, -.004), m, .002); rbox((.005, .005, .034), (.0885, 0, -.004), m, .002)
def el_aynasi():
    """Saplı el aynası; yüzü -y, ortası cam ortası, sap altı -0.26."""
    w, g, br = mat("#7a4528"), mat("#dfeaee"), mat("#e8b93a", .35, 0, .3); lathe([(0, .012), (.1, .012), (.112, .006), (.115, 0), (.112, -.007), (.1, -.01), (.096, -.008), (0, -.008)], w, rot=(PI / 2, 0, 0), seg=64); lathe([(0, .0125), (.094, .0125)], g, rot=(PI / 2, 0, 0), seg=64); ring(.096, .004, br, (0, -.0125, 0), (PI / 2, 0, 0), 64, 8); lathe([(0, -.27), (.012, -.268), (.018, -.255), (.013, -.235), (.016, -.19), (.012, -.14), (.018, -.118), (.014, -.105), (0, -.105)], w, seg=28); ring(.0155, .003, br, (0, 0, -.12), seg=28)
def peruk():
    """Kabarık siyah peruk, 0.6 m; köken başın ortası (yarıçap 0.28), yüzü -y, içi file."""
    b, b2, n = mat("#1f1a1c", .3), mat("#3a3034", .3), mat("#c9a888"); rnd = random.Random(12); H = lambda a: .05 - .06 * max(0, -math.cos(a))
    lathe([(.285, .045), (.292, .05), (.288, .13), (.235, .215), (.13, .275), (0, .295)], b, seg=64); lathe([(0, .283), (.12, .262), (.222, .204), (.272, .125), (.277, .05), (.285, .045)], n, seg=64); ring(.284, .006, n, (0, 0, .05), seg=64); ball(.15, (.01, -.13, .27), b, (1.35, .9, .55), 4, .05, 3)
    sh = lambda a, e, k: (k * .292 * math.cos(e) * math.sin(a), -k * .292 * math.cos(e) * math.cos(a), .05 + k * .262 * math.sin(e))
    for i in range(620):   # tepeden yanlara ve arkaya taranmış ince tutamlar
        a, e = rnd.uniform(-PI, PI), rnd.uniform(.25, 1.4); d = .22 * (1 if a > 0 else -1); k = rnd.uniform(1.0, 1.035); tube([sh(a, e, k), sh(a + d * .5, e - .17, k + .03), sh(a + d, max(-.03, e - .36), k + .005)], rnd.uniform(.003, .0062), rnd.choice((b, b, b2)), 6)
    for i in range(420):   # öne kabaran kâkül
        x = rnd.uniform(-.2, .2); z = rnd.random(); y0 = -.262 + .075 * (x / .2) ** 2; w = rnd.uniform(-.012, .012); tube([(x + w, y0 + .01, .15 + .05 * z), (x * 1.08 + .012, y0 - .075 - .025 * z, .235 + .035 * z), (x * 1.07 + .032, y0 - .03 + .03 * z, .345 + .05 * z - .9 * x * x), (x * .95 + .05, y0 + .12, .378 + .03 * z - 1.2 * x * x), (x * .85 + .045, y0 + .27, .32 - .8 * x * x)], rnd.uniform(.0032, .0068), rnd.choice((b, b, b2)), 6)
def onluk():
    """Koltukta oturanın üstündeki berber önlüğü: gerçek kumaş düşüşü (kumas.py), omuz, kollar, kucak ve dizler belli olur.
    Köken: koltuk merkezinin 0.76 m önü, zemin. Yaka üstü 1.13, arkası açık."""
    import numpy as np, pathlib; K = np.load(pathlib.Path(__file__).resolve().parent / "kumas" / "onluk.npy"); k, n, _ = K.shape; c, w = mat("#2f5f8a"), mat("#f4ecd6")
    def incelt(P):     # Catmull-Rom ile iki kat sık örgü
        Q = np.concatenate([2 * P[:1] - P[1:2], P, 2 * P[-1:] - P[-2:-1]]); M = (9 * (Q[1:-2] + Q[2:-1]) - Q[:-3] - Q[3:]) / 16; R = np.empty((2 * len(P) - 1,) + P.shape[1:], P.dtype); R[::2] = P; R[1::2] = M; return R
    K = incelt(incelt(K).transpose(1, 0, 2)).transpose(1, 0, 2); K[..., 1] += .76; k, n, _ = K.shape; bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in K.tolist()]
    for i, (A, B) in enumerate(zip(R, R[1:])): [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for j in range(n - 1) if not (abs(j / (n - 1) * 2 - 1) * 2.25 > 1.5 and K[i, j, 2] > 1.0)]     # ense tarafı açık: yakanın içinden kumaş görünmez
    [bm.verts.remove(v) for v in list(bm.verts) if not v.link_faces]; ob(fix(bm), c, crease=180); tube([tuple(p) for p in K[-1].tolist()], .0045, w, 8, smooth=False)
    def bant(prof, m, W, kal):     # boyun çevresinde yassı kumaş bandı: prof (yarıçap, yükseklik), uçlara doğru alçalır
        bm = bmesh.new(); R = []; N = 72
        for r, z in prof + [(r - kal, z) for r, z in prof[::-1]]:
            R.append([bm.verts.new((r * math.sin(a), .83 - r * math.cos(a), z - .024 * (a / W) ** 4 + .0012 * math.sin(9 * a))) for a in [-W + 2 * W * i / N for i in range(N + 1)]])
        for A, B in zip(R, R[1:] + R[:1]): [bm.faces.new((A[i], A[i + 1], B[i + 1], B[i])) for i in range(N)]
        for i in (0, N): bm.faces.new([r[i] for r in R])
        ob(fix(bm), m, crease=50)
    bant([(.1525, 1.070), (.151, 1.073), (.1465, 1.083), (.141, 1.098), (.138, 1.109), (.1365, 1.112), (.134, 1.113)], mat("#1f4468"), 1.35, .006)     # dik yaka
    bant([(.130, 1.085), (.128, 1.112), (.127, 1.121)], w, 1.3, .002)     # içinde ince boyun kâğıdı
def kasket():
    """Tüvit kasket; köken alt ortası, siperi -y, genişlik 0.5."""
    t, t2, d = mat("#8a7a64"), mat("#6e604e"), mat("#4a3f34"); Pr = [(.235, 0), (.243, .01), (.24, .045), (.262, .078), (.25, .125), (.18, .165), (.08, .18), (.004, .183)]; cr4 = lambda a, b, c, d, u: .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); Q = [(.004 if k == 6 and u == 1 else cr4(*(Pr[max(0, min(7, k + o))][0] for o in (-1, 0, 1, 2)), u), cr4(*(Pr[max(0, min(7, k + o))][1] for o in (-1, 0, 1, 2)), u)) for k in range(7) for u in (0, .17, .33, .5, .67, .83)] + [Pr[-1]]; lathe(Q + [(0, .183)], t, seg=72); lathe([(0, .02), (.225, .02), (.235, 0)], d, seg=72)
    for k in range(8): a = k * PI / 4 + .2; tube([(r * math.cos(a), r * math.sin(a), z + .002) for r, z in Q[14:]], .0032, t2, 6)
    ball(.018, (0, 0, .186), t, (1, 1, .5), 3); ring(.242, .004, t2, (0, 0, .03), seg=72)
    bm = bmesh.new(); R = []
    for i in range(41):
        a = (i / 40 * 2 - 1) * 1.12; L = .13 * math.cos(a / 1.12 * PI / 2) ** .6; R.append([bm.verts.new((math.sin(a) * (.235 + L * v), -math.cos(a) * (.235 + L * v), .012 - .05 * v * v)) for v in (0, .25, .5, .75, 1)])
    for A, B in zip(R, R[1:]): [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for j in range(4)]
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=.008); E = [tuple(r[4].co) for r in R]; ob(fix(bm), t2, crease=60); tube(E, .0055, t2, 8)
def bez():
    """Katlanmış sarı cam bezi, tutma noktası köken, aşağı sarkar."""
    y, r = mat("#f2c43a"), mat("#d8502a"); bm = bmesh.new(); n = 30; R = []
    for i in range(n + 1):
        u = i / n; w = .035 + .13 * u ** .7; R.append([bm.verts.new((w * (v := j / n * 2 - 1) , .018 * math.sin(v * 9 + u * 2) * (1 - .3 * u) + .01 * math.sin(u * 6), -.3 * u - .03 * v * v * u)) for j in range(n + 1)])
    for A, B in zip(R, R[1:]): [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for j in range(n)]
    bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=.005); ob(fix(bm), y, crease=180); tube([tuple(V((.035 + .13 * .95 ** .7, 0, 0)) * (j / 15 - 1) + V((0, .018 * math.sin((j / 15 - 1) * 9 + 1.9) * .7 + .01 * math.sin(5.7) - .004, -.285 - .029 * (j / 15 - 1) ** 2))) for j in range(31)], .004, r, 6); ball(.03, (0, 0, .005), y, (1.2, .8, .8), 3, .25, 4)
def para():
    """Yelpaze gibi açılmış dört kâğıt para; tutma noktası köken."""
    C = [mat("#7fb08a"), mat("#8a9ac8"), mat("#c89a6a"), mat("#7fb08a")]; d, l = mat("#3f5f4a"), mat("#f4ecd6")
    for i in range(4):
        a = -.5 + i * .33; E = Euler((0, a, 0)); P = lambda x, y, z: tuple(E.to_matrix() @ V((x, y, z))); o = rbox((.085, .0016, .17), P(0, -.004 * i, .07), C[i], .0006, E, cuts=6, bend=lambda c: (c.x, c.y + .006 * math.sin(c.z * 30), c.z)); tube([P(.036 * x, -.004 * i - .003, .07 + .078 * z) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1), (-1, -1))], .0011, d, 4, smooth=False); ring(.021, .0013, d, P(0, -.004 * i - .003, .085), (PI / 2, 0, 0), 24, 6); rbox((.05, .001, .012), P(0, -.004 * i - .003, .03), l, .0003, E)
def zemin_dama():
    """Siyah beyaz karo zemin 9.6 x 8.6 m, üstü y = 0."""
    a, b, g = mat("#efe6d4", .25), mat("#3a3436", .25), mat("#8a8074"); rnd = random.Random(6); rbox((9.7, 8.7, .05), (0, -2.1, -.0285), g, 0); q = .4
    for i in range(24):
        for j in range(22): rbox((q - .006, q - .006, .02), (-4.6 + i * q, 2.0 - j * q, -.0102 - rnd.uniform(0, .0008)), b if (i + j) % 2 else a, .003, seg=2)
def berber_cephe():
    """Berber dükkânı cephesi 11 x 6.2 m: vitrin, kapı, çizgili tente, tabela tahtası (yüzü y = -0.16, ortası x -0.45, z 3.28, 3.5 x 0.5). Kapı x = 1.15."""
    bk = [mat("#a85a3c"), mat("#b8674a"), mat("#94492f")]; jo, w, w2, gl, br, st, a1, a2, dk = mat("#8f8272"), mat("#2f6a5a"), mat("#24523f"), mat("#3f74b0", .6), mat("#e8b93a", .35, 0, .3), mat("#c9bda8"), mat("#d8352a"), mat("#f4ecd6"), mat("#2f3338"); rnd = random.Random(14)
    VX0, VX1, KX0, KX1, HT = -2.5, .42, .66, 1.64, 2.62
    for x0, x1, z0, z1 in ((-5.5, VX0, 0, 6.2), (KX1, 5.5, 0, 6.2), (VX0, KX1, HT, 6.2), (VX0, VX1, 0, .62), (VX1, KX0, 0, HT)): rbox((x1 - x0, .2, z1 - z0), ((x0 + x1) / 2, .11, (z0 + z1) / 2), jo, 0)
    for r in range(77):
        z = .04 + r * .08; x = -5.5 + .11 * (r % 2)
        while x < 5.5:
            c = x + .1
            if abs(c) < 3.6 and not ((VX0 - .09 < c < VX1 + .09 and z < HT + .05) or (KX0 - .09 < c < KX1 + .09 and z < HT + .05)): rbox((.208, .03, .068), (c, .008 - rnd.uniform(0, .006), z), rnd.choice(bk), .005, seg=1)
            x += .22
    rbox((VX1 - VX0, .1, .62), ((VX0 + VX1) / 2, -.0, .31), w, .01); [(rbox((.62, .02, .42), (x, -.055, .33), w2, .012), rbox((.54, .02, .34), (x, -.062, .33), w, .014)) for x in (-2.02, -1.3, -.58, .1 - .02)]; rbox((VX1 - VX0 + .12, .2, .05), ((VX0 + VX1) / 2, -.05, .645), st, .012)
    rbox((VX1 - VX0, .012, HT - .66), ((VX0 + VX1) / 2, .05, (HT + .66) / 2), gl, 0)
    for x in (VX0 + .04, -1.04, VX1 - .04): rbox((.08, .12, HT - .64), (x, .0, (HT + .64) / 2), w, .012)
    for z in (.69, 2.1, HT - .04): rbox((VX1 - VX0, .11, .07), ((VX0 + VX1) / 2, .0, z), w, .012)
    for x in (KX0 + .04, KX1 - .04): rbox((.09, .14, HT), (x, .0, HT / 2), w, .012)
    rbox((KX1 - KX0, .14, .09), ((KX0 + KX1) / 2, 0, HT - .04), w, .012); rbox((KX1 - KX0, .1, .06), ((KX0 + KX1) / 2, 0, 2.16), w, .01); rbox((.82, .012, .36), (1.15, .03, 2.37), gl, 0)
    rbox((.8, .05, 2.08), (1.15, .03, 1.1), w2, .01); rbox((.6, .03, 1.16), (1.15, -.0, 1.42), gl, 0)
    for x, z, a, b in ((1.15, .48, .56, .5), (1.15, .48, .48, .42)): rbox((a, .03, b), (x, -.004 - (.56 - a) * .1, z), w if a > .5 else w2, .012)
    for s in (-1, 1): rbox((.05, .05, 1.2), (1.15 + s * .31, -.006, 1.42), w, .01); rbox((.66, .05, .05), (1.15, -.006, 1.42 + s * .6), w, .01)
    tube([(.84, -.01, .95), (.82, -.07, .98), (.82, -.07, 1.28), (.84, -.01, 1.31)], .012, br, 10); rbox((.5, .03, .05), (1.15, -.02, .88), br, .01); rbox((1.3, .5, .12), (1.15, -.22, .05), st, .02)
    rbox((4.5, .14, .62), (-.45, -.07, 3.28), w, .02); rbox((4.62, .2, .07), (-.45, -.08, 3.62), w2, .018); rbox((3.6, .03, .5), (-.45, -.145, 3.28), w2, .01); [tube([(-.45 + s * 1.8, -.16, 3.03), (-.45 + s * 1.8, -.16, 3.53)], .009, br, 8) for s in (-1, 1)]; [tube([(-2.25, -.16, z), (1.35, -.16, z)], .009, br, 8) for z in (3.03, 3.53)]
    n = 20; W = 4.4 / n
    for i in range(n):   # tente
        x = -.45 - 2.2 + (i + .5) * W; m = a1 if i % 2 else a2; loft([[(x + sx * W / 2, y, z + dz) for sx, dz in ((-1, 0), (1, 0), (1, .012), (-1, .012))] for y, z in ((-.06, 2.98), (-.3, 2.90), (-.6, 2.78), (-.86, 2.66))], m, crease=180); prism([(x + W / 2 * math.cos(t), 2.66 - .15 + W / 2 * math.sin(t)) for t in [PI + PI * k / 8 for k in range(9)]] + [(x + W / 2, 2.668), (x - W / 2, 2.668)], .012, m, (0, -.865, 0))
    for s in (-1, 1): tube([(-.45 + s * 2.15, -.06, 2.62), (-.45 + s * 2.15, -.84, 2.64)], .012, dk, 8)
    for x in (-1.75, .85): tube([(x, -.1, 4.15), (x, -.35, 4.3), (x, -.55, 4.22), (x, -.6, 4.08)], .014, dk, 10); lathe([(0, .1), (.03, .1), (.05, .06), (.13, 0), (.126, 0), (.045, .05), (0, .08)], w, (x, -.6, 3.98), seg=36); ball(.035, (x, -.6, 4.0), mat("#fff1b8", .9, 0, 0, 1.2), sub=2)
    for s in range(3): tube([(-2.2 + s * .03, .03, 1.9 - s * .1), (.1, .035, 1.9 - s * .1)], .003, br, 4) if s < 1 else None

# ------------------------------------------------------------------ 1518, Strazburg (film: dans-vebasi-1518)
def kiris(p, q, w, d, m, y=0., b=.012):
    """xz düzleminde p'den q'ya ahşap kiriş; w kalınlık, d derinlik, y ön yüzün ortası."""
    L = math.hypot(q[0] - p[0], q[1] - p[1]); return rbox((L, d, w), ((p[0] + q[0]) / 2, y, (p[1] + q[1]) / 2), m, b, (0, -math.atan2(q[1] - p[1], q[0] - p[0]), 0), seg=2)
def kursunlu(x, z, W, H, y, fr, gl, le, kepenk=None, ir=None):
    """Kurşun çıtalı, baklava camlı pencere; kepenk verilirse iki yanında tahta kepenk."""
    rbox((W, .02, H), (x, y + .05, z), gl, 0)
    for s in (-1, 1): rbox((.09, .13, H + .18), (x + s * (W / 2 + .03), y, z), fr, .014); rbox((W + .24, .13, .09), (x, y, z + s * (H / 2 + .04)), fr, .014)
    rbox((.055, .09, H), (x, y + .01, z), fr, .01); rbox((W + .34, .2, .06), (x, y - .05, z - H / 2 - .1), fr, .014); q = .15
    for s in (-1, 1):
        cx, w = x + s * W / 4, W / 2 - .05
        for k in range(-12, 13):
            for e in (-1, 1):     # çapraz kurşun çıta, çerçeveye kırpılır
                P = []
                for t in (-1, 1):
                    zz = t * H / 2; xx = k * q + e * zz; P.append([xx, zz])
                (x0, z0), (x1, z1) = P; lo, hi = 0., 1.
                for a, b in ((x0, x1),):
                    for lim, sg in ((-w / 2, 1), (w / 2, -1)):
                        fa, fb = sg * (a - lim), sg * (b - lim)
                        if fa < 0 and fb < 0: lo, hi = 1, 0
                        elif fa < 0: lo = max(lo, fa / (fa - fb))
                        elif fb < 0: hi = min(hi, fa / (fa - fb))
                if hi - lo > .03: tube([(cx + x0 + (x1 - x0) * u, y + .032, z + z0 + (z1 - z0) * u) for u in (lo, hi)], .006, le, 4, smooth=False)
    if kepenk:
        for s in (-1, 1):
            X = x + s * (W / 2 + .09 + W * .26); [rbox((W * .165, .035, H + .1), (X + (k - 1) * W * .172, y - .03, z), kepenk, .008, seg=2) for k in range(3)]
            for zz in (-.32, .32): rbox((W * .5, .02, .045), (X, y - .058, z + zz * H), ir, .004); [bolt((X + k * W * .17, y - .07, z + zz * H), ir, .011) for k in (-1, 0, 1)]
def ahsap_evler():
    """Ahşap karkaslı üç ev, 13.4 x 7.4 m, cumbalı. Köken: orta evin dibi, ön duvar y = 0 (üst katlar 0.34 öne çıkar). Kapılar x = -3.35, 1.05, 4.9; orta tabela askısı (-0.55, 2.35)."""
    A, B, C = mat("#e9d7ae"), mat("#d9a98a"), mat("#cfd3b4"); tm, tm2, st, st2, gl, le, ir = mat("#4b3222"), mat("#5d4230"), mat("#a89a88"), mat("#8f8272"), mat("#3f74b0", .6), mat("#55606a"), mat("#2f3338", .5, 0, .15); kp = [mat("#5f7a4a"), mat("#8a3f2f"), mat("#4a6478")]; T = [mat("#b8432a"), mat("#a33a24"), mat("#c85033")]; pot = mat("#b8623a"); gs = [mat("#4f8f34"), mat("#6aa83e")]; fl = [mat("#e0503a"), mat("#f2c43a"), mat("#f4f0e6")]; dr = mat("#6b4428"); rnd = random.Random(1518)
    for n, (x0, x1, pl, door, w0, kat) in enumerate(((-6.7, -2.25, A, -3.35, [-5.3], [-5.6, -4.3, -3.0]), (-2.25, 2.1, B, 1.05, [-.85], [-1.45, -.1, 1.25]), (2.1, 6.7, C, 4.9, [3.4], [2.9, 4.3, 5.7]))):
        W = x1 - x0; xm = (x0 + x1) / 2; h1, h2 = 2.72 + .08 * (n == 1), 5.25 + .12 * n; J = -.34; kk = kp[n]
        # zemin kat: taş kaide + sıva, kapı ve pencere boşluğu dolgusu geride
        for a, b in ((x0, door - .55), (door + .55, x1)): rbox((b - a, .3, h1), ((a + b) / 2, .16, h1 / 2), pl, 0)
        rbox((1.1, .3, h1 - 2.1), (door, .16, (h1 + 2.1) / 2), pl, 0)
        z = 0
        for r in range(3):
            x = x0 + .04 - (.2 if r % 2 else 0)
            while x < x1 - .04:
                L = rnd.uniform(.3, .52); a, b = max(x, x0 + .03), min(x + L, x1 - .03); x += L
                if b - a > .08 and not (a < door + .62 and b > door - .62): rbox((b - a - .014, .14, .215), ((a + b) / 2, .0 - rnd.uniform(0, .02), .112 + r * .225), rnd.choice((st, st, st2)), .03, seg=2)
        kiris((x0, .76), (x1, .76), .17, .13, tm, -.01)
        px = [x0 + .09, x1 - .09, door - .66, door + .66] + [w + s * .68 for w in w0 for s in (-1, 1)]
        for p in px: kiris((p, .84), (p, h1 - .1), .16, .13, tm if rnd.random() < .6 else tm2, -.012)
        for w in w0:
            kursunlu(w, 1.66, .98, 1.04, -.02, tm2, gl, le); rbox((1.2, .1, .1), (w, -.01, 2.3), tm, .012)
            leafpot(w, -.19, 1.0, 1.05, rnd, pot, gs, fl)
        for a, b in zip(sorted(px), sorted(px)[1:]):       # çapraz payandalar
            if b - a > .45 and not (a < door < b) and not any(a < w < b for w in w0): kiris((a + .07, .85), (b - .07, h1 - .2), .12, .11, tm2, 0); (b - a > .8) and kiris((a + .07, h1 - .2), (b - .07, .85), .12, .11, tm2, .012)
        # kapı: kemerli, çivili tahta kapı, taş söve
        D = door; rbox((1.0, .05, 2.1), (D, .18, 1.05), ir, 0)
        for s in (-1, 1): [rbox((.17, .26, .4), (D + s * .57, -.0, .2 + k * .41), st if k % 2 else st2, .025, seg=2) for k in range(5)]
        for k in range(7): a = PI * (k + .5) / 7; rbox((.27, .26, .17), (D - .5 * math.cos(a) * 1.13, 0, 1.98 + .3 * math.sin(a) * 1.15), st if k % 2 else st2, .022, (0, a - PI / 2, 0), seg=2)
        for k in range(6): rbox((.158, .05, 1.98 + .22 * math.sin(PI * (k + .5) / 6)), (D - .41 + k * .164, .1, (2.0 + .22 * math.sin(PI * (k + .5) / 6)) / 2), dr, .008, seg=2)
        for zz in (.42, 1.1, 1.72): rbox((.86, .018, .06), (D, .066, zz), ir, .006); [bolt((D - .38 + k * .15, .056, zz), ir, .014) for k in range(6)]
        ring(.055, .011, ir, (D + .29, .035, 1.06), (PI / 2, 0, 0), 22, 8); rbox((.08, .02, .16), (D + .29, .06, 1.1), ir, .006); rbox((1.36, .5, .13), (D, -.2, .065), st, .03); rbox((1.1, .3, .1), (D, -.12, .17), st2, .025)
        # cumba: kiriş uçları, bingiler, birinci kat
        x = x0 + .2
        while x < x1 - .1: rbox((.15, .62, .17), (x, -.1, h1 - .03), tm2, .02); rbox((.13, .05, .15), (x, J - .07, h1 - .03), tm, .03); x += .47
        for p in (x0 + .1, door + .66 if door + .8 < x1 else xm, x1 - .1): loft([[(p + s * .06, yy, zz) for s, yy, zz in ((-1, 0, h1 - .62), (1, 0, h1 - .62), (1, J * .25, h1 - .42), (1, J * .9, h1 - .12), (1, 0, h1 - .12), (-1, 0, h1 - .12), (-1, J * .9, h1 - .12), (-1, J * .25, h1 - .42))[i:i + 1]] for i in range(0)] or [[(p + s * .065, 0, h1 - .66), (p + s * .065, J * .3, h1 - .46), (p + s * .065, J * .55, h1 - .26), (p + s * .065, J * .95, h1 - .12), (p + s * .065, 0, h1 - .12)] for s in (-1, 1)], tm)
        rbox((W - .02, .3, h2 - h1), (xm, J + .17, (h1 + h2) / 2), pl, 0); kiris((x0 + .01, h1 + .15), (x1 - .01, h1 + .15), .2, .14, tm, J - .01); kiris((x0 + .01, h2 - .1), (x1 - .01, h2 - .1), .18, .14, tm, J - .01); kiris((x0 + .02, h1 + .84), (x1 - .02, h1 + .84), .12, .11, tm2, J)
        P = sorted([x0 + .1, x1 - .1] + [w + s * .5 for w in kat for s in (-1, 1)])
        for p in P: kiris((p, h1 + .24), (p, h2 - .18), .14, .13, tm if rnd.random() < .6 else tm2, J - .008)
        for w in kat:
            kursunlu(w, h1 + 1.5, .78, .98, J - .02, tm2, gl, le); kiris((w - .44, h1 + .27), (w + .44, h1 + .78), .1, .1, tm2, J + .004); kiris((w - .44, h1 + .78), (w + .44, h1 + .27), .1, .1, tm2, J + .014)
            if w == kat[1] or n == 1: leafpot(w, J - .2, h1 + .87, .8, rnd, pot, gs, fl)
        for a, b in zip(P, P[1:]):
            if .16 < b - a < .75 and not any(a < w < b for w in kat): X = (a + b) / 2; rbox((b - a - .14, .03, .98), (X, J - .035, h1 + 1.5), kk, .008); [rbox((b - a - .16, .02, .05), (X, J - .058, h1 + 1.5 + s * .32), ir, .004) for s in (-1, 1)]
        # saçak ve dik kiremit çatı
        rbox((W + .1, .7, .1), (xm, J - .05, h2 + .03), tm, .015)
        for r in range(11):
            y0, z0 = J - .48 + r * .2, h2 + .1 + r * .235; x = x0 - .02
            while x < x1: w = .17; rbox((w - .008, .022, .32), (x + w / 2, y0 + rnd.uniform(-.006, .006), z0 + .12), rnd.choice(T), .012, (-.7, 0, 0), seg=1); x += w
        rbox((W, .05, 3.3), (xm, J + .62, h2 + 1.35), T[1], 0, (-.7, 0, 0))
    # ocak bacası, demir fener kolları, tabela askısı
    for X, y in ((-4.9, 1.1), (1.5, 1.2)): rbox((.7, .6, 2.2), (X, y, 7.6), st2, .03); rbox((.86, .74, .12), (X, y, 8.7), st, .03)
    for X in (-2.02, 2.34):
        tube([(X, .0, 2.02), (X, -.2, 2.14), (X, -.4, 2.1)], .013, ir, 8); ring(.02, .005, ir, (X, -.4, 2.07), (PI / 2, 0, 0), 14, 6)
        lathe([(0, 2.05), (.05, 2.02), (.1, 1.95), (.105, 1.93), (0, 1.93)], ir, (X, -.4, 0), seg=6, crease=20); lathe([(.078, 1.93), (.088, 1.7), (0, 1.7)], mat("#ffe6a8", .9, 0, 0, .7), (X, -.4, 0), seg=6, crease=20); lathe([(0, 1.7), (.1, 1.7), (.1, 1.67), (.04, 1.64), (0, 1.64)], ir, (X, -.4, 0), seg=6, crease=20)
        [tube([(X + .082 * math.cos(a), -.4 + .082 * math.sin(a), 1.94), (X + .094 * math.cos(a), -.4 + .094 * math.sin(a), 1.69)], .006, ir, 5, smooth=False) for a in [PI / 3 * k for k in range(6)]]
def toplu(polys, m, loc=(0, 0, 0)):
    """Çok sayıda küçük parçayı tek ağda kurar (hız için)."""
    me = bpy.data.meshes.new("m"); vs, fs = [], []
    for v, f in polys: n = len(vs); vs += v; fs += [tuple(i + n for i in q) for q in f]
    me.from_pydata(vs, [], fs); return ob(me, m, loc, crease=50)
def arnavut_kaldirimi():
    """Arnavut kaldırımı 12.6 x 11 m (motor z -5 .. 6), üst yüzey 0; aralarında çamur, ot ve saman."""
    C = [mat(c) for c in ("#8a8078", "#7a726a", "#978b7e", "#6e675f")]; mud, g, s2 = mat("#4a3a2c"), mat("#5f9a2e"), mat("#d8b45a"); rnd = random.Random(77); rbox((13, 11.4, .06), (0, -.5, -.052), mud, 0); B = {}
    q = .168; r = 0; y = -6.
    while y < 5.:
        x = -6.3 + (q * .55 if r % 2 else 0)
        while x < 6.3:
            w, d = q * rnd.uniform(.84, .98), q * rnd.uniform(.84, .97); cx, cy = x + rnd.uniform(-.008, .008), y + .05 * math.sin(x * .8 + 1) + rnd.uniform(-.006, .006); top = rnd.uniform(-.012, .0); th = rnd.uniform(-.15, .15); n = 9; V_, F = [], []; tx, ty = rnd.uniform(-.05, .05), rnd.uniform(-.05, .05)
            for k, h in ((1., -.04), (.98, -.012), (.74, .001)):
                for i in range(n): a = 2 * PI * i / n; c, s = math.cos(a), math.sin(a); e = (abs(c) ** 4 + abs(s) ** 4) ** -.25; px, py = c * e * w / 2 * k, s * e * d / 2 * k; V_.append((cx + px * math.cos(th) - py * math.sin(th), cy + px * math.sin(th) + py * math.cos(th), top + h + tx * px + ty * py))
            V_.append((cx, cy, top + .004))
            for k in range(2): F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
            F += [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)]; B.setdefault((rnd.randrange(4), rnd.randrange(9)), []).append((V_, F)); x += q
        y += q * .97; r += 1
    for (c, _), P in B.items(): toplu(P, C[c])
    for i in range(150):
        x, y = rnd.uniform(-6, 6), rnd.uniform(-5.6, 4.6)
        for k in range(rnd.randint(3, 6)): a = rnd.uniform(0, 6.3); L = rnd.uniform(.03, .07); tube([(x, y, -.01), (x + math.cos(a) * .012, y + math.sin(a) * .012, L * .6), (x + math.cos(a) * .035, y + math.sin(a) * .035, L)], .0028, g, 4, res=2)
    for i in range(170): x, y, a, L = rnd.uniform(-6, 6), rnd.uniform(-5.6, 4.6), rnd.uniform(0, 6.3), rnd.uniform(.05, .14); tube([(x, y, .007), (x + math.cos(a) * L, y + math.sin(a) * L, .009)], .0017, s2, 4, smooth=False)
def tahta_sahne():
    """Meydan sahnesi 3.9 x 2.0 m, üstü 0.55; arkada direkler ve flamalar (ip 3.05 m). Basamak sağda. Köken dip ortası."""
    w = [mat("#b8864f"), mat("#a8743f"), mat("#c4955c")]; b, ir, rp = mat("#7a5232"), mat("#3a3a40", .5, 0, .15), mat("#cdb488"); F = [mat(c, .92, 0, 0, 0, 1) for c in ("#e0a92e", "#3a6ea5", "#f0e6cc")]; rnd = random.Random(8)
    for i in range(25): x = -1.872 + i * .156; L = 2.02 + rnd.uniform(-.03, .03); rbox((.15, L, .04), (x, rnd.uniform(-.01, .01), .53), rnd.choice(w), .006, seg=2); [bolt((x + s * .045, y, .55), ir, .007, 'z') for y in (-.9, 0, .9) for s in (-1, 1)]
    for y in (-.93, 0, .93): rbox((3.86, .1, .13), (0, y, .445), b, .012)
    for x in (-1.85, -.62, .62, 1.85):
        for y in (-.93, .93): rbox((.12, .12, .44), (x, y, .2), b, .014)
    for a, c in ((-1.8, -.67), (.67, 1.8)): kiris((a, .06), (c, .4), .08, .04, w[1], -1.0); kiris((a, .4), (c, .06), .08, .04, w[0], -1.03); [bolt(((a + c) / 2, -1.055, .23), ir, .016)]
    kiris((-.58, .1), (.58, .1), .09, .04, w[2], -1.0)
    for k in range(2): rbox((.42, .7, .045), (2.18 + k * .3, .1, .36 - k * .18), w[k], .01); [rbox((.05, .05, .34 - k * .18), (2.18 + k * .3, .1 + s * .3, (.34 - k * .18) / 2), b, .008) for s in (-1, 1)]
    for x in (-1.9, 1.9): lathe([(.05, 0), (.047, 1.5), (.04, 3.1), (0, 3.1)], b, (x, 1.0, 0), seg=18); ball(.06, (x, 1.0, 3.15), F[0], sub=2); [ring(.05, .012, rp, (x, 1.0, 3.0 - k * .024), seg=18, rs=8) for k in range(4)]
    P = [(-1.9 + 3.8 * t, 1.0, 3.0 - .34 * math.sin(PI * t)) for t in [i / 24 for i in range(25)]]; tube(P, .009, rp, 6)
    for i in range(1, 24, 2):
        x, y, z = P[i]; bm = bmesh.new(); n = 6; R = [[bm.verts.new((x + (u - .5) * .23 * (1 - v), y - .012 + .03 * math.sin(v * 3 + i) * v, z - v * .32)) for u in [j / n for j in range(n + 1)]] for v in [j / 7 for j in range(7)]]; [bm.faces.new((A[j], A[j + 1], Q[j + 1], Q[j])) for A, Q in zip(R, R[1:]) for j in range(n)]; ob(fix(bm), F[(i // 2) % 3], crease=180)
def trampet():
    """Ahşap kasnaklı davul, çap 36, boy 28 cm; ekseni z, köken ortası. İp ve deri gergiler."""
    w, h, sk, rp, lt = mat("#a8622e"), mat("#8f2f26"), mat("#f2e6c8"), mat("#e6d6a8"), mat("#5a3a24"); lathe([(.165, -.13), (.172, -.06), (.172, .06), (.165, .13)], w, seg=56)
    for s in (-1, 1): lathe([(.172, s * .1), (.188, s * .1), (.19, s * .115), (.19, s * .145), (.184, s * .152), (.172, s * .15)], h, seg=56); lathe([(0, s * .139), (.16, s * .139), (.173, s * .146), (.173, s * .13), (0, s * .13)], sk, seg=56)
    n = 14; P = []
    for i in range(n * 2): a = PI * i / n; P.append((.191 * math.cos(a), .191 * math.sin(a), .118 if i % 2 else -.118))
    for a, b in zip(P, P[1:] + P[:1]): tube([a, b], .0045, rp, 6, smooth=False)
    for i in range(n): a = 2 * PI * (i + .5) / n; rbox((.02, .034, .05), (.19 * math.cos(a), .19 * math.sin(a), -.03), lt, .006, (0, 0, a))
def tokmak():
    """Davul tokmağı 30 cm; köken tutma yeri, baş +x ucunda."""
    w, l = mat("#c98a4a"), mat("#ead9b4"); lathe([(0, -.06), (.009, -.058), (.0105, -.03), (.0085, .05), (.0065, .2), (.008, .215), (0, .22)], w, rot=(0, PI / 2, 0), seg=18); ball(.0185, (.225, 0, 0), l, (1.25, 1, 1), 3); ring(.0105, .0025, mat("#8f2f26"), (-.02, 0, 0), (0, PI / 2, 0), 16, 6)
def zurna():
    """Ahşap zurna 46 cm; ekseni z, ağızlık yukarıda (z = 0.23), kalak aşağıda. Köken ortası."""
    w, br, rd, dk = mat("#8a4a24"), mat("#e8b93a", .35, 0, .3), mat("#e6d29a"), mat("#1f1512"); lathe([(.0, -.225), (.05, -.23), (.056, -.226), (.05, -.2), (.03, -.15), (.02, -.09), (.0155, 0), (.013, .12), (.016, .135), (.011, .15), (0, .15)], w, seg=36); lathe([(.0, -.222), (.048, -.226), (.02, -.12), (0, -.12)], dk, seg=28)
    for z, r in ((-.16, .034), (-.07, .0195), (.1, .0155)): ring(r, .0035, br, (0, 0, z), seg=30, rs=8)
    lathe([(0, .15), (.016, .151), (.016, .156), (.005, .16), (.004, .2), (0, .2)], br, seg=20); rbox((.011, .004, .04), (0, 0, .215), rd, .0015)
    for k in range(6): ball(.0055, (0, -.0155 - .0004 * k, .07 - k * .03), dk, (1, .35, 1), 2)
def kepce():
    """Çorba kepçesi, sapı ahşap; köken sapın ortası, kase aşağıda (-z), ağzı yukarı."""
    w, m = mat("#9a6738"), mat("#c9ced2", .35, 0, .3); tube([(0, 0, .2), (.004, 0, .05), (0, 0, -.1), (-.006, 0, -.2)], .0115, w, 12); ball(.016, (0, 0, .205), w, sub=2); tube([(-.005, 0, -.17), (-.008, 0, -.24), (-.004, 0, -.29), (.02, 0, -.3)], .007, m, 8)
    lathe([(0, -.062), (.03, -.056), (.054, -.03), (.06, 0), (.064, .002), (.056, .0), (.05, -.026), (.028, -.05), (0, -.056)], m, (.072, 0, -.285), seg=36); lathe([(0, -.014), (.054, -.012), (.054, -.016), (0, -.018)], mat("#d8862f"), (.072, 0, -.285), seg=30)
def cekic():
    """Marangoz tokmağı, köken sapın tutma yeri, baş yukarıda."""
    w, w2 = mat("#c98a4a"), mat("#8f5a30"); lathe([(0, -.08), (.016, -.078), (.018, -.04), (.0135, .06), (.014, .2), (0, .2)], w, seg=20); rbox((.2, .095, .11), (0, 0, .22), w2, .014); [rbox((.006, .099, .114), (s * .078, 0, .22), mat("#3a3a40", .5, 0, .15), .002) for s in (-1, 1)]
def ekmek():
    """Yuvarlak köy ekmeği, üstü çizikli ve unlu; köken ortası."""
    c, f, d = mat("#b9793a"), mat("#f2e2c0"), mat("#e6c48c"); ball(.13, (0, 0, 0), c, (1.15, .95, .6), 5, .035, 2.6)
    for k in range(3): x = -.06 + k * .06; tube([(x - .03, -.075, .0535), (x - .015, -.04, .068), (x, 0, .0725), (x + .015, .04, .068), (x + .03, .075, .0535)], .0075, d, 8)
    rnd = random.Random(5); [ball(.0025, (rnd.uniform(-.05, .05), rnd.uniform(-.04, .04), .072), f, (1.6, 1.4, .4), 1) for _ in range(20)]
def fici():
    """Meşe fıçı 0.62 x 0.86 m, dibi köken."""
    C = [mat("#8a5a34"), mat("#7c4f2c"), mat("#966640")]; ir = mat("#3a3a40", .5, 0, .15); n = 20
    for i in range(n):
        a0, a1 = 2 * PI * i / n + .008, 2 * PI * (i + 1) / n - .008; R = []
        for k in range(9): z = .86 * k / 8; r = .24 + .07 * math.sin(PI * k / 8); R.append([(q * math.cos(a), q * math.sin(a), z) for q, a in ((r, a0), (r + .004, (a0 + a1) / 2), (r, a1), (r - .024, a1), (r - .024, a0))])
        loft(R, C[i % 3 if i % 5 else 0], crease=30)
    for z in (.06, .22, .64, .8): r = .243 + .07 * math.sin(PI * z / .86); lathe([(r, z - .022), (r + .006, z - .02), (r + .006, z + .02), (r, z + .022)], ir, seg=48)
    [rbox((.1, 2 * math.sqrt(max(.002, .222 ** 2 - (abs(x) + .05) ** 2)) + .03, .02), (x, 0, .835), C[k % 3], .004) for k, x in enumerate((-.2, -.1, 0, .1, .2))]; lathe([(0, 0), (.022, 0), (.018, .03), (0, .03)], C[2], (.02, .05, .845), seg=14)
def mese_masa():
    """Meclis masası 1.9 x 0.72 m, üstü 0.80; üstünde kitaplar, tomarlar, hokka ve şamdan. Köken zemin ortası."""
    w, w2, lt, pg, br, wx, rd, bl, dk = mat("#7a4a2a"), mat("#5f3820"), mat("#8f2f26"), mat("#efe0b8"), mat("#e8b93a", .35, 0, .3), mat("#f0e4c4"), mat("#a83a2a"), mat("#2f4a6a"), mat("#1f1a1c"); rnd = random.Random(2)
    for i in range(5): rbox((1.92 + rnd.uniform(-.012, .012), .142, .055), (0, -.29 + i * .145, .775), w if i % 2 else w2, .01, seg=2)
    rbox((1.7, .05, .13), (0, -.27, .69), w2, .012); rbox((1.7, .05, .13), (0, .27, .69), w2, .012); rbox((1.6, .09, .07), (0, 0, .16), w, .014)
    for s in (-1, 1):
        rbox((.1, .62, .08), (s * .78, 0, .04), w2, .02); [lathe([(0, .08), (.055, .08), (.06, .12), (.04, .16), (.05, .22), (.068, .36), (.05, .5), (.034, .55), (.056, .6), (.058, .64), (0, .64)], w, (s * .78, y, 0), seg=28) for y in (-.2, .2)]
    for k, (c, W, r) in enumerate(((lt, .34, .05), (bl, .3, -.12), (rd, .27, .2))): z = .803 + k * .062; rbox((W, .24, .052), (-.66, .04, z + .028), pg, .004, (0, 0, r)); [rbox((W + .016, .256, .007), (-.66, .04, z + .028 + e * .029), c, .003, (0, 0, r)) for e in (-1, 1)]; rbox((.01, .256, .06), (-.66 - (W / 2 + .008) * math.cos(r), .04 - (W / 2 + .008) * math.sin(r), z + .028), c, .004, (0, 0, r))
    rbox((.34, .25, .003), (.06, -.1, .806), pg, .001, (0, 0, .12)); [tube([(-.07, -.01 - k * .028, .809), (.0 + .1 * rnd.random(), -.006 - k * .028, .809), (.17, .018 - k * .028, .809)], .0014, dk, 4) for k in range(6)]
    for x, y, r, L in ((.4, .12, .5, .3), (.47, .17, .2, .26)): lathe([(.0, -L / 2), (.022, -L / 2), (.022, L / 2), (.0, L / 2)], pg, (x, y, .826), (PI / 2, 0, r), 22); ring(.0235, .003, rd, (x, y, .826), (PI / 2, 0, r), 20, 6)
    lathe([(0, 0), (.036, 0), (.04, .02), (.028, .045), (.017, .05), (.02, .056), (0, .05)], dk, (.3, -.16, .803), seg=24); tube([(.3, -.16, .84), (.325, -.15, .95), (.37, -.13, 1.07)], .0022, wx, 5)
    for s in (-1, 1): prism([(0, 0), (.022 * s, .05), (.026 * s, .12), (.006 * s, .19), (0, .18)], .0015, wx, (.335, -.145, .89), (0, .26, 0))
    lathe([(0, 0), (.062, 0), (.066, .01), (.03, .024), (.014, .04), (.018, .09), (.012, .13), (.02, .17), (.034, .18), (.034, .19), (0, .19)], br, (.74, .03, .803), seg=32); lathe([(0, .19), (.0155, .19), (.0155, .33), (.011, .336), (0, .334)], wx, (.74, .03, .803), seg=20); ball(.0115, (.74, .03, 1.165), mat("#fff1b8", .9, 0, 0, 1.2), (.8, .8, 1.9), 2)
    lathe([(0, 0), (.042, 0), (.046, .01), (.04, .05), (.043, .1), (.047, .11), (.04, .108), (.036, .02), (0, .016)], mat("#c9ced2", .35, 0, .3), (-.36, -.17, .803), seg=30)
def meclis_duvari():
    """Meclis odası arka duvarı 9.6 x 5 m, yüz z = 0: meşe lambri, kemerli kurşunlu pencere (x = -1.05), kitaplık (x = 1.55), tavan kirişleri."""
    pl, w, w2, st, gl, le, ir, wx = mat("#dccba0"), mat("#7a4a2a"), mat("#5f3820"), mat("#b8ab96"), mat("#a8d8f0", .9, 0, 0, .7), mat("#3a3f46"), mat("#2f3338", .5, 0, .15), mat("#f0e4c4"); B = [mat(c) for c in ("#8f2f26", "#2f4a6a", "#4a6a3a", "#b8863a", "#5a3a5a")]; rnd = random.Random(31)
    rbox((9.6, .2, 5.0), (0, .1, 2.5), pl, 0); rbox((9.6, .03, 1.5), (0, -.015, .75), w2, 0)
    for i in range(16): x = -4.5 + i * .6; rbox((.1, .05, 1.42), (x - .3, -.045, .78), w, .01); [(rbox((.46, .03, h), (x, -.035, z), w, .016), rbox((.34, .03, h - .12), (x, -.05, z), w2, .018)) for z, h in ((.47, .62), (1.13, .5))]
    for z, h, d in ((.07, .14, .075), (.82, .09, .06), (1.5, .1, .09)): rbox((9.6, d, h), (0, -d / 2, z), w, .012)
    X, W, z0, z1 = -1.05, 1.2, 1.75, 3.0; n = 14     # pencere
    bm = bmesh.new(); P = [(X - W / 2, z0), (X + W / 2, z0)] + [(X + W / 2 * math.cos(PI * k / n), z1 + W / 2 * math.sin(PI * k / n)) for k in range(n + 1)]; bm.faces.new([bm.verts.new((a, -.012, b)) for a, b in P]); ob(fix(bm), gl, crease=10)
    for s in (-1, 1): [rbox((.2, .16, .3), (X + s * (W / 2 + .09), -.06, z0 + .15 + k * .31), st, .022, seg=2) for k in range(4)]
    for k in range(9): a = PI * (k + .5) / 9; rbox((.24, .16, .2), (X + (W / 2 + .09) * math.cos(a), -.06, z1 + (W / 2 + .09) * math.sin(a)), st, .022, (0, PI / 2 - a, 0), seg=2)
    rbox((W + .5, .3, .1), (X, -.11, z0 - .05), st, .02); rbox((.07, .06, z1 + W / 2 - z0), (X, -.04, (z0 + z1 + W / 2) / 2), st, .01); rbox((W, .06, .06), (X, -.04, z1 - .03), st, .01)
    for k in range(-16, 17):
        for e in (-1, 1):
            Q = [(X + k * .15 + e * (z - 2.6), z) for z in [z0 + i * .02 for i in range(95)]]; Q = [q for q in Q if abs(q[0] - X) < W / 2 and (q[1] < z1 or math.hypot(q[0] - X, q[1] - z1) < W / 2)]
            if len(Q) > 3: tube([(Q[0][0], -.024, Q[0][1]), (Q[-1][0], -.024, Q[-1][1])], .0065, le, 4, smooth=False)
    KX = 1.62      # kitaplık
    for s in (-1, 1): rbox((.07, .34, 1.5), (KX + s * .72, -.17, 2.32), w, .012)
    for k in range(4): rbox((1.42, .34, .05), (KX, -.17, 1.6 + k * .46), w, .01)
    rbox((1.6, .4, .1), (KX, -.19, 3.1), w2, .025)
    for k in range(3):
        x = KX - .66
        while x < KX + .6:
            t, h = rnd.uniform(.045, .085), rnd.uniform(.26, .37)
            if rnd.random() < .12: [lathe([(0, -.13), (.022, -.13), (.022, .13), (0, .13)], wx, (x + .05 + q * .05, -.19, 1.65 + k * .46 + .024 + (q == 1) * .0), (PI / 2, 0, 0), 16) for q in range(2)]; x += .16; continue
            c = rnd.choice(B); rbox((t, .22, h), (x + t / 2, -.2, 1.627 + k * .46 + h / 2), c, .01, (0, rnd.choice((0, 0, 0, .07)), 0), seg=2); [rbox((t + .004, .01, .012), (x + t / 2, -.311, 1.627 + k * .46 + h * q), B[3], .003) for q in (.22, .78)]; x += t + .006
    for i in range(7): rbox((.2, 3.2, .26), (-3.9 + i * 1.3, -1.6, 4.0), w2, .03)
    rbox((9.6, .3, .3), (0, -.14, 3.75), w, .03); rbox((9.6, 3.4, .06), (0, -1.7, 4.18), w, 0)
    for x in (.35,):       # duvar şamdanı
        rbox((.1, .03, .22), (x, -.02, 2.2), ir, .01); tube([(x, -.03, 2.16), (x, -.12, 2.1), (x, -.18, 2.17)], .011, ir, 8); lathe([(0, 2.17), (.045, 2.175), (.05, 2.19), (0, 2.185)], ir, (x, -.18, 0), seg=20); lathe([(0, 2.19), (.016, 2.19), (.016, 2.34), (0, 2.344)], wx, (x, -.18, 0), seg=16); ball(.012, (x, -.18, 2.37), mat("#fff1b8", .9, 0, 0, 1.2), (.8, .8, 1.9), 2)
def tahta_araba():
    """Saman yüklü tahta at arabası, tekersiz; taban 0.66, ön yanı 1.06, arka yanı 0.9. Köken zemin, orta; oklar -x yönünde 1.7 m. Teker: (+-0, 0.5, 0.66) için araba_tekeri."""
    w, w2, w3, ir, sm = mat("#9a6a3e"), mat("#7a5232"), mat("#ab7a4a"), mat("#3a3a40", .5, 0, .15), mat("#e0bd62"); rnd = random.Random(12)
    for i in range(7): rbox((2.3, .148, .04), (0, -.46 + i * .153, .66), rnd.choice((w, w3)), .008, seg=2)
    for y in (-.4, .4): rbox((2.34, .1, .12), (0, y, .58), w2, .014); rbox((1.75, .075, .085), (-1.95, y, .56), w2, .02, (0, -.03, 0))
    rbox((.12, 1.3, .12), (.05, 0, .5), w2, .02); lathe([(0, -.74), (.035, -.74), (.035, .74), (0, .74)], ir, (.05, 0, .5), (PI / 2, 0, 0), 18)
    for s, H in ((-1, 1.06), (1, .9)):
        for z in ([.76, .9, 1.02] if s < 0 else [.76, .87]): rbox((2.3, .032, .1), (0, s * .55, z), rnd.choice((w, w3)), .008, seg=2)
        for x in (-1.08, -.55, 0, .55, 1.08): rbox((.06, .05, H - .5), (x, s * .585, (H + .5) / 2 + .02), w2, .01); [bolt((x, s * .612 if s < 0 else .0, z), ir, .011) for z in (.76, .9) if s < 0]
    for s in (-1, 1): [rbox((.032, 1.08, .1), (s * 1.14, 0, z), w, .008, seg=2) for z in (.76, .88)]
    for i in range(260): x, y, a, L = rnd.uniform(-1.05, 1.05), rnd.uniform(-.48, .48), rnd.uniform(0, 6.3), rnd.uniform(.1, .26); z = .7 + rnd.uniform(0, .1); tube([(x, y, z), (x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, z + .03), (x + math.cos(a) * L, y + math.sin(a) * L * .8, z + rnd.uniform(-.03, .05))], .0036, sm, 4, res=2)
    for i in range(16): x = rnd.uniform(-1, 1); tube([(x, -.52, 1.04), (x + .02, -.6, 1.07), (x + rnd.uniform(-.05, .05), -.63, .98 - rnd.random() * .08)], .0034, sm, 4, res=3)
def araba_tekeri():
    """Ahşap teker, yarıçap 0.5, demir çember; köken göbek, ekseni y (motor z)."""
    w, w2, ir = mat("#8a5a34"), mat("#6e4628"), mat("#3a3a40", .5, 0, .15); n = 6
    for k in range(n):
        a0, a1 = 2 * PI * k / n + .012, 2 * PI * (k + 1) / n - .012; loft([[(r * math.cos(a), y, r * math.sin(a)) for r, y in ((.405, -.034), (.478, -.036), (.478, .036), (.405, .034))] for a in [a0 + (a1 - a0) * j / 8 for j in range(9)]], w, crease=35)
    lathe([(.478, -.034), (.5, -.034), (.5, .034), (.478, .034)], ir, rot=(PI / 2, 0, 0), seg=64, close=True); lathe([(0, -.12), (.05, -.12), (.062, -.1), (.07, -.05), (.082, 0), (.07, .05), (.062, .1), (.05, .12), (0, .12)], w2, rot=(PI / 2, 0, 0), seg=30)
    for y in (-.085, .085): ring(.066, .008, ir, (0, y, 0), (PI / 2, 0, 0), 26, 8)
    for k in range(12): a = 2 * PI * (k + .5) / n / 2; loft([[(r * math.cos(a) - q * math.sin(a), y, r * math.sin(a) + q * math.cos(a)) for q, y in ((-b, -c), (b, -c), (b, c), (-b, c))] for r, b, c in ((.06, .022, .02), (.16, .018, .016), (.3, .015, .014), (.42, .021, .018))], w, crease=40)
    lathe([(0, 0), (.03, 0), (.026, .03), (0, .034)], ir, (0, -.12, 0), (PI / 2, 0, 0), 16)
def dag_yolu():
    """Dağ yolu: toprak yol (motor z -1.2 .. 1.4), çayır, çit ve arkada ormanlı tepeler. Köken yolun ortası, yüzey ~0."""
    gr, ro, hl, hl2, hl3, w, w2, st = mat("#6f8f3f"), mat("#a98559"), mat("#4f6f3a"), mat("#5f7f5a"), mat("#7f97a0"), mat("#8a6a48"), mat("#73563a"), mat("#a89a88"); rnd = random.Random(40)
    def alan(x0, x1, y0, y1, nx, ny, f, m):
        bm = bmesh.new(); R = [[bm.verts.new((x, y, f(x, y))) for x in [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]] for y in [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]]; [bm.faces.new((A[i], A[i + 1], B[i + 1], B[i])) for A, B in zip(R, R[1:]) for i in range(nx)]; return ob(fix(bm), m, crease=180)
    nz = lambda x, y, k, s=0: noise.noise(V((x * k, y * k, s)))
    yol = lambda x, y: -.012 - .035 * math.exp(-((y + .62) / .11) ** 2) - .035 * math.exp(-((y - .55) / .11) ** 2) + .016 * nz(x, y, 1.7) + .009 * nz(x, y, 6)
    alan(-9, 9, -4.5, 1.35, 220, 90, yol, ro)
    alan(-16, 16, 1.18, 16, 150, 80, lambda x, y: .05 * min(1, (y - 1.18) * 4) + .06 * nz(x, y, .7, 3) * min(1, y - 1.1) + max(0, y - 3.2) ** 1.25 * .11, gr)
    for m, y0, y1, H, k, s in ((hl, 13, 24, 6.2, .13, 1), (hl2, 24, 44, 13.5, .075, 5), (hl3, 44, 85, 27, .04, 9)):
        alan(-60, 60, y0, y1, 150, 40, lambda x, y: -1 + H * (.25 + .75 * math.sin(PI * min(1, (y - y0) / (y1 - y0) * .8))) * (.72 + .5 * nz(x, y * .4, k, s)) + .35 * abs(nz(x, y, .9, s)) + .25 * abs(nz(x, y, 2.3, s)), m)
    for i in range(9):    # çit
        x = -7.2 + i * 1.8; H = 1.02 + rnd.uniform(-.06, .06); lathe([(0, -.1), (.055, -.1), (.05, H * .5), (.045, H), (.02, H + .05), (0, H + .05)], w2, (x, 1.75, 0), (rnd.uniform(-.05, .05), rnd.uniform(-.06, .06), 0), 14, lambda a, r, z: r * (1 + .1 * math.sin(3 * a + z * 4)))
        if i < 8:
            for z in (.45, .84): a, b = z + rnd.uniform(-.05, .05), z + rnd.uniform(-.05, .05); tube([(x - .12, 1.69, a), (x + .9, 1.68, (a + b) / 2 - .02), (x + 1.92, 1.69, b)], .034, w, 10)
    for i in range(70): x, y = rnd.uniform(-7, 7), rnd.choice((rnd.uniform(1.0, 1.5), rnd.uniform(-1.4, 1.2))); r = rnd.uniform(.015, .05) if y < 1 else rnd.uniform(.04, .13); ball(r, (x, y, r * .25), st, (1.3, 1, .7), 2, .3, 2, (0, 0, rnd.uniform(0, 6)), i)

# ------------------------------------------------------------------ 1919, Boston (film: pekmez-seli)
def kutular(L, m, b=.006):
    """Çok sayıda kutuyu (orta, ölçü) pahlı kenarla tek ağda kurar: tuğla, taş, kalas."""
    P = []
    for (x, y, z), (w, d, h) in L:
        a, c, e = w / 2, d / 2, h / 2; q = min(b, a * .4, e * .4); V_ = [(x + s * (a - q * (k < 1)), y + (-c if k else -c - q * 0) * 1, 0) for s in (-1, 1) for k in (0,)]
        V_ = [(x - a + q, y - c, z - e + q), (x + a - q, y - c, z - e + q), (x + a - q, y - c, z + e - q), (x - a + q, y - c, z + e - q), (x - a, y - c + q, z - e), (x + a, y - c + q, z - e), (x + a, y - c + q, z + e), (x - a, y - c + q, z + e), (x - a, y + c, z - e), (x + a, y + c, z - e), (x + a, y + c, z + e), (x - a, y + c, z + e)]
        P.append((V_, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 8, 9, 5), (5, 9, 10, 6), (6, 10, 11, 7), (7, 11, 8, 4)]))
    return toplu(P, m)
def surme_pencere(x, z, W, H, y, fr, gl, st, per=None):
    """Sürme pencere: taş lento ve denizlik, iki kanat, perde."""
    rbox((W, .012, H), (x, y + .09, z), gl, 0); rbox((W + .3, .16, .2), (x, y - .01, z + H / 2 + .1), st, .018); rbox((W + .3, .22, .09), (x, y - .04, z - H / 2 - .045), st, .018); per and rbox((W * .96, .01, H * .42), (x, y + .11, z + H * .28), per, 0)
    for s in (-1, 1): rbox((.07, .1, H), (x + s * (W / 2 - .035), y + .05, z), fr, .01)
    for zz, yy in ((H / 2 - .035, .03), (.0, .04), (-H / 2 + .04, .06)): rbox((W, .07, .07), (x, y + yy, z + zz), fr, .01)
    rbox((.035, .05, H / 2), (x, y + .035, z + H / 4), fr, .006); rbox((.035, .05, H / 2), (x, y + .06, z - H / 4), fr, .006)
def tugla_evler():
    """Üç katlı tuğla evler, 13.4 x 9.2 m: taş basamaklı kapılar, sürme pencereler, demir yangın merdiveni, sol altta dükkân. Ön yüz y = 0; kapılar x = -.1, 4.5; tabela tahtası (-4.45, 3.0) 3.0 x 0.5, yüzü y = -0.17."""
    C = [[mat("#9a4f38"), mat("#a85a40"), mat("#8a432f")], [mat("#8f6a4c"), mat("#9c7656"), mat("#7f5c40")], [mat("#7f3d30"), mat("#8c483a"), mat("#70342a")]]; mo, st, gl, fr, fr2, ir, per, dr, dr2, br = mat("#9a8e80"), mat("#bdb09a"), mat("#3f74b0", .6), mat("#e8e0cc"), mat("#2f5a4a"), mat("#2f3338", .5, 0, .15), mat("#efe4c8"), mat("#3f5f4a"), mat("#6b2f26"), mat("#e8b93a", .35, 0, .3); rnd = random.Random(1919)
    for n, (x0, x1) in enumerate(((-6.7, -2.2), (-2.2, 2.2), (2.2, 6.7))):
        xm = (x0 + x1) / 2; H = 9.0 + .25 * (n == 1); kap = [None, -.1, 4.5][n]; wx = [xm - 1.35, xm, xm + 1.35]; B = [[], [], []]; bos = []
        for f in range(3):
            for w in wx:
                if f == 0 and (n == 0 or (kap is not None and abs(w - kap) < .8)): continue
                bos.append((w - .5, w + .5, 1.15 + f * 2.95, 2.75 + f * 2.95)); surme_pencere(w, 1.95 + f * 2.95, .96, 1.56, 0, fr if n != 1 else fr2, gl, st, per if (w * 7 + f) % 2 < 1.3 else None)
        if kap is not None: bos.append((kap - .62, kap + .62, 0, 2.95))
        if n == 0: bos.append((x0 + .2, x1 - .2, 0, 3.42))
        rbox((x1 - x0, .2, H), (xm, .22, H / 2), mo, 0)
        for r in range(int(H / .08)):
            z = .045 + r * .08; x = x0 + .005 - (.11 if r % 2 else 0)
            while x < x1:
                a, b = max(x, x0 + .004), min(x + .212, x1 - .004); x += .22
                if b - a > .04 and not any(a < q1 and b > q0 and z + .035 > z0 and z - .035 < z1 for q0, q1, z0, z1 in bos):
                    B[rnd.choice((0, 0, 1, 1, 2))].append((((a + b) / 2, .07 - rnd.uniform(0, .006), z), (b - a - .008, .12, .07)))
                elif b - a > .04:
                    for q0, q1, z0, z1 in bos:      # pencere kenarında kırpılan tuğla
                        if z + .035 > z0 and z - .035 < z1 and a < q1 and b > q0:
                            for c, d in ((a, min(b, q0)), (max(a, q1), b)):
                                if d - c > .03: B[1].append((((c + d) / 2, .07, z), (d - c - .006, .12, .07)))
        [kutular(q, m) for q, m in zip(B, C[n]) if q]
        sweep([(.02, H - .5), (-.1, H - .46), (-.12, H - .3), (-.3, H - .2), (-.36, H - .04), (-.36, H + .04), (.05, H + .06), (.05, H - .5)], x0 + .01, x1 - .01, st if n != 1 else fr2); [rbox((.11, .2, .26), (x0 + .22 + i * .4, -.14, H - .34), st if n != 1 else fr2, .02) for i in range(int((x1 - x0) / .4))]
        for z in (3.45, 6.4): rbox((x1 - x0 - .01, .1, .12), (xm, -.01, z - .32), st, .015)
        if kap is not None:
            d = dr if n == 1 else dr2; rbox((1.2, .06, 2.9), (kap, .2, 1.45), ir, 0); [rbox((.14, .2, 2.72), (kap + s * .56, .0, 1.56), st, .02) for s in (-1, 1)]; rbox((1.5, .3, .22), (kap, -.05, 3.0), st, .03); rbox((.98, .06, 1.98), (kap, .1, 1.42), d, .01); rbox((.94, .012, .34), (kap, .09, 2.66), gl, 0); rbox((1.0, .08, .07), (kap, .07, 2.45), d, .01)
            [(rbox((.34, .03, h), (kap + s * .22, .062, zz), d, .014), rbox((.24, .03, h - .1), (kap + s * .22, .05, zz), d, .014)) for s in (-1, 1) for zz, h in ((.86, .58), (1.72, .92))]; ball(.032, (kap + .38, .02, 1.36), br, sub=3); rbox((.2, .012, .05), (kap, .064, 1.3), br, .004)
            for k in range(3): rbox((1.5 + k * .0, .32, .145), (kap, -.18 - (2 - k) * .28, .072 + k * .145), st, .02)
            for s in (-1, 1): tube([(kap + s * .72, -.86, .02), (kap + s * .72, -.86, .92), (kap + s * .72, -.1, 1.36)], .018, ir, 8, smooth=False); [tube([(kap + s * .72, -.86 + t * .76, .1 + t * .4), (kap + s * .72, -.86 + t * .76, .92 + t * .44)], .01, ir, 6, smooth=False) for t in (.33, .66)]
    # dükkân: vitrin, kapı, tahta tabela
    X0, X1 = -6.5, -2.4; rbox((X1 - X0, .05, .62), ((X0 + X1) / 2, .02, .31), fr2, .012); rbox((X1 - X0, .02, 2.1), ((X0 + X1) / 2, .1, 1.75), gl, 0); [rbox((.1, .14, 3.2), (x, .0, 1.6), fr2, .015) for x in (X0, -4.9, -3.55, X1)]; [rbox((X1 - X0, .1, .09), ((X0 + X1) / 2, .01, z), fr2, .014) for z in (.66, 2.2, 2.76)]
    rbox((1.15, .05, 2.1), (-2.98, .06, 1.1), fr2, .012); rbox((.8, .03, 1.2), (-2.98, .02, 1.45), gl, 0); ball(.03, (-3.4, .0, 1.05), br, sub=3); rbox((X1 - X0 + .3, .18, .62), ((X0 + X1) / 2, -.07, 3.0), fr2, .02); rbox((X1 - X0 + .4, .28, .07), ((X0 + X1) / 2, -.1, 3.35), st, .02)
    # yangın merdiveni (orta ev)
    for z in (3.35, 6.3):
        [rbox((3.3, .025, .02), (0.1, -.2 - i * .1, z), ir, .003, seg=1) for i in range(9)]; [rbox((.05, .95, .05), (x, -.52, z - .04), ir, .006, seg=1) for x in (-1.5, -.45, .65, 1.72)]; [kiris((x, z - .7), (x, z - .1), .03, .03, ir, -.05) for x in (-1.5, 1.72)]
        for zz in (.5, .95): tube([(-1.55, -.02, z + zz), (-1.55, -.99, z + zz), (1.76, -.99, z + zz), (1.76, -.02, z + zz)], .016, ir, 8, smooth=False)
        for i in range(23): tube([(-1.55 + i * .1505, -.99, z), (-1.55 + i * .1505, -.99, z + .95)], .008, ir, 5, smooth=False)
    for s in (0, .42): tube([(-1.15, -.45 - s, 3.4), (1.0, -.45 - s, 6.28)], .02, ir, 6, smooth=False)
    [rbox((.1, .42, .02), (-1.15 + 2.15 * t, -.66, 3.4 + 2.88 * t), ir, .003, seg=1) for t in [i / 13 for i in range(1, 13)]]
def melas_deposu():
    """Perçinli çelik melas deposu: yarıçap 5.6, boy 10.5 m. Köken en ön noktanın dibi. Sol yarısı kahverengi boyalı (#5f3a22), sağı çıplak çelik (#8a9298); dikişlerden melas sızar."""
    st, br, rv, rv2, ml, ir = mat("#8a9298"), mat("#5f3a22"), mat("#747c82"), mat("#4f2f1a"), mat("#2a1208"), mat("#2f3338", .5, 0, .15); R, H, hk = 5.6, 10.5, 1.5; rnd = random.Random(15)
    P = lambda a, r, z: (r * math.sin(a), R - r * math.cos(a), z); sinir = lambda z: .035 + .05 * math.sin(z * 2.3) + .03 * math.sin(z * 7.1)
    for k in range(7):
        z0, z1 = k * hk, (k + 1) * hk; r = R + (.014 if k % 2 else 0)
        for m, kes in ((br, 0), (st, 1)):
            bm = bmesh.new(); rows = []
            for z in [z0 + (z1 - z0) * i / 10 for i in range(11)]: b = sinir(z); a0, a1 = (-PI, b) if kes == 0 else (b, PI); rows.append([bm.verts.new(P(a0 + (a1 - a0) * i / 110, r, z)) for i in range(111)])
            [bm.faces.new((A_[i], A_[i + 1], B_[i + 1], B_[i])) for A_, B_ in zip(rows, rows[1:]) for i in range(110)]; ob(fix(bm), m, crease=60)
    S = {0: [], 1: []}
    def percin(a, z, q=.019):
        c = V(P(a, R + .016, z)); n = V((math.sin(a), -math.cos(a), 0)); t = V((math.cos(a), math.sin(a), 0)); u = V((0, 0, 1)); N = 8; V_ = [tuple(c + (t * math.cos(2 * PI * i / N) + u * math.sin(2 * PI * i / N)) * q) for i in range(N)] + [tuple(c + n * q * .55 + (t * math.cos(2 * PI * i / N) + u * math.sin(2 * PI * i / N)) * q * .62) for i in range(N)] + [tuple(c + n * q * .8)]
        S[0 if a < sinir(z) else 1].append((V_, [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)] + [(N + i, N + (i + 1) % N, 2 * N) for i in range(N)]))
    for k in range(1, 7):
        for s in (-.055, .055): [percin(-1.25 + i * .0155, k * hk + s) for i in range(162)]
    dik = [(k, a) for k in range(7) for a in [(-1.2 + i * .42) + (.21 if k % 2 else 0) for i in range(7)]]
    for k, a in dik:
        for s in (-.008, .008): [percin(a + s, k * hk + .14 + i * .1) for i in range(13)]
        bm = bmesh.new(); W = [[bm.verts.new(P(a + q, R + .012, z)) for q in (-.016, .016)] for z in (k * hk, (k + 1) * hk)]; bm.faces.new((W[0][0], W[0][1], W[1][1], W[1][0])); ob(fix(bm), br if a < sinir(k * hk + .7) else st, crease=30)
    toplu(S[0], rv2); toplu(S[1], rv)
    for i in range(46):       # sızıntı: dikişten aşağı süzülen melas
        k = rnd.choice((1, 1, 1, 2, 2, 3)); a = rnd.uniform(-.55, .62); z = k * hk - .03; L = rnd.uniform(.3, 1.5); w = rnd.uniform(.012, .034); pts = []; n = 10; x = a
        bm = bmesh.new(); rows = []
        for j in range(n + 1):
            u = j / n; x += rnd.uniform(-.0016, .0016); ww = w * (.55 + .5 * math.exp(-((u - .97) / .07) ** 2) * 1.9 + .25 * (1 - u)) * (1 if j < n else .3); rows.append([bm.verts.new(P(x + ww / R * math.sin(t) * 1.0, R + .016 + ww * .55 * math.cos(t), z - L * u)) for t in (-PI / 2, -.8, 0, .8, PI / 2)])
        [bm.faces.new((A_[i], A_[i + 1], B_[i + 1], B_[i])) for A_, B_ in zip(rows, rows[1:]) for i in range(4)]; ob(fix(bm), ml, crease=180)
    for i in range(14): a = rnd.uniform(-.5, .6); ball(rnd.uniform(.12, .42), (*P(a, R + rnd.uniform(.05, .5), 0)[:2], .004), ml, (1.3, .8, .035), 3, .25, 2, seed=i)
    lathe([(0, .02), (R + .1, .02), (R + .16, .0), (R + .16, .14), (R + .05, .16), (0, .16)], ir, (0, R, 0), seg=120); lathe([(R + .02, H - .1), (R + .12, H - .1), (R + .12, H + .05), (0, H + 1.1)], br, (0, R, 0), seg=120)
    for s in (-.24, .24): tube([P(.5 + s / R, R + .22, .3), P(.5 + s / R, R + .22, H + .1)], .022, ir, 8, smooth=False)      # merdiven
    for i in range(33): z = .5 + i * .3; tube([P(.5 - .24 / R, R + .22, z), P(.5 + .24 / R, R + .22, z)], .013, ir, 6, smooth=False)
    lathe([(0, 0), (.16, 0), (.16, .35), (.23, .35), (.23, .41), (0, .41)], ir, P(-.42, R + .4, .55), (PI / 2, 0, -.42), 28); ring(.19, .018, mat("#a8342a"), P(-.42, R + .46, .98), (0, 0, 0), 30, 8); tube([P(-.42, R + .46, .6), P(-.42, R + .46, .98)], .016, ir, 8, smooth=False)
def boyaci_iskelesi():
    """Depoya asılı boyacı iskelesi: 1.9 m kalas, iki ip, kenarda kahverengi boya kovası. Köken kalasın üst ortası; ipler 6 m yukarı."""
    w, rp, ir, bo = mat("#b8864f"), mat("#cdb488"), mat("#8b949c", .4, 0, .25), mat("#4a2a16")
    [rbox((1.9, .17, .045), (0, -.09 + i * .18, -.022), w, .008) for i in range(2)]; [rbox((.07, .42, .05), (s * .8, 0, -.07), w, .01) for s in (-1, 1)]
    for s in (-1, 1): tube([(s * .8, -.2, -.07), (s * .8, -.2, .02), (s * .8, 0, .62), (s * .8, .2, .02), (s * .8, .2, -.07)], .012, rp, 8, smooth=False); tube([(s * .8, 0, .62), (s * .8, .05, 6)], .014, rp, 8, smooth=False); ring(.03, .008, ir, (s * .8, 0, .63), (0, PI / 2, 0), 16, 8)
    lathe([(0, 0), (.1, 0), (.115, .2), (.12, .205), (.113, .205), (.105, .17), (0, .17)], ir, (.58, .03, 0), seg=36); lathe([(0, .172), (.106, .172), (.106, .168), (0, .168)], bo, (.58, .03, 0), seg=30); tube([(.47, .03, .19), (.48, .03, .28), (.58, .03, .33), (.68, .03, .28), (.69, .03, .19)], .005, ir, 6)
    [tube([(.58 + math.cos(a) * .117, .03 + math.sin(a) * .117, .2), (.58 + math.cos(a) * .116, .03 + math.sin(a) * .116, .2 - L)], .008, bo, 6) for a, L in ((-1.2, .11), (-1.9, .15), (-2.5, .07))]
def boya_fircasi():
    """Yassı badana fırçası, kıl yukarıda: kayın sap, perçinli bilezik, binlerce ince kıl, ucu boyaya batmış. Köken tutma yeri, 0.30 m."""
    w, m, k, k2, by = mat("#c98a4a"), mat("#c9ced2", .35, 0, .3), mat("#d8c49a"), mat("#b89a68"), mat("#4a2a16"); r = random.Random(71)
    loft([[(a * W, b * T, z) for a, b in [(math.copysign(abs(math.cos(t)) ** .7, math.cos(t)), math.copysign(abs(math.sin(t)) ** .7, math.sin(t))) for t in [2 * PI * i / 24 for i in range(24)]]] for z, W, T in ((-.088, .010, .007), (-.082, .015, .010), (-.05, .016, .011), (-.01, .0125, .0095), (.03, .015, .011), (.055, .030, .013), (.072, .050, .0145), (.085, .054, .015))], w, crease=60); ring(.006, .0016, m, (0, -.011, -.070), (PI / 2, 0, 0), 20, 6)
    rbox((.116, .034, .040), (0, 0, .102), m, .004); [rbox((.118, .036, .004), (0, 0, z), m, .0015) for z in (.088, .116)]; [bolt((x, -.017, .102), m, .0035) for x in (-.045, -.015, .015, .045)]
    def tel(n, mm, z0, z1, kal, yay, ic=1.):
        bm = bmesh.new()
        for i in range(n):
            x, y = r.uniform(-1, 1) * .054 * ic, r.uniform(-1, 1) * .0135 * ic; L = r.uniform(.86, 1.) * (z1 - z0) * (1 - .10 * (x / .054) ** 2); dx, dy = x * yay + r.gauss(0, .0016), y * yay * 1.4 + r.gauss(0, .0012); a = r.uniform(0, 2 * PI); P = []
            for u in (0, .5, 1): q = kal * (1 - .45 * u); c = V((x + dx * u * u, y + dy * u * u, z0 + L * u)); P.append([bm.verts.new(c + V((q * math.cos(a + 2 * PI * j / 3), q * math.sin(a + 2 * PI * j / 3), 0))) for j in range(3)])
            [bm.faces.new((A[j], A[(j + 1) % 3], B[(j + 1) % 3], B[j])) for A, B in zip(P, P[1:]) for j in range(3)]; bm.faces.new(P[-1])
        ob(fix(bm), mm, crease=180)
    tel(2600, k, .112, .208, .00062, .10); tel(900, k2, .112, .204, .00062, .12); tel(2600, by, .158, .214, .00085, .09, 1.02)      # kuru kıl, koyu kıl, boyalı uç
    for i in range(26): x = r.uniform(-.052, .052); tel_ = .010 + r.random() * .016; loft([[(x + q * (.0055 + .002 * r.random()) * math.cos(t), (.0125 * q) * math.sin(t), z) for t in [2 * PI * j / 10 for j in range(10)]] for z, q in ((.150 - tel_, .15), (.160, .8), (.185, 1.), (.204, .7), (.212, .12))], by, crease=180)       # boyanın topakladığı kıl demetleri
def melas_bakraci():
    """Melas dolu teneke bakraç; köken sapın tutma yeri, gövde aşağıda."""
    m, ml, d = mat("#aeb7bd", .35, 0, .3), mat("#2a1208"), mat("#6e767c", .5, 0, .2); lathe([(0, -.33), (.085, -.33), (.09, -.325), (.108, -.13), (.114, -.128), (.114, -.118), (.106, -.12), (.1, -.14), (0, -.14)], m, seg=44); [ring(.0 + r, .0035, d, (0, 0, z), seg=40, rs=6) for r, z in ((.094, -.28), (.104, -.17))]; lathe([(0, -.136), (.101, -.136), (.101, -.142), (0, -.142)], ml, seg=36)
    tube([(-.11, 0, -.14), (-.1, 0, -.05), (-.05, 0, -.006), (.05, 0, -.006), (.1, 0, -.05), (.11, 0, -.14)], .0055, d, 8); [loft([[(x + (w * (1 - .55 * u) if k_ < .97 else w * .5) * math.cos(t), -(.1135 - .0155 * ((-.122 - z) / .2)) - .0040 * (1 + .9 * max(0, u - .7)) * math.sin(t) - .001, z) for t in [2 * PI * j / 12 for j in range(12)]] for k_ in [q / 10 for q in range(11)] for u in [k_] for z in [-.118 - L * u]], ml, crease=180) or ball(w * .62, (x, -(.1135 - .0155 * ((.0 + L) / .2)) - .003, -.118 - L), ml, (1, .8, 1.5), 3) for x, w, L in ((.050, .0105, .125), (.026, .0065, .060), (.078, .0060, .045))]
def melas_dalgasi():
    """Sokağı dolduran melas dalgası: 9 m geniş, 3.4 m yüksek, öne kıvrılır; içinde kalas, tuğla, fıçı parçası. Köken ön eteğin ortası, arkaya doğru yükselir."""
    ml = mat("#2a1208"); w, br, ir = mat("#a8743f"), mat("#9a4f38"), mat("#8a9298"); rnd = random.Random(35); nz = lambda x, y, s=0: noise.noise(V((x, y, s)))
    prof = [(-1.5, 0), (-1.48, .05), (-1.2, .09), (-.8, .13), (-.45, .2), (-.26, .34), (-.06, .55), (.12, .9), (.16, 1.4), (.02, 1.95), (-.3, 2.45), (-.66, 2.78), (-.9, 2.98), (-.86, 3.2), (-.5, 3.36), (.1, 3.4), (1., 3.3), (2.4, 3.05), (4.2, 2.8), (6.5, 2.6), (6.6, 0)]
    from bisect import bisect; n = 150; bm = bmesh.new(); rows = []
    pr = []
    for (a, b), (c, d) in zip(prof, prof[1:]): k = max(2, int(math.hypot(c - a, d - b) / .07)); pr += [(a + (c - a) * i / k, b + (d - b) * i / k) for i in range(k)]
    for _ in range(4): pr = [pr[0]] + [((p[0] + 2 * q[0] + r[0]) / 4, (p[1] + 2 * q[1] + r[1]) / 4) for p, q, r in zip(pr, pr[1:], pr[2:])] + [pr[-1]]
    for i in range(n + 1):
        x = -4.6 + 9.2 * i / n; h = .86 + .2 * nz(x * .5, 1.) + .12 * nz(x * 1.3, 4.); o = .5 * nz(x * .55, 8.) + .25 * nz(x * 1.6, 2.); rows.append([bm.verts.new((x + .1 * nz(x * 2, z, 3), y + o * (1 - .3 * z / 3.4) + .16 * nz(x * 1.8, z * 1.2, 5) + .05 * nz(x * 5, z * 4, 6), max(0, z * h + .1 * nz(x * 2.2, y * 1.5, 7) * min(1, z)))) for y, z in pr])
    [bm.faces.new((A_[j], A_[j + 1], B_[j + 1], B_[j])) for A_, B_ in zip(rows, rows[1:]) for j in range(len(pr) - 1)]; ob(fix(bm), ml, crease=180)
    for i in range(26):       # sıçrayan damlalar ve dil gibi uzayan uçlar
        x = rnd.uniform(-4, 4); ball(rnd.uniform(.03, .1), (x, -1.0 - rnd.uniform(0, .5), rnd.uniform(1.6, 3.1)), ml, (1, 1.4, .9), 3, .2, 2, seed=i)
    for i in range(18): x = rnd.uniform(-4, 4); ball(rnd.uniform(.15, .34), (x, -.12 - rnd.uniform(0, .3), .05), ml, (1.5, 1, .28), 3, .2, 1.5, seed=i + 40)
    for i in range(11): rbox((rnd.uniform(.7, 1.9), .04, .16), (rnd.uniform(-3.6, 3.6), rnd.uniform(-.3, .1), rnd.uniform(.4, 2.5)), w, .01, (rnd.uniform(-.8, .8), rnd.uniform(-1.2, 1.2), rnd.uniform(-.6, .6)))
    for i in range(16): rbox((.21, .1, .07), (rnd.uniform(-3.8, 3.8), rnd.uniform(-.35, .05), rnd.uniform(.3, 2.4)), br, .008, (rnd.random() * 3, rnd.random() * 3, rnd.random() * 3))
    rbox((1.3, .03, .9), (1.5, -.2, 1.5), ir, .006, (.3, .5, .2)); [bolt((1.0 + k * .16, -.25, 1.2 + k * .07), ir, .02) for k in range(6)]
def melas_golu():
    """Selden sonra: kaldırımı kaplayan parlak melas, kalas, tuğla, perçinli sac, melon şapka. 11 x 7 m, köken ortası."""
    ml = mat("#2a1208"); w, br, ir, hat, rb = mat("#a8743f"), mat("#9a4f38"), mat("#8a9298"), mat("#2c2624"), mat("#6b2f26"); rnd = random.Random(21); nz = lambda x, y, s=0: noise.noise(V((x, y, s)))
    bm = bmesh.new(); nx, ny = 190, 120; G_ = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = -5.6 + 11.2 * i / nx, -3.4 + 6.8 * j / ny; e = 1.25 - max(abs(x) / 5.6, abs(y) / 3.4) + .5 * nz(x * .6, y * .6, 2) + .18 * nz(x * 2, y * 2, 3); h = .045 * min(1, max(-.4, e * 2.2)) + .012 * nz(x * 1.4, y * 1.4, 5); G_[i, j] = bm.verts.new((x, y, h))
    [bm.faces.new((G_[i, j], G_[i + 1, j], G_[i + 1, j + 1], G_[i, j + 1])) for i in range(nx) for j in range(ny)]; ob(fix(bm), ml, crease=180)
    for i in range(22): x, y = rnd.uniform(-5, 5), rnd.choice((rnd.uniform(.9, 3), rnd.uniform(-3, 3))); rbox((rnd.uniform(.6, 2.1), .17, .04), (x, y, .07 + rnd.uniform(0, .05)), w, .008, (rnd.uniform(-.1, .1), rnd.uniform(-.12, .12), rnd.uniform(0, 3.1)))
    for i in range(70): rbox((.21, .1, .07), (rnd.uniform(-5, 5), rnd.uniform(-2.9, 3), .07), br, .008, (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.uniform(0, 3.1)))
    loft([[(x, y, .1 + .28 * (x / 1.1) ** 2 + .1 * nz(x, y)) for x, y in ((q, -.7), (q, .7), (q, .72), (q, -.72))] for q in [-1.1 + .1 * k for k in range(23)]], ir, loc=(2.3, 1.5, .02), rot=(.05, -.12, .5)); [bolt((1.5 + .15 * k, 1.0 + .07 * k, .34 - .02 * k), ir, .022, 'z') for k in range(10)]
    lathe([(0, .17), (.05, .168), (.09, .14), (.105, .08), (.108, .015), (.13, .006), (.17, .016), (.185, .03), (.187, .025), (.17, .004), (.12, -.006), (0, -.006)], hat, (-.55, -1.15, .075), (.12, -.1, 0), 48); lathe([(.1085, .016), (.111, .018), (.108, .05), (.106, .05)], rb, (-.55, -1.15, .075), (.12, -.1, 0), 48)
def kursu():
    """Mahkeme kürsüsü: 2.5 m, üstü 1.02; önü panolu, üstünde tokmak ve kâğıtlar. Köken ön yüzün dibi; kürsü arkaya (+y) 0.55 uzanır, oturan ya da ayakta duran kişinin önüne konur."""
    w, w2, br, pg = mat("#7a4a2a"), mat("#5f3820"), mat("#e8b93a", .35, 0, .3), mat("#efe0b8"); rbox((2.44, .5, .98), (0, .27, .49), w2, .008); rbox((2.62, .7, .06), (0, .25, 1.0), w, .02); rbox((2.56, .6, .07), (0, .25, .935), w2, .02); rbox((2.56, .56, .14), (0, .26, .07), w, .016)
    for k in range(4): x = -.92 + k * .613; rbox((.5, .03, .68), (x, .01, .52), w, .016); rbox((.38, .03, .56), (x, -.006, .52), w2, .02); rbox((.3, .03, .48), (x, -.018, .52), w, .022)
    for x in (-1.2, -.61, 0, .61, 1.2): lathe([(0, .14), (.034, .14), (.036, .2), (.026, .22), (.028, .82), (.036, .84), (.034, .9), (0, .9)], w, (x, -.005, 0), seg=18)
    rbox((.3, .21, .012), (-.55, .2, 1.037), pg, .002, (0, 0, .15)); rbox((.3, .21, .008), (-.5, .22, 1.048), pg, .002, (0, 0, -.1)); lathe([(0, 0), (.065, 0), (.065, .018), (.055, .024), (0, .024)], w2, (.72, .16, 1.03), seg=32); lathe([(0, -.055), (.034, -.055), (.038, -.03), (.031, -.02), (.031, .02), (.038, .03), (.034, .055), (0, .055)], w, (.72, .16, 1.09), (0, PI / 2, .3), 26); tube([(.72, .16, 1.09), (.78, -.02, 1.07), (.8, -.1, 1.062)], .011, w, 10)
def gazete():
    """Katlı gazete, 0.44 x 0.58; yazısı ayrıca decal, yüz -y. Köken ortası."""
    a, b = mat("#e6dcc2"), mat("#d2c6a6"); loft([[(x, -.002 + .012 * math.sin(x * 7) + d, z) for x, d in [(-.22 + .44 * i / 16, 0) for i in range(17)] + [(.22 - .44 * i / 16, .006) for i in range(17)]] for z in (-.29, -.1, .1, .29)], a, crease=60); loft([[(x, .008 + .012 * math.sin(x * 7) + d, z) for x, d in [(-.215 + .44 * i / 16, 0) for i in range(17)] + [(.225 - .44 * i / 16, .006) for i in range(17)]] for z in (-.285, 0, .297)], b, crease=60)
def percin_parca():
    """Fırlayan perçin, 9 cm; köken ortası."""
    m = mat("#8a9298"); lathe([(0, -.045), (.014, -.045), (.014, .009), (.0155, .0105), (.030, .0115), (.0325, .014), (.0325, .018), (.0305, .025), (.026, .032), (.019, .0375), (.010, .0405), (0, .0415)], m, seg=56)
def sac_levha():
    """Kopmuş, bükülmüş çelik sac 1.1 x 0.8 m, kenarında perçin delikleri; köken ortası."""
    a, b, ml = mat("#8a9298"), mat("#747c82"), mat("#2a1208"); f = lambda x, z: .16 * math.sin(x * 2.4 + z) + .05 * math.sin(z * 6); loft([[(x + .03 * math.sin(z * 9), f(x, z) + d, z) for z, d in [(-.4 + .1 * k, 0) for k in range(9)] + [(.4 - .1 * k, .014) for k in range(9)]] for x in [-.55 + .055 * i for i in range(21)]], a, crease=40)
    [bolt((x, f(x, z) - .006, z), b, .018) for z in (-.33, .33) for x in [-.45 + .1 * i for i in range(10)]]; [ball(.07, (x, f(x, z) - .01, z), ml, (1.3, .3, 1), 3, .2, 2, seed=i) for i, (x, z) in enumerate(((-.2, .1), (.25, -.15), (.1, .3)))]
def buyutec():
    """Pirinç çerçeveli büyüteç; köken sapın tutma yeri, mercek yukarıda (z = 0.2)."""
    w, br, gl = mat("#5f3820"), mat("#e8b93a", .35, 0, .3), mat("#dfeef2"); lathe([(0, -.08), (.013, -.078), (.016, -.05), (.012, .04), (.014, .07), (0, .07)], w, seg=20); tube([(0, 0, .06), (0, 0, .125)], .007, br, 10, smooth=False); ring(.085, .009, br, (0, 0, .21), (PI / 2, 0, 0), 44, 10); lathe([(0, -.008), (.05, -.006), (.082, 0), (.05, .006), (0, .008)], gl, (0, 0, .21), (PI / 2, 0, 0), 44)

# ------------------------------------------------------------------ 1859, San Juan Adası (film: domuz-savasi)
import numpy as _np
def tasi(fn, X):
    """fn'in kurduğu parçaları X matrisiyle taşır."""
    once = set(bpy.data.objects); fn(); [setattr(o, "matrix_basis", X @ o.matrix_basis) for o in bpy.data.objects if o not in once]
def organik(L, m, vox=.016, it=12):
    """Küre ve (a, ra, b, rb) boğumlarını kaynaştırıp yumuşatır: hayvan gövdesi, bacak."""
    bm = bmesh.new(); S = []
    for e in L:
        if len(e) == 2: S.append((V(e[0]), e[1])); continue
        a, ra, b, rb = e; a, b = V(a), V(b); n = max(2, int((a - b).length / (min(ra, rb) * .2))); S += [(a.lerp(b, i / n), ra + (rb - ra) * i / n) for i in range(n + 1)]
    for p, r in S: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r, matrix=Matrix.Translation(p))
    o = bpy.data.objects.new("org", fix(bm)); bpy.context.collection.objects.link(o) if bpy.context.collection else bpy.context.scene.collection.objects.link(o); q = o.modifiers.new("r", "REMESH"); q.mode = "VOXEL"; q.voxel_size = vox; q = o.modifiers.new("s", "SMOOTH"); q.factor = .5; q.iterations = it; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return ob(me, m, crease=180)
def orgu(K, m, f=lambda p: p, kal=0):
    """kumas/*.npy örgüsünden kumaş yüzeyi; f noktayı yerine taşır."""
    bm = bmesh.new(); R = [[bm.verts.new(f(p)) for p in r] for r in K]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(len(A) - 1)]; return ob(fix(bm), m, crease=180)
def _hayvan(ad, koyu="#d89a92", acik="#d8b8a8"):
    """hayvan/<ad>.npz gövdesi (hayvan.py); kıl ve deri gercek.py'de eklenir. Başı +x'e bakar, köken ayaklarının ortası."""
    D = _np.load(HERE / "hayvan" / f"{ad}.npz"); me = bpy.data.meshes.new(ad); me.from_pydata(D["v"].tolist(), [], D["f"].tolist()); ob(me, mat(koyu), crease=180); [ball(.019, tuple(map(float, g)), mat("#14100f", .2, 0, .3), sub=3) for g in D["goz"]]; [ball(.03, (float(x), float(y), .025), mat("#4a3c34"), (1.2, 1.2, .9), 2) for x, y, z in D["ayak"]]
def domuz_yer(): _hayvan("domuz_yer")
def domuz_cigne(): _hayvan("domuz_cigne")
def domuz_bak(): _hayvan("domuz_bak")
def kedi_otur(): _hayvan("kedi_otur", "#8a6a4a")
def kedi_bak(): _hayvan("kedi_bak", "#8a6a4a")
def kedi_bak2(): _hayvan("kedi_bak2", "#8a6a4a")
def kedi_uyur(): _hayvan("kedi_uyur", "#8a6a4a")
def kedi_yuru1(): _hayvan("kedi_yuru1", "#8a6a4a")
def kedi_yuru2(): _hayvan("kedi_yuru2", "#8a6a4a")
def kedi_yuru3(): _hayvan("kedi_yuru3", "#8a6a4a")
def kedi_yuru4(): _hayvan("kedi_yuru4", "#8a6a4a")
def patates(): ball(.055, (0, 0, 0), mat("#a9824a"), (1.3, .95, 1.0), 4, .3, 1.3, seed=3); [ball(.0045, (.06 * math.cos(a) * 1.05, -.046 + abs(math.cos(a)) * .014, .035 * math.sin(a * 1.7)), mat("#5f4430"), (1, .5, .7), 1) for a in (.4, 1.3, 2.2, 3.6, 4.9)]
def patates_bahcesi():
    """Karık açılmış patates tarlası 6.4 x 3.2 m, sökülmüş patatesler, arkada ve solda yarma kazık çit (sağ önde kırık). Köken tarlanın ortası, yüzey ~0.06."""
    so, w, w2, pa = mat("#4a3424"), mat("#8a6a48"), mat("#73563a"), mat("#a9824a"); rnd = random.Random(61); nz = lambda x, y, k: noise.noise(V((x * k, y * k, 3)))
    def h(x, y): e = min(1, (3.3 - abs(x)) * 3, (1.68 - abs(y)) * 4); return (.045 + .065 * math.cos(y / .64 * 2 * PI) + .05 * nz(x, y, 2.6) + .03 * nz(x, y, 9)) * max(0, e) - .03
    bm = bmesh.new(); R = [[bm.verts.new((x, y, h(x, y))) for x in [-3.3 + 6.6 * i / 220 for i in range(221)]] for y in [-1.68 + 3.36 * j / 120 for j in range(121)]]; [bm.faces.new((A[i], A[i + 1], B[i + 1], B[i])) for A, B in zip(R, R[1:]) for i in range(220)]; ob(fix(bm), so, crease=180)
    for i in range(260): x, y = rnd.uniform(-3.2, 3.2), rnd.uniform(-1.6, 1.6); r = rnd.uniform(.012, .04); ball(r, (x, y, h(x, y) + r * .3), so, (1.2, 1, .8), 2, .4, 2, seed=i)
    for i in range(46): x, y = (rnd.uniform(-3, 3), rnd.uniform(-1.5, 1.4)) if i > 18 else (rnd.gauss(.2, .5), rnd.gauss(-.9, .3)); ball(rnd.uniform(.035, .058), (x, y, h(x, y) + .02), pa, (1.35, 1, .9), 3, .18, 1.6, (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), rnd.uniform(0, 6)), i)
    def kazik(x, y, H): lathe([(0, -.15), (.06, -.15), (.055, H * .5), (.05, H), (.02, H + .05), (0, H + .05)], w2, (x, y, 0), (rnd.uniform(-.05, .05), rnd.uniform(-.06, .06), 0), 14, lambda a, r, z: r * (1 + .12 * math.sin(3 * a + z * 4)))
    def sirik(a, b): a, b = V(a), V(b); c = (a + b) / 2 + V((0, 0, -.02)); tube([a, c, b], .038, w, 10)
    X = [-3.7 + i * 1.85 for i in range(5)]
    for i, x in enumerate(X):
        kazik(x, 2.0, 1.08 + rnd.uniform(-.06, .06))
        if i < 4: [sirik((x - .14, 1.93, z + rnd.uniform(-.04, .04)), (x + 1.99, 1.93, z + rnd.uniform(-.04, .04))) for z in (.34, .66, .97)]
    for i, y in enumerate((.3, -1.4)): kazik(-3.7, y, 1.05); [sirik((-3.63, y + 1.82, z), (-3.63, y - .12, z + rnd.uniform(-.05, .05))) for z in (.34, .66, .97)]
    kazik(3.7, .3, 1.05); sirik((3.63, 2.1, .97), (3.63, .2, .93)); sirik((3.63, 2.1, .6), (3.75, .25, .05)); sirik((3.3, .35, .05), (4.9, -.7, .05))
def kutuk_ev():
    """Yerleşimcinin kütük evi 5.2 x 4 m: kapı, pencere, ahşap padavra çatı, taş baca. Köken ön duvarın dibi, kapı x = -0.9."""
    w, w2, en, dk, gl, st, sh, ir, pl = mat("#8a6242"), mat("#5f4430"), mat("#c9a070"), mat("#3a2a20"), mat("#3f74b0", .6), mat("#9a8e80"), mat("#7a6a58"), mat("#2f3338"), mat("#6e7f8a"); rnd = random.Random(62); D = .25
    for i in range(10):
        z = .14 + i * D * .96; r = D / 2
        seg = [(-2.85, -1.42), (-.38, .75), (1.75, 2.85)] if .9 < z < 1.85 else [(-2.85, -1.42), (-.38, 2.85)] if z < 2.12 else [(-2.85, 2.85)]
        for a, b in seg: lathe([(0, a), (r * .97, a), (r, a + .04), (r * rnd.uniform(.94, 1), (a + b) / 2), (r, b - .04), (r * .97, b), (0, b)], w, (0, 0, z), (0, PI / 2, rnd.uniform(-.003, .003)), 20, lambda q, rr, zz: rr * (1 + .05 * noise.noise(V((math.cos(q) * 2, math.sin(q) * 2, zz * 1.5 + z * 9))))); [lathe([(0, 0), (r * .9, 0), (r * .9, .012), (0, .012)], en, (e, 0, z), (0, PI / 2, 0), 20) for e in (a - .008, b - .004) if abs(e) > 2.8]
        for x in (-2.6, 2.6): lathe([(0, -.3), (r, -.3), (r, 4.3), (0, 4.3)], w, (x, 0, z + D * .48), (-PI / 2, 0, 0), 18, lambda q, rr, zz: rr * (1 + .05 * noise.noise(V((math.cos(q) * 2, math.sin(q) * 2, zz + z * 5))))); lathe([(0, 0), (r * .9, 0), (r * .9, .012), (0, .012)], en, (x, -.31, z + D * .48), (PI / 2, 0, 0), 20)
    rbox((5, .12, 2.3), (0, .12, 1.2), dk, 0)
    for i in range(6): rbox((.168, .05, 1.95), (-1.325 + i * .17, -.03, 1.02), w2, .008)     # kapı
    [rbox((.98, .03, .12), (-.9, -.065, z), w, .01) for z in (.4, 1.6)]; [rbox((.13, .16, 2.1), (-.9 + s * .56, -.06, 1.05), w, .015) for s in (-1, 1)]; rbox((1.3, .18, .14), (-.9, -.06, 2.08), w, .015); ring(.05, .008, ir, (-.56, -.1, 1.02), (PI / 2, 0, 0), 20, 8); rbox((1.3, .5, .12), (-.9, -.4, .05), st, .03)
    rbox((.95, .02, .9), (1.25, .03, 1.38), gl, 0); [rbox((.1, .16, 1.06), (1.25 + s * .5, -.05, 1.38), w2, .012) for s in (-1, 1)]; [rbox((1.14, .18, .1), (1.25, -.05, z), w2, .012) for z in (.88, 1.88)]; rbox((.035, .05, .92), (1.25, -.01, 1.38), w2, .005); rbox((.95, .05, .035), (1.25, -.01, 1.38), w2, .005)
    for i in range(10): z = .14 + i * D * .96; lathe([(0, -2.85), (D * .485, -2.85), (D / 2, -2.8), (D / 2, 2.8), (D * .485, 2.85), (0, 2.85)], w, (0, 4.0, z), (0, PI / 2, 0), 18, lambda q, rr, zz: rr * (1 + .05 * noise.noise(V((math.cos(q) * 2, math.sin(q) * 2, zz + z * 7)))))      # arka duvar
    eg = math.atan2(1.19, 2.0); zs = lambda y: 2.62 + (2.0 - abs(y - 2.0)) * 1.19 / 2.0      # çatı eğimi: saçak y = 0 ve 4, mahya y = 2
    for x in (-2.6, 2.6):       # kalkan duvarı: kısalan kütükler
        for k in range(5): z = 2.56 + k * D * .96; h = max(.12, 2.0 - (z - 2.50) * 2.0 / 1.19); lathe([(0, -h), (D * .48, -h), (D / 2, -h + .03), (D / 2, h - .03), (D * .48, h), (0, h)], w, (x, 2.0, z), (-PI / 2, 0, 0), 18)
    for yon in (-1, 1):
        for r_ in range(8):
            y = 2.0 + yon * (2.62 - r_ * .345); z = zs(y) + .06 if abs(y - 2) <= 2 else 2.62 - (abs(y - 2) - 2) * .595 + .06; x = -3.1
            while x < 3.1: q = rnd.uniform(.13, .24); q = 3.12 - x if 3.12 - x - q < .12 else q; rbox((q - .010, .50, .028), (x + q / 2, y - yon * .14, z + .085 + rnd.uniform(-.005, .008)), sh, .005, (-yon * eg + rnd.uniform(-.015, .015), 0, rnd.uniform(-.02, .02))); x += q
        L_ = 2.62 / math.cos(eg); rbox((6.1, L_, .05), (0, 2.0 + yon * 1.31, 2.62 + 1.19 - 1.31 * .595 + .03), w2, 0, (-yon * eg, 0, 0)); [tube([(x, 2.0 + yon * 2.68, 2.62 - .68 * .595 - .03), (x, 2.0, 3.78)], .05, w, 10, smooth=False) for x in (-2.95, -1.5, 0, 1.5, 2.95)]
    for s in (-1, 1): rbox((6.14, .22, .03), (0, 2.0 + s * .085, 3.94), sh, .006, (-s * eg, 0, 0))
    for k in range(27):       # ocak bacası: arka duvara yaslı, yerden mahyanın üstüne
        ge = 1.15 if k < 9 else .86; n = 4 if k < 9 else 3; [rbox((ge / n - .015, .62, .172), (1.5 + (i - (n - 1) / 2) * ge / n + (.05 if k % 2 else -.05), 4.42, .09 + k * .18), st, .025, (0, 0, rnd.uniform(-.012, .012))) for i in range(n)]
    rbox((1.04, .80, .10), (1.5, 4.42, 4.98), st, .03); rbox((.46, .34, .10), (1.5, 4.42, 5.06), mat("#3a2a20"), .01)
def sahil():
    """Ada kıyısı: çayır düzlüğü (motor z 4 .. -8), ardında kumsal, deniz, ormanlı uzak adalar. Köken düzlüğün ortası, yüzey 0."""
    gr, ku, de, hl, hl2, hl3, st = mat("#6f8f3f"), mat("#c2ab7c"), mat("#2f5f74"), mat("#4f6f3a"), mat("#5f7f6a"), mat("#8aa0aa"), mat("#a89a88"); rnd = random.Random(63); nz = lambda x, y, k, s=0: noise.noise(V((x * k, y * k, s)))
    def alan(x0, x1, y0, y1, nx, ny, f, m):
        bm = bmesh.new(); R = [[bm.verts.new((x, y, f(x, y))) for x in [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]] for y in [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]]; [bm.faces.new((A[i], A[i + 1], B[i + 1], B[i])) for A, B in zip(R, R[1:]) for i in range(nx)]; return ob(fix(bm), m, crease=180)
    ky = lambda x: 9.5 + 1.2 * nz(x, 0, .22, 2) + .4 * nz(x, 0, .8, 5); yz = lambda x, y: -.02 + .018 * nz(x, y, 1.1) + .05 * nz(x, y, .35, 4) * min(1, max(0, abs(y) - 1.6) * .5) - .5 * max(0, (y - ky(x)) / 1.4) ** 1.2
    alan(-22, 22, -5, 11, 260, 110, yz, gr); alan(-30, 30, 9.2, 19, 180, 40, lambda x, y: -.42 - .1 * (y - 9.2) + .12 * nz(x, y, .7, 7), ku); alan(-400, 400, 12, 600, 40, 40, lambda x, y: -.98, de)
    for i in range(60): x = rnd.uniform(-16, 16); y = ky(x) + rnd.uniform(.5, 3.2); r = rnd.uniform(.08, .4); ball(r, (x, y, -.45 - .1 * (y - 9.2) + r * .1), st, (1.3, 1, .7), 3, .35, 1.6, (0, 0, rnd.uniform(0, 6)), i)
    for m, yc, hw, H, k, x0, x1, s in ((hl, 95, 16, 10, .07, -150, -14, 1), (hl2, 165, 26, 21, .035, -40, 220, 5), (hl3, 330, 50, 46, .016, -420, 420, 9)):
        alan(x0, x1, yc - hw, yc + hw, 200, 46, lambda x, y: -1.4 + H * max(0, 1 - ((y - yc) / hw) ** 2) * (.45 + .55 * nz(x, y * .3, k, s) + .3) * min(1, max(0, (x1 - x) / 24), max(0, (x - x0) / 24)) + H * .05 * abs(nz(x, y, .5, s)), m)
def cadir():
    """Beyaz ordu çadırı 2.9 x 3 m, sırtı 2.1 m; bezin sarkması kumaş benzetiminden (kumas/cadir.npy). Köken ön yüzün dibi, ağzı aralık."""
    b, b2, w, ip, dk = mat("#e9e0c8", .92, 0, 0, 0, 1), mat("#cfc4a8", .92, 0, 0, 0, 1), mat("#8a5a34"), mat("#cdb488"), mat("#2a2420"); K = _np.load(HERE / "kumas" / "cadir.npy"); z_ = lambda x: 2.1 - 1.82 * abs(x) / 1.45
    for s in (-1, 1):
        orgu(K, b, lambda p: (s * float(p[0]), float(p[1]), float(p[2]))); rbox((.03, 3, .3), (s * 1.46, 1.5, .14), b2, .01); n = 16      # ön kanat: kenarı geriye toplanmış
        for y, a in ((.02, .16), (2.97, .0)):
            bm = bmesh.new(); R = []
            for i in range(n + 1):
                v = i / n; z = 2.07 * (1 - v); x1 = 1.45 * min(1, (2.1 - z) / 1.82); x0 = min(x1, a * 3.2 * v * (1 if y < 1 else 0)); R.append([bm.verts.new((s * (x0 + (x1 - x0) * u), y - (.03 * math.sin(u * 19 + s) * (1 - u) * v if y < 1 else 0) - (.12 * (1 - u) ** 3 * v if y < 1 else 0), z)) for u in [j / 24 for j in range(25)]])
            [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(24)]; bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); ob(fix(bm), b2 if y > 1 else b, crease=180)
        for y in (0, .75, 1.5, 2.25, 3): tube([(s * 1.45, y, .28), (s * 2.0, y, .02)], .008, ip, 6, smooth=False); lathe([(0, -.1), (.02, -.1), (.022, .1), (0, .11)], w, (s * 2.0, y, 0), (0, s * .35, 0), 10)
    lathe([(0, 0), (.035, 0), (.03, 2.16), (.012, 2.3), (0, 2.3)], w, (0, -.03, 0), seg=16); lathe([(0, 0), (.035, 0), (.03, 2.2), (0, 2.2)], w, (0, 3, 0), seg=16); tube([(0, -.06, 2.1), (0, 3.05, 2.1)], .03, w, 12, smooth=False); rbox((2.2, 2.6, .05), (0, 1.5, .03), mat("#8f7a52"), .02); tube([(0, -.03, 2.12), (0, -1.1, .03)], .008, ip, 6, smooth=False)
def top():
    """Sahra topu: tunç namlu +x'e bakar, tekerlekli kundak. Köken dingilin altı, zemin; namlu ağzı (1.2, 0, 1.02)."""
    br, w, w2, ir = mat("#e8b93a", .35, 0, .3), mat("#4f6a52"), mat("#3f5643"), mat("#3a3a40", .5, 0, .15); r = [(0, -.72), (.035, -.7), (.045, -.66), (.03, -.61), (.12, -.585), (.165, -.55), (.165, -.5), (.15, -.47), (.145, -.2), (.16, -.19), (.16, -.14), (.138, -.12), (.125, .35), (.138, .36), (.138, .4), (.118, .42), (.1, .95), (.108, .97), (.14, 1.05), (.14, 1.1), (.07, 1.11), (.066, .6), (0, .6)]
    lathe(r, br, (.1, 0, .9), (0, PI / 2 - .1, 0), 48); tube([(.1, -.27, .9), (.1, .27, .9)], .045, br, 16, smooth=False)
    for s in (-1, 1): prism([(-.55, .62), (.38, .7), (.4, .86), (.2, .88), (.1, .82), (-.05, .88), (-.6, .8)], .07, w, (0, s * .2, 0), b=.01); tasi(araba_tekeri, Matrix.Translation((0, s * .62, .64)) @ Matrix.Scale(1.28, 4)); [bolt((x, s * .237 if s > 0 else -.237, .76), ir, .02) for x in (-.4, -.1, .28)]
    tube([(0, -.72, .64), (0, .72, .64)], .05, ir, 14, smooth=False); rbox((.16, .9, .16), (0, 0, .64), w2, .02); loft([[(x, -b, z - c), (x, b, z - c), (x, b, z + c), (x, -b, z + c)] for x, b, c, z in ((-.3, .17, .1, .68), (-1.1, .12, .09, .38), (-1.9, .09, .07, .09))], w, crease=40); ring(.07, .014, ir, (-1.95, 0, .12), (PI / 2, 0, 0), 24, 8); tube([(-.48, 0, .6), (-.48, 0, .86)], .02, ir, 10, smooth=False)
    for i, (x, y) in enumerate(((.55, -.95), (.68, -.95), (.615, -.85))): ball(.065, (x, y, .065), ir, sub=3)
    ball(.065, (.615, -.91, .17), ir, sub=3)
def savas_gemisi():
    """Üç direkli savaş gemisi, 11 birim boy; pruvası +x. Yelkenler kumaş benzetiminden (kumas/yelken.npy). Köken su hattının ortası."""
    bk, wh, w, w2, se, ip, dk, ir = mat("#2a2624"), mat("#e6dcc2"), mat("#8a5a34"), mat("#6e4628"), mat("#e9e0c8", .92, 0, 0, 0, 1), mat("#3a2f28"), mat("#14100f"), mat("#3a3a40", .5, 0, .15); K = _np.load(HERE / "kumas" / "yelken.npy")
    gen = lambda u: .95 * max(.02, 1 - max(0, (u - .62) / .38) ** 2.2) * (1 - .22 * max(0, (.18 - u) / .18)); ust = lambda u: 1.12 + .42 * max(0, .3 - u) ** 1.2 * 2 + .5 * max(0, u - .7) ** 1.6
    def kesit(u, a, b):      # bordadan iki yükseklik oranı arasında şerit
        x = -5 + 10 * u; B, H = gen(u), ust(u); return [(x + .35 * max(0, u - .8) * 5 * v, B * (.72 + .34 * math.sin(min(1, v * 1.5 + .25) * PI * .62)) * (1 - .1 * v), -.35 + (H + .35) * v) for v in [a + (b - a) * i / 8 for i in range(9)]]
    for s in (-1, 1):
        for a, b, m in ((0, .42, bk), (.42, .56, wh), (.56, .66, bk), (.66, .8, wh), (.8, 1, bk)):
            bm = bmesh.new(); R = [[bm.verts.new((x, s * y, z)) for x, y, z in kesit(i / 60, a, b)] for i in range(61)]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(8)]; ob(fix(bm), m, crease=60)
        for v, n in ((.49, 15), (.73, 14)):
            for i in range(n): u = .1 + .74 * i / (n - 1); x, y, z = kesit(u, v, v + .01)[0]; rbox((.2, .05, .15), (x, s * (y + .005), z), dk, .01); lathe([(0, 0), (.035, 0), (.03, .22), (.04, .24), (0, .24)], ir, (x, s * y, z), (-s * PI / 2, 0, 0), 12); rbox((.22, .02, .03), (x, s * (y + .05), z + .1), bk, .004)
        tube([(x, s * y * 1.01, z + .02) for x, y, z in [kesit(i / 20, .99, 1)[-1] for i in range(21)]], .035, w, 8)
    bm = bmesh.new(); R = [[bm.verts.new((kesit(i / 40, .9, 1)[0][0], q * gen(i / 40) * .95, ust(i / 40) - .18)) for q in (-1, 0, 1)] for i in range(41)]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(2)]; ob(fix(bm), w, crease=180); rbox((.1, 1.3, 1.3), (-5, 0, .75), bk, .04); [rbox((.03, .2, .24), (-5.06, -.45 + i * .3, .95), wh, .01) for i in range(4)]
    tube([(4.9, 0, 1.3), (7.1, 0, 2.15)], .07, w, 12, smooth=False)
    for X, k in ((2.7, .94), (-.25, 1.08), (-3.1, .8)):
        lathe([(0, 0), (.13 * k, 0), (.1 * k, 4 * k), (.05 * k, 6.6 * k), (.02, 7.3 * k), (0, 7.3 * k)], w, (X, 0, .9), seg=16); lathe([(0, 0), (.26, 0), (.3, .06), (0, .06)], w2, (X, 0, .9 + 2.75 * k), seg=20)
        for z, W, Hh in ((2.72, 1.62, 1.72), (4.72, 1.3, 1.75), (6.25, .95, 1.3)):
            z, W, Hh = .9 + z * k, W * k, Hh * k; tube([(X + .1, -W * 1.06, z), (X + .1, 0, z + .01), (X + .1, W * 1.06, z)], .035, w2, 8, smooth=False); orgu(K, se, lambda p: (X + .14 - float(p[1]) * 1.5 * k, float(p[0]) * W * (1 + .12 * (1 - float(p[2]) / 1.5)), z - Hh + float(p[2]) / 1.5 * Hh)); [tube([(X + .1, s * W, z), (X, 0, z + .5 * k)], .007, ip, 4, smooth=False) for s in (-1, 1)]
        for s in (-1, 1):
            [tube([(X - .25 - q * .16, s * gen((X + 5) / 10) * .98, 1.15), (X, 0, .9 + 2.75 * k)], .011, ip, 4, smooth=False) for q in range(5)]; [tube([(X - .25 - .64 * (1 - t), s * gen((X + 5) / 10) * .98 * (1 - t), 1.15 + (2.5 * k) * t), (X - .25 * (1 - t), s * gen((X + 5) / 10) * .98 * (1 - t), 1.15 + 2.5 * k * t)], .007, ip, 4, smooth=False) for t in [i / 13 for i in range(1, 12)]]
    for a, b in (((7.0, 0, 2.12), (2.7, 0, 5.4)), ((6.2, 0, 1.8), (2.7, 0, 3.6)), ((2.7, 0, 7.4), (7.1, 0, 2.15)), ((-.25, 0, 8.2), (2.7, 0, 5.2)), ((-3.1, 0, 6.2), (-.25, 0, 4.2)), ((-5, 0, 1.6), (-3.1, 0, 6.5))): tube([a, b], .011, ip, 4, smooth=False)
    for i, (a, b, c) in enumerate((((3.1, 0, 4.0), (6.7, 0, 2.02), (3.5, 0, 2.1)), ((3.1, 0, 5.5), (7.05, 0, 2.2), (4.2, 0, 3.0)))):      # flok yelkenleri
        a, b, c = V(a), V(b), V(c); n = 14; bm = bmesh.new(); R = [[bm.verts.new(a.lerp(b, u) * (1 - v) + a.lerp(c, u) * v + V((0, -.45 * math.sin(PI * u) * math.sin(PI * v) - .02, 0))) for v in [j / n for j in range(n + 1)]] for u in [j / n + 1e-3 for j in range(n + 1)]]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(R, R[1:]) for j in range(n)]; ob(fix(bm), se, crease=180)
def guverte():
    """Savaş gemisinin güvertesi: tahta döşeme, küpeşte, direk, çarmıh, halatlar, arkada deniz ve adalar. Köken güvertenin ortası, yüzey 0."""
    w, w2, wh, bk, ip, ir, br, de, hl, hl2 = mat("#b08a5c"), mat("#6e4628"), mat("#e6dcc2"), mat("#2a2624"), mat("#cdb488"), mat("#3a3a40", .5, 0, .15), mat("#e8b93a", .35, 0, .3), mat("#2f5f74"), mat("#5f7f6a"), mat("#8aa0aa"); rnd = random.Random(64); nz = lambda x, k, s: noise.noise(V((x * k, s, 0)))
    rbox((11.4, 8, .06), (0, -1.9, -.1), mat("#2a2624"), 0)
    for j in range(54):
        x = -5.5 - rnd.uniform(0, 2); y = 2.1 - j * .15
        while x < 5.5: L = rnd.uniform(2, 3.4); rbox((L - .006, .142, .05), (x + L / 2, y, -.025), w, .004, seg=1); [bolt((x + q, y, 0), w2, .008, 'z') for q in (.07, L - .07)]; x += L
    rbox((11.5, .1, .92), (0, 2.22, .46), wh, .01); rbox((11.6, .34, .1), (0, 2.2, .98), w2, .03); rbox((11.5, .14, .12), (0, 2.16, .1), bk, .015); rbox((11.5, .06, .05), (0, 2.16, .66), bk, .01)
    for i in range(9): x = -5 + i * 1.25; rbox((.12, .12, .9), (x, 2.13, .46), wh, .015)
    for i in range(14): x = -1.9 + i * .1; lathe([(0, 0), (.014, 0), (.012, .1), (.022, .14), (.02, .2), (0, .21)], w2, (x, 2.02, 1.0), seg=10)      # armadora çelikleri
    lathe([(0, 0), (.24, 0), (.235, 1), (.225, 7), (0, 7)], w, (-1.55, 1.25, 0), seg=40); [ring(.235, .03, ir, (-1.55, 1.25, z), (0, 0, 0), 40, 10) for z in (.35, 1.25, 2.3, 3.3)]; [ring(.25, .02, ip, (-1.55, 1.25, 1.55 + i * .038), (0, 0, 0), 40, 8) for i in range(7)]; lathe([(.24, 0), (.36, 0), (.36, .12), (.3, .16), (.24, .16)], w2, (-1.55, 1.25, 0), seg=40)
    for q in range(6): tube([(1.3 + q * .34, 2.24, 1.0), (.3 + q * .05, 1.7, 7.4)], .02, ip, 8, smooth=False); ball(.06, (1.3 + q * .34, 2.24, 1.1), w2, (1, .6, 1.2), 2)
    for i in range(1, 13): t = i * .34 / 6.4; a, b = V((1.3, 2.24, 1.0)).lerp(V((.3, 1.7, 7.4)), t), V((3.0, 2.24, 1.0)).lerp(V((.55, 1.7, 7.4)), t); tube([a, a.lerp(b, .5) + V((0, 0, -.02)), b], .011, ip, 6)
    for x, y in ((.9, 1.75), (-3.1, 1.7)): [ring(.2 - .012 * (i % 3), .024, ip, (x, y, .03 + i * .04), (0, 0, i), 34, 8) for i in range(5)]
    alan = lambda x0, x1, nx, P, m: loft([[(x0 + (x1 - x0) * i / nx, y, z) for y, z in P(x0 + (x1 - x0) * i / nx)] for i in range(nx + 1)], m, caps=False, crease=180); rbox((900, 600, .1), (0, 304, -3.2), de, 0)
    alan(-90, 20, 110, lambda x: [(88, -4), (92, -3.2 + (3.5 + 4.5 * nz(x, .05, 2) + 1.2 * nz(x, .3, 5)) * min(1, (20 - x) / 30, (x + 90) / 20)), (110, -4)], hl); alan(-260, 260, 160, lambda x: [(250, -6), (262, 12 + 18 * nz(x, .014, 4) + 4 * nz(x, .08, 7)), (300, -6)], hl2)
    lathe([(0, 0), (.2, 0), (.23, .2), (.2, .42), (.17, .42), (.17, .36), (0, .36)], w2, (3.4, 1.7, 0), seg=28); [ring(.216, .012, ir, (3.4, 1.7, z), (0, 0, 0), 30, 8) for z in (.1, .32)]
# ------------------------------------------------------------------ çağrı merkezi ve ev (film: ilk-gun-cagri-merkezi)
def _kivrim(pts, R, tur, r, m, n=14):
    """Spiral telefon kablosu: pts yolu boyunca R yarıçaplı, tur kadar sarım."""
    P = [V(p) for p in pts]; L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
    def yer(s):
        i = max(0, min(len(P) - 2, next((k for k in range(len(L) - 1) if L[k + 1] >= s), len(P) - 2))); return P[i].lerp(P[i + 1], (s - L[i]) / max(1e-6, L[i + 1] - L[i])), (P[i + 1] - P[i]).normalized()
    Q = []
    for k in range(tur * n + 1):
        c, d = yer(L[-1] * k / (tur * n)); u = d.cross(V((0, 1, .01))).normalized(); w = d.cross(u); a = 2 * PI * k / n; Q.append(tuple(c + (u * math.cos(a) + w * math.sin(a)) * R))
    tube(Q, r, m, 6, smooth=False)
def telefon():
    """Masa telefonu, ahizesiz; köken dibi, 0.26 x 0.24, yüzü -y. Yatak üstü 0.085."""
    k, k2, g, s, l, w = mat("#c8402f", .3), mat("#8f2a20", .4), mat("#f4ecd6", .4), mat("#2f3338"), mat("#8fc8a0", .9, 0, 0, 1.2), mat("#d8dde0", .3, 0, .3)
    loft([[(x * sx, y, z) for x, y, z in P] for sx, P in ()] or [[(-.13, -.12, 0), (.13, -.12, 0), (.13, .12, 0), (-.13, .12, 0)], [(-.13, -.12, .028), (.13, -.12, .028), (.13, .12, .07), (-.13, .12, .07)], [(-.12, -.108, .036), (.12, -.108, .036), (.12, .108, .078), (-.12, .108, .078)]], k)
    eg = .175
    for i in range(3):
        for j in range(4): x, y = .0 + i * .036, -.075 + j * .034; rbox((.027, .024, .014), (x, y, .046 + (y + .108) * eg), g, .004, (eg, 0, 0)); rbox((.009, .010, .002), (x, y, .0535 + (y + .108) * eg), s, .0008, (eg, 0, 0))
    rbox((.108, .034, .01), (.036, .078, .078), s, .004, (eg, 0, 0)); rbox((.094, .024, .004), (.036, .0775, .0835), l, .002, (eg, 0, 0))
    for y in (-.07, .07): rbox((.06, .05, .022), (-.082, y, .056 + (y + .108) * eg), k2, .010, (eg, 0, 0))
    for i in range(3): bolt((.112, -.06 + i * .03, .049 + i * .005), w if i else mat("#e8b93a", .35, 0, .3), .006, 'z')
    tube([(-.12, .115, .03), (-.16, .16, .008), (-.1, .24, .006), (.05, .28, .006)], .004, s, 6)
def _ahize():
    k, k2, s = mat("#c8402f", .3), mat("#8f2a20", .4), mat("#2f3338"); R = []
    for i in range(25):
        u = i / 24 * 2 - 1; z = u * .105; b = .020 - .020 * (1 - u * u); w = .021 + .010 * abs(u) ** 5; d = .013 + .006 * abs(u) ** 5; R.append([(-b + .018 + d * math.cos(a) * (abs(math.cos(a)) ** -.25 if abs(math.cos(a)) > .01 else 1), w * math.sin(a), z) for a in [2 * PI * j / 20 for j in range(20)]])
    loft(R, k, crease=60)
    for q in (-1, 1): lathe([(0, .0), (.030, 0), (.034, .006), (.034, .020), (.029, .027), (0, .027)], k, (.012, 0, q * .094), (0, -PI / 2, 0), 32); lathe([(0, .026), (.024, .026), (.024, .030), (0, .030)], k2, (.012, 0, q * .094), (0, -PI / 2, 0), 32); [bolt((-.0185, .012 * math.cos(a), q * .094 + .012 * math.sin(a)), s, .0028) for a in [i * PI / 3 for i in range(6)]]
def ahize():
    """Telefon ahizesi, ortası köken, boyu z yönünde 0.23, kulaklık yukarıda, iç yüzü -x; altında 0.75 m spiral kablo (ucu masanın arkasına iner)."""
    _ahize(); _kivrim([(.014, 0, -.118), (.016, .004, -.16), (.03, .012, -.28), (.05, .03, -.45), (.06, .05, -.75)], .0085, 34, .0026, mat("#2f3338"))
def ahize_sade():
    """Kablosuz ahize gövdesi, ortası köken, kulaklık yukarıda, iç yüzü -x. Kablosu sahnede ilkgun.h `kablo` ile telefona gerçekten bağlanır."""
    _ahize(); tube([(.014, 0, -.112), (.014, 0, -.124)], .0062, mat("#2f3338"), 10, smooth=False)
def ahize_ev():
    """Ahize, kablosu yana ve aşağı sarkıp telefon sehpasına uzanır (ev sahnesi, ahize 180 derece çevrili)."""
    _ahize(); _kivrim([(.014, 0, -.118), (.03, -.015, -.20), (.08, -.05, -.36), (.18, -.12, -.52), (.29, -.20, -.60), (.385, -.26, -.565)], .0085, 36, .0026, mat("#2f3338"))
def ahize_yatik():
    """Masaya yatırılmış ahize, boyu x yönünde, iç yüzü aşağı; kablosu masada kıvrılır. Köken altı."""
    once = set(bpy.data.objects); _ahize(); R = Matrix.Translation((0, 0, .036)) @ Matrix.Rotation(-PI / 2, 4, 'Y')
    for o in [o for o in bpy.data.objects if o not in once]: o.matrix_basis = R @ o.matrix_basis
    _kivrim([(.118, 0, .03), (.16, .01, .013), (.22, .05, .012), (.25, .11, .012), (.32, .14, .012)], .0085, 16, .0026, mat("#2f3338"))
def telefon_kapali():
    """Ahizesi yerinde duran masa telefonu; köken telefonun dibi."""
    telefon_yatak(); ahize_yatakta()
def ahize_yatakta():
    """Yatağında duran ahize; kökeni telefonun dibi. Çalan telefonda yalnız bu oynar, gövde masada sabit kalır."""
    once = set(bpy.data.objects); _ahize(); R = Matrix.Translation((-.082, -.002, .125)) @ Matrix.Rotation(.175, 4, 'X') @ Matrix.Rotation(PI / 2, 4, 'X') @ Matrix.Rotation(PI / 2, 4, 'Z')
    for o in [o for o in bpy.data.objects if o not in once]: o.matrix_basis = R @ o.matrix_basis
def telefon_yatak():
    """Ahizesi ayrı çizilen masa telefonu, kablosu takılı; köken dibi."""
    telefon(); _kivrim([(-.085, -.125, .095), (-.10, -.165, .05), (-.17, -.17, .014), (-.21, -.10, .012), (-.20, .02, .012), (-.13, .09, .02)], .0085, 24, .0026, mat("#2f3338"))
def mudur_masasi(): cagri_masasi(False)     # çağrı masası, ekransız
def cagri_masasi(ekran=True):
    """Çağrı merkezi masası 1.5 x 0.72, üstü 0.74; ön yüzü kumaş perde (-y). Köken: ön kenarın dibi; masa arkaya (+y) uzar. Ekran sağda, arkası kameraya."""
    t, e, st, f, f2, dk, g, sc, w = mat("#d8b07a", .4), mat("#a8804c"), mat("#4f5660", .4), mat("#3f7f9a"), mat("#2f6278"), mat("#2f3338"), mat("#c9ced2", .35, 0, .3), mat("#f2c43a"), mat("#f4ecd6")
    rbox((1.5, .72, .032), (0, .36, .724), t, .008); rbox((1.504, .012, .034), (0, .002, .724), e, .004)
    for s in (-1, 1): rbox((.05, .6, .03), (s * .69, .38, .69), st, .006); rbox((.05, .05, .68), (s * .69, .36, .35), st, .01); rbox((.07, .62, .035), (s * .69, .37, .018), st, .012); [lathe([(0, 0), (.02, 0), (.02, .012), (0, .012)], dk, (s * .69, y, -.0), seg=16) for y in (.1, .64)]
    rbox((1.34, .03, .42), (0, .05, .47), f, .012, seg=3); rbox((1.36, .034, .014), (0, .05, .68), st, .004); rbox((1.36, .034, .014), (0, .05, .257), st, .004); [tube([(-.66 + i * .22, .034, .27), (-.66 + i * .22, .034, .67)], .0025, f2, 4, smooth=False) for i in range(1, 6)]
    if ekran:
        a = .5; c, s_ = math.cos(a), math.sin(a); E = lambda x, y, z: (.50 + x * c - y * s_, .36 + x * s_ + y * c, z)     # ekran
        rbox((.5, .022, .31), E(0, 0, 1.02), dk, .01, (0, 0, a)); rbox((.34, .03, .2), E(0, -.02, 1.0), dk, .02, (0, 0, a), seg=4); rbox((.05, .02, .22), E(0, -.045, .87), g, .006, (0, 0, a)); rbox((.22, .16, .012), E(0, -.03, .746), g, .006, (0, 0, a)); [rbox((.22, .004, .005), E(0, -.036, .955 + i * .014), st, .001, (0, 0, a)) for i in range(4)]
        rbox((.09, .002, .09), E(-.15, -.0125, 1.1), sc, .001, (0, .12, a)); rbox((.08, .002, .08), E(.17, -.0125, .94), mat("#e9a0a0"), .001, (0, -.15, a))
    if ekran: rbox((.36, .13, .016), (-.06, .5, .748), dk, .006); [rbox((.019, .019, .008), (-.222 + i * .0235, .456 + j * .024, .758), st, .003) for i in range(14) for j in range(5)]     # bilgisayarsız masada klavye de yok: saksı klavyenin üstüne konmasın
    for i in range(5): rbox((.21, .297, .003), (-.56 + .004 * (i % 3), .24 + .003 * (i % 2), .7425 + i * .0035), w, .0005, (0, 0, .2 + .05 * (i % 3 - 1)))
    tube([(-.50, .10, .768), (-.58, .26, .765)], .0045, mat("#2f5fb0", .3), 8, smooth=False)
    lathe([(0, 0), (.036, 0), (.038, .004), (.038, .1), (.034, .1), (.034, .01), (0, .01)], st, (-.66, .52, .74), seg=32)
    for i, k in enumerate(("#d8352a", "#2f5fb0", "#f2c43a", "#4f9a5a")): x = -.67 + .008 * i; tube([(x, .52 + .006 * i, .752), (x - .03 + .02 * i, .53, .90 + .01 * i)], .004, mat(k, .35), 6, smooth=False)
def ofis_koltugu():
    """Tekerlekli ofis koltuğu, yüzü -y; oturak 0.50, sırt üstü 1.06."""
    f, f2, dk, cr = mat("#3a4650"), mat("#2b353d"), mat("#2f3338"), mat("#d8dde0", .3, 0, .3)
    for i in range(5):
        a = i * 2 * PI / 5 + .3; x, y = math.cos(a), math.sin(a); tube([(x * .03, y * .03, .12), (x * .18, y * .18, .105), (x * .28, y * .28, .075)], .017, cr, 10); tube([(x * .28, y * .28, .08), (x * .28, y * .28, .055)], .009, dk, 8, smooth=False); [lathe([(0, 0), (.027, 0), (.030, .005), (.030, .014), (.027, .019), (0, .019)], dk, (x * .28 - y * q, y * .28 + x * q, .030), (PI / 2, 0, a), 24) for q in (-.016, .016 + .004)]
    lathe([(0, .09), (.04, .09), (.04, .2), (.028, .21), (.028, .4), (0, .4)], dk, seg=32); lathe([(.0285, .24), (.0285, .36)], cr, seg=32); rbox((.24, .22, .035), (0, 0, .415), dk, .012)
    pillow((.52, .5, .13), (0, -.01, .475), f, .35, wr=.006); rbox((.5, .48, .03), (0, -.01, .44), dk, .014)
    tube([(0, .18, .42), (0, .30, .46), (0, .31, .62), (0, .275, .78)], .018, dk, 10); pillow((.46, .52, .09), (0, .245, .81), f, .35, (PI / 2 - .12, 0, 0), .005, 4); rbox((.42, .03, .46), (0, .285, .81), dk, .014, (-.12, 0, 0))
    for s in (-1, 1): tube([(s * .2, .02, .43), (s * .31, .02, .45), (s * .315, .02, .6), (s * .315, .0, .66)], .012, dk, 10); rbox((.07, .27, .03), (s * .315, -.01, .675), f2, .013, seg=4)
def cicek():
    """Filmin yıldızı: terakota saksıda kırmızı sardunya, 0.46 m; köken dibi."""
    t, t2, s, G, st, R_, y = mat("#c8623a"), mat("#a84e2c"), mat("#4a3424"), [mat("#4f9a3a", .92, 0, 0, 0, 1), mat("#3f8230", .92, 0, 0, 0, 1)], mat("#6fa84a"), [mat("#e0302a", .92, 0, 0, 0, 1), mat("#c8221f", .92, 0, 0, 0, 1)], mat("#f2c43a"); rnd = random.Random(8)
    lathe([(0, 0), (.070, 0), (.073, .006), (.098, .125), (.108, .128), (.111, .165), (.101, .168), (.094, .142), (0, .142)], t, seg=56); lathe([(.0825, .050), (.0855, .054), (.0875, .062), (.0855, .063)], t2, seg=56); lathe([(0, .0), (.10, 0), (.118, .012), (.121, .022), (.114, .022), (.10, .008), (0, .008)], t2, (0, 0, -.001), seg=56); ball(.095, (0, 0, .146), s, (1, 1, .12), 4, .25, 9)
    def yaprak(p, n, r, m):
        n = V(n).normalized(); u = n.cross(V((0, 0, 1)) if abs(n.z) < .95 else V((1, 0, 0))).normalized(); w = n.cross(u); bm = bmesh.new(); c0 = bm.verts.new(V(p)); H = []; N = 40
        for k in (.5, 1.):
            row = []
            for i in range(N): a = .25 + (2 * PI - .5) * i / (N - 1); q = r * k * (1 + .07 * math.cos(7 * a) * k) * (1 - .15 * math.cos(a) * 0); row.append(bm.verts.new(V(p) + u * math.cos(a) * q + w * math.sin(a) * q + n * (.22 * r * k * k + .05 * r * math.sin(7 * a) * k)))
            H.append(row)
        [bm.faces.new((c0, H[0][i], H[0][i + 1])) for i in range(N - 1)]; [bm.faces.new((H[0][i], H[1][i], H[1][i + 1], H[0][i + 1])) for i in range(N - 1)]; ob(fix(bm), m, crease=180)
    for i in range(30):
        a = i * 2.4 + .2; h = .18 + .15 * ((i * 7) % 11) / 11; q = .05 + .105 * (1 - ((i * 7) % 11) / 16); p = (math.cos(a) * q, math.sin(a) * q, h); tube([(math.cos(a) * .015, math.sin(a) * .015, .145), (p[0] * .5, p[1] * .5, h * .72 + .04), p], .0026, st, 6); yaprak(p, (math.cos(a) * .8, math.sin(a) * .8, .75), rnd.uniform(.036, .05), G[i % 2])
    for bx, by, bz, br in ((-.045, -.02, .405, .052), (.058, -.03, .375, .046), (.01, .05, .43, .046), (.005, -.07, .33, .036)):
        tube([(bx * .2, by * .2, .15), (bx * .6, by * .6, .3), (bx, by, bz - br * .6)], .0036, st, 8)
        for k in range(26):
            z = 1 - 2 * (k + .5) / 32; a = k * 2.4; rr = math.sqrt(max(0, 1 - z * z)); n = V((rr * math.cos(a), rr * math.sin(a), z)); c = V((bx, by, bz)) + n * br * .8; u = n.cross(V((.3, .1, 1))).normalized(); w = n.cross(u); tube([(bx, by, bz - br * .5), tuple(c)], .0011, st, 4, smooth=False)
            for j in range(5): b = j * 2 * PI / 5 + k; d = u * math.cos(b) + w * math.sin(b); bm = bmesh.new(); e = n.cross(d); L = .0165; Q = [c + d * L * v + e * L * .55 * math.sin(PI * min(1, v * .92 + .05)) ** .7 * q + n * (.006 * v - .003 * abs(q)) for v in (0, .35, .7, 1) for q in (-1, 0, 1)]; VV = [bm.verts.new(x) for x in Q]; [bm.faces.new((VV[r * 3 + q], VV[r * 3 + q + 1], VV[r * 3 + q + 4], VV[r * 3 + q + 3])) for r in range(3) for q in range(2)]; ob(fix(bm), R_[k % 2], crease=180)
            ball(.0028, tuple(c + n * .002), y, sub=1)
def sulama_kabi():
    """Galvaniz sulama kabı, emziği -x; tutma noktası köken (üst sap)."""
    c, c2, br = mat("#6fa8a0", .35), mat("#4f857e", .4), mat("#e8b93a", .35, 0, .3); z0 = -.27
    lathe([(0, 0), (.095, 0), (.098, .006), (.098, .17), (.092, .176), (.090, .168), (.090, .012), (0, .012)], c, (0, 0, z0), seg=56); [ring(.0985, .004, c2, (0, 0, z0 + h), seg=56) for h in (.02, .085, .168)]
    lathe([(0, 0), (.086, 0), (.086, .004), (0, .004)], mat("#3f7fa8", .1), (0, 0, z0 + .135), seg=40); tube([(-.085, 0, z0 + .04), (-.17, 0, z0 + .10), (-.25, 0, z0 + .215)], .013, c, 12); lathe([(.011, 0), (.030, .028), (.031, .034), (0, .038)], br, (-.25, 0, z0 + .215), (0, -.62, 0), 32)
    tube([(-.065, 0, z0 + .172), (-.07, 0, -.03), (0, 0, 0), (.07, 0, -.03), (.065, 0, z0 + .172)], .008, c2, 10); tube([(.092, 0, z0 + .15), (.16, 0, z0 + .14), (.155, 0, z0 + .05), (.092, 0, z0 + .03)], .007, c2, 10)
def cerceve():
    """Yaldızlı fotoğraf çerçevesi, içi 0.40 x 0.50, ortası köken, duvar arkada; fotoğraf yüzü y = -0.006."""
    g, g2, b = mat("#e8b93a", .35, 0, .3), mat("#a87f28", .4, 0, .3), mat("#f4ecd6")
    rbox((.44, .012, .54), (0, .012, 0), mat("#4a3424"), .002); rbox((.42, .006, .52), (0, .0, 0), b, .001)
    for s in (-1, 1): rbox((.045, .034, .59), (s * .2225, -.006, 0), g, .012, seg=4); rbox((.49, .034, .045), (0, -.006, s * .2725), g, .012, seg=4); tube([(s * .202, -.02, -.25), (s * .202, -.02, .25)], .004, g2, 8, smooth=False); tube([(-.2, -.02, s * .252), (.2, -.02, s * .252)], .004, g2, 8, smooth=False)
    for s in (-1, 1):
        for q in (-1, 1): ball(.020, (s * .2225, -.018, q * .2725), g, (1, .6, 1), 3); [ball(.010, (s * .2225 - s * k * .022 * (1 - o), -.018, q * .2725 - q * k * .022 * o), g, (1, .6, 1), 2) for k in (1, 2) for o in (0, 1)]
    rbox((.20, .01, .045), (0, -.026, -.2725), g2, .004); rbox((.18, .004, .032), (0, -.032, -.2725), b, .002)
def zemin_hali():
    """Karo halı 9.6 x 8.6 m, üstü y = 0. #5a6a78 / #50606e karolar."""
    a, b, c, g = mat("#5a6a78"), mat("#50606e"), mat("#c98a4a"), mat("#3a444e"); rnd = random.Random(2); rbox((9.7, 8.7, .05), (0, -2.1, -.0285), g, 0); q = .6
    for i in range(16):
        for j in range(15): rbox((q - .003, q - .003, .02), (-4.5 + i * q, 1.9 - j * q, -.0102 - rnd.uniform(0, .0006)), c if (i * 5 + j * 3) % 13 == 0 else (a, b)[(i + j) % 2], .003, seg=1)
def su_sebili():
    """Damacanalı su sebili, 1.35 m; yüzü -y, köken dibi."""
    w, g, b, bw, dk, r = mat("#e8e6e0", .35), mat("#b9bcc0", .4), mat("#a8d0e8", .05), mat("#5f9fd0", .1), mat("#2f3338"), mat("#d8352a", .35)
    rbox((.32, .32, .92), (0, 0, .47), w, .03, seg=4); rbox((.27, .02, .2), (0, -.155, .68), g, .012); rbox((.25, .1, .02), (0, -.19, .575), g, .008); [rbox((.22, .008, .006), (0, -.16 - i * .012, .587), dk, .002) for i in range(6)]
    for s, m in ((-1, r), (1, bw)): lathe([(0, 0), (.018, 0), (.018, .045), (0, .045)], m, (s * .06, -.165, .73), (PI / 2, 0, 0), 20); tube([(s * .06, -.19, .72), (s * .06, -.195, .69)], .009, g, 8, smooth=False)
    rbox((.24, .006, .36), (0, -.162, .30), g, .006); lathe([(0, .93), (.10, .93), (.12, .95), (.07, .97), (0, .97)], g, seg=40)
    lathe([(.045, .965), (.05, .99), (.125, 1.045), (.135, 1.07), (.135, 1.13), (.129, 1.14), (.129, 1.16), (.135, 1.17), (.135, 1.24), (.129, 1.25), (.129, 1.27), (.135, 1.28), (.135, 1.34), (.12, 1.37), (0, 1.375)], b, seg=48); lathe([(0, .98), (.046, .99), (.12, 1.046), (.129, 1.07), (.129, 1.255), (0, 1.255)], bw, seg=40)
    for i in range(3): lathe([(.0, 0), (.026, 0), (.034, .075), (.035, .077), (.032, .077), (.025, .004), (0, .004)], mat("#f4ecd6"), (.19, -.06, .62 + i * .02), seg=24)
    rbox((.07, .09, .012), (.185, -.06, .61), g, .004)
def bolme_sirasi():
    """Arka sıra: 4.4 m uzunluğunda kumaş ofis bölmesi, 1.35 m; iğneli notlar, arkasında iki ekran tepesi. Köken dip ortası, yüzü -y."""
    f, f2, p, dk = mat("#8fa8a8"), mat("#7a9494"), mat("#d8dde0", .35), mat("#2f3338"); rnd = random.Random(5)
    for i in range(4):
        x = -1.65 + i * 1.1; rbox((1.05, .05, 1.13), (x, 0, .72), f if i % 2 else f2, .016, seg=3); [rbox((.03, .062, 1.3), (x + s * .535, 0, .68), p, .006) for s in (-1, 1)]; rbox((1.08, .062, .03), (x, 0, 1.3), p, .006); rbox((1.08, .062, .05), (x, 0, .14), p, .006); [rbox((.10, .16, .02), (x + s * .5, 0, .012), p, .006) for s in (-1, 1)]
        for k in range(4): a = rnd.uniform(-.15, .15); q = (x + rnd.uniform(-.38, .38), -.0285, rnd.uniform(.78, 1.16)); rbox((.12, .002, .12 if k % 2 else .15), q, mat(("#f2c43a", "#f4ecd6", "#a8d0d8", "#e9a0a0")[k]), .0005, (0, a, 0)); bolt((q[0], -.031, q[2] + .05), mat(("#d8352a", "#2f5fb0")[k % 2], .35), .007)
def modem():
    """İnternet modemi, iki antenli; köken dibi, 0.24 m. #4f9a5a! ile ışıkları yanar."""
    w, dk, l = mat("#f0ece2", .3), mat("#2f3338"), mat("#7a2a24"); rbox((.24, .15, .035), (0, 0, .024), w, .014, seg=4); rbox((.20, .006, .012), (0, -.074, .024), dk, .002); [rbox((.010, .004, .005), (-.07 + i * .028, -.078, .024), l, .001) for i in range(6)]
    for i in range(7): rbox((.10, .004, .002), (0, -.03 + i * .012, .042), dk, .0008)
    for s in (-1, 1): lathe([(0, 0), (.010, 0), (.010, .025), (.006, .03), (.005, .17), (0, .172)], dk, (s * .09, .07, .03), (-.12, s * .14, 0), 16); lathe([(0, 0), (.008, 0), (.008, .005), (0, .005)], dk, (s * .09, -.05, .0), seg=12)
def priz():
    """Duvar prizi, ortası köken, yüzü -y, 0.10 m."""
    w, w2, br = mat("#f4f0e6", .3), mat("#ddd6c6", .35), mat("#e8b93a", .35, 0, .3); rbox((.105, .014, .105), (0, 0, 0), w, .008, seg=4); rbox((.078, .006, .078), (0, -.008, 0), w2, .006); lathe([(.030, 0), (.031, .006), (.027, .006), (.026, -.004), (0, -.004)], w, (0, -.008, 0), (PI / 2, 0, 0), 48); [lathe([(0, 0), (.0036, 0), (.0036, .0006), (0, .0006)], mat("#2f3338"), (s * .0105, -.0112, 0), (PI / 2, 0, 0), 12) for s in (-1, 1)]; [rbox((.005, .004, .010), (0, -.010, s * .025), br, .001) for s in (-1, 1)]
def fis():
    """Elektrik fişi, pimleri +y; köken gövde ortası, kablosu aşağı sarkar."""
    k, k2, br = mat("#2f3338", .4), mat("#454c54", .4), mat("#d8dde0", .3, 0, .3); lathe([(0, -.030), (.014, -.030), (.022, -.020), (.0265, .0), (.0265, .018), (0, .018)], k, (0, 0, 0), (-PI / 2, 0, 0), 40); [ring(.0262 - .002 * i, .0016, k2, (0, -.002 - i * .007, 0), (PI / 2, 0, 0), 40, 8) for i in range(3)]
    for s in (-1, 1): lathe([(0, 0), (.0026, 0), (.0026, .018), (.0015, .020), (0, .020)], br, (s * .0105, .018, 0), (-PI / 2, 0, 0), 12)
    tube([(0, -.028, 0), (0, -.045, -.004), (.004, -.055, -.03), (.015, -.05, -.10), (.02, -.04, -.20), (.05, -.03, -.30)], .0042, k, 8)
def fis_ucu():
    """Elektrik fişi, kablosuz; pimleri +y, kablo boğumu arkada (0,-.050,0) ucunda. Kablosu sahnede ilkgun.h kabloDuz() ile iki ucundan bağlanır."""
    k, k2, br = mat("#2f3338", .4), mat("#454c54", .4), mat("#d8dde0", .3, 0, .3); lathe([(0, -.030), (.014, -.030), (.022, -.020), (.0265, .0), (.0265, .018), (0, .018)], k, (0, 0, 0), (-PI / 2, 0, 0), 40); [ring(.0262 - .002 * i, .0016, k2, (0, -.002 - i * .007, 0), (PI / 2, 0, 0), 40, 8) for i in range(3)]
    for s in (-1, 1): lathe([(0, 0), (.0026, 0), (.0026, .018), (.0015, .020), (0, .020)], br, (s * .0105, .018, 0), (-PI / 2, 0, 0), 12)
    lathe([(0, -.052), (.0048, -.052), (.0085, -.028), (0, -.028)], k, (0, 0, 0), (-PI / 2, 0, 0), 24); [ring(.0066 + .0009 * i, .0011, k2, (0, -.046 + i * .0055, 0), (PI / 2, 0, 0), 24, 6) for i in range(4)]
def berjer():
    """Kulaklı berjer koltuk, çiçek düğmeli, yüzü -y; oturak 0.46, sırt 1.12. #b8674a döşeme."""
    f, f2, w, b = mat("#c98a6a"), mat("#a86a4c"), mat("#7a4528"), mat("#8f5238")
    for x in (-.28, .28):
        for y in (-.27, .27): lathe([(0, 0), (.016, 0), (.026, .12), (.032, .15), (0, .15)], w, (x, y, 0), seg=20)
    rbox((.70, .66, .17), (0, 0, .225), f, .035, seg=5); pillow((.54, .58, .17), (0, -.05, .385), f, .32, wr=.008); _tufted(.60, .72, .16, (0, .27, .78), f, b, 4, 5, (-.13, 0, 0))
    for s in (-1, 1): rbox((.13, .60, .30), (s * .335, -.01, .42), f, .05, seg=5); lathe([(0, 0), (.072, 0), (.078, .012), (.078, .57), (.072, .585), (0, .585)], f, (s * .345, .285, .59), (PI / 2, 0, 0), 36); ring(.072, .005, f2, (s * .345, -.298, .59), (PI / 2, 0, 0), 36, 8); bolt((s * .345, -.300, .59), b, .014); rbox((.08, .24, .42), (s * .33, .22, .86), f, .038, (-.1, 0, s * .22), seg=5)
    tube([(-.345, -.335, .145), (.345, -.335, .145)], .006, f2, 8)
def sehpa():
    """Yuvarlak ahşap sehpa, dantel örtülü; 0.52 çap, üstü 0.56."""
    w, w2, l = mat("#8a5230"), mat("#5f3820"), mat("#f7f2e6"); lathe([(0, .525), (.24, .525), (.262, .532), (.268, .545), (.262, .556), (0, .556)], w, seg=64); lathe([(0, .50), (.05, .50), (.03, .44), (.024, .36), (.045, .30), (.050, .26), (.028, .21), (.035, .15), (0, .15)], w2, seg=36)
    for i in range(3): a = i * 2 * PI / 3 + .5; c, s = math.cos(a), math.sin(a); tube([(c * .02, s * .02, .19), (c * .12, s * .12, .15), (c * .21, s * .21, .05), (c * .245, s * .245, .015)], .018, w2, 10)
    lathe([(0, .5565), (.20, .5565), (.20, .559), (0, .559)], l, seg=72); [ring(.018, .0030, l, (.212 * math.cos(a), .212 * math.sin(a), .5578), seg=14, rs=6) for a in [i * 2 * PI / 30 for i in range(30)]]; [ring(.06 + .05 * i, .0022, l, (0, 0, .5595), seg=48, rs=6) for i in range(3)]

# ------------------------------------------------------------------ sınıf (film: ilk-gun-ogretmen)
def okul_sirasi():
    """İki kişilik okul sırası masası 1.25 x 0.44, üstü 0.70; ön yüzü ahşap panel (-y). Köken: ön kenarın dibi, masa arkaya uzar."""
    w, w2, e, st, dk, p = mat("#d09a5a"), mat("#b57f44"), mat("#8f5f30"), mat("#4f7f78", .4), mat("#2f3338"), mat("#f4ecd6")
    for i in range(3): rbox((1.25, .145, .026), (0, .075 + i * .147, .687), w if i % 2 else w2, .005, seg=3)
    rbox((1.25, .010, .030), (0, -.002, .686), e, .004); tube([(-.56, .395, .701), (.56, .395, .701)], .0045, e, 8, smooth=False); rbox((1.17, .36, .014), (0, .24, .575), w2, .004)
    for s in (-1, 1):
        x = s * .56; tube([(x, .05, .66), (x, .05, .30), (x, .07, .03)], .016, st, 12, smooth=False); tube([(x, .40, .66), (x, .40, .30), (x, .38, .03)], .016, st, 12, smooth=False); tube([(x, .02, .02), (x, .43, .02)], .018, st, 12, smooth=False); tube([(x, .05, .18), (x, .40, .18)], .011, st, 10, smooth=False); rbox((.03, .40, .03), (x, .225, .665), st, .006); [lathe([(0, 0), (.022, 0), (.022, .03), (0, .03)], dk, (x, y, 0), seg=16) for y in (.03, .42)]; tube([(x + s * .02, .12, .60), (x + s * .055, .12, .59), (x + s * .055, .12, .55), (x + s * .03, .12, .54)], .005, st, 8)
    tube([(-.56, .40, .18), (.56, .40, .18)], .011, st, 10, smooth=False)
    for i in range(3): rbox((1.08, .016, .098), (0, .045, .42 + i * .104), w if i != 1 else w2, .005)
    [bolt((s * .50, .036, .42 + i * .104), dk, .008) for s in (-1, 1) for i in range(3)]
    for x, a in ((-.30, .06), (.30, -.05)): rbox((.21, .297, .002), (x, .20, .7025), p, .0004, (0, 0, a)); [rbox((.15, .003, .0006), (x + .01, .31 - i * .024, .7040), mat("#8a94a0"), .0001, (0, 0, a)) for i in range(9)]
    rbox((.045, .022, .013), (-.10, .10, .707), mat("#e9a0a0"), .004, (0, 0, .4)); rbox((.022, .022, .013), (-.088, .105, .707), mat("#6fa0c8"), .004, (0, 0, .4))
    lathe([(0, 0), (.030, 0), (.032, .004), (.032, .085), (.028, .085), (.028, .008), (0, .008)], mat("#c8402f", .3), (.03, .36, .70), seg=28); [tube([(.03 + .010 * math.cos(k), .36 + .010 * math.sin(k), .71), (.03 + .030 * math.cos(k), .36 + .024 * math.sin(k), .84 + .01 * k)], .0038, mat(c, .35), 6, smooth=False) for k, c in enumerate(("#2f5fb0", "#f2c43a", "#4f9a5a", "#d8352a"))]
def okul_oturagi():
    """Sıranın oturağı, sırtlıklı; 1.15 m, oturak 0.42. Köken dip ortası, yüzü -y."""
    w, w2, st, dk = mat("#d09a5a"), mat("#b57f44"), mat("#4f7f78", .4), mat("#2f3338")
    for i in range(2): rbox((1.15, .145, .024), (0, -.075 + i * .15, .42), w if i else w2, .006)
    for i in range(2): rbox((1.15, .020, .09), (0, .185 + i * .012, .64 + i * .115), w2 if i else w, .006, (-.12, 0, 0))
    for s in (-1, 1): x = s * .5; tube([(x, -.13, .02), (x, -.13, .40), (x, .14, .40), (x, .205, .80)], .015, st, 12, smooth=False); tube([(x, .14, .40), (x, .17, .02)], .015, st, 12, smooth=False); tube([(x, -.13, .02), (x, .17, .02)], .012, st, 10, smooth=False)
def kara_tahta():
    """Yeşil yazı tahtası 2.5 x 1.2 (iç), ahşap çerçeveli, tebeşirli. Köken iç yüzün ortası, duvar arkada; yazı yüzü y = -0.012."""
    g, w, w2, br = mat("#2f5f4a"), mat("#9a6738"), mat("#7a4f2a"), mat("#e8b93a", .35, 0, .3); rbox((2.56, .02, 1.26), (0, 0, 0), g, .002)
    for s in (-1, 1): rbox((.075, .05, 1.37), (s * 1.285, -.01, 0), w, .012, seg=4); rbox((2.645, .05, .075), (0, -.01, s * .645), w, .012, seg=4); [bolt((s * 1.285, -.036, q * .645), br, .011) for q in (-1, 1)]
    rbox((2.3, .10, .018), (0, -.065, -.69), w2, .005); rbox((2.3, .012, .03), (0, -.112, -.68), w2, .004)
    for x, c, a in ((-.5, "#f7f2e6", .1), (-.38, "#f2c43a", -.3), (-.27, "#f7f2e6", .5), (.1, "#e9a0a0", .0)): lathe([(0, -.035), (.006, -.035), (.0065, .03), (.005, .035), (0, .035)], mat(c), (x, -.07, -.673), (0, PI / 2, a), 14)
    rbox((.16, .055, .03), (.55, -.07, -.665), w, .006); rbox((.155, .05, .014), (.55, -.07, -.672), mat("#4a4f56"), .003)
def ogretmen_masasi():
    """Çekmeceli ahşap masa 1.35 x 0.62, üstü 0.76; ön yüzü (-y) oymalı panel. Köken: ön kenarın dibi, masa arkaya uzar."""
    w, w2, w3, br = mat("#9a5f34"), mat("#7a4828"), mat("#b5763f"), mat("#e8b93a", .35, 0, .3)
    rbox((1.35, .62, .03), (0, .31, .745), w, .009, seg=4); rbox((1.29, .57, .03), (0, .31, .718), w2, .006)
    for s in (-1, 1): rbox((.36, .52, .58), (s * .44, .31, .415), w, .01); rbox((.38, .54, .05), (s * .44, .31, .105), w2, .01); [lathe([(0, 0), (.018, 0), (.028, .05), (.026, .08), (0, .08)], w2, (s * .44 + q * .14, .31 + r * .2, 0), seg=20) for q in (-1, 1) for r in (-1, 1)]; rbox((.30, .016, .50), (s * .44, .046, .415), w2, .006); rbox((.26, .018, .46), (s * .44, .041, .415), w3, .012); ball(.020, (s * .44, .034, .415), br, (1, .5, 1), 3); ring(.036, .004, br, (s * .44, .034, .415), (PI / 2, 0, 0), 28, 8)
    rbox((.54, .02, .36), (0, .09, .53), w, .006); rbox((.46, .016, .28), (0, .079, .53), w3, .010)
def kitaplar():
    """Altı kitaplık yığın, 0.30 m; köken dibi."""
    rnd = random.Random(12); z = 0
    for i, c in enumerate(("#8f2f26", "#2f5f8a", "#c9a24a", "#3f7a52", "#7a4a8a", "#c8622e")):
        W, D, H = rnd.uniform(.20, .26), rnd.uniform(.16, .19), rnd.uniform(.032, .058); a = rnd.uniform(-.16, .16); ca, sa = math.cos(a), math.sin(a); R = lambda x, y, zz: (x * ca - y * sa, x * sa + y * ca, zz); m = mat(c)
        rbox((W - .012, D - .012, H - .008), R(.004, .003, z + H / 2), mat("#f0e4c4"), .002, (0, 0, a)); [rbox((W, D, .0042), R(0, 0, z + q), m, .0015, (0, 0, a)) for q in (.0021, H - .0021)]; rbox((W, .006, H), R(0, -D / 2, z + H / 2), m, .003, (0, 0, a)); [rbox((.004, .0072, H * .96), R(s * W * .34, -D / 2, z + H / 2), mat("#e8b93a", .35, 0, .3), .001, (0, 0, a)) for s in (-1, 1)]; rbox((W * .4, .0074, H * .42), R(0, -D / 2, z + H / 2), mat("#f4ecd6"), .001, (0, 0, a)); z += H
    rbox((.018, .09, .0012), (.06, -.13, z * .52), mat("#d8352a"), .0003, (.35, 0, .1))
def ders_kitabi():
    """Dik duran kalın ders kitabı 0.24 x 0.32 x 0.065, kapağı -y; ortası köken, kapak yüzü y = -0.034."""
    c, p, k = mat("#2f5f8a"), mat("#f0e4c4"), mat("#1f4468"); rbox((.225, .054, .305), (.004, 0, 0), p, .002); [rbox((.24, .006, .32), (0, s * .030, 0), c, .003) for s in (-1, 1)]; rbox((.009, .066, .32), (-.118, 0, 0), k, .004); [rbox((.222, .0006, .303), (.0052, -.024 + i * .006, 0), mat("#cdbd98"), 0) for i in range(9)]; rbox((.020, .0012, .10), (.06, .005, -.19), mat("#d8352a"), .0003)
def kagit():
    """Kıvrık kenarlı kâğıt 0.21 x 0.297, ortası köken, yüzü -y (y = -0.001)."""
    rbox((.21, .0016, .297), (0, 0, 0), mat("#f7f2e6"), .0005, cuts=8, bend=lambda c: (c.x, c.y + .10 * max(0, abs(c.x) - .07) ** 2 + .5 * max(0, c.z - .09) ** 2, c.z))
def kalem():
    """Kurşun kalem 0.19 m, ucu aşağıda (-z); köken tutma yeri."""
    y, w, g, r, b = mat("#f2b83a", .35), mat("#e0b888"), mat("#2f3338"), mat("#e08a8a"), mat("#c9ced2", .35, 0, .3); lathe([(0, -.060), (.0008, -.060), (.0024, -.052)], g, seg=12); lathe([(.0024, -.052), (.0052, -.036)], w, seg=12); lathe([(.0052, -.036), (.0052, .105)], y, seg=6, crease=20); lathe([(.0056, .105), (.0056, .120)], b, seg=16); lathe([(.0050, .120), (.0050, .130), (.003, .133), (0, .133)], r, seg=16)
def masa_lambasi():
    """Mafsallı masa lambası, 0.44 m; köken dibi, ışığı -x yönüne ve aşağı."""
    g, g2, br, b = mat("#c8402f", .3), mat("#8f2a20", .4), mat("#d8dde0", .3, 0, .3), mat("#fff1b8", .9, 0, 0, 1.2); lathe([(0, 0), (.080, 0), (.084, .008), (.078, .020), (.02, .030), (0, .030)], g, seg=48); tube([(0, 0, .02), (.07, 0, .20)], .0065, br, 10, smooth=False); ball(.014, (.07, 0, .20), g2, sub=3); tube([(.07, 0, .20), (-.05, 0, .40)], .0065, br, 10, smooth=False); ball(.014, (-.05, 0, .40), g2, sub=3)
    lathe([(0, .055), (.020, .055), (.026, .045), (.034, .02), (.085, -.062), (.082, -.062), (.030, .016), (0, .04)], g, (-.085, 0, .385), (0, .55, 0), 44); ball(.028, (-.105, 0, .350), b, (1, 1, 1.1), 3); tube([(.03, .07, .012), (.10, .16, .006), (.25, .2, .006)], .0035, mat("#2f3338"), 6)
def yerkure():
    """Ayaklı yerküre, 0.40 m; köken dibi."""
    k, w, br = mat("#3f7fa8"), mat("#7a4828"), mat("#e8b93a", .35, 0, .3); lathe([(0, 0), (.085, 0), (.088, .010), (.07, .022), (.02, .04), (.014, .08), (0, .08)], w, seg=44); ball(.125, (0, 0, .225), k, sub=5); ring(.139, .0055, br, (0, 0, .225), (PI / 2, .41, 0), 64, 8); [ball(.010, (s * .139 * math.sin(.41), 0, .225 + s * .139 * math.cos(.41)), br, sub=2) for s in (-1, 1)]; tube([(0, 0, .07), (.0, 0, .088)], .010, br, 10, smooth=False)
def askilik():
    """Sınıf askılığı 1.9 m: beş kanca, iki okul çantası, mont ve atkı. Köken rayın ortası, duvar arkada."""
    w, br, dk = mat("#9a6738"), mat("#e8b93a", .35, 0, .3), mat("#2f3338"); rbox((1.9, .03, .12), (0, -.015, 0), w, .01)
    for i in range(5): x = -.76 + i * .38; lathe([(0, 0), (.022, 0), (.022, .006), (0, .006)], br, (x, -.03, 0), (PI / 2, 0, 0), 20); tube([(x, -.03, .015), (x, -.075, .02), (x, -.085, .055)], .006, br, 8); tube([(x, -.035, -.012), (x, -.065, -.04), (x, -.09, -.02)], .006, br, 8)
    for x, c, c2 in ((-.76, "#c8402f", "#8f2a20"), (.38, "#3f7a9a", "#2c5670")):
        m, n = mat(c), mat(c2); tube([(x - .03, -.08, -.01), (x, -.085, .015), (x + .03, -.08, -.01)], .008, n, 8); rbox((.30, .15, .36), (x, -.10, -.21), m, .055, seg=6); rbox((.305, .158, .20), (x, -.104, -.13), n, .05, seg=6); rbox((.22, .05, .15), (x, -.185, -.30), m, .025, seg=5); tube([(x - .09, -.212, -.245), (x + .09, -.212, -.245)], .003, br, 6, smooth=False); [(rbox((.022, .012, .13), (x + s * .07, -.186, -.19), mat("#6a4a2e"), .004), rbox((.030, .010, .026), (x + s * .07, -.193, -.235), br, .004)) for s in (-1, 1)]
    c, c2 = mat("#e0a92e"), mat("#b8831c"); loft([[(x0 + q * W * math.cos(a), -.07 + .055 * H * math.sin(a) + .006 * math.sin(7 * a + z * 20), z) for a in [2 * PI * k / 36 for k in range(36)]] for z, W, H, x0, q in ((-.03, .04, .5, -.38, 1), (-.07, .13, 1, -.38, 1), (-.12, .165, 1.1, -.38, 1), (-.35, .165, 1.2, -.38, 1), (-.56, .18, 1.3, -.38, 1))], c, crease=60); [loft([[(-.38 + s * (.155 + .02 * u) + .038 * math.cos(a), -.075 + .04 * math.sin(a), -.09 - .42 * u) for a in [2 * PI * k / 20 for k in range(20)]] for u in (0, .1, .5, .9, 1)], c2, crease=60) for s in (-1, 1)]; [bolt((-.38, -.142 - .012 * i, -.18 - i * .11), dk, .012) for i in range(4)]
    a = mat("#4f9a5a"); b = mat("#f4ecd6"); [rbox((.10, .035, .085), (.76 + .03 * (i % 2) * 0, -.085, -.05 - i * .083), a if i % 2 else b, .012) for i in range(7)]; [rbox((.10, .035, .085), (.80, -.060, -.03 - i * .083), b if i % 2 else a, .012) for i in range(5)]
def sinif_dolabi():
    """Alçak sınıf dolabı 1.6 x 0.36, üstü 0.82: kitaplar, kavanozlar, oyuncak küpler. Köken dip ortası, arkası duvarda (y = 0)."""
    w, w2 = mat("#d09a5a"), mat("#a8743c"); rnd = random.Random(31); rbox((1.6, .36, .03), (0, -.18, .805), w, .008); rbox((1.56, .02, .78), (0, -.012, .40), w2, .003); rbox((1.56, .34, .03), (0, -.18, .065), w, .005); rbox((1.56, .34, .024), (0, -.18, .43), w, .005); rbox((1.56, .32, .05), (0, -.17, .025), w2, .004); [rbox((.028, .35, .78), (x, -.18, .41), w, .005) for x in (-.786, -.26, .26, .786)]
    C = ("#8f2f26", "#2f5f8a", "#c9a24a", "#3f7a52", "#7a4a8a", "#c8622e", "#4a8a8a")
    for c0 in (-.76, .28):
        for z in (.082, .444):
            x = c0
            while x < c0 + .40: t, h = rnd.uniform(.022, .045), rnd.uniform(.22, .30); rbox((t, .19, h), (x + t / 2, -.20, z + h / 2), mat(rnd.choice(C)), .004); rbox((t * .7, .002, .03), (x + t / 2, -.2962, z + h * .7), mat("#f4ecd6"), .0004); x += t + .002
    for i, c in enumerate(("#d8352a", "#2f5fb0", "#f2c43a", "#4f9a5a")): rbox((.075, .075, .075), (-.15 + .085 * (i % 3) + .04 * (i // 3), -.24, .482 + .076 * (i // 3)), mat(c, .35), .006, (0, 0, .2 * i))
    lathe([(0, 0), (.07, 0), (.075, .01), (.075, .17), (.05, .20), (.05, .215), (0, .215)], mat("#dfeef2", .05), (0, -.20, .082), seg=36); [ball(.020, (.035 * math.cos(k * 2.4), -.20 + .035 * math.sin(k * 2.4), .11 + .016 * k), mat(("#d8352a", "#2f5fb0", "#f2c43a")[k % 3], .3), sub=2) for k in range(7)]

# ------------------------------------------------------------------ taksi ve cadde (film: ilk-gun-taksici)
# Taksi 3.9 m, burnu -y (kameraya). Parçalar bölge bölge kurulur ki karakterler aralarına girsin: on = ön yarı kabuk, torpido, ön cam direkleri, tavan; arka = koltuklar, arka yarı.
# Yandan görünüşte (taksi_yan_*): yakin = kameraya bakan yan, uzak = iç ve öbür yan; burnu -x yönünde.
_T = dict(W=.84, B=.97, Y0=-1.95, Y1=1.95, TAV=1.86)
def _en(y): return _T["W"] * (1 - .16 * max(0, abs(y) / 1.95 - .72) ** 1.5 / .28 ** 1.5)     # gövdenin y'deki yarı eni
def _ust(y): return .965 - .115 * max(0, (-.79 - y) / 1.16) ** 1.7 - .055 * max(0, (y - 1.2) / .75) ** 1.8     # omuz hattı: kaput, kapılar ve bagaj tek eğri, basamak yok
def _alt(y): return .30 + .12 * max(0, abs(y) / 1.95 - .8) ** 1.5 / .2 ** 1.5
def _yuz(x, y): zt, zb = _ust(y), _alt(y); return (zt + zb) / 2 + (zt - zb) / 2 * max(0, 1 - min(1, abs(x) / _en(y)) ** (2 / .34)) ** .17     # gövdenin üst yüzü
def _yanx(y, z):
    """Gövdenin yan yüzü; çamurluk üstünde gövde kesiti kısaldığı için daha dolgundur."""
    f = lambda zt, zb: _en(y) * max(0, 1 - min(1, abs(2 * z - zt - zb) / (zt - zb)) ** (2 / .34)) ** .17
    return max(f(_ust(y), _alt(y)), *(f(_ust(y), .335 + math.sqrt(CAM_R ** 2 - (y - q) ** 2)) for q in TEKER_Y if abs(y - q) < CAM_R), 0)
TEKER_Y = (-1.22, 1.20); CAM_R = .405
def _hatlar(s, y0, y1, dama=True):
    """Bir yanın bütün çizgileri, gövde eğrisinin üstünde: omuz kromu, kapı altı kromu, çamurluk çıtaları, kapı aralıkları, kulplar, dama şeridi. y0..y1 arası çizilir; önden ve yandan modeller aynı hatları kullanır."""
    cr, bl, wh, y2 = mat("#d8dde0", .3, 0, .3), mat("#22262a"), mat("#f7f2e6", .2), mat("#c98f12", .25)
    def hat(a, b, zf, r, m):      # gövde yüzünü izleyen çıta
        a, b = max(a, y0), min(b, y1)
        if b - a > .03: n = max(3, int((b - a) / .06)); tube([(s * (_yanx(q, zf(q)) + r * .35), q, zf(q)) for q in [a + (b - a) * i / n for i in range(n + 1)]], r, m, 8)
    hat(-1.86, 1.86, lambda q: _ust(q) - .105, .008, cr); zk = lambda q: .455
    for a, b in ((-1.80, TEKER_Y[0] - CAM_R - .03), (TEKER_Y[0] + CAM_R + .03, TEKER_Y[1] - CAM_R - .03), (TEKER_Y[1] + CAM_R + .03, 1.80)): hat(a, b, zk, .008, cr)
    for q in TEKER_Y:
        if y0 <= q <= y1: tube([(s * (_yanx(q + .41 * math.cos(a), max(.345, .335 + .41 * math.sin(a))) + .003), q + .41 * math.cos(a), .335 + .41 * math.sin(a)) for a in [.06 + (PI - .12) * i / 24 for i in range(25)]], .012, cr, 10)
    def aralik(P):      # kapı aralığı
        if all(y0 <= q <= y1 for q, _ in P): tube([(s * (_yanx(q, z) + .0015), q, z) for q, z in P], .0038, bl, 6)
    aralik([(-.66, .36 + i * .058) for i in range(11)]); aralik([(.36, .36 + i * .058) for i in range(11)]); aralik([(.745, .36), (.745, .46), (.745, .56), (.765, .66), (.83, .745), (.93, .79), (1.02, .83), (1.05, .89), (1.055, .94)])
    for q in (.16, .84):
        if y0 <= q <= y1: rbox((.016, .11, .036), (s * (_yanx(q, .80) - .002), q, .795), y2, .012); rbox((.022, .15, .022), (s * (_yanx(q, .80) + .008), q, .812), cr, .009)
    for i in range(20 if dama else 0):
        q = -.755 + i * .075
        if y0 <= q <= y1 and q < .71: [rbox((.006, .075, .045), (s * (_yanx(q, .64) + .001), q, .615 + k * .045), bl if (i + k) % 2 else wh, .001) for k in (0, 1)]
def _camurluk(s, q):
    """Kesik çamurluk boşluğunun davlumbazı ve karanlık dibi."""
    bl = mat("#22262a"); A = [.03 + (PI - .06) * i / 32 for i in range(33)]; r0 = .402; xo = lambda a: min(_en(q + r0 * math.cos(a)) - .012, .825)
    loft([[(s * .40, q + r0 * math.cos(a), .335 + r0 * math.sin(a)), (s * xo(a), q + r0 * math.cos(a), .335 + r0 * math.sin(a)), (s * xo(a), q + (r0 + .012) * math.cos(a), .335 + (r0 + .012) * math.sin(a)), (s * .40, q + (r0 + .012) * math.cos(a), .335 + (r0 + .012) * math.sin(a))] for a in A], bl, crease=60)
    prism([(-.41 * math.cos(a), .41 * math.sin(a)) for a in A], .01, bl, (s * .40, q, .335), (0, 0, PI / 2)); rbox((.012, .98, .46), (s * .385, q, .60), bl, .003); [rbox((.20, .05, .03), (s * .50, q + e * .43, .335), bl, .012) for e in (-1, 1)]
def _govde(y0, y1, n, m, kabin=None):
    """Alt gövde: y boyunca yuvarlatılmış kesitler. kabin "tekne": kabinin üstü açık, içi zemine kadar oyuk; "yan": kabinde yalnız +x kapısı kalır."""
    def kes(y, ic=False):
        w, zt, zb = _en(y), _ust(y), _alt(y)
        zb = max([zb] + [.335 + math.sqrt(CAM_R ** 2 - (y - q) ** 2) for q in TEKER_Y if abs(y - q) < CAM_R and (q < 0 or kabin in ("yan", "tam"))])     # çamurluk boşluğu: gövde gerçekten kesik
        P = []
        for i in range(48):
            t = 2 * PI * i / 48; c, s = math.cos(t), math.sin(t); e = .34; x = w * math.copysign(abs(c) ** e, c); z = (zt + zb) / 2 + (zt - zb) / 2 * math.copysign(abs(s) ** e, s); P.append((max(x, .72), y, z if x > .72 else max(z, zb + .07)) if ic and kabin == "yan" else (x, y, .39) if ic and s > 0 and abs(x) < .74 else (x, y, z))
        return P
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]; K0, K1 = (-.84, 1.46) if kabin == "yan" else (-.79, 1.29)
    ys = [y for y in sorted([y for y in ys if all(abs(abs(y - q) - .405) > .02 and abs(y - q) > .42 or abs(y - q) < 0 for q in (-1.22, 1.20))] + [q + .405 * math.sin(PI / 2 * i / 22) * .9999 for q in (-1.22, 1.20) for i in range(-22, 23)] + [q + e * .4065 for q in (-1.22, 1.20) for e in (-1, 1)]) if y0 <= y <= y1]
    if ys[0] > y0: ys.insert(0, y0)
    if ys[-1] < y1: ys.append(y1)
    if kabin in (None, "tam"): loft([kes(y) for y in ys], m, crease=32); return
    loft([kes(y) for y in ys if y < K0 - .01] + ([kes(K0)] if y0 < K0 - .01 else []) + [kes(y, True) for y in [max(y0, K0)] + [y for y in ys if K0 + .01 < y < K1 - .01] + [min(y1, K1)]] + ([kes(K1)] + [kes(y) for y in ys if y > K1 + .01] if y1 > K1 + .01 else []), m, crease=32)
def _teker(x, y, s):
    lathe([(.17, -.085), (.30, -.095), (.325, -.075), (.332, 0), (.325, .075), (.30, .095), (.17, .085)], mat("#2f3338"), (x, y, .335), (0, PI / 2, 0), 56, close=True); [ring(.329, .004, mat("#1d2024"), (x + q, y, .335), (0, PI / 2, 0), 56, 6) for q in (-.045, -.015, .015, .045)]
    st = mat("#d8dde0", .3, 0, .3); lathe([(0, .050), (.05, .060), (.09, .045), (.16, .062), (.195, .075), (.20, .070), (.20, .02), (0, .02)], st, (x, y, .335), (0, s * PI / 2, 0), 48); ring(.235, .010, mat("#f4ecd6"), (x + s * .088, y, .335), (0, PI / 2, 0), 56, 8); [bolt((x + s * .066, y + .06 * math.cos(a), .335 + .06 * math.sin(a)), mat("#9aa4aa", .35, 0, .3), .009).__setattr__("rotation_euler", (0, s * PI / 2, 0)) for a in [i * 2 * PI / 5 for i in range(5)]]
def _taksi(bolge):
    y, y2, dk, cr, cr2, bl, wh, rd, am, se, se2 = mat("#f2b51e", .2), mat("#c98f12", .25), mat("#2f3338"), mat("#d8dde0", .3, 0, .3), mat("#b9c0c6", .35, 0, .3), mat("#22262a"), mat("#f7f2e6", .2), mat("#d8352a", .1), mat("#f2a53a", .1), mat("#7a4a34"), mat("#5c3424"); W, B, TAV = _T["W"], _T["B"], _T["TAV"]
    on, ar = bolge in ("on", "hep"), bolge in ("arka", "hep")
    if on:
        _govde(-1.95, -.79, 24, y)
        # ön yüz: ızgara, farlar, tampon, plaka
        rbox((.80, .05, .17), (0, -1.935, .70), dk, .03, seg=4); [rbox((.76, .018, .010), (0, -1.963, .64 + i * .030), cr, .004) for i in range(5)]; tube([(-.405, -1.958, .61), (.405, -1.958, .61), (.415, -1.958, .79), (-.415, -1.958, .79)], .010, cr, 8, closed=True, smooth=False)
        for s in (-1, 1):
            lathe([(0, 0), (.118, 0), (.128, .012), (.122, .035), (.108, .035), (.104, .012), (0, .012)], cr, (s * .555, -1.935, .70), (PI / 2, 0, s * .06), 44); lathe([(0, .060), (.05, .054), (.085, .040), (.104, .016), (0, .016)], mat("#fff1b8", .9, 0, 0, 1.2), (s * .555, -1.935, .70), (PI / 2, 0, s * .06), 44); rbox((.15, .05, .05), (s * .555, -1.945, .535), am, .018, (0, 0, s * .06), seg=4)
        rbox((1.56, .12, .12), (0, -1.995, .43), cr, .045, seg=6); [rbox((.07, .16, .18), (s * .42, -2.010, .42), cr2, .03, seg=5) for s in (-1, 1)]; rbox((.52, .012, .125), (0, -2.064, .41), wh, .008); tube([(-.26, -2.070, .35), (.26, -2.070, .35), (.26, -2.070, .47), (-.26, -2.070, .47)], .004, dk, 6, closed=True, smooth=False)
        for s in (-1, 1): tube([(s * (.34 + .16 * i / 16), -1.90 + 1.04 * i / 16, _yuz(.34 + .16 * i / 16, -1.90 + 1.04 * i / 16) + .0005) for i in range(17)], .0035, y2, 6); _hatlar(s, -1.95, -.79); _camurluk(s, -1.22)
        tube([(0, -1.90 + 1.04 * i / 16, _yuz(0, -1.90 + 1.04 * i / 16) + .002) for i in range(17)], .007, cr, 8)     # kaputun orta çıtası
        ball(.018, (0, -1.84, _yuz(0, -1.84) + .016), cr, (1, 1.8, 1.1), 3); rbox((1.36, .07, .03), (0, -.815, .962), dk, .012)
        [(tube([(q, -.855, .972), (q + .03, -.83, 1.0), (q + .22, -.818, 1.008)], .006, dk, 6), tube([(q + .02, -.806, 1.000), (q + .44, -.806, 1.012)], .007, dk, 6, smooth=False), ball(.014, (q, -.855, .972), dk)) for q in (-.53, .07)]
        # ön cam direkleri ve çerçeve, dikiz aynası
        for s in (-1, 1): tube([(s * .74, -.80, .95), (s * .70, -.66, 1.35), (s * .655, -.52, TAV - .05)], .030, y, 14); tube([(s * .715, -.79, .96), (s * .672, -.655, 1.35), (s * .63, -.52, TAV - .07)], .010, cr, 8)
        tube([(-.64, -.52, TAV - .07), (0, -.545, TAV - .055), (.64, -.52, TAV - .07)], .012, cr, 8); tube([(-.715, -.80, .955), (0, -.845, .965), (.715, -.80, .955)], .012, cr, 8)
        # torpido, direksiyon, taksimetre
        rbox((1.36, .30, .20), (0, -.60, .955), bl, .06, seg=6); rbox((.34, .03, .11), (.30, -.44, .985), dk, .01); [ring(.045, .005, cr, (.24 + i * .12, -.424, .985), (PI / 2, 0, 0), 32, 8) for i in range(2)]
        # aynalar
        for s in (-1, 1): tube([(s * .74, -.70, 1.0), (s * .86, -.70, 1.04)], .011, cr, 8); rbox((.16, .06, .11), (s * .92, -.70, 1.08), y, .03, seg=5)
        # kapı çizgileri, kulp, dama şerit
        for s in (-1, 1):
            _teker(s * .715, -1.22, s)
    if on and bolge != "yanon":
        _tavan(-.56, .42, y, cr)
        rbox((.56, .20, .03), (0, -.05, TAV + .065), cr2, .01); rbox((.50, .17, .15), (0, -.05, TAV + .155), mat("#ffe9a0", .9, 0, 0, 1.2), .035, seg=5)
    if bolge in ("arka", "hep"):
        _govde(-.79, 1.95, 40, y, "tekne"); _tavan(.42, 1.20, y, cr); _kabin(.42); [_hatlar(s, -.79, 1.95) for s in (-1, 1)]
        for s in (-1, 1): tube([(s * .655, 1.16, TAV - .05), (s * .70, 1.32, 1.35), (s * .74, 1.44, .95)], .034, y, 14); tube([(s * .735, .36, .96), (s * .70, .34, 1.35), (s * .66, .32, TAV - .05)], .026, y, 12); _teker(s * .76, 1.20, s)
        tube([(-.64, 1.20, TAV - .07), (.64, 1.20, TAV - .07)], .012, cr, 8, smooth=False)
        rbox((1.52, .13, .13), (0, 1.965, .41), cr, .045, seg=6); [rbox((.22, .04, .13), (s * .56, 1.90, .70), rd, .02, seg=4) for s in (-1, 1)]
def _dikis_serit(pts, w, m, yon=(1, 0, 0), k=.004):
    """Kumaş şerit (emniyet kemeri, askı): pts boyunca w genişlikte, k kalınlıkta."""
    u = V(yon).normalized(); R = []; P = [V(p) for p in pts]
    for i, p in enumerate(P): d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); n = d.cross(u).normalized(); R.append([tuple(p + u * a * w / 2 + n * b * k / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    loft(R, m, crease=40)
def _dikisli(w, d, k, loc, rot, n, m, m2, yan=1):
    """Boydan boya dikişli minder: n dilim, iki uçtaki yan dilimler koyu. w en, d boy, k kalınlık; yüzü yerel +z."""
    R = Euler(rot).to_matrix(); q = w / n
    for i in range(n): pillow((q * 1.05, d, k), V(loc) + R @ V(((i + .5) * q - w / 2, 0, 0)), m2 if i < yan or i >= n - yan else m, .30, rot, .004, i + 1)
def _kabin(tavan0):
    """Taksinin içi: halı, paspas, kapı döşemeleri, dikişli deri arka koltuk (minder üstü 0.75, ön kenarı y = 0.78), başlıklar, kemerler, kumaş tavan, tavan lambası, arka cam ve rafı."""
    se, se2, ac, bi, cr, bl, hl, ha, ah, km, rd, lm = mat("#7a4a34"), mat("#5c3424"), mat("#b5764e"), mat("#efe0bc"), mat("#d8dde0", .3, 0, .3), mat("#22262a"), mat("#d9c8a4"), mat("#4a3f3a"), mat("#8a5a34"), mat("#2b2b2e"), mat("#d8352a", .1), mat("#fff1b8", .9, 0, 0, 1.2); TAV = _T["TAV"]
    # zemin: halı, orta tünel, oluklu paspaslar
    rbox((1.42, 2.05, .02), (0, .25, .405), ha, .006); rbox((.27, 1.50, .15), (0, .02, .45), ha, .065, seg=6)
    for s in (-1, 1):
        rbox((.47, .42, .016), (s * .40, .50, .424), bl, .007); [tube([(s * .40 - .20, .33 + i * .043, .434), (s * .40 + .20, .33 + i * .043, .434)], .006, bl, 6, smooth=False) for i in range(9)]
        # kapı döşemesi: deri yüz, ahşap kuşak, dikişli orta panel, kolçak, cam kolu, kulp, cep
        rbox((.035, 2.02, .53), (s * .712, .25, .69), se2, .012); rbox((.15, 2.06, .035), (s * .775, .25, .972), bl, .012, seg=5); rbox((.022, 1.98, .050), (s * .692, .25, .905), ah, .008); [tube([(s * .681, -.74, z), (s * .681, 1.22, z)], .0035, cr, 6, smooth=False) for z in (.877, .933)]
        for y0 in (-.58, .44): _dikisli(.74, .20, .05, (s * .692, y0 + .30, .765), (PI / 2, 0, -s * PI / 2), 9, ac, ac, 0); rbox((.085, .36, .06), (s * .650, y0 + .34, .665), se, .026, seg=6); tube([(s * .612, y0 + .18, .690), (s * .612, y0 + .50, .690)], .003, bi, 6, smooth=False); rbox((.03, .46, .13), (s * .69, y0 + .30, .515), se, .014, seg=4); tube([(s * .673, y0 + .08, .578), (s * .673, y0 + .52, .578)], .004, bi, 6, smooth=False); lathe([(0, 0), (.024, 0), (.024, .012), (0, .016)], cr, (s * .685, y0 + .60, .775), (0, -s * PI / 2, 0), 24); tube([(s * .668, y0 + .60, .775), (s * .662, y0 + .64, .73), (s * .662, y0 + .66, .715)], .007, cr, 8); ball(.014, (s * .652, y0 + .665, .712), bl); rbox((.014, .085, .022), (s * .678, y0 + .05, .845), cr, .006)
        ring(.062, .005, cr, (s * .688, .30, .53), (0, PI / 2, 0), 36, 8); [ring(r, .003, bl, (s * .688, .30, .53), (0, PI / 2, 0), 30, 6) for r in (.018, .032, .046)]
        # başlık, emniyet kemeri, tokalar, tutamak
        pillow((.27, .17, .13), (s * .36, 1.215, 1.445), se2, .34, (PI / 2 - .14, 0, 0), .004, 7); [tube([(s * .36 + q * .07, 1.245, 1.30), (s * .36 + q * .07, 1.25, 1.40)], .007, cr, 8, smooth=False) for q in (-1, 1)]
        _dikis_serit([(s * .655, 1.20, 1.60), (s * .645, 1.13, 1.38), (s * .625, 1.06, 1.10), (s * .605, 1.00, .84), (s * .60, .98, .765)], .046, km); rbox((.06, .03, .08), (s * .655, 1.20, 1.62), bl, .012, seg=4); rbox((.05, .012, .065), (s * .612, 1.015, .90), cr, .006); rbox((.045, .03, .075), (s * .085, 1.045, .80), bl, .01, (.35, 0, 0), seg=4); rbox((.028, .012, .018), (s * .085, 1.025, .835), rd, .004, (.35, 0, 0))
        tube([(s * .625, .62, 1.735), (s * .600, .66, 1.690), (s * .600, .84, 1.690), (s * .625, .88, 1.735)], .011, bi, 10)
        tube([(s * .655, 1.14, TAV - .09), (s * .695, 1.29, 1.35), (s * .725, 1.40, .98)], .036, hl, 12)     # arka direğin iç kaplaması
    # arka koltuk: dikişli minder ve sırtlık, kalın ön ve üst kenar, biye, etek
    _dikisli(1.37, .42, .21, (0, 1.00, .650), (0, 0, 0), 12, ac, se, 2); pillow((1.40, .17, .20), (0, .855, .655), se, .30, (0, 0, 0), .004, 3); rbox((1.38, .05, .24), (0, .835, .53), se2, .014); tube([(-.685, .785, .585), (.685, .785, .585)], .006, bi, 8, smooth=False); tube([(-.685, .806, .455), (.685, .806, .455)], .007, cr, 8, smooth=False)
    _dikisli(1.37, .50, .15, (0, 1.165, .99), (PI / 2 - .14, 0, 0), 12, ac, se, 2); pillow((1.40, .16, .19), (0, 1.195, 1.275), se, .30, (PI / 2 - .14, 0, 0), .004, 5); tube([(-.685, 1.098, 1.19), (.685, 1.098, 1.19)], .006, bi, 8, smooth=False)
    # arka raf, mendil kutusu, arka cam ve ısıtma telleri
    rbox((1.38, .22, .025), (0, 1.36, .985), ha, .008); rbox((.20, .11, .07), (-.02, 1.33, 1.035), mat("#6fa8c8"), .012, (0, 0, .15)); [pillow((.07, .09, .05), (-.02 + q * .018, 1.33, 1.085 + q * .008), mat("#f3ead6"), .5, (1.2, .3 * q, .4 * q), .02, 9 + q) for q in (-1, 0, 1)]
    for z in (1.10, 1.22, 1.34, 1.46, 1.58): q = (z - .97) / .84; tube([(-.64 + .06 * q, 1.445 - .27 * q, z), (.64 - .06 * q, 1.445 - .27 * q, z)], .0016, ah, 4, smooth=False)
    # tavan: kumaş, dikiş yerleri, lamba
    bm = bmesh.new(); nx, ny = 24, max(8, int((1.17 - tavan0) * 20)); zz = lambda x, y: TAV - .122 + .020 * (1 - (x / .65) ** 2) - .030 * max(0, (y - .95) / .22) ** 2 + .004 * math.cos((y - tavan0) * 2 * PI / .24); VV = [[bm.verts.new((-.65 + 1.30 * i / nx, tavan0 + (1.17 - tavan0) * j / ny, zz(-.65 + 1.30 * i / nx, tavan0 + (1.17 - tavan0) * j / ny))) for i in range(nx + 1)] for j in range(ny + 1)]
    for j in range(ny): [bm.faces.new((VV[j][i], VV[j + 1][i], VV[j + 1][i + 1], VV[j][i + 1])) for i in range(nx)]
    ob(fix(bm), hl, crease=180); [tube([(-.64 + 1.28 * i / 8, yy, zz(-.64 + 1.28 * i / 8, yy) - .003) for i in range(9)], .0035, bi, 6) for yy in [tavan0 + .12 + .24 * k for k in range(8)] if yy < 1.12]
    rbox((.20, .11, .025), (0, .60, TAV - .108), cr, .01, seg=4); rbox((.17, .085, .025), (0, .60, TAV - .120), lm, .01, seg=4)
def _onkoltuk(x, bas):
    """Ön koltuk: dikişli minder (üstü 0.74), sırtlık 1.10; bas: başlıklı."""
    se, se2, ac, bi, cr, bl = mat("#7a4a34"), mat("#5c3424"), mat("#b5764e"), mat("#efe0bc"), mat("#d8dde0", .3, 0, .3), mat("#22262a"); ust = 1.10 if bas else 1.00
    rbox((.50, .44, .12), (x, .28, .50), bl, .03); _dikisli(.54, .42, .19, (x, .29, .645), (0, 0, 0), 6, ac, se, 1); pillow((.55, .15, .18), (x, .13, .650), se, .30, (0, 0, 0), .004, 4); _dikisli(.54, ust - .66, .14, (x, .50, (ust + .66) / 2), (PI / 2 - .12, 0, 0), 6, ac, se, 1); pillow((.55, .13, .16), (x, .52, ust + .02), se, .30, (PI / 2 - .12, 0, 0), .004, 6); tube([(x - .26, .445, ust - .045), (x + .26, .445, ust - .045)], .005, bi, 8, smooth=False)
    if bas: pillow((.30, .17, .13), (x, .54, 1.30), se2, .34, (PI / 2 - .12, 0, 0), .004, 8); [tube([(x + q * .08, .54, 1.12), (x + q * .08, .545, 1.25)], .007, cr, 8, smooth=False) for q in (-1, 1)]
def taksi_koltuk():
    """Taksinin iki ön koltuğu, yerinde: şoför (x = 0.36) başlıklı, yanı alçak."""
    _onkoltuk(.36, True); _onkoltuk(-.36, False)
def taksi_kabin():
    """Arka koltuk çekimleri: kamera ön camın yerinde (y = -1.15, z = 1.42), arkaya bakar. Gövdenin arka yarısı, bütün iç döşeme ve tavanın tamamı; ön koltuk yok."""
    _taksi("arka"); _tavan(-.56, .42, mat("#f2b51e", .2), mat("#d8dde0", .3, 0, .3)); _kabin_onu()
def _kabin_onu():
    """Ön tavanın kumaşı, şoför tarafının üst kenarı, güneşlik ve dikiz aynası yeri."""
    hl, bi, bl = mat("#d9c8a4"), mat("#efe0bc"), mat("#22262a"); TAV = _T["TAV"]; rbox((1.30, .98, .012), (0, -.06, TAV - .100), hl, .004); [tube([(-.64, y, TAV - .108), (.64, y, TAV - .108)], .0035, bi, 6, smooth=False) for y in (-.42, -.18, .06, .30)]
def bebek_koltugu():
    """Bebek oto koltuğu, yüzü -y; 0.38 en, 0.62 boy; köken altı, oturağın üstü 0.15, oturağın ön kenarı y = -0.17."""
    ma, ma2, pd, bl, km, rd = mat("#6fa8c8"), mat("#4f86a6"), mat("#f3ead6"), mat("#22262a"), mat("#2b2b2e"), mat("#d8352a", .1); R = (-.16, 0, 0)
    rbox((.36, .33, .09), (0, 0, .048), ma2, .035, seg=6); rbox((.30, .22, .03), (0, -.01, .015), bl, .01); rbox((.37, .07, .54), (0, .135, .345), ma, .034, R, seg=7)
    for s in (-1, 1): rbox((.045, .25, .13), (s * .175, .01, .145), ma, .021, seg=6); rbox((.045, .20, .24), (s * .178, .085, .475), ma, .021, R, seg=6); pillow((.17, .20, .05), (s * .150, .070, .475), pd, .4, (PI / 2, 0, PI / 2), .004, 3); lathe([(0, 0), (.030, 0), (.030, .012), (0, .018)], ma2, (s * .197, .06, .17), (0, s * PI / 2, 0), 28); _dikis_serit([(s * .060, .085, .50), (s * .060, .070, .36), (s * .050, .050, .22), (s * .020, -.04, .165)], .028, km)
    _dikisli(.27, .44, .07, (0, .098, .36), (PI / 2 + .16, 0, 0), 4, pd, pd, 0); pillow((.28, .28, .08), (0, -.03, .115), pd, .35, (0, 0, 0), .004, 5); rbox((.05, .02, .055), (0, -.05, .165), bl, .008); rbox((.024, .01, .018), (0, -.062, .17), rd, .004)
def taksi_yan():
    """Yandan görünüşte karakterlerin önünde duran kabuk: kesik çamurluklu gövde, yakın direkler, tavan ve tabela lambası. Tekersiz (taksi_tekeri boşluğa oturur, ayrı döner)."""
    y, y2, cr, bl, wh, rd, am = mat("#f2b51e", .2), mat("#c98f12", .25), mat("#d8dde0", .3, 0, .3), mat("#22262a"), mat("#f7f2e6", .2), mat("#d8352a", .1), mat("#f2a53a", .1); TAV = _T["TAV"]; W = _T["W"]; X = W + .002; _govde(-1.95, 1.95, 60, y, "yan")
    en = _en; [_camurluk(1, q) for q in TEKER_Y]; _hatlar(1, -1.95, 1.95)
    for s in (-1, 1): tube([(s * .74, -.80, .95), (s * .70, -.66, 1.35), (s * .655, -.52, TAV - .05)], .030, y, 14)
    tube([(.735, .36, .96), (.70, .34, 1.35), (.66, .32, TAV - .05)], .026, y, 12); tube([(.655, 1.16, TAV - .05), (.70, 1.32, 1.35), (.74, 1.44, .95)], .034, y, 14); tube([(.768, -.83, .968), (.768, 1.45, .968)], .010, cr, 8, smooth=False)
    rbox((1.34, .012, .46), (-.13, -.832, .645), bl, .004); rbox((1.34, .012, .12), (-.13, 1.452, .835), mat("#5c3424"), .004)     # kabinin ön ve arka duvarı
    _tavan(-.56, 1.20, y, cr); rbox((.56, .20, .03), (0, -.05, TAV + .065), cr, .01); rbox((.50, .17, .15), (0, -.05, TAV + .155), mat("#ffe9a0", .9, 0, 0, 1.2), .035, seg=5)
    rbox((1.26, 1.66, .03), (0, .32, TAV - .075), mat("#d9c8a4"), .012); rbox((.17, .085, .02), (0, .60, TAV - .095), mat("#fff1b8", .9, 0, 0, 1.2), .008)     # tavan kumaşı ve lambası
    tube([(.74, -.70, 1.0), (.86, -.70, 1.04)], .011, cr, 8); rbox((.16, .06, .11), (.92, -.70, 1.08), y, .03, seg=5); tube([(.51, -.83, 1.0), (.09, -.83, .99)], .007, bl, 6)
    [rbox((1.56, .12, .12), (0, q, .43), cr, .045, seg=6) for q in (-1.995, 1.985)]; rbox((.05, .15, .10), (_yanx(1.84, .70) - .008, 1.84, .70), rd, .018, (0, 0, -.16), seg=4); rbox((.04, .12, .055), (_yanx(-1.84, .68) - .006, -1.84, .68), am, .015, (0, 0, .16), seg=4)
def taksi_tekeri():
    """Dönen teker, ortası köken, yüzü -y (y = 0), yarıçap 0.335: oluklu lastik, krem çelik jant, krom göbek. Yassıdır: kart kendi düzleminde döner."""
    _tekerlek()
def _tekerlek():
    dk, ka, kr, cr, wh = mat("#2f3338"), mat("#1d2024"), mat("#f7f2e6", .2), mat("#e4e6e4", .3, 0, .3), mat("#f4ecd6"); R = (PI / 2, 0, 0)
    lathe([(.205, -.03), (.215, .012), (.245, .020), (.290, .020), (.318, .006), (.335, -.018), (.335, -.05), (.20, -.05)], dk, (0, 0, 0), R, 96, close=True); ring(.262, .0055, wh, (0, -.0205, 0), R, 72, 8); [ring(r, .0022, ka, (0, -.019, 0), R, 72, 6) for r in (.226, .283, .300)]
    for i in range(56): a = 2 * PI * i / 56; rbox((.0045, .006, .016), (.3165 * math.sin(a), -.0075, .3165 * math.cos(a)), ka, .001, (0, a, 0))
    lathe([(0, -.022), (.10, -.018), (.135, .004), (.160, .006), (.185, -.008), (.200, .004), (.212, .010), (.216, -.01), (.216, -.045), (0, -.045)], kr, (0, 0, 0), R, 84); ring(.207, .006, cr, (0, -.012, 0), R, 72, 8)
    for i in range(10): a = 2 * PI * i / 10; lathe([(0, 0), (.0155, 0), (.0155, .003), (0, .003)], ka, (.172 * math.sin(a), -.0005, .172 * math.cos(a)), R, 20)
    lathe([(0, .020), (.030, .019), (.060, .015), (.085, .008), (.098, 0), (.102, -.012), (0, -.012)], cr, (0, 0, 0), R, 64); [ball(.0075, (.118 * math.sin(a), -.002, .118 * math.cos(a)), cr, (1, .7, 1), 2) for a in [i * 2 * PI / 5 + .3 for i in range(5)]]
def araba():
    """Sokaktaki sıradan araba; 3.9 m, tavanı 1.72 m, burnu -y, köken zemin ortası. Boya #f2b51e (boya değiştirilir), camları koyu, farları ve stopları yanar."""
    y, cr, bl, gl, hl, rd, am, dk = mat("#f2b51e", .2), mat("#d8dde0", .3, 0, .3), mat("#22262a"), mat("#3f74b0", .6), mat("#fff1b8", .9, 0, 0, 1.2), mat("#ff3a2a", .9, 0, 0, 1.2), mat("#f2a53a", .1), mat("#2f3338"); TAV = 1.72
    _govde(-1.95, 1.95, 60, y, "tam")
    for s in (-1, 1):
        _hatlar(s, -1.95, 1.95, False)
        for q in TEKER_Y:
            _camurluk(s, q); once = set(bpy.data.objects); _tekerlek(); M = Matrix.Translation((s * .815, q, .335)) @ Matrix.Rotation(s * PI / 2, 4, 'Z')
            for o in [o for o in bpy.data.objects if o not in once]: o.matrix_basis = M @ o.matrix_basis
        lathe([(0, 0), (.118, 0), (.128, .012), (.122, .035), (.108, .035), (.104, .012), (0, .012)], cr, (s * .555, -1.935, .68), (PI / 2, 0, s * .06), 44); lathe([(0, .060), (.05, .054), (.085, .040), (.104, .016), (0, .016)], hl, (s * .555, -1.935, .68), (PI / 2, 0, s * .06), 44); rbox((.15, .05, .05), (s * .555, -1.945, .525), am, .018, seg=4)
        rbox((.26, .05, .13), (s * .54, 1.935, .68), cr, .025, seg=4); rbox((.22, .05, .10), (s * .54, 1.948, .68), rd, .022, seg=4)
        # direkler, ayna, yan camlar
        tube([(s * .75, -.80, .955), (s * .70, -.56, 1.35), (s * .655, -.44, TAV - .04)], .030, y, 14); tube([(s * .745, .34, .955), (s * .70, .32, 1.35), (s * .665, .30, TAV - .04)], .024, y, 12); tube([(s * .655, 1.02, TAV - .04), (s * .70, 1.24, 1.35), (s * .74, 1.42, .95)], .040, y, 14); tube([(s * .74, -.62, 1.0), (s * .86, -.62, 1.04)], .011, cr, 8); rbox((.16, .06, .11), (s * .90, -.62, 1.07), y, .03, seg=5); tube([(s * .765, -.82, .968), (s * .765, 1.42, .968)], .010, cr, 8, smooth=False)
    loft([[(a * w, y0 + e, z) for a, e in ((-1, 0), (1, 0))] + [(a * w, y1 - f, z) for a, f in ((1, 0), (-1, 0))] for z, w, y0, y1, e, f in ((.95, .735, -.80, 1.42, 0, 0), (1.35, .69, -.57, 1.24, 0, 0), (TAV - .05, .645, -.44, 1.02, 0, 0))], gl, crease=20)     # camlar
    once = set(bpy.data.objects); _tavan(-.56, 1.20, y, cr)
    for o in [o for o in bpy.data.objects if o not in once]: o.matrix_basis = Matrix.Translation((0, .03, TAV - _T["TAV"])) @ Matrix.Diagonal((1, .93, 1, 1)) @ o.matrix_basis
    rbox((.80, .05, .17), (0, -1.935, .68), dk, .03, seg=4); [rbox((.76, .018, .010), (0, -1.963, .62 + i * .030), cr, .004) for i in range(5)]; tube([(0, -1.90 + 1.04 * i / 16, _yuz(0, -1.90 + 1.04 * i / 16) + .002) for i in range(17)], .007, cr, 8)
    [rbox((1.56, .12, .12), (0, q, .43), cr, .045, seg=6) for q in (-1.995, 1.985)]; [(rbox((.52, .012, .125), (0, q, .41), mat("#f7f2e6", .2), .008)) for q in (-2.06, 2.05)]; rbox((.30, .03, .03), (0, 1.95, .80), cr, .012)
def _tavan(y0, y1, m, cr):
    TAV = _T["TAV"]; R = []; n = 14; d = lambda y: min(1, max(0, (y + .58) / .16)) * min(1, max(0, (1.24 - y) / .16))
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n; k = math.sqrt(max(.02, 1 - (1 - d(y)) ** 2)); R.append([(.69 * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)) * (.94 + .06 * k), y, TAV - .045 + (.085 if math.sin(t) > 0 else .035) * k * math.copysign(abs(math.sin(t)) ** .8, math.sin(t))) for t in [2 * PI * j / 40 for j in range(40)]])
    loft(R, m, crease=50); [tube([(s * .692, y0, TAV - .05), (s * .692, y1, TAV - .05)], .009, cr, 8, smooth=False) for s in (-1, 1)]
def taksi():
    """Sarı taksi, tamamı; 3.9 m, tavanı 1.86 m, burnu -y. Köken zemin ortası. Tavan lambası yazısı (0, -0.137, 2.015), 0.44 x 0.11; plaka yazısı (0, -2.072, 0.41)."""
    _taksi("hep"); taksi_koltuk(); direksiyon_yerinde()
def taksi_ic():
    """Yandan görünüşte karakterlerin arkasında kalan kabin: döşeme, koltuklar, direksiyon, tavan, öbür yanın direkleri. Dış gövde yok: gövde yalnız taksi_yan'da, yoksa araba kayarken burun çift görünür."""
    once = set(bpy.data.objects); _taksi("hep"); direksiyon_yerinde(); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in once and o.type == "MESH"]:
        P = [o.matrix_world @ V(c) for c in o.bound_box]; x0, x1, y0, y1, z0, z1 = (f(p[i] for p in P) for i in range(3) for f in (min, max))
        if z0 < .39 or y1 < -.84 or y0 > 1.45 or (z1 < .95 and (x0 > .8 or x1 < -.8)) or (y1 < -.70 and z1 < 1.02) or x0 > .55 or z0 > 1.50 or (y1 < -.45 and z1 > 1.3) or (z1 - z0 < .012 and y0 > 1.15 and z0 > 1.05): o.data.clear_geometry()     # nesne kalır, içi boşalır (gercek.py listeyi tutar)
    taksi_koltuk()
def taksi_on():
    """Taksinin ön yarısı (burun, ön cam çerçevesi, torpido, ön tavan): karakterlerin önünde durur."""
    _taksi("on")
def taksi_arka():
    """Taksinin arka yarısı ve koltuklar: karakterlerin arkasında kalır."""
    _taksi("arka")
def direksiyon_yerinde():
    once = set(bpy.data.objects); direksiyon(); R = Matrix.Translation((.36, -.36, 1.06)) @ Matrix.Rotation(-.45, 4, 'X')
    for o in [o for o in bpy.data.objects if o not in once]: o.matrix_basis = R @ o.matrix_basis
def direksiyon():
    """Direksiyon simidi, ortası köken, yüzü -y, 0.40 m; iki kollu."""
    dk, cr, y = mat("#22262a"), mat("#d8dde0", .3, 0, .3), mat("#f2b51e", .2); ring(.19, .0155, dk, (0, 0, 0), (PI / 2, 0, 0), 64, 12); lathe([(0, -.02), (.05, -.02), (.055, .0), (.045, .016), (0, .020)], dk, (0, 0, 0), (PI / 2, 0, 0), 36); lathe([(0, .020), (.026, .020), (.026, .024), (0, .026)], y, (0, 0, 0), (PI / 2, 0, 0), 28); [tube([(s * .04, 0, -.005), (s * .11, 0, -.02), (s * .182, 0, -.03)], .011, cr, 8) for s in (-1, 1)]; tube([(0, 0, -.04), (0, 0, -.18)], .011, cr, 8, smooth=False)
def taksimetre():
    """Taksimetre 0.24 x 0.15, ekranı -y (yüz y = -0.046, ortası (0, 0.012), 0.19 x 0.075); köken dibi değil ortası. Bayrağı inik."""
    dk, cr, r, sc = mat("#2f3338"), mat("#d8dde0", .3, 0, .3), mat("#d8352a", .35), mat("#101a14"); rbox((.24, .08, .15), (0, 0, 0), dk, .018, seg=5); rbox((.20, .008, .082), (0, -.040, .012), sc, .004); tube([(-.104, -.043, -.032), (.104, -.043, -.032), (.104, -.043, .056), (-.104, -.043, .056)], .0035, cr, 6, closed=True, smooth=False); [lathe([(0, 0), (.009, 0), (.009, .008), (0, .009)], (r, cr, cr, cr)[i], (-.06 + i * .04, -.040, -.052), (PI / 2, 0, 0), 16) for i in range(4)]; tube([(.115, 0, .05), (.150, 0, .05), (.150, 0, -.05)], .007, cr, 8, smooth=False); rbox((.05, .012, .04), (.150, 0, -.062), r, .006); rbox((.06, .05, .05), (0, .01, -.095), dk, .01)
def cadde():
    """Cadde parçası: önde 12.6 x 3.6 m asfalt (üstü y = 0), arkada bordür ve 2.4 m kaldırım (üstü 0.12). Köken kaldırım kenarının altı; yol -y yönünde."""
    a, k, k2, l, g, m = mat("#4a4c50"), mat("#b8b0a2"), mat("#a39a8b"), mat("#f3eee2"), mat("#5c4c40"), mat("#3a3a40"); rnd = random.Random(44); rbox((12.6, 8.2, .1), (0, -4.1, -.05), a, 0)
    for i in range(7): rbox((1.1, .11, .004), (-5.4 + i * 1.8, -2.15, .001), l, 0)
    for i in range(13): rbox((.96, .18, .20), (-5.85 + i * .97, .09, .02), k, .025, seg=4)
    for i in range(22):
        for j in range(4): rbox((.56, .54, .06), (-6.05 + i * .575, .46 + j * .555, .09 - rnd.uniform(0, .004)), k2 if (i + j) % 2 else k, .008, seg=2)
    rbox((12.6, 2.4, .05), (0, 1.3, .055), g, 0); lathe([(0, 0), (.30, 0), (.30, .006), (0, .006)], m, (2.2, -1.05, 0), seg=48); [rbox((.42, .022, .003), (2.2, -1.05 + q * .06, .007), mat("#2f3338"), .001) for q in range(-3, 4)]
    for i in range(6): x = rnd.uniform(-5, 5); tube([(x + q * .5, -rnd.uniform(.8, 1.0) - i * .45 + .08 * math.sin(q * 3 + i), .001) for q in range(-2, 3)], .004, g, 4)

# ------------------------------------------------------------------ 1960'lar, gizli servis (film: akustik-kedi)
def buro_masa():
    """Ceviz kaplama büro masası 1.7 x 0.8 m; üst yüzey 0.76. Ziyaretçi yüzü (-y) çerçeveli panel, çekmeceler ve diz boşluğu oturan tarafta (+y). Köken zemin ortası."""
    w, w2, m, k = mat("#7a4a2a"), mat("#5f3820"), mat("#c9ced2", .35, 0, .3), mat("#2f3338"); rbox((1.72, .82, .045), (0, 0, .738), w, .012); rbox((.78, .03, .5), (0, -.33, .46), w2, .006)
    def cerceve(x, z, W, H, y): [rbox((W, .016, .045), (x, y, z + s * (H / 2 - .022)), w, .005) for s in (-1, 1)]; [rbox((.045, .016, H - .09), (x + s * (W / 2 - .022), y, z), w, .005) for s in (-1, 1)]
    cerceve(0, .46, .74, .46, -.350)
    for s in (-1, 1):
        rbox((.44, .72, .60), (s * .60, 0, .41), w2, .01); cerceve(s * .60, .41, .42, .57, -.366)
        for z, h in ((.60, .17), (.41, .17), (.215, .18)): rbox((.39, .02, h), (s * .60, .368, z), w, .008); tube([(s * .60 - .06, .378, z), (s * .60 - .06, .402, z), (s * .60 + .06, .402, z), (s * .60 + .06, .378, z)], .006, m, 8, smooth=False)
        for x in (-.17, .17): [lathe([(0, 0), (.014, 0), (.02, .112), (0, .112)], k, (s * .60 + x, y, 0), seg=14) for y in (-.3, .3)]
def banker_lambasi():
    """Yeşil camlı masa lambası; köken dibi, 0.42 m."""
    br, gr, cr = mat("#e8b93a", .35, 0, .3), mat("#2f6a4a"), mat("#fff1b8"); lathe([(0, 0), (.095, 0), (.1, .012), (.08, .024), (.03, .034), (.014, .05), (.012, .30), (.02, .31), (.012, .33), (0, .33)], br, seg=40); tube([(0, 0, .32), (0, 0, .41)], .008, br, 10, smooth=False)
    loft([[(x, .085 * math.cos(a), .335 + .075 * math.sin(a)) for a in [PI * i / 16 for i in range(17)]] + [(x, .079 * math.cos(a), .335 + .068 * math.sin(a)) for a in [PI * i / 16 for i in range(16, -1, -1)]] for x in [-.15 + .3 * i / 8 for i in range(9)]], gr, crease=60); [lathe([(0, 0), (.085, 0), (.085, .008), (0, .008)], br, (s * .15, 0, .335), (0, PI / 2, 0), 32) for s in (-1, 1)] if 0 else None; tube([(-.12, 0, .36), (.12, 0, .36)], .018, cr, 12, smooth=False); tube([(.05, -.02, .33), (.05, -.02, .24)], .002, br, 6, smooth=False); ball(.007, (.05, -.02, .235), br, sub=2)
def _makara(x, y, z, r, dolu):
    al, br, dk = mat("#c9ced2", .35, 0, .3), mat("#5a3a24"), mat("#2f3338"); lathe([(.03, 0), (r * dolu, 0), (r * dolu, .007), (.03, .007)], br, (x, y - .002, z), (PI / 2, 0, 0), 48)
    for yy in (.0015, -.010): ring(r, .0025, al, (x, y + yy, z), (PI / 2, 0, 0), 56, 8); lathe([(0, 0), (.032, 0), (.032, .002), (0, .002)], al, (x, y + yy, z), (PI / 2, 0, 0), 32); [prism([(.02, -.014), (r, -.022), (r, .022), (.02, .014)], .0018, al, (x, y + yy, z), (0, a + .3, 0)) for a in (0, 2 * PI / 3, 4 * PI / 3)]
    lathe([(0, 0), (.012, 0), (.010, .018), (0, .018)], dk, (x, y - .008, z), (PI / 2, 0, 0), 20)
def makara_teyp():
    """Makaralı ses kayıt cihazı, dik panel: iki makara, ibreler, düğmeler. 0.46 x 0.52 x 0.2 m, köken dibi, ön yüz -y."""
    g, d, al, kg, w = mat("#6a7370"), mat("#2f3338"), mat("#c9ced2", .35, 0, .3), mat("#f0e4c4"), mat("#5f3820"); rbox((.48, .2, .53), (0, 0, .275), w, .012); rbox((.44, .02, .49), (0, -.095, .275), g, .008); [_makara(s * .112, -.112, .395, .098, q) for s, q in ((-1, .86), (1, .55))]
    rbox((.12, .03, .05), (0, -.115, .255), al, .008); [lathe([(0, 0), (.011, 0), (.011, .03), (0, .03)], al, (s * .1, -.105, .27), (PI / 2, 0, 0), 18) for s in (-1, 1)]; tube([(-.19, -.116, .36), (-.1, -.12, .259), (0, -.128, .252), (.1, -.12, .259), (.166, -.116, .37)], .0022, mat("#5a3a24"), 4, smooth=False)
    for s in (-1, 1): rbox((.11, .012, .07), (s * .12, -.108, .165), d, .005); rbox((.095, .006, .052), (s * .12, -.114, .168), kg, .003); tube([(s * .12, -.1185, .146), (s * .12 + .028 * s, -.1185, .186)], .0013, mat("#a8342a"), 4, smooth=False)
    for i in range(5): rbox((.045, .03, .022), (-.11 + i * .055, -.112, .085), mat("#a8342a") if i == 4 else kg, .004)
    for x in (-.185, .185): lathe([(0, 0), (.02, 0), (.018, .022), (.012, .024), (0, .024)], d, (x, -.105, .09), (PI / 2, 0, 0), 24)
    for s in (-1, 1): lathe([(0, 0), (.02, 0), (.018, .012), (0, .012)], d, (s * .18, 0, 0), seg=16)
def dosya_dolabi():
    """Dört çekmeceli çelik dosya dolabı 0.5 x 1.36 m; köken dibi, ön yüz -y. Etiketler boş."""
    g, g2, m, kg = mat("#7f8a82"), mat("#6a756d"), mat("#c9ced2", .35, 0, .3), mat("#f0e4c4"); rbox((.5, .62, 1.34), (0, 0, .69), g, .012); rbox((.48, .58, .03), (0, 0, .015), mat("#2f3338"), .004)
    for i in range(4): z = .2 + i * .325; rbox((.455, .025, .30), (0, -.315, z), g2, .01); rbox((.13, .012, .055), (0, -.330, z + .075), m, .004); rbox((.11, .006, .038), (0, -.336, z + .075), kg, .001); tube([(-.06, -.325, z - .005), (-.055, -.355, z - .01), (.055, -.355, z - .01), (.06, -.325, z - .005)], .009, m, 8, smooth=False); lathe([(0, 0), (.011, 0), (.011, .008), (0, .008)], m, (.18, -.327, z + .1), (PI / 2, 0, 0), 14)
def ayakli_tahta():
    """Ayaklı kara tahta: yazı yüzü 1.5 x 1.0 m, ortası (0, -0.03, 1.55); tebeşir, silgi. Köken ayakların ortası."""
    w, bd, kg = mat("#8a5a34"), mat("#26382f"), mat("#f4f0e6"); rbox((1.5, .03, 1.0), (0, 0, 1.55), bd, 0); [rbox((1.64, .06, .07), (0, -.005, 1.55 + s * .535), w, .012) for s in (-1, 1)]; [rbox((.07, .056, 1.0), (s * .785, -.005, 1.55), w, .010) for s in (-1, 1)]; [tube([(s * .80, .01, 1.55), (s * .895, .01, 1.55)], .013, mat("#c9ced2", .35, 0, .3), 14, smooth=False) for s in (-1, 1)]; [lathe([(0, 0), (.028, 0), (.028, .02), (0, .022)], mat("#2f3338"), (s * .888, .01, 1.55), (0, s * PI / 2, 0), 20) for s in (-1, 1)]; rbox((1.3, .1, .02), (0, -.07, 1.005), w, .006); [lathe([(0, 0), (.007, 0), (.0065, .07), (0, .07)], kg, (x, -.085, 1.023), (0, PI / 2, .2 * x), 10) for x in (-.4, -.2, .35)]; rbox((.13, .05, .035), (.1, -.08, 1.033), mat("#5f3820"), .006)
    for s in (-1, 1): rbox((.05, .05, 2.15), (s * .86, .02, 1.075), w, .01); rbox((.06, .62, .05), (s * .86, .02, .05), w, .012); [lathe([(0, 0), (.03, 0), (.03, .022), (0, .022)], mat("#2f3338"), (s * .86, y, .0), seg=18) for y in (-.25, .29)]
def oy(L, yerler, r, kal):
    """Gövde parçalarından ekseni y olan silindirleri oyar (çamurluk boşluğu)."""
    bm = bmesh.new(); [bmesh.ops.create_cone(bm, cap_ends=True, segments=64, radius1=r, radius2=r, depth=kal, matrix=Matrix.Translation(p) @ Matrix.Rotation(PI / 2, 4, "X")) for p in yerler]; c = bpy.data.objects.new("oyuk", fix(bm)); bpy.context.scene.collection.objects.link(c)
    for o in L:
        q = o.modifiers.new("b", "BOOLEAN"); q.object = c; q.operation = "DIFFERENCE"; q.solver = "EXACT"; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); ma = o.data.materials[0]; o.modifiers.clear(); o.data = me; me.materials.clear(); me.materials.append(ma); me.polygons.foreach_set("material_index", [0] * len(me.polygons)); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        if hasattr(me, "set_sharp_from_angle"): me.set_sharp_from_angle(angle=.6)
        else: me.use_auto_smooth = True; me.auto_smooth_angle = .6
    bpy.data.objects.remove(c)
def _jantli(x, y, s, R=.325):
    """Otomobil tekeri: yanakları yuvarlak, dişli lastik, delikli çelik jant, krom göbek kapağı. s: dış yüzün yönü."""
    la, je, cr, dk = mat("#262a30"), mat("#aeb7bd", .4, 0, .2), mat("#c9ced2", .35, 0, .3), mat("#14181c"); q = (PI / 2 if s < 0 else -PI / 2, 0, 0); P_ = [(.205, -.075), (.225, -.092), (.275, -.098), (.308, -.088), (R - .004, -.070), (R, -.045), (R, .045), (R - .004, .070), (.308, .088), (.275, .098), (.225, .092), (.205, .075)]
    lathe(P_, la, (x, y, R), q, 72, close=True); [ring(R - .003, .0035, dk, (x, y + d, R), (PI / 2, 0, 0), 72, 6) for d in (-.03, 0, .03)]; [ring(r_, .0028, la, (x, y + s * .0955, R), (PI / 2, 0, 0), 64, 6) for r_ in (.248, .262)]
    for k in range(44): a = 2 * PI * k / 44; [rbox((.007, .030, .010), (x + (R - .001) * math.sin(a), y + d, R + (R - .001) * math.cos(a)), dk, 0, (0, a, 0)) for d in (-.052, .052)]
    lathe([(.206, .078), (.212, .084), (.206, .088), (.190, .078), (.182, .046), (.150, .030), (.110, .036), (.095, .052), (.0, .052), (0, -.05), (.206, -.05)], je, (x, y, R), q, 64)
    for k in range(8): a = 2 * PI * k / 8 + .2; o = ball(.019, (x + .146 * math.cos(a), y + s * .034, R + .146 * math.sin(a)), dk, (1, .25, 1), 3)
    lathe([(0, .088), (.03, .086), (.055, .076), (.072, .060), (.078, .050), (0, .050)], cr, (x, y, R), q, 48); [lathe([(0, .012), (.009, .010), (.011, 0), (0, 0)], cr, (x + .09 * math.cos(a), y + s * .052, R + .09 * math.sin(a)), q, 6) for a in [2 * PI * k / 5 for k in range(5)]]
def _yuvar(w, h, r, cx=0., cz=0., n=6):
    """Köşesi yuvarlak dikdörtgen (x, z), saat yönünün tersi."""
    return [(cx + sx * (w / 2 - r) + r * math.cos(a0 + PI / 2 * i / n), cz + sz * (h / 2 - r) + r * math.sin(a0 + PI / 2 * i / n)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 3 * PI / 2)) for i in range(n + 1)]
def kesici(parcalar):
    """Oyma kalıbı. parcalar: (dış, iç ya da None, y0, y1, matris ya da None); iç verilirse halka (kapı aralığı) olur."""
    bm = bmesh.new()
    for D_, I_, y0, y1, X in parcalar:
        X = X or Matrix(); n = len(D_); K_ = lambda P, y: [bm.verts.new(X @ V((x, y, z))) for x, z in P]; a, b = K_(D_, y0), K_(D_, y1); [bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k])) for k in range(n)]
        if I_ is None: bm.faces.new(a[::-1]); bm.faces.new(b)
        else: c, d = K_(I_, y0), K_(I_, y1); [bm.faces.new((c[(k + 1) % n], c[k], d[k], d[(k + 1) % n])) for k in range(n)]; [bm.faces.new((a[(k + 1) % n], a[k], c[k], c[(k + 1) % n])) for k in range(n)]; [bm.faces.new((b[k], b[(k + 1) % n], d[(k + 1) % n], d[k])) for k in range(n)]
    return fix(bm)
def oyma(L, me, aci=.6):
    """me kalıbını gövde parçalarından çıkarır; parçaların kendisi yerinde değişir."""
    c = bpy.data.objects.new("oyuk", me); bpy.context.scene.collection.objects.link(c)
    for o in L:
        q = o.modifiers.new("b", "BOOLEAN"); q.object = c; q.operation = "DIFFERENCE"; q.solver = "EXACT"; bpy.context.view_layer.update(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); ma = o.data.materials[0]; o.modifiers.clear(); o.data = m2; m2.materials.clear(); m2.materials.append(ma); m2.polygons.foreach_set("material_index", [0] * len(m2.polygons)); m2.polygons.foreach_set("use_smooth", [True] * len(m2.polygons))
        if hasattr(m2, "set_sharp_from_angle"): m2.set_sharp_from_angle(angle=aci)
        else: m2.use_auto_smooth = True; m2.auto_smooth_angle = aci
    bpy.data.objects.remove(c)
def minibus():
    """1960'ların gözetleme minibüsü, 4.3 x 1.95 m; burnu +x. Ön kapılar, yanda çift kanatlı yük kapısı, arkada kapak: araları gerçekten açık, kolu ve menteşesi var. Köken tekerleklerin altı, ön yüz -y. Yan yazı yeri (-1.0, -0.878, 0.80)."""
    b, b2, cr, gl, la, al, wh, rd, ic, pe, kg, am = mat("#4f6f7a"), mat("#e6dcc2"), mat("#c9ced2", .35, 0, .3), mat("#3f74b0", .6), mat("#262a30"), mat("#aeb7bd", .4, 0, .2), mat("#fff1b8"), mat("#a8342a"), mat("#3a342e"), mat("#8a7a5a"), mat("#f4f0e6"), mat("#d98a2a")
    yan = lambda W, zt: [(-W, .36), (-W - .02, .5), (-W - .015, .95), (-W + .02, 1.05), (-W + .05, 1.55), (-W + .13, zt - .1), (-W + .30, zt), (W - .30, zt), (W - .13, zt - .1), (W - .05, 1.55), (W - .02, 1.05), (W + .015, .95), (W + .02, .5), (W, .36)]; on = lambda z: 1.97 - .22 * (z - .36)
    G1 = loft([[(x + (.10 * max(0, z - 1.0) if k == 0 else 0), y, z) for y, z in yan(W, zt)] for k, (x, W, zt) in enumerate(((-2.1, .78, 1.80), (-2.02, .835, 1.89), (-1.85, .85, 1.93), (1.1, .85, 1.93), (1.42, .845, 1.91)))] + [[(on(z), y, z) for y, z in yan(.80, 1.80)]], b2, crease=32)
    G2 = loft([[(x - (0 if z > .6 else .03 * (abs(x) > 1.9)) * (1 if x > 0 else -1), y, z) for y, z in ((-W, .36), (-W - .02, .5), (-W - .02, .97), (-W + .012, 1.0), (W - .012, 1.0), (W + .02, .97), (W + .02, .5), (W, .36))] for x, W in ((-2.13, .79), (-2.04, .845), (-1.85, .860), (1.5, .860), (1.86, .845), (2.05, .79), (2.13, .69))], b, crease=32)
    TK = (-1.38, 1.28); oy([G1, G2], [(x, s * .80, .36) for x in TK for s in (-1, 1)], .40, .42)
    # kapı ve cam açıklıkları: aralık 9 mm, derin ve karanlık
    e = .0045; halka = lambda w, h, r, cx, cz: (_yuvar(w + 2 * e, h + 2 * e, r + e, cx, cz), _yuvar(w - 2 * e, h - 2 * e, r - e, cx, cz)); KP = [(.66, 1.32, .07, 1.175, 1.125), (.52, 1.32, .05, .505, 1.125), (.52, 1.32, .05, -.027, 1.125)]; CAM = [(.50, .42, .06, 1.155, 1.46), (.38, .40, .05, .505, 1.46), (.38, .40, .05, -.027, 1.46), (.62, .40, .05, -1.20, 1.46)]
    Xa = Matrix.Translation((-2.1, 0, 0)) @ Matrix.Rotation(-PI / 2, 4, "Z"); KA = []
    for s in (-1, 1):
        y0, y1 = sorted((s * .99, s * .70)); z0, z1 = sorted((s * .99, s * .62)); KA += [(*halka(*k), y0, y1, None) for k in KP[:1] + (KP[1:] if s < 0 else [])] + [(_yuvar(w, h, r, x, z), None, z0, z1, None) for w, h, r, x, z in CAM]
    KA += [(*halka(1.12, 1.18, .08, 0, 1.10), -.10, .12, Xa), (_yuvar(.92, .40, .06, 0, 1.46), None, -.12, .18, Xa)]
    Xo = Matrix.Translation((on(1.42), 0, 1.42)) @ Matrix.Rotation(-.2165, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "Z"); KA += [(_yuvar(.62, .46, .07, s * .345, 0), None, -.10, .14, Xo) for s in (-1, 1)]; oyma([G1, G2], kesici(KA))
    sik = lambda P: [(p[0] + (q[0] - p[0]) * k / m, p[1] + (q[1] - p[1]) * k / m) for p, q in zip(P, P[1:] + P[:1]) for m in [max(1, int(math.dist(p, q) / .025))] for k in range(m)]      # eğri gövdeyi izlesin
    fit = lambda P, y, X=None: [tuple((X or Matrix()) @ V((x, y if not callable(y) else y(z), z))) for x, z in sik(P)]; yy = lambda s: (lambda z: s * float(_np.interp(z, (.5, .95, 1.05, 1.55, 1.83), (.87, .865, .83, .80, .72))))
    def cam(P, X, ic_):      # içeri çekilmiş cam + lastik fitil
        bm = bmesh.new(); F_ = fit(P, ic_, X); nF = len(F_); mz = sum((V(p) for p in F_), V()) / nF; mv = bm.verts.new(mz); vv = [bm.verts.new(p) for p in F_]; [bm.faces.new((mv, vv[k], vv[(k + 1) % nF])) for k in range(nF)]; g = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces)); q = ((X or Matrix()).to_3x3() @ V((0, .006, 0))); bmesh.ops.translate(bm, vec=q, verts=[v for v in g["geom"] if isinstance(v, bmesh.types.BMVert)]); ob(fix(bm), gl)
    for s in (-1, 1):
        for w, h, r, x, z in CAM: P_ = _yuvar(w, h, r, x, z); cam(P_, None, lambda q, s=s: yy(s)(q) - s * .022); tube(fit(P_, lambda q, s=s: yy(s)(q) - s * .003), .0095, la, 8, closed=True, smooth=False); tube(fit(_yuvar(w + .022, h + .022, r + .011, x, z), lambda q, s=s: yy(s)(q) + s * .0005), .0035, cr, 6, closed=True, smooth=False)
        rbox((1.72, .01, .46), (.58, s * .626, 1.46), ic, 0); rbox((.66, .01, .46), (-1.2, s * .626, 1.46), ic, 0)
    for s in (-1, 1): P_ = _yuvar(.62, .46, .07, s * .345, 0); cam(P_, Xo, .0 + .018); tube(fit(P_, -.002, Xo), .011, la, 8, closed=True, smooth=False)
    P_ = _yuvar(.92, .40, .06, 0, 1.46); cam(P_, Matrix.Translation((.045, 0, 0)) @ Xa, .018); tube(fit(P_, .0, Matrix.Translation((.045, 0, 0)) @ Xa), .010, la, 8, closed=True, smooth=False)
    rbox((.01, .98, .46), (-1.915, 0, 1.46), ic, 0)
    # perdeler (arka camlar), koltuk sırtı ve direksiyon
    for s in (-1, 1):
        for x0, w in ((-1.2, .60), (.505, .36), (-.027, .36)):
            n = 60; pl = lambda k, d: (x0 - w / 2 + w * k / n, d + .009 * math.sin(k * 1.25)); loft([[(pl(k, 0)[0], yy(s)(z) - s * (.052 + pl(k, 0)[1]), z) for k in range(n + 1)] + [(pl(k, 0)[0], yy(s)(z) - s * (.055 + pl(k, 0)[1]), z) for k in range(n, -1, -1)] for z in [1.25 + .42 * q / 8 for q in range(9)]], pe, crease=180); tube([(x0 - w / 2, yy(s)(1.655) - s * .05, 1.655), (x0 + w / 2, yy(s)(1.655) - s * .05, 1.655)], .005, cr, 8, smooth=False)
    # kapı kolları, menteşeler, basamak
    def kol(x, s, z=1.085): y = yy(s)(z) + s * .012; rbox((.05, .012, .034), (x, y - s * .006, z), cr, .005); tube([(x, y, z), (x, y + s * .026, z), (x - .035, y + s * .030, z), (x - .125, y + s * .026, z)], .0085, cr, 10); lathe([(0, 0), (.008, 0), (.008, .004), (0, .004)], la, (x + .04, y - s * .004, z - .03), (PI / 2 if s < 0 else -PI / 2, 0, 0), 14)
    kol(.965, -1); kol(.965, 1); kol(.345, -1); [lathe([(0, -.035), (.011, -.035), (.011, .035), (0, .035)], cr, (x, s * .876, z), seg=14) for x, s, zz in ((1.512, -1, (.80, 1.0)), (1.512, 1, (.80, 1.0)), (.772, -1, (.62, .94)), (-.294, -1, (.62, .94))) for z in zz]; rbox((1.06, .07, .022), (.24, -.868, .415), la, .006)
    # kuşak, tampon, ışıklar, plaka, ayna, silecek
    [tube([(x, s * .874, .985) for x in (x0, (x0 + x1) / 2, x1)], .011, cr, 8, smooth=False) for s in (-1, 1) for x0, x1 in ((-1.84, -.297), (-.283, .235), (.249, .765), (.779, .838), (.852, 1.497), (1.512, 1.80))]
    for X, sg in ((2.20, 1), (-2.20, -1)):
        loft([[(X - sg * (.03 * abs(y) ** 3 * 2.2 + (.16 if abs(y) > .86 else 0)) + sg * dx, y, .47 + dz) for dx, dz in ((-.02, -.055), (.008, -.045), (.016, 0), (.008, .045), (-.02, .055))] for y in (-.88, -.84, -.7, -.45, -.15, .15, .45, .7, .84, .88)], cr, crease=50); [rbox((.12, .05, .04), (X - sg * .07, y, .47), la, .004) for y in (-.5, .5)]; rbox((.012, .36, .12), (X + sg * .020, 0, .47), kg, .004); rbox((.006, .31, .035), (X + sg * .027, 0, .47), la, .002)
    for s in (-1, 1):
        q = (0, PI / 2, 0); lathe([(.060, .0), (.100, .006), (.112, -.004), (.112, -.06), (.06, -.06)], cr, (2.105, s * .50, .78), q, 40); lathe([(0, .050), (.045, .046), (.080, .026), (.096, .002), (0, .002)], wh, (2.105, s * .50, .78), q, 40); ball(.032, (2.075, s * .70, .66), am, (.5, 1, .8), 3); rbox((.025, .07, .16), (-2.112, s * .70, .78), rd, .01); rbox((.024, .07, .06), (-2.112, s * .70, .655), am, .01)
        tube([(1.58, s * .835, 1.10), (1.62, s * .93, 1.16), (1.62, s * .985, 1.30)], .007, cr, 8); lathe([(0, 0), (.072, 0), (.076, .010), (.05, .026), (0, .030)], cr, (1.612, s * .985, 1.34), (0, PI / 2, 0), 32).scale = (1.25, .85, 1); lathe([(0, 0), (.066, 0), (.066, .002), (0, .002)], gl, (1.609, s * .985, 1.34), (0, PI / 2, 0), 32).scale = (1.25, .85, 1)
        tube([tuple(Xo @ V(p)) for p in ((s * .22, -.014, -.25), (s * .26, -.030, -.12), (s * .44, -.020, .02))], .0045, la, 6); tube([tuple(Xo @ V(p)) for p in ((s * .28, -.012, -.11), (s * .50, -.012, .09))], .006, la, 6, smooth=False)
    rbox((.02, .62, .13), (2.118, 0, .80), la, .012); [rbox((.012, .58, .012), (2.130, 0, .755 + .03 * k), cr, .003) for k in range(4)]; ring(.17, .010, la, (1.42, .36, 1.24), (0, -.9, 0), 36, 8)
    for x in TK:
        for s in (-1, 1): T_ = [PI * k / 28 for k in range(29)]; loft([[(x + .397 * math.cos(t), s * y, .36 + .397 * math.sin(t)) for t in T_] + [(x + .388 * math.cos(t), s * y, .36 + .388 * math.sin(t)) for t in T_[::-1]] for y in (.845, .45)], la, crease=40); prism([(x + .397 * math.cos(t), .36 + .397 * math.sin(t)) for t in T_], .01, la, (0, s * .455, 0)); tube([(x + .405 * math.cos(t), s * .874, .36 + .405 * math.sin(t)) for t in [.0 + PI * k / 24 for k in range(25)]], .015, b, 8); _jantli(x, s * .69, s)
    rbox((3.2, .9, .10), (-.05, 0, .36), la, .02); tube([(-1.0, .5, .30), (-2.05, .5, .27), (-2.24, .5, .26)], .026, al, 12)
    # port bagaj ve anten
    for y in (-.48, .48): tube([(-1.45, y, 2.02), (.95, y, 2.02)], .013, al, 10, smooth=False); [tube([(x, y, 2.02), (x, y + (.04 if y > 0 else -.04), 1.92)], .010, al, 8, smooth=False) for x in (-1.4, -.6, .2, .9)]
    [tube([(x, -.48, 2.02), (x, .48, 2.02)], .010, al, 8, smooth=False) for x in (-1.45, -.97, -.49, 0, .47, .95)]; lathe([(0, 0), (.05, 0), (.045, .03), (.016, .05), (.014, .40), (0, .40)], al, (-.25, .12, 1.93), seg=20); ring(.17, .010, al, (-.25, .12, 2.50), (PI / 2, 0, .5), 48, 10); lathe([(0, 0), (.02, 0), (.018, .03), (0, .035)], la, (-1.72, .5, 1.92), seg=16); tube([(-1.72, .5, 1.94), (-1.80, .5, 2.85)], .0045, al, 6, smooth=False); ball(.011, (-1.80, .5, 2.86), rd, sub=2)
def kedi_sepeti():
    """Hasır örgü kedi sepeti, içinde minder; köken dibi, 0.56 x 0.46 x 0.17 m, minder üstü 0.07."""
    w, w2, ku = mat("#b08a5c"), mat("#8a6a48"), mat("#a8342a"); E = lambda a, k: (.255 * k * math.cos(a), .205 * k * math.sin(a))
    for r_ in range(9):
        z = .012 + r_ * .0155; k = .90 + .10 * math.sin(r_ / 8 * PI / 2); n = 96; tube([(*E(2 * PI * i / n, k + .022 * (1 if (i // 2 + r_) % 2 else -1)), z) for i in range(0, n, 2)], .0085, w if r_ % 2 else w2, 8, closed=True, res=3)
    for i in range(24): a = 2 * PI * i / 24; tube([(*E(a, .9), .005), (*E(a, 1.0), .15)], .006, w2, 6, smooth=False)
    for q in (0, PI): tube([(*E(2 * PI * i / 40, 1.01 + .02 * math.sin(i * PI / 2 + q)), .153 + .008 * math.cos(i * PI / 2 + q)) for i in range(40)], .0095, w, 8, closed=True, res=3)
    lathe([(0, 0), (.9, 0), (.9, .006), (0, .006)], w2, (0, 0, .004), seg=48).scale = (.255, .205, 1); ball(1, (0, 0, .045), ku, (.215, .170, .034), 4, .05, 2, seed=3)
def dosya():
    """Karton dosya, içinde kâğıtlar: 0.32 x 0.42 m, yüzü -y; köken orta. Yazı yüzü y = -0.014."""
    k, kg, m = mat("#c9a46a"), mat("#f4f0e6"), mat("#c9ced2", .35, 0, .3); rbox((.32, .004, .42), (0, .010, 0), k, .001); [rbox((.30, .002, .40), (.004 * i, .006 - i * .004, .004 * i), kg, 0, (0, .012 * (i - 1), 0)) for i in range(3)]; rbox((.32, .004, .42), (0, -.010, 0), k, .001); rbox((.1, .004, .03), (-.08, .010, .222), k, .001); tube([(.1, -.014, .17), (.1, -.014, .215), (.112, -.014, .215), (.112, -.014, .16), (.095, -.014, .16), (.095, -.014, .2)], .0016, m, 6)
def mama_kabi():
    """Mama dolu metal kap; köken dibi, çap 0.16."""
    lathe([(0, .005), (.055, .005), (.062, .012), (.070, .044), (.076, .050), (.081, .049), (.083, .045), (.080, .004), (.077, 0), (0, 0)], mat("#c9ced2", .35, 0, .3), seg=72); r = random.Random(4)
    for i in range(260): a, q = r.uniform(0, 2 * PI), .060 * math.sqrt(r.random()); ball(r.uniform(.0050, .0068), (q * math.cos(a), q * math.sin(a), .030 + .010 * (1 - (q / .06) ** 2) + r.uniform(-.004, .005)), mat("#8a5230"), (1.15, 1, .7), 2, .12, 2, (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 6)), i)
# ------------------------------------------------------------------ akan sokak (film: ilk-gun-taksici): sokak.py bu parçalardan kurar
def _harf(t, boy, loc, m, k=.02):
    """Kabartma yazı, yüzü -y, ortası loc."""
    c = bpy.data.curves.new("y", "FONT"); c.body = t; c.size = boy; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = k; c.offset = boy * .018; o = bpy.data.objects.new("y", c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return ob(me, m, loc, (PI / 2, 0, 0))
def _ev(gen, kat, dukkan, tohum, balkon):
    """Mahalle apartmanı: ön yüz y = 0, köken dibin ortası. Zeminde dükkân ve kapı, üstte kat kat pencere, balkon, saksı, klima, çamaşır, çanak anten; çoğu pencere ışıklı."""
    R = random.Random(tohum); dv, dv2, sv, cv, ck, cl, pd, pd2, dm, tr, ks, kr, yp, kp, tb, al = mat("#d8b48a"), mat("#b98f66"), mat("#f0e6d2"), mat("#f7f2e6"), mat("#3f74b0", .6), mat("#ffe2a0", .9, 0, 0, 1.), mat("#c8503a"), mat("#e8dcc2"), mat("#2f3338"), mat("#a8482f"), mat("#8a5a34"), mat("#b0a89a"), mat("#4f8f3a"), mat("#5a3a28"), mat("#2f5f6a"), mat("#aeb7bd", .4, 0, .2); ZK = 3.5; KH = 2.95; H = ZK + kat * KH + .35; G2 = gen / 2
    rbox((gen, 6., H), (0, 3.02, H / 2), dv, .01); rbox((gen + .10, .16, .22), (0, -.03, ZK - .10), sv, .03); rbox((gen + .30, .42, .20), (0, -.12, H), sv, .05); rbox((gen + .18, .26, .14), (0, -.06, H - .17), sv, .03); [rbox((.12, .24, .16), (-G2 + .2 + i * .42, -.12, H - .29), sv, .02) for i in range(int((gen - .3) / .42) + 1)]
    for i in range(int(gen / .26)): lathe([(.075, 0), (.085, .05), (.085, .52), (.07, .52)], tr, (-G2 + .13 + i * .26, -.28, H + .10), (-PI / 2 + .42, 0, 0), 12)     # kiremit saçak
    for s in (-1, 1): [rbox((.34 - .06 * (i % 2), .07, .34), (s * (G2 - .17), -.02, .2 + i * .40), sv, .02) for i in range(int(H / .40) - 1)]     # köşe taşları
    tube([(G2 - .44, -.10, H - .3), (G2 - .44, -.10, .3), (G2 - .44, -.24, .12)], .045, kr, 10, smooth=False); [ring(.055, .010, dm, (G2 - .44, -.10, z), (0, 0, 0), 16, 6) for z in (1.4, 3.9, 6.6, 9.4) if z < H - .5]
    def pencere_(x, z, w, h, kapi=False):
        isik = R.random() < .62; rbox((w + .22, .10, h + .22), (x, -.01, z + h / 2), cv, .02); rbox((w, .03, h), (x, -.055, z + h / 2), cl if isik else ck, .004)
        for q in (-1, 0, 1): rbox((.055 if q else .07, .05, h), (x + q * (w / 2 - .02), -.075, z + h / 2), cv, .01)
        for zz in (z + .02, z + h - .02, z + h * .74): rbox((w, .05, .05), (x, -.076, zz), cv, .01)
        if isik or R.random() < .5:      # perde: iki yana toplanmış, kıvrımlı
            for q in (-1, 1): cw = w * R.uniform(.14, .30); [tube([(x + q * (w / 2 - .05 - k * .045), -.074, z + h - .05), (x + q * (w / 2 - .05 - k * .040), -.074, z + h * .5), (x + q * (w / 2 - .05 - k * .032), -.074, z + .06)], .026, pd2 if tohum % 2 else pd, 6) for k in range(int(cw / .045))]
        if not kapi:
            rbox((w + .34, .22, .07), (x, -.10, z - .10), sv, .02); rbox((w + .30, .12, .12), (x, -.06, z + h + .17), sv, .03)
            if R.random() < .6: rbox((w * .8, .16, .14), (x, -.22, z + .02), ks, .02); [ball(R.uniform(.05, .085), (x + R.uniform(-.38, .38) * w, -.22 + R.uniform(-.05, .05), z + .13 + R.uniform(0, .07)), yp if i % 3 else pd, sub=1) for i in range(16)]
    S = [-gen * .32, 0, gen * .32]
    for k in range(kat):
        z = ZK + k * KH + .72
        for i, x in enumerate(S):
            if i in balkon:
                pencere_(x, z - .66, 1.25, 2.15, True); bw = gen * .30; rbox((bw, 1.02, .13), (x, -.50, z - .76), sv, .03); rbox((bw - .1, .9, .06), (x, -.46, z - .85), dv2, .02); [tube([(x + q * bw * .36, -.05, z - 1.15), (x + q * bw * .36, -.62, z - .84)], .035, sv, 8) for q in (-1, 1)]
                n = int(bw / .11); [tube([(x - bw / 2 + .04 + j * (bw - .08) / n, -.97, z - .70), (x - bw / 2 + .04 + j * (bw - .08) / n, -.97, z + .22)], .010, dm, 6, smooth=False) for j in range(n + 1)]; [tube([(x + q * (bw / 2 - .04), -.05 - j * .115, z - .70), (x + q * (bw / 2 - .04), -.05 - j * .115, z + .22)], .010, dm, 6, smooth=False) for q in (-1, 1) for j in range(9)]
                tube([(x - bw / 2 + .04, -.02, z + .24), (x - bw / 2 + .04, -.97, z + .24), (x + bw / 2 - .04, -.97, z + .24), (x + bw / 2 - .04, -.02, z + .24)], .022, dm, 8, smooth=False)
                c = R.random()
                if c < .45:      # çamaşır ipi
                    tube([(x - bw / 2, -.92, z + 1.0), (x, -.92, z + .95), (x + bw / 2, -.92, z + 1.0)], .006, dm, 6)
                    for j in range(5): rbox((.24, .016, R.uniform(.30, .50)), (x - bw * .36 + j * bw * .18, -.92, z + .75), [cv, pd, tb, pd2, cv][(j + tohum) % 5], .006, (0, R.uniform(-.05, .05), 0))
                elif c < .8: [(lathe([(0, 0), (.10, 0), (.13, .2), (.115, .2), (0, .17)], tr, (x - bw * .3 + j * bw * .3, -.78, z - .69), seg=20), [ball(R.uniform(.07, .12), (x - bw * .3 + j * bw * .3 + R.uniform(-.1, .1), -.78 + R.uniform(-.1, .1), z - .38 + R.uniform(-.08, .16)), yp, sub=1) for _ in range(9)]) for j in range(3)]
                else: lathe([(0, 0), (.16, .02), (.28, .09), (.285, .10), (.15, .035), (0, .012)], al, (x + bw * .3, -.9, z + .55), (PI / 2 - .5, 0, .5), 32); tube([(x + bw * .3, -.95, z + .24), (x + bw * .3, -.9, z + .55), (x + bw * .28, -1.12, z + .62)], .012, dm, 6)
            else:
                pencere_(x, z, 1.15, 1.45)
                if R.random() < .35: rbox((.72, .28, .50), (x + .2, -.20, z - .48), cv, .03); ring(.17, .012, al, (x + .10, -.345, z - .48), (PI / 2, 0, 0), 28, 6); [tube([(x - .06 + a * .04, -.345, z - .62), (x - .06 + a * .04, -.345, z - .34)], .005, al, 4, smooth=False) for a in range(9)]
    # zemin kat: dükkân vitrini, tente, tabela; yanda apartman kapısı
    x0, x1 = -G2 + .45, G2 - 2.1; xm, w = (x0 + x1) / 2, x1 - x0; rbox((w + .2, .14, 3.0), (xm, -.01, 1.55), tb, .02); rbox((w, .02, 1.75), (xm, -.085, 1.55), cl, 0); rbox((w, .10, .55), (xm, -.06, .36), tb, .02); [rbox((w / 3 - .18, .02, .34), (x0 + w / 6 + i * w / 3, -.118, .36), cv, .014) for i in range(3)]
    for i in range(4): rbox((.09, .10, 1.9), (x0 + i * w / 3, -.10, 1.55), tb, .012)
    for z in (.68, 1.15, 1.62): rbox((w, .05, .03), (xm, -.10, z), ks, .006); [rbox((R.uniform(.10, .20), .05, R.uniform(.16, .36)), (x0 + .18 + j * .29, -.115, z + .14), [pd, pd2, yp, tr, cv, ks][R.randrange(6)], .02) for j in range(int((w - .2) / .29))]     # raflarda mal
    rbox((w + .2, .16, .56), (xm, -.09, 2.86), tb, .02); _harf(dukkan, .42, (xm, -.185, 2.86), mat("#ffe9b0", .9, 0, 0, 1.)); n = int(w / .30)
    for i in range(n): a = x0 - .05 + i * (w + .1) / n; rbox(((w + .1) / n, 1.15, .02), (a + (w + .1) / n / 2, -.66, 2.34), pd if i % 2 else pd2, .004, (.42, 0, 0)); rbox(((w + .1) / n, .014, .20), (a + (w + .1) / n / 2, -1.185, 2.02), pd if i % 2 else pd2, .006)
    xk = G2 - 1.15; rbox((1.35, .12, 2.75), (xk, -.01, 1.42), sv, .03); rbox((1.02, .06, 2.30), (xk, -.05, 1.22), kp, .015); [rbox((.40, .03, .62), (xk + q * .24, -.085, z), cl if z > 1.2 else ks, .01) for q in (-1, 1) for z in (.55, 1.70)]; ball(.035, (xk + .05, -.11, 1.12), al); rbox((1.6, .55, .09), (xk, -.26, 2.86), sv, .02); rbox((1.5, .5, .14), (xk, -.24, .07), kr, .02); ball(.09, (xk, -.20, 2.68), cl)
def apartman_a():
    """Sarı sıvalı apartman 8.4 m, dört katlı, ortası balkonlu; altı fırın. Ön yüz y = 0."""
    _ev(8.4, 4, "FIRIN", 3, (1,))
def apartman_b():
    """Gül kurusu apartman 7.4 m, beş katlı, iki yanı balkonlu; altı manav."""
    _ev(7.4, 5, "MANAV", 8, (0, 2))
def apartman_c():
    """Yeşil apartman 9.0 m, üç katlı, balkonsuz pencereler ve orta balkon; altı eczane."""
    _ev(9.0, 3, "ECZANE", 15, (0,))
def apartman_d():
    """Mavi gri apartman 8.0 m, dört katlı, sağı balkonlu; altı kahve."""
    _ev(8.0, 4, "KAHVE", 22, (1, 2))
def _cephePenceresi(isik, perde, tohum):
    """Tuğla cepheye ev penceresi 1.15 x 1.45: söve, pervaz, perde, çiçeklik. Köken camın alt kenarının ortası, duvar yüzü y = 0."""
    R = random.Random(tohum); sv, cv, c, pd, dm, ks, tr, yp, kr = mat("#f0e6d2"), mat("#f7f2e6"), mat("#ffe2a0", .9, 0, 0, 1.) if isik else mat("#3f74b0", .6), mat(perde), mat("#2f3338"), mat("#8a5a34"), mat("#a8482f"), mat("#4f8f3a"), mat("#c8503a"); w, h = 1.15, 1.45
    rbox((w + .26, .12, h + .24), (0, -.02, h / 2), cv, .02); rbox((w, .03, h), (0, -.075, h / 2), c, .004); rbox((w + .44, .26, .08), (0, -.13, -.13), sv, .025); rbox((w + .40, .14, .15), (0, -.08, h + .19), sv, .03); rbox((w + .54, .22, .06), (0, -.11, h + .29), sv, .02)
    for q in (-1, 0, 1): rbox((.06 if q else .08, .05, h), (q * (w / 2 - .02), -.10, h / 2), cv, .012)
    for z in (.03, h * .72, h - .03): rbox((w, .05, .055), (0, -.10, z), cv, .012)
    for q in (-1, 1): cw = .27; [tube([(q * (w / 2 - .05 - i * .038), -.096, h - .06), (q * (w / 2 - .05 - i * (.036 if i < 4 else .030)), -.096, h * .45), (q * (w / 2 - .05 - i * .030), -.096, .07)], .024, pd, 8) for i in range(int(cw / .038) + 2)]
    rbox((w * .92, .20, .17), (0, -.27, .0), ks, .025); [tube([(q * .36, -.02, -.22), (q * .36, -.30, -.10)], .012, dm, 8, smooth=False) for q in (-1, 1)]; [ball(R.uniform(.045, .075), (R.uniform(-.46, .46), -.27 + R.uniform(-.07, .07), .12 + R.uniform(0, .07)), yp, (1, 1, .8), 1) for _ in range(34)]; [ball(R.uniform(.028, .04), (-.44 + i * .068 + R.uniform(-.02, .02), -.30 + R.uniform(-.06, .05), .20 + R.uniform(-.02, .05)), kr if i % 3 else mat("#f2c43a"), sub=2) for i in range(14)]
def cephe_penceresi():
    """Işıklı ev penceresi, kırmızı perdeli, çiçeklikli; 1.15 x 1.45, köken camın alt kenarının ortası, duvar yüzü y = 0."""
    _cephePenceresi(True, "#c8503a", 4)
def cephe_penceresi_b():
    """Işıklı ev penceresi, krem perdeli; ölçüler cephe_penceresi gibi."""
    _cephePenceresi(True, "#e8dcc2", 9)
def cephe_penceresi_c():
    """Karanlık ev penceresi, mavi perdeli; ölçüler cephe_penceresi gibi."""
    _cephePenceresi(False, "#6fa8c8", 13)
def sokak_yolu():
    """On metrelik sokak parçası, yol y boyunca: asfalt x = -3.9 .. 4.7 (üstü 0), iki yanda bordür ve 1.5 m kaldırım (üstü 0.14); şerit çizgisi x = 1.35."""
    a, c, k, t, dm, yk = mat("#4a4c50"), mat("#f3eee2"), mat("#c9bda8"), [mat("#b0a89a"), mat("#a39a8b"), mat("#bdb4a4")], mat("#2f3338"), mat("#5c4c40"); R = random.Random(5); rbox((8.7, 10.02, .10), (.4, 0, -.05), a, 0)
    [rbox((.13, 2.2, .008), (1.35, y, .002), c, .002) for y in (-2.9, 2.1)]; rbox((.60, .60, .012), (-.9, 1.4, .002), dm, .004); [tube([(R.uniform(-3, 4), -5 + i * 2.2, .001), (R.uniform(-3, 4), -4 + i * 2.2, .001), (R.uniform(-3, 4), -3 + i * 2.2, .001)], .008, yk, 4) for i in range(4)]
    for s, x in ((-1, -3.9), (1, 4.7)):
        [rbox((.17, .96, .22), (x + s * .08, -4.5 + i, .035), k, .025) for i in range(10)]
        [rbox((.47, .47, .10), (x + s * (.41 + i * .485), -4.75 + j * .5, .09 + R.uniform(-.004, .004)), t[R.randrange(3)], .010) for i in range(3) for j in range(20)]
# ------------------------------------------------------------------ yemekhane (Şafak Sayar: Yetenek)
def yemekhane():
    """Yemekhane cephesi 27 m, ön yüz y = 0, köken dip ortası. x -3.2 .. 3.6 arası penceresiz boş duvar (boyanacak yer). Kapı x = -5.6."""
    W, br, st, st2, wh, gr, gl = mat("#d9cfae"), mat("#b0603c"), mat("#a89a88"), mat("#8f8272"), mat("#f6f0e0"), mat("#4f7f34"), mat("#3f74b0"); dk, me, T, cu = mat("#3a4a3c"), mat("#8a9298"), [mat("#b8432a"), mat("#c85033"), mat("#a33a24")], mat("#f4e2b8"); rnd = random.Random(23)
    wins = [-12.2, -9.9, -7.8, 5.0, 7.2, 9.4, 11.6]; x0, x1 = -13.5, 13.5; rbox((27, 6, 4.5), (0, 3.34, 2.25), W, 0); e = [x0] + [v for x in wins for v in (x - .7, x + .7)] + [x1]
    for a, b in zip(e[::2], e[1::2]):
        for p, q in ([(a, -6.35), (-4.85, b)] if a < -5.6 < b else [(a, b)]): rbox((q - p, .34, 4.5), ((p + q) / 2, .17, 2.25), W, 0)
    rbox((1.5, .34, 1.9), (-5.6, .17, 3.55), W, 0)
    for x in wins:
        for a, b in ((0, 1.55), (2.95, 4.5)): rbox((1.4, .34, b - a), (x, .17, (a + b) / 2), W, 0)
        rbox((1.4, .02, 1.4), (x, .2, 2.25), gl, 0); [rbox((.09, .08, 1.4), (x + s * .655, .1, 2.25), wh, .012) for s in (-1, 1)]; [rbox((1.4, .08, .09), (x, .1, 2.25 + s * .655), wh, .012) for s in (-1, 1)]; rbox((.06, .06, 1.3), (x, .1, 2.25), wh, .01); rbox((1.3, .05, .05), (x, .1, 2.55), wh, .01)
        rbox((1.7, .24, .08), (x, -.05, 1.5), st, .015); rbox((1.66, .1, .2), (x, -.02, 3.05), st, .02); [tube([(x - .5 + i * .2, -.02, 1.56), (x - .5 + i * .2, -.02, 2.94)], .010, dk, 8, smooth=False) for i in range(6)]; [rbox((1.3, .016, .03), (x, -.02, z), dk, .004) for z in (1.75, 2.72)]
        for s in (-1, 1):
            R = [[(x + s * (.60 - q * .24), .17 + .016 * math.sin(q * 26), 2.9 - v * 1.25) for q in [j / 12 for j in range(13)]] for v in [k / 5 for k in range(6)]]; bm = bmesh.new(); Q = [[bm.verts.new(p) for p in r] for r in R]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(Q, Q[1:]) for j in range(12)]; ob(fix(bm), cu, crease=180)
    for a, b in ((x0 - .02, -6.45), (-4.75, x1 + .02)):       # taş etek
        x = a
        while x < b - .05:
            w = min(rnd.uniform(.42, .78), b - x); rbox((w - .012, .1, .30), (x + w / 2, -.03, .15), rnd.choice((st, st2)), .016); x += w
        x = a - .2
        while x < b - .05:
            l, w = max(x, a), rnd.uniform(.42, .78); r = min(x + w, b); x += w
            if r - l > .06: rbox((r - l - .012, .08, .24), ((l + r) / 2, -.02, .425), rnd.choice((st, st2)), .016)
        sweep([(0, .545), (-.09, .545), (-.10, .58), (-.06, .61), (0, .62)], a, b, st)
    # kapı
    for s in (-1, 1): rbox((.13, .16, 2.66), (-5.6 + s * .80, -.02, 1.33), wh, .015); rbox((.68, .06, 2.45), (-5.6 + s * .35, .12, 1.24), gr, .012); [rbox((.5, .03, h), (-5.6 + s * .35, .085, z), dk, .014) for h, z in ((.7, .55), (1.0, 1.65))]; tube([(-5.6 + s * .08, .06, 1.0), (-5.6 + s * .08, .01, 1.02), (-5.6 + s * .08, .01, 1.24), (-5.6 + s * .08, .06, 1.26)], .012, me, 8)
    rbox((1.9, .2, .16), (-5.6, -.03, 2.72), wh, .02); rbox((2.0, .7, .14), (-5.6, -.36, .07), st, .02); rbox((2.3, .9, .05), (-5.6, -.42, 2.98), gr, .01, (.16, 0, 0)); [tube([(-5.6 + s * .95, 0, 2.6), (-5.6 + s * .95, -.72, 2.88)], .02, dk, 8, smooth=False) for s in (-1, 1)]
    # dökülen sıvanın altından tuğla
    for cx, cz in ((-3.9, 3.55), (3.9, 1.05), (-2.55, .95), (6.15, 3.75), (-8.85, 1.1), (2.9, 3.95), (10.5, 1.0)):
        for r in range(4):
            for c in range(5 - abs(r - 1) % 3):
                if rnd.random() > .14: rbox((.178, .03, .07), (cx + c * .19 + (r % 2) * .09 - .3, -.005, cz + r * .084), br, .012)
    # saçak, kiremit, oluk ve iniş boruları
    sweep([(0, 4.2), (-.08, 4.22), (-.08, 4.3), (-.16, 4.38), (-.16, 4.46), (0, 4.5)], x0, x1, wh); rbox((27.6, .7, .1), (0, -.1, 4.56), gr, .01)
    for i in range(92):
        for k in range(3): tube([(-13.65 + i * .3, -.52 + k * .42, 4.66 + k * .16), (-13.65 + i * .3, -.02 + k * .42, 4.84 + k * .16)], .095, T[rnd.randrange(3)], 12, smooth=False)
    tube([(-13.8, -.58, 4.56), (13.8, -.58, 4.5)], .065, me, 12, smooth=False)
    for x in (-3.55, 4.02): tube([(x, -.56, 4.5), (x, -.5, 4.32), (x, -.10, 4.1), (x, -.10, .35), (x, -.16, .2), (x, -.3, .12)], .05, me, 12, smooth=False); [rbox((.15, .05, .04), (x, -.055, z), dk, .006) for z in (.9, 2.1, 3.3)]
    # baca ve havalandırma
    tube([(8.3, .1, 3.5), (8.3, -.32, 3.5), (8.3, -.5, 3.7), (8.3, -.75, 4.4), (8.3, -.75, 6.2)], .11, me, 16); lathe([(.0, .2), (.2, .06), (.2, .04), (0, .1)], me, (8.3, -.75, 6.32), seg=24); [tube([(8.3 + .1 * math.cos(a), -.75 + .1 * math.sin(a), 6.15), (8.3 + .1 * math.cos(a), -.75 + .1 * math.sin(a), 6.4)], .008, me, 5, smooth=False) for a in (0, 1.6, 3.1, 4.7)]
def islak_boya():
    """Duvara sürülmüş ıslak boya, 1.9 m en, 1.35..3.0 m boy; köken sol alt köşe, y = 0 duvar yüzü, -y'ye 4 mm taşar. Rulo şeritleri, tırtıklı kenar, akıntılar."""
    y, y2 = mat("#ffd83a"), mat("#f2c42a"); rnd = random.Random(8); tops = (2.35, 2.5, 2.28, 2.44, 1.98, 1.55, 1.2)
    for i, h in enumerate(tops):
        x, w = i * .27, .30; n = 40; lo = .0 + .02 * rnd.random(); L = [(x + .012 * noise.noise(V((i * 3., k * .5, 0))) * 2, lo + (h - lo) * k / n) for k in range(n + 1)]; R_ = [(x + w + .012 * noise.noise(V((i * 3. + 9, k * .5, 4))) * 2, lo + (h - lo) * k / n + .03 * noise.noise(V((i, 7, 0)))) for k in range(n + 1)]
        bm = bmesh.new(); A = [[bm.verts.new((l[0] + (r[0] - l[0]) * u, -.0035 - .0008 * (i % 3) - .0012 * math.sin(u * PI * 5 + k * .3), l[1] + (r[1] - l[1]) * u + (.02 * noise.noise(V((i * 5., u * 4, k))) if k in (0, n) else 0))) for u in [q / 12 for q in range(13)]] for k, (l, r) in enumerate(zip(L, R_))]; [bm.faces.new((a[j], a[j + 1], b[j + 1], b[j])) for a, b in zip(A, A[1:]) for j in range(12)]; ob(fix(bm), y if i % 2 else y2, crease=180)
    for i in range(15): x = rnd.uniform(.04, 1.9); z = rnd.uniform(.0, .04); l = rnd.uniform(.05, .22); tube([(x, -.004, z + .05), (x + .004, -.006, z - l * .5), (x, -.007, z - l)], .0048, y, 6); ball(.0085, (x, -.008, z - l), y, (1, .8, 1.5), 2)
    for i in range(46): q = rnd.uniform(.003, .012); ball(q, (rnd.gauss(1.7, .5), -.001, rnd.uniform(-.1, 2.2)), y, (1, .25, 1), 1)
def boya_kovasi():
    """Sarı boya dolu kova; ölçüler kova ile aynı (dibi -0.16, sap 0.34)."""
    kova(); y = mat("#ffd83a"); rnd = random.Random(5); lathe([(0, .088), (.10, .089), (.165, .087), (.176, .093)], y, seg=64, crease=180)
    for a, l in ((-1.9, .15), (-1.35, .22), (-1.1, .09), (-2.5, .12), (.4, .17), (2.6, .2)):
        c, s = math.cos(a), math.sin(a); r = lambda z: .183 + .016 * (z / .15) * .5 if z > .1 else .166 + .018 * (z + .02) / .12; tube([(c * .174, s * .174, .11), (c * .186, s * .186, .165), (c * .201, s * .201, .160), (c * .197, s * .197, .12), (c * (r(.15 - l) + .006), s * (r(.15 - l) + .006), .15 - l)], .0075, y, 10); ball(.0105, (c * (r(.15 - l) + .006), s * (r(.15 - l) + .006), .15 - l), y, (1, 1, 1.4), 2)
    for i in range(18): a = rnd.uniform(0, 2 * PI); z = rnd.uniform(-.12, .08); q = .153 + .034 * (z + .13) / .22; ball(rnd.uniform(.003, .008), (q * math.cos(a), q * math.sin(a), z), y, (1, 1, 1), 1)
def el_arabasi():
    """Çuval yüklü el arabası, +x yönüne gider. Köken iki kolun ucu ortasının altı, zeminde; kollar x = 0, y = ±0.26, z = 0.74."""
    gr, dk, rb, wd, me = mat("#4f7f34"), mat("#2f3338"), mat("#1d2024"), mat("#c98a4a"), mat("#8a9298"); rnd = random.Random(3)
    R = lambda l, w, z, x: [(x + l * math.copysign(abs(math.cos(t)) ** .35, math.cos(t)), w * math.copysign(abs(math.sin(t)) ** .35, math.sin(t)), z(math.cos(t))) for t in [2 * PI * i / 56 for i in range(56)]]
    o = [R(.24, .19, lambda c: .42, .86), R(.30, .235, lambda c: .50 + .01 * c, .88), R(.40, .315, lambda c: .72 + .05 * c, .90), R(.415, .33, lambda c: .735 + .052 * c, .905), R(.40, .315, lambda c: .735 + .052 * c, .90), R(.29, .225, lambda c: .51, .88), R(.23, .18, lambda c: .435, .86)]; loft(o, gr, crease=50); tube([(*p[:2], p[2] + .004) for p in o[3][::2]], .012, gr, 8, closed=True)
    for s in (-1, 1):
        tube([(.02, s * .26, .74), (.3, s * .255, .66), (.55, s * .22, .46), (.95, s * .17, .36), (1.52, s * .07, .215)], .018, dk, 12); tube([(-.01, s * .26, .748), (.13, s * .259, .712)], .026, wd, 14, smooth=False); ball(.027, (-.012, s * .26, .749), wd, sub=2)
        tube([(.55, s * .22, .46), (.60, s * .24, .2), (.64, s * .25, .02), (.78, s * .25, .02), (.86, s * .21, .38)], .014, dk, 10); tube([(1.1, s * .2, .5), (1.52, s * .07, .215)], .011, dk, 8, smooth=False); bolt((1.52, s * .09, .215), me, .02); [bolt((x, s * .19, z), me, .01) for x, z in ((.72, .445), (1.0, .44))]
    lathe([(.155, -.045), (.19, -.05), (.212, -.03), (.217, 0), (.212, .03), (.19, .05), (.155, .045)], rb, (1.52, 0, .217), (PI / 2, 0, 0), 48, close=True); [rbox((.012, .1, .012), (1.52 + .216 * math.cos(a), 0, .217 + .216 * math.sin(a)), rb, .003, (0, -a, 0)) for a in [2 * PI * i / 32 for i in range(32)]]
    lathe([(.05, -.03), (.155, -.012), (.155, .012), (.05, .03)], me, (1.52, 0, .217), (PI / 2, 0, 0), 36, close=True); tube([(1.52, -.1, .217), (1.52, .1, .217)], .014, me, 10, smooth=False)
    for x, y, z, a, k in ((.80, -.10, .69, .1, .86), (.98, .10, .71, -.15, .84), (.88, .0, .86, .7, .84)):      # çuvallar
        m, m2, rp = mat("#b98a4e"), mat("#a87c44"), mat("#e0c890"); n0 = len(bpy.context.collection.objects); ball(.20 * k, (x, y, z), m if k > .92 else m2, (1.25, .82, .62), 4, .2, 2.2, (0, .1, a), int(z * 90)); c, s = math.cos(a), math.sin(a); p = (x + c * .235 * k, y + s * .235 * k, z + .01); ball(.06 * k, p, m if k > .92 else m2, (1.3, 1., .9), 3, .5, 4, (0, 0, a), 4); ring(.040 * k, .008, rp, (x + c * .215 * k, y + s * .215 * k, z + .01), (0, PI / 2, a), 20, 8)
def soyacak():
    """Patates soyacağı 17 cm, sapı aşağıda, kökeni sapın ortası."""
    r, me = mat("#d8352a"), mat("#c9ced2", .3, 0, .35); lathe([(0, -.065), (.010, -.064), (.0135, -.055), (.0115, -.02), (.0135, .02), (.0115, .05), (.008, .055), (0, .055)], r, seg=24); [ring(.0125, .0012, me, (0, 0, z), (0, 0, 0), 20, 6) for z in (-.045, .035)]
    tube([(0, 0, .05), (0, 0, .062), (-.022, 0, .07), (-.026, 0, .10)], .0032, me, 8); tube([(0, 0, .062), (.022, 0, .07), (.026, 0, .10)], .0032, me, 8); [rbox((.052, .0014, .007), (0, y, .096), me, .0005, (q, 0, 0)) for y, q in ((-.0045, .5), (.0045, -.5))]
def patates_yigini():
    """Yere dökülmüş patates yığını 1.3 m çap, 0.55 m yükseklik, etrafında soyulmuş kabuklar. Köken zemin ortası."""
    pa, pe, ins = mat("#a9824a"), mat("#8a6a3c"), mat("#ead9a0"); rnd = random.Random(31); nz = 0
    for lay in range(7):
        z = .045 + lay * .078; R = .60 - lay * .088; n = max(1, int(2 * PI * R / .125)); 
        for r, m in ((R, n), (R - .11, max(0, n - 6))):
            for i in range(m if r > .04 else 0): a = 2 * PI * i / m + lay * .5 + rnd.uniform(-.1, .1); nz += 1; ball(rnd.uniform(.046, .062), (r * math.cos(a), r * math.sin(a), z + rnd.uniform(-.012, .012)), pa, (1.3, .96, .94), 3, .28, 1.4, (rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), rnd.uniform(0, 6)), nz)
    for i in range(6): a = rnd.uniform(0, 6); q = rnd.uniform(.72, .95); ball(.052, (q * math.cos(a), q * math.sin(a), .045), pa, (1.3, .95, .9), 3, .28, 1.4, (0, .1, a), 90 + i)
    for i in range(34):
        a = rnd.uniform(0, 2 * PI); q = rnd.uniform(.66, 1.05); x, y, h, t = q * math.cos(a), q * math.sin(a), rnd.uniform(0, 6), rnd.uniform(.9, 1.9); P = [(k / 9 - .5) * t for k in range(10)]
        for o, m in ((0, pe), (.0016, ins)):
            bm = bmesh.new(); Q = [[bm.verts.new((x + math.cos(h) * .055 * math.sin(p * 1.5) - math.sin(h) * w, y + math.sin(h) * .055 * math.sin(p * 1.5) + math.cos(h) * w, .004 + .034 * (1 - math.cos(p * 1.5)) + o)) for w in (-.011, 0, .011)] for p in P]; [bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])) for A, B in zip(Q, Q[1:]) for j in (0, 1)]; ob(fix(bm), m, crease=180)
# ------------------------------------------------------------------ patates nöbeti (stories/safak-patates)
def _dilim(rnd, loc, r, rot, sk, fl, k=.45, sub=3):
    """Patatesten kesilmiş kalın parça: bir yüzü kabuklu kubbe, öbür yüzü düz ve açık renk et. k: kesim düzlemi (yarıçapın katı)."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); sd = rnd.uniform(0, 50); sc = (rnd.uniform(1.15, 1.45), rnd.uniform(.85, 1.), 1.)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, k), plane_no=(0, 0, 1), clear_inner=True); R = Euler(rot).to_matrix(); L = V(loc)
    kn = [v.co.copy() for v in bm.verts if abs(v.co.z - k) < 1e-4]; kn.sort(key=lambda c: math.atan2(c.y, c.x))
    w = lambda c, q=1.: L + R @ V((c.x * sc[0] * r * q * (1 + .12 * noise.noise(c * 1.6 + V((sd, 0, 0)))), c.y * sc[1] * r * q * (1 + .12 * noise.noise(c * 1.6 + V((sd, 0, 0)))), (c.z - k) * r + .0))
    K = [w(c) for c in kn]; K2 = [w(c, .93) + R @ V((0, 0, -.06 * r)) for c in kn]
    for v in bm.verts: v.co = w(v.co)
    ob(fix(bm), sk, crease=60)
    bm = bmesh.new(); A = [bm.verts.new(p) for p in K]; B = [bm.verts.new(p) for p in K2]; n = len(A); [bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])) for i in range(n)]; bm.faces.new(B); ob(fix(bm), fl, crease=50)
def _serit(P, en, sk, fl, d=.0016):
    """Uzun ince kabuk şeridi: P orta çizgi noktaları, en genişlik. Dışı kabuk, içi et."""
    P = [V(p) for p in P]; L = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); y = t.cross(V((0, 0, 1)) if abs(t.z) < .9 else V((1, 0, 0))).normalized(); nn = y.cross(t).normalized(); q = math.sin(PI * min(1, .12 + .88 * min(i, len(P) - 1 - i) / 6)) if min(i, len(P) - 1 - i) < 3 else 1; L.append((p, y * en / 2 * q, nn))
    for s, m in ((-1, sk), (1, fl)):
        bm = bmesh.new(); R = [[bm.verts.new(p + y * u + nn * (s * d / 2 + .0012 * (1 - u * u))) for u in (-1, -.5, 0, .5, 1)] for p, y, nn in L]; [bm.faces.new((a[j], a[j + 1], b[j + 1], b[j])) for a, b in zip(R, R[1:]) for j in range(4)]; ob(fix(bm), m, crease=180)
def _pat(): return mat("#a9824a"), mat("#ead9a0", two=1)
def patates_soyuk():
    """Soyulmuş bütün patates, 13 cm. Köken ortası."""
    sk, fl = _pat(); ball(.054, (0, 0, 0), fl, (1.28, .94, .98), 4, .22, 1.3, seed=3); rnd = random.Random(4); [ball(.0035, (.06 * math.cos(a), .046 * math.sin(a), .012 * math.sin(5 * a)), sk, (1, 1, .6), 1) for a in (.5, 2.1, 3.9)]
def patates_zar():
    """Dört hamlede zara dönmüş patates: 3.2 cm küp, iki köşesinde kabuk kalmış. Köken ortası."""
    sk, fl = _pat(); rbox((.032, .032, .032), (0, 0, 0), fl, .004, (0, 0, 0), 4); rbox((.010, .010, .004), (.0115, -.0115, .0150), sk, .0015, (0, 0, .4)); rbox((.011, .004, .009), (-.010, -.0150, -.010), sk, .0015, (0, .3, 0))
def patates_copu():
    """İki hamlede kibrit çöpüne dönmüş patates: 7.5 cm x 7 mm, boyu z yönünde. Köken alt ucu."""
    sk, fl = _pat(); rbox((.0075, .0075, .075), (0, 0, .0375), fl, .0015, (0, .02, 0), 3); rbox((.0078, .0078, .012), (.0008, 0, .070), sk, .0015, (0, .02, 0), 3)
def kabuk_serit():
    """Tül gibi, kopmadan soyulmuş kabuk: yukarıdan aşağı sarkan 0.62 m sarmal. Köken üst ucu."""
    sk, fl = _pat(); _serit([(.034 * math.cos(t * 1.0) * min(1, t / 2 + .15), .034 * math.sin(t * 1.0) * min(1, t / 2 + .15), -.62 * (t / 26) ** 1.0) for t in [26 * i / 130 for i in range(131)]], .020, sk, fl)
def kabuk_kalin():
    """Murat'ın tek hamlede kestiği kalın kabuk parçası, 14 cm. Köken ortası."""
    sk, fl = _pat(); _dilim(random.Random(2), (0, 0, 0), .075, (PI / 2, 0, .2), sk, fl, .25, 5)
def _tepe(R, H, n, seed, butun, ins_k=.45):
    sk, fl = _pat(); rnd = random.Random(seed); h = lambda q: H * (1 - (q / R) ** 1.35) if q < R else 0
    bm = bmesh.new(); seg = 48; rr = [i / 9 for i in range(10)]; C = [[bm.verts.new((R * .93 * q * math.cos(a), R * .93 * q * math.sin(a), max(0, h(R * q) - .055) + .02 * noise.noise(V((3 * q * math.cos(a), 3 * q * math.sin(a), seed))))) for a in [2 * PI * j / seg for j in range(seg)]] for q in rr[1:]]; top = bm.verts.new((0, 0, H - .055))
    [bm.faces.new((top, C[0][j], C[0][(j + 1) % seg])) for j in range(seg)]; [bm.faces.new((a[j], b[j], b[(j + 1) % seg], a[(j + 1) % seg])) for a, b in zip(C, C[1:]) for j in range(seg)]; ob(fix(bm), mat("#6a4d2c"), crease=180)
    for i in range(n):
        q = R * math.sqrt((i + .5) / n); a = i * 2.39996 + rnd.uniform(-.15, .15); x, y = q * math.cos(a), q * math.sin(a); eg = math.atan(1.35 * H / R * (q / R) ** .35); z = h(q)
        if i in butun: ball(.056, (x, y, z + .012), sk, (1.3, .95, .97), 3, .28, 1.4, (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 3)), i); continue
        ters = rnd.random() < .5; N_ = Euler((0, eg * .8, a)).to_matrix(); M_ = (N_ @ Euler((rnd.uniform(-.55, .55) + (PI if ters else 0), rnd.uniform(-.55, .55), rnd.uniform(0, 6))).to_matrix()).to_euler(); _dilim(rnd, (x, y, max(.02, z) + (.022 if ters else -.004)), rnd.uniform(.052, .072), M_, sk, fl, rnd.uniform(.3, .55))
    for i in range(int(n * .10)): a = rnd.uniform(0, 2 * PI); q = R * rnd.uniform(1.02, 1.22); _dilim(rnd, (q * math.cos(a), q * math.sin(a), .034 if i % 2 else .004), rnd.uniform(.05, .065), (PI + rnd.uniform(-.1, .1) if i % 2 else rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), rnd.uniform(0, 6)), sk, fl, .4)
def kabuk_dagi():
    """Kalın kesilmiş patates kabuklarından dağ: 1.5 m çap, 0.82 m yükseklik, içinde atılmış bütün patatesler. Köken zemin ortası."""
    _tepe(.75, .82, 620, 5, {7, 24, 41, 77, 103, 140, 166, 201, 233, 270, 322, 365})
def kabuk_tepesi():
    """Küçük kabuk yığını: 0.9 m çap, 0.34 m yükseklik. Köken zemin ortası."""
    _tepe(.45, .34, 210, 9, {12, 50, 88})
def kazan_bos():
    """Çorbasız kazan: dibinde üç küp patates, kenarları su izli. Ölçüler kazan ile aynı, kepçesiz."""
    m, md, br = mat("#aeb7bd", .35, 0, .3), mat("#87929a", .4, 0, .25), mat("#e8b93a", .35, 0, .3); sk, fl = _pat()
    lathe([(0, 0), (.26, 0), (.285, .015), (.292, .04), (.296, .3), (.3, .375), (.31, .385), (.314, .397), (.308, .408), (.296, .406), (.288, .39), (.28, .05), (.262, .032), (0, .03)], m, seg=72); ring(.298, .006, md, (0, 0, .07), seg=72); ring(.301, .005, md, (0, 0, .32), seg=72); ring(.2835, .0016, md, (0, 0, .17), seg=72)
    for s in (-1, 1): tube([(s * .296, -.06, .27), (s * .345, -.055, .285), (s * .36, 0, .29), (s * .345, .055, .285), (s * .296, .06, .27)], .012, br, 10); [rbox((.014, .05, .045), (s * .298, y, .268), md, .005) for y in (-.06, .06)]
    for x, y, a in ((-.052, .012, .4), (.045, -.035, 1.1), (.022, .066, .1)): rbox((.046, .046, .046), (x, y, .0535), fl, .005, (0, 0, a), 4); rbox((.013, .013, .004), (x + .012, y - .010, .0765), sk, .0015, (0, 0, a))
def kazan_kapak():
    """Kazan kapağı: 0.64 m çap, ortası bombeli, üstte kulp. Köken kenar hizası, ortası; kulp z = 0.10."""
    m, md, k = mat("#aeb7bd", .35, 0, .3), mat("#87929a", .4, 0, .25), mat("#2f3338"); lathe([(0, .046), (.12, .043), (.22, .030), (.285, .010), (.312, .006), (.322, .0), (.318, -.008), (.306, -.006), (.282, .002), (.22, .022), (.12, .035), (0, .038)], m, seg=72); ring(.235, .004, md, (0, 0, .0275), seg=72)
    tube([(-.055, 0, .040), (-.055, 0, .085), (-.040, 0, .100), (.040, 0, .100), (.055, 0, .085), (.055, 0, .040)], .010, k, 12); [bolt((s * .055, 0, .044), md, .016, 'z') for s in (-1, 1)]
