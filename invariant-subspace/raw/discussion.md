# 研读记录 · 2026-12-15

本次按问题保留推导、试算和被排除的思路。讨论以 [paper.tex](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.tex) 为底本。下文的三维算例、替代论证和延拓范数下界均为研读补充。

## 为什么不能一直保留各块的投影？（原文 §§1、7）

若非平凡投影 $P$ 与 $T$ 交换，则 $T(Px)=P(Tx)$，而 $\operatorname{ran}P=\ker(1-P)$ 闭。仅把旧块复制成正交直和已经留下了不希望有的子空间。原文提到受 OpenAI 超不变子空间工作的启发。超不变要求对所有与 $T$ 交换的算子都不变，单独一个与 $T$ 交换的投影的像未必有这个性质。这里要排除的是对 $T$ 自身不变的子空间，要求更强。

一个容易误读的地方是 Split。它并没有把槽投影逼近成多项式。若 $e$ 是旧块的循环向量，则 $e$ 不属于旧块的尾段 $\operatorname{ran}t^2$。分离公式中出现的 $x^2E_\pm$ 已经丢掉链首信息。这个损失正好能由 Reach 中的指数余量弥补。

## 最小的一步是什么样？（引理 3.2）

$d=1,t=0,D=3$ 时，$y$ 是权重 $\tau$ 的三阶前移，$g_{00},g_{01},g_{02}$ 分别为标准基乘 $1,\tau,\tau^2$。此时 $R=y$，$S=\varepsilon y$。取 $\varepsilon=1$，则 $S^2$ 把首槽送到末槽，系数为 $\tau^2$。算子 $S^2/\tau^2$ 的范数为一。用模一标量调相位，两端坐标模均至少 $1/(2\sqrt2)$ 时可取 $\mu=1/8$。此时旧理想为零，Split 自动成立，新理想已经非零。

这也说明两个范数要分开看。归一化算子范数为一，表示它的多项式系数却是 $\tau^{-2}$。不能预先假定整座塔共用一个系数界。

## 为什么乘子会用到复数？（引理 3.1）

取 $d=3$，两端因子乘积是 $1-z^2$。再放两项 $\pm i$ 可以抵消二次项，但模为一。若要求模至多 $1/2$，改用四对 $\pm i/2$ 就有

$$
(1-z^2)(1+z^2/4)^4=1-5z^4/8+O(z^6).
$$

中间项平方和必须是 $-2$，所以八项最少。原引理给的通用维数界较宽。这个计算只排除了该抵消方案中的全实乘子，不能据此判定实 Hilbert 空间问题。

## 能否用纯代数解释接链？（引理 3.2(a)）

把 $X^iY^j$ 送到 $g_{ij}$，得到 $\mathbb C[X,Y]/(X^d,Y^D)$ 到新块的线性同构。这里 $x,y$ 对应乘以两个变量。换成 $\mathbb C[X,Y]/(X^d-\varepsilon Y,Y^D)$，按首一多项式除法，仍以同一批单项式为基。新乘法中乘 $X$ 恰是 $S$。消去 $Y$ 就得到 $\mathbb C[X]/(X^{dD})$。这解释了循环性。两个商环共用的是向量空间坐标，范数由实际的 $g_{ij}$ 决定，故仍要在构造 $R$ 后才选 $\varepsilon$。

## 两条会失败的极限论证（§§4–5）

1. 直接把第 $N$ 层的 Reach 常数和投影误差一起送到极限。即使误差趋零，也可能始终大于 $\mu_N$。修正办法是先把输入和测试向量固定到足够准确的第 $n-1$ 层。以后的选择都使用同一个 $\mu_n$。坏路径丢掉，剩下的路径仍保留至少一半的贡献。
2. 把有限秩零延拓当作论文的复制延拓。下一层任取一个中间槽，它与旧空间正交。零延拓在这里为零，复制延拓仍作用为 $T_N$。两种延拓之差的范数恰为 $\|T_N\|$，上界由 $\widehat T_N(1-P_N)$ 给出。详解 6(b) 由此排除了零延拓的范数收敛。

## 对照形式化（§6）

固定版本的 [Minimal 目录](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Minimal) 与 [路线说明](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/DEVIATIONS.md) 可交叉阅读。

| 位置 | 核对点 |
| --- | --- |
| Statement.lean、Solution.lean | OnL2 使用连续复线性自映射和闭复子模。not_ISP 将全称命题实例化到该空间和该算子。收缩界没有写入 OnL2。 |
| Blocks、Lemma1、Lemma2Setup | 幂零链与系数界、乘子和接链。Lean 先证幂次关系再推幂零。 |
| Lemma2Reach、Lemma2Split | 有限子覆盖代替取最小值。内积约定改变时需交换变量。两端合并仍用常数 24。 |
| Construction、Tower | 对每条路径将实部从下方估为 $\mu(1-16\|V^sv-a\|^2-16\|V^sw-b\|^2)$。坏路径右端非正，平均后得到 $\mu/2$。 |
| Limit、Main | 先在固定旧层上比较作用，再由一致有界性和稠密性控制全空间。向量替换使用 $\|q(T)\|\le2$，故损失为 $2\delta_N$。 |

核查范围为纸面推导、命题文本及上述接口。对 Solution.lean 和 Minimal 下的 Lean 文件作文本检索，未见 sorry、admit 或显式 axiom 声明。Challenge.lean 是另设的待证题面。原作者报告的内核和外部检查结果见[项目说明](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/README.md)。本次没有复跑这些检查，文本检索也不能替代内核检查。
