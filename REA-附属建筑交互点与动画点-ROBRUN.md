# ROB RUN · 附属建筑交互点 / 槽位 / 动画点 REA

> **目标**：把 ROB RUN 所有玩家地块附属建筑（含可购买/解锁的型号）拆成美工 AI 能直接开工的“槽位清单 + 交互点清单 + 动画点清单”。
> **对象**：`ROB RUN`（Steam appid 4262460，Kefir Studio，Unity 6000.3.18f1 / IL2CPP / metadata v39）
> **本机安装**：`C:\game\steamapps\common\Rob Run`
> **取证日期**：2026-11-29
> **方法**：REA 三栏证据法。使用本地 `dump.cs` + 本地化表 + Addressables prefab（UnityPy 解析）+ 既有 `REA-地皮与建造锚点-ROBRUN.md`。
> **坐标说明**：文中的 `(x,y,z)` 是 **prefab 本地坐标**（相对 prefab 根节点），用于美术摆放/对齐；服务端最终槽位锚点（`LocationOutbuildingDescription` 的 `OrientedPoint`）的数值在 references 里，客户端只有 schema，具体数值标 `[UNK]`。

---

## 0. 结论速览

### 0.1 九种附属建筑（含可购买型号）

| # | 附属 id | 本地化名 | 定位 | 关键差异 |
|---|---|---|---|---|
| 1 | `CarGarage0` | Car Garage | 小车库 | **1 个车位**；2 储物 + 1 货架 + 1 急救 |
| 2 | `CarGarage1` | Large Car Garage | 大车库 | **2 个车位**；2 储物 + 2 货架 + 1 急救 |
| 3 | `CarLift` | Car Lift | 外部举升机 | 无家具槽；电梯式升降；无门/建造面板/防御块 |
| 4 | `CryptoFarm1` | Crypto Farm | 矿场 | 无储物/货架/急救；矿机槽数据侧；1 门 |
| 5 | `HelicopterGarage0` | Helipad | 直升机坪 | 1 个直升机位；无家具槽；无门/建造面板/防御块 |
| 6 | `MethLab1` | Chemical Laboratory | 化学实验室 | 1 货架 + 1 急救 + 1 货物台 + 1 生产台 + 1 充电台；烟雾 VFX |
| 7 | `NarcoFarm1` | Grow Room | 种植室 | 1 储物 + 2 货架 + 1 急救 + **6 充电/催熟台** |
| 8 | `Storage1` | Warehouse | 仓库 | **6 储物 + 7 货架** + 1 急救 |
| 9 | `Workshop1` | Workshop | 工坊 | 2 储物 + 5 货架 + 1 急救 + **4 货物工作台** |

> `CarGarage0/1` 不是等级关系，是两个独立型号：Car Garage（1 停车位）和 Large Car Garage（2 停车位）。`CarLift` 是独立附属，不是车库升级。[loc_en.json:1932](out/loc_en.json#L1932)、[loc_en.json:1933](out/loc_en.json#L1933)

### 0.2 每个附属都有的“三类点”

1. **建筑级交互点**：`SlotsInteractPosition` + `FurnitureInteractDescription`，用于打开该附属的 Structure Plan（家具槽位模式）。[dump.cs:125271](out/il2cpp/dump.cs#L125271)
2. **槽位锚点**：`StoragePoints` / `ShelvingPoints` / `CargoWorkbenchPoints` / `FirstAidCabinetPoints` / `CryptoWorkbenchPoints` / `CargoProductionWorkbenchPoints` / `CargoChargeWorkbenchPoints` / `CollectionTablePoint` / `Doors` / `DefenseBlockDescription` / `CarGarage` / `HelicopterGarage`。[dump.cs:125267](out/il2cpp/dump.cs#L125267)
3. **动画点**：
   - 门：`DoorEntityView` 的 `OpenForwardAnimation` / `OpenBackwardAnimation`（TweenGroup）。
   - 车库门/举升机：`KinematicObjectsControllerView`，两态 `Point1 ↔ Point2`，带 `InteractPoint`。
   - 实验室烟雾：`MethLaboratoryView.LabSmokeParent`。
   - 槽位内容物：储物箱/货架的开门 TweenGroup、充电台 `DoorAnimation`/`WorkingState`、生产台 `TimerParent`/`SoundEmitter`、收集台升级槽等。

### 0.3 总表

| 附属 | 车位 | 直升机 | 储物 | 货架 | 急救 | 货物台 | 生产台 | 充电台 | 收集台 | 门 | 建造面板 | 防御块 | 动画控制器 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|
| CarGarage0 | 1 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | ✅ | ✅ | 1 Gate |
| CarGarage1 | 2 | 0 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | ✅ | ✅ | 1 Gate |
| CarLift | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ❌ | ❌ | 1 Elevator |
| CryptoFarm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | ✅ | ✅ | 0 |
| HelicopterGarage0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ❌ | ❌ | 0 |
| MethLab1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | ✅ | ✅ | 1 Gate |
| NarcoFarm1 | 0 | 0 | 1 | 2 | 1 | 0 | 0 | 6 | 0 | 1 | ✅ | ✅ | 0 |
| Storage1 | 0 | 0 | 6 | 7 | 1 | 0 | 0 | 0 | 0 | 1 | ✅ | ✅ | 1 Gate |
| Workshop1 | 0 | 0 | 2 | 5 | 1 | 4 | 0 | 0 | 0 | 1 | ✅ | ✅ | 1 Gate |

> 来源：本地 prefab 的 `PlotOutbuildingView` 序列化数组长度 + `LocationOutbuildingDescription` 字段 schema。原始数据见 `out/rea_outbuilding_points.json`、`out/rea_outbuilding_summary.csv`。

---

## 1. 数据模型：槽位、交互点、动画点分别在哪

### 1.1 内容描述 `OutbuildingDescription`

`OutbuildingDescription` 是附属建筑的“内容模板”，关键字段：[dump.cs:126227](out/il2cpp/dump.cs#L126227)

| 字段 | 含义 |
|---|---|
| `FurnitureSlotsInteractPosition` | 进入家具/槽位模式的交互点（局部坐标） |
| `FurnitureInteractDescription` | 交互提示 |
| `CollectionTableSlot` | 收集台槽（nullable 单槽） |
| `CarGarage` / `HelicopterGarage` | 车位 / 直升机位 |
| `DefenseBlock` | 防御块 |
| `StorageSlotsCollection` | 储物槽集合 |
| `ShelvingSlotsCollection` | 货架槽集合 |
| `DoorsCollection` | 门槽集合 |
| `KinematicObjectsControllersCollection` | 动画控制器集合（车库门/举升机等） |
| `WaterZonesCollection` | 水域槽（部分附属） |
| `CargoWorkbenchSlotsCollection` | 货物工作台槽（开箱/交易共用） |
| `FirstAidCabinetSlotsCollection` | 急救柜槽 |
| `CryptoWorkbenchSlotsCollection` | 矿机槽列表 |
| `CargoProductionWorkbenchSlotsCollection` | 生产台槽列表 |
| `CargoChargeWorkbenchSlotsCollection` | 充电/催熟台槽列表 |
| `TerrainCarveZones` | 地形开挖区 |

### 1.2 世界化描述 `LocationOutbuildingDescription`

运行时由 `OutbuildingExtensions.BuildLocationDescription(PlotModel, OutbuildingSlotDescription)` 生成，把上面的局部位姿换成世界坐标。[dump.cs:10370](out/il2cpp/dump.cs#L10370)

| 字段 | 世界化后的点 |
|---|---|
| `SlotsInteractPosition` | 家具模式入口 |
| `FurnitureInteractDescription` | 交互提示 |
| `CollectionTablePoint` | 收集台 |
| `CarGarage` / `HelicopterGarage` | 车位 / 直升机位 |
| `StoragePoints` | 储物槽（每槽一个 `OrientedPoint`） |
| `ShelvingPoints` | 货架槽 |
| `Doors` | 门（`LocationBuilderDoorDescription`） |
| `DefenseBlockDescription` | 防御块（`Position` + `InteractDescription`） |
| `WaterZones` | 水域 |
| `CargoWorkbenchPoints` | 货物工作台 |
| `FirstAidCabinetPoints` | 急救柜 |
| `FirstAidCabinetSpawnPoints` | 急救柜相关出生/传送点 |
| `CryptoWorkbenchPoints` | 矿机 |
| `CargoProductionWorkbenchPoints` | 生产台 |
| `CargoChargeWorkbenchPoints` | 充电/催熟台 |

> 每个 `*Points` 字典的 key 是槽位描述（`StorageSlotDescription` 等），value 是 `OrientedPoint`（Position + Orientation）；具体数值由服务端 references 提供 `[UNK]`。

槽位 key 的候选上限：`StorageSlotDescription Slot0–7`（8）、`ShelvingSlotDescription Slot0–6`（7）、`FirstAidCabinetSlotDescription Slot0–2`（3）、`PlotBuildingCargoWorkbenchSlotDescription Slot0–5`（6）、`OutbuildingDoorSlotDescription Slot0–1`（2）、`CollectionTableSlot`（单槽）。**每种附属只使用前 N 个**，N 见 §0.3；不要按候选上限硬塞。

### 1.3 动画数据的两种通道

| 通道 | 数据 | 用途 |
|---|---|---|
| **Kinematic** | `KinematicObjectsControllerDescription`：`KinematicObjectsArray`、`KinematicObjectsMovementArray`、`StateChangeDuration`、`StateChangeCooldown`、`StartState`、`CharacterInteractDescription`、`VehicleInteractDescription` | 车库门、举升机等“两个姿态之间移动”的物体 |
| **Tween / State** | `DoorEntityView.OpenForwardAnimation`、`OpenBackwardAnimation`；`CargoChargeWorkbenchView.DoorAnimation`、`WorkingState`；`StorageBoxView._animation`；`ShelvingEntityView._animation` | 门、柜门、货架门、充电台门/工作状态 |

Kinematic 的两态：

- `KinematicObjectMovementStateDescription` 只有 `Point1`、`Point2`。[dump.cs:90941](out/il2cpp/dump.cs#L90941)
- `KinematicObjectMovementDescription` 存 `Position1/Orientation1`、`Position2/Orientation2`。[dump.cs:90900](out/il2cpp/dump.cs#L90900)
- `KinematicObjectsControllerView` 有 `KinematicObjects`（可动部件）、`InteractPoint`、`Name`、`VehicleTargetObjectView`、`CharacterTargetObjectView`、`PortalClosedState`。[dump.cs:338312](out/il2cpp/dump.cs#L338312)

> 对美工来说：**每个 kinematic 物体都要做成“两个姿态 + 一个交互点 + 可动部件独立”**；时长/冷却/是否可车辆交互是数据，不是美术硬编码。

---

## 2. 每种附属的详细卡

> 坐标均为 prefab 本地坐标；未标注的点表示本地 prefab 没有直接烘焙该组件，运行时由槽位内容物生成。

### 2.1 CarGarage0（Car Garage）

- **车位**：1 个（`Car Garage`）。
- **槽位**：2 储物、1 货架、1 急救、1 门；无生产/充电/收集台。
- **交互点**：
  - 建造面板 `BuilderPanelView`：`(-1.965, -0.007, -4.695)`
  - 防御块 `DefenseBlockView`：`(-0.006, 1.523, -5.024)`
  - 车辆交互 `CarBenchView`：`(-3.831, 1.644, -0.884)`
  - 门 `DoorSingleMetal_02`：marker `(1.6, 2.3, -4.83)`
- **动画点**：
  - `KinematicObject_GarageGateWoodenMedium_01`（`Name = Gate`）：交互点 `(0, 1.665, 4.865)`，可动部件 `DynamicView`；两态开关门。
  - `DoorSingleMetal_02`：`OpenForwardAnimation` / `OpenBackwardAnimation` 都有；门扇独立开合。
- **美工要点**：车库门要按“两态”做（关闭/打开），门洞净空满足 1 辆车；car bench 前留车辆回转/开门空间；门与车库门不要互相挡住。

### 2.2 CarGarage1（Large Car Garage）

- **车位**：2 个（`Large Car Garage`）。
- **槽位**：2 储物、2 货架、1 急救、1 门。
- **交互点**：
  - `BuilderPanelView`：`(-4.129, -0.004, -4.677)`
  - `DefenseBlockView`：`(2.478, 1.52, -5.015)`
  - `CarBenchView`：`(-6.329, 1.662, 1.693)`
  - 门 marker：`(4.1, 2.3, -4.83)`
- **动画点**：
  - `KinematicObject_GarageGateWoodenLarge_01`（Gate）：交互点 `(0, 1.665, 4.89)`，部件 `DynamicView`。
  - `DoorSingleMetal_02`：前后开合动画。
- **美工要点**：双车位，车库门更宽；两个车位都要有独立开门/倒车净空；货架比 0 型多 1 个。

### 2.3 CarLift（Car Lift / 外部举升机）

- **车位**：0（不是停车位，是维修位）。
- **槽位**：全 0；无门、无建造面板、无防御块。
- **交互点 / 动画点**：
  - `KinematicObjectsControllerView` 名称 `Elevator`：交互点 `(-0.894, 1.535, -2.339)`。
  - 可动部件 `Kinematic_CarLift_01`；两态上升/下降。
- **美工要点**：平台、导轨、液压/剪叉、警示灯；平台上升/下降两态都要留车辆净空；交互点靠近举升机侧面；不要做门/槽位/防御块。

### 2.4 CryptoFarm1（Crypto Farm）

- **车位**：0。
- **槽位**：无储物/货架/急救；矿机槽由 `CryptoWorkbenchSlotsCollection` 定义；1 门。
- **交互点**：
  - `BuilderPanelView`：`(-1.248, 0.452, -2.263)`
  - `DefenseBlockView`：`(3.693, 1.396, 3.874)`
  - 门 `draft_door_double_container`：marker `(0.175, 2.095, 4.02)`
- **动画点**：
  - 本地 shell 没有 `KinematicObjectsController`；矿机/风扇/灯的动画需在具体 CryptoWorkbench prefab 确认 `[UNK]`。
  - 门有前后开合 TweenGroup。
- **美工要点**：矿机区要留散热/线缆/风扇位置；门洞要能进设备；防御块在侧墙；不要硬加储物/货架槽。

### 2.5 HelicopterGarage0（Helipad）

- **车位**：1 个直升机位。
- **槽位**：全 0；无门、无建造面板、无防御块。
- **交互点**：
  - `HelicopterBenchView`：`(5.779, -0.089, 3.002)`。
- **动画点**：本地 shell 没有 kinematic/TweenGroup；直升机起降/停靠动画属于载具，不是附属建筑。
- **美工要点**：停机坪尺寸/净空、边界灯、风向袋、地面标识；不要加室内家具槽或门。

### 2.6 MethLab1（Chemical Laboratory）

- **车位**：0。
- **槽位**：1 货架、1 急救、1 货物工作台、1 生产台、1 充电台、1 门。
- **交互点**：
  - `BuilderPanelView`：`(-1.242, -0.007, -4.695)`
  - `DefenseBlockView`：`(-0.006, 1.523, -5.024)`
  - 门 marker：`(1.6, 2.3, -4.83)`
- **动画点**：
  - `KinematicObject_GarageGateWoodenMedium_01`（Gate）：交互点 `(0, 1.665, 4.865)`，部件 `DynamicView`。
  - `DoorSingleMetal_02`：前后开合。
  - `MethLaboratoryView.LabSmokeParent`：`(4.728, 5.51, -2.713)`，烟雾/VFX 挂点。
- **美工要点**：实验室要有排烟口/通风管/化学设备；烟雾挂点必须在屋顶或排风口；生产台/充电台/货物台各有独立交互面；门与车库门不要互相挡。

### 2.7 NarcoFarm1（Grow Room）

- **车位**：0。
- **槽位**：1 储物、2 货架、1 急救、**6 充电/催熟台**、1 门。
- **交互点**：
  - `BuilderPanelView`：`(12.966, -3.814, -8.021)`
  - `DefenseBlockView`：`(0.995, 1.418, 5.002)`
  - 门 marker：`(-0.466, 1.792, 5.767)`
- **动画点**：
  - 本地 shell 没有 kinematic；门有前后开合。
  - 6 个充电/催熟台在放置后对应 `CargoChargeWorkbenchView`：`DoorAnimation`（柜门/生长箱门）+ `WorkingState`（工作状态）。
- **美工要点**：6 个种植床/生长箱要按 6 个独立槽位排布；每个都有门/灯/水/风扇的视觉空间；不要只做一个大花坛。

### 2.8 Storage1（Warehouse）

- **车位**：0。
- **槽位**：**6 储物 + 7 货架** + 1 急救 + 1 门。
- **交互点**：
  - `BuilderPanelView`：`(-1.498, 0.004, -4.654)`
  - `DefenseBlockView`：`(0.001, 1.52, -5.008)`
  - 门 marker：`(1.6, 2.305, -4.831)`
- **动画点**：
  - `KinematicObject_GarageGateWoodenSmall_01`（Gate）：交互点 `(0, 1.665, 4.865)`，部件 `DynamicView`。
  - `DoorSingleMetal_02`：前后开合。
  - 放置后的储物箱（`StorageBoxView`）有 `_animation` TweenGroup + `SetAnimationProgress`/`SetOpened`；货架（`ShelvingEntityView`）有 `_animation` + 开合。
- **美工要点**：仓库是“柜子墙”，6 个储物 + 7 个货架要沿墙排布；每个柜门/货架门独立动画；留叉车/搬运净空；防御块在侧墙。

### 2.9 Workshop1（Workshop）

- **车位**：0。
- **槽位**：2 储物、5 货架、1 急救、**4 货物工作台**、1 门。
- **交互点**：
  - `BuilderPanelView`：`(-1.498, 0.004, -4.654)`
  - `DefenseBlockView`：`(0.001, 1.52, -5.008)`
  - 门 marker：`(1.6, 2.305, -4.831)`
- **动画点**：
  - `KinematicObject_Plot_GarageGateWoodenSmall_01`（Gate）：交互点 `(0, 1.665, 4.865)`，部件 `DynamicView`。
  - `DoorSingleMetal_02`：前后开合。
  - 4 个货物工作台槽：放置后是 `CargoOpenWorkbenchView` / `CargoExchangeWorkbenchView`，有 `MarkerRoot`、`Slots`、升级槽内容。
- **美工要点**：4 个工作台要按操作面排布，台前留 1m 净空；工具墙/货架/储物柜沿墙；车库门 + 金属门不要互相挡。

---

## 3. 动画点位总表

| 附属 | 动画对象 | 系统 | 本地坐标 / 说明 |
|---|---|---|---|
| CarGarage0 | `KinematicObject_GarageGateWoodenMedium_01` | Kinematic `Point1 ↔ Point2` | 交互点 `(0, 1.665, 4.865)`；部件 `DynamicView` |
| CarGarage0 | `DoorSingleMetal_02` | `DoorEntityView` TweenGroup | marker `(1.6, 2.3, -4.83)` |
| CarGarage1 | `KinematicObject_GarageGateWoodenLarge_01` | Kinematic | 交互点 `(0, 1.665, 4.89)` |
| CarGarage1 | `DoorSingleMetal_02` | TweenGroup | marker `(4.1, 2.3, -4.83)` |
| CarLift | `Kinematic_CarLift_01` | Kinematic Elevator | 交互点 `(-0.894, 1.535, -2.339)` |
| CryptoFarm1 | `draft_door_double_container` | `DoorEntityView` TweenGroup | marker `(0.175, 2.095, 4.02)` |
| HelicopterGarage0 | 无 shell 动画 | — | 直升机动画属于载具 |
| MethLab1 | `KinematicObject_GarageGateWoodenMedium_01` | Kinematic Gate | 交互点 `(0, 1.665, 4.865)` |
| MethLab1 | `DoorSingleMetal_02` | TweenGroup | marker `(1.6, 2.3, -4.83)` |
| MethLab1 | `LabSmokeParent` | ParticleSystem / VFX | `(4.728, 5.51, -2.713)` |
| NarcoFarm1 | `draft_door_double_container` | TweenGroup | marker `(-0.466, 1.792, 5.767)` |
| NarcoFarm1 | 6× `CargoChargeWorkbenchView` | `DoorAnimation` + `WorkingState` | 放置后每台独立 |
| Storage1 | `KinematicObject_GarageGateWoodenSmall_01` | Kinematic Gate | 交互点 `(0, 1.665, 4.865)` |
| Storage1 | `DoorSingleMetal_02` | TweenGroup | marker `(1.6, 2.305, -4.831)` |
| Storage1 | 6× `StorageBoxView` + 7× `ShelvingEntityView` | `_animation` TweenGroup | 放置后每件独立 |
| Workshop1 | `KinematicObject_Plot_GarageGateWoodenSmall_01` | Kinematic Gate | 交互点 `(0, 1.665, 4.865)` |
| Workshop1 | `DoorSingleMetal_02` | TweenGroup | marker `(1.6, 2.305, -4.831)` |
| Workshop1 | 4× 货物工作台 | `MarkerRoot` + `Slots` + 升级槽 | 放置后每台独立 |

### 3.1 槽位内容物的动画点

| 内容物 | 视图类 | 动画/交互点 |
|---|---|---|
| 储物箱/保险柜 | `StorageBoxView` | `_animation` TweenGroup；`SetAnimationProgress(bool,int)`、`SetOpened(bool)`；`MarkerParent` 交互点 |
| 货架 | `ShelvingEntityView` | `_animation` TweenGroup；`SetOpened(bool)`；`MarkerRoot` 交互点 |
| 充电/催熟台 | `CargoChargeWorkbenchView` | `DoorAnimation` TweenGroup + `WorkingState` StateGroup；`Slots[]` 是槽位 |
| 生产台 | `CargoProductionWorkbenchView` | `TimerParent`、`SoundEmitter`、`CargoSlotViews[]`；工作计时/音效/货物槽 |
| 开箱/交易台 | `CargoOpenWorkbenchView` / `CargoExchangeWorkbenchView` | `MarkerRoot`、`Slots[]`、`AdditionalSlotsUpgradeContents`/`SpeedupUpgradeContents` |
| 收集台 | `CollectionTableView` | `MarkerRoot`、`SlotsUpgradeContents`（3 档升级槽） |
| 急救柜 | `FirstAidCabinetView` | `MarkerRoot`、`TargetObjectView`；无 TweenGroup |
| 防御块 | `PlotDefenseBlockView` | `Status`（EnumStateElement，状态灯/防御状态）、`MarkerPosition` |
| 车辆台 | `CarBenchView` / `HelicopterBenchView` | `MarkerRoot`、`Collider`、`TargetObjectView` |
| 门 | `DoorEntityView` | `DoorPartViews[]`、`OpenForwardAnimation`、`OpenBackwardAnimation`、`MarkerParent`、`TargetObjectView` |

> 说明：上表是“槽位内容物”的通用结构；具体某个附属的某个槽位，放置后的 prefab 仍可能覆盖/扩展这些字段。美术开工时按“每个槽位内容物都是独立 prefab”处理，不要把这些动画烘进附属外壳。

---

## 4. 给美工 AI 的开工规则（直接可执行）

### 4.1 每个附属的交付结构

```
Outbuilding_<Type>_Empty
  ├─ Shell（外壳/门洞/窗洞）
  ├─ PlotOutbuildingView
  │    ├─ BuilderPanelView          → Structure Plan 交互面板
  │    ├─ DefenseBlockView          → 防御块/状态灯
  │    ├─ CarBenchView / HelicopterBenchView
  │    ├─ Doors[]                    → DoorEntityView
  │    └─ KinematicObjectsControllers[] → 车库门/举升机
  ├─ SlotAnchors
  │    ├─ Storage_00..N
  │    ├─ Shelving_00..N
  │    ├─ FirstAid_00..N
  │    ├─ CargoWorkbench_00..N
  │    ├─ Production_00..N
  │    ├─ Charge_00..N
  │    └─ CollectionTable_00
  └─ Clearance / Bounds
```

### 4.2 动画物体必须“可动部件独立”

- 车库门/举升机：**可动部件单独 mesh**，命名 `MOV_<Object>`；提供 **Point1（关/下）** 与 **Point2（开/上）** 两个姿态；pivot 放在铰链/导轨/举升点。
- 门：门框、门扇、把手、锁具分开；门扇 pivot 在合页边；提供关/开两个姿态；`OpenForwardAnimation` / `OpenBackwardAnimation` 对应两个方向。
- 柜门/货架门/充电台门：门扇独立，pivot 在铰链；配电/锁/把手分开。
- 烟雾：`LabSmokeParent` 放排烟口/屋顶，VFX 不要穿墙。
- 状态灯/防御块：`PlotDefenseBlockView.Status` 是状态元素，做可切换材质/灯。

### 4.3 交互点规范

- 每个交互点用空 GameObject `INTERACT_<Name>`，位置在**玩家可站立/可操作的一侧**，不要放在碰撞体里。
- `BuilderPanelView`：面向玩家、高度约 1.2–1.5m；面板前留 0.8m 净空。
- `DefenseBlockView`：安装在外墙可见面，状态灯/保险丝面板朝向玩家。
- `CarBenchView` / `HelicopterBenchView`：车辆/直升机可停入，前方留回转/滑行空间。
- 门：`MarkerParent` 在门洞中心/门槛附近；门扇开启后不能挡住交互点。
- 车库门：`InteractPoint` 在门外侧/控制箱附近；车辆可交互时不要被门扇夹住。

### 4.4 槽位规范

- 每个槽位一个 `SLOT_<Category>_<Index>`，pivot 在底面中心，+Z 指向交互面。
- 储物/货架靠墙；工作台靠墙但前方留 1m；充电台/生产台留操作面；收集台四面留 1.2m。
- 槽位数量按 §0.3 总表；不能少做，也不能私自加。
- 没有槽位的附属（CarLift、Helipad）不要硬加家具槽；它们只有载具/升降交互。

### 4.5 坐标使用

- 文中的 prefab 本地坐标可用于美术对齐；**不要把它当作服务端槽位锚点**。服务端最终锚点在 `LocationOutbuildingDescription` 的 `OrientedPoint`，由 references 下发。
- 如果游戏内截图/策划图与本地坐标冲突，以策划图/服务端为准，并在 manifest 标注差异。

---

## 5. 数据文件

| 文件 | 内容 |
|---|---|
| `out/rea_outbuilding_points.json` | 从 9 个 prefab 解析出的组件、点位、动画控制器、门、防御块、载具台等原始数据 |
| `out/rea_outbuilding_summary.csv` | 9 种附属的槽位/交互点/动画点汇总，可直接给美术 AI |
| `out/rea_view_slots.json` | 早前的每栋建筑槽位数组长度（主屋+附属） |
| `REA-地皮与建造锚点-ROBRUN.md` | 地块/主屋/建造系统的完整 REA 基线 |

### 5.1 prefab 路径

- `Assets/Content/Generated/Plots/outbuilding_car_garage_0/outbuilding_car_garage_0_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_car_garage_1/outbuilding_car_garage_1_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_car_lift/outbuilding_car_lift_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_crypto/outbuilding_crypto_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_helicopter_garage/outbuilding_helicopter_garage_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_meth/outbuilding_meth_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_plantation/outbuilding_plantation_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_storage_1/outbuilding_storage_1_Runtime.prefab`
- `Assets/Content/Generated/Plots/outbuilding_workshop_1/outbuilding_workshop_1_Runtime.prefab`

### 5.2 代码证据

| 行号 | 内容 |
|---|---|
| 10370 | `OutbuildingExtensions.BuildLocationDescription` |
| 125267 | `LocationOutbuildingDescription`：世界化槽位/交互点 |
| 126227 | `OutbuildingDescription`：模板槽位/交互/动画字段 |
| 329030 | `PlotOutbuildingView`：BuilderPanel/DefenseBlock/MethLab/Doors/KinematicControllers |
| 338312 | `KinematicObjectsControllerView`：InteractPoint/Name/KinematicObjects |
| 369669 | `DoorEntityView`：DoorPartViews/OpenForward/OpenBackward/MarkerParent |
| 355538 | `StorageBoxView`：`_animation` + 开合 |
| 324470 | `ShelvingEntityView`：`_animation` + 开合 |
| 267615 | `CargoChargeWorkbenchView`：DoorAnimation/WorkingState/Slots |
| 269927 | `CargoProductionWorkbenchView`：TimerParent/SoundEmitter/CargoSlotViews |
| 268937 | `CargoOpenWorkbenchView`：MarkerRoot/Slots/升级槽 |
| 371019 | `CollectionTableView`：MarkerRoot/升级槽 |
| 369127 | `FirstAidCabinetView`：MarkerRoot |
| 362618 | `MethLaboratoryView`：LabSmokeParent |
| 329382 | `PlotDefenseBlockView`：Status/MarkerPosition |
| 359465 | `CarBenchView`：MarkerRoot/Collider/TargetObjectView |
| 359787 | `HelicopterBenchView`：MarkerRoot/Collider/TargetObjectView |
| 361853 | `LocationPlotBuilderPanelView`：MarkerRoot/TargetObjectView |
| 90996 | `KinematicObjectsControllerDescription`：两态/时长/冷却/交互描述 |
| 90941 | `KinematicObjectMovementStateDescription`：Point1/Point2 |

---

## 6. Unknown / 需要补图或抓包的点

| # | 未知项 | 影响 |
|---|---|---|
| 1 | `LocationOutbuildingDescription` 各 `*Points` 的**最终世界坐标** | 文中只有 prefab 本地坐标；最终槽位坐标在 references |
| 2 | Kinematic 的 `StateChangeDuration` / `StateChangeCooldown` 具体数值 | 动画节奏需服务端数据 |
| 3 | CryptoFarm1 的矿机槽数量与矿机动画 | 本地 shell 没有 kinematic，需具体 CryptoWorkbench prefab |
| 4 | NarcoFarm1 6 个充电台的最终布点 | `CargoChargeWorkbenchPoints` 字典数值在 references |
| 5 | 各附属门/车库门的实际开门方向 | 本地 prefab 有 TweenGroup/两态，但方向由数据/动画配置决定 |
| 6 | 不同 RealmVersion 是否改这些点位 | 当前客户端 schema 固定；数值可能随版本 |

---

## 7. 一句话给美工 AI

> **附属建筑不是“一个外壳”，而是“外壳 + BuilderPanel + DefenseBlock + 门 + 载具台 + 若干槽位锚点 + 可动部件”的组合。**  
> 九种附属的槽位数量按 §0.3；每个门/车库门/举升机/柜门都要做成独立可动件，并提供“关/开”两态；每个交互点放空 GameObject；槽位内容物全部独立 prefab；不要把动画和家具烘进外壳。
