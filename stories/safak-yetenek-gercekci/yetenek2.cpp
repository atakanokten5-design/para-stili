// Şafak Sayar: Yetenek. Gerçekçi dünya, çizgi karakterler. Otuz çekim; süreler ve altyazı plan.py'den gelir, ses ilk kurgudan.
#include "../../kutuphane/ortak.h"
namespace {
using P = std::shared_ptr<World>; using A = std::shared_ptr<Actor>;
constexpr double MX = -0.62, KX = 0.62, GX = 2.35, GZ = 0.75, FZ = 1.1;      // Murat, Kemal, çavuş; FZ: Murat'ın öne çıktığı yer
const char *KR = "#f4ecd6", *KI = "#b8342f", *YE = "#2f4a3a";
void temizle(Stage& s) { s.w->tick([](double, World&) { FACE = 0; SLIP = 0; }); FACE = 0; }
/** Direkli tabela. */
void post(Stage& s, const std::string& a, const std::string& b, const std::string& bg, const std::string& fg, double x, double z, double y = 2.5) { N g = group(), d = esya("direk", {x, 0, z}, 1, {}, true); d->scl = {1, y + 0.3, 1}; g->add(d); g->add(esya("direk_dip", {x, 0, z}, 1, {}, true)); hang(g, board(a, b, bg, fg), 1.1, 0.64, {x, y, z + 0.072}); s.w->add(kutuphane::kur(g)); s.solid("direk", {x, 0, z}, 0.05); }
/** Elde tutulan eşya: el verilen yerde, eşya sapından tutulur. donX: eşyanın x ekseni çevresinde eğimi. */
void tut(World& w, const A& a, N e, bool sol, std::function<vec3(double)> el, vec3 sap, double to, double donX = 0) {
  const double c = std::cos(donX), s = std::sin(donX); const vec3 g{sap.x, sap.y * c - sap.z * s, sap.y * s + sap.z * c}; if (donX) e->rot = euler(donX, 0, 0); hold(w, a, e, sol, [=](double t) { return el(t) - g; }, g, 0, to);
}
void liste(Stage& s, const A& c, double to) { N p = esya("pano"); p->rot = euler(0, 0.25, 0.1); hold(*s.w, c, p, true, [](double) { return vec3{-0.44, 1.0, -0.26}; }, {0.08, -0.16, 0.03}, 0, to); }
struct Uc { Stage s; A m, k, c; };
/** İçtima alanı. sira: odaktaki kişi başta (kamera ona netler). one: Murat öne çıkmış. */
Uc ictima(const std::string& sira, double sure, bool one = false, vec3 cv = {GX, 0, GZ}, bool pano = true) {
  Uc u; u.s.w = yard("cityDay", "day"); temizle(u.s);
  for (char h : sira) { if (h == 'm') u.m = u.s.who("max", one ? vec3{MX + 0.1, 0, FZ} : vec3{MX, 0, 0}, 0.25); if (h == 'k') u.k = u.s.who("leo", {KX, 0, 0}, 0.25); if (h == 'c') u.c = u.s.who("gus", cv, -0.7); }
  if (u.m) u.m->key({.t = 0, .dur = 0, .face = one ? "grin" : "content", .pose = one ? "hipsHands" : "stand", .yaw = 0.45}); if (u.k) u.k->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.4}); if (u.c) { u.c->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .yaw = -0.5}); if (pano) liste(u.s, u.c, sure + 0.1); }
  return u;
}
std::vector<Stop> kam(vec3 p, vec3 l, double fov = 66, double creep = 0.12) { return {{.t = 0, .p = p, .look = l, .fov = fov, .creep = creep}}; }

// ------------------------------------------------------------------ açılış
P hook1() { Uc u = ictima("ckm", 2); auto& c = u.c; post(u.s, "SORU SORMAK", "TEHLİKELİ", KR, KI, GX + 0.55, -1.7, 2.62);
  c->key({.t = 0, .dur = 0, .face = "suspicious", .yaw = -0.05, .tilt = -4}).key({.t = 0.12, .dur = 0.16, .ease = "back", .lean = 4, .handR = vec2{84, 6}, .pop = 0.6}).key({.t = 0.85, .dur = 0.14, .ease = "back", .tilt = 5, .handR = vec2{98, 30}, .gaze = vec2{-0.9, 0}}).key({.t = 1.4, .dur = 0.14, .ease = "back", .face = "mean", .gaze = vec2{0, 0}, .tilt = -3, .pop = 0.5}); c->blink({0.8, 1.37});
  return u.s.go({{.t = 0, .p = {GX - 0.1, 1.44, GZ + 2.35}, .look = vec3{GX - 0.06, 1.3, GZ}, .fov = 64}, {.t = 0.02, .p = {GX - 0.12, 1.44, GZ + 2.0}, .look = vec3{GX - 0.08, 1.33, GZ}, .fov = 64, .move = 1.6, .ease = "soft"}}); }
P hook2() { Uc u = ictima("mkc", 2.5); post(u.s, "GÖNÜLLÜ ARANIYOR", "KAÇ", YE, "#f7efcf", 0.05, -1.9, 2.66);
  u.m->key({.t = 0, .dur = 0, .face = "content", .yaw = 0.2}).key({.t = 0.45, .dur = 0.1, .face = "spot", .gaze = vec2{0.9, 0}}).key({.t = 0.95, .dur = 0.14, .ease = "back", .face = "cheerful", .yaw = 0.55, .pop = 0.8}).key({.t = 1.7, .dur = 0.14, .tilt = -5, .browR = 14});
  u.k->key({.t = 0.6, .dur = 0.14, .gaze = vec2{0.9, 0}}).key({.t = 1.2, .dur = 0.14, .gaze = vec2{-0.9, 0}, .yaw = -0.1}).key({.t = 1.85, .dur = 0.12, .ease = "back", .face = "nervous", .yaw = 0.05, .gaze = vec2{0, 0}, .pop = 0.6}); u.k->blink({0.57, 1.8});
  return u.s.go(kam({0.0, 1.45, 3.4}, {0.0, 1.28, 0}, 66, 0.16)); }

// ------------------------------------------------------------------ içtima
P ictima1() { Uc u = ictima("mk", 1.5); post(u.s, "ESNEMEK", "YASAK", KR, KI, -0.1, -2.1, 2.7);
  u.m->key({.t = 0, .dur = 0, .face = "tired", .pose = "slump", .yaw = -0.1, .tilt = -5}).key({.t = 0.35, .dur = 0.3, .face = "asleep", .tilt = 8}).key({.t = 1.0, .dur = 0.1, .ease = "back", .face = "surprised", .pose = "stand", .tilt = 0., .yaw = 0.5, .pop = 0.8});
  u.k->key({.t = 0, .dur = 0, .yaw = 0.05}).key({.t = 0.8, .dur = 0.12, .yaw = 0.45, .gaze = vec2{0.8, 0}}); u.k->blink({0.4});
  return u.s.go({{.t = 0, .p = {-0.9, 1.62, 5.9}, .look = vec3{0.1, 1.4, 0}, .fov = 66}, {.t = 0.02, .p = {-0.35, 1.5, 4.6}, .look = vec3{0.02, 1.32, 0}, .fov = 66, .move = 1.4, .ease = "soft"}}); }
P ictima2() { const vec3 a{GX + 1.15, 0, GZ}; Uc u = ictima("ckm", 2.4, false, a, false); auto& c = u.c; post(u.s, "GÜNAYDIN", "BU BİR EMİRDİR", YE, "#f7efcf", 1.72, -1.9, 2.62);
  c->key({.t = 0, .dur = 0, .pose = "strut", .yaw = -0.5}).key({.t = 0.001, .dur = 1.25, .ease = "linear", .at = vec3{GX, 0, GZ}, .walk = 1}).key({.t = 1.28, .dur = 0.14, .ease = "back", .pose = "relaxed", .yaw = -0.25, .pop = 0.5}).key({.t = 1.6, .dur = 0.14, .gaze = vec2{-0.9, 0.5}, .pitch = 0.1}).key({.t = 2.05, .dur = 0.12, .ease = "back", .face = "suspicious", .pitch = 0., .gaze = vec2{0, 0}, .browR = 12}); c->blink({1.55}); liste(u.s, c, 2.5);
  u.k->key({.t = 0, .dur = 0, .yaw = 0.6}); u.m->key({.t = 0, .dur = 0, .yaw = 0.6});
  return u.s.go({{.t = 0, .p = {GX + 0.55, 1.5, GZ + 2.9}, .look = vec3{GX + 0.5, 1.5, GZ}, .fov = 60}, {.t = 0.02, .p = {GX + 0.05, 1.5, GZ + 2.5}, .look = vec3{GX - 0.02, 1.46, GZ}, .fov = 60, .move = 1.5, .creep = 0.05, .ease = "soft"}}); }

// ------------------------------------------------------------------ emir
P emir1() { Uc u = ictima("ckm", 1.2); auto& c = u.c; post(u.s, "GÜNAYDIN", "BU BİR EMİRDİR", YE, "#f7efcf", 1.72, -1.9, 2.62);
  c->key({.t = 0, .dur = 0, .face = "angry", .yaw = -0.25, .pitch = -0.1, .talk = "shout"}).key({.t = 0.02, .dur = 0.12, .ease = "back", .lean = -6, .handR = vec2{70, -40}, .pop = 1}).key({.t = 0.6, .dur = 0.12, .tilt = 4, .handR = vec2{94, 10}}).key({.t = 1.02, .dur = 0.08, .face = "stern", .talk = "off"});
  return u.s.go(kam({GX - 0.25, 1.38, GZ + 2.15}, {GX - 0.02, 1.34, GZ}, 64)); }
P emir2() { Uc u = ictima("mkc", 1.5, false, {1.75, 0, GZ}); post(u.s, "GÖNÜLLÜ ARANIYOR", "KAÇ", YE, "#f7efcf", 0.05, -1.9, 2.66); u.c->key({.t = 0, .dur = 0, .face = "angry", .talk = "shout"}).key({.t = 1.4, .dur = 0.05, .talk = "off"});
  u.m->key({.t = 0, .dur = 0, .face = "spot"}).key({.t = 0.25, .dur = 0.14, .ease = "back", .face = "cheerful", .lean = 5, .pop = 0.7}).key({.t = 0.9, .dur = 0.14, .tilt = -5}); u.k->key({.t = 0.5, .dur = 0.14, .gaze = vec2{-0.9, 0}}).key({.t = 1.05, .dur = 0.14, .yaw = -0.2, .tilt = 3});
  return u.s.go(kam({0.6, 1.5, 5.3}, {0.57, 1.36, 0.3}, 64, 0.2)); }
P emir3() { Uc u = ictima("ckm", 1.6); auto& c = u.c; post(u.s, "SORU SORMAK", "TEHLİKELİ", KR, KI, GX + 0.5, -1.7, 2.62);
  c->key({.t = 0, .dur = 0, .face = "stern", .yaw = -0.3, .talk = "shout"}).key({.t = 0.03, .dur = 0.14, .ease = "back", .tilt = -4, .handR = vec2{96, 46}, .pop = 0.6}).key({.t = 0.8, .dur = 0.12, .ease = "back", .face = "angry", .lean = -6, .handR = vec2{66, -44}, .pop = 0.9}).key({.t = 1.33, .dur = 0.1, .face = "stern", .talk = "off"});
  return u.s.go(kam({GX + 0.3, 1.42, GZ + 1.95}, {GX + 0.02, 1.35, GZ}, 64)); }

// ------------------------------------------------------------------ fısıltı
Uc fisSet(double t) { Uc u = ictima("mk", t); post(u.s, "FISILDAMAK", "YASAK", KR, KI, 0.0, -2.0, 2.62); return u; }
P fis1() { Uc u = fisSet(1.6); u.m->key({.t = 0, .dur = 0, .face = "smug", .yaw = 0.3}).key({.t = 0.05, .dur = 0.18, .ease = "back", .yaw = 0.75, .lean = 8, .handR = vec2{64, -6}, .talk = "happy"}).key({.t = 0.85, .dur = 0.14, .tilt = -5, .handR = vec2{84, 22}}); u.k->key({.t = 0, .dur = 0, .yaw = 0.15}).key({.t = 0.45, .dur = 0.12, .gaze = vec2{-0.95, 0}}); u.k->blink({0.42, 1.2});
  return u.s.go(kam({-0.35, 1.44, 2.9}, {-0.02, 1.31, 0}, 64)); }
P fis2() { Uc u = fisSet(1.6); u.m->key({.t = 0, .dur = 0, .face = "smug", .yaw = 0.75, .lean = 8, .handR = vec2{74, 10}, .talk = "happy"}).key({.t = 0.4, .dur = 0.14, .tilt = 5, .handR = vec2{88, 30}}).key({.t = 1.2, .dur = 0.1, .ease = "back", .face = "wink", .talk = "off", .pop = 0.5}); u.k->key({.t = 0, .dur = 0, .yaw = 0.1, .gaze = vec2{-0.9, 0}}).key({.t = 0.75, .dur = 0.1, .gaze = vec2{0, 0}});
  return u.s.go(kam({MX + 0.5, 1.46, 2.15}, {MX + 0.22, 1.36, 0}, 64)); }
P kemal() { Uc u = ictima("km", 1.8); post(u.s, "HEYKEL DEĞİL", "NÖBETÇİ", KR, KI, KX + 0.1, -2.1, 2.88); u.k->key({.t = 0, .dur = 0, .yaw = 0.05}); u.k->blink({0.5, 1.1}); u.m->key({.t = 0, .dur = 0, .face = "grin", .yaw = 0.7, .lean = 6}).key({.t = 0.7, .dur = 0.14, .lean = 0., .yaw = 0.4});
  return u.s.go(kam({KX + 0.2, 1.48, 2.35}, {KX - 0.02, 1.42, 0}, 62, 0.12)); }
/** Yürüyen kişi: yere düşen gölgesi kendisiyle gider, plakaya çizilmez. */
A yuruyen(Stage& s, const std::string& n, vec3 at, double base) { auto a = s.w->keep(std::make_shared<Actor>(n, ActorOpt{.at = at, .base = base, .groundShadow = true})); s.w->add(a->node); s.people.push_back(a); s.adlar.push_back(n + "@0.01"); return a; }
P one() { Uc u = ictima("kc", 2.1); post(u.s, "ÖNE ÇIKAN", "GERİ DÖNEMEZ", YE, "#f7efcf", -0.1, -2.0, 2.72); A m = yuruyen(u.s, "max", {MX, 0, 0}, 0.25);
  m->key({.t = 0, .dur = 0, .face = "grin", .pose = "relaxed", .yaw = 0.2}).key({.t = 0.12, .dur = 1.0, .ease = "linear", .pose = "strut", .at = vec3{MX + 0.1, 0, FZ}, .walk = 1}).key({.t = 1.18, .dur = 0.14, .ease = "back", .face = "smug", .pose = "hipsHands", .pitch = -0.15, .pop = 0.9});
  u.k->key({.t = 0, .dur = 0, .yaw = -0.1}).key({.t = 0.5, .dur = 0.12, .gaze = vec2{-0.9, 0}, .yaw = -0.3}); u.c->key({.t = 1.2, .dur = 0.12, .face = "glance"});
  return u.s.go(kam({0.2, 1.48, 4.6}, {0.0, 1.33, 0.4}, 64, 0.2)); }

// ------------------------------------------------------------------ cevaplar
P resim() { Uc u = ictima("mkc", 2.7, true); auto& m = u.m; post(u.s, "ÖNE ÇIKAN", "GERİ DÖNEMEZ", YE, "#f7efcf", -0.35, -1.9, 3.3);
  m->key({.t = 0, .dur = 0, .face = "happy", .pose = "stand", .yaw = 0.45, .pitch = -0.1, .talk = "happy"}).key({.t = 0.85, .dur = 0.16, .ease = "back", .yaw = 0.1, .tilt = -5, .handR = vec2{88, -40}, .pop = 0.8}).key({.t = 1.15, .dur = 0.16, .handR = vec2{106, 20}}).key({.t = 1.4, .dur = 0.16, .tilt = 4, .handR = vec2{74, -46}}).key({.t = 1.7, .dur = 0.16, .handR = vec2{108, 6}}).key({.t = 2.25, .dur = 0.1, .face = "grin", .talk = "off"}); m->blink({0.8, 2.22});
  u.k->key({.t = 0, .dur = 0, .yaw = -0.3}).key({.t = 1.2, .dur = 0.12, .gaze = vec2{0, -0.9}});
  return u.s.go(kam({MX - 0.05, 1.45, FZ + 2.1}, {MX + 0.2, 1.34, FZ}, 64, 0.14)); }
P soru1() { Uc u = ictima("cmk", 1.2, true, {1.65, 0, GZ}); auto& c = u.c; post(u.s, "AFERİN", "GÜNDE 1 ADET", KR, KI, 0.55, -1.9, 2.74); c->key({.t = 0, .dur = 0, .face = "content", .pitch = 0.1, .talk = "calm"}).key({.t = 0.05, .dur = 0.14, .ease = "back", .tilt = 5, .handR = vec2{84, 10}, .pop = 0.6}).key({.t = 0.45, .dur = 0.1, .talk = "off"}).key({.t = 0.7, .dur = 0.14, .ease = "back", .face = "stern", .pitch = 0., .tilt = 0.});
  u.m->key({.t = 0.1, .dur = 0.12, .ease = "back", .face = "happy", .pop = 0.7});
  return u.s.go(kam({0.42, 1.46, 5.8}, {0.45, 1.34, GZ}, 62, 0.16)); }
P soru2() { Uc u = ictima("ckm", 1.7, true); auto& c = u.c; post(u.s, "GÜNAYDIN", "BU BİR EMİRDİR", YE, "#f7efcf", GX + 0.5, -1.8, 2.62);
  c->key({.t = 0, .dur = 0, .yaw = -0.1, .tilt = -5, .handR = vec2{96, 24}, .talk = "angry"}).key({.t = 0.4, .dur = 0.14, .lean = -6, .tilt = 4}).key({.t = 1.28, .dur = 0.1, .face = "suspicious", .browR = 12, .talk = "off"}); c->blink({0.37});
  return u.s.go(kam({GX + 0.3, 1.44, GZ + 1.95}, {GX - 0.02, 1.35, GZ}, 64)); }
P yok1() { Uc u = ictima("kmc", 1.3, true); post(u.s, "CEVAP VERME", "SAĞ KAL", KR, KI, KX + 0.35, -2.0, 2.62); u.k->key({.t = 0, .dur = 0, .yaw = 0.45, .talk = "calm"}).key({.t = 0.12, .dur = 0.12, .ease = "back", .pitch = -0.1, .pop = 0.5}).key({.t = 0.95, .dur = 0.08, .talk = "off"}); u.k->blink({0.8});
  return u.s.go(kam({KX + 0.2, 1.46, 2.9}, {KX + 0.12, 1.33, 0}, 64)); }
P yok2() { Uc u = ictima("kmc", 1.8, true); post(u.s, "CEVAP VERME", "SAĞ KAL", KR, KI, KX + 0.35, -2.0, 2.62); u.k->key({.t = 0, .dur = 0, .pose = "shrug", .yaw = 0.1, .tilt = -6, .talk = "calm"}).key({.t = 0.02, .dur = 0.14, .ease = "back", .pop = 0.8}).key({.t = 0.75, .dur = 0.14, .tilt = 5}).key({.t = 1.5, .dur = 0.14, .pose = "stand", .tilt = 0., .talk = "off"}); u.k->blink({1.45});
  return u.s.go(kam({KX + 0.05, 1.46, 2.25}, {KX, 1.34, 0}, 64)); }
P gulme() { Uc u = ictima("mk", 2.1, true); post(u.s, "GÜLMEK", "BEDAVA DEĞİL", YE, "#f7efcf", 0.1, -2.0, 2.66); u.m->key({.t = 0, .dur = 0, .face = "laugh", .pose = "hug", .yaw = 0.3, .talk = "happy"}); for (int i = 0; i < 9; i++) u.m->key({.t = 0.1 + i * 0.2, .dur = 0.14, .tilt = i % 2 ? 7. : -7., .lean = i % 2 ? 10. : 3., .pop = 0.5}); u.m->key({.t = 0.9, .dur = 0.16, .pose = "point", .yaw = 0.6});
  u.k->key({.t = 0, .dur = 0, .yaw = -0.05}).key({.t = 0.8, .dur = 0.12, .gaze = vec2{-0.8, 0.2}}); u.k->blink({0.6, 1.5});
  return u.s.go(kam({0.0, 1.46, 3.9}, {0.0, 1.32, 0.5}, 64, 0.16)); }

// ------------------------------------------------------------------ iş dağıtılır
P is1() { Uc u = ictima("km", 1.6, true); post(u.s, "CEVAP VERME", "SAĞ KAL", KR, KI, KX - 0.3, -2.0, 2.98); u.m->key({.t = 0, .dur = 0, .face = "laugh", .pose = "hug", .lean = 8}); u.k->key({.t = 0, .dur = 0, .yaw = -0.35}).key({.t = 0.25, .dur = 0.16, .ease = "back", .yaw = 0.05}).key({.t = 0.6, .dur = 0.14, .ease = "back", .face = "smug", .tilt = -5, .pop = 0.6}); u.k->blink({0.57});
  return u.s.go(kam({KX + 0.45, 1.47, 2.1}, {KX + 0.02, 1.42, 0}, 62, 0.12)); }
P is2() {      // mutfak: bilgisayarcı patates soyuyor
  Stage s = room("#dcd2b4", "#4f8f8a", "#9a7a58", "office", -2.3); N g = group(); hang(g, board("BİLGİSAYAR", "BÖLÜMÜ", "#2f4a6a", "#f7efcf"), 1.35, 0.72, {0.0, 2.72, -2.22}); g->add(esya("tezgah", {0.1, 0, -1.84}, 1, {}, true)); g->add(esya("kazan", {-1.15, 0.965, -1.84}, 0.8, {}, true)); g->add(esya("kazan", {1.3, 0.965, -1.84}, 0.8, euler(0, 1.2, 0), true));
  g->add(esya("patates_yigini", {-1.0, 0, -0.55}, 1.15, {}, true)); g->add(esya("cuval", {1.05, 0, -0.75}, 1.15, {}, true)); g->add(esya("cuval", {1.55, 0, -0.2}, 1.05, euler(0, 1, 0), true)); g->add(esya("kova", {0.72, 0.16, 0.5}, 1, {}, true)); s.w->add(kutuphane::kur(g)); s.solid("yığın", {-1.0, 0, -0.55}, 0.72); s.solid("çuval", {1.05, 0, -0.75}, 0.36); s.solid("kova", {0.72, 0, 0.5}, 0.2);
  A i = s.who("ivy", {0.05, 0, 0.1}); i->key({.t = 0, .dur = 0, .face = "tired", .pose = "slump", .yaw = -0.05, .pitch = 0.2, .sweat = 1}).key({.t = 0.55, .dur = 0.12, .face = "sad", .pitch = 0.05, .gaze = vec2{-0.9, 0.3}}).key({.t = 1.05, .dur = 0.14, .ease = "back", .face = "nervousPeak", .gaze = vec2{0, 0}, .pop = 0.6});
  hold(*s.w, i, esya("patates", {}, 1.5), true, [](double) { return vec3{-0.15, 0.97, 0.30}; }, {-0.03, -0.03, 0}, 0, 1.6); N y = esya("soyacak", {}, 1.25); y->rot = euler(0.3, 0, 0.95); hold(*s.w, i, y, false, [](double t) { const double q = std::fmod(t / 0.28, 1); return vec3{0.10 - 0.07 * q, 1.06 - 0.03 * q, 0.34}; }, {0.02, -0.01, 0}, 0, 1.6);
  return s.go(kam({0.0, 1.5, 3.3}, {0.0, 1.36, 0}, 66, 0.2)); }
P is3() {      // şoför el arabası itiyor
  Stage s; s.w = yard("country", "day"); temizle(s); post(s, "ŞOFÖR", "KADROSU", "#8f3b2c", "#f7efcf", 0.35, -1.9, 2.7); A i = s.who("ivy", {-0.62, 0, 0}); N b = esya("el_arabasi"); s.solid("el arabası", {0.75, 0, -0.05}, 0.6);
  auto x = [](double t) { return 0.02 * std::sin(t * 17); }; i->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = 0.6, .lean = 9, .sweat = 1, .shake = 0.4}).key({.t = 0.7, .dur = 0.12, .ease = "back", .face = "nervousPeak", .yaw = 0.25, .pop = 0.6});
  for (int k = 0; k < 46; k++) { const double t = k / 30.; i->key({.t = t ? t - 0.002 : 0, .dur = 0, .gripL = vec3{-0.20 + x(t), 0.77, 0.20}, .gripR = vec3{-0.20 + x(t), 0.77, -0.28}}); } b->pos = {-0.22 + x(0), 0.02, -0.04}; kutuphane::elde(*s.w, b); s.w->tick([=](double t, World&) { b->pos = {-0.22 + x(std::min(t, 1.5)), 0.02, -0.04}; });
  return s.go(kam({0.3, 1.5, 3.9}, {0.22, 1.2, 0}, 66, 0.16)); }
Tex listeYazi() { return tex(900, 1180, [](Canvas& c) { c.fillStyle("#fbf6e6"); c.fillRect(0, 0, 900, 1180); c.fillStyle("#33262a"); c.textAlign("center"); c.font("Anton-Regular", 128); c.fillText("YETENEK LİSTESİ", 450, 165); c.fillRect(60, 204, 780, 8);
  const char* L[4][2] = {{"RESİM", "DUVAR BOYAMA"}, {"ŞOFÖR", "EL ARABASI"}, {"BİLGİSAYAR", "PATATES SOYMA"}, {"HİÇ YOK", "İZİNLİ"}};
  for (int i = 0; i < 4; i++) { const double y = 335 + i * 180; c.textAlign("left"); c.fillStyle("#33262a"); c.font("ArchivoBlack-Regular", 54); c.fillText(L[i][0], 64, y); c.fillStyle(i == 3 ? "#1f7a30" : "#b8241f"); c.font("ArchivoBlack-Regular", 66); c.fillText(std::string("→ ") + L[i][1], 64, y + 72); c.fillStyle("rgba(80,110,170,.35)"); c.fillRect(60, y + 100, 780, 4); } }); }
P liste1() { Uc u = ictima("ckm", 1.3, true); auto& c = u.c; post(u.s, "SORU SORMAK", "TEHLİKELİ", KR, KI, GX + 0.5, -1.7, 2.62); c->key({.t = 0, .dur = 0, .face = "smug", .yaw = -0.35, .gaze = vec2{-0.7, 0.6}, .pitch = 0.1}).key({.t = 0.45, .dur = 0.14, .ease = "back", .face = "grin", .pitch = 0., .gaze = vec2{0, 0}, .yaw = -0.05, .tilt = -5, .pop = 0.6}).key({.t = 0.85, .dur = 0.12, .tilt = 4, .browR = 12}); c->blink({0.42});
  return u.s.go(kam({GX - 0.25, 1.4, GZ + 1.95}, {GX - 0.1, 1.28, GZ}, 62, 0.16)); }
P liste2() { Stage s; s.w = yard("cityDay", "day"); temizle(s); N p = esya("pano_bos", {0, 0, 0}, 1); p->add(decal(listeYazi(), 0.272, 0.356, {0, -0.015, 0.0215}, {.local = true})); N g = group(); p->scl = {3.1, 3.1, 3.1}; p->pos = {0.1, 1.45, 1.6}; p->rot = euler(-0.03, 0.05, -0.02); g->add(p); s.w->add(kutuphane::kur(g));
  return s.go({{.t = 0, .p = {0.1, 1.34, 3.35}, .look = vec3{0.1, 1.27, 1.6}, .fov = 62}, {.t = 0.05, .p = {0.1, 1.33, 3.05}, .look = vec3{0.1, 1.25, 1.6}, .fov = 62, .move = 2.6, .ease = "soft"}}); }

// ------------------------------------------------------------------ görev
constexpr double WZ = -1.1;      // yemekhane duvarının ön yüzü
/** Yemekhane önü. boya: sürülmüş bölümün sol alt köşesi (yoksa yok). */
Stage yemekhane(const std::string& lk, const std::string& tm, double ax = 0, std::vector<vec3> boya = {}) {
  Stage s; s.w = std::make_shared<World>(lk); dress(); breathe(*s.w, {.place = "field", .time = tm, .strength = 0.6}); temizle(s); N g = group(); g->add(esya("zemin_tas", {}, 1, {}, true)); g->add(esya("yemekhane", {ax, 0, WZ}, 1, {}, true)); hang(g, board("YEMEKHANE", "", "#4d5729", "#f4ecd6"), 2.3, 0.6, {ax - 0.2, 3.62, WZ + 0.06});
  for (auto& b : boya) g->add(esya("islak_boya", b, 1, {}, true)); s.w->add(kutuphane::kur(g)); s.w->nearShadow = {{0.5, 0.5, 0}, 12}; return s; }
P duvar1() { Uc u = ictima("cm", 1.4, true, {1.5, 0, GZ}); auto& c = u.c; post(u.s, "AFERİN", "GÜNDE 1 ADET", KR, KI, 0.55, -1.9, 2.74); c->key({.t = 0, .dur = 0, .talk = "shout"}).key({.t = 0.06, .dur = 0.14, .ease = "back", .face = "angry", .lean = -7, .handR = vec2{96, 30}, .pop = 0.9}).key({.t = 0.95, .dur = 0.08, .face = "stern", .talk = "off"}); u.m->key({.t = 0.1, .dur = 0.12, .ease = "back", .face = "happy", .pop = 0.8}).key({.t = 0.7, .dur = 0.12, .tilt = -5});
  return u.s.go(kam({0.32, 1.46, 5.6}, {0.36, 1.34, GZ}, 62, 0.16)); }
P duvar2() { Stage s = yemekhane("cityDay", "day", -0.4); A m = s.who("max", {-0.55, 0, 0.6}), c = s.who("gus", {0.75, 0, 0.7}); liste(s, c, 2.4);
  c->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .yaw = -0.4, .talk = "shout"}).key({.t = 0.1, .dur = 0.14, .ease = "back", .handR = vec2{110, 50}, .tilt = 4, .pop = 0.7}).key({.t = 1.0, .dur = 0.14, .handR = vec2{96, -30}, .tilt = -4}).key({.t = 2.1, .dur = 0.08, .talk = "off"});
  m->key({.t = 0, .dur = 0, .face = "grin", .pose = "hipsHands", .yaw = 0.3}).key({.t = 0.3, .dur = 0.08, .face = "spot", .yaw = -0.3, .gaze = vec2{-0.8, -0.6}}).key({.t = 0.85, .dur = 0.12, .yaw = 0.35, .gaze = vec2{0.8, -0.6}}).key({.t = 1.35, .dur = 0.08, .ease = "back", .face = "shock", .pose = "seesIt", .yaw = 0.05, .gaze = vec2{0, 0}, .pop = 1}); m->blink({0.27, 1.32});
  return s.go({{.t = 0, .p = {0.1, 1.55, 3.9}, .look = vec3{0.1, 1.7, 0}, .fov = 66}, {.t = 0.05, .p = {0.15, 1.75, 6.9}, .look = vec3{0.05, 1.95, 0}, .fov = 66, .move = 2.1, .ease = "soft"}}); }
P duvar3() { Stage s = yemekhane("cityDay", "day", -0.4); A c = s.who("gus", {0.55, 0, 0.5}), m = s.who("max", {-0.72, 0, 0.4});
  c->key({.t = 0, .dur = 0, .face = "mean", .pose = "relaxed", .yaw = -0.35, .talk = "calm"}).key({.t = 0.68, .dur = 0.14, .ease = "back", .lean = -5, .tilt = -4, .pop = 0.8}).key({.t = 1.3, .dur = 0.1, .face = "grin", .talk = "off"}); tut(*s.w, c, esya("rulo", {}, 1, {}, false), true, [](double t) { return vec3{-0.50, 0.92 + 0.16 * ease(clamp((t - 0.55) / 0.3), "back"), -0.15}; }, {-0.012, -0.58, 0.30}, 1.8, 0.478);
  m->key({.t = 0, .dur = 0, .face = "nervous", .pose = "stand", .yaw = 0.4, .sweat = 1}).key({.t = 0.75, .dur = 0.08, .ease = "back", .face = "shock", .lean = -5, .pop = 1}).key({.t = 1.3, .dur = 0.14, .face = "sad", .pose = "slump", .lean = 0.});
  return s.go(kam({-0.07, 1.5, 3.8}, {-0.08, 1.42, 0.4}, 62, 0.16)); }

// ------------------------------------------------------------------ izin
P izin1() { Uc u = ictima("ck", 2.1); auto& c = u.c; post(u.s, "İZİN", "HAYAL DEĞİL", YE, "#f7efcf", 1.42, -1.9, 2.66);
  c->key({.t = 0, .dur = 0, .talk = "calm"}).key({.t = 0.6, .dur = 0.12, .face = "suspicious", .gaze = vec2{-0.8, 0}}).key({.t = 1.2, .dur = 0.1, .talk = "off"}).key({.t = 1.42, .dur = 0.14, .ease = "back", .face = "happy", .tilt = -5, .handR = vec2{86, -36}, .pop = 0.9, .talk = "happy"});
  u.k->key({.t = 0, .dur = 0, .yaw = 0.5}).key({.t = 1.62, .dur = 0.1, .ease = "back", .face = "surprised", .pop = 0.9}); u.k->blink({0.8});
  return u.s.go(kam({1.5, 1.46, 4.5}, {1.52, 1.34, 0.4}, 62, 0.16)); }
P izin2() { Uc u = ictima("km", 1.6); post(u.s, "İZİN", "HAYAL DEĞİL", YE, "#f7efcf", 0.0, -2.0, 2.72); u.k->key({.t = 0, .dur = 0, .face = "cheerful", .pose = "armsUp", .yaw = 0.05}).key({.t = 0.03, .dur = 0.14, .ease = "back", .pop = 1}).key({.t = 0.5, .dur = 0.14, .tilt = -6}).key({.t = 0.9, .dur = 0.14, .ease = "back", .tilt = 6, .pop = 0.7}); u.m->key({.t = 0, .dur = 0, .face = "shock", .yaw = 0.6}).key({.t = 0.75, .dur = 0.16, .face = "sad", .pose = "slump", .tilt = -6});
  return u.s.go(kam({0.1, 1.46, 3.25}, {0.03, 1.36, 0}, 64, 0.16)); }
N valizli() { return esya("valiz", {}, 1.15); }
P izin3() { Stage s = room("#8fc0b8", "#d98a4a", "#b8743f"); window(*s.w, 1.35, 2.15, -2.2, "#ffe2a0"); N g = group(); hang(g, board("İZNE GİDEN", "ARKAYA BAKMAZ", KR, KI), 1.2, 0.66, {-0.15, 2.72, -2.12}); s.w->add(kutuphane::kur(g)); bunk(s, -1.05, -1.45, "#3f6fb0");
  A k = s.who("leo", {0.1, 0, 0}); k->key({.t = 0, .dur = 0, .face = "content", .pose = "handOnHip", .yaw = 0.1, .tilt = 4}).key({.t = 0.1, .dur = 0.14, .ease = "back", .tilt = -5, .pop = 0.7}).key({.t = 0.5, .dur = 0.1, .ease = "back", .face = "wink", .tilt = 4, .pop = 0.6}); hold(*s.w, k, valizli(), true, [](double) { return vec3{-0.52, 0.56, -0.2}; }, {0, 0.30, 0}, 0, 1.1);
  return s.go(kam({0.05, 1.45, 3.1}, {0.02, 1.28, 0}, 66, 0.2)); }

// ------------------------------------------------------------------ bitmeyen duvar
/** Murat duvarı boyuyor: rulo iner çıkar, el sapta. */
void rulola(Stage& s, const A& m, double to) {
  const vec3 at = m->placeAt(0); const double Z = WZ + 0.075 - at.z; auto yy = [](double t) { const double q = std::fmod(t / 0.55, 2); return 1.45 + 0.40 * (0.5 - 0.5 * std::cos(PI * (q < 1 ? q : 2 - q))); };
  const vec3 sap{-0.012, -0.58, 0.30}; hold(*s.w, m, esya("rulo", {}, 1, {}, false, {{"#ffd83a", "#e8b000"}}), false, [=](double t) { return vec3{0.50, yy(t), Z}; }, sap, 0, to); }
const vec3 BOYA{-1.52, 0.72, WZ - 0.002};
Stage sonSet(const std::string& lk, const std::string& tm, A& m) { Stage s = yemekhane(lk, tm, 0.3, {BOYA}); m = s.who("max", {-0.22, 0, -0.42}, 0.35); N g = group(); g->add(esya("boya_kovasi", {-0.92, 0.16, -0.25}, 1, euler(0, 0.4, 0), true)); s.w->add(kutuphane::kur(g)); s.solid("boya kovası", {-0.92, 0, -0.25}, 0.2); return s; }
P final1() { A m; Stage s = sonSet("cityDay", "day", m); m->key({.t = 0, .dur = 0, .face = "tired", .pose = "slump", .yaw = 0.25, .sweat = 1}).key({.t = 0.5, .dur = 0.1, .face = "spot", .yaw = 0.5, .gaze = vec2{0.9, -0.3}}).key({.t = 0.95, .dur = 0.12, .ease = "back", .face = "nervousPeak", .yaw = 0.1, .gaze = vec2{0, 0}, .pop = 0.7}); rulola(s, m, 1.6);
  return s.go(kam({0.05, 1.52, 3.3}, {-0.05, 1.5, -0.4}, 64, 0.1)); }
P final2() { A m; Stage s = sonSet("dusk", "golden", m); A k = s.who("leo", {1.5, 0, 0.55}, -0.2); N g = group(); hang(g, board("DİKKAT", "TAZE BOYA", KR, KI), 0.9, 0.5, {2.0, 2.45, WZ + 0.05}); s.w->add(kutuphane::kur(g));
  k->key({.t = 0, .dur = 0, .face = "happy", .pose = "wave", .yaw = -0.35}).key({.t = 0.05, .dur = 0.14, .ease = "back", .pop = 0.8}).key({.t = 0.55, .dur = 0.14, .tilt = -6}).key({.t = 1.0, .dur = 0.12, .ease = "back", .face = "wink", .tilt = 5, .pop = 0.6}); hold(*s.w, k, valizli(), true, [](double) { return vec3{-0.50, 0.56, -0.2}; }, {0, 0.30, 0}, 0, 1.8);
  m->key({.t = 0, .dur = 0, .face = "sad", .pose = "slump", .yaw = 0.5, .gaze = vec2{0.9, 0.1}, .sweat = 1}).key({.t = 1.0, .dur = 0.12, .ease = "back", .face = "nervousPeak", .yaw = 0.1, .gaze = vec2{0, 0}, .pop = 0.7}); rulola(s, m, 1.8);
  return s.go({{.t = 0, .p = {0.75, 1.5, 3.9}, .look = vec3{0.68, 1.45, -0.1}, .fov = 64}, {.t = 0.02, .p = {0.7, 1.62, 5.0}, .look = vec3{0.62, 1.62, -0.1}, .fov = 64, .move = 1.5, .ease = "soft"}}); }
}  // namespace

RK_SCENE(yetenek2) {
  auto C = [](std::string ad, P (*f)()) { return Shot{ad, 2, [=] { kutuphane::basla(ad); return f(); }}; };
#define Q(x) C(#x, x)
  Film f = joinShots({Q(hook1), Q(hook2), Q(ictima1), Q(ictima2), Q(emir1), Q(emir2), Q(emir3), Q(fis1), Q(fis2), Q(kemal), Q(one), Q(resim), Q(soru1), Q(soru2), Q(yok1), Q(yok2), Q(gulme), Q(is1), Q(is2), Q(is3), Q(liste1), Q(liste2), Q(duvar1), Q(duvar2), Q(duvar3), Q(izin1), Q(izin2), Q(izin3), Q(final1), Q(final2)});
#include "yetenek2_altyazi.h"
  return f;
}
