// profil.js : channel profile pictures, painted flat in 2D (no 3D scene, no glow) so they read at 100 px in a circle.
// One character, head large and centred in the 1080 x 1080 square at the middle of the frame (x 420..1500), on a plain
// paper-textured colour that contrasts with the character, with low-contrast themed doodles around it (a bare colour
// was judged too plain). Lessons from the first try (a cropped 3D still): no second
// character at the edge, no bloom washing out the top, face not low, no busy background.
//   'safak'  Kıdemli Er Murat: olive cap and uniform on warm amber paper
//   'evren'  Atakan: red cap, blue jacket on teal paper
import { PAL, FONTS, paperTex, setCam, rng } from '/engine/src/kit.js';
import { drawKukla } from '/engine/src/kukla.js';

const MURAT = { skin: '#f6e6d6', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'kep', col: '#556b2f' }, collar: 'shirt', shirt: '#6a7a48',
  coat: '#5a6b38', pants: '#48482e', shoes: '#141210', brows: 'flat' };
const ATAKAN = { skin: '#f6e4d0', hair: { style: 'short', col: '#2a1c14' }, hat: { style: 'kep', col: '#d0392b' }, collar: 'shirt', shirt: '#f0e8d8',
  coat: '#2f5f9a', pants: '#2e3644', shoes: '#18140f', brows: 'flat' };

const LOOK = {
  safak: { spec: MURAT, bg: '#e9a23b', ring: '#7a4a12', pose: { mouth: .35, smile: .9, brow: .25, look: [0, 0], blink: 0, handL: [-.95, -1.25], handR: [.95, -1.25], light: { side: -1, col: '255,214,160', k: .45 } } },
  evren: { spec: ATAKAN, bg: '#3a9aa8', ring: '#174a52', pose: { mouth: .1, smile: .7, brow: -.05, look: [0, 0], blink: 0, handL: [-.95, -1.25], handR: [.95, -1.25], light: { side: -1, col: '255,214,160', k: .45 } } },
};


// ---------------------------------------------------------------- background doodles (low contrast, away from the face)
// spots around the head inside the 1080 square (x 420..1500); the face (960, 590) keeps a clear zone
const SPOTS = [[520, 150, -.2], [760, 110, .15], [1180, 120, -.1], [1410, 170, .2], [480, 400, .1], [1450, 420, -.15],
  [500, 680, -.1], [1440, 690, .12], [560, 930, .2], [1370, 940, -.2], [640, 300, .05], [1290, 300, -.08]];
const stroke = (g, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(); };
const D = {
  cross(g, c) { g.beginPath(); g.rect(-34, -34, 68, 68); stroke(g, c, 6); g.beginPath(); g.moveTo(-22, -22); g.lineTo(22, 22); g.moveTo(22, -22); g.lineTo(-22, 22); stroke(g, c, 7); },
  tally(g, c) { g.beginPath(); for (let i = 0; i < 4; i++) { g.moveTo(-30 + i * 18, -32); g.lineTo(-30 + i * 18, 32); } g.moveTo(-42, 24); g.lineTo(42, -24); stroke(g, c, 7); },
  star(g, c) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 16 : 40; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); stroke(g, c, 6); },
  tea(g, c) { g.beginPath(); g.moveTo(-24, -40); g.quadraticCurveTo(-10, 0, -20, 36); g.lineTo(20, 36); g.quadraticCurveTo(10, 0, 24, -40); g.closePath(); stroke(g, c, 6);
    g.beginPath(); g.ellipse(0, 44, 40, 9, 0, 0, 7); stroke(g, c, 6); },
  boot(g, c) { g.beginPath(); g.moveTo(-20, -44); g.lineTo(14, -44); g.lineTo(14, 14); g.lineTo(44, 24); g.lineTo(44, 40); g.lineTo(-20, 40); g.closePath(); stroke(g, c, 6); },
  bulb(g, c) { g.beginPath(); g.arc(0, -12, 30, Math.PI * .8, Math.PI * 2.2); g.lineTo(12, 26); g.lineTo(-12, 26); g.closePath(); stroke(g, c, 6);
    g.beginPath(); g.moveTo(-12, 36); g.lineTo(12, 36); g.moveTo(-8, 45); g.lineTo(8, 45); stroke(g, c, 6);
    g.beginPath(); for (const a of [-2.4, -1.57, -.75]) { g.moveTo(Math.cos(a) * 44, -12 + Math.sin(a) * 44); g.lineTo(Math.cos(a) * 58, -12 + Math.sin(a) * 58); } stroke(g, c, 5); },
  clock(g, c) { g.beginPath(); g.arc(0, 0, 38, 0, 7); stroke(g, c, 6); g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -24); g.moveTo(0, 0); g.lineTo(18, 6); stroke(g, c, 6); },
  pencil(g, c) { g.beginPath(); g.rect(-46, -10, 76, 20); stroke(g, c, 6); g.beginPath(); g.moveTo(30, -10); g.lineTo(50, 0); g.lineTo(30, 10); stroke(g, c, 6); g.beginPath(); g.moveTo(-32, -10); g.lineTo(-32, 10); stroke(g, c, 5); },
  case(g, c) { g.beginPath(); g.rect(-42, -22, 84, 56); stroke(g, c, 6); g.beginPath(); g.rect(-14, -36, 28, 14); stroke(g, c, 5); g.beginPath(); g.moveTo(-42, 2); g.lineTo(42, 2); stroke(g, c, 5); },
  spark(g, c) { g.beginPath(); g.moveTo(0, -38); g.lineTo(0, 38); g.moveTo(-38, 0); g.lineTo(38, 0); g.moveTo(-20, -20); g.lineTo(20, 20); g.moveTo(20, -20); g.lineTo(-20, 20); stroke(g, c, 5); },
  quest(g, c) { g.font = `700 92px ${FONTS.card}`; g.fillStyle = c; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', 0, 0); },
};
const SET = { safak: ['cross', 'tea', 'star', 'tally', 'boot', 'cross', 'star', 'tea', 'tally', 'cross', 'star', 'boot'],
  evren: ['bulb', 'clock', 'pencil', 'case', 'spark', 'quest', 'case', 'bulb', 'spark', 'pencil', 'clock', 'quest'] };
function doodles(g, v) {
  const col = v === 'safak' ? 'rgba(110,60,10,.38)' : 'rgba(235,255,250,.36)', R = rng(v === 'safak' ? 3 : 4);
  // a few big soft dots behind the doodle wall (none for the soldier: the blobs read as stains)
  for (let i = 0; i < (v === 'safak' ? 0 : 9); i++) {
    const x = 420 + R() * 1080, y = R() * 1080, r = 90 + R() * 120;
    g.beginPath(); g.ellipse(x, y, r, r * (.5 + R() * .3), R() * 3, 0, 7);
    g.fillStyle = v === 'safak' ? `rgba(${R() > .5 ? '120,90,30' : '150,110,40'},.12)` : 'rgba(255,255,255,.06)'; g.fill();
  }
  SPOTS.forEach(([x, y, rot], i) => { g.save(); g.translate(x, y); g.rotate(rot); g.scale(1.25, 1.25); D[SET[v][i]](g, col); g.restore(); });
}

export async function setup() {}
export function frame(tl, ctx) { setCam(ctx.cam, { pos: [0, 50, 0], look: [0, 60, 0], fov: 30 }); return { bg: '#000000', vignette: 0, grain: 0, bloom: 0, coc: 0 }; }

export function overlay(g, tl, ctx, info) {
  const L = LOOK[info.v];
  g.save();
  // plain paper colour over the whole frame
  g.save(); paperTex(g, 1920, 1080, { seed: info.v === 'safak' ? 7 : 8, base: L.bg, edge: .18, stains: 4 }); g.restore();
  doodles(g, info.v);
  // a soft lighter disc behind the head: separates the head from the colour without any glow
  const gr = g.createRadialGradient(960, 470, 0, 960, 470, 470); gr.addColorStop(0, 'rgba(255,248,230,.35)'); gr.addColorStop(1, 'rgba(255,248,230,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 1920, 1080);
  // the figure: head radius 255 px, head centre at y 590 (feet far below the frame)
  const R = 255, hy = 590;
  drawKukla(g, L.spec, L.pose, 960, hy + 4.05 * R, R);
  g.restore();
}
