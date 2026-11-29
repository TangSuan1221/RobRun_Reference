# -*- coding: utf-8 -*-
"""export_models_3d.py — 从 ROB RUN 客户端 bundle 导出基地相关 3D 模型（OBJ + MTL + 全分辨率贴图）。

与 analysis/assets/scripts/art_export.py 的差别：
  * 输出可直接进 Blender / 3ds Max / Maya 的 .obj + .mtl，而不是网页用的量化 JSON
  * 位置/法线/UV 保留 float 原值，不量化、不降采样
  * 贴图按原始分辨率导出 PNG（含 _BaseMap / _BumpMap / _MaskMap / _EmissionMap）

用法:
  python -X utf8 tools/export_models_3d.py --out <目录> [--only 关键字] [--no-tex]

依赖: UnityPy（tools/pylib 内置）
"""
import os, sys, json, re, time, collections, traceback

B = r'D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64'
CABMAP = r'E:\REDNAME\04_美术资源\data\_cabmap.json'
SETTLE = 'location-settlement-data_assets_all.bundle'
PLOT = 'shared-environment-plot_assets_all.bundle'
M64 = 0xFFFFFFFFFFFFFFFF
LOD_RE = re.compile(r'(?i)lod_?[1-9]')
MAX_DEP_MB = 400

# ---------------- 目标清单：(分组目录, 输出名, prefab 容器路径) ----------------
TARGETS = [
    ('01_主屋', 'home_0_Trailer',      'Assets/Content/Generated/Plots/playerhousebase_00/playerhousebase_00_Runtime.prefab'),
    ('01_主屋', 'home_1_SmallHouse',   'Assets/Content/Generated/Plots/playerhousebase_01/playerhousebase_01_Runtime.prefab'),
    ('01_主屋', 'home_2_Mansion',      'Assets/Content/Generated/Plots/playerhousebase_02/playerhousebase_02_Runtime.prefab'),
    ('02_围墙', 'compound_wall_0_FarmFence',        'Assets/Content/Generated/Plots/compound_wall_0/compound_wall_0_Runtime.prefab'),
    ('02_围墙', 'compound_wall_1_MeshFence_Grid',   'Assets/Content/Generated/Plots/compound_wall_1/compound_wall_1_Runtime.prefab'),
    ('02_围墙', 'compound_wall_2_MetalFence',       'Assets/Content/Generated/Plots/compound_wall_2/compound_wall_2_Runtime.prefab'),
    ('02_围墙', 'compound_wall_3_StoneFence',       'Assets/Content/Generated/Plots/compound_wall_3/compound_wall_3_Runtime.prefab'),
    ('02_围墙', 'compound_wall_4_FarmFence_variant', 'Assets/Content/Generated/Plots/compound_wall_4/compound_wall_4_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_car_garage_0',      'Assets/Content/Generated/Plots/outbuilding_car_garage_0/outbuilding_car_garage_0_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_car_garage_1',      'Assets/Content/Generated/Plots/outbuilding_car_garage_1/outbuilding_car_garage_1_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_car_lift',          'Assets/Content/Generated/Plots/outbuilding_car_lift/outbuilding_car_lift_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_crypto_farm',       'Assets/Content/Generated/Plots/outbuilding_crypto/outbuilding_crypto_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_helicopter_garage', 'Assets/Content/Generated/Plots/outbuilding_helicopter_garage/outbuilding_helicopter_garage_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_meth_lab',          'Assets/Content/Generated/Plots/outbuilding_meth/outbuilding_meth_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_plantation_growroom', 'Assets/Content/Generated/Plots/outbuilding_plantation/outbuilding_plantation_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_storage_warehouse', 'Assets/Content/Generated/Plots/outbuilding_storage_1/outbuilding_storage_1_Runtime.prefab'),
    ('03_附属建筑', 'outbuilding_workshop',          'Assets/Content/Generated/Plots/outbuilding_workshop_1/outbuilding_workshop_1_Runtime.prefab'),
    ('04_地块', 'plot_base',           'Assets/Content/Generated/Plots/Plot/Plot_Runtime.prefab'),
    ('05_储物', 'storage_small',       'Assets/Content/Generated/StorageBoxView/Runtime_StorageSmall_01.prefab'),
    ('05_储物', 'storage_medium',      'Assets/Content/Generated/StorageBoxView/Runtime_StorageMedium_01.prefab'),
    ('05_储物', 'storage_big',         'Assets/Content/Generated/StorageBoxView/Runtime_StorageBig_01.prefab'),
    ('05_储物', 'opened_storage_small',  'Assets/Content/Generated/StorageBoxView/Runtime_OpenedStorageSmall_01.prefab'),
    ('05_储物', 'opened_storage_medium', 'Assets/Content/Generated/StorageBoxView/Runtime_OpenedStorageMedium_01.prefab'),
    ('05_储物', 'opened_storage_big',    'Assets/Content/Generated/StorageBoxView/Runtime_OpenedStorageBig_01.prefab'),
    ('06_货架', 'shelving_small',    'Assets/Content/Generated/ShelvingEntityView/Runtime_ShelvingSmall_01.prefab'),
    ('06_货架', 'shelving_medium',   'Assets/Content/Generated/ShelvingEntityView/Runtime_ShelvingMedium_01.prefab'),
    ('06_货架', 'shelving_big',      'Assets/Content/Generated/ShelvingEntityView/Runtime_ShelvingBig_01.prefab'),
    ('06_货架', 'closed_shelving_small',  'Assets/Content/Generated/ShelvingEntityView/Runtime_ClosedShelvingSmall_01.prefab'),
    ('06_货架', 'closed_shelving_medium', 'Assets/Content/Generated/ShelvingEntityView/Runtime_ClosedShelvingMedium_01.prefab'),
    ('06_货架', 'closed_shelving_big',    'Assets/Content/Generated/ShelvingEntityView/Runtime_ClosedShelvingBig_01.prefab'),
    ('07_工作台', 'cargo_open_workbench_cargo', 'Assets/Content/Generated/CargoOpenWorkbenchView/Runtime_CargoOpenWorkbenchTable_01.prefab'),
    ('07_工作台', 'cargo_open_workbench_lab',   'Assets/Content/Generated/CargoOpenWorkbenchView/Runtime_CargoOpenWorkbenchLabTable_01.prefab'),
    ('07_工作台', 'cargo_exchange_workbench',   'Assets/Content/Generated/CargoExchangeWorkbenchView/Runtime_CargoExchangeWorkbench_01.prefab'),
    ('07_工作台', 'cargo_production_workbench_1', 'Assets/Content/Generated/CargoProductionWorkbench/CargoProductionWorkbenchTable_01_Runtime.prefab'),
    ('07_工作台', 'cargo_production_workbench_2', 'Assets/Content/Generated/CargoProductionWorkbench/CargoProductionWorkbenchTable_02_Runtime.prefab'),
    ('07_工作台', 'cargo_production_workbench_3', 'Assets/Content/Generated/CargoProductionWorkbench/CargoProductionWorkbenchTable_03_Runtime.prefab'),
    ('07_工作台', 'cargo_charge_workbench_garden_bed', 'Assets/Content/Generated/CargoChargeWorkbenchView/Runtime_CargoChargeWorkbench_01.prefab'),
    ('07_工作台', 'cargo_charge_lab_freezer_small',  'Assets/Content/Generated/CargoChargeWorkbenchView/Runtime_CargoChargeWorkbench_LabFreezer_Small.prefab'),
    ('07_工作台', 'cargo_charge_lab_freezer_medium', 'Assets/Content/Generated/CargoChargeWorkbenchView/Runtime_CargoChargeWorkbench_LabFreezer_Medium.prefab'),
    ('07_工作台', 'cargo_charge_lab_freezer_large',  'Assets/Content/Generated/CargoChargeWorkbenchView/Runtime_CargoChargeWorkbench_LabFreezer_Large.prefab'),
    ('07_工作台', 'collection_table',   'Assets/Content/Generated/CollectionTableView/Runtime_CollectionsTable_01.prefab'),
    ('08_建造预览', 'plot_unlock_builder', 'Assets/Content/Generated/PlotUnlockBuilderEditorView/Runtime_PlotUnlockBuilderView.prefab'),
]


def cabid(name):
    m = re.match(r'(?i)CAB-([0-9a-f]+)(\.sharedAssets)?', name or '')
    if m:
        return m.group(1)[:12].lower() + ('s' if m.group(2) else '')
    return re.sub(r'\W', '', name or 'x')[:14]


def ref(f, pptr):
    """PPtr -> (cabid, pathid) 或 None"""
    try:
        fid, pid = pptr.m_FileID, pptr.m_PathID
    except Exception:
        return None
    if not pid:
        return None
    if fid == 0:
        nm = f.name
    else:
        try:
            e = f.externals[fid - 1]
            nm = (getattr(e, 'path', None) or getattr(e, 'name', '') or '').split('/')[-1]
        except Exception:
            return None
    return (cabid(nm), pid & M64)


def local(p, q, s):
    x, y, z, w = q
    R = [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w),
         2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w),
         2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]
    return ([R[i] * s[i % 3] for i in range(9)], [p[0], p[1], p[2]])


def mul(A, Bm):
    Ra, ta = A
    Rb, tb = Bm
    return ([sum(Ra[i * 3 + k] * Rb[k * 3 + j] for k in range(3)) for i in range(3) for j in range(3)],
            [sum(Ra[i * 3 + k] * tb[k] for k in range(3)) + ta[i] for i in range(3)])


def xform_point(M, x, y, z):
    R, t = M
    return (R[0] * x + R[1] * y + R[2] * z + t[0],
            R[3] * x + R[4] * y + R[5] * z + t[1],
            R[6] * x + R[7] * y + R[8] * z + t[2])


def xform_dir(M, x, y, z):
    R, _ = M
    nx = R[0] * x + R[1] * y + R[2] * z
    ny = R[3] * x + R[4] * y + R[5] * z
    nz = R[6] * x + R[7] * y + R[8] * z
    ln = (nx * nx + ny * ny + nz * nz) ** 0.5 or 1.0
    return (nx / ln, ny / ln, nz / ln)


def half_image(d):
    import struct
    from PIL import Image
    w, h = d.m_Width, d.m_Height
    ch = {15: 1, 16: 2, 17: 4}.get(int(d.m_TextureFormat))
    if not ch or w * h > 4096 * 4096:
        raise ValueError('unsupported half format')
    data = d.get_image_data() if hasattr(d, 'get_image_data') else d.image_data
    n = w * h * ch
    vals = struct.unpack_from('<%de' % n, bytes(data), 0)
    buf = bytes(0 if not v > 0 else (255 if v >= 1 else int(v * 255)) for v in vals)
    if ch == 1:
        img = Image.frombytes('L', (w, h), buf)
    elif ch == 2:
        z = bytearray(w * h * 3)
        z[0::3] = buf[0::2]
        z[1::3] = buf[1::2]
        img = Image.frombytes('RGB', (w, h), bytes(z))
    else:
        img = Image.frombytes('RGBA', (w, h), buf)
    return img.transpose(Image.FLIP_TOP_BOTTOM)


def safe_name(s, fallback='tex'):
    s = re.sub(r'[\\/:*?"<>|]+', '_', s or '')
    s = s.strip(' .')
    return s[:80] or fallback


class RawMesh:
    """程序化图元适配器，接口对齐 UnityPy MeshHandler。"""

    def __init__(self, V, N, UV, tris):
        self.m_Vertices, self.m_Normals, self.m_UV0 = V, N, UV
        self._tris = [tris]

    def get_triangles(self):
        return self._tris


def builtin_cube():
    """Unity 内置 Cube（1×1×1，原点居中，逐面法线）。pathID 10202。"""
    faces = [
        ((0.5, -0.5, -0.5), (0.5, -0.5, 0.5), (0.5, 0.5, 0.5), (0.5, 0.5, -0.5), (1, 0, 0)),
        ((-0.5, -0.5, 0.5), (-0.5, -0.5, -0.5), (-0.5, 0.5, -0.5), (-0.5, 0.5, 0.5), (-1, 0, 0)),
        ((-0.5, 0.5, -0.5), (0.5, 0.5, -0.5), (0.5, 0.5, 0.5), (-0.5, 0.5, 0.5), (0, 1, 0)),
        ((-0.5, -0.5, 0.5), (0.5, -0.5, 0.5), (0.5, -0.5, -0.5), (-0.5, -0.5, -0.5), (0, -1, 0)),
        ((-0.5, -0.5, 0.5), (-0.5, 0.5, 0.5), (0.5, 0.5, 0.5), (0.5, -0.5, 0.5), (0, 0, 1)),
        ((0.5, -0.5, -0.5), (0.5, 0.5, -0.5), (-0.5, 0.5, -0.5), (-0.5, -0.5, -0.5), (0, 0, -1)),
    ]
    UVF = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    V, N, UV, tris = [], [], [], []
    for a, b, c, d, n in faces:
        base = len(V)
        for p in (a, b, c, d):
            V.append(p)
            N.append(n)
        UV.extend(UVF)
        t = [base, base + 1, base + 2, base, base + 2, base + 3]
        # 保证朝外绕序
        for k in (0, 3):
            p0, p1, p2 = V[t[k]], V[t[k + 1]], V[t[k + 2]]
            e1 = (p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2])
            e2 = (p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2])
            cr = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
            if cr[0] * n[0] + cr[1] * n[1] + cr[2] * n[2] < 0:
                t[k + 1], t[k + 2] = t[k + 2], t[k + 1]
        tris.extend(t)
    return RawMesh(V, N, UV, tris)


BUILTIN_PRIMS = {10202: ('Cube', builtin_cube)}
BUILTIN_CAB = 'unitydefaultre'


class Exporter:
    def __init__(self, out, with_tex=True):
        import UnityPy
        self.UnityPy = UnityPy
        self.out = out
        self.with_tex = with_tex
        self.cabmap = json.load(open(CABMAP, encoding='utf-8'))
        self.tex_written = {}
        self.stats = collections.Counter()
        self._load_env()

    def _resolve_files(self, fns):
        return [os.path.join(B, f) for f in fns if os.path.exists(os.path.join(B, f))]

    def _load_env(self):
        t0 = time.time()
        base = [SETTLE, PLOT]
        env = self.UnityPy.load(*self._resolve_files(base))
        deps = set()
        for f in env.assets:
            for e in getattr(f, 'externals', []):
                nm = (getattr(e, 'path', None) or getattr(e, 'name', '') or '').split('/')[-1].lower()
                b = self.cabmap.get(nm)
                if b and b not in base and os.path.getsize(os.path.join(B, b)) < MAX_DEP_MB * 1e6:
                    deps.add(b)
        files = base + sorted(deps)
        self.file_list = files
        self.env = self.UnityPy.load(*self._resolve_files(files))
        print('[env] %d 文件, %.1fs' % (len(files), time.time() - t0), flush=True)
        self._index()

    def _index(self):
        t0 = time.time()
        self.T, self.G, self.parts, self.cont = {}, {}, collections.defaultdict(list), {}
        self.objs = {}
        for o in self.env.objects:
            f = o.assets_file
            cab = cabid(f.name)
            self.objs[(cab, o.path_id & M64)] = o
            tn = o.type.name
            try:
                if tn in ('Transform', 'RectTransform'):
                    d = o.read()
                    p, r, s = d.m_LocalPosition, d.m_LocalRotation, d.m_LocalScale
                    self.T[(cab, o.path_id & M64)] = (d.m_GameObject.m_PathID & M64,
                                                      d.m_Father.m_PathID & M64,
                                                      (p.x, p.y, p.z), (r.x, r.y, r.z, r.w), (s.x, s.y, s.z))
                elif tn == 'GameObject':
                    d = o.read()
                    self.G[(cab, o.path_id & M64)] = (d.m_Name, bool(d.m_IsActive))
                elif tn == 'MeshFilter':
                    d = o.read()
                    rf = ref(f, d.m_Mesh)
                    if rf:
                        self.parts[(cab, d.m_GameObject.m_PathID & M64)].append(('mesh', rf))
                elif tn == 'MeshRenderer':
                    d = o.read()
                    if not getattr(d, 'm_Enabled', True):
                        continue
                    mats = [m for m in (ref(f, x) for x in (d.m_Materials or [])) if m][:8]
                    sb = None
                    sbi = getattr(d, 'm_StaticBatchInfo', None)
                    if sbi is not None and getattr(sbi, 'subMeshCount', 0):
                        sb = (sbi.firstSubMesh, sbi.subMeshCount)
                    self.parts[(cab, d.m_GameObject.m_PathID & M64)].append(('render', (mats, sb)))
                elif tn == 'SkinnedMeshRenderer':
                    d = o.read()
                    rf = ref(f, d.m_Mesh)
                    if rf:
                        mats = [m for m in (ref(f, x) for x in (d.m_Materials or [])) if m][:8]
                        self.parts[(cab, d.m_GameObject.m_PathID & M64)].append(('skin', (rf, mats)))
            except Exception:
                self.stats['idx_err:' + tn] += 1
        for k, v in self.env.container.items():
            if k.endswith('.prefab'):
                try:
                    self.cont[k] = (cabid(v.assetsfile.name), v.path_id & M64)
                except Exception:
                    pass
        self.go2t = {}
        self.kids = collections.defaultdict(list)
        for tk, v in self.T.items():
            self.go2t[(tk[0], v[0])] = tk
            if v[1]:
                self.kids[(tk[0], v[1])].append(tk)
        print('[index] T=%d GO=%d parts=%d prefab=%d %.1fs' % (
            len(self.T), len(self.G), len(self.parts), len(self.cont), time.time() - t0), flush=True)

    # ---------------- 装配 ----------------
    def assemble(self, cpath, cap=8000):
        if cpath not in self.cont:
            return None
        cab, gpid = self.cont[cpath]
        root = self.go2t.get((cab, gpid))
        if root is None:
            return None
        IDENT = ([1.0, 0, 0, 0, 1.0, 0, 0, 0, 1.0], [0.0, 0.0, 0.0])
        out = []
        stack = [(root, IDENT, True)]
        while stack and len(out) < cap:
            tk, M, vis = stack.pop()
            v = self.T[tk]
            g = self.G.get((tk[0], v[0]))
            vis2 = vis and g is not None and g[1] and not LOD_RE.search(g[0] or '')
            M = mul(M, local(v[2], v[3], v[4]))
            if vis2:
                meshref, mats, sbinfo = None, [], None
                for p in self.parts.get((tk[0], v[0]), ()):
                    if p[0] == 'mesh':
                        meshref = p[1]
                    elif p[0] == 'render':
                        mats, sbinfo = p[1]
                    elif p[0] == 'skin':
                        meshref, mats = p[1][0], p[1][1]
                if meshref:
                    out.append((meshref, mats, M, g[0] if g else 'node', sbinfo))
            for c in self.kids.get((tk[0], tk[1]), ()):
                stack.append((c, M, vis2))
        return out

    # ---------------- 贴图 ----------------
    def texture(self, key, texdir):
        if not self.with_tex or key is None:
            return None
        if key in self.tex_written:
            return self.tex_written[key]
        o = self.objs.get(key)
        if o is None:
            self.stats['tex_missing'] += 1
            self.tex_written[key] = None
            return None
        try:
            d = o.read()
            if not d.m_Width or not d.m_Height:
                self.tex_written[key] = None
                return None
            try:
                img = d.image
            except ValueError:
                img = half_image(d)
            if img is None:
                self.tex_written[key] = None
                return None
            fn = safe_name(d.m_Name or ('tex_' + key[1].__format__('x'))) + '.png'
            n = 1
            while fn in self.tex_written.values():
                fn = safe_name(d.m_Name) + '_%d.png' % n
                n += 1
            img.save(os.path.join(texdir, fn), 'PNG', optimize=False)
            self.stats['tex'] += 1
            self.tex_written[key] = fn
            return fn
        except Exception:
            self.stats['tex_err'] += 1
            self.tex_written[key] = None
            return None

    def material(self, key, texdir, mtl_out, mat_names):
        o = self.objs.get(key)
        if o is None:
            self.stats['mat_missing'] += 1
            return None
        if key in mat_names:
            return mat_names[key]
        try:
            d = o.read()
        except Exception:
            return None
        name = safe_name(d.m_Name or ('mat_' + key[1].__format__('x')))
        base = name
        i = 1
        while name in mat_names.values():
            name = '%s_%d' % (base, i)
            i += 1
        mat_names[key] = name
        sp = d.m_SavedProperties
        tex = {}
        try:
            te = sp.m_TexEnvs
            for k, v in (te.items() if hasattr(te, 'items') else te):
                r = ref(o.assets_file, v.m_Texture)
                if r:
                    tex[str(k)] = r
        except Exception:
            pass
        col = None
        try:
            cs = sp.m_Colors
            for k, v in (cs.items() if hasattr(cs, 'items') else cs):
                if str(k) in ('_BaseColor', '_Color'):
                    col = (v.r, v.g, v.b)
                    if str(k) == '_BaseColor':
                        break
        except Exception:
            pass
        L = ['newmtl %s' % name]
        if col:
            L.append('Kd %.4f %.4f %.4f' % (min(1.0, max(0.0, col[0])),
                                            min(1.0, max(0.0, col[1])),
                                            min(1.0, max(0.0, col[2]))))
        else:
            L.append('Kd 0.8000 0.8000 0.8000')
        L.append('Ka 0.0000 0.0000 0.0000')
        L.append('Ks 0.0500 0.0500 0.0500')
        L.append('Ns 10.0')
        L.append('d 1.0')
        L.append('illum 2')
        if self.with_tex:
            for slot, suffix in (('_BaseMap', ''), ('_MainTex', ''), ('_BumpMap', 'bump'),
                                 ('_EmissionMap', 'emission'), ('_MaskMap', 'mask')):
                if slot in tex:
                    fn = self.texture(tex[slot], texdir)
                    if fn:
                        if suffix == 'bump':
                            L.append('map_Bump -bm 1.000000 textures/%s' % fn)
                        elif suffix == '':
                            L.append('map_Kd textures/%s' % fn)
                        elif suffix == 'emission':
                            L.append('# emission: textures/%s' % fn)
                        else:
                            L.append('# mask: textures/%s' % fn)
                    if suffix == '':
                        break
        mtl_out.extend(L)
        mtl_out.append('')
        return name

    # ---------------- 单模型导出 ----------------
    def export(self, group, name, cpath):
        parts = self.assemble(cpath)
        if not parts:
            print('  !! %s 无几何（容器未找到或无可视网格）' % name, flush=True)
            self.stats['empty'] += 1
            return None
        mdir = os.path.join(self.out, group, name)
        texdir = os.path.join(mdir, 'textures')
        os.makedirs(texdir, exist_ok=True)
        # 贴图缓存必须按模型重置：每个模型目录自带 textures/，否则后一个模型会引用
        # 前一个模型目录里的文件，导致 MTL 断链
        self.tex_written = {}
        obj_p, mtl_p = os.path.join(mdir, name + '.obj'), os.path.join(mdir, name + '.mtl')
        mtl_out, mat_names = [], {}
        nv = nf = nmesh = 0
        from UnityPy.helpers.MeshHelper import MeshHandler
        with open(obj_p, 'w', encoding='utf-8') as fo:
            fo.write('# ROB RUN base asset: %s\n' % name)
            fo.write('# source: %s\n' % cpath)
            fo.write('mtllib %s.mtl\n' % name)
            vbase = 0
            for mref, mats, M, node_name, sb in parts:
                mo = self.objs.get(mref)
                h = None
                if mo is None:
                    if mref[0] == BUILTIN_CAB and mref[1] in BUILTIN_PRIMS:
                        h = BUILTIN_PRIMS[mref[1]][1]()
                        self.stats['builtin_' + BUILTIN_PRIMS[mref[1]][0]] += 1
                    else:
                        self.stats['mesh_missing'] += 1
                        continue
                else:
                    try:
                        d = mo.read()
                        h = MeshHandler(d)
                        h.process()
                    except Exception:
                        self.stats['mesh_err'] += 1
                        continue
                V = getattr(h, 'm_Vertices', None)
                if not V:
                    continue
                N = getattr(h, 'm_Normals', None)
                UV = getattr(h, 'm_UV0', None)
                tris = h.get_triangles()
                subs = []
                for s in tris:
                    if s and isinstance(s[0], (tuple, list)):
                        for t in s:
                            subs.append(t)
                    else:
                        subs.append(s)
                idx_all = []
                sub_ranges = []
                cur = 0
                for si, tri in enumerate(tris):
                    cnt = 0
                    flat = []
                    if tri and isinstance(tri[0], (tuple, list)):
                        for t in tri:
                            flat.extend(t)
                            cnt += 1
                    else:
                        flat = list(tri)
                        cnt = len(tri) // 3
                    start = cur
                    idx_all.extend(flat)
                    cur += len(flat)
                    sub_ranges.append((start, cnt, si))
                fo.write('o %s\n' % safe_name(node_name, 'node'))
                for v in V:
                    p = xform_point(M, v[0], v[1], v[2])
                    fo.write('v %.6f %.6f %.6f\n' % p)
                if N and len(N) == len(V):
                    for n in N:
                        d3 = xform_dir(M, n[0], n[1], n[2])
                        fo.write('vn %.6f %.6f %.6f\n' % d3)
                has_n = bool(N) and len(N) == len(V)
                if UV and len(UV) == len(V):
                    for u in UV:
                        fo.write('vt %.6f %.6f\n' % (u[0], u[1]))
                has_uv = bool(UV) and len(UV) == len(V)
                # 材质
                mat_ids = []
                for mi in range(max(1, len(sub_ranges))):
                    mk = mats[mi] if mats and mi < len(mats) else (mats[0] if mats else None)
                    mat_ids.append(self.material(mk, texdir, mtl_out, mat_names) if mk else None)
                for (start, cnt, si) in sub_ranges:
                    if not cnt:
                        continue
                    mn = mat_ids[si] if si < len(mat_ids) else (mat_ids[0] if mat_ids else None)
                    fo.write('g %s_sub%d\n' % (safe_name(node_name, 'node'), si))
                    if mn:
                        fo.write('usemtl %s\n' % mn)
                    for k in range(cnt):
                        b = vbase + start + k * 3
                        a, b2, c = idx_all[start + k * 3], idx_all[start + k * 3 + 1], idx_all[start + k * 3 + 2]
                        if has_uv and has_n:
                            fo.write('f %d/%d/%d %d/%d/%d %d/%d/%d\n' % (
                                vbase + a + 1, vbase + a + 1, vbase + a + 1,
                                vbase + b2 + 1, vbase + b2 + 1, vbase + b2 + 1,
                                vbase + c + 1, vbase + c + 1, vbase + c + 1))
                        elif has_uv:
                            fo.write('f %d/%d %d/%d %d/%d\n' % (vbase + a + 1, vbase + a + 1,
                                                                vbase + b2 + 1, vbase + b2 + 1,
                                                                vbase + c + 1, vbase + c + 1))
                        else:
                            fo.write('f %d %d %d\n' % (vbase + a + 1, vbase + b2 + 1, vbase + c + 1))
                        nf += 1
                vbase += len(V)
                nv += len(V)
                nmesh += 1
        if nv == 0:
            print('  !! %s 无顶点' % name, flush=True)
            self.stats['empty'] += 1
            return None
        with open(mtl_p, 'w', encoding='utf-8') as fm:
            fm.write('# ROB RUN materials for %s\n\n' % name)
            fm.write('\n'.join(mtl_out))
        info = {'name': name, 'group': group, 'prefab': cpath,
                'nodes_parts': len(parts), 'meshes': nmesh, 'vertices': nv, 'triangles': nf,
                'materials': len(mat_names),
                'textures': len(os.listdir(texdir)) if os.path.isdir(texdir) else 0,
                'obj_bytes': os.path.getsize(obj_p)}
        json.dump(info, open(os.path.join(mdir, 'model_info.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        print('  %-42s meshes=%-4d verts=%-7d tris=%-7d tex=%-3d %.1fMB' % (
            name, nmesh, nv, nf, info['textures'], info['obj_bytes'] / 1e6), flush=True)
        self.stats['model'] += 1
        return info


def main():
    a = sys.argv[1:]
    out = a[a.index('--out') + 1] if '--out' in a else os.path.join(os.path.dirname(__file__), '..', 'robrun_3D模型')
    only = a[a.index('--only') + 1] if '--only' in a else None
    with_tex = '--no-tex' not in a
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    print('[out]', out, flush=True)
    ex = Exporter(out, with_tex)
    targets = [t for t in TARGETS if (only is None or only in t[1] or only in t[2])]
    print('[targets]', len(targets), flush=True)
    results, t0 = [], time.time()
    for group, name, cpath in targets:
        print('[%d/%d] %s' % (len(results) + 1, len(targets), name), flush=True)
        try:
            r = ex.export(group, name, cpath)
            if r:
                results.append(r)
        except Exception:
            print('  !! 失败 %s\n%s' % (name, traceback.format_exc()[-800:]), flush=True)
            ex.stats['model_err'] += 1
    json.dump({'models': results, 'stats': dict(ex.stats),
               'bundles': ex.file_list, 'out': out},
              open(os.path.join(out, '_export_result.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    tv = sum(r['vertices'] for r in results)
    tt = sum(r['triangles'] for r in results)
    print('\n==== 完成 %d 个模型, 顶点 %d, 三角 %d, 用时 %.0fs ====' % (
        len(results), tv, tt, time.time() - t0), flush=True)
    print('stats:', dict(ex.stats), flush=True)


if __name__ == '__main__':
    main()
