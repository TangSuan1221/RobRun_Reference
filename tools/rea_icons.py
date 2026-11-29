"""REA: icon sprite and sprite-atlas specs for bag/keychain icons."""
import json
import os

import UnityPy

UnityPy.config.FALLBACK_UNITY_VERSION = "6000.3.18f1"
AA = r"C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")


def main():
    result = {}
    for bundle in ("ui-skincenter-icons_assets_bag.bundle", "ui-skincenter-icons_assets_fbag.bundle",
                   "ui-skincenter-icons_assets_keychain.bundle"):
        env = UnityPy.load(os.path.join(AA, bundle))
        sprites = []
        for obj in env.objects:
            if obj.type.name != "Sprite":
                continue
            t = obj.read_typetree()
            rd = t.get("m_RD") or {}
            sprites.append({
                "name": t.get("m_Name"),
                "rect": t.get("m_Rect"),
                "pixels_to_units": t.get("m_PixelsToUnits"),
                "atlas_tags": t.get("m_AtlasTags"),
                "atlas_guid_ptr": t.get("m_SpriteAtlas"),
                "settings_raw": rd.get("settingsRaw"),
                "downscale": rd.get("downscaleMultiplier"),
            })
        result[bundle] = sprites
        print(bundle, "sprites", len(sprites), "sample", sprites[0] if sprites else None)

    for bundle in ("ui-spriteatlas_assets_bagsspriteatlas_qhd.bundle", "ui-spriteatlas_assets_bagsspriteatlas_hd.bundle",
                   "ui-spriteatlas_assets_bagsspriteatlas_4k.bundle", "ui-spriteatlas_assets_fbagsspriteatlas_qhd.bundle",
                   "ui-spriteatlas_assets_fbagsspriteatlas_hd.bundle", "ui-spriteatlas_assets_fbagsspriteatlas_4k.bundle",
                   "ui-spriteatlas_assets_keychainsspriteatlas_qhd.bundle", "ui-spriteatlas_assets_keychainsspriteatlas_hd.bundle",
                   "ui-spriteatlas_assets_keychainsspriteatlas_4k.bundle"):
        env = UnityPy.load(os.path.join(AA, bundle))
        textures = []
        for obj in env.objects:
            if obj.type.name != "Texture2D":
                continue
            t = obj.read_typetree()
            textures.append({"name": t.get("m_Name"), "w": t.get("m_Width"), "h": t.get("m_Height"),
                             "format": t.get("m_TextureFormat"), "mips": t.get("m_MipCount")})
        result[bundle] = textures
        print(bundle, textures)

    json.dump(result, open(os.path.join(OUT, "rea_icons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
