// postane : a small-town post office, Ohio 1913. One counter, a brass grille, the pigeonhole cabinet, a wall clock, a window.
// Night variants are lit by ONE hanging oil lamp over the counter (a dark winter morning); 'gunduz', 'kural', 'agirlik' are day
// (the window carries the light, the lamp is out). The hero is the brass scale with its glowing amber dial.
//   'genis'   wide: the couple comes in from the door, the father carries the basket; slow push        (L01a, L01b)
//   'orta'    the father sets the basket on the scale, the clerk leans in                               (L01b, L02)
//   'terazi'  close on the scale: the needle swings and settles just under the red 5 kg mark            (L03a, L03b)
//   'pul'     close on the basket's label: three 5-cent stamps, then the red "insured 50 $" stamp       (L04)
//   'skec'    the skit two-shot: mother asks, clerk answers                                             (K01, K02)
//   'skec2'   closer: "Beş. Ama çok yiyor." The baby blinks. "O zaman acele edelim." Stamp slam          (K03, K04)
//   'gunduz'  1 January 1913, day: a queue with parcels, parcels piled behind the counter                (D03)
//   'kural'   close: a parcel is weighed, stamped and pushed into the sack ("tart, yapıştır, gönder")    (D04)
//   'agirlik' the limit grows: parcels stack on the scale, the red mark moves 5 -> 9 -> 23 kg            (D06)
// World: floor y 0, back wall z -2.6, counter front z -.45 (top y .62, depth to z -1.0), clerk at z -1.3.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, hangTag, nameLabel, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink, OUT } from '/engine/src/kukla.js';
import { KADRO, kalabalik, basketPaint, parcelPaint, scalePaint, stampPaint, holdBasket, holdParcel, holdStamp } from './_kadro.js';

const DAYV = new Set(['gunduz', 'kural', 'agirlik']);
const TOP = .62, CZ0 = -.45, CZ1 = -1.0, LAMP = [.55, 2.05, -.9], SCALE = { x: .25, z: -.72, s: .34 };
const PLATE_Y = TOP + SCALE.s * .63;           // the scale platform top (world)
const WARM = '255,184,96';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w) { g.lineWidth = w; g.strokeStyle = OUT; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- painters
// back wall (W 12 x H 4.4, world x -6..6, y 0..4.4): plaster over wainscot, the window, the door, a poster, the clock
function wallPaint(g, w, h, day) {
  const u = w / 12, X = x => (x + 6) * u, Y = y => h - y * u;
  paperTex(g, w, h, { seed: 11, base: day ? '#b8a68a' : '#3a2c24', edge: day ? .35 : .75, stains: 14 });
  // wainscot: dark boards to y .95
  g.fillStyle = day ? '#6a4a30' : '#24160e'; g.fillRect(0, Y(.95), w, .95 * u);
  g.strokeStyle = day ? 'rgba(30,18,8,.35)' : 'rgba(0,0,0,.4)'; g.lineWidth = u * .02; for (let x = -6; x < 6; x += .3) { g.beginPath(); g.moveTo(X(x), Y(.95)); g.lineTo(X(x), h); g.stroke(); }
  g.fillStyle = day ? '#8a6444' : '#3a2416'; g.fillRect(0, Y(1.0), w, .07 * u);
  // window (x -3.9..-2.6, y 1.05..2.55): dawn snow outside or a bright winter day
  const wx0 = X(-3.9), wx1 = X(-2.6), wy0 = Y(2.55), wy1 = Y(1.05);
  g.fillStyle = day ? lg(g, 0, wy0, 0, wy1, [[0, '#dfe8f2'], [1, '#f6f1e4']]) : lg(g, 0, wy0, 0, wy1, [[0, '#1c2440'], [1, '#3a4664']]);
  g.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  // snowy roofs across the street
  g.fillStyle = day ? '#c4ccd8' : '#2a3250'; g.beginPath(); g.moveTo(wx0, Y(1.6)); g.lineTo(X(-3.5), Y(1.85)); g.lineTo(X(-3.1), Y(1.6)); g.lineTo(X(-2.95), Y(1.75)); g.lineTo(wx1, Y(1.62)); g.lineTo(wx1, wy1); g.lineTo(wx0, wy1); g.fill();
  g.fillStyle = day ? '#f4f6fa' : '#8a94b4'; g.fillRect(wx0, Y(1.3), wx1 - wx0, .25 * u);
  if (!day) { g.fillStyle = 'rgba(255,190,110,.85)'; g.fillRect(X(-3.45), Y(1.5), u * .08, u * .1); g.fillRect(X(-3.0), Y(1.45), u * .08, u * .1); }
  const R = rng(5); g.fillStyle = day ? 'rgba(255,255,255,.8)' : 'rgba(220,228,255,.7)'; for (let i = 0; i < 40; i++) { g.beginPath(); g.arc(wx0 + R() * (wx1 - wx0), wy0 + R() * (wy1 - wy0), u * (.008 + R() * .01), 0, 7); g.fill(); }
  g.strokeStyle = day ? '#e8e0cc' : '#5a4a3a'; g.lineWidth = u * .06; g.strokeRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
  g.lineWidth = u * .035; g.beginPath(); g.moveTo((wx0 + wx1) / 2, wy0); g.lineTo((wx0 + wx1) / 2, wy1); g.moveTo(wx0, (wy0 + wy1) / 2); g.lineTo(wx1, (wy0 + wy1) / 2); g.stroke();
  g.beginPath(); g.rect(wx0 - u * .04, wy0 - u * .04, wx1 - wx0 + u * .08, wy1 - wy0 + u * .08); ink(g, u * .025);
  g.fillStyle = day ? '#8a6444' : '#3a2416'; g.fillRect(wx0 - u * .1, wy1, wx1 - wx0 + u * .2, u * .08);
  // the door (x -5.6..-4.6)
  g.fillStyle = day ? '#5a3a22' : '#1e120a'; g.fillRect(X(-5.6), Y(2.3), u, 2.3 * u); g.beginPath(); g.rect(X(-5.6), Y(2.3), u, 2.3 * u); ink(g, u * .025);
  g.fillStyle = day ? '#cfe0ee' : '#2a3456'; g.fillRect(X(-5.45), Y(2.15), u * .7, u * .6);
  g.fillStyle = '#c8a050'; g.beginPath(); g.arc(X(-4.75), Y(1.1), u * .035, 0, 7); g.fill();
  // poster: KOLİ POSTASI (the parcel post was new that January)
  const px0 = X(-2.15), py0 = Y(2.6), pw = u * .9, ph = u * 1.15;
  g.save(); g.translate(px0 + pw / 2, py0 + ph / 2); g.rotate(-.02);
  g.fillStyle = day ? '#efe2c4' : '#8a7a5e'; g.fillRect(-pw / 2, -ph / 2, pw, ph); g.beginPath(); g.rect(-pw / 2, -ph / 2, pw, ph); ink(g, u * .015);
  g.fillStyle = day ? '#a8231d' : '#5a1a14'; g.font = `700 ${u * .12}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('KOLİ', 0, -ph * .34); g.fillText('POSTASI', 0, -ph * .22);
  stampPaint(g, 0, ph * .08, pw * .36, { val: '5¢', col: day ? '#b8322a' : '#6a2a22' });
  g.fillStyle = day ? '#3a2a1a' : '#2a2016'; g.font = `700 ${u * .07}px ${FONTS.ui}`; g.fillText('1 OCAK 1913', 0, ph * .38);
  g.restore();
  // the clock (x -.75, y 2.75)
  const cx = X(-.75), cy = Y(2.75), cr = u * .26;
  g.beginPath(); g.arc(cx, cy, cr * 1.15, 0, 7); g.fillStyle = day ? '#6a4628' : '#2a1a10'; g.fill(); ink(g, u * .02);
  g.beginPath(); g.arc(cx, cy, cr, 0, 7); g.fillStyle = day ? '#f2ead6' : '#8a7c62'; g.fill(); ink(g, u * .012);
  g.strokeStyle = OUT; g.lineWidth = u * .012; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; g.beginPath(); g.moveTo(cx + Math.cos(a) * cr * .82, cy + Math.sin(a) * cr * .82); g.lineTo(cx + Math.cos(a) * cr * .95, cy + Math.sin(a) * cr * .95); g.stroke(); }
  const hand = (a, l, wd) => { g.lineWidth = wd; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.sin(a) * l, cy - Math.cos(a) * l); g.stroke(); };
  hand(day ? 2.4 : 3.75, cr * .5, u * .03); hand(day ? 0 : 0, cr * .75, u * .02);
  // the light: a warm pool from the lamp (night) or a soft wash from the window (day)
  if (day) { pool(g, X(-3.25), Y(1.6), u * 4.5, .28, '255,246,226'); g.fillStyle = 'rgba(40,30,20,.1)'; g.fillRect(0, 0, w, h); }
  else { pool(g, X(LAMP[0]), Y(1.9), u * 3.2, .5); g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(0,0,0,.45)'], [.35, 'rgba(0,0,0,0)'], [.75, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.4)']]); g.fillRect(0, 0, w, h); }
}
// the pigeonhole cabinet behind the clerk (2.6 x 1.6): cubbies with letters and small parcels
function cubbyPaint(g, w, h, day) {
  const R = rng(3), cols = 9, rows = 6, bw = w / cols, bh = h / rows;
  g.fillStyle = woodFill(g, w, h, day); g.fillRect(0, 0, w, h);
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const x = c * bw, y = r * bh;
    g.fillStyle = day ? '#2a1a10' : '#120a06'; g.fillRect(x + bw * .1, y + bh * .12, bw * .8, bh * .78);
    const k = R();
    if (k < .55) { for (let i = 0; i < 1 + Math.floor(R() * 3); i++) { g.fillStyle = mix(day ? '#efe6d2' : '#8a8070', '#c8b896', R() * .5); g.save(); g.translate(x + bw * (.3 + R() * .4), y + bh * .75); g.rotate((R() - .5) * .4); g.fillRect(-bw * .3, -bh * .45, bw * .55, bh * .5); g.restore(); } }
    else if (k < .7) parcelPaint(g, x + bw * .5, y + bh * .88, bw * .6, bh * .45, { seed: r * 9 + c, col: day ? '#b88a58' : '#6a4a2e' });
  }
  g.strokeStyle = OUT; g.lineWidth = Math.max(2, w * .006); g.strokeRect(1, 1, w - 2, h - 2);
  g.fillStyle = day ? '#e0cfa8' : '#6a5a42'; g.font = `700 ${bh * .32}px ${FONTS.ui}`; g.textAlign = 'center';
  void g;
}
function woodFill(g, w, h, day) { return lg(g, 0, 0, w, h, [[0, day ? '#7a5434' : '#3a2414'], [1, day ? '#5a3a22' : '#24160c']]); }
// counter front (4.4 x .62): panelled wood with a brass rail
function counterFront(g, w, h, day) {
  woodTex(g, w, h, { seed: 8, base: day ? '#5e3e24' : '#3a2414', planks: 1 });
  const n = 6; g.strokeStyle = day ? 'rgba(20,10,4,.45)' : 'rgba(0,0,0,.55)'; g.lineWidth = h * .025;
  for (let i = 0; i < n; i++) { const x = w * (i + .1) / n; g.strokeRect(x, h * .2, w / n * .8, h * .62); }
  g.fillStyle = day ? 'rgba(255,240,210,.12)' : 'rgba(255,184,96,.12)'; g.fillRect(0, 0, w, h * .5);
  g.fillStyle = '#c8a050'; g.fillRect(0, h * .02, w, h * .05);
  if (!day) { g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(0,0,0,.55)'], [.4, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.35)']]); g.fillRect(0, 0, w, h); }
  g.strokeStyle = OUT; g.lineWidth = Math.max(2, h * .02); g.strokeRect(1, 1, w - 2, h - 2);
}
function counterTop(g, w, h, day) {
  woodTex(g, w, h, { seed: 9, base: day ? '#7a5434' : '#4a2e18', planks: 2 });
  if (day) pool(g, w * .2, h * .5, w * .6, .18, '255,246,226'); else pool(g, w * (LAMP[0] + .6) / 4.4, h * .5, w * .35, .55);
}
// the brass grille on the counter's right half (window of the clerk), with the arched opening
function grillePaint(g, w, h, day) {
  const brass = day ? '#c8a050' : '#8a6a30';
  g.strokeStyle = brass; g.lineWidth = w * .012;
  for (let x = w * .04; x < w; x += w * .06) { g.beginPath(); g.moveTo(x, h * .08); g.lineTo(x, h); g.stroke(); }
  g.lineWidth = w * .03; g.beginPath(); g.moveTo(0, h * .06); g.lineTo(w, h * .06); g.stroke();
  g.strokeStyle = 'rgba(27,20,17,.6)'; g.lineWidth = w * .006; for (let x = w * .04; x < w; x += w * .06) { g.beginPath(); g.moveTo(x + w * .006, h * .08); g.lineTo(x + w * .006, h); g.stroke(); }
}
// the hanging oil lamp: chain, brass font, glass chimney, flame (glow = 0 for day)
function lampPaint(g, w, h, glow) {
  const cx = w / 2;
  g.strokeStyle = '#3a2a1a'; g.lineWidth = w * .03; g.beginPath(); g.moveTo(cx, 0); g.lineTo(cx, h * .42); g.stroke();
  g.beginPath(); g.moveTo(cx - w * .4, h * .46); g.quadraticCurveTo(cx, h * .36, cx + w * .4, h * .46); g.lineTo(cx + w * .3, h * .5); g.lineTo(cx - w * .3, h * .5); g.closePath();
  g.fillStyle = '#3a4a3a'; g.fill(); ink(g, w * .025);
  // chimney
  g.beginPath(); g.moveTo(cx - w * .1, h * .52); g.quadraticCurveTo(cx - w * .2, h * .66, cx - w * .1, h * .78); g.lineTo(cx + w * .1, h * .78); g.quadraticCurveTo(cx + w * .2, h * .66, cx + w * .1, h * .52); g.closePath();
  g.fillStyle = glow > 0 ? `rgba(255,236,190,${.35 + .5 * glow})` : 'rgba(220,230,240,.35)'; g.fill(); ink(g, w * .02);
  if (glow > 0) { g.fillStyle = `rgba(255,214,140,${glow})`; g.beginPath(); g.ellipse(cx, h * .7, w * .045, h * .05, 0, 0, 7); g.fill(); }
  // brass font
  g.beginPath(); g.ellipse(cx, h * .84, w * .22, h * .07, 0, 0, 7); g.fillStyle = lg(g, cx - w * .22, 0, cx + w * .22, 0, [[0, '#8a6630'], [.5, '#f0c870'], [1, '#7a5626']]); g.fill(); ink(g, w * .02);
}

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = { G, night: {}, day: {} };
  for (const day of [false, true]) {
    const D = day ? S.day : S.night, grp = new ctx.THREE.Group(); G.add(grp); D.grp = grp;
    card(grp, 12, 4.4, (g, w, h) => wallPaint(g, w, h, day), { pos: [0, 2.2, -2.6], px: 150, order: 1 });
    card(grp, 2.6, 1.6, (g, w, h) => cubbyPaint(g, w, h, day), { pos: [1.55, 1.6, -2.5], px: 220, order: 2 });
    card(grp, 12, 7, (g, w, h) => { woodTex(g, w, h, { seed: 3, base: day ? '#5a3c26' : '#24160c', planks: 16, vertical: true });
      if (day) pool(g, w * .22, h * .2, w * .4, .25, '255,246,226'); else pool(g, w * (LAMP[0] + 6) / 12, h * .25, w * .25, .32); }, { pos: [0, 0, .9], rot: [-Math.PI / 2, 0, 0], px: 90, order: 0 });
    card(grp, 4.6, .55, (g, w, h) => counterTop(g, w, h, day), { pos: [1.3, TOP, (CZ0 + CZ1) / 2], rot: [-Math.PI / 2, 0, 0], px: 240, order: 24 });
    card(grp, 4.6, TOP, (g, w, h) => counterFront(g, w, h, day), { pos: [1.3, TOP / 2, CZ0], px: 240, order: 25 });
    card(grp, 1.9, .85, (g, w, h) => grillePaint(g, w, h, day), { pos: [2.45, TOP + .43, (CZ0 + CZ1) / 2], px: 300, order: 27 });
  }
  // the lamp (night) and its halo
  S.lamp = card(G, .34, .9, (g, w, h, k) => lampPaint(g, w, h, k ?? 1), { pos: [LAMP[0], LAMP[1] + .25, LAMP[2]], px: 500, order: 40 });
  S.halo = card(G, 3.4, 3.4, (g, w, h) => glowTex(g, w, h, WARM, .14), { pos: [LAMP[0], LAMP[1] - .05, LAMP[2] + .05], add: true, order: 41 });
  // people
  S.memur = kuklaCard(G, KADRO.memur, { h: 1.75, pos: [1.0, 0, -1.35], order: 20, px: 420 });
  S.anne = kuklaCard(G, KADRO.anne, { h: 1.72, pos: [-.55, 0, -.2], order: 30, px: 420 });
  S.baba = kuklaCard(G, KADRO.baba, { h: 1.8, pos: [-1.25, 0, .05], order: 31, px: 420, wide: 1.1 });
  S.queue = [0, 1, 2, 3].map(i => kuklaCard(G, kalabalik(i + 2), { h: 1.72 + (i % 2) * .08, pos: [-.7 - i * .75, 0, -.15 + i * .12], order: 30 + i, px: 300, wide: 1.1 }));
  // the scale (hero) and what sits on it: the basket or parcels. Repainted only when the reading changes.
  S.scale = card(G, .5, SCALE.s, (g, w, h, o) => scalePaint(g, w / 2, h, h, o || {}), { pos: [SCALE.x, TOP + SCALE.s / 2, SCALE.z], px: 1800, order: 34 });
  S.basket = card(G, .5, .5, (g, w, h, o) => basketPaint(g, w / 2, h * .98, w * .7, o || {}), { pos: [SCALE.x, PLATE_Y + .25, SCALE.z + .02], px: 1400, order: 36 });
  S.parcels = [0, 1, 2, 3].map(i => card(G, .32, .26, (g, w, h, o) => { parcelPaint(g, w / 2, h * .97, w * (.9 - i * .06), h * (.6 + (i % 2) * .25), { seed: i + 3, tag: i === 0 ? 'Columbus' : '', col: ['#b88a58', '#a87a48', '#c89a62', '#9a6e40'][i] });
    if (o?.stamped) { stampPaint(g, w * .3, h * .62, w * .14, { val: '15¢' }); g.strokeStyle = 'rgba(168,35,29,.8)'; g.lineWidth = w * .012; g.beginPath(); g.arc(w * .36, h * .6, w * .08, 0, 7); g.stroke(); } },
    { pos: [SCALE.x, PLATE_Y + .13, SCALE.z + .02], px: 1200, order: 36 + i }));
  // floor pile of parcels and the mail sack (day)
  S.pile = card(G, 1.6, .7, (g, w, h) => { for (let i = 0; i < 9; i++) { const R = rng(i + 40); parcelPaint(g, w * (.12 + i * .1), h * (.98 - (i % 3) * .26), w * (.13 + R() * .05), h * (.22 + R() * .1), { seed: i + 20, tilt: (R() - .5) * .2 }); } },
    { pos: [2.6, .95, -1.6], px: 400, order: 18 });
  S.sack = card(G, .45, .55, (g, w, h) => { g.beginPath(); g.moveTo(w * .2, h * .1); g.quadraticCurveTo(w * .05, h * .6, w * .15, h); g.lineTo(w * .85, h); g.quadraticCurveTo(w * .95, h * .6, w * .8, h * .1); g.closePath();
    g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#a89470'], [1, '#7a6a4a']]); g.fill(); ink(g, w * .02); g.fillStyle = '#3a2a1a'; g.font = `700 ${h * .14}px ${FONTS.ui}`; g.textAlign = 'center'; g.fillText('U.S. MAIL', w / 2, h * .62); },
    { pos: [1.35, TOP + .2, -.8], px: 700, order: 35 });
  // stamping hand for the close-ups: a stamp seen from the side
  S.stamp = card(G, .12, .26, (g, w, h) => { g.save(); g.translate(w / 2, h * .1); g.beginPath(); g.ellipse(0, h * .06, w * .32, h * .07, 0, 0, 7); g.fillStyle = '#7a5030'; g.fill(); ink(g, w * .05);
    g.beginPath(); g.rect(-w * .14, h * .1, w * .28, h * .6); g.fillStyle = '#5a3a22'; g.fill(); ink(g, w * .05); g.beginPath(); g.rect(-w * .4, h * .68, w * .8, h * .18); g.fillStyle = '#2a2420'; g.fill(); ink(g, w * .05); g.restore(); },
    { pos: [0, 0, 0], px: 1400, order: 39 });
}

// ---------------------------------------------------------------- per frame
// a kukla card keeps its own y (half its height): move it on the floor only
const place = (m, x, z) => { m.position.x = x; m.position.z = z; };
const glide = x => .25 * x + .75 * smoother(x);
const keyOf = o => JSON.stringify(o, (k, v) => typeof v === 'number' ? Math.round(v * 100) / 100 : v);
const paintOnce = (m, o) => { const k = keyOf(o); if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(o); } };
const settle = (t, from, to, t0, f = 9, d = 3.2) => t < t0 ? from : to + (from - to) * Math.exp(-d * (t - t0)) * Math.cos(f * (t - t0));

export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, day = DAYV.has(v), k = glide(clamp01(tl / info.dur));
  S.night.grp.visible = !day; S.day.grp.visible = day;
  const lampOn = day ? 0 : 1 + .04 * Math.sin(t * 6.3) * Math.sin(t * 2.1);
  paintOnce(S.lamp, day ? 0 : 1); S.lamp.material.color.setScalar(day ? 1 : 1.2 * lampOn); S.halo.visible = !day; S.halo.material.opacity = .8 * lampOn;
  const light = day ? { side: -1, col: '255,244,226', k: .5, wash: .2 } : { side: 1, col: WARM, k: .9 };
  const lightL = day ? light : { side: -1, col: WARM, k: .9 };
  // defaults: who is on, where
  for (const q of S.queue) q.visible = false;
  S.pile.visible = day; S.sack.visible = v === 'kural'; S.stamp.visible = false;
  S.basket.visible = false; for (const p of S.parcels) p.visible = false;
  S.anne.visible = S.baba.visible = !day; S.memur.visible = true;
  place(S.anne, -.55, -.2); place(S.baba, -1.25, .05);
  let kg = 0, mark = 5, dialMax = 10, glow = day ? .35 : 1;
  const bOpt = { label: false, stamps: 0, insured: 0, face: { blink: blink(t, 3), look: [.4, -.2] } };
  let memurPose = { blink: blink(t, 7), look: [-.35, .1], light: lightL, bob: .015 * Math.sin(t * 1.6) };
  let annePose = { blink: blink(t, 2), look: [.35, 0], light, smile: .35, bob: .015 * Math.sin(t * 1.8 + 1) };
  let babaPose = { blink: blink(t, 5), look: [.3, 0], light, smile: .25, bob: .015 * Math.sin(t * 1.7 + 2) };
  let look = { bg: day ? '#d8d0c0' : '#07050a', bloom: day ? .5 : .85, bloomAt: day ? 1.1 : .95, vignette: day ? .3 : .6, grain: .02, sat: 1.02, contrast: 1.04, coc: 0 };

  if (v === 'genis') {
    // the couple walks in from the door; the father carries the basket
    const w = smoother(ramp(tl, 0, 2.3));
    place(S.baba, lerp(-4.6, -1.35, w), .1); place(S.anne, lerp(-3.9, -.65, w), -.15);
    const walking = tl < 2.3;
    babaPose = { ...babaPose, walk: walking ? tl * 7.5 : undefined, handR: [.55, -2.1], holdR: holdBasket({ s: 2.6, dx: .3, dy: .5 }), handL: [-.2, -2.2], frontR: true };
    annePose = { ...annePose, walk: walking ? tl * 7.5 + 1 : undefined, look: [.5, 0] };
    memurPose = { ...memurPose, look: [-.6, 0], brow: .2 };
    setCam(ctx.cam, { pos: [lerp(-.9, -.45, k), lerp(1.3, 1.18, k), lerp(5.4, 4.5, k)], look: [lerp(-.9, -.35, k), .8, -1], fov: 34 });
    Object.assign(look, { focus: 5.0, coc: 7, range: 2.6, nearK: 1.4 });
  } else if (v === 'orta') {
    // he lifts the basket onto the scale at 1.3-2.0 s, the clerk leans in
    const put = smoother(ramp(tl, 1.0, 1.9));
    place(S.baba, -.62, -.55); place(S.anne, -1.35, -.4);
    if (put < 1) babaPose = { ...babaPose, handR: [lerp(.6, 1.6, put), lerp(-2.2, -3.1, put)], holdR: holdBasket({ s: 2.6, dx: .3, dy: .5 }), frontR: true, look: [.5, .2], lean: .05 * put };
    else { babaPose = { ...babaPose, handR: [1.2, -2.0], look: [.5, .3] }; S.basket.visible = true; }
    kg = settle(tl, 0, 4.9, 1.9, 8, 2.5);
    memurPose = { ...memurPose, look: [-.5, .35], lean: -.06 * smoother(ramp(tl, 1.6, 2.4)), brow: .3 * ramp(tl, 1.9, 2.3) };
    annePose = { ...annePose, look: [.6, .1], smile: .45 };
    setCam(ctx.cam, { pos: [lerp(-.2, .0, k), lerp(1.08, 1.02, k), lerp(3.3, 2.8, k)], look: [lerp(-.25, -.05, k), .85, -.8], fov: 32 });
    Object.assign(look, { focus: 3.2, coc: 8, range: 1.6, nearK: 1.4 });
  } else if (v === 'terazi') {
    S.basket.visible = true; S.anne.visible = S.baba.visible = false;
    kg = settle(tl, 7.2, 4.9, .15, 7.5, 1.9);
    bOpt.face = { look: [.2, -.4], blink: blink(t, 4), mouth: tl > 2.4 && tl < 3.2 ? .4 : 0 };
    memurPose = { ...memurPose, look: [-.3, .6], lean: -.08 };
    setCam(ctx.cam, { pos: [lerp(.05, .18, k), lerp(.98, .93, k), lerp(.78, .58, k)], look: [lerp(.2, .24, k), lerp(.86, .82, k), SCALE.z], fov: 30 });
    Object.assign(look, { focus: ctx.cam.position.distanceTo(S.scale.position), coc: 12, range: .35, nearK: 1.6 });
  } else if (v === 'pul') {
    // the label: three 5-cent stamps land (.25, .75, 1.25 s), the red insured stamp hits at 2.0 s
    S.basket.visible = true; S.anne.visible = S.baba.visible = false;
    kg = 4.9; bOpt.label = true; bOpt.stamps = tl > 1.25 ? 3 : tl > .75 ? 2 : tl > .25 ? 1 : 0; bOpt.insured = smoother(ramp(tl, 2.0, 2.08)); bOpt.glow = .6 + .4 * Math.sin(t * 4);
    bOpt.face = { look: [.5, .3], blink: blink(t, 4) };
    setCam(ctx.cam, { pos: [lerp(.36, .33, k), lerp(1.0, .99, k), lerp(-.25, -.33, k)], look: [.31, .97, SCALE.z], fov: 30, roll: tl > 2.0 && tl < 2.2 ? .004 * Math.sin((tl - 2) * 80) : 0 });
    Object.assign(look, { focus: ctx.cam.position.distanceTo(S.basket.position), coc: 11, range: .2, nearK: 1.4 });
  } else if (v === 'skec' || v === 'skec2') {
    S.basket.visible = true; kg = 4.9;
    const a = (x, y) => talk(t, x, y, 3), m = (x, y) => talk(t, x, y, 9);
    place(S.anne, -.35, -.62); place(S.baba, -1.05, -.75);
    annePose = { ...annePose, mouth: Math.max(a(21.93, 23.6), a(25.6, 26.25), a(26.5, 27.95)), look: [.55, .1], brow: t > 25.5 && t < 27.6 ? .5 : 0, smile: t > 26.4 && t < 28 ? -.1 : .4, handR: t > 25.5 && t < 27.6 ? [1.1, -3.0] : undefined, tilt: t > 26.4 && t < 27.6 ? -.06 : 0 };
    const slam = 29.8;
    const sRaise = smoother(ramp(t, 28.8, 29.5)), sHit = ramp(t, 29.6, slam);
    memurPose = { ...memurPose, mouth: Math.max(m(23.7, 25.42), m(28.1, 29.38)), look: t > 26.4 && t < 28 ? [-.2, .5] : [-.5, .05], brow: t > 26.5 && t < 28 ? .7 : t > 23.5 && t < 25.2 ? -.3 : 0,
      handL: t > 28.7 ? [lerp(-1.0, -1.6, sRaise), lerp(-2.4, -3.6, sRaise) + 1.3 * sHit] : undefined, holdL: t > 28.7 ? holdStamp({ rot: .2 }) : undefined, frontL: true };
    babaPose = { ...babaPose, look: [.6, .1], eyes: t > 26.5 && t < 28.4 ? 'happy' : undefined, smile: .5 };
    bOpt.face = { look: t > 26.4 && t < 28 ? [-.6, -.2] : [.4, -.2], blink: blink(t, 4), mouth: t > 26.6 && t < 27.4 ? .7 : 0 };
    if (v === 'skec') setCam(ctx.cam, { pos: [lerp(.0, .15, k), 1.15, lerp(3.7, 3.4, k)], look: [.1, .88, -.9], fov: 32 });
    else setCam(ctx.cam, { pos: [lerp(.3, .38, k), lerp(1.05, 1.03, k), lerp(2.2, 2.0, k)], look: [.3, .95, -.9], fov: 32, roll: t > slam && t < slam + .2 ? .006 * Math.sin((t - slam) * 70) * (1 - (t - slam) / .2) : 0 });
    Object.assign(look, { focus: ctx.cam.position.distanceTo(S.basket.position), coc: 8, range: 1.6, nearK: 1.3 });
  } else if (v === 'gunduz') {
    S.queue.forEach((q, i) => { q.visible = true; place(q, -.85 - i * .7, -.55 - i * .05); q.setPose({ blink: blink(t, 11 + i), look: [.4, 0], light, bob: .015 * Math.sin(t * 1.7 + i), handR: [.7, -2.0], holdR: holdParcel({ seed: i, w: 1.3 + i * .1, h: .8 + (i % 2) * .3, dx: .3, dy: .4 }), frontR: true }); });
    S.parcels[0].visible = true; S.parcels[0].position.set(SCALE.x, PLATE_Y + .13, SCALE.z + .02); kg = settle(tl, 0, 3.2, .4, 8, 2.6);
    memurPose = { ...memurPose, look: [-.5, .3], smile: .5, light: { side: -1, col: '255,244,226', k: .5, wash: .2 } };
    setCam(ctx.cam, { pos: [lerp(-1.6, -.9, k), lerp(1.25, 1.2, k), lerp(4.9, 4.4, k)], look: [lerp(-1.1, -.6, k), .8, -1], fov: 34 });
    Object.assign(look, { focus: 4.6, coc: 5, range: 2.8, nearK: 1.2 });
  } else if (v === 'kural') {
    // tart (0-.9), yapıştır (1.0-1.5), gönder (1.7-2.6): the parcel slides right into the sack
    const P = S.parcels[0]; P.visible = true;
    const go = smoother(ramp(tl, 1.75, 2.5));
    P.position.set(SCALE.x + go * 1.05, PLATE_Y + .13 - go * .2 + Math.sin(go * Math.PI) * .08, SCALE.z + .02 - go * .02);
    kg = go > .02 ? settle(tl, 3.2, 0, 1.75, 9, 3) : settle(tl, 0, 3.2, .1, 8, 2.6);
    S.stamp.visible = tl > .9 && tl < 1.7;
    const sh = ramp(tl, 1.05, 1.2), up = ramp(tl, 1.3, 1.6);
    S.stamp.position.set(SCALE.x + .04, PLATE_Y + .3 + .25 * (1 - sh) + .25 * up, SCALE.z + .05);
    paintOnce(P, { stamped: tl > 1.2 });
    setCam(ctx.cam, { pos: [lerp(.35, .55, k), lerp(1.12, 1.08, k), lerp(1.1, .95, k)], look: [lerp(.45, .65, k), .8, SCALE.z], fov: 32 });
    Object.assign(look, { focus: ctx.cam.position.distanceTo(S.scale.position), coc: 8, range: .6, nearK: 1.4 });
    S.memur.visible = false;
  } else if (v === 'agirlik') {
    // parcels stack: limit mark 5 -> 9 (tl 1.0) -> 23 (tl 2.2), each with its own parcel
    dialMax = 25; mark = tl < 1.0 ? 5 : tl < 2.2 ? 9 : 23;
    const n = tl < .2 ? 1 : tl < 1.0 ? 2 : tl < 2.2 ? 3 : 4;
    S.parcels.forEach((p, i) => { p.visible = i < n; const drop = i === 0 ? 1 : smoother(ramp(tl, [0, .2, 1.0, 2.2][i], [0, .2, 1.0, 2.2][i] + .25)); p.position.set(SCALE.x + (i % 2 ? .03 : -.03), PLATE_Y + .1 + i * .115 + (1 - drop) * .4, SCALE.z + .02 + i * .001); p.scale.setScalar(.85); });
    kg = settle(tl, 0, [4.5, 8.7, 22.4, 22.4][Math.min(3, n - 1)], tl < 1 ? .2 : tl < 2.2 ? 1.0 : 2.2, 8, 2.4);
    S.memur.visible = false;
    const rise = smoother(ramp(tl, .2, info.dur));
    setCam(ctx.cam, { pos: [lerp(.15, .3, k), lerp(1.0, 1.25, rise), lerp(1.55, 1.75, rise)], look: [.25, lerp(.85, 1.08, rise), SCALE.z], fov: 32 });
    Object.assign(look, { focus: ctx.cam.position.distanceTo(S.scale.position), coc: 9, range: .5, nearK: 1.4 });
  }
  paintOnce(S.scale, { kg, mark, dialMax, glow: glow * (1 + .06 * Math.sin(t * 4.3)) });
  S.scale.material.color.setScalar(day ? 1.0 : 1.12);
  if (S.basket.visible) paintOnce(S.basket, bOpt);
  S.memur.setPose(memurPose); if (S.anne.visible) S.anne.setPose(annePose); if (S.baba.visible) S.baba.setPose(babaPose);
  return look;
}

export function overlay(g, tl, ctx, info) {
  const v = info.v;
  if (v === 'genis') hangTag(g, 'OHIO · OCAK 1913', 1560, 170, { w: 470, h: 120, ax: 1590, ay: -10, rot: .04 });
  if (v === 'terazi') {
    hangTag(g, 'SINIR: 5 KG', 1580, 190, { w: 360, h: 116, ax: 1600, ay: -10, rot: .05 });
    if (tl > 1.9) hangTag(g, '4,9 KG', 330, 820, { w: 260, h: 104, ax: 300, ay: 700, rot: -.05, col: '#e8d8b4' });
  }
  if (v === 'pul') {
    if (tl > 1.25) hangTag(g, '15 SENT', 1580, 200, { w: 300, h: 110, ax: 1600, ay: -10, rot: .05 });
    if (tl > 2.05) hangTag(g, 'SİGORTA: 50 $', 360, 860, { w: 420, h: 110, rot: -.04 });
  }
  if (v === 'skec' && tl < 1.6) nameLabel(g, 'Posta memuru', 'OHIO · 1913', 1250, 820, tl - .2, { side: 'right' });
  if (v === 'gunduz') hangTag(g, '1 OCAK 1913', 1560, 180, { w: 400, h: 120, ax: 1590, ay: -10, rot: .04, sub: 'KOLİ POSTASI BAŞLIYOR' });
  if (v === 'kural') {
    const words = [['TART', 0], ['YAPIŞTIR', 1.0], ['GÖNDER', 1.75]];
    words.forEach(([w, t0], i) => { if (tl > t0) hangTag(g, w, 420 + i * 520, 930, { w: 330, h: 100, rot: (i - 1) * .04 }); });
  }
  if (v === 'agirlik') {
    const tag = tl < 1.0 ? ['5 KG', 'OCAK 1913'] : tl < 2.2 ? ['9 KG', 'AĞUSTOS 1913'] : ['23 KG', '1914'];
    hangTag(g, tag[0], 1560, 220, { w: 320, h: 130, ax: 1590, ay: -10, rot: .05, sub: tag[1] });
  }
}

export const CUES = info => {
  const v = info.v;
  if (v === 'genis') return [{ t: .2, k: 'kapi' }, { t: .5, k: 'adim' }, { t: 1.0, k: 'adim' }, { t: 1.5, k: 'adim' }, { t: 2.0, k: 'adim' }];
  if (v === 'orta') return [{ t: 1.9, k: 'tik' }, { t: 2.0, k: 'parilti' }];
  if (v === 'terazi') return [{ t: .15, k: 'saat' }];
  if (v === 'pul') return [{ t: .25, k: 'kagit' }, { t: .75, k: 'kagit' }, { t: 1.25, k: 'kagit' }, { t: 2.0, k: 'muhur' }];
  if (v === 'skec2') return [{ t: 29.8 - info.t0, k: 'muhur' }];
  if (v === 'gunduz') return [{ t: .1, k: 'kalabalik', dur: 3.2, g: .6 }];
  if (v === 'kural') return [{ t: .1, k: 'tik' }, { t: 1.2, k: 'muhur' }, { t: 1.8, k: 'kagit' }];
  if (v === 'agirlik') return [{ t: .25, k: 'tik' }, { t: 1.05, k: 'tik' }, { t: 2.25, k: 'tik' }];
  return [];
};
