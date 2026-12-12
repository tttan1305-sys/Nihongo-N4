import * as THREE from 'three';

// ---------- Vật liệu kiểu hoạt hình (toon) + viền đen ----------
const grad = (() => {
  const d = new Uint8Array([90, 170, 255]);
  const t = new THREE.DataTexture(d, 3, 1, THREE.RedFormat);
  t.minFilter = t.magFilter = THREE.NearestFilter;
  t.needsUpdate = true;
  return t;
})();
const mats = new Map();
export function toon(color, opts = {}) {
  const k = color + JSON.stringify(opts);
  if (!mats.has(k)) mats.set(k, new THREE.MeshToonMaterial({ color, gradientMap: grad, ...opts }));
  return mats.get(k);
}
const lineMat = new THREE.MeshBasicMaterial({ color: 0x1a1426, side: THREE.BackSide });

export function mesh(geo, color, { outline = 0.04, opts } = {}) {
  const m = new THREE.Mesh(geo, toon(color, opts));
  m.castShadow = true;
  m.receiveShadow = true;
  if (outline > 0) {
    const o = new THREE.Mesh(geo, lineMat);
    o.scale.setScalar(1 + outline);
    m.add(o);
  }
  return m;
}
export function at(obj, x, y, z, parent) {
  obj.position.set(x, y, z);
  if (parent) parent.add(obj);
  return obj;
}
export const box = (w, h, d, c, o) => mesh(new THREE.BoxGeometry(w, h, d), c, o);
export const cyl = (rt, rb, h, c, seg = 16, o) => mesh(new THREE.CylinderGeometry(rt, rb, h, seg), c, o);
export const cone = (r, h, c, seg = 16, o) => mesh(new THREE.ConeGeometry(r, h, seg), c, o);
export const ball = (r, c, o) => mesh(new THREE.SphereGeometry(r, 24, 16), c, o);

// ---------- Kiến trúc ----------
export function torii(color = 0xe0402a, s = 1) {
  const g = new THREE.Group();
  for (const x of [-1, 1]) at(cyl(0.12, 0.14, 2.4, color), x * 0.9, 1.2, 0, g);
  at(box(2.6, 0.18, 0.3, 0x2a2026), 0, 2.45, 0, g);
  at(box(2.3, 0.14, 0.24, color), 0, 2.28, 0, g);
  at(box(2.1, 0.12, 0.18, color), 0, 1.9, 0, g);
  for (const x of [-1, 1]) at(box(0.34, 0.2, 0.34, 0x2a2026), x * 0.9, 0.1, 0, g);
  g.scale.setScalar(s);
  return g;
}
function roof(w, h, color) {
  const r = cone(w, h, color, 4);
  r.rotation.y = Math.PI / 4;
  return r;
}
export function pagoda(levels = 5, wall = 0xc8462e, roofC = 0x3a3f4a, s = 1) {
  const g = new THREE.Group();
  let y = 0;
  at(box(2.2, 0.4, 2.2, 0x8b8b8b), 0, 0.2, 0, g);
  y = 0.4;
  for (let i = 0; i < levels; i++) {
    const w = 1.5 - i * 0.16;
    at(box(w, 0.7, w, wall), 0, y + 0.35, 0, g);
    at(roof(w * 1.15, 0.45, roofC), 0, y + 0.85, 0, g);
    y += 0.95;
  }
  at(cyl(0.04, 0.06, 1.1, 0xd4a72c, 8), 0, y + 0.4, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function goldenPavilion(s = 1) {
  const g = new THREE.Group();
  at(box(3, 1, 2.2, 0xf2ead8), 0, 0.5, 0, g);
  at(box(3.6, 0.15, 2.8, 0x3a3226), 0, 1.05, 0, g);
  at(box(2.6, 0.9, 2, 0xe8b931, { opts: { emissive: 0x3a2a00 } }), 0, 1.55, 0, g);
  at(box(3.2, 0.15, 2.6, 0x3a3226), 0, 2.05, 0, g);
  at(box(1.8, 0.8, 1.5, 0xf0c63a, { opts: { emissive: 0x3a2a00 } }), 0, 2.5, 0, g);
  at(roof(1.9, 0.9, 0x3a3226), 0, 3.3, 0, g);
  at(ball(0.18, 0xffd84a), 0, 3.85, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function castle(s = 1) {
  const g = new THREE.Group();
  const base = cyl(2.0, 2.6, 1.6, 0x9a958c, 4);
  base.rotation.y = Math.PI / 4;
  at(base, 0, 0.8, 0, g);
  const tiers = [[2.6, 1.0], [2.1, 0.9], [1.6, 0.85], [1.1, 0.8]];
  let y = 1.6;
  for (const [w, h] of tiers) {
    at(box(w, h, w * 0.85, 0xf6f4ee), 0, y + h / 2, 0, g);
    at(roof(w * 0.85, 0.5, 0x2f8f78), 0, y + h + 0.2, 0, g);
    y += h + 0.25;
  }
  for (const x of [-0.3, 0.3]) at(cone(0.08, 0.3, 0xe8b931, 6), x, y + 0.25, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function gassho(s = 1) {
  const g = new THREE.Group();
  at(box(2, 0.9, 1.4, 0x6e4a2e), 0, 0.45, 0, g);
  const shape = new THREE.Shape();
  shape.moveTo(-1.3, 0); shape.lineTo(0, 2); shape.lineTo(1.3, 0); shape.lineTo(-1.3, 0);
  const geo = new THREE.ExtrudeGeometry(shape, { depth: 1.7, bevelEnabled: false });
  geo.translate(0, 0, -0.85);
  const r = mesh(geo, 0xb08a4a);
  r.rotation.y = Math.PI / 2;
  at(r, 0, 0.9, 0, g);
  at(box(0.5, 0.4, 0.05, 0xfff2b0, { outline: 0, opts: { emissive: 0x806020 } }), 0, 0.5, 0.72, g);
  g.scale.setScalar(s);
  return g;
}
export function machiya(color = 0x7a4b2a, s = 1) {
  const g = new THREE.Group();
  at(box(1.6, 0.9, 1.2, color), 0, 0.45, 0, g);
  const r = cyl(0.01, 1.2, 0.5, 0x3d4250, 4);
  r.rotation.y = Math.PI / 4;
  r.scale.set(1.3, 1, 1);
  at(r, 0, 1.15, 0, g);
  at(box(0.06, 0.6, 0.02, 0xe85a3a, { outline: 0 }), 0.5, 0.5, 0.62, g);
  g.scale.setScalar(s);
  return g;
}
export function tokyoTower(s = 1) {
  const g = new THREE.Group();
  const cols = [0xe8542e, 0xf5f2ea];
  let y = 0;
  const segs = [[1.3, 0.9, 1.6], [0.9, 0.55, 1.4], [0.55, 0.3, 1.4], [0.3, 0.12, 1.4], [0.12, 0.03, 1.2]];
  segs.forEach(([b, t, h], i) => {
    const p = cyl(t, b, h, cols[i % 2], 4);
    p.rotation.y = Math.PI / 4;
    at(p, 0, y + h / 2, 0, g);
    y += h;
    if (i === 1) at(box(1.0, 0.25, 1.0, 0xf5f2ea), 0, y, 0, g);
  });
  g.scale.setScalar(s);
  return g;
}
export function bigHall(s = 1) { // Todai-ji
  const g = new THREE.Group();
  at(box(4, 0.3, 3, 0x9a958c), 0, 0.15, 0, g);
  at(box(3.4, 1.4, 2.4, 0x6b3a26), 0, 1.0, 0, g);
  const r = roof(2.9, 1.0, 0x3a3226);
  r.scale.set(1.25, 1, 0.9);
  at(r, 0, 2.2, 0, g);
  at(box(3.8, 0.12, 2.8, 0x3a3226), 0, 1.75, 0, g);
  for (const x of [-1.2, 1.2]) at(cone(0.1, 0.35, 0xe8b931, 6), x, 2.6, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function fuji(s = 1) {
  const g = new THREE.Group();
  const m = cone(6, 5, 0x5b6f9a, 32, { outline: 0.01 });
  at(m, 0, 2.5, 0, g);
  at(cone(2.3, 1.95, 0xffffff, 32, { outline: 0.01 }), 0, 4.03, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function sakura(s = 1) {
  const g = new THREE.Group();
  at(cyl(0.08, 0.13, 1, 0x5a3a2a, 8), 0, 0.5, 0, g);
  for (const [x, y, z, r] of [[0, 1.3, 0, 0.6], [0.4, 1.1, 0.2, 0.45], [-0.4, 1.15, -0.1, 0.45], [0.1, 1.2, -0.4, 0.4]]) {
    at(ball(r, 0xf6b6cc, { outline: 0.03 }), x, y, z, g);
  }
  g.scale.setScalar(s);
  return g;
}
export function pine(s = 1) {
  const g = new THREE.Group();
  at(cyl(0.07, 0.1, 0.6, 0x5a3a2a, 8), 0, 0.3, 0, g);
  at(cone(0.6, 0.9, 0x2f7a4a, 8), 0, 0.9, 0, g);
  at(cone(0.45, 0.8, 0x358a52, 8), 0, 1.35, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function bamboo(s = 1) {
  const g = new THREE.Group();
  for (let i = 0; i < 5; i++) {
    const h = 2.4 + Math.random() * 1.4;
    const b = cyl(0.05, 0.06, h, 0x6fbf5a, 6, { outline: 0.02 });
    at(b, (Math.random() - 0.5) * 0.8, h / 2, (Math.random() - 0.5) * 0.8, g);
    at(ball(0.3, 0x58a848, { outline: 0.02 }), b.position.x, h, b.position.z, g);
  }
  g.scale.setScalar(s);
  return g;
}
export function lantern(s = 1) {
  const g = new THREE.Group();
  at(cyl(0.12, 0.18, 0.5, 0x9a958c, 6), 0, 0.25, 0, g);
  at(box(0.36, 0.3, 0.36, 0xfff0a0, { opts: { emissive: 0x7a5a10 } }), 0, 0.65, 0, g);
  at(roof(0.4, 0.25, 0x8a857c), 0, 0.92, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function deer(s = 1) {
  const g = new THREE.Group();
  at(box(0.6, 0.3, 0.25, 0xb07a44), 0, 0.55, 0, g);
  for (const [x, z] of [[-0.22, -0.08], [-0.22, 0.08], [0.22, -0.08], [0.22, 0.08]]) at(cyl(0.03, 0.03, 0.4, 0x8a5a30, 6), x, 0.2, z, g);
  at(box(0.12, 0.3, 0.12, 0xb07a44), 0.32, 0.8, 0, g);
  at(box(0.25, 0.14, 0.14, 0xb07a44), 0.42, 0.98, 0, g);
  g.scale.setScalar(s);
  return g;
}
export function floatingTorii(s = 1) {
  const g = torii(0xe8542e, 1.6);
  const w = new THREE.Group();
  w.add(g);
  w.scale.setScalar(s);
  return w;
}

// Cổng ải: bệ đá + cờ. kind: 'minion' | 'elite' | 'boss' | 'hidden'
export function gate(kind, s = 1) {
  const g = new THREE.Group();
  const col = { minion: 0x4d8dff, elite: 0xb46cff, boss: 0xff4d5e, hidden: 0x2ee6c8 }[kind];
  const size = kind === 'boss' ? 1.4 : 1;
  at(cyl(0.45 * size, 0.55 * size, 0.3, 0x8a857c, 8), 0, 0.15, 0, g);
  at(cyl(0.03, 0.03, 1.6 * size, 0x3a3226, 6), 0, 0.95 * size, 0, g);
  const flag = box(0.6 * size, 0.4 * size, 0.03, col, { opts: { emissive: col, emissiveIntensity: 0.35 } });
  at(flag, 0.3 * size, 1.5 * size, 0, g);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.75 * size, 0.04, 8, 40), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.8 }));
  ring.rotation.x = Math.PI / 2;
  at(ring, 0, 0.05, 0, g);
  g.scale.setScalar(s);
  return g;
}

// ---------- Nhân vật chibi kiểu anime ----------
export function chibi({
  skin = 0xffe0c8, hair = 0x2a2a3a, eye = 0x3a6ad8, style = 'short',
  outfit = 'school', top = 0x2c3e75, bottom = 0x2c3e75, accent = 0xe0403a, girl = false,
} = {}) {
  const g = new THREE.Group();
  // chân + giày
  for (const x of [-0.17, 0.17]) {
    at(cyl(0.1, 0.1, 0.45, outfit === 'kimono' ? top : skin, 12), x, 0.32, 0, g);
    at(box(0.2, 0.12, 0.3, outfit === 'ninja' ? 0x1e1e28 : 0x3a2a26), x, 0.08, 0.04, g);
  }
  // thân
  const body = cyl(0.3, 0.38, 0.75, top, 16);
  at(body, 0, 0.9, 0, g);
  if (outfit === 'school') {
    if (girl) at(cyl(0.38, 0.5, 0.35, bottom, 16), 0, 0.62, 0, g);
    else for (const x of [-0.17, 0.17]) at(cyl(0.11, 0.11, 0.35, bottom, 12), x, 0.55, 0, g);
    at(box(0.5, 0.06, 0.25, 0xf6f6f6, { outline: 0.02 }), 0, 1.24, 0.12, g); // cổ áo thủy thủ
    at(cone(0.08, 0.18, accent, 4), 0, 1.12, 0.32, g).rotation.x = Math.PI;
  } else if (outfit === 'kimono') {
    at(cyl(0.39, 0.52, 0.5, top, 16), 0, 0.6, 0, g);
    at(cyl(0.32, 0.33, 0.16, accent, 16), 0, 0.98, 0, g); // obi
    at(box(0.22, 0.18, 0.12, accent), 0, 0.98, -0.32, g);
    at(box(0.05, 0.5, 0.02, 0xf6f6f6, { outline: 0 }), -0.05, 1.08, 0.3, g).rotation.z = -0.5;
  } else if (outfit === 'ninja') {
    for (const x of [-0.17, 0.17]) at(cyl(0.12, 0.11, 0.35, top, 12), x, 0.55, 0, g);
    at(cyl(0.31, 0.32, 0.1, accent, 16), 0, 0.82, 0, g);
    const scarf = box(0.12, 0.6, 0.04, accent);
    scarf.rotation.z = 0.4;
    at(scarf, -0.28, 1.0, -0.3, g);
  } else if (outfit === 'samurai') {
    at(cyl(0.42, 0.55, 0.45, bottom, 8), 0, 0.6, 0, g); // hakama
    for (const x of [-1, 1]) at(box(0.25, 0.08, 0.35, accent), x * 0.38, 1.2, 0, g).rotation.z = x * -0.4;
    const k = cyl(0.03, 0.03, 1.0, 0x2a2026, 6);
    k.rotation.z = 1.1;
    at(k, -0.25, 0.8, -0.3, g);
  }
  // tay
  for (const x of [-1, 1]) {
    const a = cyl(0.08, 0.09, 0.5, top, 10);
    a.rotation.z = x * 0.35;
    at(a, x * 0.4, 0.95, 0, g);
    at(ball(0.09, skin), x * 0.49, 0.72, 0, g);
  }
  // đầu
  const head = new THREE.Group();
  at(head, 0, 1.75, 0, g);
  at(ball(0.55, skin), 0, 0, 0, head);
  // mắt anime to: tròng đen + mống mắt + điểm sáng
  for (const x of [-0.2, 0.2]) {
    const e = new THREE.Group();
    at(e, x, -0.05, 0.5, head);
    e.rotation.y = x * 0.6;
    const flat = (r, c, z, sy = 1.35) => {
      const m = new THREE.Mesh(new THREE.CircleGeometry(r, 24), new THREE.MeshBasicMaterial({ color: c }));
      m.scale.y = sy;
      m.position.z = z;
      e.add(m);
      return m;
    };
    flat(0.12, 0x1a1426, 0);
    flat(0.095, eye, 0.002);
    flat(0.05, 0x1a1426, 0.004).position.y = -0.01;
    flat(0.035, 0xffffff, 0.006, 1).position.set(-0.035, 0.06, 0.006);
    flat(0.018, 0xffffff, 0.006, 1).position.set(0.04, -0.06, 0.006);
    // mi mắt
    const lid = new THREE.Mesh(new THREE.PlaneGeometry(0.28, 0.035), new THREE.MeshBasicMaterial({ color: 0x1a1426 }));
    lid.position.set(0, 0.17, 0.007);
    lid.rotation.z = x > 0 ? -0.15 : 0.15;
    e.add(lid);
    // má hồng
    const b = new THREE.Mesh(new THREE.CircleGeometry(0.07, 16), new THREE.MeshBasicMaterial({ color: 0xff9aa8, transparent: true, opacity: 0.6 }));
    b.scale.y = 0.55;
    b.position.set(x * 0.3, -0.2, -0.03);
    e.add(b);
  }
  const mouth = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.012, 6, 12, Math.PI), new THREE.MeshBasicMaterial({ color: 0x8a2a30 }));
  mouth.rotation.z = Math.PI;
  at(mouth, 0, -0.28, 0.52, head);
  // tóc
  const hairM = (geo, x, y, z) => at(mesh(geo, hair, { outline: 0.03 }), x, y, z, head);
  const cap = hairM(new THREE.SphereGeometry(0.6, 24, 16, 0, Math.PI * 2, 0, Math.PI * 0.55), 0, 0.02, -0.03);
  cap.rotation.x = -0.25;
  for (let i = -2; i <= 2; i++) {
    const b = hairM(new THREE.ConeGeometry(0.13, 0.42, 6), i * 0.17, 0.25, 0.44 - Math.abs(i) * 0.05);
    b.rotation.x = Math.PI + 0.5;
    b.rotation.z = i * 0.12;
  }
  for (const x of [-1, 1]) {
    const s = hairM(new THREE.ConeGeometry(0.14, 0.6, 6), x * 0.5, -0.15, 0.05);
    s.rotation.z = Math.PI - x * 0.15;
  }
  if (style === 'spiky') {
    for (let i = 0; i < 7; i++) {
      const a = (i / 7) * Math.PI * 2;
      const sp = hairM(new THREE.ConeGeometry(0.16, 0.55, 6), Math.cos(a) * 0.3, 0.5, Math.sin(a) * 0.3 - 0.1);
      sp.rotation.set(Math.sin(a) * 0.7, 0, -Math.cos(a) * 0.7);
    }
  } else if (style === 'ponytail') {
    hairM(new THREE.SphereGeometry(0.16, 12, 10), 0, 0.25, -0.58);
    const t = hairM(new THREE.ConeGeometry(0.22, 1.0, 10), 0, -0.3, -0.72);
    t.rotation.x = Math.PI + 0.25;
    at(cyl(0.1, 0.1, 0.08, accent, 12), 0, 0.2, -0.62, head).rotation.x = 1.3;
  } else if (style === 'long') {
    const l = hairM(new THREE.CylinderGeometry(0.5, 0.58, 1.1, 20, 1, true, Math.PI * 0.6, Math.PI * 0.8), 0, -0.45, -0.05);
    l.material = toon(hair, { side: THREE.DoubleSide });
    at(ball(0.1, accent), 0.42, 0.3, 0.25, head);
  } else if (style === 'twin') {
    for (const x of [-1, 1]) {
      hairM(new THREE.SphereGeometry(0.14, 12, 10), x * 0.52, 0.25, -0.2);
      const t = hairM(new THREE.ConeGeometry(0.18, 0.9, 10), x * 0.62, -0.25, -0.25);
      t.rotation.set(Math.PI, 0, x * 0.2);
    }
  }
  if (outfit === 'ninja') {
    const mask = cyl(0.56, 0.56, 0.22, 0x1e1e28, 24, { outline: 0.02 });
    at(mask, 0, -0.32, 0.02, head);
    const band = cyl(0.61, 0.61, 0.1, accent, 24, { outline: 0.02 });
    at(band, 0, 0.3, 0, head).rotation.x = -0.25;
  }
  if (outfit === 'samurai') {
    at(cyl(0.12, 0.08, 0.14, 0x2a2a3a, 10), 0, 0.62, -0.1, head); // búi tóc
  }
  return g;
}

// Quái
export function oni({ skin = 0xe8584a, size = 1, horns = 1, club = true, belt = 0xf2c230, boss = false } = {}) {
  const g = new THREE.Group();
  for (const x of [-0.22, 0.22]) at(cyl(0.13, 0.15, 0.5, skin, 10), x, 0.25, 0, g);
  at(cyl(0.45, 0.42, 0.3, belt, 16), 0, 0.6, 0, g); // khố da hổ
  for (let i = 0; i < 6; i++) {
    const s = box(0.06, 0.32, 0.02, 0x1a1426, { outline: 0 });
    const a = (i / 6) * Math.PI * 2;
    s.position.set(Math.sin(a) * 0.46, 0.6, Math.cos(a) * 0.46);
    s.rotation.y = a;
    g.add(s);
  }
  at(cyl(0.38, 0.45, 0.7, skin, 16), 0, 1.05, 0, g);
  for (const x of [-1, 1]) {
    const a = cyl(0.12, 0.14, 0.6, skin, 10);
    a.rotation.z = x * 0.5;
    at(a, x * 0.55, 1.05, 0, g);
    at(ball(0.14, skin), x * 0.7, 0.78, 0, g);
  }
  const head = new THREE.Group();
  at(head, 0, 1.75, 0, g);
  at(ball(0.5, skin), 0, 0, 0, head);
  // tóc xù
  at(mesh(new THREE.SphereGeometry(0.55, 16, 12, 0, Math.PI * 2, 0, Math.PI * 0.45), 0x2a2030), 0, 0.03, -0.05, head);
  // sừng
  const hs = horns === 1 ? [0] : [-0.25, 0.25];
  for (const x of hs) {
    const h = cone(0.1, 0.4, 0xfff2d0, 8);
    h.rotation.z = -x * 1.2;
    at(h, x, 0.55, 0.05, head);
  }
  // mắt dữ
  for (const x of [-0.18, 0.18]) {
    const e = new THREE.Mesh(new THREE.CircleGeometry(0.1, 16), new THREE.MeshBasicMaterial({ color: boss ? 0xffe23a : 0xffffff }));
    e.scale.y = 0.8;
    at(e, x, 0.02, 0.48, head).rotation.y = x;
    const p = new THREE.Mesh(new THREE.CircleGeometry(0.045, 12), new THREE.MeshBasicMaterial({ color: 0x1a1426 }));
    at(p, x, 0.0, 0.495, head).rotation.y = x;
    const brow = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.05), new THREE.MeshBasicMaterial({ color: 0x1a1426 }));
    brow.rotation.z = x > 0 ? 0.4 : -0.4;
    at(brow, x, 0.14, 0.49, head).rotation.y = x;
  }
  // răng nanh
  for (const x of [-0.12, 0.12]) {
    const t = cone(0.04, 0.12, 0xffffff, 6, { outline: 0.02 });
    t.rotation.x = 0;
    at(t, x, -0.22, 0.44, head);
  }
  if (club) {
    const c = new THREE.Group();
    at(cyl(0.05, 0.05, 0.6, 0x5a3a2a, 8), 0, 0.3, 0, c);
    at(cyl(0.16, 0.1, 1.0, 0x3a3240, 8), 0, 1.0, 0, c);
    for (let i = 0; i < 8; i++) {
      const s = cone(0.04, 0.12, 0xc8c8d0, 4, { outline: 0 });
      const a = (i / 8) * Math.PI * 2;
      s.position.set(Math.cos(a) * 0.15, 0.8 + (i % 3) * 0.2, Math.sin(a) * 0.15);
      s.rotation.z = -Math.PI / 2;
      s.rotation.y = -a;
      c.add(s);
    }
    c.rotation.z = -0.5;
    at(c, 0.8, 0.7, 0.1, g);
  }
  g.scale.setScalar(size);
  return g;
}

export function kitsune({ size = 1 } = {}) {
  const g = chibi({ skin: 0xfff2e6, hair: 0xf0a040, eye: 0xd8402a, style: 'long', outfit: 'samurai', top: 0xf6f4ee, bottom: 0xb8303a, accent: 0x2a2a3a });
  const head = g.children.find((c) => c.position.y === 1.75);
  for (const x of [-1, 1]) {
    const e = cone(0.17, 0.4, 0xf0a040, 4);
    e.rotation.z = -x * 0.35;
    at(e, x * 0.32, 0.6, 0, head);
    at(cone(0.08, 0.22, 0xfff2e6, 4, { outline: 0 }), x * 0.32, 0.58, 0.06, head).rotation.z = -x * 0.35;
  }
  // mặt nạ cáo nửa mặt bên cạnh
  // đuôi cáo
  for (let i = 0; i < 3; i++) {
    const t = new THREE.Group();
    const a = ball(0.3, 0xf0a040);
    a.scale.set(0.7, 1.6, 0.7);
    at(a, 0, 0.45, 0, t);
    at(ball(0.18, 0xfff2e6), 0, 0.95, 0, t);
    t.rotation.set(-0.8, 0, (i - 1) * 0.6);
    at(t, 0, 0.7, -0.35, g);
  }
  g.scale.setScalar(size);
  return g;
}

export function dragon({ size = 1 } = {}) {
  const g = new THREE.Group();
  const pts = [];
  for (let i = 0; i < 14; i++) {
    const t = i / 13;
    pts.push(new THREE.Vector3(Math.sin(t * Math.PI * 2.2) * 1.6, 0.6 + t * 3.2, Math.cos(t * Math.PI * 2.2) * 0.9));
  }
  pts.forEach((p, i) => {
    const r = 0.25 + (i / 14) * 0.25;
    at(ball(r, 0x2fa878), p.x, p.y, p.z, g);
    if (i % 2 === 0) at(cone(0.1, 0.3, 0xf2c230, 4), p.x, p.y + r, p.z, g);
  });
  const hp = pts[pts.length - 1];
  const head = new THREE.Group();
  at(head, hp.x + 0.3, hp.y + 0.3, hp.z + 0.3, g);
  at(box(0.7, 0.5, 0.9, 0x2fa878), 0, 0, 0, head);
  at(box(0.5, 0.3, 0.5, 0x37b884), 0, -0.08, 0.6, head);
  for (const x of [-0.22, 0.22]) {
    const h = cone(0.07, 0.6, 0xf2e6c0, 6);
    h.rotation.x = -1.0;
    at(h, x, 0.35, -0.3, head);
    const e = new THREE.Mesh(new THREE.CircleGeometry(0.08, 12), new THREE.MeshBasicMaterial({ color: 0xffe23a }));
    at(e, x, 0.12, 0.46, head);
    const w = box(0.03, 0.03, 0.9, 0xf2c230, { outline: 0 });
    w.rotation.y = x * 2;
    at(w, x * 2.2, -0.1, 0.7, head);
  }
  at(ball(0.18, 0x5ad8ff, { opts: { emissive: 0x2a8acc } }), hp.x - 0.6, hp.y - 0.4, hp.z + 0.5, g);
  g.scale.setScalar(size);
  return g;
}

// ---------- Cảnh + chụp ----------
export function stage({ w = 1600, h = 1000, bg = 0x9fd8ff, fog = true } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(w, h);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(bg);
  if (fog) scene.fog = new THREE.Fog(bg, 130, 260);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8899aa, 1.2));
  const sun = new THREE.DirectionalLight(0xfff2dd, 2.0);
  sun.position.set(20, 40, 25);
  sun.castShadow = true;
  sun.shadow.mapSize.set(4096, 4096);
  const sc = sun.shadow.camera;
  sc.left = sc.bottom = -60; sc.right = sc.top = 60; sc.far = 200;
  scene.add(sun);
  return { renderer, scene, THREE };
}

export function label(camera, renderer, pos, html, cls = '') {
  const v = pos.clone().project(camera);
  const el = document.createElement('div');
  el.className = 'lbl ' + cls;
  el.innerHTML = html;
  el.style.left = ((v.x + 1) / 2) * renderer.domElement.width + 'px';
  el.style.top = ((1 - v.y) / 2) * renderer.domElement.height + 'px';
  document.getElementById('ui').appendChild(el);
}
