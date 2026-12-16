## 第 4 周：零号空洞深处，与冒牌货「鸦」对决 → 结局
## main_w4a（周三白天）、main_w4b（周五夜，首领战）、finale_*、settle_w4、四人心动 4、四人结局 + 普通结局 + 后宫结局
## 草稿 v2（2026-12-03，按 docs/writing_style.md 去 AI 味重写），未配音

default finale_team = []
default finale_done = False


## ---------- 第 4 周主线（上，周三白天）：「裂隙」----------

label main_w4a:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "第 4 周　周三。"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l52.ogg"
    l "哥，找到了。"
    voice "audio/voice/ling/l53.ogg"
    l "鸦收的那些旧东西，怀表、录像带、收音机，以太读数凑在一起，刚好是同一个频率。"
    voice "audio/voice/ling/l54.ogg"
    l "零号空洞深处有道老裂隙，三年前塌了。拿这个频率，能把它重新撑开。"
    z "裂隙后面有什么？"
    show ling sad at stand
    voice "audio/voice/ling/l55.ogg"
    l "旧都的地下金库。没人进去过。里面的东西，够一个人在黑市上吃十辈子。"
    voice "audio/voice/ling/l56.ogg"
    l "可裂隙一开，以太会倒灌，整个外围都会变成深层区。"
    voice "audio/voice/ling/l57.ogg"
    l "六分街离外围，两站地铁。"
    "那些被扔在空洞里的人，原来是被他拿去探路的。"
    show ling serious at stand
    voice "audio/voice/ling/l58.ogg"
    l "还有，鸦约你了。"
    "她把终端转过来。冒牌号发来一条私信。"
    "　『法厄同：周五晚上，零号空洞深处。一个人来。我们聊聊，到底谁才是绳匠。』"
    "　『不来也行。周六早上，裂隙就开了。』"
    z "他以为我会一个人去。"
    show ling happy at stand
    voice "audio/voice/ling/l59.ogg"
    l "嗯。哥现在身边可热闹了。"
    if crow_reported:
        # C3：鸦的账本交给了朱鸢
        "下午，朱鸢来了。没穿制服，手里捏着一张复印件，是鸦那本账本的最后一页。"
        show zhuyuan serious at right_pos
        with dissolve
        voice "audio/voice/zhuyuan/z137.ogg"
        zy "上面批了。冒名案单独立案，治安局正式通缉『鸦』。"
        voice "audio/voice/zhuyuan/z138.ogg"
        zy "周五晚上，我们在外围布控，把他退路全堵上。"
        if knows("zhuyuan"):
            voice "audio/voice/zhuyuan/z139.ogg"
            zy "法厄同。这次，你不是一个人在查了。"
        else:
            voice "audio/voice/zhuyuan/z140.ogg"
            zy "店长，这几天晚上别出门。……我是说，录像店早点关门。"
        hide zhuyuan with dissolve
    elif girls["zhuyuan"]["reveal"]:
        "下午，朱鸢来还了一盘录像带，盒子里夹着张纸条。"
        "　『治安局周五晚在外围待命。信号一亮，我带人进去。——朱』"
    elif girls["zhuyuan"]["met"]:
        "下午，朱鸢在店门口站了一会儿，没进来。"
        "她朝店里点了下头，走了。"
    show ling idle at stand
    voice "audio/voice/ling/l60.ogg"
    l "还有两天。哥，伊埃斯要不要再改一级？"
    voice "audio/voice/ling/l61.ogg"
    l "我算过了，首领级的以骸可不是闹着玩的。房租我可以先缓缓。"
    hide ling with dissolve
    return


## ---------- 第 4 周主线（下，周五夜）：零号空洞深处 ----------

label main_w4b:
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/commission.ogg" fadein 1.0
    "第 4 周　周五，晚上十点。"
    "终端开着。伊埃斯蹲在桌上，眼睛的绿灯一明一暗。"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l62.ogg"
    l "哥，这一趟能带两个人。"
    voice "audio/voice/ling/l63.ogg"
    l "挑你最信得过的。"
    hide ling with dissolve
    python:
        _pool = [g for g in HEROINES if girls[g]["met"]]
        _team = []
        for _k in range(min(2, len(_pool))):
            _left = [g for g in _pool if g not in _team]
            if len(_left) == 1:
                _team.append(_left[0])
            else:
                _team.append(renpy.display_menu([("带上" + HERO[g]["name"], g) for g in _left]))
        if not _team:
            _team = ["ellen", "nicole"]
        store.finale_team = _team
    $ _a, _b = finale_team[0], finale_team[-1]
    $ show_girl(_a, "serious")
    with dissolve
    if _a == _b:
        $ renpy.say(None, "%s回了消息，就两个字：" % HERO[_a]["name"])
    else:
        $ renpy.say(None, "%s和%s都回了消息，都是两个字：" % (HERO[_a]["name"], HERO[_b]["name"]))
    "　『就位。』"
    $ renpy.hide(_a)
    with dissolve
    stop music fadeout 1.0
    # C3：账本交给了朱鸢 → 治安局在外围布控，鸦的以骸被压着打（属性 ×0.85）
    # B4：首领每段 = 一只第 4 周三星精英；一周目两段，二周目三段（第三段 chip_only）。二周目难在多一段，倍率不再乘 CHIP_EMULT
    $ finale_emult0 = FINALE_EMULT * (0.85 if crow_reported else 1.0)
    $ finale_tries = 0
    $ hx = HollowTV("deep", "追查冒牌法厄同", area="零号空洞 · 深处", agents=tuple(finale_team), emult=finale_emult0)
    $ hx_route = "finale"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    e "嗯呐……！"
    "零号空洞深处。电视墙上的雪花，比哪一次都密。"
    jump hollow_loop


## 首领两段之间（hollow_loop 在第一段结算后调用）
label finale_ev_boss_mid:
    "死路屠夫的外壳裂了道缝，没倒。"
    show crow calm at stand zorder 3
    $ show_boo(boo_feet)
    with dissolve
    if boo_cut():
        "它身后的阴影里走出来一个穿灰外套的男人，脚边蹲着那只缺了一只耳朵的邦布。"
    else:
        "它身后的阴影里走出来一个穿灰外套的男人，脚边蹲着那只左耳橙色的邦布。"
    cr "法厄同。果然没一个人来。"
    cr "三年前你从我手里抢走六个人。你知道我为那件事丢了什么吗？"
    show crow angry
    cr "所有人都叫你英雄。没人记得我。"
    if crow_reported:
        show crow panic
        cr "……外面那些警笛，是你叫来的？我的仓库，你也去过了。"
        show crow angry
        cr "好。那就看看谁先撑不住。"
    "他把一块怀表按进屠夫的胸口，以太的光一下子炸开。"
    show crow sneer
    cr "那就让他们记住。今晚，法厄同死在零号空洞里。"
    hide crow
    hide fakeboo
    with dissolve
    python:
        _lines = {
            "nicole": ("n", "angry", "抢？人是你自己扔的，还有脸说抢！这笔账，狡兔屋替他们算！"),
            "ellen": ("el", "annoyed", "废话好多。剪完你，我还要回去睡觉。"),
            "anbi": ("ab", "serious", "是你。灰外套。第四个摄像头，现在拆。"),
            "zhuyuan": ("zy", "serious", "新艾利都治安局。绳匠『鸦』，你涉嫌多起遗弃和诈骗，现在逮捕你。"),
        }
        for _g in finale_team:
            _who, _ex, _txt = _lines[_g]
            show_girl(_g, _ex)
            renpy.with_statement(dissolve)
            vline(getattr(store, _who), _txt)
            renpy.say(getattr(store, _who), _txt)
            renpy.hide(_g)
    "屠夫一声尖叫，彻底狂暴了。"
    return

label finale_ev_boss:
    "死路屠夫的身体一块一块碎成以太光点。"
    "怀表从光里掉下来，在地上滚了两圈，停了。表针还在走。"
    show crow panic at stand zorder 3
    with dissolve
    "鸦往后退了一步，又一步，转身就跑。"
    hide crow with dissolve
    return

## B4：最终战撤离（打不过首领时按 R 主动撤离，或被打倒 / 侵蚀满）。
## 最终战之前没法再去买改装，所以每撤一次，深处的以骸属性 ×0.9（最低打到 ×0.7），保证不会卡死在这里。
init python:
    FINALE_RETRY_STEP = 0.9
    FINALE_RETRY_FLOOR = 0.7

    def finale_retry(hx):
        store.finale_tries += 1
        a = list(hx.args)
        a[4] = store.finale_emult0 * max(FINALE_RETRY_FLOOR, FINALE_RETRY_STEP ** store.finale_tries)
        return HollowTV(*a)

default finale_tries = 0
default finale_emult0 = 1.0

label finale_hollow_evac:
    play sound "audio/sfx/bump.ogg"
    if getattr(hx, "retreat", False):
        "这样硬冲过不去。我让伊埃斯先退回入口。"
    elif hx.corruption >= 100:
        "警报声刺耳地响起——侵蚀已经满了。伊埃斯的信号断断续续。"
    else:
        "小队撑不住了。伊埃斯拉响了撤离信号。"
    e "嗯呐……嗯呢……"
    $ hx = finale_retry(hx)
    "鸦的以骸也被耗掉了一截。……喘口气，再进去一次。"
    jump hollow_loop

## 剧本试看用：首领中段 + 首领倒下连着播（不进电视墙）
label finale_boss_review:
    call finale_ev_boss_mid
    "（试看：跳过第二段战斗）"
    call finale_ev_boss
    return

label finale_hollow_clear:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    with dissolve
    play music "audio/bgm/heart.ogg" fadein 2.0
    "裂隙前面，鸦被堵在了最后一格。"
    show crow panic at stand zorder 3
    with dissolve
    "身后是还没撑开的裂隙，身前是伊埃斯和我的两个同伴。"
    $ show_boo(boo_front)
    with dissolve
    if boo_cut():
        "那只缺了一只耳朵的邦布挡在他前面，张开两只短短的手。"
    else:
        "那只左耳橙色的邦布挡在他前面，张开两只短短的手。"
    show eous sad at eous_side
    with dissolve
    e "嗯呢……"
    "伊埃斯走过去，跟它碰了碰脑袋。"
    "冒牌邦布愣了一下，手慢慢放下来了。"
    show crow calm
    cr "连邦布都不站我这边了。"
    hide eous
    hide fakeboo
    show crow kneel at kneel_pos
    with dissolve
    "他跪了下去。"
    if "zhuyuan" in finale_team:
        # 鸦跪在左边，朱鸢站右边给他戴手铐
        show crow kneel at kneel_left
        $ renpy.show("zhuyuan serious", at_list=[right_pos], zorder=3)
        with dissolve
        voice "audio/voice/zhuyuan/z141.ogg"
        zy "手伸出来。"
        "朱鸢给他戴上手铐，手很稳。"
        voice "audio/voice/zhuyuan/z142.ogg"
        zy "三年前的六个人，这个月的十一个人。你会在法庭上，一个一个听到他们的名字。"
        if girls["zhuyuan"]["reveal"]:
            hide crow
            $ show_girl("zhuyuan", "shy")
            with dissolve
            voice "audio/voice/zhuyuan/z143.ogg"
            zy "法厄同，辛苦了。"
            voice "audio/voice/zhuyuan/z144.ogg"
            zy "报告上我会写『匿名绳匠协助』。不写你的名字。"
        $ renpy.hide("zhuyuan")
    elif crow_reported:
        "鸦想往裂隙里钻。裂隙另一边亮起一排手电筒。"
        "朱鸢带着人从外围包抄进来，比约好的还早了二十分钟。"
        "　『朱鸢：绳匠鸦，你被捕了。账本上的十一个名字，一个都跑不了。』"
        "她给他戴手铐的时候，回头看了伊埃斯一眼，点了下头。"
    elif girls["zhuyuan"]["met"]:
        "空洞外面，警笛声越来越近。"
        "朱鸢带人冲进来的时候，鸦已经被捆在一根管道上，旁边摆着那块怀表。"
        "她看了伊埃斯一眼。伊埃斯也看了她一眼。"
        "　『朱鸢：谢了，法厄同。』"
    else:
        "我们把鸦捆在出口的栏杆上，给治安局发了个匿名定位。"
        "第二天的新闻：『冒牌法厄同』在零号空洞外围落网。"
    hide crow
    show eous idle at eous_side
    $ show_boo(boo_side)
    with dissolve
    if boo_cut():
        "那只缺了一只耳朵的邦布跟着伊埃斯出了空洞。"
    else:
        "那只左耳橙色的邦布跟着伊埃斯出了空洞。"
    "它没地方去。玲说，店里正好缺一只看仓库的。"
    scene bg store_night
    show textshade zorder 5
    with fade
    show ling happy at stand
    with dissolve
    voice "audio/voice/ling/l64.ogg"
    l "哥！冒牌号被封了！"
    voice "audio/voice/ling/l65.ogg"
    l "好多人在给你留言。『对不起，错怪你了』，『法厄同从来不丢人』。"
    show ling shy at stand
    voice "audio/voice/ling/l66.ogg"
    l "……欢迎回来，哥。"
    hide ling with dissolve
    $ finale_done = True
    $ add_exposure(-20)
    return


## ---------- 第 4 周 周日结算前：「一个月」----------

label settle_w4:
    show ling idle at stand
    with dissolve
    "周日深夜。最后一盘录像带倒完了。"
    voice "audio/voice/ling/l67.ogg"
    l "哥，这个月好长啊。"
    voice "audio/voice/ling/l68.ogg"
    l "封街，冒牌货，空洞深处。还有，好多人来店里。"
    show ling happy at stand
    voice "audio/voice/ling/l69.ogg"
    l "以前一个礼拜都来不了几个熟客。"
    voice "audio/voice/ling/l70.ogg"
    l "现在那把折叠椅天天有人坐，坐垫都塌了。"
    show ling idle at stand
    voice "audio/voice/ling/l71.ogg"
    l "哥，你想过以后吗？"
    "我把倒好的带子插回货架，没接话。"
    "看板邦布有两只了。仓库那只正在学伊埃斯歪脑袋，学得不太像。"
    return


## ================= 心动 4（羁绊 80，揭晓 / 守密之后）=================

## ---------- 妮可 · 心动 4：「最后一笔」----------

label nicole_heart_4:
    scene bg ramen
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "拉面店。妮可约的，而且她提前付了钱。"
    show nicole idle at stand
    with dissolve
    voice "audio/voice/nicole/n134.ogg"
    n "店长，今天不赊账。"
    voice "audio/voice/nicole/n135.ogg"
    n "两碗招牌叉烧，加蛋加量。钱我早上就给老板了。"
    "她的钱包第一次鼓起来了。"
    show nicole smug at stand
    voice "audio/voice/nicole/n136.ogg"
    n "狡兔屋这个月接了十二单。全是冲着那个帖子来的：法厄同从来不把人丢下。"
    voice "audio/voice/nicole/n137.ogg"
    n "嘿嘿，我写的。"
    show nicole serious at stand
    voice "audio/voice/nicole/n138.ogg"
    n "所以，我来还钱。"
    "她把一个信封推过来，很厚。"
    voice "audio/voice/nicole/n139.ogg"
    n "一万三千四百二十丁尼，一个子儿不少。"
    voice "audio/voice/nicole/n140.ogg"
    n "记钱的那本账，今天起两清。"
    z "另一本呢？"
    show nicole shy at stand
    voice "audio/voice/nicole/n141.ogg"
    n "另一本说过了。不还。"
    voice "audio/voice/nicole/n142.ogg"
    n "一直欠着。"

    menu:
        "「那我也欠你一笔。」":
            $ gain("nicole", aff=5)
            show nicole surprised at stand
            voice "audio/voice/nicole/n143.ogg"
            n "你欠我什么？"
            z "天台。三个小时。连杯水都没有。"
            show nicole shy at stand
            voice "audio/voice/nicole/n144.ogg"
            n "那、那个不用你还！"
            voice "audio/voice/nicole/n145.ogg"
            n "那是我自己愿意的。"
        "「钱我收了。账本也给我吧。」":
            $ gain("nicole", trust=5)
            show nicole surprised at hop
            voice "audio/voice/nicole/n146.ogg"
            n "诶？"
            z "你说要欠一辈子。那欠条就该放在债主这儿。"
            show nicole shy at stand
            voice "audio/voice/nicole/n147.ogg"
            n "你这什么歪理。"
            "她捏着账本犹豫了半天，最后还是放在了我手边。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show nicole serious at stand
    voice "audio/voice/nicole/n148.ogg"
    n "店长，我这人什么都会算。"
    voice "audio/voice/nicole/n149.ogg"
    n "一单委托赚多少，一个客户值多少，一句谎话能骗到多少。"
    voice "audio/voice/nicole/n150.ogg"
    n "可有一件事，我算了一个月都没算明白。"
    show nicole shy at stand
    voice "audio/voice/nicole/n151.ogg"
    n "我喜欢的到底是法厄同，还是录像店店长。"
    voice "audio/voice/nicole/n152.ogg"
    n "算了，不算了。"
    voice "audio/voice/nicole/n153.ogg"
    n "两个都要。这样最划算。"
    "她埋头大口吃面，筷子把叉烧戳得稀烂。"
    hide nicole with dissolve
    return


## ---------- 艾莲 · 心动 4：「十二点以后」----------

label ellen_heart_4:
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    "晚上十一点五十。艾莲还没回家。"
    show ellen idle at stand
    with dissolve
    "她坐在那把折叠椅上，盯着墙上的钟，尾巴一下一下拍地板。"
    voice "audio/voice/ellen/e141.ogg"
    el "店长，还有十分钟十二点。"
    z "你不是说十二点前一定要回家？"
    voice "audio/voice/ellen/e142.ogg"
    el "嗯。过了十二点就是加班。我最讨厌加班。"
    show ellen serious at stand
    voice "audio/voice/ellen/e143.ogg"
    el "所以我在想一件事。"
    voice "audio/voice/ellen/e144.ogg"
    el "为什么今天不想走。"
    "钟走到了十一点五十五。"
    show ellen shy at stand
    voice "audio/voice/ellen/e145.ogg"
    el "以前觉得，世界上最好的事就是准时下班。"
    voice "audio/voice/ellen/e146.ogg"
    el "回家，睡觉，吃糖。谁都不用管。"
    voice "audio/voice/ellen/e147.ogg"
    el "可这个月，我每天下班都先来这儿。"
    voice "audio/voice/ellen/e148.ogg"
    el "坐这把椅子，听你倒带，听你跟玲吵架，听伊埃斯『嗯呐』。"
    voice "audio/voice/ellen/e149.ogg"
    el "然后就不想回去了。"

    menu:
        "「那就别回去了。」":
            $ gain("ellen", aff=5)
            show ellen surprised at stand
            el "……"
            show ellen shy at stand
            voice "audio/voice/ellen/e150.ogg"
            el "你说这种话，好狡猾。"
            voice "audio/voice/ellen/e151.ogg"
            el "我会当真的。"
        "「十二点以后算我的加班。加班费我出。」":
            $ gain("ellen", aff=3, trust=3)
            show ellen smug at stand
            voice "audio/voice/ellen/e152.ogg"
            el "加班费很贵的。"
            voice "audio/voice/ellen/e153.ogg"
            el "一小时，一根草莓棒棒糖。再加一个抱抱。"
            "话一出口，她自己先把脸埋进了围裙里。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    "钟响了。十二点。"
    show ellen shy at stand
    voice "audio/voice/ellen/e154.ogg"
    el "过了。"
    voice "audio/voice/ellen/e155.ogg"
    el "我加班了，但我喜欢。"
    voice "audio/voice/ellen/e156.ogg"
    el "店长。法厄同。……哲。"
    voice "audio/voice/ellen/e157.ogg"
    el "我喜欢你。"
    voice "audio/voice/ellen/e158.ogg"
    el "好麻烦。说出来好麻烦。"
    voice "audio/voice/ellen/e159.ogg"
    el "不说更麻烦。"
    "她站起来，朝我这边走了一步。尾巴不拍了。"
    hide ellen with dissolve
    "那天她到凌晨一点才回家。"
    "第二天一早，莱卡恩打来电话：『艾莲昨晚是不是被人拐走了？』"
    return


## ---------- 安比 · 心动 4：「一个回合」----------

label anbi_heart_4:
    scene bg arcade
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street.ogg" fadein 1.0
    "游戏厅。安比站在光枪射击机前面，没投币。"
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a117.ogg"
    ab "店长。我拿了一个月第一。"
    voice "audio/voice/anbi/a118.ogg"
    ab "今天想把名字改了。"
    "她指着排行榜。第一名：ANB。"
    show anbi serious at stand
    voice "audio/voice/anbi/a119.ogg"
    ab "我练了很久。练说一句话。"
    voice "audio/voice/anbi/a120.ogg"
    ab "电影里，主角都要说很长的台词。我说不出来。"
    voice "audio/voice/anbi/a121.ogg"
    ab "所以只说一个回合。"
    "她投了币。屏幕上的敌人冒出来，她一枪没开，转过身看着我。"
    show anbi shy at stand
    voice "audio/voice/anbi/a122.ogg"
    ab "我喜欢你。"
    "屏幕里的敌人把她打倒了。GAME OVER。"
    "排行榜跳出来，问要不要输入名字。"

    menu:
        "替她输入：ANB & Z。":
            $ gain("anbi", aff=5)
            show anbi surprised at stand
            voice "audio/voice/anbi/a123.ogg"
            ab "可是我输了。输的人不能上榜。"
            z "那这局算我们一组的。"
            show anbi happy at hop
            voice "audio/voice/anbi/a124.ogg"
            ab "嗯。"
            voice "audio/voice/anbi/a125.ogg"
            ab "一组的。"
        "「回答也只要一个回合？」":
            $ gain("anbi", trust=5)
            show anbi serious at stand
            voice "audio/voice/anbi/a126.ogg"
            ab "嗯。"
            voice "audio/voice/anbi/a127.ogg"
            ab "说吧。我准备好了。"
            z "我也是。"
            show anbi shy at stand
            ab "……"
            voice "audio/voice/anbi/a128.ogg"
            ab "这回合好短。"
            voice "audio/voice/anbi/a129.ogg"
            ab "我会记很久。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show anbi idle at stand
    voice "audio/voice/anbi/a130.ogg"
    ab "回去告诉妮可。她会说『早看出来了』。"
    voice "audio/voice/anbi/a131.ogg"
    ab "比利会哭。他什么都哭。"
    show anbi smug at stand
    voice "audio/voice/anbi/a132.ogg"
    ab "店长。下次看电影，不坐第七排了。"
    voice "audio/voice/anbi/a133.ogg"
    ab "坐最后一排。电影里都这么演。"
    hide anbi with dissolve
    return


## ---------- 朱鸢 · 心动 4：「下班以后」----------

label zhuyuan_heart_4:
    scene bg metro
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "地铁站口的岗亭撤了，路障也撤了。"
    show zhuyuan idle at stand
    with dissolve
    "朱鸢没穿制服，靠着栏杆，手里捏着两张地铁票。"
    voice "audio/voice/zhuyuan/z145.ogg"
    zy "店长。今天我休假。"
    voice "audio/voice/zhuyuan/z146.ogg"
    zy "第一次不知道休假该干什么。"
    voice "audio/voice/zhuyuan/z147.ogg"
    zy "以前休假我都去局里加班。我爸说我天生劳碌命。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z148.ogg"
    zy "所以想请你陪我去个地方。"
    "她带我去了城北一家老录像店。早关门了，玻璃上贴着『转让』。"
    show zhuyuan sad at stand
    voice "audio/voice/zhuyuan/z149.ogg"
    zy "我小时候常来这家。"
    voice "audio/voice/zhuyuan/z150.ogg"
    zy "第一盘警匪片就是在这儿租的。对着镜子练拔枪，也是从那时候开始。"
    voice "audio/voice/zhuyuan/z151.ogg"
    zy "关门那天我哭了好久。我爸说，录像店迟早都要关的。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z152.ogg"
    zy "然后我在六分街看见了你的店。"
    voice "audio/voice/zhuyuan/z153.ogg"
    zy "还开着，灯还亮着。"

    menu:
        "「我的店不会关的。」":
            $ gain("zhuyuan", aff=5)
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z154.ogg"
            zy "你能保证？"
            z "只要你还来租片。"
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z155.ogg"
            zy "那我每周都来。不对，每天。"
        "「那以后你就当我的常客。」":
            $ gain("zhuyuan", aff=3, trust=3)
            show zhuyuan smug at stand
            voice "audio/voice/zhuyuan/z156.ogg"
            zy "常客有优惠吗？"
            z "晚还不罚钱。"
            show zhuyuan serious at hop
            voice "audio/voice/zhuyuan/z157.ogg"
            zy "那不行！治安局人员必须按时还片。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z158.ogg"
    zy "法厄同。哲。"
    voice "audio/voice/zhuyuan/z159.ogg"
    zy "我当了这么多年警察，抓过很多人。"
    voice "audio/voice/zhuyuan/z160.ogg"
    zy "你是第一个我不想抓、想留住的。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z161.ogg"
    zy "这话在局里说出来要挨处分。"
    voice "audio/voice/zhuyuan/z162.ogg"
    zy "所以只在这儿说。"
    voice "audio/voice/zhuyuan/z163.ogg"
    zy "我喜欢你。"
    "她把一张地铁票塞进我手里。"
    voice "audio/voice/zhuyuan/z164.ogg"
    zy "回程的。我买了两张。"
    voice "audio/voice/zhuyuan/z165.ogg"
    zy "今天一起回六分街吧。"
    hide zhuyuan with dissolve
    return


## ================= 结局 =================

## ---------- 妮可结局：「狡兔屋的新股东」----------

label nicole_ending:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/comedy.ogg" fadein 1.0
    "冒牌法厄同落网后的第二个礼拜。"
    "绳网上，『法厄同』三个字比以前还响。"
    "狡兔屋门口挂上了一块新招牌。"
    scene cg nicole_end
    show textshade zorder 5
    with Dissolve(1.5)
    "狡兔屋办公室。桌上堆满文件、钞票，还有不知道谁撒的彩带。"
    voice "audio/voice/nicole/n154.ogg"
    n "店长！快看！这个月的账！"
    voice "audio/voice/nicole/n155.ogg"
    n "二十三单！债全还清了！还剩……还剩八千！"
    voice "audio/voice/nicole/n156.ogg"
    n "我们狡兔屋第一次有存款了！"
    "她抓起一把钞票往天上撒。安比在后面面无表情地一张一张捡起来。"
    voice "audio/voice/nicole/n157.ogg"
    n "所以我决定了。"
    voice "audio/voice/nicole/n158.ogg"
    n "法厄同，正式入股狡兔屋。"
    z "我没出钱。"
    voice "audio/voice/nicole/n159.ogg"
    n "你出的是名字！名字比钱值钱！"
    voice "audio/voice/nicole/n160.ogg"
    n "以后狡兔屋每一单都写『法厄同指定合作』。利润五五分。"
    voice "audio/voice/nicole/n161.ogg"
    n "不对，四六。你四我六。……好吧，五五。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    voice "audio/voice/nicole/n162.ogg"
    n "还有件事。"
    voice "audio/voice/nicole/n163.ogg"
    n "那本账本，你还留着吗？"
    z "留着。"
    voice "audio/voice/nicole/n164.ogg"
    n "那就接着留。"
    voice "audio/voice/nicole/n165.ogg"
    n "以后我欠你的，你欠我的，全记上面。"
    voice "audio/voice/nicole/n166.ogg"
    n "一辈子都算不清。"
    voice "audio/voice/nicole/n167.ogg"
    n "这是我妮可·德玛拉这辈子最划算的一笔投资。"
    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    "后来六分街的人都知道了：录像店的店长和狡兔屋的老大，是一对。"
    "她还是赊账，我还是让她赊。"
    "账本已经写到第三本了。第一本的封皮掉了，她拿胶带缠了一圈又一圈。"
    return


## ---------- 艾莲结局：「准时下班」----------

label ellen_ending:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    "夏天到了。"
    "莱卡恩给艾莲批了一个礼拜的假，理由是『最近加班太多』。"
    "她的班，全是在我店里加的。"
    scene cg ellen_end
    show textshade zorder 5
    with Dissolve(1.5)
    "傍晚，河边的长椅。"
    "她咬着一根冰棍，尾巴搭在我腿上。"
    voice "audio/voice/ellen/e160.ogg"
    el "店长，冰棍要化了。"
    z "那你吃快点。"
    voice "audio/voice/ellen/e161.ogg"
    el "不要。吃快了就没了。"
    voice "audio/voice/ellen/e162.ogg"
    el "以前觉得，好吃的要赶紧吃完，不然会被抢。"
    voice "audio/voice/ellen/e163.ogg"
    el "现在觉得，要慢慢吃。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    voice "audio/voice/ellen/e164.ogg"
    el "哲。"
    voice "audio/voice/ellen/e165.ogg"
    el "以后你还当绳匠吗？"
    z "当。"
    voice "audio/voice/ellen/e166.ogg"
    el "嗯。那我也接着接委托。"
    voice "audio/voice/ellen/e167.ogg"
    el "你带路，我剪东西。一起。"
    voice "audio/voice/ellen/e168.ogg"
    el "然后每天十二点前一起回家。"
    voice "audio/voice/ellen/e169.ogg"
    el "准时下班。两个人一起。"
    "她把最后一口冰棍塞进我嘴里。草莓味的。"
    voice "audio/voice/ellen/e170.ogg"
    el "加班费。"
    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    "后来，店里的折叠椅换成了双人沙发，冷气调到了二十二度。"
    "抽屉最里面那根画着鲨鱼的棒棒糖，糖纸都褪色了，还没人吃。"
    return


## ---------- 安比结局：「最后一排」----------

label anbi_ending:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "安比开始在录像店打工了。"
    "妮可说这叫『狡兔屋外派，按小时收费』。安比说是她自己要来的。"
    scene cg anbi_end
    show textshade zorder 5
    with Dissolve(1.5)
    "关店以后，电视上放着《星徽骑士》特别篇，完整版。"
    "她窝在柜台后面的旧沙发里，抱着一大桶爆米花。"
    voice "audio/voice/anbi/a134.ogg"
    ab "店长。第三十七遍了。"
    z "还没看腻？"
    voice "audio/voice/anbi/a135.ogg"
    ab "没有。"
    voice "audio/voice/anbi/a136.ogg"
    ab "每次骑士站起来那一下，我都会想起一件事。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    voice "audio/voice/anbi/a137.ogg"
    ab "下雨。铁轨。你拉住我的手。"
    voice "audio/voice/anbi/a138.ogg"
    ab "那时候我觉得，我也是骑士。"
    voice "audio/voice/anbi/a139.ogg"
    ab "不对。我觉得你是。"
    "她把爆米花桶递过来。最上面那颗是焦糖的，她知道我爱吃焦糖的。"
    voice "audio/voice/anbi/a140.ogg"
    ab "店长。以后一直这样吧。"
    voice "audio/voice/anbi/a141.ogg"
    ab "白天看店。晚上进空洞。关店以后看电影。"
    voice "audio/voice/anbi/a142.ogg"
    ab "你带路，我砍。片子你选，爆米花我买。"
    voice "audio/voice/anbi/a143.ogg"
    ab "汉堡也我买。"
    voice "audio/voice/anbi/a144.ogg"
    ab "这是交易。一辈子的。"
    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    "后来，游戏厅的排行榜第一名一直是同一个名字。"
    "　ANB & Z。"
    "比利挑战了四十多次，每次都差一点。他说那台机器偏心。"
    return


## ---------- 朱鸢结局：「下班的拉面」----------

label zhuyuan_ending:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street.ogg" fadein 1.0
    "鸦的案子结了。"
    "朱鸢升了职。报告上写的是『在匿名绳匠协助下，破获冒名遗弃系列案』。"
    "她复印了一份，寄给了她爸。"
    scene cg zhuyuan_end
    show textshade zorder 5
    with Dissolve(1.5)
    "拉面店，晚上九点。"
    "她穿着制服外套坐在柜台前，筷子夹着面，吹了三次还没往嘴里送。"
    voice "audio/voice/zhuyuan/z166.ogg"
    zy "我爸说，想不通的事吃饱了再想。"
    voice "audio/voice/zhuyuan/z167.ogg"
    zy "我想了很久，想通了一件事。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    voice "audio/voice/zhuyuan/z168.ogg"
    zy "我这辈子大概都没法在报告里写你的名字。"
    voice "audio/voice/zhuyuan/z169.ogg"
    zy "法厄同只能是匿名的。"
    voice "audio/voice/zhuyuan/z170.ogg"
    zy "可我的笔记本里可以写。"
    "她从包里拿出那本旧笔记本，她爸的那本。"
    "最后一页，她爸那行字底下，多了一行新的。"
    "　『放走一个人，有时候是为了留住他。』"
    voice "audio/voice/zhuyuan/z171.ogg"
    zy "哲。我会一直当警察。"
    voice "audio/voice/zhuyuan/z172.ogg"
    zy "你也会一直当绳匠。"
    voice "audio/voice/zhuyuan/z173.ogg"
    zy "我们大概一直会站在线的两边。"
    voice "audio/voice/zhuyuan/z174.ogg"
    zy "可线的两边，也能一起吃拉面。"
    "她终于吃了一口，烫得直吸气，然后笑了。"
    voice "audio/voice/zhuyuan/z175.ogg"
    zy "好吃。"
    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    "后来，她每个礼拜五晚上都来租一盘警匪片。"
    "还片的时候，盒子里总夹着张纸条。"
    "有时候是线索，有时候是『今晚别进空洞，有巡逻』。"
    "有时候只有一句："
    "　『下班了。吃拉面吗？』"
    return


## ---------- 普通结局：「六分街的日常」----------

label ending_normal:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "一个月过去了。"
    if finale_done:
        "冒牌法厄同被抓了。绳网上的骂声，慢慢变成了道歉帖。"
    "录像店还是老样子。早上开门，晚上关门，中间倒带上架收银。"
    show ling idle at stand
    with dissolve
    voice "audio/voice/ling/l72.ogg"
    l "哥，这个月房租交齐了吗？"
    z "交齐了。"
    show ling happy at stand
    voice "audio/voice/ling/l73.ogg"
    l "哇！第一次整个月都没欠！"
    hide ling with dissolve
    "妮可还是来赊账，艾莲还是来蹭冷气。"
    "安比在游戏厅刷纪录，朱鸢在地铁站口冲我点头。"
    "谁都没往前再走一步。"
    "第二天早上，我拉开卷帘门。风铃响了，门口站着的人背着光，看不清是谁。"
    return


## ---------- 后宫结局（二周目）：「Random Play 全员到齐」----------

label ending_harem:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/comedy.ogg" fadein 1.0
    "冒牌法厄同落网后的那个周末。录像店，下午三点。"
    "风铃响了四次。"
    show nicole smug at left_pos
    show ellen idle at right_pos
    with dissolve
    voice "audio/voice/nicole/n168.ogg"
    n "店长！狡兔屋的庆功宴，就在你店里办了！"
    voice "audio/voice/ellen/e171.ogg"
    el "冷气。还有我的椅子。"
    hide nicole
    hide ellen
    show anbi idle at left_pos
    show zhuyuan shy at right_pos
    with dissolve
    voice "audio/voice/anbi/a145.ogg"
    ab "爆米花。买了四桶。"
    voice "audio/voice/zhuyuan/z176.ogg"
    zy "我、我是来还片的。顺便参加一下。"
    hide anbi
    hide zhuyuan
    show ling surprised at stand
    with dissolve
    voice "audio/voice/ling/l74.ogg"
    l "哥，你什么时候认识这么多人了？"
    voice "audio/voice/ling/l75.ogg"
    l "而且她们好像……都知道你是谁？"
    hide ling with dissolve
    show nicole happy at left_pos
    show anbi smug at right_pos
    with dissolve
    voice "audio/voice/nicole/n169.ogg"
    n "当然知道！我是第一个知道的！"
    voice "audio/voice/anbi/a146.ogg"
    ab "第二个。"
    hide nicole
    hide anbi
    show ellen smug at left_pos
    show zhuyuan serious at right_pos
    with dissolve
    voice "audio/voice/ellen/e172.ogg"
    el "我是听出来的。比你们厉害。"
    voice "audio/voice/zhuyuan/z177.ogg"
    zy "我是查出来的。而且我有执法权。"
    hide ellen
    hide zhuyuan
    with dissolve
    "四个人同时转过头来看我。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    "　『所以，店长——』"
    "　『这一个月，你到底最喜欢谁？』"
    show eous confused at eous_side
    with dissolve
    e "嗯呐？"
    "伊埃斯一脚踩下了录像机的播放键。"
    "电视上放的是《最后一次飞行》。爱情片。主角拿戒指回溯时间，结果越退越远。"
    hide eous with dissolve
    "没人再追问了。五个人挤在一张沙发上。"
    "妮可在算爆米花成本。艾莲第二十分钟就睡着了。安比跟着念台词。朱鸢一直在挑剧情的逻辑漏洞。"
    "玲坐在柜台后面，托着下巴看我们，一边在本子上记今天又多用了几度电。"
    if boo_cut():
        "仓库那只缺了一只耳朵的邦布也挤了过来，被伊埃斯推开，又挤过来。"
    else:
        "仓库那只橙耳朵邦布也挤了过来，被伊埃斯推开，又挤过来。"
    "Random Play，今天也是和平而且正常营业的一天，一如未来的许多天一样。"
    return
