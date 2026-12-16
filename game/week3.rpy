## 第 3 周：治安局锁定六分街，暴露度压力最大
## main_w3（周二夜，强制）、crisis_1（暴露度 ≥ 60）、settle_w3、四人心动 3、揭晓 / 守密事件（4 张 CG）
## 草稿 v2（2026-12-03，按 docs/writing_style.md 去 AI 味重写），未配音

default w3_done = False


## ---------- 第 3 周主线（周二夜，强制）：「封锁」----------

label main_w3:
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "第 3 周　周二。晚上九点。"
    "六分街的路口一夜之间多了三道路障，路灯杆上的喇叭一刻不停："
    "　『治安局通告：即日起六分街进入特别管控，所有邦布须到岗亭登记。』"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l34.ogg"
    l "哥，冒牌号昨天又接了一单。这回被扔在空洞里的，是治安局的线人。"
    voice "audio/voice/ling/l35.ogg"
    l "上面急眼了。整条街封了，邦布一只一只查。"
    z "伊埃斯呢？"
    show ling sad at stand
    voice "audio/voice/ling/l36.ogg"
    l "它在店里登记过，跑不掉的。他们今晚就到。"
    "她话还没说完，风铃响了。"
    hide ling with dissolve
    show zhuyuan serious at stand
    with dissolve
    voice "audio/voice/zhuyuan/z80.ogg"
    zy "晚上好，店长。治安局，例行登记。"
    "她穿着制服，帽檐压得很低。身后两个巡警拎着扫描仪。"
    voice "audio/voice/zhuyuan/z81.ogg"
    zy "抱歉。上面的命令。"
    show eous idle at eous_side
    with dissolve
    e "嗯呐……"
    "伊埃斯从柜台后面挪出来，脑袋往右歪了一下。"
    "扫描仪的红光在它身上扫了两遍。"
    voice "audio/voice/zhuyuan/z82.ogg"
    zy "以太残留，零点三。"
    voice "audio/voice/zhuyuan/z83.ogg"
    zy "正常范围，家用邦布。"
    "下午玲给它除了三个小时的尘，连耳朵缝都拿棉签掏过。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z84.ogg"
    zy "登记完了。打扰了。"
    "她走到门口，停了一下。"
    show zhuyuan sad at stand
    voice "audio/voice/zhuyuan/z85.ogg"
    zy "店长。上面给了我一周。"
    voice "audio/voice/zhuyuan/z86.ogg"
    zy "一周抓不到法厄同，案子就交给别人。"
    voice "audio/voice/zhuyuan/z87.ogg"
    zy "交给那种只要有人能抓就行的人。"
    "说完她推门出去了，没回头。"
    hide zhuyuan with dissolve
    hide eous with dissolve
    show ling sad at stand
    with dissolve
    voice "audio/voice/ling/l37.ogg"
    l "哥，她刚才那句是说给谁听的？"
    z "说给店长听的。"
    show ling serious at stand
    voice "audio/voice/ling/l38.ogg"
    l "店长听见了，法厄同不就也听见了。"
    voice "audio/voice/ling/l39.ogg"
    l "这礼拜晚上出门小心点。进一趟空洞，就多一分被抓到尾巴的可能。"
    hide ling with dissolve
    "巡逻车停在街对面，红蓝灯一圈圈扫过店里的货架，扫到《铅黄都市》的封面上，停住，又转走。"
    $ add_exposure(5)
    $ w3_done = True
    return


## ---------- 身份危机（暴露度 ≥ 60 时，白天开头触发一次）----------

label crisis_1:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "早上还没开门，有人在敲玻璃。"
    "门外是两个没见过的巡警。"
    "　『治安局。有人举报这家店的邦布夜里出入空洞，我们要带它回去做以太检测。』"
    "说漏嘴的那几句，夜里留下的那些脚印，被人一条条串起来了。"
    show eous sad at eous_side
    with dissolve
    e "嗯呢……"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l40.ogg"
    l "（小声）哥，检测要四十八小时。伊埃斯在他们那儿待两天，什么都藏不住。"
    python:
        _helper = None
        for _g in ("nicole", "anbi"):
            if girls[_g]["met"] and girls[_g]["trust"] >= 40:
                _helper = _g
                break
    if _helper == "nicole":
        hide ling with dissolve
        show nicole smug at stand
        with dissolve
        "门又开了。妮可抱着一摞文件，大摇大摆走进来。"
        voice "audio/voice/nicole/n84.ogg"
        n "哎呀，两位警官早！"
        voice "audio/voice/nicole/n85.ogg"
        n "这只邦布？上礼拜租给我们狡兔屋了。合同在这儿，你们看，每天晚上它都在我们办公室看大门。"
        voice "audio/voice/nicole/n86.ogg"
        n "进空洞？它连我们家楼梯都下不去！要不要我把比利叫来作证？"
        "合同落款处的墨水还没干透。"
        "巡警翻了半天，把合同还给她，走了。"
        show nicole idle at stand
        voice "audio/voice/nicole/n87.ogg"
        n "呼——"
        voice "audio/voice/nicole/n88.ogg"
        n "这份合同，收你五百丁尼。友情价。"
        $ gain("nicole", trust=3)
    elif _helper == "anbi":
        hide ling with dissolve
        show anbi serious at stand
        with dissolve
        "门又开了。安比拿着一盘录像带走进来。"
        voice "audio/voice/anbi/a76.ogg"
        ab "还片。"
        voice "audio/voice/anbi/a77.ogg"
        ab "警官。昨晚这只邦布跟我在店里看电影。《星徽骑士》，十点看到两点。"
        "巡警看着她，她看着巡警。谁都没眨眼。"
        "最后巡警在本子上写了『有人证』，走了。"
        show anbi idle at stand
        voice "audio/voice/anbi/a78.ogg"
        ab "不算撒谎。上礼拜有一天，它真陪我看完了。"
        $ gain("anbi", trust=3)
    else:
        show ling happy at stand
        voice "audio/voice/ling/l41.ogg"
        l "警官！它的检测报告我们上礼拜刚做过！"
        "玲从抽屉里抽出一张纸，抬头盖着一家邦布维修铺的章。"
        voice "audio/voice/ling/l42.ogg"
        l "以太读数零点三，家用水平。您看，这儿有签字。"
        "巡警看了很久，拿相机拍了一张，走了。"
        show ling sad at stand
        voice "audio/voice/ling/l43.ogg"
        l "那家维修铺老板欠我一个人情。这回用掉了。"
    "门关上了。伊埃斯缩在柜台底下，过了好一阵才探出半个脑袋。"
    $ exposure = max(0, exposure - 15)
    scene bg store
    hide eous
    return


## ---------- 第 3 周 周日结算前：「鸦」----------

label settle_w3:
    show ling serious at stand
    with dissolve
    "周日深夜。玲一整天没离开终端，旁边的泡面放凉了都没动。"
    voice "audio/voice/ling/l44.ogg"
    l "哥，我查到他了。"
    voice "audio/voice/ling/l45.ogg"
    l "冒牌号的登录地址跳了十几层代理，最后一层在零号空洞深处。"
    voice "audio/voice/ling/l46.ogg"
    l "还有这个。"
    "屏幕上是一张三年前的绳网封禁公告。"
    "　『绳匠「鸦」，因多次在空洞中抛弃委托人，永久封禁。』"
    z "鸦。"
    "这个名字我记得。三年前我刚当绳匠，接过一单救援。"
    "困在空洞里的六个人，全是鸦扔下的委托人。我一个一个把他们带了出来。"
    "从那单开始，绳网上才有人记住『法厄同』这三个字。"
    show ling sad at stand
    voice "audio/voice/ling/l47.ogg"
    l "他被封号以后就没人雇了，一个人在空洞里待了三年。"
    voice "audio/voice/ling/l48.ogg"
    l "现在回来了，顶着你的名字，干他当年干过的事。"
    voice "audio/voice/ling/l49.ogg"
    l "他想让大家觉得，法厄同跟他是一路货。"
    show ling serious at stand
    voice "audio/voice/ling/l50.ogg"
    l "他在空洞深处收旧文明的东西，专挑带以太读数的。我猜他在开一条路。"
    voice "audio/voice/ling/l51.ogg"
    l "一条只有他认得的路。"
    z "那正好。认路是我的本行。"
    hide ling with dissolve
    return


## ---------- 妮可 · 心动 3（羁绊 60）：「账本」----------

label nicole_heart_3:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束，妮可跟着我回了店里，从包里掏出一本旧账本。"
    else:
        scene bg store_night
        show textshade zorder 5
        with fade
        "关店的时候，妮可从后门溜了进来。巡逻车刚从门口开过去。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    show nicole idle at stand
    with dissolve
    voice "audio/voice/nicole/n89.ogg"
    n "店长，柜台借我用一下。"
    "她把账本摊在柜台上。封面写着：狡兔屋·欠款。"
    voice "audio/voice/nicole/n90.ogg"
    n "封街了接不到单，闲着也是闲着，我把账理了一遍。"
    "我翻开第一页。上面没写金额。"
    "　『第一次委托。法厄同带路，没收定金。』"
    "　『保险箱那次。他知道我没钱给他，还是带我走完了。』"
    "　『上个月，比利的零件。录像店店长说「先拿去用」。』"
    "　『拉面，三十丁尼。压在碗底下。』"
    z "这记的又不是钱。"
    show nicole shy at stand
    voice "audio/voice/nicole/n91.ogg"
    n "我知道。"
    voice "audio/voice/nicole/n92.ogg"
    n "记钱的那本早理完了。一共欠你一万三千四百二十丁尼。"
    voice "audio/voice/nicole/n93.ogg"
    n "这本记的是我看你还不上的。"
    show nicole serious at stand
    voice "audio/voice/nicole/n94.ogg"
    n "店长，你干嘛对我这么好？"
    voice "audio/voice/nicole/n95.ogg"
    n "我骗过你，赊过你，还拿你的名字去绳网上发帖。"
    voice "audio/voice/nicole/n96.ogg"
    n "你明明可以一笔一笔跟我算清楚。"

    menu:
        "「因为你其实每次都在心里记下了哦。」":
            $ gain("nicole", aff=6)
            show nicole surprised at stand
            n "……"
            show nicole shy at stand
            voice "audio/voice/nicole/n97.ogg"
            n "这算什么理由啊。"
            voice "audio/voice/nicole/n98.ogg"
            n "记着有什么用，又不能拿来交房租。"
            "嘴上这么说，账本被她抱进了怀里。"
        "「因为你是老主顾。」":
            $ gain("nicole", trust=5)
            show nicole smug at stand
            voice "audio/voice/nicole/n99.ogg"
            n "老主顾？"
            voice "audio/voice/nicole/n100.ogg"
            n "哼，也对。我这么优质的老主顾，六分街打着灯笼都找不到第二个。"
            show nicole sad at stand
            voice "audio/voice/nicole/n101.ogg"
            n "……就只是老主顾啊。"
        "「谁说我没算。利息我天天在算。」":
            $ gain("nicole", aff=3, trust=3)
            show nicole angry at hop
            voice "audio/voice/nicole/n102.ogg"
            n "什、什么！"
            show nicole smug at stand
            voice "audio/voice/nicole/n103.ogg"
            n "好啊，那你说，利息多少？"
            z "以后的拉面都你请。"
            show nicole happy at stand
            voice "audio/voice/nicole/n104.ogg"
            n "这利息也太黑了吧！"
            voice "audio/voice/nicole/n105.ogg"
            n "成交。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show nicole idle at stand
    voice "audio/voice/nicole/n106.ogg"
    n "店长，跟你说，这本账我不打算还了。"
    voice "audio/voice/nicole/n107.ogg"
    n "还清了就两清了。两清了，我就找不到理由过来了。"
    show nicole shy at stand
    voice "audio/voice/nicole/n108.ogg"
    n "所以我要一直欠着。欠一辈子。"
    voice "audio/voice/nicole/n109.ogg"
    n "这样我就能一直来。"
    "她啪地合上账本塞回包里，快得像怕我改主意。"
    show nicole smug at stand
    voice "audio/voice/nicole/n110.ogg"
    n "好啦！今天的账理完了！"
    voice "audio/voice/nicole/n111.ogg"
    n "柜台使用费，记我账上！"
    hide nicole with dissolve
    return


## ---------- 妮可 · 守密（好感、信赖 ≥ 70）：「天台」----------

label nicole_reveal:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "下午，妮可被治安局叫去问话了。"
    "安比打电话来，声音比平时还平：『店长。妮可被带走了。他们在问法厄同。』"
    "我在柜台后面坐了四个小时，一盘带子都没倒。"
    scene bg black
    with fade
    "晚上十点，终端亮了。"
    "　『妮可：天台。』"
    play music "audio/bgm/heart.ogg" fadein 2.0
    scene cg nicole_reveal
    show textshade zorder 5
    with Dissolve(1.5)
    "她坐在录像店天台的边上，两条腿悬在外面晃。看见我上来，竖起一根手指，眨了下眼。"
    voice "audio/voice/nicole/n112.ogg"
    n "嘘。"
    voice "audio/voice/nicole/n113.ogg"
    n "店长，你猜他们问了我多久？"
    voice "audio/voice/nicole/n114.ogg"
    n "三个小时！整整三个小时！连杯水都不给！"
    z "你说什么了？"
    voice "audio/voice/nicole/n115.ogg"
    n "说了一大堆。"
    voice "audio/voice/nicole/n116.ogg"
    n "我说法厄同是个抠门老头，收钱从来不打折，脾气还臭。"
    voice "audio/voice/nicole/n117.ogg"
    n "我说我跟他就见过一次，还是隔着一只邦布。"
    voice "audio/voice/nicole/n118.ogg"
    n "我说我恨死他了，上回他带路害我少赚两千。"
    voice "audio/voice/nicole/n119.ogg"
    n "那个女警官问我，法厄同是不是住六分街。"
    voice "audio/voice/nicole/n120.ogg"
    n "我说：『六分街？那种破地方，法厄同才不住呢。』"
    "她笑得很大声，风把她头发吹得一团乱。"
    voice "audio/voice/nicole/n121.ogg"
    n "我骗过好多人。债主、客户、黑市的贩子。"
    voice "audio/voice/nicole/n122.ogg"
    n "今天这回，是我骗得最用心的一次。"
    voice "audio/voice/nicole/n123.ogg"
    n "也是最开心的一次。"

    menu:
        "「谢了，妮可。」":
            $ gain("nicole", aff=5)
            voice "audio/voice/nicole/n124.ogg"
            n "别谢。说了是生意。"
            voice "audio/voice/nicole/n125.ogg"
            n "……好吧，不全是。"
        "「你本来可以把我供出去，换笔赏金。」":
            $ gain("nicole", trust=5)
            voice "audio/voice/nicole/n126.ogg"
            n "赏金五万丁尼。我算过。"
            voice "audio/voice/nicole/n127.ogg"
            n "够狡兔屋把债全还了，还能剩点。"
            voice "audio/voice/nicole/n128.ogg"
            n "可那样的话，以后谁给我带路啊。"

    voice "audio/voice/nicole/n129.ogg"
    n "店长，你的事我会一直守着。"
    voice "audio/voice/nicole/n130.ogg"
    n "哪天狡兔屋倒闭了，哪天我真走投无路了——"
    voice "audio/voice/nicole/n131.ogg"
    n "这一笔我也不卖。"
    voice "audio/voice/nicole/n132.ogg"
    n "我妮可·德玛拉这辈子最亏本的一笔生意。"
    voice "audio/voice/nicole/n133.ogg"
    n "所以你得负责。"
    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    "巡逻车在楼下转了一圈又一圈，一直到凌晨。"
    "她把我的外套裹在身上，一直没说要走。"
    return


## ---------- 艾莲 · 心动 3（羁绊 60）：「想见他」----------

label ellen_heart_3:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束。通讯里艾莲问：『你会一直当绳匠吗？』伊埃斯回了一个『嗯呐』。"
        "第二天，她约我去咖啡店。她约的我。"
    scene bg cafe
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    show ellen idle at stand
    with dissolve
    voice "audio/voice/ellen/e91.ogg"
    el "这家冷气比你店里足。"
    voice "audio/voice/ellen/e92.ogg"
    el "我请。莱卡恩发奖金了。"
    "她点了一杯丢了五块方糖的咖啡，外加一块草莓蛋糕。"
    show ellen happy at stand
    voice "audio/voice/ellen/e93.ogg"
    el "黑名单撤了。"
    voice "audio/voice/ellen/e94.ogg"
    el "莱卡恩查了绳网记录，那天接单的号是新注册的。他去跟客人解释清楚了。"
    voice "audio/voice/ellen/e95.ogg"
    el "怀表也找回来了。有人放在维多利亚家政门口，拿旧报纸包着。"
    "为了那块怀表，伊埃斯在空洞里转了四个小时。"
    show ellen shy at stand
    voice "audio/voice/ellen/e96.ogg"
    el "是他吧。"
    z "大概吧。"
    show ellen idle at stand
    voice "audio/voice/ellen/e97.ogg"
    el "店长，问你个事。"
    voice "audio/voice/ellen/e98.ogg"
    el "你觉得法厄同是个什么样的人？"

    menu:
        "「大概是个挺普通的人。」":
            $ gain("ellen", aff=5)
            show ellen idle at stand
            voice "audio/voice/ellen/e99.ogg"
            el "普通。"
            voice "audio/voice/ellen/e100.ogg"
            el "嗯，我也觉得。"
            voice "audio/voice/ellen/e101.ogg"
            el "会吃饭，会睡觉，会为房租发愁。说不定还熬夜看录像带。"
            voice "audio/voice/ellen/e102.ogg"
            el "那样就好。太厉害的人，好麻烦。"
        "「大概是个很怕麻烦的人。」":
            $ gain("ellen", aff=3, trust=3)
            show ellen smug at stand
            voice "audio/voice/ellen/e103.ogg"
            el "那他跟我合得来。"
            voice "audio/voice/ellen/e104.ogg"
            el "可是怕麻烦的人，为什么要走四个小时去找一块怀表？"
            show ellen idle at stand
            voice "audio/voice/ellen/e105.ogg"
            el "……算了，想这个也好麻烦。"
        "「他应该挺喜欢草莓味的。」":
            $ add_exposure(SLIP_EXPOSURE)
            $ gain("ellen", aff=4)
            show ellen annoyed at stand
            voice "audio/voice/ellen/e106.ogg"
            el "你上次也这么说。"
            voice "audio/voice/ellen/e107.ogg"
            el "店长，你跟他很熟？"
            z "他来租过片。"
            show ellen surprised at stand
            voice "audio/voice/ellen/e108.ogg"
            el "法厄同来你店里租片？！"
            voice "audio/voice/ellen/e109.ogg"
            el "租的什么？"
            z "《下班神话》。"
            show ellen idle at stand
            el "……"
            voice "audio/voice/ellen/e110.ogg"
            el "那我们品味一样。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show ellen serious at stand
    voice "audio/voice/ellen/e111.ogg"
    el "我想见他。"
    voice "audio/voice/ellen/e112.ogg"
    el "不在空洞里，不隔着邦布。在外面，有冷气的地方，面对面。"
    voice "audio/voice/ellen/e113.ogg"
    el "想看看他长什么样。想听他自己的声音。"
    show ellen shy at stand
    voice "audio/voice/ellen/e114.ogg"
    el "然后跟他说谢谢。不送糖，用嘴说。"
    voice "audio/voice/ellen/e115.ogg"
    el "店长，你能帮我约他吗。"
    z "我试试。"
    show ellen idle at stand
    voice "audio/voice/ellen/e116.ogg"
    el "嗯。"
    voice "audio/voice/ellen/e117.ogg"
    el "约在你店里吧。你那儿冷气是没这儿足，不过我坐惯了。"
    hide ellen with dissolve
    "约在我店里。"
    "我低头看了眼账单。蛋糕钱，是我刚才顺手付的。"
    return


## ---------- 艾莲 · 揭晓（好感、信赖 ≥ 70）：「那个声音」----------

label ellen_reveal:
    scene bg hollow
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.0
    "那天晚上，绳网上挂出一单新委托，委托人是维多利亚家政。"
    "　『指名：法厄同。内容：追踪一只左耳为橙色的邦布。』"
    "艾莲在空洞里找到了它。冒牌邦布就在三格开外。"
    "她追上去，电视墙一格格翻开，然后一下子全黑了。"
    "陷阱。整片区域的信号被掐断，伊埃斯的画面里只剩雪花。"
    scene cg ellen_reveal
    show textshade zorder 5
    with Dissolve(1.0)
    "黑暗里，艾莲举着终端，屏幕的光打在她脸上。"
    voice "audio/voice/ellen/e118.ogg"
    el "邦布？法厄同？你在吗？"
    voice "audio/voice/ellen/e119.ogg"
    el "看不见路。到处都是以骸的动静。"
    "伊埃斯的翻译模块烧了。我听得见她，她听不见伊埃斯。"
    "我按下终端的语音键。用我自己的声音。"
    z "艾莲。往左三步，蹲下。"
    el "！"
    z "别回头。往左。"
    "她往左跨了三步，蹲下。以骸的爪子从她头顶刮过去，削掉了一撮头发。"
    z "前面有根倒下的管道。顺着走，第十二格是出口。"
    z "我一直在。"
    "她顺着管道走。我一格一格报路，她一句话都没回。"
    "出口的光亮起来的时候，她停住了。"
    voice "audio/voice/ellen/e120.ogg"
    el "……店长？"
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/heart.ogg" fadein 2.0
    "凌晨两点，风铃响了。"
    show ellen serious at stand
    with dissolve
    "她站在门口，裙子上全是灰，手里攥着从冒牌邦布身上剪下来的那只橙色耳朵。"
    voice "audio/voice/ellen/e121.ogg"
    el "我听出来了。"
    voice "audio/voice/ellen/e122.ogg"
    el "你每次叫我把脚从柜台上拿下去，都是这个语气。"
    z "……"
    show ellen annoyed at stand
    voice "audio/voice/ellen/e123.ogg"
    el "所以那根糖，是你自己收的。"
    voice "audio/voice/ellen/e124.ogg"
    el "怀表，也是你。"
    show ellen sad at stand
    voice "audio/voice/ellen/e125.ogg"
    el "你一直就坐在我对面。我还让你帮我约你。"
    voice "audio/voice/ellen/e126.ogg"
    el "我是不是很蠢。"

    menu:
        "「对不起，一直瞒着你。」":
            $ gain("ellen", aff=5)
            show ellen idle at stand
            voice "audio/voice/ellen/e127.ogg"
            el "不用道歉。"
            voice "audio/voice/ellen/e128.ogg"
            el "治安局在抓你。你要是见人就说，那才叫蠢。"
        "「鲨鱼画得挺像，这句是真的。」":
            $ gain("ellen", aff=6)
            show ellen surprised at stand
            el "……"
            show ellen shy at stand
            voice "audio/voice/ellen/e129.ogg"
            el "你现在说这个干嘛。"
            voice "audio/voice/ellen/e130.ogg"
            el "……真的？"
            z "真的。那根糖还在抽屉里，没舍得吃。"
        "「你想怎么样都行。」":
            $ gain("ellen", trust=5)
            show ellen serious at stand
            voice "audio/voice/ellen/e131.ogg"
            el "怎么样都行？"
            voice "audio/voice/ellen/e132.ogg"
            el "那我把你交给治安局，拿五万丁尼赏金。够我三年不加班。"
            show ellen smug at stand
            voice "audio/voice/ellen/e133.ogg"
            el "开玩笑的。三年不加班，太无聊了。"

    show ellen idle at stand
    voice "audio/voice/ellen/e134.ogg"
    el "店长。法厄同。随便叫什么吧。"
    voice "audio/voice/ellen/e135.ogg"
    el "这事我不会说出去。"
    voice "audio/voice/ellen/e136.ogg"
    el "就一个条件。"
    show ellen smug at stand
    voice "audio/voice/ellen/e137.ogg"
    el "以后你店里那把椅子归我坐，我还要不限量的棒棒糖。"
    voice "audio/voice/ellen/e138.ogg"
    el "封口费。"
    show ellen shy at stand
    voice "audio/voice/ellen/e139.ogg"
    el "还有，下回在空洞里，也用你自己的声音说话。"
    voice "audio/voice/ellen/e140.ogg"
    el "比『嗯呐』好听。"
    hide ellen with dissolve
    "她坐上折叠椅，把橙色耳朵往柜台上一放。"
    "没过五分钟，人就睡着了，尾巴还搭在我的终端上。"
    return


## ---------- 安比 · 心动 3（羁绊 60）：「为什么做绳匠」----------

label anbi_heart_3:
    if is_night():
        scene bg street
        show textshade zorder 5
        with fade
        "委托回来要绕开路障。安比带我钻了一条连我都不知道的小巷。"
    else:
        scene bg arcade
        show textshade zorder 5
        with fade
        "游戏厅。封街以后人少了一半，安比一个人在打光枪，排行榜前三全是她。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a79.ogg"
    ab "店长。有个问题，我想了很久。"
    voice "audio/voice/anbi/a80.ogg"
    ab "你为什么当绳匠？"
    voice "audio/voice/anbi/a81.ogg"
    ab "录像店的钱够你和玲过日子。空洞很危险。治安局在抓你。"
    voice "audio/voice/anbi/a82.ogg"
    ab "电影里，主角做危险的事都有理由。你的是什么？"
    z "……"
    z "因为玲。也因为很久以前，有人把我们俩从空洞里带了出来。"
    z "那人没收钱，就说了句『跟着我走』。"
    z "后来我就想，要是哪天有人在空洞里迷路，最好也能有人跟他说这句话。"
    show anbi serious at stand
    ab "……"
    voice "audio/voice/anbi/a83.ogg"
    ab "我和比利也是。"
    voice "audio/voice/anbi/a84.ogg"
    ab "妮可在空洞边上捡到我们，什么都没问。就说『跟我走，管饭』。"
    show anbi shy at stand
    voice "audio/voice/anbi/a85.ogg"
    ab "后来经常不管饭。"

    menu:
        "「那你现在的理由呢？」":
            $ gain("anbi", aff=5)
            show anbi idle at stand
            voice "audio/voice/anbi/a86.ogg"
            ab "保护狡兔屋。保护妮可和比利。"
            voice "audio/voice/anbi/a87.ogg"
            ab "还有。"
            voice "audio/voice/anbi/a88.ogg"
            ab "保护那个说『跟着我走』的人。"
            "说完她转回去投币，币投歪了，在机器上弹了一下掉到地上。"
        "「我们挺像的。」":
            $ gain("anbi", aff=3, trust=3)
            show anbi idle at stand
            voice "audio/voice/anbi/a89.ogg"
            ab "嗯。很像。"
            voice "audio/voice/anbi/a90.ogg"
            ab "都是被捡回来的。都想去捡别人。"
            voice "audio/voice/anbi/a91.ogg"
            ab "电影里，这种人最后会当搭档。"
        "「下回换你带路试试。」":
            $ gain("anbi", trust=5)
            show anbi surprised at stand
            voice "audio/voice/anbi/a92.ogg"
            ab "我？"
            show anbi smug at stand
            voice "audio/voice/anbi/a93.ogg"
            ab "我只会一种路线。直线。挡路的砍掉。"
            voice "audio/voice/anbi/a94.ogg"
            ab "你确定？"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show anbi serious at stand
    voice "audio/voice/anbi/a95.ogg"
    ab "那个穿灰外套的，我又看见了。"
    voice "audio/voice/anbi/a96.ogg"
    ab "他在你店对面楼顶放了个东西。黑的，有镜头。"
    voice "audio/voice/anbi/a97.ogg"
    ab "我拆了。这是第三个。"
    z "第三个？"
    voice "audio/voice/anbi/a98.ogg"
    ab "前两个没跟你说。怕你担心。"
    show anbi idle at stand
    voice "audio/voice/anbi/a99.ogg"
    ab "他在拍你。拍你晚上几点关灯，几点开终端。"
    voice "audio/voice/anbi/a100.ogg"
    ab "放心。他放一个，我拆一个。"
    voice "audio/voice/anbi/a101.ogg"
    ab "我拆东西比他放东西快。"
    hide anbi with dissolve
    "她走以后，我上了趟天台。对面楼顶的栏杆上，还留着三圈被刀削断的扎带。"
    return


## ---------- 安比 · 守密（好感、信赖 ≥ 70）：「雨夜的铁轨」----------

label anbi_reveal:
    scene bg street
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "雨下了一整天。"
    "晚上十一点，安比发来消息：『他今晚会来。旧铁轨。别过来。』"
    "我拿了伞出门。"
    scene bg black
    with fade
    "旧铁轨在六分街北边，早就不通车了。雨水顺着枕木往下淌。"
    show crow sneer at stand zorder 3
    $ show_boo(boo_feet)
    with dissolve
    "灰外套的男人站在铁轨中间，举着一台摄像机，镜头对准录像店的后窗。"
    if boo_cut():
        "那只缺了一只耳朵的邦布蹲在他脚边。"
    else:
        "那只左耳橙色的邦布蹲在他脚边。"
    cr_anon "拍到了。终端的光，伊埃斯的影子。够用了。"
    cr_anon "明天一早，治安局会收到一份很漂亮的匿名举报。"
    hide crow
    hide fakeboo
    with dissolve
    "一道影子从雨里冲出来。"
    play music "audio/bgm/heart.ogg" fadein 1.0
    "刀光一闪，摄像机断成两截。"
    "男人抱起邦布，跳进路边的排水渠，没了。"
    "安比站在铁轨上，脚底一滑。"
    scene cg anbi_reveal
    show textshade zorder 5
    with Dissolve(1.0)
    "她回过头，朝我伸出手。雨水顺着她的头发往下滴。"
    voice "audio/voice/anbi/a102.ogg"
    ab "店长。抓住。"
    "我抓住她的手。很冰，握得很紧。"
    voice "audio/voice/anbi/a103.ogg"
    ab "我说了别过来。"
    z "你也说了，他放一个你拆一个。"
    z "这个太大了。我不放心。"
    ab "……"
    voice "audio/voice/anbi/a104.ogg"
    ab "录像带。我拿到了。"
    "她从外套里掏出一盘湿透的录像带，是从摄像机里抽出来的。"
    voice "audio/voice/anbi/a105.ogg"
    ab "里面拍的是你。开终端的样子。跟伊埃斯说话的样子。"
    voice "audio/voice/anbi/a106.ogg"
    ab "要看吗？"

    menu:
        "「烧了吧。」":
            $ gain("anbi", trust=5)
            voice "audio/voice/anbi/a107.ogg"
            ab "好。"
            voice "audio/voice/anbi/a108.ogg"
            ab "不过我记住了。你跟伊埃斯说话的时候会笑。"
        "「留着吧，你帮我收着。」":
            $ gain("anbi", aff=5)
            voice "audio/voice/anbi/a109.ogg"
            ab "我收着？"
            voice "audio/voice/anbi/a110.ogg"
            ab "好。藏在《星徽骑士》的盒子里。比利不会碰那个盒子。"
            voice "audio/voice/anbi/a111.ogg"
            ab "那是我们家最安全的地方。"

    scene bg street
    show textshade zorder 5
    with Dissolve(1.5)
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a112.ogg"
    ab "店长。我想好了。"
    voice "audio/voice/anbi/a113.ogg"
    ab "以后你的秘密，我来守。"
    voice "audio/voice/anbi/a114.ogg"
    ab "不是妮可让我盯着你。是我自己想。"
    show anbi shy at stand
    voice "audio/voice/anbi/a115.ogg"
    ab "电影里，守秘密的那个人……一般会喜欢上秘密的主人。"
    voice "audio/voice/anbi/a116.ogg"
    ab "我在说电影。"
    "她转过去，拿湿透的袖子抹了一把脸。我把伞往她那边挪了挪，伞骨上的水全浇在了我肩膀上。"
    return


## ---------- 朱鸢 · 心动 3（羁绊 60）：「父亲的笔记本」----------

label zhuyuan_heart_3:
    if is_night():
        scene bg metro
        show textshade zorder 5
        with fade
        "委托回来，地铁站口的岗亭还亮着灯。朱鸢一个人在里面写报告。"
    else:
        scene bg metro
        show textshade zorder 5
        with fade
        "地铁站口的岗亭里，朱鸢埋在一桌子文件后面。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    show zhuyuan sad at stand
    with dissolve
    voice "audio/voice/zhuyuan/z88.ogg"
    zy "店长。"
    voice "audio/voice/zhuyuan/z89.ogg"
    zy "进来坐吧，外面冷。"
    "岗亭里只有一把椅子。她让给我，自己靠在桌边。"
    voice "audio/voice/zhuyuan/z90.ogg"
    zy "还剩三天。"
    voice "audio/voice/zhuyuan/z91.ogg"
    zy "三天抓不到法厄同，我就要被调离这个案子。"
    "她从抽屉里拿出一本很旧的笔记本，皮面磨得发白。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z92.ogg"
    zy "我爸的。退休那天给我的。"
    voice "audio/voice/zhuyuan/z93.ogg"
    zy "里面记的全是他没破的案子。最后一页写了一句话。"
    "她翻到最后一页递给我。"
    "　『抓错一个人，比放走一个人，更难原谅自己。』"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z94.ogg"
    zy "店长，换你会怎么办？"
    voice "audio/voice/zhuyuan/z95.ogg"
    zy "上面要一个名字。所有证据都指着法厄同。"
    voice "audio/voice/zhuyuan/z96.ogg"
    zy "可我不信。"

    menu:
        "「那就去抓真正把人扔下的那个。」":
            $ gain("zhuyuan", aff=4, trust=5)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z97.ogg"
            zy "你也觉得是冒名顶替？"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z98.ogg"
            zy "我翻到一个旧案。三年前有个叫『鸦』的绳匠被封了号，作案手法跟现在一模一样。"
            voice "audio/voice/zhuyuan/z99.ogg"
            zy "上面说是巧合。"
            voice "audio/voice/zhuyuan/z100.ogg"
            zy "我不信巧合。"
        "「你爸会怎么做？」":
            $ gain("zhuyuan", aff=5)
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z101.ogg"
            zy "他会先去吃碗拉面。"
            voice "audio/voice/zhuyuan/z102.ogg"
            zy "他说想不通的事，吃饱了再想。饿着肚子办案，抓的都是饿着肚子的人。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z103.ogg"
            zy "我好久没吃拉面了。"
        "「调走也没什么不好。」":
            $ gain("zhuyuan", aff=-2, trust=3)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z104.ogg"
            zy "不好。"
            voice "audio/voice/zhuyuan/z105.ogg"
            zy "我一走，接手的人会直接抓法厄同，不管是不是他。"
            voice "audio/voice/zhuyuan/z106.ogg"
            zy "我不能让那种事发生。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z107.ogg"
    zy "店长，我发现一件事。"
    voice "audio/voice/zhuyuan/z108.ogg"
    zy "每次跟你聊完，我就能想通一点。"
    voice "audio/voice/zhuyuan/z109.ogg"
    zy "你明明只是个开录像店的。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z110.ogg"
    zy "大概是你看的悬疑片比我多吧。"
    "她把笔记本放回抽屉，上了锁。"
    voice "audio/voice/zhuyuan/z111.ogg"
    zy "回去吧。路上有巡逻，别被当成可疑人员。"
    show zhuyuan smug at stand
    voice "audio/voice/zhuyuan/z112.ogg"
    zy "真被抓了，报我名字。"
    hide zhuyuan with dissolve
    "出岗亭的时候，我瞟了一眼她压在手底下的报告标题：『关于法厄同案存在冒名可能性的说明』。"
    return


## ---------- 朱鸢 · 揭晓（好感、信赖 ≥ 70）：「雨夜的录像店」----------

label zhuyuan_reveal:
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "雨夜，凌晨一点。"
    "我刚从空洞回来，终端还开着，伊埃斯的连接灯一闪一闪。"
    "后门被推开了。"
    "手电筒的光照进来，照到终端，照到伊埃斯，最后照到我脸上。"
    scene cg zhuyuan_reveal
    show textshade zorder 5
    with Dissolve(1.0)
    "朱鸢站在两排货架中间，浑身湿透。手电筒在她手里抖了一下。"
    voice "audio/voice/zhuyuan/z113.ogg"
    zy "以太信号追踪。"
    voice "audio/voice/zhuyuan/z114.ogg"
    zy "法厄同的终端信号，每次都在六分街附近消失。今晚却没有。"
    voice "audio/voice/zhuyuan/z115.ogg"
    zy "它一直亮着。亮到了这里。"
    "她看看终端，又看看我。"
    voice "audio/voice/zhuyuan/z116.ogg"
    zy "店长。"
    voice "audio/voice/zhuyuan/z117.ogg"
    zy "……你跟我说，这是录像机。"
    "店里只剩雨声，还有伊埃斯的小风扇在转。"

    menu:
        "「我就是法厄同。」":
            $ gain("zhuyuan", trust=6)
            zy "……"
            "手电筒的光慢慢垂到了地上。"
            voice "audio/voice/zhuyuan/z118.ogg"
            zy "你就这么说了。"
            voice "audio/voice/zhuyuan/z119.ogg"
            zy "你知道我是谁，知道我在查什么。"
            voice "audio/voice/zhuyuan/z120.ogg"
            zy "你为什么不骗我？"
            z "你说过，抓错一个人，比放走一个人更难原谅自己。"
            z "我不想让你抓错。"
        "什么也不说。":
            $ gain("zhuyuan", aff=4)
            "我没开口。"
            "她也没开口。隔着三排货架，两个人站着。"
            show eous sad at eous_side
            e "嗯呢……"
            voice "audio/voice/zhuyuan/z121.ogg"
            zy "你的邦布在替你道歉。"
            voice "audio/voice/zhuyuan/z122.ogg"
            zy "我懂了。"

    scene bg store_night
    show textshade zorder 5
    with Dissolve(1.5)
    play music "audio/bgm/heart.ogg" fadein 2.0
    show zhuyuan sad at stand
    with dissolve
    voice "audio/voice/zhuyuan/z123.ogg"
    zy "我现在就该给你戴手铐。"
    voice "audio/voice/zhuyuan/z124.ogg"
    zy "按规定，就该这样。"
    "她没动。"
    voice "audio/voice/zhuyuan/z125.ogg"
    zy "可你的每一单我都查过。两百多单。迷路的小孩，被困的工人，维多利亚家政的女仆。"
    voice "audio/voice/zhuyuan/z126.ogg"
    zy "你带出来的人，比我抓过的人还多。"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z127.ogg"
    zy "法厄同不是罪犯。顶他名字的那个才是。"
    voice "audio/voice/zhuyuan/z128.ogg"
    zy "这件事，我要亲手证明。"
    voice "audio/voice/zhuyuan/z129.ogg"
    zy "所以在我抓到『鸦』之前——"
    voice "audio/voice/zhuyuan/z130.ogg"
    zy "你不准被任何人抓到。"
    voice "audio/voice/zhuyuan/z131.ogg"
    zy "包括我。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z132.ogg"
    zy "我今晚什么都没看见。"
    voice "audio/voice/zhuyuan/z133.ogg"
    zy "我是来还《消失的电梯》的。雨太大，没找着前门。"
    "她把录像带放在柜台上，盒子被雨泡得发软。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z134.ogg"
    zy "店长。不对，法厄同。"
    voice "audio/voice/zhuyuan/z135.ogg"
    zy "下回进空洞，叫上我。"
    voice "audio/voice/zhuyuan/z136.ogg"
    zy "我想亲眼看看你是怎么带路的。"
    hide zhuyuan with dissolve
    "后门关上了。我拿抹布擦那盒《消失的电梯》，擦到一半发现，盒子里那张租借卡上的归还日期，她提前一天就填好了。"
    return
