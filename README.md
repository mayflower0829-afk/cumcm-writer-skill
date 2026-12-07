# cumcm-writer-skill

> 一个面向全国大学生数学建模竞赛（CUMCM）的 **论文手 Skill**：把赛题、模型、代码、结果组织成可评阅、可复算的 Word 论文，并对公式、字体、版式、分页、证据链做逐项自检。
>
> 规则主体来自三轮模拟赛的实战复盘；v4 加了一层「工作流自动路由」——进入某个阶段就自动读取该阶段必读的规则文件，不必每次提醒 AI「去读某某规则」。

（Skill 内部名称仍为 `cumcm-paper-writer`，仓库名用 `cumcm-writer-skill` 以便检索。）

## 它解决什么问题

用 AI 写数模论文，常见问题不是「写不出来」，而是：

- 公式是图片却当成可编辑对象，或行内变量忘了斜体；
- 表格被推到下一页、图注和图分离、题注贴住正文；
- 摘要承诺了区间和稳健性，正文里根本没有；
- 为了让版面好看，编造了没跑过的结果和没读过的文献；
- 每次开新对话都要重申一遍排版铁律，说完还是漏。

这个 Skill 把上述踩坑固化成**规则 + 门禁 + 工作流路由**：写到哪里，只加载那一段直接需要的规则，不把全部资料一次性灌进上下文。

## 安装

把整个目录放到你的 Agent 技能目录下（以 WorkBuddy / Codex / Claude 风格的 skills 目录为例）：

```bash
git clone https://github.com/mayflower0829-afk/cumcm-writer-skill.git
cp -R cumcm-writer-skill ~/.agents/skills/cumcm-paper-writer
```

注意：**整个目录一起拷**。`scripts/resolve_workflow_files.py` 依赖同级的 `workflow-files.json`，只拷 `SKILL.md` 会失效。

## 用法

| 你给什么 | 进入的工作流 | 直接产物 |
|---|---|---|
| 完整赛题 | `stage-draft` → `solve-integrate` | 第 1–4 章或整篇阶段稿（DOCX） |
| 某问的模型、公式、代码、结果 | `solve-integrate` / `results-evidence` | 该问模型正文与结果解释 |
| 「只改图表/摘要/字体」 | `local-revision` + 对应专项 | 局部修改后的 DOCX |
| 「检查/还差什么」 | `read-only-review` | 证据与缺口清单（不改文件） |
| 定稿/提交 | `final-review` → `submission-package` | 终检报告、PDF、支撑材料 |

路由可以机器解析：

```bash
python scripts/resolve_workflow_files.py --list
python scripts/resolve_workflow_files.py formula-edit
python scripts/resolve_workflow_files.py final-review --include-conditional
```

共 14 个工作流，每个都定义了 `mandatory` / `conditional` / `postcheck` 三类文件。清单里若有文件缺失，脚本以非零码退出并点名。

## 结构

```
cumcm-writer-skill/
├── SKILL.md                     主文：阶段判定 + 路由 + 公式字体/版式/证据/合规细则
├── CHANGELOG.md
├── LICENSE
├── workflow-files.json          14 个工作流的必读文件表（机器可读）
├── agents/openai.yaml           入口提示
├── scripts/resolve_workflow_files.py
└── references/
    ├── workflow-file-router.md  路由说明与工作流对照全表
    ├── revision-contract.md     修改边界、版本保护、证据门禁（几乎每个工作流必读）
    ├── user-rules.md            用户反复强调的排版铁律
    ├── font-rules.md            中西文字体、斜体/正体、上下标
    ├── formula-generation.md    公式生成方式与美观标准
    ├── layout-spec.md           版式基线
    ├── page-break-control.md    分页、图题同页、留白
    ├── template-style-profile.md 参考论文风格档案
    ├── writing-language.md      语言风格与句式
    ├── abstract-rules.md        摘要
    ├── anti-ai.md               去模板化
    ├── plagiarism-control.md    查重控制
    ├── self-check-checklist.md  自检清单
    ├── failure-modes.md         历史故障库（最厚的一份）
    ├── environment.md           环境与路径线索
    ├── three-round-evidence.md  三轮项目来源与适用边界
    ├── case-study.md            两个完整案例
    ├── round2-rules.md          集训历史规则
    ├── ai-compliance.md         AI 使用声明
    ├── support-materials.md     支撑材料打包
    ├── collaboration-pipeline.md 三工具协作
    └── changelog.md
```

## 三条底线

1. **不编造**：没跑过的结果、没读过的文献、没做过的尝试，一律写成待运行或待验证。
2. **不越权**：用户手调的版式受保护；只改授权范围，改前备份。
3. **不隐瞒**：AI 的实质参与必须按当届规则如实披露。

## 关于本仓库的脱敏

公开版做了以下处理，规则本身不受影响：

- 本机绝对路径统一改写为 `~`（用户主目录），目录名与文件名保留；
- 隐去具体论文题目与个人会话 ID；
- 案例中的结果数值改为形式化描述，仅保留量级与结构，不再构成真实结论。

## 协议与免责

MIT License，见 [LICENSE](LICENSE)。

- 本仓库是**写作与自查方法论**，不含任何赛题数据、竞赛结果或可提交的论文；
- 参考论文的版式与语言仅作风格样本，其结论、模型与数字不适用于你的题目；
- 各届 CUMCM 的格式、页数、AI 使用规定以当年官方文件为准，本仓库内的历史规则（`round2-rules.md` 等）不自动生效；
- 使用 AI 辅助参赛前，请先确认当届《竞赛规则》与《AI 使用规定》的允许范围。

## 许可之外

欢迎 issue 补充你自己的踩坑记录——`failure-modes.md` 是这份 Skill 里最有价值的部分，它的价值全部来自真实故障。
