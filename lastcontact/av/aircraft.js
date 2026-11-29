// LAST CONTACT — load ANY aircraft model so it always flies NOSE FIRST (owner 2026-11-29: "the plane flies backwards").
// Sketchfab models come with random axes: nose along +X, -X, +Z or -Z, Z-up or Y-up, in cm or m. This wraps the model
// in a Group with ONE fixed convention used by every scene:
//     nose = -Z, up = +Y, wheels on y = 0, centred, real length in metres.
// Then `aircraft.rotation.y = Math.atan2(-d.x, -d.z)` (d = direction of motion) points the nose along the motion,
// the same `hdg()` the scenes already use for the procedural 767.
//
// How the nose is found automatically: the up axis is the model's thinnest extent; the TAIL is where the highest
// points are (the vertical fin), so the fin's offset from the centre gives the fuselage axis and the tail side;
// the nose is the opposite end. Overrides for odd models (helicopters, models with tall props): pass
// {flip:true} or {noseAxis:'+x'|'-x'|'+z'|'-z'} or put them in OVERRIDES below.
//
// Usage:
//   import { loadAircraft, assertNoseFirst } from './aircraft.js';
//   const jet = await loadAircraft('models/md11_ups/model.glb', { length: 61.6 });   // MD-11 = 61.6 m
//   scene.add(jet);
//   // in the pose function, after setting rotation.y from the motion direction d:
//   assertNoseFirst(jet, d);           // throws in the render log if the nose points against the motion
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

export const OVERRIDES = {            // model folder name -> options; fill in when a render check shows a wrong pick
  robinson_r66: { noseAxis: '+z' },  // helicopter: main rotor is the highest part, auto-pick is wrong -> fixed by hand (checked 2026-11-29)
};
export const LENGTH_M = {             // real lengths (m) for scaling
  a220: 35.0, a300: 54.1, a320: 37.6, a330: 63.7, a350: 66.8, atr42: 22.7, atr72: 27.2, b737: 33.6, b737_800: 39.5,
  b747: 70.6, b747_8: 76.3, b757: 47.3, b767: 54.9, b777: 63.7, b787: 56.7, c172: 8.3, citationx: 22.0, crj900: 36.2,
  dash8: 32.8, dc10: 55.5, learjet45: 17.8, learjet55: 16.8, md11: 61.6, md11_ups: 61.6, pc12: 14.4, robinson_r66: 11.6, sr22: 7.9,
};

function samplePoints(root, max = 60000) {
  root.updateMatrixWorld(true);
  const pts = []; const v = new THREE.Vector3();
  root.traverse(o => {
    if (!o.isMesh || !o.geometry?.attributes?.position) return;
    const p = o.geometry.attributes.position, step = Math.max(1, Math.floor(p.count / 4000));
    for (let i = 0; i < p.count; i += step) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld); pts.push(v.clone()); }
  });
  return pts.length > max ? pts.filter((_, i) => i % Math.ceil(pts.length / max) === 0) : pts;
}

export function normalizeAircraft(model, opt = {}) {
  const inner = new THREE.Group(); inner.add(model);
  let pts = samplePoints(inner);
  let box = new THREE.Box3().setFromPoints(pts), size = box.getSize(new THREE.Vector3());
  // 1) up axis = thinnest extent; make it +Y
  if (size.z < size.y && size.z <= size.x) model.rotation.x -= Math.PI / 2;       // Z-up model
  else if (size.x < size.y && size.x <= size.z) model.rotation.z += Math.PI / 2;  // X-up (rare)
  pts = samplePoints(inner); box = new THREE.Box3().setFromPoints(pts); size = box.getSize(new THREE.Vector3());
  const c = box.getCenter(new THREE.Vector3());
  // if it ended upside down (fin below the centre), flip
  const yTop = box.max.y - 0.08 * size.y, yBot = box.min.y + 0.08 * size.y;
  const top = pts.filter(p => p.y >= yTop), bot = pts.filter(p => p.y <= yBot);
  // 2) find the tail = centroid of the highest 8 % of points, relative to the centre
  const cen = a => a.reduce((s, p) => s.add(p), new THREE.Vector3()).divideScalar(Math.max(1, a.length));
  const t = cen(top).sub(c);
  let axis, sign;                                       // axis/sign of the NOSE
  const na = opt.noseAxis ?? OVERRIDES[opt.name]?.noseAxis;
  if (na) { axis = na[1]; sign = na[0] === '+' ? 1 : -1; }
  else if (Math.abs(t.x) / size.x > Math.abs(t.z) / size.z) { axis = 'x'; sign = -Math.sign(t.x) || 1; }
  else { axis = 'z'; sign = -Math.sign(t.z) || 1; }
  if (opt.flip || OVERRIDES[opt.name]?.flip) sign = -sign;
  // 3) rotate so the nose points to -Z
  const yaw = axis === 'z' ? (sign < 0 ? 0 : Math.PI) : (sign > 0 ? Math.PI / 2 : -Math.PI / 2);
  const outer = new THREE.Group(); outer.add(inner); inner.rotation.y = yaw;
  // 4) scale to the real length, wheels on y=0, centred
  pts = samplePoints(outer); box = new THREE.Box3().setFromPoints(pts); size = box.getSize(new THREE.Vector3());
  const L = opt.length ?? LENGTH_M[opt.name];
  if (L) inner.scale.multiplyScalar(L / size.z);
  pts = samplePoints(outer); box = new THREE.Box3().setFromPoints(pts);
  const cc = box.getCenter(new THREE.Vector3());
  inner.position.set(-cc.x, -box.min.y, -cc.z);
  const g = new THREE.Group(); g.add(outer);
  g.userData.aircraft = { name: opt.name, noseAxisInFile: (sign > 0 ? '+' : '-') + axis, finOffset: t.toArray().map(x => +x.toFixed(2)), lengthM: L ?? null };
  console.log('[aircraft]', JSON.stringify(g.userData.aircraft));
  return g;   // nose -Z, up +Y; rotate THIS group with rotation.y = atan2(-d.x, -d.z)
}

export async function loadAircraft(url, opt = {}) {
  const name = opt.name ?? url.split('/').slice(-2, -1)[0];
  const gltf = await new GLTFLoader().loadAsync(url);
  gltf.scene.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return normalizeAircraft(gltf.scene, { ...opt, name });
}

// Nose direction of a normalized aircraft in world space (horizontal).
export function noseDir(ac) { const d = new THREE.Vector3(0, 0, -1).applyQuaternion(ac.getWorldQuaternion(new THREE.Quaternion())); d.y = 0; return d.normalize(); }
// Call every frame (or on sample frames) with the motion direction: logs + throws when the aircraft moves tail-first.
// Allowed exception: pushback / sliding backwards — pass {reverse:true} for those shots.
export function assertNoseFirst(ac, motion, { reverse = false, label = '' } = {}) {
  const m = motion.clone(); m.y = 0; if (m.length() < 1e-4) return;
  const dot = noseDir(ac).dot(m.normalize());
  if (!reverse && dot < 0.5) { const msg = `[aircraft] NOSE-FIRST FAIL ${label} dot=${dot.toFixed(2)}`; console.error(msg); throw new Error(msg); }
}
