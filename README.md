![ZEK Short Film Director · 短片导演与编剧](docs/cover.svg)

# ZEK 短片导演

拍短片的时候，你可能已经知道要拍什么了，唯独没想好第一镜。也可能片子都快剪完了，还有两秒钟怎么看都别扭。

这种时候就把手里的东西给它看，直接说你卡在哪儿。它能陪你想开头、写分镜，也能只改那两秒。

[下载 ZIP](https://github.com/ZEKKK666/zek-short-film-director/archive/refs/heads/main.zip) · [绿联 NAS 示例对话](examples/orange-jacket.md) · [English](README.en.md)

## 怎么用

把 ZIP 解压，用 Codex 打开能看到 `AGENTS.md` 的那层文件夹。用其他能读本地文件的 AI 助手也行，记得保留隐藏的 `.agents` 目录。

接下来就可以聊了。拿我做的绿联 DXP4800 GT 短片《Orange Jacket》举个例子。下面这三轮对话，你可以照着试。

**刚开始，连故事都没想好。**

> 先读 AGENTS.md。我想给绿联 DXP4800 GT 做一条 36 秒的横版产品片，重点是相册里怎么找照片。想把机身的三维动画和软件界面串起来。先给我两个开头，每个用两三句话讲清楚就行。

**挑个你喜欢的开头，让它往下写。**

> 就用那个“记得橙色外套，想不起文件名”的开头。帮我把 36 秒拆成分镜。每一镜多长、画面里发生什么、声音从哪儿进，都写上。

**等你有了粗剪，可以截两张图给它。**

> 这两张图是前后两个镜头。现在从搜索框里的星星一下跳到照片，有点断。能不能让它看起来像一个连续镜头？只改第 17 到 22 秒，音乐和前后镜头都别动。

[看看这三轮能拿到什么，附分镜节选和局部改稿 →](examples/orange-jacket.md)

手里已经有脚本，就从第二步开始。只想改一句台词，贴上那句和前后文就好。

这个仓库提供导演和编剧用的指令、参考资料和检索工具。写脚本用你自己的 AI 助手就行，不用装 Python。示例里的三维、合成和剪辑需要另外的制作工具。

## 想翻翻里面的资料？

[导演角色](.agents/agents/zek-short-film-director.md) · [创作技能](.agents/skills/hollywood-director-writer-agent/SKILL.md) · [67 个影片案例](.agents/skills/hollywood-director-writer-agent/references/canon-60-mechanism-atlas.md) · [17 份创作者方法分析](.agents/skills/hollywood-director-writer-agent/references/creator-method-atlas.md) · [19 条摄影美学决策](.agents/skills/hollywood-director-writer-agent/data/cinematic-aesthetics/decision-atoms.json)

<details>
<summary>可选 · 在本地检索摄影参考、校验资料</summary>

在项目根目录运行下面两条命令，需要 Python 3.11 或更新版本。第一条查和记忆、转场有关的摄影案例，第二条检查资料是否齐全。

```sh
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/aesthetic_db.py retrieve --brief "记忆 转场" --limit 2
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/validate_knowledge_base.py
```

</details>

## 反馈与授权

哪一步没得到你想要的结果？可以在 [Issues](https://github.com/ZEKKK666/zek-short-film-director/issues) 留个例子。换掉人名和项目细节就好，未公开的剧本和客户素材请留在本地。

© 2026 ZEK。保留所有权利，暂未授予开源许可。如需授权，请联系[作者](https://github.com/ZEKKK666)。引用作品的权利归各自权利人所有。
