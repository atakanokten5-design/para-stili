// postayla-bebek : "Postayla bebek" (16:9, 30 fps, 88.6 s). Ohio 1913: a couple mails their baby to the grandmother for
// 15 cents. Then May (Idaho 1914) rides the mail train with 53 cents of stamps on her coat. Chapter 1 explains the loophole
// (parcel post, 1 January 1913) and how it closed (the 1914 ban), and that children were mailed even after it (Edna, 1915).
// The film is a loop, like the sample film: the last shot (kapi) walks the same couple up to the post office door and fades
// to dark, and the first shot (a01) has them walk in through that door.
// Source of the topic: listelist.com, "35 eğlenceli bilgi", fact 21, which is wrong ("before 1913"): see KAYNAKLAR.md.
//
// Sets (shots/): postane (the post office counter), yol (country road, porch, farm, depot), tren (mail train), masa (desk
// documents), harita (paper map), kapi (the post office from outside, the last shot). One module serves many shots through variants (v).
import * as THREE from 'three';
import { typeCard, chapterCard, typeTimes, loadFonts, ramp } from '/engine/src/kit.js';

export const NAME = 'postayla_bebek'; export const FPS = 30;
export const SHOTS = [
  // ---- hook: Ohio, January 1913 (dark winter morning, one oil lamp)
  { id: 'a01', mod: 'postane', t0: 0.00, t1: 2.80, v: 'genis' },
  { id: 'a02', mod: 'postane', t0: 2.80, t1: 6.00, v: 'orta' },
  { id: 'k01', mod: 'kart', t0: 6.00, t1: 8.00, text: 'Kargo: bebek.', start: .05, yaz: 1.25 },
  { id: 'a03', mod: 'postane', t0: 8.00, t1: 12.40, v: 'terazi' },
  { id: 'a04', mod: 'postane', t0: 12.40, t1: 15.50, v: 'pul', calm: .3 },
  { id: 'a05', mod: 'yol', t0: 15.50, t1: 17.60, v: 'kis', in: 'whip' },
  { id: 'a06', mod: 'yol', t0: 17.60, t1: 19.30, v: 'teslim' },
  { id: 'k02', mod: 'kart', t0: 19.30, t1: 21.30, text: 'Son paket değildi.', start: .08, yaz: 1.35 },
  // ---- skit at the counter
  { id: 's01', mod: 'postane', t0: 21.30, t1: 25.40, v: 'skec', calm: .25 },
  { id: 's02', mod: 'postane', t0: 25.40, t1: 30.60, v: 'skec2', calm: .3 },
  // ---- Idaho, February 1914: May on the mail train
  { id: 'b01', mod: 'tren', t0: 30.60, t1: 32.60, v: 'dis', in: 'whip' },
  { id: 'b02', mod: 'tren', t0: 32.60, t1: 36.10, v: 'ic' },
  { id: 'b03', mod: 'tren', t0: 36.10, t1: 38.40, v: 'palto' },
  { id: 'k03', mod: 'kart', t0: 38.40, t1: 40.90, text: 'Bir boşluğun hikâyesi.', start: .08, yaz: 1.45, size: 104 },
  { id: 'b04', mod: 'masa', t0: 40.90, t1: 43.50, v: 'karar' },
  { id: 'c00', mod: 'bolum', t0: 43.50, t1: 45.70, num: '1. BÖLÜM', title: 'Koli Postası' },
  // ---- chapter 1 in daylight: the loophole
  { id: 'd01', mod: 'yol', t0: 45.70, t1: 48.20, v: 'ciftlik' },
  { id: 'd01b', mod: 'yol', t0: 48.20, t1: 50.50, v: 'posta_kutusu' },
  { id: 'd02', mod: 'yol', t0: 50.50, t1: 55.00, v: 'istasyon', in: 'whip' },
  { id: 'd03', mod: 'postane', t0: 55.00, t1: 58.50, v: 'gunduz', in: 'whip' },
  { id: 'd04', mod: 'postane', t0: 58.50, t1: 61.30, v: 'kural' },
  { id: 'd05', mod: 'masa', t0: 61.30, t1: 64.10, v: 'liste', in: 'dive' },
  { id: 'k04', mod: 'kart', t0: 64.10, t1: 66.10, text: 'Madde: yok.', start: .06, yaz: 1.1 },
  { id: 'd06', mod: 'postane', t0: 66.10, t1: 69.60, v: 'agirlik' },
  { id: 'd07', mod: 'yol', t0: 69.60, t1: 73.40, v: 'son' },
  { id: 'd08', mod: 'harita', t0: 73.40, t1: 79.20, in: 'dive' },
  { id: 'd09', mod: 'masa', t0: 79.20, t1: 81.20, v: 'yasak' },
  { id: 'k05', mod: 'kart', t0: 81.20, t1: 83.60, text: 'Yasaktı.', start: .08, yaz: .8 },
  // ---- the loop: back to the post office door of the opening; the fade at the end hands over to a01
  { id: 'e01', mod: 'kapi', t0: 83.60, t1: 88.60 },
];
export const DUR = 94.76;
// voice: [line id, start (s)]. Files are voice/satir/<id>.wav; who speaks (kim) and the PLANNED start of each line are in
// voice/satirlar.json. Empty until the user brings the voice (SKILL.md step 8); then copy the real starts here.
export const LINES = [['L01a', 0.3], ['L01b', 3.228], ['L02', 6.898], ['L03a', 9.098], ['L03b', 10.893], ['L04', 14.101], ['L05', 18.068], ['L06', 21.777], ['K01', 24.161], ['K02', 26.235], ['K03a', 28.135], ['K03b', 29.035], ['K04', 30.635], ['L07a', 33.435], ['L07b', 35.413], ['L08', 39.009], ['L09', 41.384], ['L10', 44.664], ['D01', 49.35], ['D02', 54.05], ['D03', 59.253], ['D04', 63.012], ['D05', 66.828], ['D06', 71.388], ['D07', 74.945], ['D08', 78.645], ['D09', 85.395], ['D10', 89.976]];
// film time -> drawn time (audio/esnet.py: the lines at natural speed; the picture under a grown line is slowed)
export const ZAMAN = [[0.3, 0.3], [3.13, 2.752], [3.228, 2.85], [6.799, 6.001], [9.098, 8.3], [10.787, 9.895], [10.893, 10.0], [14.023, 12.662], [14.101, 12.74], [17.989, 15.911], [18.068, 15.99], [21.697, 19.58], [21.777, 19.66], [24.075, 21.844], [24.161, 21.93], [26.161, 23.627], [33.435, 30.9], [35.301, 32.587], [35.413, 32.7], [38.903, 36.095], [39.009, 36.2], [41.267, 38.383], [41.384, 38.5], [44.584, 41.26], [44.664, 41.34], [46.964, 43.613], [54.05, 50.7], [59.135, 55.083], [59.253, 55.2], [62.895, 58.483], [63.012, 58.6], [66.747, 61.759], [71.388, 66.4], [74.837, 69.692], [78.645, 73.5], [85.284, 79.289], [85.395, 79.4], [88.946, 82.82], [89.976, 83.85], [94.144, 87.989]];
export const CUES = [];
// quiet stretch for the master (s from, s to, dB): the chapter card, the reference's only quiet place
export const QUIET = [[43.4, 45.7, -7]];

const WHIP = .13;               // half length of a whip / dive (s): the reference's flowing transitions last .3-.4 s
const MODS = {}, GROUPS = {};
const DEFAULT_LOOK = { bg: '#000000', bloom: .6, bloomAt: .95, vignette: .5, vigSize: 1, grain: .02, coc: 0, sat: 1, contrast: 1 };

export async function setup(ctx) {
  await loadFonts();
  // --dikey (9:16) framing per shot: [pan, k]. pan moves the window centre by pan x 1920 (16:9 units), k is the zoom-out
  // (1.5 = 47 % of the width; 1.8 = 57 %, for two people far apart). Picked from a 16:9 contact sheet; shots not listed: [0, 1.5].
  const DIKEY = { a01: [-.1, 1.8], a02: [0, 1.6], a03: [.1, 1.6], a05: [.05], s01: [-.02, 2.0], s02: [-.03, 2.0], b01: [.05], b02: [.12, 1.6], d01: [.1], d01b: [.1], d02: [-.05], d03: [-.05, 1.8], d04: [-.1], d05: [-.02], d06: [.05], d07: [-.03], d08: [-.1], d09: [.05, 1.8], e01: [-.05] };
  for (const s of SHOTS) if (DIKEY[s.id]) s.dikey = { pan: DIKEY[s.id][0], k: DIKEY[s.id][1] };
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
    look = { ...look, ...(m.frame(tl, ctx, GROUPS[s.mod], { ...s, t }) || {}) };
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
  if (s.mod === 'kart') return typeCard(g, s.text, tl, { start: s.start, dur: s.yaz, size: s.size ?? 112 });
  if (s.mod === 'bolum') return chapterCard(g, s.num, s.title, tl);
  const m = MODS[s.mod];
  if (m?.overlay) m.overlay(g, tl, ctx, { ...s, t });
}
