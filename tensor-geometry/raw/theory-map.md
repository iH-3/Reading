# 张量几何的理论脉络与简化清单

2027-01-01 · [专题首页](../README.md) · [16 页总览](../lecture/theory-map.pdf) · [XeLaTeX 源稿](../lecture/theory-map.tex) · [依赖关系](#依赖关系) · [优先顺序](#优先顺序) · [研究问题](#研究问题) · [版本与记录](#版本与记录)

这份清单回答两个问题。读到某个结论，哪些步骤已经有更短或更通用的论证？若要继续简化，哪些输入和误差控制必须保留？范围限于本专题已研读的欧氏张量几何、算术张量几何及相关应用中的关键步骤。

## 按状态查找

- **已初步简化**　能在研读稿中找到可替代某一步的短证、统一估计或可复用的分解。上游定理可能仍沿用原文。
- **待简化**　主步骤仍依赖原论证。若只有部分环节已替换，在条目中注明，保留整体状态。
- 原文链接定位所用输入或最接近的原论证。多线递推、系数分块、误差比例及等宽支撑等延伸见相应研读稿。原文未必有这些推广。状态不代表原论文的审查结论，条目数量也不能衡量证明完成比例。

点击编号查看原文行号、讲义页码和保留条件。组内每个编号对应一个步骤。下表的页码指本次总览，条目内的页码指各篇研读稿。

| 主题 | 已初步简化 | 待简化 | 总览页 |
| --- | --- | --- | ---: |
| G　欧氏谱与共享指标 | [G01](#g01) · [G02](#g02) · [G03](#g03) · [G04](#g04) | — | [3](../lecture/theory-map.pdf#page=3) |
| N　网络与曲率 | [N01](#n01) · [N02](#n02) · [N03](#n03) · [N04](#n04) | — | [4](../lecture/theory-map.pdf#page=4) |
| C　交叉与秩指数 | [C01](#c01) · [C02](#c02) · [C03](#c03) · [C04](#c04) | — | [5](../lecture/theory-map.pdf#page=5) |
| E　欧氏谱的高维存在性 | [E01](#e01) · [E02](#e02) · [E03](#e03) · [E04](#e04) | — | [6](../lecture/theory-map.pdf#page=6) |
| A　模比较与边界通量 | [A01](#a01) · [A02](#a02) · [A03](#a03) · [A04](#a04) | — | [7](../lecture/theory-map.pdf#page=7) |
| B　格盒与误差传递 | [B01](#b01) · [B02](#b02) · [B03](#b03) · [B04](#b04) | — | [8](../lecture/theory-map.pdf#page=8) |
| T　分块与条件熵 | [T01](#t01) · [T02](#t02) · [T03](#t03) · [T04](#t04) | — | [9](../lecture/theory-map.pdf#page=9) |
| F　截断与相关性 | [F01](#f01) · [F02](#f02) · [F03](#f03) · [F04](#f04) | — | [10](../lecture/theory-map.pdf#page=10) |
| L　固定比例误差下界 | [L01](#l01) · [L02](#l02) · [L03](#l03) · [L04](#l04) | — | [11](../lecture/theory-map.pdf#page=11) |
| R　升维与线路替换 | [R01](#r01) · [R02](#r02) · [R03](#r03) · [R04](#r04) | — | [12](../lecture/theory-map.pdf#page=12) |
| D　域迹与跨赋值比较 | [D01](#d01) · [D02](#d02) | [D03](#d03) · [D04](#d04) | [13](../lecture/theory-map.pdf#page=13) |
| V　长度、消元与窗口 | [V01](#v01) · [V02](#v02) · [V03](#v03) · [V04](#v04) | — | [14](../lecture/theory-map.pdf#page=14) |
| X　结构化张量与应用 | [X01](#x01) · [X02](#x02) | [X03](#x03) · [X04](#x04) | [15](../lecture/theory-map.pdf#page=15) |
| **共 52 项** | **48 项** | **4 项** | |

## 依赖关系

对每个有限支撑 $I$，记共享指标为 $D_I(d)=\sum_{j=1}^d\bigotimes_{x\in I}e_j^{(x)}$。固定位置集 $S$ 和 $Y=\bigotimes_\nu D_{I_\nu}(d_\nu)$。令 $g$ 为标准高斯向量，采用以比特为单位的对数。

$$
\Delta(I)=\sqrt{2\pi}\,\mathbb E\max_{x\in I}\langle g,x\rangle,\qquad
W=\Delta(S),\qquad
w=w(Y)=\sum_\nu\Delta(I_\nu)\log_2 d_\nu.
$$

下文 $H$ 为整片欧氏空间上的普通相容谱时，记 $\mathcal P(T)=\sup_H H(T)$。同一谱下可以对张量积相加。对不同因子分别取上确界一般只能得到上界。说到一般谱空间或模比较时另行注明。

| 要查的结论 | 依赖的步骤 | 需要防止的误用 |
| --- | --- | --- |
| 欧氏谱的几何与存在 | [C01](#c01) 的有限恒等式参与 [N03](#n03) 范数刚性与 [N04](#n04) 曲率证明。[E01](#e01) 至 [E04](#e04) 处理高维存在。[G04](#g04) 在已有平坦空间内定价。 | 不能用高维存在反过来证明局部刚性。 |
| 多线交叉的精确指数 | [C01](#c01) 供给 [C03](#c03) 的上界。[G03](#g03)、[G04](#g04) 与两中心网络给出 [C02](#c02) 的下界。 | 上界要求同一分解同时控制各项。下界允许随放置选分支。 |
| 模谱升维 | 在已有的 $k$ 维中，由 [A03](#a03)、[A04](#a04) 与 [B01](#b01) 建立原文 A 第 8 节的条件下界。再经 [R01](#r01) 至 [R04](#r04) 排除下一维缺失。 | 普通谱给价格。模谱假设服务于算术比较。归纳不需要预先调用任意维模谱存在性。 |
| 路径系数与算术误差 | [T01](#t01) 与 [T02](#t02) 控制分段数和段内选择。[B02](#b02) 至 [B04](#b04) 使 [T03](#t03) 能合并各段。[F01](#f01) 至 [F03](#f03) 把截断问题化为频率约束。 | 系数按副本顺序展平。它的秩与沿物理位置算出的切割秩要分开控制。 |
| 固定比例误差 | [F04](#f04) 提供格上抽样。[L01](#l01) 处理增长精度。[L02](#l02) 和 [L03](#l03) 各有几何前提。[L04](#l04) 可从 A 定理 8.1 单独核对亏损的阶。 | 有下极限估计时仍须另查上界。 |
| 从局部读数到应用 | [D01](#d01) 用域迹或行格得到整除张量。[D02](#d02) 至 [D04](#d04) 处理同步选取和算术传输。[V01](#v01) 至 [V04](#v04) 只替换其中若干长度计算。 | [X04](#x04) 仍需窗口实现、提取及相应高度估计。 |
| 局部读数与有限阿贝尔码 | [A04](#a04) 给编码下界，[X01](#x01) 确定最优读数。[B01](#b01) 的对偶校验再将局部条件传到有限区域的边界。 | 下界需要相应的精度假设。投影读码本身不会控制舍入误差。 |
| 带评分外幂 | [G04](#g04) 和 [X02](#x02) 共用线段增量。[外幂稿第 8 页](../lecture/tensor-identities.pdf#page=8)的有限误差界可以独立于随机扰动公式阅读。 | 单列二项边缘不保证联合分布唯一。 |

### 三个检验例

1. **删去一种切割。** 三条指数均为一的独立线允许四种横截切割时最优指数为 $\sqrt3$，删去一种后为 $2$。可用 [C04](#c04) 检查一次构造有没有再次使用了被禁止的切割。
2. **误差是否正交。** 令 $X=Y-L$，$\epsilon=\lVert L\rVert_F/\lVert Y\rVert_F$，$0<\epsilon<1$。[F01](#f01) 中若 $X\perp L$，直接截断的临界比例为 $\epsilon^2$。若 $L=\epsilon Y$，则为 $\epsilon$。只给范数比，不能直接采用平方。
3. **正方形上的下界。** 单位正方形四顶点共享一比特，$w=W=2$。在 [L03](#l03) 中取 $D=2,B=0,Q=1,\epsilon_*=1/2$，有 $\mathcal P(Z_n)\ge2n-9$。同格式沿两条对角线各传 $n$ 比特得 $T_n$，价格为 $2\sqrt2\,n$。取 $G_n=2T_n,L_n=0$，由 $2T_n=Y^{\otimes n}-Z_n$ 和普通和上界反推，充分大时 $\mathcal P(Z_n)\ge 2\sqrt2\,n-2$。因而 $\mathcal P(Z_n)/n$ 未必收敛到 $2$。[推导见条件熵稿第 13 页](../lecture/tensor-transfer.pdf#page=13)。

以下各组末行的「相关条目」也包括比较与应用。证明依赖的方向以本节和具体论证为准。

## G　谱值、放置与共享指标

张量系数所在的域与放置指标的实欧氏空间分开。先固定一个相容谱系统，比较完成后才考虑不同谱的上确界。

### G01

**从全部谱点的比较回到限制**　已初步简化

非零 $X,Y$ 在每个普通谱点严格满足 $f(X)<f(Y)$ 时，充分大 $n$ 有 $X^{\otimes n}\le Y^{\otimes n}$。每个切割可抽一条线，沿生成树把余下幂次换成共同选择指标。

**适用边界**　使用弱渐近谱定理，或从 E 的固定副本结论出发。只在一个放置上比较或将严格号改为弱号，都不能照搬。

原文输入　[E 严格谱比较][src-G01-1]　｜　研读稿　[谱比较 2–3 页](../lecture/tensor-comparison.pdf#page=2) · [本科导论 4 页](../lecture/intro.pdf#page=4) · [综述 1 页](../lecture/guide.pdf#page=1)

### G02

**把全部放置写成一个凸集**　已初步简化

对等距不变、齐次的谱系统，$H(T;x)$ 是放置的次线性函数。以支撑函数表示后，张量积对应 Minkowski 和，合并腿对应对偶向量相加。

**适用边界**　输入仍包括联合凸性和谱系统的存在性。各切割的投影只给出矩阵秩，通常不足以恢复整个凸集。

原文输入　[E 不变谱][src-G02-1] · [A 支撑函数][src-G02-2]　｜　研读稿　[凸对偶 2 页](../lecture/tensor-duality.pdf#page=2)

### G03

**直和、普通和与局部可读标记**　已初步简化

直和的对数和公式等价于对分支概率优化线性价格与熵。若仅在部分位置可读，只按这些位置的宽度支付标记熵。沿树按到达概率累计。

**适用边界**　全位置直和取等。普通和给上界，部分可读给下界。逐个张量换取最优谱后不能继续使用乘积等式。

原文输入　[E 归一化][src-G03-1] · [A 可读标记][src-G03-2]　｜　研读稿　[凸对偶 3 页](../lecture/tensor-duality.pdf#page=3) · [条件熵 2 页](../lecture/tensor-transfer.pdf#page=2)　｜　相关条目　[G02](#g02)

### G04

**从线长推出共享指标的平均宽度**　已初步简化

三层平移的凸性与次模性迫使线段增量恒定。整数平方的零集给出三角形上界。差体补齐反向，再用支撑函数的半空间判别推得每比特价格等于平均宽度。

**适用边界**　用整片欧氏平坦空间及复制命题。全球面仅靠线段不能识别一般的奇部。省掉齐次化不意味着所有张量的价格都齐次。

原文输入　[E 复制][src-G04-1] · [E 三角形][src-G04-2] · [E 平均宽度][src-G04-3]　｜　研读稿　[恒等式 2–4 页](../lecture/tensor-identities.pdf#page=2) · [综述 2 页](../lecture/guide.pdf#page=2)

[返回状态表](#按状态查找)

## N　网络消元、极点与曲率

固定网络、多个备选网络和任意谱空间中的几何刚性，分别对应三种量词。先确定在何处可以重新选择内部位置。

### N01

**消去网络的内部位置**　已初步简化

各元件的对偶向量在节点相加。把内部位置取下确界，等于要求内部节点向量和为零后对外部配对取最大。粘合端口时令两侧向量互为相反数。

**适用边界**　等号计算给定容量下最好的几何上界。具体局部映射可能继续损失谱值，不能由此构造张量限制。

原文输入　[E 移动指标][src-N01-1]　｜　研读稿　[凸对偶 4 页](../lecture/tensor-duality.pdf#page=4)　｜　相关条目　[G02](#g02)

### N02

**单个网络与多个分支**　已初步简化

单个共享指标网络的比较可对阈值切割积分。对多分支线网，目标的极点也是外部容量球乘积的极点时，每组极端向量都须由一个分支同时容纳。分支可随整组向量改变。

**适用边界**　要先核对外部容量。四端点例在直线上通过全部测试，在平面上的目标值为 $4$，两个备选网络都只有 $2\sqrt2$。

原文输入　[E 复制代价][src-N02-1] · [E 切割的限制][src-N02-2]　｜　研读稿　[凸对偶 5–6 页](../lecture/tensor-duality.pdf#page=5)　｜　相关条目　[N01](#n01) · [G04](#g04)

### N03

**赋范平面的刚性**　已初步简化

对两套中心分别取下确界，以极点判据结合偏移交叉。变化偏移量使两种切割至少一种可行，推出对偶范数的平行四边形律，省去挑选可微点。

**适用边界**　这里只用有限点集能按比例实现及交叉恒等式。不能先假定高维谱平坦空间存在，否则刚性论证会循环。

原文输入　[E 范数刚性][src-N03-1]　｜　研读稿　[凸对偶 6 页](../lecture/tensor-duality.pdf#page=6)　｜　相关条目　[N01](#n01) · [C01](#c01)

### N04

**从局部刚性到非正曲率**　已初步简化

在任意测地分点处取切向射线。加权平方恒等式把距离余项分成一个非负一次项和两个径向缺口。内分点取等给出欧氏扇形，再成对加入中点以延拓中心对称配置。

**适用边界**　仍用测地谱扩张和欧氏扇形引理。端点处取等不推出扇形刚性。延拓假设有限点集的全部两两距离已知。

原文输入　[E 联合凸性][src-N04-1] · [E 曲率与填充][src-N04-2]　｜　研读稿　[恒等式 9 页](../lecture/tensor-identities.pdf#page=9) · [凸对偶 6 页](../lecture/tensor-duality.pdf#page=6)　｜　相关条目　[N03](#n03)

[返回状态表](#按状态查找)

## C　交叉分解与精确秩指数

每条线连接一对端点。横截切割从每对选一端放在左边。沿各自切割求矩阵秩，同类先合并，再最小化最大分支秩。

### C01

**带偏移的两线整数分解**　已初步简化

给定两线的比特增长率 $t,u>0$，令 $s=t^2+u^2$。对 $|\delta|<s$，E 选取维数，把恒等线之积精确写成两项，各自沿指定切割的秩指数至多为 $\sqrt{s\pm\delta}$。

**适用边界**　两端外代数变量直接给出单位配对，再取系数得到整数分解。保留原态数渐近，中间态不能照搬输入能量截断。

原文输入　[E 两线定理][src-C01-1] · [E 整数分解][src-C01-2]　｜　研读稿　[对偶校验 11–13 页](../lecture/tensor-reciprocity.pdf#page=11) · [对偶校验 16 页](../lecture/tensor-reciprocity.pdf#page=16) · [凸对偶 9 页](../lecture/tensor-duality.pdf#page=9)

### C02

**有限尺度的切割下界**　已初步简化

把 $M$ 个非零项按各自的切割秩 $r_j$ 重建成两中心网络。令 $t_i=\log_2 d_i$，$s=\sum_i t_i$。端点放在 $\pm u_i$，$u_i$ 为任意单位向量。用加权平方距离估计。

**适用边界**　和的谱价至少 $2s-E$ 时，某项满足 $\log_2 r_j\ge\|\sum_i\sigma_{ji}t_iu_i\|-\sqrt{s(E+W\log_2M)}$。$E\ge0$ 为亏损上界，$\sigma_{ji}=\pm1$ 表示横截方向。分支 $j$ 可随放置改变。

原文输入　[E 两线下界][src-C02-1]　｜　研读稿　[凸对偶 7–8 页](../lecture/tensor-duality.pdf#page=7)　｜　相关条目　[N01](#n01) · [G03](#g03)

### C03

**任意维数与多线递推**　已初步简化

按实际维数反选能量阈值，再截取坐标。把父切割的秩分解视作中间线，和下一条线交叉。由此一并处理零向量、端点偏移及中间秩随规模变化。

**适用边界**　固定线数，$\log_2 d_i=nb_i+o(n)$，允许全部横截切割，精确指数为 $\sqrt{\sum_i b_i^2}$。上界用同一列分解，下界选出的分支可变。

原文输入　[E 状态数][src-C03-1] · [E 偏移参数][src-C01-1]　｜　研读稿　[凸对偶 8–9 页](../lecture/tensor-duality.pdf#page=8)　｜　相关条目　[C01](#c01) · [C02](#c02)

### C04

**不同预算与删去切割**　已初步简化

两线先检查单项能否负担全秩，否则检验偏移区间。三线指数为 $a,a,c>0$ 且删去一种横截切割时，平衡剩余三种符号和，得到 $(c+\sqrt{c^2+8a^2})/2$。

**适用边界**　三条单位线的指数由 $\sqrt3$ 升至 $2$。向量下界可写成半定规划，一般切割族能否达到它另列为研究问题。

原文输入　[E 两线输入][src-C04-1]　｜　研读稿　[凸对偶 7 页](../lecture/tensor-duality.pdf#page=7) · [凸对偶 10 页](../lecture/tensor-duality.pdf#page=10)　｜　相关条目　[C02](#c02) · [C03](#c03)

[返回状态表](#按状态查找)

## E　欧氏谱平坦空间的存在性

以下四项对应 E 的高维存在性路线。它们与在已经存在的平坦空间上求共享指标价格是不同的任务。

### E01

**最大维数与立方体排除**　已初步简化

在允许测地谱扩张、缩放与超极限的类中，任意逼近 $\{\pm e_i\}_{i=1}^d$ 的距离就能得到 $d$ 维平坦空间。极限后填满凸包，在中心放大。

**适用边界**　仍用中心对称延拓与原文的域转移。各维存在之后，可用正交群不动点定理替换挑选不变系统的高斯估计。

原文输入　[E 存在路线][src-E01-1] · [E 不变化][src-E01-2]　｜　研读稿　[谱比较 5 页](../lecture/tensor-comparison.pdf#page=5) · [综述 3 页](../lecture/guide.pdf#page=3) · [凸对偶 2 页](../lecture/tensor-duality.pdf#page=2) · [恒等式 9 页](../lecture/tensor-identities.pdf#page=9)　｜　相关条目　[N04](#n04)

### E02

**六点替换和网络能量下降**　已初步简化

两次消元及一个等边构型给出六点图在原需求比下的最优通用常数 $1+\sqrt{13}/4$。预分配二进有理质量，平分整数宽度，只剩宽度余数。

**适用边界**　最优性针对给定八条边及全部 CAT(0) 空间。实际迭代取 $61/32$，恢复度数前的能量系数为 $61/64$。局部转换与端口图仍用原文。

原文输入　[E 六点布局][src-E02-1] · [E 迭代压缩][src-E02-2]　｜　研读稿　[谱比较 9–10 页](../lecture/tensor-comparison.pdf#page=9) · [综述 3 页](../lecture/guide.pdf#page=3) · [算术概述 3 页](../lecture/atg.pdf#page=3)　｜　相关条目　[E01](#e01) · [G01](#g01)

### E03

**带标记置换与局部距离测试**　已初步简化

把正负读数合成位移，沿链相加，以两半库存合并时的平方差支付探针。共同掩码上的等式检验免去局部排序，数据和核验沿同一宽度序列归纳。

**适用边界**　在有限域最大平坦维数反设下，固定有理数 $0<\kappa<1$，宽 $w=\lceil g^{1+\kappa}\rceil$ 时大小 $O(2^g w)$，端口开放。仍用稀疏压实与批量修正。

原文输入　[E 局部路由][src-E03-1] · [E 较短调用][src-E03-2]　｜　研读稿　[短置换 2–11 页](../lecture/tensor-routing.pdf#page=2) · [综述 3 页](../lecture/guide.pdf#page=3)　｜　相关条目　[E01](#e01)

### E04

**摊销模拟与对角矛盾**　已初步简化

固定外端点，只缩放内部网格。沿轨投影求和给出统一误差界，复用和对角论证共用此式。按资源向量二分舍入，省去逐坐标分箱。

**适用边界**　保留配对输入的计算迹和通用加权机器。复制数与折价要有预先统一的界，精确分支必须逐项保持重数。

原文输入　[E 摊销模拟][src-E04-1] · [E 原网格编程][src-E04-2]　｜　研读稿　[短置换 13–14 页](../lecture/tensor-routing.pdf#page=13) · [综述 3 页](../lecture/guide.pdf#page=3)　｜　相关条目　[E02](#e02) · [E03](#e03)

[返回状态表](#按状态查找)

## A　从单次切割到边界通量

模谱比较记录双重精度。最后用于下界的数值仍是整个欧氏空间上的普通谱值。原文先在已有的维数中建立条件定理。

### A01

**双误差下的单次矩阵秩**　已初步简化

抽取一个相对误差受控的单位块。向核上补二倍恒等映射，保持到等距嵌入的平方距离不变。一次体积比较同时计入缺失的维数、分母和各素数处的整除性。

**适用边界**　固定分母和精度时，每个相对误差小于一的固定比例都保住正的秩比例。带符号的块按支撑矩形数归一化。只给单切割下界。

原文输入　[A 单次切割][src-A01-1] · [A 积分局限][src-A01-2]　｜　研读稿　[恒等式 10–11 页](../lecture/tensor-identities.pdf#page=10) · [本科导论 8–9 页](../lecture/intro.pdf#page=8)

### A02

**模比较、换底与插点**　已初步简化

局部实矩阵只需控制最大绝对行和，最后统一舍入。插点时用平方和分离有限测试，按比例的分母成束配对，传较短一侧即可。

**适用边界**　复合前先把外层映射放回格上，以免破坏整除。仍用模谱比较定理。精度率先给定，随后才取全部充分大的幂次。

原文输入　[A 模比较][src-A02-1] · [A 换底与插点][src-A02-2]　｜　研读稿　[谱比较 4–5 页](../lecture/tensor-comparison.pdf#page=4) · [算术概述 3 页](../lecture/atg.pdf#page=3) · [本科导论 9 页](../lecture/intro.pdf#page=9)

### A03

**高精度下界与分母损失**　已初步简化

对整除项先取共同数位，之后只跟踪总指数。按首次返回位置计数，把下界中的分母损失降到 $\Delta(S)\log_2(1+h/\ell)$。

**适用边界**　小误差逐元至多 $D^{-\ell}$，以 $D^h$ 清分母。整除指数与 $\ell$ 都要超线性。固定终端与模谱平坦空间仍必需，秩一反例达到对数首项。

原文输入　[A 反例][src-A03-1] · [A 提升][src-A03-2] · [A 高分支][src-A03-3]　｜　研读稿　[谱比较 6–8 页](../lecture/tensor-comparison.pdf#page=6) · [算术概述 3 页](../lecture/atg.pdf#page=3) · [恒等式 12 页](../lecture/tensor-identities.pdf#page=12)　｜　相关条目　[A02](#a02)

### A04

**由方向输入恢复边界下界**　已初步简化

把能将支撑双射到直积的各组局部读数写成凸包。对有限方向网最大化支撑函数，远端解码得到宽度下界，允许只读一个字母的部分数位。

**适用边界**　固定空间维数，仍需高精度定理、整数插值与可读标记复制。要求在所有完备普通谱空间的非扩张像上给出统一谱上界。

原文输入　[A 通量引理][src-A04-1] · [A 远端解码][src-A04-2]　｜　研读稿　[对偶校验 2–3 页](../lecture/tensor-reciprocity.pdf#page=2) · [条件熵 6–7 页](../lecture/tensor-transfer.pdf#page=6)　｜　相关条目　[A03](#a03) · [N04](#n04)

[返回状态表](#按状态查找)

## B　格盒中的四个技术步骤

将理想目标、算术误差和谱估价分开。格盒先给出方向通量，随机化传递范数，辅助线控制估价，最后才取边界极限。

### B01

**格点校验与方向扫描**　已初步简化

把循环群求和校验换成有限阿贝尔码的对偶码。按素幂分量反接数位，按方向次序扫描，边界自由位唯一确定全局解。内部端口成对消去，任意有限区域都有通量恒等式。

**适用边界**　同位直接相接可能丢失自由位。使用渐近下界时仍须控制边界规模、区域直径与记录开销。

原文输入　[A 格盒构造][src-B01-1] · [A 通量计算][src-B01-2]　｜　研读稿　[对偶校验 5–6 页](../lecture/tensor-reciprocity.pdf#page=5) · [对偶校验 16 页](../lecture/tensor-reciprocity.pdf#page=16) · [条件熵 6 页](../lecture/tensor-transfer.pdf#page=6)　｜　相关条目　[A04](#a04)

### B02

**一次测试多种谱费用**　已初步简化

用有限组价格及选择标记宽度构成一个连续标量函数。若它在原平坦空间上有上界，同一组辅助线可在任一非扩张像上同时补偿这些量的变化。

**适用边界**　一般像上的标记宽度未必受原宽度控制。紧性与延拓仍用原文，虚拟辅助线的费用必须在通量和上界两侧同时出现。

原文输入　[A 辅助线][src-B02-1]　｜　研读稿　[简化方法 5–6 页](../lecture/atg-methods.pdf#page=5) · [条件熵 5 页](../lecture/tensor-transfer.pdf#page=5)　｜　相关条目　[G03](#g03) · [A04](#a04)

### B03

**对整个误差做均方估计**　已初步简化

把带随机符号与置换的收缩记作 $C$。异列内积的期望为零，置换使各列的平均平方长度相同，故 $\mathbb E(C^*C)$ 是标量矩阵。用理想输入确定系数。

**适用边界**　输入可以跨副本相关。须对所有项共用同一次随机选择，保证逐坐标格条件；若把前缀拆开单独估范数，可能破坏相消。

原文输入　[A 随机扫描][src-B03-1]　｜　研读稿　[简化方法 5 页](../lecture/atg-methods.pdf#page=5) · [条件熵 6 页](../lecture/tensor-transfer.pdf#page=6)　｜　相关条目　[B01](#b01)

### B04

**从体积指数到边界尺度**　已初步简化

设 $r$ 为固定格轴数，边长 $R$，每中心 $t$ 份，总数 $m=tR^r$，边界尺度 $N=m/R$。让 $R$ 足够慢地趋于无穷，容纳次指数秩的跨段求和。

**适用边界**　先固定辅助线和容差，再选边长。要同时满足记录总数的对数与清分母损失均为 $o(N)$。固定网格上仍需非扩张延拓。

原文输入　[A 固定网格][src-B04-1] · [A 延拓][src-B04-2]　｜　研读稿　[简化方法 6 页](../lecture/atg-methods.pdf#page=6) · [条件熵 7 页](../lecture/tensor-transfer.pdf#page=7)　｜　相关条目　[A04](#a04) · [B02](#b02) · [B03](#b03) · [T01](#t01)

[返回状态表](#按状态查找)

## T　分块、条件熵与路径展开

这里的秩按副本顺序切开系数数组。它度量前缀需传给后缀的线性信息，与物理位置上的切割秩分开记录。

### T01

**用后缀函数分开相邻段**　已初步简化

每个切口以后缀函数空间为基。其维数等于系数矩阵的秩。先按段频率与端点分表，再展开基指标，保留表内逐字相消。

**适用边界**　这一步用已有张量列车分解。须核对最大秩 $r_n$ 满足 $\log(1+r_n)=o(n)$，以及每张表有实际非零系数的路径。

原文输入　[TT 2.1][src-T01-1] · [A 原分组][src-T01-2]　｜　研读稿　[条件熵 3–4 页](../lecture/tensor-transfer.pdf#page=3)　｜　相关条目　[G03](#g03)

### T02

**用出边清单替代逐字计数**　已初步简化

固定路径起点，各顶点按时间排列的出边清单唯一决定路径。段内选择代价由边分布的熵减去起点分布的熵给出上界。

**适用边界**　图与边张量须固定。平行边各算一个字母。两状态全转移例每步只付一比特，若把四条边独立计数则可能多付一比特。

原文输入　[A 选择开销][src-T01-2]　｜　研读稿　[条件熵 3–4 页](../lecture/tensor-transfer.pdf#page=3) · [条件熵 8 页](../lecture/tensor-transfer.pdf#page=8)　｜　相关条目　[T01](#t01)

### T03

**统一不同段的谱选择**　已初步简化

将单段的最优线性价格加上条件熵费用，取最小凹上界。由各段真实长度加权，恢复某条非零系数路径的总频率。

**适用边界**　谱上确界与求和不可随意交换。相对范数误差须指数衰减。若另有整除项，其指数须至少线性增长，且小误差的清分母指数 $h_n$ 满足 $\log(2+h_n)=o(n)$。

原文输入　[A 测试原理][src-B02-1] · [A 网格][src-T03-2]　｜　研读稿　[条件熵 3 页](../lecture/tensor-transfer.pdf#page=3) · [条件熵 5–7 页](../lecture/tensor-transfer.pdf#page=5) · [对偶校验 7–8 页](../lecture/tensor-reciprocity.pdf#page=7)　｜　相关条目　[B04](#b04) · [T02](#t02)

### T04

**用顶点权重直接给出必要预算**　已初步简化

逐行应用对数和的熵公式，加入终点权重除以起点权重。沿路径相乘只剩首尾，除以长度后消失。单顶点时恢复带权和。

**适用边界**　禁止连续选一时，每步熵至多 $\log_2((1+\sqrt5)/2)$。预算不够只能排除满足所给系数秩与精度条件的表示。

原文输入　[A 选择开销][src-T01-2]　｜　研读稿　[条件熵 8 页](../lecture/tensor-transfer.pdf#page=8) · [条件熵 10 页](../lecture/tensor-transfer.pdf#page=10)　｜　相关条目　[T03](#t03)

[返回状态表](#按状态查找)

## F　双误差截断与相关性

写 $Y=Z+G+L$，$Z$ 在分母格内，$G$ 为高整除项，$L$ 为小范数项。字的次数、总整除指数和系数矩阵的秩各司其职。

### F01

**以向量值多项式截断范数尾项**　已初步简化

先置 $X=Y-L$，取 $(X+zL)^{\otimes n}$ 的系数。半径 $r>1$ 上的最大范数给出指数尾界。取 $r=2$ 并用三角不等式就恢复原比例。

**适用边界**　令 $\epsilon=\|L\|_F/\|Y\|_F<1$。若 $X\perp L$，截断比例可取任意大于 $\epsilon^2$ 的数。若 $L=\epsilon Y$，阈值为 $\epsilon$。

原文输入　[A 范数尾项][src-F01-1]　｜　研读稿　[条件熵 9 页](../lecture/tensor-transfer.pdf#page=9)　｜　相关条目　[B03](#b03)

### F02

**以总指数截断整除项**　已初步简化

先处理范数尾和，再拆开 $Z+G$。只记录误差次数和各层整除指数之和。前缀给出的两项整数决定剩余允许字，固定层数时每个切口仅有 $O(n^2)$ 类行。

**适用边界**　小误差自身的分母也要计入。对合数底只用已知格的乘法包含关系，无需假设精确整除阶相加。

原文输入　[A 整除尾项][src-F02-1]　｜　研读稿　[简化方法 5–7 页](../lecture/atg-methods.pdf#page=5) · [条件熵 10 页](../lecture/tensor-transfer.pdf#page=10)　｜　相关条目　[F01](#f01) · [T01](#t01)

### F03

**由计数约束恢复熵系数**　已初步简化

两项预算可取非负乘子，合成带权对数和。若各修正项有单独的频率上限，用交叉熵在预算端点一次代入，即可同时处理任意有限多项。

**适用边界**　用 $\alpha$ 限制小误差频率，$\beta=B/(B+Q)$ 限制整除项频率。须有 $\theta=1-\alpha-\beta>0$。粗取熵上界 $\log_2 3$ 会丢掉零误差角点。

原文输入　[A 双误差][src-F03-1] · [A 端点][src-F03-2]　｜　研读稿　[恒等式 11 页](../lecture/tensor-identities.pdf#page=11) · [对偶校验 8 页](../lecture/tensor-reciprocity.pdf#page=8) · [条件熵 10 页](../lecture/tensor-transfer.pdf#page=10)　｜　相关条目　[F02](#f02) · [T04](#t04)

### F04

**格上抽样与相关性**　已初步简化

给每组共享指标同时置换字母，以配对符号消掉不一致的元组。用样本数补偿格上缩放，保留方差和取整偏差，得到带整除层的相关性估计。

**适用边界**　需非零相关性。先固定抽样块长，应用带权估计后再放大块长。直接除以样本数可能在分母中引入其他素因子。

原文输入　[A 投影平均][src-F04-1]　｜　研读稿　[简化方法 8–9 页](../lecture/atg-methods.pdf#page=8) · [条件熵 11 页](../lecture/tensor-transfer.pdf#page=11) · [对偶校验 9 页](../lecture/tensor-reciprocity.pdf#page=9)　｜　相关条目　[F03](#f03)

[返回状态表](#按状态查找)

## L　固定误差与固定整除精度

设 $Y^{\otimes n}=Z_n+G_n+L_n$，相对误差一致不超过 $\epsilon_*<1$。分母指数为 $B$，整除指数为 $Q$，底数为固定偶数。区分下界与等式。
逐坐标要求 $Z_n\in D^{-B}\mathbb Z$、$G_n\in D^Q\mathbb Z$，其中 $D\ge 2$，$B\ge 0$、$Q\ge 1$ 为整数。L01 允许指数随幂次变化，L02 至 L04 固定这些参数。

### L01

**一般共享指标的增长精度**　已初步简化

固定目标。若 $Q_n\to\infty$ 且 $B_n=o(Q_n)$，可选中间缩放指数，使新误差趋零而分母占比仍趋零。直接用 A 定理 8.1，得到每份谱值下极限至少为 $w$。

**适用边界**　这是允许固定相对误差的一组充分条件。A 推论 1.2 的原条件是误差与分母相对比例均趋零，不能把精度增长说成必要。

原文输入　[A 原渐近式][src-L01-1] · [A 双误差][src-F03-1]　｜　研读稿　[简化方法 2–3 页](../lecture/atg-methods.pdf#page=2) · [简化方法 9 页](../lecture/atg-methods.pdf#page=9)　｜　相关条目　[F03](#f03) · [F04](#f04)

### L02

**同格式上界取等时的极限**　已初步简化

若每个幂次中同格式的谱价都至多为 $nw$，整除层的谱超额消失。固定 $B,Q$ 时有 $0\le nw-\mathcal P(Z_n)\le C$。共点的线段乘积满足该条件。

**适用边界**　上界本身是前提。对置端点满足它，故允许固定误差和固定精度仍保持多线指数。实线上两段不相交的线可重接出更高价格。

原文输入　[A 几何上界][src-L02-1] · [A 对置端点][src-L02-2]　｜　研读稿　[凸对偶 11–15 页](../lecture/tensor-duality.pdf#page=11) · [对偶校验 10 页](../lecture/tensor-reciprocity.pdf#page=10)　｜　相关条目　[F04](#f04) · [C02](#c02)

### L03

**等宽支撑的固定精度下界**　已初步简化

只在 $\mathcal P(Z_n)<nw$ 时考虑亏损。用 $G_n=X_n-Z_n$ 估计整除项，再由坐标格得 $\lvert\operatorname{supp} X_n\rvert\le D^{2B}\lVert X_n\rVert_F^2$，其中 $X_n=Y^{\otimes n}-L_n$。

**适用边界**　当每个支撑的平均宽度都等于全体宽度时，得 $\mathcal P(Z_n)\ge nw-O(1)$。正方形的两条对角线说明不能一般地把下界写成极限等式。

原文输入　[A 双误差][src-F03-1] · [A 相关性][src-F04-1]　｜　研读稿　[条件熵 12–13 页](../lecture/tensor-transfer.pdf#page=12)　｜　相关条目　[F04](#f04) · [G03](#g03)

### L04

**固定一次辅助幂的短证**　已初步简化

若只需常数量级，取 $c=bQ-1$，一次抽样后保留纯整除项，令新整除指数为一。用望远镜恒等式展开差，每项只保留一个 $Z$，其余因子用谱上界。

**适用边界**　辅助次数 $b$ 只按精度与统一误差界选。一般得到 $O(u+W)$ 亏损，其中 $u$ 控制 $X$ 的谱超额。短证不提供正方形例的常数九。

原文输入　[A 双误差][src-F03-1] · [A 抽样][src-L04-2]　｜　研读稿　[凸对偶 14 页](../lecture/tensor-duality.pdf#page=14) · [条件熵 14 页](../lecture/tensor-transfer.pdf#page=14)　｜　相关条目　[G03](#g03) · [F03](#f03)

[返回状态表](#按状态查找)

## R　模谱维数归纳与线路替换

本页记录 A 的维数归纳。证明存在性时先假设已有 $k$ 维，在该维数内证明条件下界。不能提前调用任意维模谱存在性定理。

### R01

**条件下界如何推动升维**　已初步简化

在已有的 $k$ 维中，$E$ 条对置线的价格为 $2E$。在带格相关性界只代入乘子 $W/(B+Q)$，即可排除精度 $Q=4E$、分母指数次指数增长时的线性节省。

**适用边界**　仍用逐元误差至多 $2^{-4E}$ 和同格式上界。分母指数增长更快时，须将其增长率与节省量比较。下一维的存在留给最终矛盾。

原文输入　[A 对置线][src-L02-2] · [A 维数归纳][src-R01-2]　｜　研读稿　[谱比较 13 页](../lecture/tensor-comparison.pdf#page=13) · [算术概述 3 页](../lecture/atg.pdf#page=3) · [简化方法 17 页](../lecture/atg-methods.pdf#page=17)　｜　相关条目　[A02](#a02) · [F03](#f03)

### R02

**把坐标精度传播写成两条规则**　已初步简化

切开一个待替换的子网络，把单个输出误差写成带位移的整数加权和。整除指数取移位后的最小值，绝对误差按权重绝对值求和。由目标精度反推保留窗口。

**适用边界**　适用于已经线性化的替换。必须先并入外部分母、路径重数和多轮余量。该规则没有算出各阶段的路径负载。

原文输入　[A 替换精度][src-R02-1] · [A 误差传播][src-R02-2]　｜　研读稿　[简化方法 11 页](../lecture/atg-methods.pdf#page=11)　｜　相关条目　[A02](#a02)

### R03

**多轮压缩、重装与短置换**　已初步简化

负载减半后用同一探针协议。另付两类修正码费，按非空批计启用量。层容量按 $2^i$ 增长，延迟核验与路径对数都由同一几何和控制。

**适用边界**　仍用模谱整数模板、分组合并和轨道串联。切开调用后连伪记录也须计数，先控制路径数，再选整除和绝对精度。

原文输入　[A 能量][src-R03-1] · [A 路由][src-R03-2] · [A 递降][src-R03-3]　｜　研读稿　[短置换 2–6、9–12 页](../lecture/tensor-routing.pdf#page=2) · [谱比较 11–12 页](../lecture/tensor-comparison.pdf#page=11) · [对偶校验 14–15 页](../lecture/tensor-reciprocity.pdf#page=14) · [简化方法 11 页](../lecture/atg-methods.pdf#page=11)　｜　相关条目　[R01](#r01) · [R02](#r02)

### R04

**原线路上的控制器与矛盾**　已初步简化

固定消息针，用两层中转实现任意合法计划。两端同时换名，末尾对整段置换求和。分离群阶的二次幂与奇部，恢复对置线下界需要的两种精度。

**适用边界**　仍用并行加速和再压缩。换名只读公开计划，群阶对数须为 $o(E)$。若有限域特征整除群阶，群和会消去恒等项。

原文输入　[A 原线路][src-R04-1] · [A 矛盾][src-R04-2]　｜　研读稿　[短置换 14–17 页](../lecture/tensor-routing.pdf#page=14) · [算术概述 3 页](../lecture/atg.pdf#page=3) · [简化方法 11 页](../lecture/atg-methods.pdf#page=11)　｜　相关条目　[R01](#r01) · [R03](#r03)

[返回状态表](#按状态查找)

## D　从算术下界到跨赋值比较

无穷处与有限处转移都要得到整除张量，原文取域迹，也可直接使用行格。阿代尔比较另需相容的局部泛函，才能在同一样本上比较多次读数。

### D01

**多项式证书、域迹与两类转移**　已初步简化

以嵌入和约化系数的行向量生成格，覆盖其对偶格的伸缩，直接让最终坐标满足整除条件。两次截断共用例外位置计数，无需域迹乘子。

**适用边界**　这两条转移可去掉数域根判别式上界。仍用乘积公式、格覆盖、域次数与联合分母控制、全参数证书和有限处转移中的全片插值。

原文输入　[A 证书][src-D01-1] · [A 无穷处][src-D01-2] · [A 有限处][src-D01-3]　｜　研读稿　[谱比较 14–17 页](../lecture/tensor-comparison.pdf#page=14) · [算术概述 4 页](../lecture/atg.pdf#page=4) · [综述 5 页](../lecture/guide.pdf#page=5)　｜　相关条目　[F03](#f03) · [R04](#r04)

### D02

**同一概率测度支持多项测试**　已初步简化

有限组测试先各自在其点集上按总指数合并，再按整数重数取乘积。用同一谱估价后分离凸集，使一个概率测度满足整组不等式。

**适用边界**　各项保留自己的平均宽度。加权版固定乘子，积分在对数和之外。不要把期望界改成每个样本都满足的界。

原文输入　[A 平均泛函][src-D02-1] · [H 同时选择][src-D02-2]　｜　研读稿　[简化方法 10 页](../lecture/atg-methods.pdf#page=10)　｜　相关条目　[F04](#f04)

### D03

**阿代尔比较与相容尺度**　待简化

H 以高度控制局部损失的期望和。S 在变化的数域上取得相容分布，再由尺度一恢复其他尺度，允许同一样本接受多种测试。

**简化目标**　同步选择不能单独推出高度不等式。需保留对地方的正确边缘分布、积分性、有限部分和及尺度变化的相容性。

原文输入　[H 比较][src-D03-1] · [S 同时比较][src-D03-2] · [S 极限][src-D03-3]　｜　研读稿　[算术概述 5 页](../lecture/atg.pdf#page=5) · [算术概述 9 页](../lecture/atg.pdf#page=9)　｜　相关条目　[A02](#a02) · [D02](#d02)

### D04

**从两组嵌入的传输到周期轨道**　待简化

H 的算术传输在两组嵌入上同时选择热数据、格点和相位。M 将过滤的比较接到算术轨道估计，再用固定直线检验得到周期约束。

**简化目标**　把共同的线性读数步骤与轨道张成、指数、横截性分开。长度消元的简化没有替代这些几何与算术假设。

原文输入　[H 传输][src-D04-1] · [M 轨道][src-D04-2] · [M 周期][src-D04-3]　｜　研读稿　[算术概述 6–7 页](../lecture/atg.pdf#page=6)　｜　相关条目　[D03](#d03) · [V01](#v01)

[返回状态表](#按状态查找)

## V　带长度的格、窗口与距离

这里的格是带序和并交运算的对象。它与整数坐标格的分母问题不同。仅在相关长度差有限且赋值等式成立的区间内使用以下规则。

### V01

**定量伴随与线性消元**　已初步简化

置 $d_+(x,y)=\ell(x\vee y)-\ell(y)$。直接像与逆像的匹配长度式给出定量伴随。先施加 $Rx=0$ 再读 $Sx$ 的输出长度等于堆叠映射像长减去 $R$ 的像长。

**适用边界**　序伴随本身不保证距离等式。表示体积须先用总量相减再归一化。线性约束的数量和直和副本也要计入。

原文输入　[M 线性操作][src-V01-1] · [P 匹配长度][src-V01-2] · [H 体积][src-V01-3]　｜　研读稿　[简化方法 12–13 页](../lecture/atg-methods.pdf#page=12)

### V02

**探针转移与区间损失**　已初步简化

固定扇区、底层和上界，在受限区间中构造右伴随。若整个区间的长度损失为 $\delta$，任一子区间的有向距离损失均不超过 $\delta$。

**适用边界**　零损失只直接给出保距。要覆盖整个目标区间，还要构造原像并核对最大元性质，不能跳过上界的固定。

原文输入　[S 转移与区间][src-V02-1]　｜　研读稿　[简化方法 12–13 页](../lecture/atg-methods.pdf#page=12)　｜　相关条目　[V01](#v01)

### V03

**竖直查询与窗口增量**　已初步简化

先用单查询给出层间上界。表达式的并交长度之和守恒，所以上界同时取等。再用有向距离从生成元恢复单边估计，得到标量拉回后的窗口。

**适用边界**　限于竖直查询生成的子格。先消去共同底层，再取实数差。超水平集嵌套和单查询插值仍沿用原文。

原文输入　[S 容量与换层][src-V03-1]　｜　研读稿　[简化方法 14 页](../lecture/atg-methods.pdf#page=14) · [算术概述 9–10 页](../lecture/atg.pdf#page=9)　｜　相关条目　[V02](#v02)

### V04

**用次模凸延拓替换排序**　已初步简化

在两条链生成的子格上用超水平集积分作凸延拓。第三个对象只进入次模函数，再由尾积分还原平方距离，得到非正曲率不等式。

**适用边界**　此处替换 H 的排序与分位数步骤，未替换完备化。一般模格未必分配，不能假设三个对象可同时用逐点运算表示。

原文输入　[H 尾积分][src-V04-1] · [H 距离估计][src-V04-2]　｜　研读稿　[简化方法 15–16 页](../lecture/atg-methods.pdf#page=15)　｜　相关条目　[V01](#v01)

[返回状态表](#按状态查找)

## X　结构化张量与外部应用

码张量与带评分外幂各有具体的替代论证。矩阵乘法和算术窗口的应用还需原文中的几何、传输与高度控制。

### X01

**阿贝尔码的高斯切割公式**　已初步简化

对有限阿贝尔群乘积的子群 $C$，切割秩为 $\lvert\pi_J C\rvert\,\lvert\pi_{J^c}C\rvert/\lvert C\rvert$。原文通过按投影次序读码和沿线复制，证明对数切割秩的积分给出谱价。

**适用边界**　按方向次序逐个读取投影商群，得到局部编码的最优支撑函数。上界仍沿用沿线复制。不能将切割积分推广到任意张量。

原文输入　[A 码张量][src-X01-1] · [A 投影读码][src-X01-2]　｜　研读稿　[对偶校验 2–4 页](../lecture/tensor-reciprocity.pdf#page=2) · [算术概述 11 页](../lecture/atg.pdf#page=11)　｜　相关条目　[G03](#g03) · [G04](#g04)

### X02

**带评分外幂的有限长度误差**　已初步简化

共同线段增量与上半球比较给出秩一公式。记列基多面体的仿射维数为 $d$，位置宽度为 $W$。分块投影给出 $0\le nF-M_n\le (dW/2)\ln n+O(1)$，每个正维数都有达到首项的例子。

**适用边界**　用自然对数及同一个随机线性函数。覆盖先筛单行，再按联合频率计数。允许同址列，不假设各列入选相互独立。

原文输入　[A 外幂][src-X02-1] · [A 分块][src-X02-2] · [A 秩一][src-X02-3]　｜　研读稿　[恒等式 2–3 页](../lecture/tensor-identities.pdf#page=2) · [恒等式 5–8 页](../lecture/tensor-identities.pdf#page=5) · [恒等式 13 页](../lecture/tensor-identities.pdf#page=13)　｜　相关条目　[G04](#g04)

### X03

**矩阵乘法的三角形估计**　待简化

把矩阵乘法写成三条独立线，秩分解由一个共同选择指标供应。三角形周长除以共享指标单价给出指数下界。欧氏平坦空间中的这一比值只有二。

**简化目标**　矩阵乘法专论还需不同几何及从几何到网络的转换。不能把三角形示例或多线横截秩指数当作该专论上下界的证明。

原文输入　[Rk 算术模型][src-X03-1] · [Rk 三条线][src-X03-2]　｜　研读稿　[本科导论 7 页](../lecture/intro.pdf#page=7) · [综述 1–2 页](../lecture/guide.pdf#page=1)　｜　相关条目　[G04](#g04) · [N04](#n04)

### X04

**从频率窗口到算术增量**　待简化

S 的同时比较先固定跨地方的抽样，再通过有限域上的窗口、查询提取与多项式增量得到可比较的局部读数。具体应用另需各自的计数和高度估计。

**简化目标**　竖直查询的长度公式只是其中一步。还要保存窗口实现、提取、取极限与累加地方损失的顺序，并控制不同数域中的归一化。

原文输入　[S 窗口规则][src-X04-1] · [S 提取][src-X04-2] · [S 多项式增量][src-X04-3]　｜　研读稿　[算术概述 9–11 页](../lecture/atg.pdf#page=9)　｜　相关条目　[V03](#v03) · [D03](#d03)

[返回状态表](#按状态查找)

## 优先顺序

按后续证明需要的输入排列。以下步骤仍需实质性的原文论证。

| 先处理哪一步 | 已能调用什么 | 替代论证须保留什么 |
| --- | --- | --- |
| 1　[D03](#d03) 和 [D04](#d04) | [对行格作一次覆盖](../lecture/tensor-comparison.pdf#page=14)可处理两条算术转移。 | 多组测试须保持地方边缘分布和尺度相容性。轨道张成、指数与横截性须单独检验。 |
| 2　[X04](#x04) | [竖直查询](#v03)可由长度计算。 | 保留有限域窗口、查询提取、极限分布与地方损失求和之间的依赖。 |
| 3　[X03](#x03) | [共享指标价格](#g04)可给出欧氏三角形下界。 | 说明专论中的其他几何如何转为可实现的网络，并分开上下界所用的假设。 |

## 研究问题

这里记录所读材料尚未给出一般结论的两项延伸。两者均不计入待简化数量，也不据此断言文献中没有解答。

- **受限切割。** 哪些横截切割族可以达到 [C04](#c04) 的向量下界？已知特例之外，须另给上界构造或严格分离的例子。
- **不等宽支撑。** 当 [L02](#l02) 和 [L03](#l03) 的充分条件都不成立时，能否以坐标投影大小代替总支撑数，仍得固定精度下的常数级亏损？须先排除已有条件覆盖的情形。

## 版本与记录

本次按 [OpenAI Math 的 0364b3e06d1c](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15) 和 [Reading 的 bd3325206cf9](https://github.com/iH-3/Reading/commit/bd3325206cf959be730dfd63f3412f345112c563) 编目。以下单独的字母是文献代号。加两位数字的是本清单的步骤编号。

| 代号 | 原文 |
| --- | --- |
| E | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) |
| A | [Arithmetic tensor geometry](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026) |
| H | [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) |
| M | [Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026) |
| P | [The p-adic Schanuel conjecture](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-p-adic-Schanuel-conjecture-December-11-2026) |
| S | [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) |
| Rk | [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) |
| TT | [I. V. Oseledets, Tensor-Train Decomposition](https://doi.org/10.1137/090752286) |

**核对记录**

- [初读讨论](discussion.md)与[算术张量几何续读](atg.md)保留原始问题、算例和预印本之间的引用关系。
- [三种简化方法](atg-methods.md)记录固定比例误差、平均泛函和长度运算的输入。
- [凸对偶审查](tensor-duality.md)记录多线递推、固定整除精度和几何反例。
- [分块与条件熵审查](tensor-transfer.md)记录系数秩、尾项、计数和正方形例。[核验脚本](tensor-transfer-check.py)仅检查有限例。
- [局部编码与对偶校验](tensor-reciprocity.md)记录方向通量、对偶群、两线构造与反接及过早截断的反例。
- [支撑函数与精确恒等式](tensor-identities.md)记录线段增量、带评分外幂的二项熵界和多素数体积界。
- [谱比较、网络压缩与算术转移](tensor-comparison.md)记录七项改标、负载归纳、反例和[三个核验脚本](comparison-checks/)。
- [短置换、开放端口与对角论证](tensor-routing.md)记录四项改标、前提、重数反例和[五个核验脚本](routing-checks/)。

**更新办法**　保留已分配的编号。改标时写明原步骤、可核对的替代证明、仍沿用的输入和适用边界，附上页码或行号，保留相应讨论记录。若发现推导缺口，恢复为待简化并写明更正。同步更新本页、专题首页、总览源稿与 PDF 的状态和计数。

**2026-12-31**　首次按单步建表，覆盖 13 组 52 项。本次核对的是论证对应关系和条件，未重新证明全部上游定理，也未对原论文作形式化认证。

**2026-12-31 续记**　[初表](https://github.com/iH-3/Reading/blob/ef8fb895edc5a8260553849800b5c7e1e345dc38/tensor-geometry/raw/theory-map.md)为 29 项已初步简化、23 项待简化。本次将 G04、N04、C01、A01、A04、B01、X01、X02 八项改标，现为 37 项与 15 项。A03 的高整除分支与 R03 的两段局部论证已有替代写法，整体仍列待简化。

**2026-12-31 再记**　从[上一版](https://github.com/iH-3/Reading/blob/d2517d2448d278e8a3ba1570b6e3e50e93a6fced/tensor-geometry/raw/theory-map.md)的 37 项与 15 项出发，将 G01、E01、E02、A02、A03、R01、D01 改为已初步简化。现有 44 项已初步简化、8 项待简化。R03 只替换了负载归纳等局部步骤，整体状态保留。

**2027-01-01**　由[上一版](https://github.com/iH-3/Reading/blob/10a3683177e10b27f523a2477e6dc5621c57f931/tensor-geometry/raw/theory-map.md)的 44 项与 8 项出发，将 E03、E04、R03、R04 改为已初步简化。现有 48 项已初步简化、4 项待简化。两种置换论证各自保留最大平坦维数反设。固定接线后的换名消去只用于有理数上的双误差比较。

[src-G01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L167-L239
[src-G02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L24
[src-G02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L792-L817
[src-G03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L131
[src-G03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L739-L761
[src-G04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L47-L59
[src-G04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L120-L138
[src-G04-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L296
[src-N01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L36-L79
[src-N02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L65
[src-N02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L99-L127
[src-N03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L169
[src-N04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L502-L608
[src-N04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L184-L241
[src-C01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L38
[src-C01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L97-L141
[src-C02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L146-L184
[src-C03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L143-L175
[src-C04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L40
[src-E01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L174-L212
[src-E01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L77
[src-E02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L146-L256
[src-E02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L314-L448
[src-E03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L77-L109
[src-E03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L211-L288
[src-E04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L1-L55
[src-E04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L189-L240
[src-A01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L520
[src-A01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L561-L582
[src-A02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L972
[src-A02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1101-L1149
[src-A03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1483-L1511
[src-A03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1571-L1612
[src-A03-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1623-L1694
[src-A04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1767
[src-A04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1908-L1948
[src-B01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2140-L2177
[src-B01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2197-L2225
[src-B02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2110
[src-B03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2226-L2268
[src-B04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2338-L2353
[src-B04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1729
[src-T01-1]: https://doi.org/10.1137/090752286
[src-T01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2289-L2319
[src-T03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2340-L2353
[src-F01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2227-L2268
[src-F02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2270-L2287
[src-F03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2065
[src-F03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2322-L2335
[src-F04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418
[src-L01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L279-L305
[src-L02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2053-L2064
[src-L02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2492-L2512
[src-L04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2417
[src-R01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2528-L2573
[src-R02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2765-L2857
[src-R02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4988-L5031
[src-R03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3108-L3168
[src-R03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4390-L4459
[src-R03-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4778-L4845
[src-R04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5102-L5138
[src-R04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5480-L5535
[src-D01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5693-L5715
[src-D01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5957
[src-D01-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6247
[src-D02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2420-L2448
[src-D02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1786-L1812
[src-D03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L440
[src-D03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L255
[src-D03-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L704-L763
[src-D04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L13949-L13975
[src-D04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2730-L2756
[src-D04-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3176-L3227
[src-V01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2107-L2168
[src-V01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L5564-L5695
[src-V01-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2143-L2205
[src-V02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3382-L3473
[src-V03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6220-L6345
[src-V04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2366-L2416
[src-V04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2450-L2561
[src-X01-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7043
[src-X01-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7183-L7248
[src-X02-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7462-L7482
[src-X02-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7537-L7571
[src-X02-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7692-L7808
[src-X03-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L12-L35
[src-X03-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex#L131-L156
[src-X04-1]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7243-L7276
[src-X04-2]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8943-L8973
[src-X04-3]: https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9823-L9845
