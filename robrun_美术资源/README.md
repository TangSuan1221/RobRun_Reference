# ROB RUN 基地系美术资源库（官方公开资源）

> 来源：**robrun.info**（ROB RUN 官方 Wiki，公开可访问）｜抓取日期见下｜共 **108 个资源文件 / 约 2.7 MB**
> 用途：给策划/美术**查图、定风格、估工作量**用的参考库，不是可直接商用的成品素材。

---

## ⚠️ 先说清楚一件事：网上能找到的是「图标」，不是「3D 模型」

我把能公开下载的全下了，但必须明确边界，免得你按这个库去派 3D 建模的活：

| 类别 | 网上可取 | 实际情况 |
|---|---|---|
| 建筑/物件的**官方图标** | ✅ 全都有 | 本库主体，约 230×180 的 webp |
| 世界地图的**全彩原图** | ✅ 有 | 4096×3355 高清 PNG，美术参考价值高 |
| 聚落地标的**地图小图标** | ✅ 有 | 52×52 白色线条透明底 |
| **3D 模型 / 贴图 / 材质** | ❌ 没有 | 只在游戏客户端 bundle 里，见文末 |

**关键认知**：本库里建筑类图标是「**蓝图 + 实景照片**」卡片风格——一张卷起的蓝色图纸压着一张该建筑在游戏内的实拍照。所以它虽然不能当 3D 参考的正视图，但**能看清建筑长什么样**，足够定案「铁皮棚 / 木屋 / 混凝土」的材质方向。

---

## 目录结构

| 文件夹 | 文件数 | 内容 | 形态 |
|---|---|---|---|
| `01_主屋` | 3 | Trailer 拖车房 / Small House 小屋 / Mansion 豪宅 | 蓝图卡片 228×198 |
| `02_围墙` | 4 | Farm Fence / Mesh Fence / Metal Fence / Concrete Fence | 蓝图卡片 |
| `03_附属建筑` | 9 | 车库×2、举升机、直升机坪、仓库、工坊、化学实验室、种植房、矿场 | 蓝图卡片 |
| `04_储物` | 6 | 保险箱×3（Small/Medium/Large Safe）+ 床头柜×3（Nightstand） | 道具图标 |
| `05_货架` | 6 | 开放货架×3（Rack）+ 安保柜×3（Security Cabinet） | 道具图标 |
| `06_工作台` | 13 | 开箱台、实验台、走私台、合成台×3、种植床、工业冷柜×3、矿机、收藏台、急救柜 | 道具图标 |
| `07_工作台升级件` | 29 | 台钳、圆锯、等离子切割机、点钞机×3、紫外灯、水泵、风扇、蒸发器、制冷剂、引擎、温度计、转换器、标签打印机、工具箱、收藏升级×3、显卡×2（含损坏态）、矿机散热/加速 | 小道具图标 |
| `08_防御系统` | 9 | 防御模块×3（普通/史诗/传奇 Electronic Fuse）、解码器×3、警报器×3（个人/区域/帮派） | 小道具图标 |
| `09_产权与钥匙` | 4 | 地块产权×3、聚落产权×3、驱逐权、万能钥匙 | 凭证类图标 |
| `10_聚落地标` | 7 | 实验室、蓄水池、兵工厂、装备厂、地堡、废弃检查站、黑市 | **52×52 白色线条图** |
| `11_世界地图原图` | 2 | `city-map-original.png`（4096×3355 全彩地图）、`hub-floorplan.png` | 高清原图 |
| `11_世界地图原图/城镇建筑` | 16 | 银行、警察局、博物馆、酒店×2、珠宝店、武器店、装备店、药店、电子店、便利店、咖啡馆、加油站、脱衣舞俱乐部、交易点、小屋 | **160×136 黑白等距图标** |
| **`00_索引.csv`** | — | 全部 108 条：分类 / 文件名 / 内容 id / 中文名 / 英文名 / 类型 / 字节 / 来源 URL | **UTF-8 BOM，Excel 双击直接开** |

---

## 怎么用这个库

1. **查某个建筑长什么样** → 按文件夹进，或直接开 `00_索引.csv` 搜中文名。
2. **看整体风格基调** → 先看 `11_世界地图原图\city-map-original.png`（唯一的高清全彩图），再翻 `01`–`03` 的蓝图卡片。
3. **派外包** → 直接从 `00_索引.csv` 里把文件名列粘出去，文件名就是游戏内的内容 id，美术交付时用同名不会错。
4. **做 UI 布局** → `10_聚落地标` 的 52×52 白色图就是游戏里地图上真实用的图标规格；`11/城镇建筑` 的黑白等距图是地图城镇的规格。

---

## 顺带纠正了三处，原清单已同步更新

抓官方资源的过程里，有几条原文档的推断被证实或被推翻，已回填到 `基地相关美术资产清单.md`：

1. **主屋 id 是 `home_1/2/3`，不是 `home_0/1/2`**
   注册表里的属性名是 `Home0/Home1/Home2`（C# 0 基），但**资源与网页 id 是 1 基**：`home_1`=Trailer、`home_2`=Small House、`home_3`=Mansion。围墙同理：`CompoundWall0–3` ↔ 文件 `wall_1`–`wall_4`。
   → 这条同时**证实**了原清单里「`storage_1` 对应 Small」的推断是对的：`storage_1`=Small Safe、`storage_4`=Small Nightstand、`storage_5`=Medium Nightstand、`storage_6`=Large Nightstand。

2. **聚落地标只有 7 个，`crypto_1` Power Line 在地图上不存在**
   地图脚本里写死的 `REALM_BUILDINGS` 只有 7 条；`/shared/realm/crypto_1.png` 实测 **404**。所以第 8 种 Power Line 是客户端注册表里有、地图层未实装的条目 → 原清单缺口 #1 关闭，美术**不用为它做地图图标**。

3. **7 个地标的官方加成文案已拿到原文**（见下）。

### 官方地标文案（逐字，直接可用）

| 地标 | 官方英文 | 官方游戏内文案 |
|---|---|---|
| `lab_1` Laboratory | The whole cooking cycle is 20% faster: production, freezer and lab bench | Accelerates the entire cooking cycle |
| `farm_1` Reservoir | +50% chance of an extra harvest from a garden bed | Chance of an additional harvest |
| `weapon_discount_1` Arms Factory | 15% off all weapons at vendors | Discount on all weapons |
| `equipment_discount_1` Gear Factory | 10% off all equipment at vendors | Discount on all equipment |
| `defense_points` Bunker | +3 defense points for the house, outbuildings and fence at your base | Increased level of protection for structures at bases |
| `block_station` Abandoned Checkpoint | The settlement gets a different map: the area is surrounded by a checkpoint | The area is surrounded by a checkpoint |
| `improved_alcohol_cargo_exchange` Black Market | Repacking Contraband Cargo at the Contraband Workbench pays more | More profitable contraband repacking |

---

## 3D 模型从哪来（本库没有的部分）

3D 网格、贴图、材质**不在任何公开网站上**，只在游戏客户端的 AssetBundle 里。你本地那份逆向工程里已经定位到了：

| Bundle | 体积 | 内含 |
|---|---|---|
| `location-settlement-data_assets_all.bundle` | 122.8 MB | Mesh 1015 / Material 241 / MeshRenderer 7887，含 `PlotContainerView`×18、`PlotDefenseBlockView`×13、`CargoSlotView`×18、`DoorEntityView`×38 |
| `location-settlement2-data_assets_all.bundle` | ~15.9 MB | 第二聚落包 |
| `shared-environment-plot_assets_all.bundle` | — | `PlotDecals_01.mat`、`BuildingDecals`、`Environment/Plot` |

要出 3D 参考图，需要用 AssetStudio / AssetRipper 解开 BUNDLE 导出网格与贴图——这件事随时可以做，说一声就开。

---

## 取数记录（可复核）

- 物品清单：`https://robrun.info/en/items/`（`Base and Plot` 组 82 项，侧栏标 83）
- 地标图标：`https://robrun.info/shared/realm/{id}.png`
- 世界地图数据：`https://robrun.info/en/map/data.js`（933 KB，含全部聚落坐标与归属）
- 地标定义：`https://robrun.info/en/map/app.js` 中 `REALM_BUILDINGS` 常量
- 城镇建筑图标：`https://robrun.info/map/assets/buildings/{name}.webp`

> 抓取工具说明：`curl` 与 PowerShell 的 `Invoke-WebRequest` 在本机因 schannel 凭证问题（`SEC_E_NO_CREDENTIALS`）无法建立 TLS，改用 Node 24 内置 `fetch`（自带 OpenSSL）完成全部下载，可复现。
