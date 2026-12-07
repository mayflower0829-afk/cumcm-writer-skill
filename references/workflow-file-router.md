# 工作流自动文件路由器

本文件与根目录 `workflow-files.json` 配套。目的不是增加上下文，而是把“写到哪里就调用哪里的文件”变成**确定性动作**：进入工作流即自动读取，用户不必每次提醒“读某某规则”。

## 强制执行顺序

1. 收到任务先判断 `workflow_id`（下表或主文表格）。
2. 立即读取该工作流 `mandatory` 中的文件，不等待用户补充“去读规则”。
3. `conditional` 只在触发条件成立时读。例：改公式才读 [formula-generation](formula-generation.md)；动版式才读 [layout-spec](layout-spec.md)；要复现代码才读 [environment](environment.md) 与 [failure-modes](failure-modes.md)。
4. 正文型工作流完成后读取 `postcheck`，只检查本次输出，不扩大为全文审稿。
5. 一次任务内切换阶段（整合正文 → 摘要 → 排版 → 终审）时，**重新执行本流程**。
6. 同一连续工作流且规则文件未变化时，可复用已读内容，不为形式重复 I/O。
7. `final-review`、`submission-package` 或用户明确要求全面审稿之前，不得自动展开全部 reference。
8. 路由只解决“读什么”，不改变“做什么”。修改边界、备份、真实性底线、交付口径以 [revision-contract](revision-contract.md) 与用户当前指令为准。

## 工作流与文件对照

| workflow_id | 触发场景 | mandatory | conditional | postcheck |
|---|---|---|---|---|
| `stage-draft` | 先写框架/半篇论文，代码结果未到 | revision-contract、template-style-profile、writing-language | abstract-rules、three-round-evidence | — |
| `solve-integrate` | 按分问材料或代码结果整合模型正文 | revision-contract、formula-generation、writing-language | font-rules、template-style-profile、three-round-evidence | self-check-checklist |
| `results-evidence` | 写结果、检验、灵敏度、模型评价 | revision-contract、self-check-checklist、three-round-evidence | case-study、writing-language | anti-ai |
| `abstract` | 正文成形后写摘要与关键词 | revision-contract、abstract-rules、user-rules | writing-language、plagiarism-control | self-check-checklist |
| `formula-edit` | 改公式、编号、符号与上下标 | revision-contract、formula-generation、font-rules、user-rules | layout-spec、page-break-control | self-check-checklist |
| `figures-tables` | 换图、并排、题注、表格调整 | revision-contract、user-rules、layout-spec | page-break-control、formula-generation、template-style-profile | self-check-checklist |
| `docx-format` | 整篇排版、字体、分页 | revision-contract、user-rules、layout-spec、font-rules、page-break-control、template-style-profile | formula-generation、abstract-rules | self-check-checklist |
| `local-revision` | 基于现稿只改指定处 | revision-contract、user-rules | writing-language、formula-generation、font-rules、layout-spec、page-break-control | self-check-checklist |
| `anti-template` | 扩写、去模板化、降查重风险 | revision-contract、anti-ai、plagiarism-control、writing-language | template-style-profile | — |
| `read-only-review` | “检查/还差什么”，不改文件 | revision-contract、self-check-checklist | failure-modes、user-rules | — |
| `final-review` | 定稿、终审、提交前总检 | revision-contract、self-check-checklist、user-rules、layout-spec、font-rules、page-break-control、ai-compliance | support-materials、round2-rules、failure-modes、plagiarism-control | — |
| `ai-compliance` | 整理 AI 使用声明与详情 | revision-contract、ai-compliance | round2-rules、support-materials | — |
| `submission-package` | 提交包、PDF、支撑材料 | revision-contract、support-materials、ai-compliance | round2-rules、user-rules | — |
| `skill-maintenance` | 改 skill 本身或工作流 | revision-contract、changelog、environment、three-round-evidence | failure-modes、collaboration-pipeline | — |

## 几个容易混淆的边界

- **`local-revision` ≠ `docx-format`**：只改指定图表/摘要/字体，走前者；确需重排整篇版式，才走后者并先取得授权。
- **`read-only-review` 不产出修改**：给证据和缺口清单；用户说“检查并修改”才进入 `local-revision`。
- **`results-evidence` 不替代 `final-review`**：单问结果与检验只查本问；全局一致性、编号、渲染总检留到终审。
- **`skill-maintenance` 不动论文**：只改技能与其备份/验证材料，历史论文和当前稿一律只读。

## 机器可读调用

```bash
python scripts/resolve_workflow_files.py <workflow_id>
python scripts/resolve_workflow_files.py <workflow_id> --include-conditional --include-postcheck
```

脚本只返回当前工作流应读取的文件列表，不替模型阅读，也不会修改论文；若清单中有文件缺失，脚本以非零码退出并列出缺失项。
