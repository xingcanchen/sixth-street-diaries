## 六分街委托簿 —— 试玩版（公共部分：角色、立绘站位、线路选择、电视墙主循环）
## 非官方同人作品，非商业。Helltaker 画风/UI 的 galgame；空洞探索为绝区零式电视墙。

define z = Character("哲", who_color="#d8d8d8")
define l = Character("玲", who_color="#d8d8d8", voice_tag="ling")
define n = Character("妮可 · 狡兔屋老大", who_color="#e8384f", voice_tag="nicole")
define el = Character("艾莲 · 维多利亚家政", who_color="#e8384f", voice_tag="ellen")
define e = Character("伊埃斯", who_color="#d8d8d8")
define ab = Character("安比 · 狡兔屋", who_color="#e8384f", voice_tag="anbi")
define zy = Character("朱鸢 · 治安局", who_color="#e8384f", voice_tag="zhuyuan")
## 反派「鸦」（E3，不配音）：第 3 周还没露名字时叫「灰外套的男人」
define cr = Character("鸦", who_color="#d8d8d8")
define cr_anon = Character("灰外套的男人", who_color="#d8d8d8")

default nicole_aff = 0
default ellen_aff = 0
default hx_route = "nicole"

## 立绘：Helltaker 式半身像（到大腿），人物在上、对话在下；下半身渐隐进对话区的黑底
transform stand:
    xalign 0.5
    yanchor 1.0 ypos 880

## 鸦的冒牌邦布（伊埃斯改色，比伊埃斯小一号站在鸦的脚边 / 身前）
## 第 3 周艾莲揭晓时她剪下了它的橙色左耳：看过那场之后，立绘用 fakeboo cut、文字写「缺了一只耳朵」
init python:
    def boo_cut():
        return store.girls["ellen"]["reveal"]

    def show_boo(at):
        renpy.show("fakeboo cut" if boo_cut() else "fakeboo idle", at_list=[at], zorder=4)

transform boo_feet:
    xalign 0.33
    yanchor 1.0 ypos 900
    zoom 0.8

transform boo_front:    # 挡在鸦身前
    xalign 0.5
    yanchor 1.0 ypos 930
    zoom 0.8

## 鸦跪地：图和站姿一样大（头一样大），整个人往下沉到画面底边
transform kneel_pos:
    xalign 0.5
    yanchor 1.0 ypos 1080

transform kneel_left:
    xalign 0.22
    yanchor 1.0 ypos 1080

transform boo_side:     # 跟在伊埃斯（eous_side）旁边，不挨着
    xalign 0.57
    yanchor 1.0 ypos 900
    zoom 0.8

transform hop:
    xalign 0.5
    yanchor 1.0 ypos 880
    easein 0.08 yoffset -18
    easeout 0.12 yoffset 0

## 对话区的渐黑底，保证白字在任何背景上可读，也让立绘下缘自然消失
image textshade = Fixed(
    Transform("gui/shade.png", yalign=1.0),
    xysize=(1920, 1080))


## 去掉内置快捷键：截图（用户不需要，2026-12-03 整个关掉）、D = 开发者模式的交互式导演
## 鼠标滚轮往上滚会回退剧情（Ren'Py 默认），用户 2026-12-05 要求去掉；快捷菜单里的「回退」和 PageUp 还在。
## 列表界面（历史记录等）里的滚动不受影响，那是界面自己处理的。
init python:
    config.keymap["screenshot"] = []
    config.keymap["director"] = []
    config.keymap["rollback"] = [k for k in config.keymap["rollback"] if not k.startswith("mousedown_4")]


label start:
    $ quick_menu = True
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street.ogg" fadein 1.5

    "新艾利都，六分街。"
    "白天，我是录像店「Random Play」的店长——哲。"
    "到了晚上……好吧，有时候白天也是。我是绳网上代号「法厄同」的绳匠，专门替人在空洞里带路。"
    "今天，会是谁推开这扇门呢？"

    ## 正式流程：四周日程（schedule.rpy）。开发模式下保留单独的序章和测试入口。
    if not config.developer:
        jump campaign_start
    menu:
        "四周日程（正式流程）":
            jump campaign_start
        "狡兔屋的妮可　——　知道我是法厄同":
            jump nicole_start
        "维多利亚家政的艾莲　——　不知道我是法厄同":
            jump ellen_start
        "（开发）空洞 2.0 原型关":
            jump proto_start
        "（开发）空洞 3.0：旧楼（电梯 / 安比 / 朱鸢）":
            jump proto3_tower
        "（开发）空洞 3.0：深处首领（两段）":
            jump proto3_deep
        "（开发）随机委托地图试玩":
            jump genprev_start
        "（开发）空洞机关试玩（单向门 / 塌方 / 开关 / 电梯）":
            jump mech_start
        "（开发）空洞解谜试玩（拉杆灯门 / 传送点 / 雪花区）":
            jump puzzle_start
        "（开发）空洞突发事件试看":
            jump evprev_start
        "（开发）第 1 周剧本试看 / 第 2–4 周 / 美术":
            jump week1_review
        "（开发）四周日程：跳过序章":
            $ init_campaign()
            $ girls["nicole"]["met"] = girls["ellen"]["met"] = True
            $ gain("nicole", aff=14, trust=12)
            $ gain("ellen", aff=13, trust=12)
            $ dennies = 4000
            $ slot = 5
            $ toast = []
            jump campaign_loop


## 电视墙主循环：每条线在进空洞前设好 hx（地图）和 hx_route（线路名），
## 事件由 <线路>_ev_<事件> 标签处理，终点跳到 <线路>_hollow_clear。
label hollow_loop:
    $ renpy.block_rollback()
    # 电视墙一直挂在 master 层不销毁，只切换压暗；探索时 hollow_tv 只负责 HUD 和按键
    show screen hollow_board(hx)
    hide textshade
    $ hx.dim = False
    $ quick_menu = False
    call screen hollow_tv(hx)
    $ ev = _return
    # 电梯换层：不回剧情，整面电视墙淡入淡出成另一层
    if ev == "floor":
        with Dissolve(0.35)
        jump hollow_loop
    $ quick_menu = True
    $ hx.dim = True
    show textshade zorder 5
    if ev == "goal":
        jump expression hx_route + "_hollow_clear"
    if ev == "evac":
        jump hollow_evac
    # 系统弹窗：战斗结算 / 共鸣三选一 / 商店
    if ev == "boss" and hx.boss_phase2:
        # 首领两段：第一段结算 → 剧情（<线路>_ev_boss_mid）→ 第二段（狂暴）结算 → 下面的 <线路>_ev_boss
        call screen hx_battle(hx.last_battle)
        if renpy.has_label(hx_route + "_ev_boss_mid"):
            call expression hx_route + "_ev_boss_mid"
        else:
            "首领以骸发出一声尖啸——它还没倒下，反而狂暴了起来！"
        call screen hx_battle(hx.boss_phase2)
    elif ev in ("battle", "fight", "elite", "boss"):
        call screen hx_battle(hx.last_battle)
    elif ev == "resonium":
        call screen hx_resonium(hx, hx.roll_resonium())
    elif ev == "shop":
        call screen hx_shop(hx)
    # 剧情：每条线可以给任意事件写 <线路>_ev_<事件>，没有就跳过
    if ev == "gate":
        "门禁卡「嘀」地响了一声，闸门缓缓升起。"
    elif ev == "remote":
        # B3：好感 ≥ 80 的她不在队里，通讯里远程指导过专属格
        $ vline(speaker(hx.remote_last[0]), hx.remote_last[1]); renpy.say(speaker(hx.remote_last[0]), "（通讯）" + hx.remote_last[1])
        $ renpy.notify("远程指导：侵蚀 +%d" % REMOTE_SKILL_CORR)
    elif ev and renpy.has_label(hx_route + "_ev_" + ev):
        call expression hx_route + "_ev_" + ev
    elif ev == "switch":
        # D1：随机委托图里第一次踩开关（固定剧情图有自己的台词）
        "拉杆咔哒一声，红墙降了下去，旁边的蓝墙升了起来。再踩一次就换回来。"
    elif ev == "event":
        # D2：空洞突发事件（hollow_events.rpy）。选项里可能打一架、踩陷阱，结束后看要不要撤离
        call hollow_event(hx.event_kind)
        if not hx.alive() or hx.corruption >= 100:
            jump hollow_evac
    jump hollow_loop


## 撤离：HP 归零、侵蚀满 100，或玩家按了「撤离」（hx.retreat）。不是 BAD END——回到入口重来（线路可以写 <线路>_hollow_evac 覆盖）
label hollow_evac:
    $ quick_menu = True
    if renpy.has_label(hx_route + "_hollow_evac"):
        jump expression hx_route + "_hollow_evac"
    play sound "audio/sfx/bump.ogg"
    if getattr(hx, "retreat", False):
        "这样下去过不去。我让伊埃斯先撤了出来。"
    elif hx.corruption >= 100:
        "警报声刺耳地响起——侵蚀已经满了。伊埃斯的信号断断续续。"
    else:
        "小队撑不住了。伊埃斯拉响了撤离信号。"
    e "嗯呐……嗯呢……"
    "我们从空洞里撤了出来。这一趟捡到的丁尼，全丢在里面了。"
    "……喘口气，再进去一次吧。"
    $ hx = hx.restart()
    jump hollow_loop
