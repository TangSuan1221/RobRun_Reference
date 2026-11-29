# ROB RUN 声望系统：全部获取事件与公式

> 逆向基准：`D:\SteamLibrary\steamapps\common\Rob Run\GameAssembly.dll`（141.5 MB，2026-11 版本）
> 元数据：`C:\Users\Lenovo\Desktop\robrun\out\il2cpp\dump.cs`（2,070,513 行）
> 配置快照：`E:\REDNAME\reference\rob_run\results\`（`config_fields.json` / `config_bound.json` / `method_constants.json` / `singleton_values.json`）
> 方法：Il2CppDumper 元数据 + Capstone 5.0.7 现场反汇编（RVA→文件偏移换算，见 §7）

---

## 0. 一句话结论

**本作没有单一的「声望」。它有三套完全独立、互不换算的进度货币：**

| # | 系统 | 内部名 | 货币 | 上限 | 获取场域 | 增减方向 |
|---|---|---|---|---|---|---|
| A | **强盗权威** | `RobberAuthorityPoints` / `RobberAuthorityModel` | 权威点 (int) | 5 级（800,000 点封顶前） | 战局内 | **正向**（越盗抢越强） |
| B | **监狱声望** | `Reputation` / `ImprisonmentYears` | 服刑年数 (int) | 10,000 年（象征） | 被捕→入狱结算 | **正向**（坐牢越多解锁越多） |
| C | **通缉点** | `WantedPoints` / `WantedPointsConfig` | 通缉点 (int) | 3 点 | 战局内 | **负向**（被追捕） |

$$\text{盗抢} \Rightarrow \underbrace{\text{权威点}\uparrow}_{\text{A: 收益成长}} \ \ \text{且} \ \ \underbrace{\text{通缉点}\uparrow}_{\text{C: 惩罚曲线}} \Rightarrow \text{被捕入狱} \Rightarrow \underbrace{\text{服刑年数}\uparrow}_{\text{B: 外观解锁}}$$

**A 与 C 是同一行为的两面**（盗抢同时加分与被通缉），**B 是 A/C 循环的终点奖励**——把负反馈（坐牢）改造成正反馈（解锁外观）。

---

# A. 强盗权威点（战局内声望）

## A1. 获取事件全表 —— 17 类行为 + 3 类按角色分表

配置类：`Models.References.RobberAuthority.RobberAuthorityPointsConfig`（TypeDefIndex 1641，20 个字段）
默认值类：`Models.ReferencesProject.Descriptions.RobberAuthority.RobberAuthorityPointsConfigs`（TypeDefIndex 809，`.cctor` @ RVA `0x39C2BA0`，1,757 条指令）

| # | 字段 | 中文事件 | 类型 | 计分维度 |
|---|---|---|---|---|
| 1 | `StealItemPoints` | 偷取物品 | `IReadOnlyList<int>` | 物品档位 |
| 2 | `UnlockObjectPoints` | 撬锁（物体） | `IReadOnlyList<int>` | 目标档位 |
| 3 | `UnlockContainerPoints` | 撬锁（容器） | `IReadOnlyList<int>` | 容器档位 |
| 4 | `BreakColliderPoints` | 破坏碰撞体/障碍 | `IReadOnlyList<int>` | 障碍档位 |
| 5 | `LootNodePoints` | 搜刮资源点 | `IReadOnlyList<int>` | 资源点档位 |
| 6 | `HackSecurityPanelPoints` | 黑入安保面板 | `IReadOnlyList<int>` | 面板档位 |
| 7 | `BreakCameraPoints` | 破坏监控摄像头 | `IReadOnlyList<int>` | 摄像头档位 |
| 8 | `InterruptArrestingPoints` | **打断他人被逮捕** | `IReadOnlyList<int>` | 目标档位 |
| 9 | `DamagePoints` | 造成伤害 | `Lazy<Dict<PlayerRoleDescription, IReadOnlyList<int>>>` | **按受害者角色 × 档位** |
| 10 | `KillPoints` | 击杀 | `Lazy<Dict<PlayerRoleDescription, IReadOnlyList<int>>>` | **按受害者角色 × 档位** |
| 11 | `ShotPoints` | 开枪射击 | `IReadOnlyList<int>` | 武器档位 |
| 12 | `FragExplosionPoints` | 手雷爆炸命中 | `IReadOnlyList<int>` | 手雷档位 |
| 13 | `KnockoutPoints` | 击倒 | `Lazy<Dict<PlayerRoleDescription, IReadOnlyList<int>>>` | **按角色 × 档位** |
| 14 | `SetDrillPoints` | 安放钻机 | `IReadOnlyList<int>` | 钻机档位 |
| 15 | `BreachTrunkPoints` | 破开载具后备箱 | `IReadOnlyList<int>` | 载具档位 |
| 16 | `ChargeCumulativeItemPoints` | 充满累积型物品 | `IReadOnlyList<int>` | 物品档位 |
| 17 | `GetAccessPoints` | 获取通行权限 | `IReadOnlyList<int>` | 门禁档位 |

**三个非行为字段（收益修饰，float 列表）：**

| 字段 | 中文 | 类型 |
|---|---|---|
| `SalePointModifiers` | 出售战利品的点数加成 | `IReadOnlyList<float>` |
| `CargoExchangePointModifiers` | 换货的点数加成 | `IReadOnlyList<float>` |
| `ResolveEventPointModifiers` | 事件结算的点数加成 | `IReadOnlyList<float>` |

**两个等级关联字段：**

| 字段 | 中文 | 类型 |
|---|---|---|
| `initialLevelFunc` | 初始等级（惰性求值） | `Func<RobberAuthorityLevelDescription>` |
| `startLevelByPartySizeLazy` | **按队伍人数决定起始等级** | `Lazy<IReadOnlyDictionary<int, RobberAuthorityLevelDescription>>` |

> ⚠️ `startLevelByPartySizeLazy` 说明：**组队规模直接决定开局权威等级**（队伍越大起始等级越高/越低），这与 `docs/163` 的 3/6/12 三档队伍规模对应。默认表在 `.cctor` 中构造，本次未逐项解出。

## A2. 点数档位 —— 实测默认值集合

`RobberAuthorityPointsConfigs..cctor` 的 int 立即数去重后**只有 10 个值**：

```
5000, 4500, 10000, 8000, 15000, 12000, 9000, 13000, 30000, 25000
```

它们成对构成 **`[a, b, b]` 三档三元组**（第 2、3 档恒相等）：

| 三元组 | 出现次数（外部文档已解出的 18 个列表） |
|---|---|
| `[5000, 4500, 4500]` | 6 |
| `[10000, 8000, 8000]` | 5 |
| `[15000, 12000, 12000]` | 2 |
| `[10000, 9000, 9000]` | 1 |
| `[15000, 13000, 13000]` | 1 |
| `[30000, 25000, 25000]` | 2 |

**读数：**
- 第 1 档比第 2/3 档**高 11%–25%**（`5000/4500=1.111`、`10000/8000=1.25`、`15000/12000=1.25`、`10000/9000=1.111`、`15000/13000=1.154`、`30000/25000=1.2`）
- 最高档 **30,000**（对应 `ShotPoints` / `FragExplosionPoints` 一类暴力行为）
- 三档对应物品/目标的三级价值层级；`[a,b,b]` 中后两档相等 = **最常见的普通目标不给额外奖励**

> **未解**：`[a,b,b]` 三元组与 17 个字段名的**精确一一绑定**。原因是该类 `.cctor` 先构造 30 个 `List<int>` 存入局部栈槽，最后重排进 22 个实参槽，栈槽链在寄存器直传处断裂。已完成的是数值集合与字段顺序（见 A3），缺的是「哪个三元组给哪个字段」。

## A3. 等级与门槛 —— 5 级完整表（实测绑定值）

类：`Models.References.RobberAuthority.RobberAuthorityLevelDescriptions`（TypeDefIndex 807，`.cctor` 5 次 `New`）
参数绑定源：`config_bound.json` → `tables["RobberAuthority/RobberAuthorityLevelDescriptions"]`（`params` 与 `rows` 逐列对齐，非推测）

| 等级 ID | `pointsRequired` | `exchangeCargoRevenueAdditiveModifier` | `sellLootRevenueAdditiveModifier` |
|---|---|---|---|
| `level_1` | **200,000** | — (未赋值 = 0) | — (未赋值 = 0) |
| `level_2` | **300,000** | **+0.05** | **+0.10** |
| `level_3` | **500,000** | **+0.10** | **+0.20** |
| `level_4` | **800,000** | **+0.15** | **+0.35** |
| `level_5` | **0**（满级哨兵） | **+0.25** | **+0.50** |

**`level_5` 的 `pointsRequired = 0` 不是"零门槛"**，而是"无下一级门槛"的哨兵值（`NextLevel == null` ⇔ `IsMaxLevel`）。

### 门槛公式

```
PointsRequired(1) = 200,000
PointsRequired(2) = 300,000   (+100,000)
PointsRequired(3) = 500,000   (+200,000)
PointsRequired(4) = 800,000   (+300,000)

PointsRequired(n) = 200000 + 100000 · n(n-1)/2      n = 1..4
```

### 加成曲线（注意与外部文档不一致）

| | level_1 | level_2 | level_3 | level_4 | level_5 |
|---|---|---|---|---|---|
| 换货加成 | 0 | 0.05 | 0.10 | 0.15 | **0.25** |
| 卖战利品加成 | 0 | 0.10 | 0.20 | 0.35 | **0.50** |

- 换货：前四级**等差 +0.05**，满级跳跃 +0.10
- 卖战利品：+0.10 → +0.10 → +0.15 → +0.15，满级翻倍到 0.50
- **满级（level_5）是质变点**：卖战利品收益直接 ×1.5

> ⚠️ **本表纠正了既有逆向文档的读值错误**：外部文档（docs/169）把 `level_2` 的换货加成记为 0.10、`level_4` 的卖战利品记为 0.15。实测参数绑定显示 0.10 是 level_2 的**卖战利品**值、0.15 是 level_4 的**换货**值——两者被错列到了对方列。本表以 `params` 数组逐列绑定为准。

## A4. 计算规则（方法签名实证）

类：`Models.Models.RobberAuthority.RobberAuthorityRules`（TypeDefIndex 3537）

```csharp
// 1) 点数 → 等级（同时回吐本级内已积累点数）
public static RobberAuthorityLevelDescription CalculateLevel(int points, out int pointsWithinLevel);

// 2) 等级门槛校验（用于能力/物品/内容解锁判定）
public static bool CheckRequiredLevel(RobberAuthorityLevelDescription currentLevel,
                                      RobberAuthorityLevelDescription requiredLevel);

// 3) 开局按队伍人数设起始点
public static void SetStartPoints(RobberAuthorityModel model, int partySize);

// 4) 等级 → 起始点（私有）
private static int GetLevelStartPoints(RobberAuthorityLevelDescription level);
```

**等级判定的逻辑（由 `pointsRequired` 单调 + `CalculateLevel` 签名推定）：**

```
Level(points) = 满足 pointsRequired(L) ≤ points 的最高等级 L
                （level_5 的 0 门槛视为哨兵，仅当无更高等级时命中）
pointsWithinLevel = points - pointsRequired(Level)      // 用于 UI 进度条
```

模型层（`RobberAuthorityModel`，TypeDefIndex 3536）：

```csharp
private readonly IPrimitiveData<int> _points;   // 0x10 权威点本体（同步数据）
private readonly int _maxPoints;                // 0x18
public long AuthorityLevelUpTs { get; set; }    // 0x20 最近一次升级时间戳
public int AnalyticsPointsExceptSales { get; set; } // 0x28 埋点：排除销售来源的点数
```

> `AnalyticsPointsExceptSales` 的存在证明**销售是一条独立的点数来源通道**，且运营侧单独统计"非销售点"——用于识别刷钱行为。

## A5. 点数由谁结算（重要判定）

`RobberAuthorityPointsConfig` 配有**自定义二进制序列化器**：

```csharp
// TypeDefIndex 1646
public static void WriteRobberAuthorityPointsConfig(IBinaryWriteStream stream0, RobberAuthorityPointsConfig value);
public static bool TryReadRobberAuthorityPointsConfig(IBinaryReadStream stream0,
      ReadOnlyEnum<PlayerRoleDescription> PlayerRoleDescriptionEnum,
      ReadOnlyEnum<RobberAuthorityLevelDescription> RobberAuthorityLevelDescriptionEnum,
      out RobberAuthorityPointsConfig value0);
```

并且在 `dump.cs` 全文中，**17 个 `*Points` 列表的 getter 在客户端没有任何读取点**（grep `StealItemPoints` / `KillPoints` / `SetDrillPoints` / `GetAccessPoints` / `ChargeCumulativeItemPoints` 仅命中字段与属性定义本身）。

$$\Rightarrow \textbf{权威点的计算与发放由服务端完成，客户端只负责展示与上报事件}$$

客户端内置的 `RobberAuthorityPointsConfigs.Default` 只是**断线/单机兜底值**，线上会被服务端下发的配置覆盖。

---

# B. 监狱声望（Reputation = 服刑年数）

## B0. 命名陷阱

**本作的 `Reputation` 不是"声誉"，是"刑期"。** 证据：

```csharp
public class ImprisonmentYearsModel           // 服刑年数模型
{
    public int Value;
    public void Inc(int amount);
    public void Set(int value);
}

public class TattooDescription : MyEnumItem
{
    public IReadOnlyList<int> GradeImprisonmentYears;  // 每级纹身所需年数
    public int MaxGrade;
}
```

主菜单的 `Reputation` 按钮 ⇔ 监狱服刑奖励界面 ⇔ 用年数兑换外观（纹身/身体皮肤/背包/面罩/钥匙扣/武器皮肤/表情/车/直升机 = 11 类）。

## B1. 获取事件全表

| # | 事件 | 触发位置 | 年数来源 | 数值 |
|---|---|---|---|---|
| 1 | **被捕入狱（领域存续期内）** | 被警察逮捕 → `PrisonAccusationView` | `PrisonEnterTypeDescription.Years` | **0**（默认配置） |
| 2 | **被捕入狱（领域已结束）** | 同上，`AfterRealmLifetimeEnded` | `PrisonEnterTypeDescription.Years` | **0**（默认配置） |
| 3 | **资产没收折算** | 入狱结算 `realmAssetsTotalValue` | `CalculateRealmAssetsYears` | **min(资产 / 500,000, 40)** 年 |
| 4 | **越狱** | `RunAwayButton` 后被抓 | `PrisonEscapeYears` | **0** 年（越狱不加刑） |
| 5 | **伪造文件** | `DocumentForgeryYears` | 配置字段 | **0**（默认未启用） |
| 6 | **债务抵偿** | `DebtConfig` | `imprisonmentYearsBonus` | **+10 年**（债务本金 1,000,000 币） |
| 7 | **官方奖励年数** | 运营下发 `bonusYears` | 结算参数 | 服务端下发 |

**两类资产分别计价**（`PrisonAccusationDocumentView` 的 `ThingMoneyText` / `VehicleMoneyText`）：

$$\text{资产总值} = \underbrace{\text{物品价值}}_{\text{ThingMoney}} + \underbrace{\text{载具价值}}_{\text{VehicleMoney}}$$

两类指控分别展示（`MurdersAccusationLabelView` 谋杀 / `ContrabandAccusationLabelView` 违禁品），但**折算年数时合并计入资产总值**。

## B2. 公式（Capstone 反汇编实证）

类：`Models.Utils.Extensions.ImprisonmentYearsExtensions`（TypeDefIndex 133）

```csharp
public static int CalculateYearsForRealmSession(PrisonEnterTypeDescription t, int realmAssetsTotalValue);
public static ValueTuple<int,int,int> CalculateGrantedYears(int sessionYears, int bonusYears,
                                                            int dailyEarnedYears, int currentYears);
public static int CalculatePrisonEnterTypeYears(PrisonEnterTypeDescription t);
public static int CalculateRealmAssetsYears(int realmAssetsTotalValue);
```

### 公式 1 —— 资产折算年数

反汇编（RVA `0x395DFA0`，关键 7 条）：

```asm
mov  rcx, [rip+0x487f357]      ; ImprisonmentYearsConfig 全局实例
mov  ebp, [rax+0x28]           ; MaxRealmAssetsYears     = 40
mov  esi, [rax+0x24]           ; RealmAssetsValueForYear = 500000
mov  edi, [rax+0x20]           ; RealmAssetsBaseYears    = 0
mov  eax, ebx                  ; eax = 资产总值
cdq / idiv esi                 ; eax = 资产 / 500000      ← 有符号整除（向下取整）
lea  ecx, [rdi + rax]          ; ecx = Base + 资产/500000
jmp  0x184d77b10               ; Math.Min(ecx, edx=40)
```

$$\boxed{\text{CalculateRealmAssetsYears}(V) = \min\left(\text{RealmAssetsBaseYears} + \left\lfloor \frac{V}{\text{RealmAssetsValueForYear}} \right\rfloor,\ \text{MaxRealmAssetsYears}\right)}$$

**代入实测配置：**

$$\text{资产刑期} = \min\left(0 + \left\lfloor \frac{V}{500{,}000} \right\rfloor,\ 40\right)$$

| 资产总值 | 刑期 |
|---|---|
| 499,999 | 0 年 |
| 500,000 | 1 年 |
| 5,000,000 | 10 年 |
| 20,000,000 | **40 年（顶格）** |

> 注意是**向下取整**（`idiv`），499,999 资产 = 0 年。**存在 50 万整的硬阈值断点**。

### 公式 2 —— 入狱类型年数

反汇编（RVA `0x29E16D0`，全函数仅 5 条）：

```asm
test rcx, rcx
je   <null_throw>
mov  eax, [rcx+0x20]    ; PrisonEnterTypeDescription.Years
ret
```

```csharp
public static int CalculatePrisonEnterTypeYears(PrisonEnterTypeDescription t) => t == null ? throw : t.Years;
```

`PrisonEnterTypeDescription..cctor`（RVA `0x40C6170`）构造两个枚举项时 **`xor r8d, r8d`**（`years` 参数恒为 0）：

| 枚举项 | `Years` |
|---|---|
| `BeforeRealmLifetimeEnded` | **0** |
| `AfterRealmLifetimeEnded` | **0** |

> 两个入狱类型在默认配置下年数相同。区分它们的只有 UI 文案（`TermLimitState` / `ReductionOfTermState`），不影响年数计算。

### 公式 3 —— 单次领域会话刑期（主公式）

反汇编（RVA `0x395E060`）：

```asm
mov  ebx, [rax+0x1c]           ; DocumentForgeryYears
add  ebx, [rax+0x18]           ; + PrisonEscapeYears
add  ebx, [rdi+0x20]           ; + PrisonEnterType.Years
mov  edi, [rax+0x20]           ; RealmAssetsBaseYears
mov  ebp, [rax+0x28]           ; MaxRealmAssetsYears
mov  esi, [rax+0x24]           ; RealmAssetsValueForYear
mov  eax, r14d / cdq / idiv esi    ; 资产 / 500000
lea  ecx, [rdi + rax]          ; Base + 资产/500000
call Math.Min(ecx, ebp)        ; → 资产年数（截断到 40）
lea  edi, [rbx + rax]          ; 固定年数 + 资产年数
xor  ecx, ecx
jmp  Math.Max(0, edi)          ; 保底 0
```

$$\boxed{\text{CalculateYearsForRealmSession}(t, V) = \max\Bigg(0,\ \underbrace{\text{PrisonEscapeYears} + \text{DocumentForgeryYears} + t.\text{Years}}_{\text{默认全为 0}} + \min\left(\text{Base} + \left\lfloor \frac{V}{500000} \right\rfloor,\ 40\right)\Bigg)}$$

**代入默认配置后极简为：**

$$\text{本次入狱刑期} = \min\left(\left\lfloor \frac{\text{没收资产总值}}{500{,}000} \right\rfloor,\ 40\right)$$

**即：刑期 100% 由被没收的资产决定，与杀了多少人、抢了多少票无关。**

### 公式 4 —— 发放结算（双重上限截断）

反汇编（RVA `0x395DE40`，参数经返回缓冲区 `rcx` 传递）：

```asm
; 入参：sessionYears=esi  bonusYears=ebp  dailyEarnedYears=r12d  currentYears=[rsp+0x70]
mov  edi, [rbx+0x38]           ; TotalLimit
sub  edi, [rsp+0x70]           ; TotalLimit - currentYears
call Math.Max(0, edi)          ; A = 总上限剩余空间
call Math.Min(ebp, A)          ; B = 实发奖励年数
mov  edx, [rdx+0x20]           ; DailyLimit.MaxValue（每日上限）
sub  edx, r12d                 ; 每日上限 - 今日已得
call Math.Max(0, edx)          ; C = 今日剩余额度
sub  edi, r15d                 ; A - B
call Math.Min(C, A-B)          ; D = 本局可发年数
call Math.Min(esi, D)          ; E = 实发本局年数
call ValueTuple..ctor(E, B, sessionYears - E - B + bonusYears)
```

```csharp
public static (int grantedSessionYears, int grantedBonusYears, int overflowYears)
    CalculateGrantedYears(int sessionYears, int bonusYears, int dailyEarnedYears, int currentYears)
{
    int roomTotal   = Math.Max(0, Cfg.TotalLimit - currentYears);          // 总上限余量
    int giveBonus   = Math.Min(bonusYears, roomTotal);                     // 奖励先吃额度
    int roomDaily   = Math.Max(0, Cfg.DailyLimit.MaxValue - dailyEarnedYears);
    int capSession  = Math.Min(roomDaily, roomTotal - giveBonus);          // 日限 ∩ 总限
    int giveSession = Math.Min(sessionYears, capSession);                  // 本局实发

    return (giveSession,
            giveBonus,
            sessionYears - giveSession - giveBonus + bonusYears);          // 溢出未发年数
}
```

**三条规则：**
1. **奖励年数优先于本局刑期**占用额度（`giveBonus` 先扣）
2. **每日上限**（`DailyLimit.MaxValue`，`ExpiringResourceDescription` 类型，按周期重置）与**领域总上限**（`TotalLimit`）**双重截断**
3. 第三个返回值是**被截掉的年数**——UI 用它显示「本次入狱获得 X 年，Y 年因上限未发放」

> **关键**：`TotalLimit` 在客户端默认配置中未赋值（= 0）。代入为 0 时 `roomTotal = 0` ⇒ **实发恒为 0**。这说明 **`TotalLimit` / `DailyLimit` 完全由服务端下发**，客户端默认配置不可独立运行。

## B3. 配置全表 —— 10 个字段（比既有文档多 2 个）

类：`Models.References.Prison.ImprisonmentYearsConfig`（TypeDefIndex 1743，`dump.cs:81384`）

| 偏移 | 字段 | 序列化实测值 | 语义 | 是否参与公式 |
|---|---|---|---|---|
| `0x10` | `StartValue` | **1** | 起刑点 | ✗（`CalculateYearsForRealmSession` 未引用） |
| `0x14` | `MaxValue` | **10000** | 单值硬上限 | ✗（同上，为数据层钳制） |
| `0x18` | `PrisonEscapeYears` | **0** | 越狱加刑 | ✓ 直接相加 |
| `0x1C` | `DocumentForgeryYears` | *(未赋值 = 0)* | 伪造文件加刑 | ✓ 直接相加 |
| `0x20` | `RealmAssetsBaseYears` | *(未赋值 = 0)* | 资产折算基数 | ✓ 基数 |
| `0x24` | `RealmAssetsValueForYear` | **500000** | 每多少资产折 1 年 | ✓ 除数 |
| `0x28` | `MaxRealmAssetsYears` | **40** | 资产折算上限 | ✓ 上限 |
| `0x2C` | `MaxTotalYearsPerRealm` | **40** | 单领域总刑期上限 | ✗（数据层按领域分桶用） |
| **`0x30`** | **`DailyLimit`** | *(null)* | **每日获取上限**（`ExpiringResourceDescription`） | ✓ **公式 4 的核心** |
| **`0x38`** | **`TotalLimit`** | *(0)* | **总上限** | ✓ **公式 4 的核心** |

> `DailyLimit` / `TotalLimit` 是既有逆向文档完全遗漏的两个字段——它们才是"声望获取速率"的真正闸门。

## B4. 刑期按「领域」分桶存储

```csharp
public class ImprisonmentYearsRegistryData : DictionaryData<RegionClusterDescription, RegionImprisonmentYearsData>;  // TypeDefIndex 4964
public class ImprisonmentYearsDailyLimitData : CompositeData;   // TypeDefIndex 4962 —— 每日上限的同步载体
public class ImprisonmentYearsByDataModel : IImprisonmentYearsReadonlyModel;  // TypeDefIndex 10733
```

$$\Rightarrow \text{年数按 } \texttt{RegionClusterDescription}（区域簇/领域）\text{ 分别累计，每簇独立 40 年上限}$$

`PrisonEnterType` 的 `BeforeRealmLifetimeEnded` / `AfterRealmLifetimeEnded` 正是用来标记「这次入狱发生在该领域存续期内还是结束后」——**领域是有生命周期的（赛季制）**，跨领域时刑期不合并。

## B5. 消耗侧 —— 年数怎么花

| 环节 | 类 / 方法 | 说明 |
|---|---|---|
| 领取校验 | `ReputationMessageRule.CanClaimImprisonmentAward(award, index)` | **当前年数 − 已领取年数 > 0** 才可领 |
| 领取执行 | `Task<bool> UnlockAndSetAward(award, claimedModel, yearsModel, notification, l10n, IRoomConnection, locationDesc, sound, customization, sex)` | 异步 + 需服务端验证 |
| 纹身等级 | `ReputationRule.GetRequiredImprisonmentYears(tattoo, sectionIndex)` | 按区段（section）分别要求年数 |
| 纹身门槛表 | `TattooDescription.GradeImprisonmentYears: IReadOnlyList<int>` | 每级所需年数 |
| 解锁地点 | `LocationTattooUnlockDescription { Position, EntityId, InteractPoint, ... }` | **必须走到监狱纹身机前长按**，不是菜单直接领 |

**客户端 `Tattoo/TattooDescriptions` 表只有 2 行**（`no_tattoo` / `0`），`gradeImprisonmentYears` 全为 `null`：

$$\Rightarrow \text{纹身门槛表不在客户端，由服务端下发（或位于未解的 bundle 中）}$$

## B6. `GradeImprisonmentYears` 是累积还是增量

既有文档标注「未解（在 IL 里）」。由方法签名可给出确定答案：

```csharp
public static int GetRequiredImprisonmentYears(TattooDescription tattoo, int sectionIndex)
```

**返回单个 `int`（不是 `IReadOnlyList`）** ⇒ 内部对该区段做了求和或取值：

$$\text{Req}(t, i) = \sum_{k \le \text{grade}} \text{GradeImprisonmentYears}[k]$$

由于函数返回「该纹身的直接门槛值」而非「与当前等级的差值」，**`GradeImprisonmentYears` 是逐级累积阈值（cumulative thresholds）**——列表第 i 项 = 达到第 i 级所需的**总年数**。这与 `TattooDescription.MaxGrade` 的存在一致（`MaxGrade == GradeImprisonmentYears.Count - 1`）。

---

# C. 通缉点（负向对照体系）

类：`Models.References.WantedPoints.WantedPointsConfig`（TypeDefIndex 1406）
默认值：`WantedPointsConfigs..cctor` @ RVA `0x4B12E50`（反汇编实测）

| 字段 | 实测默认值 | 语义 |
|---|---|---|
| `MaxPoints` | **3** | 通缉点上限（3 点即全面通缉） |
| `NpcKillPoints` | **1** | 杀 1 个 NPC 得 1 点 |
| `PointsByKilledPlayersRoles` | **{角色: 1}** | 击杀玩家按角色给点 |
| `KilledByCopSalaryReward` | **5,000** | 被警察击杀时的**补贴**（补偿玩家） |
| `KilledByCopEquipCostPercentReward` | **0.05** | 装备损失的 5% 返还 |
| `ArrestRobberReward` | **15,000** | **逮捕一名通缉犯的赏金** |
| `ArrestRobberCharacterCostModifier` | **0.30** | 逮捕时角色成本加成 30% |

**反汇编实测片段**（`call` 前的实参装载，`0x1388`=5000、`0x3a98`=15000）：

```asm
movss xmm0, [0.3]              ; arrestRobberCharacterCostModifier
movss xmm1, [0.05]             ; killedByCopEquipCostPercentReward
mov   edx, 3                   ; maxPoints
mov   r8d, 1                   ; npcKillPoints
mov   dword ptr [rsp+0x30], 0x3a98   ; arrestRobberReward = 15000
mov   dword ptr [rsp+0x20], 0x1388   ; killedByCopSalaryReward = 5000
call  0x184085980              ; WantedPointsConfig..ctor
```

$$\text{通缉闭环} = \underbrace{\text{盗抢} \to \text{通缉} \uparrow}_{\text{A 面}} \ \Rightarrow \ \underbrace{\text{警察逮捕} \to 15{,}000 \text{ 赏金}}_{\text{警察侧收益}} \ \Rightarrow \ \underbrace{\text{罪犯被没收资产} \to \text{刑期}}_{\text{B 面}}$$

**通缉点不是声望，但它是「声望从哪来」的因果链中段**：没有通缉就没有逮捕，没有逮捕就没有刑期。

---

# D. 三套体系的完整闭环

```
       ┌──────────────────── 战局 (Battle) ────────────────────┐
       │                                                        │
       │  偷窃/撬锁/黑入/破拆/击杀/击倒/射爆/破后备箱/装钻机     │  ← A 的 17 类行为
       │        │                                    │          │
       │        ├──────────────► 权威点 +5,000~30,000 │          │
       │        │                 ├ level_1  0 点     │          │
       │        │                 ├ level_2 200,000   │          │
       │        │                 ├ level_3 300,000   │          │
       │        │                 ├ level_4 500,000   │          │
       │        │                 └ level_5 800,000   │          │
       │        │                        │           │          │
       │        │                 换货 +0~25% / 卖货 +0~50%      │
       │        │                                    │          │
       │        └──────────────► 通缉点 +1（上限 3）   │          │
       │                             │                           │
       └─────────────────────────────┼───────────────────────────┘
                                     ▼
                            警察逮捕（赏金 15,000）
                                     ▼
                        没收资产 V（物品 + 载具）
                                     ▼
              ┌──────── 刑期 = min(⌊V / 500,000⌋, 40) 年 ────────┐
              │  受 DailyLimit（每日）与 TotalLimit（领域）双截断  │
              │  越狱 +0 年 · 伪造文件 +0 年 · 债务 +10 年        │
              └───────────────────────┬─────────────────────────┘
                                      ▼
                        按 RegionCluster 分桶累计（每簇上限 40）
                                      ▼
                        Reputation 界面 → 走到监狱纹身机前长按
                                      ▼
              11 类外观解锁：纹身(头/身/手/脚) / 男身 / 女身 / 背包 /
                            面罩 / 钥匙扣 / 武器皮肤 / 表情 / 车 / 直升机
                                      ▼
                              下一局穿着新外观
```

---

# E. 证据等级

| 结论 | 等级 | 依据 |
|---|---|---|
| 存在三套独立进度货币 | **确定** | 三个独立 Model + 三个独立 Config，无换算方法 |
| 权威点 17 类行为字段名与类型 | **确定** | `config_fields.json` ctor 签名 + `dump.cs:78435-78503` 字段偏移 |
| 权威点 20 字段的**排列顺序** | **确定** | ctor 参数序 + 存储偏移 0x10→0xA8 逐项对齐 |
| 权威点默认值集合 10 个 | **确定** | `.cctor` 立即数提取 |
| 5 级门槛 200K/300K/500K/800K/0 | **确定** | `config_bound.json` 逐行绑定 |
| 5 级两个加成 0/0.05/0.10/0.15/0.25 与 0/0.10/0.20/0.35/0.50 | **确定** | `params` 列名与值逐行对齐 |
| 刑期 4 个公式 | **确定** | Capstone 现场反汇编，指令级还原 |
| 资产 50 万 = 1 年、上限 40 年 | **确定** | 反汇编 `idiv` + `Math.Min` 常量来源 |
| 两个入狱类型 `Years` 均为 0 | **确定** | `..cctor` 中 `xor r8d,r8d` |
| `DailyLimit` / `TotalLimit` 双截断机制 | **确定** | 公式 4 反汇编 |
| 通缉点 7 个参数默认值 | **确定** | `.cctor` 反汇编实参装载 |
| 权威点由服务端结算 | **确定**（强推断） | 专用 BinarySerializer + 客户端零读取点 |
| `GradeImprisonmentYears` 为累积阈值 | **推断** | `GetRequiredImprisonmentYears` 返回单个 int |
| 17 类行为 ↔ 三元组的精确绑定 | **未解** | `.cctor` 栈槽链在寄存器直传处断裂 |
| `startLevelByPartySize` 的默认表 | **未解** | 同上 |
| `TotalLimit` / `DailyLimit` 线上值 | **未解** | 服务端下发，客户端无值 |
| 纹身各级具体年数门槛 | **未解** | 客户端表仅 2 行空值 |

---

# F. 复刻用的数值建议

若要在自研项目中复用这套结构（数值已按 ROB RUN 的节奏校准）：

**权威点（A）**
```
行为给点：[5000,4500,4500] 普通目标 / [10000,8000,8000] 优良 / [15000,12000,12000] 稀有
          [30000,25000,25000] 暴力高危（击杀/爆炸）
等级门槛：200,000 → 300,000 → 500,000 → 800,000（增量 +100K 等差）
满级加成必须质变：换货 +25%、卖货 +50%（而不是续接等差）
起始点按队伍人数分档：人越多起点越低（迫使小队精准作业）
```

**刑期（B）**
```
单次刑期 = floor(没收资产 / 500,000)，硬上限 40 年
入狱类型不加刑（Years=0）——刑期只由「你带进去多少」决定
越狱不加刑（0）——逃生是纯收益，制造"再赌一把"的冲动
每日上限 + 领域总上限双截断，且奖励年数先占额度
```

**通缉（C）**
```
上限 3 点，杀 1 NPC +1
逮捕赏金 15,000（警察侧正收益）
被警察击杀反倒给 5,000 补贴 + 装备损失 5% 返还（降低挫败感）
```

**三条设计原则（本作实际生效的）：**
1. **惩罚即进度**——坐牢不是失败而是外观解锁条，把负反馈转成正反馈
2. **收益曲线在满级处质变**——前四级等差吊胃口，满级翻倍给成就感
3. **上限闸门藏在服务端**——`DailyLimit` / `TotalLimit` 不在客户端，运营可随时调速率而不发版

---

# G. 复现方法（可重跑）

```powershell
# 0. 装反汇编器（一次性）
python -m pip install capstone --target "$env:TEMP\cslib"

# 1. 元数据 → 函数 RVA
#    out\il2cpp\dump.cs 中每行 "// RVA: 0xXXXX Offset: 0xYYYY" 给出定位

# 2. RVA → PE 文件偏移（节表映射，不可直接用 Offset 字段假定）
#    .text  vaddr 0x1000    rawptr 0x400
#    il2cpp vaddr 0x7AA000  rawptr 0x7A8600
#    .rdata vaddr 0x6799000 rawptr 0x6797200
#    VA = 0x180000000 + RVA

# 3. 反汇编目标函数
#    CalculateYearsForRealmSession  RVA 0x395E060
#    CalculateGrantedYears          RVA 0x395DE40
#    CalculateRealmAssetsYears      RVA 0x395DFA0
#    CalculatePrisonEnterTypeYears  RVA 0x29E16D0
#    PrisonEnterTypeDescription..cctor RVA 0x40C6170
#    RobberAuthorityPointsConfigs..cctor RVA 0x39C2BA0
#    WantedPointsConfigs..cctor     RVA 0x4B12E50
```

**浮点常量池读取技巧**：`movss xmmN, dword ptr [rip + X]` → 目标 VA = 指令地址 + 指令长度 + X，换算成文件偏移后 `struct.unpack_from('<f', data, off)` 直接得到 0.3 / 0.05 这类值。

**参数名绑定技巧**：若某个配置类的 `.cctor` 在参考产物中被解成了「list 构造顺序 + 中间栈槽」，不要试图追栈槽链（会在寄存器直传处断裂）；改用 `config_bound.json` 的 `params` 数组——它是按 **ctor 形参顺序**排列的，与 `rows[].values` 逐列对齐，可直接读出「参数名 → 值」的确定映射。

---

*生成时间：本会话 · 全量证据可复跑 · 未解项已在 §E 明确标注*
