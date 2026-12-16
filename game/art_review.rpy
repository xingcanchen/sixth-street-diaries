## ---------- 美术试看（开发）：地点背景 / 揭晓与结局 CG / 立绘表情 ----------
## CG 还没有对应剧本（第 3、4 周再写），先在这里看效果。

init python:
    ART_CG = [
        ("cg nicole_reveal", "妮可 · 守密（天台，嘘）"), ("cg nicole_end", "妮可 · 结局（狡兔屋分钱）"),
        ("cg ellen_reveal", "艾莲 · 揭晓（空洞里认出法厄同）"), ("cg ellen_end", "艾莲 · 结局（夕阳冰棍）"),
        ("cg anbi_reveal", "安比 · 守密（雨夜铁轨，伸手）"), ("cg anbi_end", "安比 · 结局（录像店爆米花）"),
        ("cg zhuyuan_reveal", "朱鸢 · 揭晓（雨夜录像店）"), ("cg zhuyuan_end", "朱鸢 · 结局（下班吃拉面）"),
    ]
    ## C3「她的委托」四单通关时的 CG（hidden_jobs.rpy 里 hidden_cg 播）
    ART_JOB_CG = [
        ("cg nicole_job", "妮可 · 狡兔屋的老债主（抱着保险箱）"), ("cg ellen_job", "艾莲 · 夜间清扫（舞厅扫地）"),
        ("cg anbi_job", "安比 · 比利的瞄准义体（找回瞄准义体）"), ("cg zhuyuan_job", "朱鸢 · 十五年前的失踪案（打开铁盒）"),
    ]
    ## 地点背景：跟着地点表走（E1 加了新地点），没图的跳过
    ART_BG = [("bg " + l[0], l[1]) for l in LOCATIONS if l[0] not in ("store", "shop")]
    ART_EXPR = ["idle", "happy", "angry", "shy", "surprised", "sad", "smug", "serious"]
    ## 立绘一组：(名字, [(图像名, 站位), ...])
    ART_SPRITES = {
        "ling": ("玲", [("ling " + e, "stand") for e in ART_EXPR]),
        "ellen": ("艾莲", [("ellen " + e, "stand") for e in ["surprised", "sad", "smug", "serious"]]),
        "crow": ("鸦", [("crow " + e, "stand") for e in ["calm", "sneer", "angry", "panic"]]
                 + [("crow kneel", "kneel_pos"), ("fakeboo idle", "boo_side", "冒牌邦布（伊埃斯改色）"),
                    ("fakeboo cut", "boo_side", "冒牌邦布 · 左耳被艾莲剪掉之后（第 3 周艾莲揭晓之后）")]),
    }

## E4：以骸图标一页看全（电视墙格子原大的 1.3 倍）
screen art_eth():
    add Solid("#1a1420")
    vbox:
        xalign 0.5 ypos 36
        spacing 14
        for _tier, _lab in (("E", "小兵"), ("X", "精英"), ("Z", "首领")):
            text _lab size 30 color "#ffb347"
            hbox:
                spacing 22
                for _eid, _ename in ETHEREALS[_tier]:
                    vbox:
                        spacing 2
                        add ("tv/eth/%s.png" % _eid) zoom 1.3
                        text _ename size 24 xalign 0.5 color "#ffffff"

label art_review:
    scene black
    $ _pick = renpy.display_menu([("地点背景（%d 张）" % len([b for b in ART_BG if renpy.has_image(b[0])]), "bg"),
                                  ("揭晓 / 结局 CG（%d 张）" % len(ART_CG), "cg"),
                                  ("她的委托 CG（%d 张）" % len(ART_JOB_CG), "jobcg"), ("玲 · 8 个表情", "ling"), ("艾莲 · 新补的 4 个表情", "ellen"),
                                  ("鸦 · 5 个表情 + 冒牌邦布（有耳 / 缺耳）", "crow"),
                                  ("以骸图标（%d 种）" % len(ETH_BY_ID), "eth"), ("返回", "back")])
    if _pick == "back":
        return
    if _pick == "eth":
        show screen art_eth
        $ renpy.say(None, "以骸图标：小兵 %d 种、精英 %d 种、首领 %d 种。空洞里每个以骸格按地图和位置固定是其中一种。"
                    % (len(ETHEREALS["E"]), len(ETHEREALS["X"]), len(ETHEREALS["Z"])))
        hide screen art_eth
        jump art_review
    if _pick in ("bg", "cg", "jobcg"):
        python:
            for _img, _cap in {"bg": ART_BG, "cg": ART_CG, "jobcg": ART_JOB_CG}[_pick]:
                if not renpy.has_image(_img):
                    continue
                renpy.scene()
                renpy.show(_img)
                renpy.with_statement(dissolve)
                renpy.say(None, _cap)
    else:
        python:
            _name, _list = ART_SPRITES[_pick]
            for _it in _list:
                _img, _at = _it[0], _it[1]
                renpy.scene()
                # 鸦只在空洞里出场，放在空洞背景上看
                renpy.show("bg hollow" if _pick == "crow" else "bg store")
                renpy.show(_img, at_list=[getattr(store, _at)])
                renpy.with_statement(dissolve)
                renpy.say(None, _it[2] if len(_it) > 2 else "%s · %s" % (_name, _img.split(" ", 1)[1]))
    jump art_review
