[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> 本文为模型翻译，未经审校。

# Hakkı

**贾维斯是故事，Hakkı 是真的。** 没有战甲，没有全息投影，也没有磁性嗓音：它是一套给 Claude Code 用的"CEO 加工作台"机制，靠纯文本文件运行。

任务你只需说一遍。由哪个工作台、哪个会话、哪个代理来做，Hakkı 决定；它检查结果，再交给你一份报告。

## 精打细算用 token

省 token 是 Hakkı 的看家本领。它的 skill 里写着这些规则：

- 项目会话用较便宜的模型。
- 用量紧张时会话轮流工作；两个会话绝不写同一个文件。
- 文字杂活交给免费模型（`ucretsiz`）。
- 过长的历史用 `/compact` 压缩。
- 给会话发简短消息，一次只派一件事。
- 用一条便宜的命令核实结果。

**为什么不用语音？** 语音助手要把你的话转成文字，还要带着对话上下文走，这些都要花 token。在这里你直接打字：一句短话，没有语音这一层。两者的差距我们没有测量过，所以不会给你任何百分比。

## 先认识你

首次打开时，Hakkı 会逐个问最多六个简短问题（都可跳过）。固定角色有三个：Hakkı、招募、审计。招募按你的回答提议现成的工作台（没有合适的就新建）：先 2-3 个，需要更多就全部提议，逐个建立。未经你同意不建立；前一个完成第一项任务后才建下一个。跳过问题或说“以后再说”，就只有这三个角色。回答保存在 `~/.claude/skills/hakki/profil.md`，文件放在 `~/Hakki-isler`。

已安装过的用户：先运行下面的安装命令，再在仓库目录中运行下面这条。它只替换 `SKILL.md`，旧文件保存为 `SKILL.md.yedek`：

```bash
for f in skills/*/SKILL.md; do d=~/.claude/skills/${f#skills/}; [ -f "$d" ] && cp -n "$d" "$d.yedek"; cp "$f" "$d"; done
```

## 班底：谁做什么

### Hakkı 怎么干活

1. **接活。** 用一句话复述任务；只有确实不清楚时才问一个问题。
2. **盘点。** 手上有哪些工作台、会话和代理？
3. **做计划。** 谁做什么、按什么顺序、大概花多少。
4. **派活。** 同一时间只给会话派一件事。
5. **复核。** 关键和高危问题，它亲自在代码里再验证一遍。
6. **一份报告。** 什么做完了、什么在等、哪个决定归你。

缺代理时，它先看现役的，再翻你自己的存档（`~/.claude/agents-disabled`），挑合适的“录用”。存档里也没有就写一个新的，但会先问你。用不上的代理在每月盘点时回到存档。

### 工作台

| 工作台 | 主理人 | 做什么 | 这样叫它 |
|---|---|---|---|
| 软件 | Kerem (`yazilim-masasi`) | 在独立分支上写代码并测试。 | “Kerem，修一下这个错误。” |
| 教育 | Elif (`egitim-masasi`) | 课件、试题草稿、家长与学校信函。 | “Elif，备明天的课。” |
| 公益 | Hasan (`yardim-masasi`) | 基金会事务：募捐文案、捐赠人信函、记录汇总。不经手钱款。 | “Hasan，写一封感谢信。” |
| 财务 | Nur (`finans-masasi`) | 收支记录与汇总。不给投资建议，不动钱。 | “Nur，汇总本月。” |
| 安全 | Sina (`guvenlik-masasi`) | 漏洞、密钥泄露、付费锁、加固。默认先只读。 | “Sina，这个应用有漏洞吗？” |
| 设计 | Lale (`tasarim-masasi`) | 界面、品牌一致性、无障碍、图表。先给方向建议。 | “Lale，这个页面一看就是 AI 做的。” |
| 法务 | Faruk (`hukuk-masasi`) | 隐私政策、使用条款、合同草稿。不构成法律意见。 | “Faruk，看看隐私页面。” |
| 审计 | Zeynep (`denetim-masasi`) | 从头到尾检查：架构、安全、易用性、测试。 | “Zeynep，把这个网站扫一遍。” |
| 制作 | Kamil (`youtube-masasi`) | 为所有频道制作内容：选题、脚本、标题、封面、SEO、Shorts。不负责上传。 | “Kamil，给我找个视频点子。” |
| 分发 | Hilmi (`instagram-masasi`) | 把做好的内容包上传并定时发布到所有平台；管理日历和数据。不负责制作。 | “Hilmi，上传本周的内容包。” |
| 寻找客户 | Özer (`ozer-masasi`) | 给它一个网站、产品目录或文件夹：它弄清卖什么，寻找潜在买家，起草邮件和回复。绝不编造价格。 | “Özer，给这个网站找客户。” |
| 招募与代码库 | Rasim (`repo-masasi`) | 外部工具的重复、许可证和安全筛查；管理代理名册。 | “Rasim，这个仓库要不要？” |
| 营销 | Osman (`urun-masalari`) | 定价、竞品、商店页面、发布草稿。 | “Osman，看看价格。” |
| 游戏 | Selman (`urun-masalari`) | 游戏循环、经济系统、关卡节奏。不改代码。 | “Selman，关卡是不是太难了？” |

### 工作台顺序

Hakkı 把任务交给负责的人，定规矩，追问结果；他自己不制作，也不上传。

流程：**制作 → 检查 → 分发 → 检查。** 制作台（Kamil）为所有频道准备内容；检查代理在发布前过目；分发台（Hilmi）把内容上传到所有平台；`dagitim-dogrulayici` 在线上核对各平台是否一致。

- 每条内容都要在所有平台发布；缺一个，就不算完成。
- 制作台把内容包标记为“TAM”（完整）。标记 TAM 的包才会上传；没标记的退回制作台。

### 代理

| 代理 | 做什么 | 谁来调用 |
|---|---|---|
| `kaynak-dogrulayici` | 对照来源核查经文引用、引语、日期和人名；不改正文。 | 制作、Hakkı |
| `kullanici-test-uzmani` | 在模拟器里像第一次用的人那样操作应用，把卡住的地方配截图记下来。 | 设计、游戏 |
| `video-yapimcisi` | 根据通过的脚本用代码生成带配音和字幕的竖屏视频。 | 制作 |
| `video-elestirmeni` | 发布前按 15 项清单检测视频。 | 制作 |
| `icerik-yazari` | 写开场钩子、脚本、说明文字和置顶评论。 | 制作 |
| `stil-danismani` | 为视频或图片推荐 2-3 种风格（Lemo-Opuscar 需另行安装）。 | 制作 |
| `kamil-jr` | 每周几次扫描趋势，写一份附来源的简短报告。 | 制作 |
| `ozer-bulucu` | 从公开来源寻找潜在买家公司，并去除重复。 | 寻找客户 |
| `ozer-cevap` | 为一封客户邮件起草回复，只使用价格文件中的价格。 | 寻找客户 |
| `dagitim-dogrulayici` | 核对已上传和已定时的内容在所有平台是否一致，列出空缺的日子；只读。 | 分发、Hakkı |
| `panel-operatoru` | 维护可选的本地社交媒体面板及其计数脚本；不碰账号。 | Hakkı |
| `yazilimci` | 执行一个工单：独立分支、测试和构建；不推送。 | 软件 |
| `yukleyici` | 上传并定时发布一个经你批准的内容包，然后在定时列表中核对。 | 分发 |

工作台用到的部分 skill 和代理属于第三方，本仓库不附带。

### Hakkı 不做的事

- 不替你发帖或发消息；它写草稿，“发送”由你按。
- 不向应用商店上传应用。
- 不做 force push。
- 不在任何地方写出密钥或机密值。
- 你没说“安装”，它不装任何工具。

这些是写在 skill 文件里的规则，不是技术上的锁。权限设置仍然在你手里。

## 里面有什么

skill 文件、代理和页面都是土耳其语写的，只有 README 做了翻译。

| 文件夹 | 内容 |
|---|---|
| `skills/hakki/` | CEO skill、通用的"卡住时怎么办"流程、`duzeltmeler.py`（从会话记录里收集你自己写的消息；不用模型，不联网） |
| `skills/*-masasi/`, `skills/urun-masalari/` | 工作台：软件、教育、公益、财务、安全、设计、法务、审计、YouTube、Instagram、招募与代码库、寻找客户、营销与游戏 |
| `agents/` | 来源核查员、用户测试员、视频制作与评审、内容写手、风格顾问、Kamil Jr.、客户查找与回复写手、分发核对员、面板维护员、上传员 |
| `sablonlar/` | 空白记录和评分表模板、审计标准、"上线"规则示例 |
| `sayfalar/` | 本地 HTML 办公室页面（示例数据） |
| `panel/` | 可选的社交媒体面板：在一个本地页面上显示 YouTube、Instagram、Facebook 和 X 的已定时与已发布内容及数据。自带示例数据，无需密钥即可打开。安装说明：[panel/KURULUM.md](panel/KURULUM.md) |
| `araclar/ucretsiz` | 一个小脚本，通过本地路由器把文字杂活发给免费模型 |

值得借走的规则：从自己的存档里"招聘"代理并让它退役、"审查者不生产"、针对不可撤销操作的停止清单、以及卡住时固定的处理顺序。

## 安装

```bash
mkdir -p ~/.claude/skills ~/.claude/agents
```

```bash
cp -Rn skills/* ~/.claude/skills/
```

```bash
cp -n agents/*.md ~/.claude/agents/
```

```bash
cp -Rn sayfalar sablonlar/kayit.md sablonlar/zevk.md sablonlar/karne.md sablonlar/gorev-takvimi.md sablonlar/devir.md ~/.claude/skills/hakki/
```

```bash
mkdir -p ~/.claude/skills/hakki/denetim ~/.claude/skills/hakki/oneriler && cp -n sablonlar/standartlar.md ~/.claude/skills/hakki/denetim/
```

```bash
cp -n sablonlar/repo-kayit.md ~/.claude/skills/repo-masasi/kayit.md; cp -n sablonlar/kadro.md ~/.claude/skills/repo-masasi/
```

可选：把 `araclar/ucretsiz` 放到 `~/.local/bin/`。它需要本地的 [OmniRoute](KAYNAKLAR.md) 服务，以及 `~/.config/ucretsiz.env` 里的密钥。

然后把 `<kök>`（你的项目总目录）和 `<proje>`（单个项目）这两个占位符换成你自己的路径。

## 使用前请阅读

- `sablonlar/CLAUDE.md.ornek` 可以让会话**不经询问就 merge 和 push**。没读过就不要加。
- `duzeltmeler.py` 会读取你电脑上所有 Claude Code 会话记录。不要把它的输出发到任何地方。
- 法务工作台不提供法律意见。
- 第三方 skill、代理和工具不在本仓库中，见 [KAYNAKLAR.md](KAYNAKLAR.md)。装了 Hakkı 就用，没装就跳过。
- 部分规则依赖 Claude 桌面应用的会话工具（`list_sessions`, `send_message`）。
- `masalar.html` 和 `ofis.html` 从 Google Fonts 加载字体（SIL OFL）。想离线使用就删掉 `<link>` 那一行，系统字体会接手。

## 在其他工具中使用

为 Codex、Cursor、Antigravity、Gemini CLI 和 ChatGPT 准备了简短的入口文件。工作台规则可以带过去；向其他会话派活只有 Claude Code 支持。目前只试过 Antigravity，且只做了一次规划测试。安装方法与限制（土耳其语）：[KURULUM-DIGER.md](KURULUM-DIGER.md)。

## 隐私与数据

- **我们收不到任何数据。** Hakkı 没有服务器、没有遥测、没有分析统计，只是你电脑上的一些文件。本仓库中有三处会向外访问：打开 `masalar.html` 或 `ofis.html` 时会从 Google Fonts 加载字体；`ucretsiz` 的工作方式见下文；可选面板在你用自己的密钥配置后，会从 YouTube 和 Meta 的 API 读取你的数据。你安装的第三方工具，以及 Claude 替你做的事（网页搜索、`git push`、已连接的服务），适用它们各自的条款。
- **你输入的内容会发给你的 AI 提供商。** 你的消息和 Claude 读取的文件会发送给你所用账户的提供商（用 Claude 就是 Anthropic），并受其条款约束。
- **`ucretsiz` 是可选的。** 脚本只连接你本机上的路由器（`127.0.0.1`），再由路由器把文本转发给外部的免费模型服务。不要把密码、密钥或个人数据交给它。它会拒绝看起来像机密文件的文件名，但不检查内容。一旦安装，各工作台可能会自行把文字杂活发给它。
- **记录保存在你的磁盘上。** `kayit.md`、`zevk.md` 和 `karne.md` 是本地文件；当 Claude 读取它们时，内容和其他东西一样会发给你的提供商。如果你用 git 管理 `~/.claude`，请在其 `.gitignore` 中加入：

```gitignore
kayit.md
zevk.md
karne.md
.son-tarama
skills/hakki/oneriler/
skills/hakki/devir/
skills/**/profil.md
skills/**/kadro.md
skills/hakki/denetim/
skills/hakki/sayfalar/
```

`duzeltmeler.py` 在你的电脑上读取会话历史，脚本本身不发送任何内容，只把上次扫描时间写入 `.son-tarama`。但当 Hakkı 在会话里运行它时，输出会进入对话，也就会发给你的提供商。

## 许可证

MIT，见 [LICENSE](LICENSE)。

## 联系方式

问题和反馈: [info@cakapps.com](mailto:info@cakapps.com) · GitHub Issues
