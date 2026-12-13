// yakin.js : fiş yakın çekimleri. Çelik pas tezgâhının üstünde, lambanın sıcak ışık havuzunda tek bir fiş (kahraman nesne).
//   'masa4'  MASA 4 · MENEMEN fişi, altındaki not okunmuyor (küçük karalama)    L03
//   'sogan'  "Soğansız olsun" fişi + soğanlı tabak, kırmızı çarpı                  L09
//   'not'    MASA 4 fişi, kamera nota iner: "Şekerli olsun, torunum öyle seviyor." el yazısıyla belirir  L11
//   'patron' tuzla bembeyaz sahan + garsonun uzattığı fiş: "Tuzsuz olsun, tansiyonum var. — Patron"     G01
import { card, lerp, smoother, clamp01, ramp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, setCam } from '/engine/src/kit.js';
import { WARM, ticketPaint, panPaint, live } from './_ortak.js';

let tk4, tkS, tkP, plate, panW, halo, sets = {};
const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

// fiş zamanları (mutlak sn)
const NOTE = [54.25, 56.2], STAMP = 47.1;
const NOTE4 = { text: ['Not: Şekerli olsun,', 'torunum öyle seviyor.'], y: .66, size: .085 };

function platePaint(g, w, h) {   // soğanlı yemek tabağı (üstten)
  const cx = w / 2, cy = h / 2;
  g.beginPath(); g.ellipse(cx, cy, w * .47, h * .44, 0, 0, 7); g.fillStyle = '#f0ece4'; g.fill(); ink(g, w * .012);
  g.beginPath(); g.ellipse(cx, cy, w * .34, h * .32, 0, 0, 7); g.fillStyle = '#9a4a22'; g.fill();
  const R = rng(6);
  for (let i = 0; i < 12; i++) { g.fillStyle = '#6a2e14'; g.beginPath(); g.ellipse(cx + (R() - .5) * w * .4, cy + (R() - .5) * h * .36, w * .05, h * .035, R() * 3, 0, 7); g.fill(); }
  g.strokeStyle = '#f4ecd8'; g.lineWidth = w * .014;
  for (let i = 0; i < 9; i++) { g.beginPath(); g.ellipse(cx + (R() - .5) * w * .42, cy + (R() - .5) * h * .38, w * .05, h * .04, R() * 3, 0, 7); g.stroke(); }
}

export async function setup(ctx, G) {
  // tezgâh yüzeyi (yatay), sıcak havuz
  card(G, 6, 4, (g, w, h) => {
    g.fillStyle = '#4e5258'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(255,255,255,.05)'; g.lineWidth = 2; for (let y = 0; y < h; y += 7) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y + 3); g.stroke(); }
    pool(g, w, h, w * .5, h * .5, w * .22, .38); pool(g, w, h, w * .5, h * .5, w * .45, .14);
  }, { pos: [0, 0, 0], rot: [-Math.PI / 2, 0, 0], px: 180, order: 1 });
  // fişler (yatay, tezgâhta)
  tk4 = card(G, .3, .45, (g, w, h, hl) => ticketPaint(g, w, h, { title: 'MASA 4', lines: [['1 × MENEMEN', { size: .12, font: FONTS.ui }]], note: { ...NOTE4, hl }, seed: 6 }),
    { pos: [0, .002, 0], rot: [-Math.PI / 2, 0, .04], px: 2600, order: 5 });
  live(tk4, 0);
  tkS = card(G, .3, .45, (g, w, h, st) => ticketPaint(g, w, h, { title: 'MASA 9', lines: [['1 × KEBAP', { size: .12, font: FONTS.ui }]], note: { text: ['Soğansız olsun!'], y: .55, size: .11 }, stamp: st, seed: 9 }),
    { pos: [-.24, .002, .05], rot: [-Math.PI / 2, 0, -.08], px: 2600, order: 5 });
  live(tkS, 0);
  plate = card(G, .44, .4, platePaint, { pos: [.22, .004, .02], rot: [-Math.PI / 2, 0, 0], px: 1400, order: 4 });
  tkP = card(G, .32, .48, (g, w, h) => ticketPaint(g, w, h, { title: 'MASA 1', lines: [['1 × MENEMEN', { size: .12, font: FONTS.ui }]], note: { text: ['Tuzsuz olsun,', 'tansiyonum var.', '— Patron'], y: .5, size: .1, col: '#a8231d' }, seed: 12 }),
    { pos: [-.22, .002, .05], rot: [-Math.PI / 2, 0, .1], px: 2600, order: 5 });
  // tuzla bembeyaz sahan (patron)
  panW = card(G, .5, .34, (g, w, h) => panPaint(g, w, h, 1, 0), { pos: [.2, .12, -.05], rot: [-.35, 0, 0], px: 1200, order: 6 });
  halo = card(G, .8, .8, (g, w, h) => glowTex(g, w, h, '255,180,90', .15), { pos: [0, .01, 0], rot: [-Math.PI / 2, 0, 0], add: true, order: 7 });
  sets = { tk4, tkS, plate, tkP, panW };
}

const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, k = glide(clamp01(tl / info.dur));
  tk4.visible = v === 'masa4' || v === 'not'; tkS.visible = plate.visible = v === 'sogan'; tkP.visible = panW.visible = v === 'patron';
  let cam;
  if (v === 'masa4') { live(tk4, 0); cam = { pos: [lerp(.05, .02, k), lerp(.62, .5, k), lerp(.38, .3, k)], look: [0, 0, lerp(-.02, -.05, k)], fov: 34 }; halo.position.set(0, .01, 0); }
  else if (v === 'not') {
    live(tk4, Math.round(clamp01((t - NOTE[0]) / (NOTE[1] - NOTE[0])) * 40) / 40);
    cam = { pos: [lerp(.04, .0, k), lerp(.6, .44, k), lerp(.32, .3, k)], look: [0, 0, lerp(-.02, .07, k)], fov: 32 }; halo.position.set(0, .01, .07);
  } else if (v === 'sogan') {
    live(tkS, Math.round(smoother(ramp(t, STAMP, STAMP + .25)) * 20) / 20);
    cam = { pos: [lerp(-.1, .02, k), lerp(.78, .7, k), lerp(.5, .42, k)], look: [0, 0, .03], fov: 36 }; halo.position.set(-.1, .01, .03);
  } else {
    cam = { pos: [lerp(.05, -.05, k), lerp(.7, .6, k), lerp(.62, .5, k)], look: [-.02, .02, .0], fov: 36 }; halo.position.set(-.15, .01, .05);
  }
  halo.material.opacity = .16 + .03 * Math.sin(t * 4.1);
  setCam(ctx.cam, cam);
  return { bg: '#060404', focus: Math.hypot(...cam.pos.map((x, i) => x - cam.look[i])), coc: 8, range: .4, nearK: 1.5, bloom: .55, bloomAt: 1.15,
    vignette: .6, vigSize: .9, sat: 1.05, contrast: 1.06, grain: .02 };
}

export const CUES = info => {
  const r = a => +(a - info.t0).toFixed(2);
  if (info.v === 'masa4') return [{ t: .15, k: 'kagit' }, { t: 1.6, k: 'saat' }, { t: 2.2, k: 'saat' }];
  if (info.v === 'sogan') return [{ t: .2, k: 'kagit' }, { t: r(STAMP), k: 'muhur' }];
  if (info.v === 'not') return [{ t: .2, k: 'kagit' }, { t: r(NOTE[0]), k: 'kalem', dur: .8 }, { t: r(NOTE[1] + .1), k: 'parilti' }];
  if (info.v === 'patron') return [{ t: .1, k: 'kagit' }, { t: .5, k: 'muhur' }];
  return [];
};
