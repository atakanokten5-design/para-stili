// kogus.js : sabah içtiması, koğuşun önü. Tek sıcak ışık: asılı ampul. Kahraman nesne: çavuşun elindeki liste (pano).
// Sırada dört er: Er 1, Acemi Er Kemal, Kıdemli Er Murat, Er 2. Çavuş sağdan gelir.
// Bütün oyunculuk MUTLAK film zamanına (info.t) bağlı; değişkenler (v) yalnız kamerayı seçer.
// Dünya: zemin y 0, arka duvar z -2.4. Sıra z -1.2; çavuş z -.3.
import { card, lerp, smoother, clamp01, ramp } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, nameLabel, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';

const WARM = '255,184,96';
const UNI = (c, extra = {}) => ({ skin: '#f6e6d6', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'kep', col: c[0] }, collar: 'shirt', shirt: c[1],
  coat: c[2], pants: c[3], shoes: '#141210', brows: 'flat', ...extra });
const KEMAL = UNI(['#62623f', '#70704c', '#636341', '#4c4c30'], { skin: '#f8eadc', hair: { style: 'short', col: '#4a3424' }, brows: 'up', cheeks: .14 });
const MURAT = UNI(['#5a5a3a', '#6a6a48', '#5c5c3c', '#48482e'], { brows: 'sly', bodyW: 1.08 });
const CAVUS = UNI(['#3e3e28', '#5a5a3c', '#46462c', '#38382a'], { skin: '#f1dcc6', moustache: '#2a1c14', bodyW: 1.15, cheeks: .08 });
const ER1 = UNI(['#5e5e3c', '#6c6c4a', '#5e5e3e', '#4a4a30'], { skin: '#f4e2d0', hair: { style: 'short', col: '#3a2a20' } });
const ER2 = UNI(['#60603e', '#6e6e4c', '#606040', '#4a4a30'], { skin: '#f0dcc8', hair: { style: 'short', col: '#1e1612' }, cheeks: .1 });

const HK = 1.7, HM = 1.78, HC = 1.84, HE = 1.72;
const ZL = -1.2, PK = [-.85, 0, ZL], PE1 = [-1.95, 0, -1.3], PE2 = [1.35, 0, -1.3], ZC = -.3;
const BULB = [-.3, 2.35, -1.55];
let kemal, murat, cavus, er1, er2, listHalo;

// zamanlar (mutlak sn, ses kelime zamanlarından)
const T = {
  cIn: [7.3, 9.7], C01: [10.75, 14.7], M01: [15.0, 17.8], step: [19.7, 20.9], M02: [21.45, 23.9], C02: [24.1, 26.6], K01: [26.8, 29.4],
  laugh: [29.6, 31.5], wink: 37.0, C03: [46.15, 51.1], cMove: [46.3, 47.7], drop: 47.3, roll: 49.0, C04: [51.4, 55.55], izin: 53.0,
};
const bl = (t, s) => blink(t + 200, s);       // döngüde (t < 0) de çalışsın
const inW = (t, w) => t >= w[0] && t <= w[1];

const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };
const mk = (key, f) => { f.key = key; return f; };

// ---------------------------------------------------------------- duvar ve ranzalar
function wallPaint(g, w, h) {
  paperTex(g, w, h, { seed: 21, base: '#3a3c28', edge: .8, stains: 16 });
  g.fillStyle = 'rgba(30,32,20,.85)'; g.fillRect(0, h * .7, w, h * .3);
  g.fillStyle = 'rgba(200,190,150,.25)'; g.fillRect(0, h * .69, w, h * .012);
  const X = x => (x + 6) / 12 * w, Y = y => (1 - y / 4.6) * h, u = w / 12;
  pool(g, w, h, X(-.3), Y(2.1), u * 2.8, .55);
  // şafak takvimi
  g.save(); g.translate(X(-3.0), Y(1.95)); g.rotate(.025);
  g.beginPath(); g.rect(-u * .55, -u * .62, u * 1.1, u * 1.22); g.fillStyle = '#e8dec4'; g.fill(); ink(g, u * .012);
  g.fillStyle = '#a8231d'; g.font = `700 ${u * .2}px ${FONTS.card}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ŞAFAK', 0, -u * .46);
  g.strokeStyle = 'rgba(40,30,20,.75)'; g.lineWidth = u * .009;
  for (let r = 0; r < 6; r++) for (let c = 0; c < 7; c++) {
    const cx = -u * .42 + c * u * .14, cy = -u * .25 + r * u * .14;
    g.strokeRect(cx - u * .05, cy - u * .05, u * .1, u * .1);
    if (r * 7 + c < 3) { g.beginPath(); g.moveTo(cx - u * .04, cy - u * .04); g.lineTo(cx + u * .04, cy + u * .04); g.moveTo(cx + u * .04, cy - u * .04); g.lineTo(cx - u * .04, cy + u * .04); g.strokeStyle = '#a8231d'; g.stroke(); g.strokeStyle = 'rgba(40,30,20,.75)'; }
  }
  g.restore();
  // pano: "İÇTİMA 07.00"
  g.save(); g.translate(X(2.6), Y(2.0)); g.rotate(-.02);
  g.beginPath(); g.rect(-u * .45, -u * .3, u * .9, u * .6); g.fillStyle = '#5a3e26'; g.fill(); ink(g, u * .012);
  g.beginPath(); g.rect(-u * .38, -u * .23, u * .76, u * .46); g.fillStyle = '#d8cfb4'; g.fill(); ink(g, u * .008);
  g.fillStyle = '#2a1a10'; g.font = `700 ${u * .09}px ${FONTS.ink}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('İÇTİMA', 0, -u * .1); g.font = `700 ${u * .13}px ${FONTS.ui}`; g.fillStyle = '#a8231d'; g.fillText('07.00', 0, u * .07);
  g.restore();
  // pencere (sabah)
  const wx0 = X(4.0), wx1 = X(5.1), wy0 = Y(2.6), wy1 = Y(1.5);
  g.fillStyle = '#c8d4d8'; g.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0); pool(g, w, h, (wx0 + wx1) / 2, wy0, u * .7, .35, '235,240,255');
  g.beginPath(); g.rect(wx0, wy0, wx1 - wx0, wy1 - wy0); ink(g, u * .03);
  g.beginPath(); g.moveTo((wx0 + wx1) / 2, wy0); g.lineTo((wx0 + wx1) / 2, wy1); g.moveTo(wx0, (wy0 + wy1) / 2); g.lineTo(wx1, (wy0 + wy1) / 2); ink(g, u * .02);
}
function bunkPaint(g, w, h) {
  const p = w * .06;
  g.strokeStyle = '#2a2c30'; g.lineWidth = p * .5; g.lineCap = 'round';
  for (const x of [p, w - p]) { g.beginPath(); g.moveTo(x, h * .02); g.lineTo(x, h); g.stroke(); }
  for (const y of [h * .3, h * .72]) {
    g.beginPath(); g.rect(p, y - h * .09, w - 2 * p, h * .09); g.fillStyle = '#5a5e64'; g.fill(); ink(g, p * .2);
    g.beginPath(); g.rect(p * 1.2, y - h * .16, w * .22, h * .07); g.fillStyle = '#e8e2d2'; g.fill(); ink(g, p * .15);
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(p, y, w - 2 * p, h * .015);
  }
  g.strokeStyle = '#2a2c30'; g.lineWidth = p * .35; for (const y of [h * .3, h * .72]) { g.beginPath(); g.moveTo(p, y); g.lineTo(w - p, y); g.stroke(); }
}

// ---------------------------------------------------------------- eldeki nesneler (kukla birimi)
const clipboard = mk('pano', (g, x, y) => {
  g.save(); g.translate(x + .15, y - .55); g.rotate(-.12);
  g.beginPath(); g.roundRect(-.5, -.68, 1.0, 1.36, .06); g.fillStyle = '#8a5a30'; g.fill(); ink(g, .05);
  g.beginPath(); g.rect(-.42, -.56, .84, 1.16); g.fillStyle = '#fbf6e6'; g.fill(); ink(g, .03);
  g.beginPath(); g.roundRect(-.2, -.74, .4, .16, .04); g.fillStyle = '#9aa0a6'; g.fill(); ink(g, .035);
  g.strokeStyle = 'rgba(40,28,18,.65)'; g.lineWidth = .035;
  for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(-.32, -.35 + i * .2); g.lineTo(.32 - (i % 2) * .1, -.35 + i * .2); g.stroke(); }
  g.restore();
});
const roller = mk('rulo', (g, x, y) => {
  g.save(); g.translate(x, y);
  g.beginPath(); g.moveTo(0, .1); g.lineTo(.05, -2.1); ink(g, .09);
  g.beginPath(); g.moveTo(.05, -2.1); g.lineTo(.35, -2.1); g.lineTo(.35, -2.35); ink(g, .06);
  g.beginPath(); g.roundRect(-.3, -2.7, 1.1, .34, .1); g.fillStyle = '#c8a878'; g.fill(); ink(g, .05);
  g.beginPath(); g.rect(-.4, .05, .2, .5); g.restore();
});
const cupHand = mk('fisilti', (g, x, y) => {
  g.strokeStyle = PAL.ink; g.lineWidth = .065; g.lineCap = 'round';
  g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x - .2, y - .3, x - .05, y - .5); g.stroke();
});

// ---------------------------------------------------------------- oyunculuk
const base = (t, seed, side = 1) => ({ look: [0, 0], blink: bl(t, seed), smile: .1, light: { side, col: WARM, k: .7 }, bob: .008 * Math.sin(t * 1.5 + seed),
  handL: [-.95, -1.25], handR: [.95, -1.25] });

function cavusPos(t) {
  if (t < T.cIn[0]) return [3.6, ZC];
  if (t < T.cIn[1]) return [lerp(3.4, 1.95, smoother(ramp(t, ...T.cIn))), ZC];
  if (t < T.cMove[0]) return [1.95, ZC];
  const k = smoother(ramp(t, ...T.cMove)); return [lerp(1.95, 1.2, k), lerp(ZC, -.2, k)];
}
function actCavus(t) {
  const p = base(t, 5, -1); p.brow = .05; p.smile = -.05; p.look = [-.6, 0];
  p.handL = [-1.15, -2.3]; p.holdL = clipboard;
  if (inW(t, T.cIn) || inW(t, T.cMove)) { p.walk = t * 9; p.bob = .035 * Math.abs(Math.sin(t * 9)); }
  p.mouth = Math.max(talk(t, ...T.C01, 3), talk(t, ...T.C02, 5), talk(t, ...T.C03, 7), talk(t, ...T.C04, 9));
  if (inW(t, T.C01)) { p.handR = [1.4, -4.2 + .15 * Math.sin(t * 5)]; p.brow = .25; }
  if (t >= T.C02[0] && t < T.C02[0] + 1.0) p.look = [-.3, 0];             // "Aferin" (Murat'a)
  if (t >= T.C02[0] + 1.0 && t < T.K01[1] + .3) p.look = [-1, .05];        // "Kemal..."
  if (t > 30 && t < 46) { p.look = [-.8, .2]; p.handR = [.5, -3.2]; }    // listeye bakar
  if (inW(t, T.C03)) { p.look = [-.9, 0]; p.smile = .15; }
  if (t >= T.roll - .6 && t < T.roll + .4) p.handR = [-1.2, -3.4];        // ruloyu uzatır
  if (t >= T.C04[0]) { p.look = [-1, .05]; p.smile = t > T.izin ? .35 : 0; }
  return p;
}
function actKemal(t) {
  const p = base(t, 2); p.smile = .15; p.look = [.05, 0];
  if (inW(t, T.M01)) { p.look = [.25, 0]; }
  if (t > T.step[0] && t < 24.0) p.look = [.6, .1];
  if (inW(t, T.C02)) p.look = [.9, 0];
  if (inW(t, T.K01)) { p.look = [.8, 0]; p.mouth = talk(t, ...T.K01, 4); p.smile = .2; }
  if (t > T.K01[1] && t < 31.6) p.look = [.4, 0];
  if (t >= 31.6 && t < 46) { p.look = [0, 0]; p.smile = .25; if (t > T.wink && t < T.wink + .9) { p.eyes = 'happy'; p.smile = .5; } }
  if (t >= 46 && t < T.C04[0]) { p.look = [.7, 0]; p.smile = .2; }
  if (t >= T.izin) {                                                     // izinli: selam ve gülümseme
    const s = smoother(ramp(t, T.izin + .2, T.izin + .55));
    p.eyes = 'happy'; p.smile = .7; p.handR = [lerp(.95, .7, s), lerp(-1.25, -5.0, s)]; p.look = [0, 0];
  }
  return p;
}
function muratZ(t) { return lerp(ZL, -.6, smoother(ramp(t, ...T.step))); }
function actMurat(t) {
  const p = base(t, 7); p.smile = .45; p.brow = -.15; p.look = [-.2, 0];
  if (inW(t, [T.M01[0] - .2, T.M01[1] + .1])) {
    p.look = [-1, 0]; p.lean = -.1; p.handL = [-.55, -3.9]; p.holdL = cupHand; p.mouth = .2 + .5 * talk(t, ...T.M01, 2); p.smile = .6;
  }
  if (t > T.M01[1] && t < T.step[0]) { p.look = [-.7, 0]; p.smile = .55; }
  if (inW(t, T.step)) { p.walk = t * 9; p.bob = .035 * Math.abs(Math.sin(t * 9)); p.look = [.4, 0]; p.smile = .7; }
  if (t >= T.step[1] && t < 24.0) {                                       // selam, gururla
    const s = smoother(ramp(t, T.step[1], T.step[1] + .35));
    p.handR = [lerp(.95, .7, s), lerp(-1.25, -5.0, s)]; p.look = [.6, -.05]; p.smile = .75; p.brow = .2;
    p.mouth = talk(t, ...T.M02, 6);
  }
  if (t >= 24.0 && t < T.laugh[0]) { p.look = [-.6, 0]; p.smile = .7; p.brow = -.25; }
  if (inW(t, T.laugh)) { const lk = Math.sin(t * 22); p.eyes = 'happy'; p.smile = .9; p.mouth = .45 + .35 * lk; p.bob = .045 * lk; p.lean = -.05; p.handR = [1.2, -2.4]; }
  if (t > T.laugh[1] && t < 46) { p.look = [-.4, 0]; p.smile = .6; p.brow = -.2; }
  if (t >= 46) {
    const d = smoother(ramp(t, T.drop, T.drop + .4));
    p.look = [.7, 0]; p.smile = lerp(.6, -.55, d); p.brow = lerp(-.2, .9, d); p.wide = d > .5; p.mouth = d * (.15 + .05 * Math.sin(t * 9));
    if (t >= T.roll) { p.handR = [1.25, -3.3]; p.holdR = roller; }
    if (t >= T.izin) { const trem = Math.sin(t * 47) * .012; p.look = [-.9, 0]; p.bob = trem; p.lean = trem * .5; p.blink = 0; p.mouth = .3; }
  }
  return p;
}
function actEr(t, seed, side) {
  const p = base(t, seed, side); p.smile = .1;
  if (inW(t, T.laugh)) { p.eyes = 'happy'; p.smile = .5; }
  if (t > T.izin) { p.look = [side > 0 ? .8 : -.8, 0]; p.smile = .3; p.wide = true; }
  return p;
}

// ---------------------------------------------------------------- kur
export async function setup(ctx, G) {
  card(G, 12, 4.6, wallPaint, { pos: [0, 2.3, -2.4], px: 260, order: 1 });
  card(G, 12, 7, (g, w, h) => { woodTex(g, w, h, { seed: 31, base: '#3a2a1c', planks: 14 }); pool(g, w, h, w * .47, h * .3, w * .3, .35); },
    { pos: [0, 0, .5], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  card(G, 2.2, 1.9, bunkPaint, { pos: [-3.7, .95, -2.05], px: 300, order: 3 });
  card(G, 2.2, 1.9, bunkPaint, { pos: [3.4, .95, -2.05], px: 300, order: 3 });
  er1 = kuklaCard(G, ER1, { h: HE, pos: PE1, order: 18, px: 640 });
  er2 = kuklaCard(G, ER2, { h: HE, pos: PE2, order: 18, px: 640 });
  kemal = kuklaCard(G, KEMAL, { h: HK, pos: PK, order: 20, px: 820, wide: 1.2 });
  murat = kuklaCard(G, MURAT, { h: HM, pos: [.25, 0, ZL], order: 21, px: 820, wide: 1.25 });
  cavus = kuklaCard(G, CAVUS, { h: HC, pos: [3.6, 0, ZC], order: 30, px: 820, wide: 1.3 });
  listHalo = card(G, .9, .9, (g, w, h) => glowTex(g, w, h, '255,200,120', .12), { pos: [0, 0, 0], add: true, order: 31 });
  // asılı ampul
  card(G, .012, 1.4, (g, w, h) => { g.fillStyle = '#111'; g.fillRect(0, 0, w, h); }, { pos: [BULB[0], BULB[1] + .75, BULB[2]], px: 200, order: 5 });
  card(G, .28, .14, (g, w, h) => { g.beginPath(); g.moveTo(w * .1, h); g.lineTo(w * .3, 0); g.lineTo(w * .7, 0); g.lineTo(w * .9, h); g.closePath(); g.fillStyle = '#3a3a34'; g.fill(); ink(g, w * .03); },
    { pos: [BULB[0], BULB[1] + .1, BULB[2]], px: 300, order: 6 });
  const bulb = card(G, .1, .12, (g, w, h) => { g.beginPath(); g.ellipse(w / 2, h * .55, w * .45, h * .42, 0, 0, 7); g.fillStyle = '#fff1c8'; g.fill(); }, { pos: BULB, px: 200, order: 7 });
  bulb.material.color.setScalar(1.8);
  card(G, 2.8, 2.8, (g, w, h) => glowTex(g, w, h, '255,180,90', .08), { pos: [BULB[0], BULB[1], BULB[2] + .05], add: true, order: 8 });
}

// ---------------------------------------------------------------- kare
const glide = x => .25 * x + .75 * smoother(x);
const hw = (pos, h, hand) => { const R = h / 7.2; return [pos[0] + hand[0] * R, pos[1] - hand[1] * R, pos[2] + .02]; };
export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, k = glide(clamp01(tl / info.dur));
  kemal.setPose(actKemal(t)); murat.setPose(actMurat(t)); er1.setPose(actEr(t, 3, 1)); er2.setPose(actEr(t, 9, -1));
  const pc = actCavus(t); cavus.setPose(pc);
  const [cx, cz] = cavusPos(t); cavus.position.x = cx; cavus.position.z = cz; cavus.visible = cx < 3.3;
  murat.position.z = muratZ(t);
  const lp = hw([cx, 0, cz], HC, [pc.handL[0] + .15, pc.handL[1] - .55]);
  listHalo.position.set(lp[0], lp[1], lp[2] + .02); listHalo.visible = cavus.visible;
  listHalo.material.opacity = .28 + .05 * Math.sin(t * 4.3);

  let cam, focus = 3, coc = 7, range = 2.0;
  const C = (p0, p1, look, fov) => ({ pos: p0.map((x, i) => lerp(x, p1[i], k)), look, fov });
  const A0 = [-.75, 1.38, 1.7], AL = [-.85, 1.15, -1.2];
  switch (v) {
    case 'acilis': cam = C(A0, [-.8, 1.33, 1.25], AL, 34); focus = 2.9; break;
    case 'genis': cam = C([.4, 1.55, 5.2], [.3, 1.5, 4.6], [.3, 1.0, -1.2], 38); focus = 5.6; break;
    case 'cavus': case 'cavus2': cam = C([1.35, 1.38, 1.6], [1.42, 1.35, 1.35], [1.95, 1.22, -.3], 32); focus = 1.8; break;
    case 'ikili': cam = C([-.3, 1.35, 2.2], [-.3, 1.32, 1.85], [-.3, 1.1, -1.2], 34); focus = 3.2; break;
    case 'murat': cam = C([.5, 1.35, 2.2], [.45, 1.32, 1.8], [.25, 1.12, -.9], 34); focus = 2.7; break;
    case 'kemal': cam = C([-.85, 1.32, .95], [-.85, 1.3, .7], [-.85, 1.22, -1.2], 30); focus = 2.0; coc = 8; range = 1.0; break;
    case 'gulus': cam = C([.3, 1.32, 1.2], [.25, 1.3, .95], [.25, 1.2, -.6], 32); focus = 1.6; coc = 8; range = 1.0; break;
    case 'kemal2': cam = C([-.8, 1.34, 1.25], [-.85, 1.3, .75], [-.85, 1.2, -1.2], 30); focus = 2.2; coc = 8; range = 1.0; break;
    case 'rulo': cam = C([.9, 1.36, 2.1], [.8, 1.33, 1.7], [.65, 1.1, -.5], 34); focus = 2.3; break;
    case 'final': cam = C([.2, 1.42, 3.4], [.15, 1.38, 3.0], [.15, 1.02, -.9], 36); focus = 3.9; break;
    case 'dongu': {                                                         // açılış planının ilk pozuna gelir ve durur
      const q = smoother(clamp01(tl / info.dur));
      cam = { pos: [.2, 1.45, 3.2].map((x, i) => lerp(x, A0[i], q)), look: [.15, 1.05, -.9].map((x, i) => lerp(x, AL[i], q)), fov: lerp(36, 34, q) };
      focus = lerp(3.9, 2.9, q); break;
    }
  }
  cam.pos[1] -= .16; cam.look = [cam.look[0], cam.look[1] - .14, cam.look[2]];
  setCam(ctx.cam, cam);
  return { bg: '#07050a', focus, coc, range, nearK: 1.5, bloom: .7, bloomAt: .95, vignette: .5, vigSize: .95, sat: 1.04, contrast: 1.05, grain: .02,
    lift: [.008, .01, .02] };
}

export function overlay(g, tl, ctx, info) {
  if (info.v === 'genis') hangTag(g, 'SABAH İÇTİMASI', 1500, 190, { w: 470, h: 130, ax: 1560, ay: -10, rot: .05 });
  if (info.v === 'ikili') {
    nameLabel(g, 'Kemal', 'ACEMİ ER · 1. GÜN', 110, 860, tl - .3, { side: 'left' });
    if (tl > .9) nameLabel(g, 'Murat', 'KIDEMLİ ER', 1340, 860, tl - .9, { side: 'right' });
  }
  if (info.v === 'cavus') nameLabel(g, 'Çavuş', 'ELİNDE LİSTE', 1300, 860, tl - .4, { side: 'right' });
}

export const CUES = info => {
  const r = a => +(a - info.t0).toFixed(2);
  switch (info.v) {
    case 'genis': return [{ t: r(T.cIn[0] + .2), k: 'adim' }, { t: r(T.cIn[0] + .8), k: 'adim' }, { t: r(T.cIn[0] + 1.4), k: 'adim' }, { t: r(T.cIn[1] - .2), k: 'adim' }];
    case 'murat': return [{ t: r(T.step[0] + .2), k: 'adim' }, { t: r(T.step[0] + .75), k: 'adim' }, { t: r(T.step[1] + .1), k: 'tik' }];
    case 'gulus': return [{ t: .15, k: 'gulus' }];
    case 'kemal2': return [{ t: r(T.wink), k: 'parilti' }];
    case 'rulo': return [{ t: r(T.drop), k: 'sonme' }, { t: r(T.roll), k: 'kagit' }];
    case 'final': return [{ t: r(T.izin - .25), k: 'davul' }, { t: r(T.izin + .5), k: 'gulus' }];
  }
  return [];
};
