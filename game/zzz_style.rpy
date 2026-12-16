## 统一用 Noto Sans SC（OFL 开源字体）的粗体实例，更接近 Helltaker 的粗字感
style default:
    instance "Bold"

style title_logo:
    instance "Black"

style pz_num:
    instance "Black"

## 提示框（获得丁尼等）放到屏幕上方居中，Helltaker 配色，不挡左上角的空洞标题
style notify_frame:
    xalign 0.5
    ypos 190
    background Solid("#e8384f")
    padding (28, 10, 28, 10)
style notify_text:
    size 30
    color "#ffffff"
