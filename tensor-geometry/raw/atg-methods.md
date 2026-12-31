# 算术张量几何的三种简化方法 · 讨论与审查记录

2026-12-31 · [专题首页](../README.md) · [研究稿 PDF](../lecture/atg-methods.pdf) · [XeLaTeX 源稿](../lecture/atg-methods.tex) · [前一份概述](../lecture/atg.pdf)

## 所问与结论

起初的问题是，怎样把 ATG 中反复出现的计数、精度传播、投影和窗口计算写成较少的通用引理？随后的审查集中在一个额外推论。原文的误差必须趋零吗？原稿共 13 页，修订稿共 17 页。下表页码均指修订稿。

**结论。** 把 [A 定理 8.1][A81] 作为输入，固定比例的相对 Frobenius 误差下界成立。目标须为固定的共享指标张量的幂，底数 $D\ge2$ 固定且为偶数，指数 $B_n\ge0,Q_n\ge1$ 为整数。设坐标分解为

$$
Y^{\otimes n}=Z_n+G_n+L_n,\qquad
Z_n\in D^{-B_n}\mathbb Z,\qquad G_n\in D^{Q_n}\mathbb Z.
$$

若 $Q_n\to\infty$、$B_n=o(Q_n)$，且 $\sup_n\|L_n\|_F/\|Y^{\otimes n}\|_F<1$，则 $\liminf_n\mathcal P_k(Z_n)/n\ge w(Y)$。这里采用固定的实或复标量域，$\mathcal P_k$ 取整个 $k$ 维平坦空间上普通相容谱泛函的上确界。维数存在性引用 [A 定理 5.8][A58]。此推论属于研读中的自行推导。[A 推论 1.2][A12] 讨论平面、底数二、相对误差趋零且分母与整除指数之比趋零的情形，并未要求整除指数发散。

## 为什么可以单独核验固定误差结论？

原来的长证明经过带权估计 W、近似式 (2)、相关性估计 C 和有限估计 (3)。审查发现只要结论是上述渐近式，就可以在每个 $n$ 上对 $X=Z_n+G_n$ 直接平均。第 3 页另给一条证明，它不使用 W、(2)、C、(3) 或同时选择。两条证明共享 A 的几何背景及 [A 8.3 的投影构造][A83]。

1. **原文前提。** 若 $\epsilon=1/2$，则 $\log_2(1+3\epsilon)>1$。直接把原分解代入 8.1 会违反 $\theta>0$。需要先构造一个新分解。
2. **平均系数。** 写 $T=Y^{\otimes n}$、$a=\langle X,T\rangle/\|T\|_F^2$、$t=\|X\|_F^2/\|T\|_F^2$。由 $a\ge1-\epsilon>0$ 以及 $t=2a-1+\epsilon^2$，有 $t/a<2$。取 $c=\lfloor\sqrt{\min(n,Q_n)}\rfloor$、$m=\lceil D^c/a\rceil$。采用相同的局部带符号置换样本作用于 $Z_n,G_n$，每个样本的权重为 $D^{-c}$。直接除以 $m$ 可能引入新的素因子。
3. **偏差与方差。** 记 $\delta=m-D^c/a$。独立投影的相对均方误差恰为 $D^{-2c}[m(t-a^2)+\delta^2a^2]$。由 $0\le\delta<1$ 得上界 $2D^{-c}+4D^{-2c}$。先选一个实现，再对这个确定的张量使用谱上界。无需对极值谱泛函取期望。
4. **整除性。** 新指数为 $B_n+c,Q_n-c$，第二个最终至少为一。两指数之和保持不变，新 $\beta$ 为 $(B_n+c)/(B_n+Q_n)\to0$。相对误差也趋零，所以新 $\theta\to1$。在固定格式的幂上，8.1 右端的两个谱超额都至多线性增长，尽管原整除项的范数可以非常大。
5. **返回原张量。** [直和及局部限制][Asum] 给出 $\mathcal P_k(Z')\le\mathcal P_k(Z_n)+\Delta(S)\log_2m$。由于 $c=o(n)$ 且 $a$ 有正下界，最后一项为 $o(n)$。所需下界遂从 $Z'$ 传回 $Z_n$。若 $Z_n$ 是 $2^{o(n)}$ 个线网限制之和，同一不等式再用一次即可。

**边界反例。** 只要求每次 $\epsilon_n<1$ 不够。取单位距离两点的 $Y=I_2$，在 $I_{2^n}$ 中只保留一个对角元为 $Z_n$，取 $G_n=0,B_n=0,Q_n=n$。此时 $\epsilon_n^2=1-2^{-n}$，谱值仍为零。两条证明都允许更精细的条件 $-\log_2(1-\epsilon_n^2)=o(n)$。本例显示为什么需要控制趋近一的速度。它没有判断固定误差下 $Q_n\to\infty$ 是否必要。

## 一次非整倍平均的手算核对

取 $Y=I_2$、$D=6$、$B=1$、$Q=3$。令

$$
X=\frac16\begin{pmatrix}4&1\\-2&3\end{pmatrix},\qquad
G=216E_{12},\qquad Z=X-G,\qquad L=I_2-X.
$$

有 $\epsilon=1/2$、$a=7/12$、$t=5/12$。设 $c=1$，则 $m=\lceil72/7\rceil=11$、$\delta=5/7$，平均相对平方误差的期望为 $73/2592$。令 $J=\operatorname{diag}(1,-1)$，$S$ 为交换两坐标的矩阵。对 $R=I,J,S,JS$ 分别取 $3,3,3,2$ 个样本，作用为 $V\mapsto RVR^\top$。相加再除以六，得到

$$
X'=\frac1{36}\begin{pmatrix}39&-2\\1&38\end{pmatrix},\qquad
G'=36E_{21},\qquad Z'=X'-G'.
$$

相对平方误差为 $1/144$，小于期望。$B'=Q'=2$，$\theta'=1/2-\log_2(5/4)>0$。这一算例同时检验了非二元底数、舍入偏差、共享同一批样本及指数移动。一般结论依赖上面的证明。

## 逐段审查与修订

| 初稿 → 修订稿 | 核对依据 | 审查结果与改动 |
| --- | --- | --- |
| 1 → 1–3 | [A 4.2][A42]、[5.8][A58]、[8.1][A81]、[8.3][A83] | 补入短证、适用范围和反例。原分解无需满足 $\theta>0$，应用到平均后的分解时才检验该条件。 |
| 2–3 → 4–6 | [A 统一上界与延拓][Aext]、[7.1][A71]、[8.2][A82]、[格盒][Abox] | 初稿略去从终端向内部的非扩张延拓。补明延拓和同比缩放。固定每个中心的两个整数后才能局部求和。辅助线必须在所有字中相同，故选择只在原输出点上进行。 |
| 3 → 5–6 | [A 两次截断][Acut]、[原选择论证][Aselect] | 先把 $Y-L$ 留作整体，再按总指数截断，计入 $L$ 自身的分母。两种误差共用 $\lambda_N=\eta R/(3\log_2D)$。补出标记值偏离 $\Delta$ 时的抵消项及 $O(t^2)$ 个整数对的计数。 |
| 4 → 7 | [A 8.1][A81]、[单点支撑][Aslice] | 先限制乘子到紧方形再取极限，可覆盖没有严格可行点的边界。恢复原系数时需最大化除以 $z$ 后的熵项。零项省去，切片选取用相对误差平方平均。 |
| 5–6 → 8–9 | [A 投影][A83]、[格式界][Aformat] | 补出式 (2) 从对数和下界删去小误差项所需的最大值估计。先固定复制数 $b$ 完成 W，再令 $b$ 趋于无穷。$c_b$ 可负，指数修正的符号为 $+\tau c_b$。式 (3) 单独处理 $G=0$ 及 $B=0$。 |
| 7 → 10 | [A 8.4][A84]、[H 同时选择][Hsel] | 先在各自支撑上按总指数分组，再在同一 $H$ 下相乘，最后取上确界。测度可依赖 $\tau$。把积分移进对数和将要求更强的结论。 |
| 8 → 11 | [A 9.2][A92]、[§13][A13]、[14.1][A14]、[§15][A15] | 分开核算整除与绝对误差。常数 $C_1+4098$ 仅针对该步传播。§9 的两个内部精度不相同，不能都按较高的精度计。 |
| 9–10 → 12–13 | [M §5][M5]、[P 7.6][P76]、[H 表示体积][Hvol]、[S 4.27–28][S427] | 序伴随本身不足以推出有向距离等式。用 P 的匹配长度式以及 S 在固定上界下的最大元分别验证。H 的行体积应先按总量相减，再归一化。 |
| 11 → 14 | [S 8.5–6][S85] | 保留单查询比较和层间上界。底层长度先在有序空间中相消。单条直线达到下界的论证限于竖直查询的有限格表达式。 |
| 12 → 15–16 | [H B.5–7][HB7] | 补足同一有限分配格上的极大链论证、非零常数项及一致逼近。第三个对象只进入次模函数，三者无须同时有函数表示。完备化仍调用原文。 |
| 13 → 17 | [OpenAI Math 固定提交][pin] | 区分原文输入和研读推论。审查覆盖本研究稿实际调用的陈述及推导，不含五篇预印本全部上游证明的重新认证或形式化验证。 |

## 有限估计与短证的一致性

式 (3) 的角度代价由 $\gamma^2\ge1-\epsilon^2$ 给出。整除代价的关键等式是 $D^\kappa=2-(1-\epsilon^2)/a$。它随 $a>0$ 递增。一般有 $a\le1+\epsilon$，若 $B=0$，逐项整数性给出 $a\le1+\epsilon^2$。第二种上界在 $\epsilon=1/2$ 时给出 $D^\kappa\le7/5$。这解释了单位正三角形算例的系数。

只要 $\eta_n=(B_n+c_{\epsilon_n})/(B_n+Q_n)\to0$ 且 $-\log_2(1-\epsilon_n^2)=o(n)$，式 (3) 的右端就是 $o(n)$。这既包括原文推论 1.2 的情形，也包括第 3 页的固定误差情形。短证省去对有限损失的优化，只用一次平均就能核实后一结论。

[pin]: https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15
[A81]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2066
[A58]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1275-L1294
[A12]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L277-L305
[A83]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2380-L2417
[Asum]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L668-L691
[A42]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L819-L842
[Aext]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1729
[A71]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1738-L1759
[A82]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2110
[Abox]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2112-L2225
[Acut]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2226-L2287
[Aselect]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2288-L2353
[Aslice]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2355-L2370
[Aformat]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2461-L2484
[A84]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2420-L2448
[Hsel]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1786-L1812
[A92]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2765-L2857
[A13]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4652-L4676
[A14]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4990-L5031
[A15]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5327-L5346
[M5]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2107-L2168
[P76]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L5564-L5695
[Hvol]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2143-L2248
[S427]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3382-L3473
[S85]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6220-L6390
[HB7]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2366-L2561
