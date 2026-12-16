## C4：朱鸢为什么会跟法厄同进空洞（用户 2026-12-05 追加，同日审过定稿）。
## 第一次选朱鸢随行（普通委托或鸦的线索隐藏委托）、她还不知道哲就是法厄同时，进空洞前播一次。
## 审读稿 docs/script/c4_zhuyuan.md。朱鸢台词还没配音：定稿后和其他新台词一起从 z26 起统一配。
## 「不问身份」的约定这一场已经说过，所以播过以后跳过她的第一条绳网私信（自我介绍那条）。

default zhuyuan_first_done = False

init python:
    def zhuyuan_first_due(g):
        """该不该播：第一次带朱鸢进空洞，她还不知道哲就是法厄同。"""
        return g == "zhuyuan" and not store.zhuyuan_first_done and not knows("zhuyuan")


label zhuyuan_first_job:
    $ zhuyuan_first_done = True
    $ dm_count["zhuyuan"] = max(1, dm_count.get("zhuyuan", 0))
    scene bg hollow
    show textshade zorder 5
    with fade
    "今晚的随行是朱鸢自己找来的。前天她在绳网上留言，说想跟一趟委托，不要报酬。"
    "伊埃斯走到空洞外围的封锁带前。镜头里站着一个人，制服扣到最上面一颗，手里捏着记事本。"
    show zhuyuan serious at stand
    with dissolve
    voice "audio/voice/zhuyuan/z178.ogg"
    zy "伊埃斯？新艾利都治安局，刑侦特勤组，朱鸢。"
    e "嗯呐。"
    voice "audio/voice/zhuyuan/z179.ogg"
    zy "先说明：今晚是我的下班时间，局里不知道这趟。报酬我不收，治安局的人不能拿绳匠的钱。"
    z "（邦布电子音）「你在查法厄同。」"
    voice "audio/voice/zhuyuan/z180.ogg"
    zy "是在查。医院里那三个人说，带他们进空洞的人叫法厄同。"
    "她翻开记事本，把笔帽按了两下。"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z181.ogg"
    zy "我没有证据。扣下一只邦布，也抓不到它后面的人。"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z182.ogg"
    zy "所以我要亲眼看看，法厄同在空洞里是怎么带人的。"
    z "（邦布电子音）「跟着嫌疑人进空洞，不怕？」"
    show zhuyuan smug at stand
    voice "audio/voice/zhuyuan/z183.ogg"
    zy "我是特勤组的。真打起来，不会拖你后腿。"
    z "（邦布电子音）「规矩只有一条：不问身份。」"
    show zhuyuan idle at stand
    voice "audio/voice/zhuyuan/z184.ogg"
    zy "我保证不问。记事本上只记以骸和路线，不写你的代号。"
    "她走到黄黑相间的封锁带前，把证件在锁扣上刷了一下。锁扣亮了绿灯。"
    z "（邦布电子音）「这条线是你们局拉的。」"
    show zhuyuan serious at stand
    voice "audio/voice/zhuyuan/z185.ogg"
    zy "这一片归特勤组管，我有开锁的权限。没走调度审批，这一点算我越权。"
    voice "audio/voice/zhuyuan/z186.ogg"
    zy "出来的时候照规程复封。被前辈查到的话，检讨我自己写。"
    show zhuyuan shy at stand
    voice "audio/voice/zhuyuan/z187.ogg"
    zy "……小时候看警匪片，最想干的就是亮出证件跨过封锁线。"
    show zhuyuan serious at hop
    voice "audio/voice/zhuyuan/z188.ogg"
    zy "咳。这句不用记。"
    menu:
        "（邦布电子音）「那你本子上，我算什么？」":
            $ gain("zhuyuan", aff=ZHUYUAN_FIRST_GAIN)
            show zhuyuan smug at stand
            voice "audio/voice/zhuyuan/z189.ogg"
            zy "协助人员 A。"
            show zhuyuan happy at stand
            voice "audio/voice/zhuyuan/z190.ogg"
            zy "等你哪天不是嫌疑人了，再给你换个好听点的。"
        "（邦布电子音）「出了事，我可不替你作证。」":
            $ gain("zhuyuan", trust=ZHUYUAN_FIRST_GAIN)
            show zhuyuan serious at stand
            voice "audio/voice/zhuyuan/z191.ogg"
            zy "不用。我做的事，我自己扛。"
            voice "audio/voice/zhuyuan/z192.ogg"
            zy "同样，要是让我查到你和医院那件事有关，出了空洞我照样抓人。"
        "（邦布电子音）「快点吧，我明早还得开店。」":
            $ add_exposure(SLIP_EXPOSURE)
            show zhuyuan surprised at hop
            voice "audio/voice/zhuyuan/z193.ogg"
            zy "开店？"
            z "（邦布电子音）「……开机。终端明早要维护。」"
            show zhuyuan idle at stand
            voice "audio/voice/zhuyuan/z194.ogg"
            zy "我说过不问。当我没听见。"
            "她低头在记事本上添了一笔。我把桌上的租借登记簿合上了。"
    e "嗯呢！"
    "伊埃斯从抬起来的封锁带底下钻了过去。朱鸢弯腰跟上，把记事本塞回了胸前的口袋。"
    hide zhuyuan with dissolve
    return
