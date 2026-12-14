// yol : the rural America of the film, three lights on one set (STIL_KITABI "Hep gece olmasın"):
//   winter  (mid light, cool, a low warm sun behind thin cloud, light snow)  'kis', 'teslim'          Ohio, January 1913
//   summer  (day: painted sky, soft white-warm sun glow, short shadows)       'ciftlik', 'posta_kutusu', 'istasyon'   before 1913
//   golden  (late afternoon, long soft shadows)                               'son'                    1914-1915
//   'kis'          the rural carrier walks the snowy road with the basket; the camera trucks beside him           (L05)
//   'teslim'       grandmother's porch: warm doorway, she takes the basket, the baby looks up                    (L05 end)
//   'ciftlik'      a farm by a dirt road; the farmer walks to his mailbox                                         (D01)
//   'posta_kutusu' at the mailbox: a tiny parcel fits, the big crate does not ("SINIR: 1,8 KG")                     (D01 end)
//   'istasyon'     pan along the road to the railway depot far away: express crates wait on the platform          (D02)
//   'son'          golden road: the carrier walks with a six-year-old holding his hand, a parcel tag on her coat  (D07)
// 2.5D: painted cards at depth (sky -40, hills -24, farm -7, fence -2.6), a ground card, snow points (sample film helper).
import * as THREE from 'three';
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, hangTag, nameLabel, setCam } from '/engine/src/kit.js';
import { kuklaCard, blink, OUT } from '/engine/src/kukla.js';
import { makeSnow } from '/stories/laleden-yapay-zekaya/shots/_sokak_set.js';
import { KADRO, holdBasket, holdParcel, basketPaint, parcelPaint } from './_kadro.js';

const SEASON = { kis: 'w', teslim: 'w', ciftlik: 's', posta_kutusu: 's', istasyon: 's', son: 'g' };
const SKY = {
  w: { top: '#8e9ab0', mid: '#c4c4c6', low: '#e8d8c4', sun: '255,226,190', sunA: .5, land: '#e4e8f0', landSh: '#b4bccc', hill: '#c8d0dc', hill2: '#a8b2c4', road: '#d8dce6', rut: 'rgba(120,120,140,.35)', tree: '#4a4248', rim: '255,226,190', k: .55 },
  s: { top: '#7ab0d8', mid: '#b4d4e6', low: '#f2ead0', sun: '255,246,224', sunA: .6, land: '#a8b860', landSh: '#7a8a44', hill: '#8aa068', hill2: '#6a8456', road: '#c8a878', rut: 'rgba(110,80,50,.3)', tree: '#3e5a32', rim: '255,244,220', k: .45 },
  g: { top: '#e09a5e', mid: '#f2c27a', low: '#fbe0a8', sun: '255,210,140', sunA: .8, land: '#c8a45a', landSh: '#8a6a3a', hill: '#a8845a', hill2: '#7a6448', road: '#d8b07a', rut: 'rgba(110,70,40,.35)', tree: '#4a3a2a', rim: '255,196,118', k: .9 },
};
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w) { g.lineWidth = w; g.strokeStyle = OUT; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }

// ---------------------------------------------------------------- painters
function skyPaint(g, w, h, P, sunX) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, P.top], [.55, P.mid], [1, P.low]]); g.fillRect(0, 0, w, h);
  const sx = w * sunX, sy = h * .62, r = h * .6; const gr = g.createRadialGradient(sx, sy, 0, sx, sy, r);
  gr.addColorStop(0, `rgba(${P.sun},${P.sunA})`); gr.addColorStop(.25, `rgba(${P.sun},${P.sunA * .45})`); gr.addColorStop(1, `rgba(${P.sun},0)`); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const R = rng(7);
  for (let i = 0; i < 9; i++) { const cx = R() * w, cy = h * (.12 + R() * .35), cw = w * (.06 + R() * .1);
    for (let j = 0; j < 7; j++) { g.fillStyle = `rgba(255,252,246,${.25 + R() * .3})`; g.beginPath(); g.ellipse(cx + (j - 3) * cw * .3, cy + Math.sin(j * 1.7) * cw * .06, cw * (.25 + R() * .2), cw * (.12 + R() * .08), 0, 0, 7); g.fill(); } }
}
function hillsPaint(g, w, h, P, seed) {
  const R = rng(seed);
  for (const [k, col, base] of [[0, P.hill, .45], [1, P.hill2, .62]]) {
    g.beginPath(); g.moveTo(0, h);
    for (let i = 0; i <= 40; i++) { const x = w * i / 40; g.lineTo(x, h * (base - .12 * Math.sin(i * .35 + k * 2 + seed) - .06 * Math.sin(i * .9 + k)) ); }
    g.lineTo(w, h); g.closePath(); g.fillStyle = lg(g, 0, h * .3, 0, h, [[0, mix(col, '#ffffff', .12)], [1, col]]); g.fill();
    g.strokeStyle = 'rgba(27,20,17,.25)'; g.lineWidth = h * .006; g.stroke();
  }
  // far farms: tiny barns and silos, rows of trees
  for (let i = 0; i < 6; i++) { const x = w * (.08 + R() * .85), y = h * (.6 + R() * .12), s = h * .05;
    g.fillStyle = mix('#8a3a2a', P.hill2, .5); g.fillRect(x, y - s, s * 1.4, s); g.beginPath(); g.moveTo(x - s * .1, y - s); g.lineTo(x + s * .7, y - s * 1.6); g.lineTo(x + s * 1.5, y - s); g.fill(); }
  for (let i = 0; i < 40; i++) { const x = w * R(), y = h * (.62 + R() * .2); g.fillStyle = mix(P.tree, P.hill2, .45); g.beginPath(); g.ellipse(x, y, h * .02, h * .035, 0, 0, 7); g.fill(); }
}
// a white clapboard farmhouse with a porch (w 6 x h 4.6 world). door at x 2.1..2.9 (world from the card's left)
function housePaint(g, w, h, P, { lit = 0, open = 0 } = {}) {
  const u = w / 6, X = x => x * u, Y = y => h - y * u;
  const wall = mix('#ece4d4', P.landSh, .12);
  // body + gable roof
  g.beginPath(); g.moveTo(X(.4), Y(0)); g.lineTo(X(.4), Y(2.8)); g.lineTo(X(3), Y(4.4)); g.lineTo(X(5.6), Y(2.8)); g.lineTo(X(5.6), Y(0)); g.closePath();
  g.fillStyle = lg(g, 0, Y(4.4), 0, Y(0), [[0, wall], [1, mix(wall, '#8a8a90', .25)]]); g.fill();
  g.save(); g.clip(); g.strokeStyle = 'rgba(80,70,60,.2)'; g.lineWidth = u * .02; for (let y = .2; y < 4.4; y += .22) { g.beginPath(); g.moveTo(0, Y(y)); g.lineTo(w, Y(y)); g.stroke(); } g.restore();
  g.beginPath(); g.moveTo(X(.4), Y(0)); g.lineTo(X(.4), Y(2.8)); g.lineTo(X(3), Y(4.4)); g.lineTo(X(5.6), Y(2.8)); g.lineTo(X(5.6), Y(0)); g.closePath(); ink(g, u * .04);
  // roof edge (snow in winter)
  g.beginPath(); g.moveTo(X(.1), Y(2.65)); g.lineTo(X(3), Y(4.55)); g.lineTo(X(5.9), Y(2.65)); g.lineWidth = u * .18; g.strokeStyle = P === SKY.w ? '#f4f6fa' : '#4a3a34'; g.stroke(); g.lineWidth = u * .03; g.strokeStyle = OUT; g.stroke();
  // chimney
  g.fillStyle = '#8a4a3a'; g.fillRect(X(4.2), Y(4.3), u * .4, u * .9); g.beginPath(); g.rect(X(4.2), Y(4.3), u * .4, u * .9); ink(g, u * .03);
  // windows
  for (const [x, y] of [[1.0, 1.0], [4.3, 1.0], [2.7, 2.9]]) {
    g.fillStyle = lit ? lg(g, 0, Y(y + .9), 0, Y(y), [[0, '#ffd890'], [1, '#e8a050']]) : lg(g, 0, Y(y + .9), 0, Y(y), [[0, mix(P.top, '#ffffff', .4)], [1, '#5a6478']]);
    g.fillRect(X(x), Y(y + .9), u * .7, u * .9); g.beginPath(); g.rect(X(x), Y(y + .9), u * .7, u * .9); ink(g, u * .03);
    g.strokeStyle = '#efe8da'; g.lineWidth = u * .04; g.beginPath(); g.moveTo(X(x + .35), Y(y + .9)); g.lineTo(X(x + .35), Y(y)); g.moveTo(X(x), Y(y + .45)); g.lineTo(X(x + .7), Y(y + .45)); g.stroke();
    g.fillStyle = '#3e5a4a'; g.fillRect(X(x - .2), Y(y + .9), u * .17, u * .9); g.fillRect(X(x + .73), Y(y + .9), u * .17, u * .9);
  }
  // the door: closed or open onto a warm interior
  g.fillStyle = open ? '#ffcf80' : '#5a3a26'; g.fillRect(X(2.6), Y(1.85), u * .8, u * 1.85);
  if (open) { const gr = g.createRadialGradient(X(3), Y(.9), 0, X(3), Y(.9), u * 1.2); gr.addColorStop(0, 'rgba(255,236,190,.9)'); gr.addColorStop(1, 'rgba(255,170,80,.0)'); g.fillStyle = gr; g.fillRect(X(2.6), Y(1.85), u * .8, u * 1.85); }
  g.beginPath(); g.rect(X(2.6), Y(1.85), u * .8, u * 1.85); ink(g, u * .035);
  // porch roof and posts
  g.fillStyle = '#6a5a4e'; g.beginPath(); g.moveTo(X(1.6), Y(2.25)); g.lineTo(X(4.4), Y(2.25)); g.lineTo(X(4.6), Y(2.0)); g.lineTo(X(1.4), Y(2.0)); g.closePath(); g.fill(); ink(g, u * .03);
  for (const x of [1.55, 4.35]) { g.fillStyle = '#efe8da'; g.fillRect(X(x), Y(2.0), u * .1, u * 2.0); g.beginPath(); g.rect(X(x), Y(2.0), u * .1, u * 2.0); ink(g, u * .02); }
  g.fillStyle = '#8a7a6a'; g.fillRect(X(1.4), Y(.18), u * 3.2, u * .18); g.beginPath(); g.rect(X(1.4), Y(.18), u * 3.2, u * .18); ink(g, u * .025);
  if (P === SKY.w) { g.fillStyle = '#f4f6fa'; g.fillRect(X(1.35), Y(2.3), u * 3.3, u * .08); for (const [x, y] of [[1.0, 1.0], [4.3, 1.0]]) g.fillRect(X(x - .05), Y(y + .02), u * .8, u * .07); }
  // the sun side
  g.globalCompositeOperation = 'source-atop'; g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(0,0,0,.12)'], [1, `rgba(${P.rim},.14)`]]); g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'source-over';
}
function barnPaint(g, w, h, P) {
  const u = w / 5, X = x => x * u, Y = y => h - y * u;
  g.beginPath(); g.moveTo(X(.2), Y(0)); g.lineTo(X(.2), Y(2.4)); g.lineTo(X(1.1), Y(3.6)); g.lineTo(X(3.9), Y(3.6)); g.lineTo(X(4.8), Y(2.4)); g.lineTo(X(4.8), Y(0)); g.closePath();
  g.fillStyle = lg(g, 0, Y(3.6), 0, Y(0), [[0, '#a84a36'], [1, '#7a3226']]); g.fill(); ink(g, u * .04);
  g.strokeStyle = '#efe4d2'; g.lineWidth = u * .07; g.strokeRect(X(1.7), Y(2.2), u * 1.6, u * 2.2); g.beginPath(); g.moveTo(X(1.7), Y(2.2)); g.lineTo(X(3.3), Y(0)); g.moveTo(X(3.3), Y(2.2)); g.lineTo(X(1.7), Y(0)); g.stroke();
  if (P === SKY.w) { g.strokeStyle = '#f4f6fa'; g.lineWidth = u * .16; g.beginPath(); g.moveTo(X(.2), Y(2.4)); g.lineTo(X(1.1), Y(3.6)); g.lineTo(X(3.9), Y(3.6)); g.lineTo(X(4.8), Y(2.4)); g.stroke(); }
}
function treePaint(g, w, h, P, seed, bare) {
  const R = rng(seed), cx = w / 2;
  g.strokeStyle = P.tree; g.lineCap = 'round';
  g.lineWidth = w * .07; g.beginPath(); g.moveTo(cx, h); g.lineTo(cx, h * .45); g.stroke();
  if (bare) { const br = (x, y, a, l, d) => { if (d > 4) return; const x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; g.lineWidth = w * .05 / (d + 1); g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); br(x2, y2, a - .45 + R() * .2, l * .72, d + 1); br(x2, y2, a + .45 - R() * .2, l * .7, d + 1); }; br(cx, h * .5, -Math.PI / 2, h * .2, 0); }
  else for (let i = 0; i < 9; i++) { g.fillStyle = mix(P.tree, '#a8c070', R() * .3); g.beginPath(); g.ellipse(cx + (R() - .5) * w * .5, h * (.2 + R() * .3), w * (.18 + R() * .12), h * (.12 + R() * .08), 0, 0, 7); g.fill(); ink(g, w * .01); }
}
function fencePaint(g, w, h, P) {
  const n = Math.round(w / h * 1.4);
  for (let i = 0; i <= n; i++) { const x = w * i / n; g.beginPath(); g.rect(x - h * .04, h * .1, h * .08, h * .9); g.fillStyle = '#8a7058'; g.fill(); ink(g, h * .02); }
  for (const y of [.3, .62]) { g.beginPath(); g.rect(0, h * y, w, h * .07); g.fillStyle = '#9a7e62'; g.fill(); ink(g, h * .018); }
  if (P === SKY.w) { g.fillStyle = '#f6f8fc'; for (const y of [.29, .61]) g.fillRect(0, h * y, w, h * .025); }
}
function groundPaint(g, w, h, P) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, P.land], [1, mix(P.land, P.landSh, .5)]]); g.fillRect(0, 0, w, h);
  const R = rng(13);
  for (let i = 0; i < 160; i++) { const x = R() * w, y = R() * h, r = w * (.004 + R() * .02); g.fillStyle = `rgba(${R() < .5 ? '255,255,255' : '0,0,0'},${.03 + R() * .05})`; g.beginPath(); g.ellipse(x, y, r * 2, r, 0, 0, 7); g.fill(); }
  // the road: canvas y = world z (-12 at top .. 6 at bottom); road from z -.2 to 1.6, running along x
  const Z = z => (z + 12) / 18 * h;
  g.fillStyle = P.road; g.fillRect(0, Z(-.3), w, Z(1.7) - Z(-.3));
  g.strokeStyle = P.rut; g.lineWidth = h * .004; for (const z of [.3, .55, 1.0, 1.25]) { g.beginPath(); g.moveTo(0, Z(z)); for (let x = 0; x <= w; x += w / 40) g.lineTo(x, Z(z) + Math.sin(x * .02) * h * .002); g.stroke(); }
  g.strokeStyle = 'rgba(27,20,17,.25)'; g.lineWidth = h * .003; for (const z of [-.3, 1.7]) { g.beginPath(); g.moveTo(0, Z(z)); g.lineTo(w, Z(z)); g.stroke(); }
}
function mailboxPaint(g, w, h, P, flag) {
  const cx = w / 2;
  g.beginPath(); g.rect(cx - w * .05, h * .38, w * .1, h * .62); g.fillStyle = '#7a6046'; g.fill(); ink(g, w * .02);
  g.beginPath(); g.moveTo(cx - w * .42, h * .4); g.lineTo(cx - w * .42, h * .22); g.quadraticCurveTo(cx - w * .42, h * .06, cx, h * .06); g.quadraticCurveTo(cx + w * .42, h * .06, cx + w * .42, h * .22); g.lineTo(cx + w * .42, h * .4); g.closePath();
  g.fillStyle = lg(g, 0, h * .06, 0, h * .4, [[0, '#c8ccd2'], [1, '#7a808a']]); g.fill(); ink(g, w * .025);
  g.fillStyle = '#2a2a2a'; g.font = `700 ${h * .07}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('U.S. MAIL', cx, h * .29);
  g.save(); g.translate(cx + w * .42, h * .3); g.rotate(flag ? -1.4 : 0); g.fillStyle = '#c8322a'; g.fillRect(0, -h * .02, w * .06, h * .04); g.fillRect(w * .04, -h * .08, w * .12, h * .08); g.strokeStyle = OUT; g.lineWidth = w * .015; g.strokeRect(w * .04, -h * .08, w * .12, h * .08); g.restore();
  if (P === SKY.w) { g.fillStyle = '#f6f8fc'; g.beginPath(); g.ellipse(cx, h * .07, w * .38, h * .03, 0, 0, 7); g.fill(); }
}
function cratePaint(g, w, h, label) {
  g.beginPath(); g.rect(w * .04, h * .04, w * .92, h * .92); g.fillStyle = lg(g, 0, 0, w, h, [[0, '#c49a62'], [1, '#8a6438']]); g.fill(); ink(g, w * .03);
  g.strokeStyle = 'rgba(60,35,15,.6)'; g.lineWidth = w * .02; for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(w * .04, h * i / 4); g.lineTo(w * .96, h * i / 4); g.stroke(); }
  g.lineWidth = w * .05; g.strokeStyle = '#7a5428'; g.beginPath(); g.moveTo(w * .08, h * .08); g.lineTo(w * .92, h * .92); g.stroke();
  if (label) { g.fillStyle = 'rgba(40,24,10,.85)'; g.font = `700 ${h * .16}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(label, w / 2, h * .5); }
}
function depotPaint(g, w, h, P) {
  const u = w / 8, X = x => x * u, Y = y => h - y * u;
  g.fillStyle = '#6a5040'; g.fillRect(0, Y(.4), w, u * .4); g.beginPath(); g.rect(0, Y(.4), w, u * .4); ink(g, u * .03);   // platform
  g.beginPath(); g.moveTo(X(1), Y(.4)); g.lineTo(X(1), Y(2.2)); g.lineTo(X(7), Y(2.2)); g.lineTo(X(7), Y(.4)); g.closePath(); g.fillStyle = '#c8a060'; g.fill(); ink(g, u * .03);
  g.beginPath(); g.moveTo(X(.5), Y(2.1)); g.lineTo(X(4), Y(3.3)); g.lineTo(X(7.5), Y(2.1)); g.closePath(); g.fillStyle = '#5a3a32'; g.fill(); ink(g, u * .03);
  for (const x of [1.6, 3.2, 5.4]) { g.fillStyle = mix(P.top, '#3a4050', .5); g.fillRect(X(x), Y(1.8), u * .7, u * 1.0); g.strokeStyle = OUT; g.lineWidth = u * .03; g.strokeRect(X(x), Y(1.8), u * .7, u * 1.0); }
  g.fillStyle = '#efe4c8'; g.fillRect(X(2.6), Y(2.55), u * 2.8, u * .32); g.strokeRect(X(2.6), Y(2.55), u * 2.8, u * .32);
  g.fillStyle = '#2a1a10'; g.font = `700 ${u * .2}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('İSTASYON', X(4), Y(2.39));
  for (let i = 0; i < 5; i++) cratePaintAt(g, X(.2 + i * .35 + (i > 2 ? 4.8 : 0)), Y(.4), u * .45, i);
  g.strokeStyle = '#3a3030'; g.lineWidth = u * .05; g.beginPath(); g.moveTo(0, Y(.1)); g.lineTo(w, Y(.1)); g.stroke();
}
function cratePaintAt(g, x, y, s, i) { g.save(); g.translate(x, y - s * (1 + (i % 2) * .0)); g.beginPath(); g.rect(0, 0, s, s); g.fillStyle = '#b48a56'; g.fill(); g.strokeStyle = OUT; g.lineWidth = s * .06; g.stroke(); g.restore(); }
function shadowPaint(g, w, h, a) { g.filter = `blur(${Math.max(2, h * .15)}px)`; g.fillStyle = `rgba(30,24,30,${a})`; g.beginPath(); g.ellipse(w / 2, h / 2, w * .4, h * .3, 0, 0, 7); g.fill(); g.filter = 'none'; }

// ---------------------------------------------------------------- setup
function season(ctx, G, P, key) {
  const grp = new THREE.Group(); G.add(grp);
  const sunX = key === 'g' ? .78 : key === 'w' ? .62 : .3;
  card(grp, 120, 40, (g, w, h) => skyPaint(g, w, h, P, sunX), { pos: [0, 14, -46], px: 18, order: 0 });
  card(grp, 90, 14, (g, w, h) => hillsPaint(g, w, h, P, key === 'w' ? 3 : 5), { pos: [0, 3.2, -26], px: 30, order: 1 });
  card(grp, 70, 18, (g, w, h) => groundPaint(g, w, h, P), { pos: [0, 0, -3], rot: [-Math.PI / 2, 0, 0], px: 40, order: 2 });
  card(grp, 5, 4.4, (g, w, h) => barnPaint(g, w, h, P), { pos: [-7.5, 2.2, -11], px: 90, order: 3 });
  const trees = [[-12, -8, 3.6], [-3.6, -9.5, 3.2], [9.5, -8, 3.8], [14, -10, 3.4], [-17, -9, 3.2]];
  trees.forEach(([x, z, hh], i) => card(grp, hh * .8, hh, (g, w, h) => treePaint(g, w, h, P, i + 3, key === 'w'), { pos: [x, hh / 2, z], px: 90, order: 3 }));
  card(grp, 40, .85, (g, w, h) => fencePaint(g, w, h, P), { pos: [0, .42, -2.7], px: 110, order: 5 });
  const D = { grp };
  D.farm = card(grp, 6, 4.6, (g, w, h) => housePaint(g, w, h, P, { lit: key === 'w' ? 1 : 0 }), { pos: [3.2, 2.3, -7.5], px: 110, order: 4 });
  return D;
}
export async function setup(ctx, G) {
  S = { w: season(ctx, G, SKY.w, 'w'), s: season(ctx, G, SKY.s, 's'), g: season(ctx, G, SKY.g, 'g') };
  // grandmother's porch close (winter only): the same house, near, door open
  S.porch = card(G, 6, 4.6, (g, w, h) => housePaint(g, w, h, SKY.w, { lit: 1, open: 1 }), { pos: [0, 2.3, -2.2], px: 220, order: 6 });
  S.doorGlow = card(G, 2.4, 2.6, (g, w, h) => glowTex(g, w, h, '255,196,118', .2), { pos: [0, 1.0, -2.1], add: true, order: 7 });
  S.depot = card(G, 8, 3.4, (g, w, h) => depotPaint(g, w, h, SKY.s), { pos: [12, 1.7, -13], px: 110, order: 4 });
  S.mailbox = card(G, .5, 1.15, (g, w, h, f) => mailboxPaint(g, w, h, SKY.s, f), { pos: [1.2, .575, -.45], px: 600, order: 30 });
  S.mailboxW = card(G, .5, 1.15, (g, w, h) => mailboxPaint(g, w, h, SKY.w, 0), { pos: [-1.6, .575, -.45], px: 400, order: 30 });
  S.crate = card(G, .9, .8, (g, w, h) => cratePaint(g, w, h, '25 KG'), { pos: [2.15, .4, -.3], px: 500, order: 31 });
  S.crates = card(G, 2.4, .9, (g, w, h) => { for (let i = 0; i < 4; i++) { g.save(); g.translate(w * (.02 + i * .24), h * (i % 2 ? .25 : .1)); cratePaint(g, w * .22, h * (i % 2 ? .75 : .9), i === 1 ? 'EKSPRES' : ''); g.restore(); } }, { pos: [11.6, .45, -11.6], px: 250, order: 5 });
  S.carrier = kuklaCard(G, KADRO.tasiyici, { h: 1.8, pos: [0, 0, .6], order: 40, px: 420, wide: 1.15 });
  S.nine = kuklaCard(G, KADRO.nine, { h: 1.7, pos: [.05, .18, -2.0], order: 12, px: 420, wide: 1.1 });
  S.farmer = kuklaCard(G, KADRO.ciftci, { h: 1.8, pos: [0, 0, .6], order: 40, px: 420, wide: 1.15 });
  S.child = kuklaCard(G, KADRO.edna, { h: 1.15, pos: [0, 0, .7], order: 41, px: 420, wide: 1.1 });
  S.sh = [0, 1, 2].map(i => card(G, 1.2, .5, (g, w, h) => shadowPaint(g, w, h, .35), { pos: [0, .01, 0], rot: [-Math.PI / 2, 0, 0], px: 120, order: 9 }));
  S.snow = makeSnow(G, { n: 900, box: [-14, 14, 0, 7, -6, 5], seed: 4, size: .05, opacity: .8, fall: [.35, .7], drift: .3 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const place = (m, x, z) => { m.position.x = x; m.position.z = z; };
function shadowUnder(i, m, k = 1, len = 1, dir = 0) { const s = S.sh[i]; s.visible = true; s.position.set(m.position.x + dir * .35 * len, .01, m.position.z + .05); s.scale.set(len, 1, 1); s.material.opacity = k; }

export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, sk = SEASON[v], P = SKY[sk], k = glide(clamp01(tl / info.dur));
  for (const s of ['w', 's', 'g']) S[s].grp.visible = s === sk;
  S.porch.visible = S.doorGlow.visible = v === 'teslim';
  S.depot.visible = S.crates.visible = v === 'istasyon'; S.mailbox.visible = sk === 's'; S.mailboxW.visible = v === 'kis';
  S.crate.visible = v === 'posta_kutusu';
  S.carrier.visible = S.nine.visible = S.farmer.visible = S.child.visible = false;
  for (const s of S.sh) s.visible = false;
  S.snow.pts.visible = sk === 'w'; if (sk === 'w') S.snow.update(t);
  const light = { side: sk === 's' ? -1 : 1, col: P.rim, k: P.k, wash: sk === 'g' ? .45 : .25 };
  let look = { bg: P.mid, bloom: .45, bloomAt: sk === 'g' ? 1.0 : 1.1, vignette: sk === 'g' ? .4 : .3, grain: .02, sat: sk === 'w' ? .95 : 1.05, contrast: 1.03, coc: 0 };

  if (v === 'kis') {
    const x = lerp(-2.2, 1.6, tl / info.dur);
    S.carrier.visible = true; place(S.carrier, x, .55);
    S.carrier.setPose({ walk: t * 7, blink: blink(t, 3), look: [.4, 0], light, handR: [.75, -2.15], holdR: holdBasket({ s: 2.5, dx: .45, dy: .55, face: { look: [.6, -.3] } }), frontR: true, bob: .03 * Math.abs(Math.sin(t * 7)) });
    shadowUnder(0, S.carrier, .5, 1.3, -1);
    setCam(ctx.cam, { pos: [x - .2 + .3 * k, 1.25, 4.6], look: [x + .55, 1.0, 0], fov: 34 });
    Object.assign(look, { focus: 4.1, coc: 6, range: 2.2, nearK: 1.2 });
  } else if (v === 'teslim') {
    // she reaches out and takes the basket (handover at .7-1.2 s)
    S.nine.visible = S.carrier.visible = true;
    place(S.nine, -.05, -2.0); place(S.carrier, .95, -1.05);
    const give = smoother(ramp(tl, .5, 1.2));
    S.carrier.setPose({ blink: blink(t, 3), look: [-.5, 0], light: { side: -1, col: '255,196,118', k: .8 }, smile: .4,
      handL: give < 1 ? [lerp(-1.0, -2.2, give), -2.3] : [-.9, -1.3], holdL: give < 1 ? holdBasket({ s: 2.5, dx: -.4, dy: .55, face: { look: [-.5, -.3] } }) : undefined, frontL: true });
    S.nine.setPose({ blink: blink(t, 6), look: [.5, .1], light: { side: 1, col: '255,236,200', k: .6 }, smile: give > .9 ? .7 : .4, eyes: give > .95 ? 'happy' : undefined,
      handR: give > .9 ? [.6, -2.3] : [lerp(.95, 1.6, give), lerp(-1.2, -2.4, give)], holdR: give >= 1 ? holdBasket({ s: 2.6, dx: .3, dy: .5, face: { look: [-.2, -.5], mouth: .3 } }) : undefined, frontR: true });
    setCam(ctx.cam, { pos: [lerp(.7, .55, k), lerp(1.2, 1.15, k), lerp(2.3, 1.95, k)], look: [.35, 1.05, -2], fov: 32 });
    Object.assign(look, { focus: 3.6, coc: 7, range: 1.5, nearK: 1.3, bloomAt: .95 });
  } else if (v === 'ciftlik') {
    const w = smoother(ramp(tl, .2, info.dur));
    S.farmer.visible = true; place(S.farmer, lerp(3.0, 1.75, w), lerp(-3.0, -.6, w));
    S.farmer.setPose({ walk: tl < info.dur - .1 ? t * 6 : undefined, blink: blink(t, 4), look: [-.3, 0], light, handR: [.75, -1.9], holdR: holdParcel({ w: .8, h: .55, dx: .2, dy: .3 }), frontR: true });
    shadowUnder(0, S.farmer, .35, 1, 1);
    paintFlag(0);
    setCam(ctx.cam, { pos: [lerp(-1.2, -.6, k), lerp(1.6, 1.45, k), lerp(7.0, 6.0, k)], look: [lerp(1.2, 1.4, k), 1.3, -3.5], fov: 36 });
    Object.assign(look, { focus: 6.5, coc: 4, range: 4, nearK: 1 });
  } else if (v === 'posta_kutusu') {
    // the small parcel goes in (flag up at 1.0 s); he looks at the big crate: too heavy
    S.farmer.visible = true; place(S.farmer, 1.62, -.4);
    const inBox = tl > .9;
    S.farmer.setPose({ blink: blink(t, 4), look: tl > 1.2 ? [.7, .3] : [-.2, .1], light, brow: tl > 1.3 ? -.5 : 0, smile: tl > 1.3 ? -.3 : .3,
      handL: inBox ? [-.9, -1.3] : [lerp(-.9, -1.8, smoother(ramp(tl, .2, .8))), lerp(-1.5, -2.6, smoother(ramp(tl, .2, .8)))], holdL: inBox ? undefined : holdParcel({ w: .7, h: .45, dx: -.1, dy: .25 }), frontL: true,
      handR: tl > 1.3 ? [1.4, -2.2] : undefined });
    paintFlag(inBox ? 1 : 0);
    shadowUnder(0, S.farmer, .35, 1, 1);
    setCam(ctx.cam, { pos: [lerp(1.25, 1.5, k), lerp(1.05, 1.0, k), lerp(2.6, 2.3, k)], look: [lerp(1.55, 1.7, k), .82, -.4], fov: 32 });
    Object.assign(look, { focus: 2.8, coc: 8, range: 1.4, nearK: 1.3 });
  } else if (v === 'istasyon') {
    // pan from the farm road toward the depot far away, the farmer looks after it
    S.farmer.visible = true; place(S.farmer, .8, .2);
    S.farmer.setPose({ blink: blink(t, 4), look: [.8, .2], light, handR: [1.5, -3.2], frontR: true });
    shadowUnder(0, S.farmer, .35, 1, 1);
    setCam(ctx.cam, { pos: [lerp(-.6, 3.8, k), lerp(1.5, 1.7, k), lerp(4.6, 3.8, k)], look: [lerp(1.0, 10.5, k), lerp(1.1, 1.2, k), lerp(-1, -12, k)], fov: lerp(36, 24, k) });
    Object.assign(look, { focus: lerp(4.5, 16, k), coc: 5, range: 6, nearK: 1 });
  } else if (v === 'son') {
    const x = lerp(-1.6, 1.2, tl / info.dur);
    S.carrier.visible = S.child.visible = true; place(S.carrier, x, .5); place(S.child, x + .55, .62);
    const ph = t * 6.5;
    S.carrier.setPose({ walk: ph, blink: blink(t, 3), look: [.5, .3], light, smile: .4, handR: [1.3, -2.0], bob: .03 * Math.abs(Math.sin(ph)) });
    S.child.setPose({ walk: ph * 1.25, blink: blink(t, 8), look: [-.4, -.5], light, smile: .6, handL: [-1.35, -3.05], frontL: true, bob: .03 * Math.abs(Math.sin(ph * 1.25)) });
    shadowUnder(0, S.carrier, .35, 2.4, -1); shadowUnder(1, S.child, .3, 1.6, -1);
    setCam(ctx.cam, { pos: [x - .1 + .25 * k, lerp(1.15, 1.05, k), lerp(4.2, 3.8, k)], look: [x + .35, .82, 0], fov: 33 });
    Object.assign(look, { focus: 3.7, coc: 6, range: 2, nearK: 1.2, bloomAt: .95, bloom: .6 });
  }
  return look;
}
function paintFlag(f) { const k = String(f); if (S.mailbox.userData.f !== k) { S.mailbox.userData.f = k; S.mailbox.userData.paint.redraw(f); } }

export function overlay(g, tl, ctx, info) {
  const v = info.v;
  if (v === 'kis' && tl > .3) hangTag(g, '1,6 KM', 1540, 200, { w: 300, h: 116, ax: 1570, ay: -10, rot: .05, sub: 'BÜYÜKANNEYE' });
  if (v === 'teslim' && tl > .2) nameLabel(g, 'Büyükanne', 'OHIO · 1913', 260, 800, tl - .2);
  if (v === 'ciftlik') hangTag(g, '1912', 1600, 190, { w: 260, h: 116, ax: 1620, ay: -10, rot: .05, sub: 'KIRSAL AMERİKA' });
  if (v === 'posta_kutusu') { hangTag(g, 'SINIR: 1,8 KG', 1520, 200, { w: 420, h: 120, ax: 1540, ay: -10, rot: .05 }); }
  if (v === 'istasyon' && tl > 1.4) hangTag(g, 'ÖZEL KARGO', 1500, 230, { w: 400, h: 124, ax: 1520, ay: -10, rot: .04, sub: 'YALNIZ İSTASYONA KADAR' });
}
export const CUES = info => {
  const v = info.v;
  if (v === 'kis') return [{ t: 0, k: 'ruzgar' }, ...[.2, .55, .9, 1.25, 1.6].map(t => ({ t, k: 'adim' }))];
  if (v === 'teslim') return [{ t: .1, k: 'kapi' }, { t: 1.2, k: 'parilti' }];
  if (v === 'posta_kutusu') return [{ t: .9, k: 'tik' }, { t: 1.0, k: 'el' }];
  if (v === 'son') return [.2, .7, 1.2, 1.7, 2.2, 2.7, 3.2].map(t => ({ t, k: 'adim' }));
  return [];
};
