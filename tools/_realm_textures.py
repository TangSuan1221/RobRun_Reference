import os, json
import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
BUNDLE = os.path.join(AA, "space-realm_assets_all.bundle")

env = UnityPy.load(BUNDLE)
rows = []
for o in env.objects:
    t = o.type.name
    try:
        if t in ("Texture2D", "Sprite"):
            d = o.read()
            nm = getattr(d, "m_Name", "") or (getattr(d, "m_Name", ""))
            w = getattr(d, "m_Width", 0)
            h = getattr(d, "m_Height", 0)
            if t == "Sprite":
                rows.append((t, nm, "", ""))
            else:
                rows.append((t, nm, w, h))
        elif t in ("GameObject", "MonoBehaviour", "Material"):
            rows.append((t, "", "", ""))
    except Exception as e:
        rows.append((t, "ERR:%s" % e, "", ""))

tex = [r for r in rows if r[0] == "Texture2D"]
tex.sort(key=lambda r: -(r[2] * r[3] if isinstance(r[2], int) else 0))
print("=== Texture2D 前 40（按面积） ===")
for t, nm, w, h in tex[:40]:
    print("%-40s %5sx%-5s" % (nm, w, h))
print("总对象:", len(rows), " Texture2D:", len(tex))
cnt = {}
for r in rows:
    cnt[r[0]] = cnt.get(r[0], 0) + 1
print("类型分布:", sorted(cnt.items(), key=lambda x: -x[1])[:15])
