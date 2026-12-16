## E6：空洞电视墙的 C 插画风电视 + 逐帧动画。
## 每种格子的帧图 tv/anim/<名字>.webp 和 TV_ANIM（tv_anim_data.rpy）由 tools/tv_anim_make.py 生成；
## 外壳 bezel、玻璃 glass、亮带 band、空路 path、高亮框 cursor 也是它画的（chrome 命令）。
## 某种格子还没有帧图时，照旧画原来的整格图（tv/<名字>.png），游戏不受影响。

init 1 python:
    import time as _tv_time
    import collections as _tv_coll

    TV_SCR = (14, 12, 112, 82)          # 屏幕在电视里的位置和大小
    TV_POWER_ON = 0.55                  # 新翻开的电视开机用时（秒）
    TV_BAND_PERIOD = 4.0                # 亮带每隔几秒滚过一次
    _tv_born = _tv_coll.OrderedDict()   # 开机动画从什么时候开始（不进存档、不跟着回退）

    def tv_anim_name(img):
        """hx.tile() 给的图名 → 动画名：tv/chest.png → chest，tv/eth/hati.png → eth_hati，tv_static → static。"""
        if img == "tv_static":
            return "static"
        if img.startswith("tv/eth/"):
            return "eth_" + img[7:-4]
        return img[3:-4]

    def tv_phase(p):
        """相邻电视别一起动：按坐标错开播放进度（0–1）。"""
        return ((p[0] * 7 + p[1] * 13) % 17) / 17.0

    _tv_ok = {}

    def tv_anim_ok(name):
        """这种格子能不能画成动画电视：帧图和外壳、玻璃、亮带、空路都在。缺任何一张就照旧画整格图。"""
        if name not in _tv_ok:
            need = ["bezel.png", "glass.png", "band.png"] + (
                ["path.png"] if name == "path" else (["%s.webp" % name] if name in TV_ANIM else []))
            _tv_ok[name] = (name == "path" or name in TV_ANIM) and all(
                renpy.loadable("images/tv/anim/" + f) for f in need)
        return _tv_ok[name]

    def _tv_ease(x):
        x = max(0.0, min(1.0, x))
        return 1 - (1 - x) ** 3

    class TVTile(renpy.Displayable):
        """一台电视：外壳 + 屏幕（逐帧动画 / 雪花 / 空路）+ 玻璃 + 偶尔从上往下滚过的亮带。
        born 不是 None 时先播开机：一条亮线横着拉开 → 竖着撑满成白光 → 白光褪去露出画面。
        动画按真实时间走，屏幕重新计算、换格子都不会让动画从头播。"""

        def __init__(self, img, phase=0.0, born=None, **kw):
            super(TVTile, self).__init__(**kw)
            self.img, self.phase, self.born = img, phase, born
            self.name = tv_anim_name(img)

        def _screen(self, name, now, w, h, st, at):
            sw, sh = TV_SCR[2], TV_SCR[3]
            scr = renpy.Render(sw, sh)
            if name == "path":
                scr.blit(renpy.render(renpy.displayable("tv/anim/path.png"), w, h, st, at), (0, 0))
                fps = 24
            else:
                n, cols, fps = TV_ANIM[name]
                i = int((now + self.phase * n / float(fps)) * fps) % n
                sheet = renpy.render(renpy.displayable("tv/anim/%s.webp" % name), w, h, st, at)
                scr.blit(sheet.subsurface(((i % cols) * sw, (i // cols) * sh, sw, sh)), (0, 0))
            return scr, fps

        def render(self, width, height, st, at):
            name = self.name
            if not tv_anim_ok(name):
                return renpy.render(renpy.displayable(self.img), width, height, st, at)
            now = _tv_time.time()
            sx, sy, sw, sh = TV_SCR
            p = 1.0
            if self.born is not None:
                if self.born not in _tv_born:
                    _tv_born[self.born] = now
                    while len(_tv_born) > 400:
                        _tv_born.popitem(last=False)
                p = (now - _tv_born[self.born]) / TV_POWER_ON
            if p < 0.55:
                ## 开机前半段：黑屏上一条亮线，先横着拉开，再竖着撑满
                scr = renpy.Render(sw, sh)
                scr.blit(renpy.render(Solid("#060507"), sw, sh, st, at), (0, 0))
                if p < 0.3:
                    lw, lh = max(2, int(sw * _tv_ease(p / 0.3))), 3
                else:
                    lw, lh = sw, max(3, int(sh * _tv_ease((p - 0.3) / 0.25)))
                scr.blit(renpy.render(Solid("#eef8ff"), lw, lh, st, at), ((sw - lw) // 2, (sh - lh) // 2))
                fps = 60
            else:
                scr, fps = self._screen(name, now, width, height, st, at)
                if p < 1.0:
                    ## 开机后半段：白光褪去
                    q = (p - 0.55) / 0.45
                    flash = renpy.render(Transform(Solid("#f4fbff"), alpha=0.85 * (1 - _tv_ease(q * 1.4))), sw, sh, st, at)
                    scr.blit(flash, (0, 0))
                    fps = 60
                elif name != "static":
                    u = (now / TV_BAND_PERIOD + self.phase) % 1.0
                    if u < 0.4:
                        band = renpy.render(renpy.displayable("tv/anim/band.png"), width, height, st, at)
                        scr.blit(band, (0, int(sh - (u / 0.4) * (sh + 36))))
            scr.blit(renpy.render(renpy.displayable("tv/anim/glass.png"), width, height, st, at), (0, 0))
            rv = renpy.Render(TV_W, TV_H)
            rv.blit(scr.subsurface((0, 0, sw, sh)), (sx, sy))
            rv.blit(renpy.render(renpy.displayable("tv/anim/bezel.png"), width, height, st, at), (0, 0))
            renpy.redraw(self, 1.0 / fps)
            return rv


## 当前格的高亮框：慢慢呼吸
transform hx_cursor_glow:
    alpha 1.0
    block:
        ease 0.8 alpha 0.55
        ease 0.8 alpha 1.0
        repeat
