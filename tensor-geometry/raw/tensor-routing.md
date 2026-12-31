# 短置换、开放端口与对角论证

2027-01-01 · [研究稿](../lecture/tensor-routing.pdf) · [XeLaTeX 源稿](../lecture/tensor-routing.tex) · [核验脚本](routing-checks/) · [简化清单](theory-map.md) · [专题首页](../README.md)

## 问题从哪里来

[上次清单](https://github.com/iH-3/Reading/blob/10a3683177e10b27f523a2477e6dc5621c57f931/tensor-geometry/raw/theory-map.md#优先顺序)把两篇论文的短置换和对角论证列在前面。此前已能处理[单轮压缩](../lecture/tensor-comparison.pdf#page=11)、[局部整数供给及串联](../lecture/tensor-reciprocity.pdf#page=14)。还有三个问题。

1. 给一条长链加一根首尾探针，能否从前后两次的报价差直接扣除安装费？
2. 价格上省下一点，能否保证实际布线也短，包括未使用的物理槽、外露的标签和核验步骤？
3. 末轮只需排除一个严格的不等式。控制器是否非得恢复每条外轨的原名？

以下是研读中的替代推导。E 指有限域上的普通谱论证，A 指有理数上的算术论证。两条路线分别沿用原文反设，即已有 $k\ge1$ 维平坦空间且排除下一维。**线性大小与升维论证都在各自的反证内部使用。** 原文固定在 [openai/math @ 0364b3e06d1c](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15)。下表标明哪些输入还要回到原文查证。

| 清单与页码 | 原文定位 | 本稿替换的步骤 |
| --- | --- | --- |
| [E03](theory-map.md#e03) 和 [R03](theory-map.md#r03) · [2–6](../lecture/tensor-routing.pdf#page=2) | [E 布局与局部坐标](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L231-L476)、[E 探针](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex#L478-L665)、[E 势与分批](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/probing-appendix.tex#L13-L208)、[A 供给和日程](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4447-L4638) | 用平坦空间间的距离函数、两向读数、一次合并替代逐轴分裂和连续回填。 |
| E03 · [7–8](../lecture/tensor-routing.pdf#page=7) | [稀疏扩张](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compaction.tex#L29-L53)、[局部排序](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/probing-appendix.tex#L65-L95) | 先保留共同选择字，再检验掩码子空间上的相等。 |
| E03 · [9–11](../lecture/tensor-routing.pdf#page=9) | [E 全部宽度的比较](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L129-L210)、[压实与递归](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L298-L441)、[A 延迟排序](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4724-L4777) | 将短地址的调用按总体积计费。数据与控制只沿同一宽度公式递归。 |
| R03 · [9–12](../lecture/tensor-routing.pdf#page=9) | [A 两种修正](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4657-L4694)、[分层压缩](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4817-L4887)、[串联与截断](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4970-L5043) | 缩小实际启用量，保留独立的物理上界、路径上界和整数精度。 |
| [E04](theory-map.md#e04) · [13–14](../lecture/tensor-routing.pdf#page=13) | [E 网格估价](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L34-L98)、[E 参数](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L43-L124)、[计算迹与分配](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L153-L303) | 固定外端，在一个标架上核算格点误差和求和。资源按固定维向量舍入。 |
| [R04](theory-map.md#r04) · [14–17](../lecture/tensor-routing.pdf#page=14) | [A 动态置换](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5141-L5274)、[再压缩及任务上限](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5275-L5404)、[原计划和矛盾](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5415-L5533) | 消息改用两层固定接线。允许整段外轨换名，在证明中消去置换。 |

## 一　探针买的是什么

一根探针只限制链首尾的距离。沿有向轴 $\alpha$，令 $v_\alpha=(x_\alpha-M)_+$。若只看正向读数，就可能严重低估改变的大小。把原来全为 $T$ 的投影中的约 $HT/(1+T)$ 个改为 $-1$，总位移可以压到一以内，正部变化的平方和却只有 $O(HT^3+T^2)$。这是标量反例，无需假设这些数能实现一整个谱度量。

改用 $v_\alpha-v_{-\alpha}$。它在通过测试的球内近似一个坐标差，沿零连接相加后只剩链端。两个测试可以各自选坐标系。总差达到 $HT/2$ 时，两向平方差至少为 $HT^2/8$。用有向深搜取不交链，便可逐链相加。证明只借用采样图的大集合交边条件。

为什么把库存分半？写 $F_s=(sf+\iota_{[0,a]})^*$，共轭按归一化配对取。保留旧报价的一半，另一半按新探针修复。对合并后的最优报价同时测试这两份，每份产生一个非负余项。令 $V$ 表示半份报价上的正部向量，可得

$$
 F_{1/2}(u)+F_{1/2}(v)-F_1(u+v)
 \ge \frac{T}{4nN}\sum_i (V_i(u)-V_i(v))^2.
$$

这里 $v$ 为修复后的库存。若 $H=\lceil128N/T^2\rceil$，每条两次均通过的链至少节省 $4T/n$，超过单根探针的 $T/n$。整数分半时两边相反的线性误差抵消。于是只需固定批次加入数据，最后直接清空，毋须连续改变参数。$N=18(t^{-1}-1)+1$，$T=t^p$，净费用为 $O_k(NT)nw$。该界先固定 $t$ 再令 $g$ 增大。球半径、常数轮数、菜单和最低可用高度都允许依赖 $t$。

## 二　从费用到有开放端口的网络

**局部等式。** 若知道同一个掩码，两侧只需检验在它的坐标子空间上相等。固定稀疏矩阵处理整个允许族，小支撑靠唯一邻居，大支撑靠独立抽样。编码宽度向上取整到固定档，档数与地址长度无关。所有有序选择字仍按各自的系数求和。只传直方图会丢失重数。若准许两个端点独立选掩码，下面的矩阵把 95 和 212 送到同一码字。稀疏矩阵是预先选好的，未给出统一的快速构造算法。

**递归。** 取 $n=2^g$，$w=\lceil g^{1+\kappa}\rceil$，固定有理数 $0<\kappa<1$。令 $\rho=C'_k NT$。以 $\rho nw$ 为跨层长度的容差，保留项的正尺度链路及槽费不超过 $2\rho nw$。填充后非空批体积至多 $5\rho nw$，E 再压实后连空模块共至多 $11\rho nw$。控制表每趟处理固定数目的槽，不足一包时必须结束该数位，空记录也须排序。否则有多个见证。配合[长度提升](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L37-L96)与[批量修正](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L56-L129)，控制调用体积为 $o(nw)$。取 $11C_{\rm amp}\rho<1/4$ 后，大小直接对地址长作强归纳。间隙按批次检查，不能把每个子调用的间隙相加。

E 的结论是上述宽度上存在大小 $O(nw)$ 的三价近似，误差谱价比借线原价至少低 $n2^{-C\log^2(2g)}$，数据、标签和借线都开放。由补零恢复原文对任意固定 $r>0$ 在 $w=g$ 时的 $O(ng^{1+r})$。**不能令 $\kappa=0$ 得到 $O(ng)$。**

**算术分支。** A 保留原局部整数模板。两种修正分别付费，启用体积和切开调用后的路径数分账。取 $5\rho<1/128$ 后容量按 $2^i$ 放大就足够。切开后伪记录也须计入路径数，不能沿用精确排序的唯一见证。路径数的指数常数先于精度确定，这样才能同时选出绝对误差与整除误差的余量。

## 三　固定接线以后，等式怎样改变

两篇都要把任务分给多台机器。固定维数下按机器数的比例二分，沿有理核方向移动未定份额，至多留下 $d$ 个分数任务。取最近整数后，子树只继承父偏差的至多 $2/3$。逐坐标损失至多 $3dM_i/2$，二次幂台数时至多 $dM_i$。这一步允许输入资源跨度很大，仍要求维数固定、任务不可拆。E 在每条直线上直接分配外轨，保留原文的配对输入计算迹、通用机器和精确重数。

A 先固定所有台对的两层消息串。把每对之间的消息切成等长或相差一位的片，依次经过各台。中转只检验相等，空位全部强制为零。再压缩的每个公开计划 $v$ 确定一个整段置换 $\pi_v$。它必须同时作用于外轨两端，且不能读取副计算随后猜测的选择器。写 $F=\sum_v F_v$，新的精确恒等式为

$$
 Z=I+\sum_v \pi_v F_v,\qquad
 \left(\sum_{\pi\in\Pi}\pi\right)(Z-F)=|\Pi|I .
$$

置换群只在证明中求和，程序没有遍历它。因为按整段换名，$\log_2|\Pi|=o(E)$。若群阶为 $2^\nu b$ 且 $b$ 奇，乘以 $a2^{-\nu}$，其中 $ab\equiv1\bmod 2^{4E}$。高项损失 $\nu$ 位，低项放大至多 $b2^{4E}$ 倍，最后仍满足[对置线判据](../lecture/tensor-comparison.pdf#page=13)。直接除群阶可能引入奇分母。在特征整除群阶的有限域中群和会消去恒等项，故 E 单独处理。

## 有限核验与复跑

在仓库根目录用 Python 3 运行，保留断言，只用标准库。

~~~sh
for file in tensor-geometry/raw/routing-checks/check_*.py
do
    python3 "$file" || exit 1
done
~~~

| 脚本 | 本次运行覆盖 |
| --- | --- |
| [check_frozen.py](routing-checks/check_frozen.py) | 506 组势函数计算，全部 4096 个不含自环的四点有向图和 3 组稠密图，10 组链及单侧反例。 |
| [check_masks.py](routing-checks/check_masks.py) | 固定十行十二列、每行五个非零元的矩阵。90 个掩码下共 368640 次逐对核对，并复现跨掩码碰撞。 |
| [check_radix.py](routing-checks/check_radix.py) | 单块 243 组，定长排序 168 组共 840 趟，以及未满包和哑标签的重数反例。 |
| [check_width.py](routing-checks/check_width.py) | 48 组子地址与宽度、两类间隙和 144 组装填与物理容量。 |
| [check_rails.py](routing-checks/check_rails.py) | 84 组任务分配、26 组中转穷举、864 位长串，64 个轨道坐标上的六元群及高低两端误差。 |

有限检查用于发现漏项、重数和取整错误。渐近陈述依赖正文推导和列出的原文输入，未做形式化认证或优先权判断。
