// Hero scene: a network of records (nodes) with amber "pulses" travelling along its links.
// It is a picture of the work: data moving through connected systems.
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, BufferGeometry, Float32BufferAttribute,
  Points, PointsMaterial, LineSegments, LineBasicMaterial, CanvasTexture, AdditiveBlending, MathUtils
} from 'three';

function dotTexture() {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  grd.addColorStop(0, 'rgba(255,255,255,1)');
  grd.addColorStop(0.25, 'rgba(255,255,255,.85)');
  grd.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grd;
  g.fillRect(0, 0, 64, 64);
  return new CanvasTexture(c);
}

// small seeded RNG so the layout is the same on every visit
function rng(seed) {
  let s = seed >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

export function initHero(canvas, { reduced = false } = {}) {
  const small = window.matchMedia('(max-width: 767px)').matches;
  const NODES = small ? 64 : 120;
  const PULSES = small ? 9 : 20;
  const rand = rng(7);

  const renderer = new WebGLRenderer({ canvas, antialias: !small, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
  const scene = new Scene();
  const camera = new PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.set(0, 0, 11);
  const root = new Group();
  scene.add(root);

  // 1. nodes, spread through an ellipsoid with a minimum gap
  const pts = [];
  let guard = 0;
  while (pts.length < NODES && guard++ < 6000) {
    const p = [(rand() * 2 - 1) * 4.6, (rand() * 2 - 1) * 3.4, (rand() * 2 - 1) * 3.2];
    if ((p[0] / 4.6) ** 2 + (p[1] / 3.4) ** 2 + (p[2] / 3.2) ** 2 > 1) continue;
    if (pts.some(q => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) < 0.78)) continue;
    pts.push(p);
  }

  // 2. links: each node to its nearest neighbours
  const adj = pts.map(() => []);
  const seen = new Set();
  const linePos = [];
  pts.forEach((p, i) => {
    const near = pts
      .map((q, j) => [j, Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])])
      .filter(([j, d]) => j !== i && d < 2.5)
      .sort((a, b) => a[1] - b[1])
      .slice(0, 3);
    near.forEach(([j]) => {
      const key = i < j ? i + '-' + j : j + '-' + i;
      if (seen.has(key)) return;
      seen.add(key);
      adj[i].push(j);
      adj[j].push(i);
      linePos.push(...p, ...pts[j]);
    });
  });

  const sprite = dotTexture();

  const lineGeo = new BufferGeometry();
  lineGeo.setAttribute('position', new Float32BufferAttribute(linePos, 3));
  const lineMat = new LineBasicMaterial({ color: 0x6f86d6, transparent: true, opacity: 0 });
  root.add(new LineSegments(lineGeo, lineMat));

  // hubs: the best-connected nodes, drawn larger in mint
  const order = adj.map((a, i) => [i, a.length]).sort((a, b) => b[1] - a[1]);
  const hubIdx = new Set(order.slice(0, small ? 5 : 9).map(o => o[0]));
  const basePos = [], hubPos = [];
  pts.forEach((p, i) => (hubIdx.has(i) ? hubPos : basePos).push(...p));

  const nodeMat = new PointsMaterial({ map: sprite, size: 0.22, color: 0xc7d4ff, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending });
  const nodeGeo = new BufferGeometry();
  nodeGeo.setAttribute('position', new Float32BufferAttribute(basePos, 3));
  root.add(new Points(nodeGeo, nodeMat));

  const hubMat = new PointsMaterial({ map: sprite, size: 0.5, color: 0x56d6c4, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending });
  const hubGeo = new BufferGeometry();
  hubGeo.setAttribute('position', new Float32BufferAttribute(hubPos, 3));
  root.add(new Points(hubGeo, hubMat));

  // 3. pulses travelling along links
  const pulses = Array.from({ length: PULSES }, () => {
    const a = Math.floor(rand() * pts.length);
    const b = adj[a][Math.floor(rand() * adj[a].length)] ?? a;
    return { a, b, t: rand(), v: 0.35 + rand() * 0.45 };
  });
  const pulsePos = new Float32Array(PULSES * 3);
  const pulseGeo = new BufferGeometry();
  pulseGeo.setAttribute('position', new Float32BufferAttribute(pulsePos, 3));
  const pulseMat = new PointsMaterial({ map: sprite, size: 0.46, color: 0xffb547, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending });
  const pulsePoints = new Points(pulseGeo, pulseMat);
  pulsePoints.frustumCulled = false;
  root.add(pulsePoints);

  function stepPulses(dt) {
    pulses.forEach((p, i) => {
      p.t += p.v * dt;
      if (p.t >= 1) {
        const from = p.b;
        const options = adj[from].filter(n => n !== p.a);
        const next = (options.length ? options : adj[from])[Math.floor(Math.random() * (options.length || adj[from].length))];
        p.a = from;
        p.b = next ?? from;
        p.t = 0;
      }
      const A = pts[p.a], B = pts[p.b];
      pulsePos[i * 3] = A[0] + (B[0] - A[0]) * p.t;
      pulsePos[i * 3 + 1] = A[1] + (B[1] - A[1]) * p.t;
      pulsePos[i * 3 + 2] = A[2] + (B[2] - A[2]) * p.t;
    });
    pulseGeo.attributes.position.needsUpdate = true;
  }

  // sizing
  const holder = canvas.parentElement;
  function resize() {
    const w = holder.clientWidth || window.innerWidth;
    const h = holder.clientHeight || window.innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    const wide = camera.aspect > 1.15;
    root.position.set(wide ? 3.1 : 0, wide ? 0 : 1.6, 0);
    const s = wide ? 1 : MathUtils.clamp(camera.aspect * 1.05, 0.6, 1);
    root.userData.base = s;
    if (reduced) draw(1);
  }

  // pointer parallax
  const target = { x: 0, y: 0 }, cur = { x: 0, y: 0 };
  window.addEventListener('pointermove', e => {
    target.x = (e.clientX / window.innerWidth - 0.5) * 2;
    target.y = (e.clientY / window.innerHeight - 0.5) * 2;
  }, { passive: true });

  function draw(intro) {
    const k = 1 - Math.pow(1 - intro, 3); // ease-out
    lineMat.opacity = 0.3 * k;
    nodeMat.opacity = 0.9 * k;
    hubMat.opacity = 0.95 * k;
    pulseMat.opacity = 1 * k;
    const s = (root.userData.base || 1) * (0.72 + 0.28 * k);
    root.scale.setScalar(s);
    renderer.render(scene, camera);
  }

  let running = false, visible = true, last = 0, born = 0, spin = 0;
  function frame(now) {
    if (!running) return;
    requestAnimationFrame(frame);
    if (!visible || document.hidden) { last = now; return; }
    const dt = Math.min((now - (last || now)) / 1000, 0.05);
    last = now;
    spin += dt * 0.06;
    cur.x += (target.x - cur.x) * Math.min(dt * 2.2, 1);
    cur.y += (target.y - cur.y) * Math.min(dt * 2.2, 1);
    const scroll = Math.min(window.scrollY / window.innerHeight, 1.2);
    root.rotation.y = spin + cur.x * 0.35;
    root.rotation.x = cur.y * 0.22 + scroll * 0.35;
    stepPulses(dt);
    draw(Math.min((now - born) / 2400, 1));
  }

  const ro = new ResizeObserver(resize);
  ro.observe(holder);
  resize();

  if (reduced) {
    stepPulses(0.3);
    root.rotation.set(0.12, 0.5, 0);
    draw(1);
  } else {
    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0 });
    io.observe(holder);
    running = true;
    born = performance.now();
    requestAnimationFrame(frame);
  }
  holder.classList.add('is-live');

  return {
    // used by tests: render one frame at a chosen moment
    snapshot(seconds = 3) { stepPulses(0.4); root.rotation.set(0.1, 0.5 + seconds * 0.06, 0); draw(1); }
  };
}
