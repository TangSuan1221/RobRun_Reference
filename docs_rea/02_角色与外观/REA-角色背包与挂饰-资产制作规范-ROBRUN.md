# ROB RUN · 角色背包（Bags）与挂饰（Keychains）资产制作规范

> **方法**：REA（Reverse Engineer Anything）三栏证据纪律 —— **[实证]** 直接读到的字节/字段/序列化值；**[推断]** 由 ≥2 处实证交叉推出，附推理链；**[未知]** 本地无证据，必须运行时/服务端/引擎内验证。
> **对象**：`ROB RUN`（Steam appid 4262460，Kefir Studio），Unity `6000.3.18f1` / IL2CPP / `global-metadata.dat` v39。
> **本机安装**：`C:\game\steamapps\common\Rob Run`
> **取证日期**：2026-11-29
> **范围**：角色自定义里的 **Bags（背包皮肤）** 与 **Keychains（挂饰/钥匙扣）** 两类外观的**资产制作规范**；不含价格、掉落、战令排期等运营数值。
> **一句话结论**：背包是“**5 级 LOD 的刚性包体 + 服装自带的蒙皮绑带 + 每皮肤一张 1024/1024/512 的三通道贴图**”；挂饰是“**3 级 LOD 的刚性小物件 + 共享的环/链网格 + 两骨物理摆动**”。两者都靠 **ScriptableObject + ViewDescription** 做数据驱动，美术交付的不是预制体，而是“网格 + 材质 + 贴图 + 配置行”。

![背包与挂饰资产规格示意](out/rea_bag_keychain_spec.png)

---

## 0. 规格卡（给主美 / TA 的一页纸）

| 项目 | 背包 Bags | 挂饰 Keychains |
|---|---|---|
| 游戏内入口 | `Customize → Bags`（本地化键 `customize_type_bags`） | `Customize → Keychains`（`customize_type_keychains`） |
| 运行时资产 | `CharacterBagContent`：1 组材质 + 5 个 LOD 网格 | `CharacterKeychainContent`：1 组材质 + 1 个链材质 + 3 个 LOD 网格 |
| 网格 LOD 数 | **5 档**（LOD4 允许复用 LOD3） | **3 档** |
| 三角预算（LOD0） | 1,806–6,268，典型 **2,686** | 208–1,168，典型 **446** |
| LOD 递减 | 100% → **68%** → **37%** → **11%** → **4%** | 100% → **52%** → **10%** |
| 物理尺寸 | 宽 **44–57 cm** × 高 **27–35 cm** × 厚 **17–27 cm** | 最大边 **4.3–11.0 cm**（环 1.3 cm + 链 1.6 cm 另计） |
| 原点 | **背部贴合/挂点**（不是包围盒中心）：X≈0，包围盒中心在原点上方 0.6–6.9 cm | **吊环顶点**：主体向 **−Y** 悬垂 |
| 贴图 | BaseMap **1024² BC1 sRGB**；Normal **1024² BC5**；MSA **512² BC1**（线性） | BaseMap **256² BC1**；Normal **256² BC5**；MSA **128² BC1** |
| 材质 | `Kefir/Kefir_Character_Misc`，URP **Opaque**，Queue 2000；包体与绑带共用 | 同 shader；玻璃件用 `Kefir_Character_FaceMask_Glass`；链用 `BagCharm_Chain` / `_Gold` |
| 挂点 | `bag_jnt`（spine_2）+ **30 个绑带预设** + 每皮肤 `BagPositionOffset/BagEulerAngles` | 每皮肤 `KeychainPositionOffset`；`BagCharmController` 两骨物理链 |
| 图标 | **256×256**，男/女各一张；图集 2048×1024 BC3 | **256×256**；图集 1024×1024 BC3 |
| 包体预算 | **1.5–2.2 MB / 皮肤**（18 套共 **29.9 MB**） | 全套 16 条共 **1.82 MB**（≈116 KB/条） |
| 异型包上限 | **安全 60×46×37 cm / 评审 70×51×42 cm**；前表面 ≤ `bag_jnt` +12 cm | — |

---

## 1. 范围与术语

### 1.1 “背包”和“挂饰”分别指什么

- **背包** = `CharacterBagDescription`，玩家自定义里的 **Bags** 页签。它是角色背在背上的包体外观，不是物品栏/背包 UI。[实证：`customize_type_bags = "Bags"`；`CharacterBagDescription` @ `dump.cs:113794`]
- **挂饰** = `CharacterKeychainDescription`，玩家自定义里的 **Keychains** 页签；中文最贴近的叫法是“钥匙扣/包挂”，挂在背包上。不是车载挂件（车载的是 `car_trinket_*`）。[实证：`customize_type_keychains = "Keychains"`；`CharacterKeychainDescription` @ `dump.cs:114194`]
- 两类都是 **纯外观**：不进入背包物品、不影响数值；由 `SkinCenter` 读取 ViewDescription 后加载 `CharacterBagContent` / `CharacterKeychainContent`。[实证：`CharacterBagsViewDescription` @ `dump.cs:490328`；`CharacterKeychainsViewDescription` @ `dump.cs:493303`]

### 1.2 本代客户端实际装了多少

| 类别 | 代码里配置的 ID 数 | 客户端 ViewDescription 条目 | 有 3D 内容 |
|---|---|---|---|
| 背包 | **46** 个（`Bag1Type1Paint1` … `Bag33Type1Paint1`） | **18** 条 | 18 条（另有 1 个 `copbag` 内容包，不在 View 列表） |
| 挂饰 | **51** 个（`NoKeychain` … `Keychain52Paint1`） | **16** 条（含 `no_keychain`） | 15 条 |

[实证：`CharacterBagDescriptions` @ `dump.cs:49720` 共 46 个静态字段；`CharacterKeychainDescriptions` @ `dump.cs:52431` 共 51 个；`scriptableobjects_assets_all.bundle` 中的两个 ViewDescription 列表长度分别为 18 / 16。]

> **含义**：代码枚举里还有大量“有 ID、没资产”的槽位（例如 `bag_2/3/5/…`、`keychain_1/2/3/…`）。它们没有本地化名字、没有 View 条目，当前客户端不可见。做内容规划时不要把“配置 ID 数”当成“已上线皮肤数”。

---

## 2. 证据链与可复现性

### 2.1 证据源

| 证据 | 路径 / 位置 | 用途 |
|---|---|---|
| IL2CPP 类型转储 | `out\il2cpp\dump.cs`（81,987,167 B，38,195 类型） | 类字段、方法签名、行号 |
| Addressables 包 | `ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64\*.bundle`（359 个） | 真实网格/材质/贴图/配置 |
| 本地化表 | `out\loc_keymap.json`、`out\loc_en.json` | 皮肤名、页签名 |
| UnityPy | `tools\pylib\UnityPy 1.25.4` | 读 MonoBehaviour / Mesh / Material / Texture2D 的 typetree |
| 原始网格解码 | `tools\rea_mesh_decode.py`、`tools\rea_render_mesh.py` | 从 `.resS` 流还原顶点/索引，验证尺寸与原点 |

### 2.2 复现命令

```powershell
$py = "C:\Users\<user>\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
$env:PYTHONPATH = "tools\pylib"
& $py tools\rea_bags_extract.py      # 背包/挂饰内容资产 → out\rea_bags.json / out\rea_keychains.json
& $py tools\rea_bags_post.py         # 解析外部 LOD、绑带预设、预制体规格 → CSV
& $py tools\rea_icons.py             # 图标与图集规格 → out\rea_icons.json
& $py tools\rea_figure.py            # 生成规格示意图 → out\rea_bag_keychain_spec.png
```

### 2.3 本报告的两条硬规则

1. **尺寸/面数/贴图参数一律来自序列化真值**，不按“看起来差不多”估。
2. **不把“推断”写成“规范”**：凡是运行时合成方式、通道顺序、源文件设置，都单列 `[推断]` / `[未知]`，并在 §9 给出验证方法。

---

## 3. 运行时结构：美术要交的到底是什么

### 3.1 数据契约（决定交付物形状）

**背包内容资产** `CharacterBagContent`（ScriptableObject）[实证 `dump.cs:494997`]：

```csharp
public class CharacterBagContent : ScriptableObject {
    public Material BagMaterial;     // 包体材质
    public Material StrapMaterial;   // 绑带材质（可与包体同一个）
    public Mesh[]   Lods;            // 5 个槽位
}
```

**挂饰内容资产** `CharacterKeychainContent` [实证 `dump.cs:495077`]：

```csharp
public class CharacterKeychainContent : ScriptableObject {
    public Material[] Materials;      // 挂饰本体（可多材质）
    public Material   ChainMaterial;  // 链/环材质（可覆盖共享材质）
    public Mesh[]     Lods;           // 3 个槽位
}
```

**共享环/链网格** `CharacterKeychainMeshesContent` [实证 `dump.cs:495092`]：

```csharp
public class CharacterKeychainMeshesContent : ScriptableObject {
    public Mesh[] RingMeshes;   // 3 个 LOD
    public Mesh[] ChainMeshes;  // 3 个 LOD
}
```

**背包 ViewDescription**（每套皮肤一行配置）[实证 `dump.cs:490402`]：

```csharp
public class CharacterBagViewDescription {
    IdentifiedProperty<CharacterBagDescription> Identified; // id
    RarityItem      Rare;                 // 稀有度（观察到 1/2/4/5）
    LocalizedString Name;                 // 名字 key
    int             StrapBoneId;          // 0–29，绑带挂点预设索引（见 §4.7）
    AssetReferenceT<CharacterBagContent> _content;
    AssetReferenceSprite _iconBagMale;
    AssetReferenceSprite _iconBagFemale;
    Vector3 BagPositionOffset;            // 包体局部偏移
    Vector3 BagEulerAngles;               // 包体局部欧拉角
    Vector3 KeychainPositionOffset;       // 挂饰锚点偏移
}
```

**挂饰 ViewDescription** [实证 `dump.cs:493397`]：`id / Rare / Name / _content / _icon`，没有额外偏移字段（挂饰位置在背包的 `KeychainPositionOffset` 上）。

> **交付含义**：美术不是交一个“带脚本的预制体”，而是交 **网格 + 材质 + 贴图 + 两张图标 + 一行配置**；运行时由角色预制体上的 `CharacterCustomizationView` 把这些资源挂到固定挂点上。[实证 `dump.cs:485261`]

### 3.2 预制体层级与挂点

`character_assets_.bundle` 内的 `Player_Man` 预制体（`CharacterCustomizationView`）[实证：typetree 解析]：

```text
Player_Man  (LODGroup, size 2.3488 m, 5 级: 0.35 / 0.14 / 0.08 / 0.04 / 0)
├─ mainRigBody
│  └─ M_spine_1_jnt
│     └─ M_spine_2_jnt
│        └─ bag_jnt                    局部位置 (-0.0722, 0.2158, -0.0012) m
│           │                         局部旋转 quat (0.6845, -0.3284, 0.4001, 0.5134)
│           └─ bag_placeholder         单位变换
│              ├─ m_bag01_Lod0 … Lod4  包体 MeshRenderer + MeshFilter（刚性）
│              └─ keychain             默认锚点：
│                                      男 (-0.2359, -0.0509, -0.0827) m
│                                      女 (-0.0130, -0.0510, -0.2260) m
│                 └─ BagCharmRing → 链骨 → 挂饰
└─ BagCharmController                  inertiaStrength=2.0, latency=0.25
```

> **关键点**：`bag_jnt` 挂在 **spine_2**（中背），不是“角色根节点”。包体是 `MeshRenderer`（0 骨骼、刚性），**绑带是另一套 `SkinnedMeshRenderer`（94 骨骼）**，来自服装内容，不是背包内容。[实证：包体网格 `m_BindPose` 长度 0；绑带 SMR `m_Bones` 长度 94]

### 3.3 资源包组织（决定包体预算）

| 资产 | 所在包 | 说明 |
|---|---|---|
| 18 条背包 ViewDescription + 16 条挂饰 ViewDescription | `scriptableobjects_assets_all.bundle`（47.8 MB） | 全局配置聚合包 |
| 背包内容（材质+贴图，部分含网格） | `character-separeted_assets_..._characterbagsviewdescription_<id>.asset.bundle` | **一皮肤一包**，1.5–2.2 MB |
| 挂饰内容（15 个挂饰 + 共享环/链） | `character-separeted_assets_customizercontent_characterkeychainsviewdescription.bundle` | **全部塞一个包**，1.82 MB |
| 5 个基础包型网格（bag01/07/14/15/18） | `shared-characters_assets_all.bundle` | 换色皮肤复用网格，只带材质/贴图 |
| 绑带网格（m/f_strap01–06，各 4 LOD） | `shared-characters_assets_all.bundle` | 属于服装/身体内容，不属于背包 |
| 图标 | `ui-skincenter-icons_assets_bag.bundle` / `_fbag` / `_keychain` + 对应 `ui-spriteatlas_assets_*` | 256² sprite 打进图集 |
| 着色器 | `shaders_assets_all.bundle` | `Kefir/Kefir_Character_Misc` 等 |

[实证：`out\mb_index.jsonl` 的 bundle 清单；`shared-characters_assets_all.bundle` 内 221 个 Mesh；bundles 文件大小。]

---

## 4. 背包 Bags 制作规范

### 4.1 ID 与命名

**ID 规则**：`bag_{包号}_type_{类型号}_paint_{涂装号}`，全小写、下划线分隔。

- 例：`bag_12_type_1_paint_1`（Lady Urban）
- 同一包型不同涂装：`bag_7_type_1_paint_1/2/3`（Orange/Tactics/Edges Sporty）
- 同一包号不同类型：`bag_13_type_1_paint_1` / `bag_13_type_2_paint_1`（Red/Brown Demon）

**资源命名（实际出货）**：

| 资源 | 规则 | 例 |
|---|---|---|
| 网格 | `bag{NN}_lod{0..4}` | `bag12_lod0` … `bag12_lod4` |
| 材质 | `Bag{NN}_type{NN}_paint{NN}` | `Bag12_type01_paint01` |
| 贴图 | `Bag{NN}_type{NN}_paint{NN}_{BaseMap/Normal/MSA}` | `Bag12_type01_paint01_Normal` |
| 男图标 | `bag_{NN}_type_{N}_paint_{N}` | `bag_12_type_1_paint_1` |
| 女图标 | `f_bag_{NN}_type_{N}_paint_{N}` | `f_bag_12_type_1_paint_1` |

> **[实证]** 出货资产的大小写并不严格：`bag12_lod0`、`Bag13_lod0`、`Bag33_type01_lod0` 混用。运行时不依赖网格名，所以这只是“约定”。**[推断]** 复刻时应强制统一为 `bag{NN}_lod{N}`，否则外包批次容易错配。
>
> **[实证]** 18 套皮肤只对应 **14 个唯一包型网格**：5 个共享基础型（bag01/07/14/15/18）+ 9 个独立型（bag09/12/13t1/13t2/21/23/26/32/33）。换色皮肤只换材质/贴图，不重复网格。

### 4.2 网格与 LOD

**结构**：每个 LOD 一个 Mesh，**1 个 SubMesh、1 个材质槽**；索引 16-bit；网格压缩关闭、Read/Write 关闭。[实证：`m_SubMeshes` 长度 1；`m_IndexFormat=0`；`m_MeshCompression=0`；`m_IsReadable=false`]

**LOD 档位与预算**（18 套皮肤的统计，单位：顶点/三角）：

| LOD | 屏幕高度 | 顶点 min / 中位 / max | 三角 min / 中位 / max | 三角占 LOD0（中位） | 说明 |
|---|---|---|---|---|---|
| 0 | 0.35 | 1,470 / 3,160 / 5,263 | 1,806 / 2,686 / 6,268 | 100% | 全细节 |
| 1 | 0.14 | 927 / 2,467 / 4,379 | 1,040 / 1,684 / 3,927 | **68%** | 主视角 |
| 2 | 0.08 | 546 / 1,008 / 2,127 | 297 / 1,018 / 1,900 | **37%** | 中距 |
| 3 | 0.04 | 139 / 344 / 1,337 | 74 / 266 / 1,199 | **11%** | 远距 |
| 4 | 0 | 98 / 165 / 557 | 72 / 102 / 266 | **4%** | 极远/最低 |

**规范写法**：

- **必须给满 5 个槽位**（`Lods` 数组长度 5）。LOD4 可以复用 LOD3（8/18 套这么干：bag_7p1、bag_9、bag_12、bag_13t1、bag_14、bag_15p1/p2、bag_26），也可以单独做。
- **[推断]** 推荐交付 5 个独立网格，按中位目标 100/68/37/11/4% 递减；如果工期紧，至少 LOD0–3 独立，LOD4 复制 LOD3。
- **绝对面数上限**（按现有最差资产留余量）：LOD1 ≤ **3,950**、LOD2 ≤ **1,950**、LOD3 ≤ **1,250**、LOD4 ≤ **280** tri。低模包（LOD0 < 2.5k）比例可以偏高，但绝对面数不得超过这些上限。
- 包体是**刚性**的：不要绑骨骼、不要做 BlendShape；它跟随 `bag_jnt` 整体运动。
- 包体在角色 LODGroup 里，**没有独立 LODGroup**；所以它按角色的 0.35/0.14/0.08/0.04 阈值切换，而不是按自己的尺寸。[实证：`Player_Man` LODGroup 5 级；`_lods[i].Bag` 直接挂在角色 LOD 列表里]

**异常点（可当反例）**：

- `bag_7_type_1_paint_1` 的 LOD4 复用 LOD3（266 tri），但同型 `paint_2/3` 用了独立 LOD4（102 tri）——同包型内部不一致。[实证]
- `bag_13_type_2` 的 LOD0 三角与 `bag_13_type_1` 接近（4,096 vs 4,144），但 LOD3 的 1,199 tri 明显偏高（其他包 LOD3 多在 74–641），说明这一档减面不足。[实证 + 推断]

### 4.3 尺寸、原点与朝向

**物理尺寸（LOD0 包围盒，18 套统计）**：

| 轴 | 范围 | 中位 | 说明 |
|---|---|---|---|
| X（宽） | **44.2–57.2 cm** | 51.7 cm | 包体左右宽度 |
| Y（高） | **26.8–35.0 cm** | 31.9 cm | 含提手/顶部结构 |
| Z（厚） | **17.4–26.9 cm** | 24.0 cm | 前后厚度 |

**原点（pivot）**：

- 原点 **不在包围盒中心**，也 **不在包底**；包围盒中心相对原点的分布为：
  - X：−0.08 … +2.8 cm（基本居中）
  - Y：**+0.6 … +6.9 cm**（中心在原点上方）
  - Z：−3.9 … +2.9 cm
- 对 `bag12_lod0`：宽 44.2 cm、高 26.8 cm、厚 17.4 cm；原点位于包体下部约 1/3 处、宽度中线、厚度中线。这正是 **背部/背带接触点**，不是提手顶点。[实证：网格包围盒 + 原始顶点解码；见示意图]

**朝向约定**：

- **大面（正/背面）在 X-Y 平面**，厚度沿 **Z**，提手朝 **+Y**。
- **[推断]** 建模时让“贴背的那一面”朝 −Z 或 +Z 均可，但同一批资产必须统一；运行时的朝向由 `bag_jnt` 的四元数 + 每皮肤 `BagEulerAngles` 修正，所以**原点位置比朝向更关键**。

> **制作口径**：把原点放在“包体与背部/背带接触的中心点”，包体可以向上、向下自然延伸；不要为了“包围盒居中”把原点挪到几何中心，否则每套皮肤都要用 offset 找补。

### 4.4 UV 与顶点属性

- **UV0 必须覆盖包体所有可见面**；`_BaseMap` / `_BumpMap` / `_MaskMap` 共用同一套 UV（材质没有第二套 UV 贴图）。[实证：材质只绑定三张图；shader 属性表只有这三张 + 水体噪声]
- 顶点流有 **6 个非零通道**；按 Unity 常规布局推测是“位置 + 法线/切线 + 2 组 UV + 顶点色”，但**未逐通道验证**。[实证：`m_Channels` 6 个非零；推断：语义]
- **法线/切线必须导入**：Normal 用 BC5（两通道），没有切线会算错。
- **[推断]** 建议 UV 不重叠、0–1 内排布，便于烘焙与后续换色；贴图密度按 1024/51.7 cm ≈ **20 px/cm**（0.5 mm/texel）控制。
- 单材质槽意味着**不能靠材质 ID 分区**；要做金属/皮革/布料差异，只能画进 BaseMap/MSA 或做顶点色（若 shader 支持）。

### 4.5 贴图规范

**三种贴图，固定命名与通道职责**：

| 贴图 | 尺寸 | 格式 | sRGB | Mip | 过滤 / Aniso / Wrap | 职责 |
|---|---|---|---|---|---|---|
| `_BaseMap` | **1024×1024**（1 套例外 512²） | **BC1 / DXT1** | **是** | 11（512 为 10） | Bilinear / 1 / Repeat | 反照率（RGB），可带 1-bit alpha |
| `_Normal` | **1024×1024** | **BC5**（2 通道） | 否（线性） | 11 | Bilinear / 1 / Repeat | 切线空间法线 XY，Z 重建 |
| `_MSA` | **512×512** | **BC1 / DXT1** | 否（线性） | 10 | Bilinear / 1 / Repeat | Metallic / Smoothness / AO 打包（通道顺序见下） |

[实证：`Texture2D` typetree 的 `m_Width/m_Height/m_TextureFormat/m_MipCount/m_ColorSpace/m_TextureSettings`；18 套中 17 套 BaseMap 1024²，`bag_12` 为 512²；所有 Normal 1024²、MSA 512²。]

**例外**：

- `bag_12_type_1_paint_1`（Lady Urban，44 cm 最小包）的 BaseMap 与 MSA 均为 512²，Normal 仍 1024²。**[推断]** 小包体降了 albedo 分辨率，但保留法线细节；复刻时可把“包体宽度 < 45 cm”作为 512 BaseMap 的触发条件之一（但不是硬规则）。

**通道打包**：

- `_MSA` 按名字与 `_MaskMap` 槽位，职责是 Metallic / Smoothness / AO 三通道。[推断]
- **具体 R/G/B/A 的顺序本地未验证**（shader 是编译后的字节码，未逐通道反汇编）。[未知]
- 复刻时最稳妥的做法：沿用 URP Lit 的 MaskMap 约定（R=Metallic，G=AO，B=Detail，A=Smoothness），或直接向 TA 要 shader 的通道定义。

**资源占用（单套背包，未压缩）**：

- BaseMap 1024 BC1 + 11 mips ≈ **683 KB**
- Normal 1024 BC5 + 11 mips ≈ **1.33 MB**
- MSA 512 BC1 + 10 mips ≈ **171 KB**
- 合计 ≈ **2.18 MB**；打包压缩后单包 1.5–2.2 MB，与实测一致。

### 4.6 材质规范

**统一使用角色 misc 着色器**：

| 项 | 值 |
|---|---|
| Shader | `Kefir/Kefir_Character_Misc`（path id `-8209595585551685907`） |
| 管线 | URP（`RenderPipeline = UniversalPipeline`） |
| 渲染类型 | `RenderType = Opaque`，`QUEUE = Geometry` |
| 自定义 Queue | **2000** |
| 关键字 | **无**（`m_ValidKeywords = []`） |
| 绑图 | `_BaseMap` / `_BumpMap` / `_MaskMap` |
| 包体/绑带 | **共用同一个材质**（18/18 套的 `BagMaterial` 与 `StrapMaterial` 指向同一材质） |

**shader 暴露的属性（与美术相关的部分）**：

| 属性 | 观察值 / 默认 | 用途 |
|---|---|---|
| `_AlphaClipping` | **0**（全部 18 套） | 关闭 alpha clip；包体是纯不透明 |
| `_Cutoff` | 0.5 | 若开启 clip 的阈值 |
| `_GlitterIntensity` | **0** | 闪光强度；当前皮肤全关 |
| `_GlitterPower` | 0 | 闪光锐度 |
| `_GlitterFreq` | 0.2 | 闪光频率 |
| `_GlitterMultCorrection` | 0.2 | 闪光乘法校正 |
| `_GlitterAddCorrection` | 0.2 | 闪光加法校正 |
| `_IsCharacterDithering` / `_DitherAlpha` | 0 / 1.0（运行时可能改） | 角色淡出（相机贴近时） |
| `_Water*` | 默认 | 角色涉水/淋湿，不是资产设置 |
| `_LightProbes*` / `_HeightLimit*` | 默认 | 运行时探针/高度限制，不是资产设置 |

[实证：`Material` typetree 的 `m_SavedProperties.m_Floats/m_TexEnvs`；`m_ValidKeywords=[]`。]

**制作口径**：

- 不要给背包加 alpha test（当前 18 套 `_AlphaClipping=0`）。不要依赖 BC1 的 1-bit alpha 做毛边/流苏——`_AlphaClipping=0` 时不会被裁，只会得到硬边或整片不透明。要做透明，必须新建材质并改 `_AlphaClipping`，这会引入 overdraw，需单独评审。
- 金属/皮革/布料差异画进 `_MSA` 的 Metallic/Smoothness/AO，而不是拆多个材质。
- 若要做“闪光皮肤”，打开 `_GlitterIntensity` 并调 `_GlitterPower/Freq`；这是 shader 已支持的合法变体。

### 4.7 绑带（Strap）与挂点

这是整套规范里最容易做错的部分。

#### 4.7.1 绑带不是背包的一部分

- 绑带网格来自 **服装/身体内容** `CharacterBodyContent.StrapLods`，不是 `CharacterBagContent`。[实证：`CharacterBodyContent` @ `dump.cs:495028`，字段 `StrapLods`；`body_12` 的 `StrapLods` 指向 `m_strap03_lod0..3`，LOD4 复用 `m_strap04_lod3`]
- 身体内容有 **6 种绑带型**（`m_strap01..06` / `f_strap01..06`），每种 **4 个 LOD**，网格是 **94 骨骼的蒙皮网格**；LOD0 约 **502 顶点 / 440 三角**，包围盒约 **37.8×45.9×37.6 cm**（绕躯干一圈）。[实证：`shared-characters_assets_all.bundle` 中 `m_strap01_lod0` 等]
- 背包只提供 **绑带材质**（`StrapMaterial`）与 **挂点预设**（`StrapBoneId`）。[实证：`CharacterBagContent` 字段；`CharacterBagViewDescription` 字段]

> **为什么这么设计 [推断]**：绑带必须贴合不同服装（T 恤/大衣/防弹衣），所以几何归服装；包只决定绑带的颜色/材质与挂点高低。这样一套包可以配所有服装。

#### 4.7.2 `StrapBoneId` 不是骨骼 ID，是“绑带挂点预设”索引

- `BagStrapRigControlView.SetBoneId(int id)` 直接设置 `_bagStrapStates`（`StateGroup`）的 `_state`。[实证 `dump.cs:484880`；`StateGroup` @ `dump.cs:2019170`]
- 该 StateGroup 有 **30 个状态**（`"_name": "0"` … `"29"`），每个状态是一组 **局部位置 + 欧拉角 + 缩放**；组件 `BagStrapRigControlView_Man` 直接挂在 `Player_Man` 根下（坐标空间 = 角色根空间）。[实证：typetree + Transform 链]
- 18 套背包用到的 `StrapBoneId` 落在 0–29 内，且与预设一一对应。[实证 + 推断]

> **结论**：把它理解成“**30 个肩部/胸前的绑带挂点预设，每套包选一个**”，不要理解成“绑定到第 N 根骨骼”。

**实际用到的 14 个预设**（位置单位 cm，欧拉角单位度）：

| 预设 | 局部位置 (x, y, z) | 欧拉角 (x, y, z) | 使用它的背包 |
|---|---|---|---|
| 0 | −21.3, 8.2, 5.0 | 4.39, 359.04, 359.11 | bag_1 |
| 6 | −19.9, 8.2, 5.2 | 11.45, 313.53, 344.80 | bag_7 ×3 |
| 8 | −20.3, 8.6, 3.3 | 9.70, 342.20, 346.17 | bag_9 |
| 10 | −18.2, 5.0, 5.5 | 14.10, 273.08, 314.30 | bag_33 |
| 11 | −19.4, 2.9, 1.5 | 7.26, 359.85, 353.63 | bag_12 |
| 12 | −23.5, 3.2, −0.8 | 355.93, 357.93, 354.22 | bag_13t1 |
| 13 | −23.3, 3.3, −1.0 | 355.62, 357.73, 351.03 | bag_13t2 |
| 14 | −23.0, 7.5, 3.0 | 12.90, 343.50, 350.23 | bag_14 |
| 15 | −19.5, 5.8, 3.7 | 8.81, 354.52, 351.84 | bag_15 ×2 |
| 18 | −21.6, 5.4, 0.5 | 9.28, 6.03, 349.66 | bag_18 ×2 |
| 21 | −17.9, 7.2, 10.2 | 19.84, 306.36, 342.62 | bag_21（Duffel，唯一带明显 x/y 偏移） |
| 23 | −21.2, 4.7, 0.9 | 3.24, 2.93, 358.70 | bag_23 |
| 26 | −21.9, 3.1, 0.3 | 10.14, 347.74, 353.85 | bag_26 |
| 29 | −21.6, 13.2, 2.6 | 23.17, 236.10, 261.00 | bag_32 |

[实证：`Character_assets_.bundle` 的 `StateElement` typetree；完整 30 条见 `out\rea_strap_presets.json`。]

**制作口径**：

- 新包先套一个最接近的预设（通常 0/6/11/18/23），进游戏看肩带是否穿模/悬空，再微调 `BagPositionOffset`/`BagEulerAngles`；**不要重做绑带网格**。
- 如果新包的挂点高度与现有预设差异大，优先在 30 个预设里选，而不是新增预设；新增预设要改预制体 StateGroup，属于 TA 工作。

#### 4.7.3 包体偏移与挂饰锚点（每皮肤数据）

`BagPositionOffset` 是包体相对 `bag_jnt` 的局部偏移，`BagEulerAngles` 是包体的局部欧拉角。观察值：

- 绝大多数皮肤：`x=0, y=0, z=−1.2 … −4.9 cm`，欧拉 `x=−2.84° … −17°`，`y/z≈0`。
- 唯一例外 `bag_21`（Duffel）：`(−2.4, 0.1, −5.7) cm`，欧拉 `(−2.84°, 1.26°, −0.56°)`。

> **含义 [推断]**：包体沿 `bag_jnt` 的局部 Z 推 **0–5 cm**，并绕 X 轴下俯 **2.8–17°**，用来贴住背部/臀部（“推”的实际朝向以游戏内目检为准）；Duffel 因为横向背，额外给了 x/y 偏移。

`KeychainPositionOffset` 是挂饰锚点的偏移，观察值（cm）：

- X：**+18.3 … +27.5**；Y：**−13.4 … −6.0**；Z：**−11.7 … +6.6**。
- 预制体的两个模板默认锚点不同：**男** `(−23.6, −5.1, −8.3) cm`（包体一侧边缘），**女** `(−1.3, −5.1, −22.6) cm`（中线偏前/后）；而每套皮肤的 offset 是 **+18 … +27 cm**（X），与男模板的 −23.6 量级正好抵消。[实证 + 推断]
- **[推断]** 运行时最可能是“默认锚点 + 每皮肤 offset”，把吊坠从包体一侧边缘移到包体中线附近；由于没有反编译 `SetBag` 方法体，**加法/替换的精确语义未验证**。[未知]

> **制作口径**：先按“默认锚点 + offset”理解，导出后在 SkinCenter 里逐套目检；如果吊坠偏到包外，优先怀疑符号/坐标空间，而不是重做挂饰。

### 4.8 图标规范

| 项 | 背包 |
|---|---|
| Sprite 尺寸 | **256×256 px**（`m_Rect`） |
| Pixels To Units | 100 |
| 男/女 | 两套独立图集：`BagsSpriteAtlas_4K` / `FBagsSpriteAtlas_4K` |
| 图集纹理 | **2048×1024**，BC3/DXT5，**无 mip**（`m_MipCount=1`） |
| 图标命名 | 男 `bag_...`；女 `f_bag_...` |
| 数量 | 18 男 + 18 女 |

[实证：`ui-skincenter-icons_assets_bag.bundle` / `_fbag.bundle` 的 Sprite typetree；`ui-spriteatlas_assets_bagsspriteatlas_4k.bundle` 的 Texture2D。]

> **[推断]** 图标是“包体正面 3/4 视角、透明背景”的渲染图；复刻时用同一相机/同一光照批量渲，保证 18 张风格一致。

### 4.9 包体预算

| 项 | 数值 |
|---|---|
| 单皮肤 bundle | **1.5–2.2 MB**（bag_1 例外：1.8 KB，纯引用共享资源） |
| 18 套合计 | **29.9 MB** |
| 单皮肤贴图（未压缩） | ≈2.18 MB |
| 共享基础网格 | 5 个包型，放在 `shared-characters_assets_all.bundle` |

> **[推断]** 预算的大头是 Normal（1024 BC5 占 61%）。如果要压包，优先把 Normal 降到 512（视觉损失小于 BaseMap），而不是动 BaseMap。

### 4.10 背包交付清单

一套新背包最少交 **9 项**：

1. **5 个 LOD 网格**（`bag{NN}_lod0..4`；LOD4 可复制 LOD3）
2. **1 个材质**（`Bag{NN}_type{NN}_paint{NN}`，`Kefir/Kefir_Character_Misc`）
3. **3 张贴图**（`_BaseMap` 1024 BC1 sRGB、`_Normal` 1024 BC5、`_MSA` 512 BC1）
4. **男图标** 256²
5. **女图标** 256²
6. **`CharacterBagContent` SO**（填 `BagMaterial/StrapMaterial/Lods`）
7. **ViewDescription 一行**（id / 稀有度 / 名字 key / `StrapBoneId` / 三个 offset / content GUID / 两个 icon GUID）
8. **Addressables 分组**（一皮肤一包，≤2.2 MB）
9. **验收记录**（面数、尺寸、LOD、贴图、包体、游戏内目检）

### 4.11 异型背包（非标准轮廓）的尺寸范畴

先给结论：**代码里没有“背包最大尺寸”这个字段，也没有找到尺寸 clamp**。`CharacterBagContent` 只有材质 + 5 个 LOD；`SetBag(...)` 只接收材质、网格、`BagPositionOffset`、`BagEulerAngles`、`KeychainPositionOffset`；`CharacterBagViewDescription` 也没有 Bounds/Scale 字段。[实证：`dump.cs:494997`、`490402`、`485873`；全库检索未发现 `BagSize`/`MaxBag` 之类的校验]

所以“异型包能做到多大”不是编译/运行问题，而是三个工程问题：**穿模间隙、预览相机取景、包体/贴图预算**。

#### 4.11.1 现有 18 套包实际占多大

| 口径 | X（宽） | Y（高） | Z（厚） |
|---|---|---|---|
| 网格原始 AABB（LOD0） | 44.2–57.2 cm | 26.8–35.0 cm | 17.4–26.9 cm |
| 计入 `BagPositionOffset`/`BagEulerAngles` 后，相对 `bag_jnt` 的占用盒并集 | **−28.6 … +29.1 cm** | **−18.8 … +25.4 cm** | **−22.2 … +11.8 cm** |
| 并集尺寸 | **57.7 cm** | **44.2 cm** | **34.1 cm** |

> **怎么算的**：把每套包的 8 个 AABB 角点，先按 `BagEulerAngles` 旋转，再加 `BagPositionOffset`，得到相对 `bag_jnt` 的占用盒，最后对 18 套取并集。[实证：网格 `m_LocalAABB` + 配置行；复现脚本 `tools/rea_bag_envelope.py`]
>
> **含义**：游戏现在接受的“常规包”，实际上已经填满了一个 **≈58 × 44 × 34 cm** 的壳；异型包只是在这个壳里换轮廓，不是从零开始。
>
> **异型 ≠ 可以更大**：以 Duffel（`bag_21`）为例，它是横背的异型轮廓，但占用盒为 X −28.3 … +24.0、Y −11.3 … +25.4、Z −16.4 … +10.0 cm，仍落在常规壳内。现有 18 套里非标准轮廓的包，变化的是“轮廓填充率”，不是外接盒。

#### 4.11.2 异型包的三档尺寸

以 `bag_jnt` 为原点（X 左右、Y 上下、Z 前后，+Z 朝身体）：

| 档位 | 外接盒（X×Y×Z） | 相对 `bag_jnt` 的范围 | 适用 | 风险 |
|---|---|---|---|---|
| **Tier 1 安全区** | **60 × 46 × 37 cm** | X ±30；Y −19 … +27；Z −25 … +12 | 绝大多数商业化异型：玩偶包、桶包、异形硬壳、带小突起 | 与现有 18 套同一量级，按常规动作基本不穿模 |
| **Tier 2 可评审上限** | **70 × 51 × 42 cm** | X ±35；Y −22 … +29；Z −30 … +12 | 带大突起/翅膀/长挂件/夸张轮廓 | 可能碰手臂/颈部，必须逐动作目检 + 预览确认 |
| **Tier 3 定制件** | **> 70 × 51 × 42** | 超出上述 | 吉他盒、棺材、大型道具包 | 需要改挂点/相机/可能新增 `StrapBoneId` 预设；不按标准商业化皮肤走 |

> **共同硬约束**：无论哪一档，**前表面（朝身体方向）不要超过 `bag_jnt` 的 +12 cm**。现有 18 套的最大值就是 +11.8 cm；再往前就会插进躯干。想更大，只能把包整体往身后推（`BagPositionOffset.z` 更负）或改挂点，不能靠“加深”。

![异型背包尺寸包络（背视图/侧视图）](out/rea_bag_size_envelope.png)

#### 4.11.3 三个方向的间隙依据

- **X（宽）**：现有最大 ±29.1 cm；肩/手臂大致在 ±25–30 cm 量级。**[推断]** 超过 ±35 cm 会明显宽出角色轮廓，走路/持枪/攀爬时容易穿手臂。
- **Y（高）**：`bag_jnt` 世界高度约 **117 cm**；颈部 **+29.7 cm**、头部 **+37.8 cm**、髋部 **−26.4 cm**。[实证：骨骼世界位置] 上沿超过 **+30** 会碰脖子/头，下沿低于 **−26** 会碰髋/腿；Tier 1 取 +27/−19 是留了 2–7 cm 余量。
- **Z（厚）**：`bag_jnt` 在角色原点后方约 **−21 cm**；现有包前表面最多到 **+11.8 cm**（世界 z≈−9.2 cm），已经贴住躯干背面。[实证] 后表面可以到 **−30 cm**，但会显得“挂得很远”，且贴墙/蹲下时容易穿墙。

#### 4.11.4 预览相机（决定“商店里会不会被裁”）

- `CamMaleBag` / `CamFemaleBag` 是背包预览专用相机：**FOV 30°**，距预览台约 **2.03 m**，按 16:9 估算可视高度约 **1.09 m**、宽度约 1.93 m。[实证：Cinemachine `m_Lens` + 场景 Transform；推断：预览台在原点]
- `CamMaleBagKeychain` / `CamFemaleBagKeychain`：**FOV 23.07°**。
- 所以外接盒最长边超过 **~1 m** 时，SkinCenter / 商店 3D 预览会裁切或把角色挤满；Tier 1/2 都在安全范围内。2D 图标 256² 可以单独取景，不受这个限制，但商店预览受。

#### 4.11.5 如果一定要超过 Tier 2

1. **先改偏移/角度**：`BagPositionOffset.z` 往负方向推，`BagEulerAngles` 斜挂，把重心让开躯干/手臂。
2. **换 `StrapBoneId` 预设**：30 个预设里选一个更高/更外的；不要改 `bag_jnt`（会影响所有包）。
3. **重新评估贴图**：大包表面积更大，1024 BaseMap 可能不够；上 2048 会突破 2.2 MB 预算，需要单独评审。
4. **检查包围盒/阴影**：大包会扩大角色 bounds，影响 culling、阴影和 LOD；用 `CharacterCustomizationView.GetRenderers/GetShadowCastRenderers` 验证。
5. **在 SkinCenter 里目检**：分别看 `MaleBag`/`FemaleBag` 相机，不要只看 256² 图标。

#### 4.11.6 一句话

**异型包的尺寸范畴不是代码常量，而是三层：60×46×37 cm 是安全区，70×51×42 cm 是可评审上限，超过就按定制件走；无论多大，前表面不要超过 `bag_jnt` 的 +12 cm。**

---

## 5. 挂饰 Keychains 制作规范

### 5.1 ID 与命名

**ID 规则**：`keychain_{编号}_paint_{涂装号}`，例：`keychain_49_paint_1`（Whistle）。

| 资源 | 规则 | 例 |
|---|---|---|
| 网格 | `BagCharm{NN}_lod{0..2}` | `BagCharm49_lod0` … `lod2` |
| 材质 | `BagCharm{NN}` | `BagCharm49` |
| 玻璃材质（可选） | `BagCharm{NN}_Glass` | `BagCharm25_Glass` / `BagCharm39_Glass` |
| 贴图 | `BagCharm{NN}_{BaseMap/Normal/MSA}` | `BagCharm49_Normal` |
| 链材质 | `BagCharm_Chain`（银）/ `BagCharm_Chain_Gold`（金） | 共享在 `shared-characters` 或本包 |
| 图标 | `keychain_{NN}_paint_{N}` | `keychain_49_paint_1` |

### 5.2 网格与 LOD

**结构**：每个 LOD 一个 Mesh，**1 SubMesh、1 材质槽**；刚性（0 骨骼），由挂点骨骼驱动。[实证：`m_BindPose` 长度 0；`m_SubMeshes` 长度 1]

**LOD 预算**（15 个有效挂饰）：

| LOD | 顶点 min / 中位 / max | 三角 min / 中位 / max | 三角占 LOD0（中位） |
|---|---|---|---|
| 0 | 185 / 421 / 1,054 | 208 / 446 / 1,168 | 100% |
| 1 | 93 / 205 / 595 | 100 / 234 / 587 | **52%** |
| 2 | 16 / 71 / 251 | 10 / 44 / 208 | **10%** |

**规范写法**：

- **必须给满 3 个槽位**（`Lods` 数组长度 3）。
- LOD0 上限按 **1,200 tri** 控制；LOD1 目标约 **52%**、上限 **600 tri**；LOD2 目标约 **10%**、上限 **220 tri**。
- 挂饰是刚性小物件，**不要蒙皮**；环/链的摆动由 `BagCharmController` 的两根骨骼驱动，本体只跟随第二根骨骼。

### 5.3 尺寸与原点

**尺寸**：挂饰本体最大边 **4.3–11.0 cm**（中位 6.5 cm），多数 5–10 cm。环 **1.28×1.39×0.90 cm**、链 **0.44×1.60×0.45 cm** 是共享网格，另计。

**原点**：

- **吊环/挂绳的顶点 = 原点**；本体向 **−Y** 悬垂。
- 15 个挂饰的包围盒中心 Y 在 **−1.6 … −4.3 cm**，X/Z 基本在 **±1.8 cm** 内。[实证：`m_LocalAABB`]
- 例：`keychain_49`（Whistle）11.0×8.0×5.3 cm，中心 `(−0.6, −1.8, +0.2) cm`，原点在顶部小环处。

> **制作口径**：把挂饰的“穿孔/挂环”对准原点，主体自然下垂；不要整体居中。这样换到任何包上，挂点只需要 2D 偏移（`KeychainPositionOffset`）。

### 5.4 贴图规范

| 贴图 | 尺寸 | 格式 | sRGB | Mip | 过滤 / Aniso / Wrap |
|---|---|---|---|---|---|
| `_BaseMap` | **256×256** | **BC1** | 是 | 9 | Bilinear / 1 / Repeat |
| `_Normal` | **256×256** | **BC5** | 否 | 9 | Bilinear / 1 / Repeat |
| `_MSA` | **128×128** | **BC1** | 否 | 8 | Bilinear / 1 / Repeat |
| 链 `_BaseMap` | **128×128** | BC1 | 是 | 8 | 同上 |
| 链 `_Normal` | **128×128** | BC5 | 否 | 8 | 同上 |
| 链 `_MSA` | **128×128** | BC1 | 否 | 8 | 同上 |

[实证：15 个挂饰的 Texture2D；`BagCharm_Chain_Gold_*`。]

**玻璃件例外**：

- `keychain_25`（Candy）与 `keychain_39`（Flask）用 `Kefir/Kefir_Character_FaceMask_Glass`，只绑 `_BaseMap` + `_BumpMap`，**没有 `_MSA`**。[实证：材质 shader path id `-6775126297988112847`；材质名 `BagCharm25_Glass` / `BagCharm39_Glass`]
- 做透明/玻璃挂饰时，按这个例外走；不要硬套不透明材质的 MSA。

### 5.5 材质规范

- 本体：`Kefir/Kefir_Character_Misc`，不透明，Queue 默认（2000），无关键字。
- 链/环：`BagCharm_Chain`（银）或 `BagCharm_Chain_Gold`（金）；每套挂饰可选覆盖 `ChainMaterial`。
- 玻璃：`Kefir/Kefir_Character_FaceMask_Glass`。
- 材质数组 `Materials[]` 支持多材质，但当前 15 套都是 **1 个本体材质**；多材质会多 draw call，非必要不用。

### 5.6 物理链 rig（挂饰为什么会摆）

`BagCharmController` 不是“装饰脚本”，而是两骨物理链 [实证 `dump.cs:238295`]：

| 参数/节点 | 值 | 作用 |
|---|---|---|
| `inertiaStrength` | **2.0** | 惯性强度 |
| `latency` | **0.25** | 跟随延迟（0–1） |
| `_maxDirectionY` | **−0.01** | 方向 Y 下限（防止链翻到上方） |
| `BagCharmRing`（rootBone） | 局部 0 | 环/根 |
| `BagCharmChain_FirstBone` | 局部 **−5.749 mm**（Y） | 第一段链 |
| `BagCharm_FirstBoneBind` | 局部 **−10.196 mm**（Y） | 绑定偏移 |
| `BagCharm_SecondBone` | 局部 **−20.557 mm**（Y） | 第二段/挂饰 |

[实证：`character_assets_.bundle` 内两个 `BagCharmController`（男/女），参数一致；Transform 层级 `Player_Man → BagCharmController → BagCharmRing / Chain_FirstBone / SecondBone`，`FirstBoneBind` 是 `FirstBone` 的子节点。]

> **制作含义**：挂饰本体不需要自己做摆动动画；它挂在第二根骨骼上，由脚本用惯性跟随。建模时只要保证 **顶部挂环在原点、重心在 −Y**，摆动看起来就自然。

### 5.7 挂饰的 LODGroup

挂饰有**独立 LODGroup**，与角色/背包分开：

| 项 | 值 |
|---|---|
| LODGroup size | **0.090 m** |
| LOD 阈值（screen relative height） | **0.04 / 0.02 / 0.005** |
| LOD 数 | 3（每级 3 个 renderer：本体 + 环 + 链） |

[实证：`_keychain` 的 `LODGroup` typetree；`m_LODs` 3 级。]

> **含义**：挂饰只有 9 cm 大，所以 LOD 切换比角色激进得多：屏幕高度 4% 就用 LOD1，2% 用 LOD2，0.5% 直接剔除。**LOD2 可以做得非常低**（10–208 tri），因为几乎看不清。

### 5.8 图标与包体

| 项 | 挂饰 |
|---|---|
| Sprite | **256×256**，PPU 100 |
| 图集 | `KeychainsSpriteAtlas_4K`，**1024×1024**，BC3，无 mip |
| 包体 | 15 个挂饰 + 共享环/链共 **1.82 MB**；按 16 条算 ≈**116 KB/条**，按 15 个有效挂饰算 ≈**124 KB/个** |
| 贴图/个（未压缩） | ≈142 KB + 共享链 43 KB |

### 5.9 挂饰交付清单

1. **3 个 LOD 网格**（`BagCharm{NN}_lod0..2`）
2. **1 个本体材质**（或玻璃材质）
3. **3 张贴图**（256/256/128）
4. **1 个图标** 256²
5. **`CharacterKeychainContent` SO**（`Materials/ChainMaterial/Lods`）
6. **ViewDescription 一行**（id / 稀有度 / 名字 key / content GUID / icon GUID）
7. **可选链材质覆盖**（金/银）
8. **验收记录**（面数、尺寸、LODGroup、包体、摆动目检）

---

## 6. 验收 checklist（可直接贴给外包/TA）

### 6.1 背包

- [ ] 5 个 LOD，命名 `bag{NN}_lod0..4`，单 SubMesh、单材质槽
- [ ] LOD0 三角 ≤ **6,300**、顶点 ≤ **5,300**
- [ ] LOD1 ≤ **3,950** tri（目标 68%）；LOD2 ≤ **1,950** tri（目标 37%）；LOD3 ≤ **1,250** tri（目标 11%）；LOD4 ≤ **280** tri（目标 4%）
- [ ] 宽 44–57 cm、高 27–35 cm、厚 17–27 cm
- [ ] 原点在背部接触点；包围盒中心相对原点 |X|≤3 cm、Y=+0.6..+6.9 cm、Z=−4..+3 cm
- [ ] 大面在 X-Y，厚度沿 Z，提手/顶部朝 +Y
- [ ] 法线/切线已导入，UV0 覆盖所有可见面
- [ ] BaseMap 1024² BC1 sRGB；Normal 1024² BC5 线性；MSA 512² BC1 线性
- [ ] 三张图 mip 全开、Bilinear、Aniso 1、Repeat
- [ ] 材质 `Kefir/Kefir_Character_Misc`、Opaque、Queue 2000、无关键字、`_AlphaClipping=0`
- [ ] 包体与绑带使用同一材质（或明确说明为何拆开）
- [ ] 男/女图标各 256²，命名正确
- [ ] 单皮肤 bundle ≤ 2.2 MB
- [ ] 异型包：外接盒 ≤60×46×37 cm（安全）或 ≤70×51×42 cm（评审）；前表面 Z ≤ +12 cm；上沿 ≤+27、下沿 ≥−19
- [ ] 游戏内：肩带不穿模、包体不悬空、LOD 切换无明显跳变、挂饰锚点在包体表面合理位置

### 6.2 挂饰

- [ ] 3 个 LOD，命名 `BagCharm{NN}_lod0..2`，单 SubMesh、单材质槽
- [ ] LOD0 三角 ≤ **1,200**；LOD1 ≤ **600** tri（目标 52%）；LOD2 ≤ **220** tri（目标 10%）
- [ ] 最大边 ≤ 11 cm（本体），环/链用共享网格
- [ ] 原点在吊环顶点，主体向 −Y；包围盒中心 Y 在 −1.6..−4.3 cm
- [ ] BaseMap 256² BC1 sRGB；Normal 256² BC5；MSA 128² BC1
- [ ] 玻璃件用 `Kefir_Character_FaceMask_Glass`，只给 BaseMap+Normal
- [ ] 链材质为 `BagCharm_Chain` 或 `_Gold`（或明确覆盖）
- [ ] 图标 256²，图集 1024×1024
- [ ] LODGroup size 0.09 m、阈值 0.04/0.02/0.005
- [ ] 游戏内：挂在包上不穿模、摆动不穿身、LOD 切换无明显跳变

---

## 7. 如果复刻这套系统（给 TA/主程的建议）

1. **把“包体”和“绑带”拆成两个资产域**：包体归背包，绑带归服装；背包只给绑带材质 + 挂点预设。这样一套包能适配所有服装，服装也不用为每个包做兼容。
2. **挂点用“预设库”而不是“每包一根骨骼”**：30 个角色空间的绑带预设 + 每包 offset/euler，足够覆盖 18 套包；新增包优先选预设，避免改预制体。
3. **挂饰用“本体 + 共享环/链 + 两骨物理”**：环/链只做一次，挂饰只做本体；物理参数（inertia 2.0 / latency 0.25）全皮肤统一，手感一致。
4. **LOD 阈值按类别分开**：角色/背包 35/14/8/4%，挂饰 4/2/0.5%；不要给 9 cm 的小物件用角色的阈值。
5. **贴图预算按“BaseMap 1024 / Normal 1024 / MSA 512”起步**，小包（<45 cm）可降到 BaseMap 512；挂饰固定 256/256/128。
6. **图标统一 256²、男/女分图集**；渲染相机/光照/背景透明规则写进美术规范，否则 18 张风格会飘。
7. **配置驱动**：每套皮肤一行 ViewDescription（id/稀有度/名字/挂点/offset/图标），不要把位置写死在预制体里；这样运营加皮肤不用改包。

---

## 8. 证据附录

### 8.1 关键类与行号（`out\il2cpp\dump.cs`）

| 类 | 行号 | 用途 |
|---|---|---|
| `CharacterBagDescription` | 113,794 | 背包 ID/价格/可用性 |
| `CharacterKeychainDescription` | 114,194 | 挂饰 ID/价格/可用性 |
| `CharacterBagDescriptions` | 49,720 | 46 个背包枚举 |
| `CharacterKeychainDescriptions` | 52,431 | 51 个挂饰枚举 |
| `CharacterBagViewDescription` | 490,402 | 每套背包的配置行（挂点/offset/图标） |
| `CharacterKeychainViewDescription` | 493,397 | 每套挂饰的配置行 |
| `CharacterBagsViewDescription` | 490,328 | 背包 View 列表 |
| `CharacterKeychainsViewDescription` | 493,303 | 挂饰 View 列表 |
| `CharacterBagContent` | 494,997 | 背包内容 SO |
| `CharacterKeychainContent` | 495,077 | 挂饰内容 SO |
| `CharacterKeychainMeshesContent` | 495,092 | 共享环/链 SO |
| `CharacterCustomizationView` | 485,261 | 角色预制体上的装配组件 |
| `CharacterCustomizationViewModel` | 485,478 | 运行时装配参数 |
| `BagCharmController` | 238,295 | 挂饰两骨物理 |
| `BagStrapRigControlView` | 484,880 | 绑带挂点 StateGroup |

### 8.2 资源路径（相对 `ROB RUN_Data\StreamingAssets\aa\StandaloneWindows64\`）

| 资源 | 文件 |
|---|---|
| 全局配置 | `scriptableobjects_assets_all.bundle` |
| 背包内容（示例） | `character-separeted_assets_assets_scriptableobjects_skincenter_customizercontent_characterbagsviewdescription_bag_12_type_1_paint_1.asset.bundle` |
| 挂饰内容 | `character-separeted_assets_customizercontent_characterkeychainsviewdescription.bundle` |
| 基础网格/绑带/链材质 | `shared-characters_assets_all.bundle` |
| 角色预制体 | `character_assets_.bundle` |
| 着色器 | `shaders_assets_all.bundle` |
| 背包图标（男/女） | `ui-skincenter-icons_assets_bag.bundle` / `_fbag.bundle` |
| 挂饰图标 | `ui-skincenter-icons_assets_keychain.bundle` |
| 背包图集 | `ui-spriteatlas_assets_bagsspriteatlas_{4k,hd,qhd}.bundle` / `fbagsspriteatlas_*` |
| 挂饰图集 | `ui-spriteatlas_assets_keychainsspriteatlas_{4k,hd,qhd}.bundle` |

### 8.3 已生成的数据文件

| 文件 | 内容 |
|---|---|
| `out\rea_bags.json` | 18 套背包：配置行 + 材质 + 贴图 + 5 级 LOD 统计 |
| `out\rea_keychains.json` | 16 条挂饰：配置行 + 材质 + 3 级 LOD 统计 |
| `out\rea_bags.csv` | 背包逐 LOD 明细（Excel 可直接开） |
| `out\rea_keychains.csv` | 挂饰逐 LOD 明细 |
| `out\rea_strap_presets.json` | 30 个绑带预设的完整位置/欧拉/缩放 |
| `out\rea_prefab_spec.json` | 预制体 LODGroup、挂点、物理链参数 |
| `out\rea_icons.json` | 图标 Sprite / 图集纹理规格 |
| `out\rea_bag_keychain_spec.png` | 规格示意图（本报告头图） |
| `out\rea_bag_size_envelope.png` | 异型包尺寸包络图（§4.11） |
| `out\rea_bag_envelopes.json` | 18 套包相对 `bag_jnt` 的占用盒 + Tier 1/2 建议值 |
| `out\rea_bag_cameras.json` | 背包/挂饰预览相机的 FOV、位置、镜头参数 |

### 8.4 逐套数据表

#### 8.4.1 背包（18 套）

| ID | 名称 | 稀有度 | LOD0 顶点/三角 | LOD1 三角 | LOD2 三角 | LOD3 三角 | LOD4 三角 | 尺寸 cm (X×Y×Z) | 包体 KB |
|---|---|---|---|---|---|---|---|---|---|
| `bag_1_type_1_paint_1` | Classic Sporty | 1 | 2147/2384 | 1690 | 1280 | 457 | 98 | 57×30×23 | 2* |
| `bag_7_type_1_paint_1` | Orange Sporty | 2 | 3160/2345 | 1608 | 998 | 266 | 266 | 52×33×22 | 1658 |
| `bag_7_type_1_paint_2` | Tactics Sporty | 2 | 3160/2345 | 1608 | 998 | 266 | 102 | 52×33×22 | 1685 |
| `bag_7_type_1_paint_3` | Edges Sporty | 2 | 3160/2345 | 1608 | 998 | 266 | 102 | 52×33×22 | 1830 |
| `bag_9_type_1_paint_1` | Crocodile Premium | 4 | 3507/2802 | 1473 | 297 | 74 | 74 | 51×35×24 | 2013 |
| `bag_12_type_1_paint_1` | Lady Urban | 5 | 3687/2500 | 1630 | 572 | 134 | 134 | 44×27×17 | 1629 |
| `bag_13_type_1_paint_1` | Red Demon | 5 | 5263/4144 | 3134 | 1293 | 233 | 233 | 51×32×24 | 2018 |
| `bag_13_type_2_paint_1` | Brown Demon | 5 | 3727/4096 | 3154 | 1331 | 1199 | 229 | 51×32×24 | 1944 |
| `bag_14_type_1_paint_1` | Black Urban | 4 | 3456/2462 | 1706 | 640 | 178 | 178 | 53×30×24 | 1557 |
| `bag_15_type_1_paint_1` | DANGER Chemical | 4 | 3857/2746 | 1678 | 336 | 76 | 76 | 49×34×27 | 1614 |
| `bag_15_type_1_paint_2` | MATRIX Chemical | 4 | 3857/2746 | 1678 | 336 | 76 | 76 | 49×34×27 | 1648 |
| `bag_18_type_1_paint_1` | Independence | 4 | 2473/2816 | 1891 | 1181 | 314 | 84 | 57×32×25 | 1768 |
| `bag_18_type_1_paint_2` | Red Hill | 4 | 2473/2816 | 1891 | 1181 | 314 | 84 | 57×32×25 | 1674 |
| `bag_21_type_1_paint_1` | Duffel | 4 | 1916/2626 | 1900 | 1166 | 318 | 90 | 51×35×24 | 1943 |
| `bag_23_type_1_paint_1` | Leopard | 5 | 1541/2416 | 1624 | 1037 | 473 | 72 | 50×31×26 | 1917 |
| `bag_26_type_1_paint_1` | Klain | 4 | 1470/1806 | 1040 | 552 | 120 | 120 | 45×33×20 | 1636 |
| `bag_32_type_1_paint_1` | Extreme | 5 | 5232/6268 | 3927 | 1900 | 463 | 102 | 54×31×24 | 2195 |
| `bag_33_type_1_paint_1` | Fluffy Street | 5 | 1949/2888 | 2158 | 1228 | 641 | 134 | 53×32×20 | 1867 |

> `*` bag_1 的 bundle 只有 1.8 KB：它引用 `shared-characters` 里的 bag01 网格与默认材质，贴图在共享包里；不要把它当成“正常单皮肤包体预算”。

#### 8.4.2 背包装配参数（18 套）

| ID | `StrapBoneId` | `BagPositionOffset` cm | `BagEulerAngles` ° | `KeychainPositionOffset` cm |
|---|---|---|---|---|
| `bag_1_type_1_paint_1` | 0 | 0.0, 0.0, −3.2 | −8.00, 0.00, 0.00 | 23.5, −6.0, −7.5 |
| `bag_7_type_1_paint_1` | 6 | 0.0, 0.0, −1.9 | −4.00, 0.00, 0.00 | 22.4, −12.6, −7.2 |
| `bag_7_type_1_paint_2` | 6 | 0.0, 0.0, −1.9 | −4.00, 0.00, 0.00 | 22.4, −12.6, −7.2 |
| `bag_7_type_1_paint_3` | 6 | 0.0, 0.0, −1.9 | −4.00, 0.00, 0.00 | 22.4, −12.6, −7.2 |
| `bag_9_type_1_paint_1` | 8 | 0.0, 0.0, −2.1 | −4.00, 0.00, 0.00 | 23.6, −10.8, −8.9 |
| `bag_12_type_1_paint_1` | 11 | 0.0, 0.0, −1.2 | −8.00, 0.00, 0.00 | 21.3, −6.5, −4.2 |
| `bag_13_type_1_paint_1` | 12 | 0.0, 0.0, 0.0 | −5.00, 0.00, 0.00 | 24.2, −9.2, −6.0 |
| `bag_13_type_2_paint_1` | 13 | 0.0, 0.0, 0.0 | −5.00, 0.00, 0.00 | 24.2, −9.2, −6.0 |
| `bag_14_type_1_paint_1` | 14 | 0.0, 0.0, −2.6 | −7.00, 0.00, 0.00 | 23.4, −9.3, −9.3 |
| `bag_15_type_1_paint_1` | 15 | 0.0, 0.0, −4.9 | −8.00, 0.00, 0.00 | 18.3, −11.8, −11.7 |
| `bag_15_type_1_paint_2` | 15 | 0.0, 0.0, −4.9 | −8.00, 0.00, 0.00 | 18.3, −11.8, −11.7 |
| `bag_18_type_1_paint_1` | 18 | 0.0, 0.0, −2.7 | −6.00, 0.00, 0.00 | 27.5, −9.0, −9.2 |
| `bag_18_type_1_paint_2` | 18 | 0.0, 0.0, −2.7 | −6.00, 0.00, 0.00 | 27.5, −9.0, −9.2 |
| `bag_21_type_1_paint_1` | 21 | −2.4, 0.1, −5.7 | −2.84, 1.26, −0.56 | 24.8, −8.7, −5.5 |
| `bag_23_type_1_paint_1` | 23 | 0.0, 0.0, −1.7 | −8.00, 0.00, 0.00 | 24.0, −8.0, −8.0 |
| `bag_26_type_1_paint_1` | 26 | 0.0, 0.0, −3.5 | −7.00, 0.00, 0.00 | 20.5, −13.4, −7.3 |
| `bag_32_type_1_paint_1` | 29 | 0.0, 0.0, −3.5 | −17.00, 2.00, 0.00 | 25.0, −12.0, −8.0 |
| `bag_33_type_1_paint_1` | 10 | 0.0, 0.0, −5.0 | −9.00, 0.00, 0.00 | 24.4, −11.3, +6.6 |

#### 8.4.3 挂饰（15 套 + 空）

| ID | 名称 | 稀有度 | LOD0 顶点/三角 | LOD1 三角 | LOD2 三角 | 最大边 cm |
|---|---|---|---|---|---|---|
| `no_keychain` | — | 0 | — | — | — | — |
| `keychain_4_paint_1` | RIP | 2 | 189/226 | 100 | 44 | 5.5 |
| `keychain_15_paint_1` | Like | 2 | 241/308 | 152 | 10 | 4.7 |
| `keychain_16_paint_1` | Peace | 2 | 353/416 | 138 | 39 | 6.4 |
| `keychain_17_paint_1` | Heart | 2 | 185/208 | 112 | 17 | 5.1 |
| `keychain_19_paint_1` | Alien | 2 | 281/268 | 124 | 21 | 5.6 |
| `keychain_25_paint_1` | Candy | 4 | 421/358 | 108 | 20 | 6.5 |
| `keychain_29_paint_1` | Brass Knuckles | 5 | 731/748 | 234 | 35 | 6.5 |
| `keychain_39_paint_1` | Flask | 4 | 792/860 | 587 | 164 | 8.3 |
| `keychain_42_paint_1` | Bullet | 4 | 258/358 | 178 | 76 | 7.0 |
| `keychain_45_paint_1` | Exhibit | 4 | 589/578 | 286 | 78 | 9.8 |
| `keychain_46_paint_1` | Meat Grinder | 4 | 1054/1168 | 584 | 208 | 9.6 |
| `keychain_47_paint_1` | Canister | 4 | 654/777 | 309 | 84 | 8.2 |
| `keychain_48_paint_1` | Cellphone | 4 | 359/446 | 270 | 34 | 10.4 |
| `keychain_49_paint_1` | Whistle | 4 | 780/1098 | 496 | 113 | 11.0 |
| `keychain_52_paint_1` | Little Paw | 4 | 474/802 | 310 | 112 | 4.3 |

#### 8.4.4 共享环/链

| 网格 | LOD | 顶点 | 三角 | 尺寸 cm (X×Y×Z) |
|---|---|---|---|---|
| Ring | 0 / 1 / 2 | 176 / 80 / 28 | 160 / 64 / 20 | 1.28×1.39×0.90 |
| Chain | 0 / 1 / 2 | 218 / 124 / 26 | 328 / 140 / 20 | 0.44×1.60×0.45 |

---

## 9. Unknown / 待验证清单

| # | 未知项 | 影响 | 验证方法 |
|---|---|---|---|
| U1 | `_MSA` 的 R/G/B/A 通道顺序 | 画错金属/光滑/AO | 反汇编 `Kefir_Character_Misc` 的 fragment，或在 Unity 里用纯色通道测试 |
| U2 | `KeychainPositionOffset` 是“加到默认锚点”还是“直接替换” | 吊坠位置偏 | 在 SkinCenter 改一行 offset，抓 `Transform.localPosition` |
| U3 | 绑带网格的 UV 是否固定在贴图某个区域 | 换包时绑带采样错位 | 导出 `m_strap01` 的 UV0，与包体 BaseMap 对照 |
| U4 | 背包网格第二套 UV / 顶点色的用途 | 可能浪费通道或漏做 AO | 解码 `m_Channels` 语义 + shader 反汇编 |
| U5 | 贴图源文件分辨率与 DCC 导出设置 | 无法确定“先做多大” | 问 TA / 看 Unity 工程 `ArtSource` |
| U6 | 图标渲染的相机、光照、背景规则 | 18 张风格不一致 | 看 UI 图集原图 + 渲染脚本 |
| U7 | 其他平台（主机/移动）的贴图格式 | 可能是 ASTC/BC7 | 看对应平台 build 的 bundle |
| U8 | 46/51 个配置 ID 中未上线部分的计划 | 内容排期 | 看运营/服务端配置 |
| U9 | 包体是否有碰撞体/物理 | 可能影响拾取/穿模 | 检查预制体 Collider 组件（当前未观察到） |
| U10 | `StrapBoneId` 是否还有“骨骼绑定”的第二重含义 | 可能影响蒙皮 | 反汇编 `BagStrapRigControlView.SetBoneId` 与 SMR 绑定 |
| U11 | 绑带材质是否在运行时被替换为独立实例 | 影响合批/材质数 | 抓 `CharacterCustomizationView._strapMaterialInstance` |
| U12 | 挂饰链材质的金属/光滑参数 | 金银色差 | 读 `BagCharm_Chain` / `_Gold` 的 `_MSA` 与 floats |
| U13 | 背包预览相机的实际取景中心/距离（§4.11.4 按预览台原点估算） | 大包可能被裁 | 在 SkinCenter 截图反推，或读场景相机 Follow/LookAt |

---

## 10. 一句话总结

**背包**：做 5 级 LOD 的刚性包体，原点放在背部接触点，贴图 1024/1024/512（BC1/BC5/BC1），材质用 `Kefir_Character_Misc` 不透明，绑带交给服装、只选 30 个预设之一并调 offset；**挂饰**：做 3 级 LOD 的刚性小物件，原点在吊环顶点，贴图 256/256/128，环/链用共享网格，挂到包体的 `KeychainPositionOffset` 上，由两骨物理链自然摆动。

按这套规范做，单套背包落在 **1.5–2.2 MB / 1.8k–6.3k tri**，单条挂饰落在 **≈116–124 KB / 0.2k–1.2k tri**，与 ROB RUN 当前 18 套背包、15 套挂饰的实测分布一致。
