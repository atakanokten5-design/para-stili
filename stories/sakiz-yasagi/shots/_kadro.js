// _kadro.js : the cast of "Sakız yasağı" (Singapore 1983-2004) and the props every set shares.
// People are specs for kukla.js. The two leaders are generic puppets with name labels, not portraits.
// Props are painters in a free unit (one painter serves a world card in px and a hand prop in head-radius units).
import { OUT, fingers, LW } from '/engine/src/kukla.js';
import { rng, mix } from '/engine/src/layer.js';
import { FONTS } from '/engine/src/kit.js';

export const KADRO = {
  // the customs officer: navy cap with a badge, light-blue uniform shirt, dark trousers, a thin moustache
  memur: { skin: '#f3dcc6', hair: { style: 'short', col: '#1e1612' }, hat: { style: 'kep', col: '#1e2a44', band: '#121a2e', badge: '#e0b85a' },
    collar: 'shirt', shirt: '#dfe8f0', coat: '#7f9ab8', pants: '#24304a', moustache: '#1e1612', brows: 'flat' },
  // the traveller, 1992: holiday shirt, side-parted hair, round glasses
  yolcu: { skin: '#f6e4d2', hair: { style: 'side', col: '#5a3a22' }, hat: null, collar: 'shirt', shirt: '#f0e6d0', coat: '#2f8a86', pants: '#d8c8a4',
    glasses: true, cheeks: .14, brows: 'up' },
  // the minister, 1983: white short-sleeved shirt, dark hair
  bakan: { skin: '#f1dcc4', hair: { style: 'side', col: '#1e1612' }, hat: null, collar: 'shirt', shirt: '#f4f2ea', coat: '#eceae0', pants: '#3a3a40', glasses: true, brows: 'flat' },
  // the prime minister, 1983: white shirt, combed dark hair, stern brows
  basbakan: { skin: '#f3dfca', hair: { style: 'short', col: '#2a2420' }, hat: null, collar: 'shirt', shirt: '#f6f4ee', coat: '#f0eee6', pants: '#2e2e34', brows: 'flat' },
  // the same man around 2000: grey hair
  basbakan2: { skin: '#f3dfca', hair: { style: 'short', col: '#b8b2aa' }, hat: null, collar: 'shirt', shirt: '#f6f4ee', coat: '#3a4254', pants: '#2a2e3a', brows: 'flat' },
  // the reporter (a foreign TV crew): tan jacket
  muhabir: { skin: '#f8ebdf', hair: { style: 'fringe', col: '#8a5a32' }, hat: null, collar: 'shirt', shirt: '#e8e4da', coat: '#a8865a', pants: '#3a3428', cheeks: .12, brows: 'up' },
  // the lobbyist in Washington: dark suit, red tie colour in the shirt
  lobici: { skin: '#f6e6d6', hair: { style: 'side', col: '#6a5040' }, hat: null, collar: 'shirt', shirt: '#e8eef4', coat: '#262c3c', pants: '#1e2230', brows: 'flat' },
  // a teenager at night: red T-shirt, fringe
  genc: { skin: '#f2dcc4', hair: { style: 'fringe', col: '#1a1410' }, hat: null, collar: 'flat', coat: '#c0392f', trim: '#e8d8c0', pants: '#2a3a5a', cheeks: .1, brows: 'flat', bodyW: .95 },
  // a police officer on the beat: dark-blue cap and uniform
  polis: { skin: '#eed6bc', hair: { style: 'short', col: '#1a1410' }, hat: { style: 'kep', col: '#1a2238', band: '#0e1426', badge: '#d8d8d8' }, collar: 'shirt', shirt: '#cfd8e6', coat: '#2c3a5a', pants: '#1a2238', brows: 'flat' },
  // the pharmacist: white coat, glasses, hair in a bun
  eczaci: { skin: '#f6e6d6', hair: { style: 'topuz', col: '#2a2018' }, hat: null, collar: 'flat', coat: '#f2f2ee', trim: '#c8d4dc', pants: '#5a6a7a', glasses: true, cheeks: .12, brows: 'up' },
  // the shopkeeper: apron over a striped shirt
  bakkal: { skin: '#ecd2b6', hair: { style: 'short', col: '#3a2a1e' }, hat: null, collar: 'shirt', shirt: '#e6e0d2', coat: '#6a7a5a', apron: '#d8ccb0', pants: '#3a3a3a', moustache: '#3a2a1e', brows: 'flat' },
};
// commuters, 1987-1991: office shirts, school uniforms, blouses
export function kalabalik(seed) {
  const R = rng(seed * 31 + 7), pick = a => a[Math.floor(R() * a.length)];
  const man = R() < .55;
  return { skin: pick(['#f7efe6', '#f3dcc6', '#ead0b4', '#e8caa8', '#d4a984', '#a9785a']), hair: { style: man ? pick(['short', 'side', 'fringe']) : pick(['long', 'topuz', 'fringe']), col: pick(['#1a1410', '#2a2018', '#3a2618', '#9a948c']) },
    hat: null, collar: man ? 'shirt' : 'flat', shirt: '#eef0ec', coat: pick(['#e8e6de', '#8aa4c0', '#c8a878', '#5a7a6a', '#b85a4a', '#6a6a8a', '#d8c8a0']), trim: '#e8e0d0',
    pants: pick(['#2a2e3a', '#3a3a3a', '#5a4a3a', '#2a3a5a']), glasses: R() < .25, cheeks: R() * .12, brows: 'flat' };
}

const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
export function ink(g, w, col = OUT) { g.lineWidth = w; g.strokeStyle = col; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }
export const GUM = '#f08aa8';                // the film's sign: a pink wad of gum that glows a little

// a wad of chewed gum, centre x,y, radius r; glow 0..1 adds the pink halo
export function gumBlob(g, x, y, r, { glow = 0, seed = 1, col = GUM } = {}) {
  if (glow > 0) { const gr = g.createRadialGradient(x, y, 0, x, y, r * 3.2); gr.addColorStop(0, `rgba(255,140,180,${.55 * glow})`); gr.addColorStop(1, 'rgba(255,140,180,0)'); g.fillStyle = gr; g.fillRect(x - r * 4, y - r * 4, r * 8, r * 8); }
  const R = rng(seed); g.beginPath();
  for (let i = 0; i <= 14; i++) { const a = i / 14 * Math.PI * 2, rr = r * (.82 + R() * .3); i ? g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr * .85) : g.moveTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr * .85); }
  g.closePath();
  const sg = g.createRadialGradient(x - r * .3, y - r * .35, r * .1, x, y, r * 1.1); sg.addColorStop(0, mix(col, '#ffffff', .45)); sg.addColorStop(1, mix(col, '#7a2a40', .3));
  g.fillStyle = sg; g.fill(); ink(g, r * .14);
  g.strokeStyle = 'rgba(120,30,60,.35)'; g.lineWidth = r * .08; g.beginPath(); g.arc(x + r * .1, y + r * .1, r * .45, .5, 2.4); g.stroke();
  g.fillStyle = 'rgba(255,255,255,.7)'; g.beginPath(); g.ellipse(x - r * .35, y - r * .35, r * .18, r * .1, -.6, 0, 7); g.fill();
}
// a pack of stick gum (generic, no brand): w x h, origin centre. label: the word on it
export function gumPack(g, x, y, w, h, { col = '#3aa37a', label = 'NANE', rot = 0, glow = 0, seed = 1 } = {}) {
  g.save(); g.translate(x, y); g.rotate(rot);
  if (glow > 0) { const gr = g.createRadialGradient(0, 0, 0, 0, 0, w * 1.2); gr.addColorStop(0, `rgba(255,236,190,${.5 * glow})`); gr.addColorStop(1, 'rgba(255,236,190,0)'); g.fillStyle = gr; g.fillRect(-w * 1.4, -w * 1.4, w * 2.8, w * 2.8); }
  g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h * .12);
  g.fillStyle = lg(g, 0, -h / 2, 0, h / 2, [[0, mix(col, '#ffffff', .25)], [1, mix(col, '#000000', .2)]]); g.fill(); ink(g, Math.max(1, h * .07));
  g.fillStyle = '#f4f0e4'; g.fillRect(-w / 2, -h * .14, w, h * .28);
  g.fillStyle = mix(col, '#000000', .35); g.font = `700 ${h * .26}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(label, 0, h * .01);
  g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(-w * .45, -h * .42, w * .9, h * .08);
  g.restore();
}
// several packs scattered (for a shelf, a spill, a box): fills w x h from the bottom
export function packPile(g, w, h, { n = 14, seed = 3, spread = 1 } = {}) {
  const R = rng(seed), cols = ['#3aa37a', '#e05a4a', '#4a7ad0', '#e8b84a', '#9a5ad0', GUM];
  for (let i = 0; i < n; i++) gumPack(g, w * (.1 + R() * .8), h * (1 - .12 - R() * .5 * spread), w * .16, w * .06, { col: cols[i % cols.length], rot: (R() - .5) * 1.2 * spread, label: ['NANE', 'MEYVE', 'NANE', 'TARÇIN'][i % 4] });
}
// a close-up arm in the puppet language: one thick black line from off-frame, three stick fingers, optional gum in the fingers.
//   (sx,sy) shoulder side point off-frame, (hx,hy) the hand; r = scale (px per unit). Returns nothing.
export function armHand(g, sx, sy, hx, hy, r, { gum = 0, glow = 0, cuff = '#e8e6de' } = {}) {
  g.lineCap = 'round'; g.strokeStyle = OUT; g.lineWidth = LW * r * 1.4;
  const mx = (sx + hx) / 2 + (hy - sy) * .12, my = (sy + hy) / 2 - (hx - sx) * .12;
  g.beginPath(); g.moveTo(sx, sy); g.quadraticCurveTo(mx, my, hx, hy); g.stroke();
  // the cuff of the sleeve, a short coloured band where the arm enters the frame
  const ang = Math.atan2(hy - my, hx - mx);
  g.save(); g.translate(sx + (hx - sx) * .08, sy + (hy - sy) * .08); g.rotate(ang); g.beginPath(); g.roundRect(-r * .25, -r * .16, r * .5, r * .32, r * .06); g.fillStyle = cuff; g.fill(); ink(g, r * .05); g.restore();
  g.save(); g.scale(r, r); fingers(g, [hx / r, hy / r], ang, 1, { n: 3, len: .26, spread: .55, w: LW * 1.1 }); g.restore();
  if (gum > 0) gumBlob(g, hx + Math.cos(ang) * r * .34, hy + Math.sin(ang) * r * .34, r * .16 * gum, { glow, seed: 4 });
}
// hand-held props for kuklaCard poses (units = head radius). Each gets a key so setPose can cache.
export function holdPack(o = {}) { const f = (g, x, y) => gumPack(g, x + (o.dx ?? .15), y + (o.dy ?? 0), o.w ?? .7, o.h ?? .28, o); f.key = 'pck' + JSON.stringify(o); return f; }
export function holdFolder(o = {}) {
  const f = (g, x, y) => { g.save(); g.translate(x + (o.dx ?? .4), y + (o.dy ?? 0)); g.rotate(o.rot ?? -.1); g.beginPath(); g.rect(-.55, -.4, 1.1, .8); g.fillStyle = o.col ?? '#d8b878'; g.fill(); ink(g, .05);
    g.fillStyle = '#f2ead6'; g.fillRect(-.45, -.3, .9, .12); g.fillStyle = '#3a2a1a'; g.font = `700 .16px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.text ?? 'DOSYA', 0, -.24); g.restore(); };
  f.key = 'fld' + JSON.stringify(o); return f;
}
export function holdMic(o = {}) {
  const f = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(o.rot ?? -.3); g.beginPath(); g.rect(-.07, -.05, .14, .75); g.fillStyle = '#2a2a30'; g.fill(); ink(g, .04);
    g.beginPath(); g.ellipse(0, -.16, .17, .2, 0, 0, 7); g.fillStyle = '#5a5a64'; g.fill(); ink(g, .04); g.beginPath(); g.rect(-.13, .1, .26, .18); g.fillStyle = '#c0392f'; g.fill(); ink(g, .03); g.restore(); };
  f.key = 'mic' + (o.rot ?? -.3); return f;
}
export function holdCase(o = {}) {
  const f = (g, x, y) => { g.save(); g.translate(x, y + .45); g.beginPath(); g.roundRect(-.5, -.05, 1.0, .7, .06); g.fillStyle = o.col ?? '#4a3020'; g.fill(); ink(g, .05);
    g.beginPath(); g.moveTo(-.18, -.05); g.quadraticCurveTo(0, -.3, .18, -.05); ink(g, .06); g.fillStyle = '#c8a050'; g.fillRect(-.06, .05, .12, .08); g.restore(); };
  f.key = 'case' + (o.col ?? ''); return f;
}
