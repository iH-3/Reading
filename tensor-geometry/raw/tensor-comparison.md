# 谱比较、网络压缩与算术转移的推导记录

2026-12-31 · [18 页研究稿](../lecture/tensor-comparison.pdf) · [XeLaTeX 源稿](../lecture/tensor-comparison.tex) · [进度表](theory-map.md) · [三个核验脚本](comparison-checks/)

## 从上次清单出发

[前次清单](https://github.com/iH-3/Reading/blob/d2517d2448d278e8a3ba1570b6e3e50e93a6fced/tensor-geometry/raw/theory-map.md#优先顺序)把成批提升、有限构型和多轮压缩列为优先项。这次逐项检查下游实际使用的量。以下 E、A 指 [OpenAI Math 固定版本](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15) 的两篇基础预印本。表内右列为本稿的推导，包含对原有表述的加强。未判定首创性。

| 步骤 | 原文中的问题 | 本稿的处理 |
| --- | --- | --- |
| [G01](theory-map.md#g01) | [E 严格谱比较](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L167-L238)允许固定份直和 | [第 2–3 页](../lecture/tensor-comparison.pdf#page=2)用跨割抽线吸收副本，在充分大幂次上得到单份限制 |
| [A02](theory-map.md#a02) | [A 映射高度](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L1018)与[插点](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1136-L1217) | [第 4–5 页](../lecture/tensor-comparison.pdf#page=4)以行和表示高度，以平方和同时分离有限测试，按分母成束收缩 |
| [E01](theory-map.md#e01) | [A 维数检验](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1259-L1318)和 [E 不变系统](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex#L12-L77) | [第 5 页](../lecture/tensor-comparison.pdf#page=5)用十字多胞体检测维数，另以不动点选取不变谱 |
| [A03](theory-map.md#a03) | [A 高精度界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1483-L1511)及[成批提升](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1571-L1699) | [第 6–8 页](../lecture/tensor-comparison.pdf#page=6)只截总指数，按每次能处理的位置数计费 |
| [E02](theory-map.md#e02) | [E 六点估计](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L214-L255)与[整数装填](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L365-L426) | [第 9–10 页](../lecture/tensor-comparison.pdf#page=9)用中点消元求最优系数，用等边构型反向验证，先给槽位后分线宽 |
| [R03](theory-map.md#r03) | [A 重装、异常切线与减半](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3370-L3556)、[公开核验](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3654-L3741) | [第 11–12 页](../lecture/tensor-comparison.pdf#page=11)只传递负载二范数，删去切片均值检查和异常切线。路由整体仍列待简化 |
| [R01](theory-map.md#r01) | [A 对置线路](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2492-L2573)与[最终节省](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5480-L5535) | [第 13 页](../lecture/tensor-comparison.pdf#page=13)在相关性界中只选一次乘子，直接读出允许的分母增长率 |
| [D01](theory-map.md#d01) | [A 无穷处](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L6071)和[有限处](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6398)的转移分别构造乘子和修正 | [第 14–17 页](../lecture/tensor-comparison.pdf#page=14)改为最终坐标行生成的格，统一使用两次截断 |

## 哪些步骤可以合并

**比较。** 任意域上的一个非平凡切割有秩大于一，就能保留一对跨割腿并只用标量收缩别的腿。取最小支撑偏差后，避免行列式退化只用到多仿射多项式在布尔立方体上的有限差分。若每个切割都如此，取生成树就能从腿数减一份张量得到一位共同指标。严格谱隙先留出线性数量的幂次，再由这些共同指标供给弱渐近比较所需的次指数份直和。严格性须对所有普通谱点同时成立。模比较另需[原渐近谱定理的应用](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1058-L1086)，单份限制只用于普通谱。

**插点和选谱。** 若插点比例是 $l/q$，把两条新线各列入 $q$ 份，消去新腿时每个字传较短一侧即可。加权平均必是整数，因此无需逐字取整。检测平坦空间时先用极限取到精确的 $\{\pm e_i\}$，再用[中心对称延拓](../lecture/tensor-identities.pdf#page=9)。选不变系统则借用 [Pestov §4.5 记载的 Gromov–Milman 定理](https://arxiv.org/abs/math/0004010)。这是外部定理的替代路线，有限维平坦空间的存在仍须先证明。

**两类误差。** 设 $D$ 固定且为偶数，$Y_m=A_m+P_m+N_m$，其中 $P_m$ 逐元被 $D^{q_m}$ 整除，$\lVert N_m\rVert_\infty\le D^{-\ell_m}$，$D^{h_m}N_m$ 整系数。沿用 A 的固定终端、模谱平坦空间、总位数 $O(m)$ 和[全体普通谱上界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1462-L1482)。当 $q_m/m,\ell_m/m\to\infty$，本稿给出

$$
c_m+\Delta(S)\log_2(1+h_m/\ell_m)\ge w_m-o(m).
$$

1. 先按整张量 $Z=A+N=Y-P$ 展开。处理一组 $P$ 的张量积时，全体坐标使用同一组数位。若先把 $Z$ 拆开，其余位置可能带分母，取模就失去依据。
2. 以第一步的单份限制成批处理 $A$，保留所有局部位指数之和。达到高整除阈值时，用[前稿式 (8)](../lecture/tensor-identities.pdf#page=12)一次处理至少 $\lceil b/R\rceil$ 个位置，$R=\lceil 1+4h/(\delta\ell)\rceil$。每个位置只记录首次处理的轮次及系数重数。只在最终有需要时把实矩阵舍入成格矩阵。
3. 固定容差后选择块长 $n$，再令批数 $b$ 趋于无穷。位组合数只是关于 $b$ 的多项式，其次数可依赖 $n$。不可交换这两个极限。

用 A 的秩一矩阵 $A_{ij}=D^{m^2(i-j)}$ 逼近 $I_{2^m}$ 时，$h_m/\ell_m=2^m-1$，新项也要支付全部 $m$ 位。反过来，令 $N_m=D^{-2^m}I_{2^m}$，$P_m=0$，旧式的对数是 $m+o(1)$，新式的对数只有一。两个例子分别检验首项与适用范围。固定整除精度的问题仍见[分块与条件熵](tensor-transfer.md)。

## 局部能量和全局归纳的分界

**六点。** 给定两类需求 $\alpha AB^2+\beta CD^2$，两组边 $(AC,AM,CM,DN)$ 与 $(BC,BN,CN,DM)$ 各有质量 $\alpha+\beta$。允许任意预分配，在所有 CAT(0) 空间中需求与加权供给能量的最小通用比较常数为

$$
J_*=1+\frac{\sqrt{\alpha^2+\alpha\beta+\beta^2}}{\alpha+\beta}.
$$

上界用两次平方距离凸性和一次串联。下界只用平面上八条供给边全为一的构型，故也排除了两组采取不同权重的改进。原布局 $\alpha:\beta=1:3$ 得 $1+\sqrt{13}/4$。实际装填留出严格余量，用 $(229,150,448,538)/1024$，转换常数取 $381/200<61/32$，两种布局在全部图块上统一择优。$61/64$ 是**恢复度数之前**的能量主项系数。原文的[局部转换与端口图](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3154-L3306)仍有成本。

**负载。** 先把基点均值截到 $Rx$ 再平滑，真实均值超过 $Rx$ 的点全为单点组，超额平方直接计入旧二范数。其余组检验一次组内投影偏差，合计有 $\sum_G(S_G-Rx)_+^2\le 3X^2/n$。用[原有局部列表](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3308-L3355)的有界行列和传递这个界。先固定块数，再增大 $R$，最后缩小修正预算。开放腿不进活动负载，仍由程序维护。短置换、验证线路与控制器没有在本稿中重证。

**对置线。** 取 $Q=4E$，逐元误差上限 $2^{-4E}$，分母指数为 $B$。直接在[相关性界 (13)](../lecture/tensor-transfer.pdf#page=11)取乘子 $W/(B+Q)$。记 $\sigma=\limsup E^{-1}\log_2(1+B/(4E))$。当 $\sigma<7$ 且 $W_k\sigma<\delta$ 时，排除节省 $\delta E$。这里 $W_k$ 为全坐标框架的平均宽度。若改为固定相对误差，须另验第 13 页式 (8) 的分母严格为正。

## 两种算术转移共用的部分

**先问最后哪些数必须整除。** 将嵌入张量按坐标排成实向量行，有限处再并入约化多项式的系数列。目标读数是同一个实线性泛函。乘积公式给每个非零整数行组合的长度下界，随后只需对行格的对偶使用一次 [Banaszczyk 覆盖界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5903-L5915)。这两条转移可以去掉域迹乘子、局部逐项提升和数域根判别式上界。域次数的对数界、[联合分母高度](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5826-L5849)、特殊嵌入和[模阻碍](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5676-L5743)仍在使用。图表上判别式不消失的要求另有用途。

**两次截断。** 令 $J_k(A\mid B_0)$ 表示 $(B_0+z(A-B_0))^{\otimes t}$ 的前 $k+1$ 项之和，取 $z=1$。第二次只把独立出现的 $B_0$ 改为 $V+(B_0-V)$，第一次留下的差保持原样。于是每个保留字至多有 $2k$ 个位置不取 $V$。两个范数下分别估计一次尾项即可。把旧差也换掉会改变截取的多项式，脚本保留了反例。

沿用原文统一证书及参数规模，$g\to0$ 为价格缺口，取 $\delta=g/[1024(1+c+\log_2(1/g))]$ 及 $k=\lfloor\delta t\rfloor$。两种转移都只需 $\rho\delta Q\ge24H$，还要分别满足下列条件。

- 无穷处取 $c=1$。特殊嵌入直接逼近时保留原精度。同余目标时要求 $\delta L_0\ge24H_0$。于是加权精度的充分量级由 $H/g^4$ 降至 $H\log(1/g)/g$。
- 有限处取 $c=1+3\log_2D_X$。保持固定图表、各局部实现及[全片插值](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6342-L6367)。设 $M=H+P\log_2(P+2)+\max_v\operatorname{size}(F_v)+\log_2D_X$，只要求一组复精度满足 $\delta L_1/M\to\infty$。这一步使用的复范数估计来自复处本身。

## 可重复的核验

在本目录使用 Python 3.9 或以上版本，保留断言。三个脚本只用标准库。

~~~sh
python3 comparison-checks/check_comparison.py
python3 comparison-checks/check_energy.py
python3 comparison-checks/check_truncation.py
~~~

| 核验对象 | 本次结果 |
| --- | --- |
| 跨割抽线 | 三腿二元格式在二元域及三元域、四腿二元格式在二元域，共 35,083 个指定坐标归一的张量。其中 33,934 个全部切割秩大于一 |
| 共同数位与返回历史 | 540 组整除位平面，3,072 组阈值与历史计数，重复次数从 1 到 64 |
| 六点与整数装填 | 25 组正有理需求的精确系数和取等值，两种二进网格，三种度数 |
| 组内投影 | 2,048 个位置，含两个重基点。1,536 个带重数候选，去重后 372 个，首个通过者的超额平方和为 683 |
| 双截断 | 35 组形式展开、210 个有符号数值例及旧差误替换反例 |

脚本用于核对有限恒等式、数值例与反例。极限次序、全称命题及对上游定理的依赖见正文，未做形式化认证。
