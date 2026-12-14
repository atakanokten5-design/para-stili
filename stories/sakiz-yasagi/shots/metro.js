// metro : Singapore's MRT. Three sets in one module: the inside of a car at a station (door with its rubber edge and sensor),
// the platform, and the viaduct outside at dusk. The film's sign is a pink wad of gum that glows a little.
//   'vagon'  1991, evening: a hand comes in and presses gum onto the edge of the open door, then leaves           (L01a, L01b)
//   'kapi'   close on the door: it closes, bumps on the gum, springs open; again; the red light blinks           (L01b, L02)
//   'peron'  the platform: the train stands with a door open, commuters wait, the board says GECİKME, the clock runs (L02)
//   'dis'    outside: the train stopped on the viaduct over a low town at dusk; tag S$5 MİLYAR                    (L03)
//   'acilis' 7 November 1987, day: a red ribbon across the platform is cut, the new train rolls out, confetti     (D04)
//   'sensor' close on the door edge in daylight: three wads now, the door bumps and opens                         (D05)
//   'son'    the loop: the car of the opening, wide, a hand with gum reaches for the door; fade to dark            (D13)
// World (car): floor y 0, car wall with the doorway at z -1.6 (doorway x -.75..+.75, y .05..2.05), leaves slide in pockets
// behind the wall at z -1.63, the station seen through the doorway at z -2.8.
import { card, lerp, clamp01, smoother, ramp, rng, mix } from '/engine/src/layer.js';
import { FONTS, glowTex, paperTex, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, blink, OUT } from '/engine/src/kukla.js';
import { makeSnow } from '/stories/laleden-yapay-zekaya/shots/_sokak_set.js';
import { KADRO, kalabalik, gumBlob, armHand, ink, GUM } from './_kadro.js';

const COOL = '214,236,255', PINK = '255,140,180', WARM = '255,196,120';
const DOOR = { w: 1.5, h: 2.0, leaf: .78, z: -1.6 };
let S = null;
const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function pool(g, cx, cy, r, a, col = COOL) { const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(0, 0, g.canvas.width, g.canvas.height); }

// ---------------------------------------------------------------- painters: the car
// car wall (W 9 x H 2.5, x -4.5..4.5): cream panels, windows with the dark station beyond, a bench, a map strip; the doorway is cut out
function carWall(g, w, h, day) {
  const u = w / 9, X = x => (x + 4.5) * u, Y = y => h - y * u;
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#e9e6dc'], [.75, '#d8d4c8'], [1, '#a8a49a']]); g.fillRect(0, 0, w, h);
  // panel seams
  g.strokeStyle = 'rgba(60,60,70,.25)'; g.lineWidth = u * .012; for (let x = -4.5; x < 4.5; x += .9) { g.beginPath(); g.moveTo(X(x), 0); g.lineTo(X(x), h); g.stroke(); }
  // windows: two each side of the door
  for (const x0 of [-3.9, -2.4, 1.2, 2.7]) {
    const wx = X(x0), wy = Y(2.05), ww = u * 1.2, wh = u * .75;
    g.fillStyle = day ? lg(g, 0, wy, 0, wy + wh, [[0, '#cfe2ec'], [1, '#e8eef0']]) : lg(g, 0, wy, 0, wy + wh, [[0, '#14202e'], [1, '#2a3a4a']]); g.beginPath(); g.roundRect(wx, wy, ww, wh, u * .08); g.fill();
    // the station beyond: a lit strip and pillars
    g.fillStyle = day ? 'rgba(255,255,255,.6)' : 'rgba(255,240,210,.55)'; g.fillRect(wx, wy + wh * .2, ww, wh * .08);
    g.fillStyle = day ? 'rgba(90,100,110,.35)' : 'rgba(0,0,0,.45)'; for (let i = 0; i < 3; i++) g.fillRect(wx + ww * (.15 + i * .32), wy + wh * .3, ww * .06, wh * .7);
    g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); g.moveTo(wx + ww * .1, wy); g.lineTo(wx + ww * .3, wy); g.lineTo(wx + ww * .05, wy + wh); g.lineTo(wx - ww * .15 + ww * .1, wy + wh); g.closePath(); g.fill();
    g.beginPath(); g.roundRect(wx, wy, ww, wh, u * .08); ink(g, u * .03);
  }
  // route map strip above the windows (generic dots and a line)
  for (const x0 of [-3.9, 1.2]) { g.fillStyle = '#f4f2ea'; g.fillRect(X(x0), Y(2.35), u * 2.7, u * .2); g.strokeStyle = '#c0392f'; g.lineWidth = u * .02; g.beginPath(); g.moveTo(X(x0 + .15), Y(2.25)); g.lineTo(X(x0 + 2.55), Y(2.25)); g.stroke();
    g.fillStyle = '#c0392f'; for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(X(x0 + .15 + i * .3), Y(2.25), u * .025, 0, 7); g.fill(); } }
  // benches: long seats under the windows
  for (const [x0, x1] of [[-4.5, -.95], [.95, 4.5]]) {
    g.fillStyle = lg(g, 0, Y(.55), 0, Y(.35), [[0, '#c0392f'], [1, '#7a2420']]); g.fillRect(X(x0), Y(.55), (x1 - x0) * u, u * .2); g.beginPath(); g.rect(X(x0), Y(.55), (x1 - x0) * u, u * .2); ink(g, u * .02);
    g.fillStyle = '#8a8a92'; g.fillRect(X(x0), Y(.35), (x1 - x0) * u, u * .35);
  }
  // the door frame: steel surround
  g.fillStyle = '#9aa0a8'; g.fillRect(X(-.86), Y(2.14), u * 1.72, u * 2.14);
  g.beginPath(); g.rect(X(-.86), Y(2.14), u * 1.72, u * 2.14); ink(g, u * .025);
  // light from the ceiling
  pool(g, X(0), Y(2.4), u * 4, day ? .15 : .3, day ? '255,255,250' : COOL);
  g.fillStyle = lg(g, 0, 0, w, 0, [[0, 'rgba(0,0,0,.35)'], [.3, 'rgba(0,0,0,0)'], [.7, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.35)']]); g.fillRect(0, 0, w, h);
  // cut the doorway
  g.clearRect(X(-.75), Y(2.05), u * 1.5, u * 2.0);
}
// a door leaf (w .78 x h 2.0): steel, a tall window, the black rubber edge on the inner side (side -1 = left leaf)
function leafPaint(g, w, h, side, day) {
  g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#b8bec6'], [.5, '#d8dde2'], [1, '#a8aeb6']]); g.fillRect(0, 0, w, h);
  const wx = w * .14, wy = h * .1, ww = w * .72, wh = h * .45;
  g.fillStyle = day ? lg(g, 0, wy, 0, wy + wh, [[0, '#c4d8e4'], [1, '#e4ecf0']]) : lg(g, 0, wy, 0, wy + wh, [[0, '#18242e'], [1, '#34404c']]);
  g.beginPath(); g.roundRect(wx, wy, ww, wh, w * .06); g.fill(); ink(g, w * .025);
  g.fillStyle = 'rgba(255,255,255,.22)'; g.beginPath(); g.moveTo(wx + ww * .2, wy); g.lineTo(wx + ww * .45, wy); g.lineTo(wx + ww * .1, wy + wh); g.lineTo(wx, wy + wh); g.lineTo(wx, wy + wh * .7); g.closePath(); g.fill();
  // the rubber edge
  const ex = side < 0 ? w - w * .07 : 0; g.fillStyle = '#1a1a1e'; g.fillRect(ex, 0, w * .07, h);
  g.beginPath(); g.rect(0, 0, w, h); ink(g, w * .02);
}
// the station beyond the doorway (3 x 2.4): tiled wall, a lit sign, a pillar
function stationPaint(g, w, h, day) {
  g.fillStyle = day ? '#dfe4e6' : '#c8ccc8'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(80,90,100,.18)'; g.lineWidth = w * .002; for (let y = 0; y < h; y += h * .05) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } for (let x = 0; x < w; x += w * .04) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  g.fillStyle = '#2a3a5a'; g.fillRect(w * .2, h * .22, w * .6, h * .12); g.fillStyle = '#f4f2ea'; g.font = `700 ${h * .08}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('PERON 1', w / 2, h * .285);
  g.fillStyle = '#8a8e92'; g.fillRect(w * .72, 0, w * .1, h);
  g.fillStyle = '#d8c060'; g.fillRect(0, h * .9, w, h * .02);
  g.fillStyle = '#9a9a9e'; g.fillRect(0, h * .92, w, h * .08);
  pool(g, w * .5, h * .1, w * .6, day ? .2 : .4, day ? '255,255,250' : '255,246,224');
}
// the arm with the gum (1.4 x 1.0): shoulder off the bottom-right corner, the hand near the top-left
function armPaint(g, w, h, gum) { armHand(g, w * 1.02, h * 1.08, w * .12, h * .2, h * .55, { gum, glow: gum ? .6 : 0, cuff: '#3a4a6a' }); }

// ---------------------------------------------------------------- painters: the platform and the train
// the side of an MRT train (w x h): silver body, red band, windows, doors; open: index of an open door (lit inside), -1 none
function trainSide(g, w, h, { open = -1, day = false, cars = 2 } = {}) {
  const cw = w / cars;
  for (let c = 0; c < cars; c++) {
    const x0 = c * cw + cw * .01, x1 = (c + 1) * cw - cw * .01;
    g.beginPath(); g.roundRect(x0, h * .06, x1 - x0, h * .84, h * .12);
    g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#e6eaee'], [.6, '#c4cad0'], [1, '#8a9098']]); g.fill(); ink(g, h * .02);
    g.fillStyle = '#c0392f'; g.fillRect(x0, h * .66, x1 - x0, h * .07);
    for (let i = 0; i < 4; i++) {
      const dx = x0 + (x1 - x0) * (.12 + i * .25), dw = (x1 - x0) * .09, isOpen = open === c * 4 + i;
      g.fillStyle = isOpen ? (day ? '#f4f0e0' : '#fff2d4') : '#b4bac2'; g.fillRect(dx, h * .14, dw, h * .74); g.beginPath(); g.rect(dx, h * .14, dw, h * .74); ink(g, h * .015);
      if (!isOpen) { g.fillStyle = day ? '#b8ccd8' : '#2a3644'; g.fillRect(dx + dw * .15, h * .2, dw * .3, h * .3); g.fillRect(dx + dw * .55, h * .2, dw * .3, h * .3); g.strokeStyle = '#1a1a1e'; g.lineWidth = h * .008; g.beginPath(); g.moveTo(dx + dw / 2, h * .14); g.lineTo(dx + dw / 2, h * .88); g.stroke(); }
      else { g.fillStyle = 'rgba(255,230,180,.5)'; g.fillRect(dx - dw * .1, h * .14, dw * 1.2, h * .74); }
      if (i < 3) { const wx = dx + dw * 1.25, ww = (x1 - x0) * .13; g.fillStyle = day ? '#b8ccd8' : '#fff0cc'; g.beginPath(); g.roundRect(wx, h * .2, ww, h * .32, h * .04); g.fill(); ink(g, h * .012);
      }
    }
  }
  // the front and back noses
  g.fillStyle = '#2a2e36'; g.beginPath(); g.roundRect(w - cw * .05, h * .1, cw * .04, h * .7, h * .05); g.fill();
}
// platform back wall (12 x 4.2, x -6..6): tiles, a long sign band, poster boxes, a lit ceiling strip
function platformWall(g, w, h, day) {
  const u = w / 12;
  g.fillStyle = day ? '#e8ece8' : '#c4c8c2'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(70,80,90,.16)'; g.lineWidth = u * .006; for (let y = 0; y < h; y += u * .15) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } for (let x = 0; x < w; x += u * .15) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  g.fillStyle = '#26365a'; g.fillRect(0, h * .2, w, u * .28);
  g.fillStyle = '#f4f2ea'; g.font = `700 ${u * .16}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const x of [.15, .5, .85]) g.fillText('MRT  ·  PERON 1', w * x, h * .2 + u * .14);
  const R = rng(7); const pc = ['#e8b84a', '#5a9a7a', '#c86a5a', '#6a8ac8'];
  for (let i = 0; i < 5; i++) { const x = w * (.08 + i * .19), y = h * .38; g.fillStyle = '#f4f2ea'; g.fillRect(x, y, u * .9, u * 1.2); g.fillStyle = pc[i % 4]; g.fillRect(x + u * .08, y + u * .08, u * .74, u * .7);
    g.fillStyle = 'rgba(255,255,255,.7)'; g.beginPath(); g.arc(x + u * .45, y + u * .4, u * (.12 + R() * .1), 0, 7); g.fill(); g.fillStyle = '#3a3a3a'; g.fillRect(x + u * .12, y + u * .88, u * .5, u * .06); g.fillRect(x + u * .12, y + u * 1.0, u * .34, u * .05);
    g.beginPath(); g.rect(x, y, u * .9, u * 1.2); ink(g, u * .015); }
  pool(g, w * .5, 0, w * .7, day ? .18 : .35, day ? '255,255,250' : '255,246,224');
  g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, h * .9, w, h * .1);
}
function platformFloor(g, w, h, day) {
  g.fillStyle = day ? '#b8b4aa' : '#8a8680'; g.fillRect(0, 0, w, h);
  const R = rng(4); for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(${R() < .5 ? '255,255,255' : '0,0,0'},.05)`; g.fillRect(R() * w, R() * h, w * .01, h * .01); }
  g.fillStyle = '#e8c840'; g.fillRect(0, h * .1, w, h * .025);                     // the yellow line (canvas top = far side, near the train)
  g.fillStyle = '#d8d4c8'; g.fillRect(0, 0, w, h * .06);
  const gr = g.createRadialGradient(w * .5, h * .3, 0, w * .5, h * .3, w * .5); gr.addColorStop(0, `rgba(255,250,235,${day ? .2 : .3})`); gr.addColorStop(1, 'rgba(255,250,235,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
}
// the hanging board: dark box, amber dot letters; k 0..1 scrolls the text in
function boardPaint(g, w, h, text) {
  g.fillStyle = '#16161a'; g.beginPath(); g.roundRect(0, 0, w, h, h * .1); g.fill(); ink(g, h * .05);
  g.fillStyle = 'rgba(255,170,60,.12)'; for (let x = w * .05; x < w * .95; x += h * .07) for (let y = h * .2; y < h * .8; y += h * .07) { g.beginPath(); g.arc(x, y, h * .015, 0, 7); g.fill(); }
  g.fillStyle = '#ffb040'; g.font = `700 ${h * .5}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(255,160,50,.9)'; g.shadowBlur = h * .2; g.fillText(text, w / 2, h * .53); g.shadowBlur = 0;
}
function clockPaint(g, w, h, mins) {
  const cx = w / 2, cy = h / 2, r = w * .42;
  g.beginPath(); g.arc(cx, cy, r * 1.1, 0, 7); g.fillStyle = '#2a2e36'; g.fill(); ink(g, w * .02);
  g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fillStyle = '#f4f2ea'; g.fill();
  g.strokeStyle = OUT; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; g.lineWidth = w * (i % 3 ? .012 : .025); g.beginPath(); g.moveTo(cx + Math.cos(a) * r * .8, cy + Math.sin(a) * r * .8); g.lineTo(cx + Math.cos(a) * r * .94, cy + Math.sin(a) * r * .94); g.stroke(); }
  const hand = (a, l, wd) => { g.lineWidth = wd; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.sin(a) * l, cy - Math.cos(a) * l); g.stroke(); };
  hand((18 * 60 + 40 + mins) / 720 * 6.283, r * .5, w * .035); g.strokeStyle = '#c0392f'; hand((40 + mins) / 60 * 6.283, r * .78, w * .02);
  g.fillStyle = OUT; g.beginPath(); g.arc(cx, cy, w * .03, 0, 7); g.fill();
}
// the opening ribbon (2.2 x .5): two stands and a red ribbon with a bow; cut 0..1 drops the halves
function ribbonStand(g, w, h) { g.fillStyle = '#c8a050'; g.fillRect(w * .4, h * .05, w * .2, h * .95); g.beginPath(); g.rect(w * .4, h * .05, w * .2, h * .95); ink(g, w * .06); g.beginPath(); g.ellipse(w / 2, h * .97, w * .45, h * .03, 0, 0, 7); g.fillStyle = '#8a6a30'; g.fill(); ink(g, w * .06); }
function ribbonHalf(g, w, h, side) {
  g.fillStyle = '#c0231d'; g.beginPath(); g.moveTo(side < 0 ? 0 : w, h * .4); g.quadraticCurveTo(w / 2, h * .62, side < 0 ? w : 0, h * .45); g.lineTo(side < 0 ? w : 0, h * .6); g.quadraticCurveTo(w / 2, h * .78, side < 0 ? 0 : w, h * .56); g.closePath(); g.fill(); ink(g, h * .02);
  if (side > 0) { g.fillStyle = '#d8332b'; g.beginPath(); g.ellipse(w * .08, h * .52, w * .08, h * .18, -.5, 0, 7); g.fill(); ink(g, h * .02); g.beginPath(); g.ellipse(w * .08, h * .52, w * .08, h * .18, .9, 0, 7); g.fill(); ink(g, h * .02); }
}
// confetti: a card of coloured flecks
function confetti(g, w, h, seed) { const R = rng(seed), cs = ['#e05a4a', '#e8b84a', '#4a8ad0', '#5aa070', '#f0f0e8']; for (let i = 0; i < 120; i++) { g.save(); g.translate(R() * w, R() * h); g.rotate(R() * 6); g.fillStyle = cs[i % cs.length]; g.fillRect(-w * .008, -w * .004, w * .016, w * .008); g.restore(); } }

// ---------------------------------------------------------------- painters: outside at dusk
function duskSky(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#1a2244'], [.45, '#4a4a78'], [.75, '#c87a6a'], [1, '#f0b07a']]); g.fillRect(0, 0, w, h);
  const R = rng(3); for (let i = 0; i < 120; i++) { g.fillStyle = `rgba(240,240,255,${.2 + R() * .5})`; g.beginPath(); g.arc(R() * w, R() * h * .4, w * .0008, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(255,220,180,.25)'; for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(w * (.1 + R() * .8), h * (.5 + R() * .15), w * (.08 + R() * .08), h * .015, 0, 0, 7); g.fill(); }
}
// a low town: flat-roofed slab blocks with small warm windows, and round trees in front (no towers, no domes)
function townPaint(g, w, h, seed, col, lit) {
  const R = rng(seed); let x = 0;
  while (x < w) {
    const bw = w * (.04 + R() * .05), bh = h * (.35 + R() * .3), y = h - bh;
    g.fillStyle = col; g.fillRect(x, y, bw, bh); g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = w * .001; g.strokeRect(x, y, bw, bh);
    for (let yy = y + bh * .08; yy < h - bh * .05; yy += bh * .09) for (let xx = x + bw * .1; xx < x + bw * .9; xx += bw * .14) if (R() < lit) { g.fillStyle = `rgba(255,${200 + R() * 40 | 0},${120 + R() * 50 | 0},.85)`; g.fillRect(xx, yy, bw * .07, bh * .04); }
    x += bw + w * R() * .01;
  }
  for (let i = 0; i < 40; i++) { const tx = R() * w, tr = h * (.08 + R() * .08); g.fillStyle = mix('#1e2e2a', '#2e4a3a', R()); g.beginPath(); g.arc(tx, h - tr * .6, tr, 0, 7); g.fill(); }
}
function viaductPaint(g, w, h) {
  g.fillStyle = lg(g, 0, 0, 0, h * .22, [[0, '#8a8a94'], [1, '#5a5a66']]); g.fillRect(0, 0, w, h * .22); g.beginPath(); g.rect(0, 0, w, h * .22); ink(g, h * .015);
  g.fillStyle = '#4a4a56'; g.fillRect(0, h * .22, w, h * .04);
  for (let x = w * .03; x < w; x += w * .1) { g.fillStyle = lg(g, x, 0, x + w * .025, 0, [[0, '#5a5a66'], [1, '#3a3a46']]); g.fillRect(x, h * .26, w * .025, h * .74); g.beginPath(); g.rect(x, h * .26, w * .025, h * .74); ink(g, h * .01); }
  g.fillStyle = 'rgba(255,190,140,.25)'; g.fillRect(0, 0, w, h * .05);
}

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  S = {};
  const THREE = ctx.THREE;
  // ---- the car (night and day paint)
  const C = new THREE.Group(); G.add(C); S.car = C;
  S.wallN = card(C, 9, 2.5, (g, w, h) => carWall(g, w, h, false), { pos: [0, 1.25, DOOR.z], px: 240, order: 5 });
  S.wallD = card(C, 9, 2.5, (g, w, h) => carWall(g, w, h, true), { pos: [0, 1.25, DOOR.z], px: 240, order: 5 });
  S.stN = card(C, 3.2, 2.6, (g, w, h) => stationPaint(g, w, h, false), { pos: [0, 1.25, -2.8], px: 200, order: 1 });
  S.stD = card(C, 3.2, 2.6, (g, w, h) => stationPaint(g, w, h, true), { pos: [0, 1.25, -2.8], px: 200, order: 1 });
  S.leafL = card(C, DOOR.leaf, DOOR.h, (g, w, h, d) => leafPaint(g, w, h, -1, !!d), { pos: [-.39, 1.05, -1.63], px: 400, order: 3 });
  S.leafR = card(C, DOOR.leaf, DOOR.h, (g, w, h, d) => leafPaint(g, w, h, 1, !!d), { pos: [.39, 1.05, -1.63], px: 400, order: 3 });
  // gum wads on the inner edge of the right leaf (children of the leaf, so they ride with it)
  S.gums = [0, 1, 2].map(i => card(S.leafR, .14, .14, (g, w, h, o) => gumBlob(g, w / 2, h / 2, w * .2, { glow: o?.glow ?? .6, seed: i + 2 }), { pos: [-DOOR.leaf / 2 + .03, [.06, -.32, .38][i], .01], px: 900, order: 4 }));
  card(C, 9, 4, (g, w, h) => { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#5a5a62'], [1, '#3a3a42']]); g.fillRect(0, 0, w, h); const R = rng(2); for (let i = 0; i < 300; i++) { g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(R() * w, R() * h, w * .004, w * .004); } pool(g, w / 2, 0, w * .4, .25); }, { pos: [0, 0, .4], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  card(C, 9, 3, (g, w, h) => { g.fillStyle = '#d8d6ce'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4; i++) { g.fillStyle = 'rgba(255,255,250,.95)'; g.fillRect(w * (.08 + i * .24), h * .4, w * .14, h * .12); } }, { pos: [0, 2.5, -.2], rot: [Math.PI / 2, 0, 0], px: 120, order: 0 });
  S.poles = [-1.1, 1.1].map(x => card(C, .07, 2.6, (g, w, h) => { g.fillStyle = lg(g, 0, 0, w, 0, [[0, '#7a7e86'], [.4, '#f4f6f8'], [1, '#6a6e76']]); g.fillRect(0, 0, w, h); g.strokeStyle = OUT; g.lineWidth = w * .12; g.strokeRect(0, 0, w, h); }, { pos: [x, 1.3, -1.25], px: 300, order: 12 }));
  S.redLamp = card(C, .14, .1, (g, w, h, on) => { g.fillStyle = on ? '#ff3a2a' : '#5a1a16'; g.beginPath(); g.roundRect(0, 0, w, h, h * .3); g.fill(); ink(g, h * .1); }, { pos: [0, 2.22, -1.58], px: 600, order: 7 });
  S.redHalo = card(C, .9, .9, (g, w, h) => glowTex(g, w, h, '255,60,40', .2), { pos: [0, 2.22, -1.55], add: true, order: 8 });
  S.ceilGlow = card(C, 6, 2, (g, w, h) => glowTex(g, w, h, COOL, .1), { pos: [0, 2.2, -1.4], add: true, order: 9 });
  S.riders = [0, 1, 2, 3].map(i => kuklaCard(C, kalabalik(i + 11), { h: 1.6, pos: [[-2.4, -1.65, 1.7, 2.5][i], .05, -1.45], order: 10 + i, px: 300, wide: 1.1 }));
  S.arm = card(C, 1.4, 1.0, (g, w, h, gum) => armPaint(g, w, h, gum ?? 1), { pos: [0, 0, -1.5], px: 700, order: 20 });
  S.gumHalo = card(C, .5, .5, (g, w, h) => glowTex(g, w, h, PINK, .2), { pos: [0, 0, -1.55], add: true, order: 21 });

  // ---- the platform (night 1991 and day 1987)
  const P = new THREE.Group(); G.add(P); S.plat = P;
  S.pwN = card(P, 12, 4.2, (g, w, h) => platformWall(g, w, h, false), { pos: [0, 2.1, -4.2], px: 150, order: 1 });
  S.pwD = card(P, 12, 4.2, (g, w, h) => platformWall(g, w, h, true), { pos: [0, 2.1, -4.2], px: 150, order: 1 });
  S.trainN = card(P, 11, 1.9, (g, w, h) => trainSide(g, w, h, { open: 2 }), { pos: [0, 1.1, -3.0], px: 160, order: 3 });
  S.trainD = card(P, 11, 1.9, (g, w, h) => trainSide(g, w, h, { open: -1, day: true }), { pos: [0, 1.1, -3.0], px: 160, order: 3 });
  S.pfN = card(P, 14, 4, (g, w, h) => platformFloor(g, w, h, false), { pos: [0, 0, -.6], rot: [-Math.PI / 2, 0, 0], px: 100, order: 0 });
  S.pfD = card(P, 14, 4, (g, w, h) => platformFloor(g, w, h, true), { pos: [0, 0, -.6], rot: [-Math.PI / 2, 0, 0], px: 100, order: 0 });
  S.board = card(P, 1.5, .34, (g, w, h, txt) => boardPaint(g, w, h, txt ?? 'GECİKME'), { pos: [.9, 2.35, -1.7], px: 600, order: 8 });
  S.boardHalo = card(P, 2.2, 1.0, (g, w, h) => glowTex(g, w, h, '255,170,60', .12), { pos: [.9, 2.3, -1.65], add: true, order: 9 });
  S.clock = card(P, .5, .5, (g, w, h, m) => clockPaint(g, w, h, m ?? 0), { pos: [-1.6, 2.35, -1.75], px: 600, order: 8 });
  S.crowd = [0, 1, 2, 3, 4, 5].map(i => kuklaCard(P, kalabalik(i + 3), { h: 1.62 + (i % 3) * .07, pos: [-2.3 + i * .85, 0, -1.6 + (i % 2) * .35], order: 20 + i, px: 300, wide: 1.1 }));
  S.standL = card(P, .14, 1.0, ribbonStand, { pos: [-1.1, .5, -1.9], px: 400, order: 14 });
  S.standR = card(P, .14, 1.0, ribbonStand, { pos: [1.1, .5, -1.9], px: 400, order: 14 });
  S.ribL = card(P, 1.1, .4, (g, w, h) => ribbonHalf(g, w, h, -1), { pos: [-.55, .9, -1.88], px: 500, order: 15 });
  S.ribR = card(P, 1.1, .4, (g, w, h) => ribbonHalf(g, w, h, 1), { pos: [.55, .9, -1.88], px: 500, order: 15 });
  S.conf = [0, 1].map(i => card(P, 5, 3, (g, w, h) => confetti(g, w, h, i + 5), { pos: [0, 2, -1.2 - i * .6], px: 200, order: 30 + i }));

  // ---- outside: the viaduct at dusk
  const O = new THREE.Group(); G.add(O); S.out = O;
  card(O, 120, 40, duskSky, { pos: [0, 14, -60], px: 14, order: 0 });
  card(O, 90, 8, (g, w, h) => townPaint(g, w, h, 3, '#3a3a58', .35), { pos: [0, 4, -40], px: 24, order: 1 });
  card(O, 60, 5, (g, w, h) => townPaint(g, w, h, 8, '#2a2a40', .45), { pos: [0, 2.5, -22], px: 30, order: 2 });
  card(O, 80, 30, (g, w, h) => { g.fillStyle = lg(g, 0, 0, 0, h, [[0, '#1a1e2a'], [1, '#2a2e3a']]); g.fillRect(0, 0, w, h); }, { pos: [0, 0, -10], rot: [-Math.PI / 2, 0, 0], px: 10, order: 1 });
  S.via = card(O, 44, 4.2, viaductPaint, { pos: [0, 2.1, -6], px: 50, order: 4 });
  S.trainO = card(O, 12, 1.5, (g, w, h) => trainSide(g, w, h, { open: 5 }), { pos: [1, 4.95, -6.05], px: 120, order: 5 });
  S.trainHalo = card(O, 14, 3, (g, w, h) => glowTex(g, w, h, WARM, .08), { pos: [1, 4.9, -5.9], add: true, order: 6 });
  card(O, 30, 4, (g, w, h) => townPaint(g, w, h, 12, '#161624', .25), { pos: [0, 1.4, -3], px: 40, order: 7 });
}

// ---------------------------------------------------------------- per frame
const glide = x => .25 * x + .75 * smoother(x);
const keyOf = o => JSON.stringify(o, (k, v) => typeof v === 'number' ? Math.round(v * 100) / 100 : v);
const paintOnce = (m, o) => { const k = keyOf(o); if (m.userData.k !== k) { m.userData.k = k; m.userData.paint.redraw(o); } };
const place = (m, x, z) => { m.position.x = x; m.position.z = z; };
// the door bump: closing from open 1, stopping on the gum at .06, springing back; returns open (0..1)
function bump(tl, t0) { const c = smoother(ramp(tl, t0, t0 + .5)), b = smoother(ramp(tl, t0 + .58, t0 + 1.05)); return lerp(1, .06, c) + (1 - .06) * b * (c >= 1 ? 1 : 0); }
// the arm: hand at the door edge (open door) at k = 1, off the bottom right at k = 0
const HAND = [.76, 1.12, -1.5];
function armAt(k) { const off = 1 - smoother(k); S.arm.position.set(HAND[0] + .38 * 1.4 + off * 1.1, HAND[1] - .32 * 1.0 - off * .9, HAND[2]); }

function carFrame(tl, ctx, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur)), day = v === 'sensor';
  S.wallN.visible = S.stN.visible = !day; S.wallD.visible = S.stD.visible = day;
  paintOnce(S.leafL, day ? 1 : 0); paintOnce(S.leafR, day ? 1 : 0);
  let open = 1, nGum = 0, arm = -1, armGum = 1, red = false, fade = 0;
  S.riders.forEach((r, i) => { r.visible = true; r.setPose({ sit: true, blink: blink(t, 3 + i), look: [i < 2 ? .4 : -.4, .1], light: { side: 0, col: COOL, k: .5, wash: .15 }, bob: .01 * Math.sin(t * 1.5 + i) }); });
  let cam = null, look = { bg: '#0a0c12', coc: 6, range: 1.2, nearK: 1.3, bloom: .55, bloomAt: 1.0, vignette: .55, grain: .02, sat: 1.0, contrast: 1.04 };
  if (v === 'vagon') {
    const into = ramp(tl, .15, 1.15), out = ramp(tl, 1.5, 2.4);
    arm = into * (1 - out); armGum = tl < 1.15 ? 1 : 0; nGum = tl >= 1.15 ? 1 : 0;
    cam = { pos: [lerp(.55, .5, k), lerp(1.22, 1.16, k), lerp(2.5, 2.0, k)], look: [lerp(.2, .35, k), 1.05, -1.6], fov: 34 };
    look.focus = 3.7;
  } else if (v === 'kapi' || v === 'sensor') {
    nGum = v === 'kapi' ? 1 : 3;
    open = tl < 1.6 ? bump(tl, .25) : bump(tl, 1.65);
    open = lerp(.06, v === 'sensor' ? .32 : .42, (open - .06) / .94);   // the edge stays in the close-up: it only twitches open
    red = tl > .8 && Math.floor((tl - .8) * 4) % 2 === 0;
    cam = v === 'kapi' ? { pos: [lerp(.18, .12, k), lerp(1.16, 1.12, k), lerp(-.12, -.3, k)], look: [.1, 1.08, -1.62], fov: 34, roll: -.02 }
      : { pos: [lerp(.62, .56, k), lerp(1.22, 1.18, k), lerp(-.3, -.45, k)], look: [.5, 1.12, -1.62], fov: 34, roll: .02 };
    look.focusLeaf = true; look.coc = 6; look.range = .5;
    if (day) Object.assign(look, { bg: '#d8dcdc', bloom: .45, bloomAt: 1.1, vignette: .35 });
  } else if (v === 'son') {
    // the loop: wide, a rider looks up; the hand with the gum reaches in at 2.0-4.2 s; dark at the end
    nGum = 0; arm = smoother(ramp(tl, 2.0, 4.2)) * .92; armGum = 1;
    const p = smoother(ramp(tl, 0, info.dur));
    cam = { pos: [lerp(-.2, .55, p), lerp(1.3, 1.18, p), lerp(3.0, 1.35, p)], look: [lerp(0, .35, p), lerp(1.15, 1.06, p), -1.6], fov: lerp(36, 34, p) };
    look.focus = lerp(4.4, 2.8, p); fade = smoother(ramp(tl, info.dur - .8, info.dur - .05));
  }
  // doors, gum, lamp, arm
  S.leafL.position.x = -.39 - open * .75; S.leafR.position.x = .39 + open * .75;
  const squash = 1 + (1 - open) * .6;
  S.gums.forEach((g, i) => { g.visible = i < nGum; g.scale.set(1 / squash, squash, 1); paintOnce(g, { glow: .55 + .1 * Math.sin(t * 4 + i) }); });
  paintOnce(S.redLamp, red); S.redHalo.visible = red;
  S.arm.visible = arm > 0; if (arm > 0) { armAt(arm); paintOnce(S.arm, armGum); }
  const gx = arm > 0 && armGum ? S.arm.position.x - .38 * 1.4 - .02 : S.leafR.position.x - DOOR.leaf / 2 + .03, gy = arm > 0 && armGum ? S.arm.position.y + .32 + .02 : 1.11;
  S.gumHalo.visible = (arm > 0 && armGum) || nGum > 0; S.gumHalo.position.set(gx, gy, -1.52); S.gumHalo.material.opacity = .7 + .15 * Math.sin(t * 4);
  setCam(ctx.cam, cam);
  const cp = ctx.cam.position;
  if (look.focusLeaf) { look.focus = Math.hypot(cp.x - .02, cp.y - 1.1, cp.z + 1.6); delete look.focusLeaf; }
  if (look.focus == null) look.focus = 2.6;
  return { ...look, fade };
}

function platFrame(tl, ctx, info) {
  const v = info.v, t = info.t, k = glide(clamp01(tl / info.dur)), day = v === 'acilis';
  S.pwN.visible = S.trainN.visible = S.pfN.visible = !day; S.pwD.visible = S.trainD.visible = S.pfD.visible = day;
  S.board.visible = S.boardHalo.visible = S.clock.visible = !day;
  S.standL.visible = S.standR.visible = S.ribL.visible = S.ribR.visible = day; S.conf.forEach(c => c.visible = day);
  const light = day ? { side: -1, col: '255,250,235', k: .4, wash: .15 } : { side: 0, col: '255,246,224', k: .5, wash: .12 };
  if (!day) {
    paintOnce(S.board, Math.floor(t * 2) % 2 ? 'GECİKME' : 'KAPI ARIZASI'); S.boardHalo.material.opacity = .8;
    paintOnce(S.clock, Math.round(tl * 3 * 4) / 4);
    S.crowd.forEach((c, i) => { place(c, -2.3 + i * .85, -1.45 + (i % 2) * .4); c.setPose({ blink: blink(t, 4 + i), look: i % 3 === 0 ? [.3, -.6] : i % 3 === 1 ? [.5, .1] : [-.2, .2], light, brow: i % 2 ? .4 : 0, smile: -.1,
      handR: i === 2 ? [.2, -3.0] : undefined, frontR: i === 2, bob: .012 * Math.sin(t * 1.6 + i), tilt: i === 4 ? .05 * Math.sin(t * 2) : 0 }); });
    setCam(ctx.cam, { pos: [lerp(-.6, -.2, k), lerp(1.45, 1.4, k), lerp(3.6, 3.2, k)], look: [lerp(-.3, 0, k), 1.3, -2.5], fov: 36 });
    return { bg: '#0a0c12', focus: 4.6, coc: 6, range: 2.5, nearK: 1.3, bloom: .6, bloomAt: 1.0, vignette: .5, grain: .02, sat: 1.0, contrast: 1.04 };
  }
  // 1987 opening: the ribbon is cut at .7 s, the halves drop, confetti falls, the train rolls out to the right
  const cut = smoother(ramp(tl, .7, 1.4));
  S.ribL.rotation.z = cut * 1.2; S.ribL.position.set(-.55 - cut * .25, .9 - cut * .35, -1.88);
  S.ribR.rotation.z = -cut * 1.2; S.ribR.position.set(.55 + cut * .25, .9 - cut * .35, -1.88);
  S.conf.forEach((c, i) => { c.position.y = 3.2 - ramp(tl, .7, info.dur) * (2.0 + i * .6); c.material.opacity = ramp(tl, .7, .9); });
  S.trainD.position.x = smoother(ramp(tl, 1.1, info.dur)) * 3.5;
  S.crowd.forEach((c, i) => { place(c, -2.6 + i * 1.05, -1.2 + (i % 2) * .3); const clap = tl > .75 && (i % 2 === 0); c.setPose({ blink: blink(t, 4 + i), look: [i < 3 ? .4 : -.4, .05], light, smile: .7, eyes: tl > .8 ? 'happy' : undefined,
    handR: clap ? [.25, -2.4 - .15 * Math.abs(Math.sin(t * 12 + i))] : undefined, handL: clap ? [-.25, -2.4 - .15 * Math.abs(Math.sin(t * 12 + i))] : undefined, frontR: clap, frontL: clap, bob: .015 * Math.sin(t * 3 + i) }); });
  setCam(ctx.cam, { pos: [lerp(-.3, .3, k), lerp(1.35, 1.3, k), lerp(3.4, 3.0, k)], look: [lerp(-.2, .2, k), 1.2, -2.5], fov: 36 });
  return { bg: '#e4e8e8', focus: 4.4, coc: 5, range: 2.6, nearK: 1.2, bloom: .45, bloomAt: 1.1, vignette: .3, grain: .02, sat: 1.05, contrast: 1.03 };
}

function outFrame(tl, ctx, info) {
  const t = info.t, k = glide(clamp01(tl / info.dur));
  S.trainHalo.material.opacity = .8 + .05 * Math.sin(t * 3);
  setCam(ctx.cam, { pos: [lerp(2.2, .5, k), lerp(4.2, 3.2, k), lerp(4.5, 11, k)], look: [lerp(1.6, .8, k), lerp(4.6, 4.2, k), -6], fov: 34 });
  return { bg: '#1a2244', focus: ctx.cam.position.distanceTo(S.trainO.position), coc: 7, range: 6, nearK: 1.1, bloom: .75, bloomAt: .95, vignette: .5, grain: .02, sat: 1.02, contrast: 1.05 };
}

export function frame(tl, ctx, G, info) {
  const v = info.v, inCar = ['vagon', 'kapi', 'sensor', 'son'].includes(v), onPlat = v === 'peron' || v === 'acilis';
  S.car.visible = inCar; S.plat.visible = onPlat; S.out.visible = v === 'dis';
  if (inCar) return carFrame(tl, ctx, info);
  if (onPlat) return platFrame(tl, ctx, info);
  return outFrame(tl, ctx, info);
}

export function overlay(g, tl, ctx, info) {
  const v = info.v;
  if (v === 'vagon' && tl > .3) hangTag(g, 'SİNGAPUR · 1991', 1540, 180, { w: 470, h: 120, ax: 1570, ay: -10, rot: .04 });
  if (v === 'dis' && tl > .6) hangTag(g, 'S$5 MİLYAR', 1520, 200, { w: 420, h: 130, ax: 1550, ay: -10, rot: .05, sub: 'İLK METRO AĞI' });
  if (v === 'acilis' && tl > .3) hangTag(g, '7 KASIM 1987', 1540, 190, { w: 440, h: 124, ax: 1570, ay: -10, rot: .04, sub: 'METRO AÇILIYOR' });
  if (v === 'sensor' && tl > .3) hangTag(g, 'TEMMUZ 1991', 380, 190, { w: 400, h: 120, ax: 360, ay: -10, rot: -.04 });
}

export const CUES = info => {
  const v = info.v;
  if (v === 'vagon') return [{ t: .1, k: 'kalabalik', dur: 2.4, g: .3 }, { t: 1.15, k: 'el' }, { t: 1.2, k: 'parilti' }];
  if (v === 'kapi' || v === 'sensor') return [{ t: .25, k: 'tik' }, { t: .78, k: 'muhur' }, { t: 1.65, k: 'tik' }, { t: 2.18, k: 'muhur' }];
  if (v === 'peron') return [{ t: .1, k: 'kalabalik', dur: 2.5, g: .5 }, { t: .3, k: 'saat' }, { t: 1.3, k: 'saat' }, { t: 2.3, k: 'saat' }];
  if (v === 'dis') return [{ t: 0, k: 'ruzgar', dur: 2.6 }];
  if (v === 'acilis') return [{ t: .7, k: 'kalem', dur: .2 }, { t: .8, k: 'el' }, { t: .95, k: 'el' }, { t: 1.1, k: 'el' }, { t: 1.25, k: 'el' }, { t: .85, k: 'kalabalik', dur: 1.7, g: .7 }];
  if (v === 'son') return [{ t: .1, k: 'kalabalik', dur: 3.5, g: .3 }, { t: 3.9, k: 'parilti' }];
  return [];
};
