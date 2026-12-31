# 张量几何的凸对偶与网络缩并 · 讨论与审查记录

2026-12-31 · [专题首页](../README.md) · [研究稿 PDF](../lecture/tensor-duality.pdf) · [XeLaTeX 源稿](../lecture/tensor-duality.tex) · [ATG 技术简化稿](../lecture/atg-methods.pdf)

## 从哪个问题出发

能否把张量几何中反复出现的位置选择、沿线移动和局部缩并写成一个运算？把固定谱的值看成放置的支撑函数，内部位置的消去就等价于对偶向量在内部节点守恒。这个说法能处理一个网络。在多个备选网络中选择时，要比较的是多个支撑函数的最大值。若只在每条直线上分别挑选分支，就可能错过平面上的严格下界。

由此产生了两个需要逐步核验的问题。

1. 两线交叉能否在前一层的实际矩阵秩上继续使用，得到任意固定条数的精确指数？
2. 对允许整除误差的近似，能否让精度和相对范数误差都保持固定？这与[此前的研究稿](atg-methods.md)对一般共享指标使用增长精度的结论适用范围不同。

**审查结论**　两项推导在下述假设内成立。修订稿保留式 (1)–(16) 的编号。最需要补足的是原第 7 页切换网络的逻辑、原第 8 页两线构造适用的输入维数和边界、原第 11–12 页有限估计与外层极限的关系。没有把原预印本的存在性定理、交叉分解或算术双误差定理当作本稿独立证明的结果。

## 逐页核对

以 [OpenAI Math 固定提交][pin] 中的 E、A 两篇预印本为准。旧稿共 13 页，修订稿共 16 页。表中每个原文入口均指向使用该结论的定义或证明位置。

| 旧页 | 新页 | 依据 | 核验与更正 |
| --- | --- | --- | --- |
| 1–2 | 1–2 | [E 1.1][E1]、[E 6.1][E61]、[E 5.3][E53]、[A §4][A4] | 固定一个满足等距不变性与齐次性的谱。张量乘积对应凸集的 Minkowski 和，合并腿对应向量相加。切割秩只确定部分投影。 |
| 3 | 3 | [E §2][E2]、[A 推论 4.1][A41] | 全腿直和取等，普通和只得包含。部分可读时对非零块用熵下界。树上条件熵按到达概率加权。 |
| 4–5 | 4–5 | [E §2][E2]、[E 的平均宽度律][E53] | 逐放置上界来自谱的单调性。内部消元用支撑函数对偶，不假设下确界取到。单个共享指标网络可对切割积分，不能把分支最大值随意移入积分。 |
| 6 | 6 | [E 4.1][E41]、[E 引理 4.2][E42] | 两套中心分别选取，先固定有限配置再作尺度极限。外部容量保证目标的极点也是环境乘积球的极点。论证不预设被证明的欧氏刚性。 |
| 7 | 7–8 | [E 推论 6.2][E62]、[Peng 引理 A.1][P] | 式 (7) 可用于一般分支。转入 (8) 时须改用按切割秩分解构造的两中心网络。补入直接优化中心的第二种证明，核对平方根前的系数。 |
| 8 | 8–9 | [E 4.1][E41]、[有限整数分解][Efin]、[状态计数][Ecnt] | 区分“对每个方向选择一列分解”和“每列分解至少有一个分支达到下界”。补足任意输入维数、零项、零指数、闭区间偏移及符号串归纳。 |
| 9 | 10 | 新稿 (8) 与两线引理 | 复核两种秩预算的可行域、三线缺一个切割的构造与下界、两组线自由组合所需的相对朝向。 |
| 10 | 11 | [A 5.8][A58]、[A 8.1][A81]、[A 推论 8.5][A85] | 写明整片平坦空间上的普通谱上确界、逐坐标格条件、每个张量幂所需的同格式上界。式 (13) 为充分条件。 |
| 11 | 12 | [A 8.3 的投影][A83]、[A 8.1][A81] | 用样本数代替实数归一化。精确计入向上取整的偏差。先由单位坐标排除零近似项，再使用双误差定理。 |
| 12 | 13–15 | 新稿 (8)、(14)–(16) 及 [A 推论 1.2][A12] 的对照 | 将有限误差界、固定精度极限、近似秩分开。新增一次固定次幂的短证，保留误差趋近一的反例。 |
| 13 | 16 | 两篇原文及 [Peng][P] | 标出原文输入、自行推导、已知的一阶切割下界和适用范围。 |

## 一　多线交叉的精确指数

固定线数 $m$，每条线连接一对有标号的端点，维数满足 $\log_2d_i(n)=nb_i+o(n)$，其中 $b_i>0$。每种切割从每对端点中选一个放在左侧，整体反号代表同一切割。给定一个分解，每一类先合并，再取沿自己切割展平的矩阵秩。$R_n$ 是最大分支秩的最小值。若把全部 $2^{m-1}$ 种切割都列入，则在任意域上

$$
\lim_{n\to\infty}n^{-1}\log_2 R_n=\sqrt{\sum_{i=1}^m b_i^2}.
$$

**下界的两次检查**　给第 $i$ 对端点放置 $\pm u_i$。写 $t_i=\log_2 d_i(n)$、$s=\sum_i t_i$、$F_j=\sum_i s_{ji}t_i u_i$，其中 $s_{ji}$ 是切割两端的指示函数之差。对秩为 $r_j$ 的分支，取 $a_j=(\|F_j\|-\log_2 r_j)_+$。两侧容量为 $c,2s-c$。改用新的两中心网络后，对偶向量与目标向量的加权平方距离至少为

$$
a_j^2\left(\frac1c+\frac1{2s-c}\right)\ge 2a_j^2/s.
$$

也可直接沿 $F_j$ 方向把两个中心放在 $\pm h$，取 $\|h\|=a_j/s$，当 $F_j=0$ 时取 $h=0$。两种办法都给出费用上界 $2s-a_j^2/s$。若目标谱值亏损至多 $E$，且有 $M$ 个非零分支，则某一项满足 $a_j\le\sqrt{s(E+W\log_2 M)}$。这里 $W$ 为端点集合的平均宽度。正交方向使所有横截切割的 $\|F_j\|$ 相同。精确分解取 $E=0$。

**上界的缺口如何补足**　[E 定理 4.1][E41] 的陈述只给某些维数序列、正指数和开区间偏移。不能直接把原分支的实际秩代进去。其[附录的有限构造][Efin]给出输入 $N(H)-1,N(K)$ 与输出上界 $\operatorname{poly}(H+1)N(H+K\pm s)$。按给定维数反选整数阈值，再取与二次主项向上取整加一的较大值。这样两个移位能量均非负，主项为零时由 [状态计数][Ecnt] 得对数代价为 $o(n)$。最后同步截取两端的坐标。整数矩阵分解在换域后仍成立。

对给定向量逐层构造。一项沿原切割写成 $(L\otimes R)E(r)$。将中间线与下一线交叉后，$L,R$ 各自仍只作用于新切割的一侧，故不会增加该项的矩阵秩。每个有向符号串仅有一个父串。上界对所有符号串同时成立，下界选出的串可以依赖方向、分解及 $n$。

**受限切割**　三条单位线时，四种切割的指数为 $\sqrt3$，缺一种时为 $2$。更一般地，三条线的指数为 $a,a,c$ 时，删去全正切割后的答案为 $(c+\sqrt{c^2+8a^2})/2$。任意切割族的半定规划只在本稿中用作下界，未断言总能取等。

## 二　固定整除精度下的渐近下界

取实或复数域。$Y$ 为共享指标之积，$w=w(Y)$ 为每个指标的平均宽度乘字母表大小的二进对数再求和。$\mathcal P$ 为整个欧氏平坦空间上普通相容谱值的上确界。以下使用的额外条件为，$Y^{\otimes b}$ 同格式的任意非零张量的 $\mathcal P$ 均至多 $bw$，对每个正整数 $b$ 成立。对置线段有公共点，满足此条件。对于一般共享指标，先检查新稿 (13) 或另证所需上界。

固定偶数 $D\ge2$，整数 $B\ge0,Q\ge1$。在标准坐标下设

$$
Y^{\otimes n}=Z_n+G_n+L_n,\qquad Z_n\in D^{-B}\mathbb Z,\quad G_n\in D^Q\mathbb Z,\quad
\|L_n\|_F\le\epsilon_*\|Y\|_F^n,\quad 0\le\epsilon_*<1 .
$$

格条件均逐坐标解释。于是

$$
0\le nw-\mathcal P(Z_n)
\le W\frac{\log_2(1/(1-\epsilon_*^2))+h_2(\eta_*)}{1-\eta_*},\qquad
\eta_*=\frac{B+\log_D(1+\epsilon_*)}{B+Q}<1 .
$$

$h_2$ 为二元熵。点集固定，$W$ 不随 $n$ 改变，故每份谱值收敛到 $w$。在近似交叉问题中只对 $Z_n$ 分解计秩，格条件施加在总和 $Z_n,G_n$ 上。由 (8) 得到的根号损失为 $O(\sqrt n)$，相对的是实际主项 $\sqrt{\sum_i(\log_2 d_i(n))^2}$。

### 为什么两种证明都能控制精度

对单个目标 $T$ 记 $X=Z+G=T-L$，$a=\langle X,T\rangle/\|T\|_F^2$，$\gamma$ 为 $X,T$ 的夹角余弦。正交投影和范数平方展开给出

$$
\gamma^2\ge1-\epsilon^2,\qquad
D^\kappa=a\gamma^{-2}=2-(1-\epsilon^2)/a\le1+\epsilon .
$$

[A 8.3][A83] 的随机局部带符号置换保持整数格。取 $b$ 份的独立乘积样本 $U_l$。对整数 $c$ 取 $r=D^c a^{-b}$、$m=\lceil r\rceil$ 及 $\mathcal A(V)=D^{-c}\sum_{l=1}^m U_l V$。均方误差除以 $\|T\|_F^{2b}$ 后恰为

$$
\frac{m(\gamma^{-2b}-1)+(m-r)^2}{r^2}.
$$

1. **有限常数的证明。** 对一般分层展开，令 $q_*$ 为各非零层指数的最小值。取 $c=\lceil b\kappa+\sqrt b\rceil$，固定 $\rho>\kappa$，只保留总指数至多 $b\rho$ 的字。两种精度变成 $B_b=c-bq_*$ 和 $Q_b=\lfloor b\rho\rfloor+1-c$，因此 $\beta_b\to(\kappa-q_*)/(\rho-q_*)<1$。用平均边缘分布控制保留字的熵，不要求字母独立。先固定原数据令 $b\to\infty$，再令 $\rho\downarrow\kappa$。对 $Z,G$ 两层，整除层的频率至多为 $\eta_*$。须利用 $h_2(z)/(1-z)$ 的单调性，单独的二元熵在整个区间上并不单调。
2. **固定次幂的证明。** 令 $c=bQ-1$，把 $\mathcal A(G^{\otimes b})$ 留作纯整除项。此时 $B'=b(B+Q)-1,Q'=1$。由于 $\tau=(1+\epsilon_*)/D^Q<1$，相对均方误差至多 $D\tau^b(1+D\tau^b)$。只需按四个固定参数选足够大的一个 $b$，即可使 [A 8.1][A81] 中 $\theta'\ge1/(2b(B+Q))$。望远镜展开 $X^{\otimes b}-G^{\otimes b}$，每一项保留一个 $Z$，其余因子用同格式上界。样本数至多 $\lceil D^{bQ-1}(1-\epsilon_*)^{-b}\rceil$，与目标维数无关。由此也得到常数量级的亏损。该证明独立于 (15) 的截断和熵优化，两种证明共用 [A 8.1][A81] 及 [投影构造][A83]。

### 手算与反例

- $D=2,B=0,Q=1,\epsilon_*=1/2$ 时，直接套用 (14) 会得到负的 $\theta$。式 (16) 中的常数除以 $W$ 约为 $3.358992$。短证中可取 $b=64$，因为 $2(3/4)^{64}<1/40000000$ 且 $(1+3/6000)^{128}<2$。
- 对两点距离为一的 $I_4$，取 $G=2E_{12}$、$L=E_{44}$。则 $X=I_4-L$，$\kappa=0$，故整除层的频率只能为零。由 (15) 得 $Z=X-G$ 的谱值至少为 $\log_2 3$，与实际秩三相符。
- $I_{2^n}$ 只保留一个对角元时，每次相对误差均小于一，但其平方为 $1-2^{-n}$，秩恒为一。因此不能去掉统一的误差上界。
- 直线上的两条二字母线分别连接 $0,1$ 和 $2,3$，费用为二。同格式可以改接为 $0,3$ 和 $1,2$，费用为四。把同格式上界套给所有线网会出错。这也说明为什么仍需保留[一般几何的论证](atg-methods.md)。

## 复核范围

数值检查只用于发现符号、取整或录入错误。对两线预算与三线公式各代入 2,000 组参数，对 1–7 条线的符号递推检查 560 组向量，对截断熵不等式检查 500 组参数。另取 $T=I_2$，$X$ 的两行分别为 $(1,1),(0,2)$，$D=2$。枚举共同置换与两枚独立符号，对 $(b,c)=(1,-1),(1,1),(1,2),(2,2)$ 分别枚举 8、64、512、4096 种等概率样本序列，用有理数精确核对均方误差等式。

以上结论依赖原预印本所陈述的输入。本文未重证平坦空间存在性、有限交叉构造的代数恒等式或 A 的算术双误差定理，也未作形式化验证或首创性判断。

## 原文链接

- [E · Euclidean geometry in the asymptotic spectrum of tensors][Epdf]，2026-11-24。
- [A · Arithmetic tensor geometry][Apdf]，2026-12-11。
- [Xuyang Peng · Restricted partition rank of products of diagonal tensors][P]，2611.01470v1，§3、附录 A.1。原文已有用有向线向量给出的一阶下界。

[pin]: https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15
[Epdf]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
[Apdf]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
[P]: https://hexagonmath.org/pdf/2611.01470v1#page=5
[E1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L59
[E2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L36-L131
[E41]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L38
[E42]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L169
[E53]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L167
[E61]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L24
[E62]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L146-L184
[Efin]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L97-L141
[Ecnt]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L143-L175
[A12]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L279-L305
[A4]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L792-L817
[A41]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L739-L794
[A58]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1295
[A81]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2011-L2065
[A83]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2380-L2417
[A85]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2492-L2527
