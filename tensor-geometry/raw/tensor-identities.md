# 哪些估计可以用恒等式消去

2026-12-31 · [13 页研究稿](../lecture/tensor-identities.pdf) · [XeLaTeX 源稿](../lecture/tensor-identities.tex) · [上篇](tensor-reciprocity.md) · [理论清单](theory-map.md)

起点是[首次清单](https://github.com/iH-3/Reading/blob/ef8fb895edc5a8260553849800b5c7e1e345dc38/tensor-geometry/raw/theory-map.md)中尚未简化的 G04、N04、A01、A03、X02。希望能指出原证明中的哪一段可以直接删去，哪些条件仍在起作用。文中的式号为研读稿式号。短证和定量推论是本次整理的推导，未作首创性判断。

## 原论证与替换

| 条目 | 原文入口 | 可以换掉的步骤 | 仍要使用的输入 |
| --- | --- | --- | --- |
| G04 | [E 平坦空间](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L12-L35)、[三角形](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L120-L138)、[平均宽度](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L296) | [第 2–4 页](../lecture/tensor-identities.pdf#page=2)用三层平移的中点等号、整数平方的零集及半空间判别取代齐次化、无等差集和矩方法 | 整片平坦空间、联合凸性、复制次模性、普通和上界 |
| X02 | [A 齐次化及列规则](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7573-L7640)、[线段与秩一](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7642-L7808)、[高秩](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7810-L7916) | [第 6–7 页](../lecture/tensor-identities.pdf#page=6)直接在原谱中处理线段和上半球，不需要逐凸体构造支撑测度 | 同点张成、剪切、二点计算、logistic 向量的存在与原文的阈值多面体 |
| X02 | [A 有限误差](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7537-L7571) | [第 5 页](../lecture/tensor-identities.pdf#page=5)保留总和与最大值，[第 8 页](../lecture/tensor-identities.pdf#page=8)给出二项边缘的变分界 | 固定块次数后的行列式分解、局部投影、谱的直和与积规则 |
| N04 | [E 平方距离与立方体](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L184-L241) | [第 9 页](../lecture/tensor-identities.pdf#page=9)直接对任意分点分离非负余项，再成对加入中点 | 测地扩张、放大极限与欧氏扇形。端点取等不推出扇形刚性 |
| A01 | [A 单次切割](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L520) | [第 10–11 页](../lecture/tensor-identities.pdf#page=10)从缺失方向补回体积，同时处理多个素数 | 可选出误差受控的单位块，逐坐标整除，实 Frobenius 范数 |
| F03 | [A 端点](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2322-L2336) | [第 11 页](../lecture/tensor-identities.pdf#page=11)用交叉熵一次代入任意多层预算 | 每个修正项有单独上限、非负超额费用，剩余主项比例严格为正 |
| A03 | [A 整数中间张量](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1623-L1694) | [第 12 页](../lecture/tensor-identities.pdf#page=12)取一次平移多项式的高次部分，直接得到整数重数 | 成批比较与舍入仍使用原文。分母损失没有消失，整项仍列待简化 |

## 讨论一　线段还缺什么信息

先尝试由线段值直接逼近任意凸体。障碍在于中心对称线段的和仍中心对称，即使允许线性组合，线段支撑函数的奇部也只能是线性的。改用两步。

1. 让同一份标签取三层平移。凸性给中点上界，交叠两表的次模性给反向。所得仿射函数的斜率可以通过再取中点与原点配置比较。于是两边都能合法地加、消同一线段。
2. 共享指标在全球面比较，需要额外给出三角形增量。三条边标号取 $0,\ldots,n-1$，把 $(i+j+k-n+1)^2$ 分给三个顶点。零总权恰为对角支撑。带评分问题只比较上半球，径向归一化 $(Z,1)$ 后赤道不带质量，可用偶函数上下逼近。两项稠密性都化为同一个仿射坐标图上的半空间判别。

这也说明，删去齐次化只对这里求值的两类对象有效，并未为任意张量证明价格齐次。

## 讨论二　固定长度的损失由什么决定

A 的上界为 $s\Delta\ln(n+1)$。先按基多面体的仿射维数 $d$ 只保留能恢复其余次数的坐标，改成 $d\Delta\ln(n+1)$。这个计数把任何可行次数都算入，仍然过宽。

对每个固定长度 $n$，先拼 $j$ 个块。一次均匀颜色置换后，单列的块次数是独立二项变量条件于总次数。条件化损失最多为 $jn+1$，因而固定容差下只需常数次置换便能覆盖整个支撑。关键在于**先筛每一行，后统计行间关联**。若一开始就按联合频率筛，筛选不一定是局部映射。各次投影交叠可用有限容斥，换序符号可逐腿吸收，故有限特征也可以使用。

在自然对数下，若 $p$ 是极限函数关于评分的任一次梯度，$I$ 为一组可恢复次数的 $d$ 个坐标，则

$$
0\le nF-M_n
 \le \Delta\sum_{i\in I}\mathsf H(\mathrm{Bin}(n,p_i))
 \le \frac{d\Delta}{2}\ln\big(2\pi e(n/4+1/12)\big).
$$

式 (4) 还保留完整的联合分布优化。令 $d$ 个独立列对共用距离为 $a$ 的两处位置，每对是同一基向量的两个副本，给相同评分。宽度为 $a$，最大分量与主项的差恰为 $da\ln(2^n/\binom n{\lfloor n/2\rfloor})$，由此每个正整数 $d$ 的对数首项都达到。此例只说明一般上界的系数不可再降，不能断言任意配置有相同首项。若 $d>1$，二项边缘还不能唯一确定联合分布。

## 讨论三　整除损失与相对误差

第 10 页将单位阵与低秩矩阵的比较补成等距嵌入与满列秩矩阵的比较。缺失方向原来是零，补成二后离一的距离不变。若基底为二、整除精度为一、分母指数为 $b$，式 (6) 给出秩比例至少 $\log_2(2/(1+\epsilon))/(1+b)$。特别地 $\epsilon=0.9$ 时仍严格为正。若 $b=0$，直接删除有误差的行，给出更强且锐的 $1-\epsilon^2$。任意符号时只按支撑矩形数归一化。

式 (8) 中 $r=1$ 时高次项全带负号，$r=2$ 时系数是 $j-1$。系数应计作重数。直接乘入未缩放的映射会改变后续高度估计。该式仅对低次平移系数已在目标格中的分支使用，不能套到普通小范数分支。

## 有限核验与未覆盖部分

从本目录运行 [check_identities.py](check_identities.py)，命令为 `python3 check_identities.py`。只用 Python 3.8 及以上的标准库和精确算术，保留断言。

- 逐项枚举 $1\le n\le20$ 的三角形零集与三种投影。
- 取 $1\le n\le128$、评分差 $0$ 或 $\ln2$，核对二项峰值、普通和界及偶数长度的中心二项式双边界。
- 对四层二阶矩阵的 1296 组系数，在素数 2、3 处各取三个阈值，检验最高非零阶子式及补齐后的平方体积。
- 对 $D=2,6$、$h=0,1,2$、长度 $1$ 至 $12$、截断位置 $1$ 至 $l+1$ 的 540 个例子，分别检查多项式系数与目标格同余。

脚本不证明极限或原文的谱存在定理。由子列提升到全幂次、球内扩张及多轮路由仍需分别处理，不能从单次矩阵秩估计推出这些结论。
