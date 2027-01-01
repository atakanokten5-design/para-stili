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
