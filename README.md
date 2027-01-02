# Reading · 数学文献研读

按文献类别分目录。同一主题的相关论文合读，保留讨论、讲义和教学问题之间的对应关系。

| 专题 | 原始数据 | 讲义稿 | 教学稿件 |
| --- | --- | --- | --- |
| [张量几何](tensor-geometry/) | [简化清单](tensor-geometry/raw/theory-map.md) · [短置换与对角论证](tensor-geometry/raw/tensor-routing.md) · [谱比较与转移](tensor-geometry/raw/tensor-comparison.md) · [恒等式与误差](tensor-geometry/raw/tensor-identities.md) · [局部编码](tensor-geometry/raw/tensor-reciprocity.md) · [讨论记录](tensor-geometry/raw/discussion.md) · [ATG 续读](tensor-geometry/raw/atg.md) · [ATG 审查](tensor-geometry/raw/atg-methods.md) · [凸对偶审查](tensor-geometry/raw/tensor-duality.md) · [分块与条件熵](tensor-geometry/raw/tensor-transfer.md) | [理论与技术总览](tensor-geometry/lecture/theory-map.pdf) · [短置换、开放端口与对角论证](tensor-geometry/lecture/tensor-routing.pdf) · [谱比较、网络压缩与算术转移](tensor-geometry/lecture/tensor-comparison.pdf) · [支撑函数与精确恒等式](tensor-geometry/lecture/tensor-identities.pdf) · [局部编码与对偶校验](tensor-geometry/lecture/tensor-reciprocity.pdf) · [本科导论](tensor-geometry/lecture/intro.pdf) · [理论综述与导读](tensor-geometry/lecture/guide.pdf) · [算术张量几何概述](tensor-geometry/lecture/atg.pdf) · [ATG 简化方法](tensor-geometry/lecture/atg-methods.pdf) · [凸对偶与多线交叉](tensor-geometry/lecture/tensor-duality.pdf) · [分块与条件熵](tensor-geometry/lecture/tensor-transfer.pdf) | [题册](tensor-geometry/teaching/problems.pdf) · [逐题详解](tensor-geometry/teaching/solutions.pdf) |
| [Hilbert 空间不变子空间问题](invariant-subspace/) | [讨论记录](invariant-subspace/raw/discussion.md) | [反例构造与证明](invariant-subspace/lecture/guide.pdf) | [题册](invariant-subspace/teaching/problems.pdf) · [逐题详解](invariant-subspace/teaching/solutions.pdf) |
| [合成算术上同调](synthetic-arithmetic-cohomology/) | [讨论记录](synthetic-arithmetic-cohomology/raw/discussion.md) | [从截面到上同调与导出零点](synthetic-arithmetic-cohomology/lecture/guide.pdf) | [题册](synthetic-arithmetic-cohomology/teaching/problems.pdf) · [逐题详解](synthetic-arithmetic-cohomology/teaching/solutions.pdf) |
| [算术张量曲线](arithmetic-tensor-curve/) | [讨论与核验](arithmetic-tensor-curve/raw/discussion.md) | [从张量价格到商栈](arithmetic-tensor-curve/lecture/guide.pdf) | [题册](arithmetic-tensor-curve/teaching/problems.pdf) · [逐题详解](arithmetic-tensor-curve/teaching/solutions.pdf) |

## 专题合读

[从有限切割秩读出椭圆方程的上同调](synthetic-arithmetic-cohomology/lecture/torsion-cuts.pdf) · [问题与核验](synthetic-arithmetic-cohomology/raw/torsion-cuts.md) · [TeX](synthetic-arithmetic-cohomology/lecture/torsion-cuts.tex)。把张量几何的有限码切割用于合成算术上同调研读稿的椭圆曲线模型，区分整矩阵与全部坐标子矩阵的恢复。

[平移纤维的最小检测层级与障碍群](synthetic-arithmetic-cohomology/lecture/translated-fibers.pdf) · [问题与核验](synthetic-arithmetic-cohomology/raw/translated-fibers.md) · [TeX](synthetic-arithmetic-cohomology/lecture/translated-fibers.tex)。以增广图码的切割秩计算可解目标的比例和 X–I 最小表示数。

[用喷射切割秩恢复带坐标的局部核](synthetic-arithmetic-cohomology/lecture/jet-cuts.pdf) · [问题与核验](synthetic-arithmetic-cohomology/raw/jet-cuts.md) · [TeX](synthetic-arithmetic-cohomology/lecture/jet-cuts.tex)。把有限码标签换成原点喷射，区分抽象局部代数与原坐标中的核，并求最少方向数。

[首返周期能看出分歧吗？](arithmetic-tensor-curve/lecture/return-periods.pdf) · [问题与核验](arithmetic-tensor-curve/raw/return-periods.md) · [TeX](arithmetic-tensor-curve/lecture/return-periods.tex)。结合广义空间的相容见证判据，比较两个七次域在所有有限换底后的合并周期，并给出补读一次分支的最少测试数。

[七张覆盖片要读到几次矩？](arithmetic-tensor-curve/lecture/sheet-moments.pdf) · [问题与核验](arithmetic-tensor-curve/raw/sheet-moments.md) · [TeX](arithmetic-tensor-curve/lecture/sheet-moments.tex)。借广义空间的余代数恢复方法，比较实数和有理数上的最低矩次数，并用子群的最少生成元数判定张量收缩保留了哪些信息。

[二元测试何时首次失效？](arithmetic-tensor-curve/lecture/sheet-thresholds.pdf) · [问题与核验](arithmetic-tensor-curve/raw/sheet-thresholds.md) · [TeX](arithmetic-tensor-curve/lecture/sheet-thresholds.tex)。从三十片例子出发，求可解群和局部分解群中共同不动点测试失效的最小片数。

[逐域计数相同，换底能看出什么？](arithmetic-tensor-curve/lecture/stabilizer-ranks.pdf) · [问题与核验](arithmetic-tensor-curve/raw/stabilizer-ranks.md) · [TeX](arithmetic-tensor-curve/lecture/stabilizer-ranks.tex)。比较逐域计数、换底秩和群胚神经，求识别常值有限阿贝尔稳定子所需的测试次数。

## 维护约定

- 每一类文献使用独立的主题目录。主题首页列出原文版本、阅读顺序和材料索引。
- `raw/` 保存原始讨论、算例、反例、待核对事项和来源定位。增补讨论时保留原有问题的来龙去脉，发现错误时明确更正。
- `lecture/` 提炼定义、核心定理、证明路线与适用范围。区分原文结论、自行推导和未证推测。
- `teaching/` 以研究目标组织问题，每题由若干相互衔接的小问组成。仅对有挑战性的小问给出提示。题册与解答分别成文，各自保存独立的 TeX 源稿和 PDF。解答按小问写出关键推导和构造，说明所用定理的条件，并核对边界情形。
- 讲义和教学稿同时保留可编辑源稿和编译后的 PDF。
