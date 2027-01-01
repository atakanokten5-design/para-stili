// Shot plan for "Şafak Sayar: Tıraş" — timed to voice.mp3 (45.06 s, 30 fps, ElevenLabs word times). Loops: the last frame is the hook frame.
// 0-67 anlatıcı "Askerde tıraş ne zaman olunur?" | 68-307 "Sabah içtimadan önce lavabo sırası koridora taşar, sıcak su da ilk beş kişiye yeter. Murat bu yüzden bir plan yaptı."
// 308-452 Murat "Akşamdan tıraş olursam, sabah herkes sıradayken ben uyurum. Dahice." | 455-685 "Kemal bir şey demedi. Sabah erkenden kalktı, soğuk suyla sıraya girdi. İçtimada Çavuş tek tek yüzlere baktı."
// 686-767 Çavuş "Kemal, tamam. Murat! Bu ne?" | 771-850 Murat "Dün akşam oldum komutanım. Gece uzamış." | 853-1009 Çavuş "Demek sakalın gece çalışıyor. O zaman bu gece sen de onunla beraber nöbet tut."
// 1012-1232 "Murat sabaha kadar nöbet tuttu. Lavabo sırasında ilk o vardı. Gözleri kapanıyordu ama yüzü pırıl pırıldı." | 1236-1327 Murat "Kemal... askerde tıraş ne zaman olunur?" | 1330-1351 Kemal "Sabah."
export const FPS = 30, TOTAL = 1352, DECK = 0;
export const SHOTS = [
  { id: 'hook', a: 0, b: 67, light: 'dawn' },
  { id: 'lavq', a: 68, b: 247, light: 'in' },
  { id: 'plan', a: 248, b: 307, light: 'night' },
  { id: 'aksam', a: 308, b: 454, light: 'inNight' },
  { id: 'kemal1', a: 455, b: 547, light: 'early' },
  { id: 'kemal2', a: 548, b: 605, light: 'inCold' },
  { id: 'inspect', a: 606, b: 685, light: 'dawn' },
  { id: 'cavus1', a: 686, b: 770, light: 'dawn' },
  { id: 'murat', a: 771, b: 852, light: 'dawn' },
  { id: 'cavus2', a: 853, b: 1011, light: 'dawn' },
  { id: 'nobet', a: 1012, b: 1080, light: 'nightOut' },
  { id: 'ilk', a: 1081, b: 1145, light: 'inCold' },
  { id: 'piril', a: 1146, b: 1235, light: 'in' },
  { id: 'final', a: 1236, b: 1351, light: 'dawn' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / (b - a));
const wrap = (x, m) => ((x % m) + m) % m;

// ---------- lights ----------
const NOSKY = { skyTop: '#d8d2c4', skyHor: '#d8d2c4', fog: '#d8d2c4', fogNear: 200, fogFar: 900, noClouds: true };
export const LIGHTS = {
  dawn: { az: 20, el: 16, sky: '#d9c8e0', ground: '#8a7a68', hemi: 1.15, sun: '#ffd8a8', sunI: 2.6, fog: '#f0c8a8', fogNear: 60, fogFar: 700,
    skyTop: '#6f8fd0', skyHor: '#ffcaa0', sunDisc: '#fff0c8', sunSize: 0.003, sat: 1.1, vig: 0.22, shadowExt: 14 },
  in: { az: 70, el: 72, sky: '#fff4e4', ground: '#b8ae9c', hemi: 1.45, sun: '#fff0dc', sunI: 1.5, sat: 1.06, vig: 0.24, shadowExt: 10, ...NOSKY },
  inCold: { az: 70, el: 72, sky: '#d8e4f4', ground: '#9aa4b0', hemi: 1.35, sun: '#e4eefc', sunI: 1.3, sat: 1.02, vig: 0.26, shadowExt: 10, gain: '#eef4ff', ...NOSKY },
  inNight: { az: 70, el: 74, sky: '#f0d8b0', ground: '#6a5a48', hemi: 0.95, sun: '#ffd49a', sunI: 1.2, sat: 1.08, vig: 0.34, shadowExt: 10, gain: '#fff0dc', ...NOSKY },
  night: { az: 70, el: 74, sky: '#5a6a9a', ground: '#2a2a38', hemi: 0.75, sun: '#9fb2ff', sunI: 0.35, sat: 1.05, vig: 0.36, shadowExt: 10, lampK: 9, win: '#1a2444', ...NOSKY },
  early: { az: 70, el: 74, sky: '#6f7fa8', ground: '#3a3a48', hemi: 0.8, sun: '#b8c8ff', sunI: 0.5, sat: 1.0, vig: 0.34, shadowExt: 10, lampK: 5, win: '#5a6ea8', ...NOSKY },
  nightOut: { az: 200, el: 40, sky: '#4a5a8a', ground: '#22242e', hemi: 0.75, sun: '#9fb2ff', sunI: 0.6, fog: '#1c2440', fogNear: 20, fogFar: 160,
    skyTop: '#0b1230', skyHor: '#26365e', sat: 1.0, vig: 0.36, shadowExt: 12, lampN: 4, noClouds: true },
};
export const lightFor = (S) => LIGHTS[S.light];

// ---------- places ----------
const LAVX = 100, KOGX = 200, NOBX = 300;
const LINE = -2.6;                                    // parade line z
const KEM = [-1.15, DECK, LINE], MUR = [0, DECK, LINE];
const CAV = [0.9, DECK, -1.65];                        // Çavuş standing in front of Murat
const ERS = [['erC', 24, -2.35], ['erA', 21, 1.3], ['erB', 22, 2.5], ['erA', 25, -3.5], ['erB', 26, 3.7]];

// ---------- cameras ----------
const HOOK0 = { pos: [0.62, 1.62, 1.55], look: [0.5, 1.5, -2.4], fov: 40 };
const CAMS = {
  hook: [
    { f: 0, ...HOOK0 },
    { f: 67, pos: [0.55, 1.6, 1.05], look: [0.45, 1.52, -2.4], fov: 36 },
  ],
  lavq: [
    { f: 68, pos: [LAVX - 5.6, 1.8, 3.3], look: [LAVX + 1, 1.2, -2.2], fov: 56 },
    { f: 190, pos: [LAVX - 1.2, 1.72, 3.2], look: [LAVX + 4.5, 1.2, -1.0], fov: 52 },
    { f: 247, pos: [LAVX + 0.2, 1.68, 3.0], look: [LAVX + 6, 1.2, -0.2], fov: 48 },
  ],
  plan: [
    { f: 248, pos: [KOGX - 0.9, 1.6, 2.2], look: [KOGX - 1.9, 1.55, -2], fov: 44 },
    { f: 307, pos: [KOGX - 1.1, 1.62, 1.5], look: [KOGX - 1.9, 1.6, -2], fov: 40 },
  ],
  aksam: [
    { f: 308, pos: [LAVX + 0.05, 1.62, -3.28], look: [LAVX - 0.05, 1.45, 2], fov: 50 },
    { f: 454, pos: [LAVX + 0.05, 1.6, -3.28], look: [LAVX - 0.05, 1.5, 2], fov: 42 },
  ],
  kemal1: [
    { f: 455, pos: [KOGX + 0.4, 1.55, 2.8], look: [KOGX + 0.1, 1.05, -2.2], fov: 54 },
    { f: 547, pos: [KOGX + 0.6, 1.6, 2.3], look: [KOGX + 0.4, 1.15, -2.2], fov: 50 },
  ],
  kemal2: [
    { f: 548, pos: [LAVX - 3.95, 1.62, -3.28], look: [LAVX - 4.0, 1.45, 2], fov: 50 },
    { f: 605, pos: [LAVX - 3.95, 1.6, -3.28], look: [LAVX - 4.0, 1.48, 2], fov: 44 },
  ],
  inspect: [
    { f: 606, pos: [-4.2, 1.8, 3.4], look: [-1.4, 1.35, -2.4], fov: 46 },
    { f: 685, pos: [-2.6, 1.7, 2.2], look: [-0.9, 1.45, -2.4], fov: 40 },
  ],
  cavus1: [
    { f: 686, pos: [-0.55, 1.6, 1.1], look: [-0.6, 1.5, -2.4], fov: 40 },
    { f: 726, pos: [-0.5, 1.6, 1.0], look: [-0.55, 1.5, -2.4], fov: 39 },
    { f: 734, pos: [0.3, 1.6, 0.9], look: [0.25, 1.5, -2.4], fov: 36 },
    { f: 770, pos: [0.3, 1.58, 0.6], look: [0.2, 1.5, -2.4], fov: 32 },
  ],
  murat: [
    { f: 771, pos: [-0.15, 1.55, 0.2], look: [0.0, 1.52, -2.6], fov: 34 },
    { f: 852, pos: [-0.15, 1.55, -0.2], look: [0.0, 1.52, -2.6], fov: 30 },
  ],
  cavus2: [
    { f: 853, pos: [2.6, 1.55, 0.8], look: [0.6, 1.55, -2.2], fov: 40 },
    { f: 980, pos: [2.2, 1.55, 0.4], look: [0.5, 1.55, -2.2], fov: 38 },
    { f: 1011, pos: [1.9, 1.55, 0.1], look: [0.4, 1.55, -2.2], fov: 34 },
  ],
  nobet: [
    { f: 1012, pos: [NOBX + 1.2, 1.7, 3.6], look: [NOBX - 0.4, 1.35, -2.0], fov: 46 },
    { f: 1080, pos: [NOBX + 0.8, 1.65, 2.4], look: [NOBX - 0.4, 1.4, -2.0], fov: 42 },
  ],
  ilk: [
    { f: 1081, pos: [LAVX - 1.4, 1.75, 3.0], look: [LAVX - 3.6, 1.3, -2.4], fov: 48 },
    { f: 1145, pos: [LAVX - 2.0, 1.7, 2.2], look: [LAVX - 3.8, 1.35, -2.4], fov: 44 },
  ],
  piril: [
    { f: 1146, pos: [LAVX - 3.95, 1.6, -3.28], look: [LAVX - 4.0, 1.45, 2], fov: 46 },
    { f: 1235, pos: [LAVX - 3.95, 1.58, -3.28], look: [LAVX - 4.0, 1.5, 2], fov: 38 },
  ],
  final: [
    { f: 1236, pos: [-0.5, 1.65, 2.6], look: [-0.55, 1.45, -2.4], fov: 42 },
    { f: 1300, pos: [-0.2, 1.64, 2.0], look: [-0.15, 1.48, -2.4], fov: 40 },
    { f: 1351, ...HOOK0 },
  ],
};
const KICKS = [{ f: 729, a: 0.02 }, { f: 986, a: 0.015 }];
export const camAt = (f) => {
  const S = shotAt(f), K = CAMS[S.id];
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const t = smooth((f - K[i].f) / (K[i + 1].f - K[i].f)), a = K[i], b = K[i + 1];
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  for (const k of KICKS) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 3, c.look[2] + s * 2]; c.roll = (c.roll || 0) + s * 20; } }
  c.flash = 0;
  const at = { lavq: [LAVX + 1, 0, -1.5], aksam: [LAVX, 0, -2.5], kemal2: [LAVX - 4, 0, -2.5], ilk: [LAVX - 3, 0, -2], piril: [LAVX - 4, 0, -2.5],
    plan: [KOGX - 1.5, 0, -1.8], kemal1: [KOGX, 0, -2], nobet: [NOBX, 0, -2] }[S.id];
  c.shadowAt = at || [0, 0, -2.2];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const face = (p) => [p[0], p[1] + 1.5, p[2]];
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  switch (S.id) {
    case 'hook': case 'final': return { focus: dist(C.pos, face(f < 1300 && S.id === 'final' ? [-0.6, 0, LINE] : MUR)), cinf: 7 };
    case 'lavq': return { focus: dist(C.pos, [LAVX + 1.5, 1.4, -1.0]), cinf: 4 };
    case 'plan': return { focus: dist(C.pos, face([KOGX - 1.9, 0, -1.5])), cinf: 8 };
    case 'aksam': return { focus: dist(C.pos, face([LAVX, 0, -0.95])), cinf: 9 };
    case 'kemal1': return { focus: dist(C.pos, face([KOGX + 0.6, 0, -1.4])), cinf: 6 };
    case 'kemal2': case 'piril': return { focus: dist(C.pos, face([LAVX - 4, 0, -0.95])), cinf: 9 };
    case 'inspect': return { focus: dist(C.pos, face([-1.2, 0, -1.8])), cinf: 6 };
    case 'cavus1': return { focus: dist(C.pos, face(f < 730 ? KEM : MUR)), cinf: 8 };
    case 'murat': return { focus: dist(C.pos, face(MUR)), cinf: 10 };
    case 'cavus2': return { focus: dist(C.pos, face(CAV)), cinf: 8 };
    case 'nobet': return { focus: dist(C.pos, face([NOBX - 0.4, 0, -2.0])), cinf: 6 };
    case 'ilk': return { focus: dist(C.pos, face([LAVX - 4, 0, -2.4])), cinf: 6 };
  }
  return { focus: 10, cinf: 0 };
};

export const worldAt = () => ({});

// ---------- actors (2D cards) ----------
const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;
const R = (T, who, o, pos, extra = {}) => ({ key: who + JSON.stringify(o), draw: (p) => T.romanFront(p, who, o), x: pos[0], y: pos[1], z: pos[2], ...extra });
const walk = (f, a, b, p0, p1) => { const t = ramp(f, a, b); return [lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t), lerp(p0[2], p1[2], t)]; };
const stepAt = (f, a, b) => (f > a && f < b ? q(((f - a) % 16) / 16) : 0);
// talking: mouth flaps while a line plays (frames a..b)
const talk = (f, a, b, open = 'shock', shut = 'neutral') => (f >= a && f <= b && Math.floor(f / 3) % 2 === 0 ? open : shut);

// the parade line; Murat and Kemal in the middle, extras either side
const paradeLine = (f, T, out, m = {}, k = {}) => {
  out.push(R(T, 'kemal', { seed: 11, expr: 'neutral', L: 'hang', R: 'hang', look: 0, blink: blinkAt(f, 11), ...k }, KEM));
  out.push(R(T, 'murat', { seed: 3, expr: 'neutral', L: 'hang', R: 'hang', look: 0, blink: blinkAt(f, 3), ...m }, MUR));
  for (const [who, seed, x] of ERS) out.push(R(T, who, { seed, expr: 'neutral', L: 'hang', R: 'hang', blink: blinkAt(f, seed) }, [x, DECK, LINE - 0.05 * (seed % 3)]));
};
// the hook tableau (also the final frames): Çavuş leans in on Murat
const HOOKCAV = { seed: 7, expr: 'stern', L: 'hip', R: 'hang', look: -0.8, facing: -1, tilt: -4 };

export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  switch (S.id) {
    case 'hook': {
      paradeLine(f, T, out, { expr: 'nervous', look: 0.7, facing: 1, stubble: 1, blink: 0 }, { look: 0.5 });
      out.push(R(T, 'cavus', { ...HOOKCAV, blink: blinkAt(f, 7) }, CAV));
      break;
    }
    case 'final': {
      const ask = f >= 1236 && f <= 1327, ans = f >= 1330;
      paradeLine(f, T, out,
        { expr: ans ? 'nervous' : ask ? talk(f, 1236, 1327, 'shock', 'dazed') : 'dazed', look: ans ? 0.7 : -0.7, facing: ans ? 1 : -1, blink: ans ? 0 : blinkAt(f, 3), headTilt: ask ? -5 : 0 },
        { expr: ans ? talk(f, 1330, 1350, 'smile', 'neutral') : 'neutral', look: ask ? 0.5 : 0, facing: ask ? 1 : 0 });
      const cp = walk(f, 1290, 1346, [4.6, DECK, -1.65], CAV);
      out.push(R(T, 'cavus', { ...HOOKCAV, step: stepAt(f, 1290, 1346), tilt: f >= 1346 ? -4 : 0, blink: blinkAt(f, 7) }, cp));
      break;
    }
    case 'lavq': {
      for (let i = 0; i < 5; i++) out.push(R(T, ['erA', 'erB', 'erC', 'erA', 'erB'][i], { seed: 30 + i, expr: 'smile_closed', L: 'cheek', R: 'hang', holdL: undefined, blink: blinkAt(f, 30 + i) }, [LAVX - 4 + i * 2, DECK, -2.45]));
      const Q = [['murat', 3], ['erC', 41], ['kemal', 11], ['erA', 42], ['erB', 43], ['erC', 44], ['erA', 45], ['erB', 46]];
      Q.forEach(([who, seed], i) => {
        const x = LAVX - 3 + i * 1.25 + (i > 5 ? 1.5 : 0), z = i > 5 ? 0.25 : -0.9;
        out.push(R(T, who, { seed, expr: i > 2 ? 'nervous' : 'neutral', L: 'cross', R: 'cross', holdR: 'towel', blink: blinkAt(f, seed), look: i === 0 ? -0.4 : 0 }, [x, DECK, z]));
      });
      break;
    }
    case 'plan': {
      const idea = f > 270;
      out.push(R(T, 'murat', { seed: 3, expr: idea ? 'grin' : 'dazed', L: 'hang', R: idea ? 'point' : 'cheek', look: 0.3, blink: idea ? 0 : blinkAt(f, 3) }, [KOGX - 1.9, DECK, -1.5]));
      out.push(R(T, 'kemal', { seed: 11, expr: 'neutral', L: 'hang', R: 'hang', look: 0.6, facing: 1, blink: blinkAt(f, 11) }, [KOGX - 4.3, DECK, -1.7], { s: 0.98 }));
      break;
    }
    case 'aksam': {
      const dah = f >= 424;
      out.push(R(T, 'murat', { seed: 3, expr: dah ? 'grin' : talk(f, 308, 420, 'smile', 'smug'), L: 'hang', R: 'cheek', holdR: 'razor', foam: 1, look: -0.1, blink: dah ? 0 : blinkAt(f, 3), headTilt: -6 }, [LAVX, DECK, -0.95]));
      break;
    }
    case 'kemal1': {
      out.push(R(T, 'murat', { seed: 3, expr: 'snore', L: 'hang', R: 'hang', blink: 1 }, [KOGX - 0.35, 0.86, -2.55], { roll: Math.PI / 2, s: 0.8, blob: false, shadow: false, ground: 0.86 }));
      const up = f > 500;
      out.push(R(T, 'kemal', { seed: 11, expr: up ? 'neutral' : 'dazed', L: up ? 'hang' : 'up', R: 'hang', holdR: up ? 'towel' : undefined, look: -0.4, blink: blinkAt(f, 11), step: stepAt(f, 515, 547) },
        walk(f, 515, 560, [KOGX + 0.7, DECK, -1.4], [KOGX + 1.2, DECK, -1.1])));
      break;
    }
    case 'kemal2': {
      out.push(R(T, 'kemal', { seed: 11, expr: f > 570 ? 'pained' : 'neutral', L: 'cross', R: 'cross', look: 0, blink: blinkAt(f, 11), bob: q(0.006 * Math.sin(f * 2.2), 3) }, [LAVX - 4, DECK, -0.95]));
      out.push(R(T, 'erA', { seed: 42, expr: 'dazed', L: 'hang', R: 'hang', holdR: 'towel', blink: 1 }, [LAVX - 2.6, DECK, 1.6], { s: 0.98 }));
      break;
    }
    case 'inspect': {
      paradeLine(f, T, out, { stubble: 1, expr: 'nervous', look: -0.6, facing: -1 }, { look: -0.3 });
      const cp = walk(f, 606, 676, [-4.6, DECK, -1.7], [-1.1, DECK, -1.7]);
      out.push(R(T, 'cavus', { seed: 7, expr: 'stern', L: 'hip', R: 'hang', look: 0.7, facing: 1, step: stepAt(f, 606, 676), blink: blinkAt(f, 7) }, cp));
      break;
    }
    case 'cavus1': {
      const mur = f >= 729;
      paradeLine(f, T, out, { stubble: 1, expr: mur ? 'shock' : 'nervous', look: mur ? 0.7 : -0.5, facing: mur ? 1 : -1, blink: mur ? 0 : blinkAt(f, 3) }, { look: mur ? 0.4 : 0.6 });
      const cp = mur ? walk(f, 729, 745, [-0.3, DECK, -1.7], CAV) : [-0.3, DECK, -1.7];
      out.push(R(T, 'cavus', { seed: 7, expr: talk(f, 686, 767, 'shock', mur ? 'stern' : 'neutral'), L: 'hip', R: mur ? 'point' : 'hang', look: mur ? -0.8 : -0.7, facing: -1, step: stepAt(f, 729, 745), blink: blinkAt(f, 7) }, cp));
      break;
    }
    case 'murat': {
      paradeLine(f, T, out, { stubble: 1, expr: talk(f, 771, 850, 'smile', 'nervous'), L: 'hang', R: 'cheek', look: 0.6, facing: 1, blink: blinkAt(f, 3), blush: 0.6 }, { look: 0.4 });
      out.push(R(T, 'cavus', { ...HOOKCAV, blink: blinkAt(f, 7) }, CAV));
      break;
    }
    case 'cavus2': {
      const tut = f >= 983;
      paradeLine(f, T, out, { stubble: 1, expr: tut ? 'shock' : 'nervous', look: 0.7, facing: 1, blink: tut ? 0 : blinkAt(f, 3) }, { look: 0.3, expr: f > 995 ? 'smile_closed' : 'neutral' });
      out.push(R(T, 'cavus', { seed: 7, expr: talk(f, 853, 1009, tut ? 'grin' : 'shock', tut ? 'smug' : 'stern'), L: 'hip', R: tut ? 'point' : 'hang', look: -0.8, facing: -1, blink: blinkAt(f, 7) }, CAV));
      break;
    }
    case 'nobet': {
      out.push(R(T, 'murat', { seed: 3, expr: 'dazed', L: 'cross', R: 'cross', holdR: 'cup', look: 0, blink: blinkAt(f * 0.5, 3) ? 1 : 0.5, stubble: 0.5, bob: q(0.004 * Math.sin(f * 2.4), 3) }, [NOBX - 0.4, 0.1, -2.1], { ground: 0.1 }));
      break;
    }
    case 'ilk': {
      out.push(R(T, 'murat', { seed: 3, expr: 'dazed', L: 'hang', R: 'hang', holdR: 'towel', blink: 0.5, look: 0 }, [LAVX - 4, DECK, -2.45]));
      const Q = [['erA', 41], ['kemal', 11], ['erB', 43], ['erC', 44], ['erA', 45]];
      Q.forEach(([who, seed], i) => out.push(R(T, who, { seed, expr: 'smile_closed', L: 'cross', R: 'cross', holdR: 'towel', blink: blinkAt(f, seed) }, [LAVX - 2.4 + i * 1.3, DECK, -0.9])));
      break;
    }
    case 'piril': {
      out.push(R(T, 'murat', { seed: 3, expr: 'dazed', L: 'hang', R: 'hang', blink: f > 1200 ? 0.5 : blinkAt(f, 3) ? 1 : 0.5, look: 0, headTilt: q(-4 * smooth(ramp(f, 1146, 1235)), 1) }, [LAVX - 4, DECK, -0.95]));
      out.push(R(T, 'erA', { seed: 41, expr: 'smile_closed', L: 'cross', R: 'cross', holdR: 'towel', blink: blinkAt(f, 41) }, [LAVX - 2.6, DECK, 1.5]));
      break;
    }
  }
  return out;
};

// ---------- 2D effects ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 5, ...extra });
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  if (S.id === 'lavq' || S.id === 'ilk') for (let i = 0; i < (S.id === 'ilk' ? 1 : 5); i++) { const t = q(wrap(f / 40 + i * 0.27, 1)); out.push(FX('st' + i + t, (p) => T.fxSteam(p, t), [LAVX - 4 + i * 2, 0.55, -3.0], 0.55)); }
  if (S.id === 'lavq') for (let i = 3; i < 8; i++) { const x = LAVX - 3 + i * 1.25 + (i > 5 ? 1.5 : 0), z = i > 5 ? 0.25 : -0.9, t = q(wrap(f / 9, 1)); out.push(FX('sv' + i + t, (p) => T.fxShiver(p, t), [x, 0.2, z + 0.05], 0.95)); }
  if (S.id === 'plan' && f > 270) { const t = q(ramp(f, 270, 307)); out.push(FX('bulb' + t, (p) => T.fxBulb(p, t), [KOGX - 1.9, 1.55, -1.45], 0.55)); }
  if (S.id === 'kemal1') { const t = q(wrap(f / 45, 1)); out.push(FX('z' + t, (p) => T.fxZ(p, t), [KOGX - 0.9, 0.95, -2.4], 0.5)); }
  if (S.id === 'kemal2') { const t = q(wrap(f / 9, 1)); out.push(FX('sv' + t, (p) => T.fxShiver(p, t), [LAVX - 4, 0.15, -0.9], 0.95)); }
  if (S.id === 'nobet') { const t = q(wrap(f / 9, 1)); out.push(FX('sv' + t, (p) => T.fxShiver(p, t), [NOBX - 0.4, 0.2, -2.05], 0.95)); }
  if (S.id === 'piril') { const t = q(wrap(f / 50, 1)); out.push(FX('sp' + t, (p) => T.fxSparkle(p, t), [LAVX - 4, 0.38, -0.9], 0.9)); }
  return out;
};
