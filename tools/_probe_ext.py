"""Probe bundle externals (dependency bundle names) so textures/materials can be resolved."""
import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pylib"))
import UnityPy

AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
env = UnityPy.Environment()
for t in ["location-settlement-data_assets_all.bundle", "shared-environment-plot_assets_all.bundle"]:
    with open(os.path.join(AA, t), "rb") as fh:
        env.load_file(fh, name=t, is_dependency=False)

for name, f in env.files.items():
    print("=== file:", name, type(f).__name__)
    for attr in ("externals", "m_Externals"):
        ext = getattr(f, attr, None)
        if ext:
            print("  externals (%d):" % len(ext))
            for e in ext:
                if isinstance(e, (list, tuple)):
                    print("   ", e)
                else:
                    print("   ", getattr(e, "path", e), "|", getattr(e, "name", ""))
            break
    # 统计材质是否有贴图
    break
