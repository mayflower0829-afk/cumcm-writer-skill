# 项目环境与路径（跨对话可用）

> 以下是历史项目与工具定位线索，不是新任务默认根目录。当前用户指定文件/项目优先；使用前检查路径存在性、脚本输入输出和工具实际能力。
> 本文件旧状态记录可能彼此不同，不能仅据“已删除/已可用”推断当前状态。三轮身份与工作区见 [three-round-evidence.md](three-round-evidence.md)。
> 公开版已把本机绝对路径统一改写为 `~`（用户主目录），项目目录名与文件名保留，以便对照结构；按你自己的环境替换即可。

## 当前路径选择与副本同步

- 读写当前任务只用当前确认的文件；无 `problem_files/` 不阻止有依据的阶段稿或局部编辑。
- 历史脚本先检查硬编码路径、图号/公式数量和目标文件，迁移到当前 `work/` 后再用；不得直接运行旧脚本写回旧项目。
- 当前维护主副本为 `~/.agents/skills/cumcm-paper-writer/`；同步只处理本次变更文件，先备份并合并各副本差异。
- 已发现的其他副本（再次使用时核对存在性）：
  - `~/.codex/skills/cumcm-paper-writer/`
  - `~/.claude/skills/cumcm-paper-writer/`
  - `~/WorkBuddy/2026-08-13-17-19-06/.workbuddy/skills/cumcm-paper-writer/`
  - `~/WorkBuddy/2026-08-13-17-19-06/claude-code-skills/skills/cumcm-paper-writer/`
  - `~/.dsh/skills/cumcm-paper-writer/`
- 同步后逐文件 SHA-256 `unique=1`，并对实际副本执行 skill-creator 的 `quick_validate.py`。不覆盖不相关文件，不因其他副本较旧而删除其独有资源。

## 第 1 轮历史工作区

- 项目根：`~/Documents/Codex/2026-08-06/ge/`
- 辅助脚本目录：`~/Documents/Codex/2026-08-06/ge/work/`
- 备份目录：`~/Documents/Codex/2026-08-06/ge/work/backups/`

## 关键文件（绝对路径）

| 用途 | 路径 |
|---|---|
| 论文（当前工作版，docx） | `~/Desktop/某煤矿巷道支护研究论文.docx` |
| 排版/文字风格模板库 | `~/Desktop/数模国赛模板论文/`（含 4 篇范文，见下方“模板论文真实位置”） |
| 提交稿：论文 PDF | `~/Desktop/26第一轮/我的论文.pdf` |
| 提交稿：支撑材料 | `~/Desktop/26第一轮/支撑材料.zip` |
| AI 工具使用详情 | `~/Desktop/AI工具使用详情.docx` |
| 第 2 轮集训注意事项 | `~/Desktop/第2轮集训注意事项.pdf` |
| 第 1 轮集训注意事项 | `~/Desktop/（！新）2026年数学建模第1轮集训注意事项.pdf` |
| MathType（公式） | `C:/Program Files (x86)/MathType/MathType.exe`；COM ProgID `Equation.DSMT4`（已注册可用） |
| Microsoft Office（OMML 转换 XSL） | `C:/Program Files/Microsoft Office/root/Office16/MML2OMML.XSL` |

## 核心脚本速查

以下命令均在项目根 `~/Documents/Codex/2026-08-06/ge/` 下执行。

| 用途 | 命令 |
|---|---|
| 备份 | `python work/backup_file.py "<文件>" "<备注>"` |
| 渲染（先复制再 WPS 转 PDF） | 复制论文到 `work/integ_target.docx`，然后 `powershell -ExecutionPolicy Bypass -File work\wps_convert_integ.ps1` |
| 章节/页数审计 | `python work/audit_layout.py` |
| 表格跨页检测 | `python work/scan_tbl_split.py` |
| 逐页填充度 | `python work/dump_fill.py` |
| keepNext 连锁扫描 | `python work/scan_keepnext.py` |
| 图片尺寸检查 | `python work/inspect_figs_xml.py` |
| 希腊字母审计 | `python work/audit_greek.py "<文件>"` |
| 综合自检（引用/字号/表格） | `python work/verify_finetune.py` |
| 引用上标检查 | `python work/scan_cites_now.py` |
| 定位表12 | `python work/find_tab12.py` |
| 各章行距分布 | `python work/dump_spacing_per_ch.py` |
| 公式门禁审计 | `python work/audit_formulas.py "<文件>"`（公式表结构/无图片/括号正体） |
| 字体广度审计 | `python work/audit_fonts_broad.py`（英文/数字 TNR、无宋体残留） |
| 一键终检 | 依次跑 `audit_formulas.py` → `audit_fonts_broad.py` → `audit_greek.py` → `verify_finetune.py` → `scan_tbl_split.py`，全 PASS 再交付 |
| 公式生成 SOP | 见 [formula-generation.md](formula-generation.md)（MathType `Equation.DSMT4`，先在副本试点） |
| 数值一致性核对 | `python work/verify_paper_values.py`（正文 K/Tc/Tmax/Topt/p 值/敏感性 ↔ 代码输出/结果汇总.xlsx） |
| 备份回退 | `python work/pick_backup.py`（选备份）、`python work/restore_integ.py`（恢复）、`python work/diff_backup_cur.py`（对比当前与备份） |
| PDF 字体终检 | 转 PDF 后用 PyMuPDF `page.get_fonts()` 检查嵌入字体（正文 TNR/宋体），无缺字/乱码/未嵌入字体 |
| 公式引用核对 | `python work/audit_eq_pdf.py` / `python work/audit_eq1.py`（正文“式（N）”与公式编号对应） |
| 图表引用核对 | `python work/audit_fig_refs_final.py`（正文“如图N/见表N”与题注对应） |
| 占位符终检 | `python work/scan_placeholders.py`（扫描 待填/待计算/占位/TODO 等残留） |
| skill 校验 | `$env:PYTHONUTF8=1; python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py <skill目录>`（脚本默认 GBK 读 UTF-8 会报错，须 UTF-8 模式） |
| 强制自检（28/31 项） | `python work/self_check.py`（报告存 `paper_output/qa/self_check_report.md`） |
| 六副本技能同步 | `python work/sync_skill.py`（读主副本→SHA-256 比对→只覆盖 diff；预览不加参数，`--apply` 实际写入） |

注意：`audit_layout.py`、`scan_tbl_split.py`、`dump_fill.py`、`find_tab12.py` 默认读取 `work/integ_preview.pdf`，必须先执行“渲染”步骤。

## 跨对话约定

- 新对话中用户提供建模材料/论文/支撑材料时，本 skill 应自动触发（描述含触发语）；若未触发，用户说“按 cumcm-paper-writer 处理”即可。
- 涉及桌面文件的修改：先 `backup_file.py` 备份，改完报告备份位置。
- WPS 另存会重编码图片尺寸，布局异常时先 `inspect_figs_xml.py` 核对。

## 2026-08-17 追加（环境变化）

- Python 使用捆绑运行时：`~\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`（含 docx/matplotlib/PIL/latex2mathml/pymupdf；缺包用 `python -m pip install <pkg>` 装到该运行时）。
- 旧 Python310（AppData\Local\Programs\Python\Python310）与第 1 轮项目目录 `2026-08-06/ge` 已删除；LaTeX→OMML 转换器已内嵌进当前项目生成脚本，不再依赖旧项目。
- 第 2 轮题目与附件在 `~\Desktop\第2轮集训题目及要求\`；论文工作文件在 `~\Desktop\论文模板_自助量贩餐厅.docx`。
- MiKTeX pdflatex 可用：`~\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe`（公式图片渲染用）。
- 含中文路径的 .ps1 必须 UTF-8 带 BOM；WPS 转换建议“先复制副本再转换”。

## 2026-08-24 追加（DeepSeek Harness 配置）

- DeepSeek Harness（Electron，cordis 系 agent）通过 `dsh-skill-filesystem` 发现技能，默认根按优先级：
  - 100 `<项目根>/.dsh/skills`；200 `<项目根>/.agents/skills`；400 `~/.dsh/skills`（`$DSH_HOME`）；500 `~/.agents/skills`。
- 技能格式：`<技能名>/SKILL.md`（一层发现，不支持嵌套）；frontmatter 需 `name`（kebab-case）+ `description`。
- 已把 `.codex/skills` 下全部 32 个非系统技能装入 `~/.dsh/skills/`；本技能在 `~/.dsh/skills/` 与 `~/.agents/skills/` 均有副本（`.dsh` 优先级 400 > `.agents` 500）。
- 重启 DeepSeek Harness 或开新会话即加载。
- 手动提示词（md + docx）：`~/Desktop/DeepSeek Harness-论文主笔提示词.md/.docx`。

## 2026-08 追加（环境核对：第 2 轮实际路径与副本现状）

> 2026-08 会话实测，修正上文第 2 轮"论文工作文件"路径并记录副本分叉。

### 第 2 轮项目实际文件（桌面）
- 目录 `~/Desktop/第2轮集训题目及要求/`：
  - 题面 `第2轮集训题：自助量贩餐厅菜量需求预测与运营优化设计.pdf`、`第2轮集训注意事项.pdf`
  - 附件 `附件1 餐厅销售流水信息表.xlsx`、`附件2 部分消费订单菜品具体信息表.xlsx`、`附件3 数据说明.xlsx`
  - 论文工作版 `自助量贩餐厅菜量需求预测与运营优化设计.docx`、`自助量贩餐厅菜量需求预测与运营优化设计_修改版.docx`
  - 提交/合规 `我的论文.pdf`、`AI工具使用详情.docx`、`AI工具使用详情.pdf`
- 上文"论文工作文件 = Desktop\论文模板_自助量贩餐厅.docx"已作废；该文件名只出现在 `桌面工作文件/备份/` 历史备份与 `桌面工作文件/文档/论文模板_自助量贩餐厅.pdf`。

### 第 1 轮提交稿与工作文件
- 提交稿 `~/Desktop/26第一轮/`：`我的论文.pdf`、`支撑材料.zip`、`某煤矿巷道支护研究论文.pdf`、注意事项 pdf、`AI工具使用详情，美赛国赛均可(1).docx`。
- 工作文件 `~/Desktop/桌面工作文件/`：`文档/`（模板 docx/pdf、煤矿巷道 docx/pdf、AI工具使用详情.docx）、`备份/`（论文模板_自助量贩餐厅_* 历史备份、eq_tnr 公式图）、`代码/`、`笔记/`。

### 模板论文真实位置（排版/文字风格以文件夹为准）
- 权威模板库 `~/Desktop/数模国赛模板论文/`：
  - `C202312007030_基于成本加成定价的蔬菜类商品补货策略研究（可参考该文排版）.docx`（排版基准模板）
  - `某煤矿巷道支护研究论文(3).docx`（第 1 轮范文）
  - `自助量贩餐厅菜量需求预测与运营优化设计_修改版.docx`（第 2 轮范文）
  - `论文_基于用户行为数据的优惠券敏感用户识别与最优投放策略研究.docx`（第 3 轮范文）
- 蔬菜补货模板的另两份同源副本（仅备份用）：`~/Desktop/比赛与项目/2026校赛/` 与 `~/Desktop/桌面工作文件/文档/` 下同名文件。

### 项目根 ge 现状
- `~/Documents/Codex/2026-08-06/ge/` 当前仅含 `work/`（辅助脚本、skill_backups、diff），**无 problem_files/、paper_output/、context/**；第 2 轮未按该结构建仓，以桌面 `第2轮集训题目及要求/` 为准。

### 副本分叉记录（未定取舍，勿整目录覆盖）
- `.claude/skills/cumcm-paper-writer/`、WorkBuddy `.workbuddy/`、WorkBuddy `claude-code-skills/` 三处多一个 `references/formula-mathtype.md`（31 行旧版公式 SOP 草稿，已被 `formula-generation.md` 取代，已就地加"废弃"标注）。
- `.agents`、`.dsh`、`.codex` 三处无此文件（与主副本一致）。

### 本会话工具状态（DSH）
- bash 可能不可用（报 File not found，含 echo hello）：无法跑 python/powershell；降级方案见 failure-modes.md 的"DSH 会话 bash 不可用"。
