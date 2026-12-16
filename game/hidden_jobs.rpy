## C3：隐藏委托（夜晚绳网委托板，声望 ≥ 40 才看得到）。草稿 v1（2026-12-03），未配音。
## 两类：
##   「鸦的线索」三单（谁陪都行）：拿到鸦的证据；第三单做完、朱鸢够信任你时可以把证据交给她（crow_reported），
##    第 4 周首领战会变简单，台词也会变。
##   「她的委托」四单（必须带她）：心动 ≥ 2、信赖 ≥ 50 时出现；通关信赖 +HIDDEN_JOB_TRUST，有 CG 的话播 CG。
## 地图：第 3 档随机生成器 + 固定种子（每单的图固定）。撤离不算做完，下一晚还在。
## CG（cg <女主>_job）还没画：有图就播，没图跳过。见 docs/backlog.md C3。

define bl = Character("比利 · 狡兔屋", who_color="#d8d8d8")

init python:
    HIDDEN_JOBS = [
        dict(id="crow_1", title="旧货运站的充电桩", client="匿名（玲转来的）", partner=None, seed=7101, pay=2000),
        dict(id="crow_2", title="楼顶摄像头的接收器", client="狡兔屋", partner=None, seed=7102, pay=2000),
        dict(id="crow_3", title="鸦的旧据点", client="匿名", partner=None, seed=7103, pay=2500),
        dict(id="nicole_job", title="狡兔屋的老债主", client="妮可", partner="nicole", seed=7201, pay=2000),
        dict(id="ellen_job", title="维多利亚家政 · 夜间清扫", client="冯 · 莱卡恩", partner="ellen", seed=7202, pay=2400),
        dict(id="anbi_job", title="比利的瞄准义体", client="安比", partner="anbi", seed=7203, pay=1600),
        dict(id="zhuyuan_job", title="十五年前的失踪案", client="朱鸢（私人）", partner="zhuyuan", seed=7204, pay=1500),
    ]
    HIDDEN_BY_ID = dict((h["id"], h) for h in HIDDEN_JOBS)
    HIDDEN_REP = 40

    def hidden_available(h):
        if h["id"] in store.hidden_done or store.rep < HIDDEN_REP:
            return False
        hid, w = h["id"], cur_week()
        before_finale = store.slot < 51 and not store.finale_done
        if hid == "crow_1":
            return store.w2_done and before_finale
        if hid == "crow_2":
            return "crow_1" in store.hidden_done and w >= 3 and before_finale
        if hid == "crow_3":
            return "crow_2" in store.hidden_done and w >= 3 and before_finale
        g = h["partner"]
        s = store.girls[g]
        return girl_present(g) and s["hearts"] >= 2 and s["trust"] >= 50

    def hidden_tonight():
        return [h for h in HIDDEN_JOBS if hidden_available(h)]

    def hidden_partner_ok(hid, g):
        p = HIDDEN_BY_ID[hid]["partner"]
        return g is not None and (p is None or p == g)

    ## 鸦的线索三单里，随行的人各说一句（进空洞前）
    CROW_PARTNER_LINE = {
        "nicole": ("n", "serious", "鸦的东西？那我得仔细看看。能卖钱的我先挑。……开玩笑的。"),
        "ellen": ("el", "annoyed", "那只橙耳朵的窝？……剪刀我磨过了。"),
        "anbi": ("ab", "serious", "灰外套。这次我在前面。"),
        "zhuyuan": ("zy", "serious", "冒牌法厄同的线索？……这次行动我不会写进报告。暂时。"),
    }


## ---------- 通用流程 ----------

label hidden_run(hid, g):
    $ hidden_job = hid
    $ hj = HIDDEN_BY_ID[hid]
    $ job_girl = g
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/commission.ogg" fadein 1.0
    $ renpy.say(None, "绳网 · 隐藏委托「%s」——委托人：%s。" % (hj["title"], hj["client"]))
    call expression hid + "_intro"
    if hid == "zhuyuan_job":
        # 她自己出钱的委托，来意在 intro 里交代过了（要心动 2 + 信赖 50，实际上碰不到「第一次带她」）
        $ zhuyuan_first_done = True
    elif zhuyuan_first_due(g):
        call zhuyuan_first_job          # C4：第一次带朱鸢，进空洞前交代她为什么来
    stop music fadeout 1.0
    $ _rows = gen_map(3, hj["seed"])[0]
    $ hx = HollowTV(_rows, hj["title"], area="零号空洞 · 旧城区", agents=(g,), emult=job_emult(3))
    $ hx_route = "hidden"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    e "嗯呐！"
    jump hollow_loop

label hidden_hollow_clear:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    with dissolve
    python:
        add_dennies(hj["pay"] + hx.coins, "隐藏委托报酬")
        store.rep += REP_PER_JOB
        store.toast.append("绳网声望 +%d" % REP_PER_JOB)
        gain(job_girl, aff=JOB_AFF, trust=HIDDEN_JOB_TRUST)
        add_exposure(JOB_EXPOSURE)
        if not knows(job_girl):
            add_exposure(JOB_EXPOSURE_UNINFORMED)
        store.hidden_done.add(hidden_job)
    call expression hidden_job + "_clear"
    $ renpy.hide(job_girl)
    $ _ev = pending_event(job_girl)
    if _ev:
        call girl_event(job_girl, _ev)
        $ renpy.hide(job_girl)
    return

label hidden_hollow_evac:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    with dissolve
    play sound "audio/sfx/bump.ogg"
    if getattr(hx, "retreat", False):
        "这一单今晚拿不下。我让伊埃斯拉响了撤离信号。"
    else:
        "撑不住了。伊埃斯拉响了撤离信号。"
    if "beacon" in ling_mods and hx.coins:
        $ add_dennies(hx.coins // 2, "回程信标")
        "回程信标亮着，捡到的丁尼带回来一半。"
    "委托没做完。不过这一单还挂在绳网上，下回还能接。"
    $ add_exposure(JOB_EXPOSURE)
    $ gain(job_girl, trust=JOB_FAIL_TRUST)
    return

label crow_partner_line:
    if zhuyuan_first_due(job_girl):
        return      # 第一次带朱鸢：她紧接着在封锁带前自我介绍（zhuyuan_first_job），这句先不说
    python:
        _who, _ex, _txt = CROW_PARTNER_LINE[job_girl]
        show_girl(job_girl, _ex)
        renpy.with_statement(dissolve)
        vline(getattr(store, _who), _txt)
        renpy.say(getattr(store, _who), _txt)
        renpy.hide(job_girl)
    return


## ================= 鸦的线索 =================

## ---------- 1：旧货运站的充电桩 ----------

label crow_1_intro:
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l76.ogg"
    l "哥，这单是我挂的。匿名，委托人写我自己。"
    voice "audio/voice/ling/l77.ogg"
    l "艾莲说那只橙耳朵是在旧货运站出现的。邦布不能一直待在空洞里，要充电。"
    voice "audio/voice/ling/l78.ogg"
    l "我把那一片的以太读数筛了一遍，有个地方的电流不对劲，像有人偷接了旧电网。"
    z "它的窝。"
    voice "audio/voice/ling/l79.ogg"
    l "嗯。去看看就回来，别恋战。"
    hide ling with dissolve
    call crow_partner_line
    return

label crow_1_clear:
    "货运站最里面，一节翻倒的车厢底下，藏着一个改装过的充电桩。"
    "插头的形状和伊埃斯的一模一样。旁边扔着一堆用过的电池，壳上都刮掉了编号。"
    "伊埃斯凑过去闻了闻，往后退了两步。"
    e "嗯呢……"
    "充电桩侧面贴着一张维修单。字被以太腐蚀了大半，只剩一个签名的开头：『鸦——』"
    "我把维修单撕下来，夹进了终端的保护套里。"
    scene bg store_night
    show textshade zorder 5
    with fade
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l80.ogg"
    l "『鸦』……"
    voice "audio/voice/ling/l81.ogg"
    l "我去绳网旧档案里翻翻这个名字。哥，先别跟别人说。"
    hide ling with dissolve
    return


## ---------- 2：楼顶摄像头的接收器 ----------

label crow_2_intro:
    show anbi serious at stand
    with dissolve
    "委托是狡兔屋挂的。发单的是安比，备注只有一行字：『拆了三个摄像头。信号往空洞里去。』"
    voice "audio/voice/anbi/a219.ogg"
    ab "店长。摄像头拍的东西，要传到一个地方。"
    voice "audio/voice/anbi/a220.ogg"
    ab "我跟着信号走到空洞边上，就没了。"
    voice "audio/voice/anbi/a221.ogg"
    ab "接收器在里面。拆了它，他就看不见你了。"
    hide anbi with dissolve
    call crow_partner_line
    return

label crow_2_clear:
    "接收器装在一根倒下的信号塔上，天线全朝着六分街的方向。"
    "旁边的箱子里有一沓冲印出来的照片。录像店的后窗，凌晨两点，终端的蓝光。"
    "还有一张，是玲在门口收快递。"
    "我把照片一张一张塞进口袋，最后把接收器的电源线扯了出来。"
    $ show_girl(job_girl, "serious")
    with dissolve
    if job_girl == "anbi":
        voice "audio/voice/anbi/a222.ogg"
        ab "……他拍玲了。"
        voice "audio/voice/anbi/a223.ogg"
        ab "下次见面，我不收刀。"
    elif job_girl == "nicole":
        voice "audio/voice/nicole/n246.ogg"
        n "拍人家妹妹？这种人连黑市都不收！"
        voice "audio/voice/nicole/n247.ogg"
        n "照片都给我，我拿回去烧。底片钱我出。"
    elif job_girl == "ellen":
        voice "audio/voice/ellen/e237.ogg"
        el "……恶心。"
        "她把接收器又剪了两刀，剪成了三截。"
    else:
        voice "audio/voice/zhuyuan/z270.ogg"
        zy "非法监控，侵犯隐私……这些都可以单独立案。"
        voice "audio/voice/zhuyuan/z271.ogg"
        zy "……照片上的店，是你的店吧，店长。"
        z "我替店长来的。"
        voice "audio/voice/zhuyuan/z272.ogg"
        zy "……嗯。我什么都没听见。"
    return


## ---------- 3：鸦的旧据点 ----------

label crow_3_intro:
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l82.ogg"
    l "哥，旧档案翻到了。三年前鸦被封号之前，在零号空洞旧城区租过一个仓库。"
    voice "audio/voice/ling/l83.ogg"
    l "封号以后仓库没退。租金一直有人在交，从一个空壳账户。"
    voice "audio/voice/ling/l84.ogg"
    l "如果他有记账的习惯……里面应该有东西。"
    hide ling with dissolve
    call crow_partner_line
    return

label crow_3_clear:
    "仓库的门是用以太锁锁着的。伊埃斯对着锁孔『嗯呐』了半天，锁开了。玲远程破的。"
    "里面很整齐，整齐得不像一个人在空洞里过了三年。"
    "墙上钉着一张零号空洞的地图，上面画满了红圈。每一个红圈旁边写着一个日期，和一样东西：怀表、录像带、收音机……"
    "桌上有一本账本。最近一页写着十一个名字，都是这个月被丢在空洞里的委托人。"
    "每个名字后面，写着他们带进空洞的那件旧东西，和一个读数。"
    "这是证据。够让治安局重新查一遍『法厄同案』的证据。"
    scene bg store_night
    show textshade zorder 5
    with fade
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l85.ogg"
    l "哥，这本账本要是交出去，冒牌货就藏不住了。"
    voice "audio/voice/ling/l86.ogg"
    l "可是交给谁？绳网上一贴，他会跑。交给治安局，人家会问：你是怎么拿到的？"
    $ _can_report = girls["zhuyuan"]["met"] and (knows("zhuyuan") or girls["zhuyuan"]["trust"] >= 60)
    if _can_report:
        voice "audio/voice/ling/l87.ogg"
        l "……朱鸢警官。她会信你吗？"
        menu:
            "把账本交给朱鸢。":
                $ crow_reported = True
                hide ling with dissolve
                scene bg metro
                show textshade zorder 5
                with fade
                show zhuyuan serious at stand
                with dissolve
                "第二天早上，岗亭的桌上多了一个牛皮纸袋。没署名。"
                "朱鸢翻了三页，抬头往四周看了一圈。我在街对面买面包。"
                if knows("zhuyuan"):
                    voice "audio/voice/zhuyuan/z273.ogg"
                    zy "（小声）……法厄同。你去过他的仓库？"
                    voice "audio/voice/zhuyuan/z274.ogg"
                    zy "下次这种事，叫上我。我有搜查令，你没有。"
                else:
                    voice "audio/voice/zhuyuan/z275.ogg"
                    zy "（自言自语）……十一个名字。每一个都对得上。"
                    voice "audio/voice/zhuyuan/z276.ogg"
                    zy "是谁送来的……"
                show zhuyuan idle at stand
                voice "audio/voice/zhuyuan/z277.ogg"
                zy "我会拿去给上面看。这次他们不能再说是巧合了。"
                $ gain("zhuyuan", trust=5)
                hide zhuyuan with dissolve
            "先自己留着。":
                voice "audio/voice/ling/l88.ogg"
                l "也好。留着，等用得上的时候。"
                hide ling with dissolve
    else:
        voice "audio/voice/ling/l89.ogg"
        l "……先留着吧。现在交出去，谁都会先怀疑我们。"
        hide ling with dissolve
    return


## ================= 她的委托 =================

## ---------- 妮可：狡兔屋的老债主 ----------

label nicole_job_intro:
    show nicole serious at stand
    with dissolve
    voice "audio/voice/nicole/n248.ogg"
    n "法厄同，这单我付钱。真的付。"
    voice "audio/voice/nicole/n249.ogg"
    n "狡兔屋最早欠过一个人一笔钱，三年前，那时候连比利都还没来。"
    voice "audio/voice/nicole/n250.ogg"
    n "他今天找上门了。说可以不要钱，只要我去空洞里把他的保险箱拿回来。"
    z "又是保险箱。"
    show nicole smug at stand
    voice "audio/voice/nicole/n251.ogg"
    n "这回不骗你。箱子在旧城区，地址我有，密码我没有。"
    show nicole idle at stand
    voice "audio/voice/nicole/n252.ogg"
    n "拿回来，这笔账就两清。狡兔屋最老的一笔账。"
    hide nicole with dissolve
    return

label nicole_job_clear:
    $ show_girl("nicole", "idle")
    with dissolve
    "保险箱卡在一栋塌了一半的写字楼里。妮可抱着它，抱得很紧。"
    voice "audio/voice/nicole/n253.ogg"
    n "拿到了。"
    "箱子侧面贴着一张泛黄的标签：『狡兔屋 · 第一份合同 · 抵押品』。"
    voice "audio/voice/nicole/n254.ogg"
    n "……这是我的。"
    voice "audio/voice/nicole/n255.ogg"
    n "当年我把狡兔屋第一份合同押给了他，换了三千丁尼。房租。"
    voice "audio/voice/nicole/n256.ogg"
    n "后来他进了空洞就没出来，箱子也跟着没了。我一直以为这笔账永远还不上了。"
    call hidden_cg("nicole")
    "她把箱子打开。里面只有一张纸，和一张照片。"
    "照片上是三年前的妮可，站在一间空荡荡的办公室门口，举着一块手写的牌子：狡兔屋，开张。"
    show nicole shy at stand
    voice "audio/voice/nicole/n257.ogg"
    n "那时候好穷啊。"
    voice "audio/voice/nicole/n258.ogg"
    n "现在也穷。可是现在有比利，有安比，还有……"
    "她没说完，把照片揣进了胸口的口袋，拍了两下。"
    show nicole smug at stand
    voice "audio/voice/nicole/n259.ogg"
    n "这单的报酬，我付了。另外——"
    voice "audio/voice/nicole/n260.ogg"
    n "这次欠你的，记在另一本上。"
    return


## ---------- 艾莲：维多利亚家政 · 夜间清扫 ----------

label ellen_job_intro:
    "委托人一栏写着『冯·莱卡恩』，维多利亚家政的管家。"
    "　『莱卡恩：法厄同先生。上次的事，维多利亚家政欠您一个道歉。』"
    "　『莱卡恩：这单是旧城区一座宅邸的夜间清扫。雇主指定由艾莲负责，也指定由您带路。』"
    "　『莱卡恩：她不太愿意。但我想，这是她自己的意思。』"
    show ellen annoyed at stand
    with dissolve
    voice "audio/voice/ellen/e238.ogg"
    el "……我才没有指定。"
    voice "audio/voice/ellen/e239.ogg"
    el "莱卡恩乱说。"
    voice "audio/voice/ellen/e240.ogg"
    el "快点走。打扫完我要回去睡觉。"
    hide ellen with dissolve
    return

label ellen_job_clear:
    "宅邸的舞厅被以太泡了半截。吊灯掉在地上，碎玻璃铺了一地，在雪花屏的光里一闪一闪。"
    $ show_girl("ellen", "idle")
    with dissolve
    voice "audio/voice/ellen/e241.ogg"
    el "……要扫的就是这里。"
    "她把剪刀插进腰带，从背包里拿出一把扫帚。真的扫帚。"
    "我让伊埃斯在门口照着。她扫了四十分钟，一句话都没说。"
    call hidden_cg("ellen")
    "扫到舞厅中间，她停下来，蹲着捡起一个八音盒。上了发条，还能响。"
    show ellen shy at stand
    voice "audio/voice/ellen/e242.ogg"
    el "……以前在维多利亚家政学礼仪的时候，要学跳舞。"
    voice "audio/voice/ellen/e243.ogg"
    el "我学得最差。总是踩人。"
    voice "audio/voice/ellen/e244.ogg"
    el "莱卡恩说，跳舞跟打扫一样，节奏对了就不累。"
    "八音盒响着。她跟着节奏，用扫帚在地上画了一个圈。"
    voice "audio/voice/ellen/e245.ogg"
    el "……你在看。"
    z "伊埃斯在看。"
    show ellen smug at stand
    voice "audio/voice/ellen/e246.ogg"
    el "让它闭眼。"
    "回去的路上，她把八音盒揣在围裙口袋里。走一步，响一下。"
    return


## ---------- 安比：比利的瞄准义体（用户 2026-12-05 把瞄准镜改成瞄准义体）----------

label anbi_job_intro:
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a224.ogg"
    ab "法厄同。私事。"
    voice "audio/voice/anbi/a225.ogg"
    ab "比利的瞄准义体，掉在空洞里了。上礼拜那单。"
    voice "audio/voice/anbi/a226.ogg"
    ab "他说没关系，说再买一个。可是那个是他第一次领工资买的。"
    voice "audio/voice/anbi/a227.ogg"
    ab "他晚上会对着镜子，摸那个空着的接口发呆。"
    "终端里传来一个很吵的声音。"
    bl "安比！我听到了！我才没有发呆！我那是在……在调校！"
    voice "audio/voice/anbi/a228.ogg"
    ab "……他在通讯里。甩不掉。"
    hide anbi with dissolve
    return

label anbi_job_clear:
    $ show_girl("anbi", "idle")
    with dissolve
    "瞄准义体卡在一堆碎石缝里，外壳磕掉了一块漆，镜头还亮着。"
    "安比用袖子擦了三遍，擦得比她的刀还亮。"
    call hidden_cg("anbi")
    bl "找到了？！真的找到了？！"
    bl "安比！法厄同！我、我……"
    "通讯里传来一阵吸鼻子的声音。"
    show anbi smug at stand
    voice "audio/voice/anbi/a229.ogg"
    ab "他哭了。"
    bl "我没有！是空洞里以太太多，过敏！"
    show anbi idle at stand
    voice "audio/voice/anbi/a230.ogg"
    ab "法厄同。谢谢。"
    voice "audio/voice/anbi/a231.ogg"
    ab "这单的钱，从我的工资里扣。"
    voice "audio/voice/anbi/a232.ogg"
    ab "……还有，比利说，下次请你吃汉堡。他请。"
    bl "我什么时候说了？！……好吧我请！"
    return


## ---------- 朱鸢：十五年前的失踪案 ----------

label zhuyuan_job_intro:
    show zhuyuan serious at stand
    with dissolve
    if knows("zhuyuan"):
        voice "audio/voice/zhuyuan/z278.ogg"
        zy "法厄同。私人委托。不走局里的账。"
    else:
        "绳网私信，发信人是朱鸢。用的是私人账号。"
        voice "audio/voice/zhuyuan/z279.ogg"
        zy "（通讯）法厄同先生，这是私人委托。我自己付钱。"
    voice "audio/voice/zhuyuan/z280.ogg"
    zy "我爸笔记本里，第一个没破的案子。十五年前，一个修理工在零号空洞外围失踪。"
    voice "audio/voice/zhuyuan/z281.ogg"
    zy "他最后一次出现的地方，现在已经塌进旧城区了。"
    voice "audio/voice/zhuyuan/z282.ogg"
    zy "我不指望找到人。只想找到点什么。能让我爸把那一页划掉的东西。"
    hide zhuyuan with dissolve
    return

label zhuyuan_job_clear:
    $ show_girl("zhuyuan", "idle")
    with dissolve
    "旧城区一间被以太吞掉一半的修理铺。工具挂在墙上，排得整整齐齐。"
    "柜台底下压着一个铁盒。朱鸢打开的时候，手停了一下。"
    call hidden_cg("zhuyuan")
    "铁盒里是一张工作证，一张全家福，还有一封没寄出去的信。信封上写着：给女儿。"
    show zhuyuan sad at stand
    voice "audio/voice/zhuyuan/z283.ogg"
    zy "……他是进来救人的。"
    voice "audio/voice/zhuyuan/z284.ogg"
    zy "信上写了。那天空洞扩张，他把两个学徒推出去，自己留下来关电闸。"
    voice "audio/voice/zhuyuan/z285.ogg"
    zy "我爸以为他是卷钱跑了。记在笔记本上，『疑似潜逃』。"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z286.ogg"
    zy "……这一页，我要亲手改掉。"
    voice "audio/voice/zhuyuan/z287.ogg"
    zy "然后把信，送到他女儿手里。她现在应该跟我差不多大。"
    if knows("zhuyuan"):
        show zhuyuan shy at stand
        voice "audio/voice/zhuyuan/z288.ogg"
        zy "法厄同。……哲。谢谢你带我来。"
    else:
        voice "audio/voice/zhuyuan/z289.ogg"
        zy "法厄同先生，谢谢。报酬我会按时打过去。"
        voice "audio/voice/zhuyuan/z290.ogg"
        zy "……你带路的方式，我越来越确定，不像那个冒牌货。"
    return


## 她的委托的 CG：有图就播（cg <女主>_job），没画之前跳过
label hidden_cg(g):
    if renpy.has_image("cg %s_job" % g):
        $ renpy.scene()
        $ renpy.show("cg %s_job" % g)
        show textshade zorder 5
        with Dissolve(1.5)
    return
