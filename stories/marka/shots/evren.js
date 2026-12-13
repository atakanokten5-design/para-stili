// evren.js : channel art for "Çizgi Evren", whose series is "İlk Gün": Atakan starts a new job every episode, Kıdemli
// Ferhat laughs at him and it backfires. A warm workplace corridor in the morning: cream wall, a door with an "İLK GÜN"
// tag, a staff board. Atakan (red cap, calm) with a glowing idea bulb over his head (the hero); Ferhat (thick moustache)
// laughing and pointing at him. Stills only.
//   'banner'  wide: the two left of centre, title on the right (inside YouTube's 1546 x 423 safe area of 2560 x 1440)
//   'avatar'  Atakan's face, cap and bulb, centred for a round crop
import { card, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, bulbPaint, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard } from '/engine/src/kukla.js';

const WARM = '255,196,120';
const ATAKAN = { skin: '#f6e4d0', hair: { style: 'short', col: '#2a1c14' }, hat: { style: 'kep', col: '#c0392b' }, collar: 'shirt', shirt: '#f0e8d8',
  coat: '#3a6a9a', pants: '#2e3644', shoes: '#18140f', brows: 'flat' };
const FERHAT = { skin: '#f0d6bc', hair: { style: 'side', col: '#3a281c' }, hat: null, collar: 'shirt', shirt: '#e8d8b8', coat: '#8a5a2a',
  pants: '#3a3028', shoes: '#1d1611', moustache: '#2a1c12', brows: 'sly', bodyW: 1.18, cheeks: .16 };
let atakan, ferhat;

const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

function wallPaint(g, w, h) {
  paperTex(g, w, h, { seed: 41, base: '#c9a878', edge: .6, stains: 10 });
  g.fillStyle = 'rgba(120,70,40,.55)'; g.fillRect(0, h * .7, w, h * .3);
  g.fillStyle = 'rgba(255,240,210,.35)'; g.fillRect(0, h * .69, w, h * .012);
  pool(g, w, h, w * .42, h * .35, w * .35, .45);
  const X = x => (x + 6) / 12 * w, Y = y => (1 - y / 4.6) * h, u = w / 12;
  // a door on the right with a frosted window
  g.beginPath(); g.rect(X(2.9), Y(2.25), u * 1.05, Y(0) - Y(2.25)); g.fillStyle = '#6a4428'; g.fill(); ink(g, u * .014);
  g.beginPath(); g.rect(X(3.05), Y(2.05), u * .75, u * .6); g.fillStyle = 'rgba(255,236,200,.75)'; g.fill(); ink(g, u * .01);
  g.beginPath(); g.arc(X(3.8), Y(1.05), u * .045, 0, 7); g.fillStyle = '#d8b060'; g.fill(); ink(g, u * .008);
  // staff board on the left: "PERSONEL" with little paper notes
  g.save(); g.translate(X(-2.3), Y(1.75));
  g.beginPath(); g.rect(-u * .7, -u * .45, u * 1.4, u * .9); g.fillStyle = '#b08850'; g.fill(); ink(g, u * .012);
  g.fillStyle = '#2a1a10'; g.font = `700 ${u * .11}px ${FONTS.ink}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('PERSONEL', 0, -u * .32);
  const R = rng(5), cols = ['#f3ead8', '#ffe08a', '#bfe0f0', '#f6c6b8'];
  for (let i = 0; i < 6; i++) {
    const cx = -u * .45 + (i % 3) * u * .45, cy = -u * .08 + Math.floor(i / 3) * u * .3;
    g.save(); g.translate(cx, cy); g.rotate((R() - .5) * .2);
    g.fillStyle = cols[i % 4]; g.fillRect(-u * .16, -u * .11, u * .32, u * .22);
    g.fillStyle = '#a8231d'; g.beginPath(); g.arc(0, -u * .09, u * .025, 0, 7); g.fill();
    g.strokeStyle = 'rgba(40,30,20,.5)'; g.lineWidth = u * .006; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(-u * .11, -u * .03 + k * u * .05); g.lineTo(u * .11, -u * .03 + k * u * .05); g.stroke(); }
    g.restore();
  }
  g.restore();
  // a wall clock showing 9:00
  g.save(); g.translate(X(-1.1), Y(2.4));
  g.beginPath(); g.arc(0, 0, u * .22, 0, 7); g.fillStyle = '#f3ead8'; g.fill(); ink(g, u * .02);
  g.strokeStyle = PAL.ink; g.lineWidth = u * .02; g.beginPath(); g.moveTo(0, 0); g.lineTo(-u * .12, 0); g.moveTo(0, 0); g.lineTo(0, -u * .16); g.stroke();
  g.restore();
}

// a name badge clipped on the chest (R units): "STAJYER"
const badge = (() => { const f = (g, x, y) => {
  g.save(); g.translate(x, y - .3);
  g.beginPath(); g.rect(-.3, -.2, .6, .4); g.fillStyle = '#f3ead8'; g.fill(); g.lineWidth = .05; g.strokeStyle = PAL.ink; g.stroke();
  g.fillStyle = '#c0392b'; g.fillRect(-.3, -.2, .6, .1); g.restore();
}; f.key = 'badge'; return f; })();

let idea, ideaHalo;
export async function setup(ctx, G) {
  card(G, 12, 4.6, wallPaint, { pos: [0, 2.3, -2.4], px: 260, order: 1 });
  card(G, 12, 6, (g, w, h) => {
    g.fillStyle = '#6a5038'; g.fillRect(0, 0, w, h);
    const n = 24; for (let i = 0; i < n; i++) for (let j = 0; j < 14; j++) if ((i + j) % 2) { g.fillStyle = 'rgba(150,120,90,.5)'; g.fillRect(i * w / n, j * h / 14, w / n, h / 14); }
    pool(g, w, h, w * .45, h * .35, w * .3, .3);
  }, { pos: [0, 0, .5], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  card(G, 2.4, 1.1, (g, w, h) => { woodTex(g, w, h, { seed: 9, base: '#5a3a22', planks: 2 }); }, { pos: [-3.0, .55, -2.1], px: 260, order: 3 });
  ferhat = kuklaCard(G, FERHAT, { h: 1.8, pos: [-.45, 0, -.8], order: 20, px: 900, wide: 1.15 });
  atakan = kuklaCard(G, ATAKAN, { h: 1.74, pos: [.25, 0, -.6], order: 21, px: 900 });
  idea = card(G, .2, .28, (g, w, h) => bulbPaint(g, w, h, { glow: 1 }), { pos: [.25, 1.47, -.55], px: 500, order: 25 });
  idea.material.color.setScalar(1.1);
  ideaHalo = card(G, 1.2, 1.2, (g, w, h) => glowTex(g, w, h, '255,200,90', .07), { pos: [.25, 1.47, -.52], add: true, order: 26 });
}

export function frame(tl, ctx, G, info) {
  atakan.setPose({ mouth: 0, look: [.05, -.05], blink: 0, smile: .35, brow: -.1, handL: [-.95, -1.25], handR: [.9, -1.3], holdR: undefined,
    lean: 0, light: { side: -1, col: WARM, k: .6 } });
  ferhat.setPose({ mouth: .8, look: [.6, -.05], blink: 0, smile: .9, eyes: 'happy', brow: .2, handR: [1.7, -2.7], handL: [-.95, -2.0],
    lean: -.06, tilt: -.06, light: { side: 1, col: WARM, k: .6 } });
  let cam, focus;
  if (info.v === 'banner') { cam = { pos: [.56, 1.25, 4.0], look: [.56, 1.12, -1], fov: 30 }; focus = 4.6; }
  else { cam = { pos: [.25, 1.1, 1.05], look: [.25, 1.06, -.6], fov: 30 }; focus = 1.55; }
  setCam(ctx.cam, cam);
  return { bg: '#120c08', focus, coc: 5, range: 2.0, nearK: 1.5, bloom: .65, bloomAt: .95, vignette: .45, vigSize: 1,
    sat: 1.12, contrast: 1.04, grain: .02, lift: [.012, .01, .008] };
}

export function overlay(g, tl, ctx, info) {
  if (info.v !== 'banner') return;
  hangTag(g, 'İLK GÜN', 1720, 330, { w: 260, h: 110, ax: 1730, ay: -10, rot: .06 });
  g.save(); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 24; g.shadowOffsetY = 6;
  g.font = `700 98px ${FONTS.card}`; g.fillStyle = PAL.cream; g.fillText('Çizgi Evren', 1205, 505);
  const w = g.measureText('Çizgi Evren').width; g.shadowColor = 'transparent';
  g.strokeStyle = PAL.amber; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(1205 - w * .42, 585); g.bezierCurveTo(1205 - w * .1, 577, 1205 + w * .15, 593, 1205 + w * .42, 581); g.stroke();
  g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 14;
  g.font = `700 25px ${FONTS.ui}`; g.letterSpacing = '5px'; g.fillStyle = PAL.amber; g.fillText('İLK GÜN · HER BÖLÜM YENİ MESLEK', 1205, 638);
  g.restore();
}
