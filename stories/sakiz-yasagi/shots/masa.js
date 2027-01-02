// masa : documents on a desk (the style's "belge yakın planı": the date, the rule or the clause stands on screen as paper).
//   'gazete' 31 December 1991, morning: the newspaper drops on the breakfast table: SAKIZ YASAKLANIYOR      (L06, L07)
//   'dosya'  the thick folder of the US-Singapore free trade agreement; the cover slides off, one line glows: SAKIZ (L09, L10)
//   'takvim' the dusty 1983 proposal comes back; the desk calendar flips to 3 OCAK 1992; a stamp hits a gum pack (D06)
//   'imza'   2003-2004: two signatures on the agreement, the camera slides down to the gum clause               (D11)
// All texts on screen are paraphrases (KAYNAKLAR.md); the newspaper is generic, no real masthead.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, woodTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { OUT } from '/engine/src/kukla.js';
import { gumPack, ink, GUM } from './_kadro.js';

const WARM = '255,196,120', PINK = '255,140,180';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }
const flat = m => { m.rotation.set(-Math.PI / 2, 0, 0); return m; };
function typed(g, x, y, text, size, { bold = false, col = '#2a2018', align = 'left', font = FONTS.serif } = {}) { g.fillStyle = col; g.font = `${bold ? 700 : 400} ${size}px ${font}`; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(text, x, y); }
function greek(g, x, y, w, n, size, seed, col = 'rgba(60,50,40,.45)') { const R = rng(seed); g.fillStyle = col; for (let i = 0; i < n; i++) g.fillRect(x, y + i * size * 1.7, w * (i === n - 1 ? .5 + R() * .3 : .85 + R() * .15), size * .55); }

// ---------------------------------------------------------------- painters
// the newspaper (w .9 x h .62): generic masthead, the headline, a photo box with a gum pack, columns
function paperPaint(g, w, h) {
  paperTex(g, w, h, { seed: 21, base: '#ece6d6', edge: .2, stains: 2 });
  const u = w / 100;
  typed(g, w / 2, u * 6, 'GÜNLÜK HABER', u * 6.4, { bold: true, align: 'center', font: FONTS.book });
  g.fillStyle = '#2a2018'; g.fillRect(u * 4, u * 10, u * 92, u * .5); g.fillRect(u * 4, u * 13.5, u * 92, u * .25);
  typed(g, u * 5, u * 11.9, 'SİNGAPUR', u * 2.2, { bold: true, font: FONTS.ui }); typed(g, u * 95, u * 11.9, '31 ARALIK 1991', u * 2.4, { bold: true, align: 'right', font: FONTS.ui });
  typed(g, w / 2, u * 21.5, 'SAKIZ YASAKLANIYOR', u * 9.2, { bold: true, align: 'center', font: FONTS.ui });
  typed(g, w / 2, u * 29, '3 Ocak\'tan itibaren satış ve ithalat yasak', u * 3.6, { align: 'center', col: '#3a3028' });
  // photo box: a gum pack under a red bar
  g.fillStyle = '#cfc8b8'; g.fillRect(u * 5, u * 33, u * 40, u * 26); g.strokeStyle = '#2a2018'; g.lineWidth = u * .3; g.strokeRect(u * 5, u * 33, u * 40, u * 26);
  gumPack(g, u * 25, u * 46, u * 22, u * 9, { col: '#5a8a6a', rot: -.12 });
  g.strokeStyle = 'rgba(176,30,26,.85)'; g.lineWidth = u * 1.4; g.beginPath(); g.moveTo(u * 10, u * 55); g.lineTo(u * 40, u * 37); g.stroke();
  for (const c of [0, 1]) greek(g, u * (49 + c * 24), u * 34, u * 21, 15, u * 1.5, 30 + c);
  greek(g, u * 5, u * 62, u * 40, 2, u * 1.5, 40);
}
// the agreement folder cover (w .62 x h .8)
function coverPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, w, h, [[0, '#2e3e5e'], [1, '#1e2a44']]); g.fillRect(0, 0, w, h);
  const u = w / 100;
  g.strokeStyle = '#c8a050'; g.lineWidth = u * .6; g.strokeRect(u * 6, u * 6, w - u * 12, h - u * 12);
  typed(g, w / 2, h * .3, 'SERBEST TİCARET', u * 7.6, { bold: true, align: 'center', col: '#e8d8a8', font: FONTS.ui });
  typed(g, w / 2, h * .38, 'ANLAŞMASI', u * 7.6, { bold: true, align: 'center', col: '#e8d8a8', font: FONTS.ui });
  g.fillStyle = '#c8a050'; g.fillRect(w * .3, h * .45, w * .4, u * .5);
  typed(g, w / 2, h * .52, 'ABD · SİNGAPUR', u * 5, { bold: true, align: 'center', col: '#c8b88a', font: FONTS.ui });
  typed(g, w / 2, h * .85, '2003', u * 4.4, { align: 'center', col: '#c8b88a', font: FONTS.ui });
  g.beginPath(); g.rect(0, 0, w, h); ink(g, u * .5);
}
// a page of the agreement (w .62 x h .8): article lines; the gum line is drawn by glow (0..1): pink highlight
//   sign 0..1: two signatures at the bottom (imza)
function pagePaint(g, w, h, { glow = 0, sign = 0, mode = 'madde' } = {}) {
  paperTex(g, w, h, { seed: 9, base: '#f4efe2', edge: .2, stains: 1 });
  const u = w / 100;
  typed(g, w / 2, u * 8, mode === 'imza' ? 'ABD – SİNGAPUR SERBEST TİCARET ANLAŞMASI' : 'MADDE 2 · PAZAR ERİŞİMİ', u * 3.6, { bold: true, align: 'center', font: FONTS.ui });
  g.fillStyle = '#2a2018'; g.fillRect(u * 8, u * 11.5, u * 84, u * .3);
  greek(g, u * 8, u * 16, u * 84, 6, u * 1.6, 5);
  // the gum clause
  const cy = u * 36;
  if (glow > 0) { g.fillStyle = `rgba(255,150,190,${.45 * glow})`; g.fillRect(u * 6, cy - u * 3.6, u * 88, u * 11.6); }
  typed(g, u * 8, cy, 'Tedavi amaçlı sakız (diş, nikotin)', u * 4.2, { bold: true });
  typed(g, u * 8, cy + u * 5.4, 'eczanede satılabilir.', u * 4.2, { bold: true });
  greek(g, u * 8, u * 48, u * 84, 7, u * 1.6, 7);
  if (mode === 'imza') {
    for (const [x, who] of [[u * 12, 'ABD'], [u * 56, 'SİNGAPUR']]) {
      g.fillStyle = '#2a2018'; g.fillRect(x, u * 112, u * 32, u * .3); typed(g, x, u * 116, who, u * 2.8, { bold: true, font: FONTS.ui, col: '#5a4a3a' });
      const k = clamp01((sign - (x > u * 30 ? .5 : 0)) / .5); if (k > 0) {
        g.save(); g.beginPath(); g.rect(x - u * 2, u * 98, u * 36 * k, u * 16); g.clip();
        g.strokeStyle = '#1e2a5a'; g.lineWidth = u * .55; g.lineCap = 'round'; g.beginPath(); g.moveTo(x + u * 2, u * 108);
        for (let i = 0; i < 6; i++) g.bezierCurveTo(x + u * (4 + i * 5), u * (100 + (i % 2) * 6), x + u * (6 + i * 5), u * (112 - (i % 2) * 4), x + u * (7 + i * 5), u * 106);
        g.stroke(); g.restore();
      }
    }
  }
}
// the 1983 proposal (w .5 x h .64): an old file with a faded label and dust
function oldFile(g, w, h) {
  g.fillStyle = lg(g, 0, 0, w, h, [[0, '#c8a868'], [1, '#a8884a']]); g.fillRect(0, 0, w, h);
  const u = w / 100;
  g.fillStyle = '#efe4c8'; g.fillRect(u * 15, u * 20, u * 70, u * 22); g.strokeStyle = '#5a4a3a'; g.lineWidth = u * .4; g.strokeRect(u * 15, u * 20, u * 70, u * 22);
  typed(g, w / 2, u * 27, 'ÖNERİ · 1983', u * 6, { bold: true, align: 'center', font: FONTS.ui });
  typed(g, w / 2, u * 36, 'SAKIZ YASAĞI', u * 7, { bold: true, align: 'center', font: FONTS.ui, col: '#8a2a20' });
  // the old rejection stamp, faded
  g.save(); g.translate(w * .55, h * .7); g.rotate(-.2); g.strokeStyle = 'rgba(160,40,30,.45)'; g.lineWidth = u * 1.2; g.strokeRect(-u * 28, -u * 8, u * 56, u * 16); g.fillStyle = 'rgba(160,40,30,.45)'; g.font = `700 ${u * 8}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('FAZLA SERT', 0, u * .5); g.restore();
  const R = rng(4); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(240,232,210,${.15 + R() * .25})`; g.beginPath(); g.arc(R() * w, R() * h, u * R() * .6, 0, 7); g.fill(); }
  g.beginPath(); g.rect(0, 0, w, h); ink(g, u * .5);
}
// the desk calendar (w .36 x h .4, standing): a ring binder with a red top band; day 0..3 = 31 Aralık, 1, 2, 3 Ocak
function calPaint(g, w, h, day) {
  const days = [['31', 'ARALIK 1991'], ['1', 'OCAK 1992'], ['2', 'OCAK 1992'], ['3', 'OCAK 1992']], [d, m] = days[day];
  g.fillStyle = '#f4f0e6'; g.beginPath(); g.roundRect(0, h * .08, w, h * .92, w * .04); g.fill(); ink(g, w * .015);
  g.fillStyle = day === 3 ? '#c0231d' : '#5a6a7a'; g.fillRect(0, h * .08, w, h * .22);
  typed(g, w / 2, h * .2, m, h * .085, { bold: true, align: 'center', col: '#f4f0e6', font: FONTS.ui });
  typed(g, w / 2, h * .62, d, h * .45, { bold: true, align: 'center', col: day === 3 ? '#c0231d' : '#2a2a30', font: FONTS.ui });
  g.fillStyle = '#5a5a60'; for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(w * (.18 + i * .16), h * .08, w * .025, 0, 7); g.fill(); }
}
// a falling calendar sheet (w .36 x h .3)
function sheetPaint(g, w, h) { g.fillStyle = '#ece8de'; g.fillRect(0, 0, w, h); g.fillStyle = '#5a6a7a'; g.fillRect(0, 0, w, h * .25); g.beginPath(); g.rect(0, 0, w, h); ink(g, w * .015); }
function stampTool(g, w, h) {
  g.beginPath(); g.ellipse(w / 2, h * .16, w * .3, h * .14, 0, 0, 7); g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#5a3a22'], [.5, '#a8784a'], [1, '#4a2e18']]); g.fill(); ink(g, w * .03);
  g.beginPath(); g.rect(w * .4, h * .26, w * .2, h * .42); g.fillStyle = '#6a4428'; g.fill(); ink(g, w * .03);
  g.beginPath(); g.rect(w * .08, h * .68, w * .84, h * .2); g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#3a2a20'], [.5, '#6a5040'], [1, '#2a1e16']]); g.fill(); ink(g, w * .03);
}
function bannedPack(g, w, h, k) {
  gumPack(g, w / 2, h / 2, w * .8, h * .5, { col: '#3aa37a', rot: -.06 });
  if (k > 0) { g.save(); g.translate(w / 2, h / 2); g.rotate(-.2); g.globalAlpha = Math.min(1, k * 1.2); const s = 1 + (1 - k) * .3; g.scale(s, s);
    g.strokeStyle = 'rgba(176,30,26,.92)'; g.lineWidth = h * .05; g.beginPath(); g.roundRect(-w * .36, -h * .2, w * .72, h * .4, h * .05); g.stroke();
    g.fillStyle = 'rgba(176,30,26,.92)'; g.font = `700 ${h * .26}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('YASAK', 0, h * .01); g.restore(); }
}
function cupPaint(g, w, h) { g.beginPath(); g.ellipse(w / 2, h / 2, w * .42, h * .42, 0, 0, 7); g.fillStyle = '#f4f0e8'; g.fill(); ink(g, w * .04); g.beginPath(); g.ellipse(w / 2, h / 2, w * .32, h * .32, 0, 0, 7); g.fillStyle = '#6a3a1e'; g.fill(); g.fillStyle = 'rgba(255,255,255,.4)'; g.beginPath(); g.ellipse(w * .42, h * .4, w * .1, h * .05, -.5, 0, 7); g.fill(); }
function penPaint(g, w, h) { g.beginPath(); g.moveTo(0, h * .3); g.lineTo(w * .84, h * .3); g.lineTo(w, h * .5); g.lineTo(w * .84, h * .7); g.lineTo(0, h * .7); g.closePath(); g.fillStyle = '#1e2430'; g.fill(); ink(g, h * .08); g.fillStyle = '#c8a050'; g.fillRect(w * .1, h * .3, w * .06, h * .4); g.fillStyle = '#d8d8d8'; g.beginPath(); g.moveTo(w * .84, h * .3); g.lineTo(w, h * .5); g.lineTo(w * .84, h * .7); g.closePath(); g.fill(); }
function deskPaint(g, w, h, warm) { woodTex(g, w, h, { seed: 12, base: warm ? '#5a3a22' : '#6a4a30', planks: 5 }); pool(g, w * .4, h * .35, w * .6, warm ? .4 : .22, warm ? WARM : '255,246,226'); g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, 0, w, h); }

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  S.deskW = flat(card(G, 3, 2, (g, w, h) => deskPaint(g, w, h, true), { pos: [0, 0, 0], px: 500, order: 0 }));
  S.deskD = flat(card(G, 3, 2, (g, w, h) => deskPaint(g, w, h, false), { pos: [0, 0, 0], px: 500, order: 0 }));
  S.paper = flat(card(G, .9, .62, paperPaint, { pos: [0, .004, 0], px: 1800, order: 5 }));
  S.cup = flat(card(G, .16, .16, cupPaint, { pos: [.58, .006, -.28], px: 800, order: 6 }));
  S.page = flat(card(G, .62, .8, (g, w, h, o) => pagePaint(g, w, h, o || {}), { pos: [0, .004, 0], px: 1700, order: 5 }));
  S.page2 = flat(card(G, .62, 1.0, (g, w, h, o) => pagePaint(g, w, h, { ...(o || {}), mode: 'imza' }), { pos: [0, .004, .1], px: 1600, order: 5 }));
  S.stack = flat(card(G, .64, .82, (g, w, h) => { g.fillStyle = '#d8d2c2'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(60,50,40,.4)'; g.lineWidth = w * .003; for (let i = 0; i < 8; i++) { g.beginPath(); g.moveTo(w, h * .02 + i * h * .004); g.lineTo(w, h); g.stroke(); } }, { pos: [.01, .002, .01], px: 600, order: 4 }));
  S.cover = flat(card(G, .62, .8, coverPaint, { pos: [0, .008, 0], px: 1400, order: 7 }));
  S.old = flat(card(G, .5, .64, oldFile, { pos: [-.5, .004, 0], px: 1500, order: 5 })); S.old.rotation.z = .06;
  S.cal = card(G, .36, .4, (g, w, h, d) => calPaint(g, w, h, d ?? 0), { pos: [.28, .2, -.05], px: 1400, order: 8 }); S.cal.rotation.x = -.25;
  S.sheet = card(G, .36, .4, (g, w, h, d) => calPaint(g, w, h, d ?? 0), { pos: [.28, .3, -.03], px: 800, order: 9 });
  S.pack = flat(card(G, .3, .18, (g, w, h, k) => bannedPack(g, w, h, k ?? 0), { pos: [.62, .006, .2], px: 1400, order: 6 })); S.pack.rotation.z = -.1;
  S.stamp = card(G, .16, .2, stampTool, { pos: [0, .3, 0], px: 1200, order: 20 });
  S.pen = flat(card(G, .3, .035, penPaint, { pos: [0, .02, 0], px: 1400, order: 12 }));
  S.halo = card(G, 2.4, 2.4, (g, w, h) => glowTex(g, w, h, WARM, .12), { pos: [-.6, .7, -.8], add: true, order: 30 });
  S.pinkHalo = flat(card(G, .9, .3, (g, w, h) => glowTex(g, w, h, PINK, .2), { pos: [0, .012, 0], add: true, order: 11 }));
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const keyOf = o => JSON.stringify(o, (k, v) => typeof v === 'number' ? Math.round(v * 100) / 100 : v);
const paintOnce = (m, o) => { const k = keyOf(o); if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(o); } };
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur));
  for (const m of [S.paper, S.cup, S.page, S.page2, S.stack, S.cover, S.old, S.cal, S.sheet, S.pack, S.stamp, S.pen, S.pinkHalo]) m.visible = false;
  S.deskW.visible = v === 'gazete' || v === 'takvim'; S.deskD.visible = !S.deskW.visible; S.halo.visible = S.deskW.visible;
  const base = { coc: 7, range: .4, nearK: 1.2, grain: .02, sat: 1.02, contrast: 1.04 };
  if (v === 'gazete') {
    S.paper.visible = S.cup.visible = true;
    const drop = smoother(ramp(tl, 0, .45)); S.paper.position.set(0, .004 + (1 - drop) * .25, -(1 - drop) * .1); S.paper.rotation.z = (1 - drop) * .25 - .03;
    setCam(ctx.cam, { pos: [lerp(.02, .0, k), lerp(1.0, .72, k), lerp(.5, .38, k)], look: [lerp(0, -.02, k), 0, lerp(.02, -.06, k)], fov: 34, roll: -.02 });
    return { ...base, bg: '#100c08', focus: ctx.cam.position.distanceTo(S.paper.position), bloom: .5, bloomAt: 1.0, vignette: .55 };
  }
  if (v === 'dosya') {
    S.page.visible = S.stack.visible = S.cover.visible = S.pinkHalo.visible = true;
    const off = smoother(ramp(tl, 1.3, 2.2)); S.cover.position.set(-off * .75, .008 + Math.sin(off * Math.PI) * .05, off * .05); S.cover.rotation.z = off * .2;
    const glow = smoother(ramp(tl, 2.6, 3.4)); paintOnce(S.page, { glow });
    S.pinkHalo.position.set(0, .012, -.4 + 38.7 * .0062); S.pinkHalo.material.opacity = glow * (.35 + .05 * Math.sin(t * 4));
    setCam(ctx.cam, { pos: [lerp(.1, .0, k), lerp(1.0, .62, k), lerp(.55, .35, k)], look: [0, 0, lerp(0, -.08, k)], fov: 34, roll: .02 });
    return { ...base, bg: '#d8d0c0', focus: ctx.cam.position.distanceTo(S.page.position), bloom: .45, bloomAt: 1.1, vignette: .3 };
  }
  if (v === 'takvim') {
    // 0-2.4 the old file slides in under the lamp; 2.6-4.6 the calendar flips to 3 January; 5.2 the stamp hits the pack
    S.old.visible = S.cal.visible = S.pack.visible = S.stamp.visible = true;
    const slide = smoother(ramp(tl, 0, .8)); S.old.position.set(lerp(-.8, -.42, slide), .004, lerp(.15, 0, slide));
    const flips = [2.7, 3.3, 3.9], day = flips.filter(f => tl >= f + .25).length;
    paintOnce(S.cal, day);
    const cur = flips.find(f => tl >= f && tl < f + .6);
    S.sheet.visible = cur != null; if (cur != null) { paintOnce(S.sheet, flips.indexOf(cur)); const p = (tl - cur) / .6; S.sheet.position.set(.28 + p * .15, .32 + p * .1 - p * p * .5, -.03 + p * .15); S.sheet.rotation.set(-.25 - p * 1.4, 0, p * .8); }
    const HIT = 5.3, down = smoother(ramp(tl, 4.8, HIT)), up = smoother(ramp(tl, 5.5, 6.1));
    S.stamp.position.set(lerp(.8, .64, down) + up * .2, lerp(.42, .11, down) + up * .4, .2);
    paintOnce(S.pack, tl > HIT ? Math.min(1, (tl - HIT) / .08) : 0);
    const kick = tl > HIT && tl < HIT + .22 ? Math.sin((tl - HIT) * 60) * (1 - (tl - HIT) / .22) : 0;
    const a = smoother(ramp(tl, 1.6, 3.0)), b = smoother(ramp(tl, 4.3, 5.0));
    setCam(ctx.cam, { pos: [lerp(lerp(-.42, .2, a), .5, b), lerp(.85, .75, a) - kick * .006, lerp(.6, .62, a)], look: [lerp(lerp(-.42, .25, a), .52, b), lerp(0, .12, a), lerp(0, .02, a)], fov: 34, roll: .02 });
    return { ...base, bg: '#100c08', focus: ctx.cam.position.distanceTo(a > .5 ? S.cal.position : S.old.position), range: .5, bloom: .55, bloomAt: 1.0, vignette: .55 };
  }
  // imza: the pen signs (0.4-2.6), then the camera slides to the clause, which glows (3.6-)
  S.page2.visible = S.pen.visible = S.pinkHalo.visible = true;
  const sign = smoother(ramp(tl, .4, 2.6)), glow = smoother(ramp(tl, 3.6, 4.4));
  paintOnce(S.page2, { sign: Math.round(sign * 40) / 40, glow });
  const sx = sign < .5 ? lerp(-.2, -.04, sign * 2) : lerp(.07, .23, (sign - .5) * 2);
  S.pen.position.set(sx - .115, .03, .36 + Math.sin(t * 20) * .004); S.pen.rotation.z = .7; S.pen.visible = tl < 3.0;
  const pz = .1 - .5 + (36 + 2.7) / 100 * .62;
  S.pinkHalo.position.set(0, .012, pz); S.pinkHalo.material.opacity = glow * (.35 + .05 * Math.sin(t * 4));
  const a = smoother(ramp(tl, 2.6, 3.8));
  setCam(ctx.cam, { pos: [lerp(.02, 0, a), lerp(.6, .55, a), lerp(.85, pz + .38, a)], look: [lerp(.02, 0, a), 0, lerp(.48, pz - .02, a)], fov: 34, roll: -.015 });
  return { ...base, bg: '#d8d0c0', focus: ctx.cam.position.distanceTo(S.page2.position) * .9, range: .5, bloom: .45, bloomAt: 1.1, vignette: .3 };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'takvim' && tl > .3 && tl < 2.6) hangTag(g, '1983\'TEN KALMA', 380, 190, { w: 440, h: 116, ax: 360, ay: -10, rot: -.04 });
  if (info.v === 'imza' && tl > 3.0) hangTag(g, '1 OCAK 2004', 1560, 200, { w: 400, h: 124, ax: 1590, ay: -10, rot: .05, sub: 'YÜRÜRLÜĞE GİRİYOR' });
}
export const CUES = info => {
  if (info.v === 'gazete') return [{ t: .4, k: 'kagit' }];
  if (info.v === 'dosya') return [{ t: 1.3, k: 'kagit' }, { t: 2.6, k: 'parilti' }];
  if (info.v === 'takvim') return [{ t: .1, k: 'kagit' }, { t: 2.7, k: 'kagit' }, { t: 3.3, k: 'kagit' }, { t: 3.9, k: 'kagit' }, { t: 5.3, k: 'muhur' }];
  if (info.v === 'imza') return [{ t: .4, k: 'kalem', dur: 1.0 }, { t: 1.5, k: 'kalem', dur: 1.0 }, { t: 3.6, k: 'parilti' }];
  return [];
};
