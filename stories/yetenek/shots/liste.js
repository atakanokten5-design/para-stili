// liste.js : çavuşun panosu, yakın çekim (kahraman nesne). Her yeteneğin karşısında bir görev. Son satırın üstünde çavuşun başparmağı.
//   'liste'  L07 + L08: kamera panoya iner, L08'de satırlar sırayla sarıyla işaretlenir.
import { card, lerp, smoother, clamp01, ramp, rng } from '/engine/src/layer.js';
import { PAL, FONTS, glowTex, setCam } from '/engine/src/kit.js';

const WARM = '255,184,96';
let board, halo;
const HL = [43.4, 45.7];                     // satırların işaretlenmesi (mutlak sn)
const ROWS = [['RESİM', 'YEMEKHANE DUVARLARI'], ['ŞARKI', 'GECE NÖBET ANONSU'], ['BİLGİSAYAR', 'BÜTÜN YAZICILAR'], ['YOK', '']];
const ink = (g, w) => { g.lineWidth = w; g.strokeStyle = PAL.ink; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); };
const pool = (g, w, h, cx, cy, r, a, col = WARM) => {
  const gr = g.createRadialGradient(cx, cy, 0, cx, cy, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
};

function boardPaint(g, w, h, hl = 0) {
  g.clearRect(0, 0, w, h);
  g.beginPath(); g.roundRect(w * .02, h * .03, w * .96, h * .95, w * .04); g.fillStyle = '#8a5a30'; g.fill(); ink(g, w * .012);
  g.beginPath(); g.rect(w * .08, h * .09, w * .84, h * .85); g.fillStyle = '#fbf6e6'; g.fill(); ink(g, w * .006);
  g.strokeStyle = 'rgba(80,110,150,.25)'; g.lineWidth = h * .002; for (let y = h * .3; y < h * .92; y += h * .07) { g.beginPath(); g.moveTo(w * .1, y); g.lineTo(w * .9, y); g.stroke(); }
  g.beginPath(); g.roundRect(w * .34, 0, w * .32, h * .08, w * .02); g.fillStyle = '#9aa0a6'; g.fill(); ink(g, w * .008);
  g.textBaseline = 'middle'; g.textAlign = 'center'; g.fillStyle = '#a8231d'; g.font = `700 ${w * .075}px ${FONTS.ui}`;
  g.fillText('YETENEK  →  GÖREV', w / 2, h * .19);
  ROWS.forEach(([a, b], i) => {
    const y = h * (.34 + i * .155);
    const hk = clamp01(hl * 3 - i);
    if (hk > 0 && i < 3) { g.fillStyle = 'rgba(255,200,60,.6)'; g.fillRect(w * .1, y - h * .045, w * .8 * hk, h * .09); }
    g.fillStyle = '#1f2a4a'; g.textAlign = 'left'; g.font = `700 ${w * .068}px ${FONTS.ink}`; g.fillText(a, w * .13, y);
    g.fillText('→', w * .44, y);
    g.font = `700 ${w * (b.length > 14 ? .045 : .055)}px ${FONTS.ink}`; g.fillText(b, w * .52, y);
  });
  // başparmak: son satırın görevini kapatır
  const ty = h * (.34 + 3 * .155);
  g.beginPath(); g.ellipse(w * .7, ty + h * .02, w * .2, h * .06, -.12, 0, 7); g.fillStyle = '#e8c4a0'; g.fill(); ink(g, w * .01);
  g.beginPath(); g.ellipse(w * .6, ty + h * .005, w * .06, h * .03, -.12, 0, 7); g.fillStyle = '#f8ece0'; g.fill(); ink(g, w * .006);
  g.beginPath(); g.moveTo(w * .78, ty + h * .08); g.lineTo(w * .98, ty + h * .14); g.lineTo(w * .98, h); g.lineTo(w * .72, h); g.closePath(); g.fillStyle = '#f1dcc6'; g.fill(); ink(g, w * .01);
}

export async function setup(ctx, G) {
  // arkada çavuşun üniforması (bulanık), düğmeler
  card(G, 2.4, 1.8, (g, w, h) => {
    g.fillStyle = '#46462c'; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(w * .49, 0, w * .02, h);
    g.fillStyle = '#2a2a1a'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(w * .53, h * (.15 + i * .22), w * .012, 0, 7); g.fill(); }
    pool(g, w, h, w * .45, h * .4, w * .4, .3);
  }, { pos: [0, 1.1, -.45], px: 300, order: 1 });
  halo = card(G, 1.0, 1.0, (g, w, h) => glowTex(g, w, h, '255,200,120', .12), { pos: [0, 1.15, -.02], add: true, order: 4 });
  board = card(G, .5, .66, boardPaint, { pos: [0, 1.15, 0], rot: [0, 0, -.04], px: 2400, order: 5 });
}

const glide = x => .25 * x + .75 * smoother(x);
export function frame(tl, ctx, G, info) {
  const t = info.t, k = glide(clamp01(tl / info.dur));
  const hl = Math.round(smoother(ramp(t, ...HL)) * 60) / 60;
  if (board.userData.lastKey !== hl) { board.userData.lastKey = hl; board.userData.paint.redraw(hl); }
  halo.material.opacity = .5 + .06 * Math.sin(t * 4.1);
  const cam = { pos: [lerp(.06, .0, k), lerp(1.22, 1.16, k), lerp(.95, .72, k)], look: [lerp(.02, 0, k), lerp(1.2, 1.13, k), 0], fov: 36 };
  setCam(ctx.cam, cam);
  return { bg: '#060404', focus: Math.hypot(...cam.pos.map((x, i) => x - cam.look[i])), coc: 8, range: .35, nearK: 1.5, bloom: .55, bloomAt: 1.1,
    vignette: .6, vigSize: .9, sat: 1.05, contrast: 1.06, grain: .02 };
}

export const CUES = info => [{ t: .15, k: 'kagit' }, { t: +(HL[0] - info.t0).toFixed(2), k: 'kalem', dur: 1.6 }];
