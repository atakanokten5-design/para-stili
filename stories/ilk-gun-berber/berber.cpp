// İlk Gün, Bölüm 3: Berber. Gerçekçi dükkân, çizgi karakterler. Çekim süreleri ve altyazı plan.py'den gelir.
#include "kit.h"
#include "kit/people_int.h"
#include "../../kutuphane/kutuphane.h"
using namespace rk;
namespace {
using A = std::shared_ptr<Actor>; using P = std::shared_ptr<World>; using kutuphane::ton;
// ------------------------------------------------------------------ görünüm durumu: her çekim kendi başında kurar, her karede yeniden yazılır
struct Hal { bool sapka = false, kel = false, hasanOturur = false, ferhatOturur = false; double kabar = 0; } HAL;
double on(double yaw) { return clamp(yaw, -1.1, 1.1) * 46; }
void pantolon(Canvas& c, double y, const char* col) { using namespace people; c.fillStyle(Rgba(col)); c.fillRect(-150, y, 300, 200); penStroke(c, {{-90, y - 1}, {0, y + 1.5}, {90, y}}, Rgba(INK), 4.2, 0.7); }
/** Atakan: çizgili gömlek, petrol yeşili askılı önlük, cebinde tarak. */
void cirak(Canvas& c, const people::Body& b, double yaw) {
  using namespace people; const Rgba ink(INK), ap("#2f7f78"), dk("#1d5a55"); const double h = b.h, x = on(yaw);
  for (int i = 0; i < 6; i++) { double y = h * (0.1 + i * 0.125); line(c, {{-100, y - 5}, {x * 0.4, y + 3}, {100, y - 5}}, Rgba("#c94a3a"), 7); } pantolon(c, h * 0.93, "#3a3f55");
  for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 14, 1}, {x + s * 32, -18, 1}, {x + s * 38, 14, 1}, {x + s * 16, 36, 1}}); }, Rgba("#f7efdf"), ink, 1.1, 2.4);
  for (int s : {-1, 1}) penStroke(c, {{x + s * 36, -10}, {x + s * 32, 30}, {x + s * 30, h * 0.34}}, dk, 8, 0.9);
  piece(c, [&] { curve(c, {{x - 36, h * 0.3, 1}, {x, h * 0.325}, {x + 36, h * 0.3, 1}, {x + 42, h * 0.45}, {96, h * 0.56, 1}, {96, h * 0.97, 1}, {0, h}, {-96, h * 0.97, 1}, {-96, h * 0.56, 1}, {x - 42, h * 0.45}}); }, ap, ink, 1.2, 3.2);
  penStroke(c, {{-90, h * 0.58}, {x, h * 0.605}, {90, h * 0.58}}, dk, 4, 0.8); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 - 27, h * 0.66, 54, 32, 5); }, Rgba("#3a938a"), dk, 1, 2.2); line(c, {{x * 0.85, h * 0.66}, {x * 0.85, h * 0.66 + 32}}, dk, 2, false);
  for (int i = 0; i < 5; i++) line(c, {{x * 0.85 - 22 + i * 4, h * 0.66 - 9}, {x * 0.85 - 22 + i * 4, h * 0.66 - 1}}, Rgba("#8a4a20"), 2, false); line(c, {{x * 0.85 - 25, h * 0.66 - 10}, {x * 0.85 - 3, h * 0.66 - 10}}, Rgba("#8a4a20"), 4, false);
}
/** Ferhat: beyaz çift düğmeli berber ceketi, kırmızı papyon. */
void usta(Canvas& c, const people::Body& b, double yaw) {
  using namespace people; const Rgba ink(INK), seam("#9fa9b4"), red("#b8342f"); const double h = b.h, x = on(yaw); pantolon(c, h * 0.92, "#3a3438");
  penStroke(c, {{x + 26, 20}, {x + 22, h * 0.5}, {x + 20, h * 0.92}}, seam, 3, 0.7); for (int i = 0; i < 4; i++) for (int s : {0, 1}) button(c, x + 12 - s * 42, h * (0.3 + i * 0.155), 4.4, Rgba("#c9a24a"));
  for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 20, 1}, {x + s * 34, -18, 1}, {x + s * 42, 12, 1}, {x + s * 18, 34, 1}}); }, Rgba("#ffffff"), ink, 1.1, 2.4);
  piece(c, [&] { c.beginPath(); c.roundRect(x * 0.8 + 32, h * 0.3, 30, 30, 3); }, Rgba("#f4f2ee"), seam, 1, 2); line(c, {{x * 0.8 + 40, h * 0.3 - 10}, {x * 0.8 + 40, h * 0.3 + 4}}, red, 4, false); line(c, {{x * 0.8 + 49, h * 0.3 - 7}, {x * 0.8 + 49, h * 0.3 + 4}}, Rgba("#2f5fb0"), 4, false);
  for (int s : {-1, 1}) { penStroke(c, {{s * 84 + x * 0.2, h * 0.62}, {s * 58 + x * 0.4, h * 0.66}}, seam, 3, 0.2); piece(c, [&] { curve(c, {{x, 26, 1}, {x + s * 24, 13, 1}, {x + s * 25, 40, 1}}); }, red, ink, 1.2, 2.2); } piece(c, [&] { c.beginPath(); c.ellipse(x, 27, 6, 6.4, 0, 0, 2 * PI); }, Rgba("#d2453c"), ink, 1.1, 1.6);
}
/** Hasan amca: kahverengi hırka, açık mavi gömlek. */
void amca(Canvas& c, const people::Body& b, double yaw) {
  using namespace people; const Rgba seam("#5a3c26"), ink(INK); const double h = b.h, x = on(yaw); pantolon(c, h * 0.9, "#4a463f");
  for (int i = -8; i < 9; i++) { double u = i * 13 + x * 0.6; line(c, {{u * 0.9, 0}, {u, h * 0.8}}, rgba(seam, 0.28), 2); } c.fillStyle(Rgba("#7a5436")); c.fillRect(-150, h * 0.8, 300, h * 0.1); penStroke(c, {{-90, h * 0.8}, {90, h * 0.8}}, seam, 2.2, 0.8);
  piece(c, [&] { poly(c, {{x - 30, -20}, {x + 30, -20}, {x + 2, h * 0.5}, {x - 2, h * 0.5}}); }, Rgba("#cfe0ee"), ink, 1.1, 1.6); for (int s : {-1, 1}) piece(c, [&] { poly(c, {{x, 14}, {x + s * 26, -14}, {x + s * 20, 24}}); }, Rgba("#e2eef8"), ink, 1, 1.8);
  penStroke(c, {{x, h * 0.5}, {x + 0.6, h * 0.7}, {x, h * 0.9}}, seam, 2.8, 0.6); for (int i = 0; i < 3; i++) button(c, x + 7, h * (0.56 + i * 0.1), 4.2, Rgba("#e0c48a")); for (int s : {-1, 1}) piece(c, [&] { c.beginPath(); c.roundRect(x * 0.8 + s * 36 - 14, h * 0.62, 28, 22, 3); }, Rgba("#8f6644"), seam, 0.8, 1.8);
}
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
void kasketCiz(Canvas& c, double yaw, double pitch) {
  using namespace people; const Rgba ink(INK), t("#8a7a64"), d("#6e604e"); const double y = -46 + clamp(pitch, -0.22, 0.3) * 62, x = std::sin(yaw) * 52;
  piece(c, [&] { curve(c, {{-104, y + 4, 1}, {-128, y - 26}, {-112, y - 62}, {-46, y - 84}, {x * 0.3 + 16, y - 88}, {104, y - 66}, {128, y - 28}, {104, y + 4, 1}, {x * 0.6, y + 13}}); }, t, ink, 4.5, 7); for (double k : {-0.6, 0., 0.6}) penStroke(c, {{x * 0.4 + k * 30, y - 84}, {x * 0.6 + k * 90, y - 44}, {x * 0.7 + k * 104, y + 4}}, d, 3.4, 0.5);
  piece(c, [&] { curve(c, {{x - 76, y + 1, 1}, {x, y - 9}, {x + 76, y + 1, 1}, {x + 60, y + 18}, {x, y + 26}, {x - 60, y + 18}}); }, d, ink, 3, 5); ell(c, x * 0.3 + 8, y - 88, 9, 5, 0, bothInk(t, ink, 4));
}
constexpr double BACAK_H = 256, BACAK_F = 226, OTUR = 40;
/** Oturanın bedeni örtünün altında kalsın diye daralır; görünen omuz ve kollar kumaşındır. */
void daralt(const char* n, bool otur, double wt, double wm, double wb) { auto& b = const_cast<people::Cast&>(people::castOf(n)).body; b.wt = otur ? 26 : wt; b.wm = otur ? 40 : wm; b.wb = otur ? 44 : wb; }
void uygula(const Hal& h) { HAL = h; daralt("max", h.hasanOturur, 56, 62, 65); daralt("gus", h.ferhatOturur, 60, 80, 84); const_cast<people::Cast&>(people::castOf("max")).legs = h.hasanOturur ? OTUR : BACAK_H; const_cast<people::Cast&>(people::castOf("gus")).legs = h.ferhatOturur ? OTUR : BACAK_F; }
void giydir() {
  static bool oldu = false; if (oldu) return; oldu = true; auto al = [](const char* n) -> people::Cast& { return const_cast<people::Cast&>(people::castOf(n)); };
  auto& a = al("leo"); a.body.col = "#f3ead8"; a.outfit = cirak; a.hair.locks.clear(); a.extra = kirmiziSapka; a.hair.top = 2; a.hair.volume = 7;
  auto& f = al("gus"); f.body.col = "#eeeae2"; f.outfit = usta; f.brow = "#2a2226"; f.extra = [](Canvas& c, double y, double p) { biyik(c, y, p, "#2a2226", 1); HAL.kel ? parlak(c, y, p) : kabarik(c, y, p); };
  auto& h = al("max"); h.body.col = "#a87a50"; h.outfit = amca; h.hair = {}; h.brow = "#8f8a88"; h.extra = [](Canvas& c, double y, double p) { biyik(c, y, p, "#cfcacb", 0.72); HAL.sapka ? kasketCiz(c, y, p) : parlak(c, y, p); };
}
// ------------------------------------------------------------------ yazılar
Tex yazi(const std::string& a, const std::string& b, const std::string& bg, const std::string& fg, int w = 512, int h = 300) {
  return tex(w, h, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, w, h); c.strokeStyle(Rgba(fg)); c.lineWidth(7); c.strokeRect(13, 13, w - 26, h - 26); c.fillStyle(Rgba(fg)); c.textAlign("center");
    auto fit = [&](const std::string& s, double px, double y) { size_t n = 0; for (unsigned char ch : s) n += (ch & 0xC0) != 0x80; c.font("Anton-Regular", std::min(px, w * 1.9 / std::max<size_t>(n, 1))); c.fillText(s, w / 2., y); };
    if (b.empty()) fit(a, h * 0.55, h * 0.70); else { fit(a, h * 0.33, h * 0.44); fit(b, h * 0.28, h * 0.82); } });
}
void as(const N& s, Tex t, double w, double h, vec3 p) { N f = esya("tabela", p, 1, {}, true); f->scl = {w / 1.1, h / 0.64, 1}; s->add(f); s->add(decal(t, w, h, p + vec3{0, 0, 0.014}, {})); }
// ------------------------------------------------------------------ sahne
struct Yer { std::string ne; vec3 at; double r; };
struct Sahne { P w; std::vector<A> k; std::vector<std::string> ad; std::vector<vec3> golge; std::vector<Yer> yer; Hal hal;
  A kim(const std::string& n, vec3 at, vec3 g = {0, -99, 0}) { auto a = w->keep(std::make_shared<Actor>(n, ActorOpt{.at = at, .groundShadow = !kutuphane::GERCEK})); w->add(a->node); k.push_back(a); ad.push_back(n); golge.push_back(g); return a; }
  P bitir(std::vector<Stop> kam, double sure = 2.9) {
    for (double t = 0; t <= sure; t += 0.1) for (size_t i = 0; i < k.size(); i++) { const vec3 f = k[i]->placeAt(t); const bool oturan = golge[i].y > -50;
      for (auto& s : yer) if (!oturan && std::hypot(f.x - s.at.x, f.z - s.at.z) < s.r + 0.2) throw std::runtime_error(kutuphane::CEKIM + ": " + s.ne + " karakterin icinde, t=" + std::to_string(t));
      for (size_t j = 0; j < i; j++) { const vec3 g = k[j]->placeAt(t); if (std::hypot(f.x - g.x, f.z - g.z) < 0.4) throw std::runtime_error(kutuphane::CEKIM + ": iki karakter ic ice"); } }
    for (auto& a : k) a->live(*w); w->camera = cameraPath(std::move(kam));
    if (kutuphane::GERCEK) { Camera c; w->camera(0, c); std::vector<std::pair<std::string, vec3>> q; for (size_t i = 0; i < k.size(); i++) q.push_back({ad[i], golge[i].y > -50 ? golge[i] : k[i]->placeAt(0.6)}); kutuphane::bitir(*w, c, q); } return w; }
};
Sahne bos(const std::string& isik, Hal h, const char* yer, const char* vakit) { giydir(); uygula(h); Sahne s; s.hal = h; s.w = std::make_shared<World>(isik); s.w->tick([h](double, World&) { uygula(h); }); breathe(*s.w, {.place = yer, .time = vakit, .strength = 0.6}); return s; }
void vantilator(const N& g, vec3 p, double yaw) { N v = esya("vantilator", p, 1, euler(0, yaw, 0), true); const vec3 d{std::sin(yaw), 0, std::cos(yaw)}; g->add(v); g->add(esya("vantilator_kanat", p + vec3{0, 1.3, 0} + d * 0.012, 1, euler(0, yaw, 0.3), true)); g->add(esya("vantilator_kafes", p + vec3{0, 1.3, 0} + d * 0.0, 1, euler(0, yaw, 0), true)); }
const vec3 VAN{1.62, 0, -1.15};
/** Ferhat'ın dükkânı. fan: vantilatör durağan takımda mı. */
Sahne dukkan(Hal h = {}, bool fan = true) {
  Sahne s = bos("office", h, "room", "day"); const double z = -2.2; N g = group(); g->add(esya("zemin_dama", {}, 1, {}, true));
  const std::map<std::string, std::string> duvar{{"#aaaaaa", "#e8d3a4"}, {"#666666", "#2f6f68"}, {"#5a5a5a", "#1f4c48"}}; g->add(esya("oda_duvar", {0, 0, z}, 1, {}, true, duvar)); g->add(esya("oda_duvar", {0, 0, 6.3}, 1, euler(0, PI, 0), true, duvar)); g->add(esya("pencere", {-1.3, 2.1, 6.28}, 1.3, euler(0, PI, 0), true));   // arka duvar yalnız aynada görünür
  g->add(esya("berber_tezgahi", {0, 0, z}, 1, {}, true)); for (double x : {-0.66, 0.66}) g->add(esya("berber_aynasi", {x, 1.74, z + 0.05}, 1, {}, true)); g->add(esya("berber_koltugu", {0, 0, 0}, 1, {}, true)); { N l = esya("tavan_lambasi", {0.3, 3.5, z + 1.0}, 1.15, {}, true); g->add(l); }
  as(g, yazi("USTA FERHAT", "%100 DOĞAL SAÇ", "#8f2f26", "#f7ecc8"), 1.3, 0.74, {0, 2.93, z + 0.075}); as(g, yazi("SAÇ 200 TL", "SAKAL 100 TL", "#24403c", "#f7efcf"), 0.84, 0.5, {-1.78, 1.98, z + 0.075}); as(g, yazi("VERESİYE YOK", "SAÇ VAR", "#f0e4c8", "#8f2f26"), 0.84, 0.5, {1.84, 2.62, z + 0.075});
  g->add(esya("berber_diregi", {1.5, 1.95, z + 0.17}, 0.95, {}, true)); g->add(esya("saksi", {-1.85, 0, -1.75}, 1.15, {}, true)); if (fan) vantilator(g, VAN, 0.5); s.w->add(kutuphane::kur(g)); s.w->nearShadow = {{0.2, 0.6, 0}, 10};
  s.yer = {{"koltuk", {0, 0, 0}, 0.34}, {"vantilator", VAN, 0.24}, {"saksi", {-1.85, 0, -1.75}, 0.3}}; for (double x : {-1.2, -0.6, 0., 0.6, 1.2}) s.yer.push_back({"tezgah", {x, 0, z + 0.3}, 0.3}); return s;
}
/** Dükkânın önü. */
Sahne sokak(const std::string& isik, const char* vakit, const std::string& ad, const std::string& alt, std::map<std::string, std::string> boya = {}) {
  Sahne s = bos(isik, {.sapka = true}, "city", vakit); const double z = -1.9; N g = group(); g->add(esya("zemin_tas", {0, -0.02, 3.5}, 1, {}, true)); g->add(esya("berber_cephe", {0, 0, z}, 1, {}, true, boya)); g->add(decal(yazi(ad, alt, boya.empty() ? "#24523f" : "#4a2f5a", "#f7e3a0", 1024, 148), 3.44, 0.48, {-0.45, 3.28, z + 0.166}, {}));
  g->add(esya("berber_diregi", {2.05, 2.0, z + 0.17}, 1, {}, true)); g->add(esya("saksi", {2.0, 0, z + 0.4}, 1.1, {}, true)); g->add(esya("saksi", {-2.95, 0, z + 0.4}, 1.2, {}, true)); s.w->add(kutuphane::kur(g)); s.w->nearShadow = {{0.2, 0.6, 0}, 10}; s.yer = {{"saksi", {2.0, 0, z + 0.4}, 0.25}, {"basamak", {1.15, 0, z + 0.22}, 0.1}}; return s;
}
std::vector<Stop> kamera(vec3 p, vec3 l, double fov = 62, double creep = 0.12, double it = 0) { if (it == 0) return {{.t = 0, .p = p, .look = l, .fov = fov, .creep = creep}}; return {{.t = 0, .p = p + vec3{0, 0, it}, .look = l, .fov = fov}, {.t = 0.02, .p = p, .look = l, .fov = fov, .move = 0.8, .creep = creep, .ease = "soft"}}; }
// ------------------------------------------------------------------ el ve oturma
/** Eşyalar ve el aynı yolu izler; el eşyayı hiç bırakmaz. Birden çok eşya: sec(t) hangisinin göründüğünü söyler. */
void tut(Sahne& s, const A& a, std::vector<N> es, bool sol, std::function<vec3(double)> at, vec3 kavra, std::function<double(double)> don = {}, std::function<int(double)> sec = {}) {
  auto yer = [a, at](double t) { return a->placeAt(t) + at(t); }; const double uz = length(at(0) + kavra - vec3{0, 1.15, 0}); if (uz > 0.88) throw std::runtime_error(kutuphane::CEKIM + ": esya koldan uzak " + std::to_string(uz));
  std::vector<Key> ks; for (double t = 0; t <= 3.1; t += 1 / 30.) { const double r = don ? don(t) : 0; const vec3 q = quat(euler(0, 0, r)) * kavra; Key k; k.t = t <= 0 ? 0 : t - 0.002; k.dur = 0; (sol ? k.gripL : k.gripR) = yer(t) + q; ks.push_back(k); } for (auto& k : ks) a->key(k);
  for (size_t i = 0; i < es.size(); i++) { N e = es[i]; const quat q0 = e->rot; e->pos = yer(0); kutuphane::elde(*s.w, e); s.w->tick([=](double t, World&) { e->pos = yer(t); if (don) e->rot = euler(0, 0, don(t)) * q0; if (sec) e->visible = sec(t) == int(i); }); }
}
/** Koltukta oturan: bacakları önlüğün altında, başı yakanın üstünde. */
A otur(Sahne& s, const std::string& n, Key ilk) {
  Actor olc(n, {}); olc.key(ilk); const double kalk = 1.37 - olc.headAbove() ; A a = s.kim(n, {0, kalk, 0}, {0, -0.05, 0}); a->key(ilk);
  N o = esya("onluk"); o->pos = {0, 0, 0.76}; kutuphane::elde(*s.w, o); return a;
}
const vec3 KES{0.75, 1.74, 0.02};   // havayı kesen makasın yeri (Atakan'a göre)
/** Atakan oturanın başında makasla havayı keser; öbür elinde tarak. */
void kes(Sahne& s, const A& a, double bas = 0, double son = 9) {
  auto git = [=](double t) { const double u = smoothstep(bas, bas + 0.25, t); return KES + vec3{-0.10 * (1 - u) + 0.07 * std::sin(t * 3.1) * u, -0.10 * (1 - u) + 0.022 * std::sin(t * 12.5) * u, 0}; };
  tut(s, a, {esya("makas_kapali", {}, 1.9), esya("makas_acik", {}, 1.9)}, false, git, {-0.196, 0.0, 0.0}, [](double t) { return -0.12 + 0.05 * std::sin(t * 4); }, [=](double t) { return t > bas + 0.2 && t < son && std::fmod(t, 0.25) < 0.14 ? 1 : 0; });
}
void tarakVer(Sahne& s, const A& a) { tut(s, a, {esya("tarak", {}, 1.5, euler(0, 0, 1.2))}, true, [](double t) { return vec3{-0.34, 0.98 + 0.012 * std::sin(t * 5), -0.12}; }, {-0.02, -0.07, 0}); }
const vec3 CIRAK{-0.68, 0, -0.2};
// ------------------------------------------------------------------ çekimler
P kesit1() { Sahne s = dukkan({.hasanOturur = true}); otur(s, "max", {.t = 0, .dur = 0, .face = "content", .pose = "stand"}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = 0.55, .pitch = 0.05}); kes(s, a, -1); tarakVer(s, a); return s.bitir(kamera({-0.16, 1.45, 2.75}, {-0.2, 1.3, 0}, 62, 0.14, 0.45)); }
P kesit2() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "content", .pose = "stand"}); h->key({.t = 1.5, .dur = 0.25, .ease = "back", .face = "happy", .tilt = 3, .pop = 0.4}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = 0.6}).key({.t = 1.0, .dur = 0.2, .tilt = 6, .browR = 10}); kes(s, a, -1); tarakVer(s, a); return s.bitir(kamera({0.5, 1.72, 1.75}, {-0.18, 1.5, 0}, 60, 0.12)); }
P dis1() { Sahne s = sokak("cityDay", "day", "BERBER FERHAT", "", {}); s.hal = {}; s.w->tick([](double, World&) { uygula({}); }); uygula({}); A f = s.kim("gus", {0.45, 0, 0.1}), a = s.kim("leo", {-0.52, 0, 0});
  f->key({.t = 0, .dur = 0, .face = "laugh", .pose = "stand", .yaw = -0.5, .talk = "shout"}).key({.t = 0.01, .dur = 0.18, .ease = "back", .gripL = vec3{-0.02, 1.02, 0.12}}).key({.t = 0.15, .dur = 0.12, .ease = "back", .lean = -7, .pop = 0.7}).key({.t = 1.95, .dur = 0.06, .talk = "off"}); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.25}).key({.t = 1.1, .dur = 0.14, .ease = "back", .face = "glance", .pop = 0.4}); return s.bitir(kamera({-0.1, 1.35, 3.5}, {-0.08, 1.5, 0}, 68, 0.14, 0.35)); }
P tanit1() { Sahne s = dukkan(); A a = s.kim("leo", {-0.62, 0, 0.5}), f = s.kim("gus", {0.72, 0, 0.1}); a->key({.t = 0, .dur = 0, .face = "cheerful", .pose = "stand", .yaw = 0.15}).key({.t = 0.75, .dur = 0.2, .ease = "back", .face = "grin", .pop = 0.6}).key({.t = 1.5, .dur = 0.3, .yaw = 0.6}); f->key({.t = 0, .dur = 0, .face = "smug", .pose = "hipsHands", .yaw = -0.5}).key({.t = 1.1, .dur = 0.2, .tilt = -5, .browL = 9});
  tut(s, a, {esya("supurge")}, true, [](double) { return vec3{-0.4, 0.01, -0.12}; }, {0.03, 0.86, 0}); return s.bitir(kamera({-0.08, 1.42, 3.9}, {-0.04, 1.34, 0}, 64, 0.16, 0.4)); }
P tanit2() { Sahne s = dukkan(); A f = s.kim("gus", {0.82, 0, 0.1}); f->key({.t = 0, .dur = 0, .face = "smug", .pose = "stand", .yaw = -0.3}).key({.t = 1.25, .dur = 0.2, .ease = "back", .face = "wink", .tilt = -6, .pop = 0.6}).key({.t = 2.0, .dur = 0.2, .face = "grin"});
  tut(s, f, {esya("tarak", {}, 1.7)}, false, [](double t) { const double u = std::fmod(t, 0.9) / 0.9, k = smoothstep(0., 0.7, u) * (1 - smoothstep(0.78, 1., u)); return vec3{0.10 + 0.27 * k, 1.80 - 0.10 * k * k + 0.05 * (u > 0.75), 0.06}; }, {0.10, 0.015, 0}, [](double t) { const double u = std::fmod(t, 0.9) / 0.9; return -0.15 - 0.5 * smoothstep(0., 0.7, u) * (1 - smoothstep(0.78, 1., u)); }); return s.bitir(kamera({0.62, 1.55, 1.95}, {0.78, 1.5, 0}, 62, 0.14)); }
P giris() { Sahne s = sokak("cityDay", "day", "BERBER FERHAT", "", {}); A h = s.kim("max", {-0.95, 0, -0.35}); h->key({.t = 0, .dur = 0, .face = "content", .pose = "relaxed", .yaw = 0.7}).key({.t = 0.01, .dur = 1.15, .at = vec3{0.82, 0, -0.75}, .walk = 1}).key({.t = 1.2, .dur = 0.18, .ease = "back", .face = "cheerful", .yaw = 0.25, .pop = 0.6}); return s.bitir(kamera({0.75, 1.3, 3.1}, {0.25, 1.45, -0.5}, 66, 0.1)); }
N kasketEsya() { return esya("kasket", {}, 0.66, euler(0.45, 0.3, 0.12)); }
void kasketVer(Sahne& s, const A& h) { tut(s, h, {kasketEsya()}, true, [](double) { return vec3{-0.40, 0.84, 0.02}; }, {0.09, 0.05, 0.02}); }
P sapka() { Sahne s = dukkan(); A h = s.kim("max", {-0.85, 0, 0.4}); h->key({.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0.35, .talk = "calm"}).key({.t = 0.1, .dur = 0.16, .ease = "back", .tilt = -4, .pop = 0.6}).key({.t = 1.95, .dur = 0.05, .talk = "off"}); kasketVer(s, h); return s.bitir(kamera({-0.72, 1.5, 2.35}, {-0.78, 1.38, 0}, 62, 0.13)); }
P alay1() { Sahne s = dukkan(); A f = s.kim("gus", {0.86, 0, 0.1}); f->key({.t = 0, .dur = 0, .face = "surprised", .pose = "stand", .yaw = -0.45, .talk = "shout"}).key({.t = 0.05, .dur = 0.14, .ease = "back", .lean = 6, .pop = 0.9}).key({.t = 0.62, .dur = 0.16, .ease = "back", .face = "laugh", .pose = "shrug", .lean = -5}).key({.t = 1.5, .dur = 0.05, .talk = "off"}); return s.bitir(kamera({1.05, 1.5, 2.1}, {0.84, 1.48, 0}, 60, 0.12)); }
P alay2() { Sahne s = dukkan(); A f = s.kim("gus", {0.74, 0, 0.15}), h = s.kim("max", {-0.66, 0, 0.35}), a = s.kim("leo", {-0.15, 0, -0.75}); f->key({.t = 0, .dur = 0, .face = "laugh", .pose = "stand", .yaw = -0.5, .lean = -6, .talk = "happy"}).key({.t = 1.05, .dur = 0.06, .talk = "off"}); h->key({.t = 0, .dur = 0, .face = "sad", .pose = "slump", .yaw = 0.4}); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.45});
  tut(s, f, {esya("bez", {}, 1.15)}, true, [](double t) { return vec3{-0.47, 1.27 + 0.03 * std::sin(t * 9), 0.05}; }, {0, 0.02, 0}, [](double t) { return 0.16 * std::sin(t * 9); }); kasketVer(s, h); return s.bitir(kamera({0.04, 1.44, 3.6}, {0.03, 1.35, 0}, 63, 0.12)); }
P ciddi() { Sahne s = dukkan(); A a = s.kim("leo", CIRAK + vec3{0, 0, 0.3}); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.}).key({.t = 0.85, .dur = 0.16, .ease = "back", .face = "stern", .pitch = -0.08, .pop = 0.5}); tarakVer(s, a); tut(s, a, {esya("makas_kapali", {}, 1.5, euler(0, 0, 1.35))}, false, [](double t) { return vec3{0.38, 1.1 + 0.10 * smoothstep(0.8, 1.0, t), -0.1}; }, {-0.03, -0.155, 0}); return s.bitir(kamera({-0.6, 1.5, 1.8}, {-0.66, 1.45, 0}, 58, 0.24)); }
P havayi() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "surprised", .pose = "stand"}); h->key({.t = 0.9, .dur = 0.2, .ease = "back", .face = "content", .gaze = vec2{0, -1}, .pop = 0.4}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "stern", .pose = "stand", .yaw = 0.6}).key({.t = 0.7, .dur = 0.2, .face = "drive", .tilt = 5}); A f = s.kim("gus", {1.0, 0, -0.45}); f->key({.t = 0, .dur = 0, .face = "laugh", .pose = "hipsHands", .yaw = -0.5}).key({.t = 1.0, .dur = 0.12, .ease = "back", .face = "surprised", .pop = 0.7}); kes(s, a, 0.45); tarakVer(s, a); return s.bitir(kamera({0.1, 1.5, 3.2}, {0.08, 1.33, 0}, 62, 0.13, 0.3)); }
P ense() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = -0.3}); h->key({.t = 1.2, .dur = 0.2, .yaw = -0.1, .tilt = -4}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "talk", .pose = "stand", .yaw = 0.55, .talk = "calm"}).key({.t = 0.1, .dur = 0.2, .ease = "back", .lean = 7, .pop = 0.4}).key({.t = 1.7, .dur = 0.06, .talk = "off"}); tarakVer(s, a); tut(s, a, {esya("makas_kapali", {}, 1.5, euler(0, 0, 1.35))}, false, [](double) { return vec3{0.33, 1.02, 0.1}; }, {-0.03, -0.155, 0}); return s.bitir(kamera({-0.95, 1.5, 2.1}, {-0.36, 1.4, 0}, 62, 0.12)); }
P kisa() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0., .talk = "calm"}); h->key({.t = 0.08, .dur = 0.14, .ease = "back", .tilt = 4, .pop = 0.5}).key({.t = 1.0, .dur = 0.12, .ease = "back", .face = "happy", .talk = "off", .pop = 0.4}); return s.bitir(kamera({0.12, 1.5, 1.72}, {0.0, 1.36, 0}, 56, 0.16)); }
P sabir() { Sahne s = dukkan(); A f = s.kim("gus", {0.9, 0, 0.1}); f->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = -0.45}).key({.t = 0.45, .dur = 0.14, .ease = "back", .face = "suspicious", .lean = -6, .pop = 0.5}); return s.bitir(kamera({0.6, 1.5, 2.0}, {0.84, 1.46, 0}, 58, 0.2)); }
P gecmis1() { Sahne s = bos("office", {.sapka = false}, "room", "day"); const double z = -2.2; N g = group(); g->add(esya("zemin_dama", {}, 1, {}, true, {{"#3a3436", "#5a4a6a"}})); const std::map<std::string, std::string> d{{"#aaaaaa", "#b9a4cf"}, {"#666666", "#5f4a80"}, {"#5a5a5a", "#42335c"}}; g->add(esya("oda_duvar", {0, 0, z}, 1, {}, true, d)); g->add(esya("oda_duvar", {0, 0, 6.3}, 1, euler(0, PI, 0), true, d)); g->add(esya("berber_tezgahi", {0.1, 0, z}, 1, {}, true)); g->add(esya("berber_aynasi", {0.85, 1.74, z + 0.05}, 1, {}, true)); g->add(esya("saksi", {1.85, 0, -1.7}, 1.1, {}, true));
  as(g, yazi("SAÇI OLMAYAN", "GİRMESİN", "#f4ecd6", "#8f2f26"), 1.35, 0.78, {-0.45, 2.3, z + 0.075}); s.w->add(kutuphane::kur(g)); A h = s.kim("max", {-0.55, 0, 0.1}), b = s.kim("ivy", {0.6, 0, 0}); h->key({.t = 0, .dur = 0, .face = "happy", .pose = "stand", .yaw = 0.4}).key({.t = 0.55, .dur = 0.18, .ease = "back", .face = "sad", .pose = "slump", .pop = 0.5}); b->key({.t = 0, .dur = 0, .face = "stern", .pose = "point", .yaw = -0.5}).key({.t = 0.35, .dur = 0.14, .ease = "back", .lean = -6, .pop = 0.5}); kasketVer(s, h); return s.bitir(kamera({0.0, 1.45, 3.0}, {0.0, 1.42, 0}, 62, 0.13)); }
P gecmis2() { Sahne s = sokak("dusk", "dusk", "SAÇ YOKSA TIRAŞ YOK", "", {{"#2f6a5a", "#5f4a80"}, {"#24523f", "#42335c"}, {"#d8352a", "#3f5f9a"}}); A h = s.kim("max", {0.55, 0, 0.1}); h->key({.t = 0, .dur = 0, .face = "sad", .pose = "slump", .yaw = -0.5, .pitch = 0.12}).key({.t = 0.01, .dur = 1.5, .at = vec3{-0.75, 0, 0.35}, .walk = 1}); return s.bitir(kamera({-0.25, 1.3, 3.3}, {-0.12, 1.5, 0}, 68, 0.08)); }
P ozlem() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0.2}); h->key({.t = 0.95, .dur = 0.25, .ease = "back", .face = "relieved", .tilt = -5, .pop = 0.5}).key({.t = 1.75, .dur = 0.25, .face = "happy", .tilt = 3}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0.5}); tarakVer(s, a); return s.bitir(kamera({0.55, 1.42, 2.3}, {-0.06, 1.24, 0}, 60, 0.26)); }
P ayna() { Sahne s = dukkan({.hasanOturur = true}); A h = otur(s, "max", {.t = 0, .dur = 0, .face = "surprised", .pose = "stand", .yaw = -0.45, .pitch = 0.12}); h->key({.t = 0.4, .dur = 0.16, .ease = "back", .face = "grin", .tilt = 5, .pop = 0.8}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "smug", .pose = "stand", .yaw = 0.5}).key({.t = 0.7, .dur = 0.2, .ease = "back", .browR = 10, .pop = 0.4}); tut(s, a, {esya("el_aynasi", {}, 1.25, euler(0, 0.45, 0.1))}, false, [](double t) { return vec3{0.20, 1.23 + 0.01 * std::sin(t * 5), 0.45}; }, {0.03, -0.25, 0}); return s.bitir(kamera({-0.25, 1.5, 2.3}, {-0.28, 1.38, 0}, 60, 0.12)); }
P veda() { Sahne s = dukkan(); A h = s.kim("max", {-0.05, 0, 0.85}), a = s.kim("leo", {-1.05, 0, 0.75}); h->key({.t = 0, .dur = 0, .face = "happy", .pose = "stand", .yaw = -0.45}).key({.t = 0.3, .dur = 0.16, .ease = "back", .lean = -5, .pop = 0.6}); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.45}).key({.t = 0.65, .dur = 0.16, .ease = "back", .face = "surprised", .pop = 0.8}).key({.t = 1.3, .dur = 0.2, .ease = "back", .face = "cheerful"}); tut(s, h, {esya("para", {}, 1.35)}, true, [](double t) { return vec3{-0.43, 1.1 + 0.05 * smoothstep(0.2, 0.4, t), 0.03}; }, {0, -0.01, 0}); return s.bitir(kamera({-0.5, 1.45, 3.35}, {-0.52, 1.36, 0.7}, 62, 0.14)); }
P kahkaha() { Sahne s = dukkan({.kabar = 4}, true); A f = s.kim("gus", {0.72, 0, 0.1}); f->key({.t = 0, .dur = 0, .face = "laugh", .pose = "hipsHands", .yaw = -0.2, .lean = -8, .talk = "happy"}); for (int i = 0; i < 9; i++) f->key({.t = 0.1 + i * 0.19, .dur = 0.15, .ease = "back", .tilt = i % 2 ? 6. : -6., .pop = 0.6}); return s.bitir(kamera({0.55, 1.42, 2.5}, {0.8, 1.38, 0}, 62, 0.14)); }
/** Vantilatör başını çevirir: duruşlar sırayla görünür, son duruşta kanat döner. */
P fan() { Sahne s = dukkan({}, false); { N g = group(); g->add(esya("vantilator_ayak", VAN, 1, {}, true)); s.w->add(kutuphane::kur(g)); } const double Y[] = {-1.15, -0.9, -0.62, -0.36, -0.14, 0.}; const double T0 = 0.2, DT = 0.1;
  for (int i = 0; i < 6; i++) { N g = group(); g->add(esya("vantilator_bas", {0, -1.3, 0})); if (i < 5) g->add(esya("vantilator_kafes")); if (i < 5) g->add(esya("vantilator_kanat", {0, 0, 0.012}, 1, euler(0, 0, 0.5 * i))); g->pos = VAN + vec3{0, 1.3, 0}; g->rot = euler(0, Y[i], 0); g->visible = true; kutuphane::elde(*s.w, g); s.w->tick([=](double t, World&) { const int k = t < T0 ? 0 : std::min(5, 1 + int((t - T0) / DT)); g->visible = k == i; }); }
  N b = esya("vantilator_kanat"); b->pos = VAN + vec3{0, 1.3, 0.012}; kutuphane::elde(*s.w, b); s.w->tick([=](double t, World&) { b->visible = t >= T0 + 4 * DT; const double u = std::max(0., t - 0.6); b->rot = euler(0, 0, -9 * u * u - 2 * u); });
  N o = esya("vantilator_kafes"); o->pos = VAN + vec3{0, 1.3, 0.02}; kutuphane::elde(*s.w, o); s.w->tick([=](double t, World&) { o->visible = t >= T0 + 4 * DT; });
  return s.bitir(kamera({VAN.x - 0.06, 1.42, 1.0}, {VAN.x, 1.32, VAN.z}, 48, 0.3)); }
P ucus() { Hal h{}; Sahne s = dukkan(h, true); const double U = 0.42; s.w->tick([=](double t, World&) { uygula({.kel = t >= U, .kabar = t > 0.1 ? 3 + 3 * std::sin(t * 60) : 0}); }); A f = s.kim("gus", {0.3, 0, 0.75}); f->key({.t = 0, .dur = 0, .face = "laugh", .pose = "hipsHands", .yaw = 0.1}).key({.t = U, .dur = 0.08, .face = "surprised", .pose = "stand"}).key({.t = 0.95, .dur = 0.14, .ease = "back", .pitch = -0.2, .gaze = vec2{-0.7, -1}, .pop = 0.6});
  Actor olc("gus", {}); olc.key({.t = 0, .dur = 0, .face = "laugh", .pose = "hipsHands"}); const vec3 bas = vec3{0.3, olc.headAbove() + 0.02, 0.8}; N p = esya("peruk", {}, 0.97); p->pos = bas; kutuphane::elde(*s.w, p); s.w->tick([=](double t, World&) { const double u = std::max(0., t - U); p->visible = t >= U; p->pos = bas + vec3{-0.75 * u - 0.35 * u * u, 0.95 * u - 0.55 * u * u, 0}; p->rot = euler(0, 0, 3.2 * u); });
  return s.bitir(kamera({0.0, 1.5, 3.55}, {0.02, 1.62, 0.7}, 62, 0.08)); }
P kel() { Sahne s = dukkan({.kel = true}); A f = s.kim("gus", {0.72, 0, 0.5}), a = s.kim("leo", {-0.1, 0, -0.75}); f->key({.t = 0, .dur = 0, .face = "surprisedL", .pose = "stand", .yaw = 0.}).key({.t = 0.15, .dur = 0.1, .ease = "back", .face = "shock", .pose = "armsUp", .pop = 1}).key({.t = 0.8, .dur = 0.14, .face = "nervous", .pose = "stand", .sweat = 1}); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.4}).key({.t = 0.6, .dur = 0.14, .ease = "back", .face = "glance", .browR = 10, .pop = 0.4}); return s.bitir(kamera({0.45, 1.5, 2.55}, {0.45, 1.42, 0.3}, 60, 0.18)); }
P son1() { Sahne s = dukkan({.kel = true, .ferhatOturur = true}); A f = otur(s, "gus", {.t = 0, .dur = 0, .face = "sad", .pose = "stand", .yaw = -0.3, .talk = "worried"}); f->key({.t = 0.55, .dur = 0.1, .talk = "off"}).key({.t = 1.08, .dur = 0.14, .ease = "back", .yaw = 0., .talk = "calm", .pop = 0.4}).key({.t = 2.72, .dur = 0.05, .talk = "off"}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.5}).key({.t = 1.9, .dur = 0.14, .ease = "back", .face = "smug", .pop = 0.5}); tarakVer(s, a); tut(s, a, {esya("makas_kapali", {}, 1.5, euler(0, 0, 1.35))}, false, [](double) { return vec3{0.33, 1.02, 0.1}; }, {-0.03, -0.155, 0}); return s.bitir(kamera({0.3, 1.5, 2.2}, {-0.22, 1.36, 0}, 60, 0.14)); }
P son2() { Sahne s = dukkan({.kel = true, .ferhatOturur = true}); A f = otur(s, "gus", {.t = 0, .dur = 0, .face = "nervous", .pose = "stand"}); f->key({.t = 0.9, .dur = 0.2, .ease = "back", .face = "content", .pop = 0.4}); A a = s.kim("leo", CIRAK); a->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = 0.55, .pitch = 0.05}); kes(s, a, -1); tarakVer(s, a); return s.bitir(kamera({-0.16, 1.45, 2.75}, {-0.2, 1.3, 0}, 62, 0.14)); }
}  // namespace
RK_SCENE(berber) {
  auto C = [](std::string ad, P (*f)()) { return Shot{ad, 2, [=] { kutuphane::basla(ad); return f(); }}; };
#define Q(x) C(#x, x)
  Film f = joinShots({Q(kesit1), Q(kesit2), Q(dis1), Q(tanit1), Q(tanit2), Q(giris), Q(sapka), Q(alay1), Q(alay2), Q(ciddi), Q(havayi), Q(ense), Q(kisa), Q(sabir), Q(gecmis1), Q(gecmis2), Q(ozlem), Q(ayna), Q(veda), Q(kahkaha), Q(fan), Q(ucus), Q(kel), Q(son1), Q(son2)});
#include "berber_altyazi.h"
  return f;
}
