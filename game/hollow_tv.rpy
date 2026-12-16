## 空洞探索 3.0 —— 绝区零式「电视墙」
## 邦布伊埃斯在一格格 CRT 电视之间移动，靠近的电视才会从雪花里亮起来。
## 每位代理人有自己的生命；以骸格踩上去自动结算（参考「预言之下」），格子上提前显示预计扣血；
## 每踏上一格没走过的格子侵蚀 +1（走回头路不涨），到 50 / 80 / 100 逐级惩罚，全员倒下或侵蚀满 = 强制撤离（不是死亡）。
## 地图可以有多层（电梯换层）；首领分两段结算，中间插剧情。伊埃斯的改装（邦布升级）在日程里花丁尼买。
## 规则与 tools/solve_tv.py 一致（地图由它直接从本文件读取并验证可达）。

init python:

    import math, random, zlib

    def hx_retreat_confirm(hx):
        """B4：主动撤离（电视墙右下角按钮 / R 键）。确认后和强制撤离走同一条路（<线路>_hollow_evac），hx.retreat 区分文案。"""
        route = getattr(store, "hx_route", "")
        if route == "finale":
            msg = "先撤出来重整一下吗？\n鸦的以骸也会被耗掉一截。"
        elif route in ("job", "hidden"):
            msg = "现在撤离吗？\n委托算失败，这一趟捡到的丁尼带不回来。"
        else:
            msg = "现在撤离吗？"
        return Confirm(msg, [SetField(hx, "retreat", True), Return("evac")])

    ## ---------- 地图 ----------
    ## # 无电视  . 路  P 起点  ! 对话  $ 丁尼  K 门禁卡  L 闸门  S 开关  R/B 红/蓝屏障  G 终点
    ## E 以骸  X 精英以骸  Z 首领以骸（两段）  C 宝箱  H 治疗站  T 陷阱  M 邦布商店  U 共鸣
    ## W 铁丝网（需艾莲）  V 裂墙（需妮可）  Q 断电机关（需安比）  J 治安局封锁线（需朱鸢）
    ## ^ 电梯上楼  _ 电梯下楼：第 n 层的 ^ 和第 n+1 层同一坐标的 _ 成对
    ## → ← ↓ ↑ 单向门（D1）  = 限时塌方格（D1，步数写在 timers 里）  * 塌掉的格子
    ## 单层地图写成字符串列表；多层地图写成「每层一个字符串列表」的列表（第 0 层在最前，P 在第 0 层）
    HOLLOW_MAPS = {
        "outer1": [
            "###########",
            "#P.!.#$..K#",
            "#.##.#.####",
            "#E#S.R.####",
            "#.#########",
            "#..$.B..LG#",
            "###########",
        ],
        # 艾莲线：两个开关——进门拨一次，拿到门禁卡后在里面再拨一次才能打开蓝色屏障
        "outer2": [
            "###########",
            "#P..$#..!.#",
            "#.##.R.##S#",
            "#.#S.#.#K.#",
            "#..E.#B####",
            "###.##..LG#",
            "###########",
        ],
        # 2.0 原型：大于一屏（镜头跟随），所有新格子都在里面
        "proto": [
            "#####################",
            "#P..$#..C.!#..U..T..#",
            "#.##.#.###.#.##.###R#",
            "#..E.W.....V..X.....#",
            "##.#.#.###.#.##.###R#",
            "#H...#S..T.#..M.#K#.#",
            "#.#..#####.#.##.#.#.#",
            "#..T.#..E..#......#L#",
            "##################.Z#",
            "##################.G#",
            "#####################",
        ],
        # 委托「后巷」：上路走安比的断电机关可以绕开以骸、顺路拿宝箱；朱鸢能拆封锁线去治疗站
        "alley": [
            "###############",
            "#P...$#.....U.#",
            "#.###.#.#####.#",
            "#...E...#C....#",
            "#######.####Q##",
            "#H$.J.T....E.G#",
            "###############",
        ],
        # 委托「旧楼」：两层。门禁卡在楼上，闸门在楼下
        "tower": [
            [
                "###########",
                "#P..E....^#",
                "#.#####.###",
                "#.$...#.###",
                "###.#.#.###",
                "#G.L#...J$#",
                "###########",
            ],
            [
                "###########",
                "#K.T.....:#",
                "#.######.##",
                "#..M.U..E.#",
                "#Q#########",
                "#C#########",
                "###########",
            ],
        ],
        # D1 机关试玩（开发）：上路单向门 + 塌方格（第 6 步塌），下路蓝墙；开关在 (6,2)，红墙拦着电梯，终点在楼上
        "mech": {
            "floors": [
                [
                    "#############",
                    "#P.→.=.R^####",
                    "#.##.#S######",
                    "#....B.######",
                    "#############",
                ],
                [
                    "#############",
                    "########:.G##",
                    "#############",
                    "#############",
                    "#############",
                ],
            ],
            "timers": {(0, 5, 1): 6},
        },
        # D3 解谜试玩（开发）：灯门守着电梯（3 盏灯：左上的拉杆帮倒忙，右边两个一起拉才全亮），门禁卡在楼上；
        # 中间一圈是雪花区（上路以骸、下路陷阱，点亮信号塔才看得见）；楼上传送点直接回到终点旁边（1 楼那头只出不进）
        "puzzle": {
            "floors": [
                [
                    "###############",
                    "#G#Y#..E..#Y#$#",
                    "#L#.#.###.#.#.#",
                    "#..P..###.....#",
                    "#↑#.#.###.#.#D#",
                    "#@#I#..T..#Y#^#",
                    "###############",
                ],
                [
                    "###############",
                    "#K..###########",
                    "###.###########",
                    "#@..E.#..U#####",
                    "#####.#.#######",
                    "#####........:#",
                    "###############",
                ],
            ],
            "lamps": 3,
            "levers": {(0, 3, 1): 6, (0, 11, 1): 3, (0, 11, 5): 4},
            "tele": {(0, 1, 5): (1, 1, 3), (1, 1, 3): (0, 1, 5)},
            "fog": [(0, 5, 1), (0, 5, 2), (0, 5, 3), (0, 5, 4), (0, 5, 5), (0, 6, 1), (0, 6, 5), (0, 7, 1),
                    (0, 7, 5), (0, 8, 1), (0, 8, 5), (0, 9, 1), (0, 9, 2), (0, 9, 3), (0, 9, 4), (0, 9, 5)],
        },
        # 主线第 4 周：零号空洞深处，两层，首领（两段）在楼上终点前
        "deep": [
            [
                "#############",
                "#P..E..C#..^#",
                "#.#####.#.###",
                "#..H..X.....#",
                "#############",
            ],
            [
                "#############",
                "#M..U..E...:#",
                "#.###########",
                "#...H....Z.G#",
                "#############",
            ],
        ],
    }
    ## 下楼电梯在地图里写成 ":"，读图时换成 "_"（"_" 在等宽字体里看不清，地图里用 ":" 画）
    ELEV_DOWN_CHAR = ":"

    ## D1 机关：单向门（只能顺着箭头走进去、也只能顺着箭头走出来）、限时塌方格（进空洞第 N 步后塌成 *，走不了）
    ## 塌方格的 N 写在地图的 timers 里：地图可以是 {"floors": [...], "timers": {(层, x, y): N}}
    ONEWAY_DIR = {"→": (1, 0), "←": (-1, 0), "↓": (0, 1), "↑": (0, -1)}
    ONEWAY_OF = dict((d, c) for c, d in ONEWAY_DIR.items())
    ONEWAY_IMG = {"→": "r", "←": "l", "↓": "d", "↑": "u"}
    COLLAPSE = "="
    COLLAPSED = "*"

    ## D2 突发事件：地图的 events = {(层, x, y): 种类}，格子翻开后显示「！」（F1），第一次踩上去弹事件（hollow_events.rpy）
    EVENT_KINDS = ("raider", "civilian", "ambush", "chest", "fake", "power", "bangboo", "crystal", "sentinel", "lure")

    ## D3 解谜机关（地图 dict 里的可选项）：
    ##   Y 拉杆：踩上去就把它连着的灯全部切换一次（"levers": {(层, x, y): 位掩码}）
    ##   D 灯门："lamps" 盏灯全亮才能走（灯的状态 lm，开局全灭）
    ##   @ 传送点：踩上去立刻站到配对的那一格（"tele": {(层, x, y): (层, x, y)}，双向都写），可以跨层
    ##   I 信号塔：第一次踩上去，整片雪花区（"fog": [(层, x, y), ...]）的电视全部亮起来；
    ##     没点亮时雪花区里的电视就算伊埃斯在旁边也不翻开，只翻开她脚下那一格
    PUZZLE_TEXT = {
        "door_closed": "灯门：灯全亮才开",
        "lever": "拉杆：灯门上的灯变了",
        "all_on": "灯全亮了，门开了",
        "tele": "传送！",
        "tower": "信号塔：这一片的画面恢复了",
        "fog": "这一片信号太差，画面出不来……附近应该有信号塔",
    }

    TV_W, TV_H = 140, 112
    VIEW_TOP, VIEW_BOTTOM = 160, 1000      # 电视墙可用的竖直范围（上面是 HUD）

    ## ---------- 代理人 / 以骸 / 共鸣 ----------
    AGENTS = {
        "ellen":   dict(name="艾莲", hp=120, atk=30, defe=10, skill="W"),
        "nicole":  dict(name="妮可", hp=110, atk=26, defe=8,  skill="V"),
        "anbi":    dict(name="安比", hp=100, atk=28, defe=8,  skill="Q"),
        "zhuyuan": dict(name="朱鸢", hp=110, atk=32, defe=9,  skill="J"),
    }
    SKILL_TILES = ("W", "V", "Q", "J")
    SKILL_HINT = {
        "W": "铁丝网……要是艾莲在，一剪刀就开了。",
        "V": "裂开的墙……妮可的以太炸弹应该能炸开。",
        "Q": "断电的机关……安比的电击应该能让它重新启动。",
        "J": "治安局的封锁线……只有朱鸢有权限打开。",
    }
    SKILL_EVENT = {"W": "wire", "V": "crack", "Q": "shock", "J": "cordon"}

    ## 首领 Z 分两段（phases），两段之间回到剧情（<线路>_ev_boss_mid）
    ENEMIES = {
        "E": dict(name="以骸", hp=60, atk=16, defe=4, reward=100, kind="fight"),
        "X": dict(name="精英以骸", hp=150, atk=26, defe=10, reward=400, kind="elite"),
        "Z": dict(name="首领以骸", reward=1000, kind="boss", phases=[
            dict(hp=150, atk=26, defe=10),
            dict(hp=150, atk=26, defe=10),
            dict(hp=150, atk=26, defe=10, chip_only=True),  # 二周目第三只精英
        ]),
    }

    # B4 第二轮：原始属性，不乘普通以骸或芯片倍率。顺序为第1–4周。
    # 12-06 按「点哪一项都算」重调（改装 攻+4 / 防+3 / 生命+35%）：周2 零级满血打不过，攻、防、生任一项 1 级满血都能赢，
    # 入场还能再被扣约 30% 生命；周3/4 任意两级组合满血打不过，任意三级组合满血都能赢。
    GATE_STATS = {
        "ellen": [dict(hp=120, atk=20, defe=10), dict(hp=100, atk=19, defe=23),
                  dict(hp=190, atk=25, defe=17), dict(hp=190, atk=25, defe=17)],
        "nicole": [dict(hp=120, atk=20, defe=6), dict(hp=100, atk=16, defe=19),
                   dict(hp=144, atk=22, defe=17), dict(hp=144, atk=22, defe=17)],
        "anbi": [dict(hp=120, atk=20, defe=8), dict(hp=106, atk=16, defe=20),
                 dict(hp=106, atk=25, defe=19), dict(hp=106, atk=25, defe=19)],
        "zhuyuan": [dict(hp=120, atk=20, defe=10), dict(hp=100, atk=17, defe=25),
                    dict(hp=144, atk=23, defe=23), dict(hp=144, atk=23, defe=23)],
    }

    ## E4：以骸品种（都是原作图鉴里真实存在的以骸，分档按原作的普通 / 精英 / 恶名首领）。
    ## 每个以骸格按「地图 + 层 + 格子坐标」固定挑一种，读档、来回走都不会变；只换图标和名字，属性仍按档位。
    ## 图标 tv/eth/<id>.png，由 tools/make_eth_icons.py 生成（原图 art/eth/，出图 tools/gen_eth.py）。
    ETHEREALS = {
        "E": [("leizhu", "雷蛛"), ("tierfeng", "提尔锋"), ("hoplitai", "霍普利泰"),
              ("mandrake", "曼德拉"), ("specter", "游魂"), ("beholder", "眼魔引擎")],
        "X": [("hati", "哈提"), ("goblin", "地精"), ("metro_goblin", "铁道地精"),
              ("dullahan", "杜拉罕"), ("farbauti", "法布提"), ("thanatos", "塔纳托斯")],
        "Z": [("butcher", "死路屠夫")],
    }
    ETH_BY_ID = dict(e for lst in ETHEREALS.values() for e in lst)
    ## 剧情指定的品种：{(地图名, 层, x, y): 品种 id}。首领档现在只有死路屠夫一种（第 4 周深处），不用另外指定。
    ETH_STORY = {}

    RESONIUM = [
        ("atk", "锋利的剪刀", "攻击 +8"),
        ("def", "硬质围裙", "防御 +4"),
        ("hp", "能量饮料", "全员最大生命 +20，并回复 20"),
        ("regen", "战后零食", "每场战斗后全员回复 8 生命"),
        ("purify", "以太滤网", "侵蚀增长减半"),
        ("greed", "狡兔屋的账本", "获得的丁尼 +50%"),
    ]

    SHOP = [
        ("heal", "急救包", "回复 30 生命", 300),     # F3：除了首领战都只带一个人，不写「全员」（多人时仍是每人 +30）
        ("atk", "强化零件", "攻击 +6", 500),
        ("def", "护甲贴片", "防御 +3", 400),
        ("clean", "净化喷雾", "侵蚀 −30", 400),
    ]

    ## 邦布升级：日程里花丁尼给伊埃斯改装，每次进空洞都生效。(id, 名字, 每级效果, 各级价格)
    ## 每级效果（12-06 用户定「点哪一项都算」：攻击 / 防御 / 生命一级在守门战里差不多管用，原来防御 +2、生命 +10%）
    UPG_ATK = 4
    UPG_DEF = 3
    UPG_HP = 0.35
    BANGBOO_UPGRADES = [
        ("atk", "战术辅助模块", "小队攻击 +%d" % UPG_ATK, [1500, 3000, 5000]),
        ("def", "护盾发生器", "小队防御 +%d" % UPG_DEF, [1200, 2500, 4000]),
        ("hp", "急救模块", "全员最大生命 +%d%%" % round(UPG_HP * 100), [1500, 3000, 5000]),
        ("filter", "以太过滤器", "侵蚀增长 −15%", [1000, 2000, 3500]),
    ]

    ## B1：玲的特殊改件。每周日交齐房租，玲按顺序给伊埃斯装一个（共四个，不卖）。
    ## (id, 名字, 效果, 玲装的时候说的话)
    LING_MODS = [
        ("radar",  "广角以太雷达", "视野扩大：一次翻开周围两圈电视",
         "对了哥，我给伊埃斯换了个雷达。以后它一眼能看两格远，少走冤枉路。"),
        ("shield", "防陷阱底盘",   "踩到陷阱不扣生命，侵蚀只涨 2",
         "伊埃斯的底盘我加厚了。上次那个陷阱，它脚底板都烧黑了。"),
        ("beacon", "回程信标",     "委托撤离时，捡到的丁尼能带回一半",
         "这个是回程信标。万一撤离，捡到的东西至少能带回来一半。……不许故意撤离哦。"),
        ("purge",  "战后净化循环", "每打赢一场以骸，侵蚀 −2",
         "最后一个。打完仗它会自己过滤一遍以太。……哥，下周也要平安回来。"),
    ]
    LING_MOD_BY_ID = dict((m[0], m) for m in LING_MODS)

    ## B3：好感 ≥ REMOTE_SKILL_AFF 的她不在队里，也能在通讯里远程指导过她的专属格（侵蚀 +REMOTE_SKILL_CORR）
    SKILL_OWNER = {"W": "ellen", "V": "nicole", "Q": "anbi", "J": "zhuyuan"}
    REMOTE_LINES = {
        "W": "……要剪是吧。左边那根先剪，别碰右边的，会弹回来。",
        "V": "裂缝那里！对，往下数第三块砖，塞进去就跑！……炸药钱记你账上哦。",
        "Q": "接线盒在右下。红线接绿线。……对。三、二、一。",
        "J": "那是治安局的临时封锁。编号报给我……好，我这边远程解除了。只此一次！",
    }

    def remote_helper(c):
        """专属格 c 的远程帮手：她认识、好感够、不在队里（在队里的话就不叫远程了）。没有返回 None。"""
        g = SKILL_OWNER.get(c)
        girls = getattr(store, "girls", None) or {}
        s = girls.get(g)
        if not s or not s.get("met") or s.get("aff", 0) < getattr(store, "REMOTE_SKILL_AFF", 80):
            return None
        return g

    def upgrade_lv(uid):
        return getattr(store, "bangboo_lv", {}).get(uid, 0)

    def upgrade_price(uid):
        for u in BANGBOO_UPGRADES:
            if u[0] == uid:
                lv = upgrade_lv(uid)
                return u[3][lv] if lv < len(u[3]) else None
        return None

    def buy_upgrade(uid):
        price = upgrade_price(uid)
        if price is None or store.dennies < price:
            renpy.notify("丁尼不够" if price else "已经满级")
            return
        store.dennies -= price
        store.bangboo_lv[uid] = upgrade_lv(uid) + 1
        renpy.play("audio/sfx/coin.ogg", channel="sound")
        renpy.restart_interaction()

    def parse_floors(m):
        if isinstance(m, dict):
            m = m["floors"]
        floors = [m] if isinstance(m[0], str) else m
        return [[r.replace(ELEV_DOWN_CHAR, "_") for r in f] for f in floors]

    class HollowTV(object):
        def __init__(self, name, mission="", area="零号空洞 · 外围", agents=("ellen",), emult=1.0):
            ## name：HOLLOW_MAPS 里的地图名，或者直接给地图行列表（随机委托图，hollow_gen.rpy）
            ## emult：以骸属性倍率（随机委托按档位放大）
            self.args = (name, mission, area, tuple(agents), emult)
            self.name = name if isinstance(name, str) else "gen"
            self.mission = mission
            self.area = area
            self.agents = list(agents)
            self.emult = emult
            spec = HOLLOW_MAPS[name] if isinstance(name, str) else name
            self.floor_rows = parse_floors(spec)
            ## 塌方格：{(层, x, y): 第几步之后塌}；steps = 这一趟走了几步（含回头路）
            self.timers = dict(spec.get("timers", {})) if isinstance(spec, dict) else {}
            self.events = dict(spec.get("events", {})) if isinstance(spec, dict) else {}
            self.event_kind = None
            # D3 解谜机关（旧存档没有这些属性：读的地方一律 getattr 给默认值）
            sp = spec if isinstance(spec, dict) else {}
            self.gate = sp.get("gate")
            self.gate_week = max(1, min(4, getattr(store, "slot", 0) // 14 + 1))
            self.lamps = sp.get("lamps", 0)
            self.lm = 0
            self.levers = dict(sp.get("levers", {}))
            self.tele = dict(sp.get("tele", {}))
            self.fog = set(tuple(t) for t in sp.get("fog", ()))
            self.fog_clear = not self.fog
            self.fog_hint = False
            self.tele_flash = False
            self.steps = 0
            self.tv_run = renpy.random.random()   # 区分每一趟，新翻开的电视每趟都播开机（见 hollow_tv_anim.rpy）
            self.floors = []
            for f, rows in enumerate(self.floor_rows):
                cells = {}
                for y, r in enumerate(rows):
                    for x, c in enumerate(r):
                        if c != "#":
                            cells[(x, y)] = c
                        if c == "P":
                            self.pos = (x, y)
                            self.floor = f
                self.floors.append(cells)
            self.cells[self.pos] = "."
            self.prev = self.pos
            self.facing = 1           # 1 朝右, -1 朝左
            self.sw = 0               # 0: 红屏障升起、蓝屏障放下；1: 反过来
            self.has_key = False
            self.coins = 0
            self.seen_switch = False
            self.first_battle = True
            self.first_skill = set()
            self.seen_floors = [set() for _ in self.floors]
            # 塌方格开局就亮着：倒计时从进空洞算起，得让人一开始就看得见
            for (f, x, y) in self.timers:
                self.seen_floors[f].add((x, y))
            self.visited = {(self.floor, self.pos)}   # 伊埃斯踩过的格子：只有踏上新格子才涨侵蚀
            self.fresh = set()        # 这一步刚翻开的电视（播放开机动画）
            self.dim = True

            # 伊埃斯的改装
            self.atk_bonus = UPG_ATK * upgrade_lv("atk")
            self.def_bonus = UPG_DEF * upgrade_lv("def")
            hp_mult = 1.0 + UPG_HP * upgrade_lv("hp")
            self.corr_rate = 1.0 - 0.15 * upgrade_lv("filter")
            self.mods = tuple(getattr(store, "ling_mods", None) or ())
            self.remote_used = set()      # 这一趟用过远程技能的专属格种类（第一次弹台词，之后只提示）
            self.remote_last = None

            # 每位代理人独立的生命：[id, 当前, 上限]
            self.party = []
            for a in self.agents:
                mx = int(round(AGENTS[a]["hp"] * hp_mult))
                self.party.append([a, mx, mx])
            self.corruption = 0
            self.corr_acc = 0.0
            self.buffs = []
            self.last_battle = None
            self.boss_phase2 = None
            self.cam = self.cam_for(self.pos)
            self.cam_prev = self.cam
            self.reveal()
            self.fresh = set()

        def restart(self):
            return HollowTV(*self.args)

        ## ----- 当前层 -----
        @property
        def cells(self):
            return self.floors[self.floor]

        @property
        def seen(self):
            return self.seen_floors[self.floor]

        @property
        def rows(self):
            return self.floor_rows[self.floor]

        @property
        def cols(self):
            return max(len(r) for r in self.rows)

        @property
        def nrows(self):
            return len(self.rows)

        def floor_name(self):
            if len(self.floors) == 1:
                return ""
            return "%dF" % (self.floor + 1)

        ## ----- 小队 -----
        @property
        def hp(self):
            return sum(m[1] for m in self.party)

        @property
        def max_hp(self):
            return sum(m[2] for m in self.party)

        def alive(self, party=None):
            return [m for m in (party or self.party) if m[1] > 0]

        def calc_atk(self, alive):
            a = sum(AGENTS[m[0]]["atk"] for m in alive) + self.atk_bonus
            if self.corruption >= 50:
                a = int(a * 0.8)
            return a

        def calc_def(self, alive):
            return int(round(sum(AGENTS[m[0]]["defe"] for m in alive) / float(len(alive)))) + self.def_bonus

        @property
        def atk(self):
            al = self.alive()
            return self.calc_atk(al) if al else 0

        @property
        def defe(self):
            al = self.alive()
            return self.calc_def(al) if al else 0

        def eff_atk(self):
            return self.atk

        def member_name(self, m):
            return AGENTS[m[0]]["name"]

        ## ----- 战斗结算 -----
        def fight(self, stats, party):
            """一段战斗，原地修改 party（列表的拷贝）。我方先手；敌人每回合打当前生命最高的人；
            有人倒下后攻防按剩下的人重算。返回 (回合数, 是否打赢)。"""
            ehp = stats["hp"]
            rounds = 0
            while True:
                al = self.alive(party)
                if not al:
                    return rounds, False
                rounds += 1
                ehp -= max(1, self.calc_atk(al) - stats["defe"])
                if ehp <= 0:
                    return rounds, True
                target = max(al, key=lambda m: m[1])
                target[1] = max(0, target[1] - max(1, stats["atk"] - self.calc_def(al)))

        def simulate(self, c, p=None, floor=None):
            """踩上以骸格的完整结算（首领各段连算，保留两个结算窗口）。返回 dict 或 None。"""
            e = ENEMIES.get(c)
            if e is None:
                return None
            gate = (c == "X" and p is not None
                    and getattr(self, "gate", None) == (self.floor if floor is None else floor, p[0], p[1]))
            if gate:
                week = getattr(self, "gate_week", 1)
                e = GATE_STATS[self.agents[0]][week - 1]
            party = [list(m) for m in self.party]
            before = sum(m[1] for m in party)
            phases = []
            won = True
            for st in e.get("phases", [e]):
                if st.get("chip_only") and not getattr(store, "chip_on", False):
                    continue
                if gate:
                    st = dict(st)
                elif c == "Z":
                    st = gen_boss_stats(st, getattr(self, "emult", 1.0))
                else:
                    st = gen_enemy_stats(st, getattr(self, "emult", 1.0))
                hp0 = sum(m[1] for m in party)
                alive0 = set(m[0] for m in party if m[1] > 0)
                rounds, ok = self.fight(st, party)
                phases.append(dict(rounds=rounds, taken=hp0 - sum(m[1] for m in party),
                                   hp=sum(m[1] for m in party),
                                   down=[AGENTS[m[0]]["name"] for m in party if m[1] <= 0 and m[0] in alive0]))
                if not ok:
                    won = False
                    break
            # 第三段连续战斗，合并进第二个结算窗口，保留原来的剧情接口。
            if len(phases) > 2:
                tail = phases.pop()
                phases[-1]["rounds"] += tail["rounds"]
                phases[-1]["taken"] += tail["taken"]
                phases[-1]["down"] += tail["down"]
                phases[-1]["hp"] = tail["hp"]
            return dict(won=won, taken=before - sum(m[1] for m in party), party=party, phases=phases)

        def preview(self, c, p=None, floor=None):
            """兼容旧接口：(回合数, 预计扣血)；打不过时扣血记为当前生命。"""
            s = self.simulate(c, p, floor)
            if s is None:
                return None
            return sum(p["rounds"] for p in s["phases"]), (s["taken"] if s["won"] else self.hp)

        ## ----- 生命变化 -----
        def hurt(self, n):
            """陷阱、高侵蚀：伤害落在当前生命最高的人身上。"""
            al = self.alive()
            if al:
                t = max(al, key=lambda m: m[1])
                t[1] = max(0, t[1] - n)

        def heal(self, n, revive=False):
            for m in self.party:
                if m[1] > 0 or revive:
                    m[1] = min(m[2], m[1] + n)

        def heal_pct(self, pct, revive=False):
            for m in self.party:
                if m[1] > 0 or revive:
                    m[1] = min(m[2], m[1] + int(m[2] * pct))

        def gain(self, n):
            if "greed" in self.buffs:
                n = int(n * 1.5)
            self.coins += n
            return n

        def pop(self, txt, color):
            """E6：在伊埃斯站的这台电视上飘一个数字（捡丁尼、开宝箱、治疗、陷阱）。下一步清掉。"""
            self.pop_n = getattr(self, "pop_n", 0) + 1
            self.pops = list(getattr(self, "pops", [])) + [(self.pop_n, self.pos, txt, color)]

        def apply(self, bid):
            if bid == "atk":
                self.atk_bonus += 8
            elif bid == "def":
                self.def_bonus += 4
            elif bid == "hp":
                for m in self.party:
                    m[2] += 20
                    if m[1] > 0:
                        m[1] += 20
            self.buffs.append(bid)

        def roll_resonium(self):
            pool = [r for r in RESONIUM if r[0] in ("atk", "def", "hp") or r[0] not in self.buffs]
            return random.sample(pool, min(3, len(pool)))

        def buy(self, item):
            iid, name, desc, price = item
            if self.coins < price:
                renpy.notify("丁尼不够")
                return
            self.coins -= price
            if iid == "heal":
                self.heal(30, revive=True)
            elif iid == "atk":
                self.atk_bonus += 6
            elif iid == "def":
                self.def_bonus += 3
            elif iid == "clean":
                self.corruption = max(0, self.corruption - 30)
            renpy.play("audio/sfx/coin.ogg", channel="sound")
            renpy.restart_interaction()

        def buff_names(self):
            names = dict((r[0], r[1]) for r in RESONIUM)
            return [names[b] for b in self.buffs]

        ## ----- 地图 -----
        def reveal(self):
            px, py = self.pos
            r = 2 if "radar" in getattr(self, "mods", ()) else 1
            fog = () if getattr(self, "fog_clear", True) else getattr(self, "fog", ())
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    p = (px + dx, py + dy)
                    if p in self.cells and p not in self.seen:
                        # D3 雪花区（没点亮）：只翻开脚下那一格
                        if p != self.pos and (self.floor, p[0], p[1]) in fog:
                            continue
                        self.seen.add(p)
                        self.fresh.add(p)

        def in_fog(self, p, floor=None):
            """格子 p 在还没点亮的雪花区里（界面用：画成信号差的样子）。"""
            f = self.floor if floor is None else floor
            return not getattr(self, "fog_clear", True) and (f, p[0], p[1]) in getattr(self, "fog", ())

        def lamps_full(self):
            return getattr(self, "lm", 0) == (1 << getattr(self, "lamps", 0)) - 1

        def tele_ids(self):
            """传送点配对的编号：同一对编号相同，从 1 开始，按坐标排序（固定不变）。{(层, x, y): 编号}"""
            out = {}
            for a in sorted(getattr(self, "tele", {})):
                if a not in out:
                    out[a] = out[self.tele[a]] = len(set(out.values())) + 1
            return out

        def deco(self, p):
            """界面叠加信息：灯门 {"lamps": n, "on": 亮着的灯}；拉杆 {"lamps": n, "mask": 它连着的灯}；
            传送点 {"pair": 编号}；没翻开或别的格子 None。"""
            if p not in self.seen:
                return None
            c = self.cells.get(p)
            n = getattr(self, "lamps", 0)
            if c == "D":
                return {"lamps": n, "on": getattr(self, "lm", 0)}
            if c == "Y":
                return {"lamps": n, "mask": getattr(self, "levers", {}).get((self.floor, p[0], p[1]), 0)}
            if c == "@":
                return {"pair": self.tele_ids().get((self.floor, p[0], p[1]))}
            return None

        def eth_of(self, c, p, floor=None):
            """以骸格 c（E / X / Z）在 p 上是哪种以骸：(id, 名字)。按地图原样 + 层 + 坐标算，固定不变。"""
            f = self.floor if floor is None else floor
            sid = ETH_STORY.get((self.name, f, p[0], p[1]))
            if sid:
                return (sid, ETH_BY_ID[sid])
            lst = ETHEREALS[c]
            key = "%s|%d|%d|%d" % ("/".join("".join(r) for r in self.floor_rows), f, p[0], p[1])
            return lst[zlib.crc32(key.encode("utf-8")) % len(lst)]

        def tile(self, p):
            if p not in self.seen:
                return "tv_static"
            c = self.cells[p]
            if c in ETHEREALS:
                return "tv/eth/%s.png" % self.eth_of(c, p)[0]
            ## F1：突发事件格翻开后显示「！」（用户 12-06 要求标出来）；踩过一次事件就没了，变回普通路
            if c == "." and (self.floor, p[0], p[1]) in getattr(self, "events", {}):
                return "tv/event.png"
            return {
                ".": "tv/path.png", "!": "tv/event.png", "E": "tv/enemy.png", "X": "tv/elite.png",
                "Z": "tv/boss.png", "$": "tv/coin.png", "K": "tv/key.png", "L": "tv/gate_locked.png",
                "l": "tv/gate_open.png", "G": "tv/goal.png", "C": "tv/chest.png", "c": "tv/chest_open.png",
                "H": "tv/heal.png", "h": "tv/path.png", "T": "tv/trap.png", "M": "tv/shop.png",
                "U": "tv/resonium.png", "W": "tv/wire.png", "w": "tv/wire_cut.png",
                "V": "tv/crack.png", "v": "tv/crack_open.png",
                "Q": "tv/shock.png", "q": "tv/shock_on.png", "J": "tv/cordon.png", "j": "tv/cordon_open.png",
                "^": "tv/elev_up.png", "_": "tv/elev_down.png",
                "→": "tv/oneway_r.png", "←": "tv/oneway_l.png", "↓": "tv/oneway_d.png", "↑": "tv/oneway_u.png",
                COLLAPSE: "tv/collapse.png", COLLAPSED: "tv/collapsed.png",
                "S": "tv/switch%d.png" % self.sw,
                "R": "tv/red_%s.png" % ("closed" if self.sw == 0 else "open"),
                "B": "tv/blue_%s.png" % ("closed" if self.sw == 1 else "open"),
                "Y": "tv/lever.png", "D": "tv/lamp_door_open.png" if self.lamps_full() else "tv/lamp_door.png",
                "@": "tv/tele.png", "I": "tv/tower_on.png" if getattr(self, "fog_clear", True) else "tv/tower.png",
            }[c]

        def badge(self, p):
            """以骸格下方的预计扣血标签：(文字, 颜色)。"""
            if p not in self.seen:
                return None
            if self.cells[p] == COLLAPSE:
                left = self.collapse_left(p)
                return ("剩 %d 步" % left, "#ffb347") if left > 0 else ("快塌了", "#ff3b55")
            s = self.simulate(self.cells[p], p)
            if s is None:
                return None
            if not s["won"]:
                return ("打不过", "#ff3b55")
            if any(ph["down"] for ph in s["phases"]):
                return ("−%d 有人倒下" % s["taken"], "#ffb347")
            return ("−%d" % s["taken"], "#ffffff")

        def passable(self, p):
            c = self.cells.get(p)
            if c is None or c == COLLAPSED:
                return False
            if c == "R" and self.sw == 0:
                return False
            if c == "B" and self.sw == 1:
                return False
            if c == "D" and not self.lamps_full():
                return False
            if c in SKILL_TILES and not self.has_skill(c):
                return False
            return True

        def has_skill(self, c):
            return self.party_skill(c) or remote_helper(c) is not None

        def party_skill(self, c):
            return any(AGENTS[m[0]]["skill"] == c for m in self.alive())

        def cam_for(self, p):
            vw, vh = 1920, VIEW_BOTTOM - VIEW_TOP
            mw, mh = self.cols * TV_W, self.nrows * TV_H
            if mw <= vw - 120:
                ox = (vw - mw) // 2
            else:
                ox = vw // 2 - (p[0] * TV_W + TV_W // 2)
                ox = max(vw - mw - 60, min(60, ox))
            if mh <= vh:
                oy = VIEW_TOP + (vh - mh) // 2
            else:
                oy = VIEW_TOP + vh // 2 - (p[1] * TV_H + TV_H // 2)
                oy = max(VIEW_BOTTOM - mh, min(VIEW_TOP, oy))
            return (ox, oy)

        def warp(self, floor, pos):
            """开发 / 测试用：直接把伊埃斯放到某层某格。"""
            self.floor = floor
            self.pos = self.prev = pos
            self.cam = self.cam_prev = self.cam_for(pos)
            self.fresh = set()
            self.reveal()
            renpy.restart_interaction()

        ## ----- 移动 -----
        def bump(self):
            renpy.play("audio/sfx/bump.ogg", channel="sound")

        def step(self, dx, dy):
            if dx:
                self.facing = dx
            n = (self.pos[0] + dx, self.pos[1] + dy)
            c = self.cells.get(n)
            if c is None:
                return None
            if c in SKILL_TILES and not self.has_skill(c):
                self.bump()
                renpy.notify(SKILL_HINT[c])
                return None
            # D1：单向门、塌方格
            if ONEWAY_DIR.get(self.cells.get(self.pos), (dx, dy)) != (dx, dy):
                self.bump()
                renpy.notify("单向门：只能顺着箭头走")
                return None
            if ONEWAY_DIR.get(c, (dx, dy)) != (dx, dy):
                self.bump()
                renpy.notify("单向门：这一边过不去，得从箭头那头绕过来")
                return None
            if c == COLLAPSED:
                self.bump()
                renpy.notify("塌了，过不去")
                return None
            if c == "D" and not self.lamps_full():
                self.bump()
                renpy.notify(PUZZLE_TEXT["door_closed"])
                return None
            if not self.passable(n):
                self.bump()
                return None
            if c == "L" and not self.has_key:
                self.bump()
                return "locked"
            s = self.simulate(c, n)
            if s is not None and not s["won"]:
                self.bump()
                renpy.notify("打不过……先去变强吧（按 R 撤离）")
                return None

            # 真正移动
            self.fresh = set()
            self.pops = []
            self.tele_flash = False
            self.prev = self.pos
            self.cam_prev = self.cam
            self.pos = n
            self.cam = self.cam_for(n)
            self.reveal()
            renpy.play("audio/sfx/step.ogg", channel="sound")
            self.steps = getattr(self, "steps", 0) + 1
            ev_key = (self.floor, n[0], n[1])
            ev = self.enter(n, c, s)
            self.crumble()
            # D2：突发事件（只在普通路上，踩过一次就没了）
            k = getattr(self, "events", {}).pop(ev_key, None)
            if k is not None and ev is None:
                self.event_kind = k
                ev = "event"
            # D3：第一次走进没点亮的雪花区，提示一次
            if ev is None and self.in_fog(self.pos) and not getattr(self, "fog_hint", False):
                self.fog_hint = True
                renpy.notify(PUZZLE_TEXT["fog"])

            # 侵蚀：只有踏上没走过的格子才涨（走回头路不涨）；传送、坐电梯按最后站到的那一格算
            if not hasattr(self, "visited"):
                self.visited = set()
            here = (self.floor, self.pos)
            new_tile = here not in self.visited
            self.visited.add(here)
            before = self.corruption
            if new_tile:
                rate = self.corr_rate * (0.5 if "purify" in self.buffs else 1.0)
                self.corr_acc += rate
                while self.corr_acc >= 1.0:
                    self.corr_acc -= 1.0
                    self.corruption += 1
            for lv, msg in ((50, "侵蚀 50：攻击下降"), (80, "侵蚀 80：每探索一格新地块都会受伤")):
                if before < lv <= self.corruption:
                    renpy.notify(msg)
            if new_tile and self.corruption >= 80 and ev != "goal":
                self.hurt(3)
            if ev != "goal" and (not self.alive() or self.corruption >= 100):
                return "evac"
            if ev is None:
                renpy.restart_interaction()
            return ev

        def collapse_left(self, p, floor=None):
            """塌方格 p 还剩几步：剩 1 步 = 下一步还能踩上去。"""
            f = self.floor if floor is None else floor
            return getattr(self, "timers", {}).get((f, p[0], p[1]), 0) - getattr(self, "steps", 0)

        def crumble(self):
            """到点的塌方格塌掉（伊埃斯正站在上面的，等她离开再塌）。"""
            hit = False
            for (f, x, y), t in getattr(self, "timers", {}).items():
                cs = self.floors[f]
                if cs.get((x, y)) == COLLAPSE and self.steps >= t and (f, (x, y)) != (self.floor, self.pos):
                    cs[(x, y)] = COLLAPSED
                    hit = hit or f == self.floor
            if hit:
                renpy.play("audio/sfx/bump.ogg", channel="sound")
                renpy.notify("塌方！那条近路断了")

        def change_floor(self, d):
            self.floor += d
            if hasattr(self, "visited"):
                self.visited.add((self.floor, self.pos))
            self.prev = self.pos
            self.cam = self.cam_prev = self.cam_for(self.pos)
            self.fresh = set()
            self.reveal()
            renpy.play("audio/sfx/switch.ogg", channel="sound")
            renpy.notify("电梯：%s" % self.floor_name())
            return "floor"

        def enter(self, n, c, sim=None):
            if c == "$":
                self.cells[n] = "."
                renpy.play("audio/sfx/coin.ogg", channel="sound")
                got = self.gain(500)
                renpy.notify("获得 %d 丁尼" % got)
                self.pop("+%d" % got, "#ffd66b")
            elif c == "!":
                self.cells[n] = "."
                return "talk"
            elif c in ENEMIES:
                e = ENEMIES[c]
                sim = sim or self.simulate(c, n)
                self.party = sim["party"]
                got = self.gain(e["reward"])
                if "regen" in self.buffs:
                    self.heal(8)
                if "purge" in getattr(self, "mods", ()):
                    self.corruption = max(0, self.corruption - 2)
                self.cells[n] = "."
                eid, ename = self.eth_of(c, n)
                infos = []
                for k, ph in enumerate(sim["phases"]):
                    infos.append(dict(name=ename, kind=e["kind"], phase=k + 1, nphase=len(sim["phases"]),
                                      rounds=ph["rounds"], taken=ph["taken"], down=ph["down"],
                                      reward=got if k == len(sim["phases"]) - 1 else 0,
                                      hp=ph["hp"], max_hp=self.max_hp, tile="tv/eth/%s.png" % eid))
                self.last_battle = infos[0]
                self.boss_phase2 = infos[1] if len(infos) > 1 else None
                if e["kind"] == "fight" and self.first_battle:
                    self.first_battle = False
                    return "battle"
                return e["kind"]
            elif c == "K":
                self.cells[n] = "."
                self.has_key = True
                return "key"
            elif c == "L":
                self.cells[n] = "l"
                renpy.play("audio/sfx/select.ogg", channel="sound")
                return "gate"
            elif c == "S":
                self.sw = 1 - self.sw
                renpy.play("audio/sfx/switch.ogg", channel="sound")
                if not self.seen_switch:
                    self.seen_switch = True
                    return "switch"
            elif c == "C":
                self.cells[n] = "c"
                renpy.play("audio/sfx/coin.ogg", channel="sound")
                if random.random() < 0.5:
                    got = self.gain(random.choice((300, 400, 600)))
                    renpy.notify("宝箱：获得 %d 丁尼" % got)
                    self.pop("+%d" % got, "#ffd66b")
                else:
                    return "resonium"
            elif c == "U":
                self.cells[n] = "."
                return "resonium"
            elif c == "H":
                self.cells[n] = "h"
                self.heal_pct(0.4, revive=True)
                renpy.notify("治疗站：全员回复了生命")
                self.pop("回复", "#7fe0a0")
            elif c == "T":
                self.cells[n] = "."
                self.bump()
                if "shield" in getattr(self, "mods", ()):
                    self.corruption += 2
                    renpy.notify("陷阱！防陷阱底盘挡住了，侵蚀 +2")
                    self.pop("侵蚀 +2", "#c58cff")
                else:
                    self.hurt(15)
                    self.corruption += 5
                    renpy.notify("陷阱！生命 −15，侵蚀 +5")
                    self.pop("−15", "#ff5b6b")
                    self.pop("侵蚀 +5", "#c58cff")
            elif c == "M":
                return "shop"
            elif c in SKILL_TILES:
                self.cells[n] = c.lower()
                renpy.play("audio/sfx/select.ogg", channel="sound")
                if not self.party_skill(c):
                    # B3：远程指导。侵蚀 +1；这一趟第一次用时她在通讯里说一句，之后只弹提示
                    g = remote_helper(c)
                    self.corruption += getattr(store, "REMOTE_SKILL_CORR", 1)
                    if not hasattr(self, "remote_used"):
                        self.remote_used = set()
                    if c not in self.remote_used:
                        self.remote_used.add(c)
                        self.remote_last = (g, REMOTE_LINES[c])
                        return "remote"
                    renpy.notify("%s远程指导（侵蚀 +%d）" % (AGENTS[g]["name"], getattr(store, "REMOTE_SKILL_CORR", 1)))
                    return None
                if c not in self.first_skill:
                    self.first_skill.add(c)
                    return SKILL_EVENT[c]
            elif c in ONEWAY_DIR:
                renpy.notify("单向门：过去就回不了头")
            elif c == COLLAPSE:
                renpy.notify("地板在掉渣，别停")
            elif c == "^":
                return self.change_floor(1)
            elif c == "_":
                return self.change_floor(-1)
            elif c == "Y":
                # D3 拉杆：连着的灯全部切换一次
                self.lm = getattr(self, "lm", 0) ^ getattr(self, "levers", {}).get((self.floor, n[0], n[1]), 0)
                renpy.play("audio/sfx/switch.ogg", channel="sound")
                renpy.notify(PUZZLE_TEXT["all_on"] if self.lamps_full() else PUZZLE_TEXT["lever"])
            elif c == "@":
                # D3 传送点：直接出现在配对的那一格（不滑过去），可以跨层
                pair = getattr(self, "tele", {}).get((self.floor, n[0], n[1]))
                if pair:
                    old = self.floor
                    self.floor = pair[0]
                    self.pos = self.prev = (pair[1], pair[2])
                    self.cam = self.cam_prev = self.cam_for(self.pos)
                    self.fresh = set()
                    self.reveal()
                    self.tele_flash = True
                    renpy.play("audio/sfx/switch.ogg", channel="sound")
                    renpy.notify(PUZZLE_TEXT["tele"] + ("　%s" % self.floor_name() if self.floor != old else ""))
                    if self.floor != old:
                        return "floor"          # 跨层：和坐电梯一样，整面电视墙淡入淡出
            elif c == "I":
                # D3 信号塔：整片雪花区亮起来
                if not getattr(self, "fog_clear", True):
                    self.fog_clear = True
                    for (f, x, y) in getattr(self, "fog", ()):
                        if (x, y) not in self.seen_floors[f]:
                            self.seen_floors[f].add((x, y))
                            if f == self.floor:
                                self.fresh.add((x, y))
                    renpy.play("audio/sfx/select.ogg", channel="sound")
                    renpy.notify(PUZZLE_TEXT["tower"])
            elif c == "G":
                renpy.play("audio/sfx/clear.ogg", channel="sound")
                return "goal"
            return None

        def tile_img(self, c, p=None):
            if p is not None:
                return "tv/eth/%s.png" % self.eth_of(c, p)[0]
            return {"E": "tv/enemy.png", "X": "tv/elite.png", "Z": "tv/boss.png"}[c]


default bangboo_lv = {}


image tv_static:
    "tv/static0.png"
    0.08
    "tv/static1.png"
    0.08
    "tv/static2.png"
    0.08
    repeat


## 镜头平移：参数变了 ATL 就会重新播放，所以每走一步都从上一位置滑到新位置
transform hx_cam(a, b):
    pos a
    easein 0.18 pos b

## 伊埃斯：从上一格滑到这一格，同时小跳一下；站着的时候轻轻上下浮
transform hx_pawn(a, b):
    pos a
    parallel:
        linear 0.14 pos b
    parallel:
        easeout 0.07 yoffset -14
        easein 0.07 yoffset 0
        block:
            easeout 0.6 yoffset -3
            easein 0.6 yoffset 0
            repeat

transform hx_pop:
    zoom 0.85 alpha 0.0
    easeout 0.15 zoom 1.0 alpha 1.0

## E6：飘字（参数 pid 变了就重新播）
transform hx_rise(pid):
    xanchor 0.5 yanchor 1.0 alpha 0.0 zoom 0.6 yoffset 0
    parallel:
        easeout 0.18 alpha 1.0 zoom 1.15
        easein 0.12 zoom 1.0
        pause 0.6
        linear 0.35 alpha 0.0
    parallel:
        easeout 1.2 yoffset -46

## D3 传送：落脚的那台电视闪一下
transform hx_flash:
    alpha 0.85
    linear 0.4 alpha 0.0


## 电视墙本体（剧情对话时也挂在 master 层当背景，不销毁，只切换压暗）
screen hollow_board(hx):
    layer "master"
    zorder 1
    add "bg hollow"
    fixed:
        at hx_cam(hx.cam_prev, hx.cam)
        xysize (hx.cols * TV_W, hx.nrows * TV_H)
        for p in hx.cells:
            $ tx, ty = p[0] * TV_W, p[1] * TV_H
            ## E6：C 插画风电视 + 逐帧动画（hollow_tv_anim.rpy）；这一步刚翻开的先播开机
            add TVTile(hx.tile(p), tv_phase(p), (getattr(hx, "tv_run", 0), getattr(hx, "steps", 0), hx.floor, p) if p in hx.fresh else None) pos (tx, ty)
            $ b = hx.badge(p)
            if b:
                text b[0] pos (tx + TV_W // 2, ty + TV_H - 30) xanchor 0.5 style "hx_badge" color b[1]
            ## D3：灯门上的灯（亮 / 灭）、拉杆连着哪几盏（橙色小菱形）、传送点配对编号、没点亮的雪花区
            $ dc = hx.deco(p)
            if dc and "lamps" in dc:
                for i in range(dc["lamps"]):
                    $ lx = tx + TV_W // 2 + int((i - (dc["lamps"] - 1) / 2.0) * 26) - 11
                    if "on" in dc:
                        add ("tv/lamp_on.png" if dc["on"] >> i & 1 else "tv/lamp_off.png") pos (lx, ty + 12)
                    elif dc["mask"] >> i & 1:
                        add "tv/lamp_link.png" pos (lx, ty + 16)
                    else:
                        add "tv/lamp_off.png" pos (lx, ty + 16) alpha 0.35
            elif dc and dc.get("pair"):
                text str(dc["pair"]) pos (tx + TV_W - 30, ty + 14) style "hx_badge" color "#7fe8ff"
            if p not in hx.seen and hx.in_fog(p):
                add "tv/fog.png" pos (tx, ty)
        add "tv/anim/cursor.png" pos (hx.pos[0] * TV_W - 4, hx.pos[1] * TV_H - 4) at hx_cursor_glow
        if getattr(hx, "tele_flash", False):
            add Solid("#bff6ff") pos (hx.pos[0] * TV_W + 10, hx.pos[1] * TV_H + 8) xysize (TV_W - 20, TV_H - 22) at hx_flash
        ## E6：捡丁尼、开宝箱、治疗、陷阱时，数字从这台电视上飘起来
        for i, (pid, pp, ptxt, pcol) in enumerate(getattr(hx, "pops", ())):
            text ptxt style "hx_pop_num" color pcol pos (pp[0] * TV_W + TV_W // 2, pp[1] * TV_H + 6 - i * 34) at hx_rise(pid)
        add ("tv/eous.png" if hx.facing > 0 else "tv/eous_l.png"):
            at hx_pawn((hx.prev[0] * TV_W + 24, hx.prev[1] * TV_H - 22), (hx.pos[0] * TV_W + 24, hx.pos[1] * TV_H - 22))
    if getattr(hx, "dim", True):
        add Solid("#000000a0")


screen hollow_tv(hx):
    modal True

    ## 1.0.1：层数挪到第二行，长地名加层数会钻到右边的数值面板底下
    text hx.area style "hx_title" xpos 60 ypos 30
    text ((hx.floor_name() + "　·　" if hx.floor_name() else "") + "委托：" + hx.mission) style "hx_sub" xpos 60 ypos 92

    ## 小队：每位代理人一条生命
    frame:
        style "hx_panel"
        xpos 640 ypos 18
        vbox:
            spacing 2
            hbox:
                spacing 14
                text "攻 [hx.atk]  防 [hx.defe]" style "hx_stat"
                text "侵蚀" style "hx_small" yalign 0.5
                bar value StaticValue(min(100, hx.corruption), 100) style "hx_corr_bar" xsize 200
                text "[hx.corruption]" style "hx_small" yalign 0.5 color ("#ff3b55" if hx.corruption >= 80 else "#ffb347" if hx.corruption >= 50 else "#ffffff")
            for m in hx.party:
                hbox:
                    spacing 10
                    text AGENTS[m[0]]["name"] style "hx_small" min_width 64 color ("#6a5a5e" if m[1] <= 0 else "#ffffff")
                    bar value StaticValue(m[1], m[2]) style "hx_hp_bar"
                    text ("倒下" if m[1] <= 0 else "%d/%d" % (m[1], m[2])) style "hx_small" color ("#ff3b55" if m[1] <= 0 else "#ffffff")

    ## 丁尼、门禁卡、共鸣、灯门（D3）
    frame:
        style "hx_panel"
        xalign 1.0 xoffset -50 ypos 18
        vbox:
            spacing 4
            hbox:
                spacing 10
                add "tv/ui/dinny.png" yalign 0.5
                text "[hx.coins]" style "hx_stat" size 40 color "#ffd66b" yalign 0.5
            text ("门禁卡  ✓" if hx.has_key else "门禁卡  —") style "hx_stat" size 28
            if hx.buffs:
                text ("共鸣  " + "、".join(hx.buff_names())) style "hx_small" size 24
            if getattr(hx, "lamps", 0):
                hbox:
                    spacing 6
                    text "灯门" style "hx_small" yalign 0.5
                    for i in range(hx.lamps):
                        add ("tv/lamp_on.png" if hx.lm >> i & 1 else "tv/lamp_off.png") yalign 0.5

    text "方向键 / WASD 移动　·　以骸格下方是预计扣血　·　R 主动撤离　·　全员倒下或侵蚀满 100 会被强制撤离" style "hx_hint" xalign 0.5 yalign 1.0 yoffset -30

    ## B4：主动撤离。第 3 档出口有守门精英、最终战首领都可能「打不过」，不给撤离就会困在图里
    textbutton "撤离" style "hx_retreat" action hx_retreat_confirm(hx)
    key "r" action hx_retreat_confirm(hx)
    key "R" action hx_retreat_confirm(hx)

    key "K_UP" action Function(hx.step, 0, -1)
    key "K_DOWN" action Function(hx.step, 0, 1)
    key "K_LEFT" action Function(hx.step, -1, 0)
    key "K_RIGHT" action Function(hx.step, 1, 0)
    ## 1.0.1：按键位绑定，开着大写锁定或按着 Shift 也能走
    key "K_w" action Function(hx.step, 0, -1)
    key "K_s" action Function(hx.step, 0, 1)
    key "K_a" action Function(hx.step, -1, 0)
    key "K_d" action Function(hx.step, 1, 0)


## 战斗结算小窗：一两秒自动关闭，点一下也能关
screen hx_battle(info):
    modal True
    timer 1.8 action Return()
    button:
        xfill True yfill True
        background None
        action Return()
    frame:
        at hx_pop
        style "hx_card"
        xalign 0.5 yalign 0.45
        vbox:
            spacing 10
            xalign 0.5
            $ title = {"fight": "遭遇以骸 · %s", "elite": "精英以骸 · %s！", "boss": "首领战 · %s！"}[info["kind"]] % info["name"]
            if info.get("nphase", 1) > 1:
                $ title = "首领战 · %s · 第 %d 段%s" % (info["name"], info["phase"], "（狂暴）" if info["phase"] > 1 else "")
            text title style "hx_title" xalign 0.5
            hbox:
                spacing 36
                xalign 0.5
                add "tv/eous.png" yalign 0.5
                text "VS" style "hx_title" yalign 0.5 color "#ffffff"
                add TVTile(info["tile"]) yalign 0.5
            if info.get("phase", 1) < info.get("nphase", 1):
                text ("%s 退了一步……（%d 回合）" % (info["name"], info["rounds"])) style "hx_stat" xalign 0.5
            else:
                text ("%s 被击退（%d 回合）" % (info["name"], info["rounds"])) style "hx_stat" xalign 0.5
            hbox:
                spacing 40
                xalign 0.5
                text ("生命 −%d" % info["taken"]) style "hx_stat" color "#ff6b7d"
                if info["reward"]:
                    text ("丁尼 +%d" % info["reward"]) style "hx_stat" color "#ffd66b"
            if info.get("down"):
                text ("、".join(info["down"]) + " 倒下了") style "hx_stat" xalign 0.5 color "#ffb347"
            bar value StaticValue(max(0, info["hp"]), info["max_hp"]) style "hx_hp_bar" xalign 0.5


## 共鸣：三选一
screen hx_resonium(hx, choices):
    modal True
    add Solid("#000000b0")
    for i, ch in enumerate(choices):
        key str(i + 1) action [Function(hx.apply, ch[0]), Return(ch[0])]
    vbox:
        at hx_pop
        xalign 0.5 yalign 0.45 spacing 30
        text "共鸣 · 三选一（点击或按 1 / 2 / 3）" style "hx_title" xalign 0.5
        hbox:
            spacing 40
            for bid, name, desc in choices:
                button:
                    style "hx_choice_card"
                    action [Function(hx.apply, bid), Return(bid)]
                    vbox:
                        spacing 16
                        xalign 0.5
                        add TVTile("tv/resonium.png") xalign 0.5
                        text name style "hx_stat" xalign 0.5 color "#ffc45a"
                        text desc style "hx_small" xalign 0.5 text_align 0.5


## 邦布商店：店员邦布（会动的商店电视）+ 四张商品卡，点卡片买
screen hx_shop(hx):
    modal True
    add Solid("#000000b0")
    key "game_menu" action Return()
    frame:
        at hx_pop
        style "hx_card"
        xalign 0.5 yalign 0.45
        xsize 1320
        vbox:
            spacing 26
            hbox:
                spacing 34
                add TVTile("tv/shop.png") zoom 1.25 yalign 0.5
                vbox:
                    yalign 0.5 spacing 8
                    text "邦布商店" style "hx_title" size 60
                    text "店员邦布：「嗯呐嗯呐！」" style "hx_sub" size 28
                hbox:
                    xalign 1.0 xfill True yalign 0.5
                    hbox:
                        xalign 1.0 spacing 12
                        add "tv/ui/dinny.png" yalign 0.5
                        text "[hx.coins]" style "hx_stat" size 46 color "#ffde78" yalign 0.5
            hbox:
                spacing 26 xalign 0.5
                for item in SHOP:
                    $ _eff = item[2].replace("）", "").split("（")
                    button:
                        style "hx_item_card"
                        action Function(hx.buy, item)
                        sensitive hx.coins >= item[3]
                        alt "%s　%s　%d 丁尼" % (item[1], item[2], item[3])
                        vbox:
                            xalign 0.5 spacing 10
                            add ("tv/ui/item_%s.png" % item[0]) xalign 0.5
                            text item[1] style "hx_item_name" xalign 0.5
                            text _eff[0] style "hx_item_eff" xalign 0.5
                            text (_eff[1] if len(_eff) > 1 else " ") style "hx_item_eff" size 22 xalign 0.5
                            frame:
                                style "hx_price"
                                xalign 0.5
                                hbox:
                                    xalign 0.5 spacing 8
                                    add "tv/ui/dinny_s.png" yalign 0.5
                                    text str(item[3]) style "hx_stat" color "#ffde78" yalign 0.5
            hbox:
                xalign 0.5 spacing 40
                text "点商品购买　·　Esc 离开" style "hx_hint" yalign 0.5
                textbutton "离开":
                    style "hx_leave_btn"
                    action Return()


## 伊埃斯改装（邦布升级）：日程的夜晚界面里打开，花的是录像店的丁尼
screen bangboo_upgrade():
    modal True
    zorder 50
    add Solid("#000000c0")
    frame:
        at hx_pop
        style "hx_card"
        xalign 0.5 yalign 0.45
        vbox:
            spacing 14
            text "伊埃斯改装" style "hx_title" xalign 0.5
            hbox:
                xalign 0.5 spacing 12
                text "持有丁尼" style "hx_stat" yalign 0.5 color "#ffd66b"
                add "tv/ui/dinny_s.png" yalign 0.5
                text "[dennies]" style "hx_stat" yalign 0.5 color "#ffd66b"
            for uid, uname, udesc, prices in BANGBOO_UPGRADES:
                $ lv = upgrade_lv(uid)
                $ price = upgrade_price(uid)
                textbutton ("%s Lv%d　·　%s　·　%s" % (uname, lv, udesc, ("%d 丁尼" % price) if price else "已满级")):
                    style "hx_shop_btn"
                    action Function(buy_upgrade, uid)
                    sensitive (price is not None and dennies >= price)
            null height 4
            text "玲的特殊改件（每周日交齐房租送一个）" style "hx_stat" xalign 0.5 color "#ff9ec7"
            for mid, mname, mdesc, _ in LING_MODS:
                if mid in ling_mods:
                    text ("✓ %s　·　%s" % (mname, mdesc)) style "hx_stat" color "#7fe0c8" size 26
                else:
                    text ("？ 还没拿到") style "hx_stat" color "#7a6a6e" size 26
            textbutton "完成":
                style "hx_shop_btn"
                xalign 0.5
                action Hide("bangboo_upgrade")


## E6：C 插画风（金色标题、深色圆角框 + 金色细边；框图由 tools/tv_anim_make.py ui 画在 images/tv/ui/）
style hx_title:
    font gui.name_text_font
    size 52
    color "#ffc45a"
    outlines [(4, "#000000", 0, 0)]
style hx_sub:
    font gui.text_font
    size 30
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style hx_stat:
    font gui.text_font
    size 32
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style hx_small:
    font gui.text_font
    size 26
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style hx_retreat is button:
    xalign 1.0 yalign 1.0 xoffset -50 yoffset -18
    padding (28, 10, 28, 10)
    background Solid("#2a1418d8")
    hover_background Solid("#e8384f")
style hx_retreat_text:
    font gui.text_font
    size 30
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style hx_hint:
    font gui.text_font
    size 26
    color "#e6dcd2"
    outlines [(3, "#000000", 0, 0)]
style hx_badge:
    font gui.text_font
    size 24
    outlines [(3, "#000000", 0, 0)]
style hx_pop_num:
    font gui.name_text_font
    size 38
    outlines [(4, "#000000", 0, 0)]
style hx_panel:
    background Frame("tv/ui/panel.png", 16, 16)
    padding (22, 10, 22, 12)
style hx_card:
    background Frame("tv/ui/card.png", 24, 24)
    padding (60, 36, 60, 40)
    xminimum 760
style hx_hp_bar:
    xsize 300
    ysize 20
    yalign 0.5
    left_bar Frame("tv/ui/bar_hp.png", 10, 8)
    right_bar Frame("tv/ui/bar_hp_bg.png", 10, 8)
style hx_corr_bar:
    xsize 360
    ysize 20
    yalign 0.5
    left_bar Frame("tv/ui/bar_corr.png", 10, 8)
    right_bar Frame("tv/ui/bar_corr_bg.png", 10, 8)
style hx_choice_card:
    background Frame("tv/ui/item.png", 18, 18)
    hover_background Frame("tv/ui/item_hover.png", 18, 18)
    xsize 380
    ysize 360
    padding (24, 30, 24, 24)
style hx_item_card:
    background Frame("tv/ui/item.png", 18, 18)
    hover_background Frame("tv/ui/item_hover.png", 18, 18)
    insensitive_background Frame("tv/ui/item_off.png", 18, 18)
    xsize 280
    ysize 420
    padding (20, 28, 20, 22)
style hx_item_name:
    font gui.name_text_font
    size 36
    color "#ffffff"
    insensitive_color "#7a6a6e"
    outlines [(3, "#000000", 0, 0)]
style hx_item_eff:
    font gui.text_font
    size 27
    color "#ffffff"
    insensitive_color "#7a6a6e"
    outlines [(3, "#000000", 0, 0)]
style hx_price:
    background Frame("tv/ui/pill.png", 24, 24)
    xsize 220
    padding (18, 4, 18, 6)
style hx_leave_btn:
    background Frame("tv/ui/item.png", 18, 18)
    hover_background Frame("tv/ui/item_hover.png", 18, 18)
    padding (40, 8, 40, 10)
style hx_leave_btn_text:
    font gui.text_font
    size 30
    color "#ffffff"
    hover_color "#ffc45a"
style hx_shop_btn:
    xminimum 960
    xalign 0.5
    background Frame("tv/ui/item.png", 18, 18)
    hover_background Frame("tv/ui/item_hover.png", 18, 18)
    insensitive_background Frame("tv/ui/item_off.png", 18, 18)
    padding (24, 10, 24, 10)
style hx_shop_btn_text:
    font gui.text_font
    size 30
    color "#ffffff"
    hover_color "#ffc45a"
    insensitive_color "#6a5a5e"
    xalign 0.5
