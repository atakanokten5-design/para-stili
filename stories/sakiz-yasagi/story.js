// sakiz-yasagi : "Sakız yasağı" (16:9, 30 fps, 96 s). Singapore 1991: someone sticks gum on a metro door sensor and the
// trains stop; the 5-billion-dollar MRT, Singapore's most expensive project, is held up by gum. From 3 January 1992 selling
// and importing gum is banned (chewing is not). Chapter 1: the idea of 1983 that Lee Kuan Yew had turned down as too harsh,
// the 1991 sabotage, the ban, his "try a banana" answer, then Wrigley in Chicago, Washington, and the 2004 US-Singapore free
// trade agreement that let therapeutic gum back into pharmacies. Loop: the last shot (e01) returns to the metro door of the
// opening and fades to dark; the first shot (a01) is that hand sticking the gum.
// Source of the topic: listelist.com, "35 eğlenceli bilgi", fact 32 (partly wrong: buying/chewing is not banned): KAYNAKLAR.md.
//
// Sets (shots/): metro (car, door, platform, viaduct, 1987 opening), harita (paper maps), masa (desk documents), dukkan
// (shop shelf, night street, pharmacy), gumruk (customs skit), bakanlik (offices 1983, interview, Washington corridor).
import * as THREE from 'three';
import { typeCard, chapterCard, typeTimes, loadFonts, ramp } from '/engine/src/kit.js';

export const NAME = 'sakiz_yasagi'; export const FPS = 30;
export const SHOTS = [
  // ---- hook: Singapore, 1991, night metro
  { id: 'a01', mod: 'metro', t0: 0.00, t1: 2.60, v: 'vagon' },
  { id: 'a02', mod: 'metro', t0: 2.60, t1: 6.00, v: 'kapi' },
  { id: 'a03', mod: 'metro', t0: 6.00, t1: 8.60, v: 'peron' },
  { id: 'a04', mod: 'metro', t0: 8.60, t1: 11.40, v: 'dis', in: 'whip' },
  { id: 'a05', mod: 'harita', t0: 11.40, t1: 14.20, v: 'ada', in: 'dive' },
  { id: 'k01', mod: 'kart', t0: 14.20, t1: 16.40, text: 'Durduran: bir sakız.', start: .06, yaz: 1.3 },
  { id: 'a06', mod: 'masa', t0: 16.40, t1: 20.40, v: 'gazete' },
  { id: 'a07', mod: 'dukkan', t0: 20.40, t1: 22.80, v: 'raf', in: 'whip' },
  // ---- skit at customs
  { id: 's01', mod: 'gumruk', t0: 22.80, t1: 27.60, v: 'skec', calm: .25 },
  { id: 's02', mod: 'gumruk', t0: 27.60, t1: 31.60, v: 'skec2', calm: .3 },
  { id: 'b01', mod: 'dukkan', t0: 31.60, t1: 36.00, v: 'sokak', in: 'whip' },
  { id: 'k02', mod: 'kart', t0: 36.00, t1: 38.40, text: 'Bir sakızın hikâyesi.', start: .08, yaz: 1.4, size: 104 },
  { id: 'b02', mod: 'masa', t0: 38.40, t1: 43.40, v: 'dosya' },
  { id: 'c00', mod: 'bolum', t0: 43.40, t1: 45.80, num: '1. BÖLÜM', title: 'Beş Milyarlık Kapı' },
  // ---- chapter 1
  { id: 'd01', mod: 'bakanlik', t0: 45.80, t1: 50.40, v: 'teklif' },
  { id: 'd02', mod: 'bakanlik', t0: 50.40, t1: 54.00, v: 'red' },
  { id: 'd03', mod: 'metro', t0: 54.00, t1: 56.60, v: 'acilis', in: 'whip' },
  { id: 'd04', mod: 'metro', t0: 56.60, t1: 59.40, v: 'sensor' },
  { id: 'd05', mod: 'masa', t0: 59.40, t1: 66.40, v: 'takvim', in: 'dive' },
  { id: 'd06', mod: 'bakanlik', t0: 66.40, t1: 68.80, v: 'roportaj' },
  { id: 'k03', mod: 'kart', t0: 68.80, t1: 72.40, text: 'Muz dene.', start: .9, yaz: .8 },
  { id: 'd07', mod: 'harita', t0: 72.40, t1: 76.40, v: 'okyanus', in: 'dive' },
  { id: 'd08', mod: 'bakanlik', t0: 76.40, t1: 79.00, v: 'koridor', in: 'whip' },
  { id: 'd09', mod: 'masa', t0: 79.00, t1: 86.40, v: 'imza' },
  { id: 'd10', mod: 'dukkan', t0: 86.40, t1: 91.00, v: 'eczane', in: 'whip' },
  // ---- the loop: the same car and door as the opening; the fade at the end hands over to a01
  { id: 'e01', mod: 'metro', t0: 91.00, t1: 96.00, v: 'son' },
];
export const DUR = 99.42;
// voice: [line id, start (s)]. Files are voice/satir/<id>.wav; who speaks (kim) and the PLANNED start of each line are in
// voice/satirlar.json. audio/ses.py fills this from the real takes.
export const LINES = [['L01a', 0.3], ['L01b', 2.961], ['L02', 6.527], ['L03', 9.127], ['L04', 11.927], ['L05', 14.959], ['L06', 19.159], ['L07', 21.31], ['K01', 24.25], ['K02', 26.05], ['K03a', 29.45], ['K03b', 30.45], ['L08', 33.05], ['L09', 37.25], ['L10', 41.154], ['D01', 47.154], ['D02', 52.114], ['D04', 55.728], ['D05', 58.497], ['D06', 61.453], ['D07', 68.453], ['D08', 71.486], ['D09', 74.886], ['D10', 79.545], ['D11', 82.145], ['D12', 89.618], ['D13', 94.419]];
// film time -> drawn time (audio/esnet.py: the lines at natural speed; the picture under a grown line is slowed)
export const ZAMAN = [[0.3, 0.3], [2.86, 2.499], [2.961, 2.6], [6.42, 5.893], [11.927, 11.4], [14.848, 14.09], [19.159, 18.4], [21.205, 20.294], [21.31, 20.4], [24.147, 23.097], [37.25, 36.2], [41.047, 39.893], [47.154, 46.0], [52.006, 50.492], [52.114, 50.6], [55.626, 53.898], [55.728, 54.0], [58.393, 56.496], [58.497, 56.6], [61.347, 59.295], [68.453, 66.4], [71.403, 68.917], [74.886, 72.4], [79.442, 76.297], [82.145, 79.0], [89.513, 86.295], [89.618, 86.4], [94.305, 90.886]];
export const CUES = [];
// quiet stretch for the master (s from, s to, dB): the chapter card
export const QUIET = [[43.4, 45.8, -7]];

const WHIP = .13;               // half length of a whip / dive (s): the reference's flowing transitions last .3-.4 s
const MODS = {}, GROUPS = {};
const DEFAULT_LOOK = { bg: '#000000', bloom: .6, bloomAt: .95, vignette: .5, vigSize: 1, grain: .02, coc: 0, sat: 1, contrast: 1 };

export async function setup(ctx) {
  await loadFonts();
  // --dikey (9:16) framing per shot: [pan, k]. pan moves the window centre by pan x 1920 (16:9 units), k is the zoom-out
  // (1.5 = 47 % of the width; 1.8 = 57 %, for two people far apart). Picked from a 16:9 contact sheet; shots not listed: [0, 1.5].
  const DIKEY = { a01: [.22], a02: [.05], a03: [.05, 1.6], a04: [.05], a05: [.1], a06: [.05, 1.9], a07: [.1], s01: [-.05, 1.8], s02: [-.06, 2.0], b01: [.02, 1.6], b02: [-.1, 1.6], d01: [-.02, 1.8], d02: [.08], d03: [.05, 1.6], d05: [.05], d06: [-.02, 1.8], d08: [-.05], d09: [-.05, 1.7], d10: [.05], e01: [.22] };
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
