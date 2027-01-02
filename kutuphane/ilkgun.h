// İlk Gün serisinin ortak kodu: Atakan'ın kepi, Ferhat'ın saçı ve bıyığı, sahne kurucu, tutma, tabela yazısı.
// Kullanım: #include "../../kutuphane/ilkgun.h"; her sahne bos(ışık, durum, yer, vakit) ile başlar. durum(): oyuncuların kıyafeti ve boyu, her karede yeniden yazılır.
#pragma once
#include "kit.h"
#include "kit/people_int.h"
#include "kutuphane.h"
using namespace rk;
namespace {
using A = std::shared_ptr<Actor>; using P = std::shared_ptr<World>; using kutuphane::ton;
struct { double kabar = 0; } HAL;
inline vec3 ara(vec3 a, vec3 b, double u) { return a + (b - a) * u; }
double on(double yaw) { return clamp(yaw, -1.1, 1.1) * 46; }
inline people::Cast& kadro(const char* n) { return const_cast<people::Cast&>(people::castOf(n)); }
void pantolon(Canvas& c, double y, const char* col) { using namespace people; c.fillStyle(Rgba(col)); c.fillRect(-150, y, 300, 200); penStroke(c, {{-90, y - 1}, {0, y + 1.5}, {90, y}}, Rgba(INK), 4.2, 0.7); }
void parlak(Canvas& c, double yaw, double pitch) { using namespace people; const double x = std::sin(yaw) * 34, y = pitch * 30; penStroke(c, {{x - 62, y - 52}, {x - 46, y - 72}, {x - 22, y - 84}}, Rgba("rgba(255,255,255,.95)"), 9, 0.3); ell(c, x - 70, y - 36, 5, 6.5, 0.4, fillInk(Rgba("rgba(255,255,255,.9)"))); }
void biyik(Canvas& c, double yaw, double pitch, const char* col, double k) { using namespace people; const double x = std::sin(yaw) * 62, y = pitch * 40 + 41; piece(c, [&] { curve(c, {{x, y - 9 * k, 1}, {x - 20 * k, y - 15 * k}, {x - 44 * k, y - 4 * k}, {x - 62 * k, y - 15 * k, 1}, {x - 50 * k, y + 11 * k}, {x - 22 * k, y + 12 * k}, {x, y + 3 * k, 1}, {x + 22 * k, y + 12 * k}, {x + 50 * k, y + 11 * k}, {x + 62 * k, y - 15 * k, 1}, {x + 44 * k, y - 4 * k}, {x + 20 * k, y - 15 * k}}); }, Rgba(col), Rgba(INK), 2.4, 3.2); }
/** Ferhat'ın gurur duyduğu saç (peruk): kabarık, geriye taranmış. */
void kabarik(Canvas& c, double yaw, double pitch) {
  using namespace people; const Rgba ink(INK), col("#2a2226"), hi("#6a5860"); const double x = std::sin(yaw) * 40, y = pitch * 46, q = HAL.kabar;
  piece(c, [&] { curve(c, {{-101, 16 + y * 0.3, 1}, {-116, -24}, {-118, -70}, {-100, -106 - q}, {-58, -130 - q}, {0, -143 - q}, {60, -144 - q}, {102, -130 - q}, {119, -102 - q}, {112, -80}, {96, -70, 1}, {114, -52}, {113, -20}, {101, 16 + y * 0.3, 1}, {90, -24}, {x * 0.5 + 74, -48 + y}, {x + 30, -58 + y}, {x - 24, -48 + y}, {x * 0.5 - 70, -38 + y}, {-90, -20}}); }, col, ink, 4, 6);
  for (int i = 0; i < 5; i++) penStroke(c, {{-74 + i * 26. + x * 0.5, -56 + y - i * 4}, {-76 + i * 28., -90 - i * 3 - q * 0.5}, {-44 + i * 29., -116 - q - i * 2}, {6 + i * 21., -128 - q + i * 5}}, rgba(hi, 0.95), 4.2, 0.2);
  penStroke(c, {{-62, -116 - q}, {-10, -131 - q}, {44, -132 - q}}, Rgba("rgba(255,255,255,.75)"), 6, 0.2);
}
void kirmiziSapka(Canvas& c, double yaw, double pitch) {
  using namespace people; const Rgba ink(INK), red("#d0382c"), deep("#8f231c"); const double y = -44 + clamp(pitch, -0.22, 0.3) * 62, x = std::sin(yaw) * 52;
  piece(c, [&] { curve(c, {{-107, y + 6, 1}, {-110, y - 34}, {-90, y - 78}, {-38, y - 99}, {x * 0.3 + 20, y - 101}, {86, y - 82}, {110, y - 36}, {107, y + 6, 1}, {x * 0.6, y + 15}}); }, red, ink, 4.5, 7);
  for (int s : {-1, 1}) penStroke(c, {{x * 0.9 + s * 42, y - 4}, {x * 0.7 + s * 38, y - 60}, {x * 0.4 + s * 12, y - 97}}, deep, 3.6, 0.5); ell(c, x * 0.35 + 6, y - 101, 9, 6, 0, bothInk(red, ink, 4)); penStroke(c, {{-88, y - 50}, {-70, y - 76}, {-44, y - 88}}, Rgba("rgba(255,190,170,.9)"), 5, 0.2);
  piece(c, [&] { curve(c, {{x - 78, y + 2, 1}, {x, y - 10}, {x + 78, y + 2, 1}, {x + 66, y + 19}, {x, y + 29}, {x - 66, y + 19}}); }, Rgba("#b32c22"), ink, 3, 5);
  piece(c, [&] { c.beginPath(); c.ellipse(x * 1.05, y - 42, 21, 21, 0, 0, 2 * PI); }, Rgba("#f6efdf"), ink, 2, 3); for (int s : {-1, 1}) line(c, {{x * 1.05 - 11, y - 42 + s * 9.}, {x * 1.05 + 12, y - 42 - s * 9.}}, deep, 3.4, false);
}
/** Oyuncunun kılığı: gövde rengi, kıyafet çizimi, baş süsü, bacak boyu. Saç sifirla ile kapanır. */
struct Kilik { std::string govde; std::function<void(Canvas&, const people::Body&, double)> kiyafet; std::function<void(Canvas&, double, double)> bas; double bacak = 226; std::string kas = "#2a2226"; double boy = 1; };
inline void giy(const char* n, const Kilik& k) { auto& c = kadro(n); c.body.col = k.govde; c.outfit = k.kiyafet; c.extra = k.bas; c.legs = k.bacak; c.brow = k.kas; c.h = k.boy; }
constexpr double OTUR = 40;
/** Ferhat'ın başı: kabarık saç ve kalın bıyık. Atakan'ın başı: kırmızı kep (saç kısaltılır). */
inline void ferhatBas(Canvas& c, double y, double p) { biyik(c, y, p, "#2a2226", 1); kabarik(c, y, p); }
inline void atakanSac() { auto& a = kadro("leo"); a.hair.locks.clear(); a.hair.top = 2; a.hair.volume = 7; }
// ------------------------------------------------------------------ yazılar
Tex yazi(const std::string& a, const std::string& b, const std::string& bg, const std::string& fg, int w = 512, int h = 300) {
  return tex(w, h, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, w, h); c.strokeStyle(Rgba(fg)); c.lineWidth(7); c.strokeRect(13, 13, w - 26, h - 26); c.fillStyle(Rgba(fg)); c.textAlign("center");
    auto fit = [&](const std::string& s, double px, double y) { size_t n = 0; for (unsigned char ch : s) n += (ch & 0xC0) != 0x80; c.font("Anton-Regular", std::min(px, w * 1.9 / std::max<size_t>(n, 1))); c.fillText(s, w / 2., y); };
    if (b.empty()) fit(a, h * 0.55, h * 0.70); else { fit(a, h * 0.33, h * 0.44); fit(b, h * 0.28, h * 0.82); } });
}
void as(const N& s, Tex t, double w, double h, vec3 p) { N f = esya("tabela", p, 1, {}, true); f->scl = {w / 1.1, h / 0.64, 1}; s->add(f); s->add(decal(t, w, h, p + vec3{0, 0, 0.014}, {})); }
struct Yer { std::string ne; vec3 at; double r; };
struct Sahne { P w; N ata;     /* doluysa oyuncular bu düğüme bağlanır (hareket eden araba) */ std::vector<A> k; std::vector<std::string> ad; std::vector<vec3> golge; std::vector<Yer> yer; std::function<void()> durum;
  A kim(const std::string& n, vec3 at, vec3 g = {0, -99, 0}) { auto a = w->keep(std::make_shared<Actor>(n, ActorOpt{.at = at, .groundShadow = !kutuphane::GERCEK})); ata ? ata->add(a->node) : w->add(a->node); k.push_back(a); ad.push_back(n); golge.push_back(g); if (g.y > -50) for (auto& q : a->node->kids) if (q->order == 3) q->geo = geometry();     /* oturanın ayak altı gölgesi yok */ return a; }
  P bitir(std::vector<Stop> kam, double sure = 2.9) {
    for (double t = 0; t <= sure; t += 0.1) for (size_t i = 0; i < k.size(); i++) { const vec3 f = k[i]->placeAt(t); const bool oturan = golge[i].y > -50;
      for (auto& s : yer) if (!oturan && std::hypot(f.x - s.at.x, f.z - s.at.z) < s.r + 0.2) throw std::runtime_error(kutuphane::CEKIM + ": " + s.ne + " karakterin icinde, t=" + std::to_string(t));
      for (size_t j = 0; j < i; j++) { const vec3 g = k[j]->placeAt(t); if (!oturan && golge[j].y <= -50 && std::hypot(f.x - g.x, f.z - g.z) < 0.4) throw std::runtime_error(kutuphane::CEKIM + ": iki karakter ic ice"); } }
    for (auto& a : k) a->live(*w); w->camera = cameraPath(std::move(kam));
    if (kutuphane::GERCEK) { Camera c; w->camera(0, c); std::vector<std::pair<std::string, vec3>> q; for (size_t i = 0; i < k.size(); i++) q.push_back({ad[i], golge[i].y > -50 ? golge[i] : k[i]->placeAt(0.6)}); kutuphane::bitir(*w, c, q); } return w; }
};
Sahne bos(const std::string& isik, std::function<void()> durum, const char* yer, const char* vakit) { atakanSac(); HAL.kabar = 0; durum(); Sahne s; s.durum = durum; s.w = std::make_shared<World>(isik); s.w->tick([durum](double, World&) { durum(); }); breathe(*s.w, {.place = yer, .time = vakit, .strength = 0.6}); return s; }
std::vector<Stop> kamera(vec3 p, vec3 l, double fov = 62, double creep = 0.12, double it = 0) { if (it == 0) return {{.t = 0, .p = p, .look = l, .fov = fov, .creep = creep}}; return {{.t = 0, .p = p + vec3{0, 0, it}, .look = l, .fov = fov}, {.t = 0.02, .p = p, .look = l, .fov = fov, .move = 0.8, .creep = creep, .ease = "soft"}}; }
/** Eşyalar ve el aynı yolu izler; el eşyayı hiç bırakmaz. Birden çok eşya: sec(t) hangisinin göründüğünü söyler. */
void tut(Sahne& s, const A& a, std::vector<N> es, bool sol, std::function<vec3(double)> at, vec3 kavra, std::function<double(double)> don = {}, std::function<int(double)> sec = {}) {
  auto yer = [a, at](double t) { return a->placeAt(t) + at(t); }; const double uz = length(at(0) + kavra - vec3{0, a->headAbove() - 0.35, 0}); if (uz > 0.88) throw std::runtime_error(kutuphane::CEKIM + ": esya koldan uzak " + std::to_string(uz));
  std::vector<Key> ks; for (double t = 0; t <= 3.1; t += 1 / 30.) { const double r = don ? don(t) : 0; const vec3 q = quat(euler(0, 0, r)) * kavra; Key k; k.t = t <= 0 ? 0 : t - 0.002; k.dur = 0; (sol ? k.gripL : k.gripR) = yer(t) + q; ks.push_back(k); } for (auto& k : ks) a->key(k);
  for (size_t i = 0; i < es.size(); i++) { N e = es[i]; const quat q0 = e->rot; e->pos = yer(0); kutuphane::TUTULAN = true; kutuphane::elde(*s.w, e); kutuphane::TUTULAN = false; s.w->tick([=](double t, World&) { e->pos = yer(t); if (don) e->rot = euler(0, 0, don(t)) * q0; if (sec) e->visible = sec(t) == int(i); }); }
}
/** tut gibi, ama yer dünya koordinatında verilir (oturan oyuncu için). */
void tutD(Sahne& s, const A& a, std::vector<N> es, bool sol, std::function<vec3(double)> yer, vec3 kavra, std::function<double(double)> don = {}, std::function<int(double)> sec = {}) { tut(s, a, es, sol, [a, yer](double t) { return yer(t) - a->placeAt(t); }, kavra, don, sec); }
/** Spiral kablo: bir ucu hareketli eşyanın (uc1, eşyanın kendi ölçüsünde), öbür ucu dünyada uc2 noktasında; ikisine de gerçekten bağlı. cikis: uc2'den çıkış yönü ve uzaklığı, sark: aşağı sarkma, taban: altına inmediği yükseklik. */
void kablo(Sahne& s, const N& e, vec3 uc1, vec3 uc2, vec3 cikis, double sark = 0.30, double taban = -9, int tur = 38, vec3 ara1 = {0, -99, 0}) {
  const int K = tur * 9; auto m = surf("#26282c", {.pattern = Pat::None, .rough = 0.5, .local = true}); m->s.offset = -20000; auto B = std::make_shared<std::vector<N>>(); Geo g = cylinderGeo(0.0032, 0.0032, 1, 7);
  for (int i = 0; i < K; i++) { N n = mesh(g, m); n->order = 150; n->cast = false; s.w->add(n); B->push_back(n); }
  for (int i : {0, 1}) { N n = mesh(sphereGeo(0.0095, 12, 8), m); n->order = 151; n->cast = false; s.w->add(n); B->push_back(n); (void)i; }
  s.w->tick([=](double, World&) { const vec3 a = e->pos + e->rot * (uc1 * e->scl.x), d = e->rot * vec3{0, -1, 0}, p1 = ara1.y > -50 ? ara1 : a + d * sark, p2 = uc2 + cikis; const int M = 160; std::vector<vec3> P; std::vector<double> L{0};
    for (int i = 0; i <= M; i++) { const double u = double(i) / M, v = 1 - u; vec3 q = a * (v * v * v) + p1 * (3 * v * v * u) + p2 * (3 * v * u * u) + uc2 * (u * u * u); q.y = std::max(q.y, std::min(taban, i == M ? uc2.y : taban)); P.push_back(q); if (i) L.push_back(L.back() + length(P[i] - P[i - 1])); }
    auto nokta = [&](double f) { const double l = f * L.back(); int i = int(std::lower_bound(L.begin(), L.end(), l) - L.begin()); i = std::clamp(i, 1, M); const double k = (l - L[i - 1]) / std::max(1e-9, L[i] - L[i - 1]); const vec3 t = normalize(P[i] - P[i - 1]), x = normalize(cross(t, vec3{0, 0, 1})), y = cross(t, x); const double r = 0.0108 * std::min(1., std::min(f, 1 - f) * 22), an = f * tur * 2 * PI; return P[i - 1] + (P[i] - P[i - 1]) * k + (x * std::cos(an) + y * std::sin(an)) * r; };
    vec3 o = nokta(0); for (int i = 0; i < K; i++) { const vec3 q = nokta(double(i + 1) / K), w = q - o; const double l = std::max(1e-5, length(w)); (*B)[i]->pos = (o + q) * 0.5; (*B)[i]->rot = quat::between({0, 1, 0}, w * (1 / l)); (*B)[i]->scl = {1, l * 1.12, 1}; o = q; }
    (*B)[K]->pos = a; (*B)[K + 1]->pos = uc2; });
}
/** Düz (spiral olmayan) kablo: bir ucu hareketli eşyada (uc1), öbür ucu dünyada uc2'de; arada yere iner ve yerde sürünür. p1, p2: eğrinin ara noktaları. */
void kabloDuz(Sahne& s, const N& e, vec3 uc1, vec3 uc2, vec3 p1, vec3 p2, double taban = 0.012, double r = 0.009, const char* renk = "#2f3338") {
  const int K = 110; auto m = surf(renk, {.pattern = Pat::None, .rough = 0.5, .local = true}); auto B = std::make_shared<std::vector<N>>(); Geo g = cylinderGeo(r, r, 1, 10), top = sphereGeo(r * 0.99, 10, 7); auto C = std::make_shared<std::vector<N>>();
  for (int i = 0; i < K; i++) { N n = mesh(g, m), o = mesh(top, m); for (const N& q : {n, o}) { q->order = 45; q->cast = false; s.w->add(q); } B->push_back(n); C->push_back(o); }
  s.w->tick([=](double, World&) { const vec3 a = e->pos + e->rot * (uc1 * e->scl.x); auto P = [&](double u) { const double v = 1 - u; vec3 q = a * (v * v * v) + p1 * (3 * v * v * u) + p2 * (3 * v * u * u) + uc2 * (u * u * u); q.y = std::max(q.y, taban); return q; };
    vec3 o = P(0); for (int i = 0; i < K; i++) { const vec3 q = P(double(i + 1) / K), w = q - o; const double l = std::max(1e-5, length(w)); (*B)[i]->pos = (o + q) * 0.5; (*B)[i]->rot = quat::between({0, 1, 0}, w * (1 / l)); (*B)[i]->scl = {1, l, 1}; (*C)[i]->pos = q; o = q; } });
}
/** Masa arkasında ya da sırada oturan: başın ortası basY yüksekliğinde; bacak boyu durum() içinde OTUR olmalı. Bacakları öndeki masa kartı örter. */
A otur(Sahne& s, const std::string& n, vec3 yer, Key ilk, double basY = 1.34) {
  auto& c = kadro(n.c_str()); if (std::abs(c.legs - OTUR) < 1e-6) {      // bacaklar yere kadar iner: masanın altından görünür, ayaklar yere basar
    auto boy = [&](double l) { c.legs = l; Actor q(n, {}); q.key(ilk); return q.headAbove(); }; const double h0 = boy(OTUR), h1 = boy(OTUR + 100), L = std::max(OTUR, OTUR + (basY - 0.02 - h0) / ((h1 - h0) / 100)); c.legs = L; s.w->tick([n, L](double, World&) { kadro(n.c_str()).legs = L; }); }
  Actor olc(n, {}); olc.key(ilk); A a = s.kim(n, {yer.x, basY - olc.headAbove(), yer.z}, {yer.x, -0.05, yer.z}); a->key(ilk); return a; }
}  // namespace
