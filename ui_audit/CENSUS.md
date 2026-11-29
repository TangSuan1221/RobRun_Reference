# UI 普查结论（367 个 bundle 全量，UnityPy 1.25.4）

| bundle | UI 对象总数 | RectTransform | Canvas |
|---|---:|---:|---:|
| **space-battle_assets_all.bundle** | **39,013** | **20,434** | **11** |
| **space-global_assets_all.bundle** | **28,232** | **15,198** | **10** |
| **space-realm_assets_all.bundle** | **4,974** | **2,534** | **1** |
| **space-mainmenu_assets_all.bundle** | **2,171** | **1,212** | **0**（纯 prefab，未实例化） |
| inbuild_assets_all.bundle | 118 | 57 | 0 |
| inbuild_assets_zh0.bundle | 118 | 57 | 0 |
| location-prison-data_assets_all.bundle | 83 | 35 | 2 |
| space-global_scenes_all.bundle | 54 | 26 | 3 |
| location-hub-data_assets_all.bundle | 29 | 13 | 2 |
| location-city-standalone_scenes_city_standalone.unity.bundle | 17 | 9 | 1 |
| scriptableobjects_assets_all.bundle | 10 | 5 | 0 |
| location-city-data_assets_all.bundle | 6 | 3 | 1 |
| location-sectorcenter-data_assets_all.bundle | 6 | 3 | 1 |
| location-settlement-data_assets_all.bundle | 6 | 3 | 1 |
| environment_assets_all.bundle | 4 | 4 | 0 |
| tattoo_scenes_tattoounlock.bundle | 4 | 2 | 1 |
| location-sectorcenter-standalone_scenes_all.bundle | 1 | 1 | 0 |
| **其余 350 个 bundle** | **0** | 0 | 0 |

## 关键判定
- **没有独立 ui-prefabs bundle**；UI 全部内嵌在 4 个 space-* 资产包里。
- `tutorial_assets_all.bundle`、`shared-global_assets_all.bundle` **不含 UI**（先前猜测错误）。
- `ui-spriteatlas*` / `ui-skincenter-icons*` 共 100+ 个包 **只有 Sprite/Texture，无 UI 组件**（是皮肤/图标图集，属于「风格化替换」的素材位，不是 UI 结构位）。
- 战斗 HUD 与全局菜单分属两个包：`space-battle_assets_all`（战斗内 UI）+ `space-global_assets_all`（全局/大厅/仓库 UI）+ `space-realm_assets_all`（据点/领域 UI）+ `space-mainmenu_assets_all`（主菜单 prefab）。

## 沙箱硬约束（已实测）
- **任何外部进程（python / pwsh / Out-File / New-Item）对工作区的写操作全部被拒**：
  - `PermissionError(13, 'Permission denied')` — python `open(p,'w')` 对 `ui_audit\out\`、`ui_audit\`、工作区根 三个层级均失败
  - `Out-File: Access to the path ... is denied`
  - `New-Item -ItemType Directory: Access to the path ... is denied`
- **只有 write / edit 工具能写文件与建目录**。
- ⇒ 提取脚本必须：① 用 write 工具落盘；② 运行时申请 `danger-full-access` 升级（一次性重试）；③ 报告必须自行压缩成 markdown（不能把 2 万节点 JSON 灌回上下文）。
