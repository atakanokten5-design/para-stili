// mutfak.js : öğle saatinde kalabalık esnaf lokantasının mutfağı. Tek sıcak ışık: davlumbazın altındaki lamba.
// Kahraman nesne: Atakan'ın menemen sahanı (kehribar parlar). Arka duvarda fiş askısı (12 fiş), sağda salona bakan pencere.
// Bütün oyunculuk MUTLAK film zamanına (info.t) bağlı; değişkenler (v) yalnız kamerayı seçer.
// Dünya: zemin y 0, arka duvar z -2.4, tezgâh üstü y .55 (z -.95 .. -.45), Atakan x -.85, Ferhat x .75 (z -1.3), garson z -.15.
import * as THREE from 'three';
import { card, lerp, smoother, clamp01, ramp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, nameLabel, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { ATAKAN, FERHAT, GARSON, WARM, handWorld, woodSpoon, sugarSpoon, fist, openHand, ticketInHand, trayPlate, saltShaker,
  cupHand, panPaint, ticketPaint, steamPaint, grainsPaint, live } from './_ortak.js';

const PA = [-.85, 0, -1.3], PF = [.75, 0, -1.3], HA = 1.75, HF = 1.8, HG = 1.72, GZ = -.15;
const PAN_A = [-.47, .64, -.72], PAN_F = [1.1, .64, -.72], PW = .52, PH = .36;
const LAMP = [.15, 1.75, -1.75];
let atakan, ferhat, garson, panA, panF, haloA, lamp, lampHalo, grA, grF, spoonFall, shakerFall, tickets = [], steam = [];

// zamanlar (mutlak sn, ses kelime zamanlarından)
const T = {
  sugar: [1.1, 3.3], drop: 17.62, laugh: 17.95, F01: [19.5, 24.7], throw1: [29.85, 30.85], throw2: [31.65, 32.6],
  gIn: [33.1, 34.35], pick: 34.62, gOut: [35.0, 36.9], F02: [37.25, 39.5], throw3: [41.25, 42.15],
  read: [48.8, 52.15], nod: 50.95, rIn: [62.35, 63.7], give: [64.9, 65.35], G02: [70.2, 73.9], shDrop: 73.95,
};
const inW = (t, w) => t >= w[0] && t <= w[1];

const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

// ---------------------------------------------------------------- duvar
function wallPaint(g, w, h) {
  const X = x => (x + 5) / 10 * w, Y = y => (1 - y / 4.4) * h, u = w / 10;
  g.fillStyle = '#4a3c30'; g.fillRect(0, 0, w, h);
  // fayans
  g.strokeStyle = 'rgba(20,14,10,.35)'; g.lineWidth = u * .006;
  for (let y = Y(.6); y > 0; y -= u * .15) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  for (let x = 0; x < w; x += u * .15) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, Y(.6)); g.stroke(); }
  g.fillStyle = 'rgba(30,22,16,.85)'; g.fillRect(0, Y(.6), w, h - Y(.6));
  pool(g, w, h, X(.1), Y(1.55), u * 2.6, .62);
  pool(g, w, h, X(2.1), Y(1.5), u * 1.0, .25, '255,236,200');
  // salona bakan pencere (sağda): gündüz, masalar ve insan silüetleri
  const wx0 = X(1.55), wx1 = X(2.65), wy0 = Y(1.95), wy1 = Y(1.05);
  g.fillStyle = '#e8d2a8'; g.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  pool(g, w, h, (wx0 + wx1) / 2, wy0, u * .8, .5, '255,246,220');
  const R = rng(8);
  for (let i = 0; i < 5; i++) {
    const cx = wx0 + (i + .5) * (wx1 - wx0) / 5 + (R() - .5) * u * .05, cy = wy1 - u * .22;
    g.fillStyle = 'rgba(120,80,50,.55)'; g.beginPath(); g.arc(cx, cy - u * .2, u * .07, 0, 7); g.fill();
    g.beginPath(); g.ellipse(cx, cy, u * .09, u * .12, 0, 0, 7); g.fill();
  }
  g.fillStyle = '#c8402e'; g.fillRect(wx0, wy1 - u * .1, wx1 - wx0, u * .1);
  g.beginPath(); g.rect(wx0, wy0, wx1 - wx0, wy1 - wy0); ink(g, u * .03);
  g.fillStyle = '#6a4a30'; g.fillRect(wx0 - u * .05, wy1, wx1 - wx0 + u * .1, u * .06); g.beginPath(); g.rect(wx0 - u * .05, wy1, wx1 - wx0 + u * .1, u * .06); ink(g, u * .012);
  // davlumbaz
  g.beginPath(); g.moveTo(X(-1.35), Y(1.7)); g.lineTo(X(1.55), Y(1.7)); g.lineTo(X(1.05), Y(2.35)); g.lineTo(X(-.85), Y(2.35)); g.closePath();
  const hg = g.createLinearGradient(X(-1.35), 0, X(1.55), 0); hg.addColorStop(0, '#5a5e64'); hg.addColorStop(.5, '#9aa0a6'); hg.addColorStop(1, '#4a4e54');
  g.fillStyle = hg; g.fill(); ink(g, u * .02);
  g.fillStyle = '#3a3e44'; g.fillRect(X(-.6), 0, X(.8) - X(-.6), Y(2.35)); g.beginPath(); g.rect(X(-.6), -5, X(.8) - X(-.6), Y(2.35) + 5); ink(g, u * .02);
  // asılı bakır kepçeler (davlumbazın solunda)
  for (let i = 0; i < 4; i++) {
    const x = X(-2.35 + i * .2), y = Y(1.55);
    g.beginPath(); g.moveTo(x, y - u * .3); g.lineTo(x, y); ink(g, u * .025);
    g.beginPath(); g.ellipse(x, y + u * .06, u * .07, u * .06, 0, 0, 7); g.fillStyle = '#c87840'; g.fill(); ink(g, u * .012);
  }
  g.fillStyle = PAL.woodDark; g.fillRect(X(-2.5), Y(1.85), X(-1.6) - X(-2.5), u * .03);
  // raf: tencereler
  g.fillStyle = PAL.woodDark; g.fillRect(X(-2.6), Y(1.15), X(-1.4) - X(-2.6), u * .04);
  for (let i = 0; i < 3; i++) {
    const x = X(-2.45 + i * .38), y = Y(1.15);
    g.beginPath(); g.rect(x, y - u * .22, u * .3, u * .22); g.fillStyle = ['#8a9094', '#b06a34', '#7a8084'][i]; g.fill(); ink(g, u * .012);
    g.beginPath(); g.ellipse(x + u * .15, y - u * .22, u * .15, u * .03, 0, 0, 7); g.fillStyle = '#5a5e62'; g.fill(); ink(g, u * .01);
  }
}

// ---------------------------------------------------------------- kur
export async function setup(ctx, G) {
  card(G, 10, 4.4, wallPaint, { pos: [0, 2.2, -2.4], px: 260, order: 1 });
  // zemin: karo
  card(G, 10, 6, (g, w, h) => {
    g.fillStyle = '#2e2620'; g.fillRect(0, 0, w, h);
    const n = 26; for (let i = 0; i < n; i++) for (let j = 0; j < 16; j++) if ((i + j) % 2) { g.fillStyle = 'rgba(90,74,58,.55)'; g.fillRect(i * w / n, j * h / 16, w / n, h / 16); }
    pool(g, w, h, w * .52, h * .3, w * .3, .35);
  }, { pos: [0, 0, .2], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  // fiş askısı: çubuk + 12 fiş (4 numara ortada, parlak)
  card(G, 1.7, .04, (g, w, h) => { g.fillStyle = '#8a9096'; g.fillRect(0, 0, w, h); }, { pos: [-1.55, 2.02, -2.36], px: 300, order: 2 });
  const dishes = ['KURU FASULYE', 'PİLAV', 'MERCİMEK', 'MENEMEN', 'İSKENDER', 'KÖFTE', 'ÇORBA', 'PİLAV', 'TAVUK', 'KARNIYARIK', 'SÜTLAÇ', 'AYRAN'];
  for (let i = 0; i < 12; i++) {
    const x = -2.32 + i * .14, isM = i === 3;
    const tk = card(G, .12, .18, (g, w, h) => ticketPaint(g, w, h, { title: `MASA ${i + 1}`, lines: [[dishes[i], { size: .1, font: FONTS.ui }]], seed: i + 3 }),
      { pos: [x, 2.02 - .09, -2.34 + i * .001], px: 1400, order: 3 });
    tk.geometry.translate(0, -.09, 0); tk.position.y = 2.02;
    if (isM) tk.material.color.setScalar(1.12);
    tickets.push(tk);
  }
  // pencere ile tezgâh arasındaki ikinci, arka tezgâh (tencereler)
  card(G, 1.6, .9, (g, w, h) => { woodTex(g, w, h, { seed: 8, base: '#3e2818', planks: 2 }); pool(g, w, h, w * .5, 0, w * .6, .25); }, { pos: [-2.0, .45, -2.1], px: 220, order: 3 });
  // kuklalar
  atakan = kuklaCard(G, ATAKAN, { h: HA, pos: PA, order: 20, px: 760, wide: 1.2 });
  ferhat = kuklaCard(G, FERHAT, { h: HF, pos: PF, order: 20, px: 760, wide: 1.25 });
  garson = kuklaCard(G, GARSON, { h: HG, pos: [3, 0, GZ], order: 30, px: 700, wide: 1.25 });
  // tezgâh: üst (çelik ocak) + ön
  card(G, 4.6, .5, (g, w, h) => {
    g.fillStyle = '#6a6e74'; g.fillRect(0, 0, w, h);
    const sg = g.createLinearGradient(0, 0, 0, h); sg.addColorStop(0, 'rgba(255,255,255,.12)'); sg.addColorStop(1, 'rgba(0,0,0,.25)'); g.fillStyle = sg; g.fillRect(0, 0, w, h);
    pool(g, w, h, w * .5, h * .5, w * .3, .5);
    for (const x of [.47, .82]) { g.beginPath(); g.ellipse(w * x, h * .5, w * .06, h * .3, 0, 0, 7); g.strokeStyle = '#2a2a2e'; g.lineWidth = w * .006; g.stroke(); }
  }, { pos: [-.4, .55, -.7], rot: [-Math.PI / 2, 0, 0], px: 300, order: 22 });
  card(G, 4.6, .55, (g, w, h) => {
    g.fillStyle = '#7a7e84'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = w * .002; for (let x = w * .04; x < w; x += w * .16) { g.beginPath(); g.rect(x, h * .18, w * .13, h * .62); g.stroke(); g.beginPath(); g.moveTo(x + w * .05, h * .3); g.lineTo(x + w * .08, h * .3); g.stroke(); }
    pool(g, w, h, w * .5, 0, w * .3, .35); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, h * .88, w, h * .12);
    g.strokeStyle = PAL.ink; g.lineWidth = w * .003; g.strokeRect(0, 0, w, h);
  }, { pos: [-.4, .275, -.45], px: 300, order: 23 });
  // tuz ve şeker kavanozları (Atakan'ın solunda)
  for (const [x, lab, col] of [[-1.62, 'TUZ', '#4a7ab0'], [-1.38, 'ŞEKER', '#c0392b']]) {
    card(G, .2, .28, (g, w, h) => {
      g.beginPath(); g.roundRect(w * .1, h * .18, w * .8, h * .8, w * .12); g.fillStyle = 'rgba(240,244,246,.92)'; g.fill(); ink(g, w * .03);
      g.fillStyle = col; g.fillRect(w * .08, h * .05, w * .84, h * .16); g.beginPath(); g.rect(w * .08, h * .05, w * .84, h * .16); ink(g, w * .025);
      g.fillStyle = '#ffffff'; g.fillRect(w * .18, h * .48, w * .64, h * .44);
      g.fillStyle = col; g.font = `700 ${w * (lab.length > 3 ? .19 : .26)}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(lab, w / 2, h * .36);
    }, { pos: [x, .55 + .14, -.68], px: 900, order: 24 });
  }
  // sahanlar
  panA = card(G, PW, PH, (g, w, h, s, gl) => panPaint(g, w, h, s, gl), { pos: PAN_A, rot: [-.25, 0, 0], px: 900, order: 25 });
  panF = card(G, PW, PH, (g, w, h, s, gl) => panPaint(g, w, h, s, gl), { pos: PAN_F, rot: [-.25, 0, 0], px: 900, order: 25 });
  live(panA, 0, 1); live(panF, 0, 0);
  panA.material.color.setScalar(1.18);
  haloA = card(G, 1.2, 1.0, (g, w, h) => glowTex(g, w, h, '255,160,70', .12), { pos: [PAN_A[0], PAN_A[1] + .06, PAN_A[2] + .03], add: true, order: 26 });
  // taneler (şeker Atakan, tuz Ferhat): elden sahana
  grA = card(G, .3, .3, (g, w, h, k) => grainsPaint(g, w, h, k, { n: 70, col: '#fff2c8', seed: 4, spread: .35 }), { pos: [PAN_A[0] + .05, .78, -.95], px: 600, order: 27, add: true });
  grF = card(G, .5, .4, (g, w, h, k, n) => grainsPaint(g, w, h, k, { n: n || 90, col: '#ffffff', seed: 9, spread: .6 }), { pos: [PAN_F[0] + .05, .86, -.9], px: 500, order: 27 });
  // düşen kaşık ve tuzluk
  spoonFall = card(G, .3, .3, (g, w, h) => { g.save(); g.translate(w / 2, h / 2); g.scale(w / 3, w / 3); woodSpoon(g, 0, -.6); g.restore(); }, { pos: [0, 0, -.9], px: 400, order: 28 });
  shakerFall = card(G, .22, .22, (g, w, h) => { g.save(); g.translate(w / 2, h / 2); g.scale(w / 1.4, w / 1.4); saltShaker(g, 0, .3); g.restore(); }, { pos: [0, 0, -.9], px: 400, order: 31 });
  // lamba (tek sıcak ışık)
  lamp = card(G, .5, .08, (g, w, h) => { g.fillStyle = '#fff1c8'; g.beginPath(); g.roundRect(0, 0, w, h, h / 2); g.fill(); }, { pos: LAMP, px: 300, order: 6 });
  lamp.material.color.setScalar(1.7);
  lampHalo = card(G, 3.2, 2.2, (g, w, h) => glowTex(g, w, h, '255,190,110', .1), { pos: [LAMP[0], LAMP[1] - .1, LAMP[2] + .05], add: true, order: 7 });
  // buhar: her sahanın üstünde 4 bulutçuk
  for (const p of [PAN_A, PAN_F]) for (let i = 0; i < 4; i++) {
    const s = card(G, .45, .45, steamPaint, { pos: [p[0], p[1], p[2] - .05], add: true, order: 29, px: 120 });
    s.userData.base = p; s.userData.ph = i / 4; steam.push(s);
  }
}

// ---------------------------------------------------------------- oyunculuk
const stir = (t, sp = 3.2, r = .18) => [Math.cos(t * sp) * r, Math.sin(t * sp) * r * .5];
function actAtakan(t) {
  const RA = HA / 7.2, panX = (PAN_A[0] - PA[0]) / RA;
  const p = { look: [.35, .7], blink: blink(t, 2), closed: .3, smile: .22, brow: -.05, light: { side: 1, col: WARM, k: .8 }, bob: .012 * Math.sin(t * 1.6) };
  if (t < 3.95) {                                    // şekeri serper
    const shake = inW(t, T.sugar) ? .12 * Math.sin(t * 26) : 0;
    p.handR = [panX + .35 + shake, -3.35 + Math.abs(shake) * .5]; p.holdR = sugarSpoon; p.closed = 0; p.look = [.4, .8];
  } else if (t < 34.5) {                             // sakin sakin karıştırır
    const s = stir(t); p.handR = [panX - .25 + s[0], -3.45 + s[1]]; p.holdR = woodSpoon;
  } else if (t < 48.6) {                             // önlüğünü düzeltir
    const k = smoother(ramp(t, 35.2, 35.9)) * (1 - smoother(ramp(t, 37.4, 38.0)));
    p.handL = [lerp(-.95, -.45, k), lerp(-1.25, -1.9, k) + .08 * Math.sin(t * 9) * k]; p.handR = [lerp(.95, .45, k), lerp(-1.25, -1.9, k) - .08 * Math.sin(t * 9) * k];
    p.closed = .2;
  } else {                                           // fişi okur, sonra kameraya bakar
    const up = smoother(ramp(t, T.nod, T.nod + .35));
    p.handL = [-1.45, -3.05]; p.holdL = ticketInHand; p.look = [lerp(-.45, 0, up), lerp(.25, 0, up)]; p.closed = 0;
    p.smile = lerp(.15, .45, up); p.tilt = .08 * Math.sin(clamp01((t - T.nod - .3) / .8) * Math.PI);
    p.handR = [.95, -1.2];
  }
  return p;
}
function actFerhat(t) {
  const RF = HF / 7.2, panX = (PAN_F[0] - PF[0]) / RF;
  const p = { look: [-.2, .5], blink: blink(t, 7), smile: .4, brow: -.1, light: { side: -1, col: WARM, k: .75 }, bob: .015 * Math.sin(t * 1.9 + 1), handL: [-.95, -1.25] };
  const laughing = t >= T.laugh && t < 28.4;
  if (t < T.drop) { const s = stir(t + 1, 4.2, .16); p.handR = [panX - .3 + s[0], -3.5 + s[1]]; p.holdR = woodSpoon; p.look = [-.7, 0]; p.brow = .2; }
  else if (laughing) {
    const lk = Math.sin(t * 22);
    p.eyes = 'happy'; p.mouth = Math.max(.45 + .35 * lk, talk(t, ...T.F01, 3)); p.smile = .9; p.bob = .045 * lk; p.lean = -.06;
    p.handR = [1.2, -2.3]; p.handL = inW(t, T.F01) ? [-1.75, -3.6 + .1 * Math.sin(t * 6)] : [-.9, -2.2];
    if (t > 24.9) { p.mouth = .2 + .15 * lk; p.bob = .02 * lk; }
  } else if (t < 33.05) {                            // iki avuç tuz
    const th = (w) => clamp01((t - w[0]) / (w[1] - w[0]));
    const k1 = th(T.throw1), k2 = th(T.throw2), active = k1 > 0 && k1 < 1 ? k1 : k2 > 0 && k2 < 1 ? k2 : -1;
    p.look = [.3, .7]; p.smile = .55; p.brow = -.25;
    if (active >= 0) {
      const up = active < .35 ? smoother(active / .35) : 1 - smoother((active - .35) / .65);
      p.handR = [lerp(panX - .2, panX + .4, up), lerp(-3.7, -4.4, up)]; p.holdR = active < .45 ? fist : openHand;
    } else { p.handR = [panX + .2, -3.0]; }
  } else if (t < 39.6) {                             // garsona bakar, sonra arkasından bağırır
    const gx = garsonX(t);
    p.look = [clamp01((gx - PF[0]) / 2) * 1.2 - .3, 0]; p.smile = .6; p.handR = [1.1, -2.2];
    if (inW(t, [T.F02[0] - .2, T.F02[1] + .1])) {
      p.look = [1, -.1]; p.mouth = .3 + .7 * talk(t, ...T.F02, 5); p.smile = .7; p.brow = .5; p.handL = [-.35, -4.25]; p.holdL = cupHand; p.lean = .05;
    }
  } else if (t < 48) {                               // üçüncü avuç, bakmadan
    const k = clamp01((t - T.throw3[0]) / (T.throw3[1] - T.throw3[0])), up = k < .35 ? smoother(k / .35) : 1 - smoother((k - .35) / .65);
    p.look = [1, -.1]; p.smile = .75; p.eyes = t > 40.4 ? 'happy' : undefined; p.brow = -.3; p.lean = -.03;
    p.handR = k > 0 && k < 1 ? [lerp(panX - .2, panX + .5, up), lerp(-3.7, -4.6, up)] : [panX + .2, -3.0]; p.holdR = k > 0 && k < .45 ? fist : k >= .45 && k < 1 ? openHand : undefined;
  } else if (t < 70.1) {                             // tabak geri gelir
    const sh = smoother(ramp(t, T.give[1] + .2, T.give[1] + .6));
    p.look = [lerp(.8, .6, sh), lerp(0, .35, sh)]; p.smile = lerp(.6, -.1, sh); p.brow = lerp(.1, .7, sh); p.handR = [.95, -1.25];
  } else {                                           // donar, bıyığı titrer, tuzluk düşer
    const trem = Math.sin(t * 47) * .012;
    p.look = [.5, .1]; p.wide = true; p.smile = -.6; p.mouth = .12 + .06 * Math.sin(t * 9); p.brow = 1; p.bob = trem; p.lean = trem * .5;
    p.blink = 0; p.handR = [1.15, -2.65]; p.holdR = t < T.shDrop ? saltShaker : undefined;
  }
  return p;
}
// garson: konum ve poz
function garsonX(t) {
  if (t < T.gIn[0]) return 3.2;
  if (t < T.gIn[1]) return lerp(3.0, -.22, smoother(ramp(t, ...T.gIn)));
  if (t < T.gOut[0]) return -.22;
  if (t < 40) return lerp(-.22, 3.3, smoother(ramp(t, ...T.gOut)));
  if (t < 62) return 3.3;
  return lerp(3.0, 1.6, smoother(ramp(t, ...T.rIn)));
}
function actGarson(t) {
  const x = garsonX(t), walking = (inW(t, T.gIn) || inW(t, T.gOut) || inW(t, T.rIn));
  const RG = HG / 7.2;
  const p = { look: [-.4, 0], blink: blink(t, 11), smile: .3, light: { side: -1, col: WARM, k: .6 }, walk: walking ? t * 9 : undefined, bob: walking ? .04 * Math.abs(Math.sin(t * 9)) : 0 };
  if (t < 40) {
    const reach = smoother(ramp(t, T.gIn[1], T.pick)) * (1 - smoother(ramp(t, T.pick, T.pick + .25)));
    p.look = t < T.pick ? [-.6, .6] : [.8, 0];
    p.handL = [lerp(-.95, (PAN_A[0] - x) / RG, reach), lerp(-1.25, -2.75, reach)];
    if (t >= T.pick) { p.handR = [.95, -2.55]; p.holdR = trayPlate(false); p.handL = [-.6, -2.4]; }
  } else {
    const give = smoother(ramp(t, ...T.give));
    p.handR = [.95, -2.55]; p.holdR = trayPlate(true);
    p.handL = [lerp(-.6, -1.85, give), lerp(-2.4, -3.3, give)]; p.holdL = give > .05 ? ticketInHand : undefined;
    p.look = [-.7, 0]; p.smile = t > 70 ? .45 : .1; p.brow = t > 70 ? .3 : 0;
    p.mouth = talk(t, ...T.G02, 9);
  }
  return { x, p };
}

// ---------------------------------------------------------------- kare
const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, k = glide(clamp01(tl / info.dur));
  const pa = actAtakan(t), pf = actFerhat(t), { x: gx, p: pg } = actGarson(t);
  atakan.setPose(pa); ferhat.setPose(pf); garson.setPose(pg);
  garson.position.x = gx; garson.visible = gx < 3.1;
  // sahanlar
  panA.visible = haloA.visible = t < T.pick;
  panF.visible = t < 48;
  const salt = t < T.throw1[0] + .4 ? 0 : t < T.throw2[0] + .4 ? .3 : t < T.throw3[0] + .4 ? .55 : lerp(.55, 1, smoother(ramp(t, T.throw3[0] + .4, T.throw3[1] + .6)));
  live(panF, Math.round(salt * 40) / 40, 0);
  const br = 1 + .05 * Math.sin(t * 4.7);
  panA.material.color.setScalar(1.04 * br); haloA.material.opacity = .45 * br;
  // taneler
  const gk = inW(t, [T.sugar[0], T.sugar[1] + .6]) ? (t - T.sugar[0]) / (T.sugar[1] - T.sugar[0]) * 1.2 : 0;
  grA.visible = gk > 0; if (gk > 0) live(grA, Math.round(gk * 60) / 60);
  let fk = 0, fn = 90;
  for (const [w, n] of [[T.throw1, 90], [T.throw2, 90], [T.throw3, 200]]) { const a = w[0] + (w[1] - w[0]) * .4; if (t > a && t < a + 1.2) { fk = (t - a) / .9; fn = n; } }
  grF.visible = fk > 0; if (fk > 0) live(grF, Math.round(fk * 60) / 60, fn);
  // düşen kaşık
  const sf = t - T.drop; spoonFall.visible = sf > 0 && sf < 1.4 && t < 24;
  if (spoonFall.visible) { const hw = handWorld(PF, HF, [(PAN_F[0] - PF[0]) / (HF / 7.2) - .3, -3.5]); const f = clamp01(sf / .35); spoonFall.position.set(hw[0] + .05 * f, lerp(hw[1], .64, f * f), -.8); spoonFall.rotation.z = -1.2 * f; }
  const shf = t - T.shDrop; shakerFall.visible = shf > 0 && t < 74.3;
  if (shakerFall.visible) { const hw = handWorld(PF, HF, [1.15, -2.65]); const f = clamp01(shf / .3); shakerFall.position.set(hw[0], lerp(hw[1] + .05, .2, f * f), -.4); shakerFall.rotation.z = 2.2 * f; }
  // fiş askısı: fişler sallanır (pencere rüzgârı / mutfak telaşı)
  tickets.forEach((tk, i) => { tk.rotation.z = .07 * Math.sin(t * 2.3 + i * 1.7) + (v === 'ray' ? .05 * Math.sin(t * 5.1 + i) : 0); });
  // buhar
  for (const s of steam) {
    const b = s.userData.base, ph = (((t * .45 + s.userData.ph) % 1) + 1) % 1;
    s.position.set(b[0] + .08 * Math.sin(t * 1.3 + s.userData.ph * 9), b[1] + .1 + ph * .9, b[2] - .05);
    s.scale.setScalar(.6 + ph * 1.1); s.material.opacity = Math.sin(ph * Math.PI) * .55 * ((b === PAN_A ? panA : panF).visible ? 1 : 0);
  }
  lampHalo.material.opacity = .9 + .04 * Math.sin(t * 2.9);

  // kamera
  let cam, focus;
  const C = (pos0, pos1, look, fov) => ({ pos: pos0.map((x, i) => lerp(x, pos1[i], k)), look, fov });
  switch (v) {
    case 'seker': cam = C([-.55, 1.2, 1.0], [-.52, 1.1, .6], [-.58, .86, -1.0], 30); focus = 1.6; break;
    case 'genis': cam = C([.25, 1.5, 5.3], [.05, 1.42, 4.5], [0, 1.1, -1.2], 36); focus = 5.6; break;
    case 'ray': cam = C([-1.75, 1.92, -.75], [-1.45, 1.9, -.95], [lerp(-1.75, -1.45, k), 1.93, -2.35], 34); focus = 1.45; break;
    case 'ikili': cam = C([-.1, 1.22, 3.0], [-.02, 1.2, 2.65], [-.05, .9, -1.1], 34); focus = 3.9; break;
    case 'ferhat': cam = C([.95, 1.12, 1.45], [.88, 1.1, 1.2], [.82, .95, -1.3], 32); focus = 2.6; break;
    case 'atakan': cam = C([-.62, 1.08, 1.25], [-.66, 1.05, 1.05], [-.72, .86, -1.2], 32); focus = 2.4; break;
    case 'tuz': cam = C([1.2, 1.18, 1.35], [1.08, 1.12, 1.05], [.98, .8, -1.0], 32); focus = 1.9; break;
    case 'garson': cam = C([.35, 1.38, 4.4], [.5, 1.34, 4.1], [.25, 1.0, -1.0], 38); focus = 4.4; break;
    case 'tuz3': cam = C([1.1, 1.22, 1.4], [1.12, 1.0, .15], [1.1, lerp(.85, .66, k), -.72], 32); focus = lerp(2.2, .9, k); break;
    case 'okudu': cam = C([-.8, 1.15, 1.3], [-.84, 1.12, 1.05], [-.95, 1.0, -1.3], 31); focus = 2.4; break;
    case 'donus': cam = C([1.25, 1.25, 2.75], [1.15, 1.22, 2.45], [1.15, .95, -.9], 34); focus = 3.0; break;
    default: cam = C([1.0, 1.1, 1.35], [.9, 1.08, 1.05], [.95, 1.0, -1.1], 31); focus = 2.4;
  }
  if (v === 'dongu') {          // döngü: kamera 'seker' planının ilk pozuna gelir ve orada durur (sonraki kare filmin ilk karesi)
    const q = smoother(clamp01(tl / info.dur));
    cam = { pos: [.15, 1.38, 2.7].map((x, i) => lerp(x, [-.55, 1.2, 1.0][i], q)), look: [-.15, .98, -1.1].map((x, i) => lerp(x, [-.58, .86, -1.0][i], q)), fov: lerp(35, 30, q) };
    focus = lerp(3.6, 1.6, q);
  }
  setCam(ctx.cam, cam);
  if (v === 'dongu') { const q = smoother(clamp01(tl / info.dur));
    return { bg: '#0b0806', focus, coc: lerp(7, 9, q), range: lerp(2.0, .7, q), nearK: 1.5, bloom: .75, bloomAt: .95, vignette: .5, vigSize: .95,
      sat: 1.06, contrast: 1.05, grain: .02, lift: [.012, .01, .016] }; }
  const close = v === 'seker' || v === 'tuz3' || v === 'ray';
  return { bg: '#0b0806', focus, coc: close ? 9 : 7, range: close ? .7 : 2.0, nearK: 1.5, bloom: .75, bloomAt: .95, vignette: .5, vigSize: .95,
    sat: 1.06, contrast: 1.05, grain: .02, lift: [.012, .01, .016] };
}

export function overlay(g, tl, ctx, info) {
  if (info.v === 'genis') hangTag(g, 'İLK GÜN: AŞÇI', 1540, 190, { w: 440, h: 130, ax: 1580, ay: -10, rot: .05 });
  if (info.v === 'ikili') {
    nameLabel(g, 'Atakan', 'YENİ AŞÇI · 1. GÜN', 110, 840, tl - .3, { side: 'left' });
    if (tl > .9) nameLabel(g, 'Kıdemli Ferhat', 'USTA · 20 YIL', 1300, 840, tl - .9, { side: 'right' });
  }
  if (info.v === 'garson') nameLabel(g, 'Garson', 'MASA 4’E SERVİS', globalThis.__VIEW ? Math.min(1320, globalThis.__VIEW.x1 - 430) : 1320, 860, tl - .4, { side: 'right' });
}

export const CUES = info => {
  const r = a => +(a - info.t0).toFixed(2);
  switch (info.v) {
    case 'seker': return [{ t: 0, k: 'cizirti', dur: 3.9 }, { t: r(T.sugar[0] + .2), k: 'serpme' }, { t: r(T.sugar[0] + 1.1), k: 'serpme', g: .7 }, { t: .2, k: 'parilti' }];
    case 'genis': return [{ t: 0, k: 'kalabalik', dur: 3.0, g: .8 }, { t: 0, k: 'cizirti', dur: 3.0, g: .7 }];
    case 'ray': return [{ t: .2, k: 'kagit' }, { t: 1.2, k: 'kagit' }, { t: 1.8, k: 'saat' }, { t: 2.3, k: 'saat' }];
    case 'ikili': return [{ t: 0, k: 'cizirti', dur: 4.2, g: .5 }, { t: r(T.drop + .3), k: 'tangir' }, { t: r(T.laugh + .2), k: 'gulus' }];
    case 'ferhat': return [{ t: 0, k: 'cizirti', dur: 5.6, g: .4 }];
    case 'atakan': return [{ t: 0, k: 'cizirti', dur: 3.4, g: .6 }];
    case 'tuz': return [{ t: 0, k: 'cizirti', dur: 4.6, g: .5 }, { t: r(T.throw1[0] + .45), k: 'serpme' }, { t: r(T.throw2[0] + .45), k: 'serpme' }];
    case 'garson': return [{ t: .2, k: 'adim' }, { t: .6, k: 'adim' }, { t: 1.0, k: 'adim' }, { t: r(T.pick), k: 'tangir' }, { t: r(T.gOut[0] + .3), k: 'adim' }, { t: r(T.gOut[0] + .8), k: 'adim' }, { t: r(T.gOut[1] - .2), k: 'kapi' }];
    case 'tuz3': return [{ t: r(T.throw3[0] + .4), k: 'serpme', g: 1.8 }, { t: r(T.throw3[0] + .6), k: 'serpme', g: 1.4 }, { t: 3.0, k: 'sonme' }];
    case 'okudu': return [{ t: .3, k: 'kagit' }, { t: r(T.nod), k: 'tik' }];
    case 'donus': return [{ t: .1, k: 'kapi' }, { t: .4, k: 'adim' }, { t: .8, k: 'adim' }, { t: 1.2, k: 'adim' }, { t: r(T.give[0] + .2), k: 'kagit' }];
    case 'dongu': return [{ t: .5, k: 'cizirti', dur: 2.45, g: .8 }];
    case 'final': return [{ t: r(T.G02[1] - .25), k: 'davul' }, { t: r(T.shDrop + .28), k: 'tangir' }, { t: r(T.shDrop + .4), k: 'gulus' }];
  }
  return [];
};
