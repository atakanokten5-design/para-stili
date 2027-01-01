// 10 deneme sahnesi, her biri 3 saniye (2 plan). Hepsi tek filmde, plan plan render alınır.
#include "../kutuphane/ortak.h"
namespace {
using A = std::shared_ptr<Actor>;
Mat L(const std::string& c) { return surf(c, {.local = true}); }
void face(Stage& s, int f, std::function<double(double)> slip = {}) { s.w->tick([=](double t, World&) { FACE = f; SLIP = slip ? slip(t) : 0; }); FACE = f; }
Stage out(const std::string& lk, const std::string& tm, bool lit = false) { Stage s; s.w = yard(lk, tm, lit); s.w->tick([](double, World&) { FACE = 0; SLIP = 0; }); return s; }
/** Direkli tabela. */
void post(Stage& s, const std::string& a, const std::string& b, const std::string& bg, const std::string& fg, double x, double z, double y = 2.5) { N g = group(), d = esya("direk", {x, 0, z}, 1, {}, true); d->scl = {1, y + 0.3, 1}; g->add(d); g->add(esya("direk_dip", {x, 0, z}, 1, {}, true)); hang(g, board(a, b, bg, fg), 1.1, 0.64, {x, y, z + 0.072}); s.w->add(kutuphane::kur(g)); s.solid("direk", {x, 0, z}, 0.05); }
std::vector<Stop> med(double x, double z = 3.6) { return {{.t = 0, .p = {x, 1.42, z + 0.35}, .look = vec3{x - 0.02, 1.2, 0}, .fov = 66}, {.t = 0.02, .p = {x, 1.42, z}, .look = vec3{x, 1.22, 0}, .fov = 66, .move = 0.9, .creep = 0.1, .ease = "soft"}}; }
std::vector<Stop> near(double x, double z = 2.7) { return {{.t = 0, .p = {x, 1.45, z}, .look = vec3{x, 1.34, 0}, .fov = 66, .creep = 0.14}}; }

// 1 ---------------------------------------------------------------- Boş Kova
Stage kovaSet(double x0, double x1) {
  Stage s = out("cityDay", "day"); post(s, "SU TASARRUFU", "FAZLA ABARTMA", "#f4ecd6", "#b8342f", 0.05, -1.9);
  A m = s.who("max", {x0, 0, 0}), c = s.who("gus", {0.75, 0, 0.1});
  m->key({.t = 0, .dur = 0, .face = "smug", .pose = "strut", .yaw = 0.35}); if (x1 != x0) m->key({.t = 0.01, .dur = 0.7, .at = vec3{x1, 0, 0}, .walk = 1});
  c->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.6, .talk = "angry"});
  return s;
}
void kovaVer(Stage& s, int from = 0) { N b = esya("kova"); hold(*s.w, s.people[0], b, false, [](double) { return vec3{0.5, 0.5, -0.25}; }, {0, 0.34, 0}); }
std::shared_ptr<World> kova1() { Stage s = kovaSet(-0.55, -0.55); auto& c = s.people[1]; c->key({.t = 0.1, .dur = 0.12, .ease = "back", .lean = -6, .pop = 0.6}); kovaVer(s); return s.go(med(0.1, 3.5)); }
std::shared_ptr<World> kova2() { Stage s = kovaSet(-0.45, -0.45); auto &m = s.people[0], &c = s.people[1];
  c->key({.t = 0.02, .dur = 0.16, .ease = "back", .face = "surprised", .pitch = 0.25, .lean = -11, .pop = 0.7}).key({.t = 0.8, .dur = 0.08, .talk = "off"}).key({.t = 1.0, .dur = 0.14, .face = "deadpan", .pitch = 0., .lean = -3});
  m->key({.t = 0.45, .dur = 0.1, .face = "nervous", .pitch = 0.2}).key({.t = 1.05, .dur = 0.12, .ease = "back", .face = "grin", .pitch = 0., .pop = 0.6}); kovaVer(s);
  for (int q = 0; q < 5; q++) { N moth = group(), l = esya("kelebek_kanat"), r = esya("kelebek_kanat"); const double f = -0.5 + q * 0.35; l->scl = {-1, 1, 1}; l->rot = euler(0, 0, -f); r->rot = euler(0, 0, f); moth->add(l); moth->add(r); moth->add(esya("kelebek_govde")); moth->scl = {1.35, 1.35, 1.35};   // kanat çırpma: beş duruş sırayla görünür
    moth->pos = {0.06, 1.35, 0.12}; moth->rot = euler(0.7, 0, 0); kutuphane::elde(*s.w, moth); s.w->tick([=](double t, World&) { double u = clamp((t - 0.55) / 1.2); moth->visible = t > 0.55 && int(std::lround(2 + 2 * std::sin(t * 50))) == q; moth->pos = {0.02 + 0.1 * std::sin(u * 9), 0.7 + 1.37 * u, 0.12}; const double b = 1.35 * clamp(0.3 + 3.2 * u); moth->scl = {b, b, b}; moth->rot = euler(0.7, 0, 0.3 * std::sin(u * 7)); }); }
  return s.go(near(0.12, 2.9)); }

// 2 ---------------------------------------------------------------- Bir Şey Soracağım
Stage danismaSet() {
  Stage s = room("#e8a24a", "#3f7f6a", "#a8683a"); N g = group();
  hang(g, board("DANIŞMA", "", "#d8352a", "#fff4d8"), 1.3, 0.6, {-0.05, 2.72, -2.12}); for (double x : {-0.35, -0.05, 0.25}) g->add(mesh(coneGeo(0.09, 0.16, 3), surf("#d8352a"), {x, 2.27, -2.1}, euler(PI, 0, 0)));
  for (double y : {1.55, 2.05}) { g->add(esya("raf", {1.85, y, -2.02}, 1, {}, true)); for (int i = 0; i < 6; i++) g->add(esya("kavanoz", {1.2 + i * 0.26, y + 0.03, -1.98}, 1.05, euler(0, i, 0), true, {{"#e0503a", i % 3 == 0 ? "#3f8fc0" : i % 3 == 1 ? "#7fae3a" : "#e0503a"}})); }
  hang(g, board("ÇAY 1 SORU", "TOST 2 SORU", "#2f4a3a", "#f7efcf"), 0.95, 0.58, {-1.27, 2.78, -2.12}); s.w->add(kutuphane::kur(g));
  A m = s.who("max", {-0.05, 0, 0}), c = s.who("gus", {0.88, 0, 0.05}), k = s.who("leo", {-0.82, 0, -0.1}), i = s.who("ivy", {-1.74, 0, -0.25});
  m->key({.t = 0, .dur = 0, .face = "nervous", .pose = "stand", .yaw = -0.3, .sweat = 1}); k->key({.t = 0, .dur = 0, .face = "talk", .pose = "stand", .yaw = 0.6}); i->key({.t = 0, .dur = 0, .face = "glance", .pose = "stand", .yaw = 0.6}); c->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .yaw = -0.5, .talk = "shout"});
  hold(*s.w, i, esya("cay", {}, 1.6), false, [](double) { return vec3{0.36, 1.0, -0.25}; }, {-0.03, -0.0, 0});
  return s;
}
std::shared_ptr<World> danisma1() { Stage s = danismaSet(); s.people[0]->key({.t = 0.15, .dur = 0.1, .ease = "back", .face = "surprised", .yaw = 0.5, .pop = 0.8}); s.people[2]->key({.t = 0.3, .dur = 0.15, .ease = "back", .tilt = 5, .pop = 0.4}); return s.go(med(-0.2, 4.0)); }
std::shared_ptr<World> danisma2() { Stage s = danismaSet(); s.people[1]->key({.t = 0.02, .dur = 0.14, .ease = "back", .lean = -6, .gripL = vec3{0.36, 1.32, -0.05}, .pop = 0.6}).key({.t = 0.86, .dur = 0.08, .talk = "off"});
  s.people[0]->key({.t = 0, .dur = 0, .face = "surprised", .yaw = 0.5}).key({.t = 0.75, .dur = 0.14, .yaw = 0., .pitch = -0.3, .gaze = vec2{0, -1}}).key({.t = 1.15, .dur = 0.1, .ease = "back", .face = "shock", .pitch = 0., .pop = 1}); return s.go(near(0.2, 3.2)); }

// 3 ---------------------------------------------------------------- Sayım
N pano() { return esya("pano"); }
Stage sayimSet(double cx = 1.3) {
  Stage s = out("dawn", "morning"); s.w->lamps = {{{0.1, 3.0, 2.2}, hex("#ffd8b0"), 0.9, 8}}; post(s, "MEVCUT: 3", "BULUNAN: 2", "#2f4a3a", "#f7efcf", 0.75, -2.0);
  A m = s.who("max", {-0.45, 0, 0}), k = s.who("leo", {0.35, 0, 0}), i = s.who("ivy", {-1.25, 0, -0.1}), c = s.who("gus", {cx, 0, 0.2});
  m->key({.t = 0, .dur = 0, .face = "drive", .pose = "point", .yaw = -0.5}); k->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.5, .talk = "calm"}); i->key({.t = 0, .dur = 0, .face = "tired", .pose = "stand", .yaw = 0.1}); c->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.5});
  return s;
}
void panoVer(Stage& s) { N p = pano(); p->rot = euler(0, 0.25, 0.1); hold(*s.w, s.people[3], p, true, [](double) { return vec3{-0.44, 1.0, -0.26}; }, {0.08, -0.16, 0.03}); }
std::shared_ptr<World> sayim1() { Stage s = sayimSet(); s.people[0]->key({.t = 0.35, .dur = 0.12, .ease = "back", .yaw = 0.5, .pop = 0.5}).key({.t = 0.85, .dur = 0.12, .ease = "back", .yaw = -0.4, .pop = 0.5}); s.people[3]->key({.t = 0.5, .dur = 0.12, .browR = 12, .tilt = 4}); panoVer(s); return s.go(med(0.1, 4.2)); }
std::shared_ptr<World> sayim2() { Stage s = sayimSet(1.75); s.people[1]->key({.t = 0.02, .dur = 0.14, .ease = "back", .pose = "shrug", .yaw = 0.1, .tilt = -5, .pop = 0.5}).key({.t = 1.18, .dur = 0.06, .talk = "off"}); s.people[0]->key({.t = 0, .dur = 0, .face = "smug", .yaw = 0.3, .pose = "hipsHands"}).key({.t = 0.95, .dur = 0.1, .ease = "back", .face = "shock", .pose = "stand", .yaw = 0., .pop = 1}); panoVer(s); return s.go(near(-0.02, 2.9)); }

// 4 ---------------------------------------------------------------- Şafak Hesabı
N valiz() { return esya("valiz"); }
N takvim() { N g = esya("takvim"); g->add(decal(board("ŞAFAK", "0", "#dccfae", "#6a120c"), 0.38, 0.23, {0, 0.085, 0.016}, {.local = true})); return g; }
Stage takvimSet() {
  Stage s = out("taxiDay", "golden"); post(s, "TERHİS →", "BU TARAF DEĞİL", "#4d5729", "#f7efcf", 0.1, -2.1);
  A m = s.who("max", {-0.42, 0, 0}), c = s.who("gus", {0.9, 0, 0.05});
  m->key({.t = 0, .dur = 0, .face = "happy", .pose = "stand", .yaw = 0.35}); c->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .yaw = -0.45, .talk = "calm"}); return s;
}
void takvimVer(Stage& s) { N v = valiz(), t = takvim(); hold(*s.w, s.people[0], v, true, [](double) { return vec3{-0.46, 0.52, -0.25}; }, {0, 0.26, 0}); t->rot = euler(0, 0.1, 0.06); hold(*s.w, s.people[1], t, true, [](double) { return vec3{-0.5, 1.06, -0.28}; }, {0.14, -0.2, 0.03}); }
std::shared_ptr<World> takvim1() { Stage s = takvimSet(); s.people[1]->key({.t = 0.1, .dur = 0.14, .ease = "back", .lean = -5, .pop = 0.5}); s.people[0]->key({.t = 0.4, .dur = 0.2, .tilt = -5, .pop = 0.4}); takvimVer(s); return s.go(med(0.06, 3.8)); }
std::shared_ptr<World> takvim2() { Stage s = takvimSet(); s.people[1]->key({.t = 0.02, .dur = 0.12, .tilt = 5, .browR = 10}).key({.t = 1.3, .dur = 0.08, .talk = "off"}); s.people[0]->key({.t = 0.35, .dur = 0.1, .face = "surprised", .pop = 0.6}).key({.t = 0.95, .dur = 0.25, .ease = "back", .face = "sad", .pose = "slump", .yaw = 0.1, .tilt = 6}); takvimVer(s); return s.go(near(-0.18, 3.0)); }

// 5 ---------------------------------------------------------------- Yatak Teftişi
Stage yatakSet() {
  Stage s = room("#8fc0b8", "#d98a4a", "#b8743f"); window(*s.w, 1.75, 2.15, -2.2, "#ffe2a0"); N g = group(); hang(g, board("YATAK DÜZENİ", "1 MM HATA YOK", "#f4ecd6", "#b8342f"), 1.15, 0.64, {-0.1, 2.75, -2.12}); s.w->add(kutuphane::kur(g)); bunk(s, -0.88, -1.45, "#d8352a");
  A m = s.who("max", {0.62, 0, 0}), c = s.who("gus", {-0.6, 0, 0.1}); face(s, 2);
  m->key({.t = 0, .dur = 0, .face = "asleep", .pose = "slump", .yaw = -0.2, .tilt = 8}); c->key({.t = 0, .dur = 0, .face = "content", .pose = "relaxed", .yaw = -0.35, .talk = "calm"}); return s;
}
void cetvelVer(Stage& s) { N r = esya("cetvel"); r->rot = euler(0, 0, 0.35); hold(*s.w, s.people[1], r, true, [](double) { return vec3{-0.5, 1.16, -0.26}; }, {0.08, -0.2, 0}); }
std::shared_ptr<World> yatak1() { Stage s = yatakSet(); s.people[1]->key({.t = 0.1, .dur = 0.14, .ease = "back", .tilt = -4, .pop = 0.4}).key({.t = 1.05, .dur = 0.14, .yaw = 0.5, .face = "suspicious"}); s.people[0]->key({.t = 0.7, .dur = 0.4, .tilt = 14}); cetvelVer(s); return s.go(med(0.02, 3.6)); }
std::shared_ptr<World> yatak2() { Stage s = yatakSet(); s.people[1]->key({.t = 0, .dur = 0, .face = "stern", .yaw = 0.55}).key({.t = 1.3, .dur = 0.06, .talk = "off"}); s.people[0]->key({.t = 0, .dur = 0, .face = "tired", .tilt = 10}).key({.t = 0.75, .dur = 0.1, .ease = "back", .face = "surprisedL", .pose = "stand", .tilt = 0., .yaw = 0., .pop = 1}).key({.t = 1.2, .dur = 0.1, .face = "nervous"}); cetvelVer(s); return s.go(near(0.25, 2.8)); }

// 6 ---------------------------------------------------------------- Mıntıka
Stage mintikaSet() {
  Stage s = out("country", "day"); post(s, "YERE DÜŞEN", "HER ŞEY SENİN", "#f4ecd6", "#2f6a3a", 0.85, -2.1, 2.72);
  N p = esya("cam"); p->pos = {-1.15, 0, -0.35}; s.w->add(kutuphane::kur(p)); s.solid("çam gövdesi", p->pos, 0.11);
  A m = s.who("max", {-0.66, 0, 0}), k = s.who("leo", {0.2, 0, 0.05}), c = s.who("gus", {1.0, 0, 0});
  m->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = -0.5, .sweat = 1}); for (int i = 0; i < 24; i++) { const double t = i * 0.12, x = 0; m->key({.t = t, .dur = i ? 0.1 : 0., .lean = i % 2 ? -5. : 1., .gripL = vec3{-1.14 - x, 1.2, -0.33}, .gripR = vec3{-1.14 - x, 0.95, -0.33}}); }
  k->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.5, .talk = "calm"}); c->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.5}); return s;
}
void supurgeVer(Stage& s) { N b = esya("supurge"); b->rot = euler(0, 0, -0.04); hold(*s.w, s.people[1], b, false, [](double) { return vec3{0.37, 0.01, -0.28}; }, {0.03, 0.86, 0}); }
std::shared_ptr<World> mintika1() { Stage s = mintikaSet(); s.people[2]->key({.t = 0.5, .dur = 0.12, .browR = 12, .tilt = 4}); supurgeVer(s); return s.go(med(0.0, 4.1)); }
std::shared_ptr<World> mintika2() { Stage s = mintikaSet(); s.people[1]->key({.t = 0.02, .dur = 0.14, .ease = "back", .pose = "shrug", .yaw = 0.15, .tilt = -5, .pop = 0.5}).key({.t = 1.25, .dur = 0.06, .talk = "off"});
  N cone = esya("kozalak", {}, 1.25, {}, false, {{"#8a5230", "#c08040"}, {"#b8743f", "#e8b468"}, {"#5f3a20", "#8a5230"}}); cone->pos = {-0.66, 2.1, 0.08}; kutuphane::elde(*s.w, cone);
  s.w->tick([=](double t, World&) { const double h = 0.95, u = t - h; cone->visible = t > 0.6; cone->pos = u < 0 ? vec3{-0.66, 2.1 + 4.9 * u * u * 2.2, 0.08} : vec3{-0.66 - 0.5 * u, 2.1 + 1.5 * u - 4.9 * u * u, 0.25 + 0.5 * u}; cone->rot = euler(0, 0, t * 7); });
  s.people[0]->key({.t = 0.95, .dur = 0.06, .ease = "back", .face = "dazed", .tilt = -8, .squeeze = 0.4, .pop = 1}); supurgeVer(s); return s.go(near(-0.25, 3.0)); }

// 7 ---------------------------------------------------------------- Bot
N sparkle(double r) { N g = group(); for (int i = 0; i < 2; i++) { g->add(mesh(coneGeo(r * 0.16, r, 4), surf("#ffffff", {.emit = 1.6, .local = true}), {i ? r * 0.5 : 0, i ? 0 : r * 0.5, 0}, euler(0, 0, i ? -PI / 2 : 0))); g->add(mesh(coneGeo(r * 0.16, r, 4), surf("#ffffff", {.emit = 1.6, .local = true}), {i ? -r * 0.5 : 0, i ? 0 : -r * 0.5, 0}, euler(0, 0, i ? PI / 2 : PI))); } return g; }
N bot() { return esya("bot", {}, 1.2); }
Stage botSet() {
  Stage s = room("#a8c4e0", "#d8804a", "#c08850", "roomNight"); bunk(s, 1.40, -1.5, "#3f8f5a"); N g = group(); hang(g, board("BOT AYNA GİBİ", "AYNA NEREDE?", "#f4ecd6", "#2f4a8a"), 1.15, 0.64, {-0.55, 2.76, -2.12}); s.w->add(kutuphane::kur(g));
  A k = s.who("leo", {-0.1, 0, 0}), m = s.who("max", {0.85, 0, -0.05}); face(s, 3); s.w->lamps = {{{0.2, 2.9, 1.6}, hex("#ffd8a0"), 2.2, 8}, {{-1.4, 2.6, 1.2}, hex("#ffd090"), 1.6, 6}};
  k->key({.t = 0, .dur = 0, .face = "smug", .pose = "stand", .yaw = -0.5, .talk = "calm"}); m->key({.t = 0, .dur = 0, .face = "glance", .pose = "stand", .yaw = -0.5}); return s;
}
void botVer(Stage& s) { N b = bot(); b->rot = euler(0, 0.9, 0); hold(*s.w, s.people[0], b, true, [](double t) { return vec3{-0.57, 1.06 + 0.01 * std::sin(t * 5), -0.24}; }, {0.06, -0.03, 0}); N st = sparkle(kutuphane::GERCEK ? 0.13 : 0.2); st->pos = {-0.72, 1.52, 0.05}; s.w->add(st); s.w->tick([=](double t, World&) { double k = std::fmod(t, 0.7) / 0.7; st->scl = vec3{1, 1, 1} * (0.05 + std::sin(k * PI)); st->rot = euler(0, 0, k); }); }
std::shared_ptr<World> bot1() { Stage s = botSet(); s.people[0]->key({.t = 0.1, .dur = 0.14, .ease = "back", .tilt = -5, .pop = 0.4}).key({.t = 0.9, .dur = 0.14, .tilt = 5}); s.people[1]->key({.t = 0.6, .dur = 0.12, .face = "suspicious", .lean = -5}); botVer(s); return s.go(med(0.12, 3.6)); }
std::shared_ptr<World> bot2() { Stage s = botSet(); s.people[0]->key({.t = 0, .dur = 0, .face = "grin"}).key({.t = 1.12, .dur = 0.08, .ease = "back", .face = "wink", .talk = "off", .pop = 0.7}); s.people[1]->key({.t = 0, .dur = 0, .face = "suspicious"}).key({.t = 0.75, .dur = 0.12, .ease = "back", .face = "notice", .pose = "think", .yaw = 0., .pop = 0.8}); botVer(s); return s.go(near(0.0, 3.0)); }

// 8 ---------------------------------------------------------------- İkinci Tabak
Stage tabakSet() {
  Stage s = room("#f0c05a", "#c8503a", "#8f6a4a"); N g = group(); hang(g, board("KİŞİ BAŞI", "1 TABAK", "#2f4a3a", "#f7efcf"), 1.15, 0.68, {0.28, 2.72, -2.12}); window(*s.w, -1.72, 2.15, -2.2, "#a8d8f0");
  g->add(esya("tezgah", {0.7, 0, -1.35}, 1, {}, true)); g->add(esya("kazan", {0.12, 0.965, -1.35}, 0.95, {}, true)); for (double x : {1.25, 1.72}) g->add(esya("tabak", {x, 0.995, -1.3}, 1, {}, true)); g->add(esya("cay", {0.68, 0.955, -1.2}, 1.3, {}, true)); s.w->add(kutuphane::kur(g)); for (double x : {-0.8, 0., 0.8, 1.6}) s.solid("tezgâh", {x, 0, -1.35}, 0.35);
  A m = s.who("max", {-0.5, 0, 0}), c = s.who("gus", {0.78, 0, 0.05}); m->key({.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0.3, .talk = "calm"}); c->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.5, .lean = -4}); return s;
}
void tabakVer(Stage& s) { N p = esya("tabak"); p->rot = euler(0.5, 0, 0); hold(*s.w, s.people[0], p, true, [](double) { return vec3{-0.52, 1.0, -0.25}; }, {0.08, -0.01, 0}); }
std::shared_ptr<World> tabak1() { Stage s = tabakSet(); face(s, 1); s.people[0]->key({.t = 0.1, .dur = 0.14, .ease = "back", .tilt = -4, .pop = 0.4}); s.people[1]->key({.t = 0.45, .dur = 0.12, .browR = 12, .tilt = 5}); tabakVer(s); return s.go(med(0.1, 3.5)); }
std::shared_ptr<World> tabak2() { Stage s = tabakSet(); face(s, 1, [](double t) { return smoothstep(1.0, 1.18, t); }); s.people[0]->key({.t = 0, .dur = 0, .face = "smug", .yaw = 0.15}).key({.t = 1.0, .dur = 0.06, .talk = "off"}).key({.t = 1.22, .dur = 0.1, .ease = "back", .face = "nervous", .sweat = 1, .pop = 0.8}); s.people[1]->key({.t = 1.15, .dur = 0.12, .face = "stern", .lean = -8}); tabakVer(s); return s.go(near(-0.2, 2.9)); }

// 9 ---------------------------------------------------------------- Koş Bekle
Stage kosSet() {
  Stage s = out("dusk", "morning", true); post(s, "1. KOŞ", "2. BEKLE", "#d8352a", "#fff4d8", 0.02, -1.9);
  A m = s.who("max", {-0.45, 0, 0}), c = s.who("gus", {0.82, 0, 0.05}); m->key({.t = 0, .dur = 0, .face = "tired", .pose = "stand", .yaw = 0.35, .talk = "happy"}); c->key({.t = 0, .dur = 0, .face = "suspicious", .pose = "relaxed", .yaw = -0.5}); s.w->lamps = {{{0.2, 2.9, 2.0}, hex("#ffc890"), 0.6, 7}, {{1.04, 2.7, -6.4}, hex("#ffc070"), 1.2, 6}}; return s;
}
void saatVer(Stage& s) { N g = esya("saat");
  hold(*s.w, s.people[0], g, true, [](double t) { return vec3{-0.53, 1.1 + 0.05 * smoothstep(0.1, 0.25, t), -0.25}; }, {0.15, -0.03, 0}); s.w->tick([=](double t, World&) { g->rot = euler(0, 0.1, 0.05 * std::sin(t * 55)); }); }
std::shared_ptr<World> kos1() { Stage s = kosSet(); s.people[0]->key({.t = 0.08, .dur = 0.12, .ease = "back", .face = "happy", .tilt = -5, .pop = 0.8}); s.people[1]->key({.t = 0.7, .dur = 0.12, .face = "surprised", .pop = 0.5}); saatVer(s); return s.go(med(0.12, 3.6)); }
std::shared_ptr<World> kos2() { Stage s = kosSet(); s.people[0]->key({.t = 0, .dur = 0, .face = "grin", .yaw = 0.1}).key({.t = 0.82, .dur = 0.06, .talk = "off"}).key({.t = 1.05, .dur = 0.3, .face = "asleep", .tilt = 12, .lean = 4}); s.people[1]->key({.t = 0, .dur = 0, .face = "surprised"}).key({.t = 1.2, .dur = 0.12, .face = "deadpan", .yaw = 0.}); saatVer(s); return s.go(near(-0.05, 2.9)); }

// 10 --------------------------------------------------------------- Sağa Dön
Stage sagSet() {
  Stage s = out("avenueDay", "day"); post(s, "SAĞ →", "EMİN MİSİN?", "#f4ecd6", "#2f4a8a", 0.15, -2.1);
  A m = s.who("max", {0.52, 0, 0}), k = s.who("leo", {-0.44, 0, 0}), i = s.who("ivy", {-1.3, 0, -0.1}), c = s.who("gus", {1.35, 0, -0.35});
  m->key({.t = 0, .dur = 0, .face = "drive", .pose = "stand", .yaw = -0.9, .talk = "angry"}); k->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "stand", .yaw = 0.9}); i->key({.t = 0, .dur = 0, .face = "content", .pose = "stand", .yaw = 0.9}); c->key({.t = 0, .dur = 0, .face = "stern", .pose = "hipsHands", .yaw = -0.4}); return s;
}
std::shared_ptr<World> sag1() { Stage s = sagSet(); s.people[0]->key({.t = 0.08, .dur = 0.12, .ease = "back", .lean = -5, .pop = 0.7}); return s.go(med(0.06, 4.2)); }
std::shared_ptr<World> sag2() { Stage s = sagSet(); s.people[0]->key({.t = 0.02, .dur = 0.12, .ease = "back", .pose = "hipsHands", .lean = -5, .pop = 0.5}).key({.t = 0.66, .dur = 0.06, .talk = "off"}).key({.t = 1.15, .dur = 0.1, .ease = "back", .face = "shock", .pose = "stand", .yaw = 0.2, .lean = 0., .pop = 1}); s.people[1]->key({.t = 0.72, .dur = 0.12, .ease = "back", .yaw = 0.1, .pose = "shrug", .tilt = -5}); s.people[3]->key({.t = 0.8, .dur = 0.1, .face = "mean"}); return s.go(near(0.05, 3.0)); }
}  // namespace

RK_SCENE(onlar) {
  auto C = [](std::string ad, double sure, std::shared_ptr<World> (*f)()) { return Shot{ad, sure, [=] { kutuphane::basla(ad); return f(); }}; };
  Film f = joinShots({C("kova1", 1.25, kova1), C("kova2", 1.75, kova2), C("danisma1", 1.05, danisma1), C("danisma2", 1.95, danisma2), C("sayim1", 1.3, sayim1), C("sayim2", 1.7, sayim2), C("takvim1", 1.4, takvim1), C("takvim2", 1.6, takvim2), C("yatak1", 1.6, yatak1), C("yatak2", 1.4, yatak2),
                      C("mintika1", 1.2, mintika1), C("mintika2", 1.8, mintika2), C("bot1", 1.45, bot1), C("bot2", 1.55, bot2), C("tabak1", 1.2, tabak1), C("tabak2", 1.8, tabak2), C("kos1", 1.2, kos1), C("kos2", 1.8, kos2), C("sag1", 1.15, sag1), C("sag2", 1.85, sag2)});
#include "onlar_altyazi.h"
  return f;
}
