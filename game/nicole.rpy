## 妮可线 · 序章（知道主角是法厄同）

label nicole_start:
    show ling idle at stand
    with dissolve
    voice "audio/voice/ling/l01.ogg"
    l "哥，这个月的房租还差一点点哦。"
    z "「一点点」是多少？"
    show ling smug at stand
    voice "audio/voice/ling/l02.ogg"
    l "大概……三个月那么多吧。"
    "……"
    "就在这时，门口的风铃响了。"
    hide ling with dissolve

    play music "audio/bgm/comedy.ogg" fadein 0.8
    show nicole idle at stand
    with dissolve

    voice "audio/voice/nicole/n01.ogg"
    n "哟，店长！今天也很闲嘛？"
    voice "audio/voice/nicole/n02.ogg"
    n "放心放心，我可不是来租录像带的。我是来给你送钱的！"
    voice "audio/voice/nicole/n03.ogg"
    n "……当然，是先赊着的那种。"
    z "妮可。上一单的委托费，你还欠着呢。"

    show nicole angry at hop
    voice "audio/voice/nicole/n04.ogg"
    n "哎呀，那个那个！再宽限几天嘛，这次的委托报酬可丰厚了！"
    show nicole idle at stand
    voice "audio/voice/nicole/n05.ogg"
    n "空洞里有个保险箱，只要拿回来，咱们五五分账！不对，四六！我四你六！"
    "她的眼睛在发光。这种眼神我很熟悉——通常意味着我会血本无归。"

    menu:
        "「先付定金。」":
            jump nicole_deposit
        "「成交，四六就四六。」":
            jump nicole_deal


label nicole_deal:
    $ nicole_aff -= 1
    show nicole happy at hop
    voice "audio/voice/nicole/n06.ogg"
    n "太好啦！我就知道店长最够意思了！"
    show nicole idle at stand
    voice "audio/voice/nicole/n07.ogg"
    n "对了，进空洞的装备费、邦布的维修费、还有我上周的外卖钱……也从你那六成里扣哦。"
    "……我好像又被算计了。"
    jump nicole_hollow_intro


label nicole_deposit:
    show nicole angry at hop
    voice "audio/voice/nicole/n08.ogg"
    n "定、定金？！你这人怎么跟那些放贷的一样精明啊！"
    show nicole shy at stand
    voice "audio/voice/nicole/n09.ogg"
    n "……好吧好吧，算你厉害。"
    voice "audio/voice/nicole/n10.ogg"
    n "这是我最后一点丁尼了。拿好，一个子儿都不许乱花。"
    "她递过来的钱包，轻得像一片羽毛。"
    z "……你吃饭了吗？"
    show nicole angry at hop
    voice "audio/voice/nicole/n11.ogg"
    n "诶？你、你突然问这个干什么！"
    show nicole shy at stand
    voice "audio/voice/nicole/n12.ogg"
    n "我当然吃了！吃了……空气。很饱的。"

    menu:
        "把钱包推回去。「等拿到保险箱再说。」":
            $ nicole_aff += 1
            show nicole shy at hop
            voice "audio/voice/nicole/n13.ogg"
            n "……哼。谢了，店长。"
            show nicole angry at stand
            voice "audio/voice/nicole/n14.ogg"
            n "不对！我才没有感动！走了走了，进空洞！"
        "收下钱包。「生意就是生意。」":
            show nicole angry at stand
            voice "audio/voice/nicole/n15.ogg"
            n "呜……你这个冷血的绳匠！"
            voice "audio/voice/nicole/n16.ogg"
            n "等着瞧，等我发了财，第一个就把你这间店买下来！"

    jump nicole_hollow_intro


label nicole_hollow_intro:
    stop music fadeout 1.0
    $ hx = HollowTV("outer1", "替狡兔屋回收保险箱", agents=("nicole",))
    $ hx_route = "nicole"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "零号空洞外围。我坐在店里的终端前，借着邦布「伊埃斯」的眼睛，看着空洞里的一切。"
    "一台台老式电视排成的地图上，只有伊埃斯身边的几格亮着——更远的地方，全是雪花。"
    e "嗯呢！嗯呐——！"
    show nicole idle at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n17.ogg"
    n "法厄同，听得到吗？保险箱就在前面那片区域。"
    voice "audio/voice/nicole/n18.ogg"
    n "这里的地形一直在变，你得帮我找条路。拜托啦，大绳匠！"
    hide nicole with dissolve
    jump hollow_loop


label nicole_ev_talk:
    show nicole idle at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n27.ogg"
    n "这台电视上的涂鸦……是以前那伙人留下的记号。看来没走错路。"
    hide nicole with dissolve
    return

label nicole_ev_battle:
    show nicole happy at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n28.ogg"
    n "前面有以骸！伊埃斯，冲啊——我在后面给你加油！"
    e "嗯呐！嗯呐嗯呐！"
    "一阵乒乒乓乓之后，以骸化成了一团以太的碎光。"
    show nicole idle at stand
    voice "audio/voice/nicole/n29.ogg"
    n "干得漂亮！……嗯？你说我什么都没做？我加油了啊！"
    hide nicole with dissolve
    return

label nicole_ev_switch:
    show nicole idle at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n30.ogg"
    n "是开关！红色和蓝色的屏障会来回切换……绳匠，这种机关就交给你了。"
    hide nicole with dissolve
    return

label nicole_ev_key:
    show nicole happy at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n31.ogg"
    n "门禁卡！保险箱那边的闸门，应该能用它打开。"
    hide nicole with dissolve
    return

label nicole_ev_locked:
    show nicole angry at stand zorder 3 with dissolve
    voice "audio/voice/nicole/n32.ogg"
    n "这扇门锁住了……附近应该有门禁卡之类的东西吧？"
    hide nicole with dissolve
    return


label nicole_hollow_clear:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    show nicole happy at stand
    with dissolve
    voice "audio/voice/nicole/n20.ogg"
    n "找到了！就是这个保险箱！"
    show nicole happy at hop
    voice "audio/voice/nicole/n21.ogg"
    n "哈哈哈！这回我们要发财啦！"
    if hx.coins:
        "伊埃斯顺路还捡回了 [hx.coins] 丁尼。妮可的眼睛又亮了。"

    stop music fadeout 1.5
    scene bg store_night
    show textshade zorder 5
    with fade
    play music "audio/bgm/heart.ogg" fadein 2.0
    "回到录像店时，天已经黑了。"
    show nicole shy at stand with dissolve
    voice "audio/voice/nicole/n22.ogg"
    n "那个……今天，谢谢你。"
    voice "audio/voice/nicole/n23.ogg"
    n "绳网上的人都说，法厄同是个冷冰冰的家伙。可我觉得，你比他们说的要……"
    show nicole idle at stand
    voice "audio/voice/nicole/n24.ogg"
    n "……要好骗一点。嘿嘿。"

    if nicole_aff > 0:
        show nicole shy at stand
        voice "audio/voice/nicole/n25.ogg"
        n "定金的事，我记住了。下次……下次我请你吃饭。真的，这次不赊账。"
    else:
        voice "audio/voice/nicole/n26.ogg"
        n "好啦，分账的钱明天就打给你。大概。也许。"

    hide nicole with dissolve
    "妮可·德玛拉——少数知道我真实身份的人之一。"
    "而我隐约有种预感：这只「狡兔」，以后会经常来敲门。"

    if campaign:
        return
    scene bg black with fade
    show text "{size=64}{color=#e8384f}妮可线 · 序章　完{/color}{/size}\n\n{size=32}好感度：[nicole_aff]　　试玩版到此结束{/size}" at truecenter
    with dissolve
    pause
    return
