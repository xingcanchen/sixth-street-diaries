## 第 1 周剧本（草稿 v1，2026-12-03，等用户审改；定稿后再配音）
## 内容：安比初遇（周五白天）、朱鸢初遇（周六白天）、心动 1（妮可 / 艾莲 / 安比）、周日结算的剧情（冒牌法厄同第一次出现）。
## 朱鸢的心动 1 放到第 2 周写（她第 2 周才开始来六分街）。
##
## 心动事件可能在白天约见时触发，也可能在夜晚委托通关后触发（schedule.rpy 的 job_hollow_clear），
## 所以每个心动事件自己换场景，开头按 is_night() 分两种接法。
## 选项里的 gain() 是事件内的加减（design：±5），事件结束后系统还会再给 +5 / +5。

transform eous_side:
    xalign 0.82
    yanchor 1.0 ypos 880


## 开发菜单「第 1 周剧本试看」：逐段单独播放，看完回到这个列表
label week1_review:
    $ init_campaign()
    $ slot = 8
    $ girls["nicole"]["met"] = girls["ellen"]["met"] = True
    $ _pick = renpy.display_menu([
        ("安比初遇（周五白天）", "anbi_meet"),
        ("朱鸢初遇（周六白天）", "zhuyuan_meet"),
        ("周日结算：冒牌法厄同", "week_settle"),
        ("妮可 · 心动 1", "nicole_heart_1"),
        ("艾莲 · 心动 1", "ellen_heart_1"),
        ("安比 · 心动 1", "anbi_heart_1"),
        ("第 2–4 周 / 结局剧本试看", "more"),
        ("美术试看（背景 / CG / 新立绘）", "art"),
        ("回标题", "back")])
    if _pick == "back":
        return
    if _pick == "art":
        call art_review
        jump week1_review
    if _pick == "more":
        call script_review
        jump week1_review
    if "_heart_" in _pick:
        $ slot = renpy.display_menu([("白天约见时触发", 8), ("夜晚委托通关后触发", 9)])
    elif _pick == "week_settle":
        $ slot = 13
    $ renpy.hide_screen("say")
    call expression _pick
    $ flush_toast()
    scene black
    $ renpy.say(None, "【试看】这一段结束。数值变化：" + ("、".join(last_toast) or "无"))
    jump week1_review


## ---------- 安比初遇（第 1 周周五白天，强制）----------

label anbi_meet:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "第 1 周　周五。"
    "下午。店里没什么客人，我在柜台后面倒带。"
    "风铃响了一下——很轻，像是有人刻意放慢了推门的力气。"
    show anbi idle at stand
    with dissolve
    "一个银白色短发的女孩走进来，没有看我，径直走到动作片的货架前。"
    "然后，就站在那里不动了。"
    "一分钟。两分钟。五分钟。"
    voice "audio/voice/ling/l06.ogg"
    l "（小声）哥，她是不是在等你招呼？"
    z "（小声）……也可能只是在认真挑片。"
    show anbi serious at stand
    ab "……"
    voice "audio/voice/anbi/a01.ogg"
    ab "这一排，我都看过了。"
    z "那边还有新到的。"
    voice "audio/voice/anbi/a02.ogg"
    ab "新到的，上周也看过了。"
    "她终于转过身来，从口袋里掏出一个信封，放在柜台上。"
    show anbi idle at stand
    voice "audio/voice/anbi/a03.ogg"
    ab "妮可让我来的。分账的钱。"
    "信封很薄。薄到我不用打开就知道里面有多少。"
    if nicole_aff > 0:
        voice "audio/voice/anbi/a04.ogg"
        ab "她说：『定金的事，谢谢。剩下的，下次请吃饭的时候一起给。』"
        voice "audio/voice/anbi/a05.ogg"
        ab "……她说这句话的时候，脸红红的。"
    else:
        voice "audio/voice/anbi/a06.ogg"
        ab "她说：『剩下的，下次。』"
        voice "audio/voice/anbi/a07.ogg"
        ab "……她每次都这么说。"
    "我把信封收进抽屉。妮可·德玛拉的「下次」，我已经攒了一整本。"
    voice "audio/voice/anbi/a08.ogg"
    ab "还有。我是安比。安比·德玛拉。狡兔屋的。"
    show anbi serious at stand
    voice "audio/voice/anbi/a09.ogg"
    ab "……法厄同。"
    "她叫出这个名字的时候，声音压得很低，眼睛往玲那边瞟了一下。"
    voice "audio/voice/anbi/a10.ogg"
    ab "妮可都告诉我了。你放心。我不会说出去。"
    voice "audio/voice/anbi/a11.ogg"
    ab "我的嘴，比那个保险箱还严。"
    z "……那个保险箱，最后被撬开了。"
    show anbi surprised at hop
    ab "……"
    show anbi serious at stand
    voice "audio/voice/anbi/a12.ogg"
    ab "比撬开之前的保险箱还严。"
    "她说得一本正经。我开始理解妮可为什么总带着她了。"
    voice "audio/voice/anbi/a13.ogg"
    ab "来都来了。我想租一盘。……推荐一部吧，店长。"

    menu:
        "「《最终之拳》。装了机械腿的拳手打地下拳赛，最后一场只有一个回合。」":
            $ gain("anbi", aff=4)
            show anbi happy at hop
            voice "audio/voice/anbi/a14.ogg"
            ab "……只有一个回合。"
            show anbi idle at stand
            voice "audio/voice/anbi/a15.ogg"
            ab "我喜欢。打得好的人，不需要第二个回合。台词也一样，说得短才有力。"
            voice "audio/voice/anbi/a16.ogg"
            ab "就要这个。"
        "「《星徽骑士》。特摄片，老少咸宜。」":
            show anbi serious at stand
            voice "audio/voice/anbi/a17.ogg"
            ab "……星徽骑士。"
            voice "audio/voice/anbi/a18.ogg"
            ab "比利看了一百遍。他会站在电视前面，跟着念变身台词，还要摆姿势。"
            show anbi shy at stand
            voice "audio/voice/anbi/a19.ogg"
            ab "……我也会念。但我不摆姿势。"
            voice "audio/voice/anbi/a20.ogg"
            ab "这盘我们家有。不过，可以再租一盘。比利的那盘被他看到卡带了。"
        "「《械尸狂潮》。惊悚片，机械全部失控，一个人看会睡不着。」":
            $ gain("anbi", aff=-2)
            show anbi smug at stand
            voice "audio/voice/anbi/a21.ogg"
            ab "我不怕。"
            voice "audio/voice/anbi/a22.ogg"
            ab "……但这种片里，主角总是做最不该做的选择。我会一直想喊『别开那扇门』。很累。"
            voice "audio/voice/anbi/a23.ogg"
            ab "而且比利看完，三天不敢自己去修零件。换一部吧。"
            "最后她自己从货架上抽了一盘《侵袭：次世代》。"

    show anbi idle at stand
    "登记、收钱。她付的是现金，一张一张数得很整齐。"
    voice "audio/voice/anbi/a24.ogg"
    ab "我会准时还。……和妮可不一样。"
    "走到门口，她又停住了。"
    show anbi serious at stand
    voice "audio/voice/anbi/a25.ogg"
    ab "晚上的委托。需要人手的话……叫我。"
    voice "audio/voice/anbi/a26.ogg"
    ab "我的刀很快的。"
    hide anbi with dissolve
    "风铃又轻轻响了一下。"
    voice "audio/voice/ling/l07.ogg"
    l "哥。她刚才是不是叫你……"
    z "她说她嘴很严。"
    voice "audio/voice/ling/l08.ogg"
    l "……啊？"
    "安比·德玛拉——第二个知道我身份的狡兔屋成员。"
    "从今晚起，夜里的委托，多了一个可以带的人。"
    python:
        girls["anbi"]["met"] = True
        gain("anbi", aff=6, trust=6)
    return


## ---------- 朱鸢初遇（第 1 周周六白天，强制）----------

label zhuyuan_meet:
    scene bg metro
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street.ogg" fadein 1.0
    "第 1 周　周六。"
    voice "audio/voice/ling/l09.ogg"
    l "哥，伊埃斯的电池又鼓包了。地铁站口那家电器铺今天打折，你带它去换一块吧。"
    "于是，周六上午，我抱着伊埃斯站在地铁站口。"
    show eous idle at eous_side
    with dissolve
    e "嗯呐……"
    "伊埃斯被抱着很不高兴。它觉得自己是能走路的。"
    voice "audio/voice/zhuyuan/z01.ogg"
    zy "前面那位先生，请留步。"
    show zhuyuan serious at stand
    with dissolve
    "一个穿制服的女警拦在面前。深色长发，站姿笔直，手里拿着一个记事本。"
    voice "audio/voice/zhuyuan/z02.ogg"
    zy "新艾利都治安局，刑侦特勤组，朱鸢。例行检查，请配合。"
    voice "audio/voice/zhuyuan/z03.ogg"
    zy "这只邦布，是你的吗？"
    z "……是我店里的。"
    voice "audio/voice/zhuyuan/z04.ogg"
    zy "最近六分街一带的空洞委托异常增多，我们在调查一名绳匠。"
    voice "audio/voice/zhuyuan/z05.ogg"
    zy "代号，法厄同。"
    show eous surprised at eous_side
    e "嗯呐？！"
    "伊埃斯在我怀里抖了一下。我按住了它的脑袋。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z06.ogg"
    zy "根据举报，法厄同在空洞里总是通过一只邦布带路。"
    "她从记事本里抽出一张照片。画面很糊，只能看出一个蛋形的白色轮廓，和两只发光的眼睛。"
    voice "audio/voice/zhuyuan/z07.ogg"
    zy "请问，你的邦布……最近有没有进过空洞？"

    menu:
        "「这是我家店里的看板邦布，叫伊埃斯。它连地下室都不敢下。」":
            $ gain("zhuyuan", aff=4)
            show eous angry at eous_side
            e "嗯呐嗯呐！！"
            "伊埃斯在我怀里拼命挣扎，好像在抗议什么。"
            show zhuyuan happy at hop
            voice "audio/voice/zhuyuan/z08.ogg"
            zy "噗……它好像不太同意你的说法呢。"
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z09.ogg"
            zy "好吧。看它这么怕生的样子，确实不像在空洞里带路的老手。"
        "「邦布都长这样吧。这张照片……谁都可能是。」":
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z10.ogg"
            zy "确实。全新艾利都有几十万只邦布，照片只能作为参考。"
            voice "audio/voice/zhuyuan/z11.ogg"
            zy "……但是，作为参考，我会记下来的。"
            "她在记事本上写了几笔。我没看清写的是什么。"
        "「照片里的邦布左耳是橙色的，我们家伊埃斯是两只都……」":
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan surprised at hop
            voice "audio/voice/zhuyuan/z12.ogg"
            zy "……照片这么糊，你是怎么看出左耳颜色的？"
            "……糟了。"
            z "职业习惯。我是开录像店的，天天盯着模糊的画面看。"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z13.ogg"
            zy "……录像店。"
            voice "audio/voice/zhuyuan/z14.ogg"
            zy "好的。我记下来了。"
            "她的笔尖在纸上停了很久。"

    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z15.ogg"
    zy "最后一个问题。你说你开录像店？"
    z "六分街的 Random Play。"
    show zhuyuan surprised at stand
    voice "audio/voice/zhuyuan/z16.ogg"
    zy "那家还在？！"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z17.ogg"
    zy "咳。我小时候，常常一个人去那种录像店租警匪片。看完了就站在镜子前面练拔枪……"
    show zhuyuan serious at hop
    voice "audio/voice/zhuyuan/z18.ogg"
    zy "不、不是。我是说，那是很好的普法教育。"
    "她别过脸，耳朵有点红。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z19.ogg"
    zy "调查需要，从下周开始，我会常驻六分街。"
    voice "audio/voice/zhuyuan/z20.ogg"
    zy "上周已经有三个普通市民，雇了自称『法厄同』的绳匠进空洞，到现在还在医院里。"
    voice "audio/voice/zhuyuan/z21.ogg"
    zy "如果你听到什么风声，请联系我。"
    "……上周？"
    "上周我根本没有带过普通市民。我也不怎么接普通人的委托。"
    show zhuyuan happy at stand
    voice "audio/voice/zhuyuan/z22.ogg"
    zy "啊，还有——有空我会去你店里租片子。"
    voice "audio/voice/zhuyuan/z23.ogg"
    zy "《消失的电梯》，你们店里还有吗？我小时候看到一半，录像带被我爸没收了。"
    z "……有。不过结局挺吓人的。"
    show zhuyuan smug at stand
    voice "audio/voice/zhuyuan/z24.ogg"
    zy "治安局的人，怎么会怕这个。"
    voice "audio/voice/zhuyuan/z25.ogg"
    zy "打扰了。祝你周末愉快，店长。"
    hide zhuyuan with dissolve
    show eous sad at eous_side
    e "嗯呢……"
    z "嗯。我也觉得不太妙。"
    hide eous with dissolve
    "朱鸢——治安局刑侦特勤组。她在追查的人，就站在她面前。"
    "而她口中那个把人带进医院的「法厄同」……又是谁？"
    python:
        girls["zhuyuan"]["met"] = True
        gain("zhuyuan", aff=6)
    return


## ---------- 周日结算前的剧情（week_settle 会调用 settle_w<周>）----------

label settle_w1:
    "周日深夜。关店之后，玲没有像往常一样回房间。"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l10.ogg"
    l "哥，你过来看一下这个。"
    "终端屏幕上开着绳网的委托板。她指着其中一条。"
    "　『法厄同 · 接单。价格面议，代理人不限，新手也能带。』"
    z "……这不是我发的。"
    voice "audio/voice/ling/l11.ogg"
    l "我知道。你从来不写『新手也能带』。"
    voice "audio/voice/ling/l12.ogg"
    l "账号是新注册的，头像是一只邦布。这一周，已经接了五单。"
    "我想起了昨天朱鸢说的话：三个普通市民，还在医院里。"
    show ling sad at stand
    voice "audio/voice/ling/l13.ogg"
    l "有人在用你的名字接黑单，哥。"
    voice "audio/voice/ling/l14.ogg"
    l "……而且，接得比你还便宜。"
    show ling serious at stand
    voice "audio/voice/ling/l15.ogg"
    l "你记得店里那盘《铅黄都市》吗？盗洞客被人用假空洞骗进陷阱的那个。"
    voice "audio/voice/ling/l16.ogg"
    l "我总觉得……这个人不是在抢生意。他是在钓鱼。"
    "冒牌的法厄同。"
    "这件事，不能不管。"
    hide ling with dissolve
    return


## ---------- 妮可 · 心动 1（羁绊 20）：「这次不赊账」----------

label nicole_heart_1:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束，回到店里已经快十二点了。"
        show nicole idle at stand
        with dissolve
        voice "audio/voice/nicole/n33.ogg"
        n "店长！别关门！"
        voice "audio/voice/nicole/n34.ogg"
        n "走，我请你吃夜宵。拉面摊开到两点。"
        scene bg ramen
        show textshade zorder 5
        show nicole idle at stand
        with fade
    else:
        scene bg ramen
        show textshade zorder 5
        with fade
        "中午。拉面店门口排着长队。"
        show nicole idle at stand
        with dissolve
        voice "audio/voice/nicole/n35.ogg"
        n "哟，店长！来得正好！"
        voice "audio/voice/nicole/n36.ogg"
        n "我说过的吧？下次请你吃饭。今天就是那个『下次』！"
    play music "audio/bgm/comedy.ogg" fadein 1.0
    show nicole smug at stand
    voice "audio/voice/nicole/n37.ogg"
    n "老板！两碗招牌叉烧！加蛋！加量！"
    "她点单的气势，像是今天刚抢了银行。"
    "面上来了。她吃得很香，我吃得很慢——因为我在看她的钱包。"
    "那个钱包，和周一递给我的是同一个。依旧轻得像一片羽毛。"
    show nicole happy at stand
    voice "audio/voice/nicole/n38.ogg"
    n "怎么样？这家的汤头，是六分街第一！"
    voice "audio/voice/nicole/n39.ogg"
    n "……结账！"
    "她把钱包倒过来，硬币叮叮当当落在桌上。"
    "她数了一遍。又数了一遍。"
    show nicole surprised at hop
    n "……"
    show nicole sad at stand
    voice "audio/voice/nicole/n40.ogg"
    n "差、差三十。"

    menu:
        "趁她低头数钱，把三十丁尼悄悄压在碗底下。":
            $ gain("nicole", aff=5)
            "老板收碗的时候，什么都没说，只是冲我挤了挤眼睛。"
            show nicole surprised at stand
            voice "audio/voice/nicole/n41.ogg"
            n "诶？老板说……够了？"
            show nicole shy at stand
            n "……"
            voice "audio/voice/nicole/n42.ogg"
            n "店长。你刚才手放在碗边上干什么。"
            z "扶碗。"
            voice "audio/voice/nicole/n43.ogg"
            n "……骗子。"
            voice "audio/voice/nicole/n44.ogg"
            n "这三十，我记账上了。这笔，我一定还。"
        "「没关系，我来付。」":
            $ gain("nicole", aff=2)
            show nicole angry at hop
            voice "audio/voice/nicole/n45.ogg"
            n "不行！说好了我请的！"
            show nicole shy at stand
            voice "audio/voice/nicole/n46.ogg"
            n "……那、那这碗算我请的，汤算你请的。行吧？"
            "最后她付了面钱，我付了汤钱。一碗拉面被分成了两半来请。"
        "「那就赊着吧，按老规矩。」":
            $ gain("nicole", aff=-2, trust=3)
            show nicole angry at hop
            voice "audio/voice/nicole/n47.ogg"
            n "你这个人！"
            show nicole smug at stand
            voice "audio/voice/nicole/n48.ogg"
            n "……不过，这才是我认识的法厄同嘛。生意就是生意。"
            voice "audio/voice/nicole/n49.ogg"
            n "老板！这三十记在 Random Play 账上！"
            "……我好像又被算计了。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show nicole idle at stand
    "走出店门，晚风有点凉。"
    voice "audio/voice/nicole/n50.ogg"
    n "店长。我跟你说件事，你别笑。"
    voice "audio/voice/nicole/n51.ogg"
    n "狡兔屋现在欠的钱，比你那间店一年的房租还多。"
    show nicole sad at stand
    voice "audio/voice/nicole/n52.ogg"
    n "安比的刀要保养，比利……我们还有个成员叫比利，他的零件也很贵。"
    voice "audio/voice/nicole/n53.ogg"
    n "所以我总是先赊着。不是不想还，是……一直在想办法。"
    show nicole serious at stand
    voice "audio/voice/nicole/n54.ogg"
    n "但是有一件事我很清楚。"
    voice "audio/voice/nicole/n55.ogg"
    n "我这辈子做过最赚的一笔投资，就是第一次找你带路。"
    show nicole shy at stand
    voice "audio/voice/nicole/n56.ogg"
    n "……这句话，要收利息的。别到处说。"
    hide nicole with dissolve
    "那天的拉面，是我这个月吃过最贵的一顿——因为我已经记不清，自己到底被欠了多少。"
    "可奇怪的是，一点都不想追账。"
    return


## ---------- 艾莲 · 心动 1（羁绊 20）：「帮我转交」----------

label ellen_heart_1:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束。通讯里的艾莲说了句『辛苦了』，就切断了信号。"
        "……然后第二天下午三点，风铃准时响了。"
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    show ellen idle at stand
    with dissolve
    voice "audio/voice/ellen/e33.ogg"
    el "……冷气。"
    "她熟门熟路地走到柜台旁边的折叠椅坐下。这把椅子，好像已经变成她的了。"
    "糖罐里的棒棒糖少了三根。"
    voice "audio/voice/ellen/e34.ogg"
    el "店长。问你件事。"
    voice "audio/voice/ellen/e35.ogg"
    el "你开录像店的，认识的人多吧。……你认识绳匠吗？"
    z "……认识几个。"
    show ellen shy at stand
    voice "audio/voice/ellen/e36.ogg"
    el "那个叫法厄同的。"
    "她从女仆裙的口袋里掏出一根棒棒糖。草莓味的，包装纸上还用记号笔画了个歪歪扭扭的鲨鱼。"
    voice "audio/voice/ellen/e37.ogg"
    el "上次的委托，他带路很快。我没在十二点前回家——我在十一点四十就到家了。"
    voice "audio/voice/ellen/e38.ogg"
    el "从来没有这么早下过班。"
    voice "audio/voice/ellen/e39.ogg"
    el "所以……想谢谢他。可是绳网上留言好麻烦。"
    voice "audio/voice/ellen/e40.ogg"
    el "你如果认识他，帮我转交一下。"
    "她把棒棒糖放在柜台上，推到我面前。"
    "……我收到了。以本人的身份。"

    menu:
        "「好，我一定替你转交。」":
            $ gain("ellen", aff=5)
            show ellen idle at stand
            voice "audio/voice/ellen/e41.ogg"
            el "嗯。……别自己吃掉。"
            z "不会。"
            voice "audio/voice/ellen/e42.ogg"
            el "鲨鱼是我画的。他如果问，就说是维多利亚家政的艾莲送的。"
            voice "audio/voice/ellen/e43.ogg"
            el "……如果他说难看，你就不用告诉我了。"
        "「绳网私信很方便的，你可以自己发。」":
            show ellen annoyed at stand
            voice "audio/voice/ellen/e44.ogg"
            el "……打字好麻烦。"
            voice "audio/voice/ellen/e45.ogg"
            el "而且，他回我的只会是『嗯呐』。"
            "……确实。"
            voice "audio/voice/ellen/e46.ogg"
            el "算了。那就放你这儿。你看着办。"
        "「他应该会喜欢草莓味的。」":
            $ add_exposure(SLIP_EXPOSURE)
            $ gain("ellen", aff=2)
            show ellen annoyed at hop
            voice "audio/voice/ellen/e47.ogg"
            el "……你怎么知道他喜欢什么口味。"
            "……糟了。"
            z "……猜的。喜欢甜食的人，一般都喜欢草莓味。"
            show ellen idle at stand
            voice "audio/voice/ellen/e48.ogg"
            el "……你在说我吗。"
            voice "audio/voice/ellen/e49.ogg"
            el "也对。我喜欢的东西，别人应该也会喜欢。"
            "她好像接受了这个说法。我的后背出了一层汗。"

    show ellen idle at stand
    voice "audio/voice/ellen/e50.ogg"
    el "……好困。帮我放一盘。《下班神话》。"
    z "你已经租过三次了。"
    voice "audio/voice/ellen/e51.ogg"
    el "上班族打败黑心公司的众神，准时下班。……每次看都很感动。"
    voice "audio/voice/ellen/e52.ogg"
    el "我睡一会儿。打到老板那里再叫我。"
    "她把头靠在冷气出风口下面，片头还没放完就睡着了，尾巴偶尔动一下。"
    "柜台上那根画着鲨鱼的棒棒糖，被我放进了抽屉最里面。"
    hide ellen with dissolve
    play music "audio/bgm/heart.ogg" fadein 2.0
    scene bg store_night
    show textshade zorder 5
    with fade
    "那天夜里，绳网上弹出一条私信。"
    "　『艾莲：糖收到了吗。』"
    "我盯着屏幕看了很久。"
    "法厄同不用自己的声音说话。法厄同只会回邦布的电子音。"
    show eous happy at eous_side
    with dissolve
    e "嗯呐！"
    "……伊埃斯替我按下了发送。"
    hide eous with dissolve
    "过了一会儿，屏幕又亮了。"
    "　『艾莲：……嗯。』"
    return


## ---------- 安比 · 心动 1（羁绊 20）：「天台」----------

label anbi_heart_1:
    if is_night():
        scene bg street
        show textshade zorder 5
        with fade
        "委托结束。回六分街的路上，安比一直没说话。"
        show anbi idle at stand
        with dissolve
        voice "audio/voice/anbi/a27.ogg"
        ab "……饿了。"
        "于是我们拐进了还开着门的游戏厅。门口的汉堡自动售货机，是她的目标。"
        scene bg arcade
        show textshade zorder 5
        show anbi idle at stand
        with fade
    else:
        scene bg arcade
        show textshade zorder 5
        with fade
        "游戏厅。投币声和电子音乐混在一起。"
        show anbi idle at stand
        with dissolve
        "安比站在一台光枪射击机前面，手里拿着一个汉堡，另一只手举着枪。"
    play music "audio/bgm/sixth_street.ogg" fadein 1.0
    show anbi serious at stand
    voice "audio/voice/anbi/a28.ogg"
    ab "店长。来一局。"
    "她把汉堡塞进嘴里，空出手，给我也投了一枚币。"
    "屏幕上的敌人一个接一个冒出来。我打中了一半。"
    "安比打中了全部——而且是单手，另一只手在拿汉堡。"
    show anbi smug at stand
    voice "audio/voice/anbi/a29.ogg"
    ab "……新纪录。"
    z "你练过？"
    show anbi idle at stand
    voice "audio/voice/anbi/a30.ogg"
    ab "电影里，主角从来不用瞄准。我想知道是不是真的。"
    voice "audio/voice/anbi/a31.ogg"
    ab "……是真的。只要知道敌人会从哪里出来。"
    "她看着屏幕上的排行榜，第一名的名字是三个字母：ANB。"
    show anbi serious at stand
    voice "audio/voice/anbi/a32.ogg"
    ab "法厄同的路线，也是这样。"
    voice "audio/voice/anbi/a33.ogg"
    ab "那天在空洞里，你每一步都知道下一格是什么。"
    voice "audio/voice/anbi/a34.ogg"
    ab "像电影的分镜。每一格都有理由。"
    voice "audio/voice/anbi/a35.ogg"
    ab "……所以，跟着你走，我不用想。很轻松。"

    menu:
        "「下次去电影院看吧，真正的大银幕。」":
            $ gain("anbi", aff=5)
            show anbi surprised at stand
            voice "audio/voice/anbi/a36.ogg"
            ab "……电影院。"
            show anbi happy at hop
            voice "audio/voice/anbi/a37.ogg"
            ab "好。我坐第七排正中间。那里的音响最好。"
            voice "audio/voice/anbi/a38.ogg"
            ab "听说电影院会重映《星徽骑士》特别篇。完全体，有十秒没公开过的镜头。"
            voice "audio/voice/anbi/a39.ogg"
            ab "比利说那是都市传说。……我想亲眼确认。"
            voice "audio/voice/anbi/a40.ogg"
            ab "爆米花你买。汉堡我买。……这是交易。"
        "「是你打得准，不是我路线好。」":
            $ gain("anbi", trust=5)
            show anbi idle at stand
            voice "audio/voice/anbi/a41.ogg"
            ab "……不对。"
            voice "audio/voice/anbi/a42.ogg"
            ab "打得准，是因为我知道该打哪里。知道该打哪里，是因为你。"
            voice "audio/voice/anbi/a43.ogg"
            ab "我们是一组的。"
            "她说得很平淡，像在念一句台词。可我知道，她不是在念台词。"
        "「汉堡要掉了。」":
            show anbi surprised at hop
            ab "……！"
            show anbi idle at stand
            voice "audio/voice/anbi/a44.ogg"
            ab "……接住了。"
            voice "audio/voice/anbi/a45.ogg"
            ab "你刚才那句，是在转移话题吧。"
            voice "audio/voice/anbi/a46.ogg"
            ab "电影里，男主角不好意思的时候也会这样。"

    show anbi serious at stand
    voice "audio/voice/anbi/a47.ogg"
    ab "还有一件事。"
    voice "audio/voice/anbi/a48.ogg"
    ab "妮可说，要我盯着你。别让你乱花钱，别让你被人发现。"
    voice "audio/voice/anbi/a49.ogg"
    ab "……第二件，我更擅长。"
    voice "audio/voice/anbi/a50.ogg"
    ab "如果有人问你，晚上在哪里——就说在和我看电影。"
    voice "audio/voice/anbi/a51.ogg"
    ab "我会作证。我记得每一部电影的结局。"
    hide anbi with dissolve
    "安比·德玛拉。话很少，每一句都很短。"
    "就像她喜欢的那种动作片——只要一个回合。"
    return
