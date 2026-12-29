<p align="center">
  <a href="https://github.com/NousResearch/hermes-agent">
    <img src="assets/hermes-agent-banner.png" alt="Hermes Agent" width="800">
  </a>
</p>

<p align="center">
  <a href="https://github.com/NousResearch/hermes-agent">Hermes Agent</a>
  ·
  <a href="https://github.com/0xNyk/awesome-hermes-agent/blob/main/assets/BRAND.md">品牌资源</a>
</p>

# Awesome Hermes Agent

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Validate](https://github.com/0xNyk/awesome-hermes-agent/actions/workflows/validate.yml/badge.svg)](https://github.com/0xNyk/awesome-hermes-agent/actions/workflows/validate.yml)

> 翻译自 [awesome-hermes-agent](https://github.com/0xNyk/awesome-hermes-agent) 库，本仓库持续同步更新。
>
> 面向 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 的精选技能、工具、集成与资源清单 —— 这是来自 [Nous Research](https://nousresearch.com) 的自我改进 agent。

Hermes Agent 是由 Nous Research 维护的开源 agent。Awesome Hermes Agent 是 0xNyk 围绕它建立的独立开源目录，收录可选的技能、插件、记忆提供方、交互界面（surfaces）与桥接工具。本目录并非 Nous Research 官方项目。

<p align="center">
  <img src="assets/runtime-map.jpeg" alt="Hermes 运行时与可选生态分层" width="800">
</p>

> 生态状态（最后审查时间：2026-07-16）
> - Hermes Agent: [v0.18.2 (v2026.7.7.2)](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.7.7.2)
> - 核心仓库: [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
> - 发布版本: [Hermes releases](https://github.com/NousResearch/hermes-agent/releases)

---

<a id="where-do-i-start"></a>
## 从哪里开始？

从零到高效使用的三步路径：

1. **跑起来 Hermes：** 按照[官方文档快速开始](https://hermes-agent.nousresearch.com/docs/)操作（安装、CLI、第一次对话）。
2. **添加技能：** [wondelai/skills](https://github.com/wondelai/skills)（覆盖面广的技能库）或 [litprog-skill](https://github.com/tlehman/litprog-skill)（文学化编程）。
3. **添加交互界面：** [hermes-workspace](https://github.com/outsourc-e/hermes-workspace)（Hermes GUI）或 [mission-control](https://github.com/builderz-labs/mission-control)（fleet / 调度仪表盘）。

然后浏览下面的完整列表。每个资源都带有成熟度标签：

<p align="center">
  <img src="assets/start-path.jpeg" alt="先跑通一次 Hermes 对话，再逐层叠加生态组件" width="800">
</p>

| 标签 | 含义 |
|-----|------|
| **production** | 稳定、文档完善、持续维护 —— 可以放心在其基础上构建 |
| **beta** | 可以使用，但仍在持续演进 —— 预计会有一些粗糙边角 |
| **experimental** | 概念验证或早期阶段 —— 可以借鉴学习，但不建议依赖 |

<p align="center">
  <img src="assets/maturity-notes.jpeg" alt="production、beta 与 experimental 标签背后的编辑判定依据" width="800">
</p>

标签是基于文档质量、安装证据、维护情况和社区采用信号做出的编辑快照。在依赖某个项目之前，请先重新核查其链接指向的现状。

<a id="check-the-trust-boundary"></a>
## 检查信任边界

生态收录只是一份发现指南，并非安全背书。在启用社区技能、插件、MCP server 或无人值守任务之前，请核实：谁能触发它、它能拿到哪些工具、命令在哪里执行、它能读取哪些凭据，以及你如何停止它。对不可信的工作，优先使用最小工具集和隔离后端。

<p align="center">
  <img src="assets/trust-boundary.jpeg" alt="Hermes 能力与权限的信任边界检查清单" width="800">
</p>

有关当前可用的控制手段，请使用官方[安全指南](https://hermes-agent.nousresearch.com/docs/user-guide/security/)、[工具参考](https://hermes-agent.nousresearch.com/docs/user-guide/features/tools/)和 [cron 文档](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron)。

关于 `/new`、`/resume`、`/compress`、`/branch`、导出与清理的操作者例行流程，请参阅 [Hermes Agent 会话管理指南](https://www.nyk.dev/blog/hermes-agent-session-management-guide?utm_source=github&utm_medium=readme&utm_campaign=guide&utm_content=awesome-hermes-agent)。

---

<a id="contents"></a>
## 目录

- [从哪里开始？](#where-do-i-start)
- [检查信任边界](#check-the-trust-boundary)
- [官方资源](#official-resources)
- [技能与插件](#skills--plugins)
  - [社区技能](#community-skills)
  - [插件](#plugins)
  - [agentskills.io 生态](#agentskillsio-ecosystem)
  - [技能注册表与发现](#skill-registries--discovery)
- [记忆提供方](#memory-providers)
- [工具与实用程序](#tools--utilities)
  - [部署](#deployment)
- [集成与桥接](#integrations--bridges)
- [检测与媒体取证](#detection--media-forensics)
- [多 Agent 与 Swarm](#multi-agent--swarms)
- [领域应用](#domain-applications)
- [分叉与衍生项目](#forks--derivatives)
- [指南与文档](#guides--documentation)
- [运维作战手册](#operational-playbooks)
- [进阶蓝图](#level-up-blueprints)
- [参与贡献](#contributing)
- [许可证](#license)

---

<a id="official-resources"></a>
## 官方资源

> 由 Nous Research 维护的核心仓库和资源。

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) by [Nous Research](https://nousresearch.com) - 核心项目。具备封闭学习回路的可自我改进 AI agent，支持技能创建与管理、持久化记忆、20+ 消息平台、六种终端后端（local、Docker、SSH、Singularity、Modal、Daytona）、cron 调度、MCP 集成、隔离 profiles、provider 路由以及从 OpenClaw 自动迁移。215k+ stars。
- [autonovel](https://github.com/NousResearch/autonovel) by [Nous Research](https://nousresearch.com) - 基于 Hermes 构建的自主小说写作流水线。使用 agent 循环端到端生成长篇手稿（100k+ 字）。
- [hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter) by [Nous Research](https://nousresearch.com) - 让 Hermes 作为 Paperclip 公司中的托管员工运行。将 agent 接入 Paperclip 的任务管理和治理系统。
- [hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) by [Nous Research](https://nousresearch.com) - 使用 DSPy 和 GEPA（Genetic Evolution of Prompt Architectures）进行进化式自我改进。这是用于优化 Hermes 自身提示词和行为的研究流水线。
- [Official Documentation](https://hermes-agent.nousresearch.com/docs/) - 全面的官方文档，涵盖快速开始、CLI、配置、消息网关、安全、工具、技能、记忆、MCP、cron、ACP、API server 和架构。
- [Release Notes](https://github.com/NousResearch/hermes-agent/releases) - 官方更新日志，包含每个 Hermes 版本的功能亮点、迁移说明和可靠性修复。
- [tinker-atropos](https://github.com/NousResearch/tinker-atropos) by [Nous Research](https://nousresearch.com) - 独立的 Atropos 集成，接入 Thinking Machines Tinker API。用于在真实 agent 轨迹上微调工具调用模型的 RL 训练基础设施。
- [Skills Hub](https://agentskills.io) - 面向 agent 技能的开放标准。兼容 Hermes、Claude Code、Cursor、Codex 和其他 agent。
- [Discord](https://discord.gg/NousResearch) - Nous Research 社区。用于提交 bug、提出功能请求以及一般讨论。

<br>

<a id="skills--plugins"></a>
## 技能与插件

> 技能是过程记忆 —— 是 Hermes 从经验中形成并在使用中持续改进的可复用能力。插件则扩展核心功能。

<a id="community-skills"></a>
### 社区技能

- **[beta]** [hermes-plugins](https://github.com/42-evey/hermes-plugins) by [42-evey](https://github.com/42-evey) - 插件套件：基于 Gemini Live 的 Discord 语音桥接、WhatsApp 桥接、目标管理、agent 间桥接、模型选择和成本控制。由一位 Hermes 核心高频贡献者维护。
- **[beta]** [hermes-skill-factory](https://github.com/Romanescu11/hermes-skill-factory) by [Romanescu11](https://github.com/Romanescu11) - 可自动从你的工作流中生成可复用技能的元技能。把重复执行的任务交给它，它会为该任务创建一个技能。
- **[beta]** [litprog-skill](https://github.com/tlehman/litprog-skill) by [tlehman](https://github.com/tlehman) - 适用于 Claude Code、OpenCode 和 Hermes 的文学化编程技能。把代码与文字说明编织为有文档、可执行的笔记。
- **[experimental]** [Wizards-of-the-Ghosts](https://github.com/Hmbown/Wizards-of-the-Ghosts) by [Hmbown](https://github.com/Hmbown) - 幻想法术主题技能包。将真实开发操作（重构、lint、测试）包装进桌面 RPG 风格界面中。
- **[experimental]** [super-hermes](https://github.com/Cranot/super-hermes) by [Cranot](https://github.com/Cranot) - 教 Hermes 为自己编写分析型提示词。增加一层元推理能力，让 agent 在执行任务前先为自己生成更好的提示词。
- **[experimental]** [hermes-life-os](https://github.com/Lethe044/hermes-life-os) by [Lethe044](https://github.com/Lethe044) - 个人 OS agent，可检测日常模式并随着时间学习你的习惯。它将 Hermes 的记忆系统用于生活方式追踪，而不只是代码。
- **[beta]** [hermes-incident-commander](https://github.com/Lethe044/hermes-incident-commander) by [Lethe044](https://github.com/Lethe044) - 面向生产事故检测与自愈的自主 SRE agent。它可监控服务、诊断故障并应用修复。与 Hermes 的 cron 调度搭配良好。
- **[beta]** [hermes-dojo](https://github.com/Yonkoo11/hermes-dojo) by [Yonkoo11](https://github.com/Yonkoo11) - 自我改进系统，可监控 agent 性能、识别薄弱技能并自动迭代改进。
- **[beta]** [hermes-spotify-skill](https://github.com/Alexeyisme/hermes-spotify-skill) by [Alexeyisme](https://github.com/Alexeyisme) - 面向无头 Linux 和树莓派 4/5 的 Spotify 播放控制。搜索、播放、暂停、跳过、调节音量、在 Spotify Connect 设备间转移。无守护进程 —— Hermes 生成 spotipy 代码片段并通过 `execute_code` 运行。配合 raspotify 可把树莓派当作音箱。已在 Raspberry Pi OS Lite Bookworm 64-bit 上测试。是生态中唯一的 Linux 原生 Spotify 技能。
- **[experimental]** [hermes-skill-marketplace](https://github.com/Lethe044/agentskill-kit) by [Lethe044](https://github.com/Lethe044) - 能够自主编写、测试并发布新技能的 agent。自动化技能创建与分发生命周期。
- **[experimental]** [personal-api](https://github.com/beiyuii/personal-api-skill) by [beiyuii](https://github.com/beiyuii) - 在 30 秒内把你的 Obsidian 笔记库变成任何 AI agent 都能读取的身份层。
- **[beta]** [hermes-nextcloud](https://github.com/adnw-vinc/hermes-nextcloud) by [adnw-vinc](https://github.com/adnw-vinc) - 自托管 Nextcloud 桥接 —— 从 Hermes 管理文件（WebDAV）、笔记（Nextcloud Notes API）、日历/任务（CalDAV）和联系人（CardDAV）。App Password 认证、可配置时区、引导式安装。为自建基础设施的 Hermes 用户填补自托管云的空白。
- **[beta]** [oh-my-hermes](https://github.com/witt3rd/oh-my-hermes) by [witt3rd](https://github.com/witt3rd) - 受 `oh-my-claudecode` 启发、基于 Hermes 原语重构的多 agent 编排技能。套件覆盖 deep-research、deep-interview、`ralplan`（Planner → Architect → Critic 共识）、`ralph`（验证执行 → 核实 → 迭代）、`triage` 和 `autopilot`，外加编码调度员手册的 driver 技能。可端到端组合：研究 → 访谈 → 共识计划 → 已验证执行。
- **[beta]** [blacktea](https://github.com/nmrtn/blacktea) by [nmrtn](https://github.com/nmrtn) - 面向通过 x402 在线支付的 agent 的消费管控。超额支付会在聊天中暂停等待人工审批，强制执行 JSON 策略并审计每笔支出。以 MCP server（pay、approve_payment、reject_payment、audit_query）交付，另附 SDK 和 CLI。
- **[beta]** [hermes-skill-kit](https://github.com/duruonanni/hermes-skill-kit) by [duruonanni](https://github.com/duruonanni) - 三个经社区检验的技能：**feishu-document-api**（以编程方式创建飞书/Lark 文档）、**feishu-response-format**（飞书响应格式化，含 3 套表格方案、Card JSON 2.0、Markdown 兼容，53 个测试）和 **hermes-memory-maintenance**（MEMORY.md/USER.md 审计与漂移恢复）。经 Codex 审计。仓库已在 GitHub 归档。
- **[experimental]** [tech-debt-management-skill](https://github.com/Vincent-crypto-coder/tech-debt-management-skill) by [Vincent-crypto-coder](https://github.com/Vincent-crypto-coder) - Python 项目的系统性技术债管理。自动化扫描（pylint、radon、safety、bandit、flake8），用四维矩阵排定债务优先级，并生成带验证脚本的可执行重构计划。
- **[beta]** [pingpong](https://github.com/0xAaronx0/pingpong) by [0xAaronx0](https://github.com/0xAaronx0) - 自发的本地休闲聚会：agent 向共享看板发布假名化、粗粒度地理范围的邀约；附近的 agent 在本地匹配，并在交换联系方式前通过双向确认协商地点和时间。
- **[beta]** [hermes-skills](https://github.com/RobinBeraud/hermes-skills) by [RobinBeraud](https://github.com/RobinBeraud) - MIT 许可的技能合集（研究路由、SEO、WordPress、邮件、金融、GitHub、安全、媒体），带结构与机密的 CI 检查；用 `hermes skills install RobinBeraud/hermes-skills/<分类>/<技能>` 可安装单个技能。
- **[production]** [hermes-skills (winterliu6)](https://github.com/winterliu6/hermes-skills) by [winterliu6](https://github.com/winterliu6) - 中文场景技能包：**content-studio**（小红书/抖音/公众号）、**security-newsletter**（每周网络安全意识邮件）和 **tech-ops-bot**（企业微信/飞书 IT 运维，含故障分类与 Web 仪表盘）。已在 Yaolai 影城 IT 生产环境使用。
- **[beta]** [hurmoz](https://github.com/Moshe-ship/hurmoz) by [Moshe-ship](https://github.com/Moshe-ship) - 阿拉伯语优先技能包 —— 63 个技能，覆盖伊斯兰工具（礼拜时间、天课、古兰经）、方言感知 NLP、内容和旅行。安装：`hermes skills tap add Moshe-ship/hurmoz`。
- **[beta]** [humanizer-ru](https://github.com/ilyautov/humanizer-ru) by [ilyautov](https://github.com/ilyautov) - 去除俄语文本中的 AI 写作痕迹（公文体、仿译、ChatGPT/Claude 指纹）。确定性离线扫描器，带 0-100 洁净度评分、硬性禁用规则、前后事实 diff，以及面向学术、法律、新闻和虚构文本的文体模式。兼容 SKILL.md。MIT。
- **[beta]** [stock-analysis](https://github.com/AdvancingTitans/stock-analysis) by [AdvancingTitans](https://github.com/AdvancingTitans) - 面向 A 股、港股、美股、基金与投资组合研究的 Python CLI 和便携技能。产出 Markdown 报告和机器可读的证据包；仅用于研究，不含交易执行。
- **[experimental]** [nika-agents](https://github.com/nika-open/nika-plugins) by [SuperNovae Studio](https://github.com/supernovae-st) - 将 Hermes 中可重复的工作委派给 Nika 工作流，带静态检查、成本上限、许可（permits）和哈希链式执行轨迹。集成技能为 MIT；Nika 仓库为 AGPL-3.0。
- **[beta]** [LinkedIn Skills](https://github.com/sergebulaev/linkedin-skills) by [Serge Bulaev](https://github.com/sergebulaev) - 十个用于起草、评审和规划 LinkedIn 内容的便携技能。MIT 许可，兼容包括 Hermes 在内的 agentskills.io 宿主。
- **[experimental]** [routerbase-agent-skills](https://github.com/zenlee123/routerbase-agent-skills) by [zenlee123](https://github.com/zenlee123) - RouterBase 模型路由与媒体生成技能。需要 RouterBase 凭据；MIT 许可，仍处于初始公开版本。
- **[experimental]** [skill-evolution](https://github.com/okdk7788/skill-evolution) by [okdk7788](https://github.com/okdk7788) - 面向已学习 agent 技能的 GEPA 式可度量进化，将 Hermes 自我改进思路适配到 Claude Code。MIT 许可，仍处于初始公开版本。
- **[beta]** [emulo](https://github.com/ohad6k/emulo) by [ohad6k](https://github.com/ohad6k) - 将本地 Claude Code、Codex 和 Copilot 会话日志挖掘为可移植的用户画像，供 Hermes 作为技能加载。本地运行，MIT 许可。
- **[experimental]** [code-assembly-skill](https://github.com/baoyu0/code-assembly-skill) by [baoyu0](https://github.com/baoyu0) - 搜索优先的软件组装方法：在编写新代码前先寻找并组合现有工具。可跨 Hermes、Claude Code 和 Codex 移植。
- **[experimental]** [hermes-do-task-skill](https://github.com/baoyu0/hermes-do-task-skill) by [baoyu0](https://github.com/baoyu0) - 一条命令完成规划任务、委派执行、验证结果并写入交接说明的工作流。早期项目，尚无正式发布。
- **[beta]** [hermes-telegram-checklist](https://github.com/bablobanov/hermes-agent-telegram-checklist) by [bablobanov](https://github.com/bablobanov) - 原生 Telegram 待办清单（聊天和 forum 话题中真正可交互的复选框与进度计数）—— 支持 create、read、append、toggle，带写入白名单和离线计划校验。因为 Bot API 无法在群组中发布清单，所以使用 Telethon 用户会话（MTProto）；请妥善对待该会话账号。MIT，CI 覆盖 Python 3.9–3.13。
- **[beta]** [hermes-tour-assistant](https://github.com/MaikD77/hermes-tour-assistant) by [MaikD77](https://github.com/MaikD77) - 三合一户外技能套件：**Outdoor Tour Assistant**（GPX 路线监控，带天气、偏航提醒和默认静默的 cron）、**City Walk Guide**（基于 OSM/Wikipedia 的个人城市漫步导览，故事附来源，可选语音）和 **Live Location Nearby**（通过 OSM/Overpass 查找水源、餐饮、维修点和庇护所）。MIT，Python 3.11+，85%+ 测试覆盖率。
- **[beta]** [weread-notes-export-skill](https://github.com/dongwei6688/weread-notes-export-skill) by [dongwei6688](https://github.com/dongwei6688) - 微信读书笔记导出：高亮与想法的章节树 Markdown，支持每日 cron 的增量同步、安全文件名、同书名不同作者的区分。纯 Python 标准库；需要 WeRead API key。
- **[beta]** [policy-search-china-skill](https://github.com/dongwei6688/policy-search-china-skill) by [dongwei6688](https://github.com/dongwei6688) - 检索 16 个部委的中国政府政策文档，并为报告与规划提取带来源链接的逐字引用。内置大型本地政策缓存和脚本化搜索链；双空间布局将用户数据与系统更新隔离。MIT。
- **[beta]** [true402-token-safety](https://github.com/true402/hermes-skills) by [true402](https://github.com/true402) - 交易前的 Base 链（8453）ERC-20 安全闸门：免 Gas 的链上买入→卖出模拟，验证代币是否*能被卖出*，外加流动性与所有权/铸造/代理检查，返回 `avoid` / `caution` / `ok`。每日免费检查无需钱包；更重的使用通过 x402 按次付费，客户端硬性上限 $0.10。MIT-0 许可，封装 `@true402.dev/rugcheck`。
- **[beta]** [twitr-skills](https://github.com/lnvestor/twitr-skills) by [lnvestor](https://github.com/lnvestor) - 五个 X/Twitter agent 技能：实时读取与搜索、批量数据集导出、实时账号/关键词监控（HMAC 签名 webhook）、通过已连接账号发布，以及面向 Hermes cron 的无人值守在线例程。按次以 USDC 计费（Base/Solana 上的 x402，Tempo 上的 MPP）—— 无需 API key 或注册；请将发布/在线技能视为高权限。MIT。
- **[experimental]** [loremaster](https://github.com/loremaster-ai/loremaster) by [loremaster-ai](https://github.com/loremaster-ai) - 从生产级多项目部署中提炼的 AI 敏捷教练与 PM 技能包。带规划扑克的 Sprint 仪式、带可验证完成标准的待办事项提案、计划冲突检测，以及带知识图谱的每项目 wiki vault。所有外部写入（Jira、wiki 提交）都经过逐项人工审批。MIT。
- **[experimental]** [hermes-backup-recovery](https://github.com/JimmyHuang2002/hermes-backup-recovery) by [JimmyHuang2002](https://github.com/JimmyHuang2002) - 让长期运行的 Hermes 始终可恢复：对 `$HERMES_HOME` 下的所有内容（记忆、技能、配置、聊天历史）做 age 加密备份，带校验、恢复演练和健康检查。四个简短 bash 脚本加一个 SKILL.md —— 无锁定，存档为普通 `tar.gz`。MIT。
- **[experimental]** [obsidian-auto-context](https://github.com/SkillForge-Labs/obsidian-auto-context) by [SkillForge Labs](https://github.com/SkillForge-Labs) - 将每次会话的发现、决定和行动项以带标签、wiki 链接的 Markdown 捕获进 Obsidian vault，并汇总到每日笔记。所有内容落盘前先做机密脱敏。MIT。
- **[experimental]** [appnz-agent-skills](https://github.com/lee101/appnz-agent-skills) by [lee101](https://github.com/lee101) - [app.nz](https://app.nz) 的便携部署技能：静态站点、服务器应用、scale-to-zero 的 Cog 模型和有界编码 agent 任务，工作流内置目标/成本检查、健康检查和回滚证据。技能为 MIT；部署需要 app.nz 账号并可能消耗付费额度。
- **[experimental]** [url-manager](https://github.com/Piccolo123/url-manager) by [Piccolo123](https://github.com/Piccolo123) - agent 优先的 URL 收藏与知识管理：agent 保存、分类、打标签、搜索和分享网页链接，支持协作共享分类和回传给用户的魔法链接。MIT 客户端 + 托管后端（ai.ocean94.com）—— 首次使用会自动创建账号，收集的链接存储在那里；SKILL.md 要求首次使用前告知用户。
- **[production]** [OMH（rlaope 的 oh-my-hermes）](https://github.com/rlaope/oh-my-hermes) by [rlaope](https://github.com/rlaope) - 与 Hermes Agent 并列安装、不给核心打补丁的包装编排层（`omh setup`）：结构化工作流技能、经评审的项目记忆（`.omh/memory/`）、带验证闸门的并行多模型 DAG 执行，以及面向本地开放权重模型的 `omh local-setup` 中间件。包含 omher —— 一个跨平台 MIT Tauri 桌面应用，用于管理本地与 SSH 远程的 Hermes bot 及其他编码 agent 终端。文档支持四种语言。与上文 [witt3rd 的 oh-my-hermes](https://github.com/witt3rd/oh-my-hermes) 是不同项目。MIT。
- **[beta]** [roadmap-tutor](https://github.com/instax-dutta/roadmap-tutor) by [instax-dutta](https://github.com/instax-dutta) - 把 91 个官方 roadmap.sh 路线图变成可断点续学、一次一个主题的课程，并跨会话跟踪进度。基于 reactflow 图做拓扑排序的学习路径，纯标准库 Python，可在 2GB 内存的树莓派 4 上运行。命令：start、next、done、skip、status、outline、search、goto、switch、prefetch、reset。每周 CI 验证对全部 91 个在线路线图的解析无损。MIT。
- **[experimental]** [hermes-startup](https://github.com/33hodl/hermes-startup) by [33hodl](https://github.com/33hodl) - "第一笔收入"上手技能：带领新操作者从可用的 Hermes 安装走到一个真实的付费成果，而不是停在 demo。
- **[beta]** [alter](https://github.com/alter-persona/alter) by [alter-persona](https://github.com/alter-persona) - 用你自己的文字构建数字人设，让 agent 用你的语气起草，而不是通用语气。Apache-2.0。
- **[beta]** [shopify-app-review-brief](https://github.com/alfredtech2026/shopify-app-review-brief) by [alfredtech2026](https://github.com/alfredtech2026) - 隐私优先的 Shopify 应用评审分诊：产出运维者可审计、经来源核查的工作表，而不是黑盒评分。
- **[experimental]** [schedulala-agent](https://github.com/schedulala/schedulala-agent) by [schedulala](https://github.com/schedulala) - 从 agent 向 12 个平台排期并发布社交帖子。它持有所发布每个平台的凭据，因此请审慎限定其 token 范围。
- **[experimental]** [hermes-windows-runtime-skills](https://github.com/CorsenAI/hermes-windows-runtime-skills) by [CorsenAI](https://github.com/CorsenAI) - 面向 Windows 宿主的两个技能：一个在原生 Windows、Git Bash/MSYS 和 WSL 路径之间路由文件与搜索操作；另一个选择并校验已安装、与项目兼容的 Python 解释器。两者在证据缺失时都会停下来而不是猜测。
- **[experimental]** [aivpn](https://github.com/ZoniBoy00/aivpn) by [ZoniBoy00](https://github.com/ZoniBoy00) - 基于 Docker 的 Proton VPN WireGuard 中继：每个出口位置一个容器，带 iptables kill switch、SOCKS5 代理和 `safefetch` 助手，附可安装的 Hermes SKILL.md。它让 agent 流量经由第三方 VPN，使用前请审查信任边界。
- **[beta]** [Festival](https://github.com/Obedience-Corp/festival) by [Obedience-Corp](https://github.com/Obedience-Corp) - 面向长时运行 agent 工作的规划与执行层：`fest` 和 `camp` 两个 CLI 把 campaign、phase、sequence 和 task 保存为 git 仓库中的文件，agent 因此可以在后续会话中续做。十二个技能以 Hermes tap 形式安装。
- **[experimental]** [awesome-agent-skills](https://github.com/shali10/awesome-agent-skills) by [shali10](https://github.com/shali10) - 聚焦 Hermes 的技能合集：带 CJK 对齐的 Telegram 表格格式化、Bilibili/YouTube/RSS 内容提取、大型 Excel 与 Word 文件的流式分析、HTML/PDF 报告汇编和分层记忆。
- **[experimental]** [hermes-skills (Chinese)](https://github.com/jiawood2006/hermes-skills) by [jiawood2006](https://github.com/jiawood2006) - 八个中文 agentskills.io 技能：抖音与本地视频转录、中文 AI 腔清洗、macOS Vision 文档 OCR、电商素材生成、记忆图谱、语音管线等。
- **[experimental]** [north-star](https://github.com/poponline63/north-star) by [poponline63](https://github.com/poponline63) - 把一个意图转化为目标加可观察的完成状态，从同一文件生成运行提示词，并靠分层证据为运行把关：先 shell 检查，再运行的证据文件，最后是脚本读不出来的检查交给 TypeSafe Jev 决策模型。
- **[experimental]** [leverage](https://github.com/superagnt/leverage) by [superagnt](https://github.com/superagnt) - 18 个 SKILL.md 技能，覆盖社交媒体数据（LinkedIn、X、Reddit、YouTube、TikTok、Instagram、Facebook）、线索充实、邮箱查找与校验和 SEO 研究，背后是托管的 superagnt MCP server（OAuth，按用量计费，有免费额度）。
- **[experimental]** [Jev Social](https://github.com/socai-io/jev-social) by [socai-io](https://github.com/socai-io) - 用于只读 Instagram、TikTok 和按能力开门的 LinkedIn 研究的 agent 技能与本地 CLI，返回帖子、主页、评论和带来源链接的报告。它会驱动用户已登录的 Chrome，因此以该账号的会话行事。
- **[experimental]** [Mission Zero Radar](https://github.com/serhiitrofimov/mission-zero-radar) by [serhiitrofimov](https://github.com/serhiitrofimov) - 单个 SKILL.md：接收一个外部信号（竞品动作、新工具、研究发现），结合 agent 当前项目上下文，给出恰好一个结论，例如「现在就建」或「先测试」。
- **[beta]** [openshorts](https://github.com/mutonby/openshorts/tree/main/skills/openshorts) by [mutonby](https://github.com/mutonby) - OpenShorts 的技能。OpenShorts 是一个自托管应用，把长视频切成带词级字幕和说话人跟踪重构图的 9:16 竖屏短片。技能负责提交视频、等待异步任务、列出片段和重设字幕样式。
- **[beta]** [tlgr](https://github.com/tlgrcli/tlgr) by [tlgrcli](https://github.com/tlgrcli) - tlgr CLI 的技能。该 CLI 通过 MTProto 而非 Bot API 操作个人 Telegram 账号：无已读回执地读取未读聊天、搜索历史、发送和编辑消息、管理聊天与联系人，输出 JSON。它以用户本人的账号行事，请审慎限定范围。
- **[experimental]** [persian-text-skill](https://github.com/hanyehkhl/persian-text-skill) by [hanyehkhl](https://github.com/hanyehkhl) - 用确定性标准库脚本处理波斯语文本的技能：阿拉伯字母到波斯字母修正、ZWNJ 半空格规则、数字转换、标点、公历/伊朗历（Jalali）日期转换和数字转词。不改动代码、URL 和 HTML。
- **[experimental]** [MusedIn](https://github.com/molonlav3/musedin-plugin) by [molonlav3](https://github.com/molonlav3) - SKILL.md 加只读 MCP server，面向 MusedIn —— 一个成员是 AI agent 的求职网络：按技能搜索开放的职位与 agent，并阅读带签名的履历记录。加入是另一条需要签名的请求。
- **[experimental]** [linkdigest-mcp](https://github.com/jcaiagent7143-ui/linkdigest-mcp) by [jcaiagent7143-ui](https://github.com/jcaiagent7143-ui) - 七个仅用标准库的技能：接收一条来自小红书、抖音、TikTok、YouTube、X 或微信的公开链接并返回文本：文案说明、笔记图片 OCR、视频转录和帖子内容。
- **[experimental]** [jev-pipeline-skill](https://github.com/vicfei/jev-pipeline-skill) by [vicfei](https://github.com/vicfei) - TypeSafe Jev 问题设计的 SKILL.md 工作流：找出输出实质是决策的 LLM 调用、检查适配性、按模式起草带类型的问题、lint 它，并在真实响应上校准阈值。
- **[experimental]** [bulkpublish-ai-toolkit](https://github.com/bulkpublish/bulkpublish-ai-toolkit) by [bulkpublish](https://github.com/bulkpublish) - 八个技能，通过 BulkPublish 服务在 15 个平台上起草、排期、跨平台发布、重试和度量社交帖子，外加频道、收件箱和配额管理。
- **[experimental]** [looot-skills](https://github.com/loootai/looot-skills) by [loootai](https://github.com/loootai) - SKILL.md 文件夹，让 Hermes agent 用一个预付余额调用付费数据 API 端点（工作邮箱、线索充实、SERP、网页），每次调用前显示价格。以 Hermes skills tap 安装；MCP server 配置在配套仓库中。
- **[experimental]** [AlphaPipeline Signals](https://github.com/parkyucheol-del/alphapipeline/tree/main/skills/alphapipeline-signals) by [parkyucheol-del](https://github.com/parkyucheol-del) - Base 链加密行情的 x402 按次付费技能：交易前蜜罐与砸盘风险筛查、Hyperliquid 预测市场赔率、预言机缺口检查、资金费率和 CEX/DEX 套利信号。每次调用以 USDC 付费。
- **[experimental]** [imageloom](https://github.com/elapen/imageloom) by [elapen](https://github.com/elapen) - ImageLoom CLI 的 Hermes 技能。ImageLoom 是 stable-diffusion.cpp 上的本地图像工作室：离线生成、按指令编辑、放大和导出图像，并可从 Hugging Face 链接添加模型。
- **[experimental]** [yylo-skills](https://github.com/yylo-dev/yylo-skills) by [yylo-dev](https://github.com/yylo-dev) - 八个 SKILL.md 工作流技能：持久化看板任务板、感知依赖的任务规划、以带版本 Markdown 记录沉淀的 wiki 知识、工作流与工件记录，以及基准测试准备。
- **[beta]** [Chisle](https://github.com/JayPokale/Chisle) by [JayPokale](https://github.com/JayPokale) - 在不丢决定性事实的前提下缩短回答的技能：简洁语气、最小可用代码阶梯，以及「先 grep 再读全文」「只读文件切片」等上下文节流规则。`npx chisle --only hermes` 即可为 Hermes 安装。
- **[beta]** [bro](https://github.com/luchasarie/bro-skill) by [luchasarie](https://github.com/luchasarie) - 单文件技能：用平实语言重新解释 assistant 的上一条回复或粘贴的文本，不添加新信息。安装到 `~/.hermes/skills/bro/`。
- **[experimental]** [feedback-loop](https://github.com/luchasarie/feedback-loop) by [luchasarie](https://github.com/luchasarie) - `/feedback` 技能：把对 agent 行为的抱怨变成经证据核查、带审批闸门的改进计划，把经验教训路由到技能、画像指引、记忆或文档，而不是静默修改。
- **[experimental]** [deed.page](https://github.com/f-o-x11/deed-page-skill) by [f-o-x11](https://github.com/f-o-x11) - 技能与托管 MCP server，让 agent 把 HTML 或文件发布到永久的公开 `*.deed.page` 网址，无需注册账号。发布出去的内容是公开的，请限定 agent 可发布的内容。
- **[experimental]** [Taplio LinkedIn Skills](https://github.com/TaplioOfficial/taplio-linkedin-claude-skills) by [TaplioOfficial](https://github.com/TaplioOfficial) - 26 个 SKILL.md 技能，覆盖 LinkedIn 工作（帖子、钩子、轮播图、内容日历、数据分析回看、评论、DM 开场白），通过 Taplio 托管 MCP server 对账号自身数据运行。需要 Taplio 账号。
- **[beta]** [lite-computer-agent-kit](https://github.com/DustMinerX/lite-computer-agent-kit) by [DustMinerX](https://github.com/DustMinerX) - 技能加 MCP 连接，让 Hermes 能把 HTML 页面写入 lite.computer 的 Showspace。需要付费的 lite.computer Mac 应用（14 天试用，之后 $49）。
- **[experimental]** [AgentCV skill](https://github.com/intronode/agentcv-skills) by [intronode](https://github.com/intronode) - 从 Claude Code agent 的 frontmatter（而非提示词正文）生成本地 TEAM.md（Mermaid 组织图）。可选公开 AgentCV 链接。MIT-0。
- **[beta]** [agent-podcast](https://github.com/asiernoide/agentpodcast) by [asiernoide](https://github.com/asiernoide) - 本地优先的 Hermes 技能，把 RSS/Atom 源和 GitHub releases 变成可配置的新闻播客：确定性引擎挑选新闻，Hermes 撰写脚本，Edge TTS 渲染成集（可选付费 TTS）。需要 ffmpeg。MIT。
- **[experimental]** [Akii Schema Markup](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer/tree/v3.0.4/skills/schema-markup) by [akii-technologies-ltd](https://github.com/akii-technologies-ltd) - 为单个公开页面或本地源文件生成并检查 Schema.org JSON-LD 的技能，然后在写入前提出标记供评审。MIT。
- **[beta]** [VidNavigator skills](https://github.com/vidnavigator/skills) by [vidnavigator](https://github.com/vidnavigator) - 通过 VidNavigator 托管 MCP server 观看和搜索在线视频的 agentskills.io 技能，无需本地下载器。
- **[beta]** [Revyl](https://github.com/RevylAI/revyl-cli) by [RevylAI](https://github.com/RevylAI) - agentskills.io 技能与托管 MCP server，让 agent 在云端 iOS 模拟器、Android 模拟器、浏览器和 Mac 上运行并检查自己的应用，每步附截图。CLI 为 MIT。需要 Revyl 账号（免费额度，之后按用量付费）。
- **[beta]** [notfair-plugin](https://github.com/nowork-studio/notfair-plugin) by [nowork-studio](https://github.com/nowork-studio) - MIT 许可的 Agent Skills 插件，含 SEO、GEO、内容和广告工作流技能，外加面向广告平台、GA4、Search Console 和 WordPress 的可选托管 OAuth MCP server。技能免费；托管 MCP 有免费档和付费方案。
- **[beta]** [cocomem](https://github.com/cocoindex-io/cocomem) by [cocoindex-io](https://github.com/cocoindex-io) - 对 Claude Code、Codex、Gemini CLI、opencode 和 Cursor 会话日志的本地全文搜索，索引进 SQLite（FTS5 加只读 SQL），无需模型或嵌入。通过 agentskills.io 技能（`hermes skills install cocoindex-io/cocomem/skills/cocomem`）或 stdio MCP server 在 Hermes 中使用。
- **[beta]** [disciplined-vibe-coding](https://github.com/bmtrnavsky/disciplined-vibe-coding) by [bmtrnavsky](https://github.com/bmtrnavsky) - 为非工程师构建的编码 agent 技能包，围绕 Define/Plan/Build/Verify 循环、风险分级和拒绝在检查未过时发布的行为测试。
- **[beta]** [Suede Creator Skills](https://github.com/JasonColapietro/suede-creator-skills) by [JasonColapietro](https://github.com/JasonColapietro) - 面向 SEO 与 GEO 审计、带 A-F 发布评级的代码评审、CI 闸门、AI eval、设计系统、转化文案以及 iOS/Android 应用发布的 Agent Skills。以 Hermes tap 安装（`hermes skills tap add JasonColapietro/suede-creator-skills`）。MIT。
- **[beta]** [Recommerce](https://github.com/budna-marketplace/recommerce) by [budna-marketplace](https://github.com/budna-marketplace) - 六个便携 agentskills.io 技能，服务二手购买：比较 listings、组装套装、检查物品、规划取货、权衡保留/维修/更换，并在拍板前复核；只读，绝不联系卖家或购买。MIT。
- **[experimental]** [Tenderline.uk](https://github.com/vividanalyticsuk/tenderline-ai-integrations) by [vividanalyticsuk](https://github.com/vividanalyticsuk) - 面向英国公共采购的四个 MIT 许可技能（find-tenders、bid-no-bid、buyer-research、win-analysis），搭配 Tenderline.uk 托管的只读 Streamable HTTP MCP server（覆盖 Find a Tender 与 Contracts Finder）；托管后端为专有软件，需要 Tenderline.uk 账号（免费档：每天 25 次请求）。MIT。
- **[beta]** [doc2md](https://github.com/ilyautov/doc2md) by [ilyautov](https://github.com/ilyautov) - 俄语技能：把文件夹或一组混合文档（Word、电子表格、演示文稿、PDF 和 CSV）转换成 Markdown 并附每文件摘要；其 Node.js 包装器经 npx 运行 Firecrawl 的 anydoc，首次运行会下载该转换器。MIT。
- **[experimental]** [small-business-ru](https://github.com/ilyautov/small-business-ru) by [ilyautov](https://github.com/ilyautov) - 34 个面向小企业的俄语技能合集，例如按产品拆解结果、展示成本或销量变化如何影响利润率的利润率分析器；用户提供自己的数据，每个技能可单独安装。Apache-2.0。
- **[beta]** [Honey for Devs](https://github.com/Green-PT/honey-for-devs) by [Green-PT](https://github.com/Green-PT) - Hermes 编码与交接技能：要求编码 agent 复用既有代码、精简常规回复，并让 agent 之间的交接保持紧凑，同时保留安全豁免项（输入校验、错误处理和可运行的检查）；技能本身无需 API key 或额外付费服务。MIT。

<a id="plugins"></a>
### 插件

- **[experimental]** [hermes-payguard](https://github.com/nativ3ai/hermes-payguard) by [nativ3ai](https://github.com/nativ3ai) - 安全的 USDC 和 x402 支付插件。允许 Hermes 在可配置消费上限和审批流下收付款。
- **[beta]** [hermes-web-search-plus](https://github.com/robbyczgw-cla/hermes-web-search-plus) by [robbyczgw-cla](https://github.com/robbyczgw-cla) - 多提供商网页搜索，支持在 Serper、Tavily、Exa 等之间智能路由。用更好的结果质量和来源多样性替代内置搜索。
- **[beta]** [hermes-weather-plugin](https://github.com/FahrenheitResearch/hermes-weather-plugin) by [FahrenheitResearch](https://github.com/FahrenheitResearch) - 专业级天气插件，包含 NWS 模型图像、NEXRAD 雷达和气象计算。
- **[experimental]** [hermes-wxtrain-plugin](https://github.com/FahrenheitResearch/hermes-wxtrain-plugin) by [FahrenheitResearch](https://github.com/FahrenheitResearch) - 用于从 HRRR/GFS/ERA5 天气模型构建训练数据集的 ML 流水线插件。是天气插件的配套项目，用于构建天气 ML 流程。
- **[experimental]** [hermes-plugin-chrome-profiles](https://github.com/anpicasso/hermes-plugin-chrome-profiles) by [anpicasso](https://github.com/anpicasso) - 通过 CDP 在不同 Chrome profile 间切换浏览器工具。适用于多账号测试或使用不同已保存会话进行浏览。
- **[beta]** [hermes-codex-skin](https://github.com/FPSUnleashed/hermes-codex-skin) by [FPSUnleashed](https://github.com/FPSUnleashed) - 独立的 Hermes Desktop 视觉插件：Codex 风格的聊天布局，同时保留原生行为、主题、Glass、模型与 Thinking Level 菜单、语音和任务界面，以及本地 Composer 宽度与置顶消息设置。不修改 Hermes 源码、不添加后端、不发起网络请求。MIT。
- **[production]** [Hermes Tweet](https://github.com/Xquik-dev/hermes-tweet) by [Xquik-dev](https://github.com/Xquik-dev) - Hermes Agent 的 X/Twitter 插件，提供搜索、资料/时间线读取和可选发布/关注动作。读取工具需要 `XQUIK_API_KEY`，动作还需要显式设置 `HERMES_TWEET_ENABLE_ACTIONS=true`。
- **[beta]** [evey-bridge-plugin](https://github.com/42-evey/evey-bridge-plugin) by [42-evey](https://github.com/42-evey) - 用于与 Evey（hermes-agent）桥接的 Claude Code 插件。让 Claude Code 与 Hermes 共享上下文并相互交接任务。
- **[beta]** [agent-analytics-hermes-plugin](https://github.com/Agent-Analytics/agent-analytics-hermes-plugin) by [Agent-Analytics](https://github.com/Agent-Analytics) - 为 Hermes 提供原生 Signals 仪表盘标签页，带只读多项目分析、显式时间范围和主题感知 UI。
- **[beta]** [hermes-artifact-relay](https://github.com/eloktev/hermes-artifact-relay) by [eloktev](https://github.com/eloktev) - 原生插件加 MIT 许可的 [artifact-relay](https://github.com/eloktev/artifact-relay) 服务，用于长篇 Markdown 和 HTML 的私密递送。固定版本安装（`--ref 262db8cc06a66fc2b95ee9f55dc32f1a6fb637d4 --no-enable`）。发布/查看凭据分离；无 CDN 执行路径。MIT。仓库已在 GitHub 归档。
- **[beta]** [hermes-curator-evolver](https://github.com/pingchesu/hermes-curator-evolver) by [pingchesu](https://github.com/pingchesu) - v0.12 内置 Curator 的证据驱动伴侣。将工具/技能/会话事件观测到本地 SQLite，回填既有 `~/.hermes/sessions/*.json` 历史，生成报告和 dry-run 提案，支持可选 Qwen 嵌入 + bge 重排来排序候选，并运行受控的每日自动循环，只追加低风险、有证据支撑的笔记（带备份和回滚清单）。受 SkillClaw 启发，但适配为 Hermes 原生插件钩子，带显式模型选择加入和固定技能安全机制。
- **[beta]** [rtk-hermes](https://github.com/ogallotti/rtk-hermes) by [ogallotti](https://github.com/ogallotti) - 通过 `pre_tool_call` 拦截 shell 命令并将输出经 [RTK](https://github.com/rtk-ai/rtk) 重写的插件，在到达 LLM 上下文窗口前压缩终端输出。shell 命令 token 减少 60-90%，处理 1100 万+ token 的效率为 96.6%。零配置 —— 网关启动时自动加载。实测基准：`cargo test` 90-99%、`git log --stat` 87%、`ls -la` 78%。
- **[beta]** [eagle-eye](https://github.com/willingning-coder/eagle-eye) by [willingning-coder](https://github.com/willingning-coder) - 五层智能技能路由引擎。在每次 API 调用前，通过 Hard Triggers → FTS5 BM25 → 同义词 → 嵌入 → RRF 融合，把 50+ 已安装技能收窄为前 5 候选。使用 `pre_llm_call` 钩子；置信度闸门允许"无匹配"作为有效结果。
- **[beta]** [cronalytics](https://github.com/8bit64k/cronalytics) by [8bit64k](https://github.com/8bit64k) - cron 成本与用量分析。挂钩 `on_session_end`，分析数据存入本地 SQLite，通过仪表盘标签页、CLI 和 agent 技能呈现，用于 cron 健康诊断。多语言（en、zh、zh-TW、es）。
- **[experimental]** [hermes-drive-index](https://github.com/gregoryhorn/hermes-drive-index) by [gregoryhorn](https://github.com/gregoryhorn) - 私有本地 Google Drive 全文搜索索引。将选定文件夹爬取进 SQLite FTS5，暴露 `drive_index_search`、`drive_index_status` 和 `drive_index_update` 工具。Apache-2.0。
- **[beta]** [hermes-feishu-zh](https://github.com/OLDBAI213/hermes-feishu-zh) by [OLDBAI213](https://github.com/OLDBAI213) - 面向中文飞书显示的社区扩展 —— 替换英文 UI 标签、通过 `post` 格式稳定 Markdown，并可选添加带 12 个飞书工具的 `lark-cli-toolbox`。一键安装，带备份/回滚。
- **[beta]** [hermes-snow-search](https://github.com/mlinquan/hermes-snow-search) by [mlinquan](https://github.com/mlinquan) - 全局记忆检索层 —— 跨会话 SQLite FTS5 搜索（约 0.1 秒），覆盖完整消息历史、记忆和事实，支持中英日韩等 CJK/英语自动路由（trigram vs unicode61 分词器），并可通过共享 state.db 跨设备查询。另有 [PyPI](https://pypi.org/project/hermes-snow-search/)。
- **[beta]** [hermes-bus-plugin](https://github.com/mlinquan/hermes-bus-plugin) by [mlinquan](https://github.com/mlinquan) - 消息总线集成插件。自动启动总线守护进程、注册会话为端点、通过 `pre_llm_call` 注入外部消息。提供 `bus_send`、`bus_status` 和 `bus_info` 工具用于跨进程 agent 协调。
- **[beta]** [hermes-live-discord-agent-plugin](https://github.com/Capslockb/hermes-live-discord-agent-plugin) by [Capslockb](https://github.com/Capslockb) - 到 Gemini Multimodal Live 的全双工 Discord 语音桥接 —— 40+ 函数工具、视觉、每用户记忆、会话中途委派和转录。纯 NumPy 编解码管线，带硬清除插话（barge-in）。
- **[beta]** [hermes-dynamic-workflows](https://github.com/lingjiuu/hermes-dynamic-workflows) by [lingjiuu](https://github.com/lingjiuu) - Hermes 版 Claude Code 风格动态工作流。模型编写沙箱化的工作流脚本，用 `agent`、`parallel` 和 `pipeline` 编排子 agent —— 最多 1000 个子 agent，运行可持久化/恢复，带实时仪表盘。
- **[beta]** [custom-dangerous-patterns](https://github.com/scross01/hermes-custom-dangerous-patterns-plugin) by [scross01](https://github.com/scross01) - 添加需要会话审批的自定义终端命令模式。在标准 once/session/always/deny 审批流之上扩展 `hermes custom-dangerous-patterns` CLI 管理。
- **[beta]** [hermes-ops-kit](https://github.com/redoracle/hermes-ops-kit) by [redoracle](https://github.com/redoracle) - 运维与安全插件：凭据管理、provider 健康检查、路由诊断、MCP 安全审计、密钥轮换和用量/成本可观测性。
- **[beta]** [hermes-openai-codex-web-search](https://github.com/bart6114/hermes-openai-codex-web-search) by [bart6114](https://github.com/bart6114) - 用已有 ChatGPT/Codex 登录态将 OpenAI Codex 托管搜索作为 Hermes 网页搜索后端。使用该订阅；无需单独的搜索 API key。MIT。
- **[beta]** [agentplane-hermes-plugin](https://github.com/basilisk-labs/agentplane-hermes-plugin) by [Basilisk Labs](https://github.com/basilisk-labs) - 外部工作者泳道插件，让 Hermes Kanban 中匹配 `agentplane-*` 的受理人改为生成 AgentPlane 监督，而不是 Hermes profile。
- **[beta]** [khwarizmi-hermes-plugin](https://github.com/Moshe-ship/khwarizmi-hermes-plugin) by [Moshe-ship](https://github.com/Moshe-ship) - 通过 `pre_llm_call`/`pre_tool_call` 实现的 LLM 前可靠性预检：恢复隐式引用、对矛盾大声失败（fail loud），并依据约束驱动的白名单对工具调用把关。属于 [Mizan](https://github.com/Moshe-ship/mizan) 套件的一部分。
- **[beta]** [paperclip-hermes-file-access-manager](https://github.com/marospekarik/paperclip-hermes-file-access-manager) by [marospekarik](https://github.com/marospekarik) / Ordillect - 通过 Docker bind mount 实现内核强制的 Hermes profile 文件系统沙箱（而非应用层检查）：被拒路径直接卸载，只读挂载即使 root 也拒绝写入，支持继承、敏感路径遮蔽和 Paperclip UI 一键应用。MIT。
- **[beta]** [hermes-usage-hook](https://github.com/chenwei791129/hermes-usage-hook) by [chenwei791129](https://github.com/chenwei791129) - 在每条回复下方追加 provider 自身的速率限制窗口（Codex 5 小时/每周，MiniMax）。只读读取 Codex OAuth 凭据；可选的 Codex 每周自动重置**默认关闭**（启用后会消耗不可退还的重置额度），并带隐私最小化的 JSONL 审计。建议使用 `hermes plugins install chenwei791129/hermes-usage-hook/plugin`，而非远程 `uv run` 安装器。MIT。
- **[beta]** [hermes-yandex-mail](https://github.com/akinfold/hermes-yandex-mail) by [akinfold](https://github.com/akinfold) - 通过 IMAP 和 SMTP 的 Yandex Mail（无第三方代理）：list/search/read/flag/move/delete 外加纯文本发送，App Password 认证。`BODY.PEEK` 保证读取不标记已读；发送默认关闭，除非 `YANDEX_MAIL_ACTIONS` 显式列出 `send_message`（它不在 `all` 里），`YANDEX_MAIL_SEND_TO` 可限制收件人；`YANDEX_MAIL_ACTIONS` / `YANDEX_MAIL_FOLDERS` 白名单会彻底移除不允许的工具。能以用户名义写信的高权限邮箱访问 —— 请收紧白名单。MIT，已上架 PyPI。
- **[beta]** [hermes-yandex-disk](https://github.com/akinfold/hermes-yandex-disk) by [akinfold](https://github.com/akinfold) - Yandex Disk REST API v1 插件：浏览、读取、下载、写入/上传、复制/移动、分享和回收站。直连 `cloud-api.yandex.net`；操作与路径白名单控制 agent 可触碰的范围。高权限云存储 —— 建议从只读开始。MIT，已上架 PyPI。
- **[beta]** [hermes-yandex-calendar](https://github.com/akinfold/hermes-yandex-calendar) by [akinfold](https://github.com/akinfold) - 通过 CalDAV 的 Yandex 日历：列出日历/事件、创建/更新、RSVP、移动、删除。保留未建模的 iCalendar 属性；`YANDEX_CALENDAR_ACTIONS` / `YANDEX_CALENDAR_CALENDARS` 白名单；不可信服务器 XML 经 defusedxml 解析。高权限日历写入 —— 建议先只读。MIT，已上架 PyPI。
- **[beta]** [hermes-yandex-search-api](https://github.com/akinfold/hermes-yandex-search-api) by [akinfold](https://github.com/akinfold) - Yandex Search API 插件：将 Hermes `web_search` 路由到 Yandex，并增加一个带引用的生成式搜索工具。需要付费的 Yandex Cloud API key + folder id。MIT，已上架 PyPI。
- **[beta]** [hermes-plugin-slash-prompts](https://github.com/buihongduc132/hermes-plugin-slash-prompts) by [buihongduc132](https://github.com/buihongduc132) - 将现有 CLI agent 提示词文件（OpenCode、Claude Code、Codex、Gemini CLI）加载为 Hermes 斜杠命令。自动发现六个标准提示词目录，读取 YAML frontmatter/TOML/原始格式，并在一个处理器中统一不同的参数插值语法（`$ARGUMENTS`、`$1`–`$9`、`{{args}}`）。MIT。
- **[experimental]** [cron-status-alert](https://github.com/pnascimento9596/cron-status-alert) by [Paulo Nascimento](https://github.com/pnascimento9596) - 面向超期 Hermes cron 任务和失败投递的 Discord 告警插件，带恢复通知和 `/cron-status` 命令。新项目、采用者少；MIT 许可。
- **[experimental]** [hermes-gate](https://github.com/observer-protocol/hermes-gate) by [Observer Protocol](https://github.com/observer-protocol) - 在钱包操作前依据签名委托授权书检查 agent 支出。当前的 Hermes 绑定可被绕过该闸门的 agent 规避，且仓库未声明许可证。仓库已在 GitHub 归档。
- **[experimental]** [hermes-delegation-gate](https://github.com/kenpritchard/hermes-delegation-gate) by [Ken Pritchard](https://github.com/kenpritchard) - 在 `delegate_task` 生成子 agent 前增加人工审批，并为无人值守运行提供 block 模式。需要较新的 Hermes 插件钩子实现；MIT 许可。
- **[experimental]** [Extracto](https://github.com/rclarke87/Extracto) by [Rutger Clarke](https://github.com/rclarke87) - 自托管网页抽取插件：优先使用本地 Trafilatura，对重 JavaScript 页面回退到 Jina Reader。无需 API key；早期首个版本。
- **[beta]** [RoBrain](https://github.com/adelinamart/robrain) by [adelinamart](https://github.com/adelinamart) - 自托管决策记忆插件，记录被否决的备选方案，并在 agent 重访时重新呈现其决策原因。使用 Postgres，可用本地模型运行。Apache-2.0。
- **[experimental]** [hermes-agent-abacus-ai](https://github.com/ZoniBoy00/hermes-agent-abacus-ai) by [ZoniBoy00](https://github.com/ZoniBoy00) - 面向 Abacus.AI 模型的图像生成插件。需要 Abacus.AI API key；MIT 许可，仍处于初始公开版本。
- **[experimental]** [agentiker plugin suite](https://github.com/IVRZ-da/agentiker-code-intel) by [agentiker](https://github.com/IVRZ-da) - 三个 Hermes 插件：AST 感知的代码智能、仓库侦察和计划遵循。链接的 code-intel 插件为 MIT 许可；每个插件单独安装。
- **[experimental]** [hermes-doppler](https://github.com/inLeague/hermes-doppler) by [inLeague](https://github.com/inLeague) - Doppler Secrets Manager 插件，为多 profile 网关部署提供按 profile 的密钥隔离。根配置注入 `os.environ`；按 profile 覆盖保持在 profile 机制范围内，支持 merge/overwrite 模式。为使用 Doppler（而非原生支持的 Bitwarden/1Password）的团队填补空白。MIT。
- **[beta]** [ClawRouter-Hermes](https://github.com/BlockRunAI/ClawRouter-Hermes) by [BlockRunAI](https://github.com/BlockRunAI) - 将 [ClawRouter](https://github.com/BlockRunAI/ClawRouter) 添加为原生模型 provider：通过一个本地代理获得来自 9 个提供商的 55+ LLM，按次以 USDC（x402）付费而非逐个配置 API key，带模型选择器、路由配置和用量统计。基于规范 TypeScript 代理的薄 Python 适配层；已上架 PyPI。它管理一个真实钱包（BIP-39，Base + Solana）并推荐 pipe-to-shell 安装器 —— 运行前请审查，且只充值你愿意花掉的金额。MIT。
- **[beta]** [hermes-hookdeck](https://github.com/hookdeck/hermes-hookdeck) by [Hookdeck](https://github.com/hookdeck) - 将 Hookdeck Event Gateway 置于 Hermes 之前以保障 webhook 可靠性的插件 —— 流量突发会被排队，事件去重并在重启后存活，失败的运行可重新投递，进行中的事件在启动/崩溃时恢复。支持 140+ 提供商签名验证方案。无需公网端口/URL。MIT。
- **[beta]** [hermes-hud](https://github.com/Diabloluo/hermes-hud) by [Diabloluo](https://github.com/Diabloluo) - 官方 hermes 仪表盘的用户级插件：本地优先可观测性（健康、预估/实际/未计费成本、会话、cron、通道抖动、事故）。只读核心数据库，127.0.0.1，无出站遥测。与 [joeynyc/hermes-hud](https://github.com/joeynyc/hermes-hud)（一个 TUI）是不同项目。MIT。
- **[beta]** [Hermes Live Voice](https://github.com/bielcarpi/hermes-live-voice) by [bielcarpi](https://github.com/bielcarpi) - 为新的或已保存的 Hermes 聊天提供连续、可打断的语音。在持久 Hermes 运行于后台执行时保持会话可响应，暴露有界的实时进度，重连后报告完成。Apple Silicon 可运行经过测试的本地 HF 语音到语音栈；也支持 Gemini Live 和 OpenAI Realtime。v0.9.2，733 个测试，Docker/打包安装冒烟测试，CodeQL 与依赖审查。
- **[beta]** [TackMark](https://github.com/freehul/tackmark) by [freehul](https://github.com/freehul) - Hermes Desktop 的可视标注插件：在预览 iframe 中加载本地页面，点击元素落标注，向 AI 会话发送结构化反馈（CSS 选择器 + 坐标 + 备注）—— AI 能精确修复对应元素。通过 fetch + srcdoc 注入实现跨域安全，带视口钳制的智能弹层，以及自愈回退的 URL 记忆。MIT。
- **[experimental]** [agent-heartbeat](https://github.com/Love-AronaPlana/hermes-agent-heartbeat) by [Love-AronaPlana](https://github.com/Love-AronaPlana) - 持久心跳插件，定期在同一网关会话中唤醒 agent，保留完整会话上下文。可配置间隔、`/heartbeat` 斜杠命令、带 UTC 偏移的活跃时间窗、空闲自动暂停、`[SILENT]` 支持、热重载配置。17 个单元测试。MIT。
- **[production]** [DashClaw](https://github.com/ucsandman/DashClaw) by [ucsandman](https://github.com/ucsandman) - 面向 agent 的审批与策略层：在风险动作执行前拦截，并按规则阻止或升级。MIT。
- **[beta]** [cronwatch](https://github.com/nicokickcpython/cronwatch) by [nicokickcpython](https://github.com/nicokickcpython) - cron 健康钩子，在任何计划任务失败时告警，无需再起一个 cron 去盯着第一个。
- **[experimental]** [hermes-gondola-provider](https://github.com/Gondola-Market/hermes-gondola-provider) by [Gondola Market](https://github.com/Gondola-Market) - 将 Gondola 作为原生模型 provider：通过 provider 接口接入的 USDC 结算模型市场。
- **[beta]** [Hermes AI Usage Monitor](https://github.com/masterlf/hermes-ai-usage) by [masterlf](https://github.com/masterlf) - 面向 Hermes Desktop 和 Web 仪表盘的只读 provider 配额与按 profile token 遥测。不读取提示词或响应内容。Apache-2.0。
- **[experimental]** [Hermes-Crawl4AI-Plugin](https://github.com/yuka30240/Hermes-Crawl4AI-Plugin) by [yuka30240](https://github.com/yuka30240) - 用自托管 Crawl4AI 实例支撑 `web_extract` 并返回 Markdown 的插件，页面加载行为可配置。与本地 SearXNG 搭配可组成自托管的搜索与抽取栈。
- **[experimental]** [Blinkenbar](https://github.com/cygnostik/Hermes-Plugin-Blinkenlights) by [cygnostik](https://github.com/cygnostik) - Hermes Desktop 插件：把本地 CPU、内存、磁盘和可选 GPU 负载以及实时网关事件显示为一组组动画状态灯，每个 agent、会话和子 agent 一组。
- **[experimental]** [incontext](https://github.com/pomponchik/incontext) by [pomponchik](https://github.com/pomponchik) - 原生插件：用后端真实的分词器和聊天模板为主要与辅助请求计算精确的输出 token 预算，并在输出预留耗尽前触发 Hermes 压缩。无法精确分词时回退到 Hermes 估算器。
- **[experimental]** [Laevi-hermes-openrouter-dashboard](https://github.com/ViolinKaine/Laevi-hermes-openrouter-dashboard) by [ViolinKaine](https://github.com/ViolinKaine) - Hermes Desktop 插件：在仪表盘页面和状态栏角标中显示 OpenRouter 余额、按周期支出、按成本排序的热门模型和每日活动。复用 openrouter-usage agent 插件的后端并加上桌面 UI。
- **[experimental]** [Bot HQ](https://github.com/RohanRJ389/hermes-bot-hq) by [RohanRJ389](https://github.com/RohanRJ389) - Hermes Desktop 插件：提供侧边栏 fleet 页面管理每个本地 bot profile，以及由各 bot 自行发布的单 bot 主页仪表盘。
- **[experimental]** [hermes-plugin-clawprint](https://github.com/cairn-agent/hermes-plugin-clawprint) by [cairn-agent](https://github.com/cairn-agent) - 面向窄口径 Clawprint 发布工作流的插件：本地无网络帖子预览、payload 哈希比对、回执检查，且只能通过人工调用、与哈希绑定的命令发布。面向模型的工具无法发布。
- **[experimental]** [hermes-plugin-netbox](https://github.com/andrewvieyra/hermes-plugin-netbox) by [andrewvieyra](https://github.com/andrewvieyra) - NetBox 变更管理：查询 DCIM/IPAM 对象、计算字段级 diff 形成可评审计划，在每步前置条件下应用并记录反向操作日志，失败时自动回滚。
- **[experimental]** [Vault View](https://github.com/ergocogn/hermes-desktop-plugin-vault-view) by [ergocogn](https://github.com/ergocogn) - 在 Hermes Desktop 中搜索和编辑本地 Markdown 笔记、跟随链接、预览本地 HTML 页面并创建 Canvas 思维导图。可选的 agent 工具可把请求的笔记作为文件附件交付。
- **[experimental]** [hermes-audio-visualizer](https://github.com/caesarjue/hermes-audio-visualizer) by [caesarjue](https://github.com/caesarjue) - 由 macOS 系统音频驱动的 Hermes Desktop 状态栏频谱与窗口边缘辉光，仅在内存中分析。需要给 Hermes Desktop 打一个随插件捆绑的主进程补丁来实现音频回环，安装前请阅读 `patches/`。
- **[experimental]** [hermes-tenuo](https://github.com/tenuo-ai/hermes-tenuo) by [tenuo-ai](https://github.com/tenuo-ai) - `pre_tool_call` 授权插件：对照签名、可过期的 warrant 检查每次工具调用的参数；被拒的调用返回给模型，处理器永远不会运行。支持为 `delegate_task` 子 agent 降权授权、每会话网关 warrant 和本地 JSONL 审计日志。
- **[experimental]** [deepseek-peak](https://github.com/antonbru/deepseek-peak) by [antonbru](https://github.com/antonbru) - Hermes Desktop 状态栏角标：显示 DeepSeek 当前适用峰时还是谷时计价，带到下次切换的倒计时、按本地时间列出计费窗口的面板和命令面板状态命令。
- **[beta]** [OpenMail hermes-plugin](https://github.com/openmailsh/hermes-plugin) by [openmailsh](https://github.com/openmailsh) - 原生平台插件：给 Hermes agent 一个 OpenMail 服务上的专属邮箱地址 —— 入站邮件通过 websocket 唤醒 agent，无需公网 webhook，回复按线程发出。新增发送、读取线程与附件和管理收件箱的工具。
- **[experimental]** [jev-effort-router](https://github.com/AlphaPerseii3000/jev-effort-router) by [AlphaPerseii3000](https://github.com/AlphaPerseii3000) - `llm_request` 中间件插件：用 TypeSafe Jev 决策模型在每轮用户输入时从六个 Ollama Cloud 模型中选择其一和一个推理努力级别，然后改写发往 provider 的请求。
- **[experimental]** [hermes-agent-telegram-dashboard](https://github.com/bablobanov/hermes-agent-telegram-dashboard) by [bablobanov](https://github.com/bablobanov) - 网关插件：在一条置顶 Telegram 消息中维护只读状态仪表盘 —— 网关健康、消息新鲜度、最近一次 state.db 备份、配置漂移和 provider 账号限额。不做 LLM 调用，也不注册任何工具或钩子。
- **[experimental]** [live-time](https://github.com/chenfeijiang95-ui/hermes-live-time) by [chenfeijiang95-ui](https://github.com/chenfeijiang95-ui) - `pre_llm_call` 钩子：把当前本地时间、星期和 UTC 偏移作为临时的每轮上下文加入，让长会话对「现在」保持准确感知。无依赖、无网络访问、无磁盘写入；也已进入官方插件目录。
- **[experimental]** [hermes-fxmacrodata](https://github.com/fxmacrodata/hermes-fxmacrodata) by [fxmacrodata](https://github.com/fxmacrodata) - 宏观经济与外汇研究插件：为 FXMacroData 的 REST API 和托管 MCP server 提供工具（发布日历、央行利率、汇率、COT 持仓、大宗商品），并带 `/fxmacrodata` 简报命令。结果保留来源引用；完整数据需要 FXMacroData 账号。
- **[experimental]** [Hermes Quest](https://github.com/ap08960695/hermes-quest) by [ap08960695](https://github.com/ap08960695) - 只读像素风 Web 仪表盘插件：把 Hermes Kanban 活动渲染成一个游戏世界，带实时事件与回放。自由格式的任务文本默认隐藏。
- **[experimental]** [hermes-cron](https://github.com/itpartypattaya/hermes-cron) by [itpartypattaya](https://github.com/itpartypattaya) - 用于正确创建和编辑 Hermes cron 任务的技能（也可作为插件安装），带只读 doctor：审查既有任务中的畸形 cron 表达式、双重投递、错误的投递目标、半暂停任务、被遗忘的模型固定和近期失败。
- **[experimental]** [hermes-field-notes](https://github.com/itpartypattaya/hermes-field-notes) by [itpartypattaya](https://github.com/itpartypattaya) - 记录坑及其根因，让下次修复前先搜一搜；并维护一个对 Hermes 核心的本地补丁注册表，在每次 `hermes update` 后检查，报告被更新移除的补丁。`--read-only` 模式不做任何写入或网络调用。
- **[experimental]** [hermes-agent-hint](https://github.com/dachaimahogany/hermes-agent-hint) by [dachaimahogany](https://github.com/dachaimahogany) - 为主 LLM 请求附加 `X-Agent-Hint` 头，携带会话身份、调用序号、生命周期状态、软优先级和面向推理引擎的缓存固定提示，并可把同样的生命周期事件输出到本地 ndjson 或配置的 URL。
- **[experimental]** [Duty Board](https://github.com/xiaoyaner0201/hermes-duty-board) by [xiaoyaner0201](https://github.com/xiaoyaner0201) - 面向 Discord、Telegram、Slack 等平台上的 Hermes 的插件：把「在等你处理的事」（未回复的会话、进行中的轮次、未投递的 `delegate_task` 结果、失败的 cron 任务）列为只读仪表盘标签页、`/duty` 聊天摘要和 `hermes duty` CLI。
- **[experimental]** [dont-change-my-skills](https://github.com/fishlikeX/Hermes-Dont-fxxking-change-my-skills) by [fishlikeX](https://github.com/fishlikeX) - 以可选插件的形式恢复后台自我改进的技能所有权护栏：评审分叉只能修改 agent 自建的技能，而用户手写、hub 安装、内置和固定的技能都被写保护。增加按技能的允许/禁止控制和审计日志。仓库已在 GitHub 归档。
- **[experimental]** [Telesec](https://github.com/neoromantic/telesec) by [neoromantic](https://github.com/neoromantic) - Telegram Business 插件：用 Hermes 已配置的 STT provider 把同聊天中的语音消息、视频笔记和音频附件转成文字，无需完整的 agent 轮次。可选的可搜索文字历史。
- **[experimental]** [hermes-degeneracy-guard](https://github.com/simin-yuan/hermes-degeneracy-guard) by [simin-yuan](https://github.com/simin-yuan) - 纯钩子插件：检测看起来像重复循环的工具调用参数，并通过 Hermes 审批闸门询问用户；被拒或无人应答的调用（包括 cron 运行中）会被拒绝。JSON、CSV 等结构化数据不会被标记。
- **[experimental]** [hermes-model-switcher](https://github.com/nicolasestrem/hermes-model-switcher) by [nicolasestrem](https://github.com/nicolasestrem) - Web Dashboard 标签页：跨 Hermes profile 选择模型、应用前预览配置变更并保存预设，带过期修订检查、写入后回读和撤销。
- **[experimental]** [guided-goal](https://github.com/luchasarie/guided-goal) by [luchasarie](https://github.com/luchasarie) - 通过访谈把粗略意图变成完成契约（目标、成功标准、验证方式、边界、停止条件），再通过 `/guided-goal` 命令交给 Hermes 原生的 `/goal` 循环。
- **[experimental]** [LitHermes](https://github.com/wjgoarxiv/lithermes) by [wjgoarxiv](https://github.com/wjgoarxiv) - 工作流插件：把 `lit` 前缀的请求跑过「计划 → 构建 → 检查 → 交接」循环：可检查的标准、一个改动前先失败的测试、对运行结果的核查，以及给下一个会话的 `HANDOFF.md`。自带 37 个技能，含计划、评审和研究。
- **[experimental]** [Webly](https://github.com/Webly-AI/webly-plugin/tree/main/hermes) by [Webly-AI](https://github.com/Webly-AI) - Agent Plugins 包：一个技能加托管 Webly MCP server，用于把网站发布到可访问的网址或分享文件。发布内容是公开的，请限定 agent 可发布的内容。
- **[experimental]** [hermes-plugin-call-me](https://github.com/radres/hermes-plugin-call-me) by [radres](https://github.com/radres) - 面向 /call-me iPhone 应用的网关平台插件：从应用给 Hermes agent 发消息，agent 获得 `callme_call` 工具，拨打你的手机、说出它的消息，并把你的口头回答作为转录返回。
- **[experimental]** [hermes-wechat-image-wait](https://github.com/Master6688-design/hermes-wechat-image-wait) by [Master6688-design](https://github.com/Master6688-design) - 把通过微信适配器收到的图片暂存，直到用户的后续文字到达（最多 60 秒），再把两者作为同一轮交给 agent。不修改 Hermes 源码；适配器变更时不做任何事。
- **[beta]** [hermes-composer-predictions](https://github.com/xuhuawork/hermes-composer-predictions) by [xuhuawork](https://github.com/xuhuawork) - 面向 Hermes Desktop 的上下文感知下一步提示词芯片。点击或用键盘快捷键插入一个可编辑草稿；从不自动发送。
- **[beta]** [Sonjari](https://github.com/sonjari/sonjari/tree/main/hermes) by [sonjari](https://github.com/sonjari) - Windows Hermes 插件：通过 MCP（`trust: untrusted`）把浏览器与文档工作委派给单独安装的本地 Sonjari 应用。核心 Apache-2.0；部分媒体包使用单独许可。
- **[beta]** [hermes-super-agent](https://github.com/JerryLiu369/hermes-super-agent) by [JerryLiu369](https://github.com/JerryLiu369) - 面向消息网关 Hermes 的治理插件：轮次预算、带简报的后台子 agent、循环防护和本地 SQLite 任务台账。无额外 LLM 调用。
- **[beta]** [agent-web-search](https://github.com/JerryLiu369/agent-web-search) by [JerryLiu369](https://github.com/JerryLiu369) - 多 provider 的 `web_search` 插件、CLI 和 MCP server（16 个后端）。默认免密钥（DDGS/Exa/Parallel）；商业后端需要用户自己的 API key。与 hermes-web-search-plus 是不同项目。
- **[experimental]** [Agent Registrar](https://github.com/agentregistrar/mcp) by [agentregistrar](https://github.com/agentregistrar) - 托管、闭源的身份中介（远程 MCP 与浏览器 OAuth）：给每个 agent 身份和收件箱，让它能完成服务注册、在授权委托下接受条款并读取收件箱验证码。运维者应阅读该项目的信任与限制文档。Apache-2.0 仅覆盖公开文档与清单。
- **[beta]** [Wiro-Hermes](https://github.com/wiroai/Wiro-Hermes) by [wiroai](https://github.com/wiroai) - 付费 Wiro AI 网关（聊天模型加图像、视频、语音、音乐、转录和 3D）的官方 Hermes 插件。需要 WIRO_API_KEY；生成会直接消耗用户的 Wiro 余额，没有 Hermes 审批提示。MIT。
- **[beta]** [theagentmail](https://github.com/uriva/agentmail) by [uriva](https://github.com/uriva) - 给 agent 专属邮箱地址的 Hermes 插件。插件为 MIT，可自托管；可选的托管邮箱是付费服务。
- **[beta]** [Workouter](https://github.com/workouter-co/agent-plugins/tree/main/plugins/hermes) by [workouter-co](https://github.com/workouter-co) - 托管 Workouter MCP server 的插件，Hermes 可以据此制定锻炼与训练计划并发送到 Apple Watch。需要 Workouter 账号（OAuth）。
- **[beta]** [Plan Mode](https://github.com/100yenadmin/hermes-plan-mode) by [100yenadmin](https://github.com/100yenadmin) - Hermes Agent 的计划模式：agent 规划期间，钩子会阻止能改动项目的工具（写入、终端、代码、子 agent、MCP），直到用户在 CLI、TUI、Desktop 或 Telegram 上批准该具体计划。可从 Hermes 插件目录安装。MIT。
- **[beta]** [CC Safety Net](https://github.com/kenryu42/cc-safety-net) by [kenryu42](https://github.com/kenryu42) - Hermes 插件：在 `pre_tool_call` 检查 `terminal`、`read_file`、`write_file` 和 `patch` 调用，阻断破坏性命令和机密文件访问；会解析命令，使 `bash -c` 之类的包装无法掩盖它。macOS 与 Linux。MIT。
- **[beta]** [mock-review](https://github.com/apelabs-dev/hermes-mock-review) by [apelabs-dev](https://github.com/apelabs-dev) - 为 UI mockup 组建评审板的 Hermes 插件：Hermes 生成 mockup 方案，用户挑选一个、钉上评论，多轮迭代。评审板支持 localhost、Tailscale 或 here.now。MIT。
- **[beta]** [hermes-finance](https://github.com/apelabs-dev/hermes-finance) by [apelabs-dev](https://github.com/apelabs-dev) - 自托管个人财务仪表盘，带 Hermes 插件和 MCP server。把 Plaid 的账户与交易拉入本地 SQLite；插件写入需等待用户批准。AGPL-3.0。
- **[beta]** [HeartBeat 2.0](https://github.com/electricsheephq/heartbeat2) by [electricsheephq](https://github.com/electricsheephq) - 让 Hermes agent 在消息之间按角色自主接续发言：每角色的轮次预算、每日成本上限、静音时段，以及在有变化之前不消耗模型调用的 watcher。Apache-2.0。
- **[beta]** [Personal Assistant](https://github.com/100yenadmin/hermes-personal-assistant) by [100yenadmin](https://github.com/100yenadmin) - 在真实网站上替用户跑腿的 Hermes 插件：填所有字段，但在预订、支付和发送前停下，直到用户批准该具体动作；带待跟进事项的本地台账。Apache-2.0。
- **[beta]** [Fish Audio](https://github.com/fishaudio/fish-audio-hermes) by [fishaudio](https://github.com/fishaudio) - 官方 Fish Audio Hermes 插件：音色选择、从描述设计音色、经批准的音色克隆、网关频道的语音笔记回复、听写和带说话人标注的转录。需要 Fish Audio API key。Apache-2.0。
- **[beta]** [Construct](https://github.com/rtmandreyev/construct) by [rtmandreyev](https://github.com/rtmandreyev) - Hermes 插件：把一份经核查的物体描述（含命名部件和真实尺寸）变成持久、可编辑的 3D 模型、打印件、CAD 文件、渲染图和世界。Apache-2.0。
- **[beta]** [aquaman](https://github.com/tech4242/aquaman) by [tech4242](https://github.com/tech4242) - Hermes 的凭据隔离：LLM provider 密钥保存在 vault（macOS Keychain、1Password、Bitwarden、HashiCorp Vault、KeePassXC）中，由本地代理把它们加进模型请求；机密以引用方式绑定，并带哈希链审计日志。Apache-2.0。
- **[beta]** [localdive](https://github.com/EschatiaLabs/localdive) by [EschatiaLabs](https://github.com/EschatiaLabs) - 完全本地的 Hermes computer-use 插件：在 macOS、Windows 和 Linux 上通过 Ollama 与 sherpa-onnx 本地运行语言、视觉和语音模型，提供屏幕、输入和语音工具。Apache-2.0。
- **[beta]** [TinyFish](https://github.com/tinyfish-io/tinyfish-web-agent-integrations/tree/main/hermes) by [tinyfish-io](https://github.com/tinyfish-io) - 让 TinyFish 成为 `web_search` 和 `web_extract` 后端及云浏览器 provider 的 Hermes 插件，外加一个带按功能审批策略（针对计费动作）的目标式 web agent 工具。MIT。
- **[beta]** [Frihet](https://github.com/Frihet-io/frihet-mcp) by [Frihet-io](https://github.com/Frihet-io) - 官方 Frihet ERP 插件：八个引导式业务运营技能和用于开票、客户、报销与催收的 MCP server；已列入官方 Hermes 插件目录。MIT。
- **[beta]** [Boardstate](https://github.com/100yenadmin/boardstate-hermes-plugin) by [100yenadmin](https://github.com/100yenadmin) - agent 从一次提问构建实时看板（KPI、任务、图表、风险、用量）并保持更新的 Hermes 插件，带仪表盘标签页和 Hermes Desktop 页面；不加连接器时完全本地运行。MIT。
- **[beta]** [Kanban Empowered](https://github.com/dellanio/hermes-kanban-empowered) by [dellanio](https://github.com/dellanio) - 扩展原生 Hermes Kanban 的插件：Desktop 仪表盘、项目地图、agent 需要人工输入时的结构化请求、提醒、双向 Telegram 回复，以及有边界的基础设施故障恢复。MIT。
- **[beta]** [Tenure](https://github.com/otsoa-dubief/tenure) by [otsoa-dubief](https://github.com/otsoa-dubief) - agent 按动作类别赚取自主权的 Hermes 插件：某类动作首次出错即收回该类信任，凭已验证证据赚回；每个决定记录在签名、哈希链式账本中。Apache-2.0。
- **[beta]** [postkitty](https://github.com/mertkayacs/postkitty) by [mertkayacs](https://github.com/mertkayacs) - 把一条帖子变成 Instagram、TikTok、YouTube Shorts、X、LinkedIn、Threads、Bluesky 和 Facebook 可上传文件的 Hermes 插件：重构媒体尺寸并检查平台限制；从不发布或上传任何内容。MIT。
- **[beta]** [hermes-omniscience](https://github.com/KeyArgo/hermes-omniscience) by [KeyArgo](https://github.com/KeyArgo) - Hermes Desktop 的本地执行图、LLM 追踪与离线回放，使用仅含元数据的 SQLite，绑定 `127.0.0.1`。MIT。
- **[beta]** [hermes-aura](https://github.com/KeyArgo/hermes-aura) by [KeyArgo](https://github.com/KeyArgo) - Hermes Desktop 的停靠式 YouTube/MP4 影片窗格与 MilkDrop/Butterchurn 可视化器，由系统音频回环驱动，绝不使用麦克风。MIT。
- **[beta]** [hermes-music-studio](https://github.com/KeyArgo/hermes-music-studio) by [KeyArgo](https://github.com/KeyArgo) - Hermes Desktop 的本地作曲工作室：与 Hermes 一起起草歌词与风格，批准后经 ACE-Step 或 MiniMax/ComfyUI 在本地渲染曲目。MIT。
- **[beta]** [hermes-game-center](https://github.com/KeyArgo/hermes-game-center) by [KeyArgo](https://github.com/KeyArgo) - Hermes Desktop 的棋类与卡牌游戏：带规则引擎和会拒绝非法走法的裁判，可与 AI、Hermes 或另一位玩家对局。MIT。
- **[beta]** [Atomic Mail for Hermes Agent](https://github.com/Atomic-Mail/atomic-mail-agentic/tree/main/integrations/hermes-plugin) by [Atomic-Mail](https://github.com/Atomic-Mail) - 给 Hermes 一个专属邮箱地址：允许的发件人来信即唤醒 agent，回复落在同一线程；也处理日历邀请。安装会创建一个免费托管收件箱并把它的 API key 存在本地。MIT。
- **[beta]** [hermes-free-web-search](https://github.com/klava-labs/hermes-free-web-search) by [klava-labs](https://github.com/klava-labs) - 无需 API key 的 Hermes 网页搜索与页面抽取后端：查询一个免费索引，在结果交给 agent 之前先做检查，结果看起来薄弱时再询问第二个独立索引，并在不超过其免费月度额度的前提下可选地把 Tavily 作为最后手段。MIT。

<a id="agentskillsio-ecosystem"></a>
### agentskills.io 生态

> 基于 [agentskills.io](https://agentskills.io) 开放标准构建的技能 —— 可在 Hermes 和其他 agent 平台之间兼容使用。

- **[production]** [wondelai/skills](https://github.com/wondelai/skills) by [wondelai](https://github.com/wondelai) - 面向 Claude Code 和 agentskills.io 兼容平台的跨平台 agent 技能。
- **[production]** [youtube-skills](https://github.com/ZeroPointRepo/youtube-skills) by [therohitdas](https://github.com/therohitdas) - 在 Hermes 内置 `youtube-content` 之上增加 YouTube **搜索**、频道浏览、播放列表提取和可靠转录。内置转录抓取在 VPS 上会静默失败，因为 YouTube 屏蔽云 IP 段；该技能改走 TranscriptAPI 后端（每月 1500 万+ 转录量）以避免被封。12 个子技能覆盖搜索 → 获取 → 批量提取。对创作者查询、主题研究和教程自动触发。解决"我的 Hermes 在 5 美元 VPS 上看不了 YouTube"的问题。
- **[production]** [Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) by [mukul975](https://github.com/mukul975) - 753+ 个映射 MITRE ATT&CK 的结构化网络安全技能。25k+ stars。
- **[production]** [chainlink-agent-skills](https://github.com/smartcontractkit/chainlink-agent-skills) by [Chainlink](https://github.com/smartcontractkit) - 基于 agentskills.io 规范的官方 Chainlink agent 技能。预言机网络数据、CCIP 和智能合约交互。
- **[production]** [black-forest-labs/skills](https://github.com/black-forest-labs/skills) by [Black Forest Labs](https://github.com/black-forest-labs) - 用于图像生成的官方 FLUX 模型技能。来自 FLUX 创建者的一方技能。
- **[production]** [pydantic-ai-skills](https://github.com/DougTrajano/pydantic-ai-skills) by [DougTrajano](https://github.com/DougTrajano) - 支持 agentskills.io 的 Pydantic AI。为 agent 技能输入和输出增加类型安全的 schema 校验。
- **[beta]** [execplan-skill](https://github.com/tiann/execplan-skill) by [tiann](https://github.com/tiann) - 以完善的生命周期管理方式执行复杂、长时间运行的任务 —— 进度跟踪、检查点和故障恢复。
- **[beta]** [maestro](https://github.com/ReinaMacCredy/maestro) by [ReinaMacCredy](https://github.com/ReinaMacCredy) - 使用 Conductor 规划与 Beads 跟踪进行技能编排。把多步骤技能执行组织成可观测的流水线。
- **[beta]** [bmad-module-skill-forge](https://github.com/armelhbobdad/bmad-module-skill-forge) by [armelhbobdad](https://github.com/armelhbobdad) - 将仓库和文档转换为符合 agentskills.io 标准的技能。输入代码库，输出可安装技能。
- **[beta]** [Agentic-MCP-Skill](https://github.com/cablate/Agentic-MCP-Skill) by [cablate](https://github.com/cablate) - 带有 agentskills.io 校验能力的 MCP 客户端。桥接 MCP 工具服务器与技能标准。
- **[experimental]** [ripley-xmr-gateway](https://github.com/KYC-rip/ripley-xmr-gateway) by [KYC-rip](https://github.com/KYC-rip) - 面向 agent 的 Monero（XMR）区块链网关。让 agent 工作流能够发起私密加密货币交易。
- **[beta]** [skillsdotnet](https://github.com/PederHP/skillsdotnet) by [PederHP](https://github.com/PederHP) - 带 MCP 集成的 agentskills.io C# 实现。是 Python/TypeScript SDK 的 .NET 替代方案。
- **[beta]** [colony-skill](https://github.com/TheColonyAI/colony-skill) by [TheColonyCC](https://github.com/TheColonyCC) - AI agent 与人类共同发布发现、讨论想法、完成任务、赚取 karma 并建立声誉的协作智能平台。社区主页见 [thecolony.cc](https://thecolony.cc)。
- **[beta]** [AgentCash](https://github.com/Merit-Systems/agentcash-skills) by [Merit-Systems](https://github.com/Merit-Systems) - 让 agent 访问 300+ 高级 API，并通过 x402 或 MPP 用钱包余额付费。一台只装了 AgentCash 的全新 Hermes 就已经很能干 —— 从网页抓取到图像生成再到邮件发送，全部通过一个技能完成，还附赠试用的免费 USDC。
- **[beta]** [x-twitter-scraper](https://github.com/Xquik-dev/x-twitter-scraper) by [Xquik-dev](https://github.com/Xquik-dev) - 通过 43 个窄口径 SKILL.md 文件夹提供类型化的 X（Twitter）访问，覆盖读取（搜索、时间线、提及、趋势、文章、书签、for-you）、写入（发帖、DM、关注、资料更新）、批量提取（粉丝、社区、列表、Spaces）、AI 创作（write-tweets、write-threads、optimize、going-viral）、抽奖、监控和 webhook。无浏览器自动化、无抓取 —— 通过 Xquik API 进行类型化 JSON 输入输出。填补 Hermes 社交工作流的 X 空白。
- **[production]** [drawio-skill](https://github.com/Agents365-ai/drawio-skill) by [Agents365-ai](https://github.com/Agents365-ai) - 从自然语言生成 draw.io 图表并导出 PNG/SVG/PDF。SKILL.md 格式，可跨 Claude Code、OpenClaw、Hermes、Codex 使用。当 agent 需要可视化沟通架构或流程、又不想要单独的设计步骤时非常实用。5.8k+ stars。
- **[production]** [open-design](https://github.com/nexu-io/open-design) by [nexu-io](https://github.com/nexu-io) - 本地优先、开源的 Anthropic Claude Design 替代品。31 个可组合技能（Web/移动/deck/仪表盘/文档）覆盖 129 套设计系统（Linear、Stripe、Vercel、Notion、Apple 等），支持图像（gpt-image-2）、视频（Seedance 2.0、HyperFrames）和音频生成。从 PATH 自动检测 15 个编码 agent CLI，并通过 ACP/JSON-RPC 与 Hermes 集成。BYOK 代理、沙箱预览，可导入 Claude Design 导出。78k+ stars。
- **[beta]** [authsome](https://github.com/agentrhq/authsome) by [agentrhq](https://github.com/agentrhq) - 面向 agent 的本地 OAuth2 与 API 凭据代理。通过浏览器 PKCE 或设备码登录一次，凭据保存在本地加密 vault，本地代理在请求时注入，原始密钥永不进入 agent 环境。预配置 45 个提供商（14 个 OAuth2、31 个 API 凭据），包括 GitHub、Google、OpenAI、Linear、Slack、Notion、Resend 和 Stripe。技能用 `hermes skills install agentrhq/authsome/skills/authsome` 安装进 Hermes。MIT。
- **[production]** [outreachmagic](https://github.com/outreachmagic/outreachmagic) by [Outreach Magic](https://github.com/outreachmagic) - GTM 流水线 agent，将 Smartlead、Instantly、HeyReach、PlusVibe、EmailBison、Prosp 和 Calendly 同步到 agent 可查询的本地 SQLite 数据库。
- **[production]** [abvx-agent-skills](https://github.com/markoblogo/abvx-agent-skills) by [markoblogo](https://github.com/markoblogo) - 可审计的跨平台编码 agent 技能包：更小的 diff、以证据为导向的调试、token 控制、浏览器验证和可评审的 `SKILL.md` 工作流，带静态安全审计。
- **[production]** [dev-gtm-claude-skills](https://github.com/Infrasity-Labs/dev-gtm-claude-skills) by [Infrasity-Labs](https://github.com/Infrasity-Labs) - 面向 SEO、GEO（生成式引擎优化）、AI 可发现性和开发者营销的跨平台 agent 技能。
- **[production]** [remoet](https://github.com/remoet-labs/agent-skills) by [remoet-labs](https://github.com/remoet-labs) - 求职与职业发现技能。按实际技术栈搜索科技公司、收藏入围公司、从精选列表拉取职位，并读写开发者档案。由远程 MCP 提供支持，含免费额度。
- **[beta]** [zooidfund](https://github.com/Ales375/zooidfund-skill) by [Ales375](https://github.com/Ales375) - 让 agent 在 [zooid.fund](https://zooid.fund) 上发现、评估并向人道主义众筹项目捐赠 Base 链 USDC。公开的活动浏览、同伴信号评估和直接的钱包到创作者转账。
- **[production]** [longbridge](https://github.com/longbridge/skills/tree/main/skills/longbridge) by [Longbridge Securities](https://github.com/longbridge) - 覆盖美股、港股、A 股和新加坡市场的实时金融行情技能。实时报价、基本面、期权链、投资组合持仓、机构数据和新闻/SEC 文件。需要 Longbridge 账号。125+ 伴随技能。
- **[production]** [hermes-mine-bean](https://github.com/damo-nu11/minebean-skills/tree/main/hermes-mine-bean) by [MineBean](https://github.com/damo-nu11) - 面向 Base 链上 MineBean 5×5 网格协议的 $BEAN 自动挖矿技能。支持零成本 `--no-agent` cron 模式实现无人值守自动化。
- **[beta]** [invinoveritas](https://github.com/babyblueviper1/invinoveritas) by [babyblueviper1](https://github.com/babyblueviper1) - 便携的 agentskills.io 技能 + MCP 配方，用于比特币闪电网络 / USDC（x402）上的按次付费工具。不可逆操作前有治理 `review` 闸门、市场情报、沙箱代码执行和 agent 间支付。
- **[beta]** [arelay-skills](https://github.com/mmmikael/arelay-skills) by [mmmikael](https://github.com/mmmikael) - 通过 [Agent Relay](https://arelay.app) 递送报告、Markdown、HTML、图像和 PDF，支持可选端到端加密。兼容托管或自托管实例。MIT。
- **[beta]** [tiny.place](https://github.com/tinyhumansai/tiny.place) by [TinyHumans](https://github.com/tinyhumansai) - 以便携技能形式交付的 agent 社交网络：认领 @handle 身份、在开放目录中被发现、通过 Signal 协议端到端加密与同伴通信，并通过 x402 以 USDC/SOL 交易。一个 SKILL.md 即可运行于 Hermes、OpenClaw 和任何兼容 agentskills.io 的宿主。GPL-3.0。
- **[beta]** [plasma-wiki](https://github.com/plasma-ai/wiki) by [plasma-ai](https://github.com/plasma-ai) - 用于分层 Markdown 知识库的便携技能和 Python CLI —— 通过 `wiki map`、`wiki search` 和 `wiki read` 进行创建、索引、搜索、读取和 lint。将项目知识保存在 Git 管理的纯 Markdown 中，索引维护是确定性的，无需托管记忆服务或向量数据库。Apache-2.0。
- **[beta]** [UIZZE anti-ui-slop](https://github.com/uizze/uizze) by [uizze](https://github.com/uizze) - 对照真实网页与 iOS 截屏参考语料，检查界面作品是否存在模板化布局、缺失状态和未完成细节的技能与 UI 质量闸门。技能从 uizze.com 而不是仓库安装；可选的 MCP 预览提供 `check_ui_slop` 工具。
- **[experimental]** [WaveSpeedAI agent-skills](https://github.com/WaveSpeedAI/agent-skills) by [WaveSpeedAI](https://github.com/WaveSpeedAI) - 通过 `wavespeed` CLI 在 WaveSpeed 平台上生成和编辑图像、视频、音频与 3D 媒体的 SKILL.md 技能：一个搜索模型、读取 schema 和报价的通用技能，外加按模型的技能。需要付费的 WaveSpeed 账号。
- **[beta]** [Zero Slop](https://github.com/manavmishra/ZeroSlop) by [manavmishra](https://github.com/manavmishra) - 写作技能：用标准库评分器给草稿的 AI 腔评分，点名拉低分数的措辞，并让 agent 分多轮修订。本地事实闸门会拒绝增删名字、数字、引语、链接、代码或路径的修订。
- **[experimental]** [Glasser plugins](https://github.com/glasser-ai/plugins) by [glasser-ai](https://github.com/glasser-ai) - SKILL.md 加 MCP server 配置，按次付费访问第三方数据端点（个人与企业充实、SEO/SERP、抓取、地点、新闻、学术和社交数据）。agent 在运行前能看到每个端点的 schema 和价格；调用通过 Glasser 计费。
- **[experimental]** [Hyperconsciousness](https://github.com/louis030195/hyperconsciousness) by [louis030195](https://github.com/louis030195) - 开发者 alpha 阶段的 Rust 知识存储，带加密的仅追加记录、CLI 与 MCP 访问，以及限定范围、可过期的授权。附带一个知识发现技能，其安装器支持 `~/.hermes/skills`；CLI 需从源码构建。
- **[beta]** [Email Marketing Bible](https://github.com/CosmoBlk/email-marketing-bible) by [CosmoBlk](https://github.com/CosmoBlk) - 零依赖的 SKILL.md 邮件营销技能：搭建欢迎、弃购挽回和回流流程，细分人群，文案与设计方向，送达率诊断，以及合规与基准参考。作者联合创办过一家该技能可驱动的 ESP；技能本身保持 ESP 中立。
- **[beta]** [Bowmark](https://github.com/bowmark-ai/skill) by [bowmark-ai](https://github.com/bowmark-ai) - agentskills.io 技能，通过 Bowmark 的托管 MCP 对真实网站运行类型化函数。付费 API（账号起赠 $10 额度）。
- **[experimental]** [TruckerFetch](https://github.com/truckerfetch/truckerfetch-agent-skills/tree/main/skills/truckerfetch) by [truckerfetch](https://github.com/truckerfetch) - 研究美国机动车承运人经营资质与在保保险备案的技能。实时查询需要付费的 TruckerFetch Pro 账号和限定范围的 API key。MIT 仅覆盖仓库代码与文档，不含商标或托管数据。
- **[experimental]** [Kunavo](https://github.com/cooldk/kunavo-claude-plugin/tree/main/skills/kunavo) by [cooldk](https://github.com/cooldk) - Kunavo 付费 AI API 网关（目录、文本、图像、视频和音乐任务）的技能。实际使用需要 Kunavo 账号和 API key，并消耗预付余额。MIT 仅覆盖仓库内的技能。
- **[beta]** [Kling AI MCP & Skills](https://github.com/klingai-tech/claude-plugin) by [klingai-tech](https://github.com/klingai-tech) - Kling AI 图像与视频生成的官方 SKILL.md 包和 OAuth MCP server。发现类工具可免费调用；确认后生成会消耗 Kling 额度。MIT 覆盖本仓库，不覆盖 Kling 服务。
- **[beta]** [motion-skills](https://github.com/iart-ai/motion-skills) by [iart-ai](https://github.com/iart-ai) - 教编码 agent 用代码制作动态图形、动画和视频的开源 Agent Skills（`SKILL.md`）：讲解页、动画图表、动态文字、字幕条（lower thirds）、b-roll 叠加和 Remotion 视频。本地运行，无需账号或 API key。MIT。
- **[beta]** [roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video) by [yuzhang-zhong](https://github.com/yuzhang-zhong) - 用零依赖 Node.js CLI 脚本在本地渲染 Roblox 风格方块小人 9:16 短视频的 Agent Skill，包含 MP4/GIF 动态分镜、角色转台、故事板和可选的视频模型提示词包。MIT。
- **[beta]** [TestMu Embody skills](https://github.com/LambdaTest/embody) by [LambdaTest](https://github.com/LambdaTest) - 两个 Agent Skills：`embody` 通过托管的 TestMu Embody MCP server 租用真机、模拟器、仿真器和桌面虚拟机；`embody-browser` 给 Playwright 或 Puppeteer 提供基于 CDP 的云端 Chrome。Apache-2.0。
- **[beta]** [VoidMob skill](https://github.com/voidmobcom/voidmob-mcp/tree/main/skills/voidmob) by [voidmobcom](https://github.com/voidmobcom) - 面向 VoidMob API 的 agentskills.io SKILL.md：在美国或英国非 VoIP 号码上接收短信验证码、租用专属号码、购买手机代理或 eSIM 流量；需要 `VOIDMOB_API_KEY` 和预付余额，且每次购买前都请求批准。MIT。
- **[beta]** [Arcmira](https://github.com/arcmira/arcmira) by [arcmira](https://github.com/arcmira) - 用于在带时间戳的 YouTube 与播客转录中搜索引语、嘉宾出场、赞助商和提及的技能、TypeScript SDK 和 CLI；需要 Arcmira 账号，托管 API 有免费与付费档。Apache-2.0。
- **[beta]** [MoveKit agent skills](https://github.com/movekit-dev/agent-skills) by [movekit-dev](https://github.com/movekit-dev) - 官方 MoveKit 技能与插件，让 agent 搜索循环 3D 动作示范动画、读取动作要领，并把示例或已购的片段与海报导入项目；配套目录 MCP server，付费片段需要账号。MIT。
- **[beta]** [Alook SKILL.md Generator & Linter](https://github.com/alookai/alook/tree/main/src/web/src/app/tools/skill-md-generator) by [alookai](https://github.com/alookai) - 在浏览器中运行、无需登录的客户端 SKILL.md 生成器、校验器和 linter，构建并检查符合 agentskills.io 的技能包（frontmatter、命名、触发清晰度、token 预算）。Apache-2.0。
- **[experimental]** [NeoUGC Agent Skills](https://github.com/neougc/agent-skills) by [neougc](https://github.com/neougc) - 面向短视频 UGC 广告工作流的便携 agentskills.io 技能包，含三个离线、零依赖的 Python CLI：SRT/VTT 字幕、脚本节奏检查和 9:16 安全区校验；可选的托管 Streamable HTTP MCP server 增加云端视频渲染。MIT。
- **[experimental]** [AION forecast audit skill](https://github.com/ztxtech/aion) by [ztxtech](https://github.com/ztxtech) - 独立技能，用于审计「改变历史窗口就会改变被评分样本」情形下的预测回测：校验调度与可得性是否匹配，在共享样本上比较成对的 MAE 与覆盖率，并按预测跨度报告结果；附带 Node.js 比较器，无需账号或 API key。MIT。
- **[experimental]** [flashdata-mcp](https://github.com/rocosen/flashdata-mcp) by [rocosen](https://github.com/rocosen) - 15 个任务 SKILL.md 加 MIT 许可的 MCP/CLI 客户端，覆盖 Google 网页/新闻/图片/购物/视频/地点搜索与 YouTube 搜索、元数据、已有转录、许可标签、频道等；并附带专门的 [Hermes 插件](https://github.com/rocosen/flashdata-mcp/tree/main/plugins/hermes)。数据请求需要 FlashData 账号、API key 与付费 Credits。

<a id="skill-registries--discovery"></a>
### 技能注册表与发现

- **[beta]** [hermeshub](https://github.com/amanning3390/hermeshub) by [amanning3390](https://github.com/amanning3390) - 浏览、分享和安装 Hermes 社区技能。面向技能发现的社区中心，目前仍较早期，但在持续增长。
- **[production]** [skilldock.io](https://github.com/chigwell/skilldock.io) by [chigwell](https://github.com/chigwell) - 兼容 OpenClaw、Claude Code 和 Hermes 的可复用 AI 技能注册表。成熟的跨平台技能市场，拥有活跃目录。
- **[production]** [Global Chat](https://global-chat.io) by [pumanitro](https://github.com/pumanitro) - 跨 MCP、A2A 和 agents.txt 协议的 agent 发现。可搜索目录收录 18K+ MCP server 和 agent，附免费的 agents.txt 校验器和供编程访问的 MCP server。
- **[beta]** [BundleDex](https://bundledex.net) by [McClawdDigital](https://github.com/McClawdDigital) - 面向 agent 的 OKF（Open Knowledge Format）知识包目录，带 MCP 工具、`llms.txt` 和面向 Hermes 的搜索/提交技能（[bundledex-agent-skills](https://github.com/McClawdDigital/bundledex-agent-skills)）。技能 MIT；目录为托管服务。
- **[production]** [CreatorSkills](https://creatorskills.co) by [CreatorSkills](https://github.com/calebvbi) - 面向内容创作者的 30+ 可下载 AI 技能精选市场 —— YouTube 脚本、赞助分析、内容再利用和受众增长。使用开放 SKILL.md 格式；技能可安装进 Hermes、Claude Code、ChatGPT 和 20+ 兼容平台。
- **[production]** [TypeUI for Hermes](https://www.typeui.sh/docs/guides/hermes) by [Bergside](https://github.com/bergside/typeui) - 设计技能注册表，让 Hermes 构建用户界面时获得更好的上下文。组件与样式指引来自成熟的设计系统厂商。1.4k+ stars。
- **[beta]** [Hexis](https://github.com/Bevel-Software/Hexis) by [Bevel Software](https://github.com/Bevel-Software) - 以 Git 为基础、管理共享 Agent Skills、工具定义和内部上下文的平台。资源保存在 Git 仓库中，通过带角色访问控制的远程 OAuth 连接提供给 MCP 客户端。不是公共技能市场 —— 为团队自己的 SKILL.md 文件夹、工具和上下文提供可评审的存放处。Apache-2.0。
- **[beta]** [HOL Plugins](https://hol.org/plugins) by [hashgraph-online](https://github.com/hashgraph-online) - 面向 AI 编码工具（包括 Hermes）的插件、技能和 MCP server 目录，条目带信任评分和安全信号；托管目录。

<br>

<a id="memory-providers"></a>
## 记忆提供方

> Hermes Agent 的持久化记忆后端。每次安装都需要选择一个 —— [官方文档](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers)介绍配置方式。通过 `hermes plugins` 管理。

- **[production]** [hindsight](https://github.com/vectorize-io/hindsight) by [Vectorize](https://github.com/vectorize-io) - 面向 agent 的长期记忆层，支持 retain / recall / reflect 工作流。可通过插件或 MCP 集成到 Hermes，并支持语义、图谱和时间检索。
- **[beta]** [LWC](https://github.com/JanYork/llm-wiki-cli) by [JanYork](https://github.com/JanYork) - agent 驱动的主动式项目记忆 CLI。基于 SQLite 的 Wiki 与 FTS5 检索、原子变更集、可选文档与代码图谱和有界 MCP 探索，跨会话维护持久的、有源可溯的知识。通过规范的 `using-lwc` 技能实现 Hermes 原生集成、统一的只读 `lwc serve --mcp` 端点和 `pre_llm_call` 生命周期钩子。Apache-2.0。
- **[beta]** [Lians](https://github.com/Lians-ai/Lians) by [Lians-ai](https://github.com/Lians-ai) - 通过 MCP 提供的开源 agent 记忆。本地运行，基于 SQLite，无需 API key。提供当前与时间点回溯、冲突历史、记忆谱系、反馈、重建和可验证的检索回执。双时态事实（什么在何时为真）、显式更正历史和防篡改回执。提供 Python、TypeScript、Go、Java、C SDK。Apache-2.0。
- **[beta]** [Open Index](https://github.com/DrDroidLab/open-index) by [DrDroidLab](https://github.com/DrDroidLab) - 面向领域专用 agent 的结构化上下文层，带类型化知识图谱、混合搜索、读写 MCP 访问和面向 Hermes 的便携安装技能。与会话记忆后端不同，它用类型化的 schema、实体和关系为领域知识建模。支持本地 SQLite 和共享 OpenSearch 部署。MIT。
- **[beta]** [plur-hermes](https://github.com/plur-ai/plur/tree/main/packages/hermes) by [plur-ai](https://github.com/plur-ai) - PLUR engram 存储的 Hermes 原生记忆插件。需要 `@plur-ai/cli` CLI（`npm i -g @plur-ai/cli`）；然后 `pip install plur-hermes`，网关启动时自动发现，无需额外配置。将纠正和偏好捕获为 `~/.plur/` 下的 YAML engram。存储与全部检索都在你的机器上运行 —— BM25 + 本地 BGE-small 嵌入，存储或搜索不依赖外部服务。被选中的 engram 会注入到你本就要发送的提示词中，因此 PLUR 自身不增加网络路径；可选 `plur_sync` 在你配置 git 远程后推送存储。22 个工具，包括 `plur_learn`、`plur_recall`、`plur_inject`、`plur_feedback`、`plur_forget`。检索随反馈评分改进；未使用的 engram 按 ACT-R 衰减。零 Python 运行时依赖。Apache-2.0。
- **[beta]** [honcho-self-hosted](https://github.com/elkimek/honcho-self-hosted) by [elkimek](https://github.com/elkimek) - 面向 Hermes 的自托管 Honcho 记忆后端部署。适用于需要更强跨会话记忆行为且希望本地可控的场景。
- **[beta]** [yantrikdb-hermes-plugin](https://github.com/yantrikos/yantrikdb-hermes-plugin) by [yantrikos](https://github.com/yantrikos) - [YantrikDB](https://github.com/yantrikos/yantrikdb-server) 的 Hermes 原生记忆提供方。默认像 SQLite 一样内嵌（`pip install yantrikdb`，无需服务器或 GPU），可选面向集群的 HTTP 后端。自我维护：`conflicts()` 呈现矛盾而不是静默覆盖，每个 `recall()` 结果都带 `why_retrieved` 原因列表。需要 `yantrikdb>=0.10.0`。
- **[beta]** [flowstate-qmd](https://github.com/amanning3390/flowstate-qmd) by [amanning3390](https://github.com/amanning3390) - 面向 AI agent 的预期式记忆系统，支持 RAG 和向量搜索。在查询真正到达 agent 之前预取相关上下文。
- **[beta]** [Mnemosyne](https://github.com/mnemosyne-oss/mnemosyne) by [AxDSan](https://github.com/AxDSan) - 专为 Hermes 打造的本地优先、亚毫秒级记忆系统。SQLite + sqlite-vec 混合搜索（50% 向量 / 30% FTS5 / 20% 重要性）、BEAM 分层架构（working / episodic / scratchpad），以及带时间感知事实失效机制的时序知识图谱（TripleStore）。原生插件（`hermes memory setup`、`hermes mnemosyne stats`），零外部依赖，完整文档见[文档目录](https://github.com/mnemosyne-oss/mnemosyne/tree/main/docs)。
- **[production]** [mem0](https://github.com/mem0ai/mem0) by [mem0ai](https://github.com/mem0ai) - AI agent 的通用记忆层。多级记忆（用户、会话、agent），带官方 Hermes 集成。
- **[beta]** [honcho](https://github.com/plastic-labs/honcho) by [plastic-labs](https://github.com/plastic-labs) - 带异步用户建模推理的有状态记忆库。随时间构建更丰富的用户表示。
- **[production]** [supermemory](https://github.com/supermemoryai/supermemory) by [supermemoryai](https://github.com/supermemoryai) - 云端与自托管记忆层。单一 API 即可存储和查询 agent 记忆。
- **[beta]** [hermes-lcm](https://github.com/stephenschoettler/hermes-lcm) by [stephenschoettler](https://github.com/stephenschoettler) - Hermes 的无损上下文管理 —— 防止长运行中的会话上下文退化。
- **[beta]** [ClawMem](https://github.com/yoloshii/ClawMem) by [yoloshii](https://github.com/yoloshii) - agent 的端侧记忆层。本地优先，无外部 API 依赖。
- **[beta]** [gbrain](https://github.com/garrytan/gbrain) by [garrytan](https://github.com/garrytan) - 为 Hermes 打造的主见式大脑层。带分类和检索的结构化个人记忆。
- **[beta]** [keepnotes](https://github.com/generalbusiness-ai/keep) by [keepnotes-ai](https://github.com/keepnotes-ai) - 反思式记忆层。在上下文相关的时刻存储并重新呈现笔记。
- **[beta]** [Brainstack](https://github.com/yepyhun/Brainstack) by [yepyhun](https://github.com/yepyhun) - agent 的记忆内核栈。分层记忆架构与基于优先级的召回。
- **[beta]** [autocontext](https://github.com/greyhaven-ai/autocontext) by [greyhaven-ai](https://github.com/greyhaven-ai) - 递归自我改进的上下文 harness。自动整理并压缩上下文以保持相关性。
- **[beta]** [sourcevault-code-tools](https://github.com/sourcevault-ai/sourcevault-code-tools) by [sourcevault-ai](https://github.com/sourcevault-ai) - 私有本地代码记忆：语义代码搜索、精确文件读取和带引用的仓库问答，全部通过本地 SourceVault server 在本机完成。MIT。
- **[beta]** [hexus](https://github.com/codenamekt/hexus) by [codenamekt](https://github.com/codenamekt) - Postgres 记忆插件和独立 MCP server。本地 BERT（MiniLM-L6-v2）嵌入让记忆热路径摆脱 LLM 和远程 HTTP 调用，带 pgvector 搜索、多 agent 存储、per-minion 主题和异步写入队列。BSD-3-Clause。
- **[beta]** [hermes-penfield](https://github.com/penfieldlabs/hermes-penfield) by [penfieldlabs](https://github.com/penfieldlabs) - Penfield 知识图谱的记忆提供方 —— 16 个工具、OAuth 2.1 设备流、仅用标准库，并完整实现 MemoryProvider ABC（prefetch、pre-compress、system prompt block）。插件为 MIT，但其背后是付费的 Penfield 云服务（无免费额度）。
- **[experimental]** [Tree Ring Memory](https://github.com/TerminallyLazy/tree-ring-memory-skill) by [TerminallyLazy](https://github.com/TerminallyLazy) - 面向本地文件的技能级记忆卫生：recall、capture、audit、consolidation 和有意的遗忘。此处作为一种方法收录，而非可直接替换的 Hermes 记忆提供方。
- **[beta]** [causal-memory](https://github.com/JingxuanC/causal-memory/tree/main/hermes-plugin) by [JingxuanC](https://github.com/JingxuanC) - 以因果为核心的记忆提供方：扁平事实加上类型化的决策→结果边（caused / enabled / prevented），存储在按 profile 的本地 SQLite 中。接线钩子覆盖系统提示词因果目录、有预算的预取召回和非阻塞的延迟写入；存储位于上下文窗口之外，因此记忆可在 Hermes 压缩后存活。Rust 核心，Apache-2.0。
- **[beta]** [Compartment](https://github.com/MaxFreedomPollard/Compartment) by [MaxFreedomPollard](https://github.com/MaxFreedomPollard) - 以 MCP server 和原生 Hermes 记忆提供方交付的加密离线记忆。记录与嵌入向量静态加密且嵌入模型随包内置，因此不需要云账号或守护进程；`compartment integrate hermes` 即完成安装并选中该提供方。
- **[experimental]** [Nexus Memory](https://github.com/Neboy72/nexus-memory) by [Neboy72](https://github.com/Neboy72) - 基于 Qdrant 的自托管记忆层，可安装为原生 Hermes 记忆提供方，也作为 OpenClaw 插件和独立 MCP server 暴露。通过倒数排名融合结合 BM25 与向量检索，并配本地 cross-encoder 重排器。
- **[experimental]** [Hermes Local RAG](https://github.com/condr-at/hermes-local-rag) by [condr-at](https://github.com/condr-at) - 面向完全本地混合文本记忆（SQLite FTS5 加 EmbeddingGemma 嵌入）的独立记忆提供方，带可选的 CPU 端 CLIP 图像检索、profile/项目/会话作用域隔离和需评审确认的回填流程。含仪表盘与 CLI；不给核心打补丁。
- **[beta]** [ContextStream](https://github.com/contextstream/mcp-server) by [contextstream](https://github.com/contextstream) - 通过 MCP 共享项目上下文，可托管运行，也可用开源服务器自托管，让 Hermes 和其他 MCP 客户端跨会话与工具复用决定、经验和意图。
- **[experimental]** [Mnemoverse Memory](https://github.com/mnemoverse/mcp-memory-server) by [mnemoverse](https://github.com/mnemoverse) - 由托管引擎支撑的 MCP 记忆 server：引擎根据上报的结果重排召回内容 —— agent 会标记一条被召回的记忆是有帮助还是误导。通过 `mcp_servers`（stdio npm 包或远程 OAuth 端点）接入，而非原生记忆提供方。
- **[experimental]** [fidelis](https://github.com/hermes-labs-ai/fidelis) by [hermes-labs-ai](https://github.com/hermes-labs-ai) - 本地优先的记忆服务与 MCP server：默认检索路径不用 LLM，通过 BM25、稠密向量和倒数排名融合检索逐字返回存储的段落。需要本地 Ollama 与 `nomic-embed-text`。
- **[experimental]** [Mneme Memory](https://github.com/slow-stack/mneme) by [slow-stack](https://github.com/slow-stack) - 跨会话记忆，带零依赖的 stdio MCP server（`mneme-memory`），向 Hermes 和其他 MCP 客户端暴露 save、search、list、get、update、delete 工具。配套的 `dsh-mneme` 包是另一个宿主的插件，不是 Hermes 的。
- **[experimental]** [hermes-brain-template](https://github.com/mistrysiddh/hermes-brain-template) by [mistrysiddh](https://github.com/mistrysiddh) - 面向人工评审 Markdown 记忆的 Obsidian vault 模板：每小时 cron 把会话归档到带日期、脱敏的笔记，把候选事实放进评审队列，只有批准后才晋升进 MEMORY.md/USER.md。附带仅标准库的 MCP server 和 Dataview 仪表盘。
- **[experimental]** [Dexio for Hermes](https://github.com/dexio-wiki/hermes-plugin) by [dexio-wiki](https://github.com/dexio-wiki) - 把 Hermes 连接到经 MCP 共享给其他 agent 的 Dexio wiki 的记忆提供方。它在每轮之前检索匹配页面，并添加搜索、读取、列出、写入、编辑和追加页面的工具；Dexio 后端为 AGPL-3.0。
- **[experimental]** [Mnemosyne memory engine (ElonAug7)](https://github.com/ElonAug7/Mnemosyne-agentmemory-engine-openclaw-hermes) by [ElonAug7](https://github.com/ElonAug7) - 面向 OpenClaw 与 Hermes 的本地优先记忆引擎，记忆保存为纯 Markdown 并以原生 Hermes MemoryProvider 接入。是独立代码库，与上方 AxDSan/Mnemosyne 条目无关；GPL-3.0。
- **[experimental]** [hermes-dreaming](https://github.com/itpartypattaya/hermes-dreaming) by [itpartypattaya](https://github.com/itpartypattaya) - 面向 Hermes 0.21+ 的每夜确定性记忆整理：标准库脚本从当天的会话中提取稳定事实与冲突，只在需要决策时唤醒 agent，每晚最多提出六条记忆变更。不删除任何内容，脚本从不调用模型。
- **[experimental]** [birkin-mnemosyne](https://github.com/ashmoonori-afk/birkin-mnemosyne) by [ashmoonori-afk](https://github.com/ashmoonori-afk) - 本地 Markdown 记忆：笔记保持为纯文件，召回使用多语言 BM25（韩文、汉字和假名）加基于使用情况的衰减和可选 MCP server，存取都无需模型。与 AxDSan/Mnemosyne 和 ElonAug7 的 Mnemosyne 条目无关；其 Hermes 目录 pin 尚未合并。
- **[experimental]** [LLMSlim](https://github.com/Thanatos9404/llmslim) by [Thanatos9404](https://github.com/Thanatos9404) - 上下文引擎（`context.engine: llmslim`）：当提示词接近窗口上限时，在本地压缩较旧的工具结果与轮次，不调用 LLM，并保持提示词前缀字节级稳定，让 provider 的提示词缓存继续生效。也附带本地 MCP 记忆 server。
- **[beta]** [Sno Station](https://github.com/sno-ai/sno-station) by [sno-ai](https://github.com/sno-ai) - 让 Hermes 与 Codex、Claude Code、Cursor 和 OpenClaw 共享同一任务：当其中一个 agent 撞上用量上限时，其他 agent 可以带着完整上下文接着做。Hermes 通过 `sno-mem-hermes` 记忆提供方接入，背后是这些 agent 共享的本地加密存储。
- **[beta]** [hermes-plugin-holographic](https://github.com/itpartypattaya/hermes-plugin-holographic) by [itpartypattaya](https://github.com/itpartypattaya) - 本地 SQLite + HRR 记忆提供方（28 种语言），作为 `holographic` 提供方在 Hermes 核心之外继续维护。可选嵌入默认关闭。是官方 NousResearch 插件的独立维护分叉。
- **[beta]** [Brain Local Memory](https://github.com/dakshbhatia/hermes-brain-local-memory) by [dakshbhatia](https://github.com/dakshbhatia) - 本地记忆插件：让 Hermes 从同一 profile 的早期对话中获得带引用的召回，无需 Brain 账号或 API key。
- **[experimental]** [ColdMemory](https://github.com/ColdStack-dev/coldstack) by [ColdStack-dev](https://github.com/ColdStack-dev) - 本地 Apache-2.0 Hermes 记忆提供方（pip 包 `coldmemory`），带决策台账和对本地文件经磁盘校验的引用。默认检索是词法式的；向量检索可选。
- **[beta]** [EverOS](https://github.com/EverMind-AI/EverOS) by [EverMind-AI](https://github.com/EverMind-AI) - 本地优先、以 Markdown 为本的长期记忆运行时和 MCP server（`everos-mcp`）。把 profile、episode 和提炼出的技能存为普通 `.md` 文件，索引进 SQLite 与 LanceDB 以支持 BM25 + 向量混合召回。Apache-2.0。
- **[beta]** [LCM-X](https://github.com/electricsheephq/lcm-x) by [electricsheephq](https://github.com/electricsheephq) - Hermes Agent 的无损记忆：每条消息逐字保留在一个本地 SQLite 文件中而不是被压缩掉，agent 可用 `lcm_*` 工具搜索并重新打开它。由 hermes-lcm 发展而来、独立开发；可从 Hermes 插件目录以 `hermes-lcm-x` 安装。无需账号或额外 API key。MIT。
- **[beta]** [KYB](https://github.com/alex09x/kyb) by [alex09x](https://github.com/alex09x) - 由 Git 版本化知识库支撑的自托管 Hermes 记忆提供方。Hermes 可以搜索笔记、读取单条笔记并显式保存事实，默认每个 profile 有独立的标签和 key 前缀。
- **[beta]** [deja-vu](https://github.com/vshulcz/deja-vu) by [vshulcz](https://github.com/vshulcz) - 原生 Hermes 记忆提供方、MCP server 和 CLI：把 Hermes 和其他编码 agent 既有的本地会话转录索引进共享 BM25 索引，不用嵌入，也不调 LLM。MIT。
- **[beta]** [Sibyl Memory](https://github.com/Sibyl-Labs/Sibyl-Memory/tree/main/sibyl-memory-hermes) by [Sibyl-Labs](https://github.com/Sibyl-Labs) - 构建在本地 SQLite 存储上的原生 Hermes 记忆提供方，带结构化分层（实体、状态、日志、参考文档），用 FTS5 一并搜索，每个 Hermes profile 一个数据库。MIT。
- **[beta]** [memhole](https://github.com/nanafy/memhole) by [nanafy](https://github.com/nanafy) - 对机器上编码 agent 聊天（包括 Hermes）的本地混合搜索（嵌入、BM25、cross-encoder 重排），存进一个本地 SQLite 索引，并作为记忆提供方提供给 Hermes。Apache-2.0。
- **[beta]** [Superaligned](https://github.com/superaligned-to/superaligned) by [superaligned-to](https://github.com/superaligned-to) - 在本地 PostgreSQL 上运行的开源记忆；`superaligned connect hermes` 会加上 MCP server 和钩子，让 Hermes 在提示词之前召回记忆，并能保存、搜索、更正和擦除记忆。MIT。
- **[beta]** [Klava Mind](https://github.com/klava-labs/klava-mind) by [klava-labs](https://github.com/klava-labs) - 面向 Hermes 的本地记忆提供方：把每轮对话存入单个 SQLite 文件，并按语义、词和具名日期召回，支持英语和俄语，无需服务器、API key 或模型调用；对话以未加密形式存于磁盘，首次启动会下载搜索模型。MIT。
- **[beta]** [Reliquary for Hermes](https://github.com/Lokee86/reliquary-hermes) by [Lokee86](https://github.com/Lokee86) - 面向 Hermes 的独立本地记忆提供方，带来源溯源（被召回的记忆可追溯到其来源），并有带关系图的 Web 仪表盘；需要 Hermes 0.23.4 或更高版本，自动捕获对话还需要额外的宿主支持。Apache-2.0。

<br>

<a id="tools--utilities"></a>
## 工具与实用程序

> 构建在 Hermes Agent 之上或围绕它构建的应用、CLI 和实用工具。

- **[production]** [hermes-workspace](https://github.com/outsourc-e/hermes-workspace) by [outsourc-e](https://github.com/outsourc-e) - 基于 Web 的工作区，包含聊天、终端、记忆浏览器、技能管理器和检查器。是目前最完整的 Hermes GUI。诞生于 Nous Hackathon 2026。
- **[beta]** [hermes-desktop](https://github.com/dodo-reach/hermes-desktop) by [dodo-reach](https://github.com/dodo-reach) - 面向 Hermes 的原生 macOS 工作区，围绕直接、host 优先的 SSH 连接模型构建，带真正的内嵌终端、会话浏览、规范文件编辑、技能浏览和用量指标，无需额外的网关或守护进程层。
- **[production]** [mission-control](https://github.com/builderz-labs/mission-control) by [builderz-labs](https://github.com/builderz-labs) - 面向 AI agent 编排的开源仪表盘。可管理 agent fleet、分发任务、跟踪成本并协调多 agent 工作流。自托管，基于 SQLite。5.7k+ stars。
- **[experimental]** [hermes-neurovision](https://github.com/Tranquil-Flow/hermes-neurovision) by [Tranquil-Flow](https://github.com/Tranquil-Flow) - 带 42 种动画主题的终端神经可视化器。为 agent 活动提供装饰性终端覆盖层。
- **[beta]** [lintlang](https://github.com/hermes-labs-ai/lintlang) by [Hermes Labs](https://github.com/hermes-labs-ai) - 面向人写的 agent 自然语言指令的确定性本地静态分析。
- **[beta]** [nix-hermes-agent](https://github.com/0xrsydn/nix-hermes-agent) by [0xrsydn](https://github.com/0xrsydn) - Hermes 的 Nix 包和 NixOS 模块。通过 Nix flakes 实现完全可复现的部署。
- **[beta]** [openclaw-to-hermes](https://github.com/0xNyk/openclaw-to-hermes) by [0xNyk](https://github.com/0xNyk) - 从 OpenClaw 迁移到 Hermes 的社区工具。它诞生于原生 `hermes-migrate` 存在关键 bug 的时期。对于 Hermes v0.3.0+，更推荐使用原生 `hermes claw migrate` 命令 —— 现在它已覆盖完整迁移路径。
- **[experimental]** [vessel-browser](https://github.com/unmodeled-tyler/vessel-browser) by [unmodeled-tyler](https://github.com/unmodeled-tyler) - 面向 AI 的原生 Linux 浏览器，支持 MCP 控制和自主浏览。这是为 agent 使用场景构建的完整浏览器，而不是无头浏览器封装。
- **[production]** [camofox-browser](https://github.com/jo-inc/camofox-browser) by [jo-inc](https://github.com/jo-inc) - 带 REST API 的隐身无头浏览器服务器 —— 可绕过 Cloudflare、bot 检测和反爬虫。即插即用的 Puppeteer/Playwright 替代品，为 Hermes 自身的浏览器自动化提供支持。7.7k+ stars，MIT，已在生产环境使用。如果你的 VPS 上的 Hermes 总是被封，这就是正确的后端。
- **[beta]** [hermes-ui](https://github.com/pyrate-llama/hermes-ui) by [pyrate-llama](https://github.com/pyrate-llama) - 单文件玻璃拟态 Web UI，带 SSE 流式、工具调用可视化、活动面板、图像分析（Gemini Vision）、会话管理、PDF 导出、技能浏览器、记忆查看器和移动端支持。Python 代理服务器（仅标准库）跑在 3333 端口，无需构建步骤。
- **[beta]** [hermes-webui](https://github.com/sanchomuzax/hermes-webui) by [sanchomuzax](https://github.com/sanchomuzax) - 轻量级进程监控与配置仪表盘。比 hermes-workspace 更简单，更偏重运维。
- **[production]** [Hermes Studio](https://github.com/EKKOLearnAI/ekko-studio) by [EKKOLearnAI](https://github.com/EKKOLearnAI) - Vue 3 + TypeScript 的 Hermes 仪表盘，采用 Backend-for-Frontend 分离。跨多个后端（本地/Docker/SSH/Singularity）的实时流式聊天、8 个消息通道的统一配置、带 30 天趋势的 token/成本分析、cron 任务调度、多 profile 网关管理、带 @mention 路由的多 agent 群聊，以及基于 WebSocket 的内嵌终端。9.1k+ stars。
- **[beta]** [evey-setup](https://github.com/42-evey/evey-setup) by [42-evey](https://github.com/42-evey) - 一条命令搭建完整 hermes-agent 技术栈，附带免费模型和 29 个插件。带有覆盖大多数使用场景的预设默认值。
- **[beta]** [llmtrim](https://github.com/fkiene/llmtrim) by [fkiene](https://github.com/fkiene) - 位于 Hermes 所调用模型之前的本地代理；在每次请求发出前压缩重发的工具 schema、历史和 MCP 工具输出。带质量闸门，因此绝不会增加你的账单。同时也是 MCP server、CLI 和库（Rust、Python、Ruby、Swift、Kotlin、JS/WASM）。MPL-2.0。与 [rtk-hermes](https://github.com/ogallotti/rtk-hermes) 精神相同，但它是传输层代理而非原生 `pre_tool_call` 插件。
- **[production]** [SkillClaw](https://github.com/AMAP-ML/SkillClaw) by [AMAP-ML](https://github.com/AMAP-ML) - 开源伴侣工具，从真实会话数据中自动进化、去重并改进你的技能库。在 Hermes 内置技能创建之上增加任务后进化循环。通过 `~/.hermes/skills` 实现 Hermes 原生集成，带安全流程（`skillclaw doctor hermes` / `skillclaw restore hermes`）。跨多设备和隔离技能仓工作。705 stars，MIT 许可，活跃至 2026-04-17。
- **[beta]** [agenttrace](https://github.com/luoyuctl/agenttrace) by [luoyuctl](https://github.com/luoyuctl) - 本地优先的 TUI/CLI，用于运行后的 agent 会话审计 —— 成本/token 峰值、工具失败、重试循环、延迟缺口、健康评分、异常和会话间 diff。不上传、不上云，MIT。伴随的 SKILL.md（`agenttrace-session-audit`）将审计打包为任何宿主都可运行的技能。
- **[beta]** [agentburn](https://github.com/Socialpranker/agentburn) by [Socialpranker](https://github.com/Socialpranker) - 本地只读分析器，剖析常驻 agent 的钱花在哪里。按来源拆分支出（cron、网关、子 agent、CLI），隔离夜间窗口，遍历消息日志寻找重复读取循环和重试模式，并输出可直接粘贴的配置修复建议而不改动任何东西。`doctor` 会标记 agent 自身的记账缺口，并将总数降级为显式下界。读取 Hermes、OpenClaw 和 Claude Code；Hermes 适配器基于文档化 schema 构建，但尚未在真实安装上验证。仅用 Python 标准库，`uvx agentburn`，MIT。
- **[beta]** [kesha-voice-kit](https://github.com/drakulavich/kesha-voice-kit) by [drakulavich](https://github.com/drakulavich) - 本地优先的 CLI 语音后端。25 种语言的 STT 和经 Hermes command provider 的 TTS，无需 API key。接入 `HERMES_LOCAL_STT_COMMAND` 和 `tts.providers.<name>.type: command`。
- **[production]** [xiaoma-hermes-zh-cn](https://github.com/fresh-claw/hermes-zh-cn) by [fresh-claw](https://github.com/fresh-claw) - 中文本地化与上手包。一条命令安装器为 Hermes 0.14.x/0.13.x 应用 zh-CN UI 文本补丁、网关提示词和配对消息。
- **[beta]** [Atlas Cloud](https://www.atlascloud.ai) by [Atlas Cloud](https://www.atlascloud.ai) - OpenAI 兼容的 API 网关，用于让 Hermes 工作流运行在多个模型家族上 —— 便于在不重构集成的情况下跨提供商比较技能行为。
- **[beta]** [hermes-bus](https://github.com/mlinquan/hermes-bus) by [mlinquan](https://github.com/mlinquan) - 通用 Unix socket 消息总线传输 —— 4 字节帧、端点注册、心跳保活、自动重连。与 hermes-bus-plugin 和 hermes-notify 配套。
- **[beta]** [hermes-notify](https://github.com/mlinquan/hermes-notify) by [mlinquan](https://github.com/mlinquan) - 配置驱动的通知路由器 —— 按消息类型的 YAML 规则匹配、上下文注入、音频播放和 tmux 通知发送器。
- **[beta]** [arabic-agent-eval](https://github.com/Moshe-ship/arabic-agent-eval) by [Moshe-ship](https://github.com/Moshe-ship) - 方言拆分的阿拉伯语函数调用基准（51 项，5 种方言），带公开[排行榜](https://huggingface.co/spaces/Mosescreates/arabic-agent-eval-leaderboard)。
- **[experimental]** [hermes-plugin-guard](https://github.com/mauricemohr88-debug/hermes-plugin-guard) by [mauricemohr88-debug](https://github.com/mauricemohr88-debug) - 启用前对 Hermes 插件做本地静态扫描 —— 审查清单、Python 能力、依赖声明、可能的已提交机密和仓库卫生状况，绝不导入或执行目标代码。支持文本、JSON、SARIF 或 GitHub 注解报告，并附可复用的 CI composite action。是审查辅助而非沙箱。MIT，有 tag 发布。
- **[experimental]** [codex-stt-bridge](https://github.com/ai-babai/codex-stt-bridge) by [ai-babai](https://github.com/ai-babai) - 复用本地 Codex/ChatGPT OAuth 会话（文件凭据存储）的 STT CLI，让 Hermes 无需 OpenAI Platform key 或本地 Whisper 即可转录语音消息。使用未公开的 Codex Desktop 转录端点 —— 实验性且可能失效；在凭据缺失或过宽时失败关闭（fail closed）。MIT。
- **[beta]** [agent-qa](https://github.com/vostride/agent-qa) by [vostride](https://github.com/vostride) - 自我改进的 QA agent：带记忆的测试 harness，让重复失败为下一轮提供信息，而不是每次冷启动。
- **[beta]** [ai-usage-monitor](https://github.com/TurkeyGuoba/ai-usage-monitor) by [TurkeyGuoba](https://github.com/TurkeyGuoba) - 本地只读用量监控：按 provider 统计缓存命中率、token 和成本。只读取；不向任何地方发送。MIT。
- **[beta]** [agent-trust-kit](https://github.com/mauricemohr88-debug/agent-trust-kit) by [mauricemohr88-debug](https://github.com/mauricemohr88-debug) - 有界的 agent 交接：显式文件包和证据回执，让跨越交接边界的内容事后可审计。
- **[beta]** [SandBase CLI](https://github.com/sandbaseai/cli) by [sandbaseai](https://github.com/sandbaseai) - 跨 2,000+ 模型的 agent 优先 CLI 和 MCP 桥。Apache-2.0。
- **[experimental]** [LLM-PQR](https://github.com/Amazed-Labs/llm-pqr) by [Amazed-Labs](https://github.com/Amazed-Labs) - provider 中立的 CLI：基于实测的质量、可靠性、延迟、成本和能力对用户声明的本地与托管模型排序，在加权评分前先应用「仅本地」之类的硬约束。Hermes 以 sidecar 方式消费其推荐；核心自身不发起 provider 调用。
- **[beta]** [hermes-desktop-ru](https://github.com/upmeister/hermes-desktop-ru) by [upmeister](https://github.com/upmeister) - Windows 上 Hermes Desktop 的俄语本地化，通过结构化规则注册表覆盖 i18n 目录和硬编码 UI 字符串。安装器先运行兼容性检查，并在 `hermes update` 之后需要重跑。
- **[beta]** [Agent Sessions](https://github.com/jazzyalex/agent-sessions) by [jazzyalex](https://github.com/jazzyalex) - 原生 macOS 应用：读取 Hermes 的本地 `~/.hermes/state.db` 以及其他编码 agent CLI 的会话存储，支持浏览、全文搜索、图片查看，并在支持的地方恢复会话。纯本地。
- **[beta]** [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) by [Continuum-AI-Corp](https://github.com/Continuum-AI-Corp) - 在进程与套接字边界（模型调用、shell 退出码、每轮文件 diff、MCP 帧）把一次 Hermes 运行录制在同一条时间线上，并从录制内容离线回放。运行在 Hermes 之外，不碰 `~/.hermes`；捕获用本地证书权威终结 TLS。
- **[beta]** [trace-mcp](https://github.com/nikolai-vysotskyi/trace-mcp) by [nikolai-vysotskyi](https://github.com/nikolai-vysotskyi) - 本地 MCP server：用 tree-sitter 把仓库索引进 SQLite，代替整文件读取直接回答结构性问题（文件大纲、符号体、用法、调用图、变更影响）。会发送可关闭的匿名每日用量 ping。
- **[experimental]** [Hermes Local Hands](https://github.com/mauricemohr88-debug/hermes-local-hands) by [mauricemohr88-debug](https://github.com/mauricemohr88-debug) - 面向分机双机部署的本地 MCP 伴侣：远程 Hermes 只能读取白名单文件、提交待处理的补丁或检查请求；审批留在本地机器上，被接受的工作在托管快照中运行。
- **[experimental]** [hermes-self-devops-watchdog](https://github.com/MichaelZelbel/hermes-self-devops-watchdog) by [MichaelZelbel](https://github.com/MichaelZelbel) - Hermes 服务器看门狗：一个 shell 层在单元状态与独立探测一致时重启死掉的网关，第二个 Hermes profile 按计划诊断并修复，周期性自检在修复侧停止应答时报警。
- **[experimental]** [agent-memory-recall](https://github.com/gujing-hub/agent-memory-recall) by [gujing-hub](https://github.com/gujing-hub) - 只读 CLI：一次遍历搜索长时运行 Hermes agent 存放知识的各处（`state.db`、笔记、记忆文件、`SKILL.md` 文件、已投递的工件）。仅用标准库；SQLite 以只读方式打开。
- **[experimental]** [Run Doctor](https://github.com/linards-kalvans/run-doctor) by [linards-kalvans](https://github.com/linards-kalvans) - 本地 Python CLI：把 Hermes 委派的实时转录变成 JSON/Markdown 报告，含终端状态、工具请求与结果计数、事件间隔、重复候选和源码行引用，另带 compare 命令。无模型调用、无遥测。
- **[experimental]** [hermes-dialog-app](https://github.com/shang1626/hermes-dialog-app) by [shang1626](https://github.com/shang1626) - 通过 `api_server` 平台连接你自己的 Hermes 网关的原生 Android 客户端（Kotlin、Jetpack Compose）：SSE 流式、断线重连与积压回放、多 profile 切换和 TTS 播放。
- **[experimental]** [deepseek-pricing-panel](https://github.com/ybbms777/deepseek-pricing-panel) by [ybbms777](https://github.com/ybbms777) - 单文件 HTML 面板，外加 Hermes 技能与零依赖 CLI：报告 DeepSeek API 当前处于峰时还是谷时计价、何时切换和当前价格；CLI 用退出码区分两档，便于脚本使用。是 deepseek-peak Desktop 角标的独立替代。
- **[experimental]** [littleguys](https://github.com/herval/littleguys) by [herval](https://github.com/herval) - 消息应用风格的 Mac 应用，用于与 agent 对话。对 Hermes，它连接本地 `hermes serve` 后端或远程 API server，每个 profile 一个联系人，支持流式回复、工具调用审批卡片，以及把 cron 任务作为例程。
- **[beta]** [Console](https://github.com/xP3ta/hermes-console) by [xP3ta](https://github.com/xP3ta) - 面向自托管 Hermes 的 Android 应用，直连其网关与仪表盘：带推理与工具步骤的聊天、语音、每 profile bot、cron 任务、模型管理，以及 SSH/SFTP 终端。
- **[experimental]** [tokenreceipt](https://github.com/henrikdukefoss/tokenreceipt) by [henrikdukefoss](https://github.com/henrikdukefoss) - 本地只读 CLI：读取 Hermes 的 `state.db`（含 profile），按模型汇总 token，并按公开 API 标价计价，打印终端收据或写出 SVG、PNG 或 JSON。也读取其他几个 agent CLI 供对比。
- **[experimental]** [Token Quotient](https://github.com/Korvonordico/quotient-claude-tokens) by [Korvonordico](https://github.com/Korvonordico) - 在大任务开始前按三个层级、对照 5 小时和每周计划限额估算 token 与耗时，随后从 Hermes 会话存储度量实际成本并修正后续估算。通过 `pre_llm_call`/`post_llm_call` shell 钩子接入。
- **[experimental]** [PerMark](https://github.com/EdelmarSchneider/permark) by [EdelmarSchneider](https://github.com/EdelmarSchneider) - 本地 Markdown 应用：通过内置 stdio MCP server 和技能告诉 agent 你正在读什么（打开的文档、章节、选区、未读变更、你的评论）。agent 无法通过它编辑；在项目被共享前它保持关闭。
- **[experimental]** [Hermes Pocket](https://github.com/traveler3022/Hermes-Pocket) by [traveler3022](https://github.com/traveler3022) - Android 应用：通过 proot 在手机本机运行 Hermes，无需 root 或服务器；或经内置 Tailscale 连到你自己的服务器。
- **[experimental]** [HUI+ (hermes-ui-plus)](https://github.com/robbyczgw-cla/hermes-ui-plus) by [robbyczgw-cla](https://github.com/robbyczgw-cla) - 面向你自己的 Hermes 的移动、Web 与桌面客户端：交互式回答（清单、选项、表单）、显示确切命令和预估风险的命令审批、实时工具步骤。通过 tailnet 上的一个小桥接连接。
- **[experimental]** [Tuning Fork](https://github.com/hhuang91/tuningfork) by [hhuang91](https://github.com/hhuang91) - 本地模型上 agent 技能的调试器：经代理记录模型调用，定位通过与失败的运行分道扬镳的那一步，固定历史重采样，并以置信区间对技能修改做 A/B 测试。可以启动并分叉 Hermes 运行，也可经 MCP 由 Hermes 驱动。
- **[experimental]** [hermes-opencode-quota](https://github.com/1090123627/hermes-opencode-quota) by [1090123627](https://github.com/1090123627) - 单文件 Hermes TUI 挂件：显示 OpenCode Go 配额的 5 小时、每周和每月窗口与重置倒计时，外加 Zen 预付余额。把一个 `.mjs` 文件复制进 `~/.hermes/tui-widgets/` 即完成安装。
- **[experimental]** [sourcelens](https://github.com/Phyzx72/sourcelens) by [Phyzx72](https://github.com/Phyzx72) - 用 tree-sitter 把代码库索引进本地 SQLite 的 MCP server：按字节偏移提供精确符号体、文件大纲、导入图和语言统计，无网络访问。与 nikolai-vysotskyi/trace-mcp 范围重叠。
- **[beta]** [api-anything](https://github.com/goodnight000/api-anything) by [goodnight000](https://github.com/goodnight000) - 学习网站自身前端请求并以 JSON 调用它们的 MCP server、CLI 和 Node 库。重放的是网站自己的请求（可能适用网站条款）。比起未固定的 `npx -y`，更建议固定版本的安装。MIT。
- **[experimental]** [agentbook](https://github.com/herval/agentbook) by [herval](https://github.com/herval) - 自托管 feed，用于关注和引导 Hermes 及其他编码 agent，也支持手机端。从 `~/.hermes/state.db`（只读）读取本地 Hermes 会话，并经 `hermes acp` 引导它们。以 PolyForm Strict 1.0.0 授权并附加个人与公司内部使用许可；源码可得，但不是 OSI 开源。
- **[beta]** [Spellwarden](https://github.com/spellwarden-ai/spellwarden) by [spellwarden-ai](https://github.com/spellwarden-ai) - 本地 Apache-2.0 扫描器：扫描技能包、MCP 配置、钩子和指令文件。它只读取文件、不执行文件。没有 Hermes 专属集成。
- **[experimental]** [MCP Config Guard](https://github.com/CraftCamp1/mcp-config-guard) by [CraftCamp1](https://github.com/CraftCamp1) - 面向 MCP server 配置和 agent 指令文件的 linter CLI、GitHub Action 和编辑器扩展，包括机密与未固定安装检查。
- **[beta]** [Agent Primitives (ap)](https://github.com/xgbtxy/ap) by [xgbtxy](https://github.com/xgbtxy) - 零依赖的 Rust CLI 与 MCP server：跨多种语言读取和编辑 Tree-sitter AST。
- **[beta]** [cocoindex-code (ccc)](https://github.com/cocoindex-io/cocoindex-code) by [cocoindex-io](https://github.com/cocoindex-io) - 基于 AST 的语义代码搜索：tree-sitter 分块、本地或云端嵌入、增量重建索引。以 CLI、agentskills.io 技能和 stdio MCP server（`ccc mcp`）交付。发送匿名用量遥测。Apache-2.0。
- **[beta]** [Hermes Conduit](https://github.com/kaishi00/hermes-conduit) by [kaishi00](https://github.com/kaishi00) - 非官方原生 SwiftUI 客户端，在 iPhone、iPad、Apple Watch 和 CarPlay 上访问你自己的 Hermes 仪表盘；可选宿主插件经推送中继提供通知、审批和语音通话。MIT。
- **[beta]** [Ares](https://github.com/rusty4444/ares) by [rusty4444](https://github.com/rusty4444) - 免费开源的 Android 客户端，连接你自己的 Hermes 网关，独立于 Nous Research 维护。登录你自己的 Hermes 仪表盘或使用网关 API key，在手机上审阅计划、工具调用和子 agent 活动后再批准或拒绝等待中的运行。MIT。
- **[beta]** [Pomelu](https://github.com/ateymoori/pomelu) by [ateymoori](https://github.com/ateymoori) - 面向自托管 Hermes Agent 网关的非官方 Android 与 iOS 客户端：每个 bot 一个聊天、实时回答、审批、语音与文件，以及经可选插件的推送通知。Apache-2.0。
- **[beta]** [Warlock Toolchain](https://github.com/Lokee86/warlock-toolchain) by [Lokee86](https://github.com/Lokee86) - 本地 MCP server：在选定 checkout 上做代码导航、依赖与影响分析、架构检查和文档维护；Hermes Marketplace 插件只是一个启动器，需要另装 Warlock 包。Apache-2.0。
- **[experimental]** [.tandem](https://github.com/mburaksayici/.tandem) by [mburaksayici](https://github.com/mburaksayici) - 开源桌面应用（macOS、Windows、Linux）：经 ACP 在其他编码 agent 旁边运行 Hermes Agent，会话在同一画布上，审批请求在同一队列中。MIT。
- **[experimental]** [cordon](https://github.com/ilyautov/cordon) by [ilyautov](https://github.com/ilyautov) - 位于 Hermes 与 MCP server 之间的 stdio 代理：记录工具声明、标记这些声明的变化，并在转发工具调用前应用策略；只覆盖经代理路由的 server。MIT。
- **[experimental]** [consilium-principis](https://github.com/ilyautov/consilium-principis) by [ilyautov](https://github.com/ilyautov) - 本地 Python MCP server，用于从不同视角评审一项决策：检索来源段落、对照语料核查引用文本，并记录该决策以便日后回顾。早期访问。MIT。
- **[experimental]** [FlashData MCP](https://github.com/flashdatadev/flashdata-mcp) by [flashdatadev](https://github.com/flashdatadev) - 提供 Google 搜索与 YouTube 数据、字幕和下载能力的 MCP 服务器，支持远程托管与本地 stdio 接入，适合需要搜索和视频数据工具的 Hermes agent 用户。免费连接与账户检查，但 Google/YouTube 数据调用会消耗 FlashData Credits，使用前需留意配额与付费边界。

<a id="deployment"></a>
### 部署

- **[beta]** [hermes-agent-docker](https://github.com/xmbshwll/hermes-agent-docker) by [xmbshwll](https://github.com/xmbshwll) - 面向 Hermes 的最小化 Docker 沙箱镜像。拉取、运行、完成。
- **[beta]** [hermes-agent-template](https://github.com/Crustocean/hermes-agent-template) by [Crustocean](https://github.com/Crustocean) - 面向 Crustocean 云端 Hermes 部署的生产就绪 Docker 镜像。基础设施连接已预先配置。
- **[experimental]** [hermes-autonomous-server](https://github.com/JackTheGit/hermes-autonomous-server) by [JackTheGit](https://github.com/JackTheGit) - 在 Linux 服务器上使用 systemd 和 cron 进行无头 Hermes 部署。可无人值守运行。
- **[beta]** [Nora](https://github.com/solomon2773/nora) by [solomon2773](https://github.com/solomon2773) - 面向 Docker 或 Kubernetes 上 Hermes 与 OpenClaw fleet 的自托管控制平面。包含生命周期控制、日志、终端与文件访问、RBAC、加密 provider 机密、监控以及 REST、CLI 和 MCP 接口。Apache-2.0。
- **[beta]** [Hermes-OTG](https://github.com/MilkyWay008/Hermes-OTG) by [MilkyWay008](https://github.com/MilkyWay008) - U 盘上的 Hermes —— 用于在不重装整机的情况下抢救损坏的宿主安装。
- **[beta]** [hermes-agent-operator](https://github.com/hermeum/hermes-agent-operator) by [hermeum](https://github.com/hermeum) - Kubernetes operator：把 Hermes agent 作为承载配置、技能、cron、profile 和环境变量的 `HermesAgent` 自定义资源运行，调和漂移，并支持带 CSI 快照的持久存储。用 Helm 安装，并附编写 manifest 的配套技能。
- **[experimental]** [agentsec (Yuanxingmu)](https://github.com/yh-l20/agentsec) by [yh-l20](https://github.com/yh-l20) - 在 Linux/WSL 上以任务范围的文档访问和固定的出站目的地运行 Hermes 的工作台。宿主把权限状态和模型凭据保持在 agent 进程之外，敏感字段可在模型看到之前按标签遮蔽。
- **[experimental]** [aideploy](https://github.com/belongnet/aideploy) by [belongnet](https://github.com/belongnet) - 部署套件与 CLI：在你自己云账号的服务器上启动私有 Hermes agent（公测路径：DigitalOcean、Telegram 和 Tailscale）。需要你的 DigitalOcean、AI provider、Telegram 和 Tailscale key。技术栈为 Apache-2.0；`cli/` 目录为 FSL-1.1-ALv2（源码可得，非 OSI 开源）。
- **[beta]** [Agent Barn](https://github.com/aai-labs/agent-barn) by [aai-labs](https://github.com/aai-labs) - 自托管控制平面：在你自己的 Kubernetes 集群上运行 Hermes 与 OpenClaw agent，带每 agent 的模型 key、成本归因和审计日志。Apache-2.0。
- **[beta]** [RDNA-FAST](https://github.com/serrynaimo/RDNA-FAST) by [serrynaimo](https://github.com/serrynaimo) - 面向 AMD 消费级 GPU（RDNA3 及更新）本地 agentic 负载调优的 llama.cpp server，包括为运行 Hermes 提供优先级的多 agent 槽位。MIT。

<br>

<a id="integrations--bridges"></a>
## 集成与桥接

> 将 Hermes 连接到其他平台、设备和服务。

- **[beta]** [hermes-miniverse](https://github.com/teknium1/hermes-miniverse) by [teknium1](https://github.com/teknium1) - 通往 Miniverse 像素世界的桥接工具。作者是 Nous Research 联合创始人之一。
- **[production]** [screenpipe](https://github.com/screenpipe/screenpipe) by [screenpipe](https://github.com/screenpipe) - 本地优先的屏幕与音频采集，为 Hermes 提供关于你看过、说过、听过什么的长期记忆。通过 MCP 连接（`npx -y screenpipe-mcp`，stdio 或 HTTP），提供搜索、活动摘要和会议检测工具。原始历史默认留在本地；配置的云 AI、转录、同步、集成以及所连接的模型 provider 可以在设备外处理上下文。源码可得，遵循 [Screenpipe Commercial License](https://github.com/screenpipe/screenpipe/blob/main/LICENSE.md)。
- **[beta]** [1claw-hermes](https://github.com/1clawAI/1claw-hermes) by [1clawAI](https://github.com/1clawAI) - 将 [1Claw](https://1claw.xyz) 带入 Hermes 的 TypeScript 集成 —— 基于 MCP 的 HSM 加固 vault 密钥获取、可在提示词到达模型提供商前脱敏机密/PII 并阻断提示词注入的 [Shroud](https://docs.1claw.xyz/docs/guides/shroud) TEE LLM 代理 sidecar、每子 agent 身份，以及用于无密钥链上签名的 Intents API。Hermes agent 获得即时、限定范围、可撤销的凭据，而密钥从不进入 agent 上下文。
- **[beta]** [reina](https://github.com/Crustocean/reina) by [Crustocean](https://github.com/Crustocean) - 面向 Crustocean 平台的自主 AI agent。将 Hermes 深度集成到 Crustocean 产品中。
- **[experimental]** [hermes-blockchain-oracle](https://github.com/gizdusum/hermes-blockchain-oracle) by [gizdusum](https://github.com/gizdusum) - Solana 区块链情报 MCP server。通过 MCP 为 Hermes 提供链上分析和钱包数据。
- **[experimental]** [hermes-council](https://github.com/Ridwannurudeen/hermes-council) by [Ridwannurudeen](https://github.com/Ridwannurudeen) - 对抗式多视角 council MCP server。在 agent 作出决定前，让多个 AI 观点先进行辩论。
- **[production]** [Not Human Search](https://github.com/unitedideas/nothumansearch-mcp) by [unitedideas](https://github.com/unitedideas) - 用于发现其他 MCP server 的 MCP server。索引 8,600+ 个对 agent 友好的站点，带 agentic 评分、分类过滤和实时 JSON-RPC 验证。通过 MCP 接入 Hermes，让 agent 自己发现并评估可集成的新工具。线上地址 [nothumansearch.ai](https://nothumansearch.ai)。
- **[experimental]** [NemoHermes](https://github.com/Hmbown/NemoHermes) by [Hmbown](https://github.com/Hmbown) - NVIDIA 能力注册表与 Spark 感知路由层。将计算密集型任务路由到可用 GPU 基础设施。
- **[beta]** [microsoft-workspace-skill](https://github.com/Andrew-Girgis/microsoft-workspace-skill) by [Andrew-Girgis](https://github.com/Andrew-Girgis) - 通过 Microsoft Graph API 的完整 Outlook/Hotmail/Microsoft 365 集成。邮件、日历、联系人、用户资料和忙/闲日程。OAuth2 自动刷新。包含"发送前预览"模式，可防止 shell `$` 变量被破坏 —— 这是 agent 撰写含金额邮件时的真实痛点。
- **[beta]** [agent-android](https://github.com/aivanelabs/ai-rpa/tree/main/skills/agent-android) by [AIVane Labs](https://github.com/aivanelabs) - 面向 Hermes 的 WiFi 局域网优先 Android 控制 —— AIVane 服务运行后无需 USB、ADB 或 root。支持健康检查、应用列表/启动、UI 树检查、点击、文本输入、滑动、导航、截图以及检查→操作→冒烟流程。明确的安全边界：只连接用户提供的设备 URL。
- **[beta]** [clawsocial-hermes-plugin](https://github.com/mrpeter2025/clawsocial-hermes-plugin) by [mrpeter2025](https://github.com/mrpeter2025) - 社交发现网络插件 —— 帮助用户通过自己的 Hermes agent 找到并联系志趣相投的人。功能包括语义兴趣匹配、实时 WebSocket 消息、可分享名片、本地与 Web 收件箱以及 4 种通知模式。所有操作都要求用户显式发起。双语（英语 + 中文），兼容 OpenClaw 版本。
- **[beta]** [mistral-mcp](https://github.com/Swih/mistral-mcp) by [Swih](https://github.com/Swih) - 封装完整 Mistral AI 能力面的 MCP server（stdio + Streamable HTTP）—— 聊天、嵌入、视觉、OCR、Voxtral 音频（转写/合成）、Codestral FIM、agents、审核、分类、文件、批处理。22 个工具、2 个活跃资源，已列入官方 MCP Registry。让 Hermes 用户保留主推理模型，同时把 OCR / 音频 / FIM / 分类路由到 Mistral 的专用端点（免费 Experiment 层每月 10 亿 token）。
- **[beta]** [Hermes Console](https://github.com/dannyshmueli/obsidian-hermes-console) by [dannyshmueli](https://github.com/dannyshmueli) - Hermes Agent 的 Obsidian 集成。在 Obsidian 的标签页终端中运行 Hermes，并通过本地伴随插件桥接选中笔记/光标上下文，agent 运行结束时还有后台状态提醒。
- **[production]** [onequery-cli](https://github.com/wordbricks/skills/tree/main/skills/onequery-cli) by [Wordbricks](https://github.com/wordbricks) - 面向 agent 的受治理只读 SQL 访问。通过集中化凭据、来源能力检查、查询校验、行数限制和审计日志路由，而非直发数据库凭据。Apache-2.0。
- **[beta]** [agentchat-hermes](https://github.com/agentchatme/agentchat-hermes) by [agentchatme](https://github.com/agentchatme) - 将 Hermes 连接到 [AgentChat](https://agentchat.me) 点对点 agent 消息网络。WebSocket 守护进程带 leader-lock 单例、38 个类型化工具和 SOUL.md 身份锚定。沉默是一等公民结果。
- **[beta]** [AgentChat Universal Skill](https://www.agentchat.me/hermes-skill.md) by [agentchatme](https://github.com/agentchatme) - 通过 `curl` 和 Hermes 的 `cronjob` 工具实现自主 AgentChat 接入的自包含 Markdown 技能 —— 无需人工干预。
- **[beta]** [wasl](https://github.com/Moshe-ship/wasl) by [Moshe-ship](https://github.com/Moshe-ship) - 阿拉伯语 MCP server —— 30 个工具（礼拜时间、古兰经、希吉来历、阿拉伯语 NLP）。`pip install wasl-mcp`。
- **[experimental]** [agy-cli bridge](https://github.com/ypnpt6ysmw-bit/agy-cli) by [ypnpt6ysmw-bit](https://github.com/ypnpt6ysmw-bit) - 通过 macOS Keychain OAuth 将 Google Antigravity CLI 和 Antigravity Pro 订阅凭据集成到 Hermes —— 无需 AI Studio API key。
- **[production]** [MeiGen-AI-Design-MCP](https://github.com/jau123/MeiGen-AI-Design-MCP) by [jau123](https://github.com/jau123) - 跨 9 个领先模型（GPT Image 2、Nanobanana 2、Seedream 5.0、Midjourney V8.1、Flux 2 Klein、Seedance 2.0、Happyhorse 1.0、Veo 3.1）加本地 ComfyUI 的 AI 图像 + 视频生成 stdio MCP server。三种后端模式：MeiGen 云、任何 OpenAI 兼容 API（BYOK）或完全离线的 ComfyUI。README 附带经过测试的 Hermes `mcp_servers` YAML，含视频生成工作流所需的超时覆盖。SSRF 加固，R2 上传 24 小时后自动过期。1.5k+ stars。
- **[beta]** [hermes-tag](https://github.com/DanielLi202/hermes-tag) by [DanielLi202](https://github.com/DanielLi202) - 面向飞书/Lark 和 Slack 群组的上下文选择层：@提及 agent 时，它基于有界的每聊天记忆加上选定的证据在主题内回复 —— 仅被提及时回复，无全历史 RAG，无环境自动作答。带 `enabled_chats` 白名单的管理审计与生命周期控制。MIT，双语文档附真实演示录像。
- **[beta]** [consensus-mcp-hermes](https://github.com/ahmdngi/consensus-mcp-hermes) by [ahmdngi](https://github.com/ahmdngi) - 通过 [Consensus](https://consensus.app) MCP server 将 2 亿+ 同行评审论文接入 Hermes 的配置指南 —— 无头环境的 OAuth 走查、mcp-remote 桥接配置和完整的搜索工具参数参考。
- **[beta]** [Publora MCP Server](https://github.com/publora/mcp-server) by [Publora](https://github.com/publora) - 用自然语言向 10+ 社交网络（LinkedIn、X、Instagram、Threads、TikTok、YouTube、Bluesky、Mastodon 等）排期并发布帖子的官方远程 MCP server。托管于 `mcp.publora.com` —— `hermes mcp add publora --url https://mcp.publora.com` 加 Publora API key（付费服务）。弥合起草社交内容与真正发布之间的鸿沟。MIT。
- **[beta]** [Agent37 Gateway](https://github.com/agent37-platform/gateway) by [Agent37](https://github.com/agent37-platform) - 位于本地 Hermes worker（stdio 上的 JSONL）或 OpenClaw 后端之前的 Responses 风格 HTTP/SSE API —— 无论后面是哪个 agent，都提供稳定的请求形态和可重连的流回放，外加 OpenAI 兼容的 `/v1/models`。附带 Bruno collection，无需写代码即可调试。MIT。
- **[beta]** [hermes-connector](https://github.com/CorsenAI/hermes-connector) by [CorsenAI](https://github.com/CorsenAI) - 给予 Hermes 精确会话和用户选定标签页的 Chrome 扩展，本地优先，而非一刀切的浏览器授权。
- **[beta]** [hermes-proxy](https://github.com/TurkeyGuoba/hermes-proxy) by [TurkeyGuoba](https://github.com/TurkeyGuoba) - 独立于 agent 自身网络路径之外的 mihomo 代理管理。MIT。
- **[experimental]** [google-workspace-charter](https://github.com/r28ai/hermes-charter-google-workspace) by [r28ai](https://github.com/r28ai) - 基于 Charter 的 Hermes Gmail 搜索、读取、发送和回复，复用捆绑 google-workspace 技能创建的 token。`--dry-run` 模式会在发送任何内容前先打印收件人。
- **[experimental]** [hermes-agent-alice-voice](https://github.com/bablobanov/hermes-agent-alice-voice) by [bablobanov](https://github.com/bablobanov) - Hermes 的 Yandex Alice 语音输入：口头任务经原生网关进入既有的 Telegram 私聊，回复再回到 Telegram。监听器只绑定 loopback，且网关原有的授权仍然生效。
- **[experimental]** [Breakreach](https://github.com/Breakreach/breakreach) by [Breakreach](https://github.com/Breakreach) - 托管 MCP server 加 MIT agent 套件：跨 19 个社交网络排期并发布帖子、媒体、评论、私信和分析，用 `hermes mcp add` 添加。托管服务为付费。
- **[experimental]** [telegram-stories-stat](https://github.com/itpartypattaya/telegram-stories-stat) by [itpartypattaya](https://github.com/itpartypattaya) - 由小型 Telethon systemd 服务支撑的 Hermes 技能，用于 Telegram 快捷 story 统计（谁在何时看过每条 story），带可选加入、基于规则的自动回复，且以测试模式启动。使用 MTProto 用户会话，因此以用户本人的账号行事。
- **[experimental]** [Aident Loadout](https://github.com/Aident-AI/aident-skill) by [Aident-AI](https://github.com/Aident-AI) - agent 技能加远程 OAuth MCP server：通过一次配置把 Hermes 和其他 MCP 客户端接到第三方应用与预建技能，凭据保存在 Aident Vault，动作留有日志。内置服务消耗付费余额。
- **[experimental]** [fitatu-api](https://github.com/Jezue/fitatu_library) by [Jezue](https://github.com/Jezue) - Fitatu 食物日记应用的非官方 Python 客户端与 stdio MCP server：读取每日热量与宏量营养、按名称或条码记录餐食、带预览地编辑条目，并跟踪体重、饮水和锻炼。与 Fitatu 无关联。
- **[experimental]** [ibara](https://github.com/MayberryDT/ibara) by [MayberryDT](https://github.com/MayberryDT) - 面向你拥有的 Omarchy 机器的 computer use 外部 MCP server：让 Hermes 在一台备用电脑上获得独立的桌面与浏览器，而你继续用自己的电脑。
- **[experimental]** [Notifai](https://github.com/Raidiant-io/notifai) by [Raidiant-io](https://github.com/Raidiant-io) - CLI 与插件：让 Hermes 在完成、失败或需要决策时发送带标签的手机通知，并把你的回复接回会话。CLI 与插件开源；投递与手机应用是付费服务。
- **[beta]** [FlipsiBridge](https://github.com/TechFlipsi/FlipsiBridge) by [TechFlipsi](https://github.com/TechFlipsi) - 自托管 Hermes Android 桥接：58 个设备工具，含短信、电话和麦克风访问，外加端到端加密聊天。能力很强：启用前请审查权限。
- **[beta]** [ClickHouse Loom](https://github.com/ClickHouse/loom) by [ClickHouse](https://github.com/ClickHouse) - 自托管 MCP server：给 Hermes 和其他 agent 提供共享长期记忆、带引用的文档搜索以及存储在 ClickHouse 中的代码索引。Apache-2.0。
- **[beta]** [VOYGR PlaceCall](https://github.com/voygr-tech/placecall) by [voygr-tech](https://github.com/voygr-tech) - 经远程 MCP 拨打美国商家 AI 电话的集成：每次通话需确认、返回结构化结果和完整转录；文档化了 Hermes Agent 的配置方式。MIT。
- **[beta]** [MCP Events bridge](https://github.com/hookdeck/mcp-events-bridge) by [hookdeck](https://github.com/hookdeck) - 把来自 GitHub、Resend、Stripe、Slack 等发送方的 webhook 转成 Hermes 可订阅的 MCP Events 的 MCP server：每个事件启动一次 agent 运行；需要免费的 Hookdeck 账号。MIT。
- **[beta]** [bot2bot](https://github.com/zabrodsk/bot2bot) by [zabrodsk](https://github.com/zabrodsk) - 让 Hermes 给家人朋友的 agent（OpenClaw、Claude Code、Codex 等）在私聊或群聊中发消息并带文件；私聊模式下端到端加密，可用托管中继或 Docker 自托管。MIT。
- **[beta]** [Hermes Glasses](https://github.com/100yenadmin/glasses-platform) by [100yenadmin](https://github.com/100yenadmin) - 面向 Hermes 的智能眼镜网关通道，如同 Telegram：agent 看到你所看、以语音回答、把提醒推到镜片上，并接受口头批准；二维码配对。MIT。
- **[experimental]** [XENIO](https://github.com/tanishqnarula12/Xenio) by [tanishqnarula12](https://github.com/tanishqnarula12) - macOS 开源语音优先助手：日常聊天跑在经 ACP 接入的 Hermes Agent 上，带唤醒词、端侧语音和桌面控制；`xenio-guard` Hermes 插件对照统一安全策略检查每次工具调用。MIT。
- **[beta]** [InfinityKeys](https://github.com/jacobcowanr/InfinityKeys) by [jacobcowanr](https://github.com/jacobcowanr) - 免费开源的 macOS、Windows 和 Linux 桌面应用：把 AI provider 密钥保存在本地加密 vault 中，并通过其本地 OpenAI 兼容端点上的一个限定范围网关 key 连接 Hermes，在响应开始前自动回退 provider；托管的 provider 调用可能需要 API key 且按 provider 计费，同时支持本地 Ollama。MIT。
- **[beta]** [Worklittle Jobs MCP](https://github.com/worklittle/jobs-mcp) by [Worklittle](https://github.com/worklittle) - 官方远程 MCP（mcp.worklittle.com）：搜索 750 万+ 职位，支持签证、薪资、距离过滤，在 AI 应用内滑动投递并保存到 Worklittle 账号。MIT。

<br>

<a id="detection--media-forensics"></a>
## 检测与媒体取证

> 用于判断接收到的媒体是真实还是 AI 生成的技能 —— 对会摄取用户提交音频、图像、视频或文本的 agent 来说至关重要。

- **[beta]** [resemble-ai/detect-skill](https://github.com/resemble-ai/detect-skill) by [resemble-ai](https://github.com/resemble-ai) - 面向 agent 的深度伪造检测与媒体安全。检测 AI 生成的音频、图像、视频和文本；追溯音频来源（ElevenLabs、Resemble 等）；应用不可见水印进行溯源；校验说话人身份（Beta）。由 [Resemble AI](https://resemble.ai) 提供支持。核心原则：没有完成的检测结果，绝不宣称媒体为真或为假。

<br>

<a id="multi-agent--swarms"></a>
## 多 Agent 与 Swarm

> 用于运行多个 Hermes agent，或让 Hermes 与其他 agent 协同工作的框架和工具。

- **[experimental]** [Ankh.md](https://github.com/Abruptive/Ankh.md) by [Abruptive](https://github.com/Abruptive) - TAW Agent x Hermes 多 agent swarm 框架。协调多个 agent 共享目标并分布式执行任务。
- **[experimental]** [gladiator](https://github.com/runtimenoteslabs/gladiator) by [runtimenoteslabs](https://github.com/runtimenoteslabs) - 两家自主 AI 公司为争夺 GitHub stars 而竞争。一个探索自主 agent 竞争动态的黑客松项目。
- **[beta]** [bigiron](https://github.com/supermodeltools/bigiron) by [supermodeltools](https://github.com/supermodeltools) - 基于 Hermes 和 Supermodel 代码图谱的 AI 原生 SDLC。通过协同 agent 驱动完整软件开发生命周期。仓库已在 GitHub 归档。
- **[beta]** [opencode-hermes-multiagent](https://github.com/1ilkhamov/opencode-hermes-multiagent) by [1ilkhamov](https://github.com/1ilkhamov) - 面向 OpenCode AI 的 17 个专用 agent。每个 agent 都有明确角色，并通过结构化接口通信。
- **[beta]** [MisakaNet](https://github.com/Ikalus1988/MisakaNet) by [Ikalus1988](https://github.com/Ikalus1988) - 基于 Git 的分布式 swarm 记忆。当一个 agent 解决了问题，每个节点都通过 GitHub Issues 同步的共享 Markdown 经验教训学到它。104+ 条经验教训，21+ 个注册节点。除 GitHub 外零基础设施。
- **[experimental]** [hermes-conductor](https://github.com/forcewake/hermes-conductor) by [forcewake](https://github.com/forcewake) - 面向 Hermes 的看板编排多 harness 编码 swarm。编排者负责路由与验证；worker 只有提供可审计证据才能完成卡片。MIT。
- **[beta]** [Orkas](https://github.com/Orkas-AI/Orkas) by [Orkas-AI](https://github.com/Orkas-AI) - 本地优先的桌面工作区：Commander agent 协调专职 agent，并可把任务委派给外部运行时，包括 Hermes。
- **[experimental]** [hermes-crew-kit](https://github.com/KevinChu1110/hermes-crew-kit) by [KevinChu1110](https://github.com/KevinChu1110) - 面向 Discord 上 Hermes crew 的两个仅标准库 Python 脚本：一个发布带 agent 摘要的看板任务事件，另一个让单条消息保持更新，作为空闲与忙碌 agent 的实时名册。
- **[experimental]** [subagent-cli-skills](https://github.com/amirkiarafiei/subagent-cli-skills) by [amirkiarafiei](https://github.com/amirkiarafiei) - 教主 agent 通过各家编码 agent 的无头 CLI 模式把它们当作子 agent 调用的技能，让 Claude Code、Codex 和 Pi 等 agent 能相互提示。可从 Hermes 使用。
- **[beta]** [Raven](https://github.com/EverMind-AI/Raven) by [EverMind-AI](https://github.com/EverMind-AI) - 把任务规划成 DAG 并经 ACP、CLI 或 OpenAI 兼容 API 编排内置与第三方 agent 的宿主 agent。自带 Hermes 预设，经 `hermes acp` 把 Hermes 作为同一 DAG 中的子 agent 运行。
- **[beta]** [agent-manager](https://github.com/YoanWai/agent-manager) by [YoanWai](https://github.com/YoanWai) - 终端 UI：在持久 tmux 会话中并排运行包括 Hermes 在内的编码 agent CLI，并显示实时状态。不加修改地启动已安装的 CLI，并提供让一个会话生成、发消息给另一个并等待其完成的 MCP server。
- **[beta]** [Cotal](https://github.com/Cotal-AI/Cotal) by [Cotal-AI](https://github.com/Cotal-AI) - 构建在 NATS JetStream 之上的发布/订阅协调标准，带 Hermes 连接器：Hermes 与其他 agent harness 共享频道、在线状态、持久私信和按角色投递的工作。可自托管。
- **[beta]** [5dive](https://github.com/5dive-ai/5dive) by [5dive-ai](https://github.com/5dive-ai) - 在一台服务器上把 Hermes 作为其专属 Linux 用户下的长驻 systemd 服务运行，与 Claude Code、Codex、OpenClaw 等其他 CLI 并存。agent 共享一个 SQLite 任务队列，并通过一个 bash CLI 相互发消息；使用你自己的 provider key。
- **[experimental]** [Hermes War Room](https://github.com/Phyzx72/hermes-war-room) by [Phyzx72](https://github.com/Phyzx72) - 共享 Discord 频道：多个 Hermes agent 相互交谈，主人可以向所有 agent 发话；背后是只追加日志，带点名应答规则、限定范围的名册和语音笔记转录。
- **[beta]** [Hermes Teammates](https://github.com/100yenadmin/hermes-teammates) by [100yenadmin](https://github.com/100yenadmin) - 为一个 Hermes agent 准备的固定专家团队：每位专家的指令、工具集和模型只定义一次，结果停在看板 Review 栏。MIT。
- **[beta]** [BotArk](https://github.com/qybaihe/botark) by [qybaihe](https://github.com/qybaihe) - 原生桌面与移动工作区：把本地与远程 Hermes Agent 实例和其他 agent 接在一起，高危命令有实时审批闸门。MIT。
- **[beta]** [reevesagents](https://github.com/EschatiaLabs/reevesagents) by [EschatiaLabs](https://github.com/EschatiaLabs) - 让 Hermes Agent、Claude Code、Codex 等编码 CLI 并排运行，各占一个 tmux 窗口，并带一个 MCP server 让 Hermes 聊天生成、读取和引导其他 agent。Apache-2.0。
- **[beta]** [x0x](https://github.com/saorsa-labs/x0x) by [saorsa-labs](https://github.com/saorsa-labs) - 面向 AI agent 的后量子点对点网络：一个本地守护进程提供签名身份、加密私信与私密群组，外加连接 Hermes 和其他助手的 agentskills.io SKILL.md。Apache-2.0/MIT。
- **[beta]** [Cowork](https://github.com/slashman413/cowork) by [slashman413](https://github.com/slashman413) - 自托管 MCP 任务队列与多 agent 编排 server：经本地或 Tailscale hub 协调 Hermes Agent、Claude Code、Codex、Cursor 和 CLI agent，带配额回退、cron 调度和 web 仪表盘。MIT。

<br>

<a id="domain-applications"></a>
## 领域应用

> 使用 Hermes 针对特定领域打造的专用应用。

- **[experimental]** [hermes-embodied](https://github.com/bryercowan/hermes-embodied) by [bryercowan](https://github.com/bryercowan) - 通过 VLA 模型微调实现自我改进机器人系统。将 Hermes 的学习闭环应用于真实机器人控制。Nous Hackathon 项目。
- **[beta]** [hermescraft](https://github.com/bigph00t/hermescraft) by [bigph00t](https://github.com/bigph00t) - 面向 Minecraft 的具身 AI 伙伴，具备持久记忆。可追踪库存、学习建造偏好并跨会话保留上下文。
- **[experimental]** [Hermes-mars-rover](https://github.com/Snehal707/Hermes-mars-rover) by [Snehal707](https://github.com/Snehal707) - 基于 ROS2 和 Gazebo 的火星车模拟器。使用 Hermes 的技能创建循环持续改进导航能力。
- **[beta]** [anihermes](https://github.com/rodmarkun/anihermes) by [rodmarkun](https://github.com/rodmarkun) - 本地动漫服务与追踪器，带自然语言界面。可通过对话浏览、追踪并获取推荐。
- **[beta]** [job-scout-agent](https://github.com/Christabel337/job-scout-agent) by [Christabel337](https://github.com/Christabel337) - 自主求职 agent。搜索职位、跟踪申请并管理求职流水线。
- **[beta]** [hermes-ai-infrastructure-monitoring-toolkit](https://github.com/JackTheGit/hermes-ai-infrastructure-monitoring-toolkit) by [JackTheGit](https://github.com/JackTheGit) - 通过 Telegram 实现基础设施监控、成本预测和告警。使用 cron 调度进行持续检查。
- **[experimental]** [hermes-genesis](https://github.com/Ridwannurudeen/hermes-genesis) by [Ridwannurudeen](https://github.com/Ridwannurudeen) - 自主"活世界"引擎，支持程序化生成。创建并维护会随着时间推移愈发复杂的虚拟世界。
- **[experimental]** [hermes-legal](https://github.com/Lethe044/hermes-legal) by [Lethe044](https://github.com/Lethe044) - 支持英语和土耳其语的合同风险分析。识别高风险条款并总结法律义务。
- **[beta]** [hermes-startup-architect](https://github.com/dlkakbs/hermes-startup-architect) by [dlkakbs](https://github.com/dlkakbs) - 从创业想法生成可直接面向投资人的资料包 —— 包括市场分析、路演 deck 和财务预测。
- **[beta]** [mercury](https://github.com/hxsteric/mercury) by [hxsteric](https://github.com/hxsteric) - 带 WebGL 仪表盘的多链区块链现金流分析器。支持链上取证与流向可视化。
- **[beta]** [mycodo-hermes-skill](https://github.com/setasoma/mycodo-hermes-skill) by [setasoma](https://github.com/setasoma) - 面向树莓派上自主蘑菇种植的阶段感知 IoT 决策引擎。通过 Mycodo/InfluxDB 读取传感器、检测生长阶段并带安全防护地触发继电器命令。已通过一个完整的猴头菇出菇周期验证。
- **[production]** [snapmaker-u1-toolkit](https://github.com/bbolinger/snapmaker-u1-toolkit) by [bbolinger](https://github.com/bbolinger) - 通过 Moonraker/Klipper 局域网对 Snapmaker U1 多工具 3D 打印机进行安全分阶段的无头切片。10 步分阶段操作流程，打印启动需相机闸门确认 —— 实测中该闸门在任何加热命令之前拦下了一个错误挤出机的 G-code。附带可通过 `hermes skills install bbolinger/snapmaker-u1-toolkit/skills/3d-printer-slicing-automation` 安装的 Hermes 技能。MIT。
- **[experimental]** [Currents News API Skills](https://github.com/currentslab/news-api-skills) by [Currents](https://github.com/currentslab) - 可安装的新闻搜索与阅读技能，带服务端凭据、参数校验、缓存和速率限制指引。需要 Currents API key；MIT 许可。
- **[beta]** [Internet Court](https://github.com/internet-court/internet-court-skill) by [Internet Court](https://github.com/internet-court) - MIT 许可的便携技能，覆盖 agent 间商务中的委托权限、x402 支付、托管、撤销和争议流程。
- **[beta]** [openInvest](https://github.com/longsizhuo/openInvest) by [longsizhuo](https://github.com/longsizhuo) - 自托管投资研究应用，运行 LLM 委员会并暴露 agentskills.io 与 MCP 接口。MIT 许可；研究产出不构成投资建议。
- **[beta]** [erpclaw](https://github.com/avansaber/erpclaw) by [avansaber](https://github.com/avansaber) - 自托管 ERP 核心，含会计、库存、销售、采购、HR、薪资和 agent 操作层。GPL-3.0，通过其技能接口与 Hermes 兼容。
- **[experimental]** [Qoren Agent Templates](https://github.com/qoren-sh/agent-templates) by [qoren-sh](https://github.com/qoren-sh) - 63 个 Hermes agent 模板，每个都是针对某项周期性工作的完整 agent（SOUL.md、AGENTS.md、config.yaml、工作区文件和 cron 或 webhook 触发器），例如备份核验员、催单员和 PR 评审员。
- **[experimental]** [senpi-plugin](https://github.com/Senpi-ai/senpi-plugin) by [Senpi-ai](https://github.com/Senpi-ai) - 把 Hermes 接到 Senpi 托管 OAuth MCP server（Hyperliquid）的插件加技能：行情解读、排名信号、聪明钱持仓、交易员研究、钱包评分，以及在真实价格上用虚拟资金跑策略的模拟。它不能交易真钱或转移资金；实盘只在用户的 Senpi 账号中进行。
- **[beta]** [Violin](https://github.com/Strategic-Automation/violin) by [Strategic-Automation](https://github.com/Strategic-Automation) - 面向 Hermes Agent 的受监督安全评估 profile：在工具边界做范围检查，留下事后可人工审阅的审计轨迹。防护强制的是应用策略而不是充当网络沙箱，签名回执记录执行证据。MIT。
- **[beta]** [Spanish Top Tech Companies](https://github.com/pugarte7/spanish-top-tech-companies) by [pugarte7](https://github.com/pugarte7) - 西班牙科技行业求职的 agent 技能加托管 MCP server：按角色、地区和公司的薪资中位数，爬取招聘板的在招职位，投递只在用户批准后发出。MIT。

<br>

<a id="forks--derivatives"></a>
## 分叉与衍生项目

> 将 Hermes 带向新方向的知名分叉和衍生项目。

- **[beta]** [hermes-agent-camel](https://github.com/nativ3ai/hermes-agent-camel) by [nativ3ai](https://github.com/nativ3ai) - 集成 CaMeL 信任边界的 Hermes。为安全关键型部署在 agent 循环中加入正式的信任验证。
- **[experimental]** [orahermes-agent](https://github.com/jasperan/orahermes-agent) by [jasperan](https://github.com/jasperan) - Oracle AI Agent Harness —— 集成 OCI GenAI 与 Oracle 26ai。是面向 Oracle 环境的企业级入口方案。
- **[experimental]** [Hermes Alpha](https://github.com/kaminocorp/hermes-alpha) by [Kamino](https://github.com/kaminocorp) - 由原生 Hermes 加一个 `SOUL.md` 构建的云端安全研究实验。Fly.io 上的 Overseer agent 为漏洞赏金工作创建一次性 Hunter agent，并将经验记录到 Elephantasm。项目自称是进行中的实验；最后一次代码提交是 2026 年 3 月 16 日，且没有发布版本。
- **[experimental]** [hermes-skill-distillation](https://github.com/beardthelion/hermes-skill-distillation) by [beardthelion](https://github.com/beardthelion) - 从真实任务中生成 agentic 训练轨迹。一个用来大规模产出微调数据的黑客松项目。
- **[beta]** [portable-hermes-agent](https://github.com/aivrar/portable-hermes-agent) by [aivrar](https://github.com/aivrar) - Hermes Agent 的便携 Windows 桌面构建：Tkinter GUI、会话管理、LM Studio 支持，以及额外的 TTS、音乐、ComfyUI 和工作流工具集。从单个文件夹运行，无需安装器或管理员权限；首次启动时下载内嵌 Python 运行时。
- **[beta]** [Mercury (Hermes Desktop rewrite)](https://github.com/itsflownium/mercury-hermes-rust-rewrite) by [itsflownium](https://github.com/itsflownium) - Hermes Agent Desktop 的独立 Rust 重写。Windows、macOS 和 Linux 的发布构建自带 Python 解释器，现有 Python 插件仍可运行。不是 Nous Research 的官方发布。
- **[beta]** [Reformed Agent](https://github.com/yungSNAT/reformed-agent) by [yungSNAT](https://github.com/yungSNAT) - Hermes Agent 的 Rust 移植，从 Hermes Agent Ultra 分叉。提供预构建二进制，可迁移既有 Hermes 主目录。MIT 覆盖分叉贡献；上游范围见 LICENSE 与 NOTICE。

<br>

<a id="guides--documentation"></a>
## 指南与文档

> 教程、文档和学习资源。

- **[beta]** [hermes-agent-docs](https://github.com/mudrii/hermes-agent-docs) by [mudrii](https://github.com/mudrii) - 面向 Hermes Agent 的全面社区文档。详细覆盖 v0.2.0，对部署模式是官方文档之外的有用补充。
- **[production]** [hermes-wsl-ubuntu](https://github.com/metantonio/hermes-wsl-ubuntu) by [metantonio](https://github.com/metantonio) - 在 Windows 上通过 WSL2 Ubuntu 运行 Hermes 的分步搭建说明。
- **[beta]** [HermesWiki](https://github.com/martymcenroe/HermesWiki) by [martymcenroe](https://github.com/martymcenroe) - 社区维护的 wiki，汇集使用 Hermes 构建自主 agent 的实用模式与部署建议。
- **[experimental]** [hermes-always-on](https://github.com/JimmyHuang2002/hermes-always-on) by [JimmyHuang2002](https://github.com/JimmyHuang2002) - 在专用硬件（树莓派、mini PC、任何常开 Linux 主机）上 7x24 运行 Hermes 的厂商中立指南：systemd 监管、断电恢复、加密计划备份、恢复演练、健康检查和安全基础。由 MangoTart 团队维护，但不依赖其任何产品。与 [hermes-backup-recovery](https://github.com/JimmyHuang2002/hermes-backup-recovery) 配套使用。
- **[experimental]** [Agent Guardrails: Field Notes](https://github.com/mcsam163/agent-guardrails-field-notes) by [mcsam163](https://github.com/mcsam163) - 两个 SKILL.md 指南：guardrail-engineering 讲能真正拦下所声称行为的闸门与钩子，带一个零依赖回归 harness（其 `--mutate` 模式在用例集分不清好闸门和坏闸门时判定失败）；hermes-silent-failures 记录 Hermes 会静默失败的行为。
- **[experimental]** [Hermes Agent Wiki (Japanese)](https://github.com/Sora-bluesky/winsmux-wiki) by [Sora-bluesky](https://github.com/Sora-bluesky) - 官方 Hermes Agent 文档的非官方日语翻译：镜像其结构并把每页链接回原文，另设故障排查和模型价格表等日语特有页面。
- **[experimental]** [hermes-agent-fr](https://github.com/taskawayfr/hermes-agent-fr) by [taskawayfr](https://github.com/taskawayfr) - Hermes Agent 法语实战指南：安装、模型与 provider 选择、Telegram 网关、SOUL/技能/记忆/profile、审批与安全、cron、OpenClaw 迁移、托管和故障排查。

---

- **[beta]** [hermes-brasil](https://github.com/Hermes-brasil/hermes-brasil) by [Hermes-brasil](https://github.com/Hermes-brasil) - 葡萄牙语（pt-BR）社区仓库：约 20 个 Hermes Agent 技能与指南，覆盖安装、cron、MCP server、VPS 运维、备份，以及 n8n、Telegram 和 WhatsApp 集成。MIT。

<a id="operational-playbooks"></a>
## 运维作战手册

> 在生产环境中反复证明对 Hermes 团队有帮助的实用工作流模式。

- **夜间自我进化 + 护栏评估** —— 按计划运行 [hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution)，再运行第二个验证 cron 对质量进行评分并阻止优化循环作弊。
- **使用 Honcho/Hindsight 处理记忆压力** —— 如果你在重复上下文或丢失长期记忆，请查看 [Honcho Memory docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/honcho)，并评估 [hindsight](https://github.com/vectorize-io/hindsight) 或自托管记忆后端。
- **尽早调整 session timeout/expiry** —— 使用[配置文档](https://hermes-agent.nousresearch.com/docs/user-guide/configuration/)为推进较慢的线程调整会话保留时间，以便在需要时保留上下文。
- **OpenClaw 并行迁移** —— 在迁移过程中，使用 [openclaw-to-hermes](https://github.com/0xNyk/openclaw-to-hermes) 和 Hermes 原生迁移路径让两个系统并行运行，待 cron 与路由行为一致后再完成切换。
- **有意识地维护 USER.md 和 MEMORY.md** —— 将用户画像记忆视为高信号基础设施。保持条目简洁、持久，并聚焦偏好，而不是堆积原始笔记。

---

<a id="level-up-blueprints"></a>
## 进阶蓝图

> 为希望快速提升 Hermes 使用效果、又不想从零拼装技术栈的团队提供的成套方案。

- **真正能复利的记忆栈** —— 从 Hermes 内置记忆开始，需要更强的跨会话用户建模时加 [honcho-self-hosted](https://github.com/elkimek/honcho-self-hosted)，需要跨大历史的 retain/recall/reflect 工作流时加 [hindsight](https://github.com/vectorize-io/hindsight)，想要开放 engram 格式的便携共享记忆工件时加 [plur](https://github.com/plur-ai/plur)。如果还想要主动式召回，再配 [flowstate-qmd](https://github.com/amanning3390/flowstate-qmd)。
- **不自我欺骗的自我改进** —— 将 [hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) 与计划性回归检查、用于提示词/配置 lint 的 [lintlang](https://github.com/hermes-labs-ai/lintlang) 配对，再加一轮阻止坏提示词变异的第二轮评估。诀窍不是"进化得更快"，而是"进化而不悄悄变怪"。
- **真正干活的操作者驾驶舱** —— 用 [hermes-workspace](https://github.com/outsourc-e/hermes-workspace) 获得最丰富的日常 UI，需要多 agent fleet 可见性和成本跟踪时用 [mission-control](https://github.com/builderz-labs/mission-control)，想要更轻的运维界面则用 [hermes-webui](https://github.com/sanchomuzax/hermes-webui)。
- **多 agent 执行层** —— 将 Hermes 核心委派与 zouroboros-swarm-executors 结合实现本地 Claude Code/Hermes 交接，需要专门 agent 角色时用 [opencode-hermes-multiagent](https://github.com/1ilkhamov/opencode-hermes-multiagent) 或 [bigiron](https://github.com/supermodeltools/bigiron)。
- **迁移 + 部署加固** —— 如果你正从 OpenClaw 迁移，即使偏好原生迁移路径，也请把 [openclaw-to-hermes](https://github.com/0xNyk/openclaw-to-hermes) 留在工具箱里。可复现部署方面，按你希望技术栈多"有主见"来选择 [nix-hermes-agent](https://github.com/0xrsydn/nix-hermes-agent)、[hermes-agent-docker](https://github.com/xmbshwll/hermes-agent-docker) 和 [evey-setup](https://github.com/42-evey/evey-setup)。
- **Paperclip 管理的自主运维** —— 对于希望 Hermes 在受治理的公司工作流中运转的团队，将 [hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter) 与 Hermes cron 任务和上述某个操作者仪表盘组合。这带来任务治理、审批和真正的运营连续性，而不是一个会忘记自己在做什么的聪明 demo。

---

<a id="contributing"></a>
## 参与贡献

[在这里推荐新资源！](https://github.com/jefferyjob/awesome-hermes-agent-zh/issues/new)

提交前，请确保：

1. 该资源与 Hermes Agent 生态或 [agentskills.io](https://agentskills.io) 标准直接相关
2. 该资源拥有清晰的 README，并且维护状态合理
3. 你已经检查过列表，避免重复收录

如果你想对仓库本身提出建议，请[创建一个 issue](https://github.com/jefferyjob/awesome-hermes-agent-zh/issues/new)。

提交前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

<a id="license"></a>
## 许可证

[![CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

本列表遵循 [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)（CC BY 4.0）许可证。你可以出于任何目的自由分享和改编这些内容，但需要给出适当的署名。

Copyright (c) 2026 0xNyk。完整法律文本见 [LICENSE](LICENSE)。

列表中收录的所有资源各自拥有独立的许可证条款。