// safak.js : channel art for "Şafak Sayar". A barracks dormitory corner at night: olive wall, a bunk bed, the hand-made
// şafak calendar (days crossed out), one hanging bulb. Kıdemli Er Murat grins with a glowing glass of tea (the hero);
// Acemi Er Kemal next to him, wide-eyed. Stills only.
//   'banner'  wide: the two left of centre, title on the right (inside YouTube's 1546 x 423 safe area of 2560 x 1440)
//   'avatar'  Murat's face and cap, centred for a round crop
// World: floor y 0, back wall z -2.4. Kemal at x -.55, Murat at x .25, both z -.6.
import { card, lerp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, setCam } from '/engine/src/kit.js';
import { kuklaCard } from '/engine/src/kukla.js';

const WARM = '255,182,90';
const MURAT = { skin: '#f6e6d6', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'kep', col: '#5a5a3a' }, collar: 'shirt', shirt: '#6a6a48',
  coat: '#5c5c3c', pants: '#48482e', shoes: '#141210', brows: 'flat' };
const KEMAL = { skin: '#f8eadc', hair: { style: 'short', col: '#4a3424' }, hat: { style: 'kep', col: '#62623f' }, collar: 'shirt', shirt: '#70704c',
  coat: '#636341', pants: '#4c4c30', shoes: '#141210', brows: 'up', cheeks: .14 };
const BULB = [.0, 2.05, -.5];
let murat, kemal;

const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

function wallPaint(g, w, h) {
  paperTex(g, w, h, { seed: 21, base: '#3a3c28', edge: .8, stains: 16 });
  g.fillStyle = 'rgba(30,32,20,.85)'; g.fillRect(0, h * .7, w, h * .3);          // darker lower paint
  g.fillStyle = 'rgba(200,190,150,.25)'; g.fillRect(0, h * .69, w, h * .012);
  pool(g, w, h, w * .5, h * .4, w * .32, .55);
  const X = x => (x + 6) / 12 * w, Y = y => (1 - y / 4.6) * h, u = w / 12;
  // the şafak calendar, hand-made on a sheet: big header, a grid of crossed days, one left
  g.save(); g.translate(X(-2.15), Y(1.95)); g.rotate(.025);
  g.beginPath(); g.rect(-u * .55, -u * .62, u * 1.1, u * 1.22); g.fillStyle = '#e8dec4'; g.fill(); ink(g, u * .012);
  g.fillStyle = '#a8231d'; g.font = `700 ${u * .2}px ${FONTS.card}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ŞAFAK', 0, -u * .46);
  g.strokeStyle = 'rgba(40,30,20,.75)'; g.lineWidth = u * .009;
  for (let r = 0; r < 6; r++) for (let c = 0; c < 7; c++) {
    const cx = -u * .42 + c * u * .14, cy = -u * .25 + r * u * .14;
    g.strokeRect(cx - u * .05, cy - u * .05, u * .1, u * .1);
    if (r * 7 + c < 41) { g.beginPath(); g.moveTo(cx - u * .04, cy - u * .04); g.lineTo(cx + u * .04, cy + u * .04); g.moveTo(cx + u * .04, cy - u * .04); g.lineTo(cx - u * .04, cy + u * .04); g.strokeStyle = '#a8231d'; g.stroke(); g.strokeStyle = 'rgba(40,30,20,.75)'; }
    else { g.fillStyle = '#2a1a10'; g.font = `700 ${u * .08}px ${FONTS.ink}`; g.fillText('1', cx, cy); }
  }
  g.restore();
  // a small framed note on the left wall
  g.save(); g.translate(X(3.4), Y(1.95)); g.rotate(-.03);
  g.beginPath(); g.rect(-u * .3, -u * .2, u * .6, u * .4); g.fillStyle = '#d8cfb4'; g.fill(); ink(g, u * .01);
  g.fillStyle = '#2a1a10'; g.font = `700 ${u * .07}px ${FONTS.ink}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('NÖBET', 0, -u * .08); g.font = `400 ${u * .05}px ${FONTS.ink}`; g.fillText('02.00 – 04.00', 0, u * .04); g.fillText('Er Kemal', 0, u * .12);
  g.restore();
}
// a steel bunk bed seen from the side, painted flat (two mattresses, grey blankets)
function bunkPaint(g, w, h) {
  const p = w * .06;
  g.strokeStyle = '#2a2c30'; g.lineWidth = p * .5; g.lineCap = 'round';
  for (const x of [p, w - p]) { g.beginPath(); g.moveTo(x, h * .02); g.lineTo(x, h); g.stroke(); }
  for (const y of [h * .3, h * .72]) {
    g.beginPath(); g.rect(p, y - h * .09, w - 2 * p, h * .09); g.fillStyle = '#5a5e64'; g.fill(); ink(g, p * .2);
    g.beginPath(); g.rect(p * 1.2, y - h * .16, w * .22, h * .07); g.fillStyle = '#e8e2d2'; g.fill(); ink(g, p * .15);    // pillow
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(p, y, w - 2 * p, h * .015);
  }
  g.strokeStyle = '#2a2c30'; g.lineWidth = p * .35; for (const y of [h * .3, h * .72]) { g.beginPath(); g.moveTo(p, y); g.lineTo(w - p, y); g.stroke(); }
}
// tea glass held up in the hand (R units)
const teaInHand = (() => { const f = (g, x, y) => {
  g.save(); g.translate(x, y - .5);
  g.beginPath(); g.moveTo(-.28, -.45); g.quadraticCurveTo(-.12, -.05, -.24, .45); g.lineTo(.24, .45); g.quadraticCurveTo(.12, -.05, .28, -.45); g.closePath();
  const tg = g.createLinearGradient(0, -.3, 0, .45); tg.addColorStop(0, '#ffe2a0'); tg.addColorStop(1, '#b0501c'); g.fillStyle = tg; g.fill();
  g.lineWidth = .06; g.strokeStyle = PAL.ink; g.stroke(); g.restore();
}; f.key = 'tea'; return f; })();

let teaHalo;
export async function setup(ctx, G) {
  card(G, 12, 4.6, wallPaint, { pos: [0, 2.3, -2.4], px: 260, order: 1 });
  card(G, 12, 6, (g, w, h) => {
    woodTex(g, w, h, { seed: 31, base: '#3a2a1c', planks: 14 }); pool(g, w, h, w * .5, h * .35, w * .3, .35);
  }, { pos: [0, 0, .5], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  card(G, 2.2, 1.9, bunkPaint, { pos: [-3.6, .95, -2.0], px: 300, order: 3 });
  card(G, 2.2, 1.9, bunkPaint, { pos: [4.2, .95, -2.0], px: 300, order: 3 });
  kemal = kuklaCard(G, KEMAL, { h: 1.7, pos: [-.4, 0, -.75], order: 20, px: 900 });
  murat = kuklaCard(G, MURAT, { h: 1.78, pos: [.25, 0, -.6], order: 21, px: 900 });
  teaHalo = card(G, .8, .8, (g, w, h) => glowTex(g, w, h, '255,170,70', .14), { pos: [.55, .95, -.5], add: true, order: 26 });
  // hanging bulb
  card(G, .012, 1.4, (g, w, h) => { g.fillStyle = '#111'; g.fillRect(0, 0, w, h); }, { pos: [BULB[0], BULB[1] + .75, BULB[2]], px: 200, order: 5 });
  card(G, .28, .14, (g, w, h) => { g.beginPath(); g.moveTo(w * .1, h); g.lineTo(w * .3, 0); g.lineTo(w * .7, 0); g.lineTo(w * .9, h); g.closePath(); g.fillStyle = '#3a3a34'; g.fill(); ink(g, w * .03); },
    { pos: [BULB[0], BULB[1] + .1, BULB[2]], px: 300, order: 6 });
  const bulb = card(G, .1, .12, (g, w, h) => { g.beginPath(); g.ellipse(w / 2, h * .55, w * .45, h * .42, 0, 0, 7); g.fillStyle = '#fff1c8'; g.fill(); }, { pos: BULB, px: 200, order: 7 });
  bulb.material.color.setScalar(1.8);
  card(G, 2.6, 2.6, (g, w, h) => glowTex(g, w, h, '255,180,90', .08), { pos: [BULB[0], BULB[1], BULB[2] + .05], add: true, order: 8 });
}

export function frame(tl, ctx, G, info) {
  murat.setPose({ mouth: .25, look: [.1, -.05], blink: 0, smile: .8, brow: .1, handR: [1.5, -3.1], holdR: teaInHand, handL: [-.95, -1.25],
    lean: -.03, light: { side: -1, col: WARM, k: .7 } });
  kemal.setPose({ mouth: .15, look: [.45, -.1], blink: 0, smile: -.15, brow: .8, wide: true, handL: [-.95, -1.3], handR: [.9, -1.3],
    lean: .04, light: { side: 1, col: WARM, k: .7 } });
  let cam, focus;
  if (info.v === 'banner') { cam = { pos: [.56, 1.2, 4.0], look: [.56, 1.06, -1], fov: 30 }; focus = 4.6; }
  else { cam = { pos: [.25, 1.15, 1.25], look: [.25, 1.08, -.6], fov: 30 }; focus = 1.45; }
  setCam(ctx.cam, cam);
  return { bg: '#07050a', focus, coc: 5, range: 2.0, nearK: 1.5, bloom: .7, bloomAt: .95, vignette: .55, vigSize: .95,
    sat: 1.05, contrast: 1.06, grain: .02, lift: [.008, .01, .022] };
}

export function overlay(g, tl, ctx, info) {
  if (info.v !== 'banner') return;
  g.save(); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 24; g.shadowOffsetY = 6;
  g.font = `700 98px ${FONTS.card}`; g.fillStyle = PAL.cream; g.fillText('Şafak Sayar', 1205, 505);
  const w = g.measureText('Şafak Sayar').width; g.shadowColor = 'transparent';
  g.strokeStyle = PAL.amber; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(1205 - w * .42, 585); g.bezierCurveTo(1205 - w * .1, 577, 1205 + w * .15, 593, 1205 + w * .42, 581); g.stroke();
  g.font = `700 30px ${FONTS.ui}`; g.letterSpacing = '8px'; g.fillStyle = PAL.amber; g.fillText('ASKERLİK HÂLLERİ', 1205, 638);
  g.restore();
}
