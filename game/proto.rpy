## 电视墙 2.0 原型关（开发测试用）：艾莲 + 妮可，地图 proto（大于一屏、所有新格子）

label proto_start:
    stop music fadeout 1.0
    $ hx = HollowTV("proto", "原型测试 · 深入外围", area="零号空洞 · 外围深处", agents=("ellen", "nicole"))
    $ hx_route = "proto"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "【原型关】这张图比屏幕大，镜头会跟着伊埃斯走。"
    "以骸格下面的数字是预计扣血；打不过的会标红，走不进去。"
    "铁丝网要艾莲剪，裂墙要妮可炸。侵蚀满 100 会被强制撤离。"
    jump hollow_loop

label proto_ev_battle:
    show ellen annoyed at stand zorder 3 with dissolve
    el "以骸。……三秒解决。"
    hide ellen with dissolve
    return

label proto_ev_elite:
    show nicole angry at stand zorder 3 with dissolve
    n "这只好大！……还好打赢了。伊埃斯，下次看清楚再冲！"
    hide nicole with dissolve
    return

label proto_ev_wire:
    show ellen idle at stand zorder 3 with dissolve
    el "铁丝网？……咔嚓。好了。"
    hide ellen with dissolve
    return

label proto_ev_crack:
    show nicole happy at stand zorder 3 with dissolve
    n "看我的以太炸弹——轰！路通啦！"
    hide nicole with dissolve
    return

label proto_ev_boss:
    show nicole happy at stand zorder 3 with dissolve
    n "首领都被我们打趴了！保险箱就在后面！"
    hide nicole with dissolve
    return

label proto_hollow_clear:
    hide screen hollow_board
    scene bg black with fade
    show text "{size=64}{color=#e8384f}原型关　通关{/color}{/size}\n\n{size=32}剩余生命 [hx.hp]/[hx.max_hp]　侵蚀 [hx.corruption]　丁尼 [hx.coins]{/size}" at truecenter
    with dissolve
    pause
    return


## ---------- 随机委托地图试玩（开发）：选档位和代理人，每次一张新图 ----------

default genprev_seed = 0

label genprev_start:
    $ _tier = renpy.display_menu([("★ 第 1 档（声望 0）", 1), ("★★ 第 2 档（声望 20）", 2), ("★★★ 第 3 档（声望 40）", 3), ("回标题", "back")])
    if _tier == "back":
        return
    $ _ag = renpy.display_menu([(AGENTS[a]["name"], a) for a in ("ellen", "nicole", "anbi", "zhuyuan")])
    $ genprev_seed = renpy.random.randrange(10 ** 6)
    $ _rows, _fr = gen_map(_tier, genprev_seed)
    stop music fadeout 1.0
    python:
        hx = HollowTV(_rows, "随机委托试玩 · 种子 %d" % genprev_seed, area="零号空洞 · 第 %d 档" % _tier,
                      agents=(_ag,), emult=job_emult(_tier))   # B4：和真委托一样按周数放大
    $ hx_route = "genprev"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    $ renpy.say(None, "【随机委托试玩】第 %d 档，种子 %d。按生成器估算，%s 走扣血最少的路线大约扣 %d 点生命（共 %d）。" % (_tier, genprev_seed, AGENTS[_ag]["name"], int(_fr[_ag] * AGENTS[_ag]["hp"]), AGENTS[_ag]["hp"]))
    jump hollow_loop

label genprev_hollow_clear:
    hide screen hollow_board
    scene bg black with fade
    $ _left = "　".join("%s %d/%d" % (AGENTS[m[0]]["name"], m[1], m[2]) for m in hx.party)
    show text "{size=56}{color=#e8384f}委托完成{/color}{/size}\n\n{size=32}[_left]　侵蚀 [hx.corruption]　局内丁尼 [hx.coins]{/size}" at truecenter
    with dissolve
    pause
    hide text
    jump genprev_start

label genprev_hollow_evac:
    hide screen hollow_board
    scene bg black with fade
    "撤离了。种子 [genprev_seed]——这张图如果觉得太难，记下种子告诉 Claude。"
    jump genprev_start


## ---------- D1 机关试玩（开发）：单向门、限时塌方格、开关红蓝墙、电梯 ----------

label mech_start:
    stop music fadeout 1.0
    $ hx = HollowTV("mech", "机关试玩", area="零号空洞 · 机关", agents=("anbi",))
    $ hx_route = "mech"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "【D1】黄箭头是单向门，只能顺着箭头走。橙边的地板是塌方格，底下写着还剩几步，到点就塌。"
    "红墙拦着电梯。开关在下面，踩一下红墙落下、蓝墙升起，再踩一下换回来。终点在楼上。"
    jump hollow_loop

label mech_hollow_clear:
    hide screen hollow_board
    scene bg black with fade
    show text "{size=64}{color=#e8384f}机关试玩　通关{/color}{/size}\n\n{size=32}走了 [hx.steps] 步　侵蚀 [hx.corruption]{/size}" at truecenter
    with dissolve
    pause
    return


## ---------- D3 解谜试玩（开发）：拉杆灯门、传送点、雪花区 + 信号塔 ----------

label puzzle_start:
    stop music fadeout 1.0
    $ hx = HollowTV("puzzle", "解谜试玩", area="零号空洞 · 解谜", agents=("ellen",))
    $ hx_route = "puzzle"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "【D3】电梯被灯门拦着：门上的灯全亮才开。拉杆上的橙色小菱形表示它连着哪几盏，踩一下就把那几盏全切换一次（亮的灭、灭的亮）。"
    "中间那一圈是雪花区，信号太差，走到旁边也看不清。先去起点下面的信号塔，整片就亮了。"
    "门禁卡在楼上。楼上有个传送点，能直接回到终点旁边。"
    jump hollow_loop

label puzzle_hollow_clear:
    hide screen hollow_board
    scene bg black with fade
    show text "{size=64}{color=#e8384f}解谜试玩　通关{/color}{/size}\n\n{size=32}走了 [hx.steps] 步　侵蚀 [hx.corruption]{/size}" at truecenter
    with dissolve
    pause
    return


## ---------- D2 突发事件试看（开发）：挑事件和随行代理人，直接弹出 ----------

label evprev_start:
    $ _k = renpy.display_menu([(HOLLOW_EVENTS[k]["title"], k) for k in EVENT_KINDS] + [("回标题", "back")])
    if _k == "back":
        return
    $ _ag = renpy.display_menu([(AGENTS[a]["name"], a) for a in ("nicole", "ellen", "anbi", "zhuyuan")])
    # 试看要能看到她的专属选项：好感得 > EVENT_OPTION_AFF
    $ girls[_ag]["met"] = True
    $ girls[_ag]["aff"] = max(girls[_ag]["aff"], EVENT_OPTION_AFF + 10)
    $ hx = HollowTV("alley", "突发事件试看", area="零号空洞 · 事件", agents=(_ag,))
    $ hx_route = "evprev"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    call hollow_event(_k)
    hide screen hollow_board
    jump evprev_start


## ---------- 电视墙 3.0（开发测试）：多层电梯、安比/朱鸢专属格、分人生命、首领两段 ----------

label proto3_tower:
    stop music fadeout 1.0
    $ hx = HollowTV("tower", "3.0 测试 · 旧楼（电梯）", area="零号空洞 · 旧楼", agents=("anbi", "zhuyuan"))
    $ hx_route = "proto3"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "【3.0】两层的旧楼：门禁卡在楼上，坐电梯上去拿。安比能启动断电机关，朱鸢能打开封锁线。"
    jump hollow_loop

label proto3_deep:
    stop music fadeout 1.0
    $ hx = HollowTV("deep", "3.0 测试 · 深处首领", area="零号空洞 · 深处", agents=("ellen", "nicole"))
    $ hx_route = "proto3"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "【3.0】每位代理人各有一条生命；首领分两段结算，中间会切回剧情。"
    jump hollow_loop

label proto3_ev_shock:
    show anbi serious at stand zorder 3 with dissolve
    ab "断电了。……交给我。"
    "一道电光闪过，机关嗡地一声重新运转起来。"
    hide anbi with dissolve
    return

label proto3_ev_cordon:
    show zhuyuan serious at stand zorder 3 with dissolve
    zy "治安局的封锁线。……我有权限，跟我来。"
    hide zhuyuan with dissolve
    return

label proto3_ev_boss_mid:
    show ellen annoyed at stand zorder 3 with dissolve
    el "……还没倒？好麻烦。"
    show nicole angry at stand zorder 3
    n "它要狂暴了！绳匠，撑住——第二段来了！"
    hide nicole
    hide ellen
    with dissolve
    return

label proto3_hollow_clear:
    hide screen hollow_board
    scene bg black with fade
    $ _left = "　".join("%s %d/%d" % (AGENTS[m[0]]["name"], m[1], m[2]) for m in hx.party)
    show text "{size=64}{color=#e8384f}3.0 测试关　通关{/color}{/size}\n\n{size=32}[_left]　侵蚀 [hx.corruption]　丁尼 [hx.coins]{/size}" at truecenter
    with dissolve
    pause
    return
