# docs_rea · REA 研究成果总索引

> **REA** = Reverse Engineer Anything：对 `ROB RUN`（Steam appid **4262460**，Kefir Studio，Unity **6000.3.18f1** / IL2CPP / `global-metadata.dat` v39，`GameAssembly.dll` 148,323,840 B）做客户端逆向的**证据纪律**：
> `[实证]` 能直接复核的字节/字段/行号/字面量 ｜ `[推断]` ≥2 处实证交叉并附推理链 ｜ `[未知]` 本地无值，必须运行时/服务端/抓包才能拿到，且写明取法。
>
> **本目录只放"从 ROB RUN 客户端里挖出来的东西"**。其他游戏的参考在 `docs_refs\`；自研策划在 `docs_design\`；给人/AI 的任务书在 `docs_prompts\`；按子系统编号的逆向流水线在 `docs_reverse\`；商业化专项在 `docs_monetization\`。
>
> 建立日期：2026-11-30（由工作区根目录散落文件归并而来，内容未改）

---

## 1. 分类总表

| 分类 | 文档 | 行数 | 规模 | 一句话内容 |
|---|---|---|---|---|
| **01 地皮与建造** | `REA-地皮与建造锚点-ROBRUN.md` | 530 | 43.6 KB | 地皮面积、主屋三档锚点、房间容器、锚点体系；回答"能建多大、锚点在哪" |
| | `基地建造-逆向分析.md` | 384 | 40.6 KB | 建造系统全景：32 种建造槽类型表、建筑目录、经济与防守背景 |
| | `营地建造系统-可复刻设计说明.md` | 470 | 46.2 KB | 以"可复刻"为目标重写：UI 规格 + 复刻路线 + §7.6 主屋内置储物位 7 个 |
| | `豪宅室内槽位与交互物布局尺寸预留规范-ROBRUN.md` | 429 | 38.7 KB | **第 3 轮深挖产出**：7 房间容器 / 14 门 / 9 百叶 / 11 交互物全坐标 + 12 条硬规则 R1–R12 |
| **02 角色与外观** | `REA-角色背包与挂饰-资产制作规范-ROBRUN.md` | 818 | 53.6 KB | 背包 46 ID（18 有资产）/ 挂坠 51 ID（16 有资产）+ `bag_jnt`/`keychain` 双锚点 + LOD 规范 |
| **03 附属建筑与交互** | `REA-附属建筑交互点与动画点-ROBRUN.md` | 407 | 25.4 KB | 所有附属建筑型号的槽位清单 + 交互点 + 动画点（美工可直接开工的粒度） |
| **04 多人占用** | `多人交互物占用-实现规格.md` | 718 | 47.5 KB | 两个以上玩家同时动同一个交互物怎么办：三层锁 + 12 类竞态的实现规格 |
| **05 美术资产盘点** | `基地相关美术资产清单.md` | 541 | 39.9 KB | 美术排产/外包拆包的**唯一口径表**：74 张注册表 / 568 条内容 id，逐条可对回游戏内 |
| **06 地图与地形** | `REA-据点地图地形与地皮预留-ROBRUN.md` | 326 | 31.0 KB | **给关卡美术的施工图**：五层地表语法与配比、可建性 7 判据、pad 整平规格（T0/T1/T2）、10 据点地形身份 ↔ 点位策略、minimap 底图约束 |

合计 **9 份 / 4,623 行 / 366.5 KB**。

---

## 2. 按"想问的问题"找文档

| 你想知道 | 看这份 | 关键结论 |
|---|---|---|
| 主屋（小屋/拖车/豪宅）能建多大？锚点在哪？ | `REA-地皮与建造锚点-ROBRUN.md` §4.6 / §5.1 | 三档独立模板，不可扩建；`RoomContainers[7]` |
| 豪宅室内到底有几个槽位？ | `豪宅室内槽位与交互物布局尺寸预留规范-ROBRUN.md` §1–§2 | 建筑侧合计 **49 槽**（7 容器+14 门+9 百叶+7 储物+5 货架+3 急救柜+3 工作台+1 收集台） |
| 家具真实尺寸是多少？ | 同上 §3 + `out\model_bboxes.tsv` | 冷冻柜 2.707 m 是全宅最高件；生产线最大 7.697×4.091×9.014 m |
| 建造系统到底有多少种可建物？ | `基地建造-逆向分析.md` §3 + `基地相关美术资产清单.md` | 32 种 `PlotBuilderSlotTypeDescription`；568 条内容 id |
| 背包/挂坠锚点怎么挂？ | `REA-角色背包与挂饰-资产制作规范-ROBRUN.md` §3.2 | `bag_jnt` 挂 `spine_2` + `keychain` 子锚点（男女偏移不同） |
| 附属建筑的交互点/动画点在哪？ | `REA-附属建筑交互点与动画点-ROBRUN.md` | 按型号给出的锚点表 |
| 多人抢同一个交互物怎么处理？ | `多人交互物占用-实现规格.md` | 三层锁 + 12 竞态 + 占用状态机 |
| 美术要排多少工作量？ | `基地相关美术资产清单.md` | 74 注册表 / 568 id 的封闭清单，可直接拆包 |
| **据点地图怎么造？地皮该预留多大、放哪？** | `REA-据点地图地形与地皮预留-ROBRUN.md` §3–§6 | 地表配比 基底沙 57.5% / 沙丘 26.6% / 亮沙盆 9.5%（不留地皮）/ 路 4.4%；点位判据 平地率≥70%、到路 35–65 px、到丘 0–8 px、点距≥75 px；pad **T1 推荐整平 44×48 m**（T2 50×52 m） |

---

## 3. 建议阅读顺序

1. **先看口径**：`基地建造-逆向分析.md`（系统全景）→ `基地相关美术资产清单.md`（资产总量）
2. **再看空间**：`REA-地皮与建造锚点-ROBRUN.md`（三档 + 锚点）→ `豪宅室内槽位与交互物布局尺寸预留规范-ROBRUN.md`（单档做到坐标级）
3. **再看复刻**：`营地建造系统-可复刻设计说明.md`（把逆向结果变成能落地的设计说明）
4. **旁支**：角色侧 `REA-角色背包与挂饰…`；交互侧 `REA-附属建筑交互点…` + `多人交互物占用-实现规格.md`

---

## 4. 数据源与工具（本目录所有结论的可复现路径）

**证据源**（均在 `out\`）

| 文件 | 规模 | 用途 |
|---|---|---|
| `out\il2cpp\dump.cs` | 2,070,513 行 / 82 MB | 所有字段/方法/常量/行号（`grep` 定位类定义的首选） |
| `out\l10n_en.json` | 3 张表 / **4,947 条** | 玩家可见文案第一手证据：`StaticStrings_en-US` 4,887 + `RealmNames_en-US` 55 + `TimeFormatterAbbreviations` 5 |
| `out\mb_all.jsonl` | 144,106 条 MonoBehaviour | 只有 bundle/path_id/script/name/keys，**不含值**（要值必须回 bundle） |
| `out\so_dump` `so_dump2` `so_dump3` | 34 个 SO typetree | ScriptableObject 实际值 |
| `out\model_bboxes.tsv` | 1,377 个模型包围盒 | 家具/建筑真实尺寸（B 级证据） |
| `out\rea_mansion_*.tsv/json` | 见下 | 豪宅专项：`_tree.tsv`(756 KB 全节点世界坐标)、`_colliders.tsv`(1,351 碰撞体)、`_anchors.tsv`(142 锚点)、`_hier.json`(4,043 节点) |

**游戏安装**：`D:\SteamLibrary\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64`
（旧文档里写的 `C:\game\steamapps\common\Rob Run` 是另一台机器，已失效）

**关键 bundle**：`location-settlement-data_assets_all.bundle`、`scriptableobjects_assets_all.bundle`、`space-realm_assets_all.bundle`

**工具**（均在 `tools\`，运行时需 `PYTHONPATH=tools\pylib` 且 `PYTHONIOENCODING=utf-8`，输出重定向到文件否则中文会 `UnicodeEncodeError: 'gbk'`）

| 脚本 | 作用 |
|---|---|
| `rea_mansion_dump.py` / `rea_mansion_extract.py` | 豪宅 prefab 全层级 + 槽位引用解析 |
| `rea_mansion_colliders.py` | 导出 1,351 个碰撞体 + 142 个锚点 |
| `rea_mansion_agg.py` / `rea_mansion_pernode.py` | 按组聚合包围盒 / 逐节点包围盒 |
| `rea_mansion_floorplan.py` | 0.5 m 网格占位图（1F/2F） |
| `rea_obj_bbox.py` | 49 个 prefab / 1,377 个模型的包围盒 |
| `_dumpone.py <path_id>` | 任意单 SO 的 typetree dump |
| `_realm_textures.py` / `_locales_probe.py` | realm bundle 贴图清单 / locale 清单 |

---

## 5. 与其它目录的关系

```
out\ + tools\            ← 原始证据与提取脚本（证据层）
   ↓
docs_rea\（本目录）       ← REA 逆向成果：空间、资产、交互、尺寸（事实层）
   ↓                    ↘
docs_reverse\            ← 16 子系统 × 设计(D)+技术(T) 编号流水线（体系层）
docs_monetization\       ← M01–M12 商业化专项（体系层）
   ↓
docs_design\             ← 自研策划与商业化方案（决策层）
docs_prompts\            ← 美术 AI / 策划开工任务书（执行层）
docs_refs\               ← 其他游戏参考（外部借鉴，不进事实链）
```

---

## 6. 证据等级提示（引用本目录结论时请注意）

- **A 级（可直接引用）**：`dump.cs` 的类/字段、`l10n_en.json` 的字面量、prefab 序列化值（槽位数组长度、锚点 transform）、SO typetree 实际值。
- **B 级（可用但要标注口径）**：OBJ 模型包围盒（顶点算出的几何尺寸，不含挂点与动画）、0.5 m 网格占位图（含楼板分块带噪声）。
- **U 级（未知，不可当结论用）**：5 类槽位（储物/货架/急救柜/货物工作台/收集台）的**世界坐标**——描述数据 `PlotConstructionSlotDescription` 只有 `Position`+`Orientation`，值不在 prefab 内，`Settlement` blob 位级打包未解开；槽位↔房间绑定规则同理。
- 本目录多份文档成文较早（2026-11-25 ~ 11-28），其中"游戏安装路径 `C:\game\…`"、"房间布局 UNKNOWN"、"室内 44 槽位"等表述已被后续轮次修正，**以 `豪宅室内槽位与交互物布局尺寸预留规范-ROBRUN.md` 为准**。
