# 算术张量几何中的分块与条件熵 · 讨论与核验

2026-12-31 · [专题首页](../README.md) · [研究稿 PDF](../lecture/tensor-transfer.pdf) · [XeLaTeX 源稿](../lecture/tensor-transfer.tex) · [有限例核验](tensor-transfer-check.py)

## 续读问题

[三种简化方法](atg-methods.md)把许多整除层压成两个整数。[凸对偶与网络缩并](tensor-duality.md)把给定网络的内部位置消去，且在同格式几何上界取等时允许固定整除精度。这次继续追问两个问题。

1. 之前每一类修正都要重新核算格盒、随机扫描、中心分类和辅助线。不同位置的选择彼此制约时，怎样把这部分工作集中在一个定理里？
2. 如果同格式的别的张量比目标更贵，原有固定精度证明哪个地方真正需要这个上界？能否只估计与目标接近的那个张量？

固定阅读版本为 [OpenAI Math 的 0364b3e06d1c][pin]。文中 A 为 [Arithmetic tensor geometry][A]，E 为 [Euclidean geometry in the asymptotic spectrum of tensors][E]。下列式号按本篇研究稿编排。

## 一　一个失败的简化和一个可行的替代

若只累计整除指数，可以尝试在第一次越过指定阈值时停止，把尚未处理的副本保留成理想目标。若有范数误差，停下时将 $X=Y-L$ 的尾项直接换成 $Y$ 就有问题。这个差还要乘已经展开的前缀。即使 $X$ 很小，$Z$ 和 $G$ 的范数也可以同时任意大。例如 $Y=I_2$，固定 $L=E_{11}/2$，取 $G=2M E_{12}$、$Z=Y-L-G$，$M$ 趋于无穷。只对前缀 $Z$ 估计会出现 $\|Z\|_F\|L\|_F$。原来在同一位置上的相消已经丢掉。因此正文没有把这条停止规则用于双误差。

可行的顺序是先对整个张量证明误差界，再在谱估计中分段。设 $Y$ 为共享指标的乘积，$w$ 为其价格，$W$ 为点集的平均宽度。将近似项写成

$$
T_n=\sum_{\omega=e_1\ldots e_n}c_n(\omega)\,A_{e_1}\otimes\cdots\otimes A_{e_n}.
$$

这里的字是固定有限有向图上的路径，非路径的系数为零。给定这组系数，在每个切口以所有前缀为行、后缀为列，取矩阵秩的最大值 $r_n$。它测量在分段时需要传递多少线性信息。这个秩不同于上一稿沿物理端点切割计算的矩阵秩。

若 $\log_2 r_n=o(n)$，且 $Y^{\otimes n}=T_n+L_n+G_n$ 满足第 3 页的精度条件，则存在实际具有非零系数的路径，其边频率 $p$ 满足

$$
w\le\sum_e p_e\mathcal P(A_e)+W\,[H(p)-H(p^+)]+o(1).
$$

这里 $H$ 在方括号内表示以比特计的 Shannon 熵，$p^+$ 是起点分布，$\mathcal P$ 为整个欧氏平坦空间上普通谱值的上确界。主定理中的范数误差要求相对误差至多 $2^{-\delta n}$。如还有整除误差，则要求逐坐标 $G_n\in D^{\lceil\delta n\rceil}\mathbb Z$、$D^{h_n}L_n$ 为整数，$\log_2(2+h_n)=o(n)$，其中 $D\ge2$ 为固定偶数。仅有范数误差时不要求格条件。第 13 页允许固定精度，是经过内层放大后得到的另一个推论。

### 证明所需的四步

| 步骤 | 一次处理的技术问题 | 原文输入与变化 |
| --- | --- | --- |
| 第 4 页 | 在任意切口取后缀函数空间的基。每段只需传递基指标、边次数和端点。 | [Oseledets 定理 2.1][TT] 给出张量列车的背景。本稿直接证明所需的精确分解。 |
| 第 5 页 | 用整个费用函数的连续性同时处理所有频率、各边标价和选择宽度。 | [A 引理 8.2][probe] 的紧性论证用于一个连续标量测试。不能假定一般非扩张像上的标记值自动不超过 $W$。 |
| 第 6 页 | 对格盒收缩 $C$，独立符号消去异列内积，置换均匀化各列长度。由理想输入定出 $\mathbb E(C^*C)$ 的标量。 | 沿用 [A 的格盒与扫描][box]、[通量计算][volume]。式 (8) 一次作用于可能跨副本相关的误差。 |
| 第 7 页 | 让格盒边长足够慢地增长，把分段求和代价和清分母损失压到边界量的低阶。 | [A 的非扩张延拓][extend]、[引理 7.1][flux] 和[固定网格][mesh]仍是输入。 |

**顺序核验**　分段矩阵的展开可能在零系数位置产生若干非零项。先按每段的边次数和两端顶点分表，去掉整表原系数都为零的情形，再拆中间指标。每张留下的表至少有一个实际出现的完整路径。表内即使有逐字相消，每项的总频率仍与这条路径相同。若只在任意一次矩阵分解后取支撑，可能把并未出现的频率算进去。

**尺度核验**　先固定辅助线的容差，得到固定轴数 $r$。沿给定的副本序列取整数 $R\to\infty$，使

$$
R^{r+1}\big(\log(2+r_n)+\log(n+2)+\log(2+h_n)\big)=o(n).
$$

切成 $R^r$ 段，补位少于 $R^r$ 份。边界尺度 $N\sim n/R$，各段的基指标与记录表合计只需 $o(N)$ 比特，清分母的对数也为 $o(N)$。体积尺度的指数精度变成边界尺度的超指数精度。最后才令辅助线与网格的容差下降。

## 二　从独立选择到有记忆的选择

对每个顶点，记录沿路径离开该顶点时依次选了哪些边。已知起点与各张清单即可重建路径。因此固定边频率时，段内枚举上界为各顶点出边多项式系数的乘积，付的是条件熵。

- 单顶点多环图给出普通的选择熵。在第 8 页公式里，给每条边一个实数费用，用同一个谱在这一行先求指数和，再取上确界，就得到前稿带权估计的加强式。
- 两顶点、四条有向边且起点固定。每条边按终点选择一个共享指标块。每步只需一比特，而分别按四条边计费可达到两比特。第 8 页给出真实取等的分解。
- 禁止连续选一后，取两个顶点的权重为黄金比例和一，对数和中的权重比沿路径首尾相消。若每条边价格不超过 $c$，必有 $c\ge w-W\log_2((1+\sqrt5)/2)$。

第 3 页式 (3) 中以凹上界处理不同段可能选择不同谱系统的情况。不能直接把各段的最优化交换成全程固定的同一个极值谱。第 8 页改用一个对所有频率都有效的仿射上界，因而可以在每一行保留同一个谱。

## 三　范数与整除怎样变成两条计数约束

把所有含有恰好 $j$ 次误差的项合成 $(X+zL)^{\otimes n}$ 的第 $j$ 个系数。取 $r>1$，对向量值多项式使用 Cauchy 系数公式。所需截断比例的上界为

$$
\alpha_*=\inf_{r>1}\frac{\log\big(\max_{|z|=r}\|X+zL\|_F/\|Y\|_F\big)}{\log r}.
$$

取 $r=2$ 并使用三角不等式，恢复 [A 的范数估计][binom] 中的 $\log_2(1+3\epsilon)$。若 $X\perp L$，则 $\alpha_*=\epsilon^2$，且尾部相对范数平方恰为参数 $\epsilon^2$ 的二项分布尾概率。若 $L=\epsilon Y$，则阈值为 $\epsilon$，所以正交条件不能直接删去。

在合并范数尾项后，再将每一项写成带整数指数的层，按总指数丢掉高整除项。剩余字是否合格，只需知道前缀已用的误差次数和总指数。每个切口只有 $O(n^2)$ 类行。第 3 页定理遂直接给出式 (10)。以 $\alpha_*$ 代替原比例后，三项公式仍用 [A 定理 8.1][A81] 的熵系数。

第 11 页把 [A 定理 8.3 的随机投影][projection] 用于格上系数。先固定抽样用的辅助次数 $b$，将 $Y^{\otimes b}$ 视作一个目标。对这一组固定字母使用 (11) 后才令 $b$ 增长，避免要求定理对不断增长的边集一致成立。

## 四　固定精度的扩展与反例

写 $Y=Z+G+L,\ X=Z+G$，逐坐标 $Z\in D^{-B}\mathbb Z$、$G\in D^Q\mathbb Z$。若 $\mathcal P(Z)\ge w$，所求下界已成立。否则可从 $G=X-Z$ 估计 $\mathcal P(G)$。因此只需控制实际的 $X$。由坐标格与相对误差，

$$
|\operatorname{supp} X|\le D^{2B}\|X\|_F^2\le D^{2B}(1+\epsilon)^2\|Y\|_F^2.
$$

每个非零坐标都是一个简单张量。按非零坐标数估计，再允许在中间位置展开后逐腿移回，得到第 12 页 (15)。当所有共享指标支撑与整个点集等宽时，$\mathcal P(X_n)\le nw+O(1)$。对任意固定整数 $B\ge0,Q\ge1$、偶数底数 $D\ge2$ 与统一的 $\epsilon_*<1$，有 $\mathcal P(Z_n)\ge nw-O(1)$。第 14 页直接用原 A 8.1 与一次固定次幂作第二次推导，仅复核亏损的阶。

**正方形例**　四顶点共享一个二字母指标，$D=2,B=0,Q=1$，相对误差至多 $1/2$。由于 $L_n$ 为整数张量，$|\langle L_n,Y^{\otimes n}\rangle|\le\|L_n\|_F^2$。故 (14) 可用 $\eta'=\log_2(7/5)$、$u'=2\log_2(7/4)$ 和 $J'=2\log_2(11/4)$。计算得到亏损上界约为 $8.251001$，只用有理数比较及二元熵至多一，即得 $\mathcal P(Z_n)\ge 2n-9$。

连接两条对角线所得 $T_n$ 与目标同格式，谱值为 $2\sqrt2\,n$。取 $G_n=2T_n,L_n=0,Z_n=Y^{\otimes n}-2T_n$。由普通和估计得 $H(Z_n)\ge 2\sqrt2\,n-2$ 对充分大 $n$ 成立。这说明上面的推广超出了前稿的几何假设，也说明只能保证每份下极限，不能普遍断言每份谱值趋于 $w$。

## 五　复核与后续问题

在本目录运行 [tensor-transfer-check.py](tensor-transfer-check.py)，只用 Python 3 标准库。

~~~sh
python3 tensor-transfer-check.py
~~~

| 项目 | 检验内容 |
| --- | --- |
| 路径枚举 | 检查长度 1–7 的 1,678 条含平行边的路径，按首末顶点和边次数分组，逐组核对出边清单上界。 |
| 分块相消 | 换基后用三段矩阵乘积重建 128 个二进字的系数，其中 11 个零系数依靠非零项相消。 |
| 整体均方恒等式 | 在两条线接合的例子中枚举 64 组符号与置换，精确核对平均 Gram 矩阵全部 256 个元素。 |
| 阈值及常数 | 枚举八次四字母对角指标的误差位置，检查正交截断的二项计数。正方形例用有理数核验三个对数上界。 |

有限检查只用于核验公式和例子。未重证 A 上游的模谱平坦空间存在性与边界通量定理，未作形式化验证或首创性判断。

**稀疏检查切口。** 只须在相邻间距为 $o(n)$ 的一组切口上一致验证对数秩为 $o(n)$，并计入两个端点。因为移动一位最多把秩乘以固定边数 $|E_0|$，余下各处的对数秩仍为 $o(n)$。甚至所有切口的对数秩平均为 $o(n)$ 也足够。若有一个切口的对数秩达到 $cn$，则至少线性多个邻近切口也达到 $cn/2$，与平均值矛盾。

**尚待研究。** 对于宽度不同的多个支撑，能否利用非零坐标投影到各子集的个数，进一步改进 (15) 的共同选择代价？

[pin]: https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15
[E]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
[A]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
[TT]: https://doi.org/10.1137/090752286
[probe]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2110
[box]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2140-L2177
[volume]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2197-L2225
[extend]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1729
[flux]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1741-L1767
[mesh]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2340-L2353
[binom]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2227-L2268
[A81]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2065
[projection]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418
