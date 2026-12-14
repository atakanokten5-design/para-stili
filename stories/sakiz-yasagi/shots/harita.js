// harita : plain paper maps on a desk (STIL_KITABI "Harita gerekiyorsa sade tut"; not the reference's map languages: no dark
// world map, no pins and thread, no blue map with a dashed arc).
//   'ada'     the island of Singapore; the first metro lines grow in red ink; tag 1987                          (L04)
//   'okyanus' the Pacific: an ink line runs from Singapore across the ocean to Chicago, a gum pack rides its tip   (D09)
// Coastlines and lines are schematic: hand-placed points, enough to read the shape.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, woodTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { OUT } from '/engine/src/kukla.js';
import { gumPack, ink } from './_kadro.js';

let S = null;
const flat = m => { m.rotation.set(-Math.PI / 2, 0, 0); return m; };
// ---- the island (lon 103.58..104.1, lat 1.2..1.5)
const A = { lon0: 103.58, lon1: 104.1, lat0: 1.2, lat1: 1.5, W: 1.6 };
A.H = A.W * (A.lat1 - A.lat0) / (A.lon1 - A.lon0);
const ISLAND = [[103.62, 1.32], [103.65, 1.36], [103.67, 1.40], [103.72, 1.43], [103.75, 1.445], [103.78, 1.455], [103.82, 1.465], [103.85, 1.445], [103.87, 1.42], [103.91, 1.425],
  [103.95, 1.39], [103.99, 1.385], [104.03, 1.39], [104.045, 1.35], [104.0, 1.32], [103.96, 1.305], [103.93, 1.30], [103.89, 1.29], [103.86, 1.27], [103.84, 1.26], [103.80, 1.265],
  [103.76, 1.27], [103.72, 1.28], [103.68, 1.285], [103.64, 1.29]];
const NS = [[103.84, 1.385], [103.85, 1.35], [103.848, 1.33], [103.845, 1.305], [103.852, 1.293], [103.855, 1.28]];
const EW = [[103.95, 1.37], [103.955, 1.345], [103.93, 1.32], [103.89, 1.31], [103.852, 1.293], [103.838, 1.28], [103.80, 1.29], [103.765, 1.31], [103.742, 1.333], [103.71, 1.34]];
// ---- the Pacific (lon 95..275 east, lat -10..58)
const P = { lon0: 95, lon1: 275, lat0: -10, lat1: 58, W: 2.6 };
P.H = P.W * (P.lat1 - P.lat0) / ((P.lon1 - P.lon0) * Math.cos(28 * Math.PI / 180));
const LANDS = [
  [[95, 58], [142, 58], [141, 46], [135, 43], [129, 37], [126, 34], [122, 31], [121, 26], [116, 22.5], [110, 20.5], [109, 15], [109, 11], [106, 9], [104.5, 10.5], [102, 6], [103.5, 1.4], [101.5, 2.7], [98.5, 8], [98, 15], [95, 16]],
  [[130.5, 31.5], [135, 33.8], [140, 35.2], [141, 38.5], [142, 41.5], [145.5, 43.5], [141.5, 45.5], [139.5, 41], [136, 36.5], [131, 34]],
  [[109.5, 1.5], [113, 3.5], [116.5, 7], [119, 5], [118, 1], [116, -3.5], [110.5, -3]],
  [[95.3, 5.6], [97.5, 5.2], [100.5, 2], [104, -1], [106, -3.5], [105.8, -5.8], [104, -5.5], [101.5, -3.5], [99, -1], [96.5, 2.5]],
  [[120.5, 18.5], [122.5, 18.3], [124, 13], [126, 7], [122, 7], [120, 14.5]],
  [[235, 58], [228, 56], [231, 50], [236, 48], [235.8, 43], [237.6, 38], [239.5, 35], [242.5, 33.8], [243, 32.3], [245.2, 30.5], [247.5, 27.5], [250, 24.5], [254.5, 20], [258, 18],
    [263, 16.5], [267, 15.5], [272, 13.5], [275, 13.5], [275, 58]],
];
const SG = [103.82, 1.35], CHI = [272.37, 41.88];
let ROUTE = null;
function uvA([lon, lat]) { return [(lon - A.lon0) / (A.lon1 - A.lon0), 1 - (lat - A.lat0) / (A.lat1 - A.lat0)]; }
function uvP([lon, lat]) { return [(lon - P.lon0) / (P.lon1 - P.lon0), 1 - (lat - P.lat0) / (P.lat1 - P.lat0)]; }

function hatch(g, w, h, path) {
  g.save(); g.beginPath(); g.rect(0, 0, w, h); path(); g.clip('evenodd');
  g.fillStyle = 'rgba(120,150,170,.32)'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(70,100,120,.22)'; g.lineWidth = w * .0012; for (let y = 0; y < h; y += h * .014) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  g.restore();
}
function islandPaint(g, w, h) {
  paperTex(g, w, h, { seed: 14, base: '#eadcbe', edge: .45, stains: 6 });
  const p = q => { const [u, v] = uvA(q); return [u * w, v * h]; };
  const path = () => { g.moveTo(...p(ISLAND[0])); for (const q of ISLAND) g.lineTo(...p(q)); g.closePath(); };
  hatch(g, w, h, path);
  g.beginPath(); path(); ink(g, w * .003, '#3a2a1a');
  g.fillStyle = 'rgba(70,50,30,.65)'; g.font = `700 ${w * .034}px ${FONTS.serif}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.letterSpacing = `${w * .006}px`;
  g.fillText('SİNGAPUR', ...p([103.81, 1.415])); g.letterSpacing = '0px';
  g.fillStyle = 'rgba(70,100,120,.7)'; g.font = `italic 700 ${w * .026}px ${FONTS.serif}`; g.fillText('Johor Boğazı', ...p([103.7, 1.475])); g.fillText('Singapur Boğazı', ...p([103.9, 1.235]));
  g.strokeStyle = 'rgba(60,40,20,.6)'; g.lineWidth = w * .004; g.strokeRect(w * .015, h * .02, w * .97, h * .96);
  g.fillStyle = '#3a2a1a'; g.font = `700 ${w * .028}px ${FONTS.serif}`; g.textAlign = 'left'; g.fillText('METRO AĞI · ŞEMATİK', w * .04, h * .08);
}
// the two lines, grown by k (0..1); stations as rings
function linesPaint(g, w, h, k) {
  const p = q => { const [u, v] = uvA(q); return [u * w, v * h]; };
  for (const [line, col, k0] of [[NS, '#b8231d', 0], [EW, '#2a6a3a', .25]]) {
    const kk = clamp01((k - k0) / .75); if (kk <= 0) continue;
    const n = (line.length - 1) * kk, i = Math.floor(n), f = n - i;
    g.beginPath(); g.moveTo(...p(line[0])); for (let j = 1; j <= i; j++) g.lineTo(...p(line[j]));
    if (i < line.length - 1) { const a = p(line[i]), b = p(line[i + 1]); g.lineTo(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); }
    g.lineWidth = w * .009; g.strokeStyle = col; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke();
    for (let j = 0; j <= i; j++) { g.beginPath(); g.arc(...p(line[j]), w * .008, 0, 7); g.fillStyle = '#f4ecdc'; g.fill(); ink(g, w * .003); }
  }
}
function oceanPaint(g, w, h) {
  paperTex(g, w, h, { seed: 18, base: '#eadcbe', edge: .45, stains: 8 });
  const p = q => { const [u, v] = uvP(q); return [u * w, v * h]; };
  const path = () => { for (const L of LANDS) { g.moveTo(...p(L[0])); for (const q of L) g.lineTo(...p(q)); g.closePath(); } };
  hatch(g, w, h, path);
  g.beginPath(); path(); ink(g, w * .0025, '#3a2a1a');
  g.fillStyle = 'rgba(70,100,120,.7)'; g.font = `italic 700 ${w * .03}px ${FONTS.serif}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.letterSpacing = `${w * .01}px`;
  g.fillText('PASİFİK OKYANUSU', ...p([185, 22])); g.letterSpacing = '0px';
  g.fillStyle = 'rgba(70,50,30,.65)'; g.font = `700 ${w * .022}px ${FONTS.serif}`; g.fillText('ASYA', ...p([115, 45])); g.fillText('KUZEY AMERİKA', ...p([258, 48]));
  for (const [q, n, dx, dy] of [[SG, 'Singapur', 1, 1], [CHI, 'Chicago', -1, -1]]) { const [x, y] = p(q); g.beginPath(); g.arc(x, y, w * .006, 0, 7); g.fillStyle = '#8e2420'; g.fill(); ink(g, w * .0018);
    g.fillStyle = '#2a1a10'; g.font = `700 ${w * .022}px ${FONTS.ink}`; g.textAlign = dx > 0 ? 'left' : 'right'; g.fillText(n, x + dx * w * .012, y + dy * w * .014); }
  // a small factory on the Chicago dot: roof teeth and a chimney
  const [fx, fy] = p([268.5, 45]); g.fillStyle = '#6a5a4a'; g.beginPath(); g.moveTo(fx - w * .02, fy + w * .012); g.lineTo(fx - w * .02, fy); for (let i = 0; i < 3; i++) { g.lineTo(fx - w * .02 + i * w * .013 + w * .013, fy - w * .008); g.lineTo(fx - w * .02 + (i + 1) * w * .013, fy); } g.lineTo(fx + w * .02, fy + w * .012); g.closePath(); g.fill(); ink(g, w * .0015);
  g.fillRect(fx + w * .012, fy - w * .02, w * .005, w * .022);
  g.strokeStyle = 'rgba(60,40,20,.6)'; g.lineWidth = w * .003; g.strokeRect(w * .012, h * .02, w * .976, h * .96);
}
function routeInit() {
  if (ROUTE) return; ROUTE = [];
  for (let i = 0; i <= 80; i++) { const t = i / 80; ROUTE.push([lerp(SG[0], CHI[0], t) + Math.sin(t * Math.PI) * 4, lerp(SG[1], CHI[1], t) + Math.sin(t * Math.PI) * 14]); }
}
function routePaint(g, w, h, k) {
  routeInit(); const n = Math.max(1, Math.round(k * (ROUTE.length - 1)));
  const p = q => { const [u, v] = uvP(q); return [u * w, v * h]; };
  g.beginPath(); g.moveTo(...p(ROUTE[0])); for (let i = 1; i <= n; i++) g.lineTo(...p(ROUTE[i]));
  g.lineWidth = w * .0045; g.strokeStyle = '#8e2420'; g.lineCap = 'round'; g.setLineDash([w * .012, w * .007]); g.stroke(); g.setLineDash([]);
}
const tipUV = k => { routeInit(); return uvP(ROUTE[Math.max(1, Math.round(k * (ROUTE.length - 1)))]); };

export async function setup(ctx, G) {
  S = {};
  const THREE = ctx.THREE;
  flat(card(G, 6, 4, (g, w, h) => { woodTex(g, w, h, { seed: 31, base: '#6a4628', planks: 7 }); const gr = g.createRadialGradient(w * .4, h * .4, 0, w * .4, h * .4, w * .7); gr.addColorStop(0, 'rgba(255,246,226,.25)'); gr.addColorStop(1, 'rgba(255,246,226,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, { pos: [0, -.002, 0], px: 200, order: 0 }));
  S.ada = new THREE.Group(); G.add(S.ada);
  flat(card(S.ada, A.W, A.H, islandPaint, { pos: [0, 0, 0], px: 1300, order: 2 }));
  S.lines = flat(card(S.ada, A.W, A.H, (g, w, h, k) => linesPaint(g, w, h, k ?? 0), { pos: [0, .002, 0], px: 1100, order: 3 }));
  S.oky = new THREE.Group(); G.add(S.oky);
  flat(card(S.oky, P.W, P.H, oceanPaint, { pos: [0, 0, 0], px: 900, order: 2 }));
  S.route = flat(card(S.oky, P.W, P.H, (g, w, h, k) => routePaint(g, w, h, k ?? 0), { pos: [0, .002, 0], px: 800, order: 3 }));
  S.pack = card(S.oky, .1, .05, (g, w, h) => gumPack(g, w / 2, h / 2, w * .9, h * .8, { col: '#3aa37a' }), { pos: [0, .03, 0], px: 2000, order: 6 });
}
const glide = x => .25 * x + .75 * smoother(x);
const keyed = (m, k) => { if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(k); } };
export function frame(tl, ctx, G, info) {
  const v = info.v, k = glide(clamp01(tl / info.dur));
  S.ada.visible = v === 'ada'; S.oky.visible = v === 'okyanus';
  const look0 = { bg: '#d8d0c0', coc: 7, range: .8, nearK: 1.1, bloom: .45, bloomAt: 1.1, vignette: .32, grain: .02, sat: 1.0, contrast: 1.03 };
  if (v === 'ada') {
    keyed(S.lines, Math.round(smoother(ramp(tl, .2, info.dur - .3)) * 80) / 80);
    const c = [(uvA([103.84, 1.33])[0] - .5) * A.W, (uvA([103.84, 1.33])[1] - .5) * A.H];
    setCam(ctx.cam, { pos: [c[0] + lerp(.05, .0, k), lerp(1.15, .9, k), c[1] + lerp(.6, .45, k)], look: [c[0], 0, c[1] - .02], fov: 34, roll: .015 });
    return { ...look0, focus: ctx.cam.position.distanceTo(S.lines.position) };
  }
  const grow = smoother(ramp(tl, .3, info.dur - .5)), key = Math.round(grow * 120) / 120;
  keyed(S.route, key);
  const [u, vv] = tipUV(Math.max(.01, key)), tx = (u - .5) * P.W, tz = (vv - .5) * P.H;
  S.pack.position.set(tx, .03, tz - .01);
  // close on Singapore, pull back to the whole ocean while the line crosses, end a little closer to Chicago
  const a = smoother(ramp(tl, .2, 1.8)), b = smoother(ramp(tl, 2.8, info.dur));
  const [cu, cv] = uvP(CHI), cx = (cu - .5) * P.W, cz = (cv - .5) * P.H;
  const lx = lerp(lerp(tx, .1, a), lerp(cx, .1, .45), b), lz = lerp(lerp(tz, 0, a), lerp(cz, 0, .45), b), h = lerp(lerp(.7, 2.0, a), 1.45, b);
  setCam(ctx.cam, { pos: [lx + .05, h, lz + h * .5], look: [lx, 0, lz], fov: 34, roll: .015 });
  return { ...look0, focus: ctx.cam.position.distanceTo(S.pack.position) };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'ada' && tl > .4) hangTag(g, '1987', 300, 190, { w: 240, h: 116, ax: 280, ay: -10, rot: -.05, sub: 'EN PAHALI PROJE' });
  if (info.v === 'okyanus' && tl > 2.6) hangTag(g, 'CHICAGO', 1540, 200, { w: 360, h: 124, ax: 1570, ay: -10, rot: .05, sub: 'SAKIZ ŞİRKETİ' });
}
export const CUES = info => info.v === 'ada' ? [{ t: .2, k: 'kalem', dur: 2.2 }] : [{ t: .3, k: 'kalem', dur: 3.2 }, { t: .4, k: 'ruzgar', dur: 3 }];
