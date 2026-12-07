# 字体规范与自检规则

## 字符类别与目标字体

| 字符类别 | 目标字体 |
|---|---|
| 中文、中文标点 | 宋体（eastAsia） |
| 英文、数字、英文标点、数学符号 | Times New Roman（ascii/hAnsi） |
| 希腊字母（α β σ τ μ π δ ν 等） | Times New Roman 斜体 |
| 数学变量（T、P、K、d、e、f、Tmax、Topt 等） | Times New Roman 斜体 |
| 单位（N·m、MPa、kN、GPa、mm 等） | Times New Roman 正体 |
| 附录程序代码 | Consolas（或用户指定等宽字体） |
| 公式内括号/分隔符（( ) [ ] { } | | 、大括号、绝对值竖线） | Times New Roman 正体（不斜体） |

## 规则

- **硬性门禁（用户强调“TNR斜体很重要”）**：正文行内公式/符号的 TNR 斜体按本节规则逐字符扫描，希腊字母与单字母数学变量（含下标）必须 Times New Roman 斜体，单词/函数名/单位/数字/ΣΠ 算子/标签必须正体；扫描 0 违规才可交付，不得带病交付。
- 变量一律斜体（含下标如 Tmax、Tc、μb、δmax、σs、E0 等；跨 run 的“基字母+下标”也要补齐下标）。
- 公式内的括号与分隔符一律正体（不斜体）；MathType/OMML 生成的括号默认正体，勿手动加斜体。
- 希腊字母一律斜体；中文不得斜体（斜体 run 中混入中文需拆分）。
- 英文单词（Bootstrap、Von Mises、Shapiro、Python 等）、函数名（arctan、cos、min）不加斜体。
- 中文与西文之间按模板习惯不加空格（参考模板“ARIMA模型”“GAM模型”）；全文风格统一，勿混用。
- **数字与单位之间留半角空格**：如“150 N·m”“4.75 MPa”“18 mm”（模板实测如此）；单位内部用中点“·”（N·m）。
- **全角/半角纪律**：中文与中文标点用全角；英文、数字、英文标点、公式一律半角；不得出现“全角数字/字母”。
- **中文引号纪律（引号必须宋体）**：含中文引号（“ ” ‘ ’）的 run，其 `rPr.rFonts` 必须同时满足 `w:hint="eastAsia"` **且 `w:eastAsia="宋体"`**（只加 hint 不够——曾出现 hint=eastAsia 但 eastAsia=Consolas，引号仍不是宋体）；正文/摘要/表格一律要求；**附录代码注释按用户对论文的指示执行——用户明确“别改论文”时保持原样（可保留 Consolas），不强制改动**；仅限含中文（或中文引号）的 run，纯希腊/西文 run 不加 hint，否则希腊字母走宋体。
- 上标/下标数字：用 Word 上下标格式（如 de²、de³、10⁻³），不得写成普通文本“de2”“de3”“10-3”。
- 数学符号：比较符用“≥”“≤”“≈”（不用 >=、<=、~=）；乘号用“×”（不用 x 或 *）；数值范围用半角“~”（如 0.5~1.5 mm）且全文统一；区间用半角方括号（如 [75, 250]）。
- 数值精度：全文统一保留位数、与代码输出一致（如 K 保留 4 位、Tmax 保留 1 位），不得同一数值在不同处位数不一致。
- 正文实际字号必须 12 pt（小四）：检查“实际生效字号”要沿 run→pPr/rPr→样式→基样式→Normal→docDefaults 链计算，不能只看 run 显式 sz。
- 图题、表题、表格内文字按用户要求可保持原样（10.5 pt / 9 pt）。

## 自检脚本要点

- 逐字符分类（CJK / LATIN / DIGIT / GREEK / 标点 / 数学符号），核对实际字体与斜体。
- 检查项：
  - 希腊字母：非斜体或非 TNR → 不达标；
  - 斜体 run 中含中文字符 → 拆分，中文改正体；
  - 单位被斜体化 → 改正体；
  - 变量（含 f、T、P、K、d、E、e、n、M 等）非斜体 → 改斜体；
  - 正文实际字号 11 pt → 改 12 pt；
  - 多字符变量（Tmax/Topt/Pindent/δmax/μb/σs/E0 等）需拆分“基字母+下标”并统一斜体下标。
- 注意 `<w:i w:val="0"/>` 表示非斜体，判断斜体必须读 val 而非只看元素存在。

## 行内公式（正文里的数学表达式）

- 正文行内公式的下标（`N_t`、`S_t`、`E_t`、`ε_t`、`p_j` 等）必须用 Word 下标格式（`w:vertAlign=subscript`），**不得写成 `_t` 普通文本**；下标字母保持斜体 TNR（变量下标斜体）。
- 基字母（变量）斜体 TNR；删除下划线字符 `_` run，把紧随其后的字母 run 设 subscript。
- 函数自变量用括号（`y(t)=g(t)+s(t)+h(t)`），括号内 `t` 斜体、**不改下标**（这是函数写法）。
- 字段名（`wallet_id`、`card_serial`、`user_phone_number`、`qr_code`、`consume_way`、`consume_time`、`indent_id`、`consume_money`、`calories` 等）与路径（`paper_output/...`）的下划线是名称的一部分，**保留原样、正体**，不是数学下标，不得误改。

### 2026-08-24 追加（优惠券赛题实测）

- **正文数学下标必须 Word 真下标**（`w:vertAlign=subscript`），基字母斜体 TNR、下标字母斜体 TNR、下标数字/逗号正体；`_` 字符一律删除（数学下标场景），正文扫描 `_` 残留应 0。
- **上标/下标中的英文单词（buy/recv/hist 等缩写）正体，单字母变量斜体**；修复时勿把 `sup/sub` 里的所有字母一刀切斜体（曾把 `N^buy` 的 buy 误斜体）。
- **表格中的希腊字母同样必须 TNR 斜体**（表 11 扰动方案“收缩强度κ”、表 12 表头“κ”等）；含“中文+希腊”混合 run 需拆分，希腊字符单独斜体 run，中文保持正体。
- **中文引号字符走 ascii/hAnsi 字体通道**：引号 run 仅设 `eastAsia=宋体` 不够，若 ascii/hAnsi=Times New Roman，WPS/Word 会把 “ ” 渲染成 TNR 样式；正确做法是把引号字符拆为独立 run 并设 ascii/hAnsi/eastAsia 全宋体 + `hint=eastAsia`。
- **正文行内符号自动修复脚本注意幂等与覆盖**：`fix_subscripts`/`normalize_symbols` 类脚本只处理正文（排除附录/题注/参考文献/AI 声明/代码），且处理含符号段落；兜底 `_` 正则字符类不要含全角标点（会把“，”吞进下标）。

### 2026-08-28 追加（组合字符检查，防漏检）

- **组合字符变量必须按组合边界拆 token 检查**：p̂/r̃（含 U+0302/U+0303 组合符）与下标合并成单一 run（如 “p̂i”“r̃i”）时，单字母 run 正则匹配不上会漏检；`verify_math_italic` 的 `check_combining` 按组合边界拆分（p̂i → p̂、i），p̂/r̃ 与下标字母（i、j）必须 TNR 斜体、下标字母必须 subscript 斜体——**正文与表格统一执行，终检必跑**。
- **A/B 测试是术语标签**：A、B 正体合理，检查需豁免 “A/B”（否则误报 VAR_NOT_ITALIC）。

## 上下标规则（汇总）

> 2026-08 追加：把散落在“行内公式”及各追加节的上/下标规则合并为唯一权威清单；正文与公式统一执行，终检必跑。

### 字符格式判定

| 上/下标内容 | 格式 | 示例 |
|---|---|---|
| 单字母变量（基字母/组合字符 p̂、r̃） | TNR 斜体 + Word 真上/下标 | T_max、N_t、p̂_i、β^x |
| 小写希腊字母 | TNR 斜体 | ε_t、μ_b、δ_max |
| 数字 | TNR 正体 + Word 上/下标格式 | k1、k2、E0、de²、de³、10⁻³ |
| 逗号等标点 | 正体 | P_{i,j} |
| 英文单词缩写（buy/recv/hist/supp 等） | TNR 正体 | N^buy（勿把 buy 斜体） |
| 函数名 | 正体 | min、max、argmin |

### 正文行内（硬性门禁）

- 数学下标必须 Word 真下标（`w:vertAlign=subscript`）：基字母斜体 TNR、下标字母斜体 TNR、下标数字/逗号正体；**禁止 `_t` 普通文本**，`_` 字符一律删除，正文扫描 `_` 残留应 0。
- 上标/下标数字必须 Word 上/下标格式（de²、de³、10⁻³），禁止普通文本 “de2”“de3”“10-3”。
- 上/下标中的英文单词缩写正体、单字母变量斜体；勿把 sup/sub 内全部字母一刀切斜体（曾把 N^buy 的 buy 误斜体）。
- 函数自变量写法 `y(t)=g(t)+s(t)+h(t)`：括号内 t 斜体但**不改下标**（函数写法，非数学下标）。
- 字段名（wallet_id、card_serial、qr_code、consume_way 等）与路径（paper_output/...）的下划线是名称一部分：保留原样、正体，不是数学下标，不得误改。
- 组合字符变量（p̂/r̃ 含 U+0302/U+0303）与下标合并成单一 run（p̂i、r̃i）时按组合边界拆 token：p̂/r̃ 与下标字母必须 TNR 斜体、下标字母必须 subscript 斜体——正文与表格统一执行，`verify_math_italic` 的 `check_combining` 必跑。
- “变量+下标”合并 run（如 zi）拆成 z（斜体）＋i（下标斜体）；正则用 `(?<![A-Za-z])zi(?![A-Za-z])`（前后非 ASCII 字母）。

### 公式内（MathType/OMML/LaTeX 图片）

- 变量（单字母，含下标）与小写希腊字母 TNR 斜体；**变量下标斜体、数字下标正体**；函数名/数字/括号正体。
- 相邻符号/下标用 `\,` 分隔（`\Delta P_{i,j}\,S_i\,x_{i,j}`、`\beta_{x}^{\top}\,z_{i}`），防下标粘连误判。
- 重建公式时对照正文上下文核对上下标内容；维护“公式编号 ↔ LaTeX/内容 ↔ 正文出处”对照表。

### 自检覆盖

- `work/audit_formulas.py`：公式表两格结构/无边框/无图片/括号正体；
- `work/verify_math_italic.py`（`check_combining`）：正文与表格的组合字符变量+下标斜体；
- 正文 `_` 残留扫描 = 0；`scan_cites_now.py`：引用上标只含 [n]、正文正常字号。

## 希腊字母与英文斜体（显式规则）

### 希腊字母（一律 Times New Roman 斜体）

- 小写：α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ τ υ φ χ ψ ω（含 ϑ ϕ ϵ ϖ ς）；
- 大写：作为变量/符号时同样 TNR 斜体（如 ΔP、Σ 作变量时）；作算子（求和 Σ、连乘 Π）时正体；
- 出现位置：正文、公式、图表标注、符号说明表、参考文献一律统一——**Times New Roman 斜体**，不得用宋体希腊字符、不得正体（`audit_greek.py` 逐 run 核对）。

### 英文字母（变量斜体、单词正体）

- **斜体（TNR 斜体）**：作为数学变量的单个/组合字母，含下标与上标——T、P、K、d、e、W、E、f、n、M、Tmax、Tc、Pmax、Topt、Pindent、Ae、Dhole、Lbond、δmax、σs、E0、k1、k2 等；
- **正体（TNR 正体）**：英文单词与函数名——Bootstrap、Von Mises、Shapiro–Wilk、Winkler、MATLAB、Python、Chow、polyfit、min、max、arctan、cos、tan、exp、ln 等；
- 数字与单位一律正体（N·m、MPa、kN、GPa、mm²、10⁻³、0.25、500）；
- 中文一律宋体正体（不得把中文放进斜体 run；斜体 run 中混入中文需拆分）。

### 检查方法

- `python work/audit_greek.py "<文件>"`：希腊字母字体/斜体审计（0 不达标为通过）；
- `python work/audit_fonts_broad.py`：英文/数字 ascii 字体审计（应为 TNR，无宋体残留）；
- 抽样 PDF 渲染复核：肉眼核对正文、公式、题注中的希腊字母与英文变量/单词。

## 2026-08-17 追加

- **正文/表格/题注所有西文、数字、希腊字符一律强制 Times New Roman**；中文一律宋体（TNR 无中文字形，不得试图中文也用 TNR）。
- **`w:hint="eastAsia"` 只能加在含中文字符的 run 上**：希腊字母（ε φ θ Φ Θ β λ 等）与中文引号属于“歧义字符”，若 run 带 hint=eastAsia，Word/WPS 会用 eastAsia 字体（宋体）渲染希腊字母，导致“希腊不是 TNR”。纯西文/希腊/数字 run 不设 hint。
- 变量与希腊字符必须**真斜体**（Times New Roman Italic），公式图片内部同样要真斜体（见 formula-generation.md 的 LaTeX 方案）。
