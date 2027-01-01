// ilk-gun-asci-hizli : İlk Gün / Aşçı, yeni kurgu örneği (kullanıcı, 2027-01-01): tam ekran dikey (render.mjs --dikey),
// başta merak kesiti (patronun fişi), yavaş cümleler çıkarıldı, planlar satırın etrafında sıkı kesildi. 77 sn -> 55 sn.
// Sesler ve sahneler ilk-gun-asci ile aynı (kaynak.js = onun story.js'i): bu dosya yalnızca kaynağın zaman çizelgesinden
// parçaları (SEG) sırayla oynatır. Ses satırları ve efektler de aynı parçalara göre yeni zamana taşınır.
import * as K from './kaynak.js';
import { FONTS, PAL } from '/engine/src/kit.js';

export const NAME = 'ilk-gun-asci-hizli'; export const FPS = 30;
// [kaynak t0, kaynak t1, dikey kadraj]  (pan: 16:9 genişliğinin kesri, + = sağ)
const SEG = [
  [66.65, 69.80, { pan: -.2 }],   // merak kesiti: garson patronun fişini okur (G01)
  [0.15, 3.90, { pan: -.10 }],    // L01 Atakan menemene şeker atıyor
  [3.95, 5.40, null],             // kart: Tuz yerine: şeker.
  [19.35, 24.70, { pan: .08 }],   // F01 Ferhat dalga geçer
  [24.95, 28.10, { pan: -.06 }],  // L05 Atakan cevap vermiyor
  [28.40, 32.85, { pan: .10 }],   // L06 Ferhat iki avuç tuz
  [35.00, 39.30, { pan: .07, k: 1.05 }],   // garson tabağı alır, F02 "Geri gelir o"
  [43.25, 48.60, { pan: -.13 }],     // L09 Bak şimdi
  [48.80, 51.90, { pan: -.10 }],  // L10 Atakan okudu
  [52.15, 56.80, { pan: 0 }],     // L11 fişteki not
  [57.05, 62.10, { pan: 0 }],     // L12 küçük kız
  [62.30, 66.45, { pan: .08 }],   // L13 Ferhat'ın tabağı geri gelir
  [66.65, 69.80, { pan: -.2 }],   // G01 patronun notu
  [70.15, 74.20, { pan: 0 }],     // G02 final + yorum çağrısı yazısı
];
const P = []; { let u = 0; for (const [a, b, d] of SEG) { P.push({ a, b, u0: u, u1: u + (b - a), d }); u += b - a; } }
export const DUR = +P[P.length - 1].u1.toFixed(3);
const segAt = u => { let i = 0; while (i + 1 < P.length && P[i + 1].u0 <= u) i++; return P[i]; };
const map = u => { const p = segAt(u); return p.a + Math.min(u - p.u0, p.b - p.a - 1e-4); };

const kShot = t => { const S = K.SHOTS; let i = 0; while (i + 1 < S.length && S[i + 1].t0 <= t) i++; return S[i]; };
// yeni zamanda planlar (kartlar altyazısız kalsın, dikey kadraj planla gelsin)
export const SHOTS = P.map((p, i) => { const s = kShot(p.a + .01); return { id: `p${i}`, mod: s.mod, t0: +p.u0.toFixed(3), t1: +p.u1.toFixed(3), dikey: p.d || {} }; });
// satırlar: kaynağın satırı bir parçanın içinde başlıyorsa yeni zamanına taşınır
export const LINES = [];
for (const p of P) for (const [id, t] of K.LINES) if (t >= p.a - .001 && t < p.b) LINES.push([id, +(p.u0 + t - p.a).toFixed(3)]);
export const CUES = []; export const QUIET = [];

export async function setup(ctx) {
  await K.setup(ctx);
  for (const p of P) for (const c of K.CUES) {
    if (c.t < p.a - .001 || c.t >= p.b) continue;
    const n = { ...c, t: +(p.u0 + c.t - p.a).toFixed(3) };
    if (n.dur) n.dur = Math.min(n.dur, p.b - c.t);
    CUES.push(n);
  }
  // her kesme noktasında kısa bir geçiş sesi (kartlar kendi sesini çalar)
  for (let i = 1; i < P.length; i++) if (SHOTS[i].mod !== 'kart' && SHOTS[i - 1].mod !== 'kart') CUES.push({ t: +(P[i].u0 - .1).toFixed(3), k: 'whip' });
  CUES.sort((a, b) => a.t - b.t);
}

const WH = .12;
export function frame(u, ctx) {
  const look = K.frame(map(u), ctx) || {};
  // kesme noktalarında akan geçiş: yeni plan yana kayarak gelir
  const p = segAt(u), i = P.indexOf(p), tl = u - p.u0;
  if (i > 0 && tl < WH && SHOTS[i].mod !== 'kart' && SHOTS[i - 1].mod !== 'kart') {
    const k = 1 - tl / WH, e = k * k; look.shift = [-e * .45, 0]; look.smear = [1100 * k, 0];
  }
  return look;
}

export function overlay(g, u, ctx, look) {
  K.overlay(g, map(u), ctx, look);
  const p = segAt(u), i = P.indexOf(p), tl = u - p.u0;
  if (i === 0) rozet(g, 'İLK GÜN: AŞÇI', Math.min(1, tl / .25));
  if (i === 1 && tl < 1.6) rozet(g, '1 SAAT ÖNCE', Math.min(1, tl / .15, (1.6 - tl) / .25));
}

// kısa yazı rozeti, ekranın üst ortasında (dikey pencerenin içinde kalsın diye pencerenin ortasına göre)
function rozet(g, txt, a) {
  if (a <= 0) return;
  const V = globalThis.__VIEW || { x0: 0, x1: 1920, y0: 0, y1: 1080 };
  const cx = (V.x0 + V.x1) / 2, y = V.y0 + (V.y1 - V.y0) * .2;
  g.save(); g.globalAlpha = a;
  g.font = `700 64px ${FONTS.card}`; g.textBaseline = 'middle'; g.textAlign = 'center';
  const w = g.measureText(txt).width + 70;
  g.fillStyle = 'rgba(12,8,6,.85)'; g.beginPath(); g.roundRect(cx - w / 2, y - 50, w, 100, 50); g.fill();
  g.lineWidth = 4; g.strokeStyle = PAL.amber; g.stroke();
  g.fillStyle = PAL.amber; g.fillText(txt, cx, y + 2);
  g.restore();
}
