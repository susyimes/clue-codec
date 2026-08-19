# Sample

真实来源的 LAIN v0.1 编码样例。

## gpt-5.6-evals-challenging-prompts.lain

- 来源：[GPT-5.6 System Card §3.1.1 Evaluations with Challenging Prompts](https://deploymentsafety.openai.com/gpt-5-6/evaluations-with-challenging-prompts)（发布于 2026-07-09）
- 编码日期：2026-08-19
- 体量：10 行、951 字节；原文章节正文加数据表约 3.3KB
- 取舍：评测口径与 gore 类别的异常下滑写入 packet（判决相关增量），全表 8 类 × 7 模型分数只留头行 `^` 键，走 L2 检索反解回收

## why-we-think-2025-05-01.lain

- 来源：[Lilian Weng, Why We Think](https://lilianweng.github.io/posts/2025-05-01-thinking/)（2025-05-01）
- 编码日期：2026-08-19
- 体量：19 行、2047 字节；源文抓取约 55.7KB
- 取舍：只写综述骨架、反直觉结论（自纠正箱外失败、C 监视器入 RL 会隐匿奖 hack、测试时≠预训练 1:1、拒采控长负缩放）与可检索坐标；Kahneman/CoT 通识与参考文献表走 L1/L2
- 已验证：L1 跨模型盲测反解通过（编码主张恢复 19/19）；L2 键解析 7/7、19 行 0 推翻；等预算 QA 与普通摘要打平级且零失真、每字节得分高 25%——三项实验见 [`experiments/`](../experiments/)
