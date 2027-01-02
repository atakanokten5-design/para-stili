// Blender eşya kütüphanesi. Kullanım:  w.add(esya("kova"))   w.add(esya("cam", {x, 0, z}, 1.1))
// esya(ad, yer, ölçek, dönüş): hareketli ya da elde tutulan eşya için sabit = false (varsayılan), durağan için sabit = true.
#pragma once
#include "kit.h"
#include <fstream>
#include <sstream>
#include <cstdlib>
#include <filesystem>
namespace kutuphane {
using namespace rk;
struct Parca { Geo g; std::string col; double rough, metal, env, emit; bool two; };
inline const std::vector<Parca>& oku(const std::string& ad) {
  static std::map<std::string, std::vector<Parca>> hazir; if (auto it = hazir.find(ad); it != hazir.end()) return it->second;
  const std::string yol = std::string(__FILE__).substr(0, std::string(__FILE__).find_last_of('/')) + "/model/" + ad + ".esya"; std::ifstream f(yol, std::ios::binary); std::string satir;
  if (!f || !std::getline(f, satir) || satir.rfind("ESYA1 ", 0)) throw std::runtime_error("kutuphanede yok: " + yol);
  std::vector<Parca> P; const int n = std::stoi(satir.substr(6));
  for (int p = 0; p < n; p++) {
    std::getline(f, satir); std::istringstream s(satir); Parca q; int two; size_t nv, ni; s >> q.col >> q.rough >> q.metal >> q.env >> q.emit >> two >> nv >> ni; q.two = two; q.g = geometry(); std::vector<float> v(nv * 6); f.read((char*)v.data(), v.size() * 4); q.g->i.resize(ni); f.read((char*)q.g->i.data(), ni * 4);
    if (!f) throw std::runtime_error("bozuk esya dosyasi: " + yol);
    for (size_t k = 0; k < nv; k++) { const float* a = &v[k * 6]; q.g->vert({a[0], a[1], a[2]}, {a[3], a[4], a[5]}); } P.push_back(q);
  }
  return hazir[ad] = P;
}
/** boya: {"#eski", "#yeni"} ile renk değiştirir (ör. başka renk battaniye); "#yeni!" o parçayı ışıklı yapar (gece pencereleri). */
inline N esya(const std::string& ad, vec3 yer = {}, double olcek = 1, quat donus = {}, bool sabit = false, const std::map<std::string, std::string>& boya = {}) {
  N g = group(); g->name = "esya|" + ad; for (auto& [a, b] : boya) g->name += "|" + a + "=" + b; for (auto& p : oku(ad)) { auto it = boya.find(p.col); std::string c = it == boya.end() ? p.col : it->second; double isik = p.emit; if (c.back() == '!') { c.pop_back(); isik = 0.8; }
    g->add(mesh(p.g, surf(c, {.rough = p.rough, .metal = p.metal, .emit = isik, .side = p.two ? Side::Double : Side::Front, .local = !sabit, .env = p.env}))); }
  g->pos = yer; g->scl = {olcek, olcek, olcek}; g->rot = donus; return g;
}
// ------------------------------------------------------------------ GERÇEKÇİ KİP (ortam değişkeni GERCEK=1)
// 1. geçiş: sahnedeki eşyaların yeri <PLAKA>/<çekim>.json dosyasına yazılır. 2. geçiş: sahne.py'nin Blender Cycles ile çizdiği arka plan ve eldeki eşyalar yüklenir.
inline const bool GERCEK = std::getenv("GERCEK") != nullptr; inline const std::string PLAKA = std::getenv("PLAKA") ? std::getenv("PLAKA") : "plaka"; inline std::string CEKIM;
struct Elde { N dugum; vec3 yer; quat donus; std::string json; double olcek = 1; }; inline std::vector<std::string> DURAN; inline std::vector<Elde> ELDE; inline int HAM = 0; inline bool TUTULAN = false;     // elde tutulan eşya: denetim altının dolu olmasını beklemez
 inline std::vector<double> YOL;     // giden araba: her karede alınan yol (m); doluysa arkasında akan sokak çizilir (sokak.py)
 inline int DENIZ_KARE = 0;   // denizin döngüsü 48 kare; DENIZ_KARE çekimin başladığı kare
/** Çizim sırası. Arabanın ön parçaları karakterlerden sonra çizilir; yoksa yarı saydam kenarlarında arkadaki parlak zemin beyaz çizgi olarak kalır. */
inline int kat(const std::string& j, int i) { auto v = [&](const char* a) { return j.find(std::string("\"esya\":\"") + a + "\"") != std::string::npos; }; return v("taksi_tekeri") ? 140 + i : v("taksi_yan") || v("taksi_on") ? 130 + i : v("direksiyon") ? 120 + i : v("taksi_ic") ? 50 + i : -20 + i; }
inline void basla(const std::string& cekim) { CEKIM = cekim; DURAN.clear(); ELDE.clear(); HAM = 0; YOL.clear(); DENIZ_KARE = 0; if (GERCEK) std::filesystem::create_directories(PLAKA); }
inline std::string jm(const mat4& m) { std::ostringstream o; o.precision(9); o << "["; for (int i = 0; i < 16; i++) o << (i ? "," : "") << m.m[i]; o << "]"; return o.str(); }
inline std::string jv(vec3 v) { std::ostringstream o; o.precision(9); o << "[" << v.x << "," << v.y << "," << v.z << "]"; return o.str(); }
inline void topla(const N& n, const mat4& ust, std::vector<std::string>& L) {
  const mat4 M = ust * n->matrix(); if (n->name.rfind("esya|", 0) == 0) { std::istringstream s(n->name.substr(5)); std::string ad, b, boya; std::getline(s, ad, '|'); while (std::getline(s, b, '|')) { auto k = b.find('='); boya += (boya.empty() ? "\"" : ",\"") + b.substr(0, k) + "\":\"" + b.substr(k + 1) + "\""; } L.push_back("{\"esya\":\"" + ad + "\",\"boya\":{" + boya + "},\"M\":" + jm(M) + "}"); for (size_t i = oku(ad).size(); i < n->kids.size(); i++) topla(n->kids[i], M, L); return; }
  if (n->geo && !n->geo->v.empty()) { std::ostringstream o; o.precision(7); o << "{\"ham\":1,\"M\":" << jm(M) << ",\"v\":["; bool ilk = true; for (auto& v : n->geo->v) { o << (ilk ? "" : ",") << v.p[0] << "," << v.p[1] << "," << v.p[2] << "," << v.uv[0] << "," << v.uv[1]; ilk = false; } o << "],\"i\":["; ilk = true; for (auto i : n->geo->i) { o << (ilk ? "" : ",") << i; ilk = false; } o << "]";
    if (n->mat->s.map) { const std::string f = CEKIM + "_yazi" + std::to_string(HAM++) + ".png"; auto& c = n->mat->s.map->c; savePNG(PLAKA + "/" + f, c.w, c.h, c.px.data(), true); o << ",\"resim\":\"" << f << "\""; } auto& c = n->mat->col; o << ",\"renk\":[" << c.r << "," << c.g << "," << c.b << "]}"; L.push_back(o.str()); }
  for (auto& k : n->kids) topla(k, M, L);
}
/** Durağan takımı sahneye koyar: normal kipte bake, gerçekçi kipte listeye yazar. */
inline N kur(const N& g) { if (!GERCEK) return bake(g); topla(g, mat4(), DURAN); return group(); }
/** Hareketli ya da elde tutulan eşya: gerçekçi kipte yerini Blender'ın çizdiği resim alır, hareketi aynen izler. */
inline void elde(World& w, const N& n) { if (!GERCEK) { w.add(n); return; } std::vector<std::string> L; topla(n, mat4(), L); std::string j = "["; for (size_t i = 0; i < L.size(); i++) j += (i ? "," : "") + L[i]; if (TUTULAN) { for (size_t q = 0; (q = j.find("{\"", q)) != std::string::npos; q += 10) j.replace(q, 2, "{\"tut\":1,\""); } ELDE.push_back({n, n->pos, n->rot, j + "]", n->scl.x}); }
inline std::vector<char> ikili(const std::string& f) { std::ifstream s(f, std::ios::binary); return {std::istreambuf_iterator<char>(s), {}}; }
inline N kart(const std::string& kok, int sira) {   // kok.bin: int32 doku eni, boyu, ızgara eni, boyu; float xyz...; RGBA (önceden çarpılmış)
  auto B = ikili(kok + ".bin"); if (B.size() < 16) throw std::runtime_error("plaka yok: " + kok); const int* h = (const int*)B.data(); const int w = h[0], H = h[1], gx = h[2], gy = h[3]; const float* p = (const float*)(B.data() + 16); auto t = std::make_shared<Texture>(w, H); std::memcpy(t->c.px.data(), B.data() + 16 + size_t(gx) * gy * 12, size_t(w) * H * 4);
  Geo g = geometry(); for (int y = 0; y < gy; y++) for (int x = 0; x < gx; x++, p += 3) { vec2 uv; uv.x = x / (gx - 1.0); uv.y = 1 - y / (gy - 1.0); g->vert({p[0], p[1], p[2]}, {0, 0, 1}, uv); }
  for (int y = 0; y + 1 < gy; y++) for (int x = 0; x + 1 < gx; x++) { const int a = y * gx + x; g->tri(a, a + gx, a + 1); g->tri(a + 1, a + gx, a + gx + 1); }
  auto m = uniqueMat("#ffffff", {.pattern = Pat::None, .side = Side::Double, .map = t, .blend = Blend::Card}); m->special = 1; m->castCol = {1, 1, 1}; m->fogK = 0; N n = mesh(g, m); n->cast = false; n->receive = false; n->dynamic = true; n->order = sira; return n;
}
/** Çekimin sonunda çağrılır: listeyi yazar, plaka hazırsa yükler. */
inline void bitir(World& w, const Camera& c, const std::vector<std::pair<std::string, vec3>>& kisiler) {
  if (!GERCEK) return; std::ofstream o(PLAKA + "/" + CEKIM + ".json"); o.precision(9); auto q = c.rot; mat4 K = mat4::compose(c.pos, q, {1, 1, 1}); o << "{\"kamera\":" << jm(K) << ",\"fov\":" << c.fov << ",\"gunes\":" << jv(w.sunDir) << ",\"isik\":\"" << w.look.name << "\",\"lambalar\":["; for (size_t i = 0; i < w.lamps.size(); i++) { auto& l = w.lamps[i]; o << (i ? "," : "") << "{\"yer\":" << jv(l.at) << ",\"renk\":[" << l.col.r << "," << l.col.g << "," << l.col.b << "],\"k\":" << l.k << "}"; }
  o << "],\"kisiler\":["; for (size_t i = 0; i < kisiler.size(); i++) o << (i ? "," : "") << "{\"ad\":\"" << kisiler[i].first << "\",\"yer\":" << jv(kisiler[i].second) << "}"; o << "],\"duran\":["; for (size_t i = 0; i < DURAN.size(); i++) o << (i ? ",\n" : "") << DURAN[i]; o << "],\"elde\":["; for (size_t i = 0; i < ELDE.size(); i++) o << (i ? ",\n" : "") << ELDE[i].json; o << "]"; if (!YOL.empty()) { o << ",\"yol\":["; for (size_t i = 0; i < YOL.size(); i++) o << (i ? "," : "") << YOL[i]; o << "]"; } o << "}"; o.close();
  w.look.ink = 0; w.look.lift = 0; w.look.haze = 0; w.look.mist = 0; w.look.bloom = 0.1; if (!std::filesystem::exists(PLAKA + "/" + CEKIM + ".bin")) return;
  { std::vector<N> S; for (int i = 0; i < 400; i++) { char b[16]; std::snprintf(b, 16, "_s%03d", i); if (YOL.empty() || !std::filesystem::exists(PLAKA + "/" + CEKIM + b + ".bin")) break; N k = kart(PLAKA + "/" + CEKIM + b, -60); w.add(k); S.push_back(k); }     /* akan sokak */
    if (!S.empty()) w.tick([S](double t, World&) { const int j = std::min<int>(S.size() - 1, int(t * 30 + 0.01)); for (size_t i = 0; i < S.size(); i++) S[i]->visible = int(i) == j; }); }
  w.add(kart(PLAKA + "/" + CEKIM, -50)); const int dk = DENIZ_KARE; for (int i = 0; i < 16; i++) { const std::string f = PLAKA + "/" + CEKIM + "_d" + std::to_string(i); if (!std::filesystem::exists(f + ".bin")) break; N k = kart(f, -48); w.add(k); w.tick([=](double t, World&) { k->visible = (int(t * 30 + 0.01) + dk) / 3 % 16 == i; }); }
  for (size_t i = 0; i < ELDE.size(); i++) { N k = kart(PLAKA + "/" + CEKIM + "_e" + std::to_string(i), kat(ELDE[i].json, int(i))); const bool onde = ELDE[i].dugum->name == "onde";     /* dugum->name = "onde": masa kartının üstünde duran ayrı oynayan eşya */ if (onde) k->order = 140 + int(i); if (onde || ELDE[i].json.find("\"taksi_tekeri\"") != std::string::npos) k->mat->s.offset = onde ? -400000 : -20000;     /* teker yola gömülüp altı düz kesilmesin */ w.add(k); Elde e = ELDE[i]; w.tick([=](double, World&) { k->visible = e.dugum->visible; k->local = mat4::compose(e.dugum->pos, e.dugum->rot * conj(e.donus), vec3{1, 1, 1} * (e.dugum->scl.x / e.olcek)) * mat4::compose(e.yer * -1.0, {}, {1, 1, 1}); }); }
}
/** Rengi k kadar açar (k > 1) ya da koyultur (k < 1). */
inline std::string ton(const std::string& h, double k) { char b[8]; int v[3]; for (int i = 0; i < 3; i++) v[i] = std::clamp((int)std::lround(std::stoi(h.substr(1 + i * 2, 2), nullptr, 16) * k), 0, 255); std::snprintf(b, 8, "#%02x%02x%02x", v[0], v[1], v[2]); return b; }
/** Kışla avlusu: bina, taş zemin, çim, kenar taşları, ilan panoları, lamba, bank, çöp kovası. lit: gece pencereleri yanar. Yazılar çağırana kalır. */
inline void avlu(const N& s, bool lit = false) {
  if (!GERCEK) s->add(box({300, 0.4, 300}, {0, -0.32, 0}, surf("#5f9a2e", {.pattern = Pat::Grass}))); if (!GERCEK) s->add(box({60, 0.2, 14.4}, {0, -0.16, 0}, surf("#7d6a5a"))); s->add(esya("zemin_tas", {}, 1, {}, true)); s->add(esya("cimen", {0, 0, -7.75}, 1, {}, true));
  s->add(esya("kisla", {0, 0, -8.2}, 1, {}, true, lit ? std::map<std::string, std::string>{{"#3f74b0", "#ffc45a!"}} : std::map<std::string, std::string>{}));
  for (int i = 0; i < 40; i++) { const double x = -11.7 + i * 0.6; if (std::abs(x - 1.04) < 1.4) continue; s->add(esya("kenar_tasi", {x, 0, -7.25}, 1.15, euler(0, (i * 7 % 5 - 2) * 0.03, 0), true, i % 2 ? std::map<std::string, std::string>{} : std::map<std::string, std::string>{{"#f3eee2", "#c8402f"}})); }
  s->add(esya("ilan_panosu", {-3.85, 0, -5.36}, 1, {}, true)); s->add(esya("ilan_panosu", {4.5, 0, -5.16}, 0.88, {}, true));
  s->add(esya("bank", {-1.5, 0, -6.6}, 1.05, {}, true)); s->add(esya("cop_kovasi", {2.95, 0, -6.55}, 1, {}, true)); for (double x : {-5.6, 3.55}) s->add(esya("sokak_lambasi", {x, 0, -6.2}, 1, {}, true));
}
}  // namespace kutuphane
using kutuphane::esya;
