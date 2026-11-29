import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const D = window.RR_DATA;
const byId = new Map(D.assets.map(a => [a.id, a]));

/* ============================ 列表 / 详情 UI ============================ */
const els = {
  stats: document.getElementById('stats'),
  list: document.getElementById('list'),
  search: document.getElementById('search'),
  detail: document.getElementById('detail'),
  hudTitle: document.getElementById('hudTitle'),
  hudSub: document.getElementById('hudSub'),
  hudDims: document.getElementById('hudDims'),
  loader: document.getElementById('loader'),
  loaderText: document.getElementById('loaderText'),
  modeSwitch: document.getElementById('modeSwitch'),
};

const fmtMB = b => (b / 1048576).toFixed(1) + ' MB';
const fmtInt = n => n.toLocaleString('en-US');
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

els.stats.innerHTML = `
  <span><b>${D.stats.count}</b> 个建筑资产</span>
  <span><b>${fmtMB(D.stats.bytes)}</b> glTF</span>
  <span><b>${fmtInt(D.stats.tris)}</b> 三角面</span>
  <span><b>${D.stats.textures}</b> 张贴图内嵌</span>`;

let filter = '';
function renderList() {
  const f = filter.trim().toLowerCase();
  const html = D.groups.map(g => {
    const items = g.items.filter(id => {
      const a = byId.get(id);
      if (!f) return true;
      return (a.cn + ' ' + a.en + ' ' + a.id + ' ' + a.slot + ' ' + a.kind).toLowerCase().includes(f);
    });
    if (!items.length) return '';
    return `<div class="grp"><div class="grp-h">${esc(g.label)}<span>${items.length}</span></div>` +
      items.map(id => {
        const a = byId.get(id);
        const ic = a.icon ? `<img src="./${a.icon}" alt="" loading="lazy">` : `<div class="noimg"></div>`;
        return `<div class="item" data-id="${a.id}">
          ${ic}
          <div>
            <div class="nm">${esc(a.cn)}</div>
            <div class="en">${esc(a.en)}</div>
            <div class="mrow">${a.size[0].toFixed(1)}×${a.size[2].toFixed(1)} m · ${a.tris ? fmtInt(a.tris) : '?'} tri · ${a.slot}</div>
          </div>
        </div>`;
      }).join('') + '</div>';
  }).join('');
  els.list.innerHTML = html;
  els.list.querySelectorAll('.item').forEach(el => {
    el.addEventListener('click', () => select(el.dataset.id));
    if (el.dataset.id === state.id) el.classList.add('on');
  });
}

function renderDetail(a) {
  const dims = a.size;
  const pills = D.slotChain.map(s =>
    `<span class="pill ${s.key === a.slot ? 'hit' : ''}" title="${esc(s.note)}">${esc(s.label)}×${s.count}</span>`
  ).join('');
  const chain = a.kind === 'MainBuilding'
    ? `Land Plot → <b>MainBuildingSlot</b> ×1 → 主屋`
    : a.kind === 'CompoundWall'
      ? `Land Plot → <b>CompoundWallSlot</b> ×1 → 围墙（含 3 道门位）`
      : a.kind === 'Outbuilding'
        ? `Land Plot → <b>OutbuildingSlot</b> ×2 → 附属建筑 <span class="arr">→</span> 建筑内 <b>${esc(a.slot)}</b> ×${a.slotCount}`
        : `Land Plot → 主屋/附属建筑 → <b>${esc(a.slot)}</b> ×${a.slotCount} → ${esc(a.cn)}`;

  els.detail.innerHTML = `
    <div class="d-head">
      ${a.icon ? `<img src="./${a.icon}" alt="">` : `<div class="noimg"></div>`}
      <div>
        <div class="d-cn">${esc(a.cn)}</div>
        <div class="d-en">${esc(a.en)}</div>
        <div class="d-id">${esc(a.id)}</div>
      </div>
    </div>

    <h4>实测尺寸（游戏单位 = 米）</h4>
    <div class="dims">
      <div><b>${dims[0].toFixed(2)}</b><span>X 宽</span></div>
      <div><b>${dims[1].toFixed(2)}</b><span>Y 高</span></div>
      <div><b>${dims[2].toFixed(2)}</b><span>Z 深</span></div>
    </div>

    <h4>落位槽位</h4>
    <div class="slotbar">${pills}</div>
    <div class="chain">${chain}</div>
    <div class="ev">证据：${esc(a.slotEvidence)}</div>
    ${a.capacity ? `<div class="cap"><b style="color:var(--amber)">容器/升级：</b>${esc(a.capacity)}</div>` : ''}
    ${a.note ? `<div class="note">${esc(a.note)}</div>` : ''}

    <h4>模型规格</h4>
    <table class="kv">
      <tr><td>glTF 体积</td><td>${fmtMB(a.bytes || 0)}</td></tr>
      <tr><td>三角面 / 顶点</td><td>${fmtInt(a.tris || 0)} / ${fmtInt(a.verts || 0)}</td></tr>
      <tr><td>网格 / 材质 / 贴图</td><td>${a.meshes} / ${a.materials} / ${a.textures}</td></tr>
      <tr><td>模型文件</td><td style="word-break:break-all">${esc(a.file)}</td></tr>
    </table>

    <h4>离线预览图（软件渲染核验）</h4>
    <img class="thumb" src="./thumbs/${esc(a.id)}.png" alt="" loading="lazy"
         onerror="this.style.display='none';this.nextElementSibling.textContent='（该资产暂无预览图）'">
    <div class="thumb-cap">由 tools/rr_preview3d.py 直接读 GLB 软件渲染，用于核对几何/贴图是否解对</div>
  `;
}

/* ============================ three.js ============================ */
const canvas = document.getElementById('gl');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.28;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const SKY = new THREE.Color('#232a34');
scene.background = SKY;
scene.fog = new THREE.Fog(SKY, 120, 460);

/* 自制天空环境贴图（竖直渐变球 → PMREM），给 PBR 材质提供天光与地面反照 */
function makeSkyEnv() {
  const c = document.createElement('canvas');
  c.width = 8; c.height = 256;
  const g = c.getContext('2d').createLinearGradient(0, 0, 0, 256);
  g.addColorStop(0.00, '#7c93ad');   // 天顶偏蓝
  g.addColorStop(0.42, '#c8cdc9');
  g.addColorStop(0.52, '#e8dcc2');   // 地平线暖白
  g.addColorStop(0.70, '#8a7454');   // 地面暖棕
  g.addColorStop(1.00, '#3a3126');
  const ctx = c.getContext('2d');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 8, 256);
  const tex = new THREE.CanvasTexture(c);
  tex.mapping = THREE.EquirectangularReflectionMapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  const pmrem = new THREE.PMREMGenerator(renderer);
  const env = pmrem.fromEquirectangular(tex).texture;
  tex.dispose();
  pmrem.dispose();
  return env;
}
scene.environment = makeSkyEnv();

const camera = new THREE.PerspectiveCamera(45, 1, 0.05, 3000);
camera.position.set(14, 10, 16);

const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;
controls.dampingFactor = 0.08;
controls.maxPolarAngle = Math.PI * 0.495;
controls.minDistance = 0.3;
controls.maxDistance = 900;

const hemi = new THREE.HemisphereLight(0xc9d6e8, 0x4a4235, 1.15);
scene.add(hemi);

const sun = new THREE.DirectionalLight(0xffe8c4, 3.1);
sun.position.set(38, 52, 22);
sun.castShadow = true;
const sh = sun.shadow;
sh.mapSize.set(2048, 2048);
sh.bias = -0.0008;
sh.normalBias = 0.03;
scene.add(sun);
scene.add(sun.target);

const fill = new THREE.DirectionalLight(0x93b6e0, 0.7);
fill.position.set(-30, 18, -26);
scene.add(fill);

const amb = new THREE.AmbientLight(0xffffff, 0.28);
scene.add(amb);

// 地面 + 1m 网格
const ground = new THREE.Mesh(
  new THREE.PlaneGeometry(1, 1),
  new THREE.MeshStandardMaterial({ color: 0x3a352a, roughness: 1, metalness: 0 })
);
ground.rotation.x = -Math.PI / 2;
ground.receiveShadow = true;
scene.add(ground);

const gridDummy = new THREE.Group();
scene.add(gridDummy);
let gridObj = null;

const world = new THREE.Group();
scene.add(world);

/* ---- 载入与缓存 ---- */
const loader = new GLTFLoader();
const cache = new Map();

function loadGLB(url) {
  if (cache.has(url)) return cache.get(url);
  const p = new Promise((res, rej) => loader.load(url, g => res(g.scene), undefined, rej));
  cache.set(url, p);
  return p;
}

function disposeWorld() {
  // 克隆出来的对象与缓存共享 geometry / material，这里只摘除，不能 dispose，
  // 否则再次选中同一资产时缓存的模型会被销毁。
  world.clear();
}

/* 材质名分类：Unity 侧这些是 VFX/半透明辅助网格，直接当不透明画出来会变成一坨白壳 */
const RE_VFX = /(^|[_\s])vfx|lightcone|light_?volume|volumetric|_proxy|decal|terrain_?blend/i;
const RE_TRANS = /transparent|_glass|reflectivefoil/i;

let hiddenVfx = 0;

function prep(obj) {
  hiddenVfx = 0;
  obj.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = true;
    o.receiveShadow = true;
    const mats = Array.isArray(o.material) ? o.material : [o.material];
    let hide = false, trans = false;
    mats.forEach(m => {
      if (!m) return;
      if (RE_VFX.test(m.name || '')) hide = true;
      if (RE_TRANS.test(m.name || '')) trans = true;
    });
    if (hide) { o.visible = false; hiddenVfx++; return; }
    mats.forEach(m => {
      if (!m) return;
      m.metalness = Math.min(m.metalness ?? 0, 0.25);
      m.roughness = Math.max(m.roughness ?? 0.8, 0.55);
      m.envMapIntensity = 0.85;
      if (trans) {
        m.transparent = true;
        m.opacity = 0.32;
        m.depthWrite = false;
        m.side = THREE.DoubleSide;
        o.castShadow = false;
      }
    });
  });
  return obj;
}

function boxOf(obj) {
  const b = new THREE.Box3().setFromObject(obj);
  const s = b.getSize(new THREE.Vector3());
  const c = b.getCenter(new THREE.Vector3());
  return { b, s, c };
}

function setGroundAndGrid(sizeX, sizeZ, y = 0) {
  const span = Math.max(sizeX, sizeZ, 4) * 1.9;
  ground.scale.set(span, span, 1);
  ground.position.set(0, y - 0.01, 0);
  if (gridObj) {
    scene.remove(gridObj);
    gridObj.geometry?.dispose?.();
    gridObj.material?.dispose?.();
    gridObj = null;
  }
  const div = Math.min(160, Math.max(10, Math.round(span)));
  gridObj = new THREE.GridHelper(span, div, 0xd8a24a, 0x4a4638);
  gridObj.material.transparent = true;
  gridObj.material.opacity = 0.9;
  gridObj.position.set(0, y, 0);
  gridObj.visible = state.grid;
  scene.add(gridObj);
}

function frameCamera(center, size) {
  const maxDim = Math.max(size.x, size.y, size.z, 1);
  const dist = maxDim / (2 * Math.tan((camera.fov * Math.PI) / 360)) * 1.25;
  const dir = new THREE.Vector3(0.85, 0.62, 1).normalize();
  camera.position.copy(center).addScaledVector(dir, dist);
  camera.near = Math.max(0.05, dist / 800);
  camera.far = dist * 30;
  camera.updateProjectionMatrix();
  controls.target.copy(center);
  controls.minDistance = Math.max(0.15, maxDim * 0.06);
  controls.maxDistance = dist * 8;
  controls.update();

  const sc = sun.shadow.camera;
  const r = maxDim * 0.9;
  sc.left = -r; sc.right = r; sc.top = r; sc.bottom = -r;
  sc.near = 0.5; sc.far = maxDim * 8;
  sc.updateProjectionMatrix();
  sun.position.copy(center).add(new THREE.Vector3(maxDim * 1.1, maxDim * 1.6, maxDim * 0.7));
  sun.target.position.copy(center);
  sun.target.updateMatrixWorld();
}

/* ============================ 场景构建 ============================ */
const state = { id: null, mode: 'single', rotate: true, wire: false, grid: true, busy: 0 };

function showLoader(on, text) {
  els.loader.hidden = !on;
  if (text) els.loaderText.textContent = text;
}

async function buildSingle(a) {
  const src = await loadGLB('./' + a.file);
  const obj = prep(src.clone(true));
  world.add(obj);
  const { s, c } = boxOf(world);
  // 落到地面上
  const down = new THREE.Box3().setFromObject(world).min.y;
  world.position.y -= down;
  const b2 = boxOf(world);
  setGroundAndGrid(b2.s.x, b2.s.z, 0);
  frameCamera(b2.c, b2.s);
  updateHud(a, b2.s);
}

async function buildPlot(a) {
  // 示意组装：围墙圈 + 主屋 + 选中资产（位置按包围盒排布，非原作坐标）
  const wallId = a.kind === 'CompoundWall' ? a.id : 'CompoundWall3';
  const homeId = a.kind === 'MainBuilding' ? a.id : 'Home0';
  const jobs = [loadGLB('./models/' + wallId + '.glb'), loadGLB('./models/' + homeId + '.glb')];
  const needSel = a.kind !== 'MainBuilding' && a.kind !== 'CompoundWall';
  if (needSel) jobs.push(loadGLB('./' + a.file));
  const [wallG, homeG, selG] = await Promise.all(jobs);

  const wall = prep(wallG.clone(true));
  world.add(wall);
  let wb = boxOf(wall);
  wall.position.x -= wb.c.x;
  wall.position.z -= wb.c.z;
  wb = boxOf(wall);

  const ringW = wb.s.x, ringD = wb.s.z;
  const inner = Math.min(ringW, ringD);

  const home = prep(homeG.clone(true));
  world.add(home);
  let hb = boxOf(home);
  home.position.x -= hb.c.x;
  home.position.z -= hb.c.z;
  if (needSel && a.kind !== 'MainBuilding') {
    home.position.z -= ringD * 0.18;
  }

  if (selG && needSel) {
    const obj = prep(selG.clone(true));
    world.add(obj);
    // 先把自身包围盒中心挪到原点，再按围墙圈范围落到内圈一侧
    const ob0 = boxOf(obj);
    obj.position.x -= ob0.c.x;
    obj.position.z -= ob0.c.z;
    const ob = boxOf(obj);
    const halfW = Math.max(0, ringW / 2 - ob.s.x / 2 - 1.5);
    const halfD = Math.max(0, ringD / 2 - ob.s.z / 2 - 1.5);
    obj.position.x += Math.min(halfW, ringW * 0.26);
    obj.position.z += Math.min(halfD, ringD * 0.24);
    obj.rotation.y = -Math.PI * 0.5;
  }

  const down = new THREE.Box3().setFromObject(world).min.y;
  world.position.y -= down;
  const b2 = boxOf(world);
  setGroundAndGrid(b2.s.x, b2.s.z, 0);
  frameCamera(b2.c, b2.s);
  updateHud(a, b2.s, true);
}

function updateHud(a, size, plotMode) {
  els.hudTitle.textContent = a.cn;
  els.hudSub.textContent = plotMode
    ? `${a.en} · 地块组装示意（围墙圈 ${a.kind === 'CompoundWall' ? a.id : 'CompoundWall3'} + ${a.kind === 'MainBuilding' ? a.id : 'Home0'}）· 位置按包围盒推算，非原作坐标`
    : `${a.en} · ${a.slot} ×${a.slotCount}`;
  els.hudDims.innerHTML =
    `X <b>${size.x.toFixed(2)}</b> m<br>Y <b>${size.y.toFixed(2)}</b> m<br>Z <b>${size.z.toFixed(2)}</b> m` +
    (hiddenVfx ? `<br><span style="color:#b5532a">已隐藏 ${hiddenVfx} 个 VFX 网格</span>` : '') +
    `<br><span style="color:#5f5a51">包围盒 · 含全部子对象</span>`;
}

async function rebuild() {
  const a = byId.get(state.id);
  if (!a) return;
  const token = ++state.busy;
  showLoader(true, state.mode === 'plot' ? '组装地块…' : '加载 ' + a.id + '.glb …');
  try {
    disposeWorld();
    world.position.set(0, 0, 0);
    world.rotation.set(0, 0, 0);
    if (state.mode === 'plot') await buildPlot(a);
    else await buildSingle(a);
    if (token !== state.busy) return;
    applyWire();
  } catch (e) {
    console.error(e);
    els.hudTitle.textContent = '加载失败';
    els.hudSub.textContent = String(e && e.message || e);
  } finally {
    if (token === state.busy) showLoader(false);
  }
}

function applyWire() {
  world.traverse(o => {
    if (!o.isMesh) return;
    const mats = Array.isArray(o.material) ? o.material : [o.material];
    mats.forEach(m => { if (m) m.wireframe = state.wire; });
  });
  gridObj && (gridObj.visible = state.grid);
  ground.visible = state.mode === 'single' || state.grid;
}

function select(id) {
  if (!byId.has(id)) return;
  state.id = id;
  els.list.querySelectorAll('.item').forEach(el => el.classList.toggle('on', el.dataset.id === id));
  renderDetail(byId.get(id));
  const cur = els.list.querySelector(`.item.on`);
  if (cur) cur.scrollIntoView({ block: 'nearest' });
  history.replaceState(null, '', '#' + id);
  rebuild();
}

/* ============================ 交互 ============================ */
els.search.addEventListener('input', e => { filter = e.target.value; renderList(); });

els.modeSwitch.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  state.mode = b.dataset.mode;
  els.modeSwitch.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  rebuild();
});

document.getElementById('btnRotate').addEventListener('click', e => {
  state.rotate = !state.rotate;
  e.currentTarget.classList.toggle('on', state.rotate);
});
document.getElementById('btnWire').addEventListener('click', e => {
  state.wire = !state.wire;
  e.currentTarget.classList.toggle('on', state.wire);
  applyWire();
});
document.getElementById('btnGrid').addEventListener('click', e => {
  state.grid = !state.grid;
  e.currentTarget.classList.toggle('on', state.grid);
  applyWire();
});
document.getElementById('btnFrame').addEventListener('click', () => {
  const b = boxOf(world);
  frameCamera(b.c, b.s);
});
document.getElementById('btnShot').addEventListener('click', () => {
  renderer.render(scene, camera);
  const a = document.createElement('a');
  a.download = (state.id || 'render') + '.png';
  a.href = canvas.toDataURL('image/png');
  a.click();
});

addEventListener('keydown', e => {
  if (e.target.tagName === 'INPUT') return;
  const ids = D.assets.map(x => x.id);
  const i = ids.indexOf(state.id);
  if (e.key === 'ArrowRight') select(ids[(i + 1) % ids.length]);
  if (e.key === 'ArrowLeft') select(ids[(i - 1 + ids.length) % ids.length]);
});

function resize() {
  const r = canvas.parentElement.getBoundingClientRect();
  const w = Math.max(1, Math.floor(r.width)), h = Math.max(1, Math.floor(r.height));
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(canvas.parentElement);

/* ============================ 启动 ============================ */
const qs = new URLSearchParams(location.search);
if (qs.get('mode') === 'plot') {
  state.mode = 'plot';
  els.modeSwitch.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.mode === 'plot'));
}
renderList();
const initial = decodeURIComponent(location.hash.slice(1)) || 'Home0';
select(byId.has(initial) ? initial : D.assets[0].id);
resize();

let last = performance.now();
function tick(t) {
  requestAnimationFrame(tick);
  const dt = (t - last) / 1000;
  last = t;
  if (state.rotate) world.rotation.y += dt * 0.28;
  controls.update();
  renderer.render(scene, camera);
}
requestAnimationFrame(tick);
