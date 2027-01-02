// bakanlik : government rooms.
//   'teklif'   1983: a minister hands the prime minister a folder SAKIZ YASAĞI; it lands on the desk          (D01)
//   'red'      close on the desk: a red stamp FAZLA SERT, the folder is pushed back; the PM shakes his head      (D02)
//   'roportaj' about 2000: a reporter holds out a microphone, camera flashes; the older Lee is about to answer   (D07)
//   'koridor'  Washington: a lobbyist with a briefcase walks a plain corridor and knocks on a door              (D10)
// All rooms are generic and faith-neutral: panelling, blinds, a plant, plain columns. No flags, no domes.
import { card, lerp, clamp01, smoother, ramp, rng } from '/engine/src/layer.js';
import { FONTS, glowTex, woodTex, hangTag, nameLabel, setCam } from '/engine/src/kit.js';
import { kuklaCard, blink, talk, OUT } from '/engine/src/kukla.js';
import { KADRO, gumPack, ink, holdFolder, holdMic, holdCase } from './_kadro.js';

const WARM = '255,206,140', COOL = '220,232,255';
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function pool(g, cx, cy, r, a, col = WARM) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- painters
// 1983 office wall (8 x 3.2): teak panelling, a window with blinds and a palm outside, a bookcase, a wall clock
function officeWall(g, w, h) {
  const u = w / 8, R = rng(12);
  woodTex(g, w, h, { seed: 21, base: '#7a5638', planks: 14, vertical: true });
  g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, h * .72, w, h * .28);
  // window with blinds
  const wx = w * .56, wy = h * .14, ww = w * .3, wh = h * .46;
  g.fillStyle = lg(g, 0, wy, 0, wy + wh, [[0, '#bfe0f0'], [1, '#e8f2e0']]); g.fillRect(wx, wy, ww, wh);
  g.fillStyle = '#3a7a4a'; for (let i = 0; i < 7; i++) { g.save(); g.translate(wx + ww * .7, wy + wh * .55); g.rotate(-1.3 + i * .42); g.beginPath(); g.ellipse(ww * .16, 0, ww * .17, ww * .03, 0, 0, 7); g.fill(); g.restore(); }
  for (let y = wy; y < wy + wh; y += wh * .06) { g.fillStyle = 'rgba(240,232,214,.7)'; g.fillRect(wx, y, ww, wh * .035); }
  g.strokeStyle = '#3a2818'; g.lineWidth = u * .05; g.strokeRect(wx, wy, ww, wh);
  // bookcase
  const bx = w * .1, bw = w * .26;
  g.fillStyle = '#4a3020'; g.fillRect(bx, h * .1, bw, h * .62);
  for (let r = 0; r < 4; r++) { const y = h * (.13 + r * .15); for (let x = bx + u * .06; x < bx + bw - u * .1; x += u * (.06 + R() * .05)) { const bh = h * (.09 + R() * .04); g.fillStyle = ['#8a2a22', '#2a4a6a', '#c8a060', '#3a5a3a', '#e8dcc0'][Math.floor(R() * 5)]; g.fillRect(x, y + h * .13 - bh, u * .05, bh); }
    g.fillStyle = '#2a1a10'; g.fillRect(bx, y + h * .13, bw, h * .015); }
  // clock
  g.beginPath(); g.arc(w * .45, h * .22, u * .2, 0, 7); g.fillStyle = '#f4efe2'; g.fill(); ink(g, u * .03);
  g.beginPath(); g.moveTo(w * .45, h * .22); g.lineTo(w * .45, h * .22 - u * .14); g.moveTo(w * .45, h * .22); g.lineTo(w * .45 + u * .1, h * .22 + u * .03); ink(g, u * .025);
  pool(g, w * .7, h * .35, w * .45, .25);
}
function deskTop(g, w, h) { woodTex(g, w, h, { seed: 31, base: '#5a3a22', planks: 3 }); pool(g, w * .5, h * .5, w * .5, .25); g.fillStyle = '#2a4a3a'; g.fillRect(w * .25, h * .15, w * .5, h * .7); g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = h * .02; g.strokeRect(w * .25, h * .15, w * .5, h * .7); }
function deskFront(g, w, h) { woodTex(g, w, h, { seed: 32, base: '#4a3020', planks: 1 }); g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = h * .02; g.strokeRect(w * .06, h * .15, w * .4, h * .7); g.strokeRect(w * .54, h * .15, w * .4, h * .7); g.beginPath(); g.rect(0, 0, w, h); ink(g, h * .02); }
// the folder lying on the desk (w .5 x h .36): manila, tab, title, a sketch of a gum pack with a cross
function folderPaint(g, w, h) {
  g.fillStyle = '#d8b878'; g.beginPath(); g.moveTo(0, h * .1); g.lineTo(w * .3, h * .1); g.lineTo(w * .36, 0); g.lineTo(w * .62, 0); g.lineTo(w * .66, h * .1); g.lineTo(w, h * .1); g.lineTo(w, h); g.lineTo(0, h); g.closePath(); g.fill(); ink(g, w * .012);
  g.fillStyle = '#f2ead6'; g.fillRect(w * .1, h * .2, w * .8, h * .2); g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = w * .005; g.strokeRect(w * .1, h * .2, w * .8, h * .2);
  g.fillStyle = '#3a2a1a'; g.font = `700 ${h * .12}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAKIZ YASAĞI', w / 2, h * .305);
  g.strokeStyle = 'rgba(60,40,20,.35)'; g.lineWidth = h * .012; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(w * .14, h * (.52 + i * .1)); g.lineTo(w * (.86 - (i % 2) * .15), h * (.52 + i * .1)); g.stroke(); }
}
function stampPaint(g, w, h) {
  g.save(); g.translate(w / 2, h / 2); g.rotate(-.14); g.strokeStyle = 'rgba(200,40,40,.92)'; g.lineWidth = h * .07; g.beginPath(); g.roundRect(-w * .44, -h * .36, w * .88, h * .72, h * .1); g.stroke();
  g.fillStyle = 'rgba(200,40,40,.92)'; g.font = `700 ${h * .4}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('FAZLA SERT', 0, h * .03);
  const R = rng(4); g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 160; i++) { g.fillStyle = `rgba(0,0,0,${.3 + R() * .5})`; g.fillRect((R() - .5) * w, (R() - .5) * h, w * .012, w * .008); } g.restore();
}
// press backdrop (8 x 3.2): plain blue boards with a pale stripe pattern; no logos
function pressWall(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#2a3e64'], [1, '#1a2848']]); g.fillRect(0, 0, w, h);
  for (let x = 0; x < w; x += w / 10) { g.fillStyle = 'rgba(255,255,255,.04)'; g.fillRect(x, 0, w / 20, h); }
  g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = w * .002; for (let x = 0; x < w; x += w / 5) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  pool(g, w * .6, h * .45, w * .35, .3, '200,220,255');
}
// Washington corridor end wall + side walls are one long painted card (14 x 3.6), seen in perspective by its placement
function corridorWall(g, w, h) {
  const u = w / 14;
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#ece4d2'], [1, '#d4c8b0']]); g.fillRect(0, 0, w, h);
  g.fillStyle = '#b8a888'; g.fillRect(0, h * .7, w, h * .03); g.fillStyle = '#6a5040'; g.fillRect(0, h * .94, w, h * .06);
  for (let i = 0; i < 5; i++) { const x = u * (1.2 + i * 2.8);
    // plain pilaster
    g.fillStyle = '#e8e0cc'; g.fillRect(x - u * .9, 0, u * .3, h); g.strokeStyle = 'rgba(0,0,0,.18)'; g.lineWidth = u * .01; g.strokeRect(x - u * .9, 0, u * .3, h);
    // door
    g.fillStyle = '#5a3a24'; g.fillRect(x, h * .3, u * .9, h * .64); g.beginPath(); g.rect(x, h * .3, u * .9, h * .64); ink(g, u * .025);
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = u * .012; g.strokeRect(x + u * .1, h * .36, u * .7, h * .24); g.strokeRect(x + u * .1, h * .64, u * .7, h * .24);
    g.fillStyle = '#d8b050'; g.beginPath(); g.arc(x + u * .78, h * .64, u * .035, 0, 7); g.fill();
    g.fillStyle = '#c8a860'; g.fillRect(x + u * .2, h * .22, u * .5, h * .05); g.fillStyle = '#3a2a1a'; g.font = `700 ${h * .028}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(`${210 + i * 2}`, x + u * .45, h * .246);
    // wall lamp
    g.fillStyle = '#f8e8c0'; g.beginPath(); g.ellipse(x + u * 1.55, h * .3, u * .1, h * .035, 0, 0, 7); g.fill(); pool(g, x + u * 1.55, h * .3, u * .8, .35); }
}
function carpet(g, w, h) { g.fillStyle = '#7a2a2a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c8a050'; g.lineWidth = w * .006; g.strokeRect(w * .03, h * .01, w * .94, h * .98); g.fillStyle = 'rgba(0,0,0,.15)'; for (let y = 0; y < h; y += h * .05) g.fillRect(0, y, w, h * .004); }

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  const THREE = ctx.THREE;
  // ---- 1983 office
  const O = new THREE.Group(); G.add(O); S.office = O;
  card(O, 8, 3.2, officeWall, { pos: [0, 1.6, -2.4], px: 170, order: 1 });
  card(O, 8, 4, (g, w, h) => { g.fillStyle = '#6a4a3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#8a3a30'; g.fillRect(w * .2, h * .1, w * .6, h * .6); pool(g, w * .5, h * .3, w * .4, .2); }, { pos: [0, 0, .2], rot: [-Math.PI / 2, 0, 0], px: 80, order: 0 });
  S.pm = kuklaCard(O, KADRO.basbakan, { h: 1.74, pos: [.75, 0, -1.6], order: 10, px: 420, wide: 1.1 });
  S.desk = card(O, 1.7, .7, deskTop, { pos: [.7, .7, -1.15], rot: [-Math.PI / 2, 0, 0], px: 300, order: 12 });
  card(O, 1.7, .7, deskFront, { pos: [.7, .35, -.8], px: 300, order: 13 });
  S.folder = card(O, .5, .36, folderPaint, { pos: [.6, .705, -1.05], rot: [-1.2, 0, 0], px: 1000, order: 14 });
  S.stamp = card(S.folder, .42, .2, stampPaint, { pos: [0, -.05, .003], px: 1000, order: 15 });
  S.minister = kuklaCard(O, KADRO.bakan, { h: 1.72, pos: [-.55, 0, -.75], order: 20, px: 420, wide: 1.1 });
  // ---- press
  const P = new THREE.Group(); G.add(P); S.press = P;
  card(P, 8, 3.2, pressWall, { pos: [0, 1.6, -2.2], px: 170, order: 1 });
  card(P, 8, 4, (g, w, h) => { g.fillStyle = '#2a2a34'; g.fillRect(0, 0, w, h); }, { pos: [0, 0, .2], rot: [-Math.PI / 2, 0, 0], px: 40, order: 0 });
  S.lee = kuklaCard(P, KADRO.basbakan2, { h: 1.74, pos: [.45, 0, -1.3], order: 10, px: 420, wide: 1.1 });
  S.reporter = kuklaCard(P, KADRO.muhabir, { h: 1.66, pos: [-.75, 0, -.6], order: 20, px: 420, wide: 1.1 });
  S.flash = card(P, 6, 4, (g, w, h) => glowTex(g, w, h, '255,255,255', .5), { pos: [-1.4, 1.6, -.4], add: true, order: 30 });
  // ---- Washington corridor: a long wall on the right, seen at an angle, carpet on the floor
  const C = new THREE.Group(); G.add(C); S.corr = C;
  card(C, 14, 3.6, corridorWall, { pos: [.9, 1.8, -5], rot: [0, -Math.PI / 2, 0], px: 110, order: 1 });
  card(C, 3, 3.6, (g, w, h) => { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#e0d8c4'], [1, '#c8bca4']]); g.fillRect(0, 0, w, h); g.fillStyle = '#f4ecd8'; g.fillRect(w * .3, h * .2, w * .4, h * .45); g.strokeStyle = '#8a7a5a'; g.lineWidth = w * .02; g.strokeRect(w * .3, h * .2, w * .4, h * .45); pool(g, w * .5, h * .4, w * .5, .4); }, { pos: [-.6, 1.8, -12], px: 120, order: 0 });
  card(C, 14, 3.6, (g, w, h) => { g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#d0c4aa'], [1, '#e4dac4']]); g.fillRect(0, 0, w, h); g.fillStyle = '#6a5040'; g.fillRect(0, h * .94, w, h * .06); }, { pos: [-2.1, 1.8, -5], rot: [0, Math.PI / 2, 0], px: 60, order: 1 });
  card(C, 3, 16, carpet, { pos: [-.6, 0, -4], rot: [-Math.PI / 2, 0, 0], px: 60, order: 2 });
  S.lob = kuklaCard(C, KADRO.lobici, { h: 1.76, pos: [-.4, 0, -2.0], order: 20, px: 420, wide: 1.1 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur));
  S.office.visible = v === 'teklif' || v === 'red'; S.press.visible = v === 'roportaj'; S.corr.visible = v === 'koridor';
  const office = { light: { side: 1, col: WARM, k: .5 } };
  if (v === 'teklif') {
    // the minister holds the folder out (0-1.9), then it is on the desk (slides in 1.9-2.5); the PM looks down at it
    const give = smoother(ramp(tl, .3, 1.6)), onDesk = tl > 1.9, slide = smoother(ramp(tl, 1.9, 2.5));
    S.minister.setPose({ ...office, blink: blink(t, 3), look: [.6, .1], smile: .25, handR: onDesk ? [.9, -1.6] : [lerp(1.1, 2.4, give), lerp(-1.8, -2.3, give)], holdR: onDesk ? undefined : holdFolder({ text: 'SAKIZ YASAĞI', rot: -.1 }), frontR: true, lean: .06 * give });
    S.pm.setPose({ ...office, blink: blink(t, 6), look: onDesk ? [-.2, .6] : [-.6, .1], brow: onDesk ? .3 : 0, handL: [-.9, -1.4], handR: [.9, -1.4] });
    S.folder.visible = onDesk; S.stamp.visible = false;
    S.folder.position.set(lerp(.1, .6, slide), .72, -1.05); S.folder.rotation.z = lerp(.3, 0, slide);
    setCam(ctx.cam, { pos: [lerp(-.2, .0, k), lerp(1.3, 1.22, k), lerp(3.0, 2.6, k)], look: [lerp(.1, .2, k), .95, -1.1], fov: 34 });
    return { bg: '#120c08', focus: ctx.cam.position.distanceTo(S.pm.position) - .4, coc: 6, range: 1.4, nearK: 1.3, bloom: .5, bloomAt: 1.0, vignette: .5, grain: .02, sat: 1.0, contrast: 1.04 };
  }
  if (v === 'red') {
    // stamp lands at 1.0 s; the PM pushes the folder back 1.7-2.6 s and shakes his head
    const st = ramp(tl, .85, 1.05), push = smoother(ramp(tl, 1.7, 2.6));
    S.folder.visible = true; S.stamp.visible = tl > .85; S.stamp.scale.setScalar(lerp(1.6, 1, smoother(st))); S.stamp.material.opacity = Math.min(1, st * 2);
    S.folder.position.set(lerp(.6, .1, push), .72, lerp(-1.05, -.95, push)); S.folder.rotation.z = lerp(0, .2, push);
    S.pm.setPose({ ...office, blink: blink(t, 6), look: [-.3, .5], brow: -.5, smile: -.35, handR: tl > 1.6 ? [lerp(.9, -.2, push), lerp(-1.6, -1.2, push)] : [.9, -1.4], frontR: true, tilt: tl > 1.6 ? .07 * Math.sin((tl - 1.6) * 11) * (1 - push * .6) : 0 });
    S.minister.setPose({ ...office, blink: blink(t, 3), look: [.6, .3], smile: -.2, brow: .4, handR: [.9, -1.6] });
    setCam(ctx.cam, { pos: [lerp(.55, .45, k), lerp(1.45, 1.4, k), lerp(.9, .7, k)], look: [.45, .82, -1.2], fov: 34, roll: tl > 1.0 && tl < 1.12 ? .006 : 0 });
    return { bg: '#120c08', focus: ctx.cam.position.distanceTo(S.folder.position), coc: 7, range: .8, nearK: 1.3, bloom: .5, bloomAt: 1.0, vignette: .5, grain: .02, sat: 1.0, contrast: 1.05 };
  }
  if (v === 'roportaj') {
    // camera flashes at .4, .9, 1.7 s; the reporter holds the mic out; Lee leans in and starts to speak near the end
    const fl = [.4, .9, 1.7].reduce((a, f) => Math.max(a, Math.exp(-Math.max(0, tl - f) * 14) * (tl >= f ? 1 : 0)), 0);
    S.flash.material.opacity = fl * .9;
    S.reporter.setPose({ blink: blink(t, 2), look: [.6, -.1], light: { side: 1, col: COOL, k: .5 }, smile: .2, brow: .3, handR: [2.4, -2.9], holdR: holdMic({ rot: .9 }), frontR: true, lean: .05 });
    S.lee.setPose({ blink: blink(t, 9), look: [-.5, .05], light: { side: -1, col: '255,255,255', k: .4 + fl * .6 }, smile: tl > 1.4 ? .2 : 0, brow: tl > 1.2 ? .5 : 0, mouth: talk(info.t, info.t0 + 1.6, info.t0 + info.dur, 7), handL: [-1.0, -1.3], handR: tl > 1.2 ? [1.1, -2.0] : [.9, -1.3] });
    setCam(ctx.cam, { pos: [lerp(.1, .25, k), 1.2, lerp(2.4, 2.0, k)], look: [lerp(0, .15, k), 1.0, -1.1], fov: 34 });
    return { bg: '#0c1020', focus: ctx.cam.position.distanceTo(S.lee.position), coc: 7, range: 1.2, nearK: 1.3, bloom: .6 + fl * .4, bloomAt: .95, vignette: .5, grain: .02, sat: 1.0, contrast: 1.05 };
  }
  // koridor: the lobbyist walks toward the camera-side door (0-1.4), turns to it, knocks three times (1.6-2.2)
  const w = ramp(tl, 0, 1.4);
  S.lob.position.z = lerp(-4.2, -2.2, w) + 0; S.lob.position.x = lerp(-.7, -.1, w);
  const knock = tl > 1.6 && tl < 2.3 ? Math.max(0, Math.sin((tl - 1.6) * 3 * Math.PI / .7 * 1)) : 0;
  S.lob.setPose({ walk: w < 1 ? t * 6 : undefined, bob: w < 1 ? .025 * Math.abs(Math.sin(t * 6)) : 0, blink: blink(t, 4), look: w < 1 ? [0, 0] : [.8, -.05], smile: .3, light: { side: 1, col: WARM, k: .5 },
    handL: [-.95, -.9], holdL: holdCase({ col: '#2a1e16' }), handR: w < 1 ? [.9, -1.3] : [lerp(1.6, 2.0, knock), -2.4], frontR: false });
  setCam(ctx.cam, { pos: [lerp(-1.2, -1.0, k), 1.2, lerp(1.6, 1.2, k)], look: [lerp(-.1, .3, k), 1.05, -2.6], fov: 36 });
  return { bg: '#1a140c', focus: ctx.cam.position.distanceTo(S.lob.position), coc: 6, range: 1.8, nearK: 1.3, bloom: .55, bloomAt: 1.0, vignette: .5, grain: .02, sat: 1.0, contrast: 1.04 };
}
export function overlay(g, tl, ctx, info) {
  if (info.v === 'teklif' && tl > .3) hangTag(g, '1983', 1600, 190, { w: 260, h: 116, ax: 1600, ay: -10, rot: .05, sub: 'TEKLİF' });
  if (info.v === 'red') nameLabel(g, 'Lee Kuan Yew', 'BAŞBAKAN · 1983', 1300, 860, tl - .15, { side: 'right' });
  if (info.v === 'roportaj') nameLabel(g, 'Lee Kuan Yew', 'ESKİ BAŞBAKAN', 1240, 860, tl - .2, { side: 'right' });
  if (info.v === 'koridor' && tl > .3) hangTag(g, 'WASHINGTON', 300, 190, { w: 420, h: 116, ax: 300, ay: -10, rot: -.05, sub: 'LOBİ' });
}
export const CUES = info => {
  if (info.v === 'teklif') return [{ t: 1.95, k: 'kagit' }];
  if (info.v === 'red') return [{ t: 1.0, k: 'muhur' }, { t: 1.75, k: 'kagit' }];
  if (info.v === 'roportaj') return [{ t: .4, k: 'tik' }, { t: .9, k: 'tik' }, { t: 1.7, k: 'tik' }, { t: 0, k: 'kalabalik', dur: 2.4, g: .5 }];
  if (info.v === 'koridor') return [{ t: .2, k: 'adim' }, { t: .7, k: 'adim' }, { t: 1.2, k: 'adim' }, { t: 1.65, k: 'tik' }, { t: 1.88, k: 'tik' }, { t: 2.11, k: 'tik' }];
  return [];
};
