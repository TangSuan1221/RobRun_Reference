import os, json
import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"

for fn in ("localization-locales_assets_all.bundle",):
    p = os.path.join(AA, fn)
    print("=" * 80)
    print(fn, os.path.getsize(p), "B")
    env = UnityPy.load(p)
    for o in env.objects:
        if o.type.name != "MonoBehaviour":
            continue
        try:
            tt = o.read_typetree()
        except Exception as e:
            print("ERR", e)
            continue
        s = json.dumps(tt, ensure_ascii=False)
        print("--- MonoBehaviour", tt.get("m_Name"), len(s), "B")
        # 打印里面出现的语言代码样串
        import re
        codes = sorted(set(re.findall(r'\b(?:en-US|en|fr|de|pt-BR|pt|ru-RU|ru|es-ES|es|zh-Hans|zh-Hant|zh|ja|ko|it|pl|tr|ar|hi|id|th|vi)\b', s)))
        print("locale codes:", codes)
        print(s[:1200])
