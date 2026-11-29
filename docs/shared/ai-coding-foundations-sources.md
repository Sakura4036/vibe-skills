# AI Coding 基础知识 · 讲师备课资料

核对日期为 2026 年 11 月 28 日。以下型号用来帮助学员认出产品和控制台里的名称。讲产品时可以只挑一个例子，其余留给课后查阅。

## 模型、客户端和账单各看哪里

| 模型系列 | 原厂与一个可辨认的型号 | 可以在哪里找到它 |
| --- | --- | --- |
| GPT | OpenAI，GPT-6.2 Sol、GPT-6.2 Astra | API 模型目录列出可调用的型号。开发者也可从 Codex 进入编程工作流。[模型目录](https://developers.openai.com/api/docs/models) · [Codex](https://openai.com/codex/) |
| Claude | Anthropic，Claude Sonnet 5.5、Claude Opus 5.5 | Claude Platform 列出型号、版本和平台标识。Claude Code 提供终端、IDE、桌面和浏览器入口。[模型目录](https://platform.claude.com/docs/en/models/overview) · [Claude Code](https://code.claude.com/docs/en/overview) |
| Gemini | Google，Gemini 4 Hydrogen、Gemini 4 Carbon | 开发者可从 Google AI Studio 查模型和 API；面向个人的 Gemini 应用权益在 Google One 查看。[模型目录](https://ai.google.dev/gemini-api/docs/models) · [Google AI 套餐](https://one.google.com/about/google-ai-plans/) |
| DeepSeek | 深度求索，DeepSeek-V4.1-Flash、DeepSeek-V4-Pro | 核对 API 的模型标识和能力表。示例中 Flash 支持图像输入，Pro 一栏显示暂不支持；给界面截图前可先核对这项能力。[模型与价格](https://api-docs.deepseek.com/quick_start/pricing/) |
| Qwen（千问） | 阿里巴巴，Qwen4-Max | 百炼中国站列出模型标识 `qwen4-max`，也可按所在区域查看 QwenCloud 的接入工具与套餐。[百炼模型清单与订阅](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [QwenCloud 接入说明](https://docs.qwencloud.com/token-plan/overview) |
| Kimi | 月之暗面，Kimi K3.1 Pro | Kimi 开放平台可创建 API Key 并选型号。Kimi Code 是编程服务，提供多个客户端。[Kimi 模型介绍](https://www.kimi.com/news/kimi-k3-1-pro) · [开放平台](https://platform.kimi.ai/docs/get-your-api-key) |
| Hy4 | 腾讯混元，官方写作 **Hy4** | 腾讯云 TokenHub 的混元调用指南列出正式版的 API 标识 `hy4`，以及视觉理解和上下文规格。[腾讯云混元调用指南](https://cloud.tencent.com/document/product/1823/132252) |

| 编程入口 | 讲师可用的一句话 |
| --- | --- |
| Codex | OpenAI 的编程 agent。CLI 可以从指定目录开始读代码、修改文件和运行命令。[产品介绍](https://openai.com/codex/) · [CLI 文档](https://developers.openai.com/codex/cli/) |
| Claude Code | Anthropic 的编程 agent。可以在终端工作，也可以从 IDE、桌面应用或浏览器进入。[产品文档](https://code.claude.com/docs/en/overview) |
| Qoder | Qoder IDE 提供编辑器内的协作，Qoder 桌面工作区用于委派任务，Qoder CLI 可在终端运行。[产品系列说明](https://docs.qoder.com/product-series/what-is-qoder) |
| ZCode | 智谱 Z.ai 的编程工作台，提供桌面、浏览器和终端入口，可配置模型供应商。这里采用智谱官方拼写 **ZCode**。[官方仓库](https://github.com/zai-org/ZCode) · [连接模型](https://zcode.z.ai/cn/docs/configuration) |
| Kimi Code | 月之暗面的编程服务，含桌面客户端、CLI 和 VS Code 扩展。符合条件的会员还可把编程权益接入文档列出的第三方工具。[Kimi Code 产品文档](https://www.kimi.com/code/docs/en/) |
| TRAE | TRAE 国内版桌面端提供 Agent 窗口和 IDE 窗口，文档另列网页端和移动端。适合用来说明同一个入口里也可以切换工作方式。[TRAE 国内版文档](https://docs.trae.cn/ide_what-is-trae-code) |
| CodeBuddy | 腾讯云代码助手提供 IDE、插件和 CLI。已有项目可以从终端启动 CodeBuddy Code。[CodeBuddy 文档](https://www.codebuddy.cn/docs/) · [CLI 入门](https://www.codebuddy.cn/docs/cli/quickstart) |

## 用一张账单讲清三种计量

| 拿到的服务 | 给学员看的真实例子 | 读数方法 |
| --- | --- | --- |
| 客户端订阅 | ChatGPT Plus、Pro 可按计划使用 Codex。Claude 列有 Pro、Max，Google AI 列有 Plus、Pro、Ultra。 | 先看账号所属产品，再看能用哪些模型、哪些入口共享额度，以及什么时候重置。同名档位由各厂商分别定义。ChatGPT 与 API 的账务分开，符合条件的订阅可另领促销 API 额度。[Codex 订阅](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [OpenAI 账务](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) · [Claude 订阅](https://claude.com/pricing) · [Google AI 订阅](https://one.google.com/about/google-ai-plans/) |
| 工具可接入的模型套餐 | 阿里云百炼中国站北京地域的 Token Plan 个人 Lite，每订阅月 20,000 Credits。 | 20,000 的单位是平台积分。不同模型和内置工具依规则抵扣。从哪个客户端发起、用的哪种 Key、接到哪个地域的服务，都能影响消耗哪份额度。[百炼中国站个人版](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [QwenCloud 国际站接入与地域](https://docs.qwencloud.com/token-plan/overview) |
| 按量 API | DeepSeek 的美元价目表中，`deepseek-flash` 峰时每百万个未命中缓存的输入 token 为 0.30 美元，每百万个输出 token 为 1.20 美元。 | 一次请求若输入 10,000 个 token、全部未命中缓存，输出 2,000 个 token，则模型费用为 `0.01 × 0.30 + 0.002 × 1.20 = 0.0054` 美元。这个算例只含这次模型调用。agent 在一次开发任务中可能多次调用模型。[DeepSeek 官方价目表](https://api-docs.deepseek.com/quick_start/pricing/) · [Codex 调用循环](https://openai.com/index/unrolling-the-codex-agent-loop/) |

**课堂提问。** 开着 Claude Code，用百炼套餐专用 Key 和端点调用千问。这次用的编程工具是什么？模型由谁提供？哪里看余额？答案分别是 Claude Code、阿里的千问、对应百炼套餐的用量页。国际站同类配置也有单独的接入文档，地域与套餐条款应分别核对。[百炼个人版](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [QwenCloud 可接入的工具](https://docs.qwencloud.com/token-plan/overview)

## Agent、上下文与跨会话工作的原始资料

| 课堂问题 | 原始资料支持的说法 |
| --- | --- |
| 为什么 agent 会读一份文件，再决定下一步？ | ReAct 论文展示了推理、行动与环境反馈的交替。OpenAI 的 Codex 实现文章则具体描述模型提出工具调用、宿主执行并把结果送回模型的循环。可用“查入口 → 读实现 → 跑测试 → 根据失败调整”串起来。[ReAct 原论文](https://arxiv.org/abs/2210.03629) · [Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) |
| harness 如何让结果可检查？ | OpenAI 的工程案例把运行中的 UI、日志、指标和追踪记录开放给 agent。课堂上可以问“点击保存后，重新打开是否还在”，再指出浏览器看到的状态、服务日志和测试输出分别证明哪一步。运行时、上下文、工具、记忆、环境、可观测性这六项可作为备课角度。[OpenAI 的 harness 工程案例](https://openai.com/index/harness-engineering/) |
| 模型这一轮可能看见什么？ | Claude Code 文档分别介绍常驻项目说明、记忆、skill 描述、MCP 工具名，以及随对话增加的工具结果和历史消息。Agent Skills 规范说明先加载名称与描述，命中任务时再读 `SKILL.md`；MCP 则定义如何连接外部数据与工具。说明信息来自哪里、何时读取和占多少空间时，要以所用客户端为准。[Claude Code 上下文](https://code.claude.com/docs/en/context-window) · [Codex 的 AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [Agent Skills 规范](https://agentskills.io/specification) · [MCP 官方介绍](https://modelcontextprotocol.io/docs/getting-started/intro) |
| 上下文够长，模型就一定用得好吗？ | Liu 等人在多文档问答和键值检索实验中调整相关信息的位置，发现所测模型对中间位置的信息往往利用较差。论文能支持“长度之外，位置也值得测”；课堂用“关键信息放在不同位置”解释实验设计，200k 或 300k 不能据此推为通用拐点。[Lost in the Middle，TACL 2024](https://aclanthology.org/2024.tacl-1.9/) |
| 继续、压缩、交接、派子 agent，各保留什么？ | 延续会话可跟进同一问题；压缩以摘要维持当前任务；交接可把目标、已验事实、未决事项和下一步写到持久文件；子 agent 可在独立上下文执行一个边界明确的任务，再交回结果。Anthropic 的长任务案例用进度文件、Git 历史和功能清单在新会话接续工作。[会话管理](https://code.claude.com/docs/en/sessions) · [上下文窗口](https://code.claude.com/docs/en/context-window) · [子 agent](https://code.claude.com/docs/en/sub-agents) · [长任务 harness 工程案例](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) |

最初的 harness 讨论由课程作者提供。公开分享页本次只返回页面标题，六项讲解角度依据本项目的交接笔记整理；技术细节可按表中原论文和工程说明复核。[原始讨论入口](https://chatgpt.com/share/6b0ad6c5-e74c-83ee-b70e-99d19edccbad) · [课程交接笔记](../training-handoff.md)
