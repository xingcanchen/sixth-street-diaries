## 第 2 周：冒牌法厄同接走维多利亚家政的委托 → 艾莲被丢在空洞里
## main_w2（周二夜，强制）、settle_w2、朱鸢心动 1/2、妮可/艾莲/安比心动 2
## 草稿 v2（2026-12-03，按 docs/writing_style.md 去 AI 味重写），未配音；定稿后再插 voice（下一个编号 n57 / e53 / a52 / z26 / l17）

default w2_done = False          # 第 2 周主线看过了（艾莲心动 2 要等它）
default fake_ear_seen = False    # 发现冒牌货的邦布左耳是橙色的

transform left_pos:
    xalign 0.22
    yanchor 1.0 ypos 880

transform right_pos:
    xalign 0.78
    yanchor 1.0 ypos 880


## ---------- 第 2 周主线（周二夜，强制）：「你在哪」----------

label main_w2:
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "第 2 周　周二。晚上十一点。"
    "卷帘门拉到一半，终端响了。绳网私信，发信人是艾莲。"
    "　『艾莲：你在哪。』"
    "　『艾莲：你说在这里等我。』"
    "我今晚一单都没接。"
    show ling surprised at stand
    with dissolve
    voice "audio/voice/ling/l17.ogg"
    l "哥！维多利亚家政下午发了一单，接单人写的是『法厄同』！"
    voice "audio/voice/ling/l18.ogg"
    l "就是那个冒牌号。接了单，把人带进去，然后下线了。"
    z "艾莲还在里面。"
    show ling serious at stand
    voice "audio/voice/ling/l19.ogg"
    l "定位出来了。零号空洞外围，旧货运站。离出口不远，可那一片的以骸上礼拜刚换了窝。"
    voice "audio/voice/ling/l20.ogg"
    l "她一个人撑不了多久的。"
    "我把伊埃斯从充电座上拔下来。它还没醒透，耳朵一边高一边低。"
    hide ling with dissolve
    stop music fadeout 1.0
    scene bg hollow
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.0
    "空洞里信号很差，伊埃斯的画面一卡一卡的。"
    "翻到第七格电视，看见她了。"
    show ellen sad at stand
    with dissolve
    "艾莲靠在一堆倒掉的货箱后面，剪刀横在腿上。裙摆撕了道口子，尾巴拖在地上，一动不动。"
    show eous idle at eous_side
    with dissolve
    e "嗯呐……！"
    show ellen surprised at hop
    voice "audio/voice/ellen/e53.ogg"
    el "邦布。"
    show ellen annoyed at stand
    voice "audio/voice/ellen/e54.ogg"
    el "你回来了？刚才跑哪去了。"
    "她瞪着伊埃斯，瞪到一半，停了。"
    show ellen serious at stand
    voice "audio/voice/ellen/e55.ogg"
    el "……不对。"
    voice "audio/voice/ellen/e56.ogg"
    el "刚才那只，左边耳朵是橙色的。你两只都是白的。"
    voice "audio/voice/ellen/e57.ogg"
    el "你们不是同一只？"
    show eous confused at eous_side
    e "嗯呐？"
    "法厄同从来不用自己的声音说话。我能做的，只有让伊埃斯掉头，往出口那边挪。"
    e "嗯呐，嗯呐。"
    voice "audio/voice/ellen/e58.ogg"
    el "跟你走是吧。"
    show ellen idle at stand
    voice "audio/voice/ellen/e59.ogg"
    el "行。我相信你。"
    hide ellen
    hide eous
    with dissolve
    "这条路我闭着眼都能走：绕开新窝，跳过塌掉的站台，第十二格拐进维修通道。"
    "艾莲一路没吭声。身后只有剪刀尖在地上拖出来的声音，吱——吱——"
    "看见出口的时候，已经过了凌晨一点。"
    stop music fadeout 2.0
    scene bg street
    show textshade zorder 5
    with fade
    show ellen annoyed at stand
    with dissolve
    voice "audio/voice/ellen/e60.ogg"
    el "出来了。"
    voice "audio/voice/ellen/e61.ogg"
    el "东西没拿到。客人家传的怀表，还落在里面。"
    voice "audio/voice/ellen/e62.ogg"
    el "莱卡恩要挨投诉了。维多利亚家政的招牌……"
    show ellen sad at stand
    voice "audio/voice/ellen/e63.ogg"
    el "我白加了三个小时的班。"
    "她低头看伊埃斯，像在等它解释。"
    show eous sad at eous_side
    with dissolve
    e "嗯呢……"
    show ellen serious at stand
    voice "audio/voice/ellen/e64.ogg"
    el "你不是他，对吧。"
    voice "audio/voice/ellen/e65.ogg"
    el "那帮我给真的法厄同带句话。"
    voice "audio/voice/ellen/e66.ogg"
    el "要不是他干的，让他自己来跟我讲清楚。"
    "她把剪刀往肩上一扛，走了。"
    hide ellen with dissolve
    hide eous with dissolve
    scene bg store_night
    show textshade zorder 5
    with fade
    show ling sad at stand
    with dissolve
    voice "audio/voice/ling/l21.ogg"
    l "人出来了就好。"
    voice "audio/voice/ling/l22.ogg"
    l "可是哥，维多利亚家政肯定要把『法厄同』拉黑了。"
    z "拉就拉吧。"
    z "等我把那个冒牌货拎出来，再一家一家上门解释。"
    show ling serious at stand
    voice "audio/voice/ling/l23.ogg"
    l "左耳是橙色的……"
    voice "audio/voice/ling/l24.ogg"
    l "哥，朱鸢警官给你看的那张照片，那只邦布的耳朵什么颜色来着？"
    "那张照片糊成一团，只看得出一个白色的蛋形轮廓。"
    "我一直以为照的是伊埃斯。"
    $ fake_ear_seen = True
    $ w2_done = True
    $ add_exposure(5)
    hide ling with dissolve
    return


## ---------- 第 2 周 周日结算前：「左耳」----------

label settle_w2:
    show ling idle at stand
    with dissolve
    "周日深夜。玲把终端搬上柜台，屏幕上贴满了绳网截图，像警匪片里的线索墙。"
    voice "audio/voice/ling/l25.ogg"
    l "冒牌号这礼拜又接了四单。三单是新手，一单是维多利亚家政。"
    voice "audio/voice/ling/l26.ogg"
    l "四单的委托人全被扔在空洞里，东西全没了。"
    z "人他都放回来了。东西一样没剩。"
    show ling serious at stand
    voice "audio/voice/ling/l27.ogg"
    l "对。而且他要的东西都怪怪的：旧怀表、老录像带、一台坏掉的收音机。"
    voice "audio/voice/ling/l28.ogg"
    l "全是旧文明那会儿的玩意儿。不值钱，但都带以太读数。"
    "她点开一张图。朱鸢那张糊照片的原图，从治安局的公开通报里扒下来的。"
    voice "audio/voice/ling/l29.ogg"
    l "你看左耳。"
    "白色蛋形身子，黑面屏。左耳那一块，橙得扎眼。"
    voice "audio/voice/ling/l30.ogg"
    l "这只是照着伊埃斯改的。连走路时脑袋晃的角度都一样，我对着录像比了二十遍。"
    show ling sad at stand
    voice "audio/voice/ling/l31.ogg"
    l "哥，有人盯你很久了。"
    z "那我也盯回去。"
    show ling happy at hop
    voice "audio/voice/ling/l32.ogg"
    l "哼哼，这才像话。"
    show ling idle at stand
    voice "audio/voice/ling/l33.ogg"
    l "那顺便也盯一下这周的房租哦。"
    hide ling with dissolve
    return


## ---------- 朱鸢 · 心动 1（羁绊 20）：「消失的电梯」----------

label zhuyuan_heart_1:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束，切断通讯之前，朱鸢冒出来一句："
        "　『法厄同，你带路的方式，跟我在查的那个人不太一样。』"
        "第二天傍晚，她穿着便服出现在店门口。"
    else:
        scene bg store
        show textshade zorder 5
        with fade
        "傍晚，风铃响了。进门的人站得笔直，不像来租片的，像来查店的。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    show zhuyuan idle at stand
    with dissolve
    voice "audio/voice/zhuyuan/z26.ogg"
    zy "店长，晚上好。"
    voice "audio/voice/zhuyuan/z27.ogg"
    zy "上次说了有空来租片。我来了。"
    "她今天没穿制服，白衬衫，袖子挽到手肘，看着比在地铁站口小了好几岁。"
    voice "audio/voice/zhuyuan/z28.ogg"
    zy "《消失的电梯》还有吗？"
    z "有。第三排，悬疑区。"
    show zhuyuan happy at stand
    voice "audio/voice/zhuyuan/z29.ogg"
    zy "真的有！"
    "她把录像带翻过来看背面的简介，看完又翻回去看封面。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z30.ogg"
    zy "小时候看到电梯第三次停在十三楼，我爸就进来把录像机关了。"
    voice "audio/voice/zhuyuan/z31.ogg"
    zy "他说小孩子看这个要做噩梦。"
    voice "audio/voice/zhuyuan/z32.ogg"
    zy "结果那天晚上做噩梦的是他。我追着他问了一晚上凶手是谁。"
    z "他怎么说？"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z33.ogg"
    zy "他也不知道。他也没看完。"
    voice "audio/voice/zhuyuan/z34.ogg"
    zy "当了一辈子警察，没看完过一部悬疑片。"

    menu:
        "「那这次你看完，再回去告诉他结局。」":
            $ gain("zhuyuan", aff=5)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z35.ogg"
            zy "告诉他？"
            show zhuyuan happy at hop
            voice "audio/voice/zhuyuan/z36.ogg"
            zy "好主意！他肯定不服气，非要自己再看一遍。"
            voice "audio/voice/zhuyuan/z37.ogg"
            zy "然后看到一半又睡着。"
        "「要不要我先告诉你凶手是谁？」":
            $ gain("zhuyuan", aff=-2)
            show zhuyuan angry at hop
            voice "audio/voice/zhuyuan/z38.ogg"
            zy "不准说！"
            show zhuyuan shy at stand
            voice "audio/voice/zhuyuan/z39.ogg"
            zy "咳。剧透属于妨碍他人观影。不违法，但是非常不道德。"
        "「悬疑片的凶手一般是最不像凶手的那个。」":
            $ gain("zhuyuan", aff=3)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z40.ogg"
            zy "最不像凶手的那个。"
            voice "audio/voice/zhuyuan/z41.ogg"
            zy "办案也一样。看起来越无辜的，越要多查两遍。"
            "她说着抬头看了我一眼。我低头去找收据本。"

    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z42.ogg"
    zy "店长，能问你一件工作上的事吗？"
    voice "audio/voice/zhuyuan/z43.ogg"
    zy "你天天看录像带，糊的画面应该比我们会看。"
    "她从包里抽出一张照片。还是那只糊成一团的邦布。"
    voice "audio/voice/zhuyuan/z44.ogg"
    zy "技术科说这张已经放大不了了。可我总觉得上面有什么东西，我没看出来。"
    z "借我看看。"
    if fake_ear_seen:
        "她没看出来的，是左耳那块橙色。"
        "可一个开录像店的，凭什么认得冒牌邦布长什么样？"
        menu:
            "「左耳和右耳颜色不一样。你看边上的色差。」":
                $ add_exposure(SLIP_EXPOSURE)
                $ gain("zhuyuan", aff=5, trust=3)
                show zhuyuan surprised at hop
                voice "audio/voice/zhuyuan/z45.ogg"
                zy "诶？"
                "她把照片凑到台灯底下，看了足足一分钟。"
                show zhuyuan serious at stand
                voice "audio/voice/zhuyuan/z46.ogg"
                zy "真的。是橙色。"
                voice "audio/voice/zhuyuan/z47.ogg"
                zy "店长，你这双眼睛比我们整个技术科都好使。"
                "她顿了一下，把照片收回包里。"
                voice "audio/voice/zhuyuan/z48.ogg"
                zy "……好使得有点过头了。"
            "「看不出来。抱歉，帮不上。」":
                show zhuyuan sad at stand
                voice "audio/voice/zhuyuan/z49.ogg"
                zy "也是，糊成这样。"
                voice "audio/voice/zhuyuan/z50.ogg"
                zy "打扰了。"
    else:
        "照片上就是一团白。我看了一会儿，摇摇头。"
        z "太糊了。抱歉。"
        show zhuyuan sad at stand
        voice "audio/voice/zhuyuan/z51.ogg"
        zy "嗯，我想也是。"

    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z52.ogg"
    zy "租金多少？"
    z "第一次来，送你。"
    show zhuyuan serious at hop
    voice "audio/voice/zhuyuan/z53.ogg"
    zy "不行。治安局人员不得接受商户馈赠。"
    "她把钱拍在柜台上，拍得我手边的笔都跳了一下。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z54.ogg"
    zy "下次还来。你这家店，跟我小时候去的那家很像，连门口那块地砖都是翘的。"
    hide zhuyuan with dissolve
    "风铃又响了一下。我低头看那块地砖。确实翘着，翘了三年了。"
    return


## ---------- 朱鸢 · 心动 2（羁绊 40）：「不像他」----------

label zhuyuan_heart_2:
    if is_night():
        scene bg metro
        show textshade zorder 5
        with fade
        "委托回来，路过地铁站口。路灯底下有人在等巡逻车。"
    else:
        scene bg metro
        show textshade zorder 5
        with fade
        "中午，地铁站口。朱鸢靠着栏杆啃面包，制服外套搭在胳膊上。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    show zhuyuan idle at stand
    with dissolve
    voice "audio/voice/zhuyuan/z55.ogg"
    zy "店长？这么巧。"
    voice "audio/voice/zhuyuan/z56.ogg"
    zy "《消失的电梯》我看完了。"
    show zhuyuan smug at stand
    voice "audio/voice/zhuyuan/z57.ogg"
    zy "一点都不吓人。凶手就是开电梯的，我看到第三十分钟就猜出来了。"
    z "你爸呢？"
    show zhuyuan happy at stand
    voice "audio/voice/zhuyuan/z58.ogg"
    zy "他说他第十分钟就猜出来了。他在吹牛。"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z59.ogg"
    zy "……店长，你觉得一个人能同时是两个样子吗？"
    voice "audio/voice/zhuyuan/z60.ogg"
    zy "我说的是法厄同。"
    voice "audio/voice/zhuyuan/z61.ogg"
    zy "绳网上的举报说，他收了钱就把人扔在空洞里。医院那三个人，也都说是他。"
    voice "audio/voice/zhuyuan/z62.ogg"
    zy "可我上礼拜翻了他以前的记录。三年，两百多单。他一单都没出过事。"
    voice "audio/voice/zhuyuan/z63.ogg"
    zy "有一单的委托人是个迷路的小孩。他带着那孩子在空洞里走了六个小时。"
    voice "audio/voice/zhuyuan/z64.ogg"
    zy "孩子的妈妈到现在还在绳网上给他留言道谢。"
    show zhuyuan sad at stand
    voice "audio/voice/zhuyuan/z65.ogg"
    zy "这两个人对不上。"

    menu:
        "「也许本来就不是一个人。」":
            $ gain("zhuyuan", aff=4, trust=5)
            show zhuyuan surprised at stand
            voice "audio/voice/zhuyuan/z66.ogg"
            zy "冒名顶替？"
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z67.ogg"
            zy "我想过。可上面不想听，上面只想要一个能抓的人。"
            voice "audio/voice/zhuyuan/z68.ogg"
            zy "『法厄同』这三个字，抓起来最方便。"
        "「人都会变的。」":
            $ gain("zhuyuan", aff=2)
            show zhuyuan sad at stand
            voice "audio/voice/zhuyuan/z69.ogg"
            zy "我爸也这么说。"
            voice "audio/voice/zhuyuan/z70.ogg"
            zy "他说干这行久了就知道，好人变坏，一个晚上就够了。"
            voice "audio/voice/zhuyuan/z71.ogg"
            zy "我不想信这个。"
        "「那个孩子，是在旧商场那一片走丢的吧。」":
            $ add_exposure(SLIP_EXPOSURE)
            $ gain("zhuyuan", aff=5)
            show zhuyuan surprised at hop
            voice "audio/voice/zhuyuan/z72.ogg"
            zy "旧商场？"
            voice "audio/voice/zhuyuan/z73.ogg"
            zy "卷宗上是这么写的。可我刚才没说地点。"
            "完了。"
            z "那事上过报纸。六分街谁不知道。"
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z74.ogg"
            zy "这样啊。也对，报刊亭什么都卖。"
            voice "audio/voice/zhuyuan/z75.ogg"
            zy "那孩子现在挺好的，上小学了。"
            "她点点头，手却在口袋里摸了一下记事本。"

    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z76.ogg"
    zy "谢谢你听我啰嗦这些。"
    voice "audio/voice/zhuyuan/z77.ogg"
    zy "这种话在局里不能说。说了就是『对嫌疑人抱有个人感情』，要写检讨的。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z78.ogg"
    zy "我没有个人感情。我就是想抓对人。"
    "她把最后一口面包塞进嘴里，戴上帽子，帽檐压得很正。"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z79.ogg"
    zy "下次见面我还要问你问题。做好准备，店长。"
    hide zhuyuan with dissolve
    "她挤进站口的人堆里。我在栏杆边站到面包店老板出来收摊。"
    return


## ---------- 妮可 · 心动 2（羁绊 40）：「名誉保卫战」----------

label nicole_heart_2:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束，妮可没回狡兔屋，跟着我进了店，往柜台上一坐。"
    else:
        scene bg newsstand
        show textshade zorder 5
        with fade
        "报刊亭前面，妮可在跟老板砍价。她买的不是报纸，是消息。"
    play music "audio/bgm/comedy.ogg" fadein 1.0
    show nicole angry at stand
    with dissolve
    voice "audio/voice/nicole/n57.ogg"
    n "气死我了！"
    voice "audio/voice/nicole/n58.ogg"
    n "绳网你看了没？那个冒牌货又接单了！这回报价三百丁尼！"
    voice "audio/voice/nicole/n59.ogg"
    n "三百！我都不敢开这个价！他这是砸整个行业的饭碗！"
    z "你气的是这个？"
    show nicole serious at stand
    voice "audio/voice/nicole/n60.ogg"
    n "当然不止！"
    voice "audio/voice/nicole/n61.ogg"
    n "他顶的是你的名字。现在绳网上一半人在骂法厄同，另一半在问法厄同能不能再便宜点。"
    voice "audio/voice/nicole/n62.ogg"
    n "再这么下去，你这块招牌就废了。"
    show nicole smug at stand
    voice "audio/voice/nicole/n63.ogg"
    n "所以我决定了：狡兔屋正式启动『法厄同名誉保卫战』！"
    z "收钱吗？"
    show nicole happy at hop
    voice "audio/voice/nicole/n64.ogg"
    n "友情价！"
    show nicole idle at stand
    voice "audio/voice/nicole/n65.ogg"
    n "计划很简单。我在绳网上开个小号，天天发帖帮你说话。"
    voice "audio/voice/nicole/n66.ogg"
    n "安比去各个报刊亭贴告示。比利嘛，比利负责站在旁边，显得很靠谱。"
    voice "audio/voice/nicole/n67.ogg"
    n "完美吧？"

    menu:
        "「完美。谢了，妮可。」":
            $ gain("nicole", aff=5)
            show nicole surprised at stand
            voice "audio/voice/nicole/n68.ogg"
            n "诶？"
            show nicole shy at stand
            voice "audio/voice/nicole/n69.ogg"
            n "你不挑刺？你平时肯定要说『这个计划有三个漏洞』……"
            voice "audio/voice/nicole/n70.ogg"
            n "突然这么痛快地道谢，我都不知道该收多少钱了。"
        "「这个计划有三个漏洞。」":
            $ gain("nicole", trust=5)
            show nicole angry at hop
            voice "audio/voice/nicole/n71.ogg"
            n "我就知道！"
            show nicole smug at stand
            voice "audio/voice/nicole/n72.ogg"
            n "说吧说吧。漏洞一，比利站在那儿一点都不靠谱。这个我知道。"
            z "漏洞二，『从来不打折』，那我以后还怎么打折。"
            voice "audio/voice/nicole/n73.ogg"
            n "漏洞三呢？"
            z "漏洞三，开小号要实名。绳网一查就查到狡兔屋，治安局顺藤摸瓜就摸到你。"
            show nicole serious at stand
            n "……"
            voice "audio/voice/nicole/n74.ogg"
            n "你这是在担心我？"
        "「这事你别掺和。」":
            $ gain("nicole", aff=-2, trust=3)
            show nicole angry at hop
            voice "audio/voice/nicole/n75.ogg"
            n "凭什么！"
            z "治安局在查法厄同。谁跟法厄同走得近，谁就要被查。"
            show nicole sad at stand
            voice "audio/voice/nicole/n76.ogg"
            n "我知道啊。"

    play music "audio/bgm/heart.ogg" fadein 2.0
    show nicole serious at stand
    voice "audio/voice/nicole/n77.ogg"
    n "店长，我跟你说句实话。"
    voice "audio/voice/nicole/n78.ogg"
    n "我不是为了你，是为了我自己。"
    voice "audio/voice/nicole/n79.ogg"
    n "狡兔屋能撑到今天，靠的就是一句『这单法厄同带路，绝对稳了』。"
    voice "audio/voice/nicole/n80.ogg"
    n "你的名字就是我的招牌。你的招牌砸了，我的饭碗也跟着碎。"
    show nicole shy at stand
    voice "audio/voice/nicole/n81.ogg"
    n "所以这是生意。纯生意。"
    voice "audio/voice/nicole/n82.ogg"
    n "你别多想。"
    "说完她低头去拆棒棒糖，拆了半天没拆开。"
    show nicole smug at stand
    voice "audio/voice/nicole/n83.ogg"
    n "对了，保卫战的经费，先从你这儿赊着！"
    hide nicole with dissolve
    "当天晚上，绳网上多了一个新帖。"
    "　『法厄同从来不把人丢下。——一位有钱而美丽的小姐留』"
    "没署名。底下第一条回复是『楼主是不是狡兔屋的？』，三分钟后被删了。"
    return


## ---------- 艾莲 · 心动 2（羁绊 40，第 2 周主线之后）：「黑名单」----------

label ellen_heart_2:
    if is_night():
        scene bg store_night
        show textshade zorder 5
        with fade
        "委托结束。通讯里，艾莲难得多说了一句："
        "　『这次你没丢下我。』"
        "第二天下午，风铃响了，比她平时晚了半小时。"
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    show ellen annoyed at stand
    with dissolve
    voice "audio/voice/ellen/e67.ogg"
    el "冷气。"
    "她坐上折叠椅，没去拿棒棒糖。尾巴在地板上拍了一下，又拍了一下。"
    voice "audio/voice/ellen/e68.ogg"
    el "店长，你上次说你认识法厄同。"
    z "嗯。"
    show ellen serious at stand
    voice "audio/voice/ellen/e69.ogg"
    el "那你知道他把我扔在空洞里了吗。"
    voice "audio/voice/ellen/e70.ogg"
    el "莱卡恩说，维多利亚家政以后不跟『法厄同』合作了。"
    show ellen sad at stand
    "那天晚上把她带出来的是我。可我现在是录像店店长，店长连空洞的门朝哪开都不该知道。"

    menu:
        "「把你带出来的邦布，和扔下你的那只，不是同一只吧。」":
            $ gain("ellen", aff=5, trust=5)
            show ellen surprised at stand
            voice "audio/voice/ellen/e71.ogg"
            el "你怎么知道？"
            z "你上次说的。左耳。"
            show ellen serious at stand
            voice "audio/voice/ellen/e72.ogg"
            el "我说过吗。"
            voice "audio/voice/ellen/e73.ogg"
            el "……嗯，可能说过。那天困死了。"
            show ellen idle at stand
            voice "audio/voice/ellen/e74.ogg"
            el "对，不是同一只。带我出来那只，走路脑袋会往右歪一下。"
            voice "audio/voice/ellen/e75.ogg"
            el "很蠢。但是好认。"
        "「我替他跟你道个歉。」":
            $ gain("ellen", aff=3)
            show ellen annoyed at stand
            voice "audio/voice/ellen/e76.ogg"
            el "你道什么歉。又不是你干的。"
            show ellen idle at stand
            voice "audio/voice/ellen/e77.ogg"
            el "店长，你人太好了。好得有点麻烦。"
        "「那个冒牌货，我也在找。」":
            $ add_exposure(SLIP_EXPOSURE)
            $ gain("ellen", aff=4, trust=3)
            show ellen surprised at hop
            voice "audio/voice/ellen/e78.ogg"
            el "你也在找？你一个开录像店的，找绳匠干嘛。"
            z "他那只邦布是照着伊埃斯改的。我家看板邦布被人抄了，我不爽。"
            show ellen idle at stand
            voice "audio/voice/ellen/e79.ogg"
            el "这理由好怪。"
            voice "audio/voice/ellen/e80.ogg"
            el "不过我懂。我的剪刀要是被人抄了，我也不爽。"

    show ellen idle at stand
    voice "audio/voice/ellen/e81.ogg"
    el "其实，我后来给法厄同发过私信。问是不是他干的。"
    "那条私信我记得。我回了很长一段，让伊埃斯转成邦布语发过去的。"
    show ellen shy at stand
    voice "audio/voice/ellen/e82.ogg"
    el "他回了我一堆『嗯呐』。"
    voice "audio/voice/ellen/e83.ogg"
    el "好多个，我数了。"
    voice "audio/voice/ellen/e84.ogg"
    el "看不懂。可是……真把人扔下的人，应该不会花那么久打那么多个『嗯呐』吧。"
    z "说不定是键盘卡住了。"
    show ellen annoyed at hop
    voice "audio/voice/ellen/e85.ogg"
    el "店长，你好扫兴。"
    show ellen idle at stand
    voice "audio/voice/ellen/e86.ogg"
    el "我决定了，不信是他。"
    voice "audio/voice/ellen/e87.ogg"
    el "等我逮到那只左耳朵橙色的，就把它剪成两半，拿去给莱卡恩看。"
    voice "audio/voice/ellen/e88.ogg"
    el "加班费让法厄同出。"
    "她终于伸手去糖罐里拿了一根。"
    play music "audio/bgm/heart.ogg" fadein 2.0
    show ellen shy at stand
    voice "audio/voice/ellen/e89.ogg"
    el "……上次那根画了鲨鱼的糖，你转交了没。"
    z "转交了。"
    voice "audio/voice/ellen/e90.ogg"
    el "他说什么。"
    z "他说鲨鱼画得挺像。"
    "她把椅子转过去，正对着冷气出风口坐着。尾巴尖一下一下地扫着椅子腿。"
    hide ellen with dissolve
    return


## ---------- 安比 · 心动 2（羁绊 40）：「第七排正中间」----------

label anbi_heart_2:
    if is_night():
        scene bg street
        show textshade zorder 5
        with fade
        "委托结束，安比在空洞出口等我，手里捏着两张电影票。"
        show anbi idle at stand
        with dissolve
        voice "audio/voice/anbi/a52.ogg"
        ab "午夜场。来得及。"
    else:
        scene bg arcade
        show textshade zorder 5
        with fade
        "游戏厅门口。安比靠着光枪射击机，手里捏着两张电影票。"
        show anbi idle at stand
        with dissolve
        voice "audio/voice/anbi/a53.ogg"
        ab "店长。说好的。"
    play music "audio/bgm/sixth_street_calm.ogg" fadein 1.0
    "《星徽骑士》特别篇重映。传说里面有十秒从没放出来过的镜头。"
    scene bg black
    show textshade zorder 5
    with fade
    "电影院，第七排正中间。"
    "爆米花我买的，汉堡她买的。影院不让带汉堡，她塞在外套里，外套鼓了一块。"
    show anbi serious at stand
    with dissolve
    voice "audio/voice/anbi/a54.ogg"
    ab "开始了。"
    "片头曲一响，她就小声跟着唱，一个字没错。"
    "变身那段，她放在膝盖上的手偷偷比了个姿势，比到一半收回去了。"
    z "不摆全套？"
    show anbi shy at stand
    voice "audio/voice/anbi/a55.ogg"
    ab "电影院里。会被人看到。"
    "最后一场战斗，星徽骑士倒在废墟里，音乐停了。"
    "黑屏，整整十秒。"
    "然后骑士的手指动了一下。"
    show anbi surprised at stand
    ab "！"
    "全场没人出声。只有安比手里的爆米花桶被捏得咔嚓一响。"
    scene bg street
    show textshade zorder 5
    with fade
    play music "audio/bgm/heart.ogg" fadein 2.0
    show anbi idle at stand
    with dissolve
    voice "audio/voice/anbi/a56.ogg"
    ab "是真的。"
    voice "audio/voice/anbi/a57.ogg"
    ab "那十秒。比利说是都市传说。是真的。"
    voice "audio/voice/anbi/a58.ogg"
    ab "回去告诉他。他会哭。"
    z "你刚才也差点哭了。"
    show anbi serious at hop
    voice "audio/voice/anbi/a59.ogg"
    ab "没有。"
    voice "audio/voice/anbi/a60.ogg"
    ab "爆米花太咸。"

    menu:
        "「骑士站起来那一下，你在想什么？」":
            $ gain("anbi", aff=5)
            show anbi idle at stand
            voice "audio/voice/anbi/a61.ogg"
            ab "在想妮可。"
            voice "audio/voice/anbi/a62.ogg"
            ab "狡兔屋没钱的时候，她也这样。大家都觉得她要倒了。"
            voice "audio/voice/anbi/a63.ogg"
            ab "然后她手指动一下，爬起来，接着去跟人砍价。"
            voice "audio/voice/anbi/a64.ogg"
            ab "我和比利，是被那根手指捡回来的。"
        "「下次还一起来吗？」":
            $ gain("anbi", aff=4, trust=2)
            show anbi shy at stand
            voice "audio/voice/anbi/a65.ogg"
            ab "嗯。"
            voice "audio/voice/anbi/a66.ogg"
            ab "下次你选片。恐怖片不行。"
            voice "audio/voice/anbi/a67.ogg"
            ab "爱情片也不行。我不知道眼睛该往哪看。"
        "「比利知道你偷偷来看，不得气死。」":
            $ gain("anbi", trust=4)
            show anbi smug at stand
            voice "audio/voice/anbi/a68.ogg"
            ab "会气。所以我买了两盒周边，一盒给他。"
            voice "audio/voice/anbi/a69.ogg"
            ab "封口费。妮可教的。"

    show anbi serious at stand
    voice "audio/voice/anbi/a70.ogg"
    ab "店长。最近有人跟着你。"
    z "……"
    voice "audio/voice/anbi/a71.ogg"
    ab "不是治安局。治安局的人走路有声音。这个人没有。"
    voice "audio/voice/anbi/a72.ogg"
    ab "我看见过两次。一次在录像店对面，一次在地铁站口。灰外套，帽子压得很低。"
    voice "audio/voice/anbi/a73.ogg"
    ab "我追过去，人就没了。"
    show anbi idle at stand
    voice "audio/voice/anbi/a74.ogg"
    ab "下次他再来，我抓住他。"
    voice "audio/voice/anbi/a75.ogg"
    ab "你负责看电影就行。"
    hide anbi with dissolve
    "回去的路上我回头看了三次。街上只有报刊亭的老板在收摊。"
    "进了店，我把门上的插销多推了一格。"
    return
