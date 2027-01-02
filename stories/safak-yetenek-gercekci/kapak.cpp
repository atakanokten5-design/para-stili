// Yetenek'in kapağı: öne çıkan Murat sırıtıyor, arkasında çavuş listeyle kötü kötü gülüyor. Yazıyı kapak.py ekler.
#include "../../kutuphane/ortak.h"
namespace {
std::shared_ptr<World> kapak() { Stage s; s.w = yard("cityDay", "day"); s.w->tick([](double, World&) { FACE = 0; SLIP = 0; }); FACE = 0;
  auto m = s.who("max", {-0.30, 0, 0.95}, 0.1), c = s.who("gus", {0.44, 0, 0.35}, -0.2);
  m->key({.t = 0, .dur = 0, .face = "grin", .pose = "stand", .yaw = 0.05, .tilt = -6});
  c->key({.t = 0, .dur = 0, .face = "mean", .pose = "relaxed", .yaw = -0.3, .tilt = 5});
  auto p = esya("pano"); p->rot = euler(0, 0.1, -0.1); hold(*s.w, c, p, false, [](double) { return vec3{0.38, 1.0, 0.1}; }, {-0.08, -0.16, 0.03}, 0, 1);
  return s.go({{.t = 0, .p = {0.04, 1.5, 3.05}, .look = vec3{0.04, 1.62, 0.5}, .fov = 60}}); }
}
RK_SCENE(kapak) { return joinShots({Shot{"kapak", 1, [] { kutuphane::basla("kapak"); return kapak(); }}}); }
