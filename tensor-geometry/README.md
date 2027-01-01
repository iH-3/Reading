# 张量几何｜从共享指标到算术逼近

本科导论与原综述合读 E、A 两篇文章。它们共用一个问题。若同一个指标要在几个位置同时出现，局部线性操作需要多少线长？第二篇允许实范数误差和整除误差同时出现。

**专题合读**　[从有限切割秩读出椭圆方程的上同调](../synthetic-arithmetic-cohomology/lecture/torsion-cuts.pdf) · [问题与核验](../synthetic-arithmetic-cohomology/raw/torsion-cuts.md)。由 X01 的有限码公式出发，考察哪些子矩阵数据能由切割秩恢复。[续篇](../synthetic-arithmetic-cohomology/lecture/translated-fibers.pdf) 用增广矩阵测量平移障碍及最小表示数。[喷射切割](../synthetic-arithmetic-cohomology/lecture/jet-cuts.pdf) 进一步用标记方向恢复局部核的嵌入。这三项应用不计入简化清单。

## 理论脉络与简化进度

[按状态查找](raw/theory-map.md) · [16 页总览](lecture/theory-map.pdf) · [XeLaTeX 源稿](lecture/theory-map.tex)

截至 2027-01-01，按本专题已研读的范围列出 **13 组 52 项**。其中 **48 项已初步简化**，可以定位到短证、统一估计或可复用的分解。**4 项待简化**，主要步骤仍沿用原论证。状态标在单个步骤上，不代表整篇论文的证明进度。

总览第 1 页按状态索引，第 2 页对照普通谱和模谱的证明路线，第 3–15 页逐项列出所用结论、技术细节与适用边界。第 16 页区分[可优先简化的步骤](raw/theory-map.md#优先顺序)和[尚待研究的推广](raw/theory-map.md#研究问题)。

| 阅读问题 | 已初步简化 | 仍用到的输入或待完成的步骤 |
| --- | --- | --- |
| 两个位置怎样决定一般共享指标的价格？ | [共同线段增量与三角形零集](raw/theory-map.md#g04) | 仍用标记复制，另见[谱比较与插点](raw/theory-map.md#a02) |
| 多线交叉的精确秩指数怎样得到？ | [两线整数分解](raw/theory-map.md#c01)与[多线递推](raw/theory-map.md#c03) | 原文的态数渐近 |
| 怎样把体积上的误差传到边界？ | [局部编码](raw/theory-map.md#a04)、[对偶校验](raw/theory-map.md#b01)与[均方估计](raw/theory-map.md#b03) | [高精度下界](raw/theory-map.md#a03)要求整除指数和小误差位数均超线性 |
| 哪些算术近似能保住指数？ | [单次切割秩](raw/theory-map.md#a01)、[增长精度](raw/theory-map.md#l01)与[同格式上界](raw/theory-map.md#l02) | 单次矩阵界与一般张量的相容谱下界所需的假设不同 |
| 维数归纳还有哪些难点？ | [六点能量](raw/theory-map.md#e02)、[短置换](raw/theory-map.md#e03)、[分层核算](raw/theory-map.md#r03)和[控制器](raw/theory-map.md#r04) | 配对计算迹、并行加速与原文的整数数位模板 |

## 短置换、开放端口与对角论证

[18 页研究稿](lecture/tensor-routing.pdf) · [XeLaTeX 源稿](lecture/tensor-routing.tex) · [原文对照与反例](raw/tensor-routing.md) · [五个核验脚本](raw/routing-checks/)

探针只约束一条链的首尾，怎样让它支付沿途的布线费？第 2–6 页把正负两个方向的读数组成位移，沿链相加。保留一半库存，用另一半适应新探针，合并时的平方差足以抵消探针费用。扣除借线原价后，净费用为 $O_k(t^{p-1})nw$。先固定地址缩短比例 $t$，再令地址长度 $g$ 增长，$n=2^g$，$p>1$。

**适用前提**　两篇原文分别在已有 $k$ 维平坦空间且排除下一维的反设下构造矛盾。这份研读稿简化反证内部的步骤。第 7–11 页在有限域情形取固定有理数 $0<\kappa<1$，对宽 $w=\lceil g^{1+\kappa}\rceil$ 的带标记置换，给出大小 $O(nw)$ 的开放端口近似。此式不能直接取 $\kappa=0$。第 12 页在算术情形区分实际接线、启用体积与路径数。

第 13–17 页分开处理两种对角论证。有限域中固定网格外端点，按资源向量分配计算迹。有理数上用两层固定接线传递消息，允许整段外轨随公开计划换名，再用置换群求和消去换名，分别核对整除与绝对误差。第 18 页列出保留的原文输入和三个反例。

## 谱比较、网络压缩与算术转移

[18 页研究稿](lecture/tensor-comparison.pdf) · [XeLaTeX 源稿](lecture/tensor-comparison.tex) · [原文对照与反例](raw/tensor-comparison.md) · [三个核验脚本](raw/comparison-checks/)

从一个问题出发，哪些辅助量能在下一步消去？第 2–5 页用跨割抽线消去普通严格谱比较的额外副本，再用平方和处理插点。第 6–8 页把整除项的位平面合在一起，按每次能处理的位置数计费。若小误差逐元至多 $D^{-\ell}$，以 $D^h$ 清分母，在固定终端、已有模谱平坦空间、整除指数与 $\ell$ 都超线性的条件下，原高精度下界中的分母损失可改为

$$
\Delta(S)\log_2(1+h/\ell).
$$

第 9–10 页求出六点图在原需求比例下的最优 CAT(0) 比较常数 $1+\sqrt{13}/4$，实际整数装填留出余量。第 11–13 页以负载二范数处理重装，用一次乘子代入控制对置线的价格亏损。多轮路由和控制器的后续简化见[短置换研究稿](lecture/tensor-routing.pdf#page=12)。

第 14–17 页直接在张量坐标上求整除，用同一条格覆盖引理处理无穷处与有限处的转移。两条转移都能省去数域根判别式上界，仍保留共同分母高度、统一证书和各自的局部假设。第 18 页汇总适用边界与反例。

## 支撑函数与精确恒等式

[13 页研究稿](lecture/tensor-identities.pdf) · [XeLaTeX 源稿](lecture/tensor-identities.tex) · [原文对照与讨论](raw/tensor-identities.md) · [有限例核验](raw/check_identities.py)

三层平移的中点等号使共享指标与带评分外幂共用一个线段增量引理。第 2–4 页从整数平方的零集得到三角形上界，再用支撑函数恢复平均宽度。第 5–8 页把有限长度的损失归结为二项边缘的熵。设列基多面体仿射维数为 $d$，位置宽度为 $\Delta$，以自然对数计，则

$
0\le nF-M_n\le\frac{d\Delta}{2}\ln\big(2\pi e(n/4+1/12)\big).
$

第 13 页给出每个正整数 $d$ 都能达到对数首项的例子。第 9 页讨论平方距离与中心对称配置，第 10–11 页用一次体积比较处理多层整除。第 12 页只替换高整除分支的重复展开。

## 局部编码与对偶校验

[16 页研究稿](lecture/tensor-reciprocity.pdf) · [XeLaTeX 源稿](lecture/tensor-reciprocity.tex) · [讨论与反例](raw/tensor-reciprocity.md) · [三份核验脚本](raw/reciprocity-checks/)

第 2–6 页从可独立读出的数位出发，统一方向通量、有限阿贝尔码及格点校验。第 7–10 页说明双误差与固定精度下界用到的模谱和同格式条件。第 11–13 页给出两线交叉的整数构造，第 14–15 页单独简化路由中的局部供给和串联估价。第 16 页给出直接同位相接、过早截断中间态的反例。

## 本科生从这里开始

[张量欧氏几何与算术张量几何导论](lecture/intro.pdf) · [XeLaTeX 源稿](lecture/intro.tex)

读过矩阵乘法和秩即可开始。导论共 11 页，按三讲编排。第 5 页需要基础积分，高斯表示与矩阵乘法指数可选读。

| 页码 | 阅读目标 | 配套题册 |
| --- | --- | --- |
| 2–4 | 用矩阵展开判断局部变换是否可行，区分直和与普通和 | 第一题（4）、第三题（1）–（2） |
| 5–7 | 从投影算出半周长，比较构造成本与谱下界，理解矩阵乘法实例 | 第一、二题及第三题（3）–（4） |
| 8–11 | 通过同余与范数理解双误差，从有限估计推到渐近下界 | 第五、六题 |

第四题可在阅读原综述第 3 页的阿贝尔码公式之后完成。题册和逐题详解仍独立存放。导论的插图使用 TikZ。

## 算术张量几何的结论与证明路线

[算术张量几何概述](lecture/atg.pdf) · [XeLaTeX 源稿](lecture/atg.tex) · [续读记录与原文索引](raw/atg.md)

这份 12 页概述可以单独阅读。先看第 1 页的依赖图，再根据所关心的应用选择路线。第 12 页可按篇名回查原文。各页的「原文定位」链接指向 [OpenAI Math 的固定版本](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15)。

| 页码 | 要回答的问题 | 原文入口 |
| --- | --- | --- |
| 2–3 | 共享一个指标的代价如何确定？双误差下界与维数归纳如何配合？ | [E](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)、[A](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) |
| 4 | 如何用域迹合并不同赋值下的近似？怎样用于调节子秩？ | [A §16](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5957)、[L](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) |
| 5–7 | 怎样同时比较一组测试？周期关系何以沿群轨道传播？ | [H](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf)、[M](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) 及超越性应用 |
| 8 | 位置测试怎样约束 abc 三元组？怎样由素数和估计排除零点？ | [D](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-abc-conjecture-December-11-2026/paper.pdf)、[V](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf)、[R](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) |
| 9–10 | 数域和尺度变化时如何共用局部分布？窗口公式怎样导出高度限制？ | [S](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf)、[W](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf)、[F](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf)、[B](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf) |
| 11–12 | 哪些工具可单独使用？哪些结论列入了 Lean 目标？ | [发布方的范围说明](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs)及 20 篇原文索引 |

概述按预印本陈述结论，区分直接调用的定理与沿用的证明思路。续读记录列出版本、定理定位和算例，保留[初读讨论](raw/discussion.md)以及原有导论、综述和教学材料。

## 技术简化与固定比例误差下界

[算术张量几何的三种简化方法](lecture/atg-methods.pdf) · [XeLaTeX 源稿](lecture/atg-methods.tex) · [讨论、手算例与审查记录](raw/atg-methods.md)

这份研究稿对照 A、H、M、P、S 五篇预印本，区分原文的输入与自行推导的结论。只读固定比例误差下界可先看第 2–3 页。对于固定共享指标张量的幂，若整除指数趋于无穷且分母指数与整除指数之比趋零，相对 Frobenius 误差允许保持在任一固定的小于 1 的水平。第 3 页直接使用 A 定理 8.1，第 9 页通过有限估计得到同一结论。

| 页码 | 关注的问题 |
| --- | --- |
| 1–3 | 怎样选取平均系数与样本量，使两种坐标精度同时满足原定理？ |
| 4–7 | 如何用两个整数记录多类修正项，并由凸对偶恢复 A 定理 8.1 的系数？ |
| 8–11 | 相关性估计能否保留整除信息？怎样同时选择谱测度、核对线路替换的精度？ |
| 12–14 | 如何用带长度的模格统一消元、探针转移和窗口测试？ |
| 15–17 | 如何用次模函数的凸延拓替换 H 定理 B.7 的排序论证？哪些步骤仍需原文？ |

## 凸对偶、多线交叉与固定精度下界

[张量几何的凸对偶与网络缩并](lecture/tensor-duality.pdf) · [XeLaTeX 源稿](lecture/tensor-duality.tex) · [讨论、逐页审查与反例](raw/tensor-duality.md)

这份研究稿从 E 的两线交叉和 A 的双误差估计出发，研究多个分支各按自己的切割计算矩阵秩时的最优指数。固定线数，允许全部横截切割时，指数等于各条线维数增长指数的欧氏范数。三条单位线若删去一种切割，指数从 $\sqrt3$ 升至 $2$。

在实或复数上，若同格式的几何上界在各次幂均取等，整除指数和分母指数可以同时固定，相对 Frobenius 误差也可固定在小于 1 的水平。对置线满足这个条件。对一般共享指标的配置，可参阅上节的增长精度结论。

| 页码 | 阅读目标 |
| --- | --- |
| 2–6 | 从支撑函数推导直和、部分可读标记和内部守恒。比较单个网络与多个备选网络。 |
| 7–10 | 核对切割秩下界、任意输入维数的两线分解、符号串递推以及受限切割。 |
| 11–13 | 检查几何假设、抽样取整和整除层的频率约束，得到有限误差界。 |
| 14–16 | 通过固定次幂另证渐近结论，回到近似秩，并查找原文依赖。 |

## 分块、条件熵与固定精度的推广

[算术张量几何中的分块与条件熵](lecture/tensor-transfer.pdf) · [XeLaTeX 源稿](lecture/tensor-transfer.tex) · [讨论与核验](raw/tensor-transfer.md) · [有限例检查脚本](raw/tensor-transfer-check.py)

这份 15 页研究稿把展开系数按前缀和后缀排成矩阵。若秩随副本数次指数增长，分段所需的额外代价可忽略，段内的选择代价由条件熵控制。双误差的格盒论证集中在第 4–7 页，后续的范数与整除截断直接应用同一条定理。

| 页码 | 阅读目标 |
| --- | --- |
| 2–7 | 路径展开的下界。区分系数矩阵的秩与物理端点的切割秩，检查整体均方恒等式和格盒尺度。 |
| 8–10 | 从两状态例子看到条件熵节省的代价。若误差与保留部分正交，直接截断所需比例可取相对误差的平方。 |
| 11–13 | 从相关性和非零坐标数推出等宽支撑的固定精度下界。正方形例说明同格式上界可以失效。 |
| 14–15 | 用 A 定理 8.1 独立复核常数量级的亏损，查阅证明依赖。 |

只关心固定精度结论时，可先读第 2、12–14 页。更一般的非等宽支撑仍须另行检查上界。

## 本科导论与原综述的研读版本

| 记号 | OpenAI Math Release 预印本 | 版本 | 源码入口 |
| --- | --- | --- | --- |
| E | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) | 2026-11-24 | [引言](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) |
| A | [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) | 2026-12-11 | [全文](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) |

矩阵乘法选读另参见 [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026)。

[发布方说明](https://github.com/openai/math#readme)指出各稿验证进度不同。这里按上述版本整理，不宣称已复核全部证明或完成形式化验证。

## 进阶阅读与教学材料

| 先读 [讲义](lecture/guide.pdf) | 再查 [讨论](raw/discussion.md) | 最后做 [教学题](teaching/problems.pdf) |
| --- | --- | --- |
| 第 1–2 页，几何的对象与平均宽度 | 1–3，归一化与可实现性 | 第一课，复制区域与三角形网络 |
| 第 3 页，谱点存在性与切割公式 | 4–5，直和反例与码张量 | 第二课，同秩反例与陪集结构 |
| 第 4–5 页，近似下界与数域 | 6–9，秩估计、边界、域迹与参数 | 第三课，误差预算与域迹 |

先修知识为张量积、矩阵秩、凸集投影及初等概率。第三课最后一题用到二次数域的迹。[题册](teaching/problems.pdf)仅在问题二（2）、三（2）和六（3）附提示。[逐题详解](teaching/solutions.pdf)共 6 页，每题一页，按题册顺序解答全部 24 个小问。

[讲义源稿](lecture/guide.tex) · [题册源稿](teaching/problems.tex) · [解答源稿](teaching/solutions.tex)

在各自目录用 XeLaTeX 编译对应源稿两次。中文字体为 Noto Serif CJK SC，ATG 概述和研究稿还使用 Noto Sans CJK SC、Latin Modern Sans 和 Latin Modern Mono。可将导言区字体名替换为本机已安装的对应字体。
