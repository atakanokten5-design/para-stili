// tren : Idaho, 19 February 1914, night. May Pierstorff (5) rides the mail train from Grangeville to Lewiston as a parcel.
//   'dis'   REAL 3D (the film's 3D spice): a low-poly toon train (engine + mail car, lit windows) crosses a snowy valley
//           under the stars; the camera trucks with it and pushes in                                           (L07a)
//   'ic'    inside the mail car: sorting racks, sacks, ONE swinging lamp; May sits on the sacks with her little case,
//           her cousin the mail clerk sorts letters and glances back; name label                                (L07b)
//   'palto' close on her red coat: the parcel label pinned on it, 53 cents of stamps glowing                    (L08)
import * as THREE from 'three';
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, woodTex, paperTex, hangTag, nameLabel, setCam } from '/engine/src/kit.js';
import { kuklaCard, blink, OUT } from '/engine/src/kukla.js';
import { makeSnow } from '/stories/laleden-yapay-zekaya/shots/_sokak_set.js';
import { KADRO, stampPaint } from './_kadro.js';

const WARM = '255,184,96';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w) { g.lineWidth = w; g.strokeStyle = OUT; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- toon helpers (3D)
let RAMP = null;
function toonRamp() { if (RAMP) return RAMP; const d = new Uint8Array([70, 70, 70, 255, 150, 150, 150, 255, 255, 255, 255, 255]); RAMP = new THREE.DataTexture(d, 3, 1, THREE.RGBAFormat); RAMP.minFilter = RAMP.magFilter = THREE.NearestFilter; RAMP.needsUpdate = true; return RAMP; }
function tbox(parent, [w, h, d], pos, col, { hull = .035 } = {}) {
  const geo = new THREE.BoxGeometry(w, h, d);
  const m = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ color: new THREE.Color(col), gradientMap: toonRamp() })); m.position.set(...pos); parent.add(m);
  const o = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#0d0a0a', side: THREE.BackSide })); o.scale.set(1 + hull / w, 1 + hull / h, 1 + hull / d); m.add(o);
  return m;
}
function tcyl(parent, r, len, pos, col, rot = [0, 0, Math.PI / 2]) {
  const geo = new THREE.CylinderGeometry(r, r, len, 12);
  const m = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ color: new THREE.Color(col), gradientMap: toonRamp() })); m.position.set(...pos); m.rotation.set(...rot); parent.add(m);
  const o = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#0d0a0a', side: THREE.BackSide })); o.scale.setScalar(1.06); m.add(o);
  return m;
}
function glowWin(parent, w, h, pos) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffc870') })); m.material.color.multiplyScalar(1.5); m.position.set(...pos); parent.add(m); return m; }

// ---------------------------------------------------------------- painters
function nightSky(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#070a18'], [.6, '#141a34'], [1, '#2a2a48']]); g.fillRect(0, 0, w, h);
  const R = rng(9); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(235,238,255,${.2 + R() * .7})`; const r = R() < .9 ? w * .0006 : w * .0012; g.beginPath(); g.arc(R() * w, R() * h * .75, r, 0, 7); g.fill(); }
  const mx = w * .78, my = h * .2; const gr = g.createRadialGradient(mx, my, 0, mx, my, h * .3); gr.addColorStop(0, 'rgba(220,226,255,.35)'); gr.addColorStop(1, 'rgba(220,226,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#e8ecf6'; g.beginPath(); g.arc(mx, my, h * .035, 0, 7); g.fill();
}
function mountains(g, w, h, col, snowCol, seed, base) {
  const R = rng(seed); g.beginPath(); g.moveTo(0, h); let y = h * base;
  const pts = []; for (let i = 0; i <= 26; i++) { y = h * (base - .3 * Math.abs(Math.sin(i * .7 + seed)) - .1 * R()); pts.push([w * i / 26, y]); }
  pts.forEach(p => g.lineTo(...p)); g.lineTo(w, h); g.closePath(); g.fillStyle = col; g.fill(); g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = h * .004; g.stroke();
  g.save(); g.clip(); g.fillStyle = snowCol; for (const [x, yy] of pts) { g.beginPath(); g.moveTo(x - w * .03, yy + h * .08); g.lineTo(x, yy); g.lineTo(x + w * .03, yy + h * .08); g.closePath(); g.fill(); } g.restore();
  for (let i = 0; i < 70; i++) { const x = R() * w, yy = h * (base + .05 + R() * .3); g.fillStyle = 'rgba(10,14,22,.8)'; g.beginPath(); g.moveTo(x, yy - h * .05); g.lineTo(x - h * .015, yy); g.lineTo(x + h * .015, yy); g.closePath(); g.fill(); }
}
function snowGround(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#4a5478'], [1, '#6a7498']]); g.fillRect(0, 0, w, h);
  const R = rng(3); for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(200,210,240,${.05 + R() * .1})`; g.beginPath(); g.ellipse(R() * w, R() * h, w * .01, h * .01, 0, 0, 7); g.fill(); }
  // the track bed along the middle (canvas y = world z, -20 .. 20)
  const Z = z => (z + 20) / 40 * h; g.fillStyle = '#2a2a36'; g.fillRect(0, Z(-.9), w, Z(.9) - Z(-.9));
  g.fillStyle = '#3a3230'; for (let x = 0; x < w; x += w / 300) g.fillRect(x, Z(-.75), w / 700, Z(.75) - Z(-.75));
  g.fillStyle = '#9aa0b8'; g.fillRect(0, Z(-.55), w, h * .002); g.fillRect(0, Z(.5), w, h * .002);
}
// the mail car's inside: back wall with sorting racks (w 8 x h 3), window strip
function carWall(g, w, h) {
  const u = w / 8, X = x => x * u, Y = y => h - y * u;
  woodTex(g, w, h, { seed: 21, base: '#3a2416', planks: 14, vertical: true });
  // racks (x .3..5.2, y .9..2.6)
  const R = rng(4);
  for (let r = 0; r < 5; r++) for (let c = 0; c < 12; c++) {
    const x = X(.3 + c * .41), y = Y(2.6 - r * .34), bw = u * .38, bh = u * .3;
    g.fillStyle = '#140c08'; g.fillRect(x, y, bw, bh); g.strokeStyle = '#5a3a22'; g.lineWidth = u * .03; g.strokeRect(x, y, bw, bh);
    if (R() < .6) { g.fillStyle = mix('#c8b896', '#8a7a62', R()); g.fillRect(x + bw * .15, y + bh * (.25 + R() * .3), bw * .7, bh * .55); }
  }
  g.fillStyle = '#efe4c8'; g.font = `700 ${u * .12}px ${FONTS.ui}`; g.textAlign = 'center';
  g.font = `700 ${u * .09}px ${FONTS.ui}`; ['GRANGEVILLE', 'COTTONWOOD', 'CRAIGMONT', 'LEWISTON'].forEach((n, i) => g.fillText(n, X(.85 + i * 1.25), Y(2.75)));
  // windows on the right (x 5.6..7.8): night snow going by
  for (const x of [5.7, 6.8]) { g.fillStyle = lg(g, 0, Y(2.4), 0, Y(1.4), [[0, '#0a1024'], [1, '#2a3456']]); g.fillRect(X(x), Y(2.4), u * .9, u * 1.0); g.beginPath(); g.rect(X(x), Y(2.4), u * .9, u * 1.0); ink(g, u * .04); }
  pool(g, X(3.6), Y(2.2), u * 3.5, .45);
  g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(0,0,0,.55)'], [.3, 'rgba(0,0,0,0)'], [.7, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.5)']]); g.fillRect(0, 0, w, h);
}
function sackPile(g, w, h) {
  const R = rng(6);
  for (let i = 0; i < 7; i++) { const cx = w * (.1 + R() * .8), cy = h * (.55 + R() * .35), sw = w * (.18 + R() * .08), sh = h * (.3 + R() * .15);
    g.beginPath(); g.ellipse(cx, cy, sw / 2, sh / 2, (R() - .5) * .5, 0, 7); g.fillStyle = lg(g, cx - sw / 2, cy - sh / 2, cx + sw / 2, cy + sh / 2, [[0, '#b8a47e'], [1, '#6a5a3e']]); g.fill(); ink(g, w * .006);
    g.fillStyle = 'rgba(40,30,20,.7)'; g.font = `700 ${sh * .18}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; if (i % 2) g.fillText('U.S. MAIL', cx, cy); }
  pool(g, w * .5, h * .3, w * .6, .3);
}
function lampPaint(g, w, h) {
  const cx = w / 2;
  g.strokeStyle = '#2a1a10'; g.lineWidth = w * .04; g.beginPath(); g.moveTo(cx, 0); g.lineTo(cx, h * .45); g.stroke();
  g.beginPath(); g.moveTo(cx - w * .3, h * .48); g.lineTo(cx + w * .3, h * .48); g.lineTo(cx + w * .2, h * .55); g.lineTo(cx - w * .2, h * .55); g.closePath(); g.fillStyle = '#4a3a2a'; g.fill(); ink(g, w * .03);
  g.beginPath(); g.moveTo(cx - w * .14, h * .55); g.quadraticCurveTo(cx - w * .22, h * .72, cx - w * .14, h * .86); g.lineTo(cx + w * .14, h * .86); g.quadraticCurveTo(cx + w * .22, h * .72, cx + w * .14, h * .55); g.closePath();
  g.fillStyle = 'rgba(255,226,160,.95)'; g.fill(); ink(g, w * .025);
  g.fillStyle = '#fff4d0'; g.beginPath(); g.ellipse(cx, h * .73, w * .05, h * .05, 0, 0, 7); g.fill();
  g.beginPath(); g.ellipse(cx, h * .9, w * .24, h * .05, 0, 0, 7); g.fillStyle = '#c8a050'; g.fill(); ink(g, w * .025);
}
// May's little suitcase
function casePaint(g, w, h) {
  g.beginPath(); g.roundRect(w * .05, h * .3, w * .9, h * .65, w * .05); g.fillStyle = lg(g, 0, h * .3, 0, h, [[0, '#8a5a32'], [1, '#5a3a1e']]); g.fill(); ink(g, w * .03);
  g.strokeStyle = '#c8a050'; g.lineWidth = w * .03; g.beginPath(); g.moveTo(w * .05, h * .52); g.lineTo(w * .95, h * .52); g.stroke();
  g.beginPath(); g.moveTo(w * .35, h * .3); g.quadraticCurveTo(w * .5, h * .08, w * .65, h * .3); ink(g, w * .05);
}
// the close-up: her coat front with the pinned label and 53 cents of stamps (w 1 x h .8 world)
function coatLabel(g, w, h, glow) {
  const lx = w * .5, ly = h * .5, lw = w * .62, lh = h * .62;
  g.save(); g.translate(lx, ly); g.rotate(-.05);
  g.shadowColor = 'rgba(0,0,0,.4)'; g.shadowBlur = w * .02; g.shadowOffsetY = w * .01;
  g.fillStyle = '#ecdcb8'; g.fillRect(-lw / 2, -lh / 2, lw, lh); g.shadowColor = 'transparent';
  g.beginPath(); g.rect(-lw / 2, -lh / 2, lw, lh); ink(g, w * .006);
  g.fillStyle = '#3a2a1a'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = `700 ${lh * .1}px ${FONTS.ink}`;
  g.fillText('Lewiston, Idaho', -lw * .44, -lh * .34); g.font = `700 ${lh * .075}px ${FONTS.ink}`; g.fillText('Büyükanneye', -lw * .44, -lh * .2);
  const vals = ['10¢', '10¢', '10¢', '10¢', '10¢', '2¢', '1¢'];
  vals.forEach((val, i) => stampPaint(g, -lw * .36 + (i % 4) * lw * .24, lh * .05 + Math.floor(i / 4) * lh * .3, lw * .17, { val, glow, rot: (i % 3 - 1) * .04 }));
  // the safety pin
  g.strokeStyle = '#d8d8d8'; g.lineWidth = w * .006; g.beginPath(); g.moveTo(-lw * .3, -lh * .5); g.lineTo(-lw * .05, -lh * .5); g.stroke();
  g.restore();
}

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  // ---- outside (3D)
  const O = new THREE.Group(); G.add(O); S.out = O;
  card(O, 400, 120, nightSky, { pos: [0, 40, -120], px: 6, order: 0 });
  card(O, 260, 40, (g, w, h) => mountains(g, w, h, '#1e2440', '#7a84a8', 2, .62), { pos: [0, 12, -80], px: 8, order: 1 });
  card(O, 200, 24, (g, w, h) => mountains(g, w, h, '#2a3050', '#9aa4c4', 5, .7), { pos: [0, 6, -45], px: 12, order: 2 });
  card(O, 220, 40, snowGround, { pos: [0, 0, 0], rot: [-Math.PI / 2, 0, 0], px: 10, order: 3 });
  const T = new THREE.Group(); O.add(T); S.train = T;
  // engine
  tbox(T, [3.4, 1.5, 1.5], [0, 1.15, 0], '#2a2a30'); tcyl(T, .62, 3.0, [.2, 1.4, 0], '#34343c');
  tbox(T, [1.4, 2.1, 1.7], [-1.9, 1.45, 0], '#3a2a2a'); tcyl(T, .22, .9, [1.2, 2.35, 0], '#1e1e22', [0, 0, 0]);
  tbox(T, [.5, .3, 1.6], [2.0, .5, 0], '#5a1e1a');
  S.headlamp = glowWin(T, .32, .32, [1.73, 1.8, .0]); S.headlamp.rotation.y = Math.PI / 2;
  for (const x of [-1.3, -.2, .9]) tcyl(T, .48, .25, [x, .5, .78], '#5a1e1a', [Math.PI / 2, 0, 0]);
  glowWin(T, .5, .45, [-1.9, 1.95, .86]);
  // mail car
  tbox(T, [6.4, 2.1, 1.8], [-6.0, 1.55, 0], '#6a2a22'); tbox(T, [6.6, .2, 2.0], [-6.0, 2.7, 0], '#2a2020');
  for (const x of [-8.2, -3.8]) tcyl(T, .4, .2, [x, .4, .8], '#1e1e22', [Math.PI / 2, 0, 0]);
  S.wins = [-8.2, -7.2, -4.8, -3.8].map(x => glowWin(T, .55, .5, [x, 1.85, .91]));
  S.sign = card(T, 2.6, .34, (g, w, h) => { g.fillStyle = '#e8d8a8'; g.font = `700 ${h * .62}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('U.S. MAIL', w / 2, h / 2); }, { pos: [-6.0, 1.15, .91], px: 200, order: 9 });
  S.halo = card(T, 9, 3, (g, w, h) => glowTex(g, w, h, WARM, .1), { pos: [-6, 1.8, 1.3], add: true, order: 10 });
  S.smoke = card(T, 4, 3, (g, w, h) => { const R = rng(3); for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(150,156,180,${.12 + R() * .12})`; g.beginPath(); g.ellipse(w * (.2 + i * .05), h * (.8 - i * .045), w * (.06 + i * .01), h * (.06 + i * .01), 0, 0, 7); g.fill(); } }, { pos: [-.6, 3.6, 0], px: 80, order: 11 });
  S.light1 = new THREE.DirectionalLight('#9aa8d8', 1.4); S.light1.position.set(20, 30, 20); O.add(S.light1);
  S.light2 = new THREE.AmbientLight('#5a6488', 1.1); O.add(S.light2);
  S.snowOut = makeSnow(O, { n: 900, box: [-30, 30, 0, 12, -10, 10], seed: 8, size: .09, opacity: .7, fall: [.5, 1], drift: .4 });

  // ---- inside the mail car (cards)
  const I = new THREE.Group(); G.add(I); S.in = I;
  card(I, 8, 3, carWall, { pos: [0, 1.5, -1.6], px: 180, order: 1 });
  card(I, 8, 4, (g, w, h) => { woodTex(g, w, h, { seed: 5, base: '#2a1a10', planks: 14 }); pool(g, w * .45, h * .35, w * .3, .35); }, { pos: [0, 0, .4], rot: [-Math.PI / 2, 0, 0], px: 100, order: 0 });
  S.sacks = card(I, 2.0, .9, sackPile, { pos: [-1.1, .45, -.9], px: 300, order: 15 });
  S.lamp = card(I, .3, .75, lampPaint, { pos: [-.2, 1.85, -.8], px: 500, order: 30 });
  S.lampHalo = card(I, 2.4, 2.4, (g, w, h) => glowTex(g, w, h, WARM, .12), { pos: [-.2, 1.68, -.75], add: true, order: 31 });
  S.may = kuklaCard(I, KADRO.may, { h: 1.15, pos: [-1.05, .2, -.55], order: 20, px: 500, wide: 1.1 });
  S.kuzen = kuklaCard(I, KADRO.kuzen, { h: 1.78, pos: [1.0, 0, -1.0], order: 18, px: 420, wide: 1.1 });
  S.case = card(I, .34, .3, casePaint, { pos: [-.6, .15, -.35], px: 600, order: 22 });
  S.winSnow = makeSnow(I, { n: 220, box: [2.0, 4.4, 1.1, 2.4, -1.7, -1.65], seed: 2, size: .025, opacity: .8, fall: [.2, .4], drift: .05 });

  // ---- the close-up: a big May and her coat label
  const C = new THREE.Group(); G.add(C); S.close = C;
  card(C, 4, 3, (g, w, h) => { woodTex(g, w, h, { seed: 21, base: '#2e1c10', planks: 10, vertical: true }); pool(g, w * .6, h * .3, w * .5, .4); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, w, h); }, { pos: [0, 1.0, -1.2], px: 120, order: 1 });
  S.mayBig = kuklaCard(C, KADRO.may, { h: 1.15, pos: [0, 0, 0], order: 20, px: 1200, wide: 1.1 });
  S.label = card(C, .3, .24, (g, w, h, k) => coatLabel(g, w, h, k ?? 1), { pos: [.0, .28, .02], px: 2600, order: 24 });
  S.labelHalo = card(C, .9, .9, (g, w, h) => glowTex(g, w, h, WARM, .16), { pos: [0, .28, .03], add: true, order: 25 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur));
  S.out.visible = v === 'dis'; S.in.visible = v === 'ic'; S.close.visible = v === 'palto';
  if (v === 'dis') {
    const x = 6 + tl * 5.5; S.train.position.set(x, 0, 0);
    S.smoke.position.x = -.6 - (tl % 1) * .3; S.snowOut.update(t);
    for (const w of S.wins) w.material.color.setRGB(1.5, 1.2 * (.95 + .05 * Math.sin(t * 9)), .66);
    setCam(ctx.cam, { pos: [x - 4 + lerp(-3, 1, k), lerp(2.2, 1.6, k), lerp(14, 9.5, k)], look: [x - 4.5, 1.6, 0], fov: 34 });
    return { bg: '#070a18', focus: ctx.cam.position.distanceTo(S.train.position), coc: 10, range: 6, nearK: 1, bloom: .9, bloomAt: .95, vignette: .6, grain: .02, sat: 1, contrast: 1.05 };
  }
  if (v === 'ic') {
    const sway = Math.sin(t * 2.2) * .06;
    S.lamp.rotation.z = sway * .5; S.lampHalo.material.opacity = .55 + .06 * Math.sin(t * 7.3);
    S.winSnow.update(t * 4);
    const li = { side: 1, col: WARM, k: .9 };
    S.may.setPose({ sit: true, blink: blink(t, 2), look: tl > 1.8 ? [.6, -.1] : [.1, .1], light: li, smile: .45, handR: [.9, -1.7], bob: .02 * Math.sin(t * 9), tilt: .03 * Math.sin(t * 2.2) });
    S.kuzen.setPose({ blink: blink(t, 5), look: tl > 1.6 ? [-.6, .2] : [.3, -.4], light: { side: -1, col: WARM, k: .9 }, smile: tl > 1.8 ? .6 : .3, handR: [.9, -3.4 + .2 * Math.sin(t * 5)], frontR: true, bob: .015 * Math.sin(t * 9 + 1) });
    setCam(ctx.cam, { pos: [lerp(-.45, -.25, k), lerp(1.0, .95, k) + sway * .05, lerp(2.7, 2.35, k)], look: [lerp(-.3, -.15, k), .9, -1], fov: 34, roll: sway * .02 });
    return { bg: '#07050a', focus: ctx.cam.position.distanceTo(S.may.position), coc: 8, range: 2, nearK: 1.3, bloom: .85, bloomAt: .95, vignette: .6, grain: .02, sat: 1.02, contrast: 1.05 };
  }
  // palto
  const glow = smoother(ramp(tl, .1, .9)) * (1 + .08 * Math.sin(t * 4));
  const key = Math.round(glow * 20) / 20; if (S.label.userData.k !== key) { S.label.userData.k = key; S.label.userData.paint.redraw(key); }
  S.labelHalo.material.opacity = .3 * glow; S.label.material.color.setScalar(.92);
  S.mayBig.setPose({ blink: blink(t, 2), look: [0, .6], smile: .6, light: { side: 0, col: WARM, k: .6 }, tilt: -.05, handL: [-.95, -1.5] });
  setCam(ctx.cam, { pos: [lerp(.06, .02, k), lerp(.42, .45, k), lerp(1.25, 1.0, k)], look: [0, lerp(.36, .4, k), 0], fov: 30 });
  return { bg: '#07050a', focus: ctx.cam.position.distanceTo(S.label.position), coc: 10, range: .3, nearK: 1.3, bloom: .6, bloomAt: 1.05, vignette: .6, grain: .02, sat: 1.02, contrast: 1.05 };
}

export function overlay(g, tl, ctx, info) {
  if (info.v === 'dis') hangTag(g, 'IDAHO · ŞUBAT 1914', 1530, 180, { w: 500, h: 120, ax: 1560, ay: -10, rot: .04 });
  if (info.v === 'ic' && tl > .4) nameLabel(g, 'May Pierstorff', '5 YAŞINDA · POSTA TRENİ', 230, 820, tl - .4);
  if (info.v === 'palto' && tl > .9) hangTag(g, '53 SENT', 1560, 220, { w: 320, h: 120, ax: 1580, ay: -10, rot: .05 });
}
export const CUES = info => {
  if (info.v === 'dis') return [{ t: 0, k: 'ruzgar' }, { t: .3, k: 'saat' }];
  if (info.v === 'ic') return [{ t: .1, k: 'saat' }, { t: 1.7, k: 'kagit' }];
  if (info.v === 'palto') return [{ t: .2, k: 'parilti' }];
  return [];
};
