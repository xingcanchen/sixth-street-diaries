## 时间 / 数值系统（design.md 第 2、3 节）
## 4 周 × 7 天，每天白天 + 夜晚两个行动，共 56 个时段（slot 0–55，偶数白天、奇数夜晚）。
## 女主两条数值：好感（对店长「哲」）+ 信赖（对绳匠「法厄同」），0–100。
## 全局：丁尼、绳网声望、暴露度（隐藏）。周日晚玲的结算；第 4 周末结局判定；二周目「伊埃斯的记忆芯片」。
##
## 剧情接口（写剧本时只要加对应标签，系统会自动用上；没写的用占位文字顶着）：
##   <女主>_heart_1..4   心动事件（羁绊 20/40/60/80）
##   <女主>_reveal       揭晓事件（不知情的艾莲、朱鸢）/ 守密事件（知情的妮可、安比）
##   <女主>_date_<地点>  某地点的专属约会（没有就用 DATE_TEMPLATES 里的通用约会）
##   <女主>_ending       个人结局；ending_harem / ending_normal
##   settle_w1..4       周日结算前的剧情（可选）
##   main_w2 / main_w3 / main_w4a / main_w4b、crisis_1 —— 已有占位版本
##   第 1 周（anbi_meet、zhuyuan_meet、settle_w1、nicole/ellen/anbi_heart_1）在 week1.rpy

init -1 python:

    HEROINES = ["nicole", "ellen", "anbi", "zhuyuan"]
    HERO = {
        "nicole":  dict(name="妮可", informed=True),
        "ellen":   dict(name="艾莲", informed=False),
        "anbi":    dict(name="安比", informed=True),
        "zhuyuan": dict(name="朱鸢", informed=False),
    }
    WEEKDAYS = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]

    ## 地图上的地点：(id, 名字, 落点坐标, 说明, 英文招牌)。
    ## 地图和坐标由 tools/make_map_v2.py 照「六分街-地图一览」生成（art/ref/map/），改地图后用它打印的坐标更新这里。
    LOCATIONS = [
        ("store",     "录像店",     (268, 617), "看店一整天：稳定收入。常客会来店里找你。", "RANDOM PLAY"),
        ("ramen",     "瀑汤谷",     (425, 555), "六分街的老字号拉面店。", ""),
        ("arcade",    "游戏厅",     (479, 429), "霓虹灯和投币声。", "GOD FINGER"),
        ("cafe",      "咖啡馆",     (593, 555), "冷气很足的咖啡馆。", "COFF CAFE"),
        ("newsstand", "报刊亭",     (374, 464), "绳网上的消息，有时比报纸还快。", ""),
        ("shop",      "141 便利店", (669, 449), "买礼物（不消耗行动）。", ""),
        ("metro",     "地铁站",     (842, 896), "治安局的人常在这一带巡逻。", ""),
        ("garage",    "改装店",     (126, 556), "改摩托、修邦布零件，满地机油味。", ""),
        ("records",   "音像店",     (284, 416), "唱片和音响，试听耳机总是有人占着。", ""),
        ("meowchief", "喵吉长官",   (375, 356), "治安局吉祥物的立牌，常有人来合影。", ""),
        ("sage",      "桶之贤者",   (861, 469), "桶里住着个怪人，拿东西跟你换东西。", ""),
        ("toys",      "玩具店",     (758, 700), "盲盒和模型，橱窗前总蹲着几个人。", ""),
        ("err404",    "404 ERROR", (884, 746), "一家 livehouse，晚上有乐队演出。", ""),
        ("parking",   "停车场",     (304, 852), "空旷、少有人来，适合说悄悄话。", ""),
    ]
    LOC_NAME = dict((l[0], l[1]) for l in LOCATIONS)
    LOC_BY_ID = dict((l[0], l) for l in LOCATIONS)

    ## 白天各女主在哪（周一…周日 → 地点 id，None = 今天不在六分街）。
    ## "store" 表示她会来录像店，只有选「看店」才遇得到。
    ## E1：新地点各排进一天；朱鸢周六多一天停车场（她第 2 周才来，原来比别人少一天）。
    WHEREABOUTS = {
        "nicole":  ["ramen", "newsstand", None, "sage", "store", "garage", None],
        "ellen":   [None, "store", "cafe", None, "store", "toys", "arcade"],
        "anbi":    ["arcade", None, "err404", "cafe", None, "records", "store"],
        "zhuyuan": ["metro", None, "store", "meowchief", None, "parking", "store"],
    }
    ZHUYUAN_FROM_WEEK = 2          # 朱鸢第 2 周开始来六分街（design 第 5 节）

    ## ---------- 数值 ----------
    ## 用 tools/sim_schedule.py 验证过：一周目专心攻略 2 人能满 2 人，同时追 3 人一个都满不了；
    ## 二周目（记忆芯片）能刷满 4 人。改这些数之后重跑一遍。
    START_DENNIES = 1000
    RENT = [3000, 5000, 6000, 7000]        # 每周日晚交给玲
    STORE_INCOME = 2000                    # B1：丁尼加量（原 1500）
    REP_PER_JOB = 10

    DATE_GAIN = {"good": 10, "ok": 4, "slip": 5}   # 白天约见的好感（design：+6 ~ +10）
    SLIP_EXPOSURE = 10                               # 在不知情女主面前说漏嘴
    JOB_TRUST, JOB_AFF = 9, 2                        # 夜晚委托通关（design：信赖 +6 ~ +10）
    JOB_FAIL_TRUST = -5                              # 委托撤离
    JOB_EXPOSURE = 2                                 # B1：每趟夜晚委托都会留下点痕迹
    JOB_EXPOSURE_UNINFORMED = 3                      # 带不知情的女主再加这么多
    REST_EXPOSURE = -5                               # 夜晚休息：低调一晚
    GIFT_GAIN = {"love": 8, "ok": 3, "hate": -5}
    EVENT_BONUS = 5                                  # 心动 / 揭晓事件本身给的好感、信赖

    HEART_AT = [20, 40, 60, 80]                      # 羁绊 =（好感 + 信赖）/ 2
    HEART_WEEK = [1, 2, 3, 3]                        # 心动事件最早出现的周
    REVEAL_AT = 70                                   # 好感、信赖都到 70 → 揭晓 / 守密事件
    CRISIS_AT = 60                                   # 第一次身份危机
    CRISIS2_AT = 80                                  # 第二次身份危机（最后警告）
    EXPOSED_AT = 100                                 # 坏结局：录像店被查封（非死亡）
    DM_TRUST = 4                                     # B2：休息夜回绳网私信，每人每周一次
    DATE_JOB_TRUST = 5                               # B2：和知情的她约会时「谈委托」
    EVENT_OPTION_TRUST = 3                           # B2：空洞突发事件选她的专属选项（D2 用）
    EVENT_OPTION_AFF = 50                            # D2：好感要大于这个数，突发事件里才有她的专属选项（随行、通讯都算；用户 2026-12-05 定）
    HIDDEN_JOB_TRUST = 15                            # B2：隐藏委托通关（C3 用）
    ZHUYUAN_FIRST_GAIN = 5                           # C4：第一次带朱鸢那一场，选项给好感或信赖（只一次）
    REMOTE_SKILL_AFF = 80                            # B3：好感到这里，不带她也能远程用专属格
    REMOTE_SKILL_CORR = 1                            #     每次远程侵蚀 +1
    HAREM_MAX_EXPOSURE = 80

    CHIP_START = 20
    CHIP_MULT = 1.3

    GIFTS = [
        ("lollipop", "草莓味棒棒糖（一大袋）", 300, dict(ellen="love", nicole="ok", anbi="ok", zhuyuan="ok")),
        ("burger",   "双层芝士汉堡套餐",       400, dict(anbi="love", nicole="ok", ellen="ok", zhuyuan="ok")),
        ("wallet",   "招财猫零钱包",           800, dict(nicole="love", ellen="ok", anbi="ok", zhuyuan="hate")),
        ("tape",     "经典警匪片录像带",       500, dict(zhuyuan="love", anbi="ok", ellen="ok", nicole="hate")),
        ("shark",    "鲨鱼抱枕",               700, dict(ellen="hate", nicole="ok", anbi="ok", zhuyuan="ok")),
    ]
    GIFT_BY_ID = dict((g[0], g) for g in GIFTS)

    ## 夜晚绳网委托：每晚三档各出一单，标题 / 委托人从下表随机抽，地图由 hollow_gen.rpy 随机生成
    ## （任何一位代理人单独都能通关、至少两条路、同档难度接近；用 tools/gen_check.py 批量验证）。
    ## 抽签和地图都由「本周目种子 + 时段」决定：反复打开委托板、读档，看到的都是同一批。
    JOB_TIERS = {
        1: dict(rep=0,  pay=800,  stars="★",   area="零号空洞 · 外围"),        # B1：原 600 / 900 / 1200
        2: dict(rep=20, pay=1250, stars="★★",  area="零号空洞 · 外围深处"),   # D3：多层图里顺路捡的丁尼少了，报酬补回来（原 1200）
        3: dict(rep=40, pay=1650, stars="★★★", area="零号空洞 · 旧城区"),     # D3：同上（原 1600）
    }
    # B4：生成器保留基础倍率，进空洞时叠加周数和周目。
    JOB_WEEK_EMULT = {
        1: [1.0, 1.0, 1.0, 1.0],
        2: [1.0, 1.05, 1.10, 1.15],
        3: [0.95, 1.0, 1.05, 1.1],      # 三档普通以骸不比二档弱（Codex 原 0.6–0.72，三档反而比二档软）
    }
    CHIP_EMULT = 1.15
    FINALE_EMULT = 1.2 * JOB_WEEK_EMULT[3][3]  # 第4周三级普通精英；与基础倍率1.2保持一致

    def gate_need(week):
        return (0, 1, 3, 3)[max(1, min(4, week)) - 1]

    def gate_hint():
        """委托板上的提示：这周三星委托的守门精英要几级战斗改装（攻击 / 防御 / 生命，过滤器不算）。"""
        need = gate_need(cur_week())
        if need == 0:
            return "★★★ 出口有精英守着。这周不改装也打得过。"
        have = sum(upgrade_lv(u) for u in ("atk", "def", "hp"))
        return "★★★ 出口有精英守着。这周要先给伊埃斯改装 %d 级（攻击、防御、生命哪项都算，过滤器不算；现在 %d 级）" % (need, have)

    def job_emult(tier):
        return (GEN_TIERS[tier]["emult"] * JOB_WEEK_EMULT[tier][min(4, cur_week()) - 1]
                * (CHIP_EMULT if getattr(store, "chip_on", False) else 1.0))

    JOB_POOL = {
        1: [("回收遗落的保险箱", "匿名委托人"), ("寻找走失的邦布", "六分街居民"),
            ("找回掉进空洞的相机", "某位摄影爱好者"), ("回收以太物资", "白祇重工"),
            ("取回落下的工具箱", "地铁站检修员")],
        2: [("后巷的以骸巢", "六分街商户会"), ("护送调查数据", "匿名委托人"),
            ("回收地铁遗失物", "地铁站务员"), ("清理仓库通道", "白祇重工"),
            ("寻找失联的盗洞客", "失联者的朋友")],
        3: [("旧楼里的保险柜", "匿名委托人"), ("深入空洞寻人", "失联者家属"),
            ("回收一盘旧文明录像带", "玲"), ("调查异常以太读数", "某研究所"),
            ("取回被困在空洞里的货车", "运输公司")],
    }

    def jobs_tonight():
        """今晚的三单委托：[{tier, title, client, rep, pay, stars, area, seed}]。"""
        import random as _r
        rs = getattr(store, "run_seed", 0)
        out = []
        for tier in (1, 2, 3):
            R = _r.Random("%d-%d-%d" % (rs, store.slot, tier))
            title, client = R.choice(JOB_POOL[tier])
            d = dict(JOB_TIERS[tier], tier=tier, title=title, client=client, seed=R.randrange(10 ** 6))
            out.append(d)
        return out

    ## 强制时段：slot → (标签, 占用几个时段)
    FORCED = {
        0:  ("camp_nicole_prologue", 2),   # 第 1 天：妮可序章（白天 + 夜晚）
        2:  ("camp_ellen_prologue", 3),    # 第 2 天白天 → 第 3 天白天：艾莲序章
        8:  ("anbi_meet", 1),              # 第 5 天白天：认识安比
        10: ("zhuyuan_meet", 1),           # 第 6 天白天：认识朱鸢
        17: ("main_w2", 1),                # 第 9 天夜晚：冒牌法厄同接走维多利亚家政的委托
        33: ("main_w3", 1),                # 第 17 天夜晚：治安局锁定六分街
        46: ("main_w4a", 1),               # 第 24 天白天：前往零号空洞深处
        51: ("main_w4b", 1),               # 第 26 天夜晚：与冒牌货对决
    }
    for _w in range(4):
        FORCED[_w * 14 + 13] = ("week_settle", 1)   # 每周日晚：玲的结算
    TOTAL_SLOTS = 56

    EXPR_FALLBACK = {   # 艾莲没有 angry，用 annoyed 代替（其余 8 个表情齐了）
        "ellen": {"angry": "annoyed"},
    }

    ## ---------- 通用约会（占位剧本，写正式剧本时替换 / 加 <女主>_date_<地点>）----------
    ## choices：(选项文字, 类型)；类型 good / ok / slip（slip 只对不知情的女主出现：说漏嘴，暴露度上升）
    ## reply[类型]：[(说话人, 表情, 台词)]，说话人 "g" = 她、"z" = 哲、"" = 旁白
    ## locs：这段能在哪些地点出现（不写 = 除录像店以外都行；"store" 只给在店里的段落用，避免在自己店里说「去我店里」）
    INDOOR = ("ramen", "arcade", "cafe", "records", "toys", "err404")     # 有冷气的店里
    OUTDOOR = ("newsstand", "metro", "garage", "meowchief", "sage", "parking")
    OUTSIDE = INDOOR + OUTDOOR
    DATE_TEMPLATES = {
        "nicole": [
            dict(locs=OUTSIDE, open=("idle", "哟，店长！今天怎么有空出来晃？……先说好，我身上没钱。"),
                 choices=[("「我请你。」", "good"), ("「我也没钱。」", "ok")],
                 reply={"good": [("g", "happy", "真的？！那我要加叉烧、加蛋、加……不许反悔！")],
                        "ok": [("g", "angry", "……那我们俩站在这儿干嘛啦！")]}),
            dict(locs=OUTSIDE, open=("smug", "店长，有笔小生意要不要听听？保证稳赚。"),
                 choices=[("「说来听听。不过我只听，不投钱。」", "good"), ("「上次你也这么说。」", "ok")],
                 reply={"good": [("g", "happy", "嘿嘿，就喜欢你这份精明。……不对，你这么精明，我还怎么赚啊！")],
                        "ok": [("g", "sad", "上次是意外！意外！")]}),
            dict(locs=("store",), open=("smug", "店长～我路过，进来吹吹风。……别那样看我，我今天真的不是来赊账的。"),
                 choices=[("递给她一盘刚到的《盗洞奇兵》第四部。", "good"), ("「那顺便把上次的账结了？」", "ok")],
                 reply={"good": [("g", "happy", "第四部！主角这次终于挖到金库了吗？……先借我，看完还你，真的！")],
                        "ok": [("g", "angry", "哎呀，我想起来狡兔屋还有事！拜拜！"),
                               ("", "", "她跑到门口，又折回来从糖罐里拿了一根棒棒糖。")]}),
        ],
        "ellen": [
            dict(locs=OUTSIDE, open=("idle", "……店长。你也来这里摸鱼？"),
                 choices=[("递过去一根草莓棒棒糖。", "good"), ("「我在工作。」", "ok"),
                          ("「昨晚的委托不是挺顺利吗，怎么还这么困？」", "slip")],
                 reply={"good": [("g", "happy", "……！你怎么随身带这个。……谢谢。")],
                        "ok": [("g", "annoyed", "骗人。你的表情和我一样困。")],
                        "slip": [("g", "annoyed", "……我昨晚有委托，你怎么知道？"),
                                 ("", "", "……糟了。"),
                                 ("z", "", "「猜的。你黑眼圈很重。」"),
                                 ("g", "idle", "……哦。")]}),
            dict(locs=INDOOR, open=("annoyed", "好热。……这里的冷气不够冷。"),
                 choices=[("「去我店里吧，冷气开到最大。」", "good"), ("「夏天就是这样。」", "ok"),
                          ("「你在空洞里不是不怕热吗？」", "slip")],
                 reply={"good": [("g", "shy", "……这可是你说的。我会待到关门。")],
                        "ok": [("g", "idle", "……嗯。好想变成冰淇淋。")],
                        "slip": [("g", "annoyed", "……你又没跟我进过空洞。"),
                                 ("z", "", "「听、听别人说的。」")]}),
            dict(locs=("store",), open=("idle", "……冷气。椅子借我。"),
                 choices=[("把冷气调低两度，再把糖罐推过去。", "good"), ("「这里是店，不是休息室。」", "ok"),
                          ("「昨晚在空洞里待到几点？」", "slip")],
                 reply={"good": [("g", "happy", "……你今天很懂事嘛。"),
                                 ("", "", "她剥开一根棒棒糖，尾巴在椅子后面轻轻晃。")],
                        "ok": [("g", "annoyed", "有冷气的地方，就是休息室。"),
                               ("", "", "她还是坐下了。")],
                        "slip": [("g", "annoyed", "……你怎么知道我昨晚进空洞了。"),
                                 ("z", "", "「你裙子上有以太灰。」"),
                                 ("g", "idle", "……哦。店长眼睛好尖。")]}),
        ],
        "anbi": [
            dict(locs=OUTSIDE + ("store",), open=("idle", "店长。……新上映的电影，你看过了吗。"),
                 choices=[("「还没，一起去看？」", "good"), ("「店里有录像带。」", "ok")],
                 reply={"good": [("g", "happy", "……嗯。我买爆米花，你买汉堡。")],
                        "ok": [("g", "serious", "录像带……画质不够。不过，也可以。")]}),
            dict(locs=OUTSIDE + ("store",), open=("serious", "法厄同。……妮可让我来盯着你，别让你乱花钱。"),
                 choices=[("「那你今天就跟着我吧。」", "good"), ("「我又不是妮可。」", "ok")],
                 reply={"good": [("g", "shy", "……好。这是任务。")],
                        "ok": [("g", "smug", "嗯。所以才更要盯着。")]}),
        ],
        "zhuyuan": [
            dict(locs=("store",), open=("serious", "你好，店长。治安局例行走访。……别紧张，只是问几个问题。"),
                 choices=[("「辛苦了，要喝点什么吗？」", "good"), ("「我可没做亏心事。」", "ok"),
                          ("「你们还在查法厄同？」", "slip")],
                 reply={"good": [("g", "happy", "那就……一杯热茶吧。谢谢。")],
                        "ok": [("g", "smug", "没做亏心事的人，一般不会先这么说哦。")],
                        "slip": [("g", "surprised", "……你怎么知道我们在查法厄同？"),
                                 ("z", "", "「绳网上都在传。」"),
                                 ("g", "serious", "……是吗。我会记下来的。")]}),
            dict(locs=OUTSIDE + ("store",), open=("idle", "最近六分街附近的空洞委托变多了。店长有没有听到什么风声？"),
                 choices=[("「最近租动作片的人倒是变多了。」", "good"), ("「没有。」", "ok"),
                          ("「听说有个冒牌的法厄同在接黑单。」", "slip")],
                 reply={"good": [("g", "happy", "哈哈，这算什么线索呀。……不过，谢谢你陪我聊天。")],
                        "ok": [("g", "serious", "……是吗。那我再去别处问问。")],
                        "slip": [("g", "surprised", "……这件事还没有公开。你是从哪里听说的？")]}),
            dict(locs=OUTDOOR, open=("idle", "店长？今天没开店吗。……我在巡逻，顺便买个面包。"),
                 choices=[("「巡逻辛苦，面包我请。」", "good"), ("「出来进货。」", "ok"),
                          ("「今晚地铁站那边，空洞是不是又不太平？」", "slip")],
                 reply={"good": [("g", "shy", "……治安局人员不能接受馈赠。"),
                                 ("g", "happy", "……就这一次。我记在本子上，下次还你。")],
                        "ok": [("g", "idle", "进录像带吗？有新的警匪片，记得给我留一盘。")],
                        "slip": [("g", "serious", "……你怎么知道今晚有动静？巡逻表还没发下来。"),
                                 ("z", "", "「猜的。最近每天晚上都不太平。」"),
                                 ("g", "serious", "……嗯。我记下了。")]}),
        ],
    }

    ## ---------- B2：约会里「谈委托」（只对知情的她：妮可、安比，揭晓后的艾莲、朱鸢）----------
    ## 每人几段，按周数轮换。(说话人, 表情, 台词)，同 DATE_TEMPLATES 的 reply
    JOB_TALK_PROMPT = "「聊聊最近的委托吧。」"
    JOB_TALK = {
        "nicole": [
            [("g", "smug", "终于想起来跟我谈正事了？上次那单回收，委托人多给了两百，我替你收着呢。"),
             ("z", "", "「替我？」"),
             ("g", "happy", "利息先扣了。下回接外围深处的单子叫上我，我把路线都画好了。")],
            [("g", "serious", "最近绳网上压价压得厉害，好几个新绳匠一单只收三百。"),
             ("g", "annoyed", "……三百！连炸药钱都不够！"),
             ("g", "idle", "法厄同可别跟着降。你降了，我们狡兔屋的报价也得降。")],
        ],
        "anbi": [
            [("g", "serious", "上次那条通道，左边第二个以骸，出手前会先抖一下尾巴。"),
             ("g", "idle", "下次你让伊埃斯先停一格。我从侧面进。")],
            [("g", "idle", "……委托的时候，你说话会变快。"),
             ("z", "", "「有吗？」"),
             ("g", "smug", "有。像电影里的指挥官。……不坏。")],
        ],
        "ellen": [
            [("g", "annoyed", "……下次进空洞，别让我走最前面。铁丝网剪完手会麻。"),
             ("z", "", "「那换我走最前面？」"),
             ("g", "idle", "你走最前面会被吃掉。……算了，还是我。你记得多带糖。")],
            [("g", "idle", "以前跟着别的绳匠，他们只说『往前』『往左』。"),
             ("g", "shy", "你会说为什么往左。……这样比较不累。")],
        ],
        "zhuyuan": [
            [("g", "serious", "身为治安局的人，我不该听这些……你说吧，上次那条地铁隧道里，到底有几只以骸？"),
             ("z", "", "「七只。」"),
             ("g", "smug", "报告里写的是五只。……我就知道有人没数清楚。")],
            [("g", "idle", "我在想，要是治安局的行动也有法厄同带路，伤亡会少很多。"),
             ("g", "shy", "……这句话不许外传。被前辈听到，我要写检讨。")],
        ],
    }

    ## ---------- B2：休息夜回绳网私信（以法厄同的身份；不知情的她不知道对面是哲）----------
    ## (她的私信, 法厄同的回复, 她的回信)；每人每周最多回一次，按回过的条数依次往下（dm_count）
    DM_TEXTS = {
        "nicole": [
            ("在吗在吗？有单子，五五分，不对，六四，我六。", "「七三。我七。」", "……成交。你变黑了，法厄同。"),
            ("比利又把房租拿去买手办了。法厄同，借我点？", "「狡兔屋的账我不碰。」", "小气！……那下次委托你别收我中介费。"),
            ("安比说你最近带人的时候话变多了，是不是有喜欢的人了？", "「专心工作。」", "嘁。我又没问是谁。"),
            ("今天这单要是成了，请你吃拉面。", "「先把上次的账结了。」", "上次是上次！人要往前看！"),
        ],
        "anbi": [
            ("法厄同。新电影。周三。", "「票买好了？」", "……买好了。两张。"),
            ("妮可又在算账。我出来吃汉堡。", "「记得给她带一个。」", "……嗯。买了。她说『怎么才一个』。"),
            ("昨天那个以骸，我想了一晚上该怎么砍。", "「想出来了吗？」", "想出来了。下次给你看。"),
            ("今天，没有委托也可以聊天吗。", "「可以。」", "……那，晚安。"),
        ],
        "ellen": [
            ("……法厄同。上次的委托费打过去了。还有，别在半夜发路线图，会吵醒我。",
             "「抱歉。下次白天发。」", "……嗯。白天也不要太早。"),
            ("有没有什么委托，是坐着就能做完的。", "「没有。」", "……知道了。那下次的，我还接。"),
            ("你们绳匠是不是都不睡觉。", "「睡。只是睡得晚。」", "……我也是。不过我是因为打游戏。"),
            ("上次的绳匠很好。……不是说你。是说上一个也很好。……算了。",
             "「上一个也是我。」", "……我知道。只是想说一下。"),
        ],
        "zhuyuan": [
            ("你好，我是治安局的朱鸢。在不违反规定的范围内，想请教您几个空洞路线上的问题。",
             "「可以。不问身份就行。」", "……好。我保证不问。谢谢您。"),
            ("最近零号空洞外围以骸活动异常，您那边有没有观察到？",
             "「东边的通道多了两窝。」", "收到！明天就安排巡逻……啊，我不会说是谁告诉我的。"),
            ("冒昧问一下……绳匠平时也会去录像店吗？", "「为什么这么问？」", "没什么！只是随口一问！请忘掉！"),
            ("今天巡逻的时候，好像在六分街看到了一只很像您的邦布。",
             "「邦布都长得差不多。」", "……说的也是。抱歉打扰了。"),
        ],
    }

    ## ---------- 帮助函数 ----------
    def cur_week():
        return store.slot // 14 + 1

    def cur_day():
        return store.slot // 2 + 1

    def cur_wd():
        return (store.slot // 2) % 7

    def is_night():
        return store.slot % 2 == 1

    def slot_label(s=None):
        if s is None:
            s = store.slot
        return "第 %d 周　%s　%s" % (s // 14 + 1, WEEKDAYS[(s // 2) % 7], "夜晚" if s % 2 else "白天")

    def new_girls():
        return dict((g, dict(aff=0, trust=0, met=False, hearts=0, reveal=False)) for g in HEROINES)

    def init_campaign(chip=False):
        store.campaign = True
        store.slot = 0
        store.dennies = START_DENNIES
        store.rep = 0
        store.exposure = 0
        store.girls = new_girls()
        store.inventory = {}
        store.forced_store = set()
        store.crisis_stage = 0
        store.dm_done = {}          # B2：她 → 本周回过私信的周数
        store.dm_count = {}         # B2：她 → 回过几条私信（私信按这个顺序往下走）
        store.job_talk_count = {}   # B2：她 → 约会里聊过几次委托（JOB_TALK 按这个顺序往下走）
        store.zhuyuan_first_done = False   # C4：第一次带朱鸢的那一场播过没有
        store.event_trust_done = {} # D2：她 → 空洞事件专属选项加过信赖的周数
        store.dates_seen = set()    # C2：看过的专属约会标签
        store.date_memo = {}        # C2：约会里留下的记忆（后面的约会会提到）
        store.hidden_done = set()   # C3：做完的隐藏委托
        store.crow_reported = False # C3：把鸦的线索交给了朱鸢
        # B1：玲的特殊改件。一周目从零开始；二周目（记忆芯片）带着上一轮拿到的改件开局
        store.ling_mods = list(persistent.ling_mods or []) if chip else []
        store.chip_on = chip
        store.chip_double_used = False
        store.toast = []
        store.last_toast = []
        import random as _r
        store.run_seed = _r.randrange(1, 10 ** 9)   # 本周目的随机委托种子
        if chip:
            for g in HEROINES:
                store.girls[g]["aff"] = CHIP_START
                store.girls[g]["trust"] = CHIP_START

    def clamp(v):
        return max(0, min(100, int(v)))

    def gain(g, aff=0, trust=0):
        s = store.girls[g]
        parts = []
        for key, v, label in (("aff", aff, "好感"), ("trust", trust, "信赖")):
            if not v:
                continue
            if v > 0 and store.chip_on:
                v = int(round(v * CHIP_MULT))
            before = s[key]
            s[key] = clamp(before + v)
            d = s[key] - before
            if d:
                parts.append("%s %+d" % (label, d))
        if parts:
            store.toast.append(HERO[g]["name"] + "　" + "　".join(parts))
            stat_popup(g, parts)

    _pop_n = [0]
    def stat_popup(g, parts):
        """剧情中好感 / 信赖变化时，在画面左侧弹一条提示，2.5 秒后淡出；同时多条会往下错开。"""
        _pop_n[0] += 1
        n = _pop_n[0]
        renpy.show_screen("stat_pop", HERO[g]["name"], parts, (n - 1) % 4, _tag="stat_pop%d" % (n % 8))

    def add_exposure(n):
        store.exposure = clamp(store.exposure + n)

    def dm_targets():
        """今晚能回私信的人：认识、本周还没回过。"""
        w = cur_week()
        return [g for g in HEROINES if girl_present(g) and store.dm_done.get(g) != w]

    def next_ling_mod():
        """玲下一个能给的改件 id；都给过了返回 None。"""
        for m in LING_MODS:
            if m[0] not in store.ling_mods:
                return m[0]
        return None

    def add_dennies(n, why=""):
        store.dennies = max(0, store.dennies + n)
        if n:
            store.toast.append("%s丁尼 %+d" % ((why + "　") if why else "", n))

    def flush_toast():
        """把这次行动的数值变化交给地图右侧的「刚才」栏显示（不用 notify，免得盖住下一场立绘）。"""
        if store.toast:
            store.last_toast = list(store.toast)
            store.toast = []

    def bond(g):
        s = store.girls[g]
        return (s["aff"] + s["trust"]) // 2

    def girl_present(g):
        s = store.girls[g]
        if not s["met"]:
            return False
        if g == "zhuyuan" and cur_week() < ZHUYUAN_FROM_WEEK:
            return False
        return True

    def girls_at(loc):
        if is_night():
            return []
        return [g for g in HEROINES if girl_present(g) and WHEREABOUTS[g][cur_wd()] == loc]

    def location_open(loc):
        if loc in ("store", "shop"):
            return True
        return bool(girls_at(loc))

    def night_partners():
        return [g for g in HEROINES if girl_present(g)]

    def pending_event(g):
        """她现在该触发的事件标签（心动 / 揭晓），没有就 None。"""
        s = store.girls[g]
        h = s["hearts"]
        b = bond(g)
        if h < 3 and b >= HEART_AT[h] and cur_week() >= HEART_WEEK[h]:
            # 剧情依赖：艾莲心动 2 是第 2 周主线（被冒牌货丢在空洞）的后续
            if g == "ellen" and h == 1 and not getattr(store, "w2_done", False):
                return None
            return "%s_heart_%d" % (g, h + 1)
        if h >= 3 and not s["reveal"] and s["aff"] >= REVEAL_AT and s["trust"] >= REVEAL_AT:
            return "%s_reveal" % g
        if h == 3 and s["reveal"] and b >= HEART_AT[3] and cur_week() >= HEART_WEEK[3]:
            return "%s_heart_4" % g
        return None

    def knows(g):
        """她现在知不知道哲就是法厄同：天生知情（妮可、安比）或已经揭晓。"""
        return HERO[g]["informed"] or store.girls[g]["reveal"]

    def eligible(g):
        s = store.girls[g]
        return s["aff"] >= 100 and s["trust"] >= 100 and s["reveal"] and s["hearts"] >= 4

    def forced_at(s):
        return FORCED.get(s)

    def free_slots_total():
        n = 0
        s = 0
        while s < TOTAL_SLOTS:
            f = FORCED.get(s)
            if f:
                s += f[1]
            else:
                n += 1
                s += 1
        return n

    def speaker(g):
        return getattr(store, {"nicole": "n", "ellen": "el", "anbi": "ab", "zhuyuan": "zy"}[g])

    def show_girl(g, expr="idle", hop_=False):
        expr = EXPR_FALLBACK.get(g, {}).get(expr, expr)
        renpy.show(g + " " + expr, at_list=[store.hop if hop_ else store.stand], zorder=3)

    def pick_date(g, loc=None):
        """按地点挑通用约会：在录像店只挑 locs 含 store 的，在外面只挑 locs 含该地点的（没写 locs 视为店外通用）。"""
        pool = [t for t in DATE_TEMPLATES[g] if loc in t.get("locs", OUTSIDE)]
        return renpy.random.choice(pool or DATE_TEMPLATES[g])

    def special_date(g, loc):
        """C2：她在这个地点的专属约会标签 <女主>_date_<地点>_<版>（第 1–2 周第 1 版，第 3–4 周第 2 版）；
        没写或看过了返回 None。"""
        ver = 1 if cur_week() <= 2 else 2
        lab = "%s_date_%s_%d" % (g, loc, ver)
        if renpy.has_label(lab) and lab not in store.dates_seen:
            return lab
        return None

    def date_choices(g, tpl):
        out = [(c[0], c[1]) for c in tpl["choices"] if c[1] != "slip" or not knows(g)]
        if knows(g):
            out.append((JOB_TALK_PROMPT, "job"))     # B2：知情的她可以谈委托（加信赖，不加好感）
        return out

    def jobs_open():
        return [c for c in jobs_tonight() if store.rep >= c["rep"]]

    def buy_gift(gid):
        g = GIFT_BY_ID[gid]
        if store.dennies < g[2]:
            renpy.notify("丁尼不够")
            return
        store.dennies -= g[2]
        store.inventory[gid] = store.inventory.get(gid, 0) + 1
        renpy.play("audio/sfx/coin.ogg", channel="sound")
        renpy.restart_interaction()

    def inventory_items():
        return [(GIFT_BY_ID[k][1], k) for k in sorted(store.inventory) if store.inventory[k] > 0]


## ---------- 存档变量 ----------
default campaign = False
default slot = 0
default dennies = START_DENNIES
default rep = 0
default exposure = 0
default girls = new_girls()
default inventory = {}
default forced_store = set()
default crisis_stage = 0
default dm_done = {}
default dm_count = {}
default job_talk_count = {}
default dates_seen = set()
default date_memo = {}
default hidden_done = set()
default crow_reported = False
default hidden_job = None
default hj = None
default ling_mods = []
default persistent.ling_mods = []
default chip_on = False
default chip_double_used = False
default toast = []
default last_toast = []
default persistent.chip = False
default persistent.clears = 0

image bg street = Transform("map/sixth_street.png", blur=14, matrixcolor=BrightnessMatrix(-0.05))


## ========== 主循环 ==========

label campaign_start:
    $ init_campaign()
    if persistent.chip:
        menu:
            "使用「伊埃斯的记忆芯片」（二周目：初始好感、信赖 +20，获得 ×1.3）":
                $ init_campaign(chip=True)
            "不使用，从头来过":
                pass
    jump campaign_loop


label campaign_loop:
    $ renpy.block_rollback()
    if slot >= TOTAL_SLOTS:
        jump ending_judge
    $ _f = forced_at(slot)
    if _f:
        call expression _f[0]
        $ flush_toast()
        $ slot += _f[1]
        jump campaign_loop

    ## B1：暴露度 100 → 坏结局（录像店被查封）；80 → 第二次身份危机；60 → 第一次
    if exposure >= EXPOSED_AT:
        jump ending_exposed
    if not is_night() and exposure >= CRISIS2_AT and crisis_stage < 2:
        call crisis_2
        $ crisis_stage = 2
    elif not is_night() and exposure >= CRISIS_AT and crisis_stage == 0:
        call crisis_1
        $ crisis_stage = 1

    if is_night():
        call night_action
    elif slot in forced_store:
        # 旧存档兼容：B1 之后交不齐房租不再强制看店，forced_store 只会是空的
        call store_shift(True)
    else:
        call day_action
    $ flush_toast()
    $ slot += 1
    jump campaign_loop


## ---------- 白天 ----------

label day_action:
    scene black
    hide textshade
    $ quick_menu = False
    play music "audio/bgm/sixth_street.ogg" if_changed fadein 1.0
    call screen street_map
    $ quick_menu = True
    $ _loc = _return
    if _loc == "shop":
        call screen gift_shop
        jump day_action
    if _loc == "store":
        call store_shift(False)
        return
    call visit(_loc)
    return


label store_shift(forced=False):
    scene bg store
    show textshade zorder 5
    with fade
    if forced:
        voice "audio/voice/ling/l03.ogg"
        l "哥，房租还欠着呢。今天就乖乖看店吧。"
    "一整天都守在柜台后面。倒带、上架、收银。"
    $ add_dennies(STORE_INCOME, "看店收入")
    $ _vis = girls_at("store")
    if _vis:
        "傍晚，门口的风铃响了。"
        $ _g = _vis[0]
        if len(_vis) > 1:
            $ _g = renpy.display_menu([("先招呼" + HERO[x]["name"], x) for x in _vis])
        call date(_g, "store")
    return


label visit(loc):
    $ renpy.scene()
    $ renpy.show("bg " + loc if renpy.has_image("bg " + loc) else "bg street")
    show textshade zorder 5
    with fade
    $ _here = girls_at(loc)
    $ renpy.say(None, "【%s】" % LOC_NAME[loc])
    if len(_here) == 1:
        call date(_here[0], loc)
        return
    $ _opts = [("和" + HERO[x]["name"] + "待在一起", x) for x in _here]
    if chip_on and not chip_double_used:
        $ _opts.append(("（记忆芯片）同日双约：和两个人都聊聊", "both"))
    $ _pick = renpy.display_menu(_opts)
    if _pick == "both":
        $ chip_double_used = True
        call date(_here[0], loc)
        call date(_here[1], loc)
    else:
        call date(_pick, loc)
    return


label date(g, loc):
    $ _ev = pending_event(g)
    $ _sp = special_date(g, loc)
    if _ev:
        call girl_event(g, _ev)
    elif _sp:
        # C2：人 × 地点的专属约会（dates.rpy），每段只播一次，看过以后回到通用约会
        $ dates_seen.add(_sp)
        call expression _sp
    else:
        call date_generic(g, loc)
    call gift_offer(g)
    $ renpy.hide(g)
    with dissolve
    return


label date_generic(g, loc=None):
    $ _tpl = pick_date(g, loc)
    $ _who = speaker(g)
    $ show_girl(g, _tpl["open"][0])
    with dissolve
    $ vline(_who, _tpl["open"][1]); renpy.say(_who, _tpl["open"][1])
    $ _kind = renpy.display_menu(date_choices(g, _tpl))
    python:
        if _kind == "job":
            # 按聊过的次数往下走（和私信一样）：揭晓得晚的她也从第一段聊起
            _talk = JOB_TALK[g]
            _k = store.job_talk_count.get(g, 0)
            _lines = _talk[_k % len(_talk)]
            store.job_talk_count[g] = _k + 1
        else:
            _lines = _tpl["reply"][_kind]
        for _sp, _ex, _line in _lines:
            if _ex:
                show_girl(g, _ex, hop_=(_sp == "g" and _ex in ("angry", "annoyed", "surprised", "happy")))
            vline({"g": _who, "z": store.z, "": None}[_sp], _line)
            renpy.say({"g": _who, "z": store.z, "": None}[_sp], _line)
        if _kind == "job":
            gain(g, trust=DATE_JOB_TRUST)
        else:
            gain(g, aff=DATE_GAIN[_kind])
        if _kind == "slip":
            add_exposure(SLIP_EXPOSURE)
    return


label gift_offer(g):
    if not inventory_items():
        return
    $ _gid = renpy.display_menu([("送她：" + x[0], x[1]) for x in inventory_items()] + [("不送了", "none")])
    if _gid == "none":
        return
    python:
        store.inventory[_gid] -= 1
        _taste = GIFT_BY_ID[_gid][3].get(g, "ok")
        _nm = HERO[g]["name"]
        if _taste == "love":
            show_girl(g, "happy", hop_=True)
            renpy.say(None, "%s的眼睛一下子亮了。" % _nm)
        elif _taste == "hate":
            show_girl(g, "annoyed" if g == "ellen" else "angry")
            renpy.say(None, "%s的表情有点微妙。……好像送错了。" % _nm)
        else:
            renpy.say(None, "%s收下了，小声说了句谢谢。" % _nm)
        gain(g, aff=GIFT_GAIN[_taste])
    return


## ---------- 夜晚 ----------

label night_action:
    scene black
    hide textshade
    $ quick_menu = False
    play music "audio/bgm/commission.ogg" if_changed fadein 1.0
    call screen night_board
    $ quick_menu = True
    $ _act = _return
    if _act[0] == "rest":
        scene bg store_night
        show textshade zorder 5
        with fade
        "今晚不接委托。关掉终端，早点睡。"
        "……法厄同偶尔消失一晚，绳网上的人也就慢慢不盯着了。"
        $ add_exposure(REST_EXPOSURE)
        call dm_reply
        return
    if _act[0] == "hidden":
        call hidden_run(_act[1], _act[2])
        return
    call job_run(_act[1], _act[2])
    return


label job_run(cid, g):
    ## cid = 委托档位（1–3）；地图按今晚这单的种子随机生成
    $ job = jobs_tonight()[cid - 1]
    $ job_girl = g
    if zhuyuan_first_due(g):
        call zhuyuan_first_job          # C4：第一次带朱鸢，进空洞前交代她为什么来
    stop music fadeout 1.0
    $ _rows = gen_map(job["tier"], job["seed"])[0]
    $ hx = HollowTV(_rows, job["title"], area=job["area"], agents=(g,), emult=job_emult(job["tier"]))
    $ hx_route = "job"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    $ renpy.say(None, "绳网委托「%s」——委托人：%s。随行代理人：%s。" % (job["title"], job["client"], HERO[g]["name"]))
    e "嗯呐！"
    jump hollow_loop


label job_hollow_clear:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    with dissolve
    $ show_girl(job_girl, "happy")
    with dissolve
    $ renpy.say(None, "委托完成。%s朝伊埃斯比了个手势。" % HERO[job_girl]["name"])
    python:
        add_dennies(job["pay"] + hx.coins, "委托报酬")
        store.rep += REP_PER_JOB
        store.toast.append("绳网声望 +%d" % REP_PER_JOB)
        gain(job_girl, aff=JOB_AFF, trust=JOB_TRUST)
        add_exposure(JOB_EXPOSURE)
        if not knows(job_girl):
            add_exposure(JOB_EXPOSURE_UNINFORMED)
    $ _ev = pending_event(job_girl)
    if _ev:
        call girl_event(job_girl, _ev)
    $ renpy.hide(job_girl)
    return


label job_hollow_evac:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    with dissolve
    play sound "audio/sfx/bump.ogg"
    if getattr(hx, "retreat", False):
        "这一单今晚拿不下。我让伊埃斯拉响了撤离信号。"
    elif hx.corruption >= 100:
        "侵蚀满了。伊埃斯拉响撤离信号，信号断断续续。"
    else:
        "小队撑不住了。伊埃斯拉响了撤离信号。"
    if "beacon" in ling_mods and hx.coins:
        $ add_dennies(hx.coins // 2, "回程信标")
        "委托失败。……不过玲装的回程信标还亮着，捡到的丁尼带回来了一半。"
    else:
        "委托失败。这一趟捡到的丁尼，全丢在了空洞里。"
    $ add_exposure(JOB_EXPOSURE)
    $ gain(job_girl, trust=JOB_FAIL_TRUST)
    return


## B2：休息夜回绳网私信（法厄同的身份）。每人每周最多一次，信赖 +DM_TRUST
label dm_reply:
    $ _tg = dm_targets()
    if not _tg:
        return
    "睡前看了一眼绳网。有几条私信还没回。"
    $ _g = renpy.display_menu([("回" + HERO[x]["name"] + "的私信", x) for x in _tg] + [("不回了，睡觉", "none")])
    if _g == "none":
        return
    python:
        _msgs = DM_TEXTS[_g]
        # 按回过的条数往下走，不按周数：朱鸢第 2 周才来，按周数她的第一条（自我介绍）永远轮不到
        _k = store.dm_count.get(_g, 0)
        _m = _msgs[_k % len(_msgs)]
        store.dm_count[_g] = _k + 1
        store.dm_done[_g] = cur_week()
        renpy.say(None, "【绳网私信 · %s】\n%s" % (HERO[_g]["name"], _m[0]))
        renpy.say(None, "【法厄同】%s" % _m[1])
        renpy.say(None, "【%s】%s" % (HERO[_g]["name"], _m[2]))
        gain(_g, trust=DM_TRUST)
    return


## ---------- 事件 ----------

label girl_event(g, ev):
    if renpy.has_label(ev):
        call expression ev
    else:
        call placeholder_event(g, ev)
    python:
        if "_heart_" in ev:
            store.girls[g]["hearts"] += 1
        else:
            store.girls[g]["reveal"] = True
        gain(g, aff=EVENT_BONUS, trust=EVENT_BONUS)
    return


label placeholder_event(g, ev):
    $ show_girl(g, "shy")
    with dissolve
    python:
        if "_heart_" in ev:
            _k = int(ev[-1])
            _t = "心动事件 %d（羁绊 %d）" % (_k, HEART_AT[_k - 1])
        elif HERO[g]["informed"]:
            _t = "守密事件"
        else:
            _t = "身份揭晓事件"
        renpy.say(None, "【占位】%s · %s —— 剧本待写。" % (HERO[g]["name"], _t))
    return


label week_settle:
    scene bg store_night
    show textshade zorder 5
    with fade
    $ _w = cur_week()
    if renpy.has_label("settle_w%d" % _w):
        call expression "settle_w%d" % _w
    $ _rent = RENT[_w - 1]
    show ling idle at stand
    with dissolve
    $ renpy.say(store.l, "哥，周日啦。这周的房租是 %d 丁尼哦。" % _rent)
    ## B1（用户 2026-12-03）：交齐 → 玲给伊埃斯装一个特殊改件（每周一个，共四个）；
    ## 交不齐 → 不扣钱、不强制看店，什么事都没有，只是玲会难过。
    if dennies >= _rent:
        $ add_dennies(-_rent, "房租")
        show ling happy at hop
        voice "audio/voice/ling/l04.ogg"
        l "交齐啦！这周也辛苦了。"
        $ _mod = next_ling_mod()
        if _mod:
            $ _md = LING_MOD_BY_ID[_mod]
            show ling smug at stand
            $ vline(store.l, _md[3]); renpy.say(store.l, _md[3])
            python:
                store.ling_mods.append(_mod)
                persistent.ling_mods = sorted(set(persistent.ling_mods or []) | {_mod})
                store.toast.append("伊埃斯改件「%s」：%s" % (_md[1], _md[2]))
            play sound "audio/sfx/coin.ogg"
            $ renpy.say(None, "伊埃斯装上了「%s」——%s" % (_md[1], _md[2]))
    else:
        show ling sad at stand
        voice "audio/voice/ling/l99.ogg"
        l "……还差一点啊。"
        voice "audio/voice/ling/l100.ogg"
        l "算啦，这周的我先垫上。本来想给伊埃斯装个新零件的……下周吧。"
    hide ling with dissolve
    return


## 主线剧情在 week1–4.rpy（anbi_meet / zhuyuan_meet / main_w2 / main_w3 / main_w4a / main_w4b / finale_*）


## ---------- 序章接入 ----------

label camp_nicole_prologue:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street.ogg" fadein 1.5
    "第 1 周　周一。"
    call nicole_start
    python:
        store.girls["nicole"]["met"] = True
        gain("nicole", aff=10 + 4 * max(0, store.nicole_aff), trust=JOB_TRUST)
        add_dennies(600 + hx.coins, "委托报酬")
    return

label camp_ellen_prologue:
    scene bg store
    show textshade zorder 5
    with fade
    "第 1 周　周二。"
    call ellen_start
    python:
        store.girls["ellen"]["met"] = True
        gain("ellen", aff=10 + 3 * max(0, store.ellen_aff), trust=JOB_TRUST)
        add_dennies(600 + hx.coins, "委托报酬")
    return


## ---------- 结局判定（第 4 周日晚之后）----------

label ending_judge:
    scene bg store_night
    show textshade zorder 5
    with fade
    $ _ok = [g for g in HEROINES if eligible(g)]
    $ _harem_ready = chip_on and len(_ok) == 4 and girls["ellen"]["reveal"] and girls["zhuyuan"]["reveal"]
    if _harem_ready and exposure < HAREM_MAX_EXPOSURE:
        $ _end = "harem"
        if renpy.has_label("ending_harem"):
            call expression "ending_harem"
        else:
            call ending_placeholder("harem")
    elif _harem_ready:
        "治安局的车停在了六分街口。……这一次，谁也没能留住。"
        $ _end = "normal"
        call ending_normal
    elif len(_ok) == 1:
        $ _end = _ok[0]
        call ending_girl(_ok[0])
    elif len(_ok) >= 2:
        "最后一晚。录像店的灯还亮着。"
        "……我想见的人，是——"
        $ _end = renpy.display_menu([(HERO[x]["name"], x) for x in _ok])
        call ending_girl(_end)
    else:
        $ _end = "normal"
        call ending_normal
    python:
        persistent.chip = True
        persistent.clears += 1
    scene bg black with fade
    $ _endname = {"harem": "后宫结局", "normal": "普通结局「六分街的日常」"}.get(_end, HERO.get(_end, {}).get("name", "") + "结局")
    show text "{size=64}{color=#e8384f}[_endname]{/color}{/size}\n\n{size=32}获得「伊埃斯的记忆芯片」——二周目可用{/size}" at truecenter
    with dissolve
    pause
    $ campaign = False
    return

label ending_girl(g):
    if renpy.has_label(g + "_ending"):
        call expression g + "_ending"
    else:
        call ending_placeholder(g)
    return

label ending_placeholder(g):
    $ renpy.say(None, "【占位】%s —— 剧本待写。" % ("后宫结局" if g == "harem" else HERO[g]["name"] + "结局"))
    return


## ========== 界面 ==========

screen cal_hud():
    text slot_label() style "map_title" xpos 60 ypos 28
    hbox:
        xpos 60 ypos 108 spacing 36
        text "丁尼  [dennies]" style "map_stat" color "#ffd66b"
        text "绳网声望  [rep]" style "map_stat"
        text ("周日房租  %d" % RENT[min(3, cur_week() - 1)]) style "map_stat" color "#c9b5b9"
        if chip_on:
            text "记忆芯片 ✓" style "map_stat" color "#7fe0c8"
        if config.developer:
            text "（开发）暴露度 [exposure]" style "map_stat" color "#9b59f0"


screen girl_panel():
    frame:
        style "map_panel"
        xpos 1440 ypos 160
        vbox:
            spacing 16
            text "她们" style "map_head"
            for g in HEROINES:
                $ s = girls[g]
                if s["met"]:
                    vbox:
                        spacing 4
                        hbox:
                            spacing 12
                            text HERO[g]["name"] style "map_name"
                            text ("知情" if knows(g) else "不知情") style "map_small" yalign 0.7 color ("#7fe0c8" if knows(g) else "#ffb347")
                            text ("心动 %d/4" % s["hearts"]) style "map_small" yalign 0.7
                        hbox:
                            spacing 8
                            text "好感" style "map_small"
                            bar value StaticValue(s["aff"], 100) style "map_aff_bar"
                            text str(s["aff"]) style "map_small"
                        hbox:
                            spacing 8
                            text "信赖" style "map_small"
                            bar value StaticValue(s["trust"], 100) style "map_trust_bar"
                            text str(s["trust"]) style "map_small"
                        if s["reveal"]:
                            text ("守密完成" if HERO[g]["informed"] else "身份已揭晓") style "map_small" color "#e8384f"
            if not any(girls[g]["met"] for g in HEROINES):
                text "还没有认识的人" style "map_small"
            if last_toast:
                null height 6
                text "刚才" style "map_head" size 30
                for line in last_toast:
                    text line style "map_small" color "#ffd66b"


screen street_map():
    modal True
    default tip = None
    add "map/sixth_street.png"
    use cal_hud
    use girl_panel
    for lid, lname, lpos, desc, sub in LOCATIONS:
        $ here = girls_at(lid)
        $ ok = location_open(lid)
        $ hot = ok
        add "map/dot.png" pos lpos anchor (0.5, 0.5)
        add ("map/ptr_hover.png" if tip == lid else ("map/ptr_hot.png" if hot else "map/ptr_idle.png")):
            pos (lpos[0], lpos[1] - 7) anchor (0.5, 1.0)
        button:
            style "map_pin"
            background Frame("map/tag_hot.png" if hot else "map/tag_idle.png", 10, 10)
            hover_background Frame("map/tag_hover.png" if hot else "map/tag_idle.png", 10, 10)
            pos (lpos[0], lpos[1] - 21) anchor (0.5, 1.0)
            alt lname
            hover_sound "audio/sfx/hover.ogg"
            activate_sound ("audio/sfx/select.ogg" if ok else None)
            hovered SetScreenVariable("tip", lid)
            unhovered SetScreenVariable("tip", None)
            action (Return(lid) if ok else NullAction())
            vbox:
                xalign 0.5
                text lname style "map_pin_text" color ("#ffffff" if hot else "#a8a8ae")
                if sub:
                    text sub style "map_pin_sub" color ("#ffe6d6" if hot else "#808086")
        if here:
            hbox:
                pos (lpos[0], lpos[1] + 10) xanchor 0.5 spacing 4
                for g in here:
                    frame:
                        style "map_tag"
                        text HERO[g]["name"] style "map_tag_text"
    use loc_card(tip)
    text "点亮着的地点进入。\n今天没人的地方去不了。" style "map_hint" size 24 xpos 960 ypos 960


## E1：地图右边的地点卡。指着某个地点时显示它；没指着时列出今天谁在哪。
screen loc_card(lid):
    frame:
        style "map_loc_card"
        xpos 954 ypos 170
        vbox:
            spacing 12
            if lid:
                $ L = LOC_BY_ID[lid]
                $ here = girls_at(lid)
                if renpy.has_image("bg " + lid):
                    add Transform("bg " + lid, fit="cover", xsize=382, ysize=215)
                else:
                    frame:
                        background Solid("#2a2a2e")
                        xsize 382 ysize 215
                        text "（背景待补）" style "map_small" color "#808086" align (0.5, 0.5)
                text L[1] style "map_name" size 44
                if L[4]:
                    text L[4] style "map_small" color "#f26b1d"
                text L[3] style "map_small" color "#d8d8dc"
                if here:
                    text ("今天在：" + "、".join(HERO[g]["name"] for g in here)) style "map_small" size 28 color "#f26b1d"
                elif lid in ("store", "shop"):
                    pass
                else:
                    text "今天没人在这里。" style "map_small" color "#808086"
            else:
                text "今天的去处" style "map_head" color "#f26b1d"
                for g in HEROINES:
                    if girl_present(g):
                        $ w = WHEREABOUTS[g][cur_wd()]
                        hbox:
                            spacing 14
                            text HERO[g]["name"] style "map_name" size 30 min_width 90
                            text (("来录像店（看店才遇得到）" if w == "store" else LOC_NAME[w]) if w else "不在六分街") style "map_small" yalign 0.6 color ("#ffffff" if w else "#808086")
                if not any(girl_present(g) for g in HEROINES):
                    text "还没有认识的人" style "map_small"


screen night_board():
    modal True
    default pick_job = None
    default pick_girl = None
    add "bg title"          # F2：用户 12-06 定，和封面同一张背景（原来是压暗的六分街地图）
    use cal_hud
    use girl_panel
    frame:
        style "map_card"
        xpos 90 ypos 200
        vbox:
            spacing 14
            text "绳网 · 今晚的委托" style "map_head"
            for c in jobs_tonight():
                textbutton ("%s　%s　·　%s　·　报酬 %d" % (c["stars"], c["title"], c["client"], c["pay"]) if rep >= c["rep"] else "%s　（声望 %d 解锁）" % (c["stars"], c["rep"])):
                    style "map_btn"
                    sensitive rep >= c["rep"]
                    selected pick_job == c["tier"]
                    action SetScreenVariable("pick_job", c["tier"])
            ## C3：隐藏委托（声望 ≥ 40；她的委托必须带她）
            for h in hidden_tonight()[:2]:
                textbutton ("★★★ 隐藏　%s　·　%s　·　报酬 %d%s" % (h["title"], h["client"], h["pay"],
                            ("　（需要%s随行）" % HERO[h["partner"]]["name"]) if h["partner"] else "")):
                    style "map_btn"
                    text_color "#ff9ec7"
                    selected pick_job == h["id"]
                    action SetScreenVariable("pick_job", h["id"])
            ## B4：第 3 档（含隐藏委托）出口有守门精英，这周要几级战斗改装
            if rep >= JOB_TIERS[3]["rep"]:
                text gate_hint() style "map_small" color "#ffb347"
            null height 10
            text "随行代理人" style "map_head"
            hbox:
                spacing 14
                for g in night_partners():
                    textbutton HERO[g]["name"]:
                        style "map_btn_small"
                        selected pick_girl == g
                        action SetScreenVariable("pick_girl", g)
                if not night_partners():
                    text "还没有能一起进空洞的人" style "map_small"
            null height 10
            hbox:
                spacing 20
                if pick_job in HIDDEN_BY_ID:
                    textbutton "出发":
                        style "map_btn_small"
                        sensitive hidden_partner_ok(pick_job, pick_girl)
                        action Return(("hidden", pick_job, pick_girl))
                else:
                    textbutton "出发":
                        style "map_btn_small"
                        sensitive (pick_job is not None and pick_girl is not None)
                        action Return(("job", pick_job, pick_girl))
                textbutton "休息（低调一晚）":
                    style "map_btn_small"
                    action Return(("rest",))
                textbutton "改装伊埃斯":
                    style "map_btn_small"
                    action Show("bangboo_upgrade")


screen gift_shop():
    modal True
    add Transform("map/sixth_street.png", blur=14)
    use cal_hud
    frame:
        style "map_card"
        xalign 0.5 yalign 0.55
        vbox:
            spacing 14
            text "便利店 · 礼物" style "map_head" xalign 0.5
            for gid, gname, price, taste in GIFTS:
                textbutton ("%s　·　%d 丁尼　（持有 %d）" % (gname, price, inventory.get(gid, 0))):
                    style "map_btn"
                    sensitive dennies >= price
                    action Function(buy_gift, gid)
            textbutton "离开":
                style "map_btn_small"
                xalign 0.5
                action Return()


style map_title:
    font gui.name_text_font
    size 60
    color "#e8384f"
    outlines [(4, "#000000", 0, 0)]
style map_head:
    font gui.name_text_font
    size 38
    color "#e8384f"
    outlines [(3, "#000000", 0, 0)]
style map_stat:
    font gui.text_font
    size 32
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style map_name:
    font gui.name_text_font
    size 34
    color "#ffffff"
    outlines [(3, "#000000", 0, 0)]
style map_small:
    font gui.text_font
    size 24
    color "#ffffff"
    outlines [(2, "#000000", 0, 0)]
style map_loc:
    font gui.name_text_font
    size 30
    color "#ffffff"
    outlines [(4, "#000000", 0, 0)]
style map_hint:
    font gui.text_font
    size 28
    color "#c9b5b9"
    outlines [(3, "#000000", 0, 0)]
style map_tag:
    background Solid("#e8384f")
    padding (10, 2, 10, 4)
style map_tag_text:
    font gui.name_text_font
    size 24
    color "#ffffff"
style map_pin:
    padding (12, 5, 12, 7)
style map_pin_text:
    font gui.name_text_font
    size 24
    xalign 0.5
    outlines [(2, "#00000080", 0, 0)]
style map_pin_sub:
    font gui.name_text_font
    size 15
    xalign 0.5
    kerning 1
style map_loc_card:
    background Frame("map/tag_idle.png", 10, 10)
    padding (30, 26, 30, 30)
    xsize 442
style map_panel:
    background Solid("#140a0de0")
    padding (24, 18, 24, 22)
    xsize 440
style map_card:
    background Solid("#1c0c10f0")
    padding (40, 30, 40, 34)
style map_aff_bar:
    xsize 250
    ysize 16
    yalign 0.5
    left_bar Solid("#e8384f")
    right_bar Solid("#3a1a20")
style map_trust_bar:
    xsize 250
    ysize 16
    yalign 0.5
    left_bar Solid("#4aa8ff")
    right_bar Solid("#1a2a3a")
style map_btn:
    xminimum 900
    background Solid("#2a1418")
    hover_background Solid("#e8384f")
    selected_background Solid("#7a1f2c")
    insensitive_background Solid("#1a1012")
    padding (24, 10, 24, 10)
    hover_sound "audio/sfx/hover.ogg"
style map_btn_text:
    font gui.text_font
    size 30
    color "#ffffff"
    insensitive_color "#6a5a5e"
style map_btn_small is map_btn:
    xminimum 0
style map_btn_small_text is map_btn_text


## 好感 / 信赖变化提示（gain() 调用；左侧、对话框上方，2.5 秒淡出）
transform stat_pop_tf:
    alpha 0.0 xoffset -40
    easein 0.25 alpha 1.0 xoffset 0
    pause 2.0
    easeout 0.4 alpha 0.0

screen stat_pop(name, parts, row):
    zorder 200
    timer 2.7 action Hide()
    frame at stat_pop_tf:
        xpos 40 ypos 200 + row * 74
        background Solid("#140a0ccc")
        padding (22, 10)
        hbox:
            spacing 22
            text name size 34 color "#ffffff" outlines [(2, "#000", 0, 0)]
            for p in parts:
                text p size 34 color ("#ff6b81" if p.startswith("好感") else "#6bb8ff") outlines [(2, "#000", 0, 0)]
