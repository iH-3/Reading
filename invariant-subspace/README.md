# Hilbert 空间不变子空间问题

Claude (Anthropic) 的 [A counterexample to the invariant subspace problem on ℓ²](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf) 在复数平方可和序列空间上构造了一个收缩算子。每个非零向量的多项式轨道都稠密，因此该算子没有非零真闭不变子空间。

研读于 2026-12-15。底本为 [anthropics/formal-math @ 6bb031d7](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces)，含[论文源稿](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.tex)、[形式命题](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Statement.lean)、[证明入口](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Solution.lean)与[形式化差异说明](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/DEVIATIONS.md)。原文末尾将证明产生日期记为 2026-11-14。

## 阅读顺序

1. 先读[讨论记录](raw/discussion.md)，从一个三维块和两种失败的极限论证入手。
2. 对照[讲义](lecture/guide.pdf)（[TeX](lecture/guide.tex)）复原证明。先看第 1、5 页，明确要得到的矩阵元估计，再读中间三页。
3. 用[题册](teaching/problems.pdf)（[TeX](teaching/problems.tex)）独立重建各步。仅 2(b)、3(b)、4(b)、5(c) 附提示。核对时使用[详解](teaching/solutions.pdf)（[TeX](teaching/solutions.tex)）。

| 原文 | 问题 | 讲义页 | 习题 |
| --- | --- | --- | --- |
| §§1–2 | 为什么要研究二阶消失的多项式？ | 1 | 1 |
| 引理 3.1、3.2(a) | 如何用极小扰动接长幂零链？ | 2 | 2、3(a) |
| 引理 3.2(b)(c) | 如何从首槽到达末槽，又让两端独立作用？ | 3 | 3(b)、4 |
| §§4–5 | 怎样选择路径、合并选择并取极限？ | 4–5 | 5、6 |

预备知识包括正交投影、有限维紧性、算子范数与多项式演算。题 1(a) 的补充问使用 Baire 定理。三份源稿可分别用 XeLaTeX 编译，需安装 Noto Serif CJK SC。形式化部分核对了命题及证明接口，未在本地重建 Lean 工程。
