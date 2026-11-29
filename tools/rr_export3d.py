"""ROB RUN 据点建筑 3D 资产导出器：Addressables bundle -> 自包含 GLB（内嵌贴图）+ manifest.json

关键设计：
  * 只对「种子包」内部对象建索引（path_id 在不同 CAB 之间会撞号）
  * 网格/材质/贴图一律走 PPtr.deref()，可跨 CAB 解析到 materiallibrary / common / props 等依赖包
  * 输出 GLB：单 mesh 多 primitive（按材质分），贴图 PNG 内嵌在 BIN 段，浏览器端零外链

用法:
  python tools/rr_export3d.py --list
  python tools/rr_export3d.py --out out/3d --only Home1,GardenBed --max-tex 512
  python tools/rr_export3d.py --out out/3d --ext all          # 加载全部依赖包（贴图最全，慢）
"""
from __future__ import annotations

import argparse
import ctypes
import io
import json
import os
import struct
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
import UnityPy

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(HERE)

SEED_BUNDLES = [
    "location-settlement-data_assets_all.bundle",
    "shared-environment-plot_assets_all.bundle",
]
SEED_CAB_PREFIX = None  # 由 index() 自动确定


def rss_mb():
    class PMC(ctypes.Structure):
        _fields_ = [("cb", ctypes.c_ulong), ("PageFaultCount", ctypes.c_ulong),
                    ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                    ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                    ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
    pmc = PMC()
    pmc.cb = ctypes.sizeof(PMC)
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.windll.kernel32.GetCurrentProcess(), ctypes.byref(pmc), pmc.cb)
    return pmc.WorkingSetSize / 1e6


# 游戏内容 id -> bundle 内根 GameObject 名
ASSETS = [
    ("Plot",                       "Plot_Runtime",                                 "地块地面",             "Plot"),
    ("Home0",                      "playerhousebase_00_Runtime",                   "Trailer 拖车房",       "MainBuilding"),
    ("Home1",                      "playerhousebase_01_Runtime",                   "Small House 小屋",     "MainBuilding"),
    ("Home2",                      "playerhousebase_02_Runtime",                   "Mansion 豪宅",         "MainBuilding"),
    ("CompoundWall0",              "compound_wall_0_Runtime",                      "Farm Fence 农用栅栏",  "CompoundWall"),
    ("CompoundWall1",              "compound_wall_1_Runtime",                      "Mesh Fence 铁丝网",    "CompoundWall"),
    ("CompoundWall2",              "compound_wall_2_Runtime",                      "Metal Fence 金属栅栏", "CompoundWall"),
    ("CompoundWall3",              "compound_wall_3_Runtime",                      "Concrete Fence 混凝土墙", "CompoundWall"),
    ("CompoundWall4",              "compound_wall_4_Runtime",                      "CompoundWall4",        "CompoundWall"),
    ("CarGarage0",                 "outbuilding_car_garage_0_Runtime",             "Car Garage 车库",      "Outbuilding"),
    ("CarGarage1",                 "outbuilding_car_garage_1_Runtime",             "Large Car Garage 大型车库", "Outbuilding"),
    ("CarLift",                    "outbuilding_car_lift_Runtime",                 "Car Lift 举升机",      "Outbuilding"),
    ("CryptoFarm1",                "outbuilding_crypto_Runtime",                   "Crypto Farm 矿场",     "Outbuilding"),
    ("HelicopterGarage0",          "outbuilding_helicopter_garage_Runtime",        "Helipad 直升机坪",     "Outbuilding"),
    ("MethLab1",                   "outbuilding_meth_Runtime",                     "Chemical Laboratory 化学实验室", "Outbuilding"),
    ("NarcoFarm1",                 "outbuilding_plantation_Runtime",               "Grow Room 种植房",     "Outbuilding"),
    ("Storage1",                   "outbuilding_storage_1_Runtime",                "Warehouse 仓库",       "Outbuilding"),
    ("Workshop1",                  "outbuilding_workshop_1_Runtime",               "Workshop 工坊",        "Outbuilding"),
    ("GardenBed",                  "Runtime_CargoChargeWorkbench_01",              "Grow Table 种植床",    "Workbench"),
    ("LabFreezer1",                "Runtime_CargoChargeWorkbench_LabFreezer_Small", "Industrial Freezer 工业冷柜1", "Workbench"),
    ("LabFreezer2",                "Runtime_CargoChargeWorkbench_LabFreezer_Medium", "工业冷柜2",           "Workbench"),
    ("LabFreezer3",                "Runtime_CargoChargeWorkbench_LabFreezer_Large", "工业冷柜3",            "Workbench"),
    ("Workbench2",                 "Runtime_CargoOpenWorkbenchTable_01",           "Cargo Workbench 开箱台", "Workbench"),
    ("LabTable1",                  "Runtime_CargoOpenWorkbenchLabTable_01",        "Lab Table 实验台",     "Workbench"),
    ("Workbench1",                 "Runtime_CargoExchangeWorkbench_01",            "Contraband Workbench 走私台", "Workbench"),
    ("CargoProductionWorkbench1",  "CargoProductionWorkbenchTable_01_Runtime",     "Chemical Reactor 合成台1", "Workbench"),
    ("CargoProductionWorkbench2",  "CargoProductionWorkbenchTable_02_Runtime",     "Chemical Reactor 合成台2", "Workbench"),
    ("CargoProductionWorkbench3",  "CargoProductionWorkbenchTable_03_Runtime",     "Chemical Reactor 合成台3", "Workbench"),
    ("CollectionTable2",           "Runtime_CollectionsTable_01",                   "Collection Table 收藏台", "Workbench"),
    ("StorageSmall",               "Runtime_StorageSmall_01",                      "Small Safe 小保险箱",  "Storage"),
    ("StorageMedium",              "Runtime_StorageMedium_01",                     "Medium Safe 中保险箱", "Storage"),
    ("StorageBig",                 "Runtime_StorageBig_01",                        "Large Safe 大保险箱",  "Storage"),
    ("OpenedStorageSmall",         "Runtime_OpenedStorageSmall_01",                "Small Nightstand 小床头柜", "Storage"),
    ("OpenedStorageMedium",        "Runtime_OpenedStorageMedium_01",               "Medium Nightstand 中床头柜", "Storage"),
    ("OpenedStorageBig",           "Runtime_OpenedStorageBig_01",                  "Large Nightstand 大床头柜", "Storage"),
    ("ShelvingSmall",              "Runtime_ShelvingSmall_01",                     "Small Rack 小货架",    "Shelving"),
    ("ShelvingMedium",             "Runtime_ShelvingMedium_01",                    "Medium Rack 中货架",   "Shelving"),
    ("ShelvingBig",                "Runtime_ShelvingBig_01",                       "Large Rack 大货架",    "Shelving"),
    ("ClosedShelvingSmall",        "Runtime_ClosedShelvingSmall_01",               "Small Security Cabinet 小安保柜", "Shelving"),
    ("ClosedShelvingMedium",       "Runtime_ClosedShelvingMedium_01",              "Medium Security Cabinet 中安保柜", "Shelving"),
    ("ClosedShelvingBig",          "Runtime_ClosedShelvingBig_01",                 "Large Security Cabinet 大安保柜", "Shelving"),
    ("FirstAidCabinet0",           "Runtime_FirstAidCabinet_01",                   "First Aid Cabinet 急救柜", "Furniture"),
]

SKIP_RE = ("_lod1", "_lod2", "_lod3", "_lod4", "_colliders", "hitbox", "_map", "_collision")


# ---------------------------------------------------------------- math
def quat_to_mat3(x, y, z, w):
    xx, yy, zz = x * x, y * y, z * z
    xy, xz, yz = x * y, x * z, y * z
    wx, wy, wz = w * x, w * y, w * z
    return [
        [1 - 2 * (yy + zz), 2 * (xy - wz), 2 * (xz + wy)],
        [2 * (xy + wz), 1 - 2 * (xx + zz), 2 * (yz - wx)],
        [2 * (xz - wy), 2 * (yz + wx), 1 - 2 * (xx + yy)],
    ]


def local_matrix(t):
    p, q, s = t.m_LocalPosition, t.m_LocalRotation, t.m_LocalScale
    r = quat_to_mat3(q.x, q.y, q.z, q.w)
    sc = (s.x, s.y, s.z)
    m = [[r[i][j] * sc[j] for j in range(3)] + [0.0] for i in range(3)]
    m.append([0.0, 0.0, 0.0, 1.0])
    m[0][3], m[1][3], m[2][3] = p.x, p.y, p.z
    return m


def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


IDENT = [[1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]


def xform_point(m, v):
    x, y, z = v
    return (m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3],
            m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3],
            m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3])


def xform_dir(m, v):
    x, y, z = v
    return (m[0][0] * x + m[0][1] * y + m[0][2] * z,
            m[1][0] * x + m[1][1] * y + m[1][2] * z,
            m[2][0] * x + m[2][1] * y + m[2][2] * z)


# ---------------------------------------------------------------- GLB
class GlbBuilder:
    def __init__(self):
        self.bin = bytearray()
        self.accessors = []
        self.buffer_views = []
        self.materials = []
        self.images = []
        self.textures = []
        self.mesh_prims = []
        self.tex_key_to_index = {}

    def _view(self, data, target=None):
        while len(self.bin) % 4:
            self.bin.append(0)
        off = len(self.bin)
        self.bin.extend(data)
        v = {"buffer": 0, "byteOffset": off, "byteLength": len(data)}
        if target:
            v["target"] = target
        self.buffer_views.append(v)
        return len(self.buffer_views) - 1

    def _acc(self, view, comp_type, count, type_, minmax=None):
        a = {"bufferView": view, "componentType": comp_type, "count": count, "type": type_}
        if minmax:
            a["min"], a["max"] = minmax
        self.accessors.append(a)
        return len(self.accessors) - 1

    def add_image(self, png, mime="image/png"):
        vi = self._view(png)
        self.images.append({"bufferView": vi, "mimeType": mime})
        self.textures.append({"sampler": 0, "source": len(self.images) - 1})
        return len(self.textures) - 1

    def add_material(self, name, rgba, tex_index=None, double_sided=False, alpha_mode="OPAQUE", cutoff=0.5):
        m = {"name": name, "doubleSided": bool(double_sided),
             "pbrMetallicRoughness": {"baseColorFactor": [round(c, 4) for c in rgba],
                                      "metallicFactor": 0.0, "roughnessFactor": 0.82}}
        if alpha_mode == "MASK":
            m["alphaMode"] = "MASK"
            m["alphaCutoff"] = round(float(cutoff) or 0.5, 4)
        elif alpha_mode == "BLEND":
            m["alphaMode"] = "BLEND"
        if tex_index is not None:
            m["pbrMetallicRoughness"]["baseColorTexture"] = {"index": tex_index}
        self.materials.append(m)
        return len(self.materials) - 1

    def add_primitive(self, positions, normals, uvs, indices, material):
        pos_min = [min(p[i] for p in positions) for i in range(3)]
        pos_max = [max(p[i] for p in positions) for i in range(3)]
        vb = struct.pack("<%df" % (len(positions) * 3), *[c for p in positions for c in p])
        attrs = {"POSITION": self._acc(self._view(vb, 34962), 5126, len(positions), "VEC3", [pos_min, pos_max])}
        if normals:
            nb = struct.pack("<%df" % (len(normals) * 3), *[c for n in normals for c in n])
            attrs["NORMAL"] = self._acc(self._view(nb, 34962), 5126, len(normals), "VEC3")
        if uvs:
            ub = struct.pack("<%df" % (len(uvs) * 2), *[c for u in uvs for c in u])
            attrs["TEXCOORD_0"] = self._acc(self._view(ub, 34962), 5126, len(uvs), "VEC2")
        ib = struct.pack("<%dI" % len(indices), *indices)
        prim = {"attributes": attrs, "indices": self._acc(self._view(ib, 34963), 5125, len(indices), "SCALAR"), "mode": 4}
        if material is not None:
            prim["material"] = material
        self.mesh_prims.append(prim)

    def build(self, name):
        gltf = {
            "asset": {"version": "2.0", "generator": "rr_export3d"},
            "scene": 0,
            "scenes": [{"nodes": [0], "name": name}],
            "nodes": [{"mesh": 0, "name": name}],
            "meshes": [{"name": name, "primitives": self.mesh_prims}],
            "accessors": self.accessors,
            "bufferViews": self.buffer_views,
            "buffers": [{"byteLength": len(self.bin)}],
        }
        if self.materials:
            gltf["materials"] = self.materials
        if self.images:
            gltf["images"] = self.images
            gltf["textures"] = self.textures
            gltf["samplers"] = [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}]
        js = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
        while len(js) % 4:
            js += b" "
        bc = bytes(self.bin)
        while len(bc) % 4:
            bc += b"\0"
        total = 12 + 8 + len(js) + 8 + len(bc)
        out = bytearray()
        out += struct.pack("<III", 0x46546C67, 2, total)
        out += struct.pack("<II", len(js), 0x4E4F534A) + js
        out += struct.pack("<II", len(bc), 0x004E4942) + bc
        return bytes(out)


# ---------------------------------------------------------------- extractor
class Extractor:
    def __init__(self, max_tex=512):
        self.env = UnityPy.Environment()
        self.max_tex = max_tex
        self.mesh_cache = {}
        self.mat_cache = {}
        self.tex_cache = {}
        self.tex_fail = 0
        self.tex_ok = 0
        self._glb = None

    def load(self, names):
        for t in names:
            p = os.path.join(AA, t)
            if not os.path.exists(p):
                print("  ! missing bundle", t)
                continue
            t0 = time.time()
            with open(p, "rb") as fh:
                self.env.load_file(fh, name=t)
            print("  loaded %-56s %7.1f MB  %5.1fs  rss=%6.0fMB"
                  % (t, os.path.getsize(p) / 1e6, time.time() - t0, rss_mb()))

    def index(self):
        """只索引种子包自身的对象；跨包对象一律走 PPtr.deref()。"""
        seed_cabs = set()
        for nm in SEED_BUNDLES:
            bf = self.env.files.get(nm)
            if bf is None:
                continue
            for k in bf.files:
                if k.startswith("CAB-"):
                    seed_cabs.add(k.lower())
        self.seed_cabs = seed_cabs

        self.tr, self.go, self.mf, self.mr = {}, {}, {}, {}
        self.children, self.tr_go, self.go_name = {}, {}, {}
        for o in self.env.objects:
            if o.assets_file.name.lower() not in seed_cabs:
                continue
            n = o.type.name
            if n == "Transform":
                self.tr[o.path_id] = o
            elif n == "GameObject":
                self.go[o.path_id] = o
            elif n == "MeshFilter":
                self.mf[o.path_id] = o
            elif n == "MeshRenderer":
                self.mr[o.path_id] = o
        for tid, o in self.tr.items():
            t = o.read()
            gid = getattr(t.m_GameObject, "path_id", 0)
            self.tr_go[tid] = gid
            kids = []
            for c in (t.m_Children or []):
                kids.append(c if isinstance(c, int) else getattr(c, "path_id", c))
            self.children[tid] = kids
        for gid, o in self.go.items():
            self.go_name[gid] = o.read().m_Name
        self.go_tr, self.go_mf, self.go_mr = {}, {}, {}
        for tid, gid in self.tr_go.items():
            self.go_tr[gid] = tid
        for fid, o in self.mf.items():
            self.go_mf.setdefault(getattr(o.read().m_GameObject, "path_id", 0), []).append(fid)
        for rid, o in self.mr.items():
            self.go_mr.setdefault(getattr(o.read().m_GameObject, "path_id", 0), []).append(rid)
        self.roots = {}
        for tid, o in self.tr.items():
            if getattr(o.read().m_Father, "path_id", 0) == 0:
                self.roots[self.go_name.get(self.tr_go.get(tid), "")] = tid

    # ---- 贴图
    def texture_png(self, tex_pptr):
        key = (tex_pptr.m_FileID, tex_pptr.m_PathID)
        if key in self.tex_cache:
            return self.tex_cache[key]
        self.tex_cache[key] = None
        try:
            tex = tex_pptr.read()
            img = tex.image
        except Exception:
            self.tex_fail += 1
            return None
        if img is None:
            self.tex_fail += 1
            return None
        try:
            img = img.convert("RGBA")
        except Exception:
            pass
        w, h = img.size
        if max(w, h) > self.max_tex:
            s = self.max_tex / max(w, h)
            img = img.resize((max(1, int(w * s)), max(1, int(h * s))), 1)
        # 无 alpha 的贴图用 JPEG（体积约为 PNG 的 1/6），有 alpha 的保留 PNG
        buf = io.BytesIO()
        try:
            amin, amax = img.getchannel("A").getextrema()
        except Exception:
            amin = amax = 255
        if amin >= 250:
            img.convert("RGB").save(buf, "JPEG", quality=86, optimize=True, progressive=True)
            mime = "image/jpeg"
        else:
            img.save(buf, "PNG", optimize=True)
            mime = "image/png"
        self.tex_cache[key] = (buf.getvalue(), mime, amin < 250)
        self.tex_ok += 1
        return self.tex_cache[key]

    def material_index(self, mat_pptr):
        key = (mat_pptr.m_FileID, mat_pptr.m_PathID)
        if key in self.mat_cache:
            return self.mat_cache[key]
        glb = self._glb
        rgba = (0.78, 0.75, 0.70, 1.0)
        name = "mat_%d" % mat_pptr.m_PathID
        tex_index = None
        double_sided = False
        alpha_mode = "OPAQUE"
        cutoff = 0.5
        try:
            m = mat_pptr.read()
            name = m.m_Name
            props = m.m_SavedProperties
            for k, c in (props.m_Colors or []):
                if str(k).lower() in ("_color", "_basecolor", "_tintcolor"):
                    rgba = (c.r, c.g, c.b, c.a)
                    break
            floats = {}
            try:
                for k, v in (props.m_Floats or []):
                    floats[str(k).lower()] = v
            except Exception:
                floats = {}
            # Unity 默认背面剔除（_CullMode: 0=Off 1=Front 2=Back）；只有 Off 才做双面
            double_sided = (int(floats.get("_cullmode", 2)) == 0)
            # 植被/海报等使用 Alpha 裁剪；玻璃/箔片使用透明混合
            if int(floats.get("_alphaclip", 0) or 0) == 1 or int(floats.get("_alphatoclip", 0) or 0) == 1:
                alpha_mode = "MASK"
                cutoff = floats.get("_cutoff", floats.get("_alphacutoff", 0.5)) or 0.5
            elif int(floats.get("_surface", 0) or 0) == 1 or int(floats.get("_surfacetype", 0) or 0) == 1:
                alpha_mode = "BLEND"
            te = props.m_TexEnvs
            pairs = te.items() if isinstance(te, dict) else (te or [])
            chosen = None
            for k, v in pairs:
                kn = str(k).lower()
                if kn in ("_maintex", "_basemap"):
                    chosen = v
                    break
            if chosen is None:
                for k, v in pairs:
                    if str(k).lower().startswith(("_main", "_base", "_albedo", "_diffuse")):
                        chosen = v
                        break
            if chosen is not None:
                tp = chosen.m_Texture
                if getattr(tp, "m_PathID", 0):
                    tkey = (tp.m_FileID, tp.m_PathID)
                    ti = glb.tex_key_to_index.get(tkey)
                    if ti is None:
                        got_tex = self.texture_png(tp)
                        if got_tex:
                            blob, mime, has_alpha = got_tex
                            ti = glb.add_image(blob, mime)
                            glb.tex_key_to_index[tkey] = ti
                            # 底面贴图带 alpha 通道 → 几乎必然是 Alpha 裁剪材质（草/叶/网片），
                            # 否则整块面片会被当成不透明平面画出来（一片白）
                            if has_alpha and alpha_mode == "OPAQUE":
                                alpha_mode = "MASK"
                                cutoff = floats.get("_cutoff", floats.get("_alphacutoff", 0.5)) or 0.5
                    if ti is not None:
                        tex_index = ti
                        # 注意：不覆盖 rgba —— glTF 里 baseColorFactor 会与贴图相乘，
                        # 正好对应 Unity 的 _BaseMap * _BaseColor，保留材质色是正确做法
        except Exception:
            pass
        idx = glb.add_material(name, rgba, tex_index, double_sided, alpha_mode, cutoff)
        self.mat_cache[key] = idx
        return idx

    # ---- 网格
    def mesh_geometry(self, mesh_pptr):
        key = (mesh_pptr.m_FileID, mesh_pptr.m_PathID)
        if key in self.mesh_cache:
            return self.mesh_cache[key]
        res = None
        try:
            from UnityPy.helpers.MeshHelper import MeshHandler
            mesh = mesh_pptr.read()
            h = MeshHandler(mesh)
            h.process()
            if h.m_VertexCount and h.m_VertexCount > 0 and h.m_Vertices:
                res = {
                    "verts": [(v[0], v[1], v[2]) for v in h.m_Vertices],
                    "norms": [(n[0], n[1], n[2]) for n in h.m_Normals] if h.m_Normals else None,
                    "uvs": [(u[0], u[1]) for u in h.m_UV0] if h.m_UV0 else None,
                    "tris": h.get_triangles() or [],
                }
        except Exception:
            res = None
        self.mesh_cache[key] = res
        return res

    # ---- 遍历
    def collect(self, root_name):
        if root_name not in self.roots:
            return None
        root = self.roots[root_name]
        buckets = defaultdict(lambda: {"p": [], "n": [], "u": [], "i": [], "has_n": True, "has_u": True})
        stats = {"meshes": 0, "verts": 0, "tris": 0, "skipped": 0, "nodes": 0, "notex_mats": 0, "inactive": 0}
        stack = [(root, IDENT)]
        while stack:
            tid, parent = stack.pop()
            o = self.tr.get(tid)
            if o is None:
                stats["skipped"] += 1
                continue
            t = o.read()
            world = mat_mul(parent, local_matrix(t))
            gid = self.tr_go.get(tid)
            gname = self.go_name.get(gid, "") or ""
            stats["nodes"] += 1
            # 游戏里未激活的对象不渲染，这里同样跳过整棵子树
            gobj = self.go.get(gid)
            if gobj is not None:
                try:
                    if not gobj.read().m_IsActive:
                        stats["inactive"] += 1
                        continue
                except Exception:
                    pass
            low = gname.lower()
            if not any(s in low for s in SKIP_RE):
                mfs = self.go_mf.get(gid, [])
                mrs = self.go_mr.get(gid, [])
                if mfs and mrs:
                    mats = []
                    try:
                        mr = self.mr[mrs[0]].read()
                        mats = list(mr.m_Materials or [])
                    except Exception:
                        mats = []
                    for fid in mfs:
                        try:
                            mfp = self.mf[fid].read()
                            mesh_pptr = mfp.m_Mesh
                            if not getattr(mesh_pptr, "m_PathID", 0):
                                continue
                        except Exception:
                            stats["skipped"] += 1
                            continue
                        geo = self.mesh_geometry(mesh_pptr)
                        if not geo:
                            stats["skipped"] += 1
                            continue
                        stats["meshes"] += 1
                        stats["verts"] += len(geo["verts"])
                        verts = [xform_point(world, v) for v in geo["verts"]]
                        norms = [xform_dir(world, n) for n in geo["norms"]] if geo["norms"] else None
                        uvs = geo["uvs"]
                        for si, tri_group in enumerate(geo["tris"] or [[]]):
                            mp = mats[si] if si < len(mats) else (mats[0] if mats else None)
                            midx = self.material_index(mp) if mp is not None and getattr(mp, "m_PathID", 0) else None
                            if midx is not None and self._glb.materials[midx]["pbrMetallicRoughness"].get("baseColorTexture") is None:
                                stats["notex_mats"] += 1
                            b = buckets[midx]
                            if norms is None:
                                b["has_n"] = False
                            if uvs is None:
                                b["has_u"] = False
                            base = len(b["p"])
                            b["p"].extend(verts)
                            if norms:
                                b["n"].extend(norms)
                            if uvs and len(uvs) == len(verts):
                                b["u"].extend(uvs)
                            elif uvs:
                                b["u"].extend([uvs[k % len(uvs)] for k in range(len(verts))])
                            for tri in tri_group:
                                a, bb, c = tri[0], tri[1], tri[2]
                                b["i"].extend((base + a, base + c, base + bb))  # X 翻转 -> 反转绕序
                                stats["tris"] += 1
            for c in self.children.get(tid, []):
                stack.append((c, world))
        return buckets, stats

    def export_asset(self, cid, root_name, out_dir):
        glb = GlbBuilder()
        self._glb = glb
        self.mat_cache.clear()  # 材质索引是 per-GLB 的，不能跨资产复用
        self.mesh_cache.clear()  # 防止多资产累积把内存吃穿
        got = self.collect(root_name)
        if not got:
            return {"id": cid, "error": "root not found: " + root_name}
        buckets, stats = got
        if not buckets:
            return {"id": cid, "error": "no geometry"}
        xs, ys, zs = [], [], []
        nprim = 0
        for midx, b in buckets.items():
            if not b["p"] or not b["i"]:
                continue
            pos = [(-p[0], p[1], p[2]) for p in b["p"]]
            nr = [(-n[0], n[1], n[2]) for n in b["n"]] if (b["has_n"] and b["n"]) else None
            uv = b["u"] if (b["has_u"] and b["u"]) else None
            glb.add_primitive(pos, nr, uv, b["i"], midx)
            nprim += 1
            for p in pos:
                xs.append(p[0]); ys.append(p[1]); zs.append(p[2])
        data = glb.build(cid)
        with open(os.path.join(out_dir, cid + ".glb"), "wb") as fh:
            fh.write(data)
        box = {"min": [min(xs), min(ys), min(zs)], "max": [max(xs), max(ys), max(zs)]}
        box["size"] = [box["max"][i] - box["min"][i] for i in range(3)]
        return {"id": cid, "root": root_name, "file": cid + ".glb", "bytes": len(data),
                "meshes": stats["meshes"], "verts": stats["verts"], "tris": stats["tris"],
                "skipped": stats["skipped"], "nodes": stats["nodes"], "primitives": nprim,
                "inactive_skipped": stats["inactive"],
                "materials": len(glb.materials), "materials_without_tex": stats["notex_mats"],
                "textures": len(glb.images), "bbox": box}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out/3d")
    ap.add_argument("--only", default="")
    ap.add_argument("--max-tex", type=int, default=512)
    ap.add_argument("--ext", default="env", help="all | env | none")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    if args.list:
        for a in ASSETS:
            print("%-30s %-50s %s" % (a[0], a[1], a[2]))
        return

    out_dir = os.path.abspath(os.path.join(ROOT, args.out)) if not os.path.isabs(args.out) else args.out
    os.makedirs(out_dir, exist_ok=True)
    only = {s.strip() for s in args.only.split(",") if s.strip()}

    extra = []
    cabmap = os.path.join(ROOT, "out", "3d", "cab_map.json")
    if args.ext != "none" and os.path.exists(cabmap):
        with open(cabmap, "r", encoding="utf-8") as fh:
            bb = list(json.load(fh).get("by_bundle", {}).keys())
        if args.ext == "env":
            keep = ("environment-", "shared-environment", "shared-global", "_unitybuiltinassets")
            extra = [b for b in bb if any(k in b for k in keep)]
        else:
            extra = bb
    print("seed bundles + %d dependency bundles" % len(extra))
    ex = Extractor(max_tex=args.max_tex)
    ex.load(SEED_BUNDLES + extra)
    t0 = time.time()
    ex.index()
    print("index %.1fs  roots=%d  rss=%.0fMB" % (time.time() - t0, len(ex.roots), rss_mb()))

    manifest = []
    for cid, root, cn, kind in ASSETS:
        if only and cid not in only:
            continue
        if root not in ex.roots:
            print("  %-30s SKIP (root missing)" % cid)
            continue
        t0 = time.time()
        r = ex.export_asset(cid, root, out_dir)
        r.update({"cn": cn, "kind": kind})
        manifest.append(r)
        if "error" in r:
            print("  %-30s ERROR %s" % (cid, r["error"]))
        else:
            s = r["bbox"]["size"]
            print("  %-30s %6.1fMB mesh=%4d verts=%7d tris=%7d mat=%3d tex=%3d  %.1f×%.1f×%.1f m  %4.1fs"
                  % (cid, r["bytes"] / 1e6, r["meshes"], r["verts"], r["tris"], r["materials"],
                     r["textures"], s[0], s[1], s[2], time.time() - t0))

    mpath = os.path.join(out_dir, "manifest.json")
    old = []
    if os.path.exists(mpath) and only:
        try:
            with open(mpath, "r", encoding="utf-8") as fh:
                old = json.load(fh).get("assets", [])
        except Exception:
            old = []
    merged = {a["id"]: a for a in old if "error" not in a}
    for a in manifest:
        if "error" not in a:
            merged[a["id"]] = a
    order = [a[0] for a in ASSETS]
    final = [merged[i] for i in order if i in merged]
    with open(mpath, "w", encoding="utf-8") as fh:
        json.dump({"assets": final, "tex_ok": ex.tex_ok, "tex_fail": ex.tex_fail,
                   "source": "ROB RUN Addressables (Steam) -> UnityPy -> GLB",
                   "seed_bundles": SEED_BUNDLES, "dependency_bundles": extra},
                  fh, ensure_ascii=False, indent=1)
    print("\nmanifest -> %s  assets=%d  tex_ok=%d tex_fail=%d" % (mpath, len(final), ex.tex_ok, ex.tex_fail))


if __name__ == "__main__":
    main()
