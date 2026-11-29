"""定位外部 CAB 分布在哪个 .bundle 文件里：对 AA 目录做原始字节扫描。

输出 out/3d/cab_map.json  + 直接生成需要加载的 bundle 名单。
"""
import json
import mmap
import os
import re
import sys

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "3d")
SEED = ["location-settlement-data_assets_all.bundle", "shared-environment-plot_assets_all.bundle"]

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
import UnityPy


def externals_of(bundle_path):
    env = UnityPy.Environment()
    with open(bundle_path, "rb") as fh:
        bf = env.load_file(fh, name=os.path.basename(bundle_path))
    out = set()
    for sf in bf.files.values():
        if hasattr(sf, "externals"):
            for e in sf.externals or []:
                nm = getattr(e, "name", "") or ""
                if nm.startswith("CAB-"):
                    out.add(nm)
    return out


def main():
    need = set()
    for b in SEED:
        need |= externals_of(os.path.join(AA, b))
    print("needed CABs:", len(need))

    # 已加载的包自身 CAB 不算
    for b in SEED:
        env = UnityPy.Environment()
        with open(os.path.join(AA, b), "rb") as fh:
            bf = env.load_file(fh, name=b)
        for k in list(bf.files.keys()):
            if k.startswith("CAB-"):
                need.discard(k)
    print("needed outside seeds:", len(need))

    pats = {h: h.encode() for h in need}
    found = {}
    files = sorted(os.listdir(AA))
    total = 0
    for i, fn in enumerate(files):
        p = os.path.join(AA, fn)
        if not os.path.isfile(p):
            continue
        sz = os.path.getsize(p)
        if sz < 1024:
            continue
        remaining = dict(pats)
        try:
            with open(p, "rb") as fh:
                mm = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
                for h in list(remaining):
                    idx = mm.find(remaining[h])
                    if idx >= 0:
                        found[h] = fn
                        remaining.pop(h)
                mm.close()
        except Exception as e:
            print("  !", fn, e)
        if not remaining:
            pats = {}
        else:
            pats = remaining
        if (i + 1) % 60 == 0:
            print("  scanned %d/%d  found=%d" % (i + 1, len(files), len(found)))
        if not pats:
            break
    print("\nfound %d/%d" % (len(found), len(need) + len(found)))
    by_bundle = {}
    for cab, fn in found.items():
        by_bundle.setdefault(fn, []).append(cab)
    for fn, cabs in sorted(by_bundle.items(), key=lambda kv: -len(kv[1])):
        print("  %-58s %2d cabs  %6.1f MB" % (fn, len(cabs), os.path.getsize(os.path.join(AA, fn)) / 1e6))
    missing = sorted(need - set(found))
    if missing:
        print("\nmissing:", missing)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "cab_map.json"), "w", encoding="utf-8") as fh:
        json.dump({"map": found, "by_bundle": by_bundle, "missing": missing}, fh, indent=1)
    print("\n-> out/3d/cab_map.json")
    print("EXTRA_BUNDLES =", json.dumps(sorted(by_bundle.keys()), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
