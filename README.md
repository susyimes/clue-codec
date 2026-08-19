# Clue Codec

[![Verify specification](https://github.com/susyimes/clue-codec/actions/workflows/verify.yml/badge.svg)](https://github.com/susyimes/clue-codec/actions/workflows/verify.yml)

Clue Codec 是一种面向任务判决、保留来源指针的有损派生状态格式。它试图让不同模型或 Agent 传递紧凑、类型化、可去重和可恢复的状态，而不是传递全文、隐藏思维链或不可审计的跨模型向量。

> A draft specification for task-bound, provenance-preserving state compression across AI agents.

完整规范：[`clue-codec.md`](clue-codec.md)

## 当前状态

- 版本：`v0.2`
- 规范：`draft / documented`
- 实现：尚未随仓库提供 parser、codec linter、canonicalizer 或状态机
- 实验：尚未完成等任务、等预算 benchmark
- 互操作：两个独立实现通过 golden fixtures 前，不宣称 interoperable

仓库中的 `scripts/check_spec.py` 只检查规范文档自身的编码、章节、围栏和关键合同完整性；它不是 Clue Codec 实现，也不提升上述成熟度状态。

## 核心边界

- 先绑定可判真的任务 Atom，再决定什么值得进入派生状态。
- Atom、Entity、Evidence、Constraint、StateOp、Gap 与 Verdict 严格分型。
- EvidenceRef 绑定稳定引用、内容哈希、selector、抓取时间和依赖组。
- Patch 绑定身份、序号、基线 revision/hash 与结果 revision/hash。
- `StateOp` 只使用幂等的 `set/add/remove`，不使用 toggle。
- 默认数字只是 producer-local heuristic；只有显式校准 profile 才能解释为 nats。
- STATE 永不替代权威正文；精确措辞必须回到校验过哈希的来源。

## 文档结构

规范包含：

- v0.2 紧凑文本 EBNF 与 canonicalization；
- Snapshot/Patch 状态机、幂等、去重、乱序和恢复；
- 分数、校准、依赖组和判决 policy；
- EvidenceRef 与不可信解引用边界；
- 完整 packet 样例、错误模型、GroupX 集成边界；
- 语法、状态、证据、任务保真与成本验证门槛；
- 可直接粘贴给模型的 STATE-only 系统提示。

## 校验

需要 Python 3.10 或更高版本：

```bash
python scripts/check_spec.py clue-codec.md
```

当前发布文件：

- 975 行
- 40,050 UTF-8 字节
- SHA-256：`1c7e59ccbfbf32d654fead78462505cb604c501c211d3ca3de3b1cd0e693d891`

## 参与修改

规范变更应同时维护语义、EBNF、错误模型、样例和验证门槛。若实现尚未交付或 benchmark 尚未完成，请勿把状态从 `documented` 提升为 `probed`、`verified` 或 `interoperable`。

## License

[MIT](LICENSE)
