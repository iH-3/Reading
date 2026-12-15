# 张量几何上手练习 · 第 01 批

本目录保存可直接试做的原始习题与详解，不替换已有的[教学题册](../../../teaching/problems.pdf)及[逐题详解](../../../teaching/solutions.pdf)。本批 8 题，先侧重计算与证明工具，不以应用定理或原文全证明为先修。

- [习题](problems.md)：5 道基础题、3 道进阶题。仅进阶题附提示或渐进设问。
- [逐题详解](solutions.md)：题号一致，列出局部映射、核验边界条件，并区分谱下界与实际构造成本。

建议先做 E01–E03、A01，再做 E04 和 A02，最后做 A03–A04。会用矩阵秩、张量积和初等同余即可开始；A04 用到多项式插值，由详解给出。

| 题号 | 要练习的工具 | 原文定位 |
| --- | --- | --- |
| E01–E02 | 标签坐标、展开矩阵、切割秩、局部限制 | E 引言；A §2 开头 |
| E03–E04 | 逐站点直和、普通和、线网价格与目标价格 | E 引言：Euclidean prices；Why a spectral point is needed |
| A01–A02 | 模 2 可逆性、条目范数、子式与秩下界的比较 | A §2：Rank under a norm error and a divisible error |
| A03–A04 | 多项式证书的全参数上界、二进分母、求值提取系数 | A §16：Polynomial certificate 与 Modular obstruction 证明中的截断和插值（A04 另作模 3 练习） |

E：[OpenAI，Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex)。A：[OpenAI，Arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)。链接固定到本批核对的上游提交。题目所举的低维例子和简化估计是练习，不视为对原文主定理的独立验证。
