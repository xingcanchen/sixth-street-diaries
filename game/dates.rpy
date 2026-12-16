## C2：白天专属约会（人 × 地点 × 前后两版）。草稿 v1（2026-12-03），按 docs/writing_style.md 写，未配音。
## 标签 <女主>_date_<地点>_<版>：第 1 版第 1–2 周，第 2 版第 3–4 周。每段只播一次，看过以后回到通用约会。
## 进来时背景已经摆好（visit / store_shift），结束后 date 会接着问送不送礼、再收起立绘。
## 选项：好的 +DATE_GAIN["good"]，一般 +DATE_GAIN["ok"]；不知情的她多一个「说漏嘴」选项（+SLIP_EXPOSURE）。
## date_memo 记下选项，第 2 版会提到第 1 版。文件末尾是 E1 新地点的 14 段（Gemini 初稿，按守则改过）。


## ================= 妮可：拉面店 / 报刊亭 / 录像店 =================

label nicole_date_ramen_1:
    show nicole idle at stand
    with dissolve
    voice "audio/voice/nicole/n170.ogg"
    n "店长！来得正好，坐坐坐。"
    "她面前摆着一碗素面，汤是清的，什么料都没有。"
    voice "audio/voice/nicole/n171.ogg"
    n "别看了，这叫『清汤寡水』，养生。"
    "她的筷子在碗里挑了半天，挑出一根葱花，当宝贝似的放进嘴里。"
    voice "audio/voice/nicole/n172.ogg"
    n "……好吧，月底了。狡兔屋账上还剩四十丁尼，比利刚拿去买了电池。"
    menu:
        "「老板，给她加个蛋，再加份叉烧。我付。」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            $ date_memo["nicole_ramen"] = "egg"
            show nicole happy at hop
            voice "audio/voice/nicole/n173.ogg"
            n "真的？！不许反悔！"
            voice "audio/voice/nicole/n174.ogg"
            n "老板，蛋要溏心的！叉烧要肥一点的！"
            "叉烧端上来，她先拍了张照，说要发给比利看。"
        "「那一人一半，我这碗分你。」":
            $ gain("nicole", aff=DATE_GAIN["ok"])
            $ date_memo["nicole_ramen"] = "half"
            show nicole smug at stand
            voice "audio/voice/nicole/n175.ogg"
            n "分我一半？那我要汤多的那一半。"
            "她拿筷子在我碗里划了一道线。线歪的，歪向她那边。"
    show nicole idle at stand
    voice "audio/voice/nicole/n176.ogg"
    n "下回我请你。真的。等狡兔屋接到大单。"
    "她把碗端起来，连汤带底喝得一滴不剩。"
    return

label nicole_date_ramen_2:
    show nicole smug at stand
    with dissolve
    voice "audio/voice/nicole/n177.ogg"
    n "店长，这顿我请！"
    "她把钱包往桌上一拍。这回是有声音的。"
    if date_memo.get("nicole_ramen") == "egg":
        voice "audio/voice/nicole/n178.ogg"
        n "老板，两碗招牌，都加溏心蛋！上次欠的蛋，连本带利。"
    elif date_memo.get("nicole_ramen") == "half":
        voice "audio/voice/nicole/n179.ogg"
        n "老板，两碗招牌！这回不用分了，一人一整碗。"
    else:
        voice "audio/voice/nicole/n180.ogg"
        n "老板，两碗招牌！加量！"
    show nicole idle at stand
    voice "audio/voice/nicole/n181.ogg"
    n "狡兔屋这礼拜接了三单。封街以后单子少，可是指名要『跟法厄同合作过的』那种，价钱高。"
    menu:
        "「今天怎么这么大方？」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            show nicole shy at stand
            voice "audio/voice/nicole/n182.ogg"
            n "什么叫今天！我一直很大方的好吗！"
            voice "audio/voice/nicole/n183.ogg"
            n "……就是之前没钱，大方不起来。"
        "「这钱，是那三单里的哪一单？」":
            $ gain("nicole", aff=DATE_GAIN["ok"], trust=3)
            show nicole serious at stand
            voice "audio/voice/nicole/n184.ogg"
            n "白祇重工那单，回收以太物资。干净的。"
            voice "audio/voice/nicole/n185.ogg"
            n "我知道你担心什么。冒牌货那种单子，狡兔屋不碰。"
    "面上来了。她把自己碗里的叉烧夹了一片到我碗里，又夹回去一半。"
    return

label nicole_date_newsstand_1:
    show nicole serious at stand
    with dissolve
    "报刊亭老板把两张手写的纸条压在柜台上，妮可盯着它们，像盯着两张彩票。"
    voice "audio/voice/nicole/n186.ogg"
    n "店长，帮我挑一个。"
    voice "audio/voice/nicole/n187.ogg"
    n "左边，治安局这礼拜的巡逻排班。右边，黑市下礼拜的零件价格。一张两百。"
    z "你只有两百？"
    voice "audio/voice/nicole/n188.ogg"
    n "我只有两百。"
    menu:
        "「买巡逻排班。知道哪天晚上没人盯，比什么都值钱。」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            $ date_memo["nicole_news"] = "patrol"
            show nicole happy at hop
            voice "audio/voice/nicole/n189.ogg"
            n "跟我想的一样！"
            "她把纸条揣进口袋，冲老板眨眨眼。老板面无表情地数钱。"
        "「买零件价格。比利的零件钱不能再超了。」":
            $ gain("nicole", aff=DATE_GAIN["ok"], trust=2)
            $ date_memo["nicole_news"] = "parts"
            show nicole sad at stand
            voice "audio/voice/nicole/n190.ogg"
            n "……你说得对。比利上个月买零件，花了我一礼拜的饭钱。"
            voice "audio/voice/nicole/n191.ogg"
            n "可是巡逻排班……算了，算了，你说得对。"
    show nicole idle at stand
    voice "audio/voice/nicole/n192.ogg"
    n "这老头卖的消息，十条里有七条准。剩下三条，是他故意卖错的，专门坑治安局。"
    "老板在后面咳嗽了一声。"
    return

label nicole_date_newsstand_2:
    show nicole angry at stand
    with dissolve
    "报刊亭今天挂出来的小报，头版标题是『冒牌法厄同再犯，六分街人心惶惶』。"
    voice "audio/voice/nicole/n193.ogg"
    n "人心惶惶？我看是他们销量惶惶！"
    "她把那一摞小报全抱了起来，往老板面前一放。"
    voice "audio/voice/nicole/n194.ogg"
    n "这些我全买了。"
    "报刊亭老板：『一共六百。』"
    show nicole sad at stand
    voice "audio/voice/nicole/n195.ogg"
    n "……六百。"
    if date_memo.get("nicole_news") == "patrol":
        voice "audio/voice/nicole/n196.ogg"
        n "上回那张排班表，我转手卖了三百。……正好亏回去了。"
    menu:
        "「我出一半。」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            show nicole surprised at stand
            voice "audio/voice/nicole/n197.ogg"
            n "你出？这上面骂的是你哎。"
            z "所以我出。"
            show nicole happy at stand
            voice "audio/voice/nicole/n198.ogg"
            n "嘿嘿。那剩下的拿去垫狡兔屋的桌脚。"
        "「买光了，明天他还会再印。」":
            $ gain("nicole", aff=DATE_GAIN["ok"])
            show nicole serious at stand
            voice "audio/voice/nicole/n199.ogg"
            n "我知道。"
            voice "audio/voice/nicole/n200.ogg"
            n "可是今天这一摞，至少没人能拿去看。"
            "她抱着那摞报纸走了两步，又回来，把最上面那张递给我。"
            voice "audio/voice/nicole/n201.ogg"
            n "这张给你。上面的邦布画得挺可爱的，就是耳朵颜色画错了。"
    return

label nicole_date_store_1:
    show nicole smug at stand
    with dissolve
    voice "audio/voice/nicole/n202.ogg"
    n "店长～我来租片。"
    "她在『动作』那一排前面站了五分钟，最后拿下来的是一盘《盗洞奇兵》。第三部。"
    voice "audio/voice/nicole/n203.ogg"
    n "这部我看过两遍了。可是比利没看过，安比说想再看一遍。"
    voice "audio/voice/nicole/n204.ogg"
    n "所以……先记账？"
    menu:
        "「拿去吧，记账。」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            $ date_memo["nicole_rent"] = "credit"
            show nicole happy at hop
            voice "audio/voice/nicole/n205.ogg"
            n "店长最好了！"
            "她走到门口又折回来，在我的记账本上自己写了一行：妮可，盗洞奇兵 3，下礼拜还。字写得比我的还工整。"
        "「这次不行。五十丁尼，先付。」":
            $ gain("nicole", aff=DATE_GAIN["ok"], trust=3)
            $ date_memo["nicole_rent"] = "paid"
            show nicole angry at hop
            voice "audio/voice/nicole/n206.ogg"
            n "小气鬼！"
            "她掏出一把硬币，一枚一枚数在柜台上。数到四十八，停了。"
            show nicole shy at stand
            voice "audio/voice/nicole/n207.ogg"
            n "……剩下两个，下回给。"
    return

label nicole_date_store_2:
    show nicole idle at stand
    with dissolve
    voice "audio/voice/nicole/n208.ogg"
    n "还片！"
    "《盗洞奇兵》第三部，盒子上贴了一张便签。"
    "　『比利：主角太帅了！安比：第四十二分钟的爆炸不科学。妮可：五颗星，就是太短。』"
    if date_memo.get("nicole_rent") == "credit":
        voice "audio/voice/nicole/n209.ogg"
        n "上回的账，我也一起结了。"
        "她把五十丁尼放在柜台上。一枚没少，还多压了一根棒棒糖。"
    elif date_memo.get("nicole_rent") == "paid":
        voice "audio/voice/nicole/n210.ogg"
        n "上回欠的两个硬币。"
        "她把两枚硬币放在柜台上，又推过来一枚。"
        voice "audio/voice/nicole/n211.ogg"
        n "第三个是利息。我妮可从来不赖账。"
    menu:
        "「第四部到了，要不要？」":
            $ gain("nicole", aff=DATE_GAIN["good"])
            show nicole happy at hop
            voice "audio/voice/nicole/n212.ogg"
            n "第四部？！主角这回挖到金库了吗？！"
            z "你自己看。"
            voice "audio/voice/nicole/n213.ogg"
            n "先借我！看完立刻还！"
        "「便签上怎么没有你的感想？」":
            $ gain("nicole", aff=DATE_GAIN["ok"])
            show nicole shy at stand
            voice "audio/voice/nicole/n214.ogg"
            n "有啊。『五颗星』不就是。"
            voice "audio/voice/nicole/n215.ogg"
            n "……还有一句，被我擦掉了。"
            z "写的什么？"
            voice "audio/voice/nicole/n216.ogg"
            n "不告诉你。"
    return


## ================= 艾莲：录像店 / 咖啡店 / 游戏厅 =================

label ellen_date_store_1:
    show ellen idle at stand
    with dissolve
    voice "audio/voice/ellen/e173.ogg"
    el "冷气。椅子。"
    "她不等我回话，直接坐上折叠椅，把剪刀靠在货架边上。货架歪了一下。"
    voice "audio/voice/ellen/e174.ogg"
    el "我睡二十分钟。客人来了别叫我。"
    voice "audio/voice/ellen/e175.ogg"
    el "莱卡恩来了也别叫我。"
    menu:
        "把冷气调低一度，再把门口的风铃摘下来。":
            $ gain("ellen", aff=DATE_GAIN["good"])
            $ date_memo["ellen_nap"] = "quiet"
            "她睡着了。睡了四十分钟。"
            "醒来的时候，她盯着门框上空空的钩子看了一会儿。"
            show ellen shy at stand
            voice "audio/voice/ellen/e176.ogg"
            el "……风铃呢。"
            z "怕吵到你。"
            voice "audio/voice/ellen/e177.ogg"
            el "……哦。"
        "「二十分钟。超时收费。」":
            $ gain("ellen", aff=DATE_GAIN["ok"])
            $ date_memo["ellen_nap"] = "timer"
            show ellen annoyed at stand
            voice "audio/voice/ellen/e178.ogg"
            el "收什么。"
            z "冷气费。"
            voice "audio/voice/ellen/e179.ogg"
            el "……拿糖抵。"
            "她从口袋里摸出一根棒棒糖放在柜台上，然后睡了整整二十分钟，一秒不差。"
        "「昨晚空洞里待到几点？困成这样。」" if not knows("ellen"):
            $ gain("ellen", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show ellen serious at stand
            voice "audio/voice/ellen/e180.ogg"
            el "……你怎么知道我昨晚进空洞了。"
            z "你鞋底有以太灰。"
            voice "audio/voice/ellen/e181.ogg"
            el "……店长眼睛好尖。"
            "她把脚往椅子底下缩了缩。"
    return

label ellen_date_store_2:
    show ellen idle at stand
    with dissolve
    "她来的时候抱着一个枕头。枕套是粉色的，上面印着一排草莓。"
    voice "audio/voice/ellen/e182.ogg"
    el "这把椅子硌腰。"
    voice "audio/voice/ellen/e183.ogg"
    el "以后放你这儿。"
    if date_memo.get("ellen_nap") == "quiet":
        "她踮脚看了一眼门框。风铃到现在都没挂回去。"
        voice "audio/voice/ellen/e184.ogg"
        el "……嗯。"
    elif date_memo.get("ellen_nap") == "timer":
        voice "audio/voice/ellen/e185.ogg"
        el "这次睡三十分钟。糖我先付了。"
        "柜台上多了两根棒棒糖。"
    menu:
        "把枕头放在柜台底下最干净的那一格。":
            $ gain("ellen", aff=DATE_GAIN["good"])
            show ellen smug at stand
            voice "audio/voice/ellen/e186.ogg"
            el "那一格是我的了。"
            voice "audio/voice/ellen/e187.ogg"
            el "玲问起来，就说是店里的备品。"
        "「我这是录像店，不是员工休息室。」":
            $ gain("ellen", aff=DATE_GAIN["ok"])
            show ellen annoyed at stand
            voice "audio/voice/ellen/e188.ogg"
            el "有冷气的地方，就是休息室。"
            "说完她还是把枕头塞进了柜台底下，塞得很深，像怕我扔掉。"
    return

label ellen_date_cafe_1:
    show ellen idle at stand
    with dissolve
    "咖啡店。艾莲面前摆着一杯咖啡，旁边一碟方糖，已经空了一半。"
    voice "audio/voice/ellen/e189.ogg"
    el "店长。你也来摸鱼。"
    "她又往杯子里丢了一块。我数了一下，第六块。"
    voice "audio/voice/ellen/e190.ogg"
    el "苦的东西，为什么要发明出来。"
    menu:
        "「给她换一杯草莓牛奶。」":
            $ gain("ellen", aff=DATE_GAIN["good"])
            $ date_memo["ellen_cafe"] = "milk"
            show ellen surprised at stand
            voice "audio/voice/ellen/e191.ogg"
            el "……这里有草莓牛奶？"
            z "菜单最后一行。小字。"
            show ellen happy at stand
            el "……"
            "她喝了一口，尾巴在椅子后面甩了一下，打翻了糖碟。"
        "「苦的东西提神。你不是要上班吗？」":
            $ gain("ellen", aff=DATE_GAIN["ok"])
            $ date_memo["ellen_cafe"] = "coffee"
            show ellen annoyed at stand
            voice "audio/voice/ellen/e192.ogg"
            el "上班不需要提神。上班需要下班。"
            "她把第七块方糖也丢了进去。"
    return

label ellen_date_cafe_2:
    show ellen idle at stand
    with dissolve
    "咖啡店。艾莲已经坐在靠冷气的位子上了，对面摆着两杯。"
    if date_memo.get("ellen_cafe") == "milk":
        voice "audio/voice/ellen/e193.ogg"
        el "两杯草莓牛奶。你一杯。"
        voice "audio/voice/ellen/e194.ogg"
        el "上次你请的。这次我请。"
    else:
        voice "audio/voice/ellen/e195.ogg"
        el "一杯咖啡，一杯草莓牛奶。咖啡是你的。"
        voice "audio/voice/ellen/e196.ogg"
        el "我不喝苦的。"
    show ellen serious at stand
    voice "audio/voice/ellen/e197.ogg"
    el "店长。维多利亚家政最近接的单子，都绕着零号空洞走。"
    voice "audio/voice/ellen/e198.ogg"
    el "莱卡恩说，等那个冒牌货被抓了再说。"
    voice "audio/voice/ellen/e199.ogg"
    el "……所以我闲下来了。"
    menu:
        "「闲下来不好吗？你不是最讨厌加班。」":
            $ gain("ellen", aff=DATE_GAIN["good"])
            show ellen shy at stand
            voice "audio/voice/ellen/e200.ogg"
            el "……讨厌加班。不讨厌干活。"
            voice "audio/voice/ellen/e201.ogg"
            el "这两个不一样。你不懂。"
        "「那就多来店里坐坐。」":
            $ gain("ellen", aff=DATE_GAIN["ok"], trust=2)
            show ellen smug at stand
            voice "audio/voice/ellen/e202.ogg"
            el "我本来就天天去。"
            voice "audio/voice/ellen/e203.ogg"
            el "你才发现？"
        "「冒牌货？听说他专挑旧文明的东西下手。」" if not knows("ellen"):
            $ gain("ellen", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show ellen surprised at stand
            voice "audio/voice/ellen/e204.ogg"
            el "……这个没上报纸。你从哪听来的。"
            z "店里客人聊的。"
            show ellen serious at stand
            voice "audio/voice/ellen/e205.ogg"
            el "……你店里的客人，懂得真多。"
    return

label ellen_date_arcade_1:
    show ellen idle at stand
    with dissolve
    "游戏厅。艾莲站在一台夹娃娃机前面，额头快贴到玻璃上了。"
    "机器里没有娃娃，塞满了一根一根的大号棒棒糖。"
    voice "audio/voice/ellen/e206.ogg"
    el "……这台机器，在骗钱。"
    voice "audio/voice/ellen/e207.ogg"
    el "我投了十二个币。爪子每次都在最上面松开。"
    menu:
        "「我来。」接过操纵杆。":
            $ gain("ellen", aff=DATE_GAIN["good"])
            $ date_memo["ellen_claw"] = "zhe"
            "第三次，爪子勾住了包装纸的一角，晃了两下，掉进了出口。"
            show ellen happy at stand
            el "……！"
            voice "audio/voice/ellen/e208.ogg"
            el "你怎么做到的。"
            z "开录像店的，手稳。"
            "她把糖揣进围裙口袋，拍了两下，确认它还在。"
        "「我给你换币，你接着来。」":
            $ gain("ellen", aff=DATE_GAIN["ok"], trust=2)
            $ date_memo["ellen_claw"] = "ellen"
            show ellen serious at stand
            voice "audio/voice/ellen/e209.ogg"
            el "……好。"
            "她又投了五个币。第五个，爪子终于没松。"
            show ellen smug at stand
            voice "audio/voice/ellen/e210.ogg"
            el "看到了吗。这叫坚持。"
            z "这叫十七个币买一根糖。"
            voice "audio/voice/ellen/e211.ogg"
            el "……闭嘴。"
    return

label ellen_date_arcade_2:
    show ellen idle at stand
    with dissolve
    "游戏厅的夹娃娃机前面又围了一圈人。中间那个，是艾莲。"
    if date_memo.get("ellen_claw") == "zhe":
        voice "audio/voice/ellen/e212.ogg"
        el "店长。上次你怎么夹的，再教一遍。"
        voice "audio/voice/ellen/e213.ogg"
        el "我练了一礼拜，一根都没夹到。"
    else:
        voice "audio/voice/ellen/e214.ogg"
        el "店长。看着。"
        "她投了一个币。爪子落下去，勾起来，一根，两根。"
        voice "audio/voice/ellen/e215.ogg"
        el "我练了一礼拜。"
    "旁边几个初中生在鼓掌。她当没听见，尾巴尖却翘起来了。"
    menu:
        "「夹到的糖分我一根？」":
            $ gain("ellen", aff=DATE_GAIN["good"])
            show ellen shy at stand
            voice "audio/voice/ellen/e216.ogg"
            el "……一根。"
            voice "audio/voice/ellen/e217.ogg"
            el "最小的那根。"
            "她挑了半天，递过来的是最大的那根。"
        "「这台机器的老板快哭了。」":
            $ gain("ellen", aff=DATE_GAIN["ok"])
            show ellen smug at stand
            voice "audio/voice/ellen/e218.ogg"
            el "他骗我十二个币。"
            voice "audio/voice/ellen/e219.ogg"
            el "我拿回来十二根糖。公平。"
    return


## ================= 安比：游戏厅 / 咖啡店 / 录像店 =================

label anbi_date_arcade_1:
    show anbi idle at stand
    with dissolve
    "游戏厅。安比站在光枪射击机前，排行榜前五全是 ANB。"
    voice "audio/voice/anbi/a147.ogg"
    ab "店长。来。"
    "她把另一把枪递给我。"
    voice "audio/voice/anbi/a148.ogg"
    ab "第二关有个陷阱。左边的箱子会炸。"
    menu:
        "「你教我。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            $ date_memo["anbi_gun"] = "taught"
            show anbi serious at stand
            voice "audio/voice/anbi/a149.ogg"
            ab "肩膀放松。别瞄准。看敌人的手。手动了再开枪。"
            "我按她说的打，第二关打到了第三名。"
            show anbi happy at stand
            voice "audio/voice/anbi/a150.ogg"
            ab "……不错。"
            voice "audio/voice/anbi/a151.ogg"
            ab "下次第二名。"
        "「我自己打，你看着。」":
            $ gain("anbi", aff=DATE_GAIN["ok"])
            $ date_memo["anbi_gun"] = "self"
            "左边的箱子炸了。GAME OVER。"
            show anbi smug at stand
            voice "audio/voice/anbi/a152.ogg"
            ab "我说过了。"
            voice "audio/voice/anbi/a153.ogg"
            ab "……再来一次。我不说话。"
    return

label anbi_date_arcade_2:
    show anbi serious at stand
    with dissolve
    "游戏厅。安比盯着排行榜，第一名那一栏写着：BILLY。"
    voice "audio/voice/anbi/a154.ogg"
    ab "比利。昨天晚上。"
    voice "audio/voice/anbi/a155.ogg"
    ab "他打了一整晚。妮可说他把这个月的零花钱全投进去了。"
    if date_memo.get("anbi_gun") == "taught":
        voice "audio/voice/anbi/a156.ogg"
        ab "店长。你上次第三名。我们两个一起，可以把他挤下去。"
    else:
        voice "audio/voice/anbi/a157.ogg"
        ab "店长。帮我。双人模式，分数算两个人的。"
    menu:
        "「来。双人模式。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            "我们打到了第一名，比比利多三百分。"
            show anbi happy at hop
            voice "audio/voice/anbi/a158.ogg"
            ab "名字。你输。"
            "我输了『ANB+Z』。她看了一会儿，没说要改。"
        "「让比利高兴两天吧。」":
            $ gain("anbi", aff=DATE_GAIN["ok"], trust=3)
            show anbi idle at stand
            voice "audio/voice/anbi/a159.ogg"
            ab "……嗯。"
            voice "audio/voice/anbi/a160.ogg"
            ab "他昨天回去的时候，在门口唱歌。唱得很难听。"
            voice "audio/voice/anbi/a161.ogg"
            ab "那就两天。第三天我来。"
    return

label anbi_date_cafe_1:
    show anbi idle at stand
    with dissolve
    "咖啡店。安比坐在窗边，面前一杯水。"
    voice "audio/voice/anbi/a162.ogg"
    ab "店长。这里没有汉堡。"
    z "这是咖啡店。"
    voice "audio/voice/anbi/a163.ogg"
    ab "我问了三次。服务员说没有。"
    "她看着菜单，表情像在看一份敌人名单。"
    menu:
        "「我去对面买两个汉堡，带进来。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            $ date_memo["anbi_cafe"] = "burger"
            show anbi happy at stand
            voice "audio/voice/anbi/a164.ogg"
            ab "……可以带进来吗。"
            z "藏外套里。"
            show anbi smug at stand
            voice "audio/voice/anbi/a165.ogg"
            ab "嗯。我很会。"
        "「试试这里的三明治，差不多。」":
            $ gain("anbi", aff=DATE_GAIN["ok"])
            $ date_memo["anbi_cafe"] = "sandwich"
            "三明治端上来。她拆开看了一眼，又合上了。"
            show anbi serious at stand
            voice "audio/voice/anbi/a166.ogg"
            ab "差很多。"
            "她还是吃完了，一点渣都没剩。"
    return

label anbi_date_cafe_2:
    show anbi idle at stand
    with dissolve
    "咖啡店。安比坐在老位置，桌上放着一张卷起来的海报。"
    if date_memo.get("anbi_cafe") == "burger":
        "她外套鼓了一块。拉开拉链，里面是两个汉堡，还温的。"
        voice "audio/voice/anbi/a167.ogg"
        ab "我的回合。"
    else:
        voice "audio/voice/anbi/a168.ogg"
        ab "我跟老板说了。下礼拜开始，这里有汉堡。"
        z "他答应了？"
        voice "audio/voice/anbi/a169.ogg"
        ab "我在这里坐了四个下午。"
    voice "audio/voice/anbi/a170.ogg"
    ab "这个。给你的。"
    "海报展开，是《星徽骑士》特别篇。角落里有一个签名，歪歪扭扭。"
    voice "audio/voice/anbi/a171.ogg"
    ab "重映那天抽奖抽到的。我有两张。"
    menu:
        "「挂在店里收银台后面。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            show anbi shy at stand
            voice "audio/voice/anbi/a172.ogg"
            ab "……收银台后面。每个客人都会看到。"
            voice "audio/voice/anbi/a173.ogg"
            ab "好。"
        "「另一张你留着？」":
            $ gain("anbi", aff=DATE_GAIN["ok"], trust=2)
            show anbi idle at stand
            voice "audio/voice/anbi/a174.ogg"
            ab "嗯。挂在狡兔屋。"
            voice "audio/voice/anbi/a175.ogg"
            ab "两边挂一样的。这样走到哪里都像在家。"
    return

label anbi_date_store_1:
    show anbi idle at stand
    with dissolve
    "安比在店里转了三圈，最后站在『科幻』那一排前面不动了。"
    voice "audio/voice/anbi/a176.ogg"
    ab "店长。挑片。"
    voice "audio/voice/anbi/a177.ogg"
    ab "我不看简介。只看封面。"
    "她拿了三盘出来，排在柜台上：一盘机甲，一盘宇宙，一盘封面上只有一只猫。"
    menu:
        "「那只猫的。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            $ date_memo["anbi_pick"] = "cat"
            show anbi surprised at stand
            voice "audio/voice/anbi/a178.ogg"
            ab "……猫？"
            z "这部的结局，你会喜欢。"
            show anbi idle at stand
            voice "audio/voice/anbi/a179.ogg"
            ab "嗯。信你。"
        "「机甲的。你不是喜欢打架的？」":
            $ gain("anbi", aff=DATE_GAIN["ok"])
            $ date_memo["anbi_pick"] = "mecha"
            show anbi serious at stand
            voice "audio/voice/anbi/a180.ogg"
            ab "嗯。打架好。"
            "她拿着录像带走了。另外两盘，她顺手放回了原来的位置，一格都没放错。"
    return

label anbi_date_store_2:
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a181.ogg"
    ab "还片。"
    if date_memo.get("anbi_pick") == "cat":
        voice "audio/voice/anbi/a182.ogg"
        ab "那只猫。最后回家了。"
        voice "audio/voice/anbi/a183.ogg"
        ab "……我看了两遍。"
        voice "audio/voice/anbi/a184.ogg"
        ab "比利看了一遍，哭了。妮可说她没哭，眼睛是被泡面熏的。"
    elif date_memo.get("anbi_pick") == "mecha":
        voice "audio/voice/anbi/a185.ogg"
        ab "机甲。第六十分钟，驾驶员说了一句台词。"
        voice "audio/voice/anbi/a186.ogg"
        ab "『我不是为了赢才站在这里。』"
        voice "audio/voice/anbi/a187.ogg"
        ab "我抄在本子上了。"
    else:
        voice "audio/voice/anbi/a188.ogg"
        ab "上次的片子。很好看。"
    menu:
        "「这次你来挑给我。」":
            $ gain("anbi", aff=DATE_GAIN["good"])
            show anbi serious at stand
            "她在货架前站了十分钟，挑出来一盘我自己都忘了有进过的老片。"
            voice "audio/voice/anbi/a189.ogg"
            ab "这个。封面上的人，在等人。"
            voice "audio/voice/anbi/a190.ogg"
            ab "你看完告诉我，她等到了没有。"
        "「下次带比利一起来。」":
            $ gain("anbi", aff=DATE_GAIN["ok"], trust=2)
            show anbi smug at stand
            voice "audio/voice/anbi/a191.ogg"
            ab "他会把每一盘都拿起来问『这部帅不帅』。"
            voice "audio/voice/anbi/a192.ogg"
            ab "……好。带他来。你会后悔。"
    return


## ================= 朱鸢：地铁站口 / 录像店（第 2 周起）=================

label zhuyuan_date_metro_1:
    show zhuyuan serious at stand
    with dissolve
    "地铁站口的闸机卡住了一只邦布。它卡在中间，前进不了也退不回去，脑袋转来转去。"
    "朱鸢蹲在旁边，正在跟它讲道理。"
    voice "audio/voice/zhuyuan/z195.ogg"
    zy "请你配合一下，往后退一点……对，就一点……"
    voice "audio/voice/zhuyuan/z196.ogg"
    zy "店长？正好，来帮我按住那边。"
    menu:
        "蹲下来，按住闸机的挡板，让她把邦布往后拖。":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            $ date_memo["zy_metro"] = "helped"
            "邦布被拖出来，『嗯呢嗯呢』地叫着跑远了。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z197.ogg"
            zy "谢谢配合！治安局会记住你的。"
            voice "audio/voice/zhuyuan/z198.ogg"
            zy "……这句话好像有点吓人。我是说，会记住你帮忙。"
        "「叫站务员吧，他们有钥匙。」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"])
            $ date_memo["zy_metro"] = "staff"
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z199.ogg"
            zy "站务员在午休。"
            voice "audio/voice/zhuyuan/z200.ogg"
            zy "我在这里蹲了十五分钟了。"
            "最后我们等到了站务员。他开锁只用了三秒。"
        "「它的定位芯片在后脑勺，拔掉它就不挣了。」" if not knows("zhuyuan"):
            $ gain("zhuyuan", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z201.ogg"
            zy "……你对邦布的构造很熟？"
            z "店里那只老出毛病，修多了。"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z202.ogg"
            zy "这样啊。我记下了。"
            "她真的从口袋里掏出记事本，写了一行。"
    return

label zhuyuan_date_metro_2:
    show zhuyuan idle at stand
    with dissolve
    "封街以后，地铁站口多了一个岗亭。朱鸢站在门口，制服扣子扣到了最上面一颗。"
    voice "audio/voice/zhuyuan/z203.ogg"
    zy "店长。出门要带身份证明，现在查得严。"
    "她看了一眼我的证件，没接，又递回来。"
    if date_memo.get("zy_metro") == "helped":
        voice "audio/voice/zhuyuan/z204.ogg"
        zy "上次那只邦布，主人来道谢了。送了一箱橘子。"
        voice "audio/voice/zhuyuan/z205.ogg"
        zy "我不能收。放在岗亭里，谁路过谁拿一个。你也拿一个。"
    show zhuyuan sad at stand
    voice "audio/voice/zhuyuan/z206.ogg"
    zy "我已经三天没回家了。"
    voice "audio/voice/zhuyuan/z207.ogg"
    zy "岗亭里的椅子，比局里的硬。"
    menu:
        "「我去对面买杯热的。」":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z208.ogg"
            zy "治安局人员不能……"
            voice "audio/voice/zhuyuan/z209.ogg"
            zy "……算了。热可可。不要奶油。"
            voice "audio/voice/zhuyuan/z210.ogg"
            zy "钱我回头给你。记在本子上了。"
        "「我店里有个软垫，借你。」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"], trust=2)
            show zhuyuan smug at stand
            voice "audio/voice/zhuyuan/z211.ogg"
            zy "借？那要登记。物品名称、数量、借用期限。"
            "她真的拿出了一张登记表。我在『借用期限』那一栏写了：封街结束为止。"
    return

label zhuyuan_date_store_1:
    show zhuyuan idle at stand
    with dissolve
    voice "audio/voice/zhuyuan/z212.ogg"
    zy "店长，下午好。我来租片。"
    "她走到警匪片那一排，抽出来一盘《铁腕警探》，翻到背面，眉头越皱越紧。"
    voice "audio/voice/zhuyuan/z213.ogg"
    zy "这部，主角一个人冲进了仓库。"
    voice "audio/voice/zhuyuan/z214.ogg"
    zy "没有呼叫支援，没有报备，没有搜查令。"
    voice "audio/voice/zhuyuan/z215.ogg"
    zy "这在现实里是要停职的。"
    menu:
        "「电影嘛。不这么拍，就不好看了。」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"])
            $ date_memo["zy_movie"] = "fun"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z216.ogg"
            zy "这种电影会误导市民。"
            voice "audio/voice/zhuyuan/z217.ogg"
            zy "……不过租还是要租的。"
        "「那你看的时候帮他数一数，违规了几次。」":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            $ date_memo["zy_movie"] = "count"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z218.ogg"
            zy "好主意！"
            voice "audio/voice/zhuyuan/z219.ogg"
            zy "我会做成表格。下次还片的时候一起交给你。"
    return

label zhuyuan_date_store_2:
    show zhuyuan idle at stand
    with dissolve
    voice "audio/voice/zhuyuan/z220.ogg"
    zy "还片。"
    if date_memo.get("zy_movie") == "count":
        "她把录像带放在柜台上，旁边压了一张手写的表格。"
        voice "audio/voice/zhuyuan/z221.ogg"
        zy "《铁腕警探》，违规行为统计。一共四十一次。"
        voice "audio/voice/zhuyuan/z222.ogg"
        zy "最严重的是第七十分钟，他开着警车撞进了商场。"
        voice "audio/voice/zhuyuan/z223.ogg"
        zy "……可是那段拍得真的很帅。"
    else:
        voice "audio/voice/zhuyuan/z224.ogg"
        zy "《铁腕警探》。看完了。"
        voice "audio/voice/zhuyuan/z225.ogg"
        zy "我承认，那段撞进商场的拍得很帅。"
        voice "audio/voice/zhuyuan/z226.ogg"
        zy "这句话不要写进任何地方。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z227.ogg"
    zy "我把这部带回去给我爸看了。"
    voice "audio/voice/zhuyuan/z228.ogg"
    zy "他看到一半就开始骂：『这种警察，在我手下活不过三天。』"
    voice "audio/voice/zhuyuan/z229.ogg"
    zy "然后骂着骂着，看完了。"
    menu:
        "「这部有续集。」":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z230.ogg"
            zy "续集？！"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z231.ogg"
            zy "……那我要借。我爸看完第一部，一直在问后来怎么样了。"
        "「下次带他一起来。」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"], trust=2)
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z232.ogg"
            zy "他腿脚不好，不太出门。"
            voice "audio/voice/zhuyuan/z233.ogg"
            zy "不过，我会跟他说，六分街有一家录像店，老板会帮人数违规次数。"
            voice "audio/voice/zhuyuan/z234.ogg"
            zy "他肯定会想来看看。"
    return


## ================= E1 新地点：桶之贤者 / 改装店 / 玩具店 / 404 ERROR / 音像店 / 喵吉长官 / 停车场 =================

label nicole_date_sage_1:
    show nicole serious at stand
    with dissolve
    "后巷的大铁桶前面摆着半箱旧零件。妮可蹲在地上，把一枚磨平了齿的铁齿轮往桶口举。"
    voice "audio/voice/nicole/n217.ogg"
    n "贤者先生，这可是白祇重工早期试验机上的配件，绝版！"
    "铁桶里传来一声闷响，像是谁在里头敲了两下铁皮。"
    voice "audio/voice/nicole/n218.ogg"
    n "什么叫连铁皮的档次都够不上？你再掂量掂量分量！"
    show nicole surprised at stand
    voice "audio/voice/nicole/n219.ogg"
    n "店长？你怎么在这儿……嘘，小声点，别拆我台！"
    z "这齿轮背面，印着我店里那台旧电扇的型号。"
    show nicole smug at stand
    voice "audio/voice/nicole/n220.ogg"
    n "那台电扇早就不转了。零件放着也是放着。"
    "桶盖底下的缝里滚出一枚亮晶晶的铜机芯，又被一只戴手套的手飞快收了回去。"
    menu:
        "从拎着的纸袋里翻出块拆下来的老式录像机解码板，添进箱子里。":
            $ gain("nicole", aff=DATE_GAIN["good"])
            $ date_memo["nicole_sage"] = "chip"
            show nicole happy at stand
            "桶盖掀开一条缝，一只手把纸箱拖进去，很快递出了一盒未拆封的精密扳手。"
            voice "audio/voice/nicole/n221.ogg"
            n "我就说成色够格！这算店长入股，回头利润三七分……不，二八，我八你二。"
            z "那套扳手原价还不够这块解码板的一半。"
            show nicole shy at stand
            voice "audio/voice/nicole/n222.ogg"
            n "先赊着！下次有好货肯定先紧着你。"
            "她把扳手往帆布包里一塞，拉链拉到一半卡住了，又使劲拽了两下。"
        "「跟铁桶讲道理不如打个友情价，把旁边那捆电线一块添上。」":
            $ gain("nicole", aff=DATE_GAIN["ok"])
            $ date_memo["nicole_sage"] = "wire"
            show nicole smug at stand
            voice "audio/voice/nicole/n223.ogg"
            n "算你识货。贤者先生，这捆铜线算我友情价搭头，换个实用点的！"
            "桶里安静了两秒，慢吞吞递出来一沓扎得整整齐齐的防滑垫片。"
            show nicole angry at stand
            voice "audio/voice/nicole/n224.ogg"
            n "垫片？我拿一箱铁换一摞橡胶圈？"
            z "至少车轮明天不会打滑。"
            "妮可鼓着嘴把垫片拍进我手里，抬脚踢了踢门口的空纸箱。"
    return

label nicole_date_sage_2:
    show nicole serious at stand
    with dissolve
    "街口拉了警戒线，后巷里比平常更暗。妮可背靠着大铁桶的阴影，正低头把帆布包的拉链拉到底。"
    if date_memo.get("nicole_sage") == "chip":
        voice "audio/voice/nicole/n225.ogg"
        n "上次换的那盒精密扳手派上用场了，安比昨晚拆封口全靠它。"
        z "解码板没白垫。"
    elif date_memo.get("nicole_sage") == "wire":
        voice "audio/voice/nicole/n226.ogg"
        n "上次那些橡胶垫片我塞进鞋底和工具箱了，走湿路还真防滑。"
        z "总比空手回来强。"
    voice "audio/voice/nicole/n227.ogg"
    n "治安局把大路堵死了，今天这桶边连个路过的人影都没有。"
    "铁桶里传来一声轻咳，桶沿上摆着两卷灰扑扑的绝缘胶带。"
    menu:
        "从包里摸出一张录像店的旧会员登记单，折好塞给她当通行借口。":
            $ gain("nicole", aff=DATE_GAIN["good"])
            show nicole surprised at stand
            voice "audio/voice/nicole/n228.ogg"
            n "让我拿借录像带的单子去应付查证件的巡警？"
            z "上面盖着街区商户章，比你包里那堆欠条管用。"
            show nicole smug at stand
            voice "audio/voice/nicole/n229.ogg"
            n "行吧，算我欠录像店一次公关费。"
            "她把单子折成方块塞进外衣兜，把斜挎包往肩上一甩，贴着墙根往巷口走。"
        "「昨晚的委托还顺利吗？封街之后不好绕吧。」":
            $ gain("nicole", aff=DATE_GAIN["ok"], trust=3)
            show nicole idle at stand
            "妮可朝巷口瞥了一眼，把声音压低了半截。"
            voice "audio/voice/nicole/n230.ogg"
            n "车进不去，我跟安比踩着排水沟的盖板绕过去的，鞋子全湿透了。"
            z "冒牌货把巡逻全引到主街了，最近几天都得挑没灯的路走。"
            show nicole serious at stand
            voice "audio/voice/nicole/n231.ogg"
            n "放心，单子没黄，丁尼一分没少。今晚十点记得上线。"
            "她伸手在铁桶盖上叩了两下，把袖口蹭到的墙灰拍干净。"
    return

label nicole_date_garage_1:
    show nicole angry at stand
    with dissolve
    "改装店的水泥地上黑一块亮一块，全是没擦干的机油。狡兔屋那辆车停在举升机旁边，后保险杠歪了一截。"
    voice "audio/voice/nicole/n232.ogg"
    n "换个减震垫片就要两百八？上个月老主顾还打八折呢！"
    "修车师傅在里间敲敲打打，头也没回。妮可捏着油腻腻的工单，鞋尖差点踩进旁边的废油盆。"
    z "再往前迈半步，你这双鞋的洗护费就够买两个垫片了。"
    show nicole surprised at stand
    voice "audio/voice/nicole/n233.ogg"
    n "哎！"
    "她往后跳了一步，手里的工单差点拍在我脸上。"
    z "你昨天不是刚说狡兔屋这个月账面宽裕？"
    show nicole idle at stand
    voice "audio/voice/nicole/n234.ogg"
    n "那是昨天！今天油价涨了行不行！"
    menu:
        "抓起架子上的抹布擦掉她鞋跟的油点，再去柜台把垫片零头结了。":
            $ gain("nicole", aff=DATE_GAIN["good"])
            $ date_memo["nicole_garage"] = "gasket"
            show nicole shy at stand
            voice "audio/voice/nicole/n235.ogg"
            n "谁要你垫钱……才这点零头，我钱包里刚好没带散票而已。"
            z "收据给你，下回从店里的租片费里扣。"
            show nicole happy at stand
            voice "audio/voice/nicole/n236.ogg"
            n "这可是你说的！老客户买十送一别忘了！"
            "她把收据折了两道塞进小包，低头把刚刚蹭脏的鞋跟在干水泥地上碾了两下。"
        "「把防锈漆划掉吧，这车过两天还得擦挂，省一半是一半。」":
            $ gain("nicole", aff=DATE_GAIN["ok"])
            $ date_memo["nicole_garage"] = "paint"
            show nicole serious at stand
            voice "audio/voice/nicole/n237.ogg"
            n "你咒谁呢？我们狡兔屋的驾驶技术一直很稳。"
            "她盯着后保险杠上那道新鲜的擦痕看了三秒，还是拿笔把最后一行划掉了。"
            show nicole smug at stand
            voice "audio/voice/nicole/n238.ogg"
            n "行，省下的钱晚上请大伙儿加个汉堡。"
            "她把圆珠笔甩回柜台的小铁盒里，工单上多了一道重重的黑杠。"
    return

label nicole_date_garage_2:
    show nicole serious at stand
    with dissolve
    "改装店门口堆着两只新换下来的消音器，机油味混着外头飘进来的雨气。妮可站在车尾，拿着块干抹布擦车牌上的泥点。"
    if date_memo.get("nicole_garage") == "gasket":
        voice "audio/voice/nicole/n239.ogg"
        n "上次换的垫片挺结实，这几天走烂路也没散架。"
        z "账还记着就行。"
    elif date_memo.get("nicole_garage") == "paint":
        voice "audio/voice/nicole/n240.ogg"
        n "上次省了防锈漆，今天刚过水洼，车尾听着就跟铁皮桶似的。"
        z "好歹能省出两个汉堡。"
    voice "audio/voice/nicole/n241.ogg"
    n "最近街口逢车必查，排气声音响一点都要被拦下来看证件。"
    "我踢开脚边滚过来的一颗螺母，靠在了工具架边。"
    menu:
        "拿过她手里的抹布，把后车窗边蹭上的泥灰一块擦干净。":
            $ gain("nicole", aff=DATE_GAIN["good"])
            show nicole surprised at stand
            voice "audio/voice/nicole/n242.ogg"
            n "喂，我擦得不够亮吗？"
            z "左角留了一块手印，巡警拿手电筒一照全看见。"
            show nicole happy at stand
            voice "audio/voice/nicole/n243.ogg"
            n "行吧，还是店长眼睛尖。"
            "我把沾满黑灰的抹布丢进门边的铁桶里，金属盖哐当合上。"
        "「昨晚走夜路接单，车没被盘查吧？」":
            $ gain("nicole", aff=DATE_GAIN["ok"], trust=3)
            show nicole idle at stand
            "妮可把抹布搭回保险杠上，往卷帘门外面看了一眼。"
            voice "audio/voice/nicole/n244.ogg"
            n "绕着旧仓库的岔道贴边走的，大灯都没敢开，差点擦着巡逻车尾灯过去。"
            z "这两天冒牌货把风声闹得太紧，路线图我晚上再重新校一遍。"
            show nicole smug at stand
            voice "audio/voice/nicole/n245.ogg"
            n "那你可得盯紧点，别让法厄同的金字招牌砸在我们手里。"
            "她拉开副驾车门，把刚才登记过的行车本啪地拍进手套箱。"
    return

label ellen_date_toys_1:
    show ellen idle at stand
    with dissolve
    "玩具店门口摆着一排扭蛋机，玻璃罩里堆满塑料胶囊。艾莲靠在货架边，嘴里叼着一根草莓棒棒糖，尾巴垂在脚后跟旁边。"
    z "维多利亚家政也接代购玩具的活？"
    voice "audio/voice/ellen/e220.ogg"
    el "不是。"
    "她抬起下巴，指了指最顶层货架上那只圆鼓鼓的鲨鱼毛绒玩偶。"
    voice "audio/voice/ellen/e221.ogg"
    el "刚出完外勤。懒得走回家。歇五分钟。"
    "她的尾巴尖轻轻扫过最底层的盲盒纸箱，箱角被蹭得往里凹了一点。"
    menu:
        "伸手把高架上那只鲨鱼玩偶拿下来，塞进她空着的那只手里。":
            $ gain("ellen", aff=DATE_GAIN["good"])
            $ date_memo["ellen_toys"] = "plush"
            show ellen happy at stand
            voice "audio/voice/ellen/e222.ogg"
            el "省得垫脚了。谢了。"
            "她把玩偶翻过来捏了捏肚皮，从围裙口袋里摸出两颗草莓硬糖放到我掌心。"
            z "收你一只玩偶的服务费？"
            voice "audio/voice/ellen/e223.ogg"
            el "封口费。别说我在偷懒。"
            "她咬碎嘴里的糖块，把剩下的塑料棒扔进了门口的垃圾桶。"
        "「正好店里有新品模型折价，要帮你看看吗？」":
            $ gain("ellen", aff=DATE_GAIN["ok"])
            $ date_memo["ellen_toys"] = "gacha"
            show ellen annoyed at stand
            voice "audio/voice/ellen/e224.ogg"
            el "麻烦。而且要自己拼。"
            "她从兜里摸出一枚硬币投进扭蛋机，拧了一圈，掉出来个红色的塑料小盖子。"
            show ellen idle at stand
            voice "audio/voice/ellen/e225.ogg"
            el "算了。颜色还行。"
            "她把那颗没拆封的扭蛋塞进衣兜，衣兜立刻鼓起一个小包。"
        "「左边第三盒最重。封口的胶带，和以太补给箱是一种缠法。」" if not knows("ellen"):
            $ gain("ellen", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show ellen surprised at stand
            "艾莲的尾巴停在半空，嚼糖的动作也停了。"
            voice "audio/voice/ellen/e226.ogg"
            el "……以太补给箱？你怎么知道封口在哪边？"
            z "店里刚进过两盘空洞救援的纪录片，开头五分钟全在拍装箱。"
            show ellen serious at stand
            voice "audio/voice/ellen/e227.ogg"
            el "行吧。那帮我拿左边第三盒。"
            "她把整盒盲盒抱在怀里，转身去柜台结账。"
    return

label ellen_date_toys_2:
    show ellen annoyed at stand
    with dissolve
    "巷子口拉起了一道黄黑警戒带，路过的行人都在排队翻证件。艾莲站在玩具店屋檐底下，把头低进衣领里打了个哈欠。"
    if date_memo.get("ellen_toys") == "plush":
        voice "audio/voice/ellen/e228.ogg"
        el "上次那只鲨鱼，我放床头了。比硬枕头好垫。"
        z "这算什么新用途。"
    elif date_memo.get("ellen_toys") == "gacha":
        voice "audio/voice/ellen/e229.ogg"
        el "上次那个红扭蛋，被家政的同事拿去当钥匙扣了。"
        z "还挺物尽其用。"
    voice "audio/voice/ellen/e230.ogg"
    el "街口封了三条道。多绕了二十分钟。不算加班费。"
    "她手里攥着一根只剩一半的草莓棒棒糖，尾巴啪地拍了下玻璃橱窗。"
    menu:
        "「从店后门的小窄道穿过去，能少走两个查证件的路口。」":
            $ gain("ellen", aff=DATE_GAIN["good"])
            show ellen happy at stand
            voice "audio/voice/ellen/e231.ogg"
            el "早说啊。带路。"
            "她把刚买的小零件袋提起来，把糖纸折成细条夹在指缝里。"
            z "省下来的二十分钟算谁的？"
            voice "audio/voice/ellen/e232.ogg"
            el "算我补觉的。"
            "她单手提着塑料袋跟进后巷，尾巴贴着墙根一晃一晃。"
        "「买完东西把收据放我这儿，治安局盘查就说帮录像店带盘。」":
            $ gain("ellen", aff=DATE_GAIN["ok"], trust=2)
            show ellen smug at stand
            voice "audio/voice/ellen/e233.ogg"
            el "……你这借口，挺熟练。"
            z "街坊互助，省得女仆小姐再被耽误二十分钟。"
            voice "audio/voice/ellen/e234.ogg"
            el "记账上。下次带糖还你。"
            "她从兜里抽出一张皱巴巴的店面小票，对折塞进围裙口袋。"
        "「橱窗里那台遥控模型跑不动了，封街车的扫描仪频段和空洞中继器撞了。」" if not knows("ellen"):
            $ gain("ellen", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show ellen surprised at stand
            "艾莲停住脚步，把半截棒棒糖拿下来，尾巴尖往上一翘。"
            voice "audio/voice/ellen/e235.ogg"
            el "……封街车和空洞中继器？你连这个频道都听得出来？"
            z "隔壁改装店老板今天早上一通骂，说他修的机器全串台了。"
            show ellen serious at stand
            voice "audio/voice/ellen/e236.ogg"
            el "哦。那离远点走，太吵。"
            "她重新把棒棒糖塞回嘴里，踩着地砖缝往路边走。"
    return

label anbi_date_err404_1:
    show anbi serious at stand
    with dissolve
    "404 ERROR 白天没开主灯，舞台上几个乐手正在试音，低音炮震得墙角的啤酒箱嗡嗡响。安比站在门口的立柱旁边，手里捧着一只牛皮纸汉堡袋。"
    z "白天也来这儿买午饭？"
    voice "audio/voice/anbi/a193.ogg"
    ab "路过。这里有冷气。"
    "舞台上的吉他突然拉出一声刺耳的啸叫，台上的贝斯手赶紧蹲下去拔线。安比站着没动，低头咬了一口汉堡。"
    voice "audio/voice/anbi/a194.ogg"
    ab "跟星徽骑士第四集反派基地自爆前的音效一模一样。只是那次炸了三分钟。"
    z "你还能听出时长。"
    voice "audio/voice/anbi/a195.ogg"
    ab "嗯。我在心里倒数了。"
    menu:
        "从包里摸出一副闲置的防噪耳塞递给她，靠在旁边等排练歇一轮。":
            $ gain("anbi", aff=DATE_GAIN["good"])
            $ date_memo["anbi_404"] = "earplugs"
            show anbi happy at stand
            voice "audio/voice/anbi/a196.ogg"
            ab "谢谢。刚好多了一个鼓手的杂音。"
            "她把耳塞捏扁塞进左耳，右耳留着听台上调音，又从纸袋里抽出一根薯条递过来。"
            z "怎么只塞一边？"
            voice "audio/voice/anbi/a197.ogg"
            ab "另一边要防备贝斯手突然敲错拍。像防御演习。"
            "她说完把牛皮纸袋口往下卷了两道，双手端平在胸前。"
        "「觉得刚才那段排练怎么样？」":
            $ gain("anbi", aff=DATE_GAIN["ok"])
            $ date_memo["anbi_404"] = "tempo"
            show anbi idle at stand
            voice "audio/voice/anbi/a198.ogg"
            ab "鼓手快了零点三秒。主唱抢拍。"
            z "你这耳朵拿来听排练太浪费了。"
            show anbi smug at stand
            voice "audio/voice/anbi/a199.ogg"
            ab "不算浪费。汉堡套餐今天打八折，听完正好消化。"
            "台上的吉他手又重新拨响了前奏，安比脚尖跟着地面上的胶带边线点了一下。"
    return

label anbi_date_err404_2:
    show anbi idle at stand
    with dissolve
    "街口巡逻车经过时，404 ERROR 的卷帘门放了一半下来。屋里只留着一盏排练灯，台上的乐手把音箱音量拧得很低。"
    if date_memo.get("anbi_404") == "earplugs":
        voice "audio/voice/anbi/a200.ogg"
        ab "上次的耳塞我带着。今天用不上，很安静。"
        z "这回总算能安稳吃完午饭了。"
    elif date_memo.get("anbi_404") == "tempo":
        voice "audio/voice/anbi/a201.ogg"
        ab "鼓手今天没抢拍。大概是外面查得太严，不敢敲太快。"
        z "这倒算治安局的意外贡献。"
    "我挨着吧台边坐下，把门口漏进来的风挡了一半。"
    voice "audio/voice/anbi/a202.ogg"
    ab "外面的路封了两条。我绕路多走了四百步。"
    menu:
        "拧开刚从吧台冰柜拿的两瓶苏打水，推了一瓶到她手边。":
            $ gain("anbi", aff=DATE_GAIN["good"])
            show anbi happy at stand
            voice "audio/voice/anbi/a203.ogg"
            ab "冒泡的。谢谢。"
            "她单手撬开瓶盖，盯着瓶口升起来的气泡看了两秒，才喝了一口。"
            z "在观察什么？"
            voice "audio/voice/anbi/a204.ogg"
            ab "看它会不会像汽水广告里那样喷出来。没有。"
            "她把瓶盖正正地扣回瓶口边缘，摆在汉堡袋旁边。"
        "「昨晚接夜单没被外头的巡警撞上吧？」":
            $ gain("anbi", aff=DATE_GAIN["ok"], trust=3)
            show anbi serious at stand
            "安比转过脸看了看半落的卷帘门，声音压轻了一点。"
            voice "audio/voice/anbi/a205.ogg"
            ab "没有。按你标的暗道走，比巡逻换班早了两分钟。"
            z "冒牌货最近动静大，这几晚信号不稳。不对劲就撤。"
            voice "audio/voice/anbi/a206.ogg"
            ab "嗯。记下了。星徽骑士撤退前也会先关指示灯。"
            "她从兜里摸出通讯器检查了一遍电量，屏幕暗下去之后才塞回衣袋。"
    return

label anbi_date_records_1:
    show anbi idle at stand
    with dissolve
    "音像店就在录像店隔壁，两家店招牌挨着招牌。我抱着一摞送错门牌的空盒过来还，正好看见安比站在试听架前，脑袋上罩着一只大号监听耳机。"
    "她手里捏着一张黑胶唱片封套，上面印着老式警匪片的标题。"
    z "怎么跑这儿来借片了，我店里就有同款录像带。"
    show anbi surprised at stand
    "安比摘下一边耳罩，声音放得很平。"
    voice "audio/voice/anbi/a207.ogg"
    ab "这里是纯原声带。没有主角喊必杀技的声音。适合睡前听。"
    z "睡前听枪战配乐？"
    voice "audio/voice/anbi/a208.ogg"
    ab "对。节奏稳，像下雨。"
    menu:
        "接过她摘下来的那半边耳机戴上，陪她站着听完这一轨。":
            $ gain("anbi", aff=DATE_GAIN["good"])
            $ date_memo["anbi_records"] = "track"
            show anbi happy at stand
            "耳机里传出一阵单调的鼓点和萨克斯，背景还夹着点黑胶的炒豆声。"
            voice "audio/voice/anbi/a209.ogg"
            ab "第三十四秒有汽车刹车。注意听。"
            z "……听出来了，确实有点催眠。"
            voice "audio/voice/anbi/a210.ogg"
            ab "明天去你店里租这部的录像带。对比一下音画。"
            "她把耳罩推正，在试听台边记下了货架编号。"
        "「刚才看见你在看旁边的音响，真打算买回去放宿舍？」":
            $ gain("anbi", aff=DATE_GAIN["ok"])
            $ date_memo["anbi_records"] = "budget"
            show anbi serious at stand
            voice "audio/voice/anbi/a211.ogg"
            ab "在算账。这台音响等于四十二个双层汉堡。"
            z "妮可知道你拿这个换算，肯定直接扣你下个月零花。"
            show anbi sad at stand
            voice "audio/voice/anbi/a212.ogg"
            ab "……算了。四十二个太多了。"
            "她把唱片稳稳插回金属架，手掌在木质音响顶上贴了一下就收了回来。"
    return

label anbi_date_records_2:
    show anbi idle at stand
    with dissolve
    "街面上隔几十分钟就有巡警走过，隔壁音像店里倒清净。安比靠在试听台角落，耳机挂在脖子上，面前的玻璃台上摆着两张挑出来的旧碟。"
    if date_memo.get("anbi_records") == "track":
        voice "audio/voice/anbi/a213.ogg"
        ab "上次租的那盘带子我看完了。主角喊完名字才开枪，破绽太大。"
        z "电影不喊两句台词，观众会嫌不够爽。"
    elif date_memo.get("anbi_records") == "budget":
        voice "audio/voice/anbi/a214.ogg"
        ab "音响没买。省下来的预算保住了这个星期的汉堡。"
        z "这笔账算得比妮可还稳。"
    "窗外闪过两道警用摩托的车灯，屋里的黑胶唱片转了一圈又落回槽里。"
    menu:
        "拖过旁边两把折叠凳，指指角落那排清仓碟片，跟她一块坐着躲会清静。":
            $ gain("anbi", aff=DATE_GAIN["good"])
            show anbi happy at stand
            voice "audio/voice/anbi/a215.ogg"
            ab "这排五折。我挑了三张配乐。"
            z "我借机挑两盘冷门片，回去给店里补架。"
            "她把一张封面褪色的碟片推到我面前的台面上。"
            voice "audio/voice/anbi/a216.ogg"
            ab "这张封面上印着老式磁带，跟你柜台后面那排一样。"
            "我接过来一看，唱片封套的一角还粘着一张发黄的折价贴纸。"
        "「昨晚外面盘查得这么紧，夜里的委托没撞上麻烦吧？」":
            $ gain("anbi", aff=DATE_GAIN["ok"], trust=3)
            show anbi serious at stand
            "安比把脖子上的耳机往里拨了半寸，看了一眼门外的人行道。"
            voice "audio/voice/anbi/a217.ogg"
            ab "避开了。我们在信号盲区前停了十分钟，等他们收队。"
            z "辛苦了。冒牌货这几天到处留尾巴，这周别接太深的单。"
            voice "audio/voice/anbi/a218.ogg"
            ab "明白。有需要随时叫我。比巡警好使。"
            "她把玻璃台上的两张碟片整齐叠起，压在了台面的防滑垫下。"
    return

label zhuyuan_date_meowchief_1:
    show zhuyuan serious at stand
    with dissolve
    "喵吉长官的立像前面刚散开一群放学的小孩。底座旁边的拍照指示牌被撞歪了一点，台阶上还粘着半张没撕干净的糖纸。"
    "朱鸢半蹲在底座前面，一边拿湿巾擦糖纸，一边往手里的记事本上写着什么。"
    z "给吉祥物擦底座也算治安局执勤范围？"
    show zhuyuan surprised at stand
    voice "audio/voice/zhuyuan/z235.ogg"
    zy "店长？呃，不算正式出勤，但底座上有糖渍容易招蚂蚁，小孩子拍照踩到会滑倒。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z236.ogg"
    zy "我爸说，他当年在街角站岗，最怕地上有这种黏糊糊的东西。"
    menu:
        "把歪掉的拍照提示牌扶正，帮她把底座缝里卡着的落叶也一块清理干净。":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            $ date_memo["zy_cat"] = "clean"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z237.ogg"
            zy "谢谢！这样看起来精神多了。"
            "她退后两步端详了一下白猫立像，又低头在记事本上画了个勾。"
            z "你爸现在腿脚还方便出门散步吗？"
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z238.ogg"
            zy "阴天还是会酸。我多拍几张六分街的照片发给他，省得他闲不住往外跑。"
            "她把湿巾包封好口放回口袋，举起手机对着喵吉长官按了一下快门。"
        "「治安局也给喵吉长官配巡逻日志？」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"])
            $ date_memo["zy_cat"] = "log"
            show zhuyuan smug at stand
            voice "audio/voice/zhuyuan/z239.ogg"
            zy "这是设施维护备忘！不过前天真有个小朋友拿零花钱塞在长官底座下，说是交罚款。"
            z "那你给开收据了吗？"
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z240.ogg"
            zy "……我买了两根棒棒糖换回来的，还在本子上记了一笔。"
            "她合上记事本，把别在封皮上的圆珠笔转正了方向。"
        "「底座缝里卡着半截高强度牵引绳，是绳匠常用的那种。」" if not knows("zhuyuan"):
            $ gain("zhuyuan", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z241.ogg"
            zy "绳匠用的牵引绳？店长怎么只看半截线头就能认出来？"
            z "上次店里进的器材纪录片里有特写，镜头拉得特别近，想不记住都难。"
            "朱鸢停下笔尖，把那半截断绳夹进证物小袋子里。"
            voice "audio/voice/zhuyuan/z242.ogg"
            zy "……原来如此。不过这附近以后我还是会多留意一下。"
            "她拉上证物袋的密封条，捏了两次确认卡紧。"
    return

label zhuyuan_date_meowchief_2:
    show zhuyuan idle at stand
    with dissolve
    "喵吉长官旁边的空地上拉起了临时检查线，平时围在周围拍照的小孩今天一个都没见着。朱鸢站在立像侧面，正拿着文件夹核对路人的通行登记。"
    if date_memo.get("zy_cat") == "clean":
        voice "audio/voice/zhuyuan/z243.ogg"
        zy "上次那张照片，我发给我爸了。他夸六分街干净。"
        voice "audio/voice/zhuyuan/z244.ogg"
        zy "这周一封街，他又天天打电话来问。"
        z "这几天加班还没倒过来？"
    elif date_memo.get("zy_cat") == "log":
        voice "audio/voice/zhuyuan/z245.ogg"
        zy "上次那本备忘录用完了。新本子里写的全是封控清单。"
        z "你几天没睡了？"
    voice "audio/voice/zhuyuan/z246.ogg"
    zy "冒牌法厄同的黑单越闹越大。上面下了命令，清查外围。"
    voice "audio/voice/zhuyuan/z247.ogg"
    zy "我这几天，没正经休息过。"
    "她抬手揉了揉脖子，夹在腋下的铁夹板差点往下滑。"
    menu:
        "去街角便利店买两瓶热麦茶，拧松了一瓶盖子递到她手边。":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z248.ogg"
            zy "不用……治安局执勤期间不该收市民的东西。"
            z "便利店买一送一，第二瓶放着也凉了。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z249.ogg"
            zy "那我按原价转你一半！谢谢店长。"
            "她双手捧着温热的塑料瓶，仰头喝了一小口。"
        "「需要店里配合提供这几天门口的监控录像吗？」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"], trust=2)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z250.ogg"
            zy "真的可以吗？街口的几个探头昨天刚好检修，我们正缺那段路面的经过时间。"
            z "店门口的监控一直开着，晚上我拷一份给你送到治安局窗口。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z251.ogg"
            zy "太帮大忙了！等这阵忙完，我去你店里多租几盘新片捧场。"
            "她翻开文件夹记下录像店的门牌号，纸角在风里哗啦翻过一页。"
        "「只封正街抓不住人的，真跑单的走空洞内环传信，根本不走地面路口。」" if not knows("zhuyuan"):
            $ gain("zhuyuan", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z252.ogg"
            zy "空洞内环传信？这个推论连我们技术组昨天开会才刚提出来。"
            z "我瞎猜的。看你们查的全是地面卡车，警匪片里不都喜欢演地下或者暗线吗。"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z253.ogg"
            zy "……店长，你这观察力不去当顾问真可惜。"
            "她收起文件夹，往喵吉长官背后的巷口方向多看了两眼。"
    return

label zhuyuan_date_parking_1:
    show zhuyuan idle at stand
    with dissolve
    "街尾的停车场空空荡荡，只有最里头停着一辆治安局的巡逻车。朱鸢坐在打开的后备箱边缘，腿上摊着记事本，旁边放着一只打开的便当盒。"
    z "这儿离主街这么远，专门开车过来躲着吃饭？"
    show zhuyuan surprised at stand
    voice "audio/voice/zhuyuan/z254.ogg"
    zy "店长！主街那边车位全占满了，我刚整理完上午的巡逻记录，趁空吃两口。"
    "她急忙把记事本合上按住，差点把放在旁边的筷子碰掉。"
    z "放心，我不看你们的内部工作记录。"
    menu:
        "接过她脚边滑出来的一箱塑料路障，帮她搬进后备箱角落卡稳。":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            $ date_memo["zy_parking"] = "cones"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z255.ogg"
            zy "哎，这箱子挺沉的！谢谢帮忙。"
            "她站起身挪出地方，把装满路障的箱子往里推实，卡在挡板后面。"
            z "我看你车里比我店里仓库还满。"
            voice "audio/voice/zhuyuan/z256.ogg"
            zy "备着总没错，真遇到突发情况才不手忙脚乱。"
            "她拍掉手掌上的灰，把后备箱盖拉下来咔嗒一声合严。"
        "「刚才看见你袋子里露出半个录像带盒，午休还在追警匪片？」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"])
            $ date_memo["zy_parking"] = "movie"
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z257.ogg"
            zy "那是我周末才看的！上午塞进包里忘了拿出来。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z258.ogg"
            zy "不过这部的追车戏拍得特别扎实，转弯时候的甩尾镜头，比上回那部老片稳多了。"
            z "看出来了，你比写报告的时候精神多了。"
            "朱鸢没接话，伸手把露在帆布袋外面的录像带盒子往里塞严了。"
        "「你车后轮上方装的车载以太屏蔽器，下雨天走积水路段不嫌容易短路吗？」" if not knows("zhuyuan"):
            $ gain("zhuyuan", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z259.ogg"
            zy "……你怎么一眼就认出那是车载以太屏蔽器？"
            z "街尾改装店常给你们修车，上回我去买插线板，听修车师傅跟徒弟指着底盘讲了半天。"
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z260.ogg"
            zy "是吗。那下次我提醒后勤部门多套一层防水壳。"
            "她蹲下身盯着右后轮上方看了两眼，伸手在记事本背面添了一行字。"
    return

label zhuyuan_date_parking_2:
    show zhuyuan serious at stand
    with dissolve
    "空旷的停车场里今天多停了两辆警车，墙根底下还码着一排铁马护栏。朱鸢靠在驾驶座车门边，低头翻着一沓查验登记表。"
    if date_memo.get("zy_parking") == "cones":
        voice "audio/voice/zhuyuan/z261.ogg"
        zy "上次一起搬进后备箱的那箱路障，今天全摆到六分街街口去了。"
        z "这周全街戒严，备再多估计也不够用。"
    elif date_memo.get("zy_parking") == "movie":
        voice "audio/voice/zhuyuan/z262.ogg"
        zy "上次带在包里那盘警匪片，到现在还没拆开看。每天回家倒头就睡。"
        z "店里随时给你留着档期，不用急。"
    voice "audio/voice/zhuyuan/z263.ogg"
    zy "冒牌货的黑单越滚越大。能抽调的人手，局里全压上来了。"
    "她把登记表夹回文件夹，手指在文件夹边缘敲了两下，像是在提神。"
    menu:
        "「外头风大，进车里靠十分钟再写吧，这角落又没别人。」":
            $ gain("zhuyuan", aff=DATE_GAIN["good"])
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z264.ogg"
            zy "值班期间坐进车里休息不太合规矩……就五分钟。"
            "她拉开驾驶座车门侧身坐上去，脚还留在车门外面的水泥地上。"
            z "这样算不算一半执勤、一半休息？"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z265.ogg"
            zy "算特例。下不为例。"
            "她把警帽摘下来放在副驾座位上，整个人往椅背里靠了一寸。"
        "「这几天加班太晚的话，归还录像带可以先放门口信箱，不用专门绕过来。」":
            $ gain("zhuyuan", aff=DATE_GAIN["ok"], trust=2)
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z266.ogg"
            zy "那怎么行，万一刮风下雨把带子淋坏了怎么办。"
            z "信箱加了防雨罩，我也每天夜里收摊顺便清一次。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z267.ogg"
            zy "好，那我记下来。等这次案子结了，还片的时候我把滞纳金一并补齐。"
            "她从兜里抽出圆珠笔，在登记表背面的空白边角写了个时间。"
        "「听说那片出事的空洞以太浓度陡升，普通绳网终端根本撑不过三分钟。」" if not knows("zhuyuan"):
            $ gain("zhuyuan", aff=DATE_GAIN["slip"])
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z268.ogg"
            zy "三分钟？这份以太读数报告昨晚才封存进档案室，店长从哪儿听来的？"
            z "早上买豆浆的时候，听见路边两个小巡警急匆匆讨论，嘴快说漏的。"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z269.ogg"
            zy "……回头我得去整顿一下执勤纪律。谢谢提醒。"
            "她把文件夹啪地拍合，转身拉开了巡逻车的车门。"
    return
