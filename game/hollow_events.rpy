## D2 空洞突发事件（2026-12-05；F1 12-06 改：增多到 10 种、取消通讯出主意、地图上显示「！」、各有擅长）
## 随机委托图里放着 2–3 个事件格（hollow_gen.rpy 放，翻开后是「！」电视），第一次踩上去弹出事件：
##   开场旁白 → 选项：两个通用选项 + 随行的她的专属选项（如果她对这件事有办法）→ 结果。
## F1：不是每个人每件事都能摆平（用户 12-06）。每个事件只有一位「擅长」的（best：收获最好、没有代价），
##   有的事件另有一位「能办但有代价」的（cost：多涨侵蚀、挨一下、或者要打一架）；其余人只有通用选项。
##   盗洞客只有朱鸢能对付，带人出去安比最在行（用户点名）。
## 专属选项：随行的她（在队、没倒下、好感 > EVENT_OPTION_AFF）。选了信赖 +EVENT_OPTION_TRUST，每人每周只算一次（和回私信一样）。
##   原来好感 ≥ 80 的不在队女主能在通讯里出主意（EVENT_REMOTE），F1 取消了。专属格的远程指导（B3）是另一回事，照旧。
## 每个事件都有一个不扣血的选项，所以不影响生成器的难度检查。
## 效果 fx：coins 丁尼（负数 = 付钱，付不起就付光）、corr 侵蚀、hurt 扣生命（落在生命最高的人身上）、fight 打一场普通以骸、
##          res 共鸣三选一、gamble 一半共鸣一半陷阱（生命 −15、侵蚀 +5）、expo 暴露度。
## 文案在下面的 HOLLOW_EVENTS（审读稿 docs/script/hollow_events.md，用 tools/event_preview.py 导出）。

init python:

    ## 文案：Gemini 初稿（2026-12-05；新 5 种 12-06），按 docs/writing_style.md 改。
    ## narr 是她说完以后的旁白（动作描写、代价怎么来的写在这里）。在空洞里她们叫哲「绳匠」，不叫店长。
    ## kind：best = 擅长、cost = 能办但有代价
    def _sp(text, lines, narr, fx, expr="idle", kind="best"):
        return dict(text=text, lines=lines, narr=narr, fx=fx, expr=expr, kind=kind)

    HOLLOW_EVENTS = {
        "raider": dict(
            title="盗洞客拦路",
            intro=["电视墙切到下一格，巷口横过来一根枪管。",
                   "一个蒙面盗洞客靠着铁皮箱，晃了晃土制猎枪：过路费，三百丁尼。",
                   "伊埃斯「嗯呐」了一声，两只短手捂住了背包。"],
            common=[dict(text="给他 300 丁尼", fx=dict(coins=-300),
                         result="伊埃斯把丁尼递过去。对方对着光晃了晃纸币，验完真假才让开。"),
                    dict(text="不给，硬闯", fx=dict(fight="E"),
                         result="伊埃斯把背包往身后一甩。对面拉开了保险栓。")],
            special={
                # F1：用户点名「盗洞客的事件只有朱鸢能帮」
                "zhuyuan": _sp("亮出治安局证件",
                               ["治安局！空洞内持械勒索，原地蹲下！",
                                "跑得倒快。落下的涉案财物先由你代管，我记下了。"],
                               "证件刚亮出来，那人甩下钱袋，已经蹿出去十米。",
                               dict(coins=200), "serious"),
            }),
        "civilian": dict(
            title="被困的平民",
            intro=["墙角缩着个戴黄头盔的外卖员，怀里抱着歪了盖的保温箱。",
                   "看清伊埃斯不是以骸，他没喊救命，先小声问：现在出去还来得及免差评吗？",
                   "伊埃斯「嗯呢」一声，扭头看信号灯，等我拿主意。"],
            common=[dict(text="带他走一段", fx=dict(corr=5, coins=200),
                         result="绕了好一阵才把他送到边界。他往伊埃斯包里塞了两百丁尼，说比扣全勤划算。"),
                    dict(text="指个出口就走", fx=dict(),
                         result="伊埃斯朝东南边比划了两下。他背好保温箱，贴着墙根摸出去了。")],
            special={
                # F1：用户点名「带人出去的事安比擅长」
                "anbi": _sp("带路撤离",
                            ["跟上。头盔压低，反光太显眼。",
                             "送到了。两百丁尼，两份汉堡套餐。"],
                            "安比专挑墙根死角走。小哥出去的时候，保温箱里的汤一滴没洒。",
                            dict(coins=200), "serious"),
                "zhuyuan": _sp("按规程护送",
                               ["姓名和误入原因我记下了。沿三号应急通道撤离，别跑。",
                                "治安局人员不得收市民谢礼……这算给绳匠的向导费，对吧？"],
                               "朱鸢一路走一路填表，到了边界还问人家要不要开延误证明。伊埃斯回来的时候，以太雾浓了一圈。",
                               dict(coins=200, corr=3), "serious", "cost"),
            }),
        "ambush": dict(
            title="以骸埋伏",
            intro=["伊埃斯头顶的雷达嘀嘀响了两声，屏幕上冒出一团红点。",
                   "前面半截水泥墙后蹲着以骸，就等人自己拐过去。",
                   "伊埃斯刹住短腿，回头「嗯呐」了一声。"],
            common=[dict(text="正面打过去", fx=dict(fight="E"),
                         result="伊埃斯把耳朵往前一甩，滚过拐角，和以骸撞在了一起。"),
                    dict(text="退开，绕远路", fx=dict(corr=3),
                         result="伊埃斯贴着墙根倒退出来，钻进了旁边以太雾更浓的窄巷。")],
            special={
                "ellen": _sp("速战速决",
                             ["左边墙缝漏风，它们反应慢半拍。从那切。",
                              "清完了。那块结晶卖一百，走了。"],
                             "艾莲踩着墙面落下去，剪刀合上，拐角那边就没动静了。",
                             dict(coins=100), "annoyed"),
                "anbi": _sp("抄盲区偷袭",
                            ["左边影子长，是盲区。先手。",
                             "嗯。一百丁尼。它们倒下的姿势很整齐。"],
                            "电光在拐角闪了一下，以骸倒了一排。最后一只倒下前回身挠了伊埃斯一爪子。",
                            dict(coins=100, hurt=10), "serious", "cost"),
            }),
        "chest": dict(
            title="可疑的宝箱",
            intro=["路口正中摆着一只补给箱，新得像刚撕了出厂膜。",
                   "周围的水泥块全积着灰，只有它亮得能照镜子，一点以太锈都没有。",
                   "伊埃斯歪着脑袋「嗯呢」一声，伸手戳了戳箱盖。"],
            common=[dict(text="直接掀开", fx=dict(gamble=True),
                         result="伊埃斯一只手捂住耳朵，另一只手掀开了箱盖。"),
                    dict(text="当没看见", fx=dict(),
                         result="伊埃斯绕着箱子走了个弧线，走出几步还回头瞄了一眼。")],
            special={
                "nicole": _sp("识破诱饵，拆箱",
                              ["别掀！底座垫了弹簧片，盗洞客最爱拿这种新箱子钓冤大头！",
                               "从背面合页拆。里面的东西归我们，就当收他们专利费！"],
                              "妮可卸掉暗扣，把触发器随手一丢，抱出了里面的共鸣。",
                              dict(res=True), "happy"),
                "anbi": _sp("放电让机关短路",
                            ["锁孔里有电流声。对准接缝放电。",
                             "冒烟了。像微波炉热汉堡的声音。嗯，东西没事。"],
                            "一道细电弧闪过锁芯，箱盖弹开一条缝。冒出来的烟里一股以太味，伊埃斯呛得直扇耳朵。",
                            dict(res=True, corr=4), "idle", "cost"),
            }),
        "fake": dict(
            title="冒牌邦布的踪迹",
            intro=["水泥地上有一串小脚印，步幅和伊埃斯差不多，还是新的。",
                   "旁边生锈的铁皮上挂着一撮橙色绒毛。",
                   "伊埃斯比了比脚印，又摸了摸自己的耳朵，「嗯呐」了一声。"],
            common=[dict(text="顺着脚印追", fx=dict(corr=5, coins=300),
                         result="在以太雾里钻了半天，那只邦布早没影了。破纸箱底下压着三百丁尼。"),
                    dict(text="拍下来就走", fx=dict(),
                         result="伊埃斯把脚印拍进存储卡，接着赶路。")],
            special={
                # 伏笔：橙色绒毛 = 冒牌法厄同的邦布。朱鸢不知道哲就是法厄同，取证让治安局的注意力挪开一点（暴露度 −3）
                "zhuyuan": _sp("追踪并取证",
                               ["步距和这撮橙色纤维，我记下了。走左边直道截它。",
                                "这份物证够局里调整调查方向了。三百丁尼，算取证补贴。"],
                               "朱鸢拿镊子夹起橙色绒毛，封进了证物袋。我盯着屏幕上那个袋子看了好一会儿。",
                               dict(coins=300, corr=1, expo=-3), "serious"),
                "nicole": _sp("直奔藏货点",
                              ["脚印踩这么深，肯定揣着货！别跟着绕，穿前面的塌墙截它！",
                               "果然塞在废料堆下面！三百丁尼，记进狡兔屋营业额！"],
                              "妮可闻钱的鼻子比雷达灵，钻塌墙找到了藏货的地方。伊埃斯出来的时候，浑身是以太灰。",
                              dict(coins=300, corr=4), "happy", "cost"),
            }),
        ## ---- F1 新增（12-06）----
        "power": dict(
            title="冒火花的电箱",
            intro=["电视墙切过拐角，通道正中歪着一台旧配电箱。",
                   "箱门敞着，裸线滋滋地冒火星，捷径和墙边的铁皮柜都被它封住了。",
                   "伊埃斯「嗯呢」一声缩起脖子，往后退了半步。"],
            common=[dict(text="垫着胶皮硬拆", fx=dict(hurt=12, coins=100),
                         result="电弧从箱门里跳出来，在伊埃斯手上抽黑了一块。底座下面摸出了一百丁尼。"),
                    dict(text="绕路过去", fx=dict(corr=2),
                         result="多绕了两条岔路才回到正道。伊埃斯鞋底踩了一脚积水。")],
            special={
                "anbi": _sp("改接线路",
                            ["蓝线搭在铁壳上了。退两步。《星徽骑士》里拆引信，也是这么拆的。",
                             "电引走了。柜子的锁也顺便冲开了。丁尼在里面。"],
                            "安比摸出两根备用导线，指尖闪了一下电弧。墙角的铁皮柜「咔哒」弹开了门。",
                            dict(coins=250), "serious"),
                "nicole": _sp("一颗炸弹炸开",
                              ["绕路多亏时间啊！站远点，一颗以太炸弹，路和柜子一起解决！",
                               "看，柜子里的丁尼全震出来了！炸弹钱另算哦。"],
                              "电箱连着柜门一起飞了出去。炸起来的以太雾顺着通道往伊埃斯这边涌。",
                              dict(coins=250, corr=6), "smug", "cost"),
            }),
        "bangboo": dict(
            title="水泥板下的邦布",
            intro=["前面塌了半面砖墙，一块带钢筋的水泥板底下，露出两只灰扑扑的邦布耳朵。",
                   "那只野生邦布卡在缝里，眼睛灯一闪一灭。",
                   "伊埃斯用短手推了推水泥板，推不动，回头冲镜头「嗯呐」直叫。"],
            common=[dict(text="刨开碎砖", fx=dict(corr=5, coins=150),
                         result="掏了二十来分钟碎石，以太雾浓了一圈。邦布钻出来，往伊埃斯包里塞了一把丁尼就跑了。"),
                    dict(text="绕过去", fx=dict(),
                         result="伊埃斯回头看了两眼，还是拐进了下一个路口。")],
            special={
                "ellen": _sp("掀开水泥板",
                             ["……麻烦。往后站，砸到脚我不管。",
                              "好了。它送了块好东西……算我两根棒棒糖的工钱。"],
                             "艾莲转过身，尾巴贴着地面一扫，水泥板翻到了墙根。野生邦布一骨碌爬出来，塞给伊埃斯一枚共鸣。",
                             dict(res=True), "annoyed"),
                "zhuyuan": _sp("按规程营救",
                               ["不能硬掀，底下可能卡着承重筋，会二次塌方。绳匠，帮我看着千斤顶的刻度。",
                                "人……不对，邦布没事就好。这枚共鸣是它的谢礼，你收下吧。"],
                               "朱鸢架好折叠千斤顶，一圈一圈把水泥板撑高。邦布钻出来的时候，以太雾已经漫到了脚踝。",
                               dict(res=True, corr=5), "serious", "cost"),
            }),
        "crystal": dict(
            title="发光的以太晶矿",
            intro=["混凝土墙缝里挤满了紫蓝色的以太结晶，亮得像霓虹招牌。",
                   "晶面上不时闪过一道细纹。看着就娇气，磕重一点，整面都会炸。",
                   "伊埃斯蹲在墙根盯着看，短手伸出去一半，「嗯呢」一声又缩了回来。"],
            common=[dict(text="小心抠几块", fx=dict(coins=150, hurt=10),
                         result="沿着边缘抠下几粒碎晶。手刚抽回来，最里面那截晶簇啪地炸了半边。"),
                    dict(text="不碰，绕过去", fx=dict(),
                         result="真炸了连维修费都赔不起。伊埃斯掉头往前走，耳朵垂了一路。")],
            special={
                "nicole": _sp("定向爆破",
                              ["别瞎抠，碰碎就不值钱了！找准晶根，小当量一震，这活我熟！",
                               "整块下来了！这成色拿去黑市，四百丁尼起步！"],
                              "妮可往晶根的缝里塞了两颗拇指大的爆破弹。一声闷响，整块紫晶落进了她撑开的布兜。",
                              dict(coins=400), "happy"),
                "ellen": _sp("用剪刀撬",
                             ["想要这个？……站远点。别溅到我裙子上。",
                              "炸了一下。我没事。雾浓了，装好就走。"],
                             "艾莲把剪刀插进墙缝一别，一大块结晶崩了下来，断口炸开一团紫雾。",
                             dict(coins=250, corr=6), "idle", "cost"),
            }),
        "sentinel": dict(
            title="失控的巡逻机",
            intro=["路口停着一台掉漆的治安局旧型巡逻机，独眼红光一圈一圈扫过墙面。",
                   "它的轮子卡在碎砖里原地打转，喇叭一顿一顿地重复：请出示通行证。",
                   "伊埃斯刚想贴边溜过去，红光扫了过来。它「嗯呐」一声抱头蹲到了铁箱后面。"],
            common=[dict(text="硬闯过去", fx=dict(fight="E"),
                         result="伊埃斯一脚踹翻了巡逻机。警灯嗡嗡大响，巷子尽头传来以骸的嘶吼。"),
                    dict(text="贴墙溜过去", fx=dict(corr=4),
                         result="趁红光转开，伊埃斯贴着雾最浓的墙缝蹭了过去，沾了一身以太灰。")],
            special={
                "zhuyuan": _sp("报警号让它休眠",
                               ["治安局刑侦特勤组，朱鸢，执行紧急休眠。这批旧型号，我新人培训的时候修过。",
                                "储物格里还扣着一笔无主财物。按规定，暂由协助人员保管。绳匠，收好。"],
                               "朱鸢把证件贴在扫描口上，「嘀」的一声，红光灭了。巡逻机胸口的储物格弹开了。",
                               dict(coins=250), "serious"),
                "ellen": _sp("剪停它",
                             ["……吵死了。我替它静音。",
                              "停了。它断电前叫了半声，好像把附近的东西招过来了。"],
                             "艾莲一剪刀剪断了机身的电线，储物格里滚出一卷丁尼。巡逻机倒下前漏出半声尖啸，走廊深处亮起几双红眼睛。",
                             dict(coins=150, fight="E"), "annoyed", "cost"),
            }),
        "lure": dict(
            title="雾里的求救声",
            intro=["前面拐角灌满了白雾，雾里断断续续飘出女人的声音：救命……有人吗……",
                   "声音从废车堆后面传来，隔两三秒就重复一遍。",
                   "伊埃斯停在雾边不肯往前走，短手捂住耳朵，「嗯呢」叫了两声。"],
            common=[dict(text="进雾里看看", fx=dict(fight="E"),
                         result="摸进雾里才看清，几团黑影蹲在车顶学人说话。求救声刚落，一只爪子砸了下来。"),
                    dict(text="绕道走", fx=dict(),
                         result="空洞里没有这么整齐的求救声。我让伊埃斯拐上了旁边的斜坡。")],
            special={
                "anbi": _sp("听出破绽",
                            ["假的。每一遍的音调都一样。像录像带倒回去重放。",
                             "绕后放倒了。它们窝里有这些。"],
                            "安比贴着墙根绕进死角，刀上带起一道电弧。几只学舌的以骸还没回头，就倒在了废车堆里。窝里翻出了丁尼和一枚共鸣。",
                            dict(coins=150, res=True), "serious"),
                "nicole": _sp("先炸再说",
                              ["哪有活人站在雾里报幕似的喊救命？圈套！先扔一颗试试水！",
                               "哈，果然炸出来两只！可惜东西炸散了大半，就剩这么点。快走！"],
                              "妮可拉掉拉环，往雾心甩了一枚炸弹。藏在车后的以骸被炸懵了，翻起来的雾一下子漫满了整条街。",
                              dict(coins=100, corr=5), "smug", "cost"),
            }),
    }

    ## 专属选项的信赖每人每周只加一次（event_trust_done：她 → 加过的周数）。
    ## 模拟：不限次数会让一周目送对礼物追 4 人满 4 人；「每趟委托一次」满 3 人且只差 1 点；每人每周一次满 2 人，另两人差 3–6 点。

    def event_helpers(hx, kind=None):
        """能出专属主意的人：在队、没倒下、好感 > EVENT_OPTION_AFF，并且这件事她有办法（kind 给了才查）。
        F1 起不在队的不能再在通讯里出主意。"""
        girls = getattr(store, "girls", None) or {}
        need = getattr(store, "EVENT_OPTION_AFF", 50)
        sp = HOLLOW_EVENTS[kind]["special"] if kind else None
        return [m[0] for m in hx.alive()
                if m[0] in GEN_SKILL_OF and girls.get(m[0], {}).get("aff", 0) > need and (sp is None or m[0] in sp)]

    def event_option_ok(hx, fx):
        """选项能不能选：要打架的得打得过；扣生命的不能把人直接打倒（倒了就只能撤离）。"""
        if fx.get("fight"):
            s = hx.simulate("E")
            if not (s and s["won"]):
                return False
        if fx.get("hurt"):
            al = hx.alive()
            if not al or max(m[1] for m in al) <= fx["hurt"]:
                return False
        return True

    def event_menu(hx, kind):
        """选项列表 [(文字, 值)]。值 = ("c", 第几个通用选项) / ("s", 女主)。"""
        ev = HOLLOW_EVENTS[kind]
        items = []
        for i, o in enumerate(ev["common"]):
            if event_option_ok(hx, o["fx"]):
                items.append((o["text"], ("c", i)))
        for g in event_helpers(hx, kind):
            sp = ev["special"][g]
            if event_option_ok(hx, sp["fx"]):
                items.append(("（%s）%s" % (AGENTS[g]["name"], sp["text"]), ("s", g)))
        return items

    def event_apply(hx, fx):
        """结算效果，返回接下来要弹的窗口列表（"fight" / "res"）和一句汇总。"""
        todo, msg = [], []
        n = fx.get("coins", 0)
        if n > 0:
            msg.append("丁尼 +%d" % hx.gain(n))
        elif n < 0:
            pay = min(hx.coins, -n)
            hx.coins -= pay
            msg.append("丁尼 −%d" % pay)
        if fx.get("hurt"):
            hx.hurt(fx["hurt"])
            renpy.play("audio/sfx/bump.ogg", channel="sound")
            msg.append("生命 −%d" % fx["hurt"])
        if fx.get("gamble"):
            if random.random() < 0.5:
                todo.append("res")
            else:
                hx.hurt(15)
                hx.corruption += 5
                renpy.play("audio/sfx/bump.ogg", channel="sound")
                msg.append("陷阱！生命 −15　侵蚀 +5")
        c = fx.get("corr", 0)
        if c:
            hx.corruption = max(0, hx.corruption + c)
            msg.append("侵蚀 %+d" % c)
        if fx.get("expo") and hasattr(store, "exposure"):
            add_exposure(fx["expo"])
            msg.append("暴露度 %+d" % fx["expo"])
        if fx.get("res"):
            todo.append("res")
        if fx.get("fight"):
            todo.append("fight")
        return todo, "　".join(msg)

    def event_trust(hx, g):
        """专属选项的信赖：只加给认识的她，每人每周一次。"""
        girls = getattr(store, "girls", None) or {}
        w = cur_week()
        if g in girls and girls[g].get("met") and store.event_trust_done.get(g) != w:
            store.event_trust_done[g] = w
            gain(g, trust=EVENT_OPTION_TRUST)


default event_trust_done = {}


label hollow_event(kind):
    $ _ev = HOLLOW_EVENTS[kind]
    play sound "audio/sfx/select.ogg"
    # 选项多的时候会盖住对话框，所以开场全部播完再弹选项
    $ renpy.notify("突发事件：" + _ev["title"])
    python:
        for _l in _ev["intro"]:
            renpy.say(None, _l)
        _pick = renpy.display_menu(event_menu(hx, kind))
    if _pick[0] == "c":
        $ _opt = _ev["common"][_pick[1]]
        $ renpy.say(None, _opt["result"])
        $ _fx = _opt["fx"]
    else:
        $ _g = _pick[1]
        $ _sp = _ev["special"][_g]
        $ show_girl(_g, _sp.get("expr", "idle"))
        with dissolve
        python:
            for _l in _sp["lines"]:
                vline(speaker(_g), _l)
                renpy.say(speaker(_g), _l)
            if _sp.get("narr"):
                renpy.say(None, _sp["narr"])
        $ renpy.hide(_g)
        with dissolve
        $ _fx = dict(_sp["fx"])
        $ event_trust(hx, _g)
    $ _todo, _msg = event_apply(hx, _fx)
    if _msg:
        $ renpy.notify(_msg)
    if "fight" in _todo:
        $ hx.enter(hx.pos, "E")
        call screen hx_battle(hx.last_battle)
    if "res" in _todo:
        call screen hx_resonium(hx, hx.roll_resonium())
    return
