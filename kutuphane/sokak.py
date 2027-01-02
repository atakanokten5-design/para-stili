"""Akan sokak: giden arabanın arkasında kare kare çizilen mahalle. sahne.py çağırır.
Sokak dünyada durur; taksi ve kamera birlikte -y yönüne gider (motorun +z'si). Karşı şerit x = 2.7, park eden arabalar x = -2.85, evlerin yüzü x = -5.45 ve 6.25."""
import math, random, bpy
from mathutils import Matrix, Vector as V
EVLER = ("apartman_a", "apartman_c", "apartman_d", "apartman_b"); EN = dict(apartman_a=8.4, apartman_b=7.4, apartman_c=9.0, apartman_d=8.0)
RENK = ("#3a6ea5", "#b8382c", "#e8e2d2", "#3f7a4f", "#2f3a48", "#8a4a7a", "#c9ced2")
Y0, Y1 = -46., 92.
ORTAK_F = 156      # paylaşılan sokak çekiminin uzunluğu (kare)
def hazirla(kur):
    """Parçaları boş sahnede kurar (dolu sahnede kurmak dakikalar sürer)."""
    for a in (*EVLER, "sokak_yolu", "sokak_lambasi", "agac", "cop_kovasi"): kur(a, {})
    for r in RENK: kur("araba", {"#f2b51e": r}); kur("araba", {"#f2b51e": r, "#fff1b8": "#f7f2e6", "#ff3a2a": "#d8352a"})
class Sokak:
    def __init__(self, kur, yerlestir, gece, kayma, hiz):
        """kayma: çekimin sokaktaki başlangıç yeri (m). hiz: taksinin başlangıç hızı (m/sn), karşıdan gelenlerin aralığı için."""
        self.o, self.giden, self.isik = [], [], []; R = random.Random(11); kay = kayma % 33.; uc = Matrix.Translation
        def koy(ad, M, boya=None): e = yerlestir(kur(ad, boya or {}), M); self.o.append(e); return e
        for i in range(int((Y1 - Y0) / 10) + 1): koy("sokak_yolu", uc((0, Y0 + 5 + i * 10 - kay % 10, 0)))
        for s, x, j in ((-1, -5.45, 0), (1, 6.25, 2)):
            y = Y0 - kay + (0 if s < 0 else -3.5); k = j
            while y < Y1: ad = EVLER[k % 4]; koy(ad, uc((x, y + EN[ad] / 2, .14)) @ Matrix.Rotation(-s * math.pi / 2, 4, "Z")); y += EN[ad] + .06; k += 1
        for i in range(15):      # lambalar ve ağaçlar: iki kaldırımda sırayla
            s = -1 if i % 2 else 1; y = Y0 + 2 + i * 9.43 - kay % 18.86; x = -4.25 if s < 0 else 5.05; koy("sokak_lambasi", uc((x, y, .14)) @ Matrix.Scale(1.25, 4))
            if gece and -44 < y < 60: L = bpy.data.lights.new("l", "POINT"); L.energy = 210; L.color = (1, .70, .38); L.shadow_soft_size = .16; o = bpy.data.objects.new("l", L); o.location = (x, y, 4.15); bpy.context.scene.collection.objects.link(o); self.isik.append(o)
            koy("agac", uc((-4.5 if s > 0 else 5.35, y + 1.2, .14)) @ Matrix.Rotation(i * 1.3, 4, "Z") @ Matrix.Scale(.62 + .05 * (i % 3), 4))
            if i % 3 == 0: koy("cop_kovasi", uc((x + s * .35, y + 3.1, .14)))
        y = Y0 - kay % 7
        while y < Y1:      # park edenler, burunları bizim yöne
            if R.random() < .72: koy("araba", uc((-2.85 + R.uniform(-.08, .08), y, 0)) @ Matrix.Rotation(R.uniform(-.02, .02), 4, "Z"), {"#f2b51e": R.choice(RENK), "#fff1b8": "#f7f2e6", "#ff3a2a": "#d8352a"})
            y += R.uniform(4.9, 6.6)
        koy("apartman_c", uc((.4, Y1 + 4, 0))); koy("apartman_a", uc((-8.3, Y1 + 4, 0))); koy("apartman_d", uc((9.0, Y1 + 4, 0)))      # sokağın ucu
        for i in range(7): koy_ = koy("araba", Matrix(), {"#f2b51e": RENK[(i * 3 + int(kay)) % 7]}); self.giden.append((koy_, 2.7, -7. - i * (6.6 + hiz) * 1.02 + (kay % 5), 6.6, math.pi))      # karşı şerit: bizden geriye doğru gider
        self.giden.append((koy("araba", Matrix(), {"#f2b51e": RENK[int(kay) % 7]}), 0., 17. + kay % 4, -hiz, 0.)); self.giden.append((koy("araba", Matrix(), {"#f2b51e": RENK[(int(kay) + 4) % 7]}), .1, 29. + kay % 6, -hiz, 0.))      # arkadan gelenler
        self.kare(0., 0.)
    def kare(self, t, yol):
        """t anında öbür arabalar; taksi yol kadar -y'ye gitmiş. Arkadan gelenler taksinin yolunu izler."""
        for o, x, y, h, r in self.giden: o.matrix_world = Matrix.Translation((x, (y + h * t) if r else y - yol, 0)) @ Matrix.Rotation(r, 4, "Z")
    def goster(self, v):
        for o in self.o: o.visible_camera = v
