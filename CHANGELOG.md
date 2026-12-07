# Changelog

## 4.0.0（2026-12-08）

合并来源：规则主体取自本人三轮复盘版（累计 8-14 → 9-10 的实战语料），按需加载机制取自 v3.3 重建版。

- 新增工作流自动路由：根目录 `workflow-files.json` 定义 14 个工作流的 mandatory / conditional / postcheck。
- 新增 `references/workflow-file-router.md`，把“写到哪里调用哪里”固化为确定性动作，进入工作流即读取，不再要求用户重复提醒。
- 新增 `scripts/resolve_workflow_files.py`，支持 `--list`、`--include-conditional`、`--include-postcheck`，缺文件时非零退出。
- `SKILL.md`：保留三轮复盘版全部判定与语气，仅新增“工作流自动路由”章节、workflow 对照表和第二张表新增 `workflow` 列。
- 22 个 reference 保持字节不变，仅 `changelog.md` 追加 v4 条目。
- 未引入 v3.3 的 27 个拆分模块与 5713 模型库/287 项自查的展开式写法，避免两套规则并行。

### 为什么不合入 v3.3 主文

v3.3 主文是“按资料完整重建”，出发点是把所有材料一次读全，与本版“最小必要工作集 + 实战保护清单”的方向相反；其 27 个模块文件多为同一主文的章节拆分，与本版 reference 存在同名不同义的重复风险。因此只取它的路由思路与脚本形态，不取正文。

## 3.0.0（历史）

本文档自 4.0.0 起独立维护。此前版本历史见 `references/changelog.md`（2026-09 三轮复盘、2026-08 会话记录）。
