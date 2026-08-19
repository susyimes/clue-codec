# LAIN-agreement v0.1（铃音的记忆写入协议）

> 状态：`draft`，研究原型规格，尚未 benchmark  
> 前身：Clue Codec v0.2（已归档于 `archive/clue-codec-v0.2.md`）  
> 日期：2026-08-19

LAIN-agreement 是一个信息学协议：把信息写成碎片化、线索性、通用符号化的高压缩形式。同一套写法既用于 Agent 的记忆写入，也用于 Agent 之间的传递。读端解读时，凭共享先验**大致反解**，凭**检索联网**做更精确的反解。

---

## 0. 核心决定

1. **这是信息层协议，不绑定用途。** 记忆写入与消息传递是同一编码的两个应用 profile；协议只定义信息的写法与反解规则。
2. **反解是特性，不是错误。** 前身规范要求"不从线索文本反向补写原文"；本协议反转该公理：碎片就是为了被反解而写的。反解按保真度分层（第 4 节），冒充精确才是错误。
3. **三层共享字典。** 压缩依赖写读双方共享的三种资源：读端模型的世界先验 `K`、可检索的网络与语料 `W`、本协议符号表 `Σ`。写入的是这三层字典里的坐标，不是内容本身。
4. **碎片独立，残缺合法，追加不改。** 一行一碎片，单行可独立解读；不确定与缺口如实写入；修正靠追加新碎片，不改旧行。
5. **语法松弛。** 读端是模型，不是解析器。协议规定闭类符号的语义，不规定字节级文法；哈希、去重、状态机等强合同全部移入可选的严格模式（第 7 节）。
6. **线索不冒充原文。** 精确措辞、数字、引文默认经检索或回源获得；由先验重建出的内容必须可被识别为重建。

## 1. 信息目标

前身的目标是：

```text
max I(clue ; decision)   同时保持   H(source | clue) 很大
```

本协议修正为：给定读端先验 `K` 与检索能力 `W`，对信息 `x` 写出 `s`，使

```text
minimize   cost(s)                              # 目标 tokenizer 下的 token 数
subject to fidelity(decode(s | K), x)    ≥ α    # 大致反解
           fidelity(decode(s | K, W), x) ≥ β    # 检索联网反解
```

推论：

- 一条好线索像一条好搜索词：极短，但在 `K∪W` 中足够独特，能唯一定位到 `x`。
- 压缩质量不由字符数决定，而由"每 token 的可定位性"决定。
- `W` 中已存在的公开信息，只值一个检索键；`W` 中不存在的私有信息（内部决定、本地事件、未发表的想法），碎片必须自足到 L1 可反解。这是写入端最重要的成本判断。

## 2. 碎片模型

```text
碎片 = 类型符 + 内容线索 + 标记
```

- **一行一碎片。** 无包级状态机；单行脱离上下文仍应可大致解读。
- **允许残缺。** 印象可以模糊（`~`），缺口如实声明（`?`），不硬补。
- **append-only。** 后写的碎片可以反对、修正、覆盖先写的，但不改写历史行。
- **双向。** 反解产物可以再压缩为碎片；这是编解码器，不是单向格式。

## 3. 通用符号表 Σ

### 3.1 类型符（行首，闭类）

| 符 | 名 | 写什么 | 例 |
| --- | --- | --- | --- |
| `!` | 断言 | 成立或发生的事 | `! 命名政策: 官名不同即非同代 ^openai naming policy` |
| `.` | 状态 | 某物当前的样子 | `. 判决 倾向未发布 ~7` |
| `>` | 因果 | 由此及彼，可链 | `> 缺预算 > 延期Q4` |
| `+` | 支持 | 对命题的正向证据或立场 | `+ 传闻属实 ~4 ^泄露截图` |
| `-` | 反对 | 负向证据或立场 | `- GPT-6本周官宣GA ~2 ^官方索引` |
| `?` | 缺口 | 未知、待查、待验证 | `? Astra与GPT-6的官方关系` |
| `~` | 印象 | 模糊、可能失真的碎片 | `~ 词形近似 arc agi 可能记反` |
| `=` | 命名 | 起短名（词典行） | `= G GPT-6` |
| `^` | 键 | 检索键或来源指针 | `^ blackboard://story/half-inch-tea` |

行首符号之后是自然语言内容线索，按需混用中英文与缩写。读端是模型，无需正式文法。

### 3.2 行内标记

| 标记 | 义 | 说明 |
| --- | --- | --- |
| `@…` | 时间/空间锚 | `@26-08-18`、`@夜`；相对时间相对最近的锚解析 |
| `#…` | 主题域 | 提示反解时应检索的领域 |
| `~d` | 置信度 | `d∈0–9`，写端局部粗值；不是概率，不跨写端比较 |
| `^…` | 行内检索键 | 到分号或行尾为止 |
| `*` | 重要度 | 可叠加：`*`、`**` |

行首的 `~` 是类型符（印象）；行内紧跟数字的 `~d` 是置信标记，二者按位置区分。

### 3.3 扩展规则

- 类型符是闭类，不得自造；符号表达不了的信息退回自然语言明文。
- 应用可在 `#` 域内约定领域词表（开类），但结构符号不因领域而变。

## 4. 反解光谱

碎片携带的键决定它支持的反解层级：

| 层 | 名 | 依赖 | 得到什么 |
| --- | --- | --- | --- |
| L0 | 直读 | `Σ` | 符号骨架与字面内容 |
| L1 | 先验反解 | `K` | 模型世界知识扩展出的近似原意 |
| L2 | 检索反解 | `W` | 凭 `^` 键或行内独特词组检索回收的细节 |
| L3 | 回源核对 | 哈希指针 | 字节级锁定的权威原文（严格模式） |

反解纪律：

1. 反解输出分三区：**直读**、**先验重建**、**检索获得**；重建不得冒充引用。
2. 精确措辞、数字、引文默认走 L2/L3；从 L1 生成的精确值必须携带 `~` 或明示为推断。
3. 检索结果与旧碎片冲突时，以检索为准，并追加修正碎片记录冲突；不修改旧行。
4. 无键碎片最高只承诺 L1；带 `^` 键承诺 L2；带 `^sha256:…` 承诺 L3。

## 5. 写入规则

1. 只写三类内容：**判决相关的增量**、**世界坐标**（可检索键）、**`W` 中不存在的私有信息**。
2. 不写读端先验能免费重建的部分：背景、常识、修辞都不值 token。
3. 残缺照写：模糊用 `~`，未知用 `?`；宁可留缺口，不用先验硬补。
4. 名词第 3 次重复再用 `=` 起短名；该阈值是启发式，按目标 tokenizer 实测调整。
5. 修正、撤回、反转立场：追加新碎片，不改历史行。
6. 自检：拿掉上下文，问"一个不知情的模型加一个搜索引擎，能否凭这一行回到信息本身"。不能，补键或补内容；能，再检查还能删什么。

## 6. 应用 profile

### 6.1 传递（Agent → Agent）

包 = 头行 + 若干碎片行：

```text
L/0.1 @<日期锚> #<主题>
<碎片行>…
```

头行必带：提供版本、时间锚与域。相对时间（"本周""昨夜"）只相对头行锚解析。

### 6.2 记忆写入（Agent → 自身记忆）

碎片直接追加进宿主的记忆流，头行可省（运行时自带时间与上下文）。衰减、激活、再巩固属于运行时（Cue Trace Runtime 一类系统）的职责，不属于编码层。

## 7. 严格模式（可选）

需要审计、去重、互操作的场景可以升级：

- `^sha256:<64hex> <ref>`：字节锁定的来源指针（L3）；
- 碎片 ID、包哈希、幂等去重、基线校验等强合同。

前身 Clue Codec v0.2（`archive/clue-codec-v0.2.md`）是该方向的最大化设计，可整体作为严格模式 profile 引用。v0.1 默认不要求其中任何机制。

## 8. 样例

### 8.1 事实题：GPT-6 是否本周官宣 GA

```lain
L/0.1 @26-08-18 #GPT-6本周是否官宣GA
- GPT-6于[08-24,08-30]内官宣GA ~2 ^openai官方发布索引
! 命名政策: 官名不同即非同代 ^openai naming policy
? Astra与GPT-6的官方关系
. 判决 倾向未发布 ~7
```

5 行，约 230 字节；前身同题样例为 16 行、约 1500 字节，其中约四分之一是十六进制哈希。两个 `^` 键在 L2 反解出精确条文；需要审计时升级 L3。

### 8.2 叙事题：状态快照

```lain
L/0.1 @夜 #半寸茶
. 他睡 蛾睡 屋暗 月静
! 未完之事 不必今夜完成 *
^ blackboard://story/half-inch-tea
```

故事全文凭 `^` 回收；氛围与文采由 L1 重建，重建不冒充原文。

### 8.3 记忆写入：残缺概念

```lain
~ 词形近似 arc agi 可能记反 ~3 #概念恢复
? 该概念的实际内容
```

两行追加进记忆。日后外部提示出现时，`arc agi` 既是旧痕迹，也是检索键。

## 9. 与前身的差异

| 维度 | Clue Codec v0.2 | LAIN-agreement v0.1 |
| --- | --- | --- |
| 公理 | 不得从线索反解原文 | 反解是协议存在的意义 |
| 保真手段 | 密码学（哈希锁定） | 可定位性（先验 + 检索），哈希可选 |
| 语法 | EBNF + 字节级 canonicalization | 闭类符号语义，文法松弛 |
| 增量 | Patch / 状态机 / 去重 / 回滚 | append-only 碎片 |
| 数值 | 校准 profile 与 nats | `~d` 粗置信，不冒充概率 |
| 体量 | 同题样例约 1500 字节 | 约 230 字节 |

保留的遗产：线索不等于摘要、不伪装精度、来源可回溯（作为 L2/L3 层级）。

## 10. 度量与验证门槛

- **成本**：目标 tokenizer 的 token 数、UTF-8 字节。
- **可定位性**：以碎片为查询的检索命中率——键是否真能回到源。
- **反解保真**：等 token 预算下，读端分别持原文、普通摘要、LAIN 碎片作答同一任务，对照判决准确度与引用正确率。
- **跨模型**：不同家族模型互写互读的反解一致性。

当前状态：以上均未系统测量；"高压缩"目前基于样例观察，等预算 benchmark 完成前不作为结论宣称。

## 11. 可粘贴系统提示

写端：

```text
Write LAIN/0.1 fragments, one per line. Line-initial type symbols:
  ! fact   . state   > causal   + pro   - con
  ? gap    ~ impression   = intern-name   ^ retrieval-key
Inline markers: @time-anchor  #topic  ~0-9 confidence  ^key  * importance.
Rules: one fragment per line, independently readable. Write only
decision-relevant deltas, world coordinates (retrieval keys), and
private facts the web cannot recover. Never restate what the reader's
prior already knows. Keep gaps (?) and fuzz (~) honest instead of
filling them. Append corrections; never rewrite old lines.
Test each line: could an uninformed model plus a search engine get
back to the information from this line alone?
```

读端：

```text
Decode LAIN/0.1 fragments in three layers and label your output:
direct-read (symbols and literals), prior-reconstruction (your own
knowledge expanding the cues), retrieved (content recovered via ^ keys
or distinctive phrases). Reconstruction must not be presented as
quotation. Exact wording, numbers and citations require retrieval (L2)
or hash-verified sources (L3). On conflict between retrieval and old
fragments, trust retrieval and append a correction fragment.
```

---

## 最短规格

> 把信息写成碎片化、线索性、通用符号化的高压缩形式；公开的信息只值一个检索键，私有的信息写到先验可反解；读端凭共享先验大致反解，凭检索联网精确反解，凭哈希回源核对；残缺与不确定如实入行，修正只追加、不改写。
