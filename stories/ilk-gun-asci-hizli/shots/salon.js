// salon.js : lokantanın salonu, 4 numaralı masa. Gündüz: arkada güneşli büyük pencere (tek sıcak ışık).
// Kahraman: masadaki şekerli menemen sahanı. Küçük kız bir kaşık alır, dedesine kocaman gülümser; dede kasketini düzeltir.  L12
import { card, lerp, smoother, clamp01, ramp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';
import { KIZ, DEDE, cane, smallSpoon, panPaint } from './_ortak.js';

const SUN = '255,214,150';
const PK = [-.5, 0, -1.25], PD = [.62, 0, -1.25], HK = 1.3, HD = 1.75;
const T = { bite: [59.0, 59.8], turn: 60.3, grin: 60.7, cap: [61.0, 61.9] };
let kiz, dede, pan, halo;
const pool = (g, w, h, cx, cy, r, a, col = SUN) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

export async function setup(ctx, G) {
  card(G, 10, 4.4, (g, w, h) => {
    const X = x => (x + 5) / 10 * w, Y = y => (1 - y / 4.4) * h, u = w / 10;
    g.fillStyle = '#6a4a34'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#4a3020'; g.fillRect(0, Y(.9), w, h - Y(.9));
    g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = u * .008; for (let x = 0; x < w; x += u * .12) { g.beginPath(); g.moveTo(x, Y(.9)); g.lineTo(x, h); g.stroke(); }
    pool(g, w, h, X(.05), Y(1.7), u * 2.4, .55);
    // pencere: gökyüzü, karşı binalar
    const x0 = X(-1.25), x1 = X(1.35), y0 = Y(2.55), y1 = Y(1.1);
    const sk = g.createLinearGradient(0, y0, 0, y1); sk.addColorStop(0, '#9ec4dc'); sk.addColorStop(1, '#f6dcae'); g.fillStyle = sk; g.fillRect(x0, y0, x1 - x0, y1 - y0);
    g.fillStyle = 'rgba(200,150,110,.7)'; const R = rng(3);
    for (let x = x0; x < x1; x += u * .35) { const bh = u * (.3 + R() * .5); g.fillRect(x, y1 - bh, u * .3, bh); }
    pool(g, w, h, X(.5), Y(2.3), u * 1.0, .7, '255,250,230');
    g.strokeStyle = '#3a2416'; g.lineWidth = u * .05; g.strokeRect(x0, y0, x1 - x0, y1 - y0);
    g.beginPath(); g.moveTo((x0 + x1) / 2, y0); g.lineTo((x0 + x1) / 2, y1); g.moveTo(x0, (y0 + y1) / 2); g.lineTo(x1, (y0 + y1) / 2); g.lineWidth = u * .03; g.stroke();
    // perdeler
    g.fillStyle = '#b8403a'; g.fillRect(x0 - u * .3, y0 - u * .1, u * .28, y1 - y0 + u * .2); g.fillRect(x1 + u * .02, y0 - u * .1, u * .28, y1 - y0 + u * .2);
    // duvarda çerçeve
    g.fillStyle = '#e8d8b8'; g.fillRect(X(2.0), Y(2.2), u * .5, u * .4); g.strokeStyle = '#3a2416'; g.lineWidth = u * .025; g.strokeRect(X(2.0), Y(2.2), u * .5, u * .4);
    g.fillStyle = '#7a9a5a'; g.beginPath(); g.moveTo(X(2.05), Y(1.85)); g.lineTo(X(2.25), Y(2.08)); g.lineTo(X(2.45), Y(1.85)); g.fill();
  }, { pos: [0, 2.2, -2.4], px: 240, order: 1 });
  card(G, 10, 6, (g, w, h) => { woodTex(g, w, h, { seed: 4, base: '#3a2616', planks: 14, vertical: true }); pool(g, w, h, w * .5, h * .3, w * .3, .3); },
    { pos: [0, 0, .2], rot: [-Math.PI / 2, 0, 0], px: 100, order: 0 });
  // sandalye arkalıkları
  for (const [x, hh] of [[PK[0], .95], [PD[0], 1.0]]) card(G, .55, hh, (g, w, h) => {
    g.fillStyle = '#5a3a22'; g.fillRect(w * .05, 0, w * .12, h); g.fillRect(w * .83, 0, w * .12, h); g.fillRect(w * .05, h * .05, w * .9, h * .12); g.fillRect(w * .05, h * .3, w * .9, h * .08);
    g.strokeStyle = PAL.ink; g.lineWidth = w * .02; g.strokeRect(w * .05, 0, w * .12, h); g.strokeRect(w * .83, 0, w * .12, h);
  }, { pos: [x, hh / 2, -1.45], px: 300, order: 10 });
  kiz = kuklaCard(G, KIZ, { h: HK, pos: [PK[0], .25, PK[2]], order: 20, px: 800, wide: 1.25 });
  dede = kuklaCard(G, DEDE, { h: HD, pos: [PD[0], .1, PD[2]], order: 20, px: 760, wide: 1.25 });
  // masa: kareli örtü
  card(G, 2.4, .9, (g, w, h) => {
    const n = 16; for (let i = 0; i < n; i++) for (let j = 0; j < 6; j++) { g.fillStyle = (i + j) % 2 ? '#c8382e' : '#f4ece0'; g.fillRect(i * w / n, j * h / 6, w / n + 1, h / 6 + 1); }
    pool(g, w, h, w * .5, h * .5, w * .35, .35);
  }, { pos: [.05, .62, -.75], rot: [-Math.PI / 2, 0, 0], px: 260, order: 22 });
  card(G, 2.4, .62, (g, w, h) => {
    const n = 16; for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? '#b8302a' : '#e8e0d4'; g.fillRect(i * w / n, 0, w / n + 1, h * .4); }
    g.fillStyle = '#4a2e1a'; g.fillRect(w * .05, h * .4, w * .04, h * .6); g.fillRect(w * .91, h * .4, w * .04, h * .6);
    g.strokeStyle = PAL.ink; g.lineWidth = w * .003; g.beginPath(); g.moveTo(0, h * .4); g.lineTo(w, h * .4); g.stroke();
  }, { pos: [.05, .31, -.3], px: 260, order: 23 });
  // masada: menemen sahanı (kahraman), ekmek, çay
  pan = card(G, .44, .3, (g, w, h) => panPaint(g, w, h, 0, 1), { pos: [.02, .69, -.72], rot: [-.25, 0, 0], px: 900, order: 25 });
  pan.material.color.setScalar(1.15);
  halo = card(G, 1.1, .9, (g, w, h) => glowTex(g, w, h, '255,170,80', .12), { pos: [.02, .75, -.68], add: true, order: 26 });
  card(G, .28, .14, (g, w, h) => { g.beginPath(); g.ellipse(w / 2, h * .6, w * .45, h * .35, 0, 0, 7); g.fillStyle = '#d8a050'; g.fill(); ink(g, w * .02); g.strokeStyle = '#8a5a2a'; g.lineWidth = w * .015; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(w * (.3 + i * .18), h * .35); g.lineTo(w * (.36 + i * .18), h * .7); g.stroke(); } },
    { pos: [-.55, .69, -.6], px: 700, order: 25 });
  card(G, .1, .16, (g, w, h) => { g.beginPath(); g.moveTo(w * .15, 0); g.quadraticCurveTo(w * .4, h * .5, w * .2, h * .85); g.lineTo(w * .8, h * .85); g.quadraticCurveTo(w * .6, h * .5, w * .85, 0); g.closePath(); g.fillStyle = '#c0501a'; g.fill(); ink(g, w * .04); g.beginPath(); g.ellipse(w / 2, h * .9, w * .48, h * .08, 0, 0, 7); g.fillStyle = '#e8e0d4'; g.fill(); ink(g, w * .03); },
    { pos: [.62, .7, -.6], px: 900, order: 25 });
}

const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const t = info.t, k = glide(clamp01(tl / info.dur));
  const RK = HK / 7.2;
  // kız: kaşığı sahana uzatır, ağzına götürür, dedesine döner ve kocaman güler
  const bite = clamp01((t - T.bite[0]) / (T.bite[1] - T.bite[0]));
  const toPan = smoother(clamp01(bite / .4)), toMouth = smoother(clamp01((bite - .4) / .6));
  const turn = smoother(ramp(t, T.turn, T.turn + .3)), grin = smoother(ramp(t, T.grin, T.grin + .25));
  const panX = (.02 - PK[0]) / RK;
  let hR = t < T.bite[0] ? [.95, -2.4] : [lerp(lerp(.95, panX * .8, toPan), .35, toMouth), lerp(lerp(-2.4, -2.2, toPan), -4.2, toMouth)];
  if (t > T.bite[1] + .3) hR = [lerp(.35, .95, smoother(ramp(t, T.bite[1] + .3, T.bite[1] + .7))), lerp(-4.2, -2.6, smoother(ramp(t, T.bite[1] + .3, T.bite[1] + .7)))];
  const chew = inChew(t) ? .2 + .2 * Math.sin(t * 18) : 0;
  kiz.setPose({ sit: true, look: [lerp(.2, 1, turn), lerp(.5, -.2, turn)], blink: grin > .5 ? 0 : blink(t, 4), eyes: grin > .5 ? 'happy' : undefined,
    smile: lerp(.3, 1, grin), mouth: Math.max(chew, grin * .55), brow: .2 + .3 * grin, handR: hR, holdR: smallSpoon, handL: [-.95, -2.3],
    bob: .02 * Math.sin(t * 2.2) + .04 * grin * Math.abs(Math.sin(t * 8)), lean: .05 * grin, light: { side: 1, col: SUN, k: .8 } });
  // dede: torununa bakar, kasketini düzeltir, gülümser
  const cap = clamp01((t - T.cap[0]) / (T.cap[1] - T.cap[0])), capUp = Math.sin(cap * Math.PI);
  dede.setPose({ sit: true, look: [-.8, .1], blink: blink(t, 8), smile: lerp(.35, .8, grin), eyes: t > T.cap[1] ? 'happy' : undefined, brow: .2,
    handL: [lerp(-.95, -.55, capUp), lerp(-2.3, -5.1, capUp)], handR: [1.1, -2.1], holdR: cane, tilt: -.05 * capUp, lean: -.03,
    bob: .015 * Math.sin(t * 1.4), light: { side: -1, col: SUN, k: .7 } });
  const br = 1 + .05 * Math.sin(t * 4.3); pan.material.color.setScalar(1.12 * br); halo.material.opacity = .7 * br;
  setCam(ctx.cam, { pos: [lerp(-.15, .05, k), lerp(1.2, 1.12, k), lerp(3.0, 2.55, k)], look: [lerp(-.05, .05, k), .82, -1.0], fov: 34 });
  return { bg: '#120c08', focus: 3.4, coc: 7, range: 1.8, nearK: 1.5, bloom: .7, bloomAt: 1.0, vignette: .4, vigSize: 1, sat: 1.08, contrast: 1.04, grain: .02 };
}
const inChew = t => t > T.bite[1] - .1 && t < T.turn;

export function overlay(g, tl, ctx, info) {
  hangTag(g, 'MASA 4', 1600, 190, { w: 300, h: 120, ax: 1630, ay: -10, rot: .06 });
}
export const CUES = info => [{ t: 0, k: 'kalabalik', dur: 5.2, g: .5 }, { t: +(T.bite[0] + .3 - info.t0).toFixed(2), k: 'tik' }, { t: +(T.grin - info.t0).toFixed(2), k: 'parilti' }];
