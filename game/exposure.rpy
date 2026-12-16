## 暴露度后果（B1，用户 2026-12-03 定）
##   60 → crisis_1（week3.rpy）：巡警来带伊埃斯做检测
##   80 → crisis_2：第二次身份危机，最后警告
##  100 → ending_exposed：非死亡坏结局。录像店被查封，法厄同停业；照样发记忆芯片
## 草稿，C1 写作守则定了以后再过一遍。


## ---------- 第二次身份危机（暴露度 80）----------

label crisis_2:
    scene bg store
    show textshade zorder 5
    with fade
    play music "audio/bgm/bluff.ogg" fadein 1.0
    "早上，店门口停着一辆治安局的车。"
    "这次来的不是巡警。是一个拿着文件夹的调查员，身后跟着两个人，手里提着以太检测仪。"
    "　『搜查令。有人连续三次举报：这家店的邦布深夜出入零号空洞。』"
    show ling serious at stand
    with dissolve
    voice "audio/voice/ling/l90.ogg"
    l "（小声）哥，终端！终端里全是委托记录！"
    "我把终端塞进了最底下那排录像带的盒子里。《恐怖片大全·第七辑》，从来没人租过。"
    python:
        _helper2 = None
        if girls["zhuyuan"]["met"] and girls["zhuyuan"]["trust"] >= 60:
            _helper2 = "zhuyuan"
        else:
            for _g in ("nicole", "anbi", "ellen"):
                if girls[_g]["met"] and girls[_g]["trust"] >= 60:
                    _helper2 = _g
                    break
    if _helper2 == "zhuyuan":
        hide ling with dissolve
        show zhuyuan serious at stand
        with dissolve
        "门口又进来一个人。朱鸢。"
        voice "audio/voice/zhuyuan/z291.ogg"
        zy "调查员先生，这一片的走访一直是我负责。这家店的情况，我的报告里都写了。"
        voice "audio/voice/zhuyuan/z292.ogg"
        zy "邦布夜间外出，是因为店主让它去地铁站帮忙收快递。我亲眼见过两次。"
        "调查员看了她很久，在文件上划了一道。"
        "　『朱鸢警官，你的报告最好没写错。』"
        show zhuyuan sad at stand
        zy "……"
        "车开走以后，朱鸢站在门口，没有回头。"
        voice "audio/voice/zhuyuan/z293.ogg"
        zy "我刚才说的那些，有一半是我自己相信的。"
        voice "audio/voice/zhuyuan/z294.ogg"
        zy "店长。别让我写第二份这样的报告。"
        $ gain("zhuyuan", trust=3)
    elif _helper2:
        hide ling with dissolve
        $ show_girl(_helper2, "serious")
        with dissolve
        if _helper2 == "nicole":
            voice "audio/voice/nicole/n261.ogg"
            n "哎呀，搜查？正好，我们狡兔屋跟这家店签了合作，账本在我这儿。"
            voice "audio/voice/nicole/n262.ogg"
            n "这邦布每天晚上几点出门、几点回来、去哪儿、干嘛，全记着。您慢慢看，一页都不少。"
            "账本有四百多页。调查员翻到第三十页，合上了。"
        elif _helper2 == "anbi":
            voice "audio/voice/anbi/a233.ogg"
            ab "我是这家店的常客。"
            voice "audio/voice/anbi/a234.ogg"
            ab "这只邦布，每天晚上十点陪我看电影。我有租借记录。"
            "她把一沓租借单拍在柜台上。三十几张，每一张的日期都是晚上。"
            "调查员看着那沓单子，脸上的表情很复杂。"
        else:
            voice "audio/voice/ellen/e247.ogg"
            el "……吵死了。"
            voice "audio/voice/ellen/e248.ogg"
            el "这只邦布是我们维多利亚家政借去打扫的。晚上？晚上的活最多。"
            voice "audio/voice/ellen/e249.ogg"
            el "要检测的话，去找我们管家。他会很乐意跟您谈谈搜查令的事。"
            "调查员听到『维多利亚家政』几个字，把检测仪收了起来。"
        "人走了。"
        $ gain(_helper2, trust=3)
    else:
        show ling happy at stand
        voice "audio/voice/ling/l91.ogg"
        l "调查员先生，这是它的维修记录，还有上个月的以太检测报告。"
        "玲把一整个文件夹推了过去。里面什么都有。"
        "调查员翻了很久。最后把检测仪对准伊埃斯——读数零点四。玲前一天晚上给它洗了三遍以太。"
        show ling sad at stand
        voice "audio/voice/ling/l92.ogg"
        l "……下一次，我真的没有办法了。"
    "门关上了。"
    "调查员临走的时候，在门口的玻璃上贴了一张黄色的单子。"
    "　『重点观察对象。』"
    "这是最后一次了。再被盯上，就没人能挡得住了。"
    $ exposure = max(0, exposure - 10)
    scene bg store
    return


## ---------- 坏结局：录像店被查封（暴露度 100）----------

label ending_exposed:
    $ quick_menu = True
    scene bg store_night
    show textshade zorder 5
    with fade
    stop music fadeout 2.0
    "那天晚上，从空洞回来的时候，店门口的灯是亮着的。"
    "不是我开的。"
    "门上贴着封条。治安局的封条，红色的，一共三道。"
    show ling sad at stand
    with dissolve
    voice "audio/voice/ling/l93.ogg"
    l "……哥。"
    voice "audio/voice/ling/l94.ogg"
    l "他们下午来的。带走了终端，带走了所有的录像带。说要一盘一盘查。"
    voice "audio/voice/ling/l95.ogg"
    l "伊埃斯……伊埃斯在我包里。我没让他们找到。"
    show eous sad at eous_side
    with dissolve
    e "嗯呢……"
    "法厄同的账号，晚上九点被绳网冻结。三年的委托记录，一夜之间都没了。"
    "没有人被抓走。我们只是被要求，在调查结束之前，不许再靠近任何一个空洞。"
    "调查要多久，没有人说。"
    hide eous
    show ling idle at stand
    voice "audio/voice/ling/l96.ogg"
    l "……其实也没那么糟啦。"
    voice "audio/voice/ling/l97.ogg"
    l "我们还有六分街。拉面店的老板说，明天开始可以去他那儿帮忙。"
    voice "audio/voice/ling/l98.ogg"
    l "等风头过去，等风头过去……"
    "她没有说完。"
    "六分街的路灯一盏一盏地亮了。录像店的那一盏，没有亮。"
    $ _end = "exposed"
    python:
        persistent.chip = True
        persistent.clears += 1
    scene bg black with fade
    show text "{size=64}{color=#e8384f}坏结局「法厄同停业」{/color}{/size}\n\n{size=32}获得「伊埃斯的记忆芯片」——二周目可用{/size}\n\n{size=26}{color=#c9b5b9}提示：夜里多休息、别在不知情的人面前说漏嘴，暴露度就涨不到这里。{/color}{/size}" at truecenter
    with dissolve
    pause
    $ campaign = False
    return
