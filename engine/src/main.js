// main.js : loads a story and exposes window.render(t) for frame-exact capture (no Remotion, no realtime clock).
// URL: /engine/index.html?story=laleden-yapay-zekaya[&scale=0.5][&t=12.3 (freeze one moment in the browser)]
// Colour: no colour management. A colour painted on a canvas is the colour on screen; blur and bloom run on those values.
import * as THREE from 'three';
import { Post } from './post.js';

THREE.ColorManagement.enabled = false;
const q = new URLSearchParams(location.search);
const STORY = q.get('story') || 'laleden-yapay-zekaya';
const SCALE = parseFloat(q.get('scale') || '1');
// dikey=1: a 9:16 picture that fills the phone screen. The shot's camera is kept; the frame is a tall window into the 16:9
// picture, widened vertically by K (default 1.5), so it shows 0.316 K of the width. A shot can move the window sideways with
// SHOTS[i].dikey = { pan } (fraction of the 16:9 width, + = right) and change K with { k }; frame() may return look.pan too.
const DIKEY = q.has('dikey'), K0 = parseFloat(q.get('k') || '1.5');
const W = Math.round((DIKEY ? 1080 : 1920) * SCALE), H = Math.round((DIKEY ? 1920 : 1080) * SCALE);

const glc = document.getElementById('gl'), out = document.getElementById('out');
glc.width = W; glc.height = H; out.width = W; out.height = H;
const renderer = new THREE.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;
const g = out.getContext('2d');
globalThis.__OVG = g;   // kit.js keeps overlay labels inside the --dikey window

const base = `/stories/${STORY}/`;
const story = await import(base + 'story.js');
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(35, W / H, .05, 600);
const ctx = { THREE, scene, cam, renderer, W, H, S: SCALE, fps: story.FPS || 30, base };
await story.setup(ctx);
const post = new Post(renderer, W, H);

const shotAt = t => { const S = story.SHOTS || []; let i = 0; while (i + 1 < S.length && S[i + 1].t0 <= t) i++; return S[i] || {}; };
if (DIKEY) {   // a full-frame fill in the 1920 x 1080 overlay space also covers the bands above and below it
  const fr = g.fillRect.bind(g);
  g.fillRect = (x, y, w, h) => (x <= 0 && y <= 0 && w >= 1920 && h >= 1080) ? fr(-1e4, -1e4, 2e4 + W, 2e4 + H) : fr(x, y, w, h);
}
// ZAMAN (optional, written by audio/esnet.py): [[film time, drawn time], ...] knots. A line that grew when it was no longer
// sped up stretches the picture under it by the same amount; everything between lines only shifts. Shots, mouths and cues
// are written in drawn time; LINES and DUR in film time.
const ZK = story.ZAMAN || null;
const zmap = (t, a, b) => {
  if (!ZK || !ZK.length) return t;
  if (t <= ZK[0][a]) return t - ZK[0][a] + ZK[0][b];
  for (let i = 1; i < ZK.length; i++) if (t <= ZK[i][a]) { const p = ZK[i - 1], q = ZK[i], k = q[a] > p[a] ? (t - p[a]) / (q[a] - p[a]) : 1; return p[b] + k * (q[b] - p[b]); }
  const L = ZK[ZK.length - 1]; return t - L[a] + L[b];
};
window.render = (t) => {
  t = zmap(t, 0, 1);
  const look = story.frame(t, ctx) || {};
  cam.near = look.near ?? .05; cam.far = look.far ?? 600;
  let ov = { s: W / 1920, sy: H / 1080, x: 0, y: 0 };
  const fov0 = cam.fov, asp0 = cam.aspect;
  if (DIKEY) {
    const d = shotAt(t).dikey || {}, k = look.k ?? d.k ?? K0, pan = look.pan ?? d.pan ?? 0;
    const fullH = H, fullW = H * 16 / (9 * k), ox = (fullW - W) / 2 + pan * fullW;
    cam.fov = 2 * Math.atan(k * Math.tan(fov0 * Math.PI / 360)) * 180 / Math.PI; cam.aspect = fullW / fullH;
    cam.setViewOffset(fullW, fullH, ox, 0, W, H);
    const s = H / (k * 1080);
    ov = { s, sy: s, x: -ox, y: (H - 1080 * s) / 2 };
    globalThis.__VIEW = { x0: ox / s, x1: (ox + W) / s, y0: -ov.y / s, y1: (H - ov.y) / s };
  }
  cam.updateProjectionMatrix();
  post.render(scene, cam, look, t);
  if (DIKEY) { cam.clearViewOffset(); cam.fov = fov0; cam.aspect = asp0; cam.updateProjectionMatrix(); }
  g.globalAlpha = 1; g.drawImage(glc, 0, 0);
  if (story.overlay) { g.save(); g.translate(ov.x, ov.y); g.scale(ov.s, ov.sy); story.overlay(g, t, ctx, look); g.restore(); }
};
window.__meta = { DIKEY, DUR: story.DUR, FPS: story.FPS || 30, NAME: story.NAME || STORY, W, H, CUES: (story.CUES || []).map(c => ({ ...c, t: +zmap(c.t, 1, 0).toFixed(3) })), LINES: story.LINES || [], SHOTS: story.SHOTS || [],
  QUIET: (story.QUIET || []).map(([a, b, ...r]) => [+zmap(a, 1, 0).toFixed(3), +zmap(b, 1, 0).toFixed(3), ...r]), ZAMAN: ZK,
  // black typed cards and chapter cards: the vertical video shows no subtitle over them (user, 2026-12-15)
  KARTLAR: (story.SHOTS || []).filter(s => s.mod === 'kart' || s.mod === 'bolum').map(s => [+zmap(s.t0, 1, 0).toFixed(3), +zmap(s.t1, 1, 0).toFixed(3)]) };
window.__ready = true;
if (q.has('t')) window.render(+q.get('t'));
else if (!q.has('capture')) { const t0 = performance.now(); const loop = () => { window.render(((performance.now() - t0) / 1000) % story.DUR); requestAnimationFrame(loop); }; loop(); }
