// _sablon : the smallest working story of the money-story style (16:9, 30 fps, 9.2 s). Copy this folder to start a new one:
//   stories/<new-name>/  ->  node render.mjs <new-name> --stills=1,4,6
// It is the sample film's story.js without its voice time map (zaman.js): shots, voice lines and cues all live on one timeline.
//
// Each shot is a module in shots/<mod>.js:
//   export async function setup(ctx, G)          build into the THREE.Group G (hidden unless the shot is on screen)
//   export function frame(tl, ctx, G, info)       set ctx.cam for local time tl (s from shot start), return a post look
//   export function overlay(g, tl, ctx, info)     optional 2D on top (1920 x 1080 space): labels, tags, captions
//   export const CUES = [{ t, k, v }]             optional sound cues, t relative to the shot start (see engine/audio/mix.py)
// info = { id, mod, t0, t1, dur, v (variant), t (absolute time), prev, next }
// Two shot kinds need no module: 'kart' (black typed card) and 'bolum' (chapter card).
import * as THREE from 'three';
import { typeCard, chapterCard, typeTimes, loadFonts, ramp, FONTS, PAL } from '/engine/src/kit.js';

export const NAME = 'ilk-gun-asci-kaynak'; export const FPS = 30;
// İlk Gün, Bölüm 2: Aşçı. Satır zamanları gerçek ElevenLabs seslerine göre (voice/satir/*.wav).
export const SHOTS = [
  { id: 'a01', mod: 'mutfak', t0: 0.00, t1: 3.95, v: 'seker' },
  { id: 'k01', mod: 'kart', t0: 3.95, t1: 6.05, text: 'Tuz yerine: şeker.', start: .1, yaz: 1.1, size: 80 },
  { id: 'a02', mod: 'mutfak', t0: 6.05, t1: 9.10, v: 'genis' },
  { id: 'a03', mod: 'mutfak', t0: 9.10, t1: 11.75, v: 'ray', in: 'whip' },
  { id: 'a04', mod: 'yakin', t0: 11.75, t1: 15.15, v: 'masa4', in: 'dive' },
  { id: 's01', mod: 'mutfak', t0: 15.15, t1: 19.35, v: 'ikili' },
  { id: 's02', mod: 'mutfak', t0: 19.35, t1: 24.95, v: 'ferhat', in: 'whip' },
  { id: 's03', mod: 'mutfak', t0: 24.95, t1: 28.40, v: 'atakan', in: 'whip' },
  { id: 's04', mod: 'mutfak', t0: 28.40, t1: 33.05, v: 'tuz' },
  { id: 's05', mod: 'mutfak', t0: 33.05, t1: 39.65, v: 'garson' },
  { id: 's06', mod: 'mutfak', t0: 39.65, t1: 43.25, v: 'tuz3' },
  { id: 'e01', mod: 'yakin', t0: 43.25, t1: 48.80, v: 'sogan', in: 'whip' },
  { id: 'e02', mod: 'mutfak', t0: 48.80, t1: 52.15, v: 'okudu', in: 'whip' },
  { id: 'e03', mod: 'yakin', t0: 52.15, t1: 57.05, v: 'not', in: 'dive' },
  { id: 'e04', mod: 'salon', t0: 57.05, t1: 62.30, v: 'kiz', in: 'whip' },
  { id: 'f01', mod: 'mutfak', t0: 62.30, t1: 66.65, v: 'donus', in: 'whip' },
  { id: 'f02', mod: 'yakin', t0: 66.65, t1: 70.15, v: 'patron', in: 'dive' },
  { id: 'f03', mod: 'mutfak', t0: 70.15, t1: 74.25, v: 'final' },
  { id: 'd01', mod: 'mutfak', t0: 74.25, t1: 77.20, v: 'dongu', in: 'whip', loop: true },   // döngü: son kare = ilk kare (a01, t 0)
];
export const DUR = 77.2;   // tam 2316 kare; d01 filmin başına dikişsiz bağlanır
// voice: [line id, start (s)]. Files are voice/satir/<id>.wav; who speaks (kim) is in voice/satirlar.json.
export const LINES = [['L01', 0.30], ['L02', 6.15], ['L03', 11.75], ['L04', 15.15], ['F01', 19.35], ['L05', 24.95], ['L06', 28.40],
  ['L07', 33.05], ['F02', 37.20], ['L08', 39.65], ['L09', 43.25], ['L10', 48.80], ['L11', 52.15], ['L12', 57.05], ['L13', 62.30],
  ['G01', 66.65], ['G02', 70.15], ['L15', 74.50]];
export const CUES = [];
export const QUIET = [];

const WHIP = .13;               // half length of a whip / dive (s): the reference's flowing transitions last .3-.4 s
const MODS = {}, GROUPS = {};
const DEFAULT_LOOK = { bg: '#000000', bloom: .6, bloomAt: .95, vignette: .5, vigSize: 1, grain: .02, coc: 0, sat: 1, contrast: 1 };

export async function setup(ctx) {
  await loadFonts();
  for (let i = 0; i < SHOTS.length; i++) { SHOTS[i].dur = SHOTS[i].t1 - SHOTS[i].t0; SHOTS[i].prev = SHOTS[i - 1]?.id; SHOTS[i].next = SHOTS[i + 1]?.id; }
  for (const s of SHOTS) {
    if (s.mod === 'kart' || s.mod === 'bolum' || MODS[s.mod]) continue;
    const m = await import(`./shots/${s.mod}.js`);
    const G = new THREE.Group(); G.visible = false; ctx.scene.add(G);
    await m.setup(ctx, G);
    MODS[s.mod] = m; GROUPS[s.mod] = G;
  }
  // sound cues: module cues (relative to each of its shots) + typing ticks + transition swooshes
  for (const s of SHOTS) {
    const m = MODS[s.mod];
    if (m?.CUES) for (const c of (typeof m.CUES === 'function' ? m.CUES(s) : m.CUES)) if (c.v == null || c.v === s.v) CUES.push({ ...c, t: +(s.t0 + c.t).toFixed(3), shot: s.id });
    if (s.mod === 'kart') for (const tt of typeTimes(s.text, { start: s.start, dur: s.yaz })) CUES.push({ t: +(s.t0 + tt).toFixed(3), k: 'yazi', shot: s.id });
    if (s.mod === 'kart' && s.text2) for (const tt of typeTimes(s.text2, { start: s.start + s.yaz + .15, dur: s.yaz2 })) CUES.push({ t: +(s.t0 + tt).toFixed(3), k: 'yazi', shot: s.id });
    if (s.mod === 'kart' || s.mod === 'bolum') CUES.push({ t: s.t0, k: s.mod === 'bolum' ? 'bolum' : 'kart', shot: s.id });
    if (s.in) CUES.push({ t: +(s.t0 - WHIP).toFixed(3), k: s.in, shot: s.id });
  }
  CUES.sort((a, b) => a.t - b.t);
}

const shotAt = t => { let i = 0; while (i + 1 < SHOTS.length && SHOTS[i + 1].t0 <= t) i++; return SHOTS[i]; };

export function frame(t, ctx) {
  const s = shotAt(t), tl = t - s.t0;
  for (const k in GROUPS) GROUPS[k].visible = (k === s.mod);
  let look = { ...DEFAULT_LOOK };
  const m = MODS[s.mod];
  if (m) {
    // calm: scale the shot's camera move about its mid-shot pose (1 = as built, .12-.25 = a slow creep that the
    // measurement counts as "still", like the reference's still camera)
    let ref = null;
    if (s.calm != null) {
      m.frame(s.dur / 2, ctx, GROUPS[s.mod], { ...s, t: s.t0 + s.dur / 2 });
      ref = { p: ctx.cam.position.clone(), q: ctx.cam.quaternion.clone(), f: ctx.cam.fov };
    }
    look = { ...look, ...(m.frame(tl, ctx, GROUPS[s.mod], { ...s, t: s.loop ? t - DUR : t }) || {}) };
    if (ref) {
      const c = ctx.cam, k = s.calm;
      c.position.lerpVectors(ref.p, c.position.clone(), k);
      c.quaternion.copy(ref.q.clone().slerp(c.quaternion, k));
      c.fov = ref.f + (c.fov - ref.f) * k;
    }
  }
  // flowing transitions into the next shot (out) or from the previous one (in)
  const nx = SHOTS[SHOTS.indexOf(s) + 1];
  const tr = (kind, k, dir) => {
    const e = k * k, px = 1100 * k;
    if (kind === 'whip') { look.shift = [dir * e * .45, 0]; look.smear = [px, 0]; }
    if (kind === 'dive') { look.shift = [0, -dir * e * .45]; look.smear = [0, px]; }
  };
  if (nx?.in && t > nx.t0 - WHIP) tr(nx.in, ramp(t, nx.t0 - WHIP, nx.t0), 1);
  if (s.in && tl < WHIP) tr(s.in, 1 - ramp(tl, 0, WHIP), -1);
  // the measured finish of the sample film, applied over every shot: a third of the built vignette, fine grain,
  // 60 % of the lens blur, 80 % saturation (olcumler/README.md, section 10)
  look.vignette = (look.vignette ?? .5) * .35; look.grain = Math.min(look.grain ?? .009, .009);
  look.coc = (look.coc ?? 0) * .6; look.sat = (look.sat ?? 1) * .8;
  return look;
}

export function overlay(g, t, ctx, look) {
  const s = shotAt(t), tl = t - s.t0;
  if (s.mod === 'kart' && s.text2) {
    typeCard(g, s.text, tl, { start: s.start, dur: s.yaz, size: s.size, y: 470 });
    const n = Math.round(Math.min(1, Math.max(0, (tl - s.start - s.yaz - .15) / s.yaz2)) * s.text2.length);
    g.font = `700 ${s.size}px ${FONTS.card}`; g.textBaseline = 'middle'; g.textAlign = 'left';
    const w = g.measureText(s.text2).width; g.fillStyle = PAL.amber; g.fillText(s.text2.slice(0, n), 960 - w / 2, 610);
    return;
  }
  if (s.mod === 'kart') return typeCard(g, s.text, tl, { start: s.start, dur: s.yaz, size: s.size ?? 112 });
  if (s.mod === 'bolum') return chapterCard(g, s.num, s.title, tl);
  const m = MODS[s.mod];
  if (m?.overlay) m.overlay(g, tl, ctx, { ...s, t: s.loop ? t - DUR : t });
  if (s.id === 'f03') ctaBanner(g, tl);
}

// yorum çağrısı: döngülü sonda sesli soru yok, final planının üstünde yazı olarak durur
function ctaBanner(g, tl) {
  const a = Math.min(1, Math.max(0, (tl - .5) / .35));
  if (a <= 0) return;
  // dikey pencerede (main.js __VIEW) iki satır, pencerenin ortasında
  const V = globalThis.__VIEW || { x0: 0, x1: 1920, y0: 0, y1: 1080 }, cx = (V.x0 + V.x1) / 2;
  const rows = ['Sıradaki meslek ne olsun?', 'Yorumlara yaz!'];
  g.save(); g.globalAlpha = a;
  g.font = `700 54px ${FONTS.card}`; g.textBaseline = 'middle'; g.textAlign = 'center';
  const w = Math.max(...rows.map(r => g.measureText(r).width)) + 70, y = V.y0 + (V.y1 - V.y0) * .17 - (1 - a) * 20;
  g.fillStyle = 'rgba(12,8,6,.85)'; g.beginPath(); g.roundRect(cx - w / 2, y - 62, w, 150, 40); g.fill();
  g.lineWidth = 4; g.strokeStyle = PAL.amber; g.stroke();
  g.fillStyle = PAL.amber; rows.forEach((r, i) => g.fillText(r, cx, y + i * 64 - 18));
  g.restore();
}
