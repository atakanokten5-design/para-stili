// Şafak Sayar: Yetenek. Kışla avlusu, üç kişi: Çavuş (gus), Murat (max), Kemal (leo).
#include "kit.h"
#include "kit/people_int.h"
#include "../kutuphane/kutuphane.h"
using namespace rk;
#define LOOK "street"
#define TIME "night"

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
/** Motorun dosyalarına dokunmadan, yalnız bu filmde kadroyu giydirir. */
void dress() {
  static bool done = false; if (done) return; done = true;
  for (std::string n : {"max", "leo", "gus"}) {
    auto& c = const_cast<people::Cast&>(people::castOf(n)); const bool s = n == "gus"; auto before = c.extra; c.body.col = s ? "#66713a" : "#74803f";
    c.hair.locks.clear(); c.hair.strands.clear(); c.hair.closeStrands.clear(); c.hair.closeShine.clear(); c.hair.bumps = 0; c.hair.volume = 2; c.hair.top = 2;
    c.outfit = [s](Canvas& k, const people::Body& b, double y) { uniform(k, b, y, s); };
    c.extra = [s, before](Canvas& k, double y, double p) { if (before) before(k, y, p); cap(k, y, p, s); };
  }
}

// ------------------------------------------------------------------ avlu
Tex sign(const std::string& a, const std::string& b, const std::string& bg, int w = 512, int h = 256) {
  return tex(w, h, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, w, h); c.strokeStyle("#f4ecd6"); c.lineWidth(9); c.strokeRect(13, 13, w - 26, h - 26); c.textAlign("center"); c.fillStyle("#f4ecd6");
    c.font("Anton-Regular", b.empty() ? h * 0.56 : h * 0.32); c.fillText(a, w / 2., b.empty() ? h * 0.72 : h * 0.43); if (!b.empty()) { c.font("Anton-Regular", h * 0.4); c.fillStyle("#f6cf57"); c.fillText(b, w / 2., h * 0.85); } });
}
[[maybe_unused]] constexpr double MX = -0.72, KX = 0.72, GX = 2.55, GZ = 0.75;     // Murat, Kemal, Çavuş
void base(World& w) {
  w.sun({0.45, 0.8, 0.62}); Look& L = w.look; L.sky = {"#5f7fce", "#86a0dd", "#cfdcf0"}; L.clouds = 0.45; breathe(w, {.place = "field", .time = "morning", .strength = 0.5});
}
std::shared_ptr<World> yard() {
  dress(); auto w = std::make_shared<World>(LOOK); breathe(*w, {.place = "field", .time = TIME, .strength = 0.7});
  Mat ground = surf("#8a7a6a", {.pattern = Pat::Paving, .w = 2.4, .h = 2.4}), cream = surf("#e0b878"), olive = surf("#5d8a3a"), roof = surf("#b8432a", {.pattern = Pat::Siding, .w = 1, .h = 0.3}), white = surf("#f6f0e0"), glass = surf("#ffc45a", {.rough = 0.6, .emit = 0.8}), dark = surf("#4a3a2c"), stone = surf("#f3eee2"), grass = surf("#7c9a45", {.pattern = Pat::Grass});
  N s = group(); const double Z = -8.2; kutuphane::avlu(s, true); s->add(decal(sign("KOĞUŞ", "", "#4d5729"), 1.9, 0.5, {1.04, 3.42, Z + 0.24}, {}));
  s->add(decal(sign("İÇTİMA", "07.00", "#4d5729"), 1.78, 0.97, {-3.85, 1.95, -5.325}, {})); s->add(decal(sign("ŞAFAK", "87", "#8f3b2c"), 1.56, 0.85, {4.5, 1.716, -5.125}, {}));
  w->add(kutuphane::kur(s));
  for (int i = 0; i < 6; i++) if (kutuphane::GERCEK) w->add(kutuphane::kur(esya("agac", {(i % 2 ? 1 : -1) * (7.2 + (i / 2) * 3.4), 0, -6.9 + (i / 2) * 0.5}, 1.15 + 0.1 * (i % 3), euler(0, i * 1.3, 0), true))); else w->add(tree({(i % 2 ? 1 : -1) * (7.2 + (i / 2) * 3.4), 0, -6.9 + (i / 2) * 0.5}, {.h = 5.2 + (i % 3) * 0.5, .seed = i + 3., .detail = 0.5}));
  w->nearShadow = {{0.6, 0.5, 0}, 12}; w->farShadow.at = {0, 0, -4}; return w;
}
struct Cast3 { std::shared_ptr<World> w; std::shared_ptr<Actor> cavus, murat, kemal; };
std::shared_ptr<Actor> who(World& w, const std::string& n, vec3 at, double base = 0) { auto a = w.keep(std::make_shared<Actor>(n, ActorOpt{.at = at, .base = base, .groundShadow = !kutuphane::GERCEK})); w.add(a->node); return a; }
/** Çavuşun listesi: kâğıtlı sümen. */
N clipboard() { return esya("pano"); }
const vec3 CLIP{-0.25, 0.90, 0.20};   // çavuşa göre sümenin yeri
Cast3 stage(bool clip = true, vec3 cavusAt = {GX, 0, GZ}) {
  Cast3 s; s.w = yard(); s.murat = who(*s.w, "max", {MX, 0, 0}, 0.25); s.kemal = who(*s.w, "leo", {KX, 0, 0}, 0.25); s.cavus = who(*s.w, "gus", cavusAt, -0.7);
  if (clip) { N c = clipboard(); c->rot = euler(-0.12, 0.1, 0.05); s.w->add(c); auto g = s.cavus; s.w->tick([=](double t, World&) { c->pos = g->placeAt(t) + CLIP; }); s.cavus->key({.t = 0, .dur = 0, .gripL = cavusAt + CLIP + vec3{-0.02, -0.15, 0.03}}); }
  return s;
}
std::shared_ptr<World> go(Cast3& s, std::vector<Stop> cam) { s.cavus->live(*s.w); s.murat->live(*s.w); s.kemal->live(*s.w); s.w->camera = cameraPath(std::move(cam)); if (kutuphane::GERCEK) { Camera c; s.w->camera(0, c); kutuphane::bitir(*s.w, c, {{"gus", s.cavus->placeAt(0.6)}, {"max", s.murat->placeAt(0.6)}, {"leo", s.kemal->placeAt(0.6)}}); } return s.w; }


// ------------------------------------------------------------------ gece nöbeti: 2 plan, 3 saniye
const vec3 WALL{-0.2, 0, -2.6}, BUCKET{-1.08, 0, -2.1};
/** Eşya karakterin içine girmesin: ayak merkezi ile eşya arasında en az (yarıçap + 0.20 m) olmalı, yoksa film başlamaz. */
void clearOf(const char* what, vec3 prop, double radius, vec3 feet) { const double d = std::hypot(prop.x - feet.x, prop.z - feet.z); if (d < radius + 0.20) throw std::runtime_error(std::string(what) + " karakterin icine giriyor: " + std::to_string(d) + " m"); }
Tex board(const std::string& a, const std::string& b, const std::string& bg, const std::string& fg) {
  return tex(512, 300, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, 512, 300); c.strokeStyle(Rgba(fg)); c.lineWidth(8); c.strokeRect(14, 14, 484, 272); c.fillStyle(Rgba(fg)); c.textAlign("center"); c.font("Anton-Regular", 92); c.fillText(a, 256, 130); c.font("Anton-Regular", 70); c.fillText(b, 256, 238); });
}
void nightSet(World& w, const std::shared_ptr<Actor>& murat) {
  Mat old = surf("#c98f5a", {.pattern = Pat::Block, .w = 1.0, .h = 0.4}), yel = surf("#ffcf1f", {.rough = 0.95, .ink = 0}), red = surf("#d8352a"), dark = surf("#4a3a2c"), cap = surf("#5d8a3a"), sack = surf("#b98a4e");
  N s = group(); const double x = WALL.x, z = WALL.z; s->add(esya("duvar", {x - 1.2, 0, z}, 1, {}, true));
  s->add(box({1.5, 2.1, 0.008}, {x - 1.35, 1.2, z + 0.008}, yel)); for (int i = 0; i < 4; i++) s->add(box({0.3, 0.4 + 0.25 * (i % 3), 0.008}, {x - 0.5 + 0.05 * (i % 2), 0.6 + i * 0.45, z + 0.008}, yel));
  s->add(esya("kova", BUCKET + vec3{0, 0.16, 0}, 1, euler(0, 0.6, 0), true)); s->add(mesh(cylinderGeo(0.174, 0.174, 0.01, 32), yel, BUCKET + vec3{0, 0.27, 0}));
  { N t = esya("tabela", {x + 0.52, 2.42, z + 0.04}, 1, {}, true); t->scl = {0.82, 0.83, 1}; s->add(t); s->add(decal(board("BOYA ISLAK", "MURAT DA", "#f4ecd6", "#b8342f"), 0.9, 0.53, {x + 0.52, 2.42, z + 0.054}, {})); }
  for (int i = 0; i < 4; i++) s->add(esya("cuval", {1.3 + i * 0.6, 0, -2.45 - 0.28 * (i % 2)}, 1, euler(0, i * 1.1 - 0.4, 0), true));
  { N t = esya("tabela", {1.62, 1.95, -3.2}, 1, {}, true), p = esya("direk", {1.62, 0, -3.28}, 1, {}, true); p->scl = {1, 2.2, 1}; t->scl = {0.89, 0.9, 1}; s->add(t); s->add(p); s->add(decal(board("PATATES", "400 KİLO", "#b8342f", "#fbf0d0"), 0.98, 0.58, {1.62, 1.95, -3.186}, {})); }
  w.add(kutuphane::kur(s));
  const double RX = x + 0.02, RZ = z + 0.1; N tool = esya("rulo"); tool->pos = {RX, 1.4, RZ}; kutuphane::elde(w, tool);
  auto h = [=](double u) { return vec3{RX - 0.02, 1.4 + 0.6 * u - 0.6, RZ + 0.35}; }; w.tick([=](double t, World&) { double u = std::fmod(std::min(t, 0.9) / 0.45, 2); u = u < 1 ? u : 2 - u; tool->pos = {RX, 1.4 + 0.6 * u, RZ}; });
  for (vec3 f : {vec3{RX - 0.45, 0, z + 0.75}, vec3{KX, 0, 0}}) clearOf("kova", BUCKET, 0.19, f);
  murat->key({.t = 0, .dur = 0, .face = "tired", .pose = "slump", .yaw = 0.3, .gripR = h(0), .at = vec3{RX - 0.45, 0, z + 0.75}, .sweat = 1}); for (int i = 0; i < 2; i++) murat->key({.t = i * 0.45 + 0.001, .dur = 0.45, .ease = "linear", .gripR = h(i % 2 ? 0 : 1)});
  w.lamps = {{{x - 0.5, 2.7, z + 1.5}, hex("#ffb04a"), 1.15, 5}, {{1.7, 2.9, -1.9}, hex("#ffa040"), 0.8, 4}, {{1.04, 2.7, -6.4}, hex("#ffc070"), 1.3, 6}, {{-4.2, 2.8, -4.4}, hex("#ffb04a"), 0.9, 5}};
}
/** Elde tutulan eşya: eşya ve el aynı yolu izler. Duruş (pose) değişince motor eli bırakır; burada el her karede yeniden kavrar, eşya havada kalamaz.
    at(t): eşyanın yeri (kişinin durduğu yere göre), grip: sapın eşya içindeki yeri, left: resimde soldaki el. */
void hold(World& w, const std::shared_ptr<Actor>& a, N prop, bool left, std::function<vec3(double)> at, vec3 grip, double from = 0, double to = 3.1) {
  auto spot = [a, at](double t) { return a->placeAt(t) + at(t); };
  const double reach = length(at(from) + grip - vec3{0, 1.15, 0}); if (reach > 0.85) throw std::runtime_error("tutulan esya kol boyundan uzakta: " + std::to_string(reach) + " m");
  std::vector<Key> ks; for (double t = from; t <= to; t += 1 / 30.) { Key k; k.t = t <= 0 ? 0 : t - 0.002; k.dur = 0; (left ? k.gripL : k.gripR) = spot(t) + grip; ks.push_back(k); }
  for (auto& k : ks) a->key(k);
  prop->pos = spot(from); kutuphane::elde(w, prop); w.tick([=](double t, World&) { prop->pos = spot(clamp(t, from, to)); });
}
N torch() { return esya("fener"); }
Cast3 night(vec3 cavus) {
  Cast3 s = stage(false, cavus); nightSet(*s.w, s.murat); s.w->lamps.push_back({{cavus.x - 0.75, 1.55, 1.25}, hex("#ffe2a0"), 0.8, 2.6}); s.w->nearShadow = {{0.9, 0.5, 0}, 10}; return s;
}
/** Oyunculuk yazıldıktan SONRA çağrılır. */
void giveTorch(Cast3& s) { N f = torch(); f->rot = euler(0, 0.12, -0.2); hold(*s.w, s.cavus, f, true, [](double) { return vec3{-0.5, 1.0, -0.3}; }, {0.03, 0, 0}); }
std::shared_ptr<World> fenerShot() {
  Cast3 s = night({2.0, 0, 0.35});
  s.cavus->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.6, .lean = -2}).key({.t = 0.08, .dur = 0.14, .ease = "back", .lean = -9, .tilt = -4, .pop = 0.9}).key({.t = 0.85, .dur = 0.12, .browR = 12, .tilt = 3});
  s.kemal->key({.t = 0, .dur = 0, .face = "wince", .pose = "stand", .yaw = 0.5}).key({.t = 0.1, .dur = 0.1, .talk = "calm", .pop = 0.4}).key({.t = 0.55, .dur = 0.12, .face = "deadpan"}); s.kemal->blink({0.5});
  giveTorch(s);
  return go(s, {{.t = 0, .p = {1.35, 1.42, 4.2}, .look = vec3{1.33, 1.2, 0}, .fov = 66}, {.t = 0.02, .p = {1.38, 1.42, 3.6}, .look = vec3{1.35, 1.22, 0}, .fov = 66, .move = 1.2, .creep = 0.1, .ease = "soft"}});
}
std::shared_ptr<World> yokShot() {
  Cast3 s = night({2.9, 0, 0.5});
  s.kemal->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.3, .talk = "calm"}).key({.t = 0.06, .dur = 0.14, .ease = "back", .pose = "shrug", .yaw = 0.05, .tilt = -6, .pop = 0.6}).key({.t = 0.45, .dur = 0.12, .tilt = 4}).key({.t = 0.76, .dur = 0.06, .talk = "off"}).key({.t = 1.15, .dur = 0.08, .ease = "back", .face = "wink", .pose = "stand", .tilt = 7, .pop = 0.7, .talk = "off"}); s.kemal->blink({0.74});
  s.cavus->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .yaw = -0.5}); s.murat->key({.t = 0.9, .dur = 0.08, .face = "shock", .yaw = 0.5, .pop = 1});
  giveTorch(s);
  return go(s, {{.t = 0, .p = {0.3, 1.45, 2.6}, .look = vec3{0.27, 1.38, 0}, .fov = 66, .creep = 0.16}});
}
}  // namespace

RK_SCENE(deneme3) {
  auto C = [](std::string ad, double sure, std::shared_ptr<World> (*f)()) { return Shot{ad, sure, [=] { kutuphane::basla(ad); return f(); }}; };
  Film f = joinShots({C("fener", 1.3, fenerShot), C("yok", 1.7, yokShot)});
#include "deneme3_altyazi.h"
  return f;
}
