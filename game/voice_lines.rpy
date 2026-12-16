## 数据表里的台词（通用约会、谈委托、远程指导、玲的改件、突发事件……）不在 say 语句里，没法写 voice 语句。
## 说之前调 vline(说话人, 原文)：按说话人的 voice_tag 和原文（去掉开头的「（通讯）」之类）查 VOICE_DATA（game/voice_data.rpy，
## 由 tools/voice_insert.py 生成），查到就排上这句的配音。查不到（哲、旁白、改过的台词）就什么都不做。
init -1 python:
    import re as _vl_re

    def vline_file(who, what):
        tag = getattr(who, "voice_tag", None)
        if not tag or not what:
            return None
        f = VOICE_DATA.get(tag + "|" + _vl_re.sub(r"^（[^）]*）", "", what))
        if f and renpy.loadable(f):
            return f
        return None

    def vline(who, what):
        f = vline_file(who, what)
        if f:
            voice(f)
