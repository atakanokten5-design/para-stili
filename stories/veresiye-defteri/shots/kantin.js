// kantin.js : a barracks canteen at night. One hanging bulb over the counter is the light; the hero is a glass of tea
// glowing amber on the counter and the fat "veresiye" ledger beside it. Kantinci Ahmet Amca behind the counter,
// Kıdemli Er Murat at the counter's end. Every acting move is keyed to ABSOLUTE film time (info.t).
//   'genis'  wide, slow push                          VO "Her kışlanın bir kantini vardır."
//   'defter' down onto the ledger, slow push          VO "Her kantinin de kalın bir defteri."
//   'skec'   two-shot                                 K01 Murat, K02 Ahmet (first half)
//   'borc'   ledger close: MURAT 247, crossed out, 248 written  K02 (second half)
//   'murat'  closer on Murat, shocked                 K03
//   'ahmet'  closer on Ahmet, calm, chuckles          K04
// World: floor y 0, back wall z -2.4, counter x -2.2 .. .6, top y .55, z -.95 .. -.45. Ahmet stands at z -1.3, Murat at z -.7.
import { card, lerp, smoother, clamp01, ramp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, woodTex, paperTex, nameLabel, hangTag, setCam } from '/engine/src/kit.js';
import { kuklaCard, talk, blink } from '/engine/src/kukla.js';

const WARM = '255,182,90';
const AHMET = { skin: '#f4e4d2', hair: { style: 'fringe', col: '#d6d0c6' }, hat: null, collar: 'shirt', shirt: '#ece4d2', coat: '#6e4a30',
  apron: '#d2c6a8', pants: '#3a3028', shoes: '#1d1611', moustache: '#d0c8bc', glasses: true, brows: 'flat', cheeks: .12 };
const MURAT = { skin: '#f6e6d6', hair: { style: 'short', col: '#2a2018' }, hat: { style: 'kep', col: '#5a5a3a' }, collar: 'shirt', shirt: '#6a6a48',
  coat: '#5c5c3c', pants: '#48482e', shoes: '#141210', brows: 'flat' };
const PA = [-.75, 0, -1.3], PM = [1.15, 0, -.7];
const LEDGER = [-.22, .556, -.66], LW_ = .56, LH_ = .38;
const GLASS = [.36, .55, -.62];
const BULB = [-.2, 2.05, -.8];

let ahmet, murat, ledger, glass, glassHalo, bulb, bulbHalo;

// times (absolute s): talk windows from the ElevenLabs word timings
const T = {
  K01: [7.68, 10.64], K02a: [11.06, 12.02], K02b: [12.18, 15.78], K03a: [16.16, 17.52], K03b: [17.76, 19.92],
  K04a: [20.18, 22.74], K04c: [22.9, 23.62], K04b: [23.66, 26.04], WRITE: [14.0, 15.4],
};

const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };

// ---------------------------------------------------------------- painters
function wallPaint(g, w, h) {
  paperTex(g, w, h, { seed: 11, base: '#2c241c', edge: .75, stains: 14 });
  // lower wainscot
  g.fillStyle = 'rgba(40,30,22,.9)'; g.fillRect(0, h * .74, w, h * .26);
  g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = w * .002; for (let x = 0; x < w; x += w * .02) { g.beginPath(); g.moveTo(x, h * .74); g.lineTo(x, h); g.stroke(); }
  pool(g, w, h, w * .48, h * .42, w * .3, .5);
  // shelves full of stuff (painted, behind Ahmet)
  const R = rng(4), X = x => (x + 5) / 10 * w, Y = y => (1 - y / 4.4) * h, u = w / 10;
  for (const sy of [1.55, 2.05, 2.55]) {
    g.fillStyle = PAL.woodDark; g.fillRect(X(-2.6), Y(sy), X(.4) - X(-2.6), u * .05);
    g.beginPath(); g.rect(X(-2.6), Y(sy), X(.4) - X(-2.6), u * .05); ink(g, u * .012);
    for (let x = -2.5; x < .3;) {
      const k = R(), bw = (.12 + R() * .16) * u, bh = (.18 + R() * .22) * u, bx = X(x), by = Y(sy);
      if (k < .35) { // tea glass rows
        g.beginPath(); g.moveTo(bx, by - bh * .8); g.lineTo(bx + bw * .5, by - bh * .8); g.quadraticCurveTo(bx + bw * .25, by - bh * .4, bx + bw * .45, by); g.lineTo(bx + bw * .05, by); g.quadraticCurveTo(bx + bw * .25, by - bh * .4, bx, by - bh * .8);
        g.fillStyle = 'rgba(220,200,170,.35)'; g.fill(); ink(g, u * .008);
      } else if (k < .75) { // biscuit / wafer boxes
        const cols = ['#b0402e', '#d8a040', '#3a5a8a', '#c86a2a', '#7a3a5a'];
        g.beginPath(); g.rect(bx, by - bh, bw, bh); g.fillStyle = cols[Math.floor(R() * cols.length)]; g.fill(); ink(g, u * .01);
        g.fillStyle = 'rgba(255,240,210,.6)'; g.fillRect(bx + bw * .15, by - bh * .62, bw * .7, bh * .18);
      } else { // jars
        g.beginPath(); g.roundRect(bx, by - bh * .9, bw, bh * .9, bw * .2); g.fillStyle = 'rgba(200,170,120,.55)'; g.fill(); ink(g, u * .01);
        g.fillStyle = '#5a3a24'; g.fillRect(bx - bw * .05, by - bh * .98, bw * 1.1, bh * .14);
      }
      x += bw / u + .04 + R() * .05;
    }
  }
  // a calendar (no faces, no brands) on the right
  g.save(); g.translate(X(2.6), Y(2.3)); g.rotate(.02);
  g.beginPath(); g.rect(-u * .3, -u * .4, u * .6, u * .75); g.fillStyle = '#e6dcc4'; g.fill(); ink(g, u * .01);
  g.fillStyle = '#a8231d'; g.fillRect(-u * .3, -u * .4, u * .6, u * .14);
  g.strokeStyle = 'rgba(40,30,20,.6)'; g.lineWidth = u * .006;
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { const cx = -u * .24 + c * u * .09, cy = -u * .16 + r * u * .1; g.beginPath(); g.moveTo(cx - u * .02, cy - u * .02); g.lineTo(cx + u * .02, cy + u * .02); if (r * 6 + c < 22) { g.moveTo(cx + u * .02, cy - u * .02); g.lineTo(cx - u * .02, cy + u * .02); } g.stroke(); }
  g.restore();
}
function boardPaint(g, w, h) {
  g.fillStyle = '#5a3a24'; g.fillRect(0, 0, w, h);
  g.fillStyle = '#1e2320'; g.fillRect(w * .05, h * .06, w * .9, h * .88);
  g.fillStyle = '#f0ece0'; g.textAlign = 'left'; g.textBaseline = 'middle';
  g.font = `400 ${h * .15}px ${FONTS.ink}`;
  g.fillText('ÇAY ........ 5 ₺', w * .1, h * .22);
  g.fillText('SİMİT ...... 10 ₺', w * .1, h * .42);
  g.fillText('GOFRET ..... 8 ₺', w * .1, h * .62);
  g.fillStyle = '#ffb648'; g.font = `700 ${h * .15}px ${FONTS.ink}`; g.textAlign = 'center';
  g.fillText('VERESİYE YOKTUR!', w * .5, h * .83);
}
function semaverPaint(g, w, h) {
  // a two-tier teapot (çaydanlık) on a small stove: steel, warm highlight
  const cx = w / 2;
  g.beginPath(); g.ellipse(cx, h * .66, w * .36, h * .2, 0, 0, 7); g.fillStyle = '#8a9094'; g.fill(); ink(g, w * .02);
  g.beginPath(); g.moveTo(cx + w * .34, h * .62); g.quadraticCurveTo(cx + w * .5, h * .55, cx + w * .48, h * .45); ink(g, w * .035);
  g.beginPath(); g.ellipse(cx, h * .34, w * .2, h * .13, 0, 0, 7); g.fillStyle = '#a4aaae'; g.fill(); ink(g, w * .02);
  g.beginPath(); g.arc(cx, h * .2, w * .04, 0, 7); g.fillStyle = '#1b1411'; g.fill();
  g.fillStyle = 'rgba(255,220,160,.55)'; g.beginPath(); g.ellipse(cx - w * .14, h * .62, w * .05, h * .08, .3, 0, 7); g.fill();
  g.fillStyle = '#2a2420'; g.fillRect(cx - w * .3, h * .84, w * .6, h * .14); g.beginPath(); g.rect(cx - w * .3, h * .84, w * .6, h * .14); ink(g, w * .015);
}
// tea glass: thin-waisted Turkish glass, amber tea, saucer. glow 0..1
function glassPaint(g, w, h, glow = 1) {
  const cx = w / 2, top = h * .08, bot = h * .82, tw = w * .3, ww = w * .2, bw = w * .26;
  g.beginPath(); g.ellipse(cx, h * .88, w * .46, h * .07, 0, 0, 7); g.fillStyle = '#d8d2c6'; g.fill(); ink(g, w * .025);
  const body = () => { g.beginPath(); g.moveTo(cx - tw, top); g.quadraticCurveTo(cx - ww * .7, h * .45, cx - bw, bot); g.lineTo(cx + bw, bot); g.quadraticCurveTo(cx + ww * .7, h * .45, cx + tw, top); g.closePath(); };
  body(); g.save(); g.clip();
  const tg = g.createLinearGradient(0, h * .2, 0, bot); tg.addColorStop(0, `rgba(255,${200 + 40 * glow},${120 + 60 * glow},1)`); tg.addColorStop(.5, '#e07a1c'); tg.addColorStop(1, '#8e3a10');
  g.fillStyle = tg; g.fillRect(0, h * .2, w, h);
  g.fillStyle = 'rgba(255,250,230,.25)'; g.fillRect(0, 0, w, h * .2);
  g.fillStyle = 'rgba(255,255,240,.5)'; g.fillRect(cx - tw * .7, top, w * .05, bot - top);
  g.restore(); body(); ink(g, w * .03);
}
// the ledger: an open thick notebook, two pages of names and debts. n = debt shown for Murat, p = 0..1 rewrite progress
function ledgerPaint(g, w, h, p = 0) {
  g.fillStyle = '#3a2416'; g.beginPath(); g.roundRect(w * .01, h * .03, w * .98, h * .94, w * .02); g.fill();
  for (const s of [0, 1]) {
    const x0 = s ? w * .505 : w * .035, pw = w * .46;
    g.save(); g.beginPath(); g.rect(x0, h * .06, pw, h * .88); g.clip();
    paperTex(g, w, h, { seed: 3 + s, base: '#efe4c6', edge: .25, stains: 4 });
    g.fillStyle = `rgba(${WARM},.16)`; g.fillRect(x0, h * .06, pw, h * .88);
    g.strokeStyle = 'rgba(80,110,150,.35)'; g.lineWidth = h * .004;
    for (let y = h * .2; y < h * .92; y += h * .085) { g.beginPath(); g.moveTo(x0, y); g.lineTo(x0 + pw, y); g.stroke(); }
    g.strokeStyle = 'rgba(190,60,50,.45)'; g.beginPath(); g.moveTo(x0 + pw * .62, h * .08); g.lineTo(x0 + pw * .62, h * .93); g.stroke();
    g.restore();
  }
  g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(w * .49, h * .06, w * .02, h * .88);
  g.fillStyle = '#2a1a10'; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
  g.font = `700 ${h * .1}px ${FONTS.ink}`; g.fillText('VERESİYE', w * .07, h * .16);
  const rows = [['Kemal', '96'], ['Bora', '31'], ['Sinan', '58'], ['Emre', '44'], ['Hasan', '12'], ['Fatih', '3']];
  g.font = `400 ${h * .07}px ${FONTS.ink}`;
  rows.forEach(([n, v], i) => { const y = h * (.27 + i * .085); g.fillText(n, w * .07, y); g.fillText(v + ' çay', w * .335, y); });
  // right page: MURAT, big, with tally lines
  g.font = `700 ${h * .1}px ${FONTS.ink}`; g.fillText('MURAT', w * .54, h * .2);
  g.strokeStyle = 'rgba(40,28,18,.85)'; g.lineWidth = h * .006; const R = rng(9);
  for (let i = 0; i < 40; i++) {
    const gx = w * .545 + (i % 10) * w * .042, gy = h * (.3 + Math.floor(i / 10) * .1);
    for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(gx + k * w * .007, gy); g.lineTo(gx + k * w * .007 + (R() - .5) * 2, gy + h * .06); g.stroke(); }
    g.beginPath(); g.moveTo(gx - w * .004, gy + h * .05); g.lineTo(gx + w * .03, gy + h * .01); g.stroke();
  }
  g.fillStyle = '#2a1a10'; g.font = `700 ${h * .12}px ${FONTS.ink}`; g.fillText('247 çay', w * .6, h * .83);
  if (p > 0) {
    const k1 = clamp01(p / .35), k2 = clamp01((p - .4) / .6);
    g.strokeStyle = '#a8231d'; g.lineWidth = h * .012; g.beginPath(); g.moveTo(w * .595, h * .8); g.lineTo(w * .595 + w * .09 * k1, h * .8 - h * .015 * k1); g.stroke();
    if (k2 > 0) {
      g.save(); g.beginPath(); g.rect(w * .595, h * .58, w * .12 * k2, h * .16); g.clip();
      g.fillStyle = '#a8231d'; g.font = `700 ${h * .12}px ${FONTS.ink}`; g.fillText('248', w * .6, h * .715); g.restore();
    }
    // the pen
    if (p < 1) {
      const px = k2 > 0 ? w * .6 + w * .11 * k2 : w * .595 + w * .09 * k1, py = (k2 > 0 ? h * .69 : h * .79) + Math.sin(p * 40) * h * .015;
      g.save(); g.translate(px, py); g.rotate(-.7);
      g.beginPath(); g.rect(-w * .008, -h * .42, w * .016, h * .4); g.fillStyle = '#2a4a8a'; g.fill(); ink(g, w * .003);
      g.beginPath(); g.moveTo(-w * .008, -h * .02); g.lineTo(0, 0); g.lineTo(w * .008, -h * .02); g.fillStyle = '#d8d2c6'; g.fill(); ink(g, w * .003);
      g.restore();
    }
  }
}
// hand prop for Murat: a tea glass held up (R units)
const teaInHand = (() => { const f = (g, x, y) => {
  g.save(); g.translate(x, y - .5);
  g.beginPath(); g.moveTo(-.28, -.45); g.quadraticCurveTo(-.12, -.05, -.24, .45); g.lineTo(.24, .45); g.quadraticCurveTo(.12, -.05, .28, -.45); g.closePath();
  const tg = g.createLinearGradient(0, -.3, 0, .45); tg.addColorStop(0, '#ffd890'); tg.addColorStop(1, '#a8461a'); g.fillStyle = tg; g.fill();
  g.lineWidth = .06; g.strokeStyle = PAL.ink; g.stroke(); g.restore();
}; f.key = 'tea'; return f; })();

// ---------------------------------------------------------------- setup
export async function setup(ctx, G) {
  card(G, 10, 4.4, wallPaint, { pos: [0, 2.2, -2.4], px: 260, order: 1 });
  card(G, 1.05, .7, boardPaint, { pos: [1.35, 1.75, -2.36], px: 700, order: 2 });
  // floor: worn tiles
  card(G, 10, 6, (g, w, h) => {
    g.fillStyle = '#2a221c'; g.fillRect(0, 0, w, h);
    const n = 24; for (let i = 0; i < n; i++) for (let j = 0; j < 14; j++) if ((i + j) % 2) { g.fillStyle = 'rgba(70,58,46,.55)'; g.fillRect(i * w / n, j * h / 14, w / n, h / 14); }
    pool(g, w, h, w * .48, h * .38, w * .28, .35);
  }, { pos: [0, 0, .2], rot: [-Math.PI / 2, 0, 0], px: 120, order: 0 });
  // back counter with the teapot behind Ahmet
  card(G, 1.6, .9, (g, w, h) => { woodTex(g, w, h, { seed: 8, base: '#3e2818', planks: 2 }); pool(g, w, h, w * .7, 0, w * .6, .25); }, { pos: [-1.3, .45, -2.05], px: 260, order: 3 });
  card(G, .42, .42, semaverPaint, { pos: [-1.55, 1.11, -2.0], px: 500, order: 4 });
  // the two
  ahmet = kuklaCard(G, AHMET, { h: 1.72, pos: PA, order: 20, px: 760 });
  murat = kuklaCard(G, MURAT, { h: 1.78, pos: PM, order: 21, px: 760 });
  // counter: top + front
  card(G, 2.8, .5, (g, w, h) => { woodTex(g, w, h, { seed: 5, base: '#6a4428', planks: 3 }); pool(g, w, h, w * .66, h * .5, w * .32, .55); },
    { pos: [-.8, .55, -.7], rot: [-Math.PI / 2, 0, 0], px: 300, order: 22 });
  card(G, 2.8, .55, (g, w, h) => {
    woodTex(g, w, h, { seed: 6, base: '#4a2e1a', planks: 1 });
    g.strokeStyle = 'rgba(0,0,0,.4)'; g.lineWidth = w * .003; for (let x = w * .1; x < w; x += w * .18) { g.beginPath(); g.rect(x, h * .2, w * .14, h * .6); g.stroke(); }
    pool(g, w, h, w * .66, 0, w * .3, .3); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, h * .88, w, h * .12);
  }, { pos: [-.8, .275, -.45], px: 300, order: 23 });
  // ledger (flat on the counter) and the glowing glass
  ledger = card(G, LW_, LH_, ledgerPaint, { pos: LEDGER, rot: [-Math.PI / 2, 0, .04], px: 2400, order: 24 });
  glass = card(G, .13, .17, (g, w, h) => glassPaint(g, w, h, 1), { pos: [GLASS[0], GLASS[1] + .085, GLASS[2]], px: 500, order: 25 });
  glass.material.color.setScalar(1.35);
  glassHalo = card(G, .9, .9, (g, w, h) => glowTex(g, w, h, '255,170,70', .12), { pos: [GLASS[0], GLASS[1] + .09, GLASS[2] + .02], add: true, order: 26 });
  // hanging bulb: cord + bulb + halo
  card(G, .012, 1.4, (g, w, h) => { g.fillStyle = '#111'; g.fillRect(0, 0, w, h); }, { pos: [BULB[0], BULB[1] + .75, BULB[2]], px: 200, order: 5 });
  card(G, .28, .14, (g, w, h) => { g.beginPath(); g.moveTo(w * .1, h); g.lineTo(w * .3, 0); g.lineTo(w * .7, 0); g.lineTo(w * .9, h); g.closePath(); g.fillStyle = '#3a3a34'; g.fill(); ink(g, w * .03); },
    { pos: [BULB[0], BULB[1] + .1, BULB[2]], px: 300, order: 6 });
  bulb = card(G, .1, .12, (g, w, h) => { g.beginPath(); g.ellipse(w / 2, h * .55, w * .45, h * .42, 0, 0, 7); g.fillStyle = '#fff1c8'; g.fill(); }, { pos: BULB, px: 200, order: 7 });
  bulb.material.color.setScalar(1.8);
  bulbHalo = card(G, 2.4, 2.4, (g, w, h) => glowTex(g, w, h, '255,180,90', .08), { pos: [BULB[0], BULB[1], BULB[2] + .05], add: true, order: 8 });
}

// ---------------------------------------------------------------- acting
const inW = (t, w) => t >= w[0] && t <= w[1];
function act(t) {
  const shock = smoother(ramp(t, 16.05, 16.35)) * (1 - smoother(ramp(t, 19.9, 20.6)));
  const deflate = smoother(ramp(t, 23.7, 24.4));
  const lift = smoother(ramp(t, 8.6, 9.3)) * (1 - smoother(ramp(t, 15.95, 16.15)));
  const mp = {
    mouth: talk(t, ...T.K01, 2) + talk(t, ...T.K03a, 3) * 1.3 + talk(t, ...T.K03b, 5),
    look: [lerp(-.85, -.6, shock), lerp(0, -.15, shock)], blink: shock > .5 ? 0 : blink(t, 3),
    smile: lerp(.55, -.55, shock) * (1 - deflate) + -.2 * deflate, brow: lerp(-.1, .95, shock) - .4 * deflate, wide: shock > .4,
    handL: shock > .1 ? [lerp(-1.0, -1.25, shock), lerp(-2.0, -4.2, shock)] : [lerp(-1.0, -1.45, lift), lerp(-2.0, -3.1, lift)],
    holdL: shock > .1 ? undefined : (lift > .3 ? teaInHand : undefined),
    handR: shock > .1 ? [lerp(.95, 1.3, shock), lerp(-1.2, -4.2, shock)] : [.95, -1.2],
    lean: -.04 + .06 * shock - .05 * deflate + .01 * Math.sin(t * 1.3), bob: .02 * Math.sin(t * 2.1), tilt: .06 * deflate,
    light: { side: -1, col: WARM, k: .7 },
  };
  if (shock > .1) mp.holdR = undefined;
  const chuckle = inW(t, T.K04c) ? .5 + .5 * Math.sin(t * 30) : 0;
  const writing = t > T.WRITE[0] - .3 && t < T.WRITE[1] + .2;
  const ap = {
    mouth: talk(t, ...T.K02a, 4) + talk(t, ...T.K02b, 6) + talk(t, ...T.K04a, 7) + talk(t, ...T.K04b, 8) + chuckle * .4,
    look: writing ? [.35, .7] : [.7, -.05], blink: blink(t, 6), smile: .5 + .25 * (t > 20) , eyes: chuckle > 0 || t > 25.4 ? 'happy' : undefined,
    brow: -.15, handR: writing ? [1.15 + .08 * Math.sin(t * 14), -2.15] : [.95, -1.2], handL: [-.95, -1.25],
    lean: (writing ? .07 : 0) + .012 * Math.sin(t * 1.1), bob: .02 * Math.sin(t * 1.9 + 1) + .03 * chuckle, tilt: -.04 * (t > 20),
    light: { side: 1, col: WARM, k: .75 },
  };
  return { mp, ap };
}

// ---------------------------------------------------------------- frame
const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const t = info.t, v = info.v, k = glide(clamp01(tl / info.dur));
  const { mp, ap } = act(t);
  murat.setPose(mp); ahmet.setPose(ap);
  // ledger rewrite
  const p = clamp01((t - T.WRITE[0]) / (T.WRITE[1] - T.WRITE[0]));
  ledger.userData.paint.redraw(Math.round(p * 60) / 60);
  // the glass is on the counter until Murat lifts it (8.6 s) and back after the shock
  const lifted = t > 8.75 && t < 16.0;
  glass.visible = !lifted; glassHalo.visible = !lifted;
  const br = 1 + .04 * Math.sin(t * 5.3);
  glass.material.color.setScalar(1.25 * br); glassHalo.material.opacity = .8 * br;
  bulbHalo.material.opacity = .85 + .05 * Math.sin(t * 3.1);

  let cam, focus;
  if (v === 'genis') { cam = { pos: [lerp(.35, .15, k), lerp(1.5, 1.38, k), lerp(4.8, 4.0, k)], look: [-.05, .98, -.9], fov: 32 }; focus = 4.4; }
  else if (v === 'defter' || v === 'borc') {
    const b = v === 'borc';
    cam = { pos: [lerp(b ? -.05 : -.3, b ? -.02 : -.22, k), lerp(b ? 1.08 : 1.42, b ? 1.0 : 1.22, k), lerp(b ? -.2 : .25, b ? -.28 : .05, k)],
      look: [b ? -.06 : -.22, .55, b ? -.62 : -.68], fov: b ? 28 : 31 };
    focus = Math.hypot(cam.pos[0] - cam.look[0], cam.pos[1] - .55, cam.pos[2] - cam.look[2]);
  }
  else if (v === 'skec') { cam = { pos: [lerp(.28, .34, k), 1.26, lerp(2.75, 2.5, k)], look: [lerp(.18, .22, k), .98, -.95], fov: 34 }; focus = 3.5; }
  else if (v === 'murat') { cam = { pos: [lerp(1.45, 1.36, k), 1.2, lerp(1.45, 1.2, k)], look: [1.05, 1.02, -.7], fov: 30 }; focus = 2.0; }
  else { cam = { pos: [lerp(-.42, -.52, k), 1.2, lerp(1.15, .95, k)], look: [-.72, 1.0, -1.3], fov: 30 }; focus = 2.3; }
  setCam(ctx.cam, cam);
  const close = v === 'defter' || v === 'borc';
  return { bg: '#07050a', focus, coc: close ? 10 : 7, range: close ? .5 : 2.0, nearK: 1.5, bloom: .7, bloomAt: .95, vignette: .55, vigSize: .95,
    sat: 1.04, contrast: 1.06, grain: .02, lift: [.008, .01, .022] };
}

export function overlay(g, tl, ctx, info) {
  if (info.v === 'genis') hangTag(g, 'KIŞLA KANTİNİ', 1560, 200, { w: 420, h: 130, ax: 1600, ay: -10, rot: .05 });
  if (info.v === 'skec') {
    nameLabel(g, 'Kantinci Ahmet Amca', 'VERESİYE DEFTERİ SAHİBİ', 120, 820, tl - .3, { side: 'left' });
    if (tl > 1.2) nameLabel(g, 'Kıdemli Er Murat', 'ŞAFAK: 1', 1330, 860, tl - 1.2, { side: 'right' });
  }
}

export const CUES = info => {
  if (info.v === 'genis') return [{ t: .1, k: 'parilti' }];
  if (info.v === 'defter') return [{ t: .3, k: 'kagit' }];
  if (info.v === 'skec') return [{ t: 1.3, k: 'cam' }];
  if (info.v === 'borc') return [{ t: 14.0 - info.t0, k: 'kalem', dur: 1.4 }];
  if (info.v === 'murat') return [{ t: .15, k: 'tik' }];
  return [];
};
