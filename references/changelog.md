# 变更日志（changelog）

> 汇总 SKILL 主文与各 reference 的结构性/跨文件改动；各 reference 内的“2026-08-XX 追加”仍保留在原文件。

## 2026-12-08 v4.0.0 工作流自动路由

- 新增 `workflow-files.json`：14 个工作流各自定义 mandatory / conditional / postcheck，机器可读。
- 新增 `references/workflow-file-router.md`：进入工作流即读取，不再依赖用户提醒“读取某某规则”；含易混边界（局部修改 vs 整篇排版、只读审查 vs 检查并修改、单问结果 vs 终审）。
- 新增 `scripts/resolve_workflow_files.py`：可 `--list`、可附 conditional/postcheck，清单缺文件时非零退出并点名。
- `SKILL.md` 增补“工作流自动路由”章节与 workflow 对照表；原有阶段判定、公式字体、版式保护、证据自检、交付合规章节**原文保留**，路由只决定读什么，不改变做什么。
- 全部 22 个 reference 维持三轮复盘版字节不变（本 changelog 除外，仅追加本条）。
- 路由层取自 v3.3 的按需加载思路，但文件名一律对齐本版真实语料，未引入 v3.3 的拆分模块，避免两套并行规则。

## 2026-09 三轮复盘

- 原始依据：回看“26第一轮数模”“二轮”“处理第三轮模拟赛题”的用户消息，读取四篇模板 DOCX 结构及餐厅历史 QA；来源与限制写入 `three-round-evidence.md`。
- 重整 `SKILL.md`：阶段稿/局部修改/只读检查/技能维护分流，保留 DOCX、公式、TNR、分页与交付要求；移除固定旧项目根和一律缺目录即停工。
- 新增 `revision-contract.md`：正式口吻的半成稿、当前文件哈希、用户版式保护、模型版本同步、摘要承诺与真实结果对照。
- 统一 `formula-generation.md`：编号独立公式与行内符号分开；MathType/OMML/明确接受图片的模式门禁一致；多行容器、垂直居中、自然尺寸和约束对齐。
- `user-rules.md`、`self-check-checklist.md`：区分稳定偏好与一次性页数/图号/数量；自检绑定新文件和渲染，三轮各有检查内容。
- `template-style-profile.md`、`writing-language.md`：保留标题加粗和图表间距；防正文只有“式中”、多对象模型漏写、机械复制模板和虚构过程。
- `ai-compliance.md`、`anti-ai.md`：历史声明与改写示例不能替代真实用途/实验；当届规则需另行核验。
- `environment.md`：历史路径只作定位线索；明确六副本、逐文件合并/同步/哈希校验。未改历史论文和项目结果。
- `agents/openai.yaml`：修正入口提示仍默认产出 PDF/ZIP 的冲突，改为当前版本、阶段稿、局部保护与 DOCX 日常交付。

## 2026-08（本会话，DeepSeek Harness）
- `SKILL.md`：新增第 6 条「上下标规范」；字体门禁增补上下标；「详细规范见」升级为完整 references 索引（18 个）；标题下加版本行。
- `font-rules.md`：新增「上下标规则（汇总）」权威清单。
- `self-check-checklist.md`：新增上下标检查项。
- `environment.md`：修正第 2 轮实际路径；补第 1 轮提交稿/桌面工作文件/模板真实位置；记录 ge 根现状与副本分叉；补 `self_check.py`、`sync_skill.py` 速查。
- `failure-modes.md`：新增「追加21：DSH 会话 bash 不可用时的降级」。
- `formula-mathtype.md`（.claude/WorkBuddy 三副本）：顶部加「已废弃」标注（未删除）。
- 新增 `work/sync_skill.py`（六副本同步工具：主副本→SHA-256→只覆盖 diff）。
- `SKILL.md`/`environment.md`/`template-style-profile.md`：论文排版与文字风格参考统一指向桌面 `数模国赛模板论文/` 文件夹（4 篇范文）。
