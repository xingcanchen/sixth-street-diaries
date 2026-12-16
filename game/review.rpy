## 开发：第 2–4 周 / 结局剧本试看。从「第 1 周剧本试看 / 美术试看」进入，逐段单独播放，看完回到列表。
## 每段播放前按剧情需要摆好前置状态（都认识、前面的心动数、揭晓与否、主线是否看过）。

init 1 python:
    REVIEW_DATE_LOCS = [("nicole", ("ramen", "newsstand", "store", "sage", "garage")),
                        ("ellen", ("store", "cafe", "arcade", "toys")),
                        ("anbi", ("arcade", "cafe", "store", "err404", "records")),
                        ("zhuyuan", ("metro", "store", "meowchief", "parking"))]
    REVIEW_WEEKS = [
        ("第 2 周", 2, [
            ("主线：你在哪（周二夜）", "main_w2"),
            ("周日结算：左耳", "week_settle"),
            ("朱鸢 · 第一次随行（C4）", "zhuyuan_first_job"),
            ("朱鸢 · 心动 1", "zhuyuan_heart_1"),
            ("朱鸢 · 心动 2", "zhuyuan_heart_2"),
            ("妮可 · 心动 2", "nicole_heart_2"),
            ("艾莲 · 心动 2", "ellen_heart_2"),
            ("安比 · 心动 2", "anbi_heart_2"),
        ]),
        ("第 3 周", 3, [
            ("主线：封锁（周二夜）", "main_w3"),
            ("身份危机（暴露度 ≥ 60）", "crisis_1"),
            ("第二次身份危机（暴露度 ≥ 80）", "crisis_2"),
            ("周日结算：鸦", "week_settle"),
            ("妮可 · 心动 3", "nicole_heart_3"),
            ("妮可 · 守密（CG）", "nicole_reveal"),
            ("艾莲 · 心动 3", "ellen_heart_3"),
            ("艾莲 · 揭晓（CG）", "ellen_reveal"),
            ("安比 · 心动 3", "anbi_heart_3"),
            ("安比 · 守密（CG）", "anbi_reveal"),
            ("朱鸢 · 心动 3", "zhuyuan_heart_3"),
            ("朱鸢 · 揭晓（CG）", "zhuyuan_reveal"),
        ]),
        ("第 4 周", 4, [
            ("主线（上）：裂隙（周三白天）", "main_w4a"),
            ("主线（下）：进零号空洞深处打首领", "main_w4b"),
            ("首领战中段：鸦现身 → 首领倒下（不用打）", "finale_boss_review"),
            ("首领战后：抓住鸦（不用打）", "finale_hollow_clear"),
            ("周日结算：一个月", "week_settle"),
            ("妮可 · 心动 4", "nicole_heart_4"),
            ("艾莲 · 心动 4", "ellen_heart_4"),
            ("安比 · 心动 4", "anbi_heart_4"),
            ("朱鸢 · 心动 4", "zhuyuan_heart_4"),
        ]),
        ("约会 · 第 1–2 周版（C2）", 2, [(HERO[g]["name"] + " · " + LOC_NAME[l], "%s_date_%s_1" % (g, l))
                                    for g, ls in REVIEW_DATE_LOCS for l in ls]),
        ("约会 · 第 3–4 周版（C2）", 3, [(HERO[g]["name"] + " · " + LOC_NAME[l], "%s_date_%s_2" % (g, l))
                                    for g, ls in REVIEW_DATE_LOCS for l in ls]),
        ("隐藏委托（C3，跳过空洞）", 3, [("鸦的线索 1：" + HIDDEN_BY_ID["crow_1"]["title"], "crow_1"),
                                     ("鸦的线索 2：" + HIDDEN_BY_ID["crow_2"]["title"], "crow_2"),
                                     ("鸦的线索 3：" + HIDDEN_BY_ID["crow_3"]["title"], "crow_3"),
                                     ("妮可：" + HIDDEN_BY_ID["nicole_job"]["title"], "nicole_job"),
                                     ("艾莲：" + HIDDEN_BY_ID["ellen_job"]["title"], "ellen_job"),
                                     ("安比：" + HIDDEN_BY_ID["anbi_job"]["title"], "anbi_job"),
                                     ("朱鸢：" + HIDDEN_BY_ID["zhuyuan_job"]["title"], "zhuyuan_job")]),
        ("结局", 4, [
            ("妮可结局（CG）", "nicole_ending"),
            ("艾莲结局（CG）", "ellen_ending"),
            ("安比结局（CG）", "anbi_ending"),
            ("朱鸢结局（CG）", "zhuyuan_ending"),
            ("普通结局", "ending_normal"),
            ("后宫结局（二周目）", "ending_harem"),
            ("坏结局：法厄同停业（暴露度 100）", "ending_exposed"),
        ]),
    ]

    def review_setup(week, lab):
        """摆好试看前置状态。"""
        init_campaign()
        for g in HEROINES:
            s = store.girls[g]
            s["met"] = True
            s["aff"] = s["trust"] = 60
            s["hearts"] = {2: 1, 3: 2, 4: 3}[week]
            s["reveal"] = week >= 4
        store.w2_done = week >= 3 or lab not in ("main_w2",)
        store.fake_ear_seen = store.w2_done
        store.w3_done = week >= 4
        store.finale_done = lab.endswith("_ending") or lab in ("ending_normal", "ending_harem")
        store.finale_team = ["ellen", "zhuyuan"]
        store.exposure = {"crisis_1": 60, "crisis_2": 80, "ending_exposed": 100}.get(lab, 20)
        if "_heart_4" in lab or lab.endswith("_ending") or lab == "ending_harem":
            for g in HEROINES:
                store.girls[g]["reveal"] = True
        # 周日结算放在当周周日夜；其余默认周三白天
        store.slot = (week - 1) * 14 + (13 if lab == "week_settle" else 4)


label script_review:
    scene black
    $ _wk = renpy.display_menu([(w[0], i) for i, w in enumerate(REVIEW_WEEKS)] + [("返回", "back")])
    if _wk == "back":
        return

label script_review_week:
    $ _name, _week, _items = REVIEW_WEEKS[_wk]
    $ _lab = renpy.display_menu([(c, l) for c, l in _items] + [("返回", "back")])
    if _lab == "back":
        jump script_review
    $ review_setup(_week, _lab)
    if "_heart_" in _lab:
        $ slot += renpy.display_menu([("白天约见时触发", 0), ("夜晚委托通关后触发", 1)])
    elif _lab == "finale_hollow_clear":
        $ _with_zy = renpy.display_menu([("队伍里有朱鸢", True), ("队伍里没有朱鸢", False)])
        $ finale_team = ["ellen", "zhuyuan"] if _with_zy else ["nicole", "anbi"]
        $ crow_reported = renpy.display_menu([("没把账本交给朱鸢", False), ("账本交给了朱鸢", True)])
    elif _lab == "finale_boss_review":
        $ finale_team = renpy.display_menu([("艾莲 + 朱鸢", ["ellen", "zhuyuan"]), ("妮可 + 安比", ["nicole", "anbi"])])
        $ crow_reported = renpy.display_menu([("没把账本交给朱鸢", False), ("账本交给了朱鸢", True)])
    $ renpy.hide_screen("say")
    scene bg store
    if _lab == "finale_boss_review":
        scene bg hollow
        show textshade zorder 5
    call review_play(_lab)
    $ flush_toast()
    scene black
    $ renpy.say(None, "【试看】这一段结束。数值变化：" + ("、".join(last_toast) or "无"))
    jump script_review_week


## 播一段：约会先摆好地点背景；隐藏委托播「出发前 + 通关后」，跳过空洞
label review_play(lab):
    if "_date_" in lab:
        $ _loc = lab.split("_date_")[1].rsplit("_", 1)[0]
        $ renpy.scene()
        $ renpy.show("bg " + _loc if renpy.has_image("bg " + _loc) else "bg street")
        show textshade zorder 5
        call expression lab
        $ renpy.hide(lab.split("_date_")[0])
    elif lab in HIDDEN_BY_ID:
        python:
            store.hidden_job = lab
            store.hj = HIDDEN_BY_ID[lab]
            store.job_girl = hj["partner"] or "zhuyuan"
            store.hx = HollowTV(gen_map(3, hj["seed"])[0], hj["title"], agents=(job_girl,))
            store.rep = 40
            store.zhuyuan_first_done = True     # 试看只播委托本身；第一次随行那场单独在第 2 周列表里
        scene bg store_night
        show textshade zorder 5
        call expression lab + "_intro"
        scene bg hollow
        show textshade zorder 5
        call expression lab + "_clear"
        $ renpy.hide(job_girl)
    else:
        call expression lab
    return


## 自动走查（test scripts 用）：每段都播一遍，选项随机，快进跳过对白。不含要真打的 main_w4b。
label review_autoplay:
    $ _auto_ok = []
    python:
        _auto_list = [(w[1], l) for w in REVIEW_WEEKS for c, l in w[2] if l != "main_w4b"]
    $ _ai = 0
label review_autoplay_next:
    if _ai >= len(_auto_list):
        jump review_autoplay_done
    $ _week, _lab = _auto_list[_ai]
    $ review_setup(_week, _lab)
    $ slot += _ai % 2 if "_heart_" in _lab else 0
    $ crow_reported = _lab.startswith("finale") and _ai % 2 == 1   # 首领中段、被捕两段各走一种
    python:
        with open(config.basedir + "/tests/autoplay.log", "a", encoding="utf-8") as _fh:
            _fh.write(_lab + "\n")
    call review_play(_lab)
    $ _auto_ok.append(_lab)
    $ _ai += 1
    jump review_autoplay_next
label review_autoplay_done:
    $ config.skipping = None
    python:
        with open(config.basedir + "/tests/autoplay.log", "a", encoding="utf-8") as _fh:
            _fh.write("DONE %d\n" % len(_auto_ok))
    scene black
    $ renpy.say(None, "【走查】%d 段全部播完。" % len(_auto_ok))
    return
