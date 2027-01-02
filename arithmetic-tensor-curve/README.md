# 算术张量曲线 · 从张量价格到商栈

研读 OpenAI, *The arithmetic tensor curve and the zeros of Euler products*（第一卷，2026-12-30 版）。[原文 PDF](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.pdf) · [原文 TeX](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex) · [系列导读](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex) · [固定版本 a2bbc6f](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185)

先在一条截面带上指定消失条件，再到另一个位置评价。为什么这个映射能分辨两个位置？怎样把它变成能作代换的交换方程？最后取商时为什么要保留自同构？这份笔记以第一卷 §§2–10、§§16–21 为主，回查前置论文中的范畴实现和局部方程。谱公式用于区分秩与次数，后卷只交代接口。

## 阅读顺序

1. [原始问题、构造核对与更正](raw/discussion.md) 保留提问次序、原文定位、有限模型和待研究问题。
2. [阅读笔记](lecture/guide.pdf) · [TeX](lecture/guide.tex)。若只想先看曲线，建议先读第 1、13、17、18 页，再回头补第 5–12 页的算术输入。
3. [研读题册](teaching/problems.pdf) · [TeX](teaching/problems.tex)。六题按构造次序排列，难问附提示。
4. [逐题详解](teaching/solutions.pdf) · [TeX](teaching/solutions.tex)。含宽度临界值、非既约仿射测试与高斯数域的分裂、惰性及分歧算例。

| 讲义 | 核验的问题 | 对应习题 |
| --- | --- | --- |
| 1–4 | 同一价格如何兼容各处的估计，为什么还要引入割的高度 | 2(c) |
| 5–7 | 如何构造区间丛、整态射、阿贝尔包与局部专化 | 1 |
| 8–10 | 如何将字母表、数字方程和截面数组放入同一算术系统 | 2 |
| 11–13 | 消失核、水平截面、位置评价各自的秩如何计算 | 3、4 |
| 14–16 | 共同标记、素数轨道、联合坐标、测试与拉回如何衔接 | 5 |
| 17–18 | 如何证明相等关系传递，如何在商栈上读出周期与分歧 | 5、6 |
| 19 | 截面次数、常系数全局截面和后卷上同调有哪些区别 | 3(c) |

## 专题合读 · 接在第 6 题之后

[首返周期能看出分歧吗？](lecture/return-periods.pdf) · [TeX](lecture/return-periods.tex) · [问题与核验](raw/return-periods.md) · [复算脚本](raw/check_return_periods.py)

同一素数 2741 上方，两个七次域都有三条短轨道和一条长轨道，但只有一边的长轨道发生分歧。第 2–3 页说明为什么任意有限换底后的合并周期仍然相同；第 4–6 页改数相容见证，给出一次分支计数与局部最优测试界。

[七张覆盖片要读到几次矩？](lecture/sheet-moments.pdf) · [TeX](lecture/sheet-moments.tex) · [问题与核验](raw/sheet-moments.md) · [复算脚本](raw/check_sheet_moments.py)

专题合读 05 延续上面的两个七次域。表示、常向量和内积在实数上完全相同，但在分解群不变子空间上，三次矩的平方范数分别是 $5/2$ 和 $13/4$。第 5–6 页给出一般有限群的共同不动点反演和两套三十片的反例。

[二元测试何时首次失效？](lecture/sheet-thresholds.pdf) · [TeX](lecture/sheet-thresholds.tex) · [问题与核验](raw/sheet-thresholds.md) · [复算脚本](raw/check_sheet_thresholds.py)

专题合读 06 证明：二元测试对所有有限可解群在二十九片以内足够，而三十片首次失效。对剩余特征三的局部分解群，临界值是八十片。第 2 页给出恢复步骤，第 7 页分别在 $\mathbf Q_2$ 和 $\mathbf Q_3$ 上实现这两组反例。

[逐域计数相同，换底能看出什么？](lecture/stabilizer-ranks.pdf) · [TeX](lecture/stabilizer-ranks.tex) · [问题与核验](raw/stabilizer-ranks.md) · [复算脚本](raw/check_stabilizer_ranks.py)

专题合读 07 接第 18 页的商栈构造，改用有限域的 étale 拓扑。两个商栈逐域各有四类挠子，二次扩张后像分别有两类和一类。第 3–5 页给出固定测试的最优次数与自适应测试的平方根界。

## 文献代号与核验范围

| 代号 | 本次查阅的原文位置 |
| --- | --- |
| A | [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L243)，同步比较的早期形式 |
| H | [The Riemann hypothesis for elliptic curves over Q and their symmetric powers](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27502-L27616)，第 4 章的度量和第 5 章的[范畴实现](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31606-L31705) |
| S | [Synthetic arithmetic cohomology I. Construction and Riemann–Roch](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L14312-L14361)，兼容限制与[谱次数公式](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L17363-L17375) |
| I、G | [第一卷 §21](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26446-L26522) 及 [I–XXIX 系列导读](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L220-L260) |
| IV | [第四卷定理 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L147-L171)，核对系数取对偶和各次重数的符号 |

讲义中的深层定理按预印本引用。核验包括比对定义、假设、对象类型和映射方向，复算文内例子及部分推导。没有独立复证全部前置定理和系列的数论结论。按第一卷的约定，曲线包括商、时间作用及标记算术。商单独恢复次数、代数栈可表性均超出其断言。

## 与仓库已有材料的关系

[张量几何](../tensor-geometry/) 介绍价格和同步比较。[合成算术上同调](../synthetic-arithmetic-cohomology/) 讨论如何利用截面和限制建立上同调。本篇补上从共同算术系统到位置预层及商栈的构造。

主讲义、题册与详解三份 TeX 可独立用 XeLaTeX 编译两遍，字体为 Noto Serif CJK SC 和 Noto Sans CJK SC。页底链接定位到同一提交的原文源码。
