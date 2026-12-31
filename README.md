# Sekai PetPlant · AI 宠物 / 绿植护理平台

> 最近更新：2026-12-21。仓库 `main` 最新提交 `c8b6541`（阶段 7.1 复核文档与评测题库 v1.1）；生产运行提交 `d17a766`（2026-11-15 部署，阶段 5 遗留技术债：社区页样式外置与瘦身、公共前端层、Service Worker 根作用域等）。阶段 0-6 已完成，阶段 7 进行中：2026-11-15 使用 v1.1 题库完成生产 40 题复测，质量 `98.08%`（51/52，达标）、`Recall@K` 与引用覆盖率 `0.9615`、引用精确率 `0.9231`（较历史低约 1.3pp，待确认是否接受），浏览器 E2E 待做；重排已全量启用，上下文压缩保持关闭，每日简报与摘要重试定时任务默认关闭以控制大模型费用（`f433c7e`）。阶段 2.3 真实知识导入、`Recall@K = 0.9615`、引用追溯与阶段 4 安全收尾等历史结论见下文与 `落地文档/`。

一个以 **AI Agent 为核心**的一站式宠物与绿植智能护理 Web 平台：覆盖养护问答、AI 识图诊断、护理档案与提醒、知识库 RAG、社区分享、每日简报、数据观测等全链路场景。

> 当前版本已彻底移除微信个人号（ILink）与公众号接入，**专注 Web 端**，前后端一体、开箱即用。

## 在线地址

正式环境（阿里云，Nginx + HTTPS）：<https://sekaipetplant.com> / <https://www.sekaipetplant.com>

品牌规范展示页：<https://sekaipetplant.com/brand/>

本地开发环境：<http://localhost:8080>

---

## 当前优化进度

| 阶段 | 状态 | 说明 |
| --- | --- | --- |
| 第一批：安全与运行基线 | 主体完成，密钥轮换暂缓 | 密钥外置、401 统一响应、Session Cookie、CORS、CSRF 来源校验、上传校验、安全响应头、全局限流、Nginx HTTPS、域名备案和端口收敛已完成；外部服务密钥轮换仍待处理 |
| 第二批：AI 评测基线 | 已完成第一版、P0 复测与生产复测 | 已建立独立 `TEST/` 评测包、12 条冒烟题和 40 条正式题；阶段 1 生产复测质量通过率 `100.00%`，2026-10-13 阶段 2.3 生产复测为 `98.08%`（51/52），详见下文说明 |
| 第三批：记忆与 RAG | 阶段 2.3、3.2 与 3.4 已完成 | 阶段 0 至 1、阶段 2.1 与 2.2 已完成；阶段 2.3 数据链路和阶段 3.2 向量数据治理代码已随 `1d12cb9` 部署生产，阶段 3.2 首次治理已通过验收；真实知识导入、`expectedSourceIds` 映射、40 题复测和 `Recall@K` 已于 2026-10-13 在生产完成；召回改造已于 2026-10-17 部署生产，生产 `Recall@K = 0.9615`（39 样本）。阶段 3.4 的混合召回、来源列表、正文内联引用、引用持久化与历史回放已完成并部署生产；重排与上下文压缩代码随 `57f1b69` 提交，两个开关默认关闭，2026-10-23 收口为不部署生产、不执行灰度，随下次常规发版带上（离线排名基线 `Hit@1 = 0.8974`、`MRR@5 = 0.9487`、`nDCG@5 = 0.9360`，39 加权样本）；2026-10-31 本地 canary 验证重排开启后为 `Hit@1 = 0.9744`、`MRR@5 = 0.9872`、`nDCG@5 = 0.9644`，无排序回退，压缩维持关闭；2026-11-08 已完成 12 题生产冒烟并全量启用（清空 canary 名单，冒烟 `14/16`、异常回退 `0`），压缩维持关闭 |
| 第四批：UI 与范围收敛 | 阶段 5 已完成 | 5.1 下线商城、发布商品、库存、病害诊断、成长时间线、图片中心、每日简报 7 个独立页（2026-10-31 部署）；5.2 统一 7 个登录后页面的左侧栏共享壳、设计令牌、首页行动优先与移动端导航（2026-11-07 部署）；5.3 完成社区页样式外置、公共前端层、Service Worker 根作用域与文档同步（2026-11-15 已部署生产，提交 `d17a766`）。详见 [阶段 5 收口记录](落地文档/阶段5收口记录-2026-11-08.md) 与 [阶段 5 遗留技术债收口](落地文档/阶段5遗留技术债收口-2026-11-10.md) |
| 第五批：工程清理与可观测 | 已完成 | 6.1 删除旧 `AgentService` / `MessageRouter` / timeline 接口；6.2 接入 Actuator（`127.0.0.1:8081`）、traceId 与业务指标；6.3 完成日志脱敏；6.4 统一 OkHttp 出站策略；6.5 拆分工具注册、AI Controller、向量检索与文档存储；6.6 清理依赖、`timeline_entries`、logrotate 与 MDC；`Result` 统一信封完成（AI 入口采用兼容信封） |
| 第六批：质量与运营验证 | 进行中 | 7.1 2026-11-08 生产 40 题质量 `86.54%`（45/52，失败为已知短语评分）；2026-11-15 使用 `TEST/eval/ai-eval-v1.1.jsonl` 复测质量 `98.08%`（51/52，达标）、`Recall@K` 与引用覆盖率 `0.9615`、引用精确率 `0.9231`（较历史低约 1.3pp，待确认是否接受），详见 [阶段 7.1 质量复核](落地文档/阶段7.1质量复核-2026-11-15.md)；7.2 重排观察通过并保留全量；7.3 健康检查 timer 已上线；7.4 已识别长回答为延迟瓶颈；7.5 浏览器 E2E 待做。详见 [阶段 7 质量与运营验证](落地文档/阶段7-质量与运营验证-2026-11-08.md) |

2026-10-06 已在当前 `main` 提交 `0e3ab17` 上完成 12 条冒烟题和 40 条正式题复测：共 56 次请求，52 个质量评分样本，51 个通过，质量通过率 `98.08%`；关键事实覆盖率 `99.04%`，工具选择准确率 `100.00%`，工具执行成功率 `100.00%`，拒答边界得分 `100.00%`，基础设施失败 `0`。多轮记忆最终轮达到 `4/4`，高风险题 `tool-006` 达到 `3/3`。总延迟均值约 `22.08 秒`，P95 为 `63.55 秒`。

对照第一版基线（质量通过率 `90.38%`、多轮记忆 `0/4`、工具选择 `87.50%`），P0 的多轮记忆和工具路由目标已经通过正式题库复测。唯一未通过项为 `plant-002`：回答包含“停水、通风、晾干”等核心处理，自动评分因其同义词表只配置“停止浇水 / 暂停浇水 / 控水”而得 `0.5`。该项为非关键题，本轮没有通过修改题库或评分口径来消除。内部受控只读召回明细接口已在阶段 2.2 提供（默认关闭，不对外公开）；由于真实知识尚未导入、`expectedSourceIds` 未映射到真实来源，当前仍不计算 `Recall@K`，也不伪造引用命中率。

P1 与阶段 0.1 至 0.5 已完成代码和自动化验证：向量记忆增加 `userId` 归属，MySQL 对话记忆增加可空 `user_id` 并统一按 `userId + conversationId` 隔离。新会话写入当前用户归属；跨用户读取返回空；跨用户消息写入、清空和摘要变更被拒绝；历史 `user_id = NULL` 的旧会话保持不可读写，不自动猜测或认领归属。同一消息对的对话向量现仅通过 `saveMessagePair -> VectorSaveEvent -> MemoryEventListener` 写入一次，使用基于 `userId + conversationId + userMessage + assistantReply` 的稳定 SHA-256 文档 ID，并由 SQLite 唯一索引兜底并发重复写入；公共知识库仅通过 `sourceId` 对用户可见。清空会话会通过 `POST /api/ai/chat/clear` 同步清理当前会话的 MySQL 消息、当前用户的 SQLite 对话向量和用户 Session；成功后才更换会话 ID，失败时保留旧会话 ID 以便重试，公共知识库不受影响。并发摘要若发现会话已在生成期间被清空或改变，会放弃过期摘要回写。每次检索写入审计记录，包含查询哈希、检索范围、`topK`、相似度阈值、命中数、耗时以及命中文档标识 / 来源 / 相似度，不保存查询原文和命中文档正文。审计写入失败不会中断检索主链路。阶段 0.4 将业务 `systemPrompt`、RAG 上下文和滚动摘要合并为唯一 system 消息，固定顺序为业务规则、RAG、`【对话摘要】`；历史遗留的非摘要 system 消息不再透传，已有持久化摘要不会被竞争性的动态摘要覆盖，窗口截断后仍保留 system 上下文和最后一条当前问题。阶段 0.5 固定了每个 Web 入口的记忆契约：`/api/ai/chat/stream` 与 `/api/care/qa` 是正式持久化记忆入口，`/api/ai/chat` 与 `/api/ai/chat-with-tools` 是明确不读写持久化对话记忆的单轮兼容入口；旧 `AgentService` 和 `MessageRouter` 已在阶段 6.1 删除。阶段 0.5 当时项目全量测试 `64/64` 通过，其中包含 4 项真实 MySQL 集成测试、SQLite 唯一索引迁移验证、清空会话并发 / 失败回滚测试、摘要提示词合并回归测试和入口记忆契约测试；阶段 0.5 已推送到 `main`，提交为 `77360f5`，对应 GitHub Actions 构建成功。

阶段 1 已在生产环境（提交 `f6172a8`，2026-10-07 部署，`ilink.service` 运行中）完成真实 HTTP 黑盒评测：12 条冒烟题用于确认链路，40 条正式题用于验收。正式运行共记录 `56` 次请求、`52` 个质量评分样本，质量通过 `52`，通过率 `100.00%`；关键事实覆盖率、工具选择准确率、工具执行成功率、拒答边界均为 `100.00%`，多轮记忆 `4/4`，基础设施失败 `0`，各分类通过率均为 `100.00%`；总延迟均值约 `19.13 秒`，P95 约 `57.57 秒`。冒烟运行记录 `16` 个质量样本、通过 `14`，两处失败 `plant-001`、`plant-002` 均为评分短语误判，不是回答内容错误。清空会话已在生产用临时账号完成端到端验证：先记住唯一标记，清空后再提问回答“不知道”，旧标记不再出现，旧对话与旧向量均已从 MySQL / SQLite 删除，公共知识库不受影响。评测报告见 `TEST/eval/results/baseline-20261007-182544.md` 和 `TEST/eval/results/baseline-20261007-183033.md`。

阶段 2.1 已完成 RAG 接线并随提交 `fd38c5d` 部署生产：`/api/ai/chat/stream` 现在按真实 `userId + conversationId` 检索公共知识库与当前会话历史，并复用业务提示词、RAG、摘要合并后的唯一 system 消息；`/api/care/qa` 的 `chatWithMemory` 也复用同一 `RagContextService` 构建器。检索结果按“公共知识库信息”优先、“相关历史对话”其次格式化，检索失败或空查询会降级为空上下文，不阻断回答；`/api/ai/chat` 与 `/api/ai/chat-with-tools` 继续保持不读写持久化记忆、不执行 RAG 的兼容契约。

阶段 2.2 已完成受控只读召回观测并随提交 `fd38c5d` 部署生产：新增 `GET /api/internal/rag/retrievals/{traceId}` 和 `GET /api/internal/rag/retrievals?conversationId=...&limit=20` 两个只读接口，返回检索范围、`topK`、相似度阈值、命中数、耗时、时间和命中文档的 `documentId` / `sourceId` / 相似度 / 来源；不返回查询明文、查询哈希、文档正文或用户、会话标识。接口默认关闭（`APP_RAG_OBSERVABILITY_ENABLED=false`），必须已登录且命中 `APP_RAG_OBSERVABILITY_ALLOWED_USERS` 白名单才可访问；关闭、未登录、越权、未找到和成功访问都会写入访问审计，审计写入失败不阻断主链路。会话查询默认 20 条、上限 100 条。

阶段 2.3 的数据链路已随提交 `1d12cb9` 部署生产，并于 2026-10-13 在生产闭环：知识导入使用稳定、可追踪的 `sourceId`，支持 `dryRun` 和按来源整体替换；评测客户端可读取受控召回明细并计算 `sourceRecall`；流式检索增加受控 `rag-trace` 事件。生产公共知识库已导入 20 篇真实知识文档共 22 个向量块并删除测试种子 `post_1`、`post_2`，正式题库 `expectedSourceIds` 已映射到真实来源，同一份 40 条题库复测得到质量通过率 `98.08%`（51/52）与 `Recall@K = 65.38%`（39 样本）。执行、验收与遗留明细见 [阶段 2.3 执行方案](落地文档/阶段2.3执行方案-2026-10-11.md)。

2026-10-17 已把召回改造 `a87a616` 部署生产并重跑同一份 40 条题库：生产 `Recall@K` 升至 `0.9615`（39 样本），六个零召回样本全部恢复命中；质量通过率 `90.38%`（47/52），5 条失败逐条复核均为禁用短语假阳性，不是安全回归。生产复测明细见 `TEST/README.md` 的「RAG 召回改造复测（2026-10-17，生产）」。本次生产口径已基于两篇改稿后重新导入的知识库，2026-10-13 那轮「改稿前口径」的问题随之消除。

同日后续部署「回答来源列表」（提交 `a6fe42f`）：知识导入时抽取每篇首行 H1 写入 `metadata.title`；检索后只保留公共知识块，按 `sourceId` 去重并用标题回退链（`title → fileName → sourceId`）生成来源列表。流式入口在 `includeSources=true` 时于首 token 前发送 SSE `rag-sources`，护理入口在 JSON 响应中返回 `sources`，前端在回答下方展示「参考来源」。生产 20 篇知识已重新导入补齐标题，22 个向量块的 `document_id` 与向量指纹与导入前完全一致。

2026-10-17 完成引用追溯第二阶段并部署生产（JAR sha256 `f47ea735…`）：

- 上下文按来源级别编号（同一 `sourceId` 的多个块复用同一 `[n]`），模型在依据来源的句子末尾标注 `[n]`；旧客户端不传 `includeCitations` 时保持原格式和原回答。
- `chat.html` / `care.html` 将 `[n]` 渲染为可点击角标，点击滚动并高亮下方来源；非法编号保持普通文本，全程使用 `textContent`，不引入 HTML 注入面。
- `messages` 新增可空 `sources_json`，只写 assistant 行，包含 `traceId` 与来源快照；历史消息中的引用标记在进 Prompt、摘要和对话向量前剥离，避免跨轮编号污染。
- 新增 `GET /api/ai/chat/history`（Session 会话、只返回 user/assistant、支持 `limit`/`beforeId`），chat 页刷新后可回放历史来源；care 页本期只加内联角标。
- 评测客户端采集 SSE `rag-sources` 并计算引用覆盖率/精确率；引用指标不参与 `passed`，事实/禁用/拒答匹配前剥离 `[n]`。
- 生产 40 题复测（`TEST/eval/results/baseline-20261017-142210.md`）：质量通过率 `90.38%`（47/52），关键事实覆盖率 `0.9519`，`Recall@K` 与引用覆盖率 `0.9615`（39 样本），引用精确率 `0.9231`，无效引用标记 `0`，禁用结论命中 `0`，基础设施失败 `0`。5 条失败逐条复核均为短语评分误伤（如「立即带去就医」未逐字命中「立即就医」），不是内容或安全边界回归。
- 生产收尾已删除临时评测账号及其 85 个会话 / 184 条消息 / 16 条工具日志 / 92 条对话向量，还原观测配置并重启；审计日志按惯例保留。

阶段 3.1「消息和摘要生命周期」已完成代码与本地端到端验证，代码默认关闭，生产已于 2026-10-17 开启并完成观察收口：

- 新增 `messages_archive`（归档保留 180 天）与 `conversation_summaries`（摘要正文、`covered_until_id` 水位线、version、失败状态和退避时间）；`messages` 补 `(conversation_id, id)` 索引。
- 摘要成功后在同一 MySQL 事务中归档已覆盖消息、删除主表旧消息、更新摘要水位线，并保留一条 `【对话摘要】` system 镜像行兼容旧链路；摘要输入包含旧摘要，避免删除旧消息后丢事实。
- 摘要失败落库并指数退避；定时任务处理过期租约、失败重试和丢失事件对账。
- 历史接口合并 `messages` + `messages_archive`，归档后仍可翻到更早消息和 `sources_json` 来源；清空会话同时删除 active、archive、summary 三张表中的会话数据。
- 独立开关 `app.message-lifecycle.enabled`（默认 false），与已开启的 `app.data-governance.enabled` 完全隔离；归档清理 cron 03:40、分批限量。
- 本地验证：两轮对话后摘要覆盖首轮、首轮进入 archive、主表只剩摘要镜像行+最近窗口、历史跨表翻页连续、清空后三张表与向量均为空；全量测试 `186/186` 通过。
- 2026-10-17 15:36 已在生产开启 `APP_MESSAGE_LIFECYCLE_ENABLED=true`（JAR sha256 `b46fe6e2…`，备份 `/opt/ilink/backups/20261017-153053-message-lifecycle/`）：启动时迁移 2 条旧摘要；临时账号 6 轮冒烟后首轮 2 条进入 archive、主表剩 10 条 user/assistant + 摘要镜像、历史跨表翻页正常、清空后三张表与向量均为 0；临时账号及其会话/消息/会话向量已删除，`FAILED=0`。归档清理 cron 03:40，24–48 小时观察中。
- 观察期间发现定时任务在 15:50–16:30 每 10 分钟抛 `TransactionRequiredException`：`retrySummaries`/`cleanupArchive` 直接调用 `@Modifying` repository，没有事务。已在 `8b9ecb14…` 修复：过期租约通过事务性的 `SummaryStateStore` 释放，`deleteExpired` 每批独立事务；对账查询同时排除 `user_id` 为空的旧会话。16:50 起的调度 tick 无异常、无 legacy 候选。

阶段 3.3「Embedding 与检索性能」的批量改造已完成并部署生产：

- `EmbeddingService` 支持真正批量：一次请求提交多个 input，按响应 `index` 还原顺序；整批失败二分拆批、最终逐条回退；429/5xx 指数退避重试。
- 新增 `dashscope.embedding.batch-enabled/batch-size/max-attempts/retry-backoff-ms/timeout-seconds` 配置，默认批量 10 条、3 次重试、30s 超时，并复用带超时的共享 HTTP 客户端。
- `VectorStoreService.replaceDocument` 改为**事务外批量算 embedding**，短事务只做删除/插入/索引重载；embedding 失败时旧向量不变。
- 本地真实 API 冒烟：4 个 chunk 一次批量请求（`inputs=4, batches=1`，约 1.3s），4 个向量成功入库并可删除；单条 `embed` 与批量结果一致。
- 全量测试 `194/194` 通过。暂不替换向量存储；线性扫描继续作为对照，等基线达到阈值再评估 HNSW/向量扩展。
- 2026-10-17 16:47 已部署生产（JAR sha256 `8b9ecb14…`，与阶段 3.1 定时任务修复一起发布）；不涉及数据迁移，已有知识向量不动，之后的导入和社区帖子走批量路径。

阶段 3.4「检索质量增强」的重排与上下文压缩已完成代码与本地验证；2026-10-23 曾文档收口为暂不启用，后续重排于 2026-11-08 全量启用，上下文压缩保持默认关闭：

- 重排：DashScope `gte-rerank-v2`（复用 embedding key）。公共知识候选池默认 20 条，重排后取 `topK=5`；对话记忆不送外部 API，单独预留最多 2 条。800ms 超时 + 有界线程池，超时/异常/非法响应/缺 key 一律回退到原余弦顺序，绝不阻断回答。
- 重排开关：`CHAT_VECTORSTORE_RERANK_ENABLED`（默认 false）、`CHAT_VECTORSTORE_RERANK_CANARY_USERS`（逗号分隔，空名单 = 开启后全量）；2026-10-31 完成本地 canary（`Hit@1 0.8974 → 0.9744`）与生产单用户 canary，2026-11-08 经 12 题生产冒烟（`14/16`、异常回退 `0`）后清空 canary 名单全量启用。
- 上下文压缩：`extractive_v1` 确定性抽取，只压公共知识块；首句、含数字/时间/剂量/单位的句子、含安全提示的句子强制保留，每块预算 360 字（低于 420 字不压）；输出是原文句子的精确子序列，预算超限或异常一律回退原文。`CHAT_RAG_COMPRESSION_ENABLED` 默认 false，独立 canary。
- 埋点：检索日志新增可空 `stats_json` 与每条结果的 `rank`/`cosineRank`/`rerankScore`；受控观测接口和新增 SSE `rag-stats`（仅当请求带 `includeTraceStats=true`）暴露服务端配置快照、重排/压缩状态与耗时，不包含 query、正文或用户标识。
- 评测：新增 `Hit@1` / `MRR@K` / `nDCG@K`、压缩率与保护事实保留率；`AI_EVAL_RECALL_FLOOR`、`AI_EVAL_NDCG_FLOOR`、`AI_EVAL_MRR_FLOOR`、`AI_EVAL_COMPRESSION_PRESERVATION_FLOOR` 默认 0（不启用），启用后无样本即失败。
- 本地验证：主工程 `225/225`、TEST 默认模式 `22` 项（2 项按设计跳过）通过。生产未部署、未执行 canary；离线排名基线（`baseline-20261017-142210.jsonl`，39 加权样本）为 `Hit@1 = 0.8974`、`MRR@5 = 0.9487`、`nDCG@5 = 0.9360`，支持继续关闭。
- 决策与复核：2026-10-18 决策保持关闭，2026-10-23 完成文档收口；线上 `MRR` / `nDCG` 明显下降、用户反馈排序问题、知识库来源数远超 20 或上下文/Token 成本成为瓶颈时重新评估。详见 [阶段 3.4 收口记录](落地文档/阶段3.4收口记录-2026-10-23.md)。

生产已随提交 `1d12cb9` 部署阶段 3.2 向量数据治理代码：历史重复对话向量清理、对话向量与审计日志保留周期、知识和帖子删除时的一致性清理、历史孤儿公共向量扫描，以及对应的自动化测试。自动治理于 2026-10-10 15:03:59 开启，2026-10-11 首次执行 `03:30 / 04:00 / 04:15 / 04:30` 四个任务。`04:00` 重复对话向量清理删除 `76` 行，另外三个任务按设计执行无操作；治理后对话向量为 `126`、重复向量为 `0`、公共向量保持 `2`，`post_1`、`post_2` 来源映射不变。治理后门禁 `21/21 PASS`，服务、监听、三个 HTTP 入口、SQLite 完整性和唯一索引均正常。无凭据功能回归通过；认证、写入、清空、登出和 RAG 观测回归因未配置专用测试账号明确跳过。当前回滚包完整，无 `CRITICAL`，只读 SQLite 恢复演练通过。启动本机 MySQL 后完整重跑 `97/97` 通过，其中包含此前 6 项未完成验证的真实 MySQL 集成测试。生产发布、验证和回滚步骤见 [阶段 3.2 生产发布与回滚清单](落地文档/阶段3.2生产发布与回滚清单-2026-10-10.md)，首次治理验收见 [阶段 3.2 首次治理验收单](落地文档/阶段3.2首次治理验收单-2026-10-11.md)，备份保留与恢复规则见 [备份保留与恢复策略](落地文档/备份保留与恢复策略.md)。

入口记忆真值表：

| Web 入口 | 当前定位 | 记忆行为 |
| --- | --- | --- |
| `/api/ai/chat/stream` | 正式流式对话 | 读取 MySQL 历史与摘要，按用户和会话执行 RAG；完整流结束后保存消息，并通过消息保存事件异步写入对话向量 |
| `/api/care/qa` | 正式护理问答 | 读取 MySQL 历史与摘要，执行 RAG；保存消息并异步写入对话向量 |
| `/api/ai/chat` | 单轮兼容入口 | 不读取历史 / 摘要，不执行 RAG，不保存消息或对话向量 |
| `/api/ai/chat-with-tools` | 单轮工具兼容入口 | 不读取历史 / 摘要，不执行 RAG，不保存消息或对话向量 |

正式环境已通过阿里云服务器上的 Nginx 提供 HTTPS 入口，应用仅监听 `127.0.0.1:8080`，公网 `8080` 已关闭。ICP 备案号为 `苏ICP备2026075056号-1`，公安联网备案号为 `苏公网安备32062102001471号`。阶段 0.1 至 0.5 与阶段 1 已随提交 `f6172a8` 部署到生产，部署前保留 `/opt/ilink/backups/20261007-165214/` 和 `/opt/ilink/backups/20261007-173151-clear-fix/` 备份，阶段 1 收尾另建 `/opt/ilink/backups/20261007-190953-stage1-cleanup/`（MySQL dump + 一致性 SQLite 副本）。阶段 2.1 与 2.2 已于 2026-10-09 随提交 `fd38c5d` 部署生产，部署前备份位于 `/opt/ilink/backups/20261009-202225-stage2-rag-deploy/`。阶段 2.3 数据链路和阶段 3.2 向量数据治理代码已于 2026-10-10 随提交 `1d12cb9` 部署生产，发布前备份位于 `/opt/ilink/backups/20261010-141347-stage3-2`；自动治理于 2026-10-10 15:03:59 开启，首次治理已于 2026-10-11 通过验收。评测用临时账号（`codexsmoke%`、`codexeval%`、`codexclear%`、`codexrag%`）及其对话、消息、工具日志和对话向量已在 2026-10-07 清理。2026-10-13 阶段 2.3 生产评测期间另建的账号 `codexeval_stage23` 及其 58 个会话、128 条消息、10 条工具日志和 64 条对话向量，已在评测结束后一并删除，生产用户数回到 `43`；公共知识向量 `post_1`、`post_2` 已随阶段 2.3 删除，改为 20 个真实 `sourceId` 对应的 22 个向量块。历史 `user_id = NULL` 的旧会话仍保持不可读写，归属处置留待数据治理阶段。后续仍需完成外部服务密钥轮换、全局限流、监控、自动每日备份，以及为无操作治理任务补充逐任务日志。

---

## 项目定位

针对宠物主人和植物养护人群的常见痛点——**不会养、不懂病、容易忘、找不到服务**，Sekai PetPlant 把以下能力收敛到一个 AI 助手里：

- 不会养 → 对话即顾问：AI 回答宠物喂养、植物浇水施肥、季节护理等专业问题；
- 不懂病 → 拍照即诊断：上传照片识别植物病虫害、宠物皮肤病，并给出处置建议；
- 容易忘 → 定时即提醒：浇水、疫苗、喂药等护理提醒，到期通过浏览器 WebPush 推送；
- 找不到服务 → 一问即导航：查询附近宠物医院 / 植物医院 / 园艺店，结果附高德导航链接；
- 想记录 → 一键建档：宠物 / 植物成长档案、护理记录、用药与疫苗台账。

---

## 核心功能

### 1. AI Agent 智能助手（核心亮点）

当前 Web 端以 Spring AI 工具调用和流式对话为核心：

- **正式流式对话**：`/api/ai/chat/stream` 以 SSE 打字机效果返回，读取持久化会话历史与摘要，完整流结束后保存消息并异步写入对话向量；
- **护理问答**：`/api/care/qa` 使用同一套持久化记忆契约，并额外执行 RAG 检索；
- **Spring AI 工具对话（`ToolCallingService`）**：24 个 `@Tool` 注册为模型可用函数，支持多工具顺序调用（如“查杭州天气 → 生成西湖风景图”），工具执行结果自动回填当前请求上下文；对应 HTTP 入口是单轮兼容模式，不自动进入持久化多轮记忆；
- **旧自研 Agent 引擎（`AgentService`）与路由（`MessageRouter`）**：已在阶段 6.1 删除，Web 端只保留 Spring AI 工具调用链路；
- **语音输入**：聊天页麦克风录音 → ffmpeg 转 WAV → DashScope ASR 语音识别成文字；
- **多模态工具**：图片分析、图片生成 / 编辑、文档解析、语音合成，工具结果（图片 / 音频）直接渲染在聊天流中。

### 2. 工具调用体系（Agent 的“手”）

工具以 Spring AI `@Tool` 为唯一对外口径，`BaseTool` 实现作为内部实现层：

| 体系 | 数量 | 说明 |
| --- | --- | --- |
| Spring AI `@Tool` 方法 | 24 | 23 个定义在 `SpringAiTools`，1 个定义在 `WeatherService`；覆盖天气、图像、护理健康、搜索、语音等能力；注册表重名会启动失败，并有契约测试守住数量 |
| `BaseTool` 实现 | 7 | 天气、文件分析、图像分析 / 编辑 / 生成、TTS、网页搜索；由 `SpringAiTools` 内部调用，不单独暴露给模型 |

24 个 `@Tool` 按功能分为 **8 组**，系统会自动生成“分组默认系统提示词”帮助模型更快选中正确工具：

| 分组 | 代表工具 |
| --- | --- |
| 实时天气 | `getWeather` `queryWeather` `weatherAlert` |
| 图像多模态 | `analyzeImage` `generateImage` `editImage` `compareImages` |
| 文档 / 文件分析 | `analyzeFile` |
| 语音合成 | `synthesizeSpeech` |
| 联网搜索 | `webSearch` `professionalSearch` |
| 附近服务 | `searchNearbyService` |
| 时间查询 | `getCurrentTime` |
| 护理 / 健康管理 | `diagnoseDisease` `triageSymptoms` `queryPetCare` `queryPlantSafety` `queryFoodSafety` `saveMedication` `checkMedication` `generateCarePlan` `createCareReminder` `completeCareReminder` `listCareReminders` |

每次工具调用都会记录 trace（工具名、参数摘要、耗时、结果状态），并落库到 `tool_call_logs`，供数据观测面板统计。

### 3. 记忆与 RAG

- **对话记忆**：会话与消息持久化到 MySQL，采用“窗口截断 + 超阈值自动语义摘要”控制上下文成本，避免长对话丢失关键信息；
- **文档知识库（RAG）**：知识库后台（`/kb`）上传 `txt`、`md`、`json`、`csv`、`log`、`pdf`、`docx` → 自动分块 → Embedding 向量化 → 存入 SQLite 向量库 → 对话时按相似度检索 Top-K 片段注入提示词，让 AI 基于私有资料回答；
- **用户 / 会话隔离**：MySQL 对话记忆同时校验 `userId` 和 `conversationId`；无法确认归属的历史 NULL 会话默认不可读写，公共知识库按 `sourceId` 对所有用户可见，未携带用户身份时只能读取公共知识库；
- **检索审计**：每次向量检索记录查询哈希、范围、阈值、命中数、耗时和命中文档标识 / 相似度，不落明文查询和正文，审计失败不影响回答；
- **多级召回**：正式护理问答支持“对话历史 → 向量检索 → 工具实时结果”的多级信息融合；单轮工具兼容入口不自动读写持久化历史和对话向量。

### 4. 智能护理中心

- 宠物 / 植物档案：`/api/care/targets/PLANT` 与 `/api/care/targets/PET` 建档、编辑、删除；`/api/pet/recognize`、`/api/plant/recognize` 负责照片识别，`/api/pet/list`、`/api/plant/list` 返回列表；
- 护理记录：`/api/care/records` 记录浇水、喂药、疫苗等操作；
- 护理提醒：`/reminders` 增删提醒，到期由定时任务通过 WebPush 推送到浏览器（支持每日 / 每周 / 每月重复）；
- AI 识图诊断：护理页通过 `/api/care/identify` 完成植物病虫害与宠物皮肤病识别；旧的 `/api/disease/diagnose`、`/api/disease/history` 接口仍保留，但独立诊断页已在阶段 5.1 下线，前端不再调用；
- 护理问答：`/api/care/qa` 基于专业知识库回答喂养、毒性、疾病等养护问题，并支持多轮追问。

### 5. 知识库后台

`/kb` 页面提供上传文档、查看知识条目、按来源删除等管理能力，是 RAG 的资料入口。

### 6. 媒体素材管理

- AI 生成的图片 / TTS 音频 / 上传分析图按用户归档到 `media_assets`；
- 图片中心独立页面已在阶段 5.1 下线，`/gallery` 路由不存在；`GET /api/gallery/list` 仍供护理页“我的素材”使用；
- 图片 / 音频文件存放在 `uploads/` 目录，通过 `/uploads/**` 提供访问（需登录鉴权）。

### 7. 业务功能模块

- **商城 / 库存**：页面已在阶段 5.1 下线，`/api/shop/**` 与 `/api/inventory/**` 接口保留；阶段 6 评估后未删除，后续单独清理；
- **社区**：`/community` 发帖、评论、点赞、标签筛选；
- **每日简报**：提醒页通过 `POST /api/briefing/generate` 按需生成养护简报（简报页已并入护理提醒）；每天 08:00 的定时生成与 WebPush 推送由 `app.briefing.scheduled-enabled` 控制，默认关闭以控制大模型费用；
- **数据观测**：`/stats` 展示平台概览、工具调用排行与调用趋势（数据来自 `tool_call_logs`）。

### 8. 账号与安全

- 注册 / 登录 / 登出（Session）；
- `WebAuthInterceptor` 统一鉴权：`/api/**`、`/uploads/**` 需登录，未登录返回 401；
- Session Cookie 开启 `HttpOnly`、`SameSite=Lax`，生产可通过环境变量开启 `Secure`；
- 登录失败按 IP + 用户名限流，注册字段做格式与长度校验；
- CORS 使用显式来源白名单，非安全 API 请求校验 `Origin` / `Referer`；
- 上传入口统一做大小、扩展名和文件内容校验，图片使用服务端 UUID 文件名；
- 业务数据按 `user_id` 归属隔离，档案、记录、提醒、图片均校验归属；
- 敏感词过滤（`SensitiveWordFilter`）防止不合规内容入库。

---

## 技术架构

```mermaid
flowchart TB
    subgraph Client["用户渠道"]
        Web["浏览器 Web 端"]
    end

    subgraph Access["接入层"]
        REST["REST Controllers<br/>/api/ai /care /community…"]
        Page["PageController / 静态页面"]
    end

    subgraph Biz["业务应用层"]
        Care["智能护理 / 档案 / 提醒 / 诊断"]
        Community["社区"]
        Brief["简报 / 推送 / 账号"]
    end

    subgraph AI["AI 核心能力层"]
        Engine["Web 对话 / 护理问答<br/>Spring AI Tool Calling / SSE"]
        Tools["Spring AI @Tool ×24<br/>BaseTool 实现 ×7"]
        Memory["记忆与 RAG"]
    end

    subgraph Ext["外部服务"]
        LLM["DeepSeek V4-Pro"]
        Dash["阿里云百炼<br/>Embedding / qwen-vl / qwen-image / ASR"]
        TTS["讯飞 TTS"]
        Map["高德 / 心知天气 / 百度"]
        Push["WebPush"]
    end

    subgraph Infra["基础设施"]
        MySQL["MySQL ilink_chat"]
        SQLite["SQLite 向量库"]
        Upload["uploads 文件存储"]
    end

    Web --> REST
    Web --> Page
    REST --> Biz
    Biz --> AI
    Engine --> Memory
    Engine --> Tools
    AI --> Ext
    Biz --> Infra
    AI --> Infra
```

关键设计原则：

- **业务与 AI 解耦**：业务模块不直接依赖具体大模型厂商，通过对话服务与工具层间接调用；
- **工具即能力**：新增一个 `@Tool` 方法即可让 AI 获得新能力，无需改动对话主链路；
- **记忆分源存储**：会话记忆在 MySQL，向量知识在 SQLite，各自职责单一；
- **自动建表**：JPA `ddl-auto=update` + 启动期自定义建表脚本，无需手工维护 SQL；
- **可观测**：工具调用日志落库，统计面板可直接反映 AI 实际“干活”情况。

---

## 项目结构

```text
src/main/java/com/example/demo/
├── agent/tools/        # BaseTool 工具实现（旧 AgentService 已删除）
├── ai/                 # Web AI 对话层：Controller、流式 SSE、工具注册与 23 个 @Tool（另有 WeatherService 1 个，共 24 个）
├── chat/               # 对话记忆、摘要生命周期、RAG 向量库与重排
├── kb/                 # 知识库后台：上传、分块、向量化、检索
├── aicare/             # 宠物 / 植物识别与列表（/api/pet、/api/plant）；档案 CRUD 在 care/targets
├── care/               # 护理记录、识图诊断、护理问答、提醒服务
├── disease/            # 病虫害识别服务（页面已下线，接口保留）
├── gallery/            # 媒体资产（无独立页面，接口供护理页素材使用）
├── imagegen/           # 阿里云图像生成
├── vision/             # 阿里云视觉分析
├── asr/                # 阿里云语音识别（录音转文字）
├── tts/                # 讯飞语音合成
├── community/          # 社区：帖子、评论、点赞
├── push/               # WebPush 浏览器推送
├── briefing/           # 每日简报生成（已并入提醒页）
├── ebusiness/          # 商城接口（页面已下线，接口保留）
├── inventory/          # 库存接口（页面已下线，接口保留）
├── stats/              # 数据观测：工具调用日志与统计接口
├── audit/              # 操作审计
├── auth/               # 注册 / 登录 / 会话
├── monitor/            # Actuator 指标与健康指示器
├── weather/            # 心知天气接入
├── service/            # 高德地图、搜索等外部服务封装
├── config/ core/       # 拦截器、安全头、traceId、文件服务等基础设施
├── utils/              # 通用工具
└── web/                # 页面路由（PageController）
```

前端为纯静态页面（无构建链），位于：

```text
src/main/resources/static/
├── index.html           # 登录前落地页
├── login.html register.html   # 登录 / 注册
├── home.html            # 概览（行动优先）
├── chat.html            # AI 对话（SSE / 工具模式 / 语音输入）
├── care.html            # 护理助手（档案、记录、素材）
├── reminders.html       # 护理提醒（含今日简报）
├── community.html       # 社区
├── kb.html              # 知识库
├── stats.html           # 数据概览
├── css/                 # 共享壳 ui.css / pages.css、社区页 community.css
├── js/                  # shell.js / guard.js / common.js / push.js / service-worker.js
└── error/404.html
```

前端约定：登录后页面统一按 `shell.js → guard.js → common.js → 页面内联脚本` 加载；页面内联脚本保持全局函数，兼容现有 `onclick`。鉴权、JSON 请求、Toast、按钮 loading 和 HTML 转义优先使用 `common.js` 暴露的 `UI.*`（`UI.me` / `UI.apiJson` / `UI.apiFetch` / `UI.toast` / `UI.setBusy` / `UI.escapeHtml`），旧全局函数保留为兼容别名。Service Worker 脚本仍为 `/js/service-worker.js`，通过 `Service-Worker-Allowed: /` 把 scope 扩大到根路径；静态资源版本号统一使用 `?v=20261110a`。

---

## 技术栈

| 分类 | 选型 |
| --- | --- |
| 语言 / 框架 | Java 21 · Spring Boot 4.1.2 · Spring MVC · Spring AI 2.0.2 |
| 数据层 | MySQL 8（业务数据 `ilink_chat`）· SQLite（RAG 向量库）· Spring Data JPA + JDBC |
| 大模型 | DeepSeek V4-Pro（对话）· 阿里云百炼：Embedding、qwen-vl 视觉、qwen-image 图像生成、ASR 语音识别 |
| 外部服务 | 讯飞 TTS · 高德地图 · 心知天气 · 百度搜索 · WebPush 浏览器推送 |
| 构建部署 | Maven · GitHub Actions（push main 自动构建校验）· 阿里云 + systemd |

---

## API 概览

所有 `/api/**` 与 `/uploads/**` 除登录 / 注册外均需登录会话。

| 模块 | 端点 | 说明 |
| --- | --- | --- |
| 账号 | `/api/auth/register` `/login` `/logout` `/me` | 注册、登录、登出、当前用户 |
| AI 对话 | `/api/ai/chat` `/api/ai/chat/stream` | `/api/ai/chat` 为单轮兼容入口；`/api/ai/chat/stream` 为正式 SSE 流式多轮对话 |
| AI 工具模式 | `/api/ai/chat-with-tools` | 单轮工具兼容入口（可选 systemPrompt / allowedTools），不写持久化对话记忆 |
| 工具清单 | `/api/ai/tools/registered` | 查看已注册工具 |
| AI 护理流程 | `/api/ai/care/workflow` `/triage` `/reminder…` `/records…` `/plan/generate` | 护理工作流 / 分诊 / 提醒 / 用药记录 / 护理计划 |
| 语音识别 | `POST /api/asr/transcribe` | 上传录音转文字 |
| 宠物 / 植物识别 | `/api/pet/recognize` `/api/pet/list` `/api/plant/recognize` `/api/plant/list` | 照片识别与列表；档案增删改查统一走 `/api/care/targets/{type}` |
| 护理 | `/api/care/identify` `/targets/**` `/records/**` `/qa` | 识图、档案记录、护理问答 |
| 识病诊断 | `/api/disease/diagnose` `/history` | 接口保留，无独立页面（阶段 5.1 已下线诊断页，前端不再调用） |
| 知识库 | `POST /api/kb/upload` `GET /api/kb/list` `DELETE /api/kb/{sourceId}` | 上传、列表、删除知识条目 |
| 文件 | `/api/file/process` `/api/file/qa` | 文件解析与基于文件问答 |
| 图片中心 | `/api/gallery/list` `/api/gallery/{id}` | 护理页素材列表 / 删除（无独立页面） |
| 推送 | `/api/push/subscribe` `/unsubscribe` `/test` | WebPush 订阅管理 |
| 商城 | `/api/shop/**` `/api/shop/category/**` | 商品与分类（页面已下线，接口保留） |
| 库存 | `/api/inventory/**` | 库存条目、出入库、预警（页面已下线，接口保留） |
| 社区 | `/api/community/posts…` `/tags` | 帖子、评论、点赞 |
| 简报 | `/api/briefing/generate` | 简报生成（已并入提醒页） |
| 数据观测 | `/api/stats/overview` `/tool-ranking` `/trend` | 平台概览、工具排行、调用趋势 |

管理端口 `127.0.0.1:8081` 提供 `/actuator/health`、`/actuator/metrics`，只绑本机、不经 Nginx 暴露；每个响应带 `X-Trace-Id`，日志行带同名 `traceId`。

---

## 快速开始（本地开发）

### 环境要求

- JDK 21
- Maven 3.9+（项目同时提供 Maven Wrapper）
- MySQL 8.x
- ffmpeg（可选，语音输入转码需要）

### 1. 初始化数据库

```sql
CREATE DATABASE ilink_chat DEFAULT CHARACTER SET utf8mb4;
```

应用首次启动会自动执行建表 / 升级（JPA `ddl-auto=update` + 内置 SQL 初始化器），无需手工建表。

### 2. 配置密钥（不要提交）

仓库内 `application.properties` 中的密钥使用环境变量占位。本地开发建议在项目根目录新建 `application-local.properties`（已 gitignore）：

```properties
spring.datasource.password=你的MySQL密码
dashscope.api-key=sk-xxx            # 对话模型（DeepSeek V4-Pro 走百炼兼容接口）
dashscope.embedding.api-key=sk-xxx  # Embedding / 视觉 / 生图
xunfei.tts.app-id=xxx
xunfei.tts.api-key=xxx
xunfei.tts.api-secret=xxx
weather.api.api-key=xxx             # 心知天气
amap.api-key=xxx                    # 高德地图
baidu.search.api-key=xxx
webpush.vapid.public-key=xxx
webpush.vapid.private-key=xxx
```

也可以在环境中注入同名环境变量（配置项名见下表），无需本地文件。

### 3. 启动

```bash
./mvnw spring-boot:run
# 或打包后运行
mvn -B -DskipTests package
java -jar target/demo-0.0.1-SNAPSHOT.jar
```

访问 <http://localhost:8080>，注册账号后即可使用全部功能。

### 4. 关键配置项

| 配置项 | 用途 |
| --- | --- |
| `spring.datasource.url` | MySQL 连接串（默认 `localhost:3306/ilink_chat`） |
| `dashscope.*` | 大模型对话 / Embedding / 视觉 / 图像 / ASR 的密钥与模型；`dashscope.model` 为主对话模型，`dashscope.lite-model`（默认 `deepseek-flash`）用于每日简报、对话摘要等低价值后台任务 |
| `chat.memory.*` | 对话记忆窗口、摘要阈值 |
| `chat.vectorstore.*` | RAG 检索开关、Top-K、相似度阈值 |
| `weather.api.*` | 心知天气 |
| `amap.*` | 高德地图 |
| `xunfei.tts.*` | 讯飞语音合成 |
| `baidu.search.*` | 百度搜索 |
| `webpush.vapid.*` | 浏览器推送密钥对 |
| `spring.ai.openai.*` | Spring AI OpenAI 兼容通道（基址指向百炼 / DeepSeek） |
| `app.briefing.scheduled-enabled` | 每天 08:00 定时生成简报（调用对话大模型），默认 false；按需生成接口不受影响 |
| `app.message-lifecycle.enabled` | 消息归档 / 摘要 / 清理总开关，默认 false |
| `app.message-lifecycle.summary-retry-enabled` | 摘要失败重试定时任务（调用对话大模型），默认 false；归档清理不受此开关影响 |
| `app.data-governance.enabled` | 向量数据治理定时任务，默认 false |
| `chat.vectorstore.rerank.enabled` `chat.rag.compression.enabled` | RAG 重排 / 上下文压缩，默认 false；生产已全量启用重排，压缩保持关闭 |
| `app.rag-observability.enabled` `app.rag-observability.allowed-users` | 受控只读召回明细接口开关与用户白名单，默认关闭 |

---

## 打包与部署

### GitHub Actions CI

仓库已配置 `.github/workflows/build.yml`，每次 push 到 `main` 自动执行 Maven 打包校验，保证提交可构建。

### 生产部署（Nginx + systemd）

生产入口：

- `https://sekaipetplant.com`
- `https://www.sekaipetplant.com`
- Nginx 反向代理到 `http://127.0.0.1:8080`
- systemd 服务：`ilink.service`
- 构建产物：`/opt/ilink/demo-0.0.1-SNAPSHOT.jar`
- 生产环境变量：`/etc/systemd/system/ilink.service.d/production.conf`
- Nginx 站点配置：`/etc/nginx/sites-enabled/sekaipetplant.com`

本地打包并上传新版本，覆盖前会保留旧 JAR：

```powershell
mvn -B clean package -DskipTests
scp .\target\demo-0.0.1-SNAPSHOT.jar admin@101.37.254.73:/opt/ilink/demo-0.0.1-SNAPSHOT.jar.new
```

登录服务器后备份、替换并重启：

```bash
cd /opt/ilink
cp demo-0.0.1-SNAPSHOT.jar demo-0.0.1-SNAPSHOT.jar.bak-$(date +%Y%m%d-%H%M%S)
mv demo-0.0.1-SNAPSHOT.jar.new demo-0.0.1-SNAPSHOT.jar
chown admin:admin demo-0.0.1-SNAPSHOT.jar
sudo systemctl restart ilink
sleep 60
```

生产环境变量至少包含：

```properties
APP_CORS_ALLOWED_ORIGINS=https://sekaipetplant.com,https://www.sekaipetplant.com
SESSION_COOKIE_SECURE=true
SERVER_ADDRESS=127.0.0.1
APP_DATA_GOVERNANCE_ENABLED=true
```

密钥文件位于 `/opt/ilink/application-local.properties`，以 `spring.config.import` 方式加载，不随 JAR 提交。

部署后验证：

```bash
systemctl is-active ilink
ss -ltnp | grep ':8080'
curl -I http://127.0.0.1:8080/
curl -I https://sekaipetplant.com
curl -I https://www.sekaipetplant.com
sudo nginx -t
tail -n 30 /opt/ilink/app.log
```

证书由 Certbot 自动续期。域名相关运维详见 [域名上线完成记录](落地文档/域名上线准备评估.md)。

---

## 设计文档

更完整的架构图、Agent 设计、记忆与 RAG 原理、鉴权设计、Java 学习指南见 `落地文档/` 目录：

- [项目框架总览（2026-11-03，含总体分层图与 AI 链路图）](落地文档/项目框架总览-2026-11-03.md)
- [记忆与上下文模块（2026-11-03，含写入/读取/摘要生命周期图）](落地文档/记忆上下文模块-2026-11-03.md)
- [项目介绍与记忆 RAG 系统设计](落地文档/项目介绍与记忆RAG系统设计.md)
- [Agent 核心能力设计介绍](落地文档/Agent核心能力设计介绍.md)
- [Agent 执行引擎核心机制](落地文档/Agent执行引擎核心机制.png)
- [Agent 工具调用体系](落地文档/Agent工具调用体系.md)
- [Web 端功能介绍](落地文档/Web端功能介绍.md)
- [鉴权与安全设计](落地文档/鉴权与安全设计.md)
- [安全风险与上线检查清单](落地文档/安全风险与上线检查清单.md)
- [域名上线完成记录](落地文档/域名上线准备评估.md)
- [架构图（六层解耦，历史版本）](落地文档/架构图-六层解耦.md)
- [Java 学习指南（基于本项目代码）](落地文档/Java学习指南-基于本项目代码.md)
- [阶段 3.4 收口记录（重排与上下文压缩，2026-10-23）](落地文档/阶段3.4收口记录-2026-10-23.md)
- [阶段 5 收口记录（UI 与范围收敛，2026-11-08）](落地文档/阶段5收口记录-2026-11-08.md)
- [阶段 5 遗留技术债收口（社区瘦身 / 公共前端层 / SW 作用域，2026-11-10）](落地文档/阶段5遗留技术债收口-2026-11-10.md)
- [阶段 7 质量与运营验证（2026-11-08）](落地文档/阶段7-质量与运营验证-2026-11-08.md)
- [阶段 7.1 质量复核（2026-11-15）](落地文档/阶段7.1质量复核-2026-11-15.md)

---

> 提示：本项目密钥（`application.properties`、`application-local.properties`、服务器本地配置）均为敏感文件，请勿提交或外传。
