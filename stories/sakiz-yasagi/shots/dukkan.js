// dukkan : shops. A corner shop (day 1992 and its window at night) and a pharmacy (2004).
//   'raf'    January 1992: the shopkeeper sweeps the gum packs off the counter rack into a box, the shutter comes down (L07)
//   'sokak'  night street: a teenager chews and blows a small bubble; a policeman walks past and does nothing; in the
//            shop window behind them the gum rack is empty                                                       (L08)
//   'eczane' 2004: the pharmacist puts ONE pack on the counter: TEDAVİ AMAÇLI; the shelf behind holds medicines     (D12)
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, woodTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, blink, talk, OUT } from '/engine/src/kukla.js';
import { KADRO, kalabalik, gumPack, packPile, gumBlob, ink, GUM } from './_kadro.js';

const WARM = '255,196,120', COOL = '226,240,255', PINK = '255,140,180';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- painters
// shop interior back wall (8 x 3.2): shelves of tins and bottles, a calendar, a fan
function shopWall(g, w, h) {
  const u = w / 8, R = rng(5);
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#e8dcc0'], [1, '#c8b898']]); g.fillRect(0, 0, w, h);
  for (let r = 0; r < 4; r++) { const y = h * (.2 + r * .2); g.fillStyle = '#7a5434'; g.fillRect(u * .4, y, w - u * .8, u * .06);
    for (let x = u * .5; x < w - u * .6; x += u * (.18 + R() * .12)) { const ih = u * (.2 + R() * .2), iw = u * (.12 + R() * .1); g.fillStyle = ['#c0392f', '#3a7a5a', '#e8b84a', '#4a6aa8', '#e8e4da', '#8a5a3a'][Math.floor(R() * 6)];
      g.beginPath(); g.roundRect(x, y - ih, iw, ih, iw * .15); g.fill(); g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = u * .008; g.stroke(); g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(x + iw * .15, y - ih * .7, iw * .7, ih * .25); } }
  pool(g, w * .5, h * .1, w * .6, .3);
  g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, 0, w, h);
}
// the counter rack of gum (w .6 x h .5): a wire stand with three tiers of packs; n = packs left (0..18)
function rackPaint(g, w, h, n) {
  g.strokeStyle = '#8a8e96'; g.lineWidth = w * .015; g.strokeRect(w * .05, h * .05, w * .9, h * .9);
  for (let r = 0; r < 3; r++) { const y = h * (.32 + r * .29); g.beginPath(); g.moveTo(w * .05, y); g.lineTo(w * .95, y); g.stroke(); }
  const cols = ['#3aa37a', '#e05a4a', '#4a7ad0', '#e8b84a', '#9a5ad0', GUM];
  for (let i = 0; i < n; i++) { const r = Math.floor(i / 6), c = i % 6; gumPack(g, w * (.15 + c * .14), h * (.25 + r * .29), w * .13, h * .1, { col: cols[(i + r) % 6], label: ['NANE', 'MEYVE', 'TARÇIN'][i % 3], rot: -.05 + (i % 3) * .05 }); }
  g.fillStyle = '#c0392f'; g.fillRect(w * .1, h * .0, w * .8, h * .1); g.fillStyle = '#f4f0e4'; g.font = `700 ${h * .07}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAKIZ', w / 2, h * .05);
}
function counterPaint(g, w, h) { woodTex(g, w, h, { seed: 8, base: '#6a4428', planks: 1 }); g.fillStyle = '#4a3020'; g.fillRect(0, 0, w, h * .1); g.beginPath(); g.rect(0, 0, w, h); ink(g, h * .02); }
function boxPaint(g, w, h) { g.beginPath(); g.moveTo(0, h * .2); g.lineTo(w, h * .2); g.lineTo(w * .95, h); g.lineTo(w * .05, h); g.closePath(); g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#c8a06a'], [1, '#9a7448']]); g.fill(); ink(g, h * .03);
  g.fillStyle = '#5a3a1e'; g.font = `700 ${h * .18}px ${FONTS.ink}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('İADE', w / 2, h * .6); }
// the rolling shutter (w 8 x h 3.2): ribbed steel; it is lowered by moving the card
function shutterPaint(g, w, h) { g.fillStyle = '#8a9098'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += h * .03) { g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(0, y, w, h * .008); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(0, y + h * .015, w, h * .006); }
  g.fillStyle = '#4a4e56'; g.fillRect(0, h * .96, w, h * .04); g.fillStyle = '#c0392f'; g.font = `700 ${h * .06}px ${FONTS.ui}`; g.textAlign = 'center'; g.fillText('KAPALI', w / 2, h * .62); }
// night street (12 x 4.5): shop fronts; the middle one is our shop with its window and an EMPTY gum rack
function streetPaint(g, w, h) {
  const u = w / 12, X = x => (x + 6) * u, Y = y => h - y * u;
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#141a2e'], [1, '#24283e']]); g.fillRect(0, 0, w, h);
  const fronts = [[-6, -2.4, '#3a3048'], [-2.4, 2.4, '#4a3a30'], [2.4, 6, '#2e3a44']];
  for (const [x0, x1, c] of fronts) { g.fillStyle = c; g.fillRect(X(x0), Y(4.2), (x1 - x0) * u, 4.2 * u); g.strokeStyle = 'rgba(0,0,0,.5)'; g.lineWidth = u * .02; g.strokeRect(X(x0), Y(4.2), (x1 - x0) * u, 4.2 * u);
    for (let i = 0; i < 3; i++) { g.fillStyle = 'rgba(255,200,130,.65)'; g.fillRect(X(x0 + .4 + i * (x1 - x0 - .8) / 3), Y(3.8), u * .5, u * .55); } }
  // our shop window
  g.fillStyle = 'rgba(255,214,150,.85)'; g.fillRect(X(-1.8), Y(2.4), u * 3.6, u * 1.8);
  pool(g, X(0), Y(1.5), u * 3, .35);
  // the empty gum rack in the window
  g.strokeStyle = '#6a6e76'; g.lineWidth = u * .03; g.strokeRect(X(-.4), Y(2.05), u * .8, u * .9); for (let r = 0; r < 3; r++) { g.beginPath(); g.moveTo(X(-.4), Y(1.85 - r * .3 + .1)); g.lineTo(X(.4), Y(1.85 - r * .3 + .1)); g.stroke(); }
  g.fillStyle = '#c0392f'; g.fillRect(X(-.36), Y(2.12), u * .72, u * .1); g.fillStyle = '#f4f0e4'; g.font = `700 ${u * .07}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAKIZ', X(0), Y(2.07));
  g.fillStyle = '#3a2a1a'; g.font = `700 ${u * .1}px ${FONTS.ink}`; g.fillText('YOK', X(0), Y(1.55));
  g.strokeStyle = '#2a1e16'; g.lineWidth = u * .05; g.strokeRect(X(-1.8), Y(2.4), u * 3.6, u * 1.8); g.beginPath(); g.moveTo(X(0), Y(2.4)); g.lineTo(X(0), Y(.6)); g.stroke();
  // awning
  g.fillStyle = '#2a6a5a'; g.beginPath(); g.moveTo(X(-2.2), Y(2.6)); g.lineTo(X(2.2), Y(2.6)); g.lineTo(X(2.0), Y(2.9)); g.lineTo(X(-2.0), Y(2.9)); g.closePath(); g.fill(); ink(g, u * .02);
  for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#e8e4da' : '#2a6a5a'; g.fillRect(X(-2.2 + i * .55), Y(2.6), u * .55, u * .12); }
  g.fillStyle = '#5a5a66'; g.fillRect(0, Y(.6), w, u * .6);
}
// a street lamp (w .3 x h 3.2)
function lampPost(g, w, h) { g.fillStyle = '#2a2e36'; g.fillRect(w * .44, h * .08, w * .12, h * .92); g.beginPath(); g.rect(w * .44, h * .08, w * .12, h * .92); ink(g, w * .03); g.fillStyle = '#ffe8b0'; g.beginPath(); g.ellipse(w / 2, h * .07, w * .35, h * .04, 0, 0, 7); g.fill(); ink(g, w * .03); }
// pharmacy wall (8 x 3.2): white shelves with boxes, a green cross-free sign "ECZANE" (a plain pill icon)
function pharmWall(g, w, h) {
  const u = w / 8, R = rng(9);
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#eef2f0'], [1, '#d4dcd8']]); g.fillRect(0, 0, w, h);
  g.fillStyle = '#2a7a5a'; g.beginPath(); g.roundRect(w * .38, h * .06, w * .24, h * .12, h * .02); g.fill(); ink(g, u * .02);
  g.fillStyle = '#f4f2ea'; g.font = `700 ${h * .07}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ECZANE', w / 2, h * .12);
  for (let r = 0; r < 3; r++) { const y = h * (.42 + r * .2); g.fillStyle = '#c8ccc8'; g.fillRect(u * .3, y, w - u * .6, u * .05);
    for (let x = u * .4; x < w - u * .5; x += u * (.2 + R() * .1)) { const bh = u * (.18 + R() * .12), bw = u * (.14 + R() * .08); g.fillStyle = ['#f4f2ea', '#d8e8f0', '#f0e0e8', '#e0f0e4'][Math.floor(R() * 4)];
      g.fillRect(x, y - bh, bw, bh); g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = u * .006; g.strokeRect(x, y - bh, bw, bh); g.fillStyle = ['#3a8a6a', '#4a6aa8', '#c0392f'][Math.floor(R() * 3)]; g.fillRect(x + bw * .15, y - bh * .7, bw * .7, bh * .12); } }
  pool(g, w * .5, 0, w * .6, .25, '255,255,250');
}
function pharmCounter(g, w, h) { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#f4f4f0'], [1, '#c8ccd0']]); g.fillRect(0, 0, w, h); g.fillStyle = '#2a7a5a'; g.fillRect(0, h * .1, w, h * .06); g.beginPath(); g.rect(0, 0, w, h); ink(g, h * .02); }
function rxPack(g, w, h) { gumPack(g, w / 2, h * .42, w * .8, h * .42, { col: '#4a9ac8', label: 'NİKOTİN', glow: .4 });
  g.save(); g.translate(w * .5, h * .82); g.fillStyle = '#f4f0e4'; g.fillRect(-w * .42, -h * .1, w * .84, h * .2); g.strokeStyle = OUT; g.lineWidth = h * .02; g.strokeRect(-w * .42, -h * .1, w * .84, h * .2);
  g.fillStyle = '#2a7a5a'; g.font = `700 ${h * .11}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('TEDAVİ AMAÇLI', 0, h * .005); g.restore(); }

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  const THREE = ctx.THREE;
  // ---- the shop by day
  const D = new THREE.Group(); G.add(D); S.shop = D;
  card(D, 8, 3.2, shopWall, { pos: [0, 1.6, -2.2], px: 180, order: 1 });
  card(D, 8, 4, (g, w, h) => { woodTex(g, w, h, { seed: 3, base: '#5a3c26', planks: 12, vertical: true }); pool(g, w / 2, h * .2, w * .4, .3); }, { pos: [0, 0, .4], rot: [-Math.PI / 2, 0, 0], px: 90, order: 0 });
  S.bakkal = kuklaCard(D, KADRO.bakkal, { h: 1.72, pos: [-.55, 0, -1.3], order: 10, px: 420, wide: 1.1 });
  card(D, 2.6, .5, (g, w, h) => { woodTex(g, w, h, { seed: 9, base: '#7a5434', planks: 2 }); pool(g, w * .5, h * .5, w * .4, .3); }, { pos: [0, .68, -.75], rot: [-Math.PI / 2, 0, 0], px: 250, order: 12 });
  card(D, 2.6, .68, counterPaint, { pos: [0, .34, -.5], px: 250, order: 13 });
  S.rack = card(D, .6, .5, (g, w, h, n) => rackPaint(g, w, h, n ?? 18), { pos: [.35, .93, -.75], px: 900, order: 15 });
  S.box = card(D, .5, .3, boxPaint, { pos: [-.85, .83, -.7], px: 800, order: 16 });
  S.flying = [0, 1, 2].map(i => card(D, .1, .04, (g, w, h) => gumPack(g, w / 2, h / 2, w * .95, h * .9, { col: ['#3aa37a', '#e05a4a', '#e8b84a'][i] }), { pos: [0, 0, 0], px: 900, order: 17 + i }));
  S.shutter = card(D, 8, 3.2, shutterPaint, { pos: [0, 1.6, .3], px: 160, order: 40 });
  // ---- the street at night
  const N = new THREE.Group(); G.add(N); S.street = N;
  card(N, 12, 4.5, streetPaint, { pos: [0, 2.25, -3], px: 160, order: 1 });
  card(N, 12, 5, (g, w, h) => { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#3a3a48'], [1, '#2a2a36']]); g.fillRect(0, 0, w, h); pool(g, w * .45, h * .3, w * .3, .3); const R = rng(4); for (let i = 0; i < 200; i++) { g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(R() * w, R() * h, w * .004, w * .002); } }, { pos: [0, 0, -.5], rot: [-Math.PI / 2, 0, 0], px: 80, order: 0 });
  S.lamp = card(N, .3, 3.2, lampPost, { pos: [-2.2, 1.6, -1.6], px: 200, order: 5 });
  S.lampHalo = card(N, 3, 3, (g, w, h) => glowTex(g, w, h, WARM, .14), { pos: [-2.2, 3.0, -1.5], add: true, order: 6 });
  S.genc = kuklaCard(N, KADRO.genc, { h: 1.6, pos: [-.7, 0, -1.0], order: 20, px: 420, wide: 1.1 });
  S.polis = kuklaCard(N, KADRO.polis, { h: 1.78, pos: [2, 0, -1.7], order: 18, px: 420, wide: 1.1 });
  S.bubble = card(N, .22, .22, (g, w, h, k) => { const r = w * .4 * (k ?? 0); if (r > 1) { gumBlob(g, w / 2, h / 2, r, { glow: .3, seed: 9 }); } }, { pos: [-.7, .86, -.95], px: 500, order: 24 });
  // ---- the pharmacy
  const F = new THREE.Group(); G.add(F); S.pharm = F;
  card(F, 8, 3.2, pharmWall, { pos: [0, 1.6, -2.2], px: 180, order: 1 });
  card(F, 8, 4, (g, w, h) => { g.fillStyle = '#d8dcd8'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(0,0,0,.06)'; for (let x = 0; x < w; x += w * .05) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } }, { pos: [0, 0, .4], rot: [-Math.PI / 2, 0, 0], px: 90, order: 0 });
  S.eczaci = kuklaCard(F, KADRO.eczaci, { h: 1.7, pos: [.2, 0, -1.3], order: 10, px: 420, wide: 1.1 });
  card(F, 2.6, .5, (g, w, h) => { g.fillStyle = '#f0f0ec'; g.fillRect(0, 0, w, h); pool(g, w * .5, h * .5, w * .4, .2, '255,255,250'); }, { pos: [0, .7, -.75], rot: [-Math.PI / 2, 0, 0], px: 250, order: 12 });
  card(F, 2.6, .7, pharmCounter, { pos: [0, .35, -.5], px: 250, order: 13 });
  S.rx = card(F, .34, .2, rxPack, { pos: [0, .79, -.65], px: 1400, order: 16 });
  S.rxHalo = card(F, 1.0, .7, (g, w, h) => glowTex(g, w, h, '200,230,255', .16), { pos: [0, .8, -.6], add: true, order: 17 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const keyed = (m, k) => { if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(k); } };
const place = (m, x, z) => { m.position.x = x; m.position.z = z; };
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur));
  S.shop.visible = v === 'raf'; S.street.visible = v === 'sokak'; S.pharm.visible = v === 'eczane';
  if (v === 'raf') {
    // the arm sweeps 3 packs per .25 s from .3 s; the shutter comes down 1.5-2.3 s
    const n = Math.max(0, 18 - Math.floor(clamp01((tl - .3) / 1.0) * 18)); keyed(S.rack, n);
    S.flying.forEach((p, i) => { const q = ((tl - .3 - i * .13) % .4) / .4; p.visible = tl > .3 && tl < 1.35 && q > 0; p.position.set(lerp(.3, -.85, q), .95 + Math.sin(q * Math.PI) * .25, -.72); p.rotation.z = q * 3; });
    S.bakkal.setPose({ blink: blink(t, 4), look: [.5, .3], light: { side: 1, col: WARM, k: .6 }, smile: -.2, handR: tl < 1.4 ? [lerp(1.9, .7, (Math.sin(tl * 12) + 1) / 2), -2.6] : [.9, -1.6], frontR: true, lean: .04 });
    S.shutter.position.y = 1.6 + 3.3 * (1 - smoother(ramp(tl, 1.5, 2.3)));
    setCam(ctx.cam, { pos: [lerp(.1, 0, k), lerp(1.2, 1.15, k), lerp(2.6, 2.3, k)], look: [-.1, .92, -1], fov: 34, roll: tl > 2.3 && tl < 2.4 ? .004 : 0 });
    return { bg: '#100c08', focus: 3.1, coc: 6, range: 1.6, nearK: 1.3, bloom: .55, bloomAt: 1.0, vignette: .5, grain: .02, sat: 1.02, contrast: 1.04 };
  }
  if (v === 'sokak') {
    // the teenager chews (jaw) and blows a bubble at 1.4-2.2 s (pop); the policeman walks from right to left 1.0-4.4 s
    const chew = .3 + .3 * Math.abs(Math.sin(t * 6)), blow = smoother(ramp(tl, 1.4, 2.1)) * (tl < 2.25 ? 1 : 0);
    keyed(S.bubble, Math.round(blow * 20) / 20);
    S.genc.setPose({ blink: blink(t, 3), look: tl > 2.6 ? [.5, 0] : [.2, -.2], light: { side: -1, col: WARM, k: .7 }, mouth: blow > 0 ? 0 : chew * .5, smile: .3, handL: [-.9, -1.25], handR: [.9, -1.3], bob: .012 * Math.sin(t * 2) });
    const w = ramp(tl, 1.0, 4.4); place(S.polis, lerp(2.4, -2.6, w), -1.7);
    S.polis.setPose({ walk: w > 0 && w < 1 ? t * 6.5 : undefined, blink: blink(t, 8), look: tl > 2.4 && tl < 3.2 ? [-.5, 0] : [-.6, .05], light: { side: -1, col: WARM, k: .6 }, smile: .1, bob: w > 0 && w < 1 ? .025 * Math.abs(Math.sin(t * 6.5)) : 0 });
    S.lampHalo.material.opacity = .85 + .05 * Math.sin(t * 7);
    setCam(ctx.cam, { pos: [lerp(-.3, .1, k), lerp(1.3, 1.25, k), lerp(3.6, 3.2, k)], look: [lerp(-.5, -.3, k), 1.15, -1.5], fov: 34 });
    return { bg: '#0a0c16', focus: ctx.cam.position.distanceTo(S.genc.position), coc: 8, range: 1.5, nearK: 1.3, bloom: .8, bloomAt: .95, vignette: .6, grain: .02, sat: 1.0, contrast: 1.05 };
  }
  // eczane: the pack slides onto the counter (.3-1.0); the pharmacist nods; push in on the pack
  const put = smoother(ramp(tl, .3, 1.0));
  S.rx.position.set(lerp(.25, 0, put), .79 + Math.sin(put * Math.PI) * .06, lerp(-1.0, -.62, put));
  S.rxHalo.material.opacity = put * (.35 + .05 * Math.sin(t * 4));
  S.eczaci.setPose({ blink: blink(t, 5), look: tl > 1.4 ? [-.1, .3] : [-.2, .5], light: { side: 0, col: '255,255,250', k: .4, wash: .15 }, smile: .45, handR: tl < 1.2 ? [lerp(1.4, .3, put), -2.2] : undefined, frontR: true, tilt: tl > 1.4 && tl < 2.2 ? .05 * Math.sin((tl - 1.4) * 8) : 0 });
  const p = smoother(ramp(tl, 1.0, info.dur));
  setCam(ctx.cam, { pos: [lerp(.2, .05, p), lerp(1.2, .98, p), lerp(2.8, .75, p)], look: [lerp(.1, 0, p), lerp(.95, .8, p), -.7], fov: 34 });
  return { bg: '#dfe4e2', focus: ctx.cam.position.distanceTo(S.rx.position), coc: 7, range: .8, nearK: 1.3, bloom: .45, bloomAt: 1.1, vignette: .3, grain: .02, sat: 1.02, contrast: 1.03 };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'raf' && tl > .2) hangTag(g, 'OCAK 1992', 1560, 190, { w: 360, h: 116, ax: 1590, ay: -10, rot: .05, sub: 'SATIŞ YASAK' });
  if (info.v === 'sokak' && tl > .6) hangTag(g, 'ÇİĞNEMEK SERBEST', 1500, 200, { w: 520, h: 120, ax: 1530, ay: -10, rot: .04 });
  if (info.v === 'eczane' && tl > 1.0) hangTag(g, '2004', 300, 190, { w: 240, h: 116, ax: 280, ay: -10, rot: -.05, sub: 'YALNIZ ECZANEDE' });
}
export const CUES = info => {
  if (info.v === 'raf') return [{ t: .35, k: 'kagit' }, { t: .7, k: 'kagit' }, { t: 1.05, k: 'kagit' }, { t: 1.5, k: 'kapi' }, { t: 2.3, k: 'muhur' }];
  if (info.v === 'sokak') return [{ t: 0, k: 'ruzgar', dur: 4.4 }, { t: 2.2, k: 'tik' }, { t: 1.2, k: 'adim' }, { t: 1.7, k: 'adim' }, { t: 2.2, k: 'adim' }, { t: 2.7, k: 'adim' }, { t: 3.2, k: 'adim' }];
  if (info.v === 'eczane') return [{ t: .9, k: 'el' }, { t: 1.0, k: 'parilti' }];
  return [];
};
