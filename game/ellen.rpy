## 艾莲线 · 序章（不知道主角是法厄同）
## 白天她只当哲是录像店店长；晚上她在通讯里对「法厄同」吐槽那个店长——
## 哲两边都得接住，还不能露馅。

default ellen_candy = False
default ellen_happy_b = False

## 开心表情有两张（眯眼欢呼 / 拿糖挥手），每次出现前随机选一张
image ellen happy = ConditionSwitch(
    "ellen_happy_b", "ellen happy_b",
    "True", "ellen happy_a")

label ellen_start:
    "下午三点。六分街一天里最没精神的时候。"
    "店里的冷气嗡嗡作响，门口的风铃响了。"

    play music "audio/bgm/sixth_street_lazy.ogg" fadein 1.0
    show ellen idle at stand
    with dissolve

    voice "audio/voice/ellen/e01.ogg"
    el "……这里有冷气。"
    voice "audio/voice/ellen/e02.ogg"
    el "我在这儿坐一会儿。不租东西也可以吧。"
    z "这里是录像店，不是休息室。"
    show ellen annoyed at stand
    voice "audio/voice/ellen/e03.ogg"
    el "……那我租一盘。最短的那种。然后就在这里看完。"
    "女仆装，鲨鱼尾巴，嘴里叼着棒棒糖的棍子。看样子是刚下班——或者正在翘班。"

    menu:
        "「最短的是《深海巨鲨》，九十分钟。」":
            show ellen annoyed at hop
            voice "audio/voice/ellen/e04.ogg"
            el "……鲨鱼？你是在暗示什么吗。"
            show ellen idle at stand
            voice "audio/voice/ellen/e05.ogg"
            el "算了。九十分钟太长了，我会睡着的。"
        "把收银台旁边的糖罐推过去。「先吃颗糖。」":
            $ ellen_aff += 1
            $ ellen_candy = True
            $ ellen_happy_b = renpy.random.random() < 0.5
            show ellen happy at hop
            voice "audio/voice/ellen/e06.ogg"
            el "……！草莓味的。"
            show ellen shy at stand
            voice "audio/voice/ellen/e07.ogg"
            el "咳。我只拿一颗。……两颗。"

    show ellen idle at stand
    voice "audio/voice/ellen/e08.ogg"
    el "我在维多利亚家政打工。今晚还有个委托，要进空洞。……好麻烦。"
    voice "audio/voice/ellen/e09.ogg"
    el "听说这次带路的，是绳网上那个很有名的绳匠，法厄同。"
    "……就是我。"
    voice "audio/voice/ellen/e10.ogg"
    el "希望他是个不啰嗦的人。早点做完，早点下班。"
    hide ellen with dissolve
    "她拿着空棒棒糖棍，慢吞吞地走了。"
    jump ellen_hollow_intro


label ellen_hollow_intro:
    stop music fadeout 1.0
    $ hx = HollowTV("outer2", "维多利亚家政 · 回收失物", agents=("ellen",))
    $ hx_route = "ellen"
    scene
    show screen hollow_board(hx)
    show textshade zorder 5
    with fade
    play music "audio/bgm/hollow.ogg" fadein 1.5
    "当晚。维多利亚家政的委托单出现在法厄同的绳网账号上。指定代理人：艾莲·乔。"
    "法厄同从不用自己的声音说话——通讯里传过去的，只有邦布的电子音。"
    e "嗯呐。嗯呢呢。"
    show ellen idle at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e11.ogg"
    el "你就是法厄同？……原来是只邦布在说话。"
    voice "audio/voice/ellen/e12.ogg"
    el "无所谓。带路吧。我想在十二点前回家。"
    hide ellen with dissolve
    jump hollow_loop


label ellen_ev_talk:
    show ellen idle at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e13.ogg"
    el "……说起来，你认识六分街那家录像店吗。"
    voice "audio/voice/ellen/e14.ogg"
    el "今天下午我去了一趟。店长很奇怪，话不多，一直盯着我的尾巴看。"
    menu:
        "（邦布电子音）「……那家店长人不错。」":
            $ ellen_aff += 1
            show ellen shy at stand
            if ellen_candy:
                voice "audio/voice/ellen/e15.ogg"
                el "……嗯。他给了我糖。勉强算个好人吧。"
            else:
                voice "audio/voice/ellen/e16.ogg"
                el "是吗。……下次再去看看好了。"
        "（邦布电子音）「不熟。」":
            voice "audio/voice/ellen/e17.ogg"
            el "也是。绳匠怎么会去那种悠闲的地方。"
    hide ellen with dissolve
    return

label ellen_ev_battle:
    show ellen annoyed at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e18.ogg"
    el "以骸。……三秒解决。"
    "剪刀划过一道红光。以骸连叫都没来得及叫，就散成了以太的碎屑。"
    show ellen idle at stand
    voice "audio/voice/ellen/e19.ogg"
    el "两秒半。走吧。"
    hide ellen with dissolve
    return

label ellen_ev_switch:
    show ellen annoyed at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e20.ogg"
    el "红色的屏障降下去了，蓝色的升起来了。……这种机关最麻烦。"
    voice "audio/voice/ellen/e21.ogg"
    el "交给你了，绳匠。我负责跟着走。"
    hide ellen with dissolve
    return

label ellen_ev_key:
    show ellen idle at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e22.ogg"
    el "门禁卡。……这下能早点下班了。"
    hide ellen with dissolve
    return

label ellen_ev_locked:
    show ellen annoyed at stand zorder 3 with dissolve
    voice "audio/voice/ellen/e23.ogg"
    el "锁着。……我可以直接剪开吗。不行？好吧。"
    hide ellen with dissolve
    return


label ellen_hollow_clear:
    hide screen hollow_board
    scene bg hollow
    show textshade zorder 5
    $ ellen_happy_b = renpy.random.random() < 0.5
    show ellen happy at stand
    with dissolve
    voice "audio/voice/ellen/e24.ogg"
    el "找到了。委托完成——我要下班了。"
    show ellen idle at stand
    voice "audio/voice/ellen/e25.ogg"
    el "……法厄同。你带路挺利索的。下次，还找你。"

    stop music fadeout 1.5
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/sixth_street_calm.ogg" fadein 2.0
    "第二天下午三点。风铃又响了。"
    show ellen idle at stand with dissolve
    voice "audio/voice/ellen/e26.ogg"
    el "……我又来蹭冷气了。"
    voice "audio/voice/ellen/e27.ogg"
    el "昨天那个绳匠很靠谱。说起来——他说话的节奏，跟你有点像。"
    "……！"

    menu:
        "「绳匠说话都那样吧。」":
            voice "audio/voice/ellen/e28.ogg"
            el "也对。你们都很闷。"
        "「也许我就是法厄同呢？」":
            $ exposure += 5
            show ellen annoyed at hop
            voice "audio/voice/ellen/e29.ogg"
            el "……不可能。"
            show ellen shy at stand
            voice "audio/voice/ellen/e30.ogg"
            el "法厄同才不会把糖罐放在收银台旁边。"

    if ellen_aff >= 2:
        show ellen shy at stand
        voice "audio/voice/ellen/e31.ogg"
        el "……那个。下次打工结束，我还会来。糖，记得多备一点。"
    else:
        show ellen idle at stand
        voice "audio/voice/ellen/e32.ogg"
        el "我睡一会儿。片子放完了再叫我。"

    hide ellen with dissolve
    "艾莲·乔——还不知道我身份的人之一。"
    "看来收银台旁边的糖罐，得多备一些了。"

    if campaign:
        return
    scene bg black with fade
    show text "{size=64}{color=#e8384f}艾莲线 · 序章　完{/color}{/size}\n\n{size=32}好感度：[ellen_aff]　　试玩版到此结束{/size}" at truecenter
    with dissolve
    pause
    return
