<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f" alt="license"></a> <a href="#从这里开始"><img src="https://img.shields.io/badge/install-Claude%20Code-1f2328" alt="install"></a> <a href="robotics-experiment/references"><img src="https://img.shields.io/badge/references-29-1f9bd1" alt="references"></a> <a href="README.md"><img src="https://img.shields.io/badge/language-English%20%7C%20%E4%B8%AD%E6%96%87-1f6feb" alt="language"></a></p>

<p align="center"><a href="#从这里开始">快速开始</a> · <a href="#为什么做这个">为什么</a> · <a href="#三个问题三种实验">例子</a> · <a href="#一次会话怎么进行">会话流程</a> · <a href="#让各个设备同步">同步</a> · <a href="#能测什么">能测什么</a> · <a href="#安全">安全</a> · <a href="#现状">现状</a> · <a href="README.md">English</a></p>

<p align="center"><img src="docs/figures/hero.png" alt="你说：我想测试我的软体夹爪。技能会问你想知道什么、预期是什么。一个发令信号之后，相机、夹爪和力传感器同时被记录。" width="100%"></p>

`robotics-experiment` 是给 Claude Code 这类编程智能体用的技能。你告诉它你想弄清楚什么，它帮你规划一个实物实验，安全地运行，记录全部数据，并检查结果。你不需要事先知道实验通常是怎么做的。

它是一套写下来的工作方法。你的装置需要什么代码，由智能体来写。

> 图中的文字目前只有英文，每张图下方的正文给出了对应的中文说明。

> [!NOTE]
> **适用范围。** 这个技能主要面向机器人实验，尤其是软体机器人、机构设计和运动（locomotion）实验，其中的例子、设备说明和危险源表都来自这些方向。它指导的是实验本身：规划、同步、记录、检查。对硬件本身怎么设计讲得很少，只有一篇关于[实验台架](robotics-experiment/references/rig-design.md)的简短说明。我希望把它扩展到其他领域，所以欢迎[访谈和反馈](#现状)。

## 从这里开始

把技能文件夹复制到智能体的技能目录：

```bash
mkdir -p ~/.claude/skills
cp -r robotics-experiment exp-* scientific-figure-making ~/.claude/skills/
```

打开一个新会话，用你自己的话描述实验。技能文件本身是英文的，但你可以用中文提问：

> 我想测试我的软体夹爪。我有一个手推的注射泵、一台厨房秤和我的手机

技能会先问几个简短的问题，然后根据你手头的东西提出一个测试方案。

## 为什么做这个

都到编程智能体的时代了，你还在手动点摄像头的录制键吗？还在和同学喊“三、二、一”，好让三个按钮同时按下去吗？想把实验自动化，又不放心让它自己跑？

下面这些情况，有没有哪一个很眼熟？

| 你现在的做法 | 你其实在替什么东西干活 | 最省事的第一步 |
|---|---|---|
| 用一个软件跟踪机器人，手动去调一个明明是数字控制的调压阀，手点录制，手写数值 | 两个设备之间的那根线，以及记录本 | 用一段短脚本去控制调压阀，并把每条指令连同时间记下来 |
| 在 Arduino 串口监视器里敲命令，旁边另外录像，再把数字手动复制出来、手动给文件起名 | 数据记录器、时钟和文件系统 | 几行代码打开同一个串口，把每一行连同时间戳写进文件 |
| 机械臂和称重传感器已经同步了，但每换一个物体、距离、深度都要手动改参数，失败一次就得全部重来 | 配置文件和流程编排器 | 把实验条件放进脚本读取的列表里，一行一次试验，失败了只重做那一次 |

详见 [stuck-patterns.md](robotics-experiment/references/stuck-patterns.md)。

大多数人卡住，不是因为不会写代码，而是因为没人告诉过他们：相机可以被触发，试验机有 API，一个便宜的位移台加一个传感器就能省掉一下午的手工操作。只会写代码的智能体解决不了这个问题，因为实验设计得不好，它照样会给你写出漂亮的代码。

## 三个问题，三种实验

下面是人们常带来的几类问题，以及技能会把它们带到哪里。

| 你问 | 搭起来的东西 | 仍然要你动手的 |
|---|---|---|
| “我有一个物体，想知道它在沙子里运动时受多大的力，表现是什么样？” | 位移台或机械臂按设定的深度和速度推动物体。力传感器和相机由同一个脚本记录，脚本按你批准的速度和深度逐个执行 | 每次试验之间把沙面整平，直到这一步也被自动化 |
| “我有一种软材料，想知道它的弯曲刚度，以及循环多少次会失效。” | 一块 Arduino、一个称重传感器和一个直线位移台。脚本把样品弯到设定位移，记录力，重复，每个循环都即时写入磁盘，力掉下来就停。旁边再放一台相机看着 | 装样品 |
| “我想知道我的机器人怎么游、怎么跑，以及换不同参数后有什么变化。” | 脚本把每组参数发给机器人，启动相机，记录，并以打乱的顺序跑完列表 | 把机器人放回起点 |

每种情况下，第一次会话都只做一次试验，由你检查，之后才重复。带接线的完整版本见 [examples.md](robotics-experiment/references/examples.md)。

## 一次会话怎么进行

一次会话从你的问题出发，先做一次检查过的试验，之后才做很多次。智能体负责规划、写代码和汇报。每次试验由一个普通程序来运行，决定由你来做。

<p align="center"><img src="docs/figures/loop.png" alt="会话循环分四行：提问、测试、查看、决定。六个浅色方框是由你做的决定。如果答案是否，就改一处再走一圈。" width="100%"></p>

三个习惯把整个流程串起来：

- **先看原始数据**：在看任何结果之前，你先看到每个通道未经滤波的数据
- **两次独立的确认**：“数据看起来对吗？”和“这回答了你的问题吗？”
- **一次只改一处**：每个新版本的实验方案都写明改了什么、为什么改

### 各个阶段

每个阶段都是一个独立的小技能，所以你可以从自己所处的位置开始。总入口技能保存规则，并把智能体引到合适的阶段。

| 阶段 | 技能 | 做什么 |
|---|---|---|
| 1 | [`exp-understand`](exp-understand/SKILL.md) | 弄清你想知道什么、手头有什么、预期是什么 |
| 2 | [`exp-build`](exp-build/SKILL.md) | 选模板，写出实验方案和一份供你审阅的短脚本 |
| | [`exp-sync`](exp-sync/SKILL.md) | 把所有设备放到同一个时钟上，并测出同步得有多好。也可以单独使用 |
| 3 | [`exp-test`](exp-test/SKILL.md) | 跑一次试验，把全部原始数据给你看 |
| 4 | [`exp-analyze`](exp-analyze/SKILL.md) | 画出能回答你问题的图，与预期对比，改进方案 |
| 5 | [`exp-sweep`](exp-sweep/SKILL.md) | 脚本按批准的列表重复试验，用于参数扫描和长时间运行 |
| 6 | [`exp-yolo`](exp-yolo/SKILL.md) | 由智能体自己选下一次试验。只在你要求时启用，并且要有严格的限位和急停 |

### 不确定该怎么测？

技能在设计之前会先查文献。你会拿到一页带链接的摘要：别人通常怎样采集这类数据，典型的关系和数值，以及这个领域拿什么来比较。这些内容成为预期结果和起始方案，照搬还是修改由你选。检索使用 `nature-literature-pipeline` 技能，需要另外安装。见 [literature-preflight.md](robotics-experiment/references/literature-preflight.md)。

## 它做多少由你定

这个技能是一套实验设计的思路，写成文字，让智能体带着你走一遍。它帮你起步，把实验设计得更好，并把手工操作降到最少，包括那些你以为没法同步、没法自动化的部分。分三档：

- **只给建议**：代码你自己写，或者继续用你已有的工具。技能帮你理清设计，告诉你哪些地方可以触发、自动化、同步，或者更省事地记录
- **一起搭**：智能体写脚本，你审阅，你运行
- **替我跑**：智能体写脚本，在你点头之后替你启动

你不必照技能描述的方式做。觉得有用的建议就拿走，其余的放下。无论哪一档，接触硬件的脚本都由你审阅，急停始终在你手里。

## 两条第一性原理

技能的其余部分都由这两条推出，顺序如下：

1. **同步。** 没有任何事情恰好在同一时刻发生。每个设备都在自己的时刻启动和采样，所以记录并不是“捕获”了发生的事，而是对它的近似。技能要做的是让这个近似好到足以回答你的问题，并告诉你它有多好。
2. **尽可能完整、尽可能统一地记录实验条件。** 以后你改了什么，之前的试验仍然是参照；当初没想到要控制的条件，也能从旧记录里找出来，而不用重做。

由这两条得出一个习惯：现场改进。趁装置还搭着的时候就看数据。

**台架比**（bench ratio）用来计分：在实验台前花的小时数除以得到的可用数据小时数。目标是 2 到 3。三处不大的损失乘起来就是一个很大的数：

<p align="center"><img src="docs/figures/exp-hour.png" alt="算例：三倍的试验时间、一点五倍的尝试次数和三轮实验，台架比是 13.5。一轮实验且大部分试验有效，台架比是 2.5。" width="100%"></p>

原因和对策见 [exp-hour.md](robotics-experiment/references/exp-hour.md)。

## 让各个设备同步

每个设备在发出启动命令后都有自己的延迟，重采样消除不了这个延迟。技能把两种方法结合起来：

- **发令枪**（starting pistol）：一个信号启动所有设备
- **场记板**（clapperboard）：每个设备的第一个信号表明它是什么时候开始的

<p align="center"><img src="docs/figures/sync.png" alt="一个发令信号之后，四个设备以不同的延迟开始。去掉延迟后，它们被放到同一个时钟上，实测样本和插值样本分别标出。" width="100%"></p>

在任何试验之前，[采样率与延迟测试](robotics-experiment/references/rate-latency-test.md)会测出你的装置在这方面做得怎么样。成块发送数据的传感器有[单独的规则](robotics-experiment/references/high-rate.md)。

## 能测什么

技能会问你控制什么、测量什么，然后从匹配的模板开始：

<p align="center"><img src="docs/figures/kinds.png" alt="三类实验：控制运动并测力的试验，带跟踪和机载传感器的移动机器人，以及用相机和输入对一个对象做特性表征。" width="100%"></p>

最小的版本是一台相机加上开始、试验、暂停和结束。见 [camera-only.md](robotics-experiment/references/camera-only.md)。

每个模板都会变成一份归你所有的实验方案。留空表示用默认值，想改哪条规则直接说，比如“重复五次”。安全规则和原始数据规则可以改得更严，但不能放松。

## 安全

> [!WARNING]
> 这个技能不能代替培训、实验室规定或安全负责人。

在给任何东西通电之前，技能会问：什么会动、会发热、会旋转、会发光、会爆裂或会电击。下面这些规则适用于每一种危险：

- 急停不依赖程序也能起作用，而且你要先测试它
- 程序崩溃或线缆脱落时，所有东西都会关闭
- 设备自带的限制由你来设置，比如安全平面和关节限位
- 在你确认这些限制并批准试验列表之前，任何东西都不会在无人看管的情况下运行

危险源表见 [safety.md](robotics-experiment/references/safety.md)。涉及人或动物的实验必须在采集任何数据之前获得批准，而且智能体绝不会启动这类实验。

## 里面有什么

| 文件夹 | 内容 |
|---|---|
| [`robotics-experiment/SKILL.md`](robotics-experiment/SKILL.md) | 总入口：规则、第一性原理和各阶段的地图 |
| `exp-*/` | 七个阶段技能，见[各个阶段](#各个阶段) |
| [`references/`](robotics-experiment/references) | 29 篇说明，需要时才读 |
| [`assets/`](robotics-experiment/assets) | 实验方案模板 |
| [`scientific-figure-making/`](scientific-figure-making) | Chen Liu 的绘图子技能 |
| [`docs/`](docs) | 本页的图和绘制它们的脚本 |

## 现状

这个技能已经可以用，并且在持续改进。欢迎提建议。

- **征集访谈。** 如果你的工作里实验很多，不管是机器人还是相近的方向，我想听听你是怎么做实验的、时间都花在了哪里。请[提一个 issue](https://github.com/dli-sys/robotics-experiential-skill/issues)联系我
- **扩展到更多种实验。** 技能目前从机器人和机械类装置出发，计划扩展到其他类型的实验，欢迎告诉我你的实验是什么样的
- **建议和纠错。** 设备说明写错了、漏了某种危险、某一步妨碍了你，都请[提 issue](https://github.com/dli-sys/robotics-experiential-skill/issues)

目前测试到什么程度：

- 在书面请求上做过两轮，只看第一条回复，每个请求跑一次。第一轮技能通过了 41 项检查中的 37 项，不用技能时是 29 项，评分的智能体和写技能的是同一个。第二轮由另一个智能体盲评，当前版本通过了 49 项中的 41 项
- 这两轮发现的已知问题：把几个问题捆在一句里问，以及第一条回复有时保留得太多
- 还没有在真实硬件上完整跑过一次会话。上一轮之后新增的部分尚未测试
- 危险源表和设备表来自一般知识，请以你设备的手册为准

## 作者

**Dongting Li**，加州大学圣地亚哥分校情境机器人研究所（Contextual Robotics Institute, CRI）博士后，实验机器人学研究者。

## 致谢与许可

- 本技能受 **袁一哲 (Yuan Yizhe)** 的 [nature-skills](https://github.com/Yuan1z0825/nature-skills)（Apache-2.0）启发。文献预检使用该合集中的 `nature-literature-pipeline` 技能，其署名作者为 Jiahao8595（MIT）。两者都没有包含在本仓库中
- `scientific-figure-making` 的作者是 **Chen Liu**，来自 [figures4papers](https://github.com/ChenLiu-1996/figures4papers)，采用 [CC BY-NC 4.0](scientific-figure-making/LICENSE) 许可。该文件夹的商业使用需要作者许可。见[署名说明](scientific-figure-making/ATTRIBUTION.md)
- 本页的设计使用了 [OpenDesign](https://github.com/nexu-io/open-design) 的 `frontend-design`、`impeccable-design-polish` 和 `writing-guidelines` 技能。它们没有包含在本仓库中
- 本仓库的其余内容采用 [MIT 许可](LICENSE)，不包括 `scientific-figure-making/`
