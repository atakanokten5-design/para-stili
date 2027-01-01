// Shot plan for "Eyfel Kulesi'ni satan adam" — timed to voice.mp3 (27.87 s, 30 fps, ElevenLabs word times).
// 0.00-2.24 "Bir adam Eyfel Kulesi'ni sattı." | 2.48-4.68 "Bin dokuz yüz yirmi beş, Paris." |
// 4.96-8.24 "Victor Lustig kendini bakanlık yetkilisi diye tanıtıyor." | 8.56-10.92 "Hurdacıları lüks bir otele çağırıyor:" |
// 11.12-13.72 "Kule hurdaya çıkıyor. Kimseye söylemeyin." | 13.92-16.64 "Biri teklifi kapıyor, parayı peşin ödüyor." |
// 16.80-18.80 "Lustig o gece trene biniyor." | 18.96-20.80 "Ama alıcı polise gitmiyor." |
// 20.96-23.68 "Neden mi? Kandırıldığını söylemeye utanıyor." | 23.84-27.92 "Lustig de geri dönüyor ve kuleyi bir kez daha satmaya kalkıyor."
export const FPS = 30, TOTAL = 837, DECK = 0;
export const SHOTS = [
  { id: 'hook', a: 0, b: 71, light: 'day' },
  { id: 'paris', a: 72, b: 143, light: 'day' },
  { id: 'lustig', a: 144, b: 251, light: 'day' },
  { id: 'hotel', a: 252, b: 328, light: 'day' },
  { id: 'secret', a: 329, b: 413, light: 'day' },
  { id: 'buyer', a: 414, b: 500, light: 'day' },
  { id: 'train', a: 501, b: 566, light: 'night' },
  { id: 'police', a: 567, b: 628, light: 'day' },
  { id: 'shame', a: 629, b: 712, light: 'day' },
  { id: 'again', a: 713, b: 836, light: 'day' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / (b - a));

// ---------- lights ----------
export const LIGHTS = {
  day: { az: 55, el: 42, sky: '#c8d8f0', ground: '#8a7f6a', hemi: 1.15, sun: '#fff1dc', sunI: 2.5, fog: '#d2dff0', fogNear: 120, fogFar: 900,
    skyTop: '#4a86d6', skyHor: '#cfe0f4', sat: 1.1, waterDeep: '#2c5f7c', waterShal: '#5a9cb4', glint: '#effaff', vig: 0.2, shadowExt: 16 },
  night: { az: 120, el: 35, sky: '#5a6ab0', ground: '#34344a', hemi: 0.95, sun: '#a9bcff', sunI: 0.9, fog: '#1c2444', fogNear: 60, fogFar: 520,
    skyTop: '#070b22', skyHor: '#2b3668', sunDisc: '#f4f0da', sunSize: 0.0012, sat: 1.0, gain: '#dfe6ff', waterDeep: '#0f1a33', waterShal: '#27406a',
    glint: '#ffe2a0', vig: 0.36, shadowExt: 14 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- places ----------
const L0 = [0, DECK, -9];             // Lustig by the quay parapet, tower behind
const LH = [25.4, DECK, 6.6];          // Lustig at the hotel door
const BUY = [24.5, DECK, 5.5];         // buyer next to him
const PLAT = 0.6;                      // platform height

// ---------- cameras ----------
const HOOK0 = { pos: [0.3, 1.95, -5.3], look: [0, 1.98, -9], fov: 33 };
const CAMS = {
  hook: [
    { f: 0, ...HOOK0 },
    { f: 16, pos: [0.34, 1.93, -5.15], look: [0, 1.96, -9], fov: 34 },
    { f: 62, pos: [1.6, 1.05, 1.5], look: [0, 21, -80], fov: 52 },
    { f: 71, pos: [1.7, 1.0, 1.9], look: [0, 21, -80], fov: 52.5 },
  ],
  paris: [
    { f: 72, pos: [-40, 15, 6], look: [0, 40, -150], fov: 46 },
    { f: 143, pos: [-31, 12.5, -2], look: [0, 42, -150], fov: 44 },
  ],
  lustig: [
    { f: 144, pos: [0.95, 1.45, -5.0], look: [0, 1.5, -9], fov: 36 },
    { f: 251, pos: [0.65, 1.5, -5.6], look: [0, 1.55, -9], fov: 34 },
  ],
  hotel: [
    { f: 252, pos: [16.0, 2.3, 0.2], look: [25, 2.5, 6.5], fov: 46 },
    { f: 328, pos: [17.2, 2.2, 1.2], look: [25, 2.4, 6.6], fov: 43 },
  ],
  secret: [
    { f: 329, pos: [19.5, 2.0, 6.5], look: [25.2, 1.45, 6.55], fov: 52 },
    { f: 372, pos: [19.9, 1.95, 6.5], look: [25.2, 1.5, 6.55], fov: 49 },
    { f: 413, pos: [21.6, 1.9, 6.55], look: [25.4, 1.8, 6.6], fov: 36 },
  ],
  buyer: [
    { f: 414, pos: [19.4, 1.7, 6.05], look: [24.5, 1.35, 6.05], fov: 48 },
    { f: 500, pos: [20.0, 1.65, 6.05], look: [24.5, 1.35, 6.05], fov: 45 },
  ],
  train: [
    { f: 501, pos: [-32.2, 2.3, -10.2], look: [-39.5, 1.9, -1.5], fov: 42 },
    { f: 566, pos: [-32.8, 2.2, -9.2], look: [-40.5, 1.9, 0], fov: 40 },
  ],
  police: [
    { f: 567, pos: [-8.2, 1.9, 13.8], look: [-14.6, 1.4, 7.4], fov: 42 },
    { f: 628, pos: [-8.8, 1.85, 13.2], look: [-14.6, 1.45, 7.6], fov: 40 },
  ],
  shame: [
    { f: 629, pos: [-11.0, 1.9, 11.8], look: [-13.6, 1.85, 8.5], fov: 36 },
    { f: 712, pos: [-11.6, 1.9, 11.1], look: [-13.6, 1.9, 8.5], fov: 33, roll: -2 },
  ],
  again: [
    { f: 713, pos: [2.6, 1.4, 1.8], look: [0, 7, -40], fov: 50 },
    { f: 760, pos: [2.2, 1.5, 0.4], look: [0, 6, -40], fov: 48 },
    { f: 836, ...HOOK0 },
  ],
};
const KICKS = [{ f: 46, a: 0.03 }, { f: 462, a: 0.03 }, { f: 700, a: 0.02 }];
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
  c.flash = f >= 713 && f < 718 ? 0.5 * (1 - (f - 713) / 5) : 0;
  const at = { hook: L0, lustig: L0, again: L0, hotel: [24, 0, 5], secret: LH, buyer: LH, train: [-38, 0.6, -2], police: [-14, 0, 8], shame: [-14, 0, 8] }[S.id];
  if (at) c.shadowAt = at;
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
const eye = (p) => [p[0], p[1] + 1.85, p[2]];
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  switch (S.id) {
    case 'hook': return { focus: dist(C.pos, eye(L0)), cinf: lerp(12, 2, smooth(ramp(f, 16, 50))) };
    case 'paris': return { focus: 160, cinf: 0 };
    case 'lustig': return { focus: dist(C.pos, eye(L0)), cinf: 10 };
    case 'hotel': return { focus: dist(C.pos, [24, 1.8, 5]), cinf: 5 };
    case 'secret': return { focus: dist(C.pos, eye(LH)), cinf: 9 };
    case 'buyer': return { focus: dist(C.pos, [24.5, 1.6, 6.05]), cinf: 9 };
    case 'train': return { focus: dist(C.pos, [-38, 2.2, -2]), cinf: 6 };
    case 'police': return { focus: dist(C.pos, [-13.5, 1.8, 8.4]), cinf: 7 };
    case 'shame': return { focus: dist(C.pos, [-13.9, 1.8, 8.3]), cinf: 12 };
    case 'again': return { focus: dist(C.pos, eye(L0)), cinf: lerp(3, 12, smooth(ramp(f, 770, 836))) };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const S = shotAt(f);
  return { night: S.light === 'night', trainZ: S.id === 'train' && f > 552 ? (f - 552) ** 2 * 0.006 : 0 };
};

// ---------- actors (2D cards) ----------
const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;
const R = (T, who, o, pos, extra = {}) => ({ key: who + JSON.stringify(o), draw: (p) => T.romanFront(p, who, o), x: pos[0], y: pos[1], z: pos[2], ...extra });
const walk = (f, a, b, p0, p1) => { const t = ramp(f, a, b); return [lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t), lerp(p0[2], p1[2], t)]; };
const stepAt = (f, a, b) => (f > a && f < b ? q(((f - a) % 16) / 16) : 0);

export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const lustig = (o, pos, extra = {}) => out.push(R(T, 'lustig', { seed: 5, expr: 'smug', blink: blinkAt(f, 5), ...o }, pos, extra));
  switch (S.id) {
    case 'hook': {
      const tip = f >= 18 && f < 44;
      lustig({ L: tip ? 'tip' : 'hang', R: 'hang', holdR: 'letter', expr: f < 44 ? 'smug' : 'grin', look: f < 20 ? 0 : 0.2 }, L0);
      break;
    }
    case 'lustig': {
      const tip = f >= 196 && f < 236;
      lustig({ L: tip ? 'tip' : 'hang', R: 'give', holdR: 'letter', expr: f > 236 ? 'grin' : 'smug', headTilt: tip ? -4 : 0, look: 0.3 }, L0);
      break;
    }
    case 'hotel': {
      lustig({ R: f > 270 ? 'wave' : 'hang', wv: q(f * 0.4, 1), L: 'hang', expr: 'smile', look: -0.5 }, [26.2, DECK, 8.2]);
      const who = ['dealerA', 'dealerB', 'dealerC'];
      who.forEach((w, i) => {
        const p0 = [20.5 + i * 0.7, DECK, 13.5 + i * 1.2], p1 = [23.0 + i * 0.5, DECK, 4.4 + i * 1.5];
        const pos = walk(f, 252 + i * 6, 322 + i * 3, p0, p1);
        out.push(R(T, w, { seed: 11 + i, step: stepAt(f, 252 + i * 6, 322 + i * 3), expr: f > 300 ? 'smile' : 'neutral', blink: blinkAt(f, 11 + i), look: 0.5, facing: 1 }, pos));
      });
      break;
    }
    case 'secret': {
      const shh = f >= 374;
      lustig({ R: shh ? 'shh' : 'point', L: 'hang', expr: shh ? 'smug' : 'grin', look: shh ? 0 : 0.6 }, LH);
      const shock = f > 352;
      out.push(R(T, 'dealerA', { seed: 11, expr: shock ? 'shock' : 'neutral', L: shock ? 'cheek' : 'hang', R: shock ? 'cheek' : 'hang', blink: shock ? 0 : blinkAt(f, 11), look: 0.5, facing: 1 }, [23.5, DECK, 5.45]));
      out.push(R(T, 'dealerB', { seed: 12, expr: shock ? 'shock' : 'neutral', blink: shock ? 0 : blinkAt(f, 12), look: -0.5, facing: -1 }, [23.9, DECK, 7.4]));
      out.push(R(T, 'dealerC', { seed: 13, expr: shock ? 'nervous' : 'neutral', blink: blinkAt(f, 13), look: 0.2 }, [26.9, DECK, 5.5]));
      break;
    }
    case 'buyer': {
      const swap = f >= 462;
      out.push(R(T, 'buyer', { seed: 21, R: 'give', holdR: swap ? null : 'bag', L: 'hang', expr: swap ? 'smile' : 'nervous', look: 0.6, blink: blinkAt(f, 21), facing: 1 }, BUY));
      lustig({ L: 'give', holdL: swap ? 'bag' : null, R: 'hang', expr: swap ? 'grin' : 'smug', look: -0.6, facing: -1 }, [24.5, DECK, 6.6]);
      break;
    }
    case 'train': {
      const pos = walk(f, 501, 546, [-35.6, PLAT, -7.5], [-40.4, PLAT, -1.2]);
      const alpha = 1 - ramp(f, 546, 556);
      if (alpha > 0.01) lustig({ R: 'hang', holdR: 'bag', L: f > 520 && f < 540 ? 'tip' : 'hang', step: stepAt(f, 501, 546), expr: 'smug', look: 0.5 }, pos, { ground: PLAT, alpha });
      break;
    }
    case 'police': {
      out.push(R(T, 'gend', { seed: 31, L: 'hip', R: 'hip', expr: 'neutral', blink: blinkAt(f, 31), look: 0.4 }, [-17.0, DECK, 7.2]));
      const stop = f >= 600;
      const pos = stop ? walk(f, 606, 626, [-13.9, DECK, 8.3], [-13.5, DECK, 8.6]) : walk(f, 567, 600, [-10.2, DECK, 9.6], [-13.9, DECK, 8.3]);
      out.push(R(T, 'buyer', { seed: 21, step: stop ? 0 : stepAt(f, 567, 600), expr: stop ? 'nervous' : 'neutral', look: stop ? 0.9 : -0.4, L: stop ? 'cross' : 'hang', R: 'hang', blink: blinkAt(f, 21) }, pos));
      break;
    }
    case 'shame': {
      out.push(R(T, 'gend', { seed: 31, L: 'hip', R: 'hip', expr: 'neutral', blink: blinkAt(f, 31), look: 0.4 }, [-17.0, DECK, 7.2]));
      const b = q(smooth(ramp(f, 640, 690)), 2);
      out.push(R(T, 'buyer', { seed: 21, L: f > 650 ? 'cheek' : 'hang', R: f > 650 ? 'cheek' : 'hang', expr: 'nervous', blush: b, look: 0, blink: blinkAt(f, 21), headTilt: q(-3 * b, 1) }, [-13.5, DECK, 8.6]));
      break;
    }
    case 'again': {
      const pos = walk(f, 713, 748, [1.8, DECK, -6.0], L0);
      lustig({ R: 'hang', holdR: 'letter', L: f > 752 && f < 800 ? 'up' : 'hang', step: stepAt(f, 713, 748), expr: f > 800 ? 'smug' : 'grin', look: f > 800 ? 0 : 0.3 }, pos);
      out.push(R(T, 'dealerB', { seed: 41, expr: f > 770 ? 'grin' : 'neutral', look: 0.4, blink: blinkAt(f, 41), facing: 1 }, [-2.0, DECK, -8.6]));
      out.push(R(T, 'dealerC', { seed: 42, expr: f > 770 ? 'smile' : 'neutral', look: -0.4, blink: blinkAt(f, 42), facing: -1 }, [2.2, DECK, -8.8]));
      break;
    }
  }
  return out;
};

// ---------- 2D effects ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 5, ...extra });
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  if (S.id === 'hook' && f >= 44 && f < 62) { const t = q((f - 44) / 18); out.push(FX('b' + t, (p) => T.fxBurst(p, t, '#fff3b0'), [0.9, 1.6, -8.8], 0.7)); }
  if (S.id === 'buyer' && f >= 460 && f < 478) { const t = q((f - 460) / 18); out.push(FX('m' + t, (p) => T.fxBurst(p, t, '#ffe27a'), [24.3, 0.9, 6.05], 0.6)); }
  if (S.id === 'secret' && f >= 353 && f < 366) { const t = q((f - 353) / 13); out.push(FX('s' + t, (p) => T.fxBurst(p, t, '#ffffff', 8), [23.2, 1.5, 6.3], 0.9)); }
  if (S.id === 'train' && f > 552) { for (let i = 0; i < 3; i++) { const t = q(((f - 552) / 14 + i / 3) % 1); out.push(FX('puff' + t, (p) => T.fxPuff(p, t), [-42.9, 4.6 + t * 1.5, -8 + (S.trainZ || 0) - i * 0.6], 1.2)); } }
  return out;
};
