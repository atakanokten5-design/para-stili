// harita : 1915, Edna (6) goes from Pensacola, Florida, to her father in Virginia by mail train for 15 cents (~720 mi).
// ONE plain movement on a plain map (STIL_KITABI "Harita gerekiyorsa sade tut"): an aged paper map of the American South-East
// lies on a sunny desk; an ink line grows from Pensacola north-east, a tiny train rides its tip, the camera follows and pulls
// back. Not the reference's map languages (no dark world map, no pins and thread, no blue map with a dashed arc).
// The route on screen is schematic: the sources give only the two ends and the distance.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, woodTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { OUT } from '/engine/src/kukla.js';
import { stampPaint } from './_kadro.js';

const LON0 = -91.5, LON1 = -73.5, LAT0 = 24.4, LAT1 = 40.6, KX = Math.cos(33 * Math.PI / 180);
const MW = 1.5, MH = MW * (LAT1 - LAT0) / ((LON1 - LON0) * KX);     // map size (world): equirectangular scaled at 33° N
const uv = (lon, lat) => [(lon - LON0) / (LON1 - LON0), 1 - (lat - LAT0) / (LAT1 - LAT0)];
const COAST = [[-91.5, 29.6], [-90.0, 30.2], [-89.4, 30.25], [-88.5, 30.4], [-87.6, 30.27], [-86.5, 30.4], [-85.6, 30.0], [-85.0, 29.65], [-84.3, 30.05], [-83.6, 29.9], [-83.0, 29.2], [-82.7, 28.0],
  [-82.6, 27.4], [-82.2, 26.7], [-81.8, 26.0], [-81.2, 25.2], [-80.4, 25.2], [-80.1, 25.9], [-80.05, 26.7], [-80.4, 27.8], [-80.6, 28.4], [-80.9, 29.2], [-81.3, 30.0], [-81.4, 30.7], [-81.2, 31.5],
  [-80.6, 32.2], [-79.9, 32.8], [-79.1, 33.4], [-78.5, 33.9], [-77.9, 34.1], [-77.3, 34.6], [-76.5, 34.8], [-75.6, 35.3], [-75.5, 35.9], [-75.9, 36.6], [-76.2, 37.0], [-76.0, 37.8], [-76.3, 38.5],
  [-76.5, 39.3], [-75.6, 39.4], [-75.0, 38.8], [-75.1, 38.3], [-74.8, 39.4], [-74.0, 40.4], [-73.5, 40.6]];
const BORDERS = [
  [[-87.6, 31.0], [-85.0, 31.0], [-84.86, 30.7], [-82.2, 30.57], [-81.9, 30.75]],   // Florida
  [[-85.0, 31.0], [-85.6, 35.0]], [[-88.45, 30.4], [-88.2, 35.0]],                    // Alabama
  [[-91.5, 35.0], [-83.1, 35.0]], [[-83.1, 35.0], [-82.4, 34.4], [-81.4, 32.1], [-80.9, 32.0]], // Tennessee, Georgia
  [[-83.1, 35.0], [-80.9, 35.1], [-78.6, 33.9]], [[-91.5, 36.5], [-83.7, 36.6], [-75.9, 36.55]], // Carolinas, Virginia
  [[-83.7, 36.6], [-82.0, 37.5], [-80.3, 38.0], [-79.0, 39.0], [-77.7, 39.3], [-77.0, 38.8], [-76.3, 38.0]]];
const STATES = [['FLORIDA', -82.1, 28.4], ['GEORGIA', -83.5, 32.6], ['ALABAMA', -86.8, 32.6], ['VIRGINIA', -78.6, 37.5], ['TENNESSEE', -86.4, 35.8], ['KAROLİNA', -79.6, 35.3]];
const PENS = [-87.22, 30.42], VA = [-80.41, 37.13];
const ROUTE = [PENS, [-86.3, 32.37], [-84.39, 33.75], [-83.4, 35.3], [-82.0, 36.3], VA];   // schematic
let S = null, ROUTE_PTS = null;
function ink(g, w, col = OUT) { g.lineWidth = w; g.strokeStyle = col; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }

function mapPaint(g, w, h) {
  paperTex(g, w, h, { seed: 14, base: '#eadcbe', edge: .45, stains: 8 });
  const P = ([lon, lat]) => { const [u, v] = uv(lon, lat); return [u * w, v * h]; };
  // sea: a soft blue-grey wash with hatching off the coast (land = the paper)
  g.beginPath(); const c0 = P(COAST[0]); g.moveTo(c0[0], c0[1]); for (const p of COAST) g.lineTo(...P(p)); g.lineTo(w, 0); g.lineTo(w, h); g.lineTo(0, h); g.closePath();
  g.fillStyle = 'rgba(120,150,170,.32)'; g.fill();
  g.save(); g.clip(); g.strokeStyle = 'rgba(70,100,120,.25)'; g.lineWidth = w * .0015; for (let y = 0; y < h; y += h * .012) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } g.restore();
  g.beginPath(); g.moveTo(...P(COAST[0])); for (const p of COAST) g.lineTo(...P(p)); ink(g, w * .003, '#3a2a1a');
  g.setLineDash([w * .006, w * .005]); for (const b of BORDERS) { g.beginPath(); g.moveTo(...P(b[0])); for (const p of b) g.lineTo(...P(p)); ink(g, w * .0018, 'rgba(60,40,20,.55)'); } g.setLineDash([]);
  g.fillStyle = 'rgba(70,50,30,.6)'; g.font = `700 ${w * .022}px ${FONTS.serif}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.letterSpacing = `${w * .004}px`;
  for (const [n, lon, lat] of STATES) g.fillText(n, ...P([lon, lat]));
  g.letterSpacing = '0px';
  g.fillStyle = 'rgba(70,100,120,.7)'; g.font = `italic 700 ${w * .024}px ${FONTS.serif}`; g.fillText('Meksika Körfezi', ...P([-87.5, 27.0])); g.fillText('Atlas Okyanusu', ...P([-76.5, 31.0]));
  // compass rose
  const [cx, cy] = P([-76.0, 27.0]), r = w * .04; g.strokeStyle = 'rgba(60,40,20,.7)'; g.lineWidth = w * .002; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
  g.beginPath(); g.moveTo(cx, cy - r * 1.3); g.lineTo(cx + r * .2, cy); g.lineTo(cx, cy + r * 1.3); g.lineTo(cx - r * .2, cy); g.closePath(); g.fillStyle = 'rgba(60,40,20,.7)'; g.fill();
  g.font = `700 ${r * .6}px ${FONTS.serif}`; g.fillText('K', cx, cy - r * 1.6);
  // the two ends
  for (const [p, n, dx] of [[PENS, 'Pensacola', -1], [VA, 'Virginia', 1]]) { const [x, y] = P(p); g.beginPath(); g.arc(x, y, w * .007, 0, 7); g.fillStyle = '#8e2420'; g.fill(); ink(g, w * .002);
    g.fillStyle = '#2a1a10'; g.font = `700 ${w * .026}px ${FONTS.ink}`; g.textAlign = dx < 0 ? 'right' : 'left'; g.fillText(n, x + dx * w * .015, y + w * .02); g.textAlign = 'center'; }
  g.strokeStyle = 'rgba(60,40,20,.6)'; g.lineWidth = w * .004; g.strokeRect(w * .015, h * .015, w * .97, h * .97);
  g.fillStyle = '#3a2a1a'; g.font = `700 ${w * .03}px ${FONTS.serif}`; g.fillText('GÜNEY EYALETLERİ · 1915', w * .3, h * .06);
}
// the growing ink line (k 0..1) on a transparent card over the map
function routePaint(g, w, h, k) {
  if (!ROUTE_PTS) { ROUTE_PTS = []; for (let i = 0; i < ROUTE.length - 1; i++) for (let j = 0; j < 20; j++) { const a = ROUTE[i], b = ROUTE[i + 1], c = ROUTE[Math.min(ROUTE.length - 1, i + 2)], t = j / 20;
    ROUTE_PTS.push([lerp(a[0], b[0], t) + Math.sin(t * Math.PI) * .25 * (i % 2 ? 1 : -1), lerp(a[1], b[1], t)]); } ROUTE_PTS.push(ROUTE[ROUTE.length - 1]); void 0; }
  const n = Math.max(1, Math.round(k * (ROUTE_PTS.length - 1)));
  const P = ([lon, lat]) => { const [u, v] = uv(lon, lat); return [u * w, v * h]; };
  g.beginPath(); g.moveTo(...P(ROUTE_PTS[0])); for (let i = 1; i <= n; i++) g.lineTo(...P(ROUTE_PTS[i]));
  g.lineWidth = w * .007; g.strokeStyle = '#8e2420'; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke();
  g.lineWidth = w * .002; g.strokeStyle = 'rgba(255,220,200,.5)'; g.stroke();
}
export function routeTip(k) { const i = Math.max(1, Math.round(k * (ROUTE_PTS.length - 1))); return uv(...ROUTE_PTS[i]); }
// the little train icon (side view, ink)
function trainIcon(g, w, h) {
  g.beginPath(); g.rect(w * .1, h * .35, w * .45, h * .4); g.fillStyle = '#2a2a30'; g.fill(); ink(g, h * .05);
  g.beginPath(); g.rect(w * .55, h * .25, w * .2, h * .5); g.fillStyle = '#3a2a2a'; g.fill(); ink(g, h * .05);
  g.beginPath(); g.rect(w * .18, h * .15, w * .08, h * .2); g.fillStyle = '#1e1e22'; g.fill(); ink(g, h * .04);
  for (const x of [.2, .38, .64]) { g.beginPath(); g.arc(w * x, h * .78, h * .1, 0, 7); g.fillStyle = '#8e2420'; g.fill(); ink(g, h * .04); }
  g.fillStyle = 'rgba(160,160,170,.6)'; for (let i = 0; i < 4; i++) { g.beginPath(); g.ellipse(w * (.2 - i * .05), h * (.1 - i * .02), h * (.08 + i * .02), h * (.06 + i * .015), 0, 0, 7); g.fill(); }
}

export async function setup(ctx, G) {
  S = {};
  const flat = m => { m.rotation.set(-Math.PI / 2, 0, 0); return m; };
  flat(card(G, 4, 3, (g, w, h) => { woodTex(g, w, h, { seed: 31, base: '#6a4628', planks: 6 }); const gr = g.createRadialGradient(w * .3, h * .3, 0, w * .3, h * .3, w * .8); gr.addColorStop(0, 'rgba(255,246,226,.25)'); gr.addColorStop(1, 'rgba(255,246,226,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, { pos: [0, -.002, 0], px: 300, order: 0 }));
  S.map = flat(card(G, MW, MH, mapPaint, { pos: [0, 0, 0], px: 1400, order: 2 }));
  S.route = flat(card(G, MW, MH, (g, w, h, k) => routePaint(g, w, h, k ?? 0), { pos: [0, .002, 0], px: 1000, order: 3 }));
  S.train = card(G, .09, .05, trainIcon, { pos: [0, .03, 0], px: 2400, order: 6 });
  S.tagStamps = flat(card(G, .22, .12, (g, w, h) => { stampPaint(g, w * .3, h * .5, w * .32, { val: '10¢', rot: -.08 }); stampPaint(g, w * .68, h * .5, w * .32, { val: '5¢', rot: .06 }); }, { pos: [.62, .004, .45], px: 1600, order: 4 }));
}
const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const k = glide(clamp01(tl / info.dur)), grow = smoother(ramp(tl, .3, info.dur - .6));
  const key = Math.round(grow * 120) / 120; if (S.route.userData.k !== key) { S.route.userData.k = key; S.route.userData.paint.redraw(key); }
  const [u, v] = routeTip(Math.max(.01, key)), tx = (u - .5) * MW, tz = (v - .5) * MH;
  S.train.position.set(tx, .03, tz - .01);
  const look = [lerp(tx, .0, smoother(ramp(tl, 3.2, info.dur))), 0, lerp(tz, -.05, smoother(ramp(tl, 3.2, info.dur)))];
  const h = lerp(.55, 1.35, smoother(ramp(tl, 2.8, info.dur)));
  setCam(ctx.cam, { pos: [look[0] + .05, h, look[2] + h * .55], look, fov: 34, roll: .015 });
  return { bg: '#d8d0c0', focus: ctx.cam.position.distanceTo(S.train.position), coc: 7, range: .8, nearK: 1.1, bloom: .45, bloomAt: 1.1, vignette: .32, grain: .02, sat: 1.0, contrast: 1.03 };
}
export function overlay(g, tl, ctx, info) {
  if (tl > .4) hangTag(g, '1915', 300, 190, { w: 230, h: 110, ax: 280, ay: -10, rot: -.05, sub: 'EDNA, 6 YAŞINDA' });
  if (tl > 3.0) hangTag(g, '~1.160 KM', 1540, 210, { w: 380, h: 124, ax: 1570, ay: -10, rot: .05, sub: 'PUL: 15 SENT' });
}
export const CUES = [{ t: .3, k: 'kalem', dur: 4.6 }, { t: .4, k: 'saat' }];
