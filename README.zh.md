<p align="center">
  <img src="assets/compass-logo.png" alt="COMPASS Skills logo" width="760">
</p>

<h1 align="center">司南 COMPASS</h1>

<p align="center">
  <a href="https://github.com/dongshuyan/compass-skills/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/dongshuyan/compass-skills?style=for-the-badge&logo=github"></a>
  <a href="https://github.com/dongshuyan/compass-skills/forks"><img alt="GitHub forks" src="https://img.shields.io/github/forks/dongshuyan/compass-skills?style=for-the-badge&logo=github"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/dongshuyan/compass-skills?style=for-the-badge"></a>
  <img alt="Status alpha" src="https://img.shields.io/badge/status-alpha-orange?style=for-the-badge">
  <a href="https://linux.do/"><img alt="Linux.do" src="https://img.shields.io/badge/Linux.do-open--source-F59E0B?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

**司南：个性化 AI 任务总控 Skills 系统**  
**COMPASS: Personal Alignment Skills OS for AI Agents**

> **推荐先读：[使用 & 开发自己的 Skill 生态教程](https://dongshuyan.com/compass-skills/skill-writing-tutorial.html)**
>
> 从使用 `SKILL.md` 到搭建本地 Skill 系统，讲清楚最小结构、渐进披露、复用审计、AI 生成草稿、真实链路提炼和迭代验证。

COMPASS 当前公开 12 个本地 skills：7 个运行时协作 skills、2 个 run-history skill 工程 skills、2 个写作与表达 skills，以及 1 个本地招聘辅助 skill。仓库还包含一个可选的 Codex 会话标题插件，使用独立安装器。核心协作层围绕用户画像、任务图谱、同一 AI 对话内暂停续跑、跨对话续接、需求对齐和计划复查；`run-history` 双 skill 负责沉淀和升级 skill；`clear-communication` 负责按读者需要组织解释；`academic-humanizer` 负责自然、可信的学术表达；`assess-interview-candidate` 负责把获准处理的简历和岗位要求整理成可审计的候选人评估与离线面试报告。

当前公开版技能一览：

| Skill | 作用 |
| --- | --- |
| [`task-clarifier`](skills/task-clarifier/) | 在高成本、高歧义或高风险任务前，把目标、范围、证据、验收标准和风险边界对齐清楚。 |
| [`task-alignment`](skills/task-alignment/) | 对相关用户或可见 agent 消息先做自动对齐检查，只有存在具体疑点时才用按推荐顺序排列的四选问题追问。 |
| [`task-planner`](skills/task-planner/) | 把已确认的需求做成可展开的 HTML 计划，每个节点结束时记录验收结果，并按实测调整后续任务。 |
| [`task-forest`](skills/task-forest/) | 在当前 repo 内维护任务森林 / DAG，记录长期目标、依赖、进度、偏差、todo 和历史。 |
| [`pause-and-resume`](skills/pause-and-resume/) | 在最近的安全节点协作式暂停未完成任务，并在同一 AI 对话中根据精确检查点继续执行。 |
| [`session-handoff-prompt`](skills/session-handoff-prompt/) | 把当前 AI 对话压缩成可直接贴给新 AI 对话的续接 prompt。 |
| [`user-profile-keeper`](skills/user-profile-keeper/) | 在本地维护可审计、可纠错、可撤回的协作画像。 |
| [`run-history-skill-builder`](skills/run-history-skill-builder/) | 把已经跑通或反复打磨过的真实流程，打包成新的可复用 skill 或可审查设计方案。 |
| [`run-history-skill-upgrader`](skills/run-history-skill-upgrader/) | 自动根据真实执行、遇到困难、解决困难、验证结果和用户反馈等 session 信息，为已有 skill 先产出升级方案，并把这个过程组织成最简单的 skill 受控自我进化闭环；只有在明确批准后才执行修改。 |
| [`clear-communication`](skills/clear-communication/) | 按读者当前任务组织解释、汇报、比较和教程，保留事实、重要条件、证据强度和验证状态。 |
| [`academic-humanizer`](skills/academic-humanizer/) | 帮助撰写或修改中英文学术论文，去除公式化、空泛、机械重复和暴露生成过程的 AI 式表达，在保留事实、证据强度和论证逻辑的同时恢复自然的学术作者声音。 |
| [`assess-interview-candidate`](skills/assess-interview-candidate/) | 根据获准处理的简历与岗位要求，保留后台证据审计，并生成只有候选人简介、简历疑点和面试提问三个模块的离线 HTML；可显示经本地规范化的简历头像，并把受限履历年龄推算与评分严格隔离。 |

多 skill 仓库建议按需安装。相关消息先由 `task-alignment` 做自动对齐检查，没有具体疑点就静默继续，有疑点才追问；同一 AI 对话保留时使用 `pause-and-resume`；需要切换到新 AI 对话时使用 `session-handoff-prompt`。`run-history` 双 skill 面向其他 skills 的设计和维护，`clear-communication` 面向解释与信息组织，`academic-humanizer` 面向学术论文撰写过程中 AI 语气的预防，以及已有学术文本中 AI 语气的去除。

原始演示截图见 [assets/exp/show/](assets/exp/show/)，包含普通问答和显式调用需求澄清 Skill 的对话。这些截图用于说明交互，不构成模型性能对照评测。

## 快速理解

**自动路径：相关消息先做对齐检查。**
`$task-alignment` 会检查相关用户消息和当前对话中可见的 agent 更新是否改变目标、范围、方法、证据、格式、权限或验收。没有具体疑点时静默继续；发现信息缺失、逻辑接不上、方法与目标冲突或其他会影响对齐的疑点时，才提出 `Q1` 和 `A) B) C) D)`，其中 A 是首选并说明理由。它可以与 `clear-communication` 等适用 skill 同时使用；用户显式调用 `$task-clarifier` 时由手动澄清流程接管，避免出现两组重复问题。

**场景 1：任务开始前，先避免做错。**
当需求模糊、成本高或有安全风险时，用 `$task-clarifier` 把模糊想法整理成可执行需求：目标、范围、证据、验收标准和风险边界都写清楚。它会先识别哪些决策必须由用户决定，只在关键分叉上提问或要求确认；可查事实由 agent 自己从材料中补足。

这个 skill 的验收标准：

1. 用户能说清自己的目标和约束。
2. agent 能复述可执行的范围和下一步。
3. 用户能确认 agent 的理解没有偏离。

<details>
<summary>查看箱包购买需求对齐示例</summary>

整理自一次真实终端测试，省略 model 和运行状态行。

### 第 1 轮：模糊请求

**用户**

> 我要买个旅行箱，你告诉我一下哪个最好？

**$task-clarifier**

先把“最好”拆成能决策的条件：

1. **主要用途** — 这个旅行箱主要用来做什么，使用频率怎样？
   - 选项：短途出差、度假旅游、长期出行、日常频繁使用，或补充自己的情况。
   - 建议：先确认主要场景，因为它决定轻便度、尺寸和耐用性的取舍。
2. **预算范围** — 旅行箱从几百到几千元，预算会直接限制品牌和功能。
   - 选项：500 元以内、500-1500 元、1500-3000 元、3000 元以上，或补充预算。
   - 建议：1000-2000 元通常能兼顾耐用性和轻便性。
3. **“最好”的含义** — 最在乎轻便、耐用、容量、价格、品牌/外观，还是别的？
   - 建议：根据场景选择；短途出差偏轻便，长期出行偏耐用。

**用户回答**

> 商务出差，预算 1000-1500 元，优先耐用。

### 第 2 轮：缩小产品类型

**$task-clarifier**

前面的回答已经确定方向，但还有两个选择会改变推荐：

1. **出差地点和尺寸** — 国内还是国际，箱子是否需要能上飞机？
   - 建议：如果有上飞机的可能，20 寸更灵活。
2. **箱子材质** — 硬壳还是软壳？
   - 建议：既然耐用优先，硬壳更符合需求。

**用户回答**

> 国际国内通用，28 寸；硬壳。

### 第 3 轮：发现矛盾并澄清

**$task-clarifier**

这里有一个矛盾：用户说主要用于短途出差（1-3 天），但又选择 28 寸大箱子。28 寸通常用于长期出行或一次装很多东西；短途出差一般 20-24 寸就够了。

1. **28 寸的真实原因** — 是出差时间更长、想一箱多用，还是只是想买大的备用？
   - 建议：如果是一箱多用，28 寸合理；如果只是 1-3 天短途，20-24 寸更轻便。
2. **其他功能要求** — 是否需要防盗拉链、可扩展隔层等？
   - 建议：耐用优先时，基础功能达标即可。

**用户回答**

> 一箱多用，基础功能就行。

### 确认后的需求

**$task-clarifier**

> 你需要一个 28 寸硬壳旅行箱，预算 1000-1500 元。主要用于短途出差，但偶尔需要装更多东西做长期出行，希望一箱多用。优先级是耐用性，基础功能满足即可，国内国际都能用。

**待确认推断**

- 轮子顺滑度和拉杆手感重要，因为出差会反复推拉。
- 用户想一次买到位，所以耐用性是核心评估标准。
- 知名品牌更合适，因为这个价位段的质量和售后更稳定。

确认后，agent 再给出 3-4 个具体产品推荐。

</details>

**场景 2：任务进行中和结束后，维护任务树 / 任务森林。**
用 `$task-forest` 把当前对话分解成各个任务，并把每个任务的目标、进度、偏差、依赖、待办和决策写成 proposal。确认后生成树视图、DAG 视图、任务详情卡和推荐队列，让下一个 agent 或新 AI 对话继续时知道“这件事为什么做、做到哪、下一步做什么”。

**场景 3：临时离开时，在当前 AI 对话内暂停续跑。**
用 `$pause-and-resume` 让 agent 停在最近的安全节点，在当前对话中记录已完成内容、剩余工作、不可重复的副作用、运行中任务和恢复后的第一个动作，然后结束本轮。回来后只需在同一对话说“继续”；agent 会先核对可能变化的状态，再从检查点续跑。

**场景 4：上下文变长时，生成新 AI 对话续接 prompt。**
用 `$session-handoff-prompt` 把当前这轮对话里真正需要延续的目标、进展、约束和下一步，压缩成一段可直接复制给新 AI 对话的提示词，让新对话像接着原来的对话继续做事。它可以结合显式 transcript、workspace 证据和 `$task-forest` 导出；它只读任务森林，不改任务图。

**场景 5：长期协作中，保存本地协作画像。**
用 `$user-profile-keeper` 在本地保存可审计、可纠错、可撤回的协作画像。画像只记录用户确认或低敏的协作信号；secret、token、密码、私钥和验证码不进入画像。`$task-clarifier` 可读取低敏摘要来调整提问方式；没有画像时，它依然按当前上下文工作。

**场景 6：把已经跑通的流程沉淀成新 skill。**
用 `$run-history-skill-builder` 从真实对话、日志、文件、截图、artifact 和浏览器流程中提炼不变量、状态门、验证门和资源拆分，生成新的可复用 skill，或先给一个不落文件的设计方案。

**场景 7：根据真实运行反馈推动已有 skill 受控自我进化。**
用 `$run-history-skill-upgrader` 自动读取目标 skill 在真实执行中暴露出的困难、解决过程、验证结果和用户反馈等 session 信息，先给出结构化升级方案并停下；只有你明确批准该具体方案后，它才会修改已有 skill 文件。换句话说，只要周期性运行某个需要进化的 skill，持续积累这些真实 session 证据，再把它们交给 upgrader，就能形成一个最简单的 skill 受控自我进化闭环。

**场景 8：避免或去除学术论文中的 AI 语气。**
用 `$academic-humanizer` 撰写、审计或最小修改中英文学术文本。它识别公式化、空泛、机械重复、无来源拔高和暴露生成过程的 AI 式表达，同时保护命题、数字、引文、证据强度、否定、因果关系、比较对象和范围。目标是恢复自然、可信、符合学术共同体习惯的作者声音，显著降低读者将文本判断为 AI 生成的可能性；它不承诺所有读者都会作出相同的作者身份判断。

**场景 9：为招聘面试准备候选人评估和结构化问题。**
用 `$assess-interview-candidate` 完整读取获准处理的简历和岗位要求，保留可追溯的后台证据，同时给面试官生成简洁的三模块离线 HTML。页面支持把问题标成“可能要问”“一定要问”或“备选”，但不会自动录用、淘汰或给候选人排名。

`$task-forest` 导出的任务关系树和对话更新流程：

![task-forest tree demo](assets/task-forest-demo.gif)

这个 GIF 展示多次对话更新后，当前 repo 的任务森林逐步成型。

DAG 关系视图：

![task-forest live DAG view](assets/task-forest-live-dag.png)

任务详情、目的、要求、证据和调度建议：

![task-forest live detail view](assets/task-forest-live-detail.png)

用户画像与需求对齐的协作方式：

![司南用户画像与需求对齐流程](assets/profile-alignment-flow.zh.png)

## 为什么需要 COMPASS

长任务需要持续保存六类信息：

- **用户信息**：沟通偏好、风险边界、常见遗漏和长期协作方式。
- **任务全局**：当前动作属于哪个长期目标、依赖什么、推进到哪里。
- **目标关系**：当前任务和原始目的之间的贡献关系，以及是否出现偏移。
- **暂停检查点**：同一 AI 对话暂停时的安全停止位置、剩余工作、不可重复副作用和恢复后的第一个动作。
- **续接上下文**：新 AI 对话需要知道什么，才能不重放完整聊天记录也能继续推进。
- **执行计划**记录接下来要交付什么，以及上一次验收怎样改变了后续安排。

COMPASS 提供一套长期协作和 skill 演进流程：先读取用户协作画像，再查看任务森林；临时离开但保留当前 AI 对话时留下暂停检查点，需要换 AI 对话时生成续接 prompt，在行动前完成目标对齐；当某条流程已经跑通、值得沉淀，或某个现有 skill 需要根据真实 session 证据受控自我进化时，再进入 `run-history` 双 skill。

## 七个核心协作 skills + 五个扩展 skills

| 层 | Skill | 解决的问题 |
| --- | --- | --- |
| **知人** | [`$user-profile-keeper`](skills/user-profile-keeper/) | 本地维护可审计、可纠错、可撤回的用户画像，让 agent 了解用户偏好、风险确认方式和协作边界。 |
| **知事** | [`$task-forest`](skills/task-forest/) | 在 repo 内维护任务森林 / DAG，记录长期目标、子任务、依赖、进度、偏差、todo 和历史快照。 |
| **知停** | [`$pause-and-resume`](skills/pause-and-resume/) | 在同一 AI 对话中安全暂停未完成任务，保存精确检查点，并在用户回来后直接续跑。 |
| **知续** | [`$session-handoff-prompt`](skills/session-handoff-prompt/) | 把当前对话里真正需要延续的目标、进展、约束和下一步，压缩成可直接复制给新 AI 对话的提示词。 |
| **先对齐** | [`$task-alignment`](skills/task-alignment/) | 对每条相关消息做第一轮对齐检查，没有疑点就静默通过，有疑点才追问并在依赖工作前等待确认。 |
| **知向** | [`$task-clarifier`](skills/task-clarifier/) | 把模糊需求对齐成三方一致的执行契约：用户想清楚、agent 听准确、用户能确认没跑偏。 |
| **计划** | [`$task-planner`](skills/task-planner/) | 为已确认的目标安排阶段、依赖和验收。执行到节点结束时，按实测结果更新计划。 |
| **造技** | [`$run-history-skill-builder`](skills/run-history-skill-builder/) | 把已经跑通或反复打磨过的真实流程，抽成新的可复用 skill 包，或先生成不落文件的设计方案。 |
| **修技** | [`$run-history-skill-upgrader`](skills/run-history-skill-upgrader/) | 自动根据真实执行、遇到困难、解决困难、验证结果和用户反馈等 session 信息，为已有 skill 先产出结构化升级方案，并把这个过程组织成最简单的 skill 受控自我进化闭环；只有在明确批准后才执行修改。 |
| **明述** | [`$clear-communication`](skills/clear-communication/) | 按读者当前问题选取和组织信息，写清动作、原因、条件和下一步，并核对原意与证据范围。 |
| **润文** | [`$academic-humanizer`](skills/academic-humanizer/) | 在保留事实、证据强度、逻辑关系和学术语域的前提下，避免或去除中英文学术论文中的 AI 语气，恢复自然的学术作者声音。 |
| **识才** | [`$assess-interview-candidate`](skills/assess-interview-candidate/) | 把简历和岗位要求整理成可复核的岗位证据、核心疑点与结构化面试题，供有权限的招聘人员人工判断。 |

一句话理解：

```text
$user-profile-keeper 让 AI 知道“你是谁、怎么协作”。
$task-forest 让 AI 知道“任务在哪里、做到哪里、为什么做，以及有没有偏离总的目标”。
$pause-and-resume 让 AI 知道“当前对话停在哪里、回来后从哪里继续，以及哪些动作不能重复”。
$session-handoff-prompt 让 AI 知道“新对话怎样像接着原来的对话继续做事”。
$task-alignment 让 AI 先检查“这条相关消息有没有改变当前任务的理解”。
$task-clarifier 让 AI 知道“用户的需求到底是什么”。
$task-planner 把已确认的任务排成计划，随验收结果调整后续步骤。
$run-history-skill-builder 让 AI 知道“这条已经跑通的流程怎样被沉淀成新的 skill”。
$run-history-skill-upgrader 让 AI 知道“现有 skill 怎样根据真实 session 证据受控自我进化”。
$clear-communication 让 AI 知道“读者需要理解什么或做什么，以及怎样把关系讲清楚”。
$academic-humanizer 让 AI 知道“怎样在不改变学术命题的前提下避免或去除 AI 语气”。
$assess-interview-candidate 让 AI 知道“怎样用可核验材料准备一场聚焦岗位的人工面试”。
```

## 生态图

![司南 COMPASS 技能生态 DAG](assets/compass-system-map.zh.svg)

## 安装和 Agent 兼容

这些 skills 以 Markdown instructions 和 YAML frontmatter 为共同契约，不依赖云服务，也不上传用户数据。带脚本的 skills 使用 Python 标准库并按本地文件工作；`pause-and-resume` 只有一个 `SKILL.md`，不依赖操作系统路径、shell、网络、文件系统或外部工具。`assess-interview-candidate` 需要 Python 3.10 或更高版本：

- macOS / Linux：示例命令使用 `python3`。
- Windows：可使用 `py -3` 或 `python`。
- `$task-forest` 数据默认保存在当前 workspace 的 `.agent-workbench/task-forest/`。
- `$user-profile-keeper` 数据默认保存在用户目录下的 `.compass-skills/user-profiles/v1`，可用 `COMPASS_USER_PROFILE_HOME` 改到其他本地目录。
- 所有正式写入都在本地文件或本地 SQLite 内完成；没有网络上传、浏览器 cookie 读取、credential 读取或远程写入。

COMPASS 是一个 agent-agnostic 的 `SKILL.md` skills 包：凡是支持 `SKILL.md`、YAML frontmatter、Markdown instructions、可选 `scripts/` / `references/` 的 agent，都可以原生或近原生使用；暂不原生支持 skills 的 agent，可以通过根目录 [AGENTS.md](AGENTS.md) 做轻量适配。

README 统一用 `$skill-name` 表示显式点名。实际使用时可以采用宿主原生语法，例如 Codex 中的 `$pause-and-resume`、Claude Code 中的 `/pause-and-resume`；没有原生 skills 路由的 agent 可以按 [AGENTS.md](AGENTS.md) 直接读取 [`skills/pause-and-resume/SKILL.md`](skills/pause-and-resume/SKILL.md)。这个 skill 依赖宿主在多轮交互间保留当前 AI 对话，因此不能恢复已被杀死的进程、不可访问的对话历史或另一段新对话。

| Agent / 环境 | 推荐接入方式 |
| --- | --- |
| Codex | 复制 `skills/` 下需要的 released skill 目录到 Codex 可发现的 skills 目录，或作为 repo-local skills 使用；当前公开版共 12 个 skills。 |
| Claude Code | 复制 `skills/` 下需要的 released skill 目录到 Claude Code 的 custom skills 目录，或放入项目 skills 根目录；当前公开版共 12 个 skills。 |
| OpenClaw | 放入 workspace `skills/`、`.agents/skills` 或个人/托管 skills 目录；按 OpenClaw 的 skill precedence 生效。 |
| OpenCode | 保留本 repo 的 `skills/` 和 [AGENTS.md](AGENTS.md)，让 agent 通过 AGENTS 规则发现并读取对应 `SKILL.md`。 |
| 其他 agent | 只要能读取文件并运行本地脚本，就按 [AGENTS.md](AGENTS.md) 的通用协议加载：先读 `SKILL.md`，再按需读 `references/` 和运行 `scripts/`。 |

**Agent-assisted 安装 prompt**

把下面这段发给你正在使用的 AI agent。它应该先审查安全边界，再按当前 agent / harness 的真实安装路径复制 released skills；如果无法确定安装路径，只输出安装计划，不要猜路径写入。

```text
请安全安装 COMPASS Skills：

Repo: https://github.com/dongshuyan/compass-skills

目标：在确认安全性的前提下，安装这个 repo 里 `skills/` 下的全部 released skills。

要求：
1. 先读取并审查 README、SECURITY、AGENTS.md、每个 `skills/*/SKILL.md`、相关 `references/` 和 `scripts/`。
2. 确认没有上传用户数据、读取 credential / token / cookie、远程写入、全局配置修改或危险命令。
3. 识别当前 agent / harness 的本地 skills 目录和加载规则；如果无法可靠识别，只给安装计划，不要写入。
4. 只复制 `skills/` 下的 released skill 目录；不要复制 `.git`、运行缓存、用户画像、任务图、原始截图或本地环境文件。
5. 安装后运行可用的本地验证，例如 Python 编译检查和 `$task-forest` 导出回归；如果某项无法运行，说明原因和剩余风险。
6. 最后报告安装位置、已安装 skills、安全检查结果、验证结果，以及如何在 AI 对话中调用。
```

手动安装时，把 `skills/` 下需要的 released skill 目录复制到目标 agent 的本地 skills 目录；当前公开版共 12 个 skills。安装后可在 AI 对话中点名使用：

```text
$user-profile-keeper
$task-forest
$pause-and-resume
$session-handoff-prompt
$task-clarifier
$task-alignment
$task-planner
$run-history-skill-builder
$run-history-skill-upgrader
$clear-communication
$academic-humanizer
$assess-interview-candidate
```

候选人评估示例：

```text
请用 $assess-interview-candidate 根据我提供的候选人简历和岗位要求生成面试报告。

要求：完整读取材料；PDF 同时做文字提取和逐页视觉核对；后台保留证据与校验数据；面试官 HTML 只保留候选人简介、岗位相关简历疑点和 12–18 道可直接照读的问题。候选人主动提供的学校、工作和城市直接显示，缺失信息不推测；年龄、籍贯和婚姻状况不得进入岗位评分或招聘决定。所有文件只保存到我批准的本地目录。
```

## 清楚表达：clear-communication

`clear-communication` 帮助 agent 把材料组织成读者能理解、能使用的解释、进度汇报、方案比较、教程或文档。它要求保留事实、重要条件、证据强度和实际执行状态，适合处理内容准确却难读的说明，也适合把密集维护记录整理成使用者需要的内容。

技能包包含[写作流程](skills/clear-communication/SKILL.md)、[假设示例](skills/clear-communication/references/examples.md)、[来源说明](skills/clear-communication/references/sources.md)及原始许可声明。`agents/openai.yaml` 只提供可选界面元数据；写作流程本身没有脚本或外部服务依赖。

### 按项目或用户范围安装

只安装这一个 Skill，供当前项目中的 Codex 和 Claude Code 使用：

```bash
npx skills add dongshuyan/compass-skills --skill clear-communication -a codex -a claude-code
```

需要在当前系统用户的各项目中使用时，加上 `-g`：

```bash
npx skills add dongshuyan/compass-skills --skill clear-communication -a codex -a claude-code -g
```

手动安装时复制整个 Skill 目录，保留 `references/` 及其中的许可声明，并核对宿主实际使用的发现目录：

| 宿主 | 项目级目录 | 用户级目录 |
| --- | --- | --- |
| Codex | `.agents/skills/clear-communication/` | `<用户主目录>/.agents/skills/clear-communication/` |
| Claude Code | `.claude/skills/clear-communication/` | `<用户主目录>/.claude/skills/clear-communication/` |
| 其他 Harness | 该宿主配置的技能目录，或通过 [AGENTS.md](AGENTS.md) 加载 | 该宿主配置的用户技能目录 |

这里的用户主目录是操作系统用户的主目录。用户级全局安装仍在本机，只扩大到该用户的各项目，不会部署到其他机器或云端会话。两个宿主可以通过受支持的软链接共用一份内容；目标已有同名目录时，应先比较并保留自定义修改。安装后检查技能列表，当前会话尚未刷新时可新开会话。

### 手动点名和自动选用

Codex 中可以这样调用：

```text
$clear-communication 请向不写代码的同事解释下面的材料，保留重要条件，并区分已经完成和尚未验证的内容。
```

Claude Code 中使用原生调用方式：

```text
/clear-communication 请向不写代码的同事解释下面的材料，保留重要条件，并区分已经完成和尚未验证的内容。
```

Harness 是加载指令、提供工具并管理 agent 对话的运行环境，例如 Codex 和 Claude Code。这两个宿主可以把 Skill 的用途描述提供给模型，再由模型判断当前任务是否适用。本包保留默认的手动调用和自动选用能力；自动选用不等于每轮强制执行。

宿主控制技能是否可见以及调用策略。例如，Codex 可以通过 `agents/openai.yaml` 限制隐式调用，Claude Code 可以通过 `disable-model-invocation` 或技能设置限制自动调用。其他 Harness 按各自规则处理；没有原生技能路由时，可按 [AGENTS.md](AGENTS.md) 要求 agent 先读取 [SKILL.md](skills/clear-communication/SKILL.md)。

### 写作流程

1. 确定读者当前的问题，以及回答需要帮助他理解什么或做什么。
2. 从材料中提取必须保留的事实、条件、例外、数字、不确定性和验证状态。
3. 按任务排序：回答问题先给答案，教程按操作依赖排列，比较方案围绕决策差异展开。
4. 写清谁做什么、为什么这个事实支持这个结论；保留有用术语，并解释陌生术语在这里如何工作。
5. 对照材料核对：有没有漏条件、强化结论、指代不清，或让读者猜下一步。

这些是模型需要遵循的指引，没有程序强制固定步数或给可读性打分。示例帮助模型掌握取舍，实际效果仍要看输出。学术材料继续服从专业术语和证据约束；同时需要调整学术语气时，可以结合 `academic-humanizer` 使用。

### 例子：把维护记录写成上手说明

以下是假设例子。同事问刚装好的 NoteBox 怎么开始，手头材料是：

- 点击“新建笔记”即可写作，内容自动保存在当前浏览器；自动保存做过一次实际操作检查。
- 云同步按钮已放进界面，但服务尚未接通。
- 关闭窗口不会删除笔记，清除浏览器数据会删除本地笔记。
- 维护记录另列有 23 项本地检查、`sync_enabled=false`，以及下一版整理日志的计划。

整理后的说明可以是：

> 打开 NoteBox，点击“新建笔记”就能开始写。内容会自动保存在当前浏览器，自动保存已经做过一次实际操作检查。
>
> 云同步目前还不能用，因此暂时不能靠它在另一台设备上读取笔记。
>
> 关闭窗口不会删除笔记；清除浏览器数据会删除本地笔记。

这里先交代操作，再把保存位置、同步限制和删除后果讲清楚。内部字段和维护计数留在维护记录里，因为它们不改变这位读者当前的操作；审查维护质量时，这些细节可能重新成为必要信息。

### 可移植性、隐私和证据边界

Skill 正文面向能够读取并遵循 `SKILL.md` 的 Harness，没有绑定特定工具 API、shell、操作系统路径、网络服务或硬件接口。安装、发现、权限和上下文保留由宿主决定，可选的 OpenAI 界面元数据不构成其他宿主的运行依赖。

发布包只含通用规则、假设示例和来源说明，没有携带个人材料或本机用户路径。运行时输入材料仍按宿主的权限和数据规则处理。结构校验和安装检查能说明包是否有效、能否被发现，不能证明理解率改善或所有 Harness 下的行为效果。

## 本机会话标题：Agent Clarity

可选的 `clarity-session-titles` 插件随对话进展维护 `状态｜初始需求｜当前进展` 标题，并保留用户手动修改过的段。它包含 Skill、`UserPromptSubmit` 与 `Stop` 两条 Hooks，以及独立的范围安装器。某轮漏做标题核对时，Stop 最多要求补做一次。

在本仓库的本地副本中，选择一种范围：

```sh
# 当前 Codex home 下的所有目录
python3 scripts/title_plugin.py install --global

# 或一个已获 Codex 信任的 Git 项目
python3 scripts/title_plugin.py install --project /absolute/path/to/project
```

需要 Python 3.11+、Git 和兼容的本地 Codex。本插件已在 macOS 实测；根据使用的 POSIX 接口，预期兼容 Linux，但尚未在 Linux 运行验证，Windows 不支持。首次安装通常需要在同一 Codex home 的 `/hooks` 中审查插件的两条定义；检查 `status` 返回 `runtime_ready: true` 后才算入口就绪。前面的 `npx skills add` 用于安装 12 个通用 Skill，不会安装此插件或其 Hooks；插件内部的管理 Skill 依赖完整配套文件，不能单独复制安装。

[完整说明](docs/session-titles.md)包含安装、Codex/Harbor 共享设置、更新、卸载、来源和限制。共享模式需要显式绑定稳定的状态根，并让指定的 Codex home 加载同一插件市场、信任 Hooks；安装器不会自动发现或迁移账户。标题内容仍依赖 Agent 执行指令，API 回读成功也不能证明桌面侧栏立即刷新。

## 七个核心协作 skills

### $user-profile-keeper：本地用户画像

`$user-profile-keeper` 维护一个只保存在本机的用户画像。画像记录协作偏好、澄清方式、风险边界、能力边界和常见遗漏；secret、token、密码、私钥和验证码不得写入。`$task-clarifier` 只能读取低敏 `clarification_summary`，用于调整提问方式；没有画像时它也能正常工作。

**重要提醒：** `$user-profile-keeper` 是本地明文存储，没有经过任何加密处理。本系列 skills 的规则禁止上传、窃取或读取 credential；本地文件仍可能被同一台机器上的其他进程、备份系统或有权限的用户读取。请在充分理解风险后再使用，不要保存 secret、token、密码、私钥、验证码或高度敏感信息。

**首次构建画像 prompt**

```text
请用 $user-profile-keeper 初始化我的本地用户画像。

目标：通过本地问卷或当前上下文，建立一个可审计、可纠错、可撤回的用户画像。
边界：
1. 只保存到本机，不上传，不读取浏览器 cookie、token 或 credential。
2. 年龄、教育、职业、长期目标等 private 信息先进入待确认 proposal。
3. 不要把本次任务规则误当成长期画像。
4. 完成后告诉我：已写入哪些低敏信息，哪些进入 pending proposal，哪些被跳过。
```

**任意对话更新画像 prompt**

```text
请用 $user-profile-keeper 从当前对话更新我的本地用户画像。

请只提取对长期协作有价值的信息，例如沟通偏好、风险确认方式、常见遗漏、能力边界和隐私边界。
低敏、明确、无冲突的信息可以直接应用；推断性、private、敏感或冲突信息必须进入 proposal 等我确认。
不要保存 secret、token、密码、私钥、验证码或浏览器 session 信息。
```

### $task-forest：任务森林和进度总控

`$task-forest` 在当前 repo 内维护任务森林 / DAG，负责记录长期目标、子任务、依赖、进度、偏差、待办、决策和对话历史。导出的 HTML 可以离线查看树视图、DAG 视图、历史变化和待复核节点。

**构建或更新任务森林 prompt**

```text
请用 $task-forest 分析当前对话，并维护当前 workspace 的任务森林。

目标：把本轮对话中有长期价值的目标、任务、进度、偏差、风险、决策和 follow-up 写成 `$task-forest` proposal。
要求：
1. 先读取当前 `$task-forest` 的 list 和 todo；如果不存在就初始化。
2. 判断本轮工作服务哪个长期目标；找不到关系时不要硬挂，先问我或生成 question/risk。
3. 如果发现某个任务无法达成用户真实目的，记录偏差或提出替代方案。
4. 只保存 proposal，展示准备改什么；等我确认后再 apply。
5. apply 后运行 validate 和 export，并给出 HTML 路径。
```

### $pause-and-resume：当前 AI 对话内暂停续跑

`$pause-and-resume` 适用于用户主动告诉 agent“我要暂时离开，先暂停”的场景。它会停在最近的安全节点，把目标、已完成内容、当前停止位置、剩余工作、恢复后的第一个动作、不可重复动作和需要重新核对的运行状态写进当前对话，然后结束本轮。它不会为了暂停创建文件、commit 或新任务。

**暂停 prompt**

```text
请用 $pause-and-resume 在最近的安全节点暂停当前未完成任务。把精确续跑检查点留在当前对话中，不要创建 checkpoint 文件；告诉我回来后说“继续”，然后停止。
```

回来后在同一 AI 对话中直接说“继续”即可。agent 应先核对可能变化的文件、工作树、运行任务和外部副作用，再从检查点记录的第一个动作继续，避免重复已经完成的副作用。

### $session-handoff-prompt：新 AI 对话续接 prompt

`$session-handoff-prompt` 负责把当前对话里真正需要延续的目标、进展、约束和下一步，压缩成一段可直接复制给新 AI 对话的提示词，让新对话像接着原来的对话继续做事。它优先使用当前对话、用户明确提供的 transcript 或 log、当前 workspace 证据和 `$task-forest` 导出；默认输出 balanced 模式，也可以生成 minimal 或 full。

它有两个隐私模式：

- `privacy=local`：用于同一台机器的新 AI 对话，可以保留真实 workspace 路径，方便继续工作。
- `privacy=shareable`：用于公开分享、issue、外部交接或截图，会脱敏本地路径和 credential-like 字符串。

**生成续接 prompt**

```text
请用 $session-handoff-prompt 为当前对话生成一个 balanced 的新 AI 对话续接 prompt。

目标：让新 AI 对话不需要重放完整 transcript，也能继续当前任务。
要求：
1. 使用当前对话、我明确给出的文件、当前 workspace 证据，以及存在的 task-forest exports。
2. 只读 task-forest；不要保存 proposal，不要修改任务图。
3. prompt 使用我的语言；未知时默认中文。
4. 本机续接使用 privacy=local；如果我要公开分享，再改成 privacy=shareable 并先脱敏校验。
5. 先给可复制 prompt，再简短说明模式、来源和限制。
```

**代表性输出形态**

```text
你正在接手一个已经进行过多轮的 AI 对话。请按以下上下文恢复任务状态；如果当前文件或可验证证据与这里冲突，以当前证据为准。

【工作目录】
<workspace>

【用户目标】
把 session-handoff-prompt 作为 COMPASS 的正式 skill 接入，支持 macOS、Linux、Windows 和主流 agent。

【必须遵守的要求】
- [已验证] 内部说明用英文；交互和输出使用用户语言，默认中文。
- [已验证] 不读取 credential、cookie、浏览器 session 或无关私有日志。

【下一步】
1. 更新 README 和 manifest。
2. 运行 smoke test 和安全扫描。
3. 报告验证结果和剩余风险。
```

### $task-alignment：相关消息的自动对齐检查

`$task-alignment` 是日常交互的低打扰第一道检查。它只处理与当前任务有关的用户消息和当前对话中可见的 agent 更新，比较新消息是否改变目标、范围、方法、证据、格式、权限或验收。没有具体疑点时静默通过；发现缺失信息、逻辑或时间顺序接不上、方法与目标冲突、存在竞争性理解或其他会影响对齐的疑点时，才提出四选问题，使用 ASCII 的 `A) B) C) D)`，A 是首选并说明理由。它可以和 `clear-communication` 或其他适用 skill 同时使用。用户显式调用 `$task-clarifier` 时，由手动澄清流程接管，不重复输出第二组问题；任务开始后出现新的疑点，仍可重新打开对齐。

**自动对齐 prompt**

```text
请让 `$task-alignment` 对当前任务相关的消息做第一轮对齐检查。
没有具体疑点就静默继续；如果有疑点，指出哪一处信息缺失、逻辑接不上或方法值得讨论，并给出 Q1 和 A) B) C) D)，A 写首选及理由。它可以和其他适用 Skill 同时使用；如果我显式调用 `$task-clarifier`，不要再输出第二组澄清问题。
```

### $task-clarifier：需求对齐和风险门禁

`$task-clarifier` 是低打扰但强对齐的需求对齐入口。它把模糊想法对齐成三方一致的可执行需求：用户想清楚，agent 听准确，用户也能确认 agent 没理解偏。显式调用后，有疑点时每轮最多问三题，每题给四个按推荐顺序排列的选项。需求清楚时直接请你确认。如果另一种做法明显更符合你的目标，它会说明收益和代价，由你决定。比较方案只差一个关键事实时，可以先做一两次简短查证。更大范围的调查会先征得你的同意，具体任务也会等你确认后再执行。

如果安装了 `$user-profile-keeper`，`$task-clarifier` 可以读取低敏画像摘要，让提问方式更符合用户习惯；如果没有，它仍会根据当前上下文、文件和证据正常工作。

**通用使用 prompt**

```text
请用 $task-clarifier 对齐下面这个任务。

任务：...
材料：...
约束：用户拥有的决策先问我；能从文件、上下文或可靠来源判断的事实不要让我重复提供；只问会改变范围、方法、证据、格式、安全或验收的问题。
输出：有用户决定未确认时，先给最多 3 个关键问题和推荐答案；如果没有开放决定，则不提问题。无论哪种情况，都用 2-5 行复述你的理解并让我确认。
```

### task-planner 任务计划与节点复查

需求对齐后，用 [task-planner](skills/task-planner/SKILL.md) 生成可展开的本地 `plan.html`。小任务可以只有一个节点。大任务可以先打通框架，再分阶段补全功能。每个可执行叶子节点的预计用时上限为 6 小时。

批准执行后，代理在同一份 HTML 中标记进行中的工作。每个节点结束时写入实际结果、用时和复测方法。验收出现偏差时，页面上方显示调整后的计划，下方保留原先的预期和修改依据。辅助脚本需要 Python 3.9 或更高版本。

用下面的命令为当前用户的 Codex 和 Claude Code 安装。

```bash
npx skills add dongshuyan/compass-skills --skill task-planner -a codex -a claude-code -g
```

在 Codex 中输入 `$task-planner`，在 Claude Code 中输入 `/task-planner`。例如，可以说“把刚确认的需求做成 HTML 计划，我先看计划”。

## 能做什么

- 新 AI 对话结束时，把进度、偏差、决策和待办归入全局任务图。（用户可以自行做成 hook）
- 临时离开但保留当前 AI 对话时，在安全节点暂停；回来后只说“继续”，从检查点恢复并避免重复副作用。
- 上下文变长或需要切换 agent 时，生成可复制续接 prompt，让新 AI 对话带着目标、证据、状态和下一步继续。
- 当一个新任务找不到父节点或贡献关系时，也就是不知道当前对话为什么要做时，提醒用户重新确认目标，确保当前对话符合全局目标、不偏离。
- 在任务变复杂、变危险、变模糊时，先进入 alignment gate，避免返工和隐私风险。
- 让用户画像影响“怎么问”，当前上下文始终优先，历史偏好只作为参考。
- 在不增加事实、引文或作者经历的前提下，避免或去除中英文学术论文中的 AI 语气，并保护原有论证强度。
- 根据获准处理的简历与岗位要求，生成可审计的后台材料和便于现场使用、可标重点的离线面试报告。
- 为后续日报、周报、任务排序、习惯系统、多 agent 总控和 skill 升级提供结构化数据。

## 验证状态

本地发布包已运行代表性验证：

- `python3 skills/session-handoff-prompt/scripts/smoke_test_handoff.py --skill-dir skills/session-handoff-prompt`：验证 Codex compacted 事件投影、task-forest 只读摘要、本机 handoff 校验和 shareable 脱敏。
- `printf '%s\n' '本研究采用分层抽样。' | python3 skills/academic-humanizer/scripts/metrics.py - --json`：只读检查语言路由、过程残留和对立句式候选，不输出作者身份概率或质量分数。
- `python3 -m py_compile ...`：验证新增 Python 脚本语法。
- `skills.sh.json` 与各 Skill 的 `evals/evals.json` 均可解析为 JSON。
- `clarity-session-titles` 0.5.0 的 116 项标题、RPC、安装器与目录搬迁测试在 Python 3.11、3.14 上通过；Codex `0.165.0-alpha.1.2` 的隔离 home 中通过 22 项真实插件生命周期检查。`skills@1.5.25` 在当时的默认和 full-depth 模式下识别出 10 个通用 Skill，Codex 与 Claude Code 的通配符复制安装逐文件一致，未单独安装内部标题 Skill。这些检查未调用模型，也未验收桌面侧栏刷新，见[本次检查记录](PUBLICATION_AUDIT.md#2026-10-30-addition)。
- 使用 `skills@1.5.23` 时，当时的本地源码可被识别为 10 个 skills；`pause-and-resume` 已成功复制到临时 Codex 与 Claude Code skill 目录，两个 `SKILL.md` 副本与发布源逐字节一致。
- `clear-communication` 已通过包结构和 Skill 结构校验。临时安装到 Codex、Claude Code 项目目录后，6 个发布文件均与源码逐字节一致；Codex `0.163.0-alpha.10.2` 与 Claude Code `2.1.296` 的原生接口均能发现该项目 Skill。这项检查没有向模型发送实际任务。
- `pause-and-resume` 已通过 Skill 结构校验；公开文件与完成 Codex 暂停续跑行为测试时使用的源文件逐字节一致。
- `assess-interview-candidate` 的 83 项单元和公开包测试在 Python 3.11、3.14 上均通过；Skill 结构校验、Ruff、JSON、Python 3.10 语法、JavaScript 语法和离线报告契约校验也已通过。本轮照片布局升级尚未完成独立的真实浏览器视觉复核。
- Windows 与 Linux 兼容性通过路径、启动器、标准库、保留文件名和外壳无关规则约束；本轮没有在真实 Windows 或 Linux 主机上运行。

## 安全和隐私

COMPASS 的默认安全边界：

- 不联网、不上传用户画像、不读取浏览器 cookie、token 或 credential。
- `$user-profile-keeper` 默认是本地明文存储；它的边界是本地保存、可审计、可删除。它没有加密防护层，用户需要自行判断是否安装使用。
- 不把完整用户画像提供给普通 skill；只允许读取低敏 `clarification_summary`。
- `$task-forest` 的完整任务图保存在 repo-local 目录，不把节点正文写入全局 registry。
- `$pause-and-resume` 只把检查点留在当前 AI 对话，不为暂停单独创建文件；检查点只记录续跑所需的非敏感事实，不得暴露 secret。
- `$session-handoff-prompt` 默认只读；本机续接可以保留路径，公开分享前必须使用 shareable 脱敏和校验。
- `$academic-humanizer` 不增加事实、引文、机制或作者经历；可选指标脚本只读输入并输出描述性候选。
- `$assess-interview-candidate` 只处理获准材料和经过允许的公开职业信息；候选人资料保存在用户批准的本地案件目录，不上传。电话、邮箱和精确住址不进入面试官 HTML，年龄、出生地、籍贯、婚姻状况和地点信息不进入岗位评分、排序或录用决定。
- 删除、覆盖、发布、远程写入、credential、全局配置等高风险动作必须确认。
- HTML 导出是静态离线文件，不直接修改任务图。

更多检查见 [SECURITY.md](SECURITY.md)。

## Roadmap

![司南 COMPASS Roadmap 技能生态](assets/compass-roadmap-ecosystem.zh.png)

即将开源 / 计划接入：

- 本机代理控制室：汇总多个本地 agent 的运行、等待、卡住、风险和待 review 状态。
- 等待间隙任务路由：根据等待时间、精力、切换成本和 `$task-forest` todo 推荐可处理的小任务。
- 日报 / 周报 / 项目复盘：基于用户画像和任务森林生成更贴合用户目标的报告。
- 任务排序和 deadline planning：结合任务重量、用户能力、上下文切换成本和 deadline 推荐执行顺序。
- 健康习惯和节奏系统：用任务森林观察长期负载，帮助用户安排更可持续的工作节奏。

## 致谢

Agent Clarity 很大程度上参考并复用了 [panda-z519/agent-session-titles](https://github.com/panda-z519/agent-session-titles)，参考版本固定为 [2d931a54a736a57c23a3e9a7fcfca56031dfd5f3](https://github.com/panda-z519/agent-session-titles/tree/2d931a54a736a57c23a3e9a7fcfca56031dfd5f3)。我们复制了上游的三段解析、保护段选择与合并函数，改编了手动改名协调逻辑和 Skill 指导；三段式格式、分段保护与生命周期提醒模式均源自上游。

Agent Clarity 在此基础上增加了项目/全局范围的安装、更新与卸载，通过 Codex API 写入并回读，每轮核对与最多一次补做，范围切换与并发协调，以及显式的 Codex/Harbor 共享状态。COMPASS 接入补充了公开分发文档与验证，并让默认的通用 Skill 安装跳过内部管理 Skill。具体对应关系见[来源说明](docs/session-titles.md#sources-and-contribution)，插件内保留了[上游 MIT 许可原文](plugins/clarity-session-titles/LICENSES/agent-session-titles.txt)。

`clear-communication` 的设计参考了以下工作：

- [GPT with Taste](https://github.com/NB-Corp/gpt-with-taste/tree/079fb262b4d7932515ba4e6341fd57b6f2122f4a)：从读者当前任务出发组织信息，省去不影响理解或操作的过程汇报。
- [plain-english](https://github.com/Tradelord223/plain-english/tree/d108f2b61544cdabb33cd67f6365faf3f51259a9)：保留原意、确定性、条件、执行状态和精确技术标识。
- [International Plain Language Federation 的定义（由 Clarity 机构页面转载）](https://www.clarity-international.org/)：从读者能否找到、理解和使用所需信息来评价表达。
- [plain-writing-skill](https://github.com/docwriter-org/plain-writing-skill/tree/f0d3630983ac7a82aa580f1c1509d72df739ee12)：同任务配对对照与匿名评审的评测组织方式。
- [Agrawal 与 Carpuat，TACL 2024](https://aclanthology.org/2024.tacl-1.24/)：用阅读理解问题辅助检查改写后的意义保留。

[来源说明](skills/clear-communication/references/sources.md) 区分了改编的写作原则和评测方法参考。Skill 包保留原始 MIT 许可声明，入口见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。这些来源本身不能证明当前 Skill 的效果。

## 开源许可证

本项目使用 MIT License，见 [LICENSE](LICENSE)。

## 社区讨论

- 当前 repo 已经分享开源至 [Linux.do](https://linux.do/)。

## Star 趋势

<a href="https://www.star-history.com/?repos=dongshuyan%2Fcompass-skills&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=dongshuyan/compass-skills&type=date&theme=dark&legend=top-left&sealed_token=ajhWVt2plnutoF4MD46b_S2ubeT0JeSS9odrIX5tNCKKNTN3ewXPpRSdOknfBzsUZozj47FDTaUzfVv-xY9hMUekFfG68Ix9WXqHLufTnF-ClWcDSNbKrVDOgpHLTBpOhbn92V7J6J1dwCO-I_-SP_0rrTt9KAhmf6jEMZMrdQdVCMP2vOKgl9sx7aH0" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=dongshuyan/compass-skills&type=date&legend=top-left&sealed_token=ajhWVt2plnutoF4MD46b_S2ubeT0JeSS9odrIX5tNCKKNTN3ewXPpRSdOknfBzsUZozj47FDTaUzfVv-xY9hMUekFfG68Ix9WXqHLufTnF-ClWcDSNbKrVDOgpHLTBpOhbn92V7J6J1dwCO-I_-SP_0rrTt9KAhmf6jEMZMrdQdVCMP2vOKgl9sx7aH0" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=dongshuyan/compass-skills&type=date&legend=top-left&sealed_token=ajhWVt2plnutoF4MD46b_S2ubeT0JeSS9odrIX5tNCKKNTN3ewXPpRSdOknfBzsUZozj47FDTaUzfVv-xY9hMUekFfG68Ix9WXqHLufTnF-ClWcDSNbKrVDOgpHLTBpOhbn92V7J6J1dwCO-I_-SP_0rrTt9KAhmf6jEMZMrdQdVCMP2vOKgl9sx7aH0" />
 </picture>
</a>
