# ROB RUN · 地皮面积与建造锚点 REA 报告

> **目标**：`ROB RUN`（Steam appid 4262460，Kefir Studio，Unity 6000.3.18f1 / IL2CPP / global-metadata v39）
> **本机安装**：`C:\game\steamapps\common\Rob Run`
> **取证日期**：2026-11-28
> **方法**：REA 三栏证据法。本会话没有注册 REA 的 MCP 工具（`open_binary` / `analyze_function` 等不可用），因此用等价的本地链路：IL2CPP `dump.cs`（38,195 个类型）+ 本地化表 + Addressables bundle（UnityPy 解析 prefab / ScriptableObject）+ `GameAssembly.dll` 元数据。
> **证据标记**：
> - `[OBS·代码]`：直接读到的类/字段/方法签名，附 `dump.cs` 行号。
> - `[OBS·资产]`：本地 bundle 里读到的 prefab / ScriptableObject 序列化值。
> - `[OBS·文案]`：玩家可见本地化文本，视为规则的第一手证据。
> - `[INF]`：由 2 处以上观察交叉推出，附推理链。
> - `[UNK]`：本地无证据，需要服务端 references 或运行时手段。

---

## 0. 一页结论

### Q1：拖车 / 小屋 / 豪宅是否有固定面积？地皮上是否有固定锚点？

**有，而且是“模板固定 + 实例锚点固定”的双层固定。**

1. **三种主屋是三个独立模板，不是同一栋房子缩放出来的。**
   - `MainBuildingDescriptions` 只有 `Home0 / Home1 / Home2` 三条 `[OBS·代码]`（dump.cs:32878）。
   - 三条分别映射到本地化 `home_1_name = Trailer`、`home_2_name = Small House`、`home_3_name = Mansion`；`PlotMainBuildingViewDescriptions` 的三条记录就是 `home_0 / home_1 / home_2`，其 `Name` 的 keyId 正好解析到这三个 key `[OBS·资产 + OBS·文案]`。
   - 三个主屋 prefab 是 `playerhousebase_00/01/02_Runtime.prefab`，各自有独立的碰撞体、房间容器、门/窗/家具槽数量；**没有 scale 参数**。`[OBS·资产]`

2. **每栋主屋的“面积”由固定碰撞体/OBB 定义，不由玩家拉墙或扩地决定。**
   - `MainBuildingDescription` 只有 `Colliders`、`Obbs`、`BlockingColliders` 等固定几何字段，没有 `Position`/`Scale`/`Size` 字段 `[OBS·代码]`（dump.cs:125574）。
   - `PlotMainBuildingViewDescription` 只有 `_view`（prefab 引用）、`_mapView`、`Name`，没有缩放/尺寸参数 `[OBS·代码]`（dump.cs:362136）。
   - 运行时放置只接收 `plotPosition` + `plotOrientation`，即“放在地块锚点上、朝向跟随锚点”，没有自由位移/旋转/缩放 `[OBS·代码]`（`PlotMainBuildingViewUpdater` 构造函数，dump.cs:362243）。

3. **地皮本身也是固定模板。**
   - `PlotSchemeDescription` 明确有 `DiagonalSizeXZ`、`Obbs`、`WallObbs`、`BlockingCollider`、`Colliders`，以及三个建造槽：`MainBuildingSlot`、`CompoundWallSlot`、`OutbuildingSlots` `[OBS·代码]`（dump.cs:83842）。地块实例生成后，`PlotDescription` 再保存世界 `Aabb`（dump.cs:83125）。
   - 当前客户端 `PlotSchemeViewDescriptions` 只有一套 scheme（id = `3`），对应 `SettlementPlotScheme3` `[OBS·资产 + OBS·代码]`。
   - 地块实例由 `PlotDescriptionBuilder.Build(entityIdGenerator, position, orientation, plotGradeDescription)` 生成；槽位的世界坐标由 `BuildPlotConstructionSlot(plotPosition, plotOrientation, schemeSlot)` 做“地块位姿 × 槽位局部位姿”得到 `[OBS·代码]`（dump.cs:165778–165798）。**玩家只能买/搬到某个固定地块点，不能改地块边界，也不能在地块内自选建筑位置。**

4. **“多少平方米”在客户端拿不到。**
   - `MainBuildingDescription` / `OutbuildingDescription` 是 `[BinarySerializable]` 的服务器引用对象；`Obbs`/`Colliders` 的具体数值由服务端 references 下发 `[OBS·代码 + INF]`。
   - `PlotSchemeDescription` 的 `DiagonalSizeXZ` / 槽位 `Position` 也没有本地 ScriptableObject 实例；当前只能确认字段存在，不能确认数值 `[UNK]`。
   - 因此本报告能给出**固定面积的机制、层级和每栋的固定槽位数量**，不能给出可靠的 m² 数字；取值路径见 §6。

### Q2：建造系统如何完成？玩家加装附属建筑和家具能否自由建造？锚点在哪里？

**不是自由建造，而是“物品 → 固定槽位”的装配式建造。**

1. **建造的最小单位是槽（Slot），不是自由摆放的物体。**
   - `BuilderSlotModel` 只有三个字段：`SlotViewDescription` + `EntityId` + `IInventoryItemModel` `[OBS·代码]`（dump.cs:392262）。
   - 玩家在 `Plot Plan` 里选主屋/围墙/附属槽，在 `Structure Plan` 里选家具槽；把背包里的建筑/家具物品移进槽，服务端只记录“哪个槽放了哪个物品”，不记录坐标 `[OBS·代码 + OBS·文案]`。

2. **一个地块的建造容量是硬上限：**
   - 主屋 **1** 个（`PlotData.MainBuildingSlot` 单值）。
   - 围墙 **1** 个（`PlotData.CompoundWallSlot` 单值）。
   - 附属建筑 **2** 个（`OutbuildingSlotDescription` 只有 `Slot0`、`Slot1`；`PlotData.OutbuildingSlots` 是这两个 key 的字典）。
   - 合计最多 **1 主屋 + 1 围墙 + 2 附属 = 4 个建筑** `[OBS·代码]`（dump.cs:217345、126785）。

3. **家具也只能放进室内预定义槽。**
   - 主屋内部：储物 8 个候选（每栋实际使用 2/7/7）、货架 7 个候选（实际 1/2/5）、门 15 个候选（实际 3/9/14）、百叶窗 13 个候选（实际 0/4/9）、急救柜 3 个候选（实际 1/2/3）、货物工作台 6 个候选（实际 1/2/3）、收集台 1 个。
   - 附属建筑同理：例如 `Storage1` 实际 6 储物 + 7 货架；`Workshop1` 2 储物 + 5 货架 + 4 货物工作台；`NarcoFarm1` 6 个充电/催熟台。
   - **所有 builder 网络消息都只有 `entityId` / `inventorySlot` / `spotIndex`，没有任何 `Vector3` 位置或 `Quaternion` 旋转字段** `[OBS·代码]`（`Models.Messages.Builder.*`，dump.cs:207709–207937）。客户端类型名里也没有 `FreeBuild` / `Placement` / `GridPlacement` / `MoveFurniture` / `RotateFurniture` 之类的自由摆放类（全量类型名搜索 0 命中）`[OBS·代码]`。

4. **锚点分三层，全部是固定数据：**
   - **聚落层**：`LocationPlotSpotsDescription.SpotsPoints`（`PlotSpotOrientedPoint`，内含 `OrientedPoint.Position + Orientation`）+ 预设索引；`PlotSlotDescription` 有 `Slot0–Slot9` 共 10 个地块位；`BuyPlotMessage(spotIndex)` / `MoveBaseMessage(spotIndex)` 只按 spot 索引选地块。
   - **地块层**：`PlotSchemeDescription.MainBuildingSlot` / `CompoundWallSlot` / `OutbuildingSlots`，每个都是 `PlotConstructionSlotDescription`（局部 `Position + Orientation`）；`PlotDescriptionBuilder.BuildPlotConstructionSlot` 把它们变成世界坐标，写进 `PlotDescription` 的 `LocationPlotConstructionSlotDescription`（`EntityId + Position + Orientation`）。
   - **建筑室内层**：`MainBuildingDescription.StorageSlotsCollection` / `ShelvingSlotsCollection` / `DoorsCollection` / `WindowBlindsCollection` / `FirstAidCabinetSlotsCollection` / `CargoWorkbenchSlotsCollection` / `CollectionTableSlot`，每个值都是 `PlotConstructionSlotDescription`；`MainBuildingExtensions.BuildLocationDescription` 把它们变成 `LocationMainBuildingDescription` 里的 `OrientedPoint`。附属建筑由 `OutbuildingExtensions.BuildLocationDescription` 做同样的事。
   - **一句话：锚点不在玩家手里，也不在场景里临时找；它们是 `PlotSchemeDescription` + `MainBuildingDescription`/`OutbuildingDescription` 两张固定表里的局部位姿，运行时按“地块/建筑的世界位姿”一次性换算成世界坐标。**

---

## 1. 证据源与工作区

| 证据 | 规模 / 路径 | 用途 |
|---|---|---|
| IL2CPP 转储 | `out\il2cpp\dump.cs`，81,987,167 B，38,195 类型 | 所有类/字段/方法签名、行号 |
| 本地化英文表 | `out\loc_en.json`，4,942 条 | 玩家可见规则、主屋名称 |
| 本地化 key 映射 | `out\loc_keymap.json` | 把 SO 里的 keyId 解析成 `home_*_name` |
| Addressables 资产 | `...\StreamingAssets\aa\StandaloneWindows64\*.bundle`，359 个 | prefab、ScriptableObject、场景 |
| 建造相关 SO | `scriptableobjects_assets_all.bundle` | `PlotMainBuildingViewDescriptions`、`PlotSchemeViewDescriptions` 等 |
| 建造相关 prefab | `location-settlement-data_assets_all.bundle` | `playerhousebase_00/01/02_Runtime.prefab`、9 种 `outbuilding_*_Runtime.prefab` |
| 本报告新产物 | `out\rea_view_slots.json` | 从 prefab 序列化数组读出的每栋建筑槽位数量 |
| 既有基线 | `基地建造-逆向分析.md`（457 行） | 槽位类型表、建筑目录、经济/防守等背景；本报告只补充“面积/锚点/自由建造边界”，不重复其内容 |

> 说明：`dump.cs` 的行号会随重新转储变化；本报告引用的是当前工作区文件的行号。资产数值来自本地 bundle，不能替代服务端最终配置。

---

## 2. 空间模型：从聚落到家具的四层容器

```
Settlement（聚落）
  └─ PlotSlotDescription Slot0..Slot9          10 个地块位（LocationPlotSpotsDescription 提供点位/预设）
       └─ Plot（地块实例，PlotDescription）
            ├─ MainBuildingSlot       ×1        主屋锚点
            ├─ CompoundWallSlot       ×1        围墙锚点
            └─ OutbuildingSlots       ×2        附属建筑锚点 Slot0/Slot1
                 ├─ MainBuilding（主屋实例）
                 │    ├─ StorageSlotsCollection      储物槽（候选 8）
                 │    ├─ ShelvingSlotsCollection     货架槽（候选 7）
                 │    ├─ DoorsCollection             门槽（候选 15）
                 │    ├─ WindowBlindsCollection      百叶窗槽（候选 13）
                 │    ├─ FirstAidCabinetSlotsCollection 急救柜槽（候选 3）
                 │    ├─ CargoWorkbenchSlotsCollection  货物工作台槽（候选 6）
                 │    └─ CollectionTableSlot         收集台槽（1）
                 └─ Outbuilding（附属实例）
                      ├─ 同上（储物/货架/门/急救/收集台）
                      ├─ CryptoWorkbenchSlotsCollection  矿机槽（列表，数量数据侧）
                      ├─ CargoProductionWorkbenchSlotsCollection 生产台槽
                      └─ CargoChargeWorkbenchSlotsCollection     充电/催熟台槽
```

- **地块是离散的，不是连续土地。** `PlotSlotDescription` 只有 `Slot0–Slot9` 十个条目 `[OBS·代码]`（dump.cs:65612）；`LocationPlotSpotsDescription` 用 `SpotsPoints` 数组 + `SpotsPointsIndexesPresets` 预设选择实际开放哪些点 `[OBS·代码]`（dump.cs:90019）。所以一个聚落最多 10 块地，具体开几块由预设/服务端决定。
- **一个地块最多放 4 个建筑。** `OutbuildingSlotDescription` 只有两个静态条目 `Slot0`、`Slot1` `[OBS·代码]`（dump.cs:126785）；`PlotData.OutbuildingSlots` 是 `ReferenceMapData<OutbuildingSlotDescription, ...>`，键空间就是这两个 `[OBS·代码]`（dump.cs:217361）。
- **主屋/围墙是单值，不是数组。** `PlotData.MainBuildingSlot` 与 `PlotData.CompoundWallSlot` 都是单个 `IPrimitiveData<...>` `[OBS·代码]`（dump.cs:217357–217359）。这从数据模型上排除了“双主屋”“多围墙”的可能。

---

## 3. Q1：拖车 / 小屋 / 豪宅的“固定面积”

### 3.1 三个主屋 = 三个固定模板

`MainBuildingDescriptions` 只有三条 `[OBS·代码]`（dump.cs:32878）：

| 描述 id | 本地化 key / 名称 | 本地 prefab | 房间容器 | 门 | 百叶窗 | 储物 | 货架 | 急救柜 | 货物工作台 | 收集台 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Home0` | `home_1_name` → **Trailer** | `playerhousebase_00_Runtime.prefab` | 4 | 3 | 0 | 2 | 1 | 1 | 1 | 1 |
| `Home1` | `home_2_name` → **Small House** | `playerhousebase_01_Runtime.prefab` | 7 | 9 | 4 | 7 | 2 | 2 | 2 | 1 |
| `Home2` | `home_3_name` → **Mansion** | `playerhousebase_02_Runtime.prefab` | 7 | 14 | 9 | 7 | 5 | 3 | 3 | 1 |

> **这张表是本地 prefab 的序列化数组长度**：`PlotMainBuildingView` 的 `<StorageRoomIdsBySlotIndex>k__BackingField`、`<ShelvingRoomIdsBySlotIndex>...`、`Doors`、`WindowBlinds`、`PlotContainersView` 等 `[OBS·资产]`。完整原始数据见 `out\rea_view_slots.json`。
> **它不是服务端 `MainBuildingDescription` 的最终槽位字典**；服务端可以少开/多开某个槽，但 prefab 是“这栋房子最多长什么样”的本地硬证据。两者在正常构建下应一致 `[INF]`。

映射链（为什么敢把 `Home0` 叫 Trailer）：
1. `PlotMainBuildingViewDescriptions` 的三条 `Identified._id` 是 `home_0 / home_1 / home_2` `[OBS·资产]`。
2. 它们的 `Name.m_TableEntryReference.m_KeyId` 分别是 `233478058996072448 / 233478081553039360 / 280141695060103168`；`loc_keymap.json` 解析为 `home_1_name / home_2_name / home_3_name`，`loc_en.json` 对应 `Trailer / Small House / Mansion` `[OBS·资产 + OBS·文案]`。
3. `playerhousebase_00` 的 prefab 内部包含 `TrailerBoard_01`、`Trailer_Radio`、`Trailer_Lamp` 等对象；`playerhousebase_02` 的槽位规模最大（14 门/9 百叶窗）`[OBS·资产]`。
4. 因此 `Home0=Trailer`、`Home1=Small House`、`Home2=Mansion` 是**高置信映射**，不是按名字猜的 `[INF]`。

### 3.2 固定面积的证据链

| # | 观察 | 含义 |
|---|---|---|
| 1 | `MainBuildingDescription` 字段只有 `Colliders` / `Obbs` / `BlockingColliders` / 家具槽 / 房间容器 / 门 / 百叶窗 / 车库 / 洗钱台等，没有 `Position`、`Scale`、`Size` `[OBS·代码]`（dump.cs:125574） | 建筑尺寸由固定描述决定，玩家不能缩放 |
| 2 | `PlotMainBuildingViewDescription` 只有 `_view`、`_mapView`、`Name`，没有尺寸/缩放 `[OBS·代码]`（dump.cs:362136） | 视图层也没有“拉大/拉小”的入口 |
| 3 | `PlotMainBuildingViewUpdater` 构造函数只接收 `plotPosition` + `plotOrientation`，没有 scale/offset `[OBS·代码]`（dump.cs:362243） | 放置时只对齐锚点，不改变建筑自身尺寸 |
| 4 | `PlotOutbuildingViewUpdater` 构造函数同样只接收 `position` + `orientation` `[OBS·代码]`（dump.cs:362571） | 附属建筑也是固定尺寸 |
| 5 | 三个 prefab 的房间/门/窗/家具槽数量不同 `[OBS·资产]`（§3.1 表） | 每档是独立美术/布局，不是同一模型的缩放 |
| 6 | 全量类型名搜索没有 `Expand` / `Extension` / `AdditionalRoom` / `HouseUpgrade` / `MainBuildingUpgrade` 这类“扩建主屋/加房间”的类 `[OBS·代码]` | 没有“把拖车扩成豪宅”的运行时机制；换房只能是换一个建筑物品/描述 |

**结论**：拖车/小屋/豪宅各自有固定的占地轮廓（`Obbs`/`Colliders`）和固定的内部槽位布局；**玩家不能改变单栋建筑的 footprint，也不能在同一地块上把主屋“扩建”出额外面积**。想变大，只能换一档主屋（把旧主屋卸下、放入另一档建筑物品）`[INF]`。

### 3.3 地皮本身的固定面积

`PlotSchemeDescription` 是“地块模板”的完整定义 `[OBS·代码]`（dump.cs:83842）：

| 字段 | 类型 | 作用 |
|---|---|---|
| `DiagonalSizeXZ` | `float` | 地块 XZ 对角线尺寸（名字即语义） |
| `Obbs` / `WallObbs` / `Colliders` / `BlockingCollider` | OBB / 碰撞体 | 地块边界、围墙边界、阻挡 |
| `Enter` | `OrientedPoint` | 进入点 |
| `MainBuildingSlot` | `PlotConstructionSlotDescription` | 主屋固定锚点（局部 Position + Orientation） |
| `CompoundWallSlot` | `PlotConstructionSlotDescription` | 围墙固定锚点 |
| `OutbuildingSlots` | `IReadOnlyDictionary<OutbuildingSlotDescription, PlotConstructionSlotDescription>` | 两个附属固定锚点 |
| `ArchitectTableDescription` | `ArchitectTableDescription` | 建筑师桌/建造面板位置 |
| `RentSignPosition` / `RentMarkerPosition` | `Vector3` | 租地牌/标记 |
| `MainBuildingLootPosition` / `OutbuildingLootPositions` / `CompoundWallLootPosition` | `Vector3` | 被攻破后的战利品点 |

地块实例的世界化过程 `[OBS·代码]`：

```
PlotDescriptionBuilder.Build(entityIdGenerator, position, orientation, plotGradeDescription)
  ├─ 取 plotGradeDescription.Scheme（当前客户端只有 SettlementPlotScheme3）
  ├─ BuildPlotConstructionSlot(plotPosition, plotOrientation, schemeSlot)
  │     → LocationPlotConstructionSlotDescription { EntityId, Position, Orientation }
  ├─ BuildArchitectTableDescription(...)
  ├─ GetConstructGeometry(...) → OBB / AABB / 传送点
  └─ 生成 PlotDescription {
         Position, Orientation, Obbs, Aabb,
         MainBuildingSlot, CompoundWallSlot, OutbuildingSlots,
         MainBuildingEntityIds, OutbuildingEntityIds, CompoundWallEntityIds, ...
     }
```

- `BuildPlotConstructionSlot` 的签名就是“世界地块位姿 + 模板局部位姿” `[OBS·代码]`（dump.cs:165798），这是“地皮上有固定锚点”的直接证据。
- `PlotDescription` 同时保存 `Aabb`（`Min`/`Max`/`Size`/`Center`）与 `Obbs`（`Position`/`HalfSize`/`Rotation`）`[OBS·代码]`（dump.cs:83125、208127、208649）。**面积是数据字段，不是玩家编辑出来的。**
- 当前客户端 `PlotSchemeViewDescriptions` 只有一条记录，`Identified._id = "3"` `[OBS·资产]`；`PlotSchemeDescription` 也只有一个静态条目 `SettlementPlotScheme3` `[OBS·代码]`。因此**当前构建下所有地块共用同一套锚点布局**（如果服务端未来按 `PlotGradeDescription` 切多套，客户端需要新增 scheme 资产）`[INF]`。

### 3.4 数值边界：机制已知，m² 未知

| 想知道的数 | 本地能否拿到 | 原因 |
|---|---|---|
| 地块 `DiagonalSizeXZ`、`Obbs`、三个槽位的局部 `Position`，以及实例的 `Aabb` | ❌ `[UNK]` | `PlotSchemeDescription` 没有本地 SO 实例；数值来自 `SettlementPlotScheme3` 的构造/引用数据，当前客户端只有字段结构（`Aabb` 在运行时由 `PlotDescriptionBuilder` 计算） |
| 主屋 `Obbs` / `Colliders` 的具体尺寸 | ❌ `[UNK]` | `MainBuildingDescription` 是 `[BinarySerializable]` 的 references 对象，数值随 `.bytes` 下发 |
| 附属建筑 `Obbs` / 内部槽位坐标 | ❌ `[UNK]` | 同上（`OutbuildingDescription` 也是 `[BinarySerializable]`） |
| 每栋建筑“最多/实际”可用槽位数量 | ✅ `[OBS·资产]` | 本地 prefab 的序列化数组长度（§3.1、§4.5） |

> 注意：本地 prefab 的 Mesh/BoxCollider 包围盒可以量出“视觉大小”，但它包含地块地面、自然装饰、LOD 和室内陈设，**不能当作 gameplay footprint**。本报告不把这类测量值写成面积数字，避免把美术包围盒误当成 `Obbs`。

取值路径（与既有 `基地建造-逆向分析.md §7.5` 一致）：
- **A. 抓包**：游戏启动时 `RemoteReferencesProvider` 走 HTTPS 拉 `*.bytes` references；拿到后按 `*BinarySerializer` 的字段顺序解析 `PlotSchemeDescription` / `MainBuildingDescription`。
- **B. 运行时 dump**：在 `StaticReferences.Build(string environment)` 返回后，从托管堆取 `Enum<PlotSchemeDescription>` / `Enum<MainBuildingDescription>` 单例；EAC 会拦调试器，需要离线/未启用 EAC 的构建。
- **C. 反汇编 `GameAssembly.dll`**：如果 `SettlementPlotScheme3` 是代码常量构造，反汇编 `PlotSchemeDescription..cctor`（RVA 0x40C3140）可读内联常量；如果它来自 references，则回到 A/B。

---

## 4. Q2：建造系统如何完成

### 4.1 核心对象：槽位是唯一接口

`BuilderSlotModel` 只有三个字段 `[OBS·代码]`（dump.cs:392262）：

| 字段 | 类型 | 含义 |
|---|---|---|
| `SlotViewDescription` | `BuilderSlotViewDescription` | 这个槽在 UI 里长什么样（图标、分组、tooltip） |
| `EntityId` | `int` | 服务端给这个槽分配的实体 id |
| `InventoryItemModel` | `IInventoryItemModel` | 当前放在槽里的物品（建筑/家具） |

没有 `Position`、没有 `Rotation`、没有 `Scale`。**槽位自身就是“锚点 + 容器”的结合体；玩家操作的是“哪个物品进哪个槽”，不是“把物体拖到哪里”。**

建造菜单的生成入口也证明了这一点 `[OBS·代码]`（dump.cs:392321–392377）：

```
BuilderSlotsModel
  ├─ OfPlotScheme(...)         → 主屋 / 围墙 / 附属建筑槽
  ├─ OfMainBuilding(...)       → 主屋室内家具槽
  ├─ OfOutbuilding(...)        → 附属室内家具槽
  ├─ OfCargoOpenWorkbench(...) → 开箱台升级槽
  ├─ OfCargoExchangeWorkbench(...)
  ├─ OfCargoProductionWorkbench(...)
  ├─ OfCollectionTable(...)
  ├─ OfMoneyWorkbench(...)
  ├─ OfCargoChargeWorkbench(...)
  └─ OfDefenseBlock(...)
```

`BuilderSlotsModel.Groups` 是 `List<(string, BuilderSlotModel[])>`：面板是“分组 + 格子”，不是 3D 光标 `[OBS·代码]`（dump.cs:392321）。

### 4.2 端到端流程（从买地到家具）

```
1. 买地/搬地
   BuyPlotMessage(spotIndex) / MoveBaseMessage(spotIndex)
   → 服务端按 spotIndex 绑定一个 PlotData
   → PlotData 内含 PlotSlotDescription + MainBuildingSlot + CompoundWallSlot + OutbuildingSlots

2. 生成地块几何与锚点
   PlotModel(PlotDescription, PlotSchemeDescription, PlotData)
   → PlotDescriptionBuilder.Build(...) 把 scheme 的局部槽位换算成世界 LocationPlotConstructionSlotDescription

3. 打开 Plot Plan（建筑师桌）
   ArchitectTableUpdater / ArchitectTableInteractTargetProvider
   → BuilderDialogView + BuilderSlotsModel.OfPlotScheme(...)
   → 列出 MainBuildingSlot / CompoundWallSlot / OutbuildingSlot0 / OutbuildingSlot1 四个建筑槽

4. 放入建筑物品
   玩家把背包里的建筑物品移入某个槽
   → FromInventoryToBuilderMessage(entityId, inventorySlot)
   → 服务端校验 CheckType / cooldown / raid lock / loot blocking
   → 写 PlotData.MainBuildingSlot 或 PlotData.OutbuildingSlots[key]
   → 复制回客户端

5. 建筑实例化
   PlotMainBuildingViewUpdater(plotPosition, plotOrientation, ...)
   PlotOutbuildingViewUpdater(position, orientation, ...)
   PlotCompoundWallViewUpdater(plotPosition, plotOrientation, ...)
   → 在固定锚点加载对应 prefab，生成室内子槽

6. 打开 Structure Plan（室内建造面板）
   BuilderSlotsModel.OfMainBuilding(...) / OfOutbuilding(...)
   → 列出该建筑实际的家具槽（储物/货架/门/百叶窗/急救/工作台/收集台）

7. 放入家具物品
   同上：FromInventoryToBuilderMessage / SwapBuilderWithInventoryMessage
   → 服务端写 MainBuildingData.* 或 OutbuildingData.* 的槽位字典
   → 客户端用 MainBuildingExtensions.BuildLocationDescription /
     OutbuildingExtensions.BuildLocationDescription 生成 Location*Description 的 OrientedPoint
   → 视图在对应锚点生成家具

8. 移除 / 交换 / 搬基地
   BuilderUnsetMessage(entityId)
   SwapBuilderMessage(firstSlotEntityId, secondSlotEntityId)
   SwapBuilderWithInventoryMessage(entityId, fromInventorySlot, toInventorySlot)
   MoveBaseMessage(spotIndex)   // 整块基地搬到另一个地块点，不是自由拖拽
```

### 4.3 玩家能做什么 / 不能做什么

| 玩家动作 | 允许？ | 证据 |
|---|---|---|
| 选一个地块点买/租 | ✅ | `BuyPlotMessage(spotIndex)`；`PlotSlotDescription Slot0–9`；`PlotSpotConfig.MaxSpotsCount` |
| 把整块基地搬到另一个地块点 | ✅（仍受 spot 限制） | `MoveBaseMessage(spotIndex)` |
| 选主屋型号（拖车/小屋/豪宅） | ✅（用建筑物品） | `MainBuildingDescription.InventoryItemFunc` / `GetInventoryItem()`；`BuilderSlotModel.InventoryItemModel` |
| 决定主屋在地块上的位置/朝向 | ❌ | 位置/朝向来自 `PlotSchemeDescription.MainBuildingSlot`；`PlotMainBuildingViewUpdater` 只收 `plotPosition/plotOrientation` |
| 决定围墙位置/形状 | ❌ | `CompoundWallSlot` 固定；`PlotSchemeDescription.WallObbs` 固定 |
| 放第 1/2 个附属建筑 | ✅ | `OutbuildingSlotDescription.Slot0/Slot1` |
| 放第 3 个附属建筑 | ❌ | `OutbuildingSlots` 键空间只有两个；`PlotData.OutbuildingSlots` 是两键字典 |
| 决定附属建筑位置/朝向 | ❌ | `PlotSchemeDescription.OutbuildingSlots` 固定；`PlotOutbuildingViewUpdater` 只收 `position/orientation` |
| 选家具种类（储物/货架/工作台/门/百叶窗…） | ✅（用家具物品） | `StorageDescription.InventoryItemFunc`、`ShelvingDescription.InventoryItemFunc`、`CollectionTableDescription.InventoryItemFunc` |
| 决定家具在房间里的位置/旋转 | ❌ | 每个槽是 `PlotConstructionSlotDescription`（固定 Position/Orientation）；builder 消息无位姿 |
| 在两个槽之间交换家具 | ✅ | `SwapBuilderMessage` / `SwapBuilderWithInventoryMessage` |
| 增加额外房间/扩大建筑 | ❌ | 无 `Expand` / `AdditionalRoom` / `HouseUpgrade` / `MainBuildingUpgrade` 类型；prefab 房间数固定 |
| 自定义建筑外观/皮肤 | 可能有（外观层），但不改变锚点/面积 | `PlotMainBuildingViewDescription` 只有 `_view`/`_mapView`；外观物品与建筑描述分离 `[INF]` |

### 4.4 为什么可以断定“不是自由建造”

1. **网络协议没有位姿字段。** `Models.Messages.Builder` 下的 8 个消息类，字段只有 `EntityId`、`InventorySlotDescription`、`SpotIndex`、`First/SecondSlotEntityId` 等；没有任何 `Vector3` / `Quaternion` / `float rotation` `[OBS·代码]`（dump.cs:207709–207937）。
   - `FromInventoryToBuilderMessage(entityId, slot)`：把背包物品移到“某个 builder 实体”，不是“某个世界坐标”。
   - `SwapBuilderMessage(first, second)`：两个槽实体互换。
   - `BuilderUnsetMessage(entityId)`：清空某个槽。
   - `MoveBaseMessage(spotIndex)`：整块基地换 spot，不是家具换位置。
2. **`BuilderSlotModel` 没有位姿。** 只有视图描述 + 实体 id + 物品模型 `[OBS·代码]`（dump.cs:392262）。
3. **没有自由摆放/网格摆放类。** 全量类型名搜索 `Placement` / `FreeBuild` / `GridPlacement` / `FurniturePlacement` / `MoveFurniture` / `RotateFurniture` 均为 0 命中 `[OBS·代码]`；如果有“拖拽 ghost / 吸附 / 旋转”，通常会有对应的 `*Placement*` / `*Ghost*` / `*Drag*` 类型。
4. **玩家文案说的是 Plan/盒子，不是自由摆放。**
   - `hints_plot_builder_description`：“You can place a **house and other structures** using the **Plot Plan** on your home territory.” `[OBS·文案]`（`loc_en.json:2379`）
   - `hints_set_furniture_description`：“You can expand your base's functionality by placing **furniture boxes** on the **Structure Plan**.” `[OBS·文案]`（`loc_en.json:2394`）
   - `rent_land_plot_benefit_buildings`：“Your own land plot and ability to **place structures** on it” `[OBS·文案]`（`loc_en.json:4158`）
5. **服务端权威。** `PlotData.MainBuildingSlot` / `OutbuildingSlots` 都是 `IPrimitiveData` / `ReferenceMapData`，由服务端写、客户端读 `[OBS·代码]`（dump.cs:217345）。即使客户端改本地坐标，服务端也只认槽位里的描述 id。

### 4.5 锚点到底在哪里

把“锚点”拆成三层，层与层之间是“局部位姿 → 世界位姿”的固定换算：

| 层级 | 锚点类型 | 数据结构 / 字段 | 数量 | 世界坐标怎么来 |
|---|---|---|---|---|
| 聚落 / 地图 | 地块点 | `LocationPlotSpotsDescription.SpotsPoints`（`PlotSpotOrientedPoint` → `OrientedPoint.Position + Orientation`）；`SpotsPointsIndexesPresets`、`Presets` | `PlotSlotDescription Slot0–9` 最多 10；实际由 `PlotSpotConfig.MaxSpotsCount` / preset 决定 | `LocationPlotSpotsModel.GetSpot(spotIndex)` 返回点位；`PlotSlotModel.SpotIndex` 绑定；`BuyPlotMessage(spotIndex)` 选点 |
| 地块 | 主屋 / 围墙 / 附属 | `PlotSchemeDescription.MainBuildingSlot`（1）、`CompoundWallSlot`（1）、`OutbuildingSlots`（2），每个是 `PlotConstructionSlotDescription { Position, Orientation }` | 1 + 1 + 2 | `PlotDescriptionBuilder.BuildPlotConstructionSlot(plotPosition, plotOrientation, schemeSlot)` → `PlotDescription` 的 `LocationPlotConstructionSlotDescription { EntityId, Position, Orientation }` |
| 建筑内部 | 储物 / 货架 / 门 / 百叶窗 / 急救柜 / 工作台 / 收集台 | `MainBuildingDescription.StorageSlotsCollection` 等；`OutbuildingDescription` 的对应集合 + `CryptoWorkbenchSlotsCollection` / `CargoProductionWorkbenchSlotsCollection` / `CargoChargeWorkbenchSlotsCollection`；每个值 `PlotConstructionSlotDescription` | 见 §4.6 表 | `MainBuildingExtensions.BuildLocationDescription(plotModel, description, entityIds)` / `OutbuildingExtensions.BuildLocationDescription(plotModel, outbuildingSlotDescription)` → `LocationMainBuildingDescription` / `LocationOutbuildingDescription` 内的 `OrientedPoint` / `LocationGarageDescription` / `LocationBuilderDoorDescription` |
| UI / 交互 | 槽实体 | `BuilderSlotModel { SlotViewDescription, EntityId, InventoryItemModel }`；`MainBuildingEntityIds` 的字典（`StorageSlots` / `ShelvingSlots` / `DoorIds` / `WindowBlindsIds` / `FirstAidCabinetSlots` / `CargoWorkbenchSlots` …） | 每栋不同 | 服务端 `BuildEntityIds` 生成；客户端用 `EntityId` 发 `FromInventoryToBuilderMessage` / `SwapBuilderMessage` |

关键代码位置：
- `PlotDescriptionBuilder`：dump.cs:165778；`Build` 165783；`BuildPlotConstructionSlot` 165798；`GetConstructGeometry` 165804。
- `MainBuildingExtensions.BuildLocationDescription`：dump.cs:10316。
- `OutbuildingExtensions.BuildLocationDescription`：dump.cs:10370。
- `PlotMainBuildingViewUpdater`：dump.cs:362220（构造函数 362243）。
- `PlotOutbuildingViewUpdater`：dump.cs:362543（构造函数 362571）。
- `PlotCompoundWallViewUpdater`：dump.cs:361984（构造函数 362004）。

> **“锚点位置在哪里”的准确回答**：
> - **数据位置**：地块层在 `PlotSchemeDescription` 的 `MainBuildingSlot` / `CompoundWallSlot` / `OutbuildingSlots`；室内层在 `MainBuildingDescription` / `OutbuildingDescription` 的各个 `*SlotsCollection` / `*Slot` 字段。
> - **世界坐标**：不是手摆的，而是 `PlotDescriptionBuilder.BuildPlotConstructionSlot` 和 `MainBuildingExtensions/OutbuildingExtensions.BuildLocationDescription` 用“父级世界位姿 × 子级局部位姿”算出来的。
> - **数值**：`PlotConstructionSlotDescription.Position` / `Orientation` 和 `OBB.HalfSize` 的**具体数字**在服务端 references 里，本地客户端只有类型和字段 `[UNK]`。

### 4.6 各建筑的实际锚点数量（本地 prefab 序列化数组）

> 读法：`PlotMainBuildingView` / `PlotOutbuildingView` 里每个 `XxxRoomIdsBySlotIndex` 列表的长度 = 该建筑在该类槽位上的锚点数；`Doors` / `WindowBlinds` / `PlotContainersView` 是序列化数组长度。原始 JSON：`out\rea_view_slots.json`。  
> 注意：这是本地 prefab 的“槽位/房间映射”长度，不是服务端 `MainBuildingDescription` 的最终字典；正常构建下应一致，最终以服务端为准 `[INF]`。

#### 主屋（3 种）

| 建筑 | 储物 | 货架 | 急救柜 | 货物工作台 | 收集台 | 门 | 百叶窗 | 房间容器 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trailer / Home0 | 2 | 1 | 1 | 1 | 1 | 3 | 0 | 4 |
| Small House / Home1 | 7 | 2 | 2 | 2 | 1 | 9 | 4 | 7 |
| Mansion / Home2 | 7 | 5 | 3 | 3 | 1 | 14 | 9 | 7 |

#### 附属建筑（9 种）

| 建筑 | 储物 | 货架 | 急救柜 | 货物工作台 | 生产台 | 充电/催熟台 | 收集台 | 门 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CarGarage0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| CarGarage1 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| CarLift | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CryptoFarm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| HelicopterGarage0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MethLab1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| NarcoFarm1 | 1 | 2 | 1 | 0 | 0 | 6 | 0 | 1 |
| Storage1 | 6 | 7 | 1 | 0 | 0 | 0 | 0 | 1 |
| Workshop1 | 2 | 5 | 1 | 4 | 0 | 0 | 0 | 1 |

> **CryptoFarm1 的矿机锚点**不在 `PlotOutbuildingView` 的 room 映射数组里；它由 `OutbuildingDescription.CryptoWorkbenchSlotsCollection`（`Lazy<IReadOnlyList<PlotConstructionSlotDescription>>`）定义，数量在服务端数据侧 `[UNK]`。同理，收集台在多数附属里是 nullable 的单槽（`OutbuildingDescription.CollectionTableSlot`），本地视图数组为 0 不代表服务端一定禁用 `[INF]`。
>
> **车位补充**：`CarGarage0`（`Car Garage`）是 **1 个停车位**；`CarGarage1`（`Large Car Garage`）是 **2 个停车位**；`CarLift` 是独立的车辆举升机，用于车辆 underbody 升级，不是车库等级。[loc_en.json:1932](out/loc_en.json#L1932)、[loc_en.json:1933](out/loc_en.json#L1933)、[loc_en.json:1936](out/loc_en.json#L1936)
>
> 表中的“货物工作台”对应 `PlotBuildingCargoWorkbenchSlotDescription`，开箱台（CargoOpen）和交易台（CargoExchange）共用这套槽类型；“生产台 / 充电台”是附属建筑独有的独立列表（`CargoProductionWorkbenchSlotsCollection` / `CargoChargeWorkbenchSlotsCollection`）。

**从这张表能直接读出的设计结论**：
- **拖车最“轻”**：2 储物 + 1 货架 + 1 急救 + 1 工作台 + 3 门，没有百叶窗，适合作为早期临时基地。
- **小屋是“功能型”**：储物从 2 跳到 7，急救从 1 到 2，工作台 2，开始有 4 个百叶窗；门 9。
- **豪宅是“容量/安全型”**：储物 7、货架 5、急救 3、工作台 3、门 14、百叶窗 9；房间容器数量与小屋相同（7），但每类槽位更密。
- **附属建筑的功能分工非常硬**：Storage1 是纯仓储（6 储物 + 7 货架）；Workshop1 是工作台房（4 货物工作台 + 5 货架）；NarcoFarm1 是 6 个充电/催熟台；MethLab1 是“生产 + 充电 + 开箱”三合一；CarGarage0/1 只有储物/货架/急救，没有生产台。
- **“加装附属建筑”不是自由扩建，而是从 9 种附属里选 2 种放进两个固定槽**；每种附属的内部家具槽也是固定的，不能在其内部再自由隔房间。

---

## 5. 如果要复刻这套系统（设计建议）

### 5.1 数据模型建议

```
PlotSchemeDescription（模板，全局共享）
  ├─ DiagonalSizeXZ / Obbs / WallObbs
  ├─ MainBuildingSlot    : SlotPose
  ├─ CompoundWallSlot    : SlotPose
  └─ OutbuildingSlots[2] : SlotPose

PlotDescription（实例，买地时生成）
  ├─ Position / Orientation / Aabb / Obbs
  ├─ MainBuildingSlot    : WorldSlot { EntityId, Position, Orientation }
  ├─ CompoundWallSlot    : WorldSlot
  └─ OutbuildingSlots[2] : WorldSlot

BuildingDescription（内容，服务端配置）
  ├─ Obbs / Colliders
  ├─ StorageSlots[8] / ShelvingSlots[7] / Doors[15] / WindowBlinds[13]
  ├─ FirstAidCabinetSlots[3] / CargoWorkbenchSlots[6] / CollectionTableSlot[1]
  └─ RoomContainers[7]

BuildingInstance（运行时）
  ├─ 槽位 -> 物品 id/描述 id
  └─ 世界锚点 = 父级 WorldSlot × 子级 LocalSlot
```

**核心原则**：模板（Scheme）与实例（Plot）分离；实例只存“槽位 → 物品”，不存坐标。这样服务端校验简单、复制体积小、天然防作弊。

### 5.2 固定锚点 vs 自由摆放的取舍

| 维度 | 固定锚点（ROB RUN 做法） | 自由摆放 |
|---|---|---|
| 服务端校验 | 只需校验槽类型/物品类型/冷却/权限 | 需要位置合法性、重叠、导航、地形、物理 |
| 复制/存档 | 每个槽一个 id，极小 | 每个物体一个 Transform，体积大 |
| 美术/动画 | 每个槽可手工打磨交互点、镜头、音效 | 需要通用吸附/碰撞/穿模处理 |
| 玩家表达 | 低（只能选物品和槽） | 高 |
| 平衡/防守 | 防守块、门、窗、工作台位置可控 | 玩家可用家具堵路/卡点 |
| 复刻成本 | 低 | 高 |

如果目标不是 1:1 复刻，而是“固定锚点 + 更多外观自由”，可以保留槽位，但给每个槽增加：
- 多套家具皮肤/变体；
- 槽内微调（有限的 ±偏移/朝向预设），服务端只接受离散值；
- 槽位升级（额外槽/加速槽），而不是自由扩建。

---

## 6. Unknown 清单与下一步

| # | 未知项 | 影响 | 建议手段 |
|---|---|---|---|
| 1 | `PlotSchemeDescription.DiagonalSizeXZ` / `Obbs` / 三个槽位的局部坐标 | 无法给出地块实际 m² 和锚点相对位置 | 抓 `references` `.bytes`，按 `PlotSchemeDescription` 字段顺序解析；或运行时 dump `SettlementPlotScheme3` |
| 2 | `MainBuildingDescription.Obbs` / `Colliders` 的具体尺寸 | 无法给出拖车/小屋/豪宅的精确 footprint | 同上；`MainBuildingDescriptionBinarySerializer` 字段顺序可读 |
| 3 | `OutbuildingDescription` 的 `CryptoWorkbenchSlotsCollection` 数量 | CryptoFarm1 的矿机槽数量未知 | 同上；查 `OutbuildingDescription` 的 `CryptoWorkbenchSlotsCollection` 列表长度 |
| 4 | 每个聚落实际启用的 `SpotsPointsIndexesPresets` | 无法知道该聚落开了几个地块点 | 运行时 `LocationPlotSpotsModel` / 服务端 location 数据 |
| 5 | 具体物品与槽位的兼容表（`CheckType` 的规则数据） | 不知道“哪种储物箱能进哪个槽” | `StorageDescription`/`ShelvingDescription` 的 `InventoryItemFunc` + 服务端 references |
| 6 | 服务端是否接受“绕过客户端”的越界放置 | 客户端无协议字段，理论上不能 | 只能服务端测试；客户端侧证据已足够说明“正常路径不能自由摆放” |
| 7 | `PlotGradeDescription.StartGrade` 是否等于 `Grade3` | 如果不同，可能存在第二套 scheme | 运行时读 `StartGrade.Scheme`；当前客户端只有一套 scheme 资产 |

---

## 7. 证据索引

### 7.1 代码（`out\il2cpp\dump.cs`）

| 行号 | 内容 |
|---|---|
| 32878 | `MainBuildingDescriptions`：Home0 / Home1 / Home2 |
| 65612 | `PlotSlotDescription`：Slot0–Slot9（10 个地块位） |
| 77371 | `PlotSpotConfig`：MaxPresetsCount / MaxSpotsCount / Empty 索引 |
| 82918 | `PlotBuildingConfig`：StartMainBuilding / StartCompoundWall / MaxDefensePoints |
| 83125 | `PlotDescription`：Position/Orientation/Obbs/Aabb/MainBuildingSlot/CompoundWallSlot/OutbuildingSlots |
| 83842 | `PlotSchemeDescription`：DiagonalSizeXZ / Obbs / WallObbs / MainBuildingSlot / CompoundWallSlot / OutbuildingSlots |
| 88129 | `LocationDescription`：`_plotSpotsPresetsFunc`、`ContainPlots` 等 |
| 88963 | `LocationPlotSpotsPreset` |
| 89111 | `OrientedPoint`：Position + Orientation |
| 90019 | `LocationPlotSpotsDescription`：SpotsPoints / SpotsPointsIndexesPresets / Presets |
| 90054 | `PlotSpotOrientedPoint`：Point + Index |
| 10316 | `MainBuildingExtensions.BuildLocationDescription` |
| 10370 | `OutbuildingExtensions.BuildLocationDescription` |
| 124964 | `LocationMainBuildingDescription`：所有室内 `OrientedPoint` |
| 125267 | `LocationOutbuildingDescription`：所有室内 `OrientedPoint` |
| 125539 | `LocationPlotConstructionSlotDescription`：EntityId + Position + Orientation |
| 125574 | `MainBuildingDescription`：Colliders/Obbs/BlockingColliders + 所有家具槽集合 |
| 125802 | `MainBuildingEntityIds`：每个槽的实体 id 字典 |
| 126227 | `OutbuildingDescription`：Colliders/Obbs + 所有家具槽集合 |
| 126785 | `OutbuildingSlotDescription`：Slot0 / Slot1（只有两个） |
| 127179 | `PlotConstructionSlotDescription`：Position + Orientation |
| 127293 | `PlotGradeDescription`：Grade3 / StartGrade + GridBorderSize + Scheme |
| 165778 | `PlotDescriptionBuilder`：Build / BuildPlotConstructionSlot / GetConstructGeometry |
| 207709–207937 | `Models.Messages.Builder.*`：8 个建造消息，均无位置/旋转字段 |
| 217345 | `PlotData`：MainBuildingSlot 单值、CompoundWallSlot 单值、OutbuildingSlots 两键字典 |
| 328882 | `PlotMainBuildingView`：Storage/Shelving/FirstAid/CargoWorkbench/CollectionTable 的 RoomIds 列表 + Doors/WindowBlinds/PlotContainersView |
| 329030 | `PlotOutbuildingView`：同类列表 + CargoProduction/CargoCharge |
| 362136 | `PlotMainBuildingViewDescription`：只有 prefab 引用 + Name |
| 362220 | `PlotMainBuildingViewUpdater`：只接收 plotPosition/plotOrientation |
| 362543 | `PlotOutbuildingViewUpdater`：只接收 position/orientation |
| 392262 | `BuilderSlotModel`：SlotViewDescription + EntityId + InventoryItemModel |
| 392321 | `BuilderSlotsModel`：Groups + OfPlotScheme / OfMainBuilding / OfOutbuilding 等工厂 |
| 393305 | `BuilderInputHandler`：UI 输入处理（无世界光标/ghost 放置） |

### 7.2 本地资产

| 资产 | 路径 / 标识 | 用途 |
|---|---|---|
| `PlotMainBuildingViewDescriptions` | `scriptableobjects_assets_all.bundle`，PathID `-1390148378703009574` | home_0/1/2 → prefab GUID + Name keyId |
| `PlotSchemeViewDescriptions` | 同 bundle，PathID `7503784606096118042` | 只有一套 scheme（id=3）；`MainBuildingSlot` / `CompoundWallSlot` / `OutbuildingSlots` 的 UI 描述 |
| `playerhousebase_00/01/02_Runtime.prefab` | `location-settlement-data_assets_all.bundle`，`Assets/Content/Generated/Plots/playerhousebase_0X/...` | 三种主屋的固定布局与槽位数组 |
| `outbuilding_*_Runtime.prefab` | 同 bundle，`Assets/Content/Generated/Plots/outbuilding_*` | 9 种附属的固定布局与槽位数组 |
| `Plot_Runtime.prefab` | 同 bundle，`Assets/Content/Generated/Plots/Plot/Plot_Runtime.prefab` | 地块 template 的视图（非锚点数值；锚点在 scheme 数据） |
| `out\rea_view_slots.json` | 本报告新产物 | 从 prefab 读出的每栋槽位数量原始 JSON |

### 7.3 本地化（`out\loc_en.json`）

| 行号 | key / 文本 |
|---|---|
| 1835 | `home_1_name = Trailer` |
| 1944 | `home_1_description = A basic trailer for temporary accommodation.` |
| 2161 | `home_2_name = Small House` |
| 2162 | `home_2_description = A regular modest house with basic protection.` |
| 1836 | `home_3_name = Mansion` |
| 1945 | `home_3_description = A spacious luxury mansion with a high level of security.` |
| 2379 | `hints_plot_builder_description`：用 **Plot Plan** 放 house/structures |
| 2393–2394 | `hints_set_furniture_header = Structure Plan`；`hints_set_furniture_description`：把 **furniture boxes** 放到 **Structure Plan** |
| 4158 | `rent_land_plot_benefit_buildings`：在自有地块上 **place structures** |

### 7.4 复现（本地 prefab 槽位数量）

```powershell
# 使用会话自带的 Python + 工作区已解包的 UnityPy
$py = "$env:USERPROFILE\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
$env:PYTHONPATH = "$PWD\tools\pylib"
$env:PYTHONIOENCODING = "utf-8"

# 读取 location-settlement-data bundle 中所有 PlotMainBuildingView / PlotOutbuildingView
# 的 <XxxRoomIdsBySlotIndex> / Doors / WindowBlinds / PlotContainersView 长度
& $py .\tools\rea_view_slots.py
# 产物：out\rea_view_slots.json（本报告 §3.1、§4.6 的原始数据）
```

> 依赖：`location-settlement-data_assets_all.bundle` 位于 `C:\game\steamapps\common\Rob Run\ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64\`。脚本中的 `AA` 常量按本机路径写死；换机器时改这一行即可。

---

## 8. 一句话给“想照着建”的人

> ROB RUN 的基地是**“固定地块模板 + 固定建筑锚点 + 固定家具槽位”的装配式建造**：一个地块最多 1 主屋 + 1 围墙 + 2 附属；每栋建筑有自己的固定 footprint 和固定室内槽位数量；玩家只能决定“哪个物品放进哪个槽”，不能决定位置、朝向、缩放，也不能扩地/扩房。拖车/小屋/豪宅是三套独立模板，不是同一栋房子的缩放；它们的面积和锚点数值在服务端 references 里，客户端只有完整的 schema 和本地 prefab 证据。
