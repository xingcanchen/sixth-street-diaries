<h1 align="center">六分街委托簿 · Zenless Proxy Diaries</h1>

<p align="center">
  绝区零同人 galgame · Helltaker 画风 · 非官方 · 免费 · 非商业
</p>

<p align="center">
  <a href="https://github.com/xingcanchen/sixth-street-diaries/releases/latest"><b>⬇ 下载 Windows 版</b></a>
</p>

| | |
|---|---|
| ![标题画面](docs/screenshots/title.jpg) | ![对话](docs/screenshots/dialogue.jpg) |
| ![白天的六分街地图](docs/screenshots/map.jpg) | ![空洞里的电视墙](docs/screenshots/hollow.jpg) |

> 游戏只有中文。English summary at the bottom.

## 这是什么

主角哲白天是录像店店长，晚上是绳匠法厄同，只通过邦布伊埃斯跟人说话。妮可和安比知道这个秘密，艾莲和朱鸢不知道，朱鸢还在追查法厄同。

- **一轮四周**：白天在六分街地图上挑地方见人，地图上标着今天谁在哪；晚上接绳网委托，带一位女主进空洞。
- **两项数值**：白天攒对店长的“好感”，晚上攒对法厄同的“信赖”。两样都够高，不知情的她会认出你。
- **说漏嘴**：选项里有时藏着说漏嘴的一句，选了会被怀疑；带不知情的她出委托也会让人起疑。怀疑攒满就是坏结局。
- **空洞**：玩法照着绝区零 1.0 的电视墙做。翻雪花电视、打以骸、开宝箱、坐电梯换层；53 种格子画面（含 13 种以骸）都是逐帧动画。四位女主各有专属的路：艾莲剪开铁丝网，妮可炸开裂墙，安比给机关通电，朱鸢撤掉治安局封锁线。
- **结局**：四条个人线，一共七个结局，没有死亡结局。打出任意结局会拿到“伊埃斯的记忆芯片”，二周目才能走后宫结局。
- **配音**：四位女主和玲的 1252 句台词都有配音，是用 AI 克隆的声音（不是官方配音，也不代表配音演员本人）。

## 下载和运行

到 [Releases](https://github.com/xingcanchen/sixth-street-diaries/releases/latest) 下载：

| 文件 | 说明 |
|---|---|
| `SixthStreetDiaries-1.0.1-win.zip` | 完整游戏，约 185 MB，带角色配音 |

1. 把压缩包整个解压（右键 → 全部解压缩），不要在压缩包里直接双击。
2. 双击 `SixthStreetDiaries.exe`。游戏没有数字签名，第一次打开时 Windows 可能提示“已保护你的电脑”：点“更多信息 → 仍要运行”。
3. 需要 64 位的 Windows 10 或更新的系统。没有 Mac、Linux、手机版。

## 操作

| 场景 | 操作 |
|---|---|
| 对话 | 鼠标左键、回车或空格推进；数字键 1–9 选选项；按住 Ctrl 快进读过的对话；PageUp 回退；右键或 Esc 打开菜单 |
| 六分街地图 | 鼠标点地点 |
| 空洞（电视墙） | 方向键或 WASD 移动（**只能用键盘**）；R 或右下角“撤离”主动撤离 |
| 全屏 | F 或 Alt+回车 |

几个提示：
- 三星委托的出口有精英以骸守着，第 2 周起要先在委托板上“改装伊埃斯”。
- 每周日给玲交房租，交齐了她会给伊埃斯装一个改件。
- 晚上休息能让风声小一些。

存档在 `%APPDATA%\RenPy\SixthStreetDiaries-1796239471`，游戏目录的 `game\saves` 里也有一份。换新版本时留着它们就能接着玩。

## 声明

- 非官方同人作品，免费、非商业。禁止倒卖或收费转载。
- 《绝区零》及其角色、世界观和游戏内使用的背景音乐，版权归 HoYoverse / miHoYo 所有。
  © All rights reserved by miHoYo. Other properties and any right, title, and interest thereof and therein (intellectual property rights included) not derived from Zenless Zone Zero belong to their respective owners.
- 立绘、CG、背景和电视墙动画由 AI 模型生成（NoobAI-XL 加本地训练的 LoRA、本地视频模型）。以骸图标用官方图鉴图片去底、改色制成，电视墙上的以骸动画由它们生成；六分街地图照着玩家整理的「六分街-地图一览」描绘；音效用 ffmpeg 合成。
- 角色语音为 AI 合成（CosyVoice 3 克隆音色），不是官方配音，也不代表配音演员本人。
- 剧本初稿：Gemini；代码和改稿：Claude Code；难度平衡：Codex。作者负责方向、剧本审校、美术挑选和试玩。
- 权利方如认为不妥，请开 Issue 联系，会及时下架。

## 关于这个仓库

仓库里是游戏的 Ren'Py 脚本（`game/*.rpy`）。图片、音频和字体不在仓库里，单独拿源代码跑不起来；要玩请下载 Releases 里的压缩包。

- 代码以 [MIT 许可](LICENSE) 发布，只限 `game/*.rpy` 里的代码；美术、音频、字体和一切《绝区零》相关内容不在许可范围内。
- 引擎是 [Ren'Py](https://www.renpy.org/) 8.5.3。This program contains free software licensed under a number of licenses, including the GNU Lesser General Public License. A complete list of software is available at https://www.renpy.org/doc/html/license.html
- 字体 Noto Sans SC 使用 SIL Open Font License 1.1，许可全文随压缩包附在 `OFL.txt`。

## English

An unofficial, free, non-commercial fan visual novel based on *Zenless Zone Zero*, drawn in a Helltaker-like style. By day you run the video store; by night you are the Proxy "Phaethon", taking commissions into the Hollow on a TV-wall board. Four heroines, seven endings. The game text is Chinese only. Windows 64-bit; download from [Releases](https://github.com/xingcanchen/sixth-street-diaries/releases/latest).

Art, CGs and animations were generated with AI models; the Ethereal icons are recoloured from official compendium art. Character voices are AI voice clones, not the official voice actors. Zenless Zone Zero and the in-game background music belong to HoYoverse / miHoYo. © All rights reserved by miHoYo. Other properties and any right, title, and interest thereof and therein (intellectual property rights included) not derived from Zenless Zone Zero belong to their respective owners. If you are a rights holder and object to anything here, please open an issue and it will be taken down.
