// profil.js : channel profile pictures, painted flat in 2D (no 3D scene, no glow) so they read at 100 px in a circle.
// One character, head large and centred in the 1080 x 1080 square at the middle of the frame (x 420..1500), on a plain
// paper-textured colour that contrasts with the character. Lessons from the first try (a cropped 3D still): no second
// character at the edge, no bloom washing out the top, face not low, no busy background.
//   'safak'  Kıdemli Er Murat: olive cap and uniform on warm amber paper
//   'evren'  Atakan: red cap, blue jacket on teal paper
import { PAL, paperTex, setCam } from '/engine/src/kit.js';
import { drawKukla } from '/engine/src/kukla.js';

const MURAT = { skin: '#f6e6d6', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'kep', col: '#556b2f' }, collar: 'shirt', shirt: '#6a7a48',
  coat: '#5a6b38', pants: '#48482e', shoes: '#141210', brows: 'flat' };
const ATAKAN = { skin: '#f6e4d0', hair: { style: 'short', col: '#2a1c14' }, hat: { style: 'kep', col: '#d0392b' }, collar: 'shirt', shirt: '#f0e8d8',
  coat: '#2f5f9a', pants: '#2e3644', shoes: '#18140f', brows: 'flat' };

const LOOK = {
  safak: { spec: MURAT, bg: '#e9a23b', ring: '#7a4a12', pose: { mouth: .35, smile: .9, brow: .25, look: [0, 0], blink: 0, handL: [-.95, -1.25], handR: [.95, -1.25], light: { side: -1, col: '255,214,160', k: .45 } } },
  evren: { spec: ATAKAN, bg: '#3a9aa8', ring: '#174a52', pose: { mouth: .1, smile: .7, brow: -.05, look: [0, 0], blink: 0, handL: [-.95, -1.25], handR: [.95, -1.25], light: { side: -1, col: '255,214,160', k: .45 } } },
};

export async function setup() {}
export function frame(tl, ctx) { setCam(ctx.cam, { pos: [0, 50, 0], look: [0, 60, 0], fov: 30 }); return { bg: '#000000', vignette: 0, grain: 0, bloom: 0, coc: 0 }; }

export function overlay(g, tl, ctx, info) {
  const L = LOOK[info.v];
  g.save();
  // plain paper colour over the whole frame
  g.save(); paperTex(g, 1920, 1080, { seed: info.v === 'safak' ? 7 : 8, base: L.bg, edge: .18, stains: 4 }); g.restore();
  // a soft lighter disc behind the head: separates the head from the colour without any glow
  const gr = g.createRadialGradient(960, 470, 0, 960, 470, 470); gr.addColorStop(0, 'rgba(255,248,230,.35)'); gr.addColorStop(1, 'rgba(255,248,230,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 1920, 1080);
  // the figure: head radius 255 px, head centre at y 590 (feet far below the frame)
  const R = 255, hy = 590;
  drawKukla(g, L.spec, L.pose, 960, hy + 4.05 * R, R);
  g.restore();
}
