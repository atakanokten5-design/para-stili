// Dönem filmlerinin ortak araçları: kadro (kişi başına kıyafet, kalabalık), sahne denetimi, el ve eşya, tabela, kamera, başlıklar, erkek ve kadın kıyafetleri.
// Kullanım: #include "../../kutuphane/cizgi.h"; filmin başında KADRO["ad"] = {"max", giyim} doldurulur (doldur()), sahnede s.kim("ad", yer).
#pragma once
#include "kit.h"
#include "kit/people_int.h"
#include "kutuphane.h"
using namespace rk;
namespace {
using A = std::shared_ptr<Actor>; using P = std::shared_ptr<World>; using people::Cast; using people::piece; using people::penStroke;
using Boya = std::map<std::string, std::string>; using Bas = std::function<void(Canvas&, double, double)>;
double on(double yaw) { return clamp(yaw, -1.1, 1.1) * 46; }
const Rgba MUREKKEP(people::INK);
std::map<std::string, std::pair<std::string, Cast>> KADRO;
// ------------------------------------------------------------------ 1500ler
/** Uzun elbise: bağcıklı korse, keten yaka, önlük. */
void elbise(Canvas& c, const people::Body& b, double yaw, const char* col, const char* koyu, const char* acik, const char* onluk) {
  const Rgba k(koyu), a(acik); const double h = b.h, x = on(yaw), bel = h * 0.42; people::weave(c, b, k, a, 4, 0.8);
  c.fillStyle(Rgba(koyu)); c.globalAlpha(0.45); c.fillRect(-150, 0, 300, bel); c.globalAlpha(1);
  for (int i = -4; i <= 4; i++) penStroke(c, {{x * 0.7 + i * 11, bel + 4}, {x * 0.5 + i * 15, h * 0.7}, {x * 0.4 + i * 21, h * 1.02}}, rgba(k, 0.75), 3.4, 0.2);
  if (onluk) { piece(c, [&] { curve(c, {{x * 0.8 - 27, bel, 1}, {x * 0.8 + 27, bel, 1}, {x * 0.7 + 42, h * 0.9, 1}, {x * 0.7, h * 0.925}, {x * 0.7 - 42, h * 0.9, 1}}); }, Rgba(onluk), MUREKKEP, 1.2, 2.6); for (int i : {-1, 0, 1}) penStroke(c, {{x * 0.8 + i * 12, bel + 10}, {x * 0.75 + i * 17, h * 0.68}, {x * 0.7 + i * 21, h * 0.86}}, Rgba("#b9a98a"), 2.2, 0.2); }
  piece(c, [&] { curve(c, {{x - 30, -20, 1}, {x + 30, -20, 1}, {x + 24, 20}, {x, 30}, {x - 24, 20}}); }, Rgba("#f7efdf"), MUREKKEP, 1.2, 2.2); penStroke(c, {{x - 18, 8}, {x, 17}, {x + 18, 8}}, Rgba("#cdbf9f"), 2.2);
  for (int s : {-1, 1}) penStroke(c, {{x + s * 15, 27}, {x * 0.95 + s * 10, bel - 4}}, k, 3.2, 0.2); for (int i = 0; i < 4; i++) { const double y = 36 + i * (bel - 46) / 3.6; line(c, {{x - 13, y}, {x + 11, y + 9}}, Rgba("#f2e2b8"), 2.4); line(c, {{x + 13, y}, {x - 11, y + 9}}, Rgba("#f2e2b8"), 2.4); }
  penStroke(c, {{-90, bel}, {x, bel + 5}, {90, bel}}, MUREKKEP, 3.6, 0.8);
}
/** Kemerli tunik ve çorap pantolon; ikinci renk verilirse iki yarısı ayrı renk (çalgıcı). */
void tunik(Canvas& c, const people::Body& b, double yaw, const char* koyu, const char* acik, const char* ikinci, const char* pant, const char* onluk) {
  const Rgba k(koyu); const double h = b.h, x = on(yaw); if (ikinci) { c.fillStyle(Rgba(ikinci)); c.fillRect(x * 0.9, -30, 300, 400); } people::weave(c, b, k, Rgba(acik), 6, 0.8);
  c.fillStyle(Rgba(pant)); c.fillRect(-150, h * 0.9, 300, 200); penStroke(c, {{-90, h * 0.9}, {0, h * 0.91}, {90, h * 0.9}}, MUREKKEP, 4, 0.7);
  for (int i = -3; i <= 3; i++) penStroke(c, {{x * 0.7 + i * 14, h * 0.68}, {x * 0.6 + i * 17, h * 0.88}}, rgba(k, 0.8), 3, 0.2); for (int s : {-1, 1}) penStroke(c, {{x + s * 34, 6}, {x * 0.9 + s * 30, h * 0.34}, {x * 0.8 + s * 32, h * 0.58}}, rgba(k, 0.7), 2.6, 0.2);
  if (onluk) { piece(c, [&] { curve(c, {{x - 26, h * 0.2, 1}, {x + 26, h * 0.2, 1}, {x + 38, h * 0.5}, {x + 46, h * 0.97, 1}, {x - 46, h * 0.97, 1}, {x - 38, h * 0.5}}); }, Rgba(onluk), MUREKKEP, 1.2, 2.8); for (int s : {-1, 1}) penStroke(c, {{x + s * 25, h * 0.2}, {x + s * 20, -6}}, Rgba(onluk), 6, 0.9); }
  piece(c, [&] { c.beginPath(); c.roundRect(-120, h * 0.6, 240, h * 0.072, 2); }, Rgba("#5a3a24"), MUREKKEP, 1.4, 2); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 - 10, h * 0.585, 20, h * 0.1, 3); }, Rgba("#d9b44a"), MUREKKEP, 1, 2);
  piece(c, [&] { poly(c, {{x - 16, -16}, {x + 16, -16}, {x + 1, h * 0.25}, {x - 1, h * 0.25}}); }, Rgba("#f4ead2"), MUREKKEP, 1, 1.6); for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 12, 1}, {x + s * 30, -18, 1}, {x + s * 37, 10, 1}, {x + s * 15, 28, 1}}); }, Rgba("#f4ead2"), MUREKKEP, 1.1, 2.2);
}
// ------------------------------------------------------------------ başlıklar
void bone(Canvas& c, double yaw, double pitch, const char* col = "#f7f1e2") {
  const double x = std::sin(clamp(yaw, -0.9, 0.9)) * 34, y = clamp(pitch, -0.25, 0.3) * 40; piece(c, [&] { curve(c, {{-100, 52, 1}, {-119, 8}, {-114, -48}, {-76, -100}, {0, -119}, {76, -100}, {114, -48}, {119, 8}, {100, 52, 1}, {x + 78, 34}, {x + 79, -14 + y}, {x + 52, -50 + y}, {x, -62 + y}, {x - 52, -50 + y}, {x - 79, -14 + y}, {x - 78, 34}}); }, Rgba(col), MUREKKEP, 4.2, 6.5);
  penStroke(c, {{x - 88, 20}, {x - 88, -16 + y}, {x - 58, -62 + y}, {x, -76 + y}, {x + 58, -62 + y}, {x + 88, -16 + y}, {x + 88, 20}}, Rgba("#c3b596"), 2.8, 0.3); for (int s : {-1, 1}) penStroke(c, {{x * 0.5 + s * 30, -112}, {x * 0.7 + s * 34, -84}}, Rgba("#c3b596"), 2.6, 0.2);
}
void bere(Canvas& c, double yaw, double pitch, const char* col, const char* koyu, const char* tuy, double en = 1) {
  const double y = -50 + clamp(pitch, -0.22, 0.3) * 62, x = std::sin(yaw) * 52; if (tuy) { piece(c, [&] { curve(c, {{x * 0.4 + 52, y - 40, 1}, {70, y - 84}, {98, y - 100}, {122, y - 92, 1}, {112, y - 74}, {94, y - 52}, {x * 0.4 + 66, y - 22, 1}}); }, Rgba(tuy), MUREKKEP, 2.6, 3.6); penStroke(c, {{x * 0.4 + 60, y - 34}, {84, y - 66}, {114, y - 88}}, MUREKKEP, 2, 0.2); }
  piece(c, [&] { curve(c, {{-102, y + 4, 1}, {-122 * en, y - 18}, {-120 * en, y - 50}, {-60, y - 72}, {x * 0.3 + 10, y - 76}, {94 * en, y - 64}, {123 * en, y - 30}, {102, y + 4, 1}, {x * 0.6, y + 14}}); }, Rgba(col), MUREKKEP, 4.4, 7); for (double k : {-0.7, -0.2, 0.35, 0.8}) penStroke(c, {{x * 0.4 + k * 40, y - 68}, {x * 0.5 + k * 92, y - 40}, {x * 0.6 + k * 104, y - 10}}, Rgba(koyu), 3.4, 0.4);
  piece(c, [&] { curve(c, {{-104, y + 6, 1}, {-103, y - 14, 1}, {x * 0.5, y - 4}, {103, y - 14, 1}, {104, y + 6, 1}, {x * 0.6, y + 17}}); }, Rgba(koyu), MUREKKEP, 3, 5);
}
void hasir(Canvas& c, double yaw, double pitch) {
  const double y = -52 + clamp(pitch, -0.22, 0.3) * 60, x = std::sin(yaw) * 46; piece(c, [&] { curve(c, {{-78, y - 4, 1}, {-70, y - 56}, {-30, y - 76}, {x * 0.3 + 8, y - 78}, {60, y - 64}, {78, y - 4, 1}}); }, Rgba("#e2c074"), MUREKKEP, 4, 6); for (int i = 0; i < 4; i++) penStroke(c, {{-70 + i * 3., y - 18 - i * 14}, {x * 0.4, y - 12 - i * 15}, {70 - i * 3., y - 18 - i * 14}}, Rgba("#b08c42"), 2.4, 0.3);
  piece(c, [&] { curve(c, {{-124, y + 6, 1}, {-76, y - 14}, {x * 0.5, y - 8}, {76, y - 14}, {124, y + 6, 1}, {78, y + 20}, {x * 0.7, y + 26}, {-78, y + 20}}); }, Rgba("#ecce86"), MUREKKEP, 4, 6.5); penStroke(c, {{-74, y - 14}, {x * 0.5, y - 9}, {74, y - 14}}, Rgba("#8a3f2f"), 9, 0.8); for (int i = -3; i <= 3; i++) line(c, {{x * 0.6 + i * 27, y - 3}, {x * 0.7 + i * 32, y + 14}}, Rgba("#b08c42"), 2.2, false);
}
void biyik(Canvas& c, double yaw, double pitch, const char* col) { const double x = std::sin(yaw) * 62, y = pitch * 40 + 43; piece(c, [&] { curve(c, {{x, y - 7, 1}, {x - 18, y - 12}, {x - 36, y - 2}, {x - 48, y - 9, 1}, {x - 38, y + 9}, {x - 18, y + 9}, {x, y + 2, 1}, {x + 18, y + 9}, {x + 38, y + 9}, {x + 48, y - 9, 1}, {x + 36, y - 2}, {x + 18, y - 12}}); }, Rgba(col), MUREKKEP, 2.2, 3); }
[[maybe_unused]] void kisalt(Cast& a) { a.hair.locks.clear(); a.hair.strands.clear(); a.hair.top = 2; a.hair.volume = 7; a.hair.closeStrands.clear(); a.hair.closeShine.clear(); }
// ------------------------------------------------------------------ 1860 - 1960 kıyafetleri
/** Takım elbise: ceket, yelek, gömlek ve kravat. kravat null ise papyon yok, yaka açık. cizgi: ince çizgili kumaş. */
void takim(Canvas& c, const people::Body& b, double yaw, const char* koyu, const char* acik, const char* yelek, const char* kravat, const char* pant, bool cizgi = false) {
  const Rgba k(koyu); const double h = b.h, x = on(yaw); people::weave(c, b, k, Rgba(acik), 8, 0.7); if (cizgi) for (int i = -9; i <= 9; i++) line(c, {{x * 0.6 + i * 10., -20}, {x * 0.5 + i * 10.6, h * 0.94}}, rgba(Rgba(acik), 0.55), 1.3, false);
  c.fillStyle(Rgba(pant)); c.fillRect(-150, h * 0.93, 300, 200); penStroke(c, {{-90, h * 0.93}, {0, h * 0.94}, {90, h * 0.93}}, MUREKKEP, 4, 0.7);
  piece(c, [&] { poly(c, {{x - 27, -20}, {x + 27, -20}, {x + 15, h * 0.62}, {x, h * 0.67}, {x - 15, h * 0.62}}); }, Rgba(yelek), MUREKKEP, 1.1, 1.6); for (int i = 0; i < 4; i++) people::button(c, x, h * (0.34 + i * 0.085), 3.3, Rgba("#d9c07a"));
  piece(c, [&] { poly(c, {{x - 20, -20}, {x + 20, -20}, {x, h * 0.31}}); }, Rgba("#f6f1e4"), MUREKKEP, 1, 1.4); if (kravat) { piece(c, [&] { curve(c, {{x - 6, 16, 1}, {x + 6, 16, 1}, {x + 9, h * 0.25}, {x, h * 0.32, 1}, {x - 9, h * 0.25}}); }, Rgba(kravat), MUREKKEP, 1.1, 1.8); piece(c, [&] { poly(c, {{x - 8, 7}, {x + 8, 7}, {x + 5, 19}, {x - 5, 19}}); }, Rgba(kravat), MUREKKEP, 1, 1.6); }
  for (int s : {-1, 1}) { piece(c, [&] { poly(c, {{x, 6}, {x + s * 20, -16}, {x + s * 22, 10}, {x + s * 9, 17}}); }, Rgba("#fbf7ec"), MUREKKEP, 1, 1.7); piece(c, [&] { curve(c, {{x + s * 20, -20, 1}, {x + s * 38, -14, 1}, {x + s * 40, h * 0.2}, {x + s * 46, h * 0.25, 1}, {x + s * 38, h * 0.31}, {x + s * 15, h * 0.63, 1}, {x + s * 24, h * 0.25}}); }, Rgba(acik), MUREKKEP, 1.2, 2.4); }
  penStroke(c, {{x, h * 0.66}, {x * 0.95 + 2, h * 0.8}, {x * 0.9 + 3, h * 0.93}}, MUREKKEP, 3, 0.6); for (int i = 0; i < 2; i++) people::button(c, x * 0.95 + 8, h * (0.7 + i * 0.1), 4, Rgba("#2c2420")); for (int s : {-1, 1}) piece(c, [&] { c.beginPath(); c.roundRect(x * 0.8 + s * 40 - 13, h * 0.7, 26, 8, 2); }, Rgba(acik), k, 0.8, 1.6);
}
/** Askılı iş tulumu, altında gömlek. */
void tulum(Canvas& c, const people::Body& b, double yaw, const char* renk, const char* koyu, const char* gomlek, const char* leke = nullptr) {
  const Rgba k(koyu); const double h = b.h, x = on(yaw); people::weave(c, b, Rgba(gomlek), Rgba("#ffffff"), 5, 0.4); c.fillStyle(Rgba(renk)); c.fillRect(-150, h * 0.56, 300, 300); penStroke(c, {{-90, h * 0.56}, {x, h * 0.58}, {90, h * 0.56}}, MUREKKEP, 3, 0.7);
  piece(c, [&] { curve(c, {{x - 32, h * 0.25, 1}, {x + 32, h * 0.25, 1}, {x + 38, h * 0.6, 1}, {x - 38, h * 0.6, 1}}); }, Rgba(renk), MUREKKEP, 1.2, 2.2); for (int s : {-1, 1}) { penStroke(c, {{x + s * 27, h * 0.28}, {x + s * 31, 0}, {x + s * 34, -20}}, MUREKKEP, 11, 0.95); penStroke(c, {{x + s * 27, h * 0.28}, {x + s * 31, 0}, {x + s * 34, -20}}, Rgba(renk), 7.5, 0.95); people::button(c, x + s * 26, h * 0.3, 4.5, Rgba("#d9b44a")); }
  piece(c, [&] { c.beginPath(); c.roundRect(x * 0.95 - 17, h * 0.36, 34, 26, 3); }, Rgba(renk), k, 1, 2); line(c, {{x * 0.9, h * 0.62}, {x * 0.85, h * 1.02}}, k, 2.6, false); for (int s : {-1, 1}) penStroke(c, {{x * 0.8 + s * 50, h * 0.66}, {x * 0.8 + s * 40, h * 0.78}}, k, 3, 0.3);
  for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 12, 1}, {x + s * 28, -18, 1}, {x + s * 34, 8, 1}, {x + s * 14, 26, 1}}); }, Rgba(gomlek), MUREKKEP, 1.1, 2.2); if (leke) { rng r(7); for (int i = 0; i < 12; i++) ell(c, -60 + 120 * r(), h * (0.35 + 0.6 * r()), 3 + 6 * r(), 3 + 5 * r(), r() * 3, fillInk(Rgba(leke))); }
}
/** Kadın paltosu, kürk ya da düz yaka, altında etek. */
void palto(Canvas& c, const people::Body& b, double yaw, const char* koyu, const char* acik, const char* yaka, const char* etek) {
  const Rgba k(koyu); const double h = b.h, x = on(yaw); people::weave(c, b, k, Rgba(acik), 5, 0.9); c.fillStyle(Rgba(etek)); c.fillRect(-150, h * 0.84, 300, 300); penStroke(c, {{-110, h * 0.84}, {0, h * 0.85}, {110, h * 0.84}}, MUREKKEP, 3.6, 0.8); for (int i = -5; i <= 5; i++) line(c, {{x * 0.4 + i * 15., h * 0.87}, {x * 0.4 + i * 16.5, h * 1.02}}, rgba(MUREKKEP, 0.35), 2.2, false);
  penStroke(c, {{x + 5, 24}, {x + 7, h * 0.45}, {x + 8, h * 0.84}}, k, 3.4, 0.7); piece(c, [&] { c.beginPath(); c.roundRect(-120, h * 0.43, 240, h * 0.045, 2); }, Rgba(koyu), MUREKKEP, 1, 1.6); for (int i = 0; i < 4; i++) people::button(c, x + 15, h * (0.22 + i * 0.16), 5, Rgba("#efe2c0"));
  for (int s : {-1, 1}) { penStroke(c, {{x * 0.8 + s * 30, h * 0.5}, {x * 0.7 + s * 40, h * 0.82}}, rgba(k, 0.8), 2.8, 0.2); piece(c, [&] { curve(c, {{x - s * 4, 22, 1}, {x + s * 20, -20, 1}, {x + s * 46, -14}, {x + s * 44, 18}, {x + s * 20, 44}}); }, Rgba(yaka), MUREKKEP, 1.4, 2.8); }
}
/** Asker ceketi: tek ya da çift sıra düğme, dik yaka, kemer, apolet. */
void asker(Canvas& c, const people::Body& b, double yaw, const char* koyu, const char* acik, const char* yaka, const char* pant, bool cift, bool capraz) {
  const Rgba k(koyu); const double h = b.h, x = on(yaw); people::weave(c, b, k, Rgba(acik), 6, 0.7); c.fillStyle(Rgba(pant)); c.fillRect(-150, h * 0.9, 300, 200); penStroke(c, {{-90, h * 0.9}, {0, h * 0.91}, {90, h * 0.9}}, MUREKKEP, 4, 0.7); penStroke(c, {{x + (cift ? 20 : 4), 10}, {x + (cift ? 18 : 4), h * 0.9}}, k, 3, 0.7);
  if (capraz) for (int s : {-1, 1}) { penStroke(c, {{x + s * 46, -10}, {x, h * 0.34}, {x - s * 52, h * 0.66}}, MUREKKEP, 13, 0.95); penStroke(c, {{x + s * 46, -10}, {x, h * 0.34}, {x - s * 52, h * 0.66}}, Rgba("#f4efe2"), 9.5, 0.95); } if (capraz) ell(c, x, h * 0.34, 10, 11, 0, bothInk(Rgba("#e0b84a"), MUREKKEP, 2.6));
  for (int i = 0; i < 5; i++) for (int s : {0, 1}) if (cift || !s) { if (capraz && i == 2) continue; people::button(c, x + (cift ? (s ? -16 : 16) : 0), h * (0.17 + i * 0.1), 4.2, Rgba("#e6c35a")); }
  piece(c, [&] { c.beginPath(); c.roundRect(-120, h * 0.66, 240, h * 0.07, 2); }, Rgba("#2f2622"), MUREKKEP, 1.2, 2); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 - 11, h * 0.65, 22, h * 0.09, 3); }, Rgba("#e0b84a"), MUREKKEP, 1, 2);
  piece(c, [&] { curve(c, {{x - 30, -20, 1}, {x + 30, -20, 1}, {x + 27, 9, 1}, {x, 15}, {x - 27, 9, 1}}); }, Rgba(yaka), MUREKKEP, 1.3, 2.4); for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x * 0.5 + s * 36, -14, 1}, {x * 0.5 + s * 66, 2, 1}, {x * 0.5 + s * 64, 14, 1}, {x * 0.5 + s * 34, 0, 1}}); }, Rgba("#e0b84a"), MUREKKEP, 1.1, 2);
}
/** Kasket (siperli kumaş şapka) */
void kasket(Canvas& c, double yaw, double pitch, const char* col, const char* koyu) { bere(c, yaw, pitch, col, koyu, nullptr, 0.9); const double y = -46 + clamp(pitch, -0.22, 0.3) * 62, x = std::sin(yaw) * 52; piece(c, [&] { curve(c, {{x - 76, y + 1, 1}, {x, y - 7}, {x + 76, y + 1, 1}, {x + 62, y + 18}, {x, y + 27}, {x - 62, y + 18}}); }, Rgba(koyu), MUREKKEP, 3, 5); }
/** Fötr / melon / silindir: tepe yüksekliği ve siper genişliği ile. */
void fotr(Canvas& c, double yaw, double pitch, const char* col, const char* serit, double tepe = 62, double siper = 122, bool yuvarlak = false) {
  const double y = -54 + clamp(pitch, -0.22, 0.3) * 60, x = std::sin(yaw) * 44; piece(c, [&] { if (yuvarlak) curve(c, {{-82, y, 1}, {-80, y - tepe * 0.6}, {-44, y - tepe}, {x * 0.3, y - tepe * 1.08}, {44, y - tepe}, {80, y - tepe * 0.6}, {82, y, 1}}); else curve(c, {{-82, y, 1}, {-76, y - tepe * 0.9}, {-50, y - tepe * 1.04}, {x * 0.3, y - tepe * 0.86}, {50, y - tepe * 1.04}, {76, y - tepe * 0.9}, {82, y, 1}}); }, Rgba(col), MUREKKEP, 4, 6.5);
  penStroke(c, {{-79, y - 12}, {x * 0.5, y - 5}, {79, y - 12}}, Rgba(serit), 15, 0.95); penStroke(c, {{-60, y - tepe * 0.72}, {-36, y - tepe * 0.88}}, rgba(Rgba("#ffffff"), 0.28), 6, 0.2); piece(c, [&] { curve(c, {{-siper, y - 2, 1}, {-78, y - 9}, {x * 0.5, y - 1}, {78, y - 9}, {siper, y - 2, 1}, {82, y + 15}, {x * 0.7, y + 21}, {-82, y + 15}}); }, Rgba(col), MUREKKEP, 3.8, 6.2);
}
/** Askerî kep: silindir gövde, önde siper, kokart. */
void kep(Canvas& c, double yaw, double pitch, const char* col, const char* serit, const char* tepe) {
  const double y = -54 + clamp(pitch, -0.22, 0.1) * 60, x = std::sin(yaw) * 50; piece(c, [&] { curve(c, {{-94, y + 2, 1}, {-88, y - 44}, {-70, y - 62, 1}, {x * 0.3, y - 68}, {76, y - 58, 1}, {90, y - 40}, {94, y + 2, 1}, {x * 0.5, y + 12}}); }, Rgba(col), MUREKKEP, 4, 6.5); penStroke(c, {{-91, y - 8}, {x * 0.5, y + 2}, {91, y - 8}}, Rgba(serit), 13, 0.95); ell(c, x * 0.25 + 2, y - 60, 66, 8, 0, bothInk(Rgba(tepe), MUREKKEP, 2.4));
  piece(c, [&] { curve(c, {{x - 74, y + 3, 1}, {x, y - 5}, {x + 74, y + 3, 1}, {x + 60, y + 19}, {x, y + 27}, {x - 60, y + 19}}); }, Rgba("#1f1a1e"), MUREKKEP, 3, 4.6); ell(c, x * 1.05, y - 30, 13, 13, 0, bothInk(Rgba("#e6c35a"), MUREKKEP, 2.8));
}
/** İki köşe amiral şapkası: kokart, sırma kenar. */
void ikikose(Canvas& c, double yaw, double pitch, const char* col, const char* sirma) {
  const double y = -50 + clamp(pitch, -0.22, 0.3) * 60, x = std::sin(yaw) * 46; piece(c, [&] { curve(c, {{-132, y + 20, 1}, {-112, y - 16}, {-62, y - 58}, {x * 0.3, y - 76}, {62, y - 58}, {112, y - 16}, {132, y + 20, 1}, {80, y + 9}, {x * 0.6, y + 13}, {-80, y + 9}}); }, Rgba(col), MUREKKEP, 4, 6.5);
  penStroke(c, {{-118, y + 7}, {-62, y - 44}, {x * 0.3, y - 62}, {62, y - 44}, {118, y + 7}}, Rgba(sirma), 7, 0.9); penStroke(c, {{x * 0.9, y - 52}, {x * 0.9, y - 6}}, Rgba(sirma), 9, 0.9); ell(c, x * 0.9, y - 34, 15, 15, 0, bothInk(Rgba("#f4efe2"), MUREKKEP, 2.8)); ell(c, x * 0.9, y - 34, 7, 7, 0, bothInk(Rgba("#a8342a"), MUREKKEP, 1.6));
}
/** Sivri tepeli Prusya miğferi. */
void migfer(Canvas& c, double yaw, double pitch) {
  const double y = -50 + clamp(pitch, -0.22, 0.3) * 60, x = std::sin(yaw) * 48; piece(c, [&] { curve(c, {{x * 0.3 - 15, y - 70, 1}, {x * 0.3 - 5, y - 92}, {x * 0.3, y - 126, 1}, {x * 0.3 + 5, y - 92}, {x * 0.3 + 15, y - 70, 1}}); }, Rgba("#e6c35a"), MUREKKEP, 2.6, 4.4);
  piece(c, [&] { curve(c, {{-100, y + 4, 1}, {-98, y - 34}, {-60, y - 68}, {x * 0.3, y - 78}, {60, y - 68}, {98, y - 34}, {100, y + 4, 1}, {x * 0.5, y + 12}}); }, Rgba("#26222a"), MUREKKEP, 4, 6.5); penStroke(c, {{-74, y - 46}, {-44, y - 62}}, rgba(Rgba("#ffffff"), 0.3), 6, 0.2); penStroke(c, {{-97, y - 6}, {x * 0.5, y + 3}, {97, y - 6}}, Rgba("#e6c35a"), 8, 0.9);
  piece(c, [&] { curve(c, {{x - 26, y - 34, 1}, {x - 8, y - 30}, {x, y - 44, 1}, {x + 8, y - 30}, {x + 26, y - 34, 1}, {x + 16, y - 14}, {x, y - 6}, {x - 16, y - 14}}); }, Rgba("#e6c35a"), MUREKKEP, 2, 3); piece(c, [&] { curve(c, {{x - 72, y + 3, 1}, {x, y - 4}, {x + 72, y + 3, 1}, {x + 56, y + 17}, {x, y + 24}, {x - 56, y + 17}}); }, Rgba("#1a161c"), MUREKKEP, 3, 4.6);
}
/** Yanaklardan inen favori; biyik ile birlikte. */
void favori(Canvas& c, double yaw, double pitch, const char* col) { const double x = std::sin(yaw) * 40, y = pitch * 30; for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x * 0.5 + s * 92, y - 20, 1}, {x * 0.6 + s * 76, y + 6}, {x * 0.7 + s * 70, y + 34}, {x * 0.9 + s * 44, y + 54, 1}, {x * 0.8 + s * 58, y + 78}, {x * 0.6 + s * 84, y + 66}, {x * 0.5 + s * 100, y + 28}}); }, Rgba(col), MUREKKEP, 2.4, 3.6); biyik(c, yaw, pitch, col); }
/** Motor kişisinden türetilmiş erkek gövdesi. */
Cast erkekCast(const char* kim, const char* renk, double uzat = 22) { Cast c = people::castOf(kim); c.body.col = renk; c.body.h += uzat; c.legs -= uzat * 0.75; c.glasses.on = false; c.hair.locks.clear(); c.hair.strands.clear(); c.hair.top = 2; c.hair.volume = 7; c.hair.bumps = 0; c.hair.closeStrands.clear(); c.hair.closeShine.clear(); return c; }
/** Saçı alnı açık, yanlardan inen kadın gövdesi; h gövde boyu. */
Cast kadinCast(const char* renk, const char* sac, double h = 282, double legs = 158) { Cast c = people::castOf("ivy"); c.body = {.wt = 47, .wm = 58, .wb = 86, .h = h, .cr = 0.7, .ch = 0.08, .col = renk}; c.legs = legs; c.hair.col = sac; c.hair.dark = kutuphane::ton(sac, 0.62); c.hair.hi = kutuphane::ton(sac, 1.4); c.browTop = -1e9; c.hair.line = {{-175, 96}, {-120, 90}, {-84, 70}, {-72, 30}, {-66, -14}, {-50, -48}, {-22, -62}, {0, -66}, {22, -62}, {50, -48}, {66, -14}, {72, 30}, {84, 70}, {120, 90}, {175, 96}}; c.hair.strands.clear(); return c; }
void giydir(const std::string& ad) { const auto& k = KADRO.at(ad); const_cast<Cast&>(people::castOf(k.first)) = k.second; }
// ------------------------------------------------------------------ tabela
Tex yazi(const std::string& a, const std::string& b, const std::string& bg, const std::string& fg, int w = 512, int h = 300) {
  return tex(w, h, [=](Canvas& c) { c.fillStyle(Rgba(bg)); c.fillRect(0, 0, w, h); c.strokeStyle(Rgba(fg)); c.lineWidth(7); c.strokeRect(13, 13, w - 26, h - 26); c.fillStyle(Rgba(fg)); c.textAlign("center");
    auto fit = [&](const std::string& s, double px, double y) { size_t n = 0; for (unsigned char ch : s) n += (ch & 0xC0) != 0x80; c.font("Anton-Regular", std::min(px, w * 1.8 / std::max<size_t>(n, 1))); c.fillText(s, w / 2., y); };
    if (b.empty()) fit(a, h * 0.55, h * 0.70); else { fit(a, h * 0.33, h * 0.44); fit(b, h * 0.30, h * 0.83); } });
}
void as(const N& s, Tex t, double w, double h, vec3 p) { N f = esya("tabela", p, 1, {}, true); f->scl = {w / 1.1, h / 0.64, 1}; s->add(f); s->add(decal(t, w, h, p + vec3{0, 0, 0.014}, {})); }
// ------------------------------------------------------------------ sahne
struct Yer { std::string ne; vec3 at; double r; };
struct Sahne { P w; std::vector<A> k; std::vector<std::string> ad; std::vector<Yer> yer; std::map<std::string, int> dar;
  A kim(const std::string& n, vec3 at) { giydir(n); const std::string m = KADRO.at(n).first; auto a = w->keep(std::make_shared<Actor>(m, ActorOpt{.at = at, .groundShadow = !kutuphane::GERCEK})); w->add(a->node); k.push_back(a); ad.push_back(n); return a; }
  P bitir(std::vector<Stop> kam, double sure = 2.9) {
    for (double t = 0; t <= sure; t += 0.1) for (size_t i = 0; i < k.size(); i++) { const vec3 f = k[i]->placeAt(t);
      for (auto& s : yer) if (std::fabs(f.y - s.at.y) < 0.3 && std::hypot(f.x - s.at.x, f.z - s.at.z) < s.r + 0.2) throw std::runtime_error(kutuphane::CEKIM + ": " + s.ne + " karakterin icinde, t=" + std::to_string(t));
      for (size_t j = 0; j < i; j++) { const vec3 g = k[j]->placeAt(t); if (std::fabs(f.y - g.y) < 0.3 && std::hypot(f.x - g.x, f.z - g.z) < 0.4) throw std::runtime_error(kutuphane::CEKIM + ": " + ad[i] + " ve " + ad[j] + " ic ice"); } }
    for (size_t i = 0; i < k.size(); i++) { const std::string n = ad[i]; giydir(n); if (!dar.count(n)) k[i]->key({.t = 60, .dur = 0, .handL = vec2{-205, -70}, .handR = vec2{205, -70}}); w->lateTick([n](double, World&) { giydir(n); }); k[i]->live(*w); }      // her kişi çizilmeden hemen önce kendi kıyafetini giyer
    w->camera = cameraPath(std::move(kam));
    if (kutuphane::GERCEK) { Camera c; w->camera(0, c); std::vector<std::pair<std::string, vec3>> q; for (size_t i = 0; i < k.size(); i++) { const Cast& c = KADRO.at(ad[i]).second; const double o = c.h / (KADRO.at(ad[i]).first == "gus" ? 0.94 : 1.0); char b[32]; std::snprintf(b, 32, "%s@%.2f", KADRO.at(ad[i]).first.c_str(), o); q.push_back({b, k[i]->placeAt(0)}); }; kutuphane::bitir(*w, c, q); } return w; }
};
Sahne bos(const std::string& isik, const char* yer, const char* vakit) { Sahne s; s.w = std::make_shared<World>(isik); if (isik == "cityDay" || isik == "country") s.w->sun({0.5, 0.75, 0.6}); breathe(*s.w, {.place = yer, .time = vakit, .strength = 0.5}); return s; }
std::vector<Stop> kamera(vec3 p, vec3 l, double fov = 62, double creep = 0.12, double it = 0) { if (it == 0) return {{.t = 0, .p = p, .look = l, .fov = fov, .creep = creep}}; return {{.t = 0, .p = p + vec3{0, 0, it}, .look = l, .fov = fov}, {.t = 0.02, .p = p, .look = l, .fov = fov, .move = 0.8, .creep = creep, .ease = "soft"}}; }
// ------------------------------------------------------------------ el
/** Eşya ve el aynı yolu izler. ikinci: öbür elin eşya üstündeki yeri. */
void tut(Sahne& s, const A& a, N e, bool sol, std::function<vec3(double)> at, vec3 kavra, std::function<double(double)> don = {}, std::optional<vec3> ikinci = {}, double bas = 0) {
  auto yer = [a, at](double t) { return a->placeAt(t) + at(t); }; const double uz = length(at(0) + kavra - vec3{0, 1.15, 0}); if (uz > 0.9) throw std::runtime_error(kutuphane::CEKIM + ": esya koldan uzak " + std::to_string(uz)); const quat q0 = e->rot;
  std::vector<Key> ks; for (double t = bas; t <= 3.3; t += 1 / 30.) { const quat q = quat(euler(0, 0, don ? don(t) : 0)) * q0; Key k; k.t = t <= 0 ? 0 : t - 0.002; k.dur = 0; (sol ? k.gripL : k.gripR) = yer(t) + q * kavra; if (ikinci) (sol ? k.gripR : k.gripL) = yer(t) + q * *ikinci; ks.push_back(k); } for (auto& k : ks) a->key(k);
  e->pos = yer(0); kutuphane::elde(*s.w, e); s.w->tick([=](double t, World&) { e->pos = yer(t); if (don) e->rot = euler(0, 0, don(t)) * q0; });
}
/** Sırayla görünen duruşlar (ör. yaklaşan dalga): her duruş ayrı çizilir, kare kare oynar. */
void duruslar(Sahne& s, const std::string& ad, const std::vector<std::pair<vec3, vec3>>& yerOlcek, double bas, double kare) { const int n = int(yerOlcek.size()); for (int i = 0; i < n; i++) { N e = esya(ad, yerOlcek[i].first); e->scl = yerOlcek[i].second; kutuphane::elde(*s.w, e); s.w->tick([=](double t, World&) { const int k = t < bas ? -1 : std::min(n - 1, int((t - bas) / kare + 1e-6)); e->visible = k == i; }); } }
/** bitir'den sonra: kameraya sarsıntı ekler. */
P salla(P w, double t0, double guc = 0.03, double sonum = 2.5) { auto k = w->camera; w->camera = [=](double t, Camera& c) { k(t, c); if (t > t0) { const double g = guc * std::exp(-sonum * (t - t0)); c.pos = c.pos + vec3{g * std::sin(61 * t), g * std::sin(47 * t + 1), 0}; } }; return w; }
}  // namespace
#pragma GCC diagnostic ignored "-Wunused-function"
