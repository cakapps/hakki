[English](README.md) · [Türkçe](README.tr.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

> 本文为模型翻译，未经审校。

# Hakkı

**贾维斯是故事，Hakkı 是真的。** 没有战甲，没有全息投影，也没有磁性嗓音：它是一套给 Claude Code 用的"CEO 加工作台"机制，靠纯文本文件运行。

任务你只需说一遍。由哪个工作台、哪个会话、哪个代理来做，Hakkı 决定；它检查结果，再交给你一份报告。

## 精打细算用 token

省 token 是 Hakkı 的看家本领。它的 skill 里写着这些规则：

- 项目会话用较便宜的模型。
- 同一时间只有一个会话在干活。
- 文字杂活交给免费模型（`ucretsiz`）。
- 过长的历史用 `/compact` 压缩。
- 给会话发简短消息，一次只派一件事。
- 用一条便宜的命令核实结果。

**为什么不用语音？** 语音助手要把你的话转成文字，还要带着对话上下文走，这些都要花 token。在这里你直接打字：一句短话，没有语音这一层。两者的差距我们没有测量过，所以不会给你任何百分比。

## 里面有什么

skill 文件、代理和页面都是土耳其语写的，只有 README 做了翻译。

| 文件夹 | 内容 |
|---|---|
| `skills/hakki/` | CEO skill、通用的"卡住时怎么办"流程、`duzeltmeler.py`（从会话记录里收集你自己写的消息；不用模型，不联网） |
| `skills/*-masasi/`, `skills/urun-masalari/` | 工作台：安全、设计、法务、审计、YouTube、Instagram、招募与代码库、营销与游戏 |
| `agents/` | 来源核查员、用户测试员、视频制作与评审、内容写手、风格顾问、Kamil |
| `sablonlar/` | 空白记录和评分表模板、审计标准、"上线"规则示例 |
| `sayfalar/` | 本地 HTML 办公室页面（示例数据） |
| `araclar/ucretsiz` | 一个小脚本，通过本地路由器把文字杂活发给免费模型 |

值得借走的规则：从自己的存档里"招聘"代理并让它退役、"审查者不生产"、针对不可撤销操作的停止清单、以及卡住时固定的处理顺序。

## 安装

```bash
cp -Rn skills/* ~/.claude/skills/
```

```bash
cp -n agents/*.md ~/.claude/agents/
```

```bash
cp -Rn sayfalar sablonlar/kayit.md sablonlar/zevk.md sablonlar/karne.md ~/.claude/skills/hakki/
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

## 许可证

MIT，见 [LICENSE](LICENSE)。
