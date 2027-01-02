// Shot plan for "Emu Savaşı" — timed to voice.mp3 (47.49 s, 30 fps, ElevenLabs word times). Loops: last frame = first frame.
// 0.00-2.80 "Bir ordu, bir savaşı kuşlara kaybetti." | 3.20-5.64 "1932, Avustralya." | 5.92-12.44 "...yirmi binden fazla emu dalıyor. Çitleri deviyorlar, ekinleri yiyorlar."
// 12.64-15.56 "Çiftçiler hükümete gidiyor: asker istiyorlar." | 15.76-19.68 "Ve ordu geliyor: iki makineli tüfek, on bin mermi."
// 19.84-23.44 "Su başında pusu kuruyorlar. Binlerce emu geliyor..." | 23.60-25.68 "ve tüfek tutukluk yapıyor."
// 25.76-31.08 "Tüfeği bir kamyona bağlıyorlar. Kamyon öyle sarsılıyor ki tek atış bile tutmuyor." | 31.28-34.24 "Emular küçük gruplara ayrılıp her yöne kaçıyor."
// 34.32-38.88 "Komutan raporuna yazıyor: Bu kuşlar makineli tüfeğe tank gibi dayanıyor." | 39.28-41.72 "Bir ay sonra askerler geri çekiliyor."
// 41.92-44.08 "Emular mı? Hâlâ tarlada." | 44.32-47.52 "Ve bu hikâye, tarihe tek bir cümleyle geçiyor:" -> loops into the first line
export const FPS = 30, TOTAL = 1425, DECK = 0;
export const SHOTS = [
  { id: 'hook', a: 0, b: 92, light: 'day' },
  { id: 'aus', a: 93, b: 174, light: 'day' },
  { id: 'emus', a: 175, b: 376, light: 'day' },
  { id: 'farmers', a: 377, b: 470, light: 'day' },
  { id: 'army', a: 471, b: 592, light: 'day' },
  { id: 'ambush', a: 593, b: 705, light: 'day' },
  { id: 'jam', a: 706, b: 771, light: 'day' },
  { id: 'truck', a: 772, b: 935, light: 'day' },
  { id: 'scatter', a: 936, b: 1027, light: 'day' },
  { id: 'report', a: 1028, b: 1175, light: 'day' },
  { id: 'retreat', a: 1176, b: 1255, light: 'gold' },
  { id: 'still', a: 1256, b: 1327, light: 'day' },
  { id: 'history', a: 1328, b: 1424, light: 'day' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / (b - a));
const wrap = (x, m) => ((x % m) + m) % m;

// ---------- lights ----------
export const LIGHTS = {
  day: { az: 60, el: 48, sky: '#cfe0f4', ground: '#a0643c', hemi: 1.15, sun: '#fff0d6', sunI: 2.6, fog: '#f0dcc0', fogNear: 120, fogFar: 900,
    skyTop: '#3a86d8', skyHor: '#f2dcb8', sat: 1.12, waterDeep: '#2c6a7c', waterShal: '#5aa6b4', glint: '#effaff', vig: 0.2, shadowExt: 16 },
  gold: { az: 175, el: 12, sky: '#b09ac0', ground: '#7a4630', hemi: 1.0, sun: '#ffb86c', sunI: 2.9, fog: '#f2b888', fogNear: 80, fogFar: 760,
    skyTop: '#5f78c0', skyHor: '#ffc27e', sunDisc: '#fff0c8', sunSize: 0.0035, sat: 1.14, gain: '#fff2e2', waterDeep: '#3d5a86', waterShal: '#d99a6e',
    glint: '#ffe2a8', vig: 0.26, shadowExt: 18 },
};
// ambush/jam look north-east: swing the sun so shadows fall sideways, not toward the lens
export const lightFor = (S, f) => ({ ...LIGHTS[S.light], ...(S.id === 'ambush' || S.id === 'jam' ? { az: 300 } : {}) });

// ---------- places ----------
const S1 = [1.7, DECK, -3.5], S2 = [-0.4, DECK, -3.3];       // hook soldiers
const GUN0 = { x: 0.55, z: -4.7, ry: 0.35 };
const FARM = [-26.9, DECK, -71.6], FARM2 = [-25.3, DECK, -71.3];
const CAMP = [-34, DECK, 26.7];
const AMB = [38.5, DECK, 14.1], AMB2 = [40.5, DECK, 13.9];
const WH = [47, 0, 22];

// ---------- cameras ----------
const HOOK0 = { pos: [1.2, 1.45, 4.6], look: [0.6, 1.35, -4], fov: 46 };
const truckAt = (f) => {
  const S = shotAt(f);
  if (S.id === 'army') { const t = smooth(ramp(f, 471, 545)); return { x: lerp(-46, -7, t), z: 2, ry: 0, bounce: f < 545 ? 0.04 * Math.abs(Math.sin(f * 0.6)) : 0 }; }
  if (S.id === 'truck') { const x = -12 + (f - 772) * 0.16; return { x, z: 4, ry: 0, bounce: 0.16 * Math.abs(Math.sin(f * 0.75)) + 0.06 * Math.abs(Math.sin(f * 1.9)), roll: 0.05 * Math.sin(f * 0.53) }; }
  if (S.id === 'retreat') { const x = lerp(-9, -34, smooth(ramp(f, 1176, 1255))); return { x, z: 4, ry: Math.PI, bounce: 0.03 * Math.abs(Math.sin(f * 0.6)) }; }
  return { x: -31, z: 18, ry: 0.4, bounce: 0 };
};
const CAMS = {
  hook: [
    { f: 0, ...HOOK0 },
    { f: 20, pos: [1.2, 1.45, 4.3], look: [0.6, 1.35, -4], fov: 45 },
    { f: 92, pos: [1.0, 1.55, 2.2], look: [0.7, 1.55, -3.6], fov: 38 },
  ],
  aus: [
    { f: 93, pos: [16, 4.5, -6], look: [-16, 4, -76], fov: 50 },
    { f: 174, pos: [12, 4, -10], look: [-16, 4.5, -76], fov: 46 },
  ],
  emus: [
    { f: 175, pos: [5.5, 1.5, -3.5], look: [0, 1.2, -12], fov: 48 },
    { f: 320, pos: [4.0, 1.9, -6.5], look: [0, 0.9, -16], fov: 44 },
    { f: 376, pos: [3.2, 2.2, -8.0], look: [0, 0.7, -18], fov: 42 },
  ],
  farmers: [
    { f: 377, pos: [-25.9, 1.8, -63.6], look: [-26.1, 1.5, -71.4], fov: 46 },
    { f: 470, pos: [-25.9, 1.75, -64.6], look: [-26.1, 1.55, -71.4], fov: 43 },
  ],
  army: [
    { f: 471, pos: [3.5, 1.7, 9], look: [-16, 1.6, 2], fov: 44 },
    { f: 545, pos: [1.5, 1.7, 8.5], look: [-6.5, 1.4, 2.5], fov: 42 },
    { f: 592, pos: [0.2, 1.65, 8.0], look: [-6.0, 1.35, 3.2], fov: 38 },
  ],
  ambush: [
    { f: 593, pos: [34.8, 2.3, 8.0], look: [43, 0.8, 21], fov: 48 },
    { f: 705, pos: [35.4, 2.2, 9.0], look: [44, 0.8, 22], fov: 45 },
  ],
  jam: [
    { f: 706, pos: [36.4, 1.55, 10.4], look: [39.8, 1.2, 16.0], fov: 46 },
    { f: 771, pos: [36.8, 1.5, 11.0], look: [39.8, 1.2, 16.0], fov: 42 },
  ],
  truck: [], // follows the truck (below)
  scatter: [
    { f: 936, pos: [0, 8, 9], look: [0, 0.4, -3], fov: 50 },
    { f: 1027, pos: [0, 10, 11], look: [0, 0.4, -3], fov: 52 },
  ],
  report: [
    { f: 1028, pos: [-33.0, 1.75, 31.8], look: [-34, 1.55, 26.8], fov: 40 },
    { f: 1080, pos: [-33.3, 1.75, 30.8], look: [-34, 1.6, 26.8], fov: 38 },
    { f: 1175, pos: [-33.7, 1.8, 29.4], look: [-34, 1.75, 26.8], fov: 34 },
  ],
  retreat: [
    { f: 1176, pos: [-1.5, 1.9, 10.5], look: [-10, 1.4, 4], fov: 44 },
    { f: 1255, pos: [-3, 1.9, 10.5], look: [-28, 1.6, 4], fov: 38 },
  ],
  still: [
    { f: 1256, pos: [3.4, 1.45, -3.6], look: [1.0, 1.35, -12], fov: 44 },
    { f: 1327, pos: [2.9, 1.45, -4.6], look: [1.0, 1.4, -12], fov: 40 },
  ],
  history: [
    { f: 1328, pos: [9, 7, 9], look: [0, 0.8, -7], fov: 50 },
    { f: 1400, pos: [1.6, 1.8, 5.6], look: [0.6, 1.3, -4], fov: 48 },
    { f: 1424, ...HOOK0 },
  ],
};
const KICKS = [{ f: 30, a: 0.03 }, { f: 300, a: 0.03 }, { f: 736, a: 0.04 }, { f: 1081, a: 0.02 }];
export const camAt = (f) => {
  const S = shotAt(f), K = CAMS[S.id];
  let c;
  if (S.id === 'truck') {
    const T = truckAt(f); c = { pos: [T.x + 1.0, 2.9 + T.bounce * 0.8, T.z + 8.5], look: [T.x + 0.2, 1.4 + T.bounce * 0.5, T.z], fov: 46, roll: 3 * Math.sin(f * 0.75) };
  } else if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const t = smooth((f - K[i].f) / (K[i + 1].f - K[i].f)), a = K[i], b = K[i + 1];
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  for (const k of KICKS) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 3, c.look[2] + s * 2]; c.roll = (c.roll || 0) + s * 20; } }
  c.flash = 0;
  const at = { hook: [1, 0, -5], history: [1, 0, -5], aus: [-20, 0, -60], emus: [1, 0, -12], still: [1, 0, -10], farmers: FARM, army: [-6, 0, 3], ambush: [42, 0, 18], jam: [39.5, 0, 15],
    scatter: [0, 0, -2], report: CAMP, retreat: [-20, 0, 2] }[S.id];
  c.shadowAt = at || [truckAt(f).x, 0, 4];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const eye = (p) => [p[0], p[1] + 1.85, p[2]];
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  switch (S.id) {
    case 'hook': case 'history': return { focus: dist(C.pos, [0.6, 1.4, -2.2]), cinf: 5 };
    case 'aus': return { focus: 60, cinf: 0 };
    case 'emus': return { focus: dist(C.pos, [0.5, 1.2, -11]), cinf: 5 };
    case 'farmers': return { focus: dist(C.pos, eye(FARM)), cinf: 9 };
    case 'army': return { focus: dist(C.pos, [-5, 1.5, 3.5]), cinf: 6 };
    case 'ambush': return { focus: dist(C.pos, [41, 1.2, 17]), cinf: 5 };
    case 'jam': return { focus: dist(C.pos, [39.5, 1.2, 15.4]), cinf: 10 };
    case 'truck': { const T = truckAt(f); return { focus: dist(C.pos, [T.x, 1.5, T.z]), cinf: 5 }; }
    case 'scatter': return { focus: 20, cinf: 0 };
    case 'report': return { focus: dist(C.pos, eye(CAMP)), cinf: 10 };
    case 'retreat': return { focus: 30, cinf: 3 };
    case 'still': return { focus: dist(C.pos, [1.4, 1.5, -8]), cinf: 10 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const S = shotAt(f);
  const fenceFall = ['hook', 'history', 'aus'].includes(S.id) || (S.id === 'emus' && f < 296) ? 0 : S.id === 'emus' ? smooth(ramp(f, 296, 312)) : 1;
  let gun = GUN0;
  if (S.id === 'ambush' || S.id === 'jam') gun = { x: 39.6, z: 16.5, ry: -0.9, tip: S.id === 'jam' && f > 736 ? -0.12 : 0 };
  if (S.id === 'army') gun = { x: -4.2, z: 4.4, ry: 0.2 };
  if (S.id === 'truck' || S.id === 'retreat' || S.id === 'report' || S.id === 'scatter' || S.id === 'farmers' || S.id === 'aus') gun = { ...GUN0, hide: S.id !== 'aus' };
  return { fenceFall, gun, truck: truckAt(f) };
};

// ---------- actors (2D cards) ----------
const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;
const R = (T, who, o, pos, extra = {}) => ({ key: who + JSON.stringify(o), draw: (p) => T.romanFront(p, who, o), x: pos[0], y: pos[1], z: pos[2], ...extra });
const E = (T, o, pos, extra = {}) => ({ key: 'emu' + JSON.stringify(o), draw: (p) => T.emuCard(p, o), x: pos[0], y: pos[1], z: pos[2], s: 0.9, ...extra });
const walk = (f, a, b, p0, p1) => { const t = ramp(f, a, b); return [lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t), lerp(p0[2], p1[2], t)]; };
const stepAt = (f, a, b) => (f > a && f < b ? q(((f - a) % 16) / 16) : 0);
const run = (tl, i) => q(wrap(tl * 0.09 + i * 0.37, 1)); // running step phase

// the hook tableau, periodic in tl so the last frame (tl=-1) flows into frame 0
const hookScene = (f, tl, T, out) => {
  out.push(R(T, 'sold1', { seed: 7, expr: 'shock', L: 'cheek', R: 'cheek', blink: 0, look: 0.5, facing: 1 }, S1));
  out.push(R(T, 'sold2', { seed: 8, expr: 'shock', L: 'hang', R: 'point', blink: 0, look: 0.6, facing: 1 }, S2));
  for (let i = 0; i < 4; i++) {
    const x = 3 - wrap(tl * 0.11 + i * 2.2, 8.8), z = -0.6 - (i % 2) * 1.0;
    out.push(E(T, { step: run(tl, i), facing: -1, expr: i % 2 ? 'smug' : 'calm', seed: 20 + i, blink: blinkAt(f, 20 + i) }, [x, DECK, z]));
  }
};

export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  switch (S.id) {
    case 'hook': hookScene(f, f, T, out); break;
    case 'history': hookScene(f, f - 1425, T, out); break;
    case 'aus': {
      for (let i = 0; i < 5; i++) out.push(E(T, { step: run(f, i), facing: 1, seed: 30 + i }, [18 + i * 2.6 + (f - 93) * 0.05, DECK, -22 - i * 1.6]));
      break;
    }
    case 'emus': {
      for (let i = 0; i < 9; i++) {
        const t0 = 175 + i * 4, p0 = [-9 + i * 2.2, DECK, -5.8 - (i % 3) * 1.0], p1 = [-3.5 + i * 0.9, DECK, -12.5 - (i % 4) * 1.4];
        const pos = walk(f, t0, t0 + 160, p0, p1), eating = f > t0 + 160;
        out.push(E(T, { step: eating ? 0 : run(f, i), facing: i % 2 ? 1 : -1, peck: eating ? q(0.5 + 0.5 * Math.sin(f * 0.25 + i), 1) : 0, seed: 40 + i, blink: blinkAt(f, 40 + i) }, pos));
      }
      break;
    }
    case 'farmers': {
      const mad = f > 400;
      out.push(R(T, 'farmA', { seed: 51, expr: mad ? 'stern' : 'nervous', L: 'hip', R: mad ? 'point' : 'hang', look: 0.5, blink: blinkAt(f, 51), facing: 1 }, FARM));
      out.push(R(T, 'farmB', { seed: 52, expr: f > 430 ? 'stubborn' : 'nervous', R: 'give', holdR: 'letter', L: 'hang', look: -0.4, blink: blinkAt(f, 52), facing: -1 }, FARM2));
      out.push(E(T, { peck: q(0.5 + 0.5 * Math.sin(f * 0.2), 1), facing: 1, seed: 55 }, [-22.4, DECK, -72.8]));
      break;
    }
    case 'army': {
      const stop = f >= 545, tk = truckAt(f);
      if (!stop) out.push(R(T, 'major', { seed: 61, expr: 'stern', look: 0.3 }, [tk.x + 0.7, 0.95, tk.z - 0.35], { ground: 0.95, blob: false, s: 0.62 }));
      else {
        out.push(R(T, 'major', { seed: 61, expr: 'smug', L: 'hip', R: 'point', look: 0.4, blink: blinkAt(f, 61) }, [-5.0, DECK, 4.6]));
        out.push(R(T, 'sold1', { seed: 7, expr: 'grin', L: 'hang', R: 'hang', step: stepAt(f, 545, 575), look: 0.2, blink: blinkAt(f, 7) }, walk(f, 545, 575, [-7.5, DECK, 3.2], [-3.2, DECK, 3.4])));
        out.push(R(T, 'sold2', { seed: 8, expr: 'smile', L: 'hang', R: 'hang', look: -0.3, blink: blinkAt(f, 8) }, [-6.6, DECK, 4.1]));
      }
      break;
    }
    case 'ambush': {
      out.push(R(T, 'sold1', { seed: 7, expr: f > 650 ? 'grin' : 'squint', L: 'hang', R: 'hang', look: 0.6, bob: 0.08, blink: blinkAt(f, 7) }, AMB));
      out.push(R(T, 'sold2', { seed: 8, expr: f > 650 ? 'grin' : 'squint', L: 'hang', R: 'hang', look: 0.5, bob: 0.08, blink: blinkAt(f, 8) }, AMB2));
      const n = f < 640 ? 2 : Math.min(11, 2 + Math.floor((f - 640) / 5));
      for (let i = 0; i < n; i++) {
        const a = i * 2.4, pos = [WH[0] + 2 + Math.cos(a) * (3 + i * 0.5), DECK, WH[2] + 4 + Math.sin(a) * 2.2 + i * 0.5];
        const arrive = walk(f, 640 + i * 5, 690 + i * 5, [pos[0] + 8, DECK, pos[2] + 6], pos);
        out.push(E(T, { step: f < 690 + i * 5 ? run(f, i) : 0, peck: f > 690 + i * 5 ? q(0.55 + 0.45 * Math.sin(f * 0.2 + i), 1) : 0, facing: -1, seed: 60 + i }, f < 640 + i * 5 ? [pos[0] + 8, DECK, pos[2] + 6] : arrive));
      }
      break;
    }
    case 'jam': {
      const jam = f > 736;
      out.push(R(T, 'sold1', { seed: 7, expr: jam ? 'shock' : 'squint', L: jam ? 'cheek' : 'hang', R: jam ? 'cheek' : 'hang', look: jam ? 0 : 0.6, bob: 0.08, blink: jam ? 0 : blinkAt(f, 7) }, [38.7, DECK, 14.5]));
      for (let i = 0; i < 4; i++) out.push(E(T, { peck: q(0.55 + 0.45 * Math.sin(f * 0.2 + i), 1), facing: -1, seed: 60 + i, expr: jam && i === 1 ? 'smug' : 'calm' }, [45 + i * 1.4, DECK, 24 + i]));
      break;
    }
    case 'truck': {
      const tk = truckAt(f), y = 0.75 + tk.bounce;
      out.push(R(T, 'sold1', { seed: 7, expr: 'shock', L: 'up', R: 'hang', headTilt: q(8 * Math.sin(f * 0.75), 1), look: 0.4, blink: 0 }, [tk.x - 1.3, y, tk.z + 0.2], { ground: y, blob: false, s: 0.8 }));
      out.push(R(T, 'sold2', { seed: 8, expr: 'nervous', L: 'hang', R: 'hang', headTilt: q(-6 * Math.sin(f * 0.75 + 1), 1), look: 0.2 }, [tk.x + 0.7, 1.0 + tk.bounce, tk.z + 0.1], { ground: 1.0 + tk.bounce, blob: false, s: 0.7 }));
      for (let i = 0; i < 4; i++) out.push(E(T, { step: run(f, i), facing: 1, seed: 70 + i, expr: i === 0 ? 'smug' : 'calm' }, [tk.x + 7 + i * 2.2 + Math.sin(f * 0.05 + i) * 1.5, DECK, tk.z - 1.5 + (i % 2) * 2.5]));
      break;
    }
    case 'scatter': {
      for (let i = 0; i < 12; i++) {
        const a = i / 12 * Math.PI * 2, r = 1.2 + (f - 936) * 0.11;
        out.push(E(T, { step: run(f, i), facing: Math.cos(a) > 0 ? 1 : -1, seed: 80 + i }, [Math.cos(a) * r, DECK, -2 + Math.sin(a) * r * 0.8]));
      }
      break;
    }
    case 'report': {
      const quote = f >= 1081;
      out.push(R(T, 'major', { seed: 61, expr: quote ? 'nervous' : 'stern', R: 'give', holdR: 'letter', L: quote ? 'cheek' : 'hang', look: quote ? 0 : 0.5, blink: blinkAt(f, 61), headTilt: quote ? q(-3, 1) : 0 }, CAMP));
      break;
    }
    case 'retreat': {
      const tk = truckAt(f);
      out.push(R(T, 'sold1', { seed: 7, expr: 'nervous', look: -0.3 }, [tk.x + 1.2, 1.0, tk.z], { ground: 1.0, blob: false, s: 0.7, tint: '#ffe2c8' }));
      out.push(R(T, 'sold2', { seed: 8, expr: 'nervous', look: -0.3 }, [tk.x + 0.3, 1.0, tk.z + 0.4], { ground: 1.0, blob: false, s: 0.7, tint: '#ffe2c8' }));
      for (let i = 0; i < 3; i++) out.push(E(T, { peck: q(0.5 + 0.5 * Math.sin(f * 0.2 + i), 1), facing: -1, seed: 90 + i }, [-2 + i * 2.4, DECK, 5 - i * 1.5], { tint: '#ffe2c8' }));
      break;
    }
    case 'still': {
      for (let i = 0; i < 6; i++) out.push(E(T, { peck: q(0.5 + 0.5 * Math.sin(f * 0.2 + i), 1), facing: i % 2 ? 1 : -1, seed: 40 + i }, [-5 + i * 2.2, DECK, -14 - (i % 3) * 1.2]));
      out.push(E(T, { facing: 1, expr: f > 1290 ? 'smug' : 'calm', blink: blinkAt(f, 99), seed: 99, bob: 0 }, [1.3, DECK, -8.6]));
      break;
    }
  }
  return out;
};

// ---------- 2D effects ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 5, ...extra });
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const dust = (key, pos, k, s) => out.push(FX('d' + key + q(k), (p) => { p.g.globalAlpha = 0.45; T.fxDust(p, q(k), '#e6b48a'); }, pos, s * 0.7));
    if (S.id === 'emus' && f >= 296 && f < 322) dust('f', [0, 0.05, -10.4], (f - 296) / 26, 1.3);
  if (S.id === 'jam' && f >= 736 && f < 760) { const t = q((f - 736) / 24); out.push(FX('j' + t, (p) => T.fxJam(p, t), [40.2, 1.3, 16.4], 1.3)); }
  if (S.id === 'jam' && f >= 744) { const t = q(((f - 744) / 20) % 1); out.push(FX('pf' + t, (p) => T.fxPuff(p, t), [40.6, 1.3 + t * 0.6, 16.0], 0.5)); }
  if (S.id === 'truck') { const tk = truckAt(f); for (let i = 0; i < 3; i++) { const k = wrap((f - 772) / 18 + i / 3, 1); dust('t' + i, [tk.x - 2.4 - k * 3, 0.2, tk.z + 0.3], k, 1.4); } }
  if (false) for (let i = 0; i < 4; i++) { const k = q(ramp(f, 936 + i * 6, 990 + i * 6)); if (k < 1) dust('s' + i, [Math.cos(i * 1.6) * 3, 0.05, -2 + Math.sin(i * 1.6) * 3], k, 1.2); }
  if (S.id === 'army' && f < 545) { const tk = truckAt(f); const k = wrap((f - 471) / 18, 1); dust('a', [tk.x - 2.6 - k * 2, 0.2, tk.z], k, 1.5); }
  return out;
};
