// _ortak.js : İlk Gün / Aşçı için ortak parçalar. Kukla görünümleri (spec), eldeki nesneler (prop), boyacılar (tava, fiş, buhar).
// Prop fonksiyonları kukla biriminde (kafa yarıçapı R = 1) çizer: (g, x, y) = elin noktası.
import { PAL, FONTS } from '/engine/src/kit.js';
import { rng, clamp01 } from '/engine/src/layer.js';

export const WARM = '255,186,96';

// ---------------------------------------------------------------- kuklalar
export const ATAKAN = { skin: '#f8ebdf', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'toque', col: '#f7f4ee', band: '#c0392b', tilt: .14 },
  collar: 'shirt', shirt: '#c0392b', coat: '#f2eee6', trim: null, apron: '#ffffff', pants: '#2c2c34', brows: 'flat' };
export const FERHAT = { skin: '#f1dcc6', hair: { style: 'short', col: '#2a1c14' }, hat: null, collar: 'shirt', shirt: '#e8e2d4',
  coat: '#e4ddcf', apron: '#d6c6a2', pants: '#34302c', moustache: '#2a1c14', brows: 'sly', bodyW: 1.2, cheeks: .1 };
export const GARSON = { skin: '#f4e2d0', hair: { style: 'side', col: '#3a2a20' }, hat: null, collar: 'shirt', shirt: '#f4f2ee',
  coat: '#1f1f24', pants: '#18181c', bodyW: .86 };
export const KIZ = { skin: '#f8ebdf', hair: { style: 'braids', col: '#6a3a20', tie: '#d8453a' }, hat: null, collar: 'shirt', shirt: '#fff4f0',
  coat: '#e0708e', pants: '#7a3a5a', cheeks: .3 };
export const DEDE = { skin: '#f0dcc8', hair: { style: 'short', col: '#cfcac2' }, hat: { style: 'kasket', col: '#6a5a48' }, collar: 'shirt',
  shirt: '#e6e0d4', coat: '#5a4a3a', pants: '#3a3028', moustache: '#e2ded6', glasses: true, cheeks: .12 };

// kuklanın elinin dünyadaki yeri (kart düz, kameraya bakıyor): pos = ayak, h = kart boyu
export const handWorld = (pos, h, hand) => { const R = h / 7.2; return [pos[0] + hand[0] * R, pos[1] - hand[1] * R, pos[2] + .01]; };

const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };
const mk = (key, f) => { f.key = key; return f; };

// ---------------------------------------------------------------- eldeki nesneler
export const woodSpoon = mk('kasik', (g, x, y) => {      // tahta kaşık, ucu aşağıda
  g.save(); g.translate(x, y); g.rotate(.35);
  g.beginPath(); g.rect(-.05, -.15, .1, 1.1); g.fillStyle = '#b07a44'; g.fill(); ink(g, .04);
  g.beginPath(); g.ellipse(0, 1.15, .2, .28, 0, 0, 7); g.fillStyle = '#c08a50'; g.fill(); ink(g, .04);
  g.restore();
});
export const sugarSpoon = mk('sekerkasik', (g, x, y) => { // tatlı kaşığı, içinde parlayan şeker
  g.save(); g.translate(x, y); g.rotate(-.5);
  g.beginPath(); g.rect(-.035, -.1, .07, .8); g.fillStyle = '#b8bcc0'; g.fill(); ink(g, .03);
  g.beginPath(); g.ellipse(0, .82, .2, .14, 0, 0, 7); g.fillStyle = '#d8dce0'; g.fill(); ink(g, .035);
  g.beginPath(); g.ellipse(0, .78, .15, .08, 0, 0, 7); g.fillStyle = '#fff6dc'; g.fill();
  g.restore();
});
export const fist = mk('yumruk', (g, x, y) => {           // avuç: içi tuz dolu kapalı el
  g.beginPath(); g.arc(x, y, .2, 0, 7); g.fillStyle = '#f1dcc6'; g.fill(); ink(g, .05);
  g.fillStyle = '#ffffff'; for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(x - .12 + i * .06, y - .18 - (i % 2) * .04, .035, 0, 7); g.fill(); }
});
export const openHand = mk('avuc', (g, x, y) => {         // açık avuç (tuz bıraktıktan sonra)
  g.strokeStyle = PAL.ink; g.lineWidth = .065; g.lineCap = 'round';
  for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + i * .1, y + .26); g.stroke(); }
});
export const ticketInHand = mk('fis', (g, x, y) => {      // elde sipariş fişi
  g.save(); g.translate(x, y - .55); g.rotate(-.08);
  g.beginPath(); g.rect(-.42, -.55, .84, 1.1); g.fillStyle = '#f4efe0'; g.fill(); ink(g, .04);
  g.save(); g.scale(.01, .01); g.fillStyle = '#2a1a10'; g.font = `700 20px ${FONTS.ui}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('MASA 4', 0, -32); g.restore();
  g.strokeStyle = 'rgba(40,28,18,.6)'; g.lineWidth = .03;
  for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-.3, -.08 + i * .16); g.lineTo(.3 - (i === 3 ? .2 : 0), -.08 + i * .16); g.stroke(); }
  g.restore();
});
export const trayPlate = (salty = false) => mk(salty ? 'tepsi_tuz' : 'tepsi', (g, x, y) => {   // tepside menemen sahanı
  g.save(); g.translate(x, y);
  g.beginPath(); g.ellipse(0, .02, .95, .16, 0, 0, 7); g.fillStyle = '#b8bcc2'; g.fill(); ink(g, .05);
  g.beginPath(); g.ellipse(0, -.12, .5, .16, 0, 0, 7); g.fillStyle = '#2a2622'; g.fill(); ink(g, .04);
  g.beginPath(); g.ellipse(0, -.15, .4, .11, 0, 0, 7); g.fillStyle = salty ? '#f4f2ee' : '#d8502a'; g.fill();
  if (!salty) { g.fillStyle = '#ffd24a'; for (const [a, b] of [[-.18, -.16], [.1, -.13], [.22, -.18]]) { g.beginPath(); g.ellipse(a, b, .07, .035, 0, 0, 7); g.fill(); } }
  g.restore();
});
export const saltShaker = mk('tuzluk', (g, x, y) => {
  g.save(); g.translate(x, y - .3);
  g.beginPath(); g.roundRect(-.16, -.3, .32, .55, .06); g.fillStyle = 'rgba(230,236,240,.95)'; g.fill(); ink(g, .04);
  g.beginPath(); g.rect(-.17, -.4, .34, .12); g.fillStyle = '#b8bcc2'; g.fill(); ink(g, .035);
  g.fillStyle = '#ffffff'; g.fillRect(-.12, -.05, .24, .26);
  g.restore();
});
export const cane = mk('baston', (g, x, y) => {
  g.beginPath(); g.moveTo(x, y); g.lineTo(x + .1, y + 2.4); ink(g, .09);
  g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x - .05, y - .35, x - .3, y - .3); ink(g, .09);
});
export const smallSpoon = mk('kucukkasik', (g, x, y) => {
  g.save(); g.translate(x, y); g.rotate(-.9);
  g.beginPath(); g.rect(-.03, 0, .06, .7); g.fillStyle = '#c8ccd0'; g.fill(); ink(g, .025);
  g.beginPath(); g.ellipse(0, -.05, .12, .09, 0, 0, 7); g.fillStyle = '#e8502a'; g.fill(); ink(g, .03);
  g.restore();
});
export const cupHand = mk('bagir', (g, x, y) => {         // ağzının yanında el (bağırırken)
  g.strokeStyle = PAL.ink; g.lineWidth = .065; g.lineCap = 'round';
  g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + .2, y - .3, x + .05, y - .5); g.stroke();
});

// ---------------------------------------------------------------- boyacılar
// sahan (tek kulplu bakır tava) 3/4 görünüş, içinde menemen. salt 0..1: üstü tuzla beyazlaşır. glow: kahraman parıltısı
export function panPaint(g, w, h, salt = 0, glow = 0) {
  const cx = w * .5, cy = h * .42, rx = w * .36, ry = h * .2;
  // kulp
  g.beginPath(); g.moveTo(cx + rx * .92, cy + ry * .1); g.lineTo(w * .99, cy - h * .02); g.lineTo(w * .99, cy + h * .08); g.lineTo(cx + rx * .9, cy + ry * .6); g.closePath();
  g.fillStyle = '#2a1c14'; g.fill(); ink(g, w * .012);
  // gövde
  g.beginPath(); g.moveTo(cx - rx, cy); g.lineTo(cx - rx * .9, cy + h * .3); g.quadraticCurveTo(cx, cy + h * .42, cx + rx * .9, cy + h * .3); g.lineTo(cx + rx, cy); g.closePath();
  const bg = g.createLinearGradient(cx - rx, 0, cx + rx, 0); bg.addColorStop(0, '#7a3a1c'); bg.addColorStop(.35, '#d0783c'); bg.addColorStop(.6, '#a0522a'); bg.addColorStop(1, '#5a2a14');
  g.fillStyle = bg; g.fill(); ink(g, w * .014);
  // ağız
  g.beginPath(); g.ellipse(cx, cy, rx, ry, 0, 0, 7); g.fillStyle = '#3a2016'; g.fill(); ink(g, w * .014);
  g.save(); g.beginPath(); g.ellipse(cx, cy + ry * .08, rx * .9, ry * .82, 0, 0, 7); g.clip();
  const mg = g.createRadialGradient(cx - rx * .2, cy - ry * .2, 0, cx, cy, rx); mg.addColorStop(0, glow > 0 ? '#ff9a4a' : '#e8603a'); mg.addColorStop(1, '#b8341c');
  g.fillStyle = mg; g.fillRect(0, 0, w, h);
  const R = rng(11);
  for (let i = 0; i < 9; i++) { g.fillStyle = '#ffd24a'; g.beginPath(); g.ellipse(cx + (R() - .5) * rx * 1.5, cy + (R() - .5) * ry * 1.3, rx * .12, ry * .16, R() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 7; i++) { g.fillStyle = '#5a9a3a'; g.beginPath(); g.ellipse(cx + (R() - .5) * rx * 1.5, cy + (R() - .5) * ry * 1.3, rx * .07, ry * .07, 0, 0, 7); g.fill(); }
  if (salt > 0) {
    const S = rng(5), n = Math.round(salt * 420);
    g.fillStyle = 'rgba(255,255,255,.95)';
    for (let i = 0; i < n; i++) { g.beginPath(); g.arc(cx + (S() - .5) * rx * 2, cy + (S() - .5) * ry * 2, w * (.004 + S() * .006), 0, 7); g.fill(); }
    if (salt > .7) { g.fillStyle = `rgba(250,250,248,${(salt - .7) / .3 * .9})`; g.fillRect(0, 0, w, h); }
  }
  g.restore();
  g.beginPath(); g.ellipse(cx - rx * .55, cy + h * .2, rx * .12, h * .05, -.3, 0, 7); g.fillStyle = 'rgba(255,220,170,.45)'; g.fill();
}

// sipariş fişi (boyu 1 : 1.5). lines = [[metin, {size, col, font}], ...]; note = { text, k } el yazısı not, k 0..1 yazılma
export function ticketPaint(g, w, h, { title = 'MASA 4', lines = [], note = null, noteK = 1, stamp = 0, seed = 2 } = {}) {
  g.save();
  g.beginPath(); g.moveTo(0, h * .02);
  const R = rng(seed); for (let i = 0; i <= 20; i++) g.lineTo(w * i / 20, (R() * .02) * h);
  g.lineTo(w, h); for (let i = 20; i >= 0; i--) g.lineTo(w * i / 20, h - (i % 2) * h * .015); g.closePath();
  g.fillStyle = '#f5f0e2'; g.fill(); g.save(); g.clip();
  g.fillStyle = 'rgba(120,90,50,.08)'; g.fillRect(0, h * .6, w, h * .4);
  g.strokeStyle = 'rgba(80,110,150,.25)'; g.lineWidth = h * .003; for (let y = h * .3; y < h * .95; y += h * .075) { g.beginPath(); g.moveTo(w * .05, y); g.lineTo(w * .95, y); g.stroke(); }
  g.restore();
  g.lineWidth = w * .006; g.strokeStyle = 'rgba(40,28,18,.5)'; g.stroke();
  g.fillStyle = '#a8231d'; g.fillRect(0, h * .02, w, h * .025);
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = '#2a1a10'; g.font = `700 ${w * .17}px ${FONTS.ui}`; g.fillText(title, w / 2, h * .13);
  let y = h * .28;
  for (const [t, o = {}] of lines) { g.font = `700 ${w * (o.size ?? .11)}px ${o.font ?? FONTS.ink}`; g.fillStyle = o.col ?? '#2a1a10'; g.fillText(t, w / 2, y); y += h * (o.gap ?? .1); }
  if (note) {
    const k = clamp01(noteK), rows = note.text;
    g.font = `700 ${w * (note.size ?? .1)}px ${FONTS.ink}`; g.fillStyle = note.col ?? '#1f3f8a'; g.textAlign = 'left';
    rows.forEach((r, i) => {
      const a = i / rows.length, b = (i + 1) / rows.length, kk = clamp01((k - a) / (b - a));
      if (kk <= 0) return;
      const tw = g.measureText(r).width, x0 = w / 2 - tw / 2, yy = h * (note.y ?? .62) + i * h * .085;
      const hk = clamp01((note.hl ?? 0) * rows.length - i);
      if (hk > 0) { g.save(); g.fillStyle = 'rgba(255,200,60,.55)'; g.fillRect(x0 - w * .02, yy - h * .035, (tw + w * .04) * hk, h * .07); g.restore(); g.fillStyle = note.col ?? '#1f3f8a'; }
      g.save(); g.beginPath(); g.rect(x0 - 5, yy - h * .05, tw * kk + 5, h * .1); g.clip(); g.fillText(r, x0, yy); g.restore();
    });
    g.textAlign = 'center';
  }
  if (stamp > 0) {
    g.save(); g.translate(w * .5, h * .5); g.rotate(-.25); g.globalAlpha = clamp01(stamp);
    const s = 1 + (1 - clamp01(stamp)) * .6; g.scale(s, s);
    g.strokeStyle = '#c0281e'; g.lineWidth = w * .05; g.lineCap = 'round';
    g.beginPath(); g.moveTo(-w * .32, -w * .32); g.lineTo(w * .32, w * .32); g.moveTo(w * .32, -w * .32); g.lineTo(-w * .32, w * .32); g.stroke();
    g.restore();
  }
  g.restore();
}

// buhar: yumuşak beyaz bulutçuk (toplanır kartta kullanılır)
export function steamPaint(g, w, h) {
  const gr = g.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,240,225,.5)'); gr.addColorStop(1, 'rgba(255,240,225,0)');
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
}

// düşen taneler (tuz / şeker): w x h kartında, üstten (k=0) alta; n tane; renk
export function grainsPaint(g, w, h, k = 0, { n = 60, col = '#ffffff', seed = 3, spread = .5 } = {}) {
  g.clearRect(0, 0, w, h); if (k <= 0 || k >= 1.4) return;
  const R = rng(seed); g.fillStyle = col;
  for (let i = 0; i < n; i++) {
    const d = R() * .35, sp = .8 + R() * .5, x0 = w * (.5 + (R() - .5) * spread * .3), dx = (R() - .5) * w * spread;
    const p = (k - d) * sp; if (p < 0 || p > 1) continue;
    g.beginPath(); g.arc(x0 + dx * p, h * p * p * .95 + h * .02, w * (.016 + R() * .012), 0, 7); g.fill(); g.strokeStyle = 'rgba(60,40,30,.5)'; g.lineWidth = w * .004; g.stroke();
  }
}

// dinamik kartı yalnız değer değişince yeniden boya
export function live(m, ...a) { const k = JSON.stringify(a); if (m.userData.lastKey === k) return; m.userData.lastKey = k; m.userData.paint.redraw(...a); }
