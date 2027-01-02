// Yüzün çevresindeki kalın koyu çizgiyi kaldırır (kullanıcı kararı, 2 Ocak 2027). Karakterin `extra` çizimi başlamadan çağrılır: kafa çizilmiş, kep ve bıyık henüz çizilmemiştir.
// Çizginin içindeki ten ve dışındaki (yaka, omuz ya da boşluk) renk olduğu gibi kalır; aradaki koyu halka dıştaki renkle doldurulur, tenin kenarı yumuşatılır.
#pragma once
#include <array>
#include <vector>
namespace yuz {
using namespace rk;
/** kim ve yaw: saçın üstünde kenar renkten değil, kafanın kesiminden bulunur (koyu saç çizgiyle aynı renkte olabilir). */
inline void cizgisiz(Canvas& c, const people::Cast& kim, double yaw) {
  const Affine m = c.getTransform(); const double det = m.a * m.d - m.b * m.c, s = std::sqrt(std::fabs(det)); if (s < 1e-6) return;
  const int W = c.w, H = c.h; const auto src = c.px; constexpr int N = 720; const Rgba ink(people::INK);
  using Renk = std::array<double, 4>;
  auto oku = [&](double a, double r) { const double x = std::cos(a) * r, y = std::sin(a) * r, X = m.a * x + m.c * y + m.e - 0.5, Y = m.b * x + m.d * y + m.f - 0.5; Renk o{}; const int x0 = (int)std::floor(X), y0 = (int)std::floor(Y);
    for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { const int u = x0 + i, v = y0 + j; if (u < 0 || v < 0 || u >= W || v >= H) continue; const double k = (i ? X - x0 : 1 - X + x0) * (j ? Y - y0 : 1 - Y + y0); for (int q = 0; q < 4; q++) o[q] += k * src[(v * (size_t)W + u) * 4 + q]; } return o; };
  const double ik[3] = {ink.r * 255., ink.g * 255., ink.b * 255.};
  auto koyu = [&](const Renk& p) { if (p[3] < 10) return false; double f = 0; for (int q = 0; q < 3; q++) f += std::fabs(p[q] * 255 / p[3] - ik[q]); return f < 26; };
  std::vector<double> ic(N), dis(N); const double ad = std::min(0.5, 0.5 / s);
  const Rgba sc(kim.hair.col); const bool koyuSac = (std::fabs(sc.r - ink.r) + std::fabs(sc.g - ink.g) + std::fabs(sc.b - ink.b)) * 255 < 70;
  for (int i = 0; i < N; i++) { const double a = i * 2 * PI / N, yk = std::max(0., -std::sin(a)); double q = 1; for (int n = 0; n < 5; n++) q += kim.cut.k[n][0] * 0.01 * std::cos((n + 2) * (a - (kim.cut.k[n][1] + yaw * 14) * PI / 180)); double r = 101 * q;
    const Renk t = oku(a, r - 3); const bool sac = t[3] < 10 || t[0] + t[1] + t[2] < 330; if (sac && kim.hair.on) r += kim.hair.volume + kim.hair.top * yk * yk;
    if (!(sac && koyuSac)) { const double son = r + (sac ? 16 : 40), ilk = r; while (r < son && !koyu(oku(a, r + 1))) r += ad; if (r >= son) r = ilk; }   // açılan çene ve kabarık saç kafayı uzatır
    ic[i] = r; r += 1; const double son = r + 26; while (r < son && koyu(oku(a, r))) r += ad; dis[i] = r; }
  auto duz = [&](std::vector<double>& v, bool enBuyuk) { auto o = v; for (int i = 0; i < N; i++) { double t = 0, b = 0; for (int k = -4; k <= 4; k++) { const double q = o[(i + k + N) % N]; t += q; b = std::max(b, q); } v[i] = enBuyuk ? b : t / 9; } };
  duz(ic, false); duz(dis, true);
  const double px = 1 / s; double rx = 200 * s; const int x0 = std::max(0, (int)(m.e - rx)), x1 = std::min(W - 1, (int)(m.e + rx)), y0 = std::max(0, (int)(m.f - rx)), y1 = std::min(H - 1, (int)(m.f + rx));
  for (int Y = y0; Y <= y1; Y++) for (int X = x0; X <= x1; X++) {
    const double dx = X + 0.5 - m.e, dy = Y + 0.5 - m.f, x = (m.d * dx - m.c * dy) / det, y = (-m.b * dx + m.a * dy) / det, r = std::hypot(x, y); if (r < 90 || r > 195) continue;
    double a = std::atan2(y, x); if (a < 0) a += 2 * PI; const double f = a * N / (2 * PI); const int i = (int)f % N, j = (i + 1) % N; const double u = f - std::floor(f), A = ic[i] + (ic[j] - ic[i]) * u, B = dis[i] + (dis[j] - dis[i]) * u;
    if (B - A < 2 * px || r < A - 1.5 * px || r > B + 1.5 * px) continue;
    const double k = clamp((A - r) * s + 0.5); const Renk t = oku(a, A - 2.5 * px), d = oku(a, B + 2 * px); auto* p = &c.px[(Y * (size_t)W + X) * 4]; for (int q = 0; q < 4; q++) p[q] = (uint8_t)std::lround(clamp((t[q] * k + d[q] * (1 - k)) / 255) * 255);
  }
}
/** Motorun hazır karakterleri için: eski ek çizimin önüne yüz temizliğini koyar. Her ad bir kez. */
inline void kisiler(const std::vector<std::string>& adlar) { for (auto& n : adlar) { auto& k = const_cast<people::Cast&>(people::castOf(n)); auto once = k.extra; k.extra = [once, &k](Canvas& c, double y, double p) { cizgisiz(c, k, y); if (once) once(c, y, p); }; } }
}  // namespace yuz
