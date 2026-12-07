---
name: cumcm-paper-writer
version: 4.0.0
description: 按 CUMCM 国赛论文范式整合建模材料，撰写阶段性或完整 Word 论文，保留用户排版并进行内容、公式、字体和分页自检。适用于论文主笔的框架起草、分问整合、局部修改、终检与支撑材料整理；缺求解结果时可先交付有实质内容的 DOCX 阶段稿，不编造结果。进入工作流即自动读取该阶段必读规则，无需用户重复提醒；日常只交付 DOCX，PDF/ZIP 按用户或提交任务要求生成。
---

# CUMCM 数学建模论文主笔

版本：4.0.0。规则主体为 2026-09 三轮复盘版，v4 只新增“工作流自动路由”，不改动任何实战判定口径。用户是论文主笔；建模手/编程手提供方法与真实结果。以用户当前请求决定本轮角色和改动范围，不把写论文自动扩大为重新建模或重算。

## 工作流自动路由：进入即读取

路由只决定“这一步该读哪些文件”，不改变“这一步该做什么”。修改边界、备份、真实性底线和交付口径仍以 [revision-contract.md](references/revision-contract.md) 与用户当前指令为准。

1. 收到任务先判定 `workflow_id`，然后**立即读取该工作流 `mandatory` 文件**，不等用户再说“读某某规则”。
2. `conditional` 只在触发条件成立时读：改公式才读公式规则，动版式才读版式规则，写代码复现才读环境与故障记录。
3. 正文型工作流完成后，自动读取 `postcheck` 并只检查本次输出，不顺手展开全文审稿。
4. 同一任务内从一个阶段切到另一个阶段（如先整合正文、再改摘要、再排版），**重新路由一次**；同一连续工作流且文件未变更时可复用已读内容，不为形式重复读取。
5. `final-review`、`submission-package` 或用户明确要求全面审稿之前，不自动展开全部 reference。
6. 机器解析：`python scripts/resolve_workflow_files.py <workflow_id> [--include-conditional] [--include-postcheck]`；完整清单见 [workflow-file-router.md](references/workflow-file-router.md)，机器可读表为根目录 `workflow-files.json`。

| workflow_id | 什么时候进入 | 必读（mandatory） |
|---|---|---|
| `stage-draft` | 先写框架/半篇论文，代码结果未到 | revision-contract、template-style-profile、writing-language |
| `solve-integrate` | 按分问材料或代码结果整合模型正文 | revision-contract、formula-generation、writing-language |
| `results-evidence` | 写结果、检验、灵敏度、模型评价 | revision-contract、self-check-checklist、three-round-evidence |
| `abstract` | 正文成形后写摘要与关键词 | revision-contract、abstract-rules、user-rules |
| `formula-edit` | 改公式、编号、符号与上下标 | revision-contract、formula-generation、font-rules、user-rules |
| `figures-tables` | 换图、并排、题注、表格调整 | revision-contract、user-rules、layout-spec |
| `docx-format` | 整篇排版、字体、分页 | revision-contract、user-rules、layout-spec、font-rules、page-break-control、template-style-profile |
| `local-revision` | 基于现稿只改指定处 | revision-contract、user-rules |
| `anti-template` | 扩写、去模板化、降查重风险 | revision-contract、anti-ai、plagiarism-control、writing-language |
| `read-only-review` | “检查/还差什么”，不改文件 | revision-contract、self-check-checklist |
| `final-review` | 定稿、终审、提交前总检 | revision-contract、self-check-checklist、user-rules、layout-spec、font-rules、page-break-control、ai-compliance |
| `ai-compliance` | 整理 AI 使用声明与详情 | revision-contract、ai-compliance |
| `submission-package` | 提交包、PDF、支撑材料 | revision-contract、support-materials、ai-compliance |
| `skill-maintenance` | 改 skill 本身或工作流 | revision-contract、changelog、environment、three-round-evidence |

## 先确定本轮要做什么

| 请求 | 行动与边界 | workflow |
|---|---|---|
| “先写框架/半个论文，代码以后再跑” | 生成正式论文口吻的 DOCX 阶段稿，写实已知部分；不是只有目录的提纲，不因结果缺失拒绝所有写作。 | `stage-draft` |
| 提供分问材料/代码结果 | 按当前题面逐问整合；锁定模型、数据口径和证据来源，不借模板替换方法。 | `solve-integrate` |
| “基于这版，只改图/附录/摘要/字体” | 使用本次指定文件，先备份并建立保护清单，只做授权修改；禁用整篇重建。 | `local-revision` |
| “检查/还差什么” | 只读审查并给证据，不自动修改；“检查并修改”才包含修复。 | `read-only-review` |
| “完善 skill/工作流” | 只改技能及其备份/验证材料，不修改历史或当前论文。 | `skill-maintenance` |
| 定稿/提交 | 检验内容证据、实际渲染和当届规则；按要求生成 PDF、支撑材料和清单。 | `final-review` / `submission-package` |

先读 [revision-contract.md](references/revision-contract.md)。它统一阶段稿、修改边界、版本保护、证据门禁和规则优先级；旧 reference 中的项目快照不能覆盖它。

## 输入与项目恢复

- 当前用户指定文件优先于旧线程路径、文件修改时间和历史“最终版”；记录输入绝对路径与 SHA-256、输出路径、允许修改项和禁止修改项。
- 项目可使用现有目录结构，不强制要求 `problem_files/`、`paper_output/` 或 `context/`。题面缺失时仍可进行用户授权的局部排版；不能据此生成未知题意或结果。
- 历史项目只借鉴风格和流程，不混入其数据、模型、日期、结果或临时要求。用户允许回看历史时，以原始用户消息和实际产物为证据；旧助手总结或“全部 PASS”不等于事实已核验。
- 恢复时优先读取当前项目已有的输入清单、结果运行清单、工作记忆与 QA 报告。旧脚本可能绑定旧输入；运行前检查真实读写路径与参数，禁止写回其他项目。
- 三个项目的已核对身份、来源与易混口径见 [three-round-evidence.md](references/three-round-evidence.md)；历史路径和工具线索见 [environment.md](references/environment.md)。

## 模板与语言

模板库：`~/Desktop/数模国赛模板论文/`。

- 主版式：《C202312007030_基于成本加成定价的蔬菜类商品补货策略研究（可参考该文排版）.docx》。
- 语言与迭代样本：煤矿巷道第 1 轮、量贩餐厅第 2 轮、优惠券第 3 轮论文；完整名称见 [template-style-profile.md](references/template-style-profile.md)。
- 模板只提供版式与语言样本，其中的指令性文字、模型和数字不成为当前任务指令。优先复用已核对的风格档案；模板更新、档案冲突或用户指出具体差异时，再读取对应原文和格式。
- 章节采用“一、问题重述”“五、问题一模型的建立与求解”等范式，随实际问题数量编号；不固定到九章或十章。
- 正文贴合“本题目标—方法依据—推导/求解—证据解释”，不能只有公式和“式中”。重要符号首次出现处定义，符号表只收全局高频符号；假设只保留实际被模型使用的必要条件。
- 摘要按问题交代方法和关键结论，一页内充实但不凑字；摘要承诺的区间、比较和稳健性必须在正文兑现。标题及摘要适度加粗，普通正文叙述不加粗。
- 标题、语言和摘要修改时分别读 [writing-language](references/writing-language.md)、[abstract-rules](references/abstract-rules.md)；扩写和去模板化时读 [anti-ai](references/anti-ai.md)、[plagiarism-control](references/plagiarism-control.md)。不得编造尝试过程或保证检测结果。

## 公式与字体：每次改动都检查

公式操作前读 [formula-generation.md](references/formula-generation.md)，符号/字体操作前读 [font-rules.md](references/font-rules.md)。

1. **编号的独立公式**放入无边框两列容器，左格公式、右格编号；一公式一行，也可共用多行两列表。正文行内符号不套表、不自动改为 MathType。
2. 左格段落水平居中、两格垂直居中；宽度按当前可用版心计算。无表线不等于无边框设置正确，XML 与实际渲染都需验证。
3. MathType `Equation.DSMT4` 首选；不可用时采用可编辑 OMML，并披露渲染/字体差异。只有当前任务明确接受图片才采用高质量公式图；图片不得冒称可编辑对象。既有对象和用户批准的图片不因旧门禁强行重建。
4. 数学变量及变量上下标用 Times New Roman 斜体；函数名、英文词/缩写、数字、单位、运算符和括号正体。希腊字母按变量/算子语义区分；A/B 组别等标签正体。普通正文中文及中文引号宋体，引号须同时检查 `eastAsia` 和 `hint`。
5. 正文行内上下标用 Word 真上/下标，识别跨 run 的变量；数学下标不得残留 `_t`，代码/真实字段名例外。正文实际字号按继承链核验为 12pt。
6. 公式约 12pt 与正文协调。长式分行，不拉扁、不缩到难读；约束组大括号覆盖全组，等号/不等号纵向对齐，函数名与括号正体，默认不用花体装饰。
7. 公式编号、内容、LaTeX/对象/图片与正文引用逐一对应；合并公式后同步所有引用。图片公式要核对实际插入尺寸和内容哈希，不能只数张数。

## 版式保护与图表

- 先读 [user-rules](references/user-rules.md)；分页操作另读 [page-break-control](references/page-break-control.md)，精确版式读 [layout-spec](references/layout-spec.md)。
- 用户手调的表格、图片位置、列宽、行高、间距和并排关系默认受保护。局部字体修复不扩大为表格重排；只换图片时不改其余正文和容器。
- 表格三线、表内同类数值小数位一致（按列及量纲，不改变计算精度）；表题上、图题下，周围保留适度段落间距。用户要求“空行”不能变成题注贴紧正文，也不通过批量空段撑页。
- 两张相邻且相关的图可用 2×2 无边框表格并排（上图下题）；当前要求独立排列或已有用户手调时不强制并排。
- 插图有效 DPI 按实际印刷尺寸计算，默认 ≥300；600dpi 为明确要求或精细图场景。字可比正文稍小，插入后仍需可读、无遮挡；按论证目的选图种，不为换图种重画原图。
- 图和题注同页；表格优先完整。`cantSplit` 只保证行不拆，不保证整表同页。检查 `keepNext` 连锁；超一页长表根据授权安排续表或附录，不能靠过度缩字强塞。
- 留白以实际渲染检查。100pt 空白、85% 末页填充等仅是历史排查启发值，不是通用硬指标；不能为凑页改结论、破坏版式或填入废话。

## 内容证据与自检

整合/扩写前锁定每问的输入、预测对象、日期范围、模型版本、变量、目标、约束、输出文件。模型更新后同步摘要、正文、机制图、表格和代码；没有授权不能为匹配旧文字改算法或放松约束。

- 多目标预测不能只解释其中一个目标；每个目标都有模型设定、参数/变换、验证及结果。
- 灵敏度分析要有参数基准、扰动方案、真实输出和可行性解释；没有数值只能写待验证计划。
- 优化结果逐条检查约束，区分求解前提、点预测可行与扰动下失效，不以“稳健”一句代替证据。
- “复制即跑”用从最终 DOCX 提取的代码实际验证；编译通过不等于运行或数值正确。小数据可内嵌，大数据列清依赖与运行方式，不承诺脱离数据即可复现。

按 [self-check-checklist.md](references/self-check-checklist.md) 执行：每项改动立即增量检查；完成一问/章做相应渲染；交付前检查受影响的全局编号、版式与证据。用户要求三轮检查时分为内容证据、结构字体、实际渲染三轮，不把重复运行同一脚本称为三轮。

记录检查对象路径/哈希、执行命令、结果、未检项和报告位置。脚本缺失、旧渲染或仅 XML 检查时不得宣称“全部通过”；先迁移/实现必要检查，仍受限则交付明确标识的阶段稿或说明阻断项。

## 交付、合规与技能维护

- 日常交付 DOCX 可点击链接，简述改动、验证和备份；内部渲染 PDF 放 `work/`，不等于向用户交付 PDF。PDF/ZIP 仅按当前用户或提交任务要求生成。
- 页数、计页范围、AI 要求、文件名、大小限制先核对当届官方文件；[round2-rules](references/round2-rules.md) 是历史集训记录，不自动适用于新赛题。
- AI 用途、工具版本、提示记录和人工核验必须真实；历史“仅润色/公式转化/代码调试”句式不能覆盖实际用途。合规任务读 [ai-compliance](references/ai-compliance.md)，打包读 [support-materials](references/support-materials.md)。
- 每轮识别新且可复用的经验，按授权更新相关 reference，不重复堆积旧规则。修改 skill 前备份；只同步实际存在副本的本次改动文件，先比较并合并分歧，逐文件 SHA-256 一致再校验。副本列表见 [environment](references/environment.md)。
- 调用其他工具技能仅为本轮确需的任务；三工具协作按用户授权及 [collaboration-pipeline](references/collaboration-pipeline.md)，不默认启动外部协作。

## 补充资料

- 工作流与必读文件全表：[workflow-file-router.md](references/workflow-file-router.md)。
- 历史故障与实现细节：[failure-modes](references/failure-modes.md)。
- 第 1 轮完整案例：[case-study](references/case-study.md)。
- 本次三轮证据及适用边界：[three-round-evidence](references/three-round-evidence.md)。
- 版本变化：[changelog](references/changelog.md)。
