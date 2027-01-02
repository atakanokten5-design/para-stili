// _kadro.js : the cast of "Postayla bebek" (1913-1915, rural America) and the props every set shares.
// People are specs for kukla.js (new hats 'kep', 'melon', 'kadin' and hair 'topuz' were added there for 1910s dress).
// Props are painters in a free unit s (so one painter serves a world card in px AND a hand prop in head-radius units).
import { OUT } from '/engine/src/kukla.js';
import { rng, mix } from '/engine/src/layer.js';
import { FONTS } from '/engine/src/kit.js';

export const KADRO = {
  // the postal clerk: navy uniform cap with a brass badge, waistcoat over a white shirt, a thick moustache
  memur: { skin: '#f7e9dc', hair: { style: 'short', col: '#4a3222' }, hat: { style: 'kep', col: '#2e3a54', band: '#1e2638', badge: '#e0b85a' },
    collar: 'shirt', shirt: '#efe8da', coat: '#3a3f4c', pants: '#2a2e38', moustache: '#4a3222', brows: 'flat' },
  // the mother: wide 1910s hat with a ribbon and a flower, hair in a bun, a long plum dress
  anne: { skin: '#f9ebdf', hair: { style: 'topuz', col: '#6a4028' }, hat: { style: 'kadin', col: '#5e4a64', band: '#8e2420', flower: '#f0b0b8' },
    collar: 'flat', coat: '#7a3a44', trim: '#d9b98a', pants: '#5e2a32', cheeks: .16, brows: 'up' },
  // the father: bowler, brown suit
  baba: { skin: '#f4e2d0', hair: { style: 'short', col: '#3a2a1e' }, hat: { style: 'melon', col: '#2a2420' },
    collar: 'shirt', shirt: '#ece4d4', coat: '#5a4430', pants: '#3e3024', moustache: '#3a2a1e', brows: 'flat' },
  // the rural carrier: weathered cap, heavy winter coat
  tasiyici: { skin: '#f3dcc6', hair: { style: 'short', col: '#6a5040' }, hat: { style: 'kep', col: '#4a4a3c', band: '#34342a', badge: '#c8a050' },
    collar: 'shirt', shirt: '#d8d0c0', coat: '#5c5442', pants: '#3a3428', moustache: '#6a5040', brows: 'flat' },
  // the grandmother: grey bun, spectacles, dark dress with a white collar
  nine: { skin: '#f8eee4', hair: { style: 'topuz', col: '#c9c3bb' }, hat: null, collar: 'flat', coat: '#3e3446', trim: '#a89a8a', pants: '#2e2634',
    glasses: true, cheeks: .1, brows: 'flat' },
  // May (5, Idaho 1914): red coat, light hair, a little hat
  may: { skin: '#faeee4', hair: { style: 'long', col: '#c8964e' }, hat: { style: 'kadin', col: '#7a5a3a', band: '#3a5a6a' }, collar: 'flat',
    coat: '#9a2e28', trim: '#e8c890', pants: '#6a1e1a', cheeks: .22, brows: 'up', bodyW: 1.05 },
  // the cousin, a railway mail clerk: dark cap, sleeve garters, waistcoat
  kuzen: { skin: '#f5e4d4', hair: { style: 'side', col: '#2e2018' }, hat: { style: 'kep', col: '#26262c', band: '#141418', badge: '#c8a050' },
    collar: 'shirt', shirt: '#e6dfd0', coat: '#3a3a44', pants: '#26262e', brows: 'flat' },
  // the farmer: straw hat, blue work coat, beard
  ciftci: { skin: '#f0d8c0', hair: { style: 'short', col: '#7a5434' }, hat: { style: 'wide', col: '#cfa85a', plume: null }, collar: 'shirt', shirt: '#d8ccb4',
    coat: '#4a5e78', pants: '#34425a', beard: 'full', beardCol: '#8a6444', brows: 'flat' },
  // Edna (6, 1915): blue coat, dark bob
  edna: { skin: '#f9ece0', hair: { style: 'fringe', col: '#3a281c' }, hat: null, collar: 'flat', coat: '#3a5a8a', trim: '#e8dcc0', pants: '#26406a',
    cheeks: .2, brows: 'up', bodyW: 1.05 },
};
// crowd at the counter (1913): coats, hats and skins varied by a seed
export function kalabalik(seed) {
  const R = rng(seed * 31 + 7), pick = a => a[Math.floor(R() * a.length)];
  const man = R() < .6;
  const hats = man ? [{ style: 'melon', col: '#2a2420' }, { style: 'melon', col: '#4a3a2a' }, { style: 'wide', col: '#6a5a44', plume: null }, { style: 'kep', col: '#3a3a3a' }]
    : [{ style: 'kadin', col: '#4a4a5e', band: '#2a2a3a' }, { style: 'kadin', col: '#6a4a3a', band: '#8e2420', flower: '#f0e0a0' }];
  return { skin: pick(['#f7efe6', '#f9e8d8', '#f3dcc6', '#ead0b4', '#d4a984', '#a9785a']), hair: { style: man ? pick(['short', 'side']) : 'topuz', col: pick(['#3a2618', '#7a4a28', '#1e1612', '#9a948c']) },
    hat: pick(hats), collar: man ? 'shirt' : 'flat', shirt: '#e6dccb', coat: pick(['#4a3a30', '#3a4050', '#5a4a3a', '#2e3a34', '#6a3a3a', '#44384e']), trim: '#c8a878',
    pants: '#2a2622', moustache: man && R() < .5 ? '#4a3222' : null, cheeks: R() * .12, brows: 'flat' };
}

const lg = (g, x0, y0, x1, y1, st) => { const gr = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([k, c]) => gr.addColorStop(k, c)); return gr; };
function ink(g, w) { g.lineWidth = w; g.strokeStyle = OUT; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); }

// a baby's face (the puppet language at baby scale: cream disc, dot eyes with a white glint, the two side lines, a soft mouth)
export function babyFace(g, x, y, r, { look = [0, 0], blink = 0, mouth = 0, sleep = false } = {}) {
  g.beginPath(); g.arc(x, y, r, 0, 7);
  const sg = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r * 1.05); sg.addColorStop(0, '#fff6ee'); sg.addColorStop(.7, '#f9e9dc'); sg.addColorStop(1, '#e8cdb8');
  g.fillStyle = sg; g.fill(); ink(g, r * .09);
  g.fillStyle = 'rgba(235,120,100,.22)'; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(x + s * r * .55, y + r * .32, r * .2, r * .13, 0, 0, 7); g.fill(); }
  for (const s of [-1, 1]) {
    const ex = x + s * r * .32 + look[0] * r * .08, ey = y + r * .02 + look[1] * r * .06;
    if (sleep || blink > .6) { g.beginPath(); g.moveTo(ex - r * .1, ey); g.quadraticCurveTo(ex, ey + r * .07, ex + r * .1, ey); ink(g, r * .06); }
    else { g.fillStyle = OUT; g.beginPath(); g.ellipse(ex, ey, r * .085, r * .12, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(ex - r * .025, ey - r * .045, r * .03, 0, 7); g.fill(); }
  }
  g.strokeStyle = '#c8a894'; g.lineWidth = r * .03; for (const s of [-1, 1]) { const cx = x + s * r * .52; g.beginPath(); g.moveTo(cx, y - r * .02); g.lineTo(cx + s * r * .12, y - r * .07); g.moveTo(cx, y + r * .06); g.lineTo(cx + s * r * .12, y + r * .1); g.stroke(); }
  if (mouth > .1) { g.beginPath(); g.ellipse(x, y + r * .45, r * .1, r * .08 * (1 + mouth), 0, 0, 7); g.fillStyle = '#5a1e1c'; g.fill(); ink(g, r * .04); }
  else { g.beginPath(); g.moveTo(x - r * .12, y + r * .42); g.quadraticCurveTo(x, y + r * .52, x + r * .12, y + r * .42); ink(g, r * .06); }
  // a single curl of hair
  g.beginPath(); g.moveTo(x - r * .05, y - r * .98); g.quadraticCurveTo(x + r * .25, y - r * 1.2, x + r * .12, y - r * .8); ink(g, r * .06);
}
// a wicker basket with the baby in a quilted blanket; s = basket width. Origin = basket bottom centre.
//   label: draw the parcel label (with n stamps) on the blanket; face: babyFace options
export function basketPaint(g, x, y, s, { label = false, stamps = 0, insured = 0, face = {}, glow = 0 } = {}) {
  const w = s, h = s * .42, top = y - h;
  // blanket + baby behind the front of the basket
  g.beginPath(); g.moveTo(x - w * .44, top + h * .1); g.bezierCurveTo(x - w * .5, top - h * .9, x + w * .5, top - h * .9, x + w * .44, top + h * .1); g.closePath();
  g.fillStyle = lg(g, 0, top - h, 0, top, [[0, '#f2e6d0'], [1, '#d8c6a4']]); g.fill(); ink(g, s * .018);
  g.strokeStyle = 'rgba(140,110,70,.35)'; g.lineWidth = s * .008; for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(x + i * w * .12, top - h * .55); g.lineTo(x + i * w * .14, top + h * .1); g.stroke(); }
  babyFace(g, x - w * .1, top - h * .5, h * .5, face);
  // the bonnet
  g.beginPath(); g.arc(x - w * .1, top - h * .5, h * .62, Math.PI * .95, Math.PI * 2.05); g.lineTo(x - w * .1 + h * .55, top - h * .38); g.quadraticCurveTo(x - w * .1, top - h * 1.02, x - w * .1 - h * .55, top - h * .38); g.closePath();
  g.fillStyle = '#f8f2e8'; g.fill(); ink(g, s * .016);
  // basket body: tapered, woven
  g.beginPath(); g.moveTo(x - w * .5, top); g.lineTo(x + w * .5, top); g.lineTo(x + w * .42, y); g.lineTo(x - w * .42, y); g.closePath();
  g.fillStyle = lg(g, 0, top, 0, y, [[0, '#c8944e'], [1, '#8a5a2a']]); g.fill();
  g.save(); g.clip(); g.strokeStyle = 'rgba(70,40,15,.45)'; g.lineWidth = s * .01;
  for (let r = 1; r < 5; r++) { const yy = top + h * r / 5; g.beginPath(); g.moveTo(x - w * .5, yy); g.lineTo(x + w * .5, yy); g.stroke(); }
  for (let i = -12; i <= 12; i++) for (let r = 0; r < 5; r++) { const xx = x + i * w * .04 + (r % 2) * w * .02, yy = top + h * (r + .5) / 5; g.fillStyle = 'rgba(255,220,160,.25)'; g.beginPath(); g.ellipse(xx, yy, w * .014, h * .06, 0, 0, 7); g.fill(); }
  g.restore(); g.beginPath(); g.moveTo(x - w * .5, top); g.lineTo(x + w * .5, top); g.lineTo(x + w * .42, y); g.lineTo(x - w * .42, y); g.closePath(); ink(g, s * .02);
  g.beginPath(); g.moveTo(x - w * .52, top); g.lineTo(x + w * .52, top); ink(g, s * .05); g.strokeStyle = '#d8a860'; g.lineWidth = s * .028; g.beginPath(); g.moveTo(x - w * .5, top); g.lineTo(x + w * .5, top); g.stroke();
  // parcel label tied to the handle side: kraft card with stamps
  if (label) {
    const lx = x + w * .2, ly = top + h * .42, lw = w * .38, lh = h * .56;
    g.save(); g.translate(lx, ly); g.rotate(.06);
    g.fillStyle = '#e8d8b4'; g.fillRect(-lw / 2, -lh / 2, lw, lh); g.beginPath(); g.rect(-lw / 2, -lh / 2, lw, lh); ink(g, s * .012);
    g.fillStyle = '#3a2a1a'; g.font = `700 ${lh * .2}px ${FONTS.ink}`; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('Büyükanneye', -lw * .45, -lh * .3);
    for (let i = 0; i < stamps; i++) stampPaint(g, -lw * .3 + i * lw * .26, lh * .12, lw * .22, { glow });
    if (insured > 0) { g.save(); g.globalAlpha = insured; g.rotate(-.18); g.strokeStyle = '#a8231d'; g.lineWidth = lh * .05; g.strokeRect(-lw * .42, lh * .18, lw * .84, lh * .26); g.fillStyle = '#a8231d'; g.font = `700 ${lh * .16}px ${FONTS.ui}`; g.textAlign = 'center'; g.fillText('SİGORTALI 50 $', 0, lh * .315); g.restore(); }
    g.restore();
  }
}
// a 1913 parcel post stamp: carmine, perforated edge, a tiny train in the oval, value in the corner
export function stampPaint(g, x, y, w, { val = '5¢', glow = 0, col = '#b8322a', rot = 0 } = {}) {
  const h = w * 1.2;
  g.save(); g.translate(x, y); g.rotate(rot);
  if (glow > 0) { const gr = g.createRadialGradient(0, 0, 0, 0, 0, w * 1.6); gr.addColorStop(0, `rgba(255,190,90,${.55 * glow})`); gr.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = gr; g.fillRect(-w * 2, -w * 2, w * 4, w * 4); }
  // perforated edge: cartoon scallops (small paper discs around the border), then a thin outline
  const n = 7, r = w * .05;
  g.fillStyle = '#f4ecdc'; g.fillRect(-w / 2, -h / 2, w, h);
  for (let i = 0; i <= n; i++) for (const py of [-h / 2, h / 2]) { g.beginPath(); g.arc(-w / 2 + w * i / n, py, r, 0, 7); g.fill(); }
  for (let i = 0; i <= n + 1; i++) for (const px of [-w / 2, w / 2]) { g.beginPath(); g.arc(px, -h / 2 + h * i / (n + 1), r, 0, 7); g.fill(); }
  g.strokeStyle = 'rgba(60,40,20,.35)'; g.lineWidth = w * .012; g.strokeRect(-w / 2 - r * .6, -h / 2 - r * .6, w + r * 1.2, h + r * 1.2);
  g.fillStyle = mix(col, '#ffd090', glow * .35); g.fillRect(-w * .38, -h * .38, w * .76, h * .76);
  g.fillStyle = '#f4ecdc'; g.beginPath(); g.ellipse(0, -h * .04, w * .26, h * .2, 0, 0, 7); g.fill();
  g.fillStyle = mix(col, '#000', .25); g.fillRect(-w * .16, -h * .06, w * .3, h * .1); g.beginPath(); g.arc(-w * .08, h * .07, w * .04, 0, 7); g.arc(w * .08, h * .07, w * .04, 0, 7); g.fill(); g.fillRect(w * .1, -h * .14, w * .05, h * .08);
  g.fillStyle = '#f4ecdc'; g.font = `700 ${h * .2}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(val, 0, h * .29);
  g.restore();
}
// a brown-paper parcel tied with string; origin = bottom centre
export function parcelPaint(g, x, y, w, h, { seed = 1, tag = '', col = '#b88a58', tilt = 0 } = {}) {
  const R = rng(seed);
  g.save(); g.translate(x, y); g.rotate(tilt);
  g.beginPath(); g.rect(-w / 2, -h, w, h); g.fillStyle = lg(g, -w / 2, -h, w / 2, 0, [[0, mix(col, '#fff2d8', .2)], [1, mix(col, '#3a2210', .25)]]); g.fill();
  g.strokeStyle = 'rgba(80,50,20,.25)'; g.lineWidth = w * .01; for (let i = 0; i < 5; i++) { const yy = -h * R(); g.beginPath(); g.moveTo(-w / 2, yy); g.lineTo(w / 2, yy + (R() - .5) * h * .1); g.stroke(); }
  g.beginPath(); g.rect(-w / 2, -h, w, h); ink(g, w * .03);
  g.strokeStyle = '#e8dcc0'; g.lineWidth = w * .025; g.beginPath(); g.moveTo(-w / 2, -h / 2); g.lineTo(w / 2, -h / 2); g.moveTo(0, -h); g.lineTo(0, 0); g.stroke();
  g.beginPath(); g.ellipse(-w * .06, -h / 2 - w * .04, w * .07, w * .04, -.5, 0, 7); g.ellipse(w * .06, -h / 2 - w * .04, w * .07, w * .04, .5, 0, 7); g.stroke();
  if (tag) { g.fillStyle = '#efe2c4'; g.fillRect(w * .08, -h * .42, w * .36, h * .3); g.strokeStyle = OUT; g.lineWidth = w * .012; g.strokeRect(w * .08, -h * .42, w * .36, h * .3);
    g.fillStyle = '#3a2a1a'; g.font = `700 ${h * .12}px ${FONTS.ink}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(tag, w * .26, -h * .27); }
  g.restore();
}
// the hero: a brass platform scale with a round dial. needle in kg (0..dialMax). Origin = foot centre. s = total height.
//   glow: the amber dial light (the film's sign), mark: a red limit mark at this kg
export function scalePaint(g, x, y, s, { kg = 0, dialMax = 10, mark = 5, glow = 1, plate = true } = {}) {
  const u = s / 10;
  // foot and column
  g.beginPath(); g.moveTo(x - u * 3.2, y); g.lineTo(x - u * 2.6, y - u * 1.1); g.lineTo(x + u * 2.6, y - u * 1.1); g.lineTo(x + u * 3.2, y); g.closePath();
  g.fillStyle = lg(g, 0, y - u * 1.1, 0, y, [[0, '#6a4a2a'], [1, '#3a2614']]); g.fill(); ink(g, u * .12);
  g.beginPath(); g.rect(x - u * .45, y - u * 6.2, u * .9, u * 5.2); g.fillStyle = lg(g, x - u * .45, 0, x + u * .45, 0, [[0, '#8a6630'], [.5, '#e2bb66'], [1, '#7a5626']]); g.fill(); ink(g, u * .1);
  // platform
  if (plate) { g.beginPath(); g.ellipse(x, y - u * 6.3, u * 3.4, u * .55, 0, 0, 7); g.fillStyle = lg(g, x - u * 3.4, 0, x + u * 3.4, 0, [[0, '#9a7438'], [.45, '#f0cf7e'], [1, '#8a6430']]); g.fill(); ink(g, u * .12); }
  // dial (on the column front, below the platform)
  const dx = x, dy = y - u * 3.4, dr = u * 1.7;
  if (glow > 0) { const gr = g.createRadialGradient(dx, dy, 0, dx, dy, dr * 2.4); gr.addColorStop(0, `rgba(255,190,90,${.5 * glow})`); gr.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = gr; g.fillRect(dx - dr * 3, dy - dr * 3, dr * 6, dr * 6); }
  g.beginPath(); g.arc(dx, dy, dr * 1.12, 0, 7); g.fillStyle = '#c8a050'; g.fill(); ink(g, u * .12);
  g.beginPath(); g.arc(dx, dy, dr, 0, 7); g.fillStyle = mix('#f4e8cc', '#fff4d8', glow); g.fill(); ink(g, u * .06);
  const a0 = Math.PI * .75, a1 = Math.PI * 2.25, ang = v => a0 + (a1 - a0) * Math.min(1, Math.max(0, v / dialMax));
  g.strokeStyle = '#3a2a1a'; g.lineCap = 'round';
  for (let i = 0; i <= dialMax; i++) { const a = ang(i), r0 = dr * (i % 5 ? .8 : .7); g.lineWidth = u * (i % 5 ? .06 : .1); g.beginPath(); g.moveTo(dx + Math.cos(a) * r0, dy + Math.sin(a) * r0); g.lineTo(dx + Math.cos(a) * dr * .9, dy + Math.sin(a) * dr * .9); g.stroke(); }
  g.fillStyle = '#3a2a1a'; g.font = `700 ${dr * .3}px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const i of [0, dialMax / 2, dialMax]) { const a = ang(i); g.fillText(String(i), dx + Math.cos(a) * dr * .5, dy + Math.sin(a) * dr * .5); }
  g.font = `700 ${dr * .2}px ${FONTS.ui}`; g.fillText('KG', dx, dy + dr * .55);
  if (mark != null) { const a = ang(mark); g.strokeStyle = '#b8231d'; g.lineWidth = u * .16; g.beginPath(); g.moveTo(dx + Math.cos(a) * dr * .62, dy + Math.sin(a) * dr * .62); g.lineTo(dx + Math.cos(a) * dr * .96, dy + Math.sin(a) * dr * .96); g.stroke(); }
  const a = ang(kg); g.strokeStyle = '#1b1411'; g.lineWidth = u * .1; g.beginPath(); g.moveTo(dx - Math.cos(a) * dr * .15, dy - Math.sin(a) * dr * .15); g.lineTo(dx + Math.cos(a) * dr * .85, dy + Math.sin(a) * dr * .85); g.stroke();
  g.fillStyle = '#1b1411'; g.beginPath(); g.arc(dx, dy, u * .16, 0, 7); g.fill();
}
// hand-held prop wrappers for kuklaCard poses (units = head radius). Give each a key so setPose can cache.
export function holdBasket(o = {}) { const f = (g, x, y) => basketPaint(g, x + (o.dx ?? .2), y + (o.dy ?? .35), o.s ?? 2.4, o); f.key = 'bsk' + JSON.stringify(o); return f; }
export function holdParcel(o = {}) { const f = (g, x, y) => parcelPaint(g, x + (o.dx ?? 0), y + (o.dy ?? .3), o.w ?? 1.4, o.h ?? .9, o); f.key = 'prc' + JSON.stringify(o); return f; }
export function holdStamp(o = {}) { const f = (g, x, y) => { g.save(); g.translate(x, y - .5); g.rotate(o.rot ?? -.2); g.beginPath(); g.rect(-.16, -.12, .32, 1.0); g.fillStyle = '#5a3a22'; g.fill(); ink(g, .05); g.beginPath(); g.rect(-.32, .85, .64, .22); g.fillStyle = '#2a2420'; g.fill(); ink(g, .05); g.beginPath(); g.ellipse(0, -.18, .24, .2, 0, 0, 7); g.fillStyle = '#7a5030'; g.fill(); ink(g, .05); g.restore(); }; f.key = 'stp' + (o.rot ?? -.2); return f; }
