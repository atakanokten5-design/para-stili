// kapi : the last shot, which ties the end of the film back to its first frame (the sample film does the same: its last
// shot returns to the tavern door of its opening). Ohio, January 1913, a dark winter morning: the small wooden post office
// from outside, light snow. The couple walks up the snowy street, the father carrying the basket; the door opens on the
// warm lamp-lit room of the first shot; the camera pushes into the doorway and the picture fades to dark. The film then
// starts again on a01 ('postane' / 'genis'), where the same couple walks in through that door.
// Voice D10 "Bizim hikâyemiz ise, Ohio'da küçük bir postanede başlamıştı." (planned 83.85 s).
// 2.5D: sky -30, neighbouring houses -9, the facade -3, the room behind the door -3.4, a ground card, snow points.
import * as THREE from 'three';
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, setCam, paperTex } from '/engine/src/kit.js';
import { kuklaCard, blink, OUT } from '/engine/src/kukla.js';
import { makeSnow } from '/stories/laleden-yapay-zekaya/shots/_sokak_set.js';
import { KADRO, holdBasket } from './_kadro.js';

const WARM = '255,184,96';
const FX = 0, FZ = -3;                 // facade centre x, z
const DOOR = { x: .55, w: .95, h: 2.0 }; // door: centre x (world), width, height (bottom on the step at y .12)
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w) { g.lineWidth = w; g.strokeStyle = OUT; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }

// ---------------------------------------------------------------- painters
function skyPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#0c1024'], [.55, '#1c2240'], [.85, '#3a3656'], [1, '#5a4a5a']]); g.fillRect(0, 0, w, h);
  const R = rng(3);
  for (let i = 0; i < 160; i++) { const x = R() * w, y = R() * h * .6, r = h * (.0015 + R() * .002); g.fillStyle = `rgba(240,240,255,${.25 + R() * .5})`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
  // a low, faint warm band: the morning still far away
  const gr = g.createRadialGradient(w * .7, h * 1.05, 0, w * .7, h * 1.05, h * .7); gr.addColorStop(0, 'rgba(255,170,120,.28)'); gr.addColorStop(1, 'rgba(255,170,120,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
}
// low neighbouring houses with snowy gable roofs, a few lit windows (no towers)
function rowPaint(g, w, h) {
  const R = rng(9), u = h / 4;
  let x = -u * .5;
  while (x < w) {
    const bw = u * (1.6 + R() * 1.4), bh = u * (1.3 + R() * .9), roof = u * (.6 + R() * .5), y = h;
    const col = mix('#2a2a3c', '#3c3444', R());
    g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - bh); g.lineTo(x + bw / 2, y - bh - roof); g.lineTo(x + bw, y - bh); g.lineTo(x + bw, y); g.closePath(); g.fillStyle = col; g.fill(); ink(g, u * .03);
    // snow on the roof
    g.beginPath(); g.moveTo(x - u * .06, y - bh + u * .02); g.lineTo(x + bw / 2, y - bh - roof - u * .05); g.lineTo(x + bw + u * .06, y - bh + u * .02);
    g.lineTo(x + bw, y - bh + u * .1); g.lineTo(x + bw / 2, y - bh - roof + u * .1); g.lineTo(x, y - bh + u * .1); g.closePath(); g.fillStyle = '#b8c0d8'; g.fill();
    // chimney
    if (R() > .4) { const cx = x + bw * (.25 + R() * .5); g.fillStyle = '#2a2230'; g.fillRect(cx, y - bh - roof * .9, u * .18, roof * .6); }
    // windows
    const nw = Math.floor(bw / (u * .8));
    for (let i = 0; i < nw; i++) { const lit = R() > .55, wx = x + (i + .5) * bw / nw - u * .14, wy = y - bh * .62;
      g.fillStyle = lit ? 'rgba(255,196,110,.9)' : 'rgba(40,44,64,1)'; g.fillRect(wx, wy, u * .28, u * .36); g.strokeStyle = OUT; g.lineWidth = u * .025; g.strokeRect(wx, wy, u * .28, u * .36); }
    x += bw + u * (.15 + R() * .4);
  }
}
// the post office: a false-front wooden store (7 x 4.6 world). The door is a hole: the room behind shows through it.
function facadePaint(g, w, h) {
  const u = w / 7, X = x => (x + 3.5) * u, Y = y => h - y * u;
  // body: false front (tall flat top) over a lower gable hidden behind it
  g.beginPath(); g.moveTo(X(-3.2), Y(0)); g.lineTo(X(-3.2), Y(3.7)); g.lineTo(X(-2.9), Y(3.7)); g.lineTo(X(-2.9), Y(4.45)); g.lineTo(X(2.9), Y(4.45)); g.lineTo(X(2.9), Y(3.7)); g.lineTo(X(3.2), Y(3.7)); g.lineTo(X(3.2), Y(0)); g.closePath();
  g.save(); g.clip();
  paperTex(g, w, h, { seed: 21, base: '#4a3a30', edge: .6, stains: 10 });
  g.strokeStyle = 'rgba(20,14,10,.35)'; g.lineWidth = u * .02; for (let y = .2; y < 4.5; y += .2) { g.beginPath(); g.moveTo(0, Y(y)); g.lineTo(w, Y(y)); g.stroke(); }
  // warm wash around the door and the lantern
  const gr = g.createRadialGradient(X(DOOR.x), Y(1.3), 0, X(DOOR.x), Y(1.3), u * 2.6); gr.addColorStop(0, `rgba(${WARM},.38)`); gr.addColorStop(1, `rgba(${WARM},0)`); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.restore();
  g.beginPath(); g.moveTo(X(-3.2), Y(0)); g.lineTo(X(-3.2), Y(3.7)); g.lineTo(X(-2.9), Y(3.7)); g.lineTo(X(-2.9), Y(4.45)); g.lineTo(X(2.9), Y(4.45)); g.lineTo(X(2.9), Y(3.7)); g.lineTo(X(3.2), Y(3.7)); g.lineTo(X(3.2), Y(0)); g.closePath(); ink(g, u * .045);
  // snow on the cornice
  g.beginPath(); g.moveTo(X(-3.0), Y(4.45)); g.quadraticCurveTo(X(0), Y(4.62), X(3.0), Y(4.45)); g.lineTo(X(2.9), Y(4.38)); g.lineTo(X(-2.9), Y(4.38)); g.closePath(); g.fillStyle = '#c8d0e4'; g.fill();
  // the sign board
  g.fillStyle = '#e8dcc0'; g.fillRect(X(-2.4), Y(4.15), 4.8 * u, .7 * u); g.strokeStyle = OUT; g.lineWidth = u * .04; g.strokeRect(X(-2.4), Y(4.15), 4.8 * u, .7 * u);
  g.fillStyle = '#2a1e18'; g.font = `700 ${u * .46}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('POST OFFICE', X(0), Y(3.8));
  // windows (lit) left and right of the door
  for (const [cx, ww] of [[-1.85, 1.6], [2.2, .95]]) {
    const x0 = X(cx - ww / 2), y0 = Y(2.7), W = ww * u, H = 1.55 * u;
    g.fillStyle = lg(g, 0, y0, 0, y0 + H, [[0, 'rgba(255,214,140,1)'], [1, 'rgba(240,150,70,1)']]); g.fillRect(x0, y0, W, H);
    // the room inside: shelves of pigeonholes as dark bars
    g.fillStyle = 'rgba(90,50,24,.45)'; for (let i = 0; i < 3; i++) g.fillRect(x0, y0 + H * (.2 + i * .22), W, H * .05);
    // frost in the corners
    g.fillStyle = 'rgba(235,240,255,.55)'; g.beginPath(); g.moveTo(x0, y0 + H); g.quadraticCurveTo(x0 + W * .2, y0 + H * .8, x0 + W * .45, y0 + H); g.fill();
    g.beginPath(); g.moveTo(x0 + W, y0 + H); g.quadraticCurveTo(x0 + W * .85, y0 + H * .85, x0 + W * .7, y0 + H); g.fill();
    g.strokeStyle = OUT; g.lineWidth = u * .05; g.strokeRect(x0, y0, W, H);
    g.lineWidth = u * .03; g.beginPath(); g.moveTo(x0 + W / 2, y0); g.lineTo(x0 + W / 2, y0 + H); g.moveTo(x0, y0 + H / 2); g.lineTo(x0 + W, y0 + H / 2); g.stroke();
    // sill with snow
    g.fillStyle = '#3a2a20'; g.fillRect(x0 - u * .08, y0 + H, W + u * .16, u * .08); g.fillStyle = '#c8d0e4'; g.fillRect(x0 - u * .06, y0 + H - u * .04, W + u * .12, u * .05);
  }
  // window lettering on the big window
  g.fillStyle = 'rgba(60,30,14,.75)'; g.font = `700 ${u * .2}px ${FONTS.ui}`; g.fillText('U.S. MAIL', X(-1.85), Y(1.55));
  // door frame and the hole
  const dx0 = X(DOOR.x - DOOR.w / 2), dy0 = Y(.12 + DOOR.h), dW = DOOR.w * u, dH = DOOR.h * u;
  g.fillStyle = '#2a1c14'; g.fillRect(dx0 - u * .12, dy0 - u * .14, dW + u * .24, dH + u * .14);
  g.strokeStyle = OUT; g.lineWidth = u * .04; g.strokeRect(dx0 - u * .12, dy0 - u * .14, dW + u * .24, dH + u * .14);
  g.save(); g.globalCompositeOperation = 'destination-out'; g.fillRect(dx0, dy0, dW, dH); g.restore();
  // the step
  g.fillStyle = '#5a4a40'; g.fillRect(X(DOOR.x - .75), Y(.14), 1.5 * u, .14 * u); g.strokeStyle = OUT; g.lineWidth = u * .03; g.strokeRect(X(DOOR.x - .75), Y(.14), 1.5 * u, .14 * u);
  g.fillStyle = '#c8d0e4'; g.fillRect(X(DOOR.x - .78), Y(.16), 1.56 * u, .04 * u);
}
// what the open door shows: the warm room of the first shot (lamp glow, pigeonholes, the counter)
function roomPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#7a4a24'], [.5, '#c07a3a'], [1, '#5a3418']]); g.fillRect(0, 0, w, h);
  const gr = g.createRadialGradient(w * .55, h * .3, 0, w * .55, h * .3, h * .7); gr.addColorStop(0, 'rgba(255,226,160,.95)'); gr.addColorStop(1, 'rgba(255,190,110,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = 'rgba(70,36,16,.5)'; for (let i = 0; i < 4; i++) g.fillRect(w * .1, h * (.18 + i * .1), w * .8, h * .02);
  for (let i = 0; i < 5; i++) g.fillRect(w * (.1 + i * .2), h * .18, w * .02, h * .32);
  g.fillStyle = '#3a2214'; g.fillRect(0, h * .66, w, h * .34); g.fillStyle = '#5a3820'; g.fillRect(0, h * .64, w, h * .04);
}
function doorPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#4a2e1e'], [1, '#3a2216']]); g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(20,10,6,.6)'; g.lineWidth = w * .03;
  g.strokeRect(w * .14, h * .08, w * .72, h * .34); g.strokeRect(w * .14, h * .52, w * .72, h * .4);
  // a small window in the upper panel, lit from inside
  g.fillStyle = 'rgba(255,200,120,.9)'; g.fillRect(w * .22, h * .12, w * .56, h * .26); g.strokeStyle = OUT; g.lineWidth = w * .04; g.strokeRect(w * .22, h * .12, w * .56, h * .26);
  g.fillStyle = '#d8b060'; g.beginPath(); g.arc(w * .84, h * .55, w * .05, 0, 7); g.fill();
  g.strokeStyle = OUT; g.lineWidth = w * .05; g.strokeRect(0, 0, w, h);
}
function lanternPaint(g, w, h) {
  g.strokeStyle = OUT; g.lineWidth = w * .06; g.beginPath(); g.moveTo(0, h * .12); g.lineTo(w * .5, h * .12); g.stroke();
  g.beginPath(); g.moveTo(w * .25, h * .2); g.lineTo(w * .75, h * .2); g.lineTo(w * .85, h * .8); g.lineTo(w * .15, h * .8); g.closePath();
  g.fillStyle = 'rgba(255,224,150,1)'; g.fill(); ink(g, w * .06);
  g.beginPath(); g.moveTo(w * .15, h * .8); g.lineTo(w * .85, h * .8); g.lineTo(w * .7, h * .92); g.lineTo(w * .3, h * .92); g.closePath(); g.fillStyle = '#1e1a18'; g.fill(); ink(g, w * .05);
}
function groundPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#7a84a4'], [1, '#a4acc8']]); g.fillRect(0, 0, w, h);
  // warm pool in front of the door (door at x .55, z -3 -> the card spans x -12..12, z -8..6)
  const px = (DOOR.x + 12) / 24 * w, pz = (FZ + 8) / 14 * h;
  const gr = g.createRadialGradient(px, pz, 0, px, pz, w * .14); gr.addColorStop(0, `rgba(${WARM},.55)`); gr.addColorStop(1, `rgba(${WARM},0)`); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  // a trodden path toward the step, and soft drifts
  const R = rng(5);
  g.strokeStyle = 'rgba(70,76,100,.3)'; g.lineWidth = h * .05; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, h * .62); g.quadraticCurveTo(w * .35, h * .48, px, pz + h * .03); g.stroke();
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(230,236,250,${.1 + R() * .2})`; g.beginPath(); g.ellipse(R() * w, R() * h, w * (.02 + R() * .05), h * (.01 + R() * .02), 0, 0, 7); g.fill(); }
}
function shadowPaint(g, w, h, a) { g.filter = `blur(${Math.max(2, h * .15)}px)`; g.fillStyle = `rgba(20,20,36,${a})`; g.beginPath(); g.ellipse(w / 2, h / 2, w * .4, h * .3, 0, 0, 7); g.fill(); g.filter = 'none'; }

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = { G };
  card(G, 90, 34, skyPaint, { pos: [0, 10, -30], px: 24, order: 0 });
  card(G, 26, 4, rowPaint, { pos: [0, 2, -9], px: 70, order: 2 });
  card(G, 24, 14, groundPaint, { pos: [0, 0, -1], rot: [-Math.PI / 2, 0, 0], px: 60, order: 1 });
  S.room = card(G, DOOR.w + .6, DOOR.h + .4, roomPaint, { pos: [FX + DOOR.x, .12 + DOOR.h / 2, FZ - .4], px: 200, order: 4 });
  S.facade = card(G, 7, 4.65, facadePaint, { pos: [FX, 4.65 / 2, FZ], px: 170, order: 6 });
  // the door leaf: hinged on its left edge
  S.hinge = new THREE.Group(); S.hinge.position.set(FX + DOOR.x - DOOR.w / 2, .12 + DOOR.h / 2, FZ - .02); G.add(S.hinge);
  card(S.hinge, DOOR.w, DOOR.h, doorPaint, { pos: [DOOR.w / 2, 0, 0], px: 220, order: 7 });
  // the light spilling out through the open door (additive), the lantern and its halo
  S.spill = card(G, 3.2, 3.2, (g, w, h) => glowTex(g, w, h, WARM, .2), { pos: [FX + DOOR.x, 1.1, FZ + .15], add: true, order: 8 });
  S.lantern = card(G, .3, .5, lanternPaint, { pos: [FX + DOOR.x + .78, 2.45, FZ + .1], px: 500, order: 9 });
  S.halo = card(G, 2.4, 2.4, (g, w, h) => glowTex(g, w, h, WARM, .14), { pos: [FX + DOOR.x + .82, 2.4, FZ + .15], add: true, order: 10 });
  // the couple
  S.baba = kuklaCard(G, KADRO.baba, { h: 1.8, pos: [-3, 0, -1.6], order: 31, px: 420, wide: 1.1 });
  S.anne = kuklaCard(G, KADRO.anne, { h: 1.72, pos: [-3.6, 0, -1.25], order: 32, px: 420 });
  S.sh = [0, 1].map(i => card(G, 1.2, .5, (g, w, h) => shadowPaint(g, w, h, .45), { pos: [0, .01, 0], rot: [-Math.PI / 2, 0, 0], px: 120, order: 3 }));
  S.snow = makeSnow(G, { n: 700, box: [-9, 9, 0, 6, -6, 5], seed: 8, size: .045, opacity: .75, fall: [.3, .6], drift: .3 });
}

// ---------------------------------------------------------------- per frame
const place = (m, x, z) => { m.position.x = x; m.position.z = z; };

export function frame(tl, ctx, G, info) {
  const t = info.t, D = info.dur;
  S.snow.update(t, 0);
  // the walk: 0-2.6 s up the street to the step; the door opens 2.3-3.1 s
  const w = smoother(ramp(tl, 0, 2.7)), walking = tl < 2.6;
  place(S.baba, lerp(-4.4, -.35, w), -1.6); place(S.anne, lerp(-5.2, -1.15, w), -1.25);
  const open = smoother(ramp(tl, 2.3, 3.1));
  S.hinge.rotation.y = open * 1.25;
  const flick = 1 + .05 * Math.sin(t * 6.3) * Math.sin(t * 2.1);
  S.spill.material.opacity = (.25 + .75 * open) * flick * .7; S.room.visible = open > .01;
  S.halo.material.opacity = .75 * flick; S.lantern.material.color.setScalar(1.25 * flick);
  const light = { side: 1, col: WARM, k: .55 + .4 * open };
  S.baba.setPose({ walk: walking ? t * 7.2 : undefined, blink: blink(t, 5), look: [.6, .05], light, smile: .3 + .2 * open,
    handR: [.55, -2.1], holdR: holdBasket({ s: 2.6, dx: .3, dy: .5, face: { look: [.5, -.2] } }), frontR: true, handL: [-.2, -2.2], bob: walking ? .03 * Math.abs(Math.sin(t * 7.2)) : 0 });
  S.anne.setPose({ walk: walking ? t * 7.2 + 1 : undefined, blink: blink(t, 2), look: [.6, .1], light, smile: .35 + .25 * open, bob: walking ? .03 * Math.abs(Math.sin(t * 7.2 + 1)) : 0 });
  for (const [i, m] of [[0, S.baba], [1, S.anne]]) { const s = S.sh[i]; s.position.set(m.position.x - .3, .01, m.position.z + .05); s.scale.set(1.3, 1, 1); }
  // camera: a wide street view that drifts right with the couple, then pushes into the doorway
  const a = smoother(ramp(tl, 0, 2.8)), p = smoother(ramp(tl, 2.6, D));
  const cx = lerp(-1.6, .1, a), dx = FX + DOOR.x;
  setCam(ctx.cam, {
    pos: [lerp(cx, dx, p), lerp(lerp(1.7, 1.5, a), 1.15, p), lerp(lerp(6.4, 5.6, a), -.1, p)],
    look: [lerp(lerp(-1.4, .1, a), dx, p), lerp(1.45, 1.1, p), FZ], fov: lerp(36, 31, p) });
  const fade = smoother(ramp(tl, D - .75, D - .05));
  return { bg: '#07050a', focus: lerp(5.2, 2.9, p), coc: 6, range: 3, nearK: 1.4, bloom: .7 + .15 * open, bloomAt: 1.0,
    vignette: .6, grain: .02, sat: 1.04, contrast: 1.05, fade };
}

export const CUES = [{ t: .1, k: 'ruzgar' }, { t: .4, k: 'adim' }, { t: .95, k: 'adim' }, { t: 1.5, k: 'adim' }, { t: 2.05, k: 'adim' }, { t: 2.35, k: 'kapi' }];
