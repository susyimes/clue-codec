# LAIN-agreement（铃音的记忆写入协议）

[![Verify specification](https://github.com/susyimes/LAIN-agreement/actions/workflows/verify.yml/badge.svg)](https://github.com/susyimes/LAIN-agreement/actions/workflows/verify.yml)

<p align="center"><img src="assets/lain.jpg" width="480" alt="lain — unofficial fan art"></p>
<p align="center"><sub>非官方二次创作图（AI 生成）· serial experiments lain © NBCUniversal Entertainment Japan</sub></p>

LAIN-agreement 是一个信息学协议：把信息编码为碎片化、线索性、通用符号化的高压缩形式。同一套编码既可用于 Agent 的记忆写入，也可用于 Agent 之间的信息传递；解读时可以由读端从符号本身大致反解，也可以借助检索与联网做更精确的反解。

> An informatics protocol: information as fragmented, cue-like, universally symbolic, highly compressed writing — approximately self-decoding, and recoverable further via retrieval.

名字致意 Serial Experiments Lain：记忆存在于 Wired 之中，凭线索随时重新进入。

完整规范：[`LAIN-agreement.md`](LAIN-agreement.md)

## 一眼看懂

```lain
L/0.1 @26-08-18 #GPT-6本周是否官宣GA
- GPT-6于[08-24,08-30]内官宣GA ~2 ^openai官方发布索引
! 命名政策: 官名不同即非同代 ^openai naming policy
? Astra与GPT-6的官方关系
. 判决 倾向未发布 ~7
```

读端有四级解法：直读符号骨架（L0）；用自身世界知识大致反解（L1）；拿 `^` 键与独特词组检索联网精确反解（L2）；需要审计时用哈希指针回源核对（L3，严格模式）。

## 设计要点

- 三层共享字典：模型先验 `K`、网络 `W`、符号表 `Σ`——写坐标，不写内容。
- 公开信息只值一个检索键；私有信息写到先验可反解。
- 碎片独立、残缺合法、append-only；语法松弛，读端是模型不是解析器。
- 好线索像好搜索词：压缩质量 = 每 token 的可定位性。
- 哈希回源、去重等强合同不属于协议本体，仅在可选的严格模式（L3）中使用。

## 仓库结构

- [`LAIN-agreement.md`](LAIN-agreement.md) — v0.1 规范
- [`sample/`](sample/) — 真实来源的编码样例
- [`experiments/`](experiments/) — 协议验证实验记录（§10 门槛证据）
- [`archive/`](archive/) — 已归档的历史文档
- [`scripts/check_spec.py`](scripts/check_spec.py) — 规范文档结构与内嵌样例的 lint

## 相关项目

- [LAIN-memory](https://github.com/susyimes/LAIN-memory) — 铃音的记忆运行时：可运行的 Agent 记忆引擎（`cueweave`），与本协议构成编码层 / 运行时层的互补分工。

## 状态

`draft`。编解码器实现、运行时与等预算 benchmark 均未交付；"高压缩"当前基于样例观察，不作为结论宣称。

## 校验

需要 Python 3.10 或更高版本：

```bash
python scripts/check_spec.py LAIN-agreement.md
```

## License

[MIT](LICENSE)
