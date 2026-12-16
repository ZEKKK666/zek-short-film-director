![ZEK Short Film Director · 短片导演与编剧](docs/cover.svg)

# ZEK 短片导演

**把一句「她舍不得搬走」，写成演员知道怎么演、摄影知道怎么拍的一场戏。**

[English](README.en.md) · [看完整分镜](examples/one-more-mark.md) · [下载项目 ZIP](https://github.com/ZEKKK666/zek-short-film-director/archive/refs/heads/main.zip) · [反馈](https://github.com/ZEKKK666/zek-short-film-director/issues)

## 给它一句话

> 一个人退租，要把墙刷白。60 秒，一位演员，不哭，不用对白和闪回。怎么拍出她舍不得走？

**《再量一次》**

滚筒在一截铅笔线前停住。门边的墙上，从她三岁起，每年都有一条。

她找了条和墙一样高的纸，把线一条条抄下来。抄到十七岁，她脱了鞋。

背贴墙，书搁在头顶。她忍不住回头看，书歪了。

这次她没回头。摸着书底，给自己添了一笔。

滚筒终于越过那截铅笔线。

[读两个结尾、七个镜头和现场收声设计 →](examples/one-more-mark.md)

## 第一次用

1. [下载 ZIP](https://github.com/ZEKKK666/zek-short-film-director/archive/refs/heads/main.zip) 并完整解压。保留隐藏的 `.agents` 目录。
2. 用 Codex 或能读取本地文件的 AI 助手打开含有 `AGENTS.md` 的文件夹。
3. 发出下面这段话。把场地、演员和时长换成你手里有的条件。

```text
先读 AGENTS.md，按短片导演的方式工作。
我有一间空房、一名演员和一桶白漆。她今天退租，舍不得走。
60 秒，无对白，不能拍回忆。给我两个结尾，选一个写成分镜。
每镜写清时间、动作、声音，以及观众在这一刻才明白的事。
```

接着试一句「只剩半小时拍摄，压成四镜，保留书歪了的瞬间」。看看它怎么取舍。

项目提供导演指令、创作参考和本地检索工具。写剧本只需你自己的 AI 助手，无需安装 Python。模型和费用由所用平台决定。这里交付文本和拍摄方案，视频生成与剪辑需要另接工具。

## 手里已经有一稿？

| 你的问题 | 可以直接这样问 |
| --- | --- |
| 人物一直在解释 | 删掉他说自己后悔的那句话。用他第二次拿起钥匙时的动作补回意思。 |
| 反转靠字幕 | 哪一条信息给早了？只换两个镜头的顺序，先别改台词。 |
| 现场拍不出来 | 两个演员只能分开拍。把争吵改成一场不需要同框的戏，标出声音先进入的地方。 |
| 镜头很美，情绪没到 | 只许换一次机位。在哪个动作后靠近人物最有效？给一个反例。 |

## 打开导演工具箱

从 [角色](.agents/agents/zek-short-film-director.md) 进入 [创作技能](.agents/skills/hollywood-director-writer-agent/SKILL.md)。工具箱含 34 份参考文档，收录 [67 个影片案例](.agents/skills/hollywood-director-writer-agent/references/canon-60-mechanism-atlas.md)、[17 份创作者方法分析](.agents/skills/hollywood-director-writer-agent/references/creator-method-atlas.md) 和 [19 条摄影美学决策](.agents/skills/hollywood-director-writer-agent/data/cinematic-aesthetics/decision-atoms.json)。案例含剧透。

想查「回忆一定要加滤镜吗」？在仓库根目录用 Python 3.11+ 运行以下可选命令。查询和校验仅使用标准库。

```sh
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/aesthetic_db.py retrieve --brief "记忆 转场" --limit 2
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/validate_knowledge_base.py
```

第一条会查到《降临》的摄影分析。可以据此做一次试拍，保持光线和调色不变，只改摄影机跟人物的距离。第二条检查资料结构和引用，无法评判一场戏好不好看。

## 反馈与授权

欢迎在 [Issues](https://github.com/ZEKKK666/zek-short-film-director/issues) 分享脱敏后的创作难题、预期和实际效果。请勿提交未公开剧本、客户素材或账号信息。

© 2026 ZEK。项目目前公开展示，保留所有权利，暂未授予开源许可。需要项目授权，请通过 [GitHub](https://github.com/ZEKKK666) 联系作者。引用作品及相关权利归各自权利人所有。
