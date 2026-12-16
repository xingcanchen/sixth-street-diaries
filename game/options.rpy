## 此文件包含有可自定义您游戏的设置。
##
## 以“##”开头的语句是注释，您不应该对其取消注释。以“#”开头的语句是注释掉的代码，
## 在适用的时候您可能需要对其取消注释。


## 基础 ##########################################################################

## 用户可读的游戏名称。此命令用来设置默认窗口标题，并且会在界面和错误报告中出
## 现。
##
## 带有 _() 的字符串表示其可被翻译。

define config.name = _("六分街委托簿")


## 决定上面给出的标题是否显示在标题界面屏幕。设置为 False 来隐藏标题。

define gui.show_name = True


## 游戏版本号。

define config.version = "1.0.1"


## 放置在游戏内“关于”屏幕上的文本。将文本放在三个引号之间，并在段落之间留出空
## 行。

## 公开发布版（1.0.1）加上署名、版权声明和 AI 说明。是否带配音看语音文件在不在
## （无配音版不带 game/voice.rpa；把配音包里的 voice.rpa 放进 game 文件夹，重启后就有）。
init -1 python:
    def _ssd_has_voice():
        return any(f.startswith("audio/voice/") and f.endswith(".ogg") for f in renpy.list_files())

define gui.about = "\n\n".join(_p(s) for s in [
    "非官方同人作品，免费、非商业。禁止倒卖或收费转载。",
    "《绝区零》及其角色、世界观和游戏内使用的背景音乐，版权归 HoYoverse / miHoYo 所有。",
    "{font=fonts/NotoSansSC-VF.ttf}©{/font} All rights reserved by miHoYo. Other properties and any right, title, and interest thereof and therein (intellectual property rights included) not derived from Zenless Zone Zero belong to their respective owners.",
    "作者负责方向、剧本审校、美术挑选和试玩。剧本初稿：Gemini；代码和改稿：Claude Code；难度平衡：Codex。",
    "立绘、CG、背景和电视墙动画由 AI 模型在作者电脑上生成。以骸图标用官方图鉴图片去底、改色制成，电视墙上的以骸动画由它们生成。六分街地图照着玩家整理的「六分街-地图一览」描绘。音效用 ffmpeg 合成。",
    ] + (["角色语音为 AI 合成（克隆音色），不是官方配音，也不代表配音演员本人。"] if _ssd_has_voice() else []) + [
    "字体：Noto Sans SC（SIL Open Font License 1.1，见游戏目录里的 OFL.txt）。",
    "项目主页：github.com/xingcanchen/sixth-street-diaries。权利方如认为不妥，请在那里留言，会及时下架。",
    ])


## 在构建的发布版中，可执行文件和目录所使用的短名称。此处仅限使用 ASCII 字符，并
## 且不能包含空格、冒号或分号。

define build.name = "SixthStreetDiaries"


## 音效和音乐 #######################################################################

## 这三个变量控制哪些内置的混音器会默认显示给用户。将其中一个设置为 False 将隐藏
## 对应的混音器。

define config.has_sound = True
define config.has_music = True
define config.has_voice = _ssd_has_voice()


## 为了让用户在音效或语音轨道上播放测试音频，请取消对下面一行的注释并设置播放的
## 样本声音。

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## 将以下语句取消注释就可以设置标题界面播放的背景音乐文件。此文件将在整个游戏中
## 持续播放，直至音乐停止或其他文件开始播放。

# define config.main_menu_music = "main-menu-theme.ogg"


## 转场 ##########################################################################
##
## 这些变量用来控制某些事件发生时的转场。每一个变量都应设置成一个转场，或者是
## None 来表示无转场。

## 进入或退出游戏菜单。

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## 各个游戏菜单之间的转场。

define config.intra_transition = dissolve


## 载入游戏后使用的转场。

define config.after_load_transition = None


## 在游戏结束之后进入主菜单时使用的转场。

define config.end_game_transition = None


## 用于控制在游戏开始标签不存在时转场的变量。作为替代，在显示初始化场景后使用
## with 语句。


## 窗口管理 ########################################################################
##
## 此命令控制对话框窗口何时显示。若为 show，对话框将总是显示。若为 hide，对话框
## 仅在对话出现时显示。若为 auto，对话框会在 scene 语句前隐藏，并在有新对话时重
## 新显示。
##
## 在游戏开始后，可以用 window show、window hide 和 window auto 语句来改变其状
## 态。

define config.window = "auto"


## 用于显示和隐藏对话框窗口的转场

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## 默认设置 ########################################################################

## 控制默认的文字显示速度。默认的 0 为瞬间，而其他数字则是每秒显示出的字符数。

default preferences.text_cps = 0


## 默认的自动前进延迟。数字越大，等待时间越长，有效范围为 0 - 30。

default preferences.afm_time = 15


## 存档目录 ########################################################################
##
## 控制 Ren'Py 放置游戏存档的特定操作系统目录。存档文件将放置在：
##
## Windows：%APPDATA\RenPy\<config.save_directory>
##
## Macintosh：$HOME/Library/RenPy/<config.save_directory>
##
## Linux：$HOME/.renpy/<config.save_directory>
##
## 该语句通常不应变更，若要变更，应为有效字符串而不是表达式。

define config.save_directory = "SixthStreetDiaries-1796239471"


## 图标 ##########################################################################
##
## 在任务栏或 Dock 上显示的图标。

define config.window_icon = "gui/window_icon.png"


## 构建配置 ########################################################################
##
## 此部分控制 Ren'Py 如何将您的项目转变为发行版文件。

init python:

    ## 以下函数接受文件模式。文件模式不区分大小写，并与基础目录的相对路径相匹
    ## 配，包括或不包括 /。如果多个模式匹配，则使用第一个模式。
    ##
    ## 在一个模式中：
    ##
    ## / 是目录分隔符。
    ##
    ## * 匹配所有字符，目录分隔符除外。
    ##
    ## ** 匹配所有字符，包括目录分隔符。
    ##
    ## 例如，“*.txt”匹配基础目录中的 txt 文件，“game/**.ogg”匹配游戏目录或任何子
    ## 目录中的 ogg 文件，“**.psd”匹配项目中任何位置的 psd 文件。

    ## 将文件列为 None 来使其从构建的发行版中排除。

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## 制作素材、工具、文档、测试截图都不进发行版（只发 game/ 和引擎）。
    for _d in ("art", "audio", "docs", "tests", "tools", "voice_src", ".git"):
        build.classify(_d + "/**", None)
    build.classify("*.md", None)
    build.classify("*.bat", None)
    build.classify("*.rpy", None)               # 根目录下的零散草稿，游戏用的都在 game/ 里
    build.classify(".gitignore", None)
    build.classify("game/cache/**", None)
    build.classify("game/saves/**", None)
    build.classify("game/**/__pycache__/**", None)
    build.classify("game/testcases.rpy*", None)  # 自动测试只在开发时用
    build.classify("game/SourceHanSansLite.ttf", None)  # SDK 自带的字体，游戏没用到

    ## 角色语音单独打成 game/voice.rpa：发行时可以整包带上，也可以拿掉另做配音包
    build.archive("voice", "all")
    build.classify("game/audio/voice/**", "voice")

    ## 若要封装文件，需将其列为“archive”。图片、声音、剧本打进 archive.rpa，发行目录干净些。

    build.classify("game/**.png", "archive")
    build.classify("game/**.jpg", "archive")
    build.classify("game/**.webp", "archive")
    build.classify("game/**.ogg", "archive")
    build.classify("game/**.opus", "archive")
    build.classify("game/**.ttf", "archive")
    build.classify("game/**.otf", "archive")
    build.classify("game/**.rpyc", "archive")
    build.classify("game/**.rpy", None)

    ## 匹配为文档模式的文件会在 Mac 应用程序构建中被复制，因此它们同时出现在 APP
    ## 和 ZIP 文件中。

    build.documentation('*.html')
    build.documentation('*.txt')


## 执行应用内购需要一个 Google Play 许可密钥。许可密钥可以在 Google Play 开发者
## 控制台的“Monetize” > “Monetization Setup” > “Licensing”页面找到。

# define build.google_play_key = "..."


## 与 itch.io 项目相关的用户名和项目名，以 / 分隔。

# define build.itch_project = "renpytom/test-project"
