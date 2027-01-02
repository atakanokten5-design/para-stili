// 10 deneme sahnesinin ortak dosyası: üniforma, avlu, koğuş, tabelalar, çakışma denetimi.
#pragma once
#include "kit.h"
#include "kit/people_int.h"
#include "kutuphane.h"
using namespace rk;

namespace {
// ------------------------------------------------------------------ üniforma ve kep
void uniform(Canvas& c, const people::Body& b, double yaw, bool sergeant) {
  using namespace people;
  const Rgba seam("#39411f"), dark("#4d5729"), light("#8d9a55"), ink(INK); const double h = b.h, x = clamp(yaw, -1.1, 1.1) * 46;
  weave(c, b, dark, light, sergeant ? 7 : 4);
  rng r(sergeant ? 9 : 5); for (int i = 0; i < 9; i++) ell(c, -70 + 140 * r() + x * 0.5, h * (0.1 + 0.75 * r()), 13 + 9 * r(), 7 + 5 * r(), r() * 2, fillInk(rgba(i % 2 ? dark : light, 0.42)));   // kamuflaj lekeleri
  c.fillStyle(Rgba("#3b2f22")); c.fillRect(-150, h * 0.79, 300, h * 0.085); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.9 - 11, h * 0.78, 22, h * 0.105, 3); }, Rgba("#d9b44a"), ink, 1, 2);   // kemer
  c.fillStyle(Rgba("#454d27")); c.fillRect(-150, h * 0.875, 300, 200);
  penStroke(c, {{x, 30}, {x * 0.95, h * 0.5}, {x * 0.9, h * 0.78}}, seam, 2.8, 0.6); for (int i = 0; i < 3; i++) button(c, x + 7, h * (0.36 + i * 0.14), 3.6, Rgba("#c9b56a"));
  for (int s : {-1, 1}) { piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 + s * 33 - 13, h * 0.37, 26, 24, 3); }, Rgba("#6f7b3f"), seam, 1, 1.8); line(c, {{x * 0.85 + s * 33 - 13, h * 0.37 + 8}, {x * 0.85 + s * 33 + 13, h * 0.37 + 8}}, seam, 1.8, false); }   // cepler
  for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 16, 1}, {x + s * 32, -18, 1}, {x + s * 39, 12, 1}, {x + s * 17, 36, 1}}); }, Rgba("#7f8b4a"), ink, 1.1, 2.4);   // yaka
  if (sergeant) for (int i = 0; i < 3; i++) line(c, {{x - 46, h * 0.29 + i * 7 - 4}, {x - 34, h * 0.29 + i * 7 - 10}, {x - 22, h * 0.29 + i * 7 - 4}}, Rgba("#f2c84b"), 3.6, false);
}
void cap(Canvas& c, double yaw, double pitch, bool sergeant) {
  using namespace people;
  const Rgba ink(INK), cloth(sergeant ? "#59642f" : "#6f7b3f"), deep("#434c24"), lightc("#8d9a55"); const double y = -44 + clamp(pitch, -0.22, 0.3) * 62, x = std::sin(yaw) * 52;
  piece(c, [&] { curve(c, {{-106, y + 6, 1}, {-111, y - 32}, {-98, y - 78}, {-40, y - 97}, {x * 0.3 + 20, y - 99}, {94, y - 82}, {111, y - 34}, {106, y + 6, 1}, {x * 0.6, y + 15}}); }, cloth, ink, 4.5, 7);
  penStroke(c, {{-107, y - 22}, {x * 0.5, y - 13}, {107, y - 22}}, deep, 4.2, 0.8); penStroke(c, {{-88, y - 66}, {x * 0.4, y - 78}, {80, y - 72}}, rgba(lightc, 0.9), 3.4, 0.2);
  piece(c, [&] { curve(c, {{x - 74, y + 1, 1}, {x, y - 9}, {x + 74, y + 1, 1}, {x + 62, y + 16}, {x, y + 25}, {x - 62, y + 16}}); }, Rgba("#4d5729"), ink, 3, 5);   // siperlik
  const double bx = x * 1.05, by = y - 42; if (sergeant) { Pts p; for (int i = 0; i < 10; i++) { double a = -PI / 2 + i * PI / 5, q = i % 2 ? 7.5 : 17; p.push_back({bx + std::cos(a) * q, by + std::sin(a) * q, 1}); } piece(c, [&] { poly(c, p); }, Rgba("#f2c84b"), ink, 2.4, 3); } else ell(c, bx, by, 8, 8, 0, bothInk(Rgba("#d9b44a"), ink, 3));
}
int FACE = 0; double SLIP = 0;   // Murat'ın yüzündeki ek: 1 takma bıyık (SLIP düşme), 2 parke izi, 3 sakal
void faceExtra(Canvas& c, double yaw, double pitch) {
  using namespace people; const double x = std::sin(yaw) * 62, y = pitch * 40; const Rgba ink(INK);
  if (FACE == 1) { c.save(); c.translate(x + SLIP * 16, y + 50 + SLIP * 30); c.rotate(SLIP * 0.5); piece(c, [&] { curve(c, {{0, -11, 1}, {-20, -17}, {-46, -4}, {-62, -15, 1}, {-50, 12}, {-22, 13}, {0, 3, 1}, {22, 13}, {50, 12}, {62, -15, 1}, {46, -4}, {20, -17}}); }, Rgba("#4a2a1a"), ink, 3, 3.5); c.restore(); }
  if (FACE == 2) { for (int i = 0; i < 4; i++) penStroke(c, {{x - 62 + i * 3, y + 30 + i * 11}, {x - 40, y + 32 + i * 11}, {x - 24 + i * 2, y + 31 + i * 11}}, Rgba("#c4694a"), 4, 0.2); for (int i = 0; i < 3; i++) penStroke(c, {{x - 50 + (i % 2) * 14, y + 31 + i * 11}, {x - 50 + (i % 2) * 14, y + 43 + i * 11}}, Rgba("#c4694a"), 3.4, 0.2); }
  if (FACE == 3) { rng r(4); for (int i = 0; i < 46; i++) { double a = PI * (0.12 + 0.76 * r()), q = 62 + 24 * r(); double px = x * 0.6 + std::cos(a) * q, py = y + 4 + std::sin(a) * q * 0.86; line(c, {{px, py}, {px + 1.5, py + 6}}, Rgba("#7a3a1c"), 3, false); } }
}
/** Motorun dosyalarına dokunmadan, yalnız bu filmde kadroyu giydirir. */
void dress() {
  static bool done = false; if (done) return; done = true;
  for (std::string n : {"max", "leo", "gus", "ivy"}) {
    auto& c = const_cast<people::Cast&>(people::castOf(n)); const bool s = n == "gus"; const bool m = n == "max"; auto before = n == "ivy" ? nullptr : c.extra; if (n == "ivy") { c.body = people::castOf("leo").body; c.legs = people::castOf("leo").legs; c.hair = people::castOf("leo").hair; c.hair.col = "#2c2530"; }   // hazır saçı uzun: kepin altında türban gibi duruyordu, kısa asker saçı
    c.body.col = s ? "#66713a" : "#74803f";
    c.hair.locks.clear(); c.hair.strands.clear(); c.hair.closeStrands.clear(); c.hair.closeShine.clear(); c.hair.bumps = 0; c.hair.volume = 2; c.hair.top = 2;
    c.outfit = [s](Canvas& k, const people::Body& b, double y) { uniform(k, b, y, s); };
    c.extra = [s, m, before](Canvas& k, double y, double p) { if (before) before(k, y, p); if (m) faceExtra(k, y, p); cap(k, y, p, s); };
  }
}

// ------------------------------------------------------------------ avlu
Tex sign(const std::string& a, const std::string& b, const std::string& bg, int w = 512, int h = 256) {
  return tex(w, h, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, w, h); c.strokeStyle("#f4ecd6"); c.lineWidth(9); c.strokeRect(13, 13, w - 26, h - 26); c.textAlign("center"); c.fillStyle("#f4ecd6");
    c.font("Anton-Regular", b.empty() ? h * 0.56 : h * 0.32); c.fillText(a, w / 2., b.empty() ? h * 0.72 : h * 0.43); if (!b.empty()) { c.font("Anton-Regular", h * 0.4); c.fillStyle("#f6cf57"); c.fillText(b, w / 2., h * 0.85); } });
}
std::shared_ptr<World> yard(const std::string& lk, const std::string& tm, bool lit = false) {
  dress(); auto w = std::make_shared<World>(lk); if (lk == "cityDay") w->sun({0.45, 0.8, 0.62}); breathe(*w, {.place = "field", .time = tm, .strength = 0.6});
  N s = group(); const double Z = -8.2; kutuphane::avlu(s, lit); s->add(decal(sign("KOĞUŞ", "", "#4d5729"), 1.9, 0.5, {1.04, 3.42, Z + 0.24}, {}));
  s->add(decal(sign("İÇTİMA", "07.00", "#4d5729"), 1.78, 0.97, {-3.85, 1.95, -5.325}, {})); s->add(decal(sign("ŞAFAK", "87", "#8f3b2c"), 1.56, 0.85, {4.5, 1.716, -5.125}, {}));
  w->add(kutuphane::kur(s));
  for (int i = 0; i < 6; i++) w->add(kutuphane::kur(esya("agac", {(i % 2 ? 1 : -1) * (7.2 + (i / 2) * 3.4), 0, -6.45 + (i / 2) * 0.5}, 1.25 + (i % 3) * 0.12, euler(0, i * 1.3, 0), true)));
  w->nearShadow = {{0.6, 0.5, 0}, 12}; w->farShadow.at = {0, 0, -4}; return w;
}

// ------------------------------------------------------------------ ortak araçlar
struct Spot { std::string what; vec3 at; double r; };
struct Stage { std::shared_ptr<World> w; std::vector<std::shared_ptr<Actor>> people; std::vector<Spot> spots; std::vector<vec3> feet; std::vector<std::string> adlar;
  std::shared_ptr<Actor> who(const std::string& n, vec3 at, double base = 0) { auto a = w->keep(std::make_shared<Actor>(n, ActorOpt{.at = at, .base = base, .groundShadow = !kutuphane::GERCEK})); w->add(a->node); people.push_back(a); adlar.push_back(n); return a; }
  /** Yerdeki eşya: karakter bunun içinden geçemez. */
  void solid(const std::string& what, vec3 at, double r) { spots.push_back({what, at, r}); }
  /** Kamera + çakışma denetimi: 3 saniye boyunca her ayak, her yer eşyasından (yarıçap + 0.20 m) uzakta olmalı; iki kişi 0.34 m'den yakın duramaz. */
  std::shared_ptr<World> go(std::vector<Stop> cam) {
    for (double t = 0; t <= 3.0; t += 0.1) for (size_t i = 0; i < people.size(); i++) { const vec3 f = people[i]->placeAt(t);
      for (auto& s : spots) { const double d = std::hypot(f.x - s.at.x, f.z - s.at.z); if (d < s.r + 0.20) throw std::runtime_error(s.what + " karakterin icine giriyor, t=" + std::to_string(t) + " uzaklik " + std::to_string(d)); }
      for (size_t k = 0; k < i; k++) { const vec3 g = people[k]->placeAt(t); if (std::hypot(f.x - g.x, f.z - g.z) < 0.34) throw std::runtime_error("iki karakter ic ice, t=" + std::to_string(t)); } }
    for (auto& a : people) a->live(*w); w->camera = cameraPath(std::move(cam)); if (kutuphane::GERCEK) { Camera c; w->camera(0, c); std::vector<std::pair<std::string, vec3>> k; for (size_t i = 0; i < people.size(); i++) k.push_back({adlar[i], people[i]->placeAt(0.6)}); kutuphane::bitir(*w, c, k); } return w; }
};
/** Elde tutulan eşya: eşya ve el aynı yolu izler. Duruş (pose) değişince motor eli bırakır; burada el her karede yeniden kavrar, eşya havada kalamaz.
    at(t): eşyanın yeri (kişinin durduğu yere göre), grip: sapın eşya içindeki yeri, left: resimde soldaki el. */
void hold(World& w, const std::shared_ptr<Actor>& a, N prop, bool left, std::function<vec3(double)> at, vec3 grip, double from = 0, double to = 3.1) {
  auto spot = [a, at](double t) { return a->placeAt(t) + at(t); };
  const double reach = length(at(from) + grip - vec3{0, 1.15, 0}); if (reach > 0.85) throw std::runtime_error("tutulan esya kol boyundan uzakta: " + std::to_string(reach) + " m");
  std::vector<Key> ks; for (double t = from; t <= to; t += 1 / 30.) { Key k; k.t = t <= 0 ? 0 : t - 0.002; k.dur = 0; (left ? k.gripL : k.gripR) = spot(t) + grip; ks.push_back(k); }
  for (auto& k : ks) a->key(k);
  prop->pos = spot(from); kutuphane::elde(w, prop); w.tick([=](double t, World&) { prop->pos = spot(clamp(t, from, to)); });
}
Tex board(const std::string& a, const std::string& b, const std::string& bg, const std::string& fg) {
  return tex(512, 300, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, 512, 300); c.strokeStyle(Rgba(fg)); c.lineWidth(8); c.strokeRect(14, 14, 484, 272); c.fillStyle(Rgba(fg)); c.textAlign("center");
    auto fit = [&](const std::string& s, double px, double y) { size_t n = 0; for (unsigned char ch : s) n += (ch & 0xC0) != 0x80; double q = std::min(px, 980. / std::max<size_t>(n, 1)); c.font("Anton-Regular", q); c.fillText(s, 256, y); };
    if (b.empty()) fit(a, 130, 196); else { fit(a, 96, 132); fit(b, 84, 244); } });
}
/** Çerçeveli tabela, duvara asılı. */
/** Ahşap çerçeveli tabela (kütüphaneden), yazısı t. */
void hang(const N& s, Tex t, double w, double h, vec3 p, bool moving = false) { N f = esya("tabela", p, 1, {}, !moving); f->scl = {w / 1.1, h / 0.64, 1}; s->add(f); s->add(decal(t, w, h, p + vec3{0, 0, 0.014}, {.local = moving})); }
/** İç mekân: iki renkli duvar, tahta zemin. lk: "office" gündüz, "roomNight" gece. */
Stage room(const std::string& up, const std::string& low, const std::string& fl, const std::string& lk = "office", double z = -2.2) {
  dress(); Stage s; s.w = std::make_shared<World>(lk); s.w->tick([](double, World&) { FACE = 0; SLIP = 0; }); breathe(*s.w, {.place = "room"}); N g = group();
  using kutuphane::ton; g->add(esya("zemin_tahta", {0, 0, z + 2.14}, 1, {}, true, {{"#555555", ton(fl, 1.1)}, {"#444444", fl}, {"#333333", ton(fl, 0.86)}, {"#222222", ton(fl, 0.5)}}));
  g->add(esya("oda_duvar", {0, 0, z}, 1, {}, true, {{"#aaaaaa", up}, {"#666666", low}, {"#5a5a5a", ton(low, 0.72)}})); { N l = esya("tavan_lambasi", {0.35, 3.45, z + 0.9}, 1.15, {}, true); for (auto& k : l->kids) k->cast = false; g->add(l); }   // gölgesi tabelalara düşmesin
  s.w->add(kutuphane::kur(g)); s.w->nearShadow = {{0.2, 0.6, 0}, 10}; return s;
}
void window(World& w, double x, double y, double z, const std::string& sky) { N g = group(); g->add(esya("pencere", {x, y, z}, 0.95, {}, true, {{"#a8d8f0", sky}})); g->add(esya("radyator", {x, 0, z + 0.14}, 1, {}, true)); w.add(kutuphane::kur(g)); }
/** Ranza: uzun kenarı x boyunca. */
void bunk(Stage& s, double x, double z, const std::string& blanket) {
  N g = group(); g->add(esya("ranza", {x, 0, z}, 1, {}, true, {{"#cc3426", blanket}}));
  s.w->add(kutuphane::kur(g)); for (double a : {-0.8, 0., 0.8}) s.solid("ranza", {x + a, 0, z}, 0.45);
}
}  // namespace
