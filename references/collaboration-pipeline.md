# Codex × Claude × WorkBuddy 协作流水线

## 目标

把一次开发任务拆成“实现 → 审查 → 质量校验 → 修正 → 发布”的可重复流水线。Codex 保持最终实现权，Claude 只做逻辑审查，WorkBuddy 只做规范检查、测试编排和交付自动化；三者不对同一文件并发写入。

## 职责边界

| 工具 | 负责 | 不负责 |
|---|---|---|
| Codex | 解析任务、设计方案、修改代码、运行针对性测试、采纳审查意见、产出最终实现 | 不把未验证的 Claude 建议直接当成事实 |
| Claude | 检查逻辑、边界条件、异常处理、可维护性和潜在安全问题，给出分级建议 | 不直接改代码、不重写需求、不决定是否发布 |
| WorkBuddy | 编排命令、执行格式化/静态检查/测试/构建/打包，核对文件清单和流程状态 | 不改变业务逻辑，不擅自接受 Claude 建议 |

若工具结论冲突：需求和真实测试结果优先；Codex 负责解释冲突并形成修正提交；涉及删除、发布或外部系统变更时保留人工确认门。

## 标准目录

每次运行使用独立 `run_id`，避免跨项目污染：

```text
workflow/
  requests/task.json
  runs/<run_id>/
    01_codex/implementation.json
    02_claude/review.json
    03_workbuddy/qa.json
    04_codex/iteration.json
    final/manifest.json
```

项目根、源代码和输出路径必须来自 `task.json`；禁止从历史线程、全局当前目录或其他项目猜路径。

## 任务触发

建议统一入口：

```text
run_pipeline(task.json)
```

触发器可以是手动命令、文件落盘、Issue/PR 事件或定时任务，但都先生成不可变的 `task.json`，至少包含 `task_id`、`project_root`、`goal`、`constraints`、`acceptance_checks` 和 `max_iterations`。默认最多自动迭代 3 轮。

## 执行阶段

1. **初始化**：WorkBuddy 创建 `run_id`、锁定项目根、保存任务快照；Codex 读取约束和验收标准。
2. **核心实现**：Codex 分析现状、修改代码、运行最小相关测试，写入 `implementation.json`。
3. **逻辑审查**：Claude 读取任务快照、变更 diff 和测试结果，生成只读 `review.json`；每条意见必须有严重级别、文件位置、理由和可验证的修正建议。
4. **规范校验**：WorkBuddy 根据项目配置运行格式化、lint、类型检查、单元测试、构建、依赖/许可证和产物清单检查，生成 `qa.json`。
5. **决策门**：若 Claude 有 P0/P1 或 WorkBuddy 失败，回到 Codex；P2/P3 由 Codex 判断是否修正并记录理由。没有失败项才进入发布。
6. **迭代修正**：Codex 只修改被批准且有证据支持的问题，重新运行相关测试；Claude 和 WorkBuddy 只复查受影响范围，必要时再做一次全量门禁。
7. **交付**：WorkBuddy 生成最终 manifest、测试摘要和可复现命令；Codex 输出最终变更说明。超过最大轮次或出现阻塞时暂停并请求人工决策。

## 回传契约

三个工具都返回同一最小字段集合：

```json
{
  "run_id": "...",
  "stage": "codex|claude|workbuddy",
  "status": "PASS|FAIL|BLOCKED",
  "changed_files": [],
  "findings": [],
  "tests": [{"name": "...", "status": "PASS|FAIL|SKIP", "command": "..."}],
  "artifacts": [],
  "next_action": "..."
}
```

`findings` 至少包含 `id`、`severity`、`file`、`line`、`rule`、`evidence` 和 `recommended_fix`。所有路径使用项目根下的相对路径，避免机器路径泄漏和跨项目误用。

## 质量门禁

- Codex：变更文件可解释、最小相关测试通过、无未记录的需求变更。
- Claude：无未处理 P0/P1；审查意见不与代码事实或测试结果矛盾。
- WorkBuddy：格式、静态检查、测试、构建和交付清单全部通过；跳过项必须说明原因。
- 流水线：每阶段输入输出可追溯，失败可重跑，重跑不覆盖旧 `run_id`；最终只发布通过门禁的产物。

## 重试与安全

- 同一阶段失败最多自动重试 2 次；第三次仍失败则 `BLOCKED`，不循环消耗 token。
- 不因 lint 失败修改业务逻辑；不因 Claude 建议扩大需求范围。
- 不自动执行破坏性命令、推送、发布或删除用户文件；这些操作必须单独确认。
- 只向下一阶段传递摘要、diff、失败片段和结构化报告；不要重复传输整个仓库或完整日志。

## 论文场景映射

在 `cumcm-paper-writer` 中：Codex 负责论文内容整合、代码和文档修改；Claude 检查模型—结果—结论逻辑链、公式和数字一致性；WorkBuddy 编排 WPS/PDF 渲染、字体/编号/分页/支撑材料门禁。论文的真实结果和用户手工版式仍由当前项目材料与用户确认决定。
