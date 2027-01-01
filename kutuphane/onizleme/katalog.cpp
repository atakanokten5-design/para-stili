// Katalog: kütüphanedeki her eşyayı motorun içinde tek tek gösterir.
#include "../kutuphane.h"
#include <filesystem>
#include <set>
using namespace rk;
static std::shared_ptr<World> goster(const std::string& ad) {
  auto w = std::make_shared<World>("cityDay"); w->sun({-0.5, 0.8, 0.6}); w->add(box({60, 0.2, 60}, {0, -0.1, 0}, surf("#d8c8b0"))); w->nearShadow = {{0, 1, 0}, 7};
  vec3 lo{1e9, 1e9, 1e9}, hi{-1e9, -1e9, -1e9}; for (auto& p : kutuphane::oku(ad)) for (auto& v : p.g->v) { lo = {std::min(lo.x, (double)v.p[0]), std::min(lo.y, (double)v.p[1]), std::min(lo.z, (double)v.p[2])}; hi = {std::max(hi.x, (double)v.p[0]), std::max(hi.y, (double)v.p[1]), std::max(hi.z, (double)v.p[2])}; }
  const double d = std::max({hi.x - lo.x, (hi.y - lo.y) * 0.6, hi.z - lo.z}), k = 1.6 / d; N e = esya(ad, {0, -lo.y * k, 0}, k); w->add(e); const double cy = (hi.y - lo.y) * k / 2;
  w->camera = cameraPath({{.t = 0, .p = {1.1, cy + 1.1, 3.3}, .look = vec3{(lo.x + hi.x) / 2 * k, cy, 0}, .fov = 50}}); return w;
}
RK_SCENE(katalog) {
  std::vector<Shot> S; std::set<std::string> A; for (auto& f : std::filesystem::directory_iterator(std::string(__FILE__).substr(0, std::string(__FILE__).find_last_of('/')) + "/../model")) A.insert(f.path().stem().string()); for (const std::string& n : A) S.push_back({n, 0.1, [=] { return goster(n); }});
  return joinShots(S);
}
