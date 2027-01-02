// masa : documents on a desk (the style's "belge yakın planı": the number or the rule stands on screen as a document).
//   'karar' night, one desk lamp: the 1914 order of the Postmaster General lies on the desk; a stamp comes down at
//           tl 1.35 and leaves a red YASAK. Camera kick on impact, slow push                                  (L10)
//   'liste' day: the parcel post rules of 1913, "Kabul edilmez: patlayıcı, zehir, canlı hayvan". A red pencil adds
//           "İnsan?" and circles it: nothing in the list                                                         (D05)
//   'yasak' day: the stamped 1914 order; the camera slides right to a parcel tag of 1915 (Edna, 15 cents)        (D09)
// The text of the order on screen is a paraphrase (KAYNAKLAR.md: Burleson barred people from the mail in 1914).
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, PAL, glowTex, woodTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { OUT } from '/engine/src/kukla.js';
import { stampPaint } from './_kadro.js';

const WARM = '255,184,96';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w, col = OUT) { g.lineWidth = w; g.strokeStyle = col; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }
const flat = m => { m.rotation.set(-Math.PI / 2, 0, 0); return m; };

// ---------------------------------------------------------------- painters
function typed(g, x, y, text, size, { bold = false, col = '#2a2018', align = 'left' } = {}) { g.fillStyle = col; g.font = `${bold ? 700 : 400} ${size}px ${FONTS.serif}`; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(text, x, y); }
// the 1914 order (w .6 x h .8 world): letterhead, date, three typed lines, a signature, the red YASAK stamp (k 0..1)
function orderPaint(g, w, h, { yasak = 0 } = {}) {
  paperTex(g, w, h, { seed: 4, base: '#efe4cc', edge: .3, stains: 4 });
  const u = w / 100;
  typed(g, w / 2, u * 9, 'POSTA GENEL MÜDÜRLÜĞÜ', u * 5.2, { bold: true, align: 'center' });
  typed(g, w / 2, u * 15, 'WASHINGTON', u * 3.4, { align: 'center', col: '#5a4a3a' });
  g.strokeStyle = '#2a2018'; g.lineWidth = u * .4; g.beginPath(); g.moveTo(u * 10, u * 19); g.lineTo(u * 90, u * 19); g.stroke();
  typed(g, u * 90, u * 25, '1914', u * 4, { align: 'right' });
  typed(g, u * 10, u * 33, 'Bütün posta müdürlerine:', u * 4.2, { bold: true });
  const lines = ['Bundan böyle hiçbir insan,', 'yaşı ne olursa olsun,', 'posta ile kabul edilmeyecektir.'];
  lines.forEach((l, i) => typed(g, u * 10, u * (43 + i * 8), l, u * 4.6));
  // signature
  g.strokeStyle = '#1e2a4a'; g.lineWidth = u * .6; g.beginPath(); g.moveTo(u * 55, u * 88); g.bezierCurveTo(u * 60, u * 78, u * 64, u * 94, u * 68, u * 84); g.bezierCurveTo(u * 72, u * 78, u * 76, u * 92, u * 84, u * 85); g.stroke();
  typed(g, u * 70, u * 94, 'A. S. Burleson', u * 3.4, { align: 'center', col: '#5a4a3a' });
  if (yasak > 0) {
    g.save(); g.translate(u * 40, u * 76); g.rotate(-.18); g.globalAlpha = Math.min(1, yasak * 1.2);
    const s = 1 + (1 - yasak) * .25; g.scale(s, s);
    g.strokeStyle = 'rgba(176,30,26,.88)'; g.lineWidth = u * 1.6; g.beginPath(); g.roundRect(-u * 24, -u * 9, u * 48, u * 18, u * 3); g.stroke();
    g.lineWidth = u * .6; g.beginPath(); g.roundRect(-u * 21.5, -u * 6.8, u * 43, u * 13.6, u * 2); g.stroke();
    g.fillStyle = 'rgba(176,30,26,.88)'; g.font = `700 ${u * 10}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('YASAK', 0, u * .6);
    // ink speckle
    const R = rng(3); g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 60; i++) { g.beginPath(); g.arc((R() - .5) * u * 48, (R() - .5) * u * 18, u * R() * .7, 0, 7); g.fill(); } g.globalCompositeOperation = 'source-over';
    g.restore();
  }
}
// the 1913 rules page (w .62 x h .82): two lists; pencil k 0..1 writes "İnsan?" and circles it
function rulesPaint(g, w, h, { pencil = 0 } = {}) {
  paperTex(g, w, h, { seed: 8, base: '#f2e8d2', edge: .25, stains: 3 });
  const u = w / 100;
  typed(g, w / 2, u * 9, 'KOLİ POSTASI', u * 6.4, { bold: true, align: 'center' });
  typed(g, w / 2, u * 16, 'KURALLAR · 1 OCAK 1913', u * 3.6, { align: 'center', col: '#6a5a4a' });
  g.strokeStyle = '#2a2018'; g.lineWidth = u * .4; g.beginPath(); g.moveTo(u * 10, u * 20); g.lineTo(u * 90, u * 20); g.stroke();
  typed(g, u * 10, u * 28, 'Kabul edilir:', u * 4.4, { bold: true });
  ['kitap, tohum, alet', 'yumurta, tereyağı', 'ilaç, giysi'].forEach((l, i) => typed(g, u * 14, u * (36 + i * 7), '· ' + l, u * 4.2));
  typed(g, u * 10, u * 62, 'Kabul edilmez:', u * 4.4, { bold: true });
  ['patlayıcı, zehir', 'canlı hayvan'].forEach((l, i) => typed(g, u * 14, u * (70 + i * 7), '· ' + l, u * 4.2));
  if (pencil > 0) {
    // the red pencil writes under the list, then circles it
    const txt = 'İnsan?'; g.font = `700 ${u * 7}px ${FONTS.card}`; const n = Math.round(clamp01(pencil / .6) * txt.length);
    g.fillStyle = '#b8231d'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(txt.slice(0, n), u * 52, u * 88);
    const c = clamp01((pencil - .6) / .4);
    if (c > 0) { g.strokeStyle = '#b8231d'; g.lineWidth = u * .8; g.lineCap = 'round'; g.beginPath(); g.ellipse(u * 65, u * 88, u * 19, u * 7, -.06, -1.2, -1.2 + c * 6.6); g.stroke(); }
  }
}
// Edna's parcel tag (1915): kraft card on a string, stamps for 15 cents
function ednaTag(g, w, h) {
  const u = w / 100;
  g.beginPath(); g.moveTo(u * 14, u * 4); g.lineTo(u * 96, u * 4); g.lineTo(u * 96, h - u * 4); g.lineTo(u * 14, h - u * 4); g.lineTo(u * 3, h * .68); g.lineTo(u * 3, h * .32); g.closePath();
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#cfa46a'], [1, '#b88a52']]); g.fill(); ink(g, u * .8);
  g.beginPath(); g.arc(u * 11, h / 2, u * 3, 0, 7); g.fillStyle = '#efe3c6'; g.fill(); ink(g, u * .6);
  g.fillStyle = '#2a1a10'; g.font = `700 ${u * 9}px ${FONTS.ink}`; g.textAlign = 'left'; g.textBaseline = 'middle';
  g.fillText('Edna, 6 yaşında', u * 20, h * .24); g.font = `700 ${u * 6.4}px ${FONTS.ink}`; g.fillText('Pensacola → Virginia', u * 20, h * .43);
  g.fillText('1915', u * 20, h * .6);
  stampPaint(g, u * 58, h * .72, u * 13, { val: '10¢' }); stampPaint(g, u * 74, h * .72, u * 13, { val: '5¢' });
}
function deskPaint(g, w, h, day) {
  woodTex(g, w, h, { seed: 12, base: day ? '#6a4628' : '#3a2414', planks: 5 });
  if (day) { pool(g, w * .25, h * .3, w * .7, .22, '255,246,226'); g.fillStyle = 'rgba(30,40,60,.06)'; g.fillRect(0, 0, w, h); }
  else { pool(g, w * .45, h * .45, w * .45, .55); g.fillStyle = lg(g, 0, 0, w, h, [[0, 'rgba(0,0,0,.4)'], [.5, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.45)']]); g.fillRect(0, 0, w, h); }
}
// side props: inkwell, pen, a pencil, the desk lamp base
function inkwell(g, w, h) { g.beginPath(); g.ellipse(w / 2, h / 2, w * .4, h * .4, 0, 0, 7); g.fillStyle = lg(g, 0, 0, w, h, [[0, '#3a4a5a'], [1, '#101820']]); g.fill(); ink(g, w * .04); g.beginPath(); g.ellipse(w / 2, h / 2, w * .16, h * .16, 0, 0, 7); g.fillStyle = '#060608'; g.fill(); g.fillStyle = 'rgba(255,255,255,.4)'; g.beginPath(); g.ellipse(w * .36, h * .34, w * .08, h * .05, -.6, 0, 7); g.fill(); }
function pencil(g, w, h, col = '#b8231d') { g.beginPath(); g.moveTo(0, h * .3); g.lineTo(w * .86, h * .3); g.lineTo(w, h * .5); g.lineTo(w * .86, h * .7); g.lineTo(0, h * .7); g.closePath(); g.fillStyle = col; g.fill(); ink(g, h * .08); g.fillStyle = '#e8c890'; g.beginPath(); g.moveTo(w * .86, h * .3); g.lineTo(w, h * .5); g.lineTo(w * .86, h * .7); g.closePath(); g.fill(); g.fillStyle = '#2a1a10'; g.beginPath(); g.moveTo(w * .95, h * .42); g.lineTo(w, h * .5); g.lineTo(w * .95, h * .58); g.closePath(); g.fill(); }
// the rubber stamp seen from above-front: wooden knob, handle, base
function stampTool(g, w, h) {
  g.beginPath(); g.ellipse(w / 2, h * .16, w * .3, h * .14, 0, 0, 7); g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#5a3a22'], [.5, '#a8784a'], [1, '#4a2e18']]); g.fill(); ink(g, w * .03);
  g.beginPath(); g.rect(w * .4, h * .26, w * .2, h * .42); g.fillStyle = '#6a4428'; g.fill(); ink(g, w * .03);
  g.beginPath(); g.rect(w * .08, h * .68, w * .84, h * .2); g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#3a2a20'], [.5, '#6a5040'], [1, '#2a1e16']]); g.fill(); ink(g, w * .03);
  g.fillStyle = '#8a1a16'; g.fillRect(w * .1, h * .87, w * .8, h * .06);
}

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  S.deskN = flat(card(G, 3, 2, (g, w, h) => deskPaint(g, w, h, false), { pos: [0, 0, 0], px: 500, order: 0 }));
  S.deskD = flat(card(G, 3, 2, (g, w, h) => deskPaint(g, w, h, true), { pos: [0, 0, 0], px: 500, order: 0 }));
  S.order = flat(card(G, .6, .8, (g, w, h, o) => orderPaint(g, w, h, o || {}), { pos: [-.05, .004, 0], px: 1600, order: 5 })); S.order.rotation.z = .04;
  S.rules = flat(card(G, .62, .82, (g, w, h, o) => rulesPaint(g, w, h, o || {}), { pos: [0, .004, 0], px: 1600, order: 5 })); S.rules.rotation.z = -.03;
  S.tag = flat(card(G, .42, .22, ednaTag, { pos: [.62, .005, .1], px: 1800, order: 6 })); S.tag.rotation.z = -.12;
  S.string = flat(card(G, .5, .2, (g, w, h) => { g.strokeStyle = '#e8dcc0'; g.lineWidth = h * .03; g.beginPath(); g.moveTo(0, h * .2); g.bezierCurveTo(w * .4, h * .9, w * .7, h * .1, w, h * .55); g.stroke(); }, { pos: [.25, .0045, .08], px: 900, order: 5 }));
  S.inkwell = flat(card(G, .14, .14, inkwell, { pos: [.48, .006, -.32], px: 1200, order: 6 }));
  S.pencil = flat(card(G, .26, .03, (g, w, h) => pencil(g, w, h), { pos: [.4, .006, .25], px: 1600, order: 7 }));
  S.pen = flat(card(G, .28, .03, (g, w, h) => pencil(g, w, h, '#2a2a34'), { pos: [-.5, .006, .3], px: 1600, order: 7 })); S.pen.rotation.z = .5;
  S.stamp = card(G, .16, .2, stampTool, { pos: [0, .2, 0], px: 1400, order: 20 });
  S.stampSh = flat(card(G, .2, .12, (g, w, h) => { g.filter = `blur(${h * .15}px)`; g.fillStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.ellipse(w / 2, h / 2, w * .35, h * .3, 0, 0, 7); g.fill(); }, { pos: [0, .005, 0], px: 600, order: 8 }));
  S.halo = card(G, 2.2, 2.2, (g, w, h) => glowTex(g, w, h, WARM, .12), { pos: [-.7, .6, -.7], add: true, order: 30 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const paintOnce = (m, o) => { const k = JSON.stringify(o); if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(o); } };
const HIT = 1.35;
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur)), day = v !== 'karar';
  S.deskN.visible = !day; S.deskD.visible = day; S.halo.visible = !day;
  S.order.visible = v !== 'liste'; S.rules.visible = v === 'liste';
  S.tag.visible = S.string.visible = v === 'yasak'; S.pencil.visible = v === 'liste'; S.inkwell.visible = true; S.pen.visible = v !== 'liste';
  S.stamp.visible = S.stampSh.visible = v === 'karar';
  let kick = 0;
  if (v === 'karar') {
    // the stamp comes down (1.0 -> 1.35), hits, lifts away (1.55 -> 2.1)
    const down = smoother(ramp(tl, .9, HIT)), up = smoother(ramp(tl, 1.55, 2.1));
    const y = lerp(.42, .1, down) + up * .45, x = lerp(.18, -.03, down) + up * .25;
    S.stamp.position.set(x, y, .17); S.stampSh.position.set(x, .005, .17); S.stampSh.material.opacity = clamp01(1 - (y - .1) * 2.5);
    paintOnce(S.order, { yasak: tl > HIT ? Math.min(1, (tl - HIT) / .08) : 0 });
    kick = tl > HIT && tl < HIT + .22 ? Math.sin((tl - HIT) * 60) * (1 - (tl - HIT) / .22) : 0;
    setCam(ctx.cam, { pos: [lerp(.05, .0, k), lerp(.95, .78, k) - kick * .006, lerp(.62, .5, k)], look: [-.03, 0, .02], fov: 34, roll: .03 });
    S.halo.material.opacity = .5 + .05 * Math.sin(t * 5);
    return { bg: '#07050a', focus: ctx.cam.position.distanceTo(S.order.position), coc: 9, range: .4, nearK: 1.4, bloom: .7, bloomAt: .95, vignette: .7, grain: .02, sat: 1.02, contrast: 1.05 };
  }
  if (v === 'liste') {
    const p = clamp01((tl - .9) / 1.4);
    paintOnce(S.rules, { pencil: Math.round(p * 40) / 40 });
    S.pencil.position.set(lerp(.4, .12, smoother(ramp(tl, .4, .9))) + p * .1, .02, lerp(.25, .33, smoother(ramp(tl, .4, .9)))); S.pencil.rotation.z = -.6;
    setCam(ctx.cam, { pos: [lerp(-.05, .03, k), lerp(.9, .74, k), lerp(.52, .45, k)], look: [lerp(0, .04, k), 0, lerp(.02, .12, k)], fov: 34, roll: -.02 });
    return { bg: '#d8d0c0', focus: ctx.cam.position.distanceTo(S.rules.position), coc: 7, range: .4, nearK: 1.2, bloom: .45, bloomAt: 1.1, vignette: .3, grain: .02, sat: 1.0, contrast: 1.03 };
  }
  // yasak: the stamped order, then the slide to Edna's tag
  paintOnce(S.order, { yasak: 1 });
  setCam(ctx.cam, { pos: [lerp(-.02, .56, k), lerp(.82, .6, k), lerp(.55, .42, k)], look: [lerp(-.04, .6, k), 0, lerp(.02, .1, k)], fov: 34, roll: .02 });
  return { bg: '#d8d0c0', focus: ctx.cam.position.distanceTo(k > .5 ? S.tag.position : S.order.position), coc: 7, range: .4, nearK: 1.2, bloom: .45, bloomAt: 1.1, vignette: .3, grain: .02, sat: 1.0, contrast: 1.03 };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'karar' && tl > HIT + .1) hangTag(g, '1914', 1620, 200, { w: 240, h: 110, ax: 1640, ay: -10, rot: .05 });
  if (info.v === 'yasak' && tl > 1.3) hangTag(g, '1915', 1600, 210, { w: 260, h: 116, ax: 1620, ay: -10, rot: .05, sub: 'YASAKTAN BİR YIL SONRA' });
}
export const CUES = info => {
  if (info.v === 'karar') return [{ t: HIT, k: 'muhur' }];
  if (info.v === 'liste') return [{ t: .9, k: 'kalem', dur: .85 }, { t: 1.75, k: 'kalem', dur: .55 }];
  if (info.v === 'yasak') return [{ t: .1, k: 'kagit' }];
  return [];
};
