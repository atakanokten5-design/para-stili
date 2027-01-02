import * as THREE from './lib/three.module.js';
import * as T from './toon.js';
import * as P from './paint.js';
import { SHOTS, TOTAL, shotAt, camAt, dofAt, LIGHTS, lightFor, actorsAt, worldAt, fxAt } from './story.js';

const W = 1080, H = 1920;
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.08, 1500);
const rx = (a) => a * Math.PI / 180;

// ---------- materials ----------
const grad = (() => { const d = new Uint8Array([90, 90, 90, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 2, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const texM = (c, rx_ = 1, ry_ = 1, color = '#ffffff') => toon({ map: P.tex(c, rx_, ry_), color });
const M = {
  plank: texM(P.planks(1), 1, 6), beam: texM(P.beam(2), 1, 2), beamDark: texM(P.beam(3, [28, 36, 30]), 1, 2),
  rot: texM(P.rotten(4), 1, 1), rotB: texM(P.rotten(14), 1, 1),
  stone: texM(P.stone(4), 1, 1), stoneMoss: texM(P.mossy(P.stone(4), 5, 1.2), 1, 1),
  grass: texM(P.grass(6), 40, 40), dirt: texM(P.dirt(7), 6, 30), plaster: texM(P.plaster(8), 1, 1), plaster2: texM(P.plaster(18, 28), 1, 1),
  roof: texM(P.roof(9), 2, 2), marble: texM(P.marble(10), 1, 1), marbleTop: toon({ color: '#ece2cf' }),
  trunk: toon({ color: '#6a4a32' }), cypress: toon({ color: '#3f6b36' }), pine: toon({ color: '#5c8a3c' }), bush: toon({ color: '#6c9a42' }),
  hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#86ad60' }), mount: toon({ color: '#8fa7b8' }), snow: toon({ color: '#f4f6fa' }),
  iron: toon({ color: '#5c5a57' }), bronze: toon({ color: '#b08a4a' }), wood: toon({ color: '#7a5434' }), door: toon({ color: '#5a3a24' }),
  window: toon({ color: '#2b2430' }), red: toon({ color: '#b8282b' }),
};
M.banner = new THREE.MeshToonMaterial({ gradientMap: grad, map: P.tex(P.banner()), alphaTest: 0.5, side: THREE.DoubleSide });
// helmet
const helmetIn = P.tex(P.helmetInside()); helmetIn.wrapS = helmetIn.wrapT = THREE.ClampToEdgeWrapping;
M.helmIn = new THREE.MeshToonMaterial({ gradientMap: grad, map: helmetIn, side: THREE.BackSide });
M.helmOut = toon({ color: '#8f8a7e' });

// ---------- ink / normal-depth contract ----------
const NOINK = 'noink'; // userData flag: never outlined (cards, fx, water handled specially)
const ndMat = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vN; varying float vD; void main(){ vN = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); vD = -mv.z; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; gl_FragColor = vec4(n*.5+.5, vD); }`,
  side: THREE.DoubleSide,
});
const cardNd = (map) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map } },
  vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }`,
  side: THREE.DoubleSide,
});
const waterNd = new THREE.ShaderMaterial({
  vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(.5,1.,.5,vD); }`,
});

// ---------- helpers ----------
const add = (geo, mat, x = 0, y = 0, z = 0, parent = scene, opts = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true; parent.add(m); return m;
};
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const uvScale = (geo, su, sv) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * su, uv.getY(i) * sv); return geo; };
/** box with world-scaled UVs per face (texel density 1 tile per `t` metres) */
const tbox = (w, h, d, t = 2) => {
  const g = box(w, h, d), uv = g.attributes.uv;
  const dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0] / t, uv.getY(i) * dims[f][1] / t); }
  return g;
};

// ---------- sky ----------
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 top, hor, sunDir, sunCol; uniform float sunSize; varying vec3 vP;
    void main(){ float h = clamp(vP.y,0.,1.); vec3 c = mix(hor, top, pow(h, .55)); if(vP.y<0.) c = hor;
      float s = dot(normalize(vP), normalize(sunDir)); c += sunCol * (smoothstep(1.-sunSize, 1.-sunSize*.6, s) + .35*pow(max(s,0.), 24.)*step(.001,sunSize));
      gl_FragColor = vec4(c,1.); }`,
}));
sky.userData.sky = true; scene.add(sky);

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
scene.fog = new THREE.Fog('#ffffff', 40, 600);

// ---------- world ----------
// Paris quay, 1925. Units: metres. Near quay y=0 (z > -14), river z -14..-46, far bank z < -46, tower at (0,0,-150).
const DECK = 0;
const world = new THREE.Group(); scene.add(world);
M.cobble = texM(P.cobble(21), 30, 30); M.cobbleFar = texM(P.cobble(24), 60, 30);
M.fac = texM(P.facade(22), 3, 2); M.facN = texM(P.facade(22, true), 3, 2);
M.fac2 = texM(P.facade(25, false, 32), 3, 2); M.fac2N = texM(P.facade(25, true, 32), 3, 2);
M.mans = texM(P.mansard(23), 4, 1);
M.tower = new THREE.MeshToonMaterial({ gradientMap: grad, map: P.tex(P.lattice(20)), alphaTest: 0.5, side: THREE.DoubleSide, color: '#ffffff' });
M.towerSolid = toon({ color: '#7a5340' });
M.lampOn = new THREE.MeshBasicMaterial({ color: '#ffe7a0' });
M.trainBody = toon({ color: '#2f5a44' }); M.trainRoof = toon({ color: '#3a3438' }); M.trainWin = new THREE.MeshBasicMaterial({ color: '#ffd77a' });
M.police = toon({ color: '#2d4a86' }); M.awning = toon({ color: '#b3323a' }); M.gold = toon({ color: '#d9a845' });
M.quay = texM(P.stone(33, 38, 12, 62, 96, 48), 20, 2); M.leaf = toon({ color: '#5f8d3e' }); M.leaf2 = toon({ color: '#77a04a' });
const texSet = (m, rx_, ry_) => { const mm = m.clone(); mm.map = m.map.clone(); mm.map.repeat.set(rx_, ry_); mm.map.needsUpdate = true; return mm; };
// river
const waterU = { t: { value: 0 }, deep: { value: new THREE.Color('#2f6f8f') }, shal: { value: new THREE.Color('#5fa8bf') }, glint: { value: new THREE.Color('#e9f6ff') } };
const waterMat = new THREE.ShaderMaterial({
  uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...waterU }, fog: true,
  vertexShader: `#include <fog_pars_vertex>
    varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vec4 mvPosition = viewMatrix*w; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `#include <fog_pars_fragment>
    uniform float t; uniform vec3 deep, shal, glint; varying vec3 vW;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }
    void main(){ vec2 p = vW.xz*vec2(.12,.35) + vec2(-t*.25, 0.);
      float n = noise(p) * .6 + noise(p*2.3 + 7.) * .4;
      vec3 c = mix(deep, shal, .3 + .45*n);
      float streak = smoothstep(.72, .78, noise(vW.xz*vec2(.09,.8) + vec2(-t*.6, 0.)));
      c = mix(c, glint, streak*.7);
      gl_FragColor = vec4(c,1.);
      #include <fog_fragment>
    }`,
});
const water = new THREE.Mesh(new THREE.PlaneGeometry(2400, 32), waterMat); water.rotation.x = -Math.PI / 2; water.position.set(0, -2.2, -30);
water.userData.nd = waterNd; scene.add(water);
// ground: near quay (cobble) and far bank
const gNear = add(new THREE.PlaneGeometry(2400, 1200), M.cobble, 0, 0, 586, world, { cast: false }); gNear.rotation.x = -Math.PI / 2;
M.cobble.map.repeat.set(1200, 600);
const gFar = add(new THREE.PlaneGeometry(2400, 1200), texSet(M.grass, 300, 150), 0, 0, -646, world, { cast: false }); gFar.rotation.x = -Math.PI / 2;
const farRoad = add(new THREE.PlaneGeometry(2400, 10), texSet(M.cobble, 480, 2), 0, 0.02, -52, world, { cast: false }); farRoad.rotation.x = -Math.PI / 2;
// quay walls
for (const z of [-14, -46]) add(tbox(2400, 2.6, 0.8, 2), texSet(M.quay, 400, 1), 0, -1.2, z + (z < -20 ? -0.4 : 0.4), world, { cast: false });
add(tbox(2400, 0.35, 1.2, 2), M.marbleTop, 0, 0.05, -14.2, world);
// stone parapet along the near quay, with gaps
for (let x = -120; x < 120; x += 8) add(tbox(6.6, 0.9, 0.55, 1.5), M.stone, x, 0.45, -13.8, world);
// lamp posts
const lamps = [];
const lamp = (x, z) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); world.add(g);
  add(new THREE.CylinderGeometry(0.09, 0.16, 4.2, 8), M.iron, 0, 2.1, 0, g);
  add(new THREE.CylinderGeometry(0.28, 0.32, 0.3, 8), M.iron, 0, 0.15, 0, g);
  const glass = add(new THREE.CylinderGeometry(0.3, 0.2, 0.6, 6), M.lampOn, 0, 4.5, 0, g); glass.userData.ndSkip = false;
  add(new THREE.ConeGeometry(0.42, 0.35, 6), M.iron, 0, 4.98, 0, g);
  lamps.push(glass); return g;
};
for (let x = -100; x <= 100; x += 12) if (Math.abs(x + 6) > 7) lamp(x + 6, -12.6);
// ---- the tower (far bank) ----
const TOWER = new THREE.Vector3(0, 0, -150);
const tower = new THREE.Group(); tower.position.copy(TOWER); world.add(tower);
const frustum = (rt, rb, h, y, rep, parent = tower) => {
  const g = new THREE.CylinderGeometry(rt, rb, h, 4, 1, true); uvScale(g, rep[0], rep[1]);
  const m = add(g, M.tower, 0, y, 0, parent); m.rotation.y = Math.PI / 4; return m;
};
for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
  const leg = new THREE.Group(); leg.position.set(sx * 12.2, 13, sz * 12.2); leg.rotation.set(-sz * 0.33, 0, sx * 0.33); tower.add(leg);
  frustum(2.3, 3.6, 27, 0, [2, 6], leg);
  add(tbox(8.5, 1.2, 8.5, 2), M.towerSolid, 0, -13.2, 0, leg);
}
for (let k = 0; k < 4; k++) { // arches between the legs
  const a = add(new THREE.TorusGeometry(10.5, 0.55, 6, 28, Math.PI), M.towerSolid, 0, 11.5, 0, tower);
  const ang = k * Math.PI / 2; a.position.set(Math.sin(ang) * 14.2, 10, Math.cos(ang) * 14.2); a.rotation.y = ang;
}
add(tbox(26, 2.6, 26, 2), M.towerSolid, 0, 26.2, 0, tower);
add(tbox(27.5, 0.5, 27.5, 2), M.gold, 0, 27.7, 0, tower);
frustum(6.4, 12.6, 30, 42.5, [4, 6]);
add(tbox(13.5, 1.8, 13.5, 2), M.towerSolid, 0, 58, 0, tower);
frustum(1.6, 6.2, 44, 81, [3, 10]);
add(tbox(3.8, 3.2, 3.8, 1.5), M.towerSolid, 0, 104, 0, tower);
add(new THREE.CylinderGeometry(0.12, 0.35, 9, 6), M.iron, 0, 110, 0, tower);
const flag = add(new THREE.PlaneGeometry(2.6, 1.6, 6, 2), M.red, 1.35, 113.2, 0, tower); flag.material = new THREE.MeshToonMaterial({ gradientMap: grad, color: '#c63a3e', side: THREE.DoubleSide });
// ---- city blocks on the far bank ----
const blocks = [];
const block = (x, z, w, d, h, rot, mat, matN) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; world.add(g);
  const bm = add(tbox(w, h, d, 3), mat, 0, h / 2, 0, g); bm.userData.day = mat; bm.userData.night = matN;
  const rf = add(new THREE.CylinderGeometry(Math.hypot(w, d) / 2 * 0.86, Math.hypot(w, d) / 2 * 1.0, 3.2, 4, 1), M.mans, 0, h + 1.6, 0, g); rf.rotation.y = Math.PI / 4; rf.scale.set(w / Math.hypot(w, d) * 1.414, 1, d / Math.hypot(w, d) * 1.414);
  add(tbox(w + 0.5, 0.35, d + 0.5, 1.5), M.marbleTop, 0, h, 0, g);
  blocks.push(bm); return g;
};
{ const r = P.rng(71);
  for (let i = 0; i < 26; i++) { const x = -170 + i * 13 + r() * 4; if (Math.abs(x) < 30) continue; block(x, -64 - r() * 10, 11 + r() * 2, 14, 15 + r() * 5, 0, i % 2 ? M.fac : M.fac2, i % 2 ? M.facN : M.fac2N); }
  for (let i = 0; i < 20; i++) { const x = -200 + i * 20 + r() * 6; if (Math.abs(x) < 45) continue; block(x, -110 - r() * 40, 16, 16, 16 + r() * 6, r() * 0.3, i % 2 ? M.fac2 : M.fac, i % 2 ? M.fac2N : M.facN); }
}
// trees on the far bank (round, painted)
const tree = (x, z, h = 6, s = 1) => { const g = new THREE.Group(); g.position.set(x, 0, z); world.add(g); add(new THREE.CylinderGeometry(0.2, 0.3, h, 6), M.trunk, 0, h / 2, 0, g); const c = add(new THREE.SphereGeometry(2.4 * s, 12, 10), s > 1 ? M.leaf2 : M.leaf, 0, h + 1.2, 0, g); c.scale.y = 0.85; return g; };
{ const r = P.rng(44); for (let i = 0; i < 40; i++) { const x = -160 + i * 8 + r() * 3; if (Math.abs(x) < 20) continue; tree(x, -49.5 - r() * 1.5, 4.5 + r() * 2, 1 + r() * 0.3); }
  for (let i = 0; i < 24; i++) { const a = r() * 6.28, d = 24 + r() * 20; tree(TOWER.x + Math.cos(a) * d * 1.6, TOWER.z + Math.sin(a) * d * 0.7, 6 + r() * 3, 1.3); } }
// ---- hotel (near side, facade faces -x) ----
const hotel = new THREE.Group(); hotel.position.set(30, 0, 6); hotel.rotation.y = -Math.PI / 2; world.add(hotel);
{ const bm = add(tbox(36, 22, 14, 3), M.fac, 0, 11, -7, hotel); bm.userData.day = M.fac; bm.userData.night = M.facN; blocks.push(bm);
  add(tbox(36.5, 0.5, 14.5, 1.5), M.marbleTop, 0, 22, -7, hotel);
  const rf = add(new THREE.CylinderGeometry(19, 22, 4, 4, 1), M.mans, 0, 24, -7, hotel); rf.rotation.y = Math.PI / 4; rf.scale.set(1.35, 1, 0.5);
  for (let i = -3; i <= 3; i++) { const c = add(new THREE.CylinderGeometry(0.45, 0.52, 7, 14), M.marble, i * 3.2, 3.5, 0.6, hotel); }
  add(tbox(23, 0.9, 2.2, 2), M.marbleTop, 0, 7.4, 0.6, hotel);
  add(tbox(3.2, 4.6, 0.3, 1.2), M.door, 0, 2.3, 0.05, hotel);
  const aw = add(tbox(6, 0.25, 3.2, 1.5), M.awning, 0, 4.9, 1.9, hotel); aw.rotation.x = 0.2;
  for (const s of [-1, 1]) add(new THREE.CylinderGeometry(0.06, 0.06, 4.8, 6), M.gold, s * 2.8, 2.4, 3.3, hotel);
  add(tbox(26, 0.35, 3.6, 1.5), M.marbleTop, 0, 0.17, 1.8, hotel);
  add(new THREE.PlaneGeometry(4, 6), M.awning, 0, 0.36, 4.4, hotel).rotation.x = -Math.PI / 2; // red carpet
  for (const s of [-1, 1]) { const pot = add(new THREE.CylinderGeometry(0.5, 0.35, 0.8, 10), M.marbleTop, s * 4.2, 0.75, 2.6, hotel); add(new THREE.SphereGeometry(0.75, 10, 8), M.leaf, s * 4.2, 1.8, 2.6, hotel); }
}
// ---- station platform and a train carriage (near side, x < -30, faces +x) ----
const station = new THREE.Group(); station.position.set(-40, 0, 4); world.add(station);
{ add(tbox(8, 0.6, 40, 2), M.stone, 2, 0.3, 0, station);
  for (const x of [-3.6, -2.2]) add(tbox(0.18, 0.2, 60, 1), M.iron, x, 0.1, 0, station);
  const car = new THREE.Group(); car.position.set(-2.9, 0.5, 0); station.add(car); station.userData.car = car;
  add(tbox(3.2, 3.2, 18, 2), M.trainBody, 0, 2.2, 0, car);
  const roofG2 = add(new THREE.CylinderGeometry(1.9, 1.9, 18.2, 16, 1, false, 0, Math.PI), M.trainRoof, 0, 3.8, 0, car); roofG2.rotation.x = Math.PI / 2; roofG2.rotation.z = -Math.PI / 2; roofG2.scale.set(0.35, 1, 1);
  for (let i = -3; i <= 3; i++) { const w = add(box(0.06, 1.1, 1.6), M.trainWin, 1.62, 2.7, i * 2.4, car, { cast: false }); w.userData.win = true; }
  add(tbox(0.1, 0.25, 18, 1), M.gold, 1.62, 1.75, 0, car);
  for (const z of [-6.5, -4.5, 4.5, 6.5]) { const wh = add(new THREE.CylinderGeometry(0.55, 0.55, 0.25, 16), M.iron, 1.3, 0.55, z, car); wh.rotation.z = Math.PI / 2; }
  for (const z of [-14, 0, 14]) { add(new THREE.CylinderGeometry(0.12, 0.12, 5.5, 8), M.iron, 4.5, 2.75, z, station); }
  add(tbox(4.2, 0.2, 40, 1.5), M.trainRoof, 3.2, 5.6, 0, station).rotation.z = 0.12;
  const clock = add(new THREE.CylinderGeometry(0.6, 0.6, 0.12, 20), M.marbleTop, 4.4, 4.5, 0, station); clock.rotation.z = Math.PI / 2;
}
// ---- police post with a gendarme's booth ----
const booth = new THREE.Group(); booth.position.set(-16, 0, 6); booth.rotation.y = 0.5; world.add(booth);
{ add(tbox(2, 2.8, 2, 2), M.police, 0, 1.4, 0, booth);
  const br = add(new THREE.ConeGeometry(1.7, 0.9, 4), M.trainRoof, 0, 3.25, 0, booth); br.rotation.y = Math.PI / 4;
  add(box(1.2, 1, 0.06), M.window, 0, 1.8, 1.02, booth, { cast: false });
  const bl = add(new THREE.SphereGeometry(0.22, 10, 8), M.lampOn, 0, 3.9, 0, booth); lamps.push(bl);
}
// a few near-side plane trees and benches for depth
{ const r = P.rng(90); for (const [x, z] of [[-8, 9], [8, 11], [18, 8], [-26, 10], [-60, 12], [60, 14]]) tree(x, z, 5.5 + r() * 2, 1.2);
  for (const x of [-4, 12]) { const b = new THREE.Group(); b.position.set(x, 0, -11.5); world.add(b); add(tbox(2.4, 0.15, 0.6, 1), M.wood, 0, 0.55, 0, b); add(tbox(2.4, 0.6, 0.1, 1), M.wood, 0, 0.95, -0.3, b); for (const s of [-1, 1]) add(tbox(0.1, 0.55, 0.6, 1), M.iron, s * 1.1, 0.27, 0, b); } }
// hills + clouds far away
{ const rt = P.rng(45); for (let i = 0; i < 12; i++) { const a = Math.PI + 0.3 + rt() * (Math.PI - 0.6), d = 520 + rt() * 160; const h = add(new THREE.SphereGeometry(90 + rt() * 60, 20, 10), i % 2 ? M.hill : M.hillFar, Math.cos(a) * d, -40, Math.sin(a) * d, world, { cast: false }); h.scale.y = 0.45; } }
const clouds = [];
{ const r = P.rng(90);
  for (let i = 0; i < 14; i++) {
    const c = document.createElement('canvas'); c.width = 600; c.height = 400; const pen = new T.Pen(c.getContext('2d')); pen.ol = 0;
    pen.g.translate(300, 200); pen.g.scale(1.4, 1.2); pen.g.translate(-300, -200); T.fxCloud(pen, i + 1);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.667), new THREE.MeshBasicMaterial({ map: P.tex(c), transparent: true, fog: false, depthWrite: false }));
    const a = -Math.PI * (0.1 + 0.8 * r()), d = 650 + r() * 250; m.position.set(Math.cos(a) * d, 140 + r() * 160, Math.sin(a) * d); m.scale.setScalar(160 + r() * 140);
    m.userData.ndSkip = true; m.renderOrder = -1; scene.add(m); clouds.push(m);
  } }

// ---------- cards ----------
const CW = 1200, CH = 2000, CM = 2.25; // canvas px, card height in metres (design 600x1000 -> 2.25 m)
const cardGeo = new THREE.PlaneGeometry(CM * 0.6, CM); cardGeo.translate(0, CM / 2 - CM * 0.025, 0);
const blobTex = P.tex(P.radial('20,14,30', 0.6));
class Card {
  constructor(scale = 1) {
    [this.c, this.g] = (() => { const c = document.createElement('canvas'); c.width = CW; c.height = CH; return [c, c.getContext('2d')]; })();
    this.t = new THREE.CanvasTexture(this.c); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    this.mat = new THREE.MeshBasicMaterial({ map: this.t, transparent: true, alphaTest: 0.02, side: THREE.DoubleSide, fog: true });
    this.mesh = new THREE.Mesh(cardGeo, this.mat); this.mesh.userData.nd = cardNd(this.t); this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.t, alphaTest: 0.5 });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, fog: true }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.userData.ndSkip = true; this.blob.renderOrder = 1;
    scene.add(this.mesh); scene.add(this.blob); this.key = ''; this.mesh.visible = this.blob.visible = false;
  }
  draw(key, fn) {
    if (key === this.key) return; this.key = key;
    const g = this.g; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW, CH); g.setTransform(CW / 600, 0, 0, CH / 1000, 0, 0);
    const p = new T.Pen(g); fn(p); this.t.needsUpdate = true;
  }
}
const cards = []; const getCard = (i) => cards[i] || (cards[i] = new Card());

// ---------- render targets & post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const rtNd = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtInk = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsGeo = new THREE.PlaneGeometry(2, 2);
const fs = (mat) => { const s = new THREE.Scene(); s.add(new THREE.Mesh(fsGeo, mat)); return s; };
const inkU = { col: { value: rtColor.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, px: { value: 1.6 }, fogCol: { value: new THREE.Color() },
  sat: { value: 1.08 }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, vig: { value: 0.22 }, flash: { value: 0 } };
const inkScene = fs(new THREE.ShaderMaterial({ uniforms: inkU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D col, nd; uniform vec2 res; uniform float px, sat, vig, flash; uniform vec3 fogCol, lift, gain; varying vec2 vUv;
  float edgeAt(vec2 uv, float r){
    vec4 c = texture2D(nd, uv); if (dot(c.rgb,c.rgb) < .01) return 0.; float d = c.a; vec3 n = c.rgb*2.-1.;
    float e = 0.; float rr = r * clamp(7./d, .62, 1.25);
    for (int i=0;i<16;i++){ float a = float(i)*.785398 + (i>7 ? .39 : 0.); float k = i>7 ? .5 : 1.;
      vec2 o = vec2(cos(a), sin(a))*rr*k/res; vec4 s = texture2D(nd, uv+o);
      float ds = s.a; bool card = dot(s.rgb,s.rgb) < .01;
      if (card && ds > 0.) continue;            // character cards: never outlined by the world ink
      if (card) ds = 1e4;                        // sky
      vec3 ns = s.rgb*2.-1.;
      e = max(e, smoothstep(.006, .02, (ds - d)/d));                           // depth jump, near side only
      if (!card && abs(ds-d)/d < .06) e = max(e, smoothstep(.88, .72, dot(n, ns)) * .9); // crease
    }
    return e * (1. - smoothstep(140., 520., d)*.8);
  }
  void main(){
    vec3 c = texture2D(col, vUv).rgb;
    float e = edgeAt(vUv, px);
    c = mix(c, vec3(.012,.01,.014), e);
    if (flash < -0.5) c = vec3(e);
    float l = dot(c, vec3(.299,.587,.114)); c = mix(vec3(l), c, sat);
    c = c*gain + lift;
    vec2 q = vUv-.5; c *= 1. - vig*dot(q*vec2(1.,.75), q*vec2(1.,.75))*2.2;
    c = mix(c, vec3(1.), flash);
    gl_FragColor = vec4(c,1.); }` }));
const dofU = { src: { value: rtInk.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 } };
const dofScene = fs(new THREE.ShaderMaterial({ uniforms: dofU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src, nd; uniform vec2 res; uniform float focus, cinf, near; varying vec2 vUv;
  float coc(vec2 uv){ float d = texture2D(nd, uv).a; if (d <= 0.) d = 2000.; float k = 1. - focus/d; return k > 0. ? cinf*k : min(-k*cinf*near, cinf*1.4); }
  void main(){
    float c0 = coc(vUv);
    if (cinf < .5 || c0 < .6) { gl_FragColor = linearToOutputTexel(vec4(texture2D(src, vUv).rgb, 1.)); return; }
    vec3 acc = vec3(0.); float wsum = 0.;
    for (int i=0;i<48;i++){ float fi = float(i); float r = sqrt((fi+.5)/48.); float a = fi*2.39996;
      vec2 o = vec2(cos(a), sin(a))*r*c0/res; float cs = coc(vUv+o);
      float w = smoothstep(r*c0-1.5, r*c0+.5, cs + .5);
      acc += texture2D(src, vUv+o).rgb*w; wsum += w; }
    gl_FragColor = linearToOutputTexel(vec4(acc/max(wsum,1e-3), 1.)); }` }));
// final copy with sRGB handled by the renderer output (we render to screen with linear->sRGB in the shader chunk)
dofScene.children[0].material.toneMapped = false;

// ---------- per-frame state ----------
const tmpV = new THREE.Vector3();
function applyLight(L, f) {
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi;
  sun.color.set(L.sun); sun.intensity = L.sunI;
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0;
  inkU.sat.value = L.sat; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000');
  waterU.deep.value.set(L.waterDeep); waterU.shal.value.set(L.waterShal); waterU.glint.value.set(L.glint);
}
function placeSun(L, focus) {
  // sun direction from azimuth/elevation in world space
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 80); sun.target.position.copy(focus);
  const ext = L.shadowExt || 30, sc = sun.shadow.camera; sc.left = -ext; sc.right = ext; sc.top = ext; sc.bottom = -ext; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix();
}

function worldState(S, f) {
  const n = !!S.night;
  for (const bm of blocks) bm.material = n ? bm.userData.night : bm.userData.day;
  M.lampOn.color.set(n ? '#ffe39a' : '#efe6c8');
  M.trainWin.color.set(n ? '#ffd77a' : '#8fa4b0');
  station.userData.car.position.z = S.trainZ || 0;
  const pa = flag.geometry.attributes.position; flag.userData.base = flag.userData.base || pa.array.slice();
  for (let i = 0; i < pa.count; i++) { const x = flag.userData.base[i * 3]; pa.setZ(i, Math.sin(f * 0.2 + x * 2.4) * 0.18 * (x + 1.3)); }
  pa.needsUpdate = true;
  waterU.t.value = f / 30;
}

function drawActors(list, cam) {
  cards.forEach((c) => { c.mesh.visible = c.blob.visible = false; });
  list.forEach((a, i) => {
    const c = getCard(i);
    c.draw(a.key, a.draw);
    c.mesh.visible = true; c.mesh.position.set(a.x, a.y, a.z);
    const s = a.s || 1; c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s);
    c.mesh.rotation.set(0, Math.atan2(cam.position.x - a.x, cam.position.z - a.z) + (a.yaw || 0), a.roll || 0);
    c.mat.color.set(a.tint || '#ffffff'); c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false;
    c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false && a.y < (a.ground ?? DECK) + 0.5) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? DECK) + 0.02, a.z); c.blob.scale.set(0.95 * s, 0.6 * s, 1); }
  });
}

const swapForNd = (on) => {
  scene.traverse((o) => {
    if (!o.isMesh) return;
    if (on) {
      o.userData.mat0 = o.material;
      if (o.userData.ndSkip) { o.userData.vis0 = o.visible; o.visible = false; return; }
      if (o === sky || o.userData.sky) { o.userData.vis0 = o.visible; o.visible = false; return; }
      o.material = o.userData.nd || ndMat;
    } else {
      o.material = o.userData.mat0; if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; }
    }
  });
};

window.renderFrame = (f) => {
  const S = shotAt(f), L = lightFor(S, f), C = camAt(f);
  applyLight(L, f);
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  const W_ = worldAt(f); worldState(W_, f);
  placeSun(L, new THREE.Vector3(...(C.shadowAt || C.look)));
  drawActors([...actorsAt(f, T), ...fxAt(f, T)], camera);
  sky.position.copy(camera.position);
  for (const c of clouds) c.quaternion.copy(camera.quaternion);
  // pass A: colour
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  // pass B: normal + depth
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  if (window.DEBUG_ND) { const dm = new THREE.MeshBasicMaterial({ map: rtNd.texture }); const ds = fs(dm); renderer.setRenderTarget(null); renderer.render(ds, fsCam); return true; }
  // ink + grade
  const D = dofAt(f);
  inkU.px.value = 2.5; inkU.flash.value = window.DEBUG_E ? -1 : (C.flash || 0); inkU.vig.value = L.vig ?? 0.22;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  // lens
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf; dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  return true;
};
window.TOTAL = TOTAL;
window.ready = true;
