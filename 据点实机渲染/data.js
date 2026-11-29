window.RR_DATA = {
 "generated": "ROB RUN Addressables (Steam) -> UnityPy -> GLB",
 "stats": {
  "count": 41,
  "bytes": 150499800,
  "tris": 814684,
  "textures": 164
 },
 "groups": [
  {
   "key": "MainBuilding",
   "label": "主屋 / 地块",
   "items": [
    "Home2",
    "Home1",
    "Home0"
   ]
  },
  {
   "key": "CompoundWall",
   "label": "围墙",
   "items": [
    "CompoundWall3",
    "CompoundWall2",
    "CompoundWall1",
    "CompoundWall0",
    "CompoundWall4"
   ]
  },
  {
   "key": "Outbuilding",
   "label": "附属建筑",
   "items": [
    "NarcoFarm1",
    "CarGarage1",
    "HelicopterGarage0",
    "CryptoFarm1",
    "MethLab1",
    "Workshop1",
    "Storage1",
    "CarGarage0",
    "CarLift"
   ]
  },
  {
   "key": "Workbench",
   "label": "工作台 / 种植",
   "items": [
    "CargoProductionWorkbench3",
    "CargoProductionWorkbench2",
    "CargoProductionWorkbench1",
    "GardenBed",
    "LabTable1",
    "CollectionTable2",
    "Workbench2",
    "Workbench1",
    "LabFreezer3",
    "LabFreezer2",
    "LabFreezer1"
   ]
  },
  {
   "key": "Storage",
   "label": "储物",
   "items": [
    "StorageBig",
    "OpenedStorageSmall",
    "OpenedStorageMedium",
    "OpenedStorageBig",
    "StorageMedium",
    "StorageSmall"
   ]
  },
  {
   "key": "Shelving",
   "label": "货架",
   "items": [
    "ClosedShelvingBig",
    "ShelvingBig",
    "ClosedShelvingMedium",
    "ShelvingMedium",
    "ClosedShelvingSmall",
    "ShelvingSmall"
   ]
  },
  {
   "key": "Furniture",
   "label": "室内设施",
   "items": [
    "FirstAidCabinet0"
   ]
  }
 ],
 "assets": [
  {
   "id": "Home2",
   "cn": "Mansion 豪宅",
   "en": "Mansion",
   "kind": "MainBuilding",
   "icon": "icons/home_3.webp",
   "iconCn": "Mansion 豪宅",
   "file": "models/Home2.glb",
   "bytes": 26720464,
   "tris": 132275,
   "verts": 184881,
   "meshes": 245,
   "materials": 113,
   "textures": 80,
   "size": [
    93.934,
    31.573,
    61.238
   ],
   "bbox": {
    "min": [
     -49.12494197439213,
     -4.995527738754594,
     -29.77560880614673
    ],
    "max": [
     44.808981231543264,
     26.577252582746997,
     31.46254830482771
    ],
    "size": [
     93.9339232059354,
     31.57278032150159,
     61.23815711097444
    ]
   },
   "slot": "MainBuildingSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.MainBuildingSlot ×1",
   "capacity": "",
   "note": "注意：同上，整块高级地块预制体。"
  },
  {
   "id": "Home1",
   "cn": "Small House 小屋",
   "en": "Small House",
   "kind": "MainBuilding",
   "icon": "icons/home_2.webp",
   "iconCn": "Small House 小屋",
   "file": "models/Home1.glb",
   "bytes": 26991440,
   "tris": 221095,
   "verts": 285009,
   "meshes": 867,
   "materials": 208,
   "textures": 164,
   "size": [
    79.808,
    9.244,
    55.333
   ],
   "bbox": {
    "min": [
     -41.312255859375,
     -0.6170324978583551,
     -27.481201171875
    ],
    "max": [
     38.49609375,
     8.62664794921875,
     27.85205078125
    ],
    "size": [
     79.808349609375,
     9.243680447077105,
     55.333251953125
    ]
   },
   "slot": "MainBuildingSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.MainBuildingSlot ×1",
   "capacity": "",
   "note": "注意：该预制体包含整块地块（主屋＋围墙＋院落），所以包围盒是 ~80×55 m 的地块尺度，不是单栋房子。"
  },
  {
   "id": "Home0",
   "cn": "Trailer 拖车房",
   "en": "Trailer",
   "kind": "MainBuilding",
   "icon": "icons/home_1.webp",
   "iconCn": "Trailer 拖车房（初始）",
   "file": "models/Home0.glb",
   "bytes": 16438960,
   "tris": 105675,
   "verts": 123429,
   "meshes": 376,
   "materials": 144,
   "textures": 107,
   "size": [
    13.478,
    6.515,
    25.731
   ],
   "bbox": {
    "min": [
     7.462399613603196,
     -0.5498264463608971,
     -14.50566120748319
    ],
    "max": [
     20.940054070794897,
     5.96555193543076,
     11.225455128256074
    ],
    "size": [
     13.4776544571917,
     6.515378381791657,
     25.731116335739266
    ]
   },
   "slot": "MainBuildingSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.MainBuildingSlot ×1",
   "capacity": "",
   "note": "Trailer 预制体自带雨棚/露台与院落杂物；蓝色墙板上的白/红/黄条纹来自 Trailer_WallMetal 贴图，不是渲染错误。"
  },
  {
   "id": "CompoundWall3",
   "cn": "Concrete Fence 混凝土墙",
   "en": "Concrete Fence",
   "kind": "CompoundWall",
   "icon": "icons/wall_4.webp",
   "iconCn": "Concrete Fence 混凝土墙",
   "file": "models/CompoundWall3.glb",
   "bytes": 10644804,
   "tris": 55575,
   "verts": 82573,
   "meshes": 196,
   "materials": 14,
   "textures": 13,
   "size": [
    80.717,
    5.568,
    52.703
   ],
   "bbox": {
    "min": [
     -42.365126042468795,
     -0.12628841400146484,
     -26.341360628651618
    ],
    "max": [
     38.351925501846864,
     5.44195556640625,
     26.36158829089032
    ],
    "size": [
     80.71705154431567,
     5.568243980407715,
     52.70294891954194
    ]
   },
   "slot": "CompoundWallSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.CompoundWallSlot ×1",
   "capacity": "",
   "note": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。"
  },
  {
   "id": "CompoundWall2",
   "cn": "Metal Fence 金属栅栏",
   "en": "Metal Fence",
   "kind": "CompoundWall",
   "icon": "icons/wall_3.webp",
   "iconCn": "Metal Fence 金属栅栏",
   "file": "models/CompoundWall2.glb",
   "bytes": 1738356,
   "tris": 8233,
   "verts": 12240,
   "meshes": 69,
   "materials": 11,
   "textures": 10,
   "size": [
    80.625,
    3.367,
    52.59
   ],
   "bbox": {
    "min": [
     -42.33000037912753,
     -3.754239785900785e-08,
     -26.29503696512677
    ],
    "max": [
     38.29503034993723,
     3.366997003555298,
     26.295132582453597
    ],
    "size": [
     80.62503072906476,
     3.366997041097696,
     52.590169547580366
    ]
   },
   "slot": "CompoundWallSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.CompoundWallSlot ×1",
   "capacity": "",
   "note": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。"
  },
  {
   "id": "CompoundWall1",
   "cn": "Mesh Fence 铁丝网",
   "en": "Mesh Fence",
   "kind": "CompoundWall",
   "icon": "icons/wall_2.webp",
   "iconCn": "Mesh Fence 铁丝网",
   "file": "models/CompoundWall1.glb",
   "bytes": 3402508,
   "tris": 27904,
   "verts": 32105,
   "meshes": 82,
   "materials": 11,
   "textures": 9,
   "size": [
    80.511,
    3.789,
    52.585
   ],
   "bbox": {
    "min": [
     -42.275639837912635,
     -1.0901705524249001,
     -26.350050269050254
    ],
    "max": [
     38.235068759081685,
     2.6987844072282314,
     26.235067516565323
    ],
    "size": [
     80.51070859699432,
     3.7889549596531316,
     52.58511778561558
    ]
   },
   "slot": "CompoundWallSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.CompoundWallSlot ×1",
   "capacity": "",
   "note": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。"
  },
  {
   "id": "CompoundWall0",
   "cn": "Farm Fence 农用栅栏",
   "en": "Farm Fence",
   "kind": "CompoundWall",
   "icon": "icons/wall_1.webp",
   "iconCn": "Farm Fence 农用栅栏",
   "file": "models/CompoundWall0.glb",
   "bytes": 323148,
   "tris": 4234,
   "verts": 7108,
   "meshes": 85,
   "materials": 1,
   "textures": 1,
   "size": [
    80.364,
    1.361,
    52.428
   ],
   "bbox": {
    "min": [
     -42.20051528172153,
     -0.04816539811217603,
     -26.20878179488987
    ],
    "max": [
     38.16375668563311,
     1.3132366931761075,
     26.219398573112795
    ],
    "size": [
     80.36427196735464,
     1.3614020912882836,
     52.428180368002664
    ]
   },
   "slot": "CompoundWallSlot",
   "slotCount": 1,
   "slotEvidence": "PlotSchemeDescription.CompoundWallSlot ×1",
   "capacity": "",
   "note": "围墙预制体是一整圈（4 段＋3 道门位），不是一个墙段，所以包围盒是地块周长。"
  },
  {
   "id": "CompoundWall4",
   "cn": "CompoundWall4",
   "en": "CompoundWall4",
   "kind": "CompoundWall",
   "icon": null,
   "iconCn": null,
   "file": "models/CompoundWall4.glb",
   "bytes": 323148,
   "tris": 4234,
   "verts": 7108,
   "meshes": 85,
   "materials": 1,
   "textures": 1,
   "size": [
    80.364,
    1.361,
    52.428
   ],
   "bbox": {
    "min": [
     -42.20051528172153,
     -0.04816539811217603,
     -26.20878179488987
    ],
    "max": [
     38.16375668563311,
     1.3132366931761075,
     26.219398573112795
    ],
    "size": [
     80.36427196735464,
     1.3614020912882836,
     52.428180368002664
    ]
   },
   "slot": "?",
   "slotCount": 1,
   "slotEvidence": "",
   "capacity": "",
   "note": ""
  },
  {
   "id": "NarcoFarm1",
   "cn": "Grow Room 种植房",
   "en": "Grow Room",
   "kind": "Outbuilding",
   "icon": "icons/narco_farm_1.webp",
   "iconCn": "Grow Room 种植房",
   "file": "models/NarcoFarm1.glb",
   "bytes": 11401792,
   "tris": 62110,
   "verts": 67722,
   "meshes": 128,
   "materials": 74,
   "textures": 55,
   "size": [
    19.122,
    8.264,
    18.09
   ],
   "bbox": {
    "min": [
     -13.108319282531738,
     -4.03706086801761,
     -10.731747780395386
    ],
    "max": [
     6.013472557067871,
     4.226490519192364,
     7.3585486381842005
    ],
    "size": [
     19.12179183959961,
     8.263551387209974,
     18.090296418579587
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": "Grow Room 本体是里面那栋；外围是露天种植区与围墙，属于同一个预制体。"
  },
  {
   "id": "CarGarage1",
   "cn": "Large Car Garage 大型车库",
   "en": "Large Car Garage",
   "kind": "Outbuilding",
   "icon": "icons/car_garage_2.webp",
   "iconCn": "Large Car Garage 大型车库",
   "file": "models/CarGarage1.glb",
   "bytes": 4770676,
   "tris": 22315,
   "verts": 30283,
   "meshes": 58,
   "materials": 44,
   "textures": 37,
   "size": [
    14.124,
    5.448,
    11.373
   ],
   "bbox": {
    "min": [
     -7.061897277832031,
     -0.1000000387430191,
     -5.818299293518066
    ],
    "max": [
     7.061896324157715,
     5.348024845123291,
     5.555087566375732
    ],
    "size": [
     14.123793601989746,
     5.44802488386631,
     11.373386859893799
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "HelicopterGarage0",
   "cn": "Helipad 直升机坪",
   "en": "Helipad",
   "kind": "Outbuilding",
   "icon": "icons/helicopter_garage_1.webp",
   "iconCn": "Helipad 直升机坪",
   "file": "models/HelicopterGarage0.glb",
   "bytes": 1290172,
   "tris": 4240,
   "verts": 5034,
   "meshes": 9,
   "materials": 13,
   "textures": 13,
   "size": [
    11.569,
    2.018,
    10.0
   ],
   "bbox": {
    "min": [
     -6.569468111905574,
     -0.29999997179427995,
     -4.99999345882801
    ],
    "max": [
     5.000027924316056,
     1.7175350189208984,
     4.999989644141257
    ],
    "size": [
     11.56949603622163,
     2.0175349907151783,
     9.999983102969267
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "CryptoFarm1",
   "cn": "Crypto Farm 矿场",
   "en": "crypto_farm_1",
   "kind": "Outbuilding",
   "icon": "icons/crypto_farm_1.webp",
   "iconCn": "矿场 Crypto Farm",
   "file": "models/CryptoFarm1.glb",
   "bytes": 5429580,
   "tris": 24368,
   "verts": 38910,
   "meshes": 288,
   "materials": 30,
   "textures": 22,
   "size": [
    12.593,
    4.649,
    9.057
   ],
   "bbox": {
    "min": [
     -5.913499944901599,
     -0.10774605707895524,
     -5.017071226420067
    ],
    "max": [
     6.679248044967084,
     4.541350147869732,
     4.0401270482956235
    ],
    "size": [
     12.592747989868682,
     4.6490962049486875,
     9.057198274715692
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "MethLab1",
   "cn": "Chemical Laboratory 化学实验室",
   "en": "Chemical Laboratory",
   "kind": "Outbuilding",
   "icon": "icons/meth_lab_1.webp",
   "iconCn": "Chemical Laboratory 化学实验室",
   "file": "models/MethLab1.glb",
   "bytes": 4096684,
   "tris": 9755,
   "verts": 13066,
   "meshes": 40,
   "materials": 29,
   "textures": 26,
   "size": [
    9.577,
    5.952,
    11.373
   ],
   "bbox": {
    "min": [
     -5.01521761265613,
     -0.10000034421682358,
     -5.818299293518066
    ],
    "max": [
     4.561895847320557,
     5.852320409082943,
     5.555087566375732
    ],
    "size": [
     9.577113459976687,
     5.952320753299767,
     11.373386859893799
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "Workshop1",
   "cn": "Workshop 工坊",
   "en": "Workshop",
   "kind": "Outbuilding",
   "icon": "icons/workshop_building_1.webp",
   "iconCn": "Workshop 工坊",
   "file": "models/Workshop1.glb",
   "bytes": 5698064,
   "tris": 32063,
   "verts": 37022,
   "meshes": 124,
   "materials": 47,
   "textures": 41,
   "size": [
    9.124,
    4.51,
    11.489
   ],
   "bbox": {
    "min": [
     -4.561894416809082,
     -0.10000018775463104,
     -5.918299198150635
    ],
    "max": [
     4.561894416809082,
     4.4102678298950195,
     5.57027006149292
    ],
    "size": [
     9.123788833618164,
     4.510268017649651,
     11.488569259643555
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "Storage1",
   "cn": "Warehouse 仓库",
   "en": "Warehouse",
   "kind": "Outbuilding",
   "icon": "icons/storage_building_1.webp",
   "iconCn": "Warehouse 仓库",
   "file": "models/Storage1.glb",
   "bytes": 3248924,
   "tris": 9164,
   "verts": 12842,
   "meshes": 32,
   "materials": 28,
   "textures": 23,
   "size": [
    9.124,
    4.51,
    11.485
   ],
   "bbox": {
    "min": [
     -4.561893939971924,
     -0.10000032186508179,
     -5.918299198150635
    ],
    "max": [
     4.56189489364624,
     4.4102678298950195,
     5.566990852355957
    ],
    "size": [
     9.123788833618164,
     4.510268151760101,
     11.485290050506592
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "CarGarage0",
   "cn": "Car Garage 车库",
   "en": "Car Garage",
   "kind": "Outbuilding",
   "icon": "icons/car_garage_1.webp",
   "iconCn": "Car Garage 车库",
   "file": "models/CarGarage0.glb",
   "bytes": 3976608,
   "tris": 18263,
   "verts": 24154,
   "meshes": 45,
   "materials": 35,
   "textures": 30,
   "size": [
    9.124,
    5.447,
    11.373
   ],
   "bbox": {
    "min": [
     -4.561896800994873,
     -0.10000034421682358,
     -5.818299293518066
    ],
    "max": [
     4.561895847320557,
     5.347468376159668,
     5.555087566375732
    ],
    "size": [
     9.12379264831543,
     5.4474687203764915,
     11.373386859893799
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "CarLift",
   "cn": "Car Lift 举升机",
   "en": "Car Lift",
   "kind": "Outbuilding",
   "icon": "icons/car_lift_1.webp",
   "iconCn": "Car Lift 举升机",
   "file": "models/CarLift.glb",
   "bytes": 807300,
   "tris": 4673,
   "verts": 6511,
   "meshes": 14,
   "materials": 7,
   "textures": 6,
   "size": [
    10.137,
    3.279,
    7.342
   ],
   "bbox": {
    "min": [
     -5.052354397262917,
     -0.0026487556104077613,
     -3.6550895076909318
    ],
    "max": [
     5.08416033254621,
     3.2760615387835923,
     3.6870497658883106
    ],
    "size": [
     10.136514729809127,
     3.278710294394,
     7.342139273579242
    ]
   },
   "slot": "OutbuildingSlot",
   "slotCount": 2,
   "slotEvidence": "OutbuildingSlotDescriptions = Slot0/Slot1",
   "capacity": "",
   "note": ""
  },
  {
   "id": "CargoProductionWorkbench3",
   "cn": "Chemical Reactor 合成台3",
   "en": "Chemical Reactor",
   "kind": "Workbench",
   "icon": "icons/cargo_production_workbench_3.webp",
   "iconCn": "Chemical Reactor 合成台3",
   "file": "models/CargoProductionWorkbench3.glb",
   "bytes": 1896700,
   "tris": 7056,
   "verts": 8221,
   "meshes": 12,
   "materials": 11,
   "textures": 11,
   "size": [
    7.697,
    4.091,
    9.014
   ],
   "bbox": {
    "min": [
     -6.2873132926143445,
     -0.04579668175982397,
     -2.9700378504195744
    ],
    "max": [
     1.4095065472466266,
     4.045609189470569,
     6.044392964514888
    ],
    "size": [
     7.6968198398609715,
     4.091405871230393,
     9.014430814934462
    ]
   },
   "slot": "CargoProductionWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection",
   "capacity": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
   "note": ""
  },
  {
   "id": "CargoProductionWorkbench2",
   "cn": "Chemical Reactor 合成台2",
   "en": "Chemical Reactor",
   "kind": "Workbench",
   "icon": "icons/cargo_production_workbench_2.webp",
   "iconCn": "Chemical Reactor 合成台2",
   "file": "models/CargoProductionWorkbench2.glb",
   "bytes": 2475652,
   "tris": 11248,
   "verts": 11563,
   "meshes": 10,
   "materials": 14,
   "textures": 13,
   "size": [
    7.524,
    4.093,
    8.599
   ],
   "bbox": {
    "min": [
     -6.194822311401367,
     -0.05976296002334503,
     -2.7039468952797487
    ],
    "max": [
     1.3291623891757895,
     4.03335599452691,
     5.894675850868225
    ],
    "size": [
     7.523984700577157,
     4.093118954550255,
     8.598622746147974
    ]
   },
   "slot": "CargoProductionWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection",
   "capacity": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
   "note": ""
  },
  {
   "id": "CargoProductionWorkbench1",
   "cn": "Chemical Reactor 合成台1",
   "en": "Chemical Reactor",
   "kind": "Workbench",
   "icon": "icons/cargo_production_workbench_1.webp",
   "iconCn": "Chemical Reactor 合成台1",
   "file": "models/CargoProductionWorkbench1.glb",
   "bytes": 1388700,
   "tris": 6895,
   "verts": 6980,
   "meshes": 10,
   "materials": 12,
   "textures": 12,
   "size": [
    7.484,
    4.086,
    8.196
   ],
   "bbox": {
    "min": [
     -6.199870228767395,
     -0.057013710741347756,
     -2.267502632152406
    ],
    "max": [
     1.2838723063468933,
     4.029355092429549,
     5.928155361799027
    ],
    "size": [
     7.483742535114288,
     4.086368803170897,
     8.195657993951432
    ]
   },
   "slot": "CargoProductionWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "OutbuildingDescription.CargoProductionWorkbenchSlotsCollection",
   "capacity": "配方槽 ＋ ResultWeights 升级槽（Engine/Thermometer/Converter）",
   "note": ""
  },
  {
   "id": "GardenBed",
   "cn": "Grow Table 种植床",
   "en": "Grow Table",
   "kind": "Workbench",
   "icon": "icons/cargo_charge_workbench_garden_bed.webp",
   "iconCn": "Grow Table 种植床",
   "file": "models/GardenBed.glb",
   "bytes": 2867928,
   "tris": 7158,
   "verts": 8273,
   "meshes": 8,
   "materials": 15,
   "textures": 13,
   "size": [
    4.603,
    3.553,
    4.134
   ],
   "bbox": {
    "min": [
     -2.2466702461242676,
     -8.905213326215744e-05,
     -2.0034800571323377
    ],
    "max": [
     2.356050729751587,
     3.5527689456939697,
     2.13055686557689
    ],
    "size": [
     4.6027209758758545,
     3.552857997827232,
     4.134036922709228
    ]
   },
   "slot": "CargoChargeWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "货位 = CargoInventorySlotsCount（一株一货位）＋ SpeedupUpgrade 槽（UV Lamp/Water Pump/Fan）",
   "note": "台面上方悬浮的一排灯具是 Grow Lamp 升级件（SpeedupUpgrade 槽），预制体自带一份用于展示安装态；六个圆孔就是 CargoInventorySlotsCount 个植株货位。"
  },
  {
   "id": "LabTable1",
   "cn": "Lab Table 实验台",
   "en": "Lab Table",
   "kind": "Workbench",
   "icon": "icons/cargo_workbench_lab_table_1.webp",
   "iconCn": "Lab Table 实验台",
   "file": "models/LabTable1.glb",
   "bytes": 747336,
   "tris": 2936,
   "verts": 2915,
   "meshes": 8,
   "materials": 8,
   "textures": 7,
   "size": [
    2.674,
    2.003,
    1.236
   ],
   "bbox": {
    "min": [
     -1.377418277795584,
     -0.0001863830693764612,
     -0.9829196873868895
    ],
    "max": [
     1.2964196050940453,
     2.0033016204833984,
     0.2527859537635646
    ],
    "size": [
     2.673837882889629,
     2.003488003552775,
     1.2357056411504541
    ]
   },
   "slot": "CargoWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Laboratory Scales）",
   "note": ""
  },
  {
   "id": "CollectionTable2",
   "cn": "Collection Table 收藏台",
   "en": "Collection Table",
   "kind": "Workbench",
   "icon": "icons/collection_table.webp",
   "iconCn": "Collection Table 收藏台",
   "file": "models/CollectionTable2.glb",
   "bytes": 4349764,
   "tris": 8513,
   "verts": 9763,
   "meshes": 4,
   "materials": 14,
   "textures": 8,
   "size": [
    2.833,
    1.958,
    1.126
   ],
   "bbox": {
    "min": [
     -1.5026108648646515,
     -0.01122305728495121,
     -0.5543024590105158
    ],
    "max": [
     1.3300072040568403,
     1.9468882083892822,
     0.5718075916539446
    ],
    "size": [
     2.8326180689214917,
     1.9581112656742334,
     1.1261100506644603
    ]
   },
   "slot": "CollectionTableSlot",
   "slotCount": 4,
   "slotEvidence": "CollectionTableSlotDescriptions = Slot0–3",
   "capacity": "",
   "note": ""
  },
  {
   "id": "Workbench2",
   "cn": "Cargo Workbench 开箱台",
   "en": "Cargo Workbench",
   "kind": "Workbench",
   "icon": "icons/cargo_workbench_1.webp",
   "iconCn": "Cargo Workbench 开箱台",
   "file": "models/Workbench2.glb",
   "bytes": 2747656,
   "tris": 8606,
   "verts": 10189,
   "meshes": 3,
   "materials": 7,
   "textures": 7,
   "size": [
    2.276,
    2.186,
    1.161
   ],
   "bbox": {
    "min": [
     -1.1180001497268677,
     0.0067808073945343494,
     -0.4813108444213867
    ],
    "max": [
     1.157713532447815,
     2.192570447921753,
     0.6792991161346436
    ],
    "size": [
     2.2757136821746826,
     2.1857896405272186,
     1.1606099605560303
    ]
   },
   "slot": "CargoWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Clamp/Weigher）＋ SpeedupUpgrade（Toolbox/Saw/Plasma）",
   "note": ""
  },
  {
   "id": "Workbench1",
   "cn": "Contraband Workbench 走私台",
   "en": "Contraband Workbench",
   "kind": "Workbench",
   "icon": "icons/cargo_exchange_workbench_1.webp",
   "iconCn": "Contraband Workbench 走私台",
   "file": "models/Workbench1.glb",
   "bytes": 2305520,
   "tris": 6995,
   "verts": 9186,
   "meshes": 19,
   "materials": 14,
   "textures": 14,
   "size": [
    2.219,
    1.582,
    0.977
   ],
   "bbox": {
    "min": [
     -1.1227607727050781,
     0.0,
     -0.5074055790901184
    ],
    "max": [
     1.09613037109375,
     1.5816208124160767,
     0.47008535265922546
    ],
    "size": [
     2.218891143798828,
     1.5816208124160767,
     0.9774909317493439
    ]
   },
   "slot": "CargoWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "SlotsCount 货位 ＋ AdditionalSlotUpgrade（Tool Box）＋ SpeedupUpgrade（Label Printer）",
   "note": ""
  },
  {
   "id": "LabFreezer3",
   "cn": "工业冷柜3",
   "en": "Industrial Freezer",
   "kind": "Workbench",
   "icon": "icons/cargo_charge_workbench_lab_freezer_3.webp",
   "iconCn": "工业冷柜3",
   "file": "models/LabFreezer3.glb",
   "bytes": 420168,
   "tris": 745,
   "verts": 1109,
   "meshes": 7,
   "materials": 4,
   "textures": 2,
   "size": [
    2.306,
    2.707,
    0.805
   ],
   "bbox": {
    "min": [
     -1.3008787035942078,
     -0.0363970585167408,
     -0.42290888726711273
    ],
    "max": [
     1.0050370693206787,
     2.670959518172405,
     0.38186169301260015
    ],
    "size": [
     2.3059157729148865,
     2.7073565766891456,
     0.8047705802797129
    ]
   },
   "slot": "CargoChargeWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
   "note": ""
  },
  {
   "id": "LabFreezer2",
   "cn": "工业冷柜2",
   "en": "Industrial Freezer",
   "kind": "Workbench",
   "icon": "icons/cargo_charge_workbench_lab_freezer_2.webp",
   "iconCn": "工业冷柜2",
   "file": "models/LabFreezer2.glb",
   "bytes": 416804,
   "tris": 721,
   "verts": 1061,
   "meshes": 7,
   "materials": 4,
   "textures": 2,
   "size": [
    1.829,
    2.707,
    0.808
   ],
   "bbox": {
    "min": [
     -1.0577383705099703,
     -0.0363970585167408,
     -0.42571001004562703
    ],
    "max": [
     0.7713749408721924,
     2.670959518172405,
     0.38266170655477544
    ],
    "size": [
     1.8291133113821627,
     2.7073565766891456,
     0.8083717166004025
    ]
   },
   "slot": "CargoChargeWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
   "note": ""
  },
  {
   "id": "LabFreezer1",
   "cn": "Industrial Freezer 工业冷柜1",
   "en": "Industrial Freezer",
   "kind": "Workbench",
   "icon": "icons/cargo_charge_workbench_lab_freezer_1.webp",
   "iconCn": "Industrial Freezer 工业冷柜1",
   "file": "models/LabFreezer1.glb",
   "bytes": 390696,
   "tris": 534,
   "verts": 759,
   "meshes": 5,
   "materials": 4,
   "textures": 2,
   "size": [
    1.329,
    2.707,
    0.814
   ],
   "bbox": {
    "min": [
     -0.816738344045508,
     -0.0363970585167408,
     -0.4327100093303713
    ],
    "max": [
     0.5117630958557129,
     2.6709595181723373,
     0.38166169077157974
    ],
    "size": [
     1.328501439901221,
     2.707356576689078,
     0.814371700101951
    ]
   },
   "slot": "CargoChargeWorkbenchSlot",
   "slotCount": 6,
   "slotEvidence": "PlotBuildingCargoWorkbenchSlotDescriptions = Slot0–5",
   "capacity": "货位 = CargoInventorySlotsCount ＋ 蒸发器/制冷剂升级槽",
   "note": ""
  },
  {
   "id": "StorageBig",
   "cn": "Large Safe 大保险箱",
   "en": "Large Safe",
   "kind": "Storage",
   "icon": "icons/storage_3.webp",
   "iconCn": "Large Safe 大保险箱",
   "file": "models/StorageBig.glb",
   "bytes": 375464,
   "tris": 416,
   "verts": 423,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    1.05,
    1.82,
    0.761
   ],
   "bbox": {
    "min": [
     -0.524992048740387,
     -1.1404573021490895e-07,
     3.556380855024814e-07
    ],
    "max": [
     0.5250140428543091,
     1.8200052960317379,
     0.7608134336769581
    ],
    "size": [
     1.050006091594696,
     1.820005410077468,
     0.7608130780388725
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "OpenedStorageSmall",
   "cn": "Small Nightstand 小床头柜",
   "en": "Small Nightstand",
   "kind": "Storage",
   "icon": "icons/storage_4.webp",
   "iconCn": "Small Nightstand 小床头柜",
   "file": "models/OpenedStorageSmall.glb",
   "bytes": 23756,
   "tris": 215,
   "verts": 308,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    0.95,
    0.98,
    0.78
   ],
   "bbox": {
    "min": [
     -0.4750024378299713,
     0.0,
     0.0
    ],
    "max": [
     0.4750024378299713,
     0.9800018668174744,
     0.7800073325634003
    ],
    "size": [
     0.9500048756599426,
     0.9800018668174744,
     0.7800073325634003
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "OpenedStorageMedium",
   "cn": "Medium Nightstand 中床头柜",
   "en": "Medium Nightstand",
   "kind": "Storage",
   "icon": "icons/storage_5.webp",
   "iconCn": "Medium Nightstand 中床头柜",
   "file": "models/OpenedStorageMedium.glb",
   "bytes": 26300,
   "tris": 264,
   "verts": 369,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    0.95,
    1.32,
    0.78
   ],
   "bbox": {
    "min": [
     -0.47526365518569946,
     0.0,
     0.0
    ],
    "max": [
     0.4750024378299713,
     1.3200018405914307,
     0.7800073027610779
    ],
    "size": [
     0.9502660930156708,
     1.3200018405914307,
     0.7800073027610779
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "OpenedStorageBig",
   "cn": "Large Nightstand 大床头柜",
   "en": "Large Nightstand",
   "kind": "Storage",
   "icon": "icons/storage_6.webp",
   "iconCn": "Large Nightstand 大床头柜",
   "file": "models/OpenedStorageBig.glb",
   "bytes": 26436,
   "tris": 268,
   "verts": 372,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    0.95,
    1.66,
    0.78
   ],
   "bbox": {
    "min": [
     -0.47500288486480713,
     0.0,
     0.0
    ],
    "max": [
     0.4750019609928131,
     1.660001516342163,
     0.7800073325634003
    ],
    "size": [
     0.9500048458576202,
     1.660001516342163,
     0.7800073325634003
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "StorageMedium",
   "cn": "Medium Safe 中保险箱",
   "en": "Medium Safe",
   "kind": "Storage",
   "icon": "icons/storage_2.webp",
   "iconCn": "Medium Safe 中保险箱",
   "file": "models/StorageMedium.glb",
   "bytes": 375596,
   "tris": 418,
   "verts": 426,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    0.95,
    1.5,
    0.758
   ],
   "bbox": {
    "min": [
     -0.47499021887779236,
     -2.2809143322908798e-07,
     3.918726309615856e-09
    ],
    "max": [
     0.47501340508461,
     1.4999999983709718,
     0.7577722892165184
    ],
    "size": [
     0.9500036239624023,
     1.500000226462405,
     0.7577722852977921
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "StorageSmall",
   "cn": "Small Safe 小保险箱",
   "en": "Small Safe",
   "kind": "Storage",
   "icon": "icons/storage_1.webp",
   "iconCn": "Small Safe 小保险箱",
   "file": "models/StorageSmall.glb",
   "bytes": 374920,
   "tris": 410,
   "verts": 408,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    0.95,
    0.9,
    0.752
   ],
   "bbox": {
    "min": [
     -0.47499021887779236,
     -3.059829174405409e-08,
     5.243352338758515e-10
    ],
    "max": [
     0.47501340508461,
     0.8999992008606986,
     0.7523022070527077
    ],
    "size": [
     0.9500036239624023,
     0.8999992314589904,
     0.7523022065283724
    ]
   },
   "slot": "StorageSlot",
   "slotCount": 8,
   "slotEvidence": "StorageSlotDescriptions = Slot0–7（主屋内）",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ClosedShelvingBig",
   "cn": "Large Security Cabinet 大安保柜",
   "en": "Large Security Cabinet",
   "kind": "Shelving",
   "icon": "icons/shelving_6.webp",
   "iconCn": "Large Security Cabinet 大安保柜",
   "file": "models/ClosedShelvingBig.glb",
   "bytes": 334336,
   "tris": 1070,
   "verts": 1665,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    2.0,
    1.95,
    0.773
   ],
   "bbox": {
    "min": [
     -1.000036597251892,
     0.0,
     -0.3864465355873108
    ],
    "max": [
     1.000036597251892,
     1.9499999284744263,
     0.3864465355873108
    ],
    "size": [
     2.000073194503784,
     1.9499999284744263,
     0.7728930711746216
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ShelvingBig",
   "cn": "Large Rack 大货架",
   "en": "Large Rack",
   "kind": "Shelving",
   "icon": "icons/shelving_3.webp",
   "iconCn": "Large Rack 大货架",
   "file": "models/ShelvingBig.glb",
   "bytes": 306584,
   "tris": 552,
   "verts": 992,
   "meshes": 1,
   "materials": 1,
   "textures": 1,
   "size": [
    2.01,
    1.996,
    0.76
   ],
   "bbox": {
    "min": [
     -1.0050365924835205,
     -1.6609233071784254e-08,
     -0.37997496128082237
    ],
    "max": [
     1.0050365924835205,
     1.9962790176266363,
     0.37997496783751394
    ],
    "size": [
     2.010073184967041,
     1.9962790342358694,
     0.7599499291183363
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ClosedShelvingMedium",
   "cn": "Medium Security Cabinet 中安保柜",
   "en": "Medium Security Cabinet",
   "kind": "Shelving",
   "icon": "icons/shelving_5.webp",
   "iconCn": "Medium Security Cabinet 中安保柜",
   "file": "models/ClosedShelvingMedium.glb",
   "bytes": 332780,
   "tris": 1046,
   "verts": 1625,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    1.511,
    1.95,
    0.773
   ],
   "bbox": {
    "min": [
     -0.7555102109909058,
     0.0,
     -0.3864465355873108
    ],
    "max": [
     0.7555102109909058,
     1.9499999284744263,
     0.3864465355873108
    ],
    "size": [
     1.5110204219818115,
     1.9499999284744263,
     0.7728930711746216
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ShelvingMedium",
   "cn": "Medium Rack 中货架",
   "en": "Medium Rack",
   "kind": "Shelving",
   "icon": "icons/shelving_2.webp",
   "iconCn": "Medium Rack 中货架",
   "file": "models/ShelvingMedium.glb",
   "bytes": 304768,
   "tris": 528,
   "verts": 944,
   "meshes": 1,
   "materials": 1,
   "textures": 1,
   "size": [
    1.525,
    1.996,
    0.76
   ],
   "bbox": {
    "min": [
     -0.7623864412307739,
     -6.190578095304123e-08,
     -0.3799749612808177
    ],
    "max": [
     0.7623864412307739,
     1.9962790623271136,
     0.3799749857188583
    ],
    "size": [
     1.5247728824615479,
     1.9962791242328946,
     0.759949946999676
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ClosedShelvingSmall",
   "cn": "Small Security Cabinet 小安保柜",
   "en": "Small Security Cabinet",
   "kind": "Shelving",
   "icon": "icons/shelving_4.webp",
   "iconCn": "Small Security Cabinet 小安保柜",
   "file": "models/ClosedShelvingSmall.glb",
   "bytes": 331180,
   "tris": 1022,
   "verts": 1585,
   "meshes": 2,
   "materials": 1,
   "textures": 1,
   "size": [
    1.0,
    1.95,
    0.773
   ],
   "bbox": {
    "min": [
     -0.5,
     0.0,
     -0.3864465355873108
    ],
    "max": [
     0.5,
     1.9499999284744263,
     0.3864465355873108
    ],
    "size": [
     1.0,
     1.9499999284744263,
     0.7728930711746216
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "ShelvingSmall",
   "cn": "Small Rack 小货架",
   "en": "Small Rack",
   "kind": "Shelving",
   "icon": "icons/shelving_1.webp",
   "iconCn": "Small Rack 小货架",
   "file": "models/ShelvingSmall.glb",
   "bytes": 302940,
   "tris": 504,
   "verts": 896,
   "meshes": 1,
   "materials": 1,
   "textures": 1,
   "size": [
    1.01,
    1.996,
    0.76
   ],
   "bbox": {
    "min": [
     -0.5050365328788757,
     -6.190578095304123e-08,
     -0.3799749612808177
    ],
    "max": [
     0.5050367116928101,
     1.9962790623271136,
     0.3799749857188583
    ],
    "size": [
     1.0100732445716858,
     1.9962791242328946,
     0.759949946999676
    ]
   },
   "slot": "ShelvingSlot",
   "slotCount": 7,
   "slotEvidence": "ShelvingSlotDescriptions = Slot0–6",
   "capacity": "",
   "note": ""
  },
  {
   "id": "FirstAidCabinet0",
   "cn": "First Aid Cabinet 急救柜",
   "en": "First Aid Cabinet",
   "kind": "Furniture",
   "icon": "icons/first_aid_cabinet_1.webp",
   "iconCn": "First Aid Cabinet 急救柜",
   "file": "models/FirstAidCabinet0.glb",
   "bytes": 75188,
   "tris": 388,
   "verts": 543,
   "meshes": 2,
   "materials": 2,
   "textures": 2,
   "size": [
    0.374,
    0.499,
    0.167
   ],
   "bbox": {
    "min": [
     -0.18712575733661652,
     -0.2495945692062378,
     -0.013822302222251892
    ],
    "max": [
     0.18712571263313293,
     0.24959447979927063,
     0.15334452968090773
    ],
    "size": [
     0.37425146996974945,
     0.4991890490055084,
     0.16716683190315962
    ]
   },
   "slot": "FirstAidCabinetSlot",
   "slotCount": 3,
   "slotEvidence": "FirstAidCabinetSlotDescriptions = Slot0–2",
   "capacity": "",
   "note": ""
  }
 ],
 "slotChain": [
  {
   "key": "MainBuildingSlot",
   "label": "主屋槽",
   "count": 1,
   "note": "地块蓝图固定 1 个"
  },
  {
   "key": "CompoundWallSlot",
   "label": "围墙槽",
   "count": 1,
   "note": "地块蓝图固定 1 个（含 3 道门位）"
  },
  {
   "key": "OutbuildingSlot",
   "label": "附属建筑槽",
   "count": 2,
   "note": "Slot0 / Slot1"
  },
  {
   "key": "CargoWorkbenchSlot",
   "label": "台位槽",
   "count": 6,
   "note": "Slot0–5，可放开箱台/走私台/实验台"
  },
  {
   "key": "CargoChargeWorkbenchSlot",
   "label": "催熟台位",
   "count": 6,
   "note": "Grow Room 内，游戏内组名 Grow Tables"
  },
  {
   "key": "CargoProductionWorkbenchSlot",
   "label": "合成台位",
   "count": 6,
   "note": "工坊类附属建筑内"
  },
  {
   "key": "StorageSlot",
   "label": "储物槽",
   "count": 8,
   "note": "主屋内 Slot0–7"
  },
  {
   "key": "ShelvingSlot",
   "label": "货架槽",
   "count": 7,
   "note": "Slot0–6"
  },
  {
   "key": "CollectionTableSlot",
   "label": "收藏台槽",
   "count": 4,
   "note": "Slot0–3"
  },
  {
   "key": "FirstAidCabinetSlot",
   "label": "急救柜槽",
   "count": 3,
   "note": "Slot0–2"
  }
 ]
};
