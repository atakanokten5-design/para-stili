// gumruk : the customs skit, Changi-style arrivals hall, 1992 (a dramatisation, KAYNAKLAR.md). Bright, cool light.
//   'skec'   two-shot: the officer taps the closed suitcase: "Bavulda ne var?" The traveller: "Sadece kıyafet."  (K01, K02)
//   'skec2'  closer: the officer opens the lid, gum packs spill over the table; "Ve... biraz nane."                (K03)
// World: floor y 0, back wall z -3, table top y .8 from z -.95 to -.35, officer behind it at z -1.3, traveller at z -.1.
// Mouths follow the real line starts in story.js (LINES), with a length estimated from the text.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, paperTex, nameLabel, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink, OUT } from '/engine/src/kukla.js';
import { KADRO, gumPack, packPile, ink, holdCase } from './_kadro.js';
import { LINES, ZAMAN } from '../story.js';

const COOL = '226,240,255', TOP = .7;
const PLAN = { K01: [23.2, .92], K02: [25.0, 1.26], K03a: [28.4, .53], K03b: [29.4, 1.18] };   // voice/satir/*.wav lengths
// LINES are in film time, this module draws in drawn time: map with ZAMAN (audio/esnet.py), the same as src/main.js
const drawn = t => { const Z = ZAMAN || []; if (!Z.length || t <= Z[0][0]) return t - (Z[0]?.[0] ?? 0) + (Z[0]?.[1] ?? 0);
  for (let i = 1; i < Z.length; i++) if (t <= Z[i][0]) { const p = Z[i - 1], q = Z[i]; return p[1] + (t - p[0]) / (q[0] - p[0] || 1) * (q[1] - p[1]); }
  const L = Z[Z.length - 1]; return t - L[0] + L[1]; };
const span = id => { const l = LINES.find(x => x[0] === id); const [p, d] = PLAN[id]; const a = l ? drawn(l[1]) : p; return [a, a + d]; };
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function pool(g, cx, cy, r, a, col = COOL) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- painters
// the hall's back wall (10 x 4, x -5..5): panels, the big GÜMRÜK sign, the two channel signs, a poster with crossed-out gum
function wallPaint(g, w, h) {
  const u = w / 10, X = x => (x + 5) * u, Y = y => h - y * u;
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#d8dee4'], [1, '#b8c0c8']]); g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(60,70,80,.18)'; g.lineWidth = u * .01; for (let x = -5; x < 5; x += .8) { g.beginPath(); g.moveTo(X(x), 0); g.lineTo(X(x), h); g.stroke(); }
  g.fillStyle = '#7a8a9a'; g.fillRect(0, Y(.5), w, u * .5);
  // big sign
  g.fillStyle = '#1e2a44'; g.beginPath(); g.roundRect(X(-1.5), Y(3.6), u * 3, u * .6, u * .06); g.fill(); ink(g, u * .02);
  g.fillStyle = '#f4f2ea'; g.font = `700 ${u * .36}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('GÜMRÜK', X(0), Y(3.3));
  // channels
  for (const [x, col, a, b] of [[-3.6, '#2a8a4a', 'BEYAN EDİLECEK', 'EŞYA YOK'], [2.4, '#b8231d', 'BEYAN EDİLECEK', 'EŞYA VAR']]) {
    g.fillStyle = col; g.beginPath(); g.roundRect(X(x), Y(3.0), u * 1.4, u * .6, u * .05); g.fill(); ink(g, u * .02);
    g.fillStyle = '#f4f2ea'; g.font = `700 ${u * .12}px ${FONTS.ui}`; g.fillText(a, X(x + .7), Y(2.82)); g.font = `700 ${u * .17}px ${FONTS.ui}`; g.fillText(b, X(x + .7), Y(2.6));
  }
  // the poster behind the officer
  const px = X(.55), py = Y(2.55), pw = u * .9, ph = u * 1.15;
  g.fillStyle = '#f4f0e4'; g.fillRect(px, py, pw, ph); g.beginPath(); g.rect(px, py, pw, ph); ink(g, u * .015);
  gumPack(g, px + pw / 2, py + ph * .4, pw * .6, pw * .24, { col: '#3aa37a', rot: -.2 });
  g.strokeStyle = '#c0231d'; g.lineWidth = u * .06; g.beginPath(); g.arc(px + pw / 2, py + ph * .4, pw * .38, 0, 7); g.stroke(); g.beginPath(); g.moveTo(px + pw * .23, py + ph * .2); g.lineTo(px + pw * .77, py + ph * .6); g.stroke();
  g.fillStyle = '#c0231d'; g.font = `700 ${u * .12}px ${FONTS.ui}`; g.fillText('SAKIZ', px + pw / 2, py + ph * .78); g.fillText('SOKULAMAZ', px + pw / 2, py + ph * .9);
  pool(g, X(0), 0, w * .6, .3);
}
function floorPaint(g, w, h) { g.fillStyle = '#9aa0a6'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = w * .002; for (let x = 0; x < w; x += w * .05) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += h * .1) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } pool(g, w / 2, h * .3, w * .4, .2); }
function tableFront(g, w, h) { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#c8ced4'], [1, '#8a9098']]); g.fillRect(0, 0, w, h); g.fillStyle = '#5a6068'; g.fillRect(0, 0, w, h * .08); g.beginPath(); g.rect(0, 0, w, h); ink(g, h * .02); }
function tableTop(g, w, h) { g.fillStyle = '#e4e8ec'; g.fillRect(0, 0, w, h); pool(g, w / 2, h / 2, w * .5, .25); g.strokeStyle = OUT; g.lineWidth = h * .03; g.strokeRect(0, 0, w, h); }
// the suitcase seen from the front (w .8 x h .3)
function caseFront(g, w, h) { g.beginPath(); g.roundRect(0, 0, w, h, h * .12); g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#a8483a'], [1, '#6a2a22']]); g.fill(); ink(g, h * .04);
  g.fillStyle = '#c8a050'; for (const x of [.25, .75]) { g.fillRect(w * x - w * .03, h * .05, w * .06, h * .16); g.strokeStyle = OUT; g.lineWidth = h * .02; g.strokeRect(w * x - w * .03, h * .05, w * .06, h * .16); }
  g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = h * .03; g.beginPath(); g.moveTo(w * .04, h * .3); g.lineTo(w * .96, h * .3); g.stroke(); }
// the open lid (w .8 x h .45), seen from the inside: lining
function lidPaint(g, w, h) { g.beginPath(); g.roundRect(0, 0, w, h, h * .08); g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#8a3a2e'], [1, '#6a2a22']]); g.fill(); ink(g, h * .03);
  g.fillStyle = '#d8c8a8'; g.beginPath(); g.roundRect(w * .05, h * .08, w * .9, h * .84, h * .05); g.fill(); g.strokeStyle = 'rgba(0,0,0,.2)'; g.lineWidth = h * .01; for (let i = 1; i < 6; i++) { g.beginPath(); g.moveTo(w * .05, h * i / 6); g.lineTo(w * .95, h * i / 6); g.stroke(); } }
// what is inside: a folded shirt on top of a heap of gum packs
function insidePaint(g, w, h) { g.fillStyle = '#4a2a22'; g.fillRect(0, 0, w, h); packPile(g, w, h * 1.4, { n: 30, seed: 7, spread: .9 });
  g.fillStyle = '#e8e4da'; g.beginPath(); g.roundRect(w * .55, h * .1, w * .38, h * .5, h * .06); g.fill(); ink(g, h * .03); g.strokeStyle = 'rgba(0,0,0,.2)'; g.beginPath(); g.moveTo(w * .74, h * .1); g.lineTo(w * .74, h * .6); g.stroke(); }

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  card(G, 10, 4, wallPaint, { pos: [0, 2, -3], px: 180, order: 1 });
  card(G, 10, 6, floorPaint, { pos: [0, 0, 0], rot: [-Math.PI / 2, 0, 0], px: 80, order: 0 });
  S.memur = kuklaCard(G, KADRO.memur, { h: 1.75, pos: [.85, 0, -1.25], order: 10, px: 420, wide: 1.1 });
  card(G, 2.2, .6, tableTop, { pos: [.2, TOP, -.65], rot: [-Math.PI / 2, 0, 0], px: 300, order: 12 });
  card(G, 2.2, TOP, tableFront, { pos: [.2, TOP / 2, -.35], px: 300, order: 13 });
  S.lid = card(G, .8, .45, lidPaint, { pos: [.1, TOP + .3, -.82], px: 700, order: 14 });
  S.inside = card(G, .76, .4, insidePaint, { pos: [.1, TOP + .29, -.62], rot: [-Math.PI / 2, 0, 0], px: 700, order: 15 });
  S.caseF = card(G, .8, .3, caseFront, { pos: [.1, TOP + .15, -.42], px: 700, order: 16 });
  S.spill = [0, 1, 2, 3, 4, 5, 6].map(i => card(G, .16, .065, (g, w, h) => gumPack(g, w / 2, h / 2, w * .96, h * .9, { col: ['#3aa37a', '#e05a4a', '#4a7ad0', '#e8b84a', '#9a5ad0', '#f08aa8', '#3aa37a'][i], label: ['NANE', 'MEYVE', 'NANE', 'TARÇIN'][i % 4] }), { pos: [0, 0, 0], px: 900, order: 17 + i }));
  S.yolcu = kuklaCard(G, KADRO.yolcu, { h: 1.72, pos: [-.75, 0, -.05], order: 30, px: 420, wide: 1.1 });
  S.halo = card(G, 6, 3, (g, w, h) => glowTex(g, w, h, COOL, .1), { pos: [0, 3, -2.6], add: true, order: 5 });
  S.caseHalo = card(G, 1.2, .8, (g, w, h) => glowTex(g, w, h, '255,200,220', .15), { pos: [.1, TOP + .15, -.55], add: true, order: 25 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const OPEN = 27.95;            // absolute time the lid comes up (s02)
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur));
  const light = { side: 0, col: COOL, k: .45, wash: .15 };
  const [a1, b1] = span('K01'), [a2, b2] = span('K02'), [a3, b3] = span('K03a'), [a4, b4] = span('K03b');
  const open = smoother(ramp(t, OPEN, OPEN + .35));
  S.lid.scale.y = Math.max(.001, open); S.lid.position.y = TOP + .3 - (1 - open) * .22; S.lid.visible = open > .01; S.inside.visible = open > .01;
  S.caseHalo.material.opacity = open * (.55 + .1 * Math.sin(t * 4));
  // spill: packs slide over the front edge and drop on the table / floor, one after the other
  S.spill.forEach((p, i) => {
    const s0 = OPEN + .35 + i * .09, q = smoother(ramp(t, s0, s0 + .45)); p.visible = q > 0;
    const R = rng(i + 3), dx = (i / 6 - .5) * 1.3 + (R() - .5) * .15, land = TOP + .02;
    const y = q < .5 ? lerp(TOP + .3, TOP + .36, q * 2) : lerp(TOP + .36, land, (q - .5) * 2);
    p.position.set(.1 + dx * q, y, lerp(-.6, -.38 - R() * .12, q)); p.rotation.z = (R() - .5) * 2 * q;
  });
  const memur = { blink: blink(t, 7), light, look: [-.45, .2], mouth: talk(t, a1, b1, 9), brow: t > a3 ? .7 : t > a1 && t < b1 ? -.2 : 0, bob: .012 * Math.sin(t * 1.6),
    handL: t > a1 - .3 && t < b1 + .2 ? [-1.05, -2.3 + .12 * Math.abs(Math.sin(t * 9))] : t > OPEN - .3 && t < OPEN + .5 ? [-1.1, lerp(-2.0, -2.8, open)] : undefined, frontL: true,
    eyes: t > b4 ? undefined : undefined, smile: t > b4 ? .2 : -.1 };
  if (t > a4) memur.look = [-.3, .4];
  const yol = { blink: blink(t, 3), light, look: t > OPEN && t < a3 ? [.4, .5] : [.45, -.05], smile: t > a2 && t < b2 ? .7 : t > a3 ? .3 : .45,
    mouth: Math.max(talk(t, a2, b2, 3), talk(t, a3, b3, 4), talk(t, a4, b4, 5)), brow: t > a3 ? .5 : 0, eyes: t > a2 && t < b2 + .3 ? 'happy' : undefined,
    handR: t > a4 - .2 && t < b4 + .4 ? [.5, -2.9] : undefined, frontR: true, tilt: t > a4 ? -.05 : 0, bob: .012 * Math.sin(t * 1.8 + 1) };
  S.memur.setPose(memur); S.yolcu.setPose(yol);
  if (v === 'skec') setCam(ctx.cam, { pos: [lerp(-.05, .05, k), 1.25, lerp(3.4, 3.1, k)], look: [.05, .98, -.8], fov: 34 });
  else {
    const close = smoother(ramp(t, OPEN + .2, OPEN + 1.2));
    setCam(ctx.cam, { pos: [lerp(0, .1, close), lerp(1.3, 1.6, close), lerp(2.7, 2.2, close)], look: [lerp(0, .1, close), lerp(1.0, .82, close), -.7], fov: 33 });
  }
  return { bg: '#c8d0d8', focus: ctx.cam.position.distanceTo(S.caseF.position), coc: 6, range: 1.6, nearK: 1.3, bloom: .5, bloomAt: 1.05, vignette: .35, grain: .02, sat: 1.02, contrast: 1.04 };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'skec' && tl < 1.8) nameLabel(g, 'Gümrük memuru', 'SİNGAPUR · 1992', 1250, 820, tl - .2, { side: 'right' });
}
export const CUES = info => {
  if (info.v === 'skec') return [{ t: .1, k: 'kalabalik', dur: 4.6, g: .35 }, { t: span('K01')[0] - info.t0 - .1, k: 'el' }];
  if (info.v === 'skec2') return [{ t: OPEN - info.t0, k: 'kapi' }, { t: OPEN - info.t0 + .4, k: 'kagit' }, { t: OPEN - info.t0 + .6, k: 'kagit' }, { t: OPEN - info.t0 + .3, k: 'parilti' }];
  return [];
};
