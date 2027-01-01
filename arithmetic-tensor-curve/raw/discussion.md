# 算术张量曲线 · 讨论记录与构造核验

## 问题怎样收窄

> 如何理解OpenAI数学仓库最新更新中关于数论（算术几何）的部分？

> 详细介绍算术张量曲线的构造，尤其是如何从算术张量几何出发构造算术丛、截面空间以及最终的商栈。

以下保留讨论的思路、例子与疑点，按原文重述推导。两句提问照录，其余为整理稿。[系列导读](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L201-L260) 把张量价格、截面、曲线与时间作用放在一起看。为了回答第二问，需要把其中“由比较界得到丛”以及“把截面当坐标”两处展开。

函数域类比提供最初的问题。在有限域上的曲线上，闭点、剩余域的大小和 Frobenius 作用相联系。若在数域上要读出 $\log q_v$ 的正首返，需要一个带时间作用的对象，还要有能在多变量上同时测试的截面。直接算 $\operatorname{Spec}\mathbb Z\times_{\operatorname{Spec}\mathbb Z}\operatorname{Spec}\mathbb Z$ 只有原来的基底。第一卷选择先造出可以做这些实验的算术系统。

**讨论中最容易跳过的一步**是从映射的秩跳到位置相等。给定消失轮廓 $P_y$，再向 $B_x$ 的评价商投影，在泛部可以判断二者重叠多少。要得到位置空间，还须在同一窗口系统中控制逆的极点，保证坐标在换行、重复变量、改变局部代表时相容，最后证明对角的闭包传递。这也是讲义先从一个复合映射起笔的原因。

## 逐项核对

以下链接固定到 [openai/math 的同一提交](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185)。H、S 的记号与第一卷局部有别，讲义统一用 $\mathcal A$ 表示算术范畴，$\mathcal G$ 表示泛部，$\mathcal C_F$ 留给商栈。前两张表中的“引用”只表示核对了预印本的陈述和使用条件。

### 从价格到算术丛

| 问题 | 原文 | 核对结果 |
| --- | --- | --- |
| 比较定理能否直接推广给任意价格 | [A 同步比较](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L243)、[I 定义 2.1 与定理 2.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1149-L1198) | 先固定可容许价格的延拓。居中剩余的范数是全数组范数。各处逼近物可不同，取幂指标必须共同，价格节省和精度必须固定为正。 |
| 何时选择局部价格 | [I 定理 3.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L1948-L2017) | 几何价格与各素数上的概率律先于张量、数域、放置和尺度选取。不能对每个矩阵单独优化。 |
| 矩阵例怎样通向度量 | [H §§4.12–4.16 的入口](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27502-L27616)、[H 射线比较](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L30986-L31024) | 对角例展开的是归一化指数。一般交叉量只给指数矩的上界和二阶渐近。把行方程子空间、投影与核放在同一赋值中仍要用实现定理。 |
| 哪个高度给次数 | [H 式 (4.10)–(4.13)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26406-L26446)、[H 式 (5.11)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31750-L31774) | 先对有限列表、辅助测试、有限处集规定上界，再取极大上界族内的下确界。零参考下是割高度的负数，一般还加局部格的贡献。 |
| 怎样构造丛和箭头 | [H 定理 5.29、命题 5.32](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31606-L31678)、[H 实现与延拓](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L32133-L32205) | 有理区间取上下端点之商。图像次数等于源次数给整态射。用三重直和的两张加轴图像可验证复合封闭。乘积格点的次数规则及完备化另有证明。 |
| 为何可以取余核 | [H 表示函子与 Serre 商](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31681-L31706) | 表示的 Euler 类是靶减源再加核。只商掉类为 $(0,0)$ 的对象。正次数的秩零余核保存局部损失。 |
| 专化是否与交交换 | [I §4.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L2633-L2739) | 饱和后取局部区间。一般只得包含，增加的交长度受饱和商次数控制。同一个中性丛中的两个零高度割可取等。 |

### 从局部方程到截面

| 问题 | 原文 | 核对结果 |
| --- | --- | --- |
| 如何从有限数组获得实秩 | [H 定理 4.41](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27034-L27079)、[I §4.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L2933-L3049) | 谓词秩为信息率减损失量，秩一寄存器上的高斯提升用方差记录损失。非退化中心高斯的正半轴总占一半。 |
| 局部消失怎样写 | [I §4.4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L3050-L3158) | $0<\log(b/a)\le 0.54$。在活动段用 $\theta\varphi^j$ 的核的幂及 Teichmüller 截断共同定义窗口。两个积分来自不同的换元。 |
| 价格界是否会丢失 | [I 定理 4.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L3177-L3224)、[I §5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L3246-L3282) | 精确切片不等式适用于任意子商和两个方向。不能留下按外部大数组秩计的误差。 |
| 高斯提升后保留了多少 | [I 命题 7.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L9200-L9317) | 在有限设计中选择小割并统一归一。原文对特定生成旗类保两两分布，对一般有界测试给比较式。 |
| 先后限制为何可交换 | [S 命题 19.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L14312-L14361)、[I 命题 7.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L10147-L10235) | 对扣减差作平均，在对偶方向得到同一剩余宽度上的复合商映射。扣减的反向是增宽箭头。 |
| 每个轮廓都定义丛吗 | [I 引理 8.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L11242-L11262)、[I 命题 8.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L11644-L11689)、[I 定理 12.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L16549-L16577) | 有界非负、有界时间支集的 Borel 轮廓都给泛部核与秩。在 $w>\mu(P)$ 下还要有有限谱能量才得到有限代价。宽度不足时零核另论。 |
| 何谓水平 | [I 定义 9.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L12236-L12316)、[I 命题 9.4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L12463-L12479)、[I 推论 9.10](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L13162-L13191) | 负时间有低代价逼近且在芽上短窗一致匹配，才得到平移族的唯一性。水平割、码、零高度割的条件不同。 |
| 截面怎样存在 | [I 定理 10.1、引理 10.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L13238-L13385) | 对任意平移的薄测试一致要求像秩为小量。极限由总质量、重复次数与测试厚度共同控制。先置轮廓改变可用宽度。 |
| 谱次数是否只需插值 | [S 定理 27.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L17363-L17375)、[I 命题 8.9](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L11926-L11961) | S 中的有限标记公式要求相应限制族及分色有界变差等条件。I 的标量公式还用到前作的临界线和零点计数输入。 |

### 从标记到位置和商

| 层次 | 对照原文 | 构造中必须保留的条件 |
| --- | --- | --- |
| 标记 | [I 定理 8.8](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L11735-L11784)、[I 定理 16.2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L19782-L19818)、[I 定理 17.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L22949-L22981) | 有限 Galois 标记先保留未分歧处。相对标签在各张量幂上须联合且满足余循环律。在共同细化上规范纯时间后取逆极限。 |
| 点 | [I §18 的点与纤维](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L23155-L23183)、[I 引理 19.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L25067-L25100) | 点按秩函数识别。保持丛秩的加性右正合张量函子可以在挠对象上取不同值。局部长度的初始右导数给出点。 |
| 标记轨道 | [I 引理 19.8](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L25438-L25480)、[I 命题 19.10](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L25734-L25757)、[I 定理 20.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26343-L26377) | 素数轨道的时间投影、惯性群的像和正向 Frobenius 陪集是三个不同断言。分歧层由共同层的投影处理。 |
| 位置分离 | [I 窗口上的严格性](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26549-L26615)、[I 固定源靶](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26749-L26818)、[I 引理 21.9](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27066-L27162) | 先固定常对象，方阵化保留各读数。内区泛部为零，局部分支有正深度，外区逆有极点上界。只知道满秩不够。 |
| 联合坐标 | [I 定义 21.10 及其前置条件](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27165-L27354) | 泛部、剩余、带尺度序列都要检验。双交换允许独立辅助因子，求逆还须保持深度及短窗相容。没有假定多元环是一元环的张量幂。 |
| 可代换测试 | [I 引理 21.11 与测试](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27354-L27508) | 先逆转保色行单射给出的限制箭头。测试中同时有底仿射、左作用集、全部元组评价及相干同构。测试态射上的位置映射与底仿射映射反向。 |
| 闭包 | [I 引理 21.12、命题 21.13](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27524-L27638)、[I 命题 21.14](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27640-L27723) | 对紧集 $D$，局部深度余量使 $J_D$ 可换行，$\sqrt{J_D}$ 给出图像并的闭包。只在每一点消失，拉回坐标可为非零幂零元。 |
| 第一次取商 | [I 命题 21.15](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27725-L27856) | 在三元环中证明理想包含。叠列再保核投影，用较小的极点深度。逐测试取等价类得到 $Y$。 |
| 第二次取商 | [I 定理 21.16](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27860-L27970) | 在预层拓扑斯中对常群对象 $K_F$ 取商栈，保留箭头。数域扩张给有限局部常覆盖。首返针对标记部分的同构类。 |
| 全局截面与谱 | [I 命题 21.20](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L28166-L28187)、[IV 定理 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/IV/paper.tex#L147-L173) | 常系数全局截面为不变子空间。后卷完备函数公式要求其同时标记与有限维连续酉系数，时间特征为 $e^{sx}$，形式上的系数取对偶，阶数为一次重数减零次与二次重数。 |

## 算例、反例与更正

### 一、从矩阵到位移线不能省掉尺度

$\operatorname{diag}(1,p)$ 的几何价格是 $\log 2$，在 $p$ 处局部价格是 $\log(1+p^{-\lambda})$。两者之差随 $\lambda$ 增加趋于 $\log 2$。这个例子检验的是有限矩阵的局部价格。如果所有条目都可被 $p$ 整除，局部价格的极限可为 $-\infty$，不能无条件把它写成一个有限的对数秩。

格 $\mathbb Z(1,0)$ 与 $\mathbb Z(1,p)$ 模 $p$ 后重合，是解释交变大的好模型。若直接用 $p\,\mathrm{id}$ 在算术丛中造挠余核就会出错。这里固定非零有理数均可逆。对照 [H 的赋值单位](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27521-L27533) 和 [I 的位移线](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L6250-L6336)，有

$$
\frac{\log |p|_p}{n}\longrightarrow 0,\qquad
\frac{\log |p^{\lfloor ns/\log p\rfloor}|_p}{n}\longrightarrow -s .
$$

在丛范畴内部，用 $\mathbf1_v[0]\hookrightarrow\mathbf1_v[s]$ 的余核给出长度 $s>0$ 的局部对象。另一个记号 $p^s:T(w)\to T(w+s)$ 作用在截面带上，也不能与固定标量混同。

### 二、两种 Frobenius 的方向与两个宽度门槛

取 $(a,b)=(2,5/2)$ 和 $w=t=\rho=1$。原讨论中若只保留“每个 $r$ 最多一个 $j$”，会漏掉前置实现使用的明确条件 $\log(b/a)\le0.54$。2 处的有效段是 $(1,5/4)$，3 处是 $(2,5/2)$。两处都有 $\mu=\log(5/4)$、$\nu=1/10$。2 处得到局部核相等，3 处仅有包含。两个等长的局部评价商并不能替代对专化像的控制。端点 $w=t\log p$ 不满足原文的严格不等式。

时间变量为 $x=-\log(p^j r)$。固定 $r$ 正向走 $\log p$，指数变为 $j-1$。用逆嵌入作为标记后，正向运动为 $k\mapsto kh_p$。前一个 $j$ 是 Witt 评价的指数，后一个 $h_p$ 在未分歧有限 Galois 层给出算术 Frobenius。[I §8 开头](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L11033-L11052) 和 [I 定理 21.16 的证明](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27925-L27945) 可对读。商栈覆盖片 $kK_F$ 对应的位置写作 $k^{-1}y$，这个逆元保证返回方向一致。

### 三、截面一词指到哪里

| 写法 | 所在位置 | 直接控制它的量 |
| --- | --- | --- |
| $T(w)$ | 归一化的中性丛 | 宽度 $w$ |
| $K_w(P)$ | 带的泛部割 | 消失质量给秩，能量给代价 |
| $S_w(A)$ | 带与目标所在丛张量积内的零高度割 | 对所有薄测试的一致小量条件，容量给秩 |
| $H^0(\mathcal C_F,\mathcal V)$ | 常预层经等变下降后的全局截面 | 第一卷命题 21.20 下的 $V^{K_F}$ |
| $H_F^1(V^\vee)_s$ | 后卷的调和形式时间特征空间 | 第四卷完备函数公式中的一次重数 |

若 $P=B=c\mathbf1_{(0,L)}$，两个区间相距 $u$，评价复合的像秩为

$$
\min\big\{(w-cL)_+,\ c\min(|u|,L)\big\}.
$$

这是用 I 命题 8.6 自行算出的例子。$w=cL$ 时，区间即便完全不交也给零映射。故区分位置的论证还要选足够宽的带。另取光滑紧支轮廓，右移 $u$ 后秩不变，有限代价乘 $e^u$，说明插值公式并未确定次数。

### 四、从点的直觉到测试对象

一个右正合张量函子的秩函数给出水平算术上的点。曲线的位置预层却要在所有测试 $(T,N,e_\bullet)$ 上定义。[I 的域测试](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27448-L27484) 把两种对象联系起来。固定泛部或某标记点的剩余读数，从该读数的交换环取到域的同态，令 $N$ 为自由轨道或相应标记轨道。域同态可以杀掉很多坐标，但不能杀掉单位。分离映射在待排除的读数上为单位，故同一域测试足以分辨整条轨道。

闭条件的另一方向也有细节。若根理想 $I$ 的闭条件含所有指定图像，将同一坐标复制到两组不交行。由下降条件得到 $f_1^n=\sum b_i(g_i)_2$，其中 $g_i\in I$。在图像上第二组是可交换的幂零算子，取逐次核得到非零共同核。秩连续性及紧性使共同核在邻域内仍占正比例。限制等式到这个核，靠独立张量因子推出第一组的幂为零。局部分支还要用短窗一致性取得正深度，见 [命题 21.14 的反向包含](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27650-L27723)。这解释了为何既要复制行又要取根理想。

取 $k[\varepsilon]/(\varepsilon^2)$ 上坐标 $t=\varepsilon$，底空间各点都在 $V(t)$，但 $t$ 在环上非零。逐测试取商用的是整个底空间满足闭条件，不能改成概形态射严格分解过闭子概形。随后才在平凡拓扑的测试预层中构造保留箭头的群商。

### 五、一份有限群检查

同一个二次 Galois 标记出现两次时，若误取 $C_2\times C_2$，外张量符号特征没有不变向量。实际联合运动在对角上，乘积特征恒为一。这个例子来自 [I §16 的开头](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L19688-L19702)。它也提示需要区分联合标记与独立复制坐标的辅助行。

在 $\mathbb Q(i)$ 中，5、3、2 分别给出分裂、惰性、分歧。各处覆盖次数都是二，标记同构类的周期分别为 $\log 5$（两条）、$\log9$、$\log2$。惰性合并发生在时间循环中，分歧在时间零的惯性作用中已可见。题 6 写出分解与稳定子指数。

## 仍需独立研究的问题

1. 在给定带和水平平移的前提下，还需补充哪些局部读数才足以恢复核次数？同秩异次的例子只排除了由单个秩数值恢复次数，未排除从整个商附带更多结构恢复。
2. 在特定有限标记层上，是否可以缩小允许的颜色和行系统，同时保持换行、对角闭包和传递性的证明？只验证普通域点的分离远远不够。
3. 若希望改用普通仿射概形上的函子，须另证替换测试范畴后仍有全部相干代换和相同的商。第一卷[明确限定的构造范围](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26470-L26483)没有给出代数栈可表性或全部丛的重构定理。

[返回主题首页](../README.md) · [讲义](../lecture/guide.pdf) · [题册](../teaching/problems.pdf) · [逐题详解](../teaching/solutions.pdf)
