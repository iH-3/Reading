# SAC I 讨论记录 · 从相交数回到截面

按讨论次序整理。文末定位固定到 2026-12-25 版。算例的边界修正在此保留，正式推导见[讲义](../lecture/guide.pdf)。

## 1. “合成”究竟省略了哪一步？

原文从曲线 $C$ 的两个自映射出发。对非常充足线丛 $L$，将截面同时在 $f_1(y),f_2(y)$ 处取值。两点不同时可以独立指定取值；在横截交点，局部参数中两点之差是一阶零点，评价余核长度为一。沿第二因子投影，便能在曲线上计算两个图像在曲面上的交数。算术类比是两个评价在某素数处发生同余。

仅有交数仍不能回答带固定极点界的局部数据能否整体实现。即便总 Euler 示性数相同，各阶核和余核也可能不同。原文因此保留随除子变化的整张复形图。系列后续各篇分别涉及 Galois 比较、周期与高度、Abel 簇的 L 函数。本次阅读范围限于第一篇。

## 2. 为什么会看到零点？

平凡层上令 $P(z)=\int p(t)e^{zt}dt$。两轴第一宽度调到零，原文消失结论给出 $\ell H^1=\frac12\sum_\rho |P(\rho)|^2$。把 $p$ 换成 $p(t)+e^{-u/2}p(t-u)$ 并重新调宽度，在 $\rho=1/2+i\gamma$ 处变换乘上 $1+e^{iu\gamma}$。因而每个零点对长度的贡献是 $|P(\rho)|^2(1+\cos(u\gamma))$。变换在某个零点为零时，这个测试看不见它。正负频率会合并，读取重数还要校正权重。

**依赖说明。** 原文使用配套工作给出的 Artin 零点位置。把上述等式反过来当作独立的黎曼猜想证明，会忽略这一依赖。

## 3. 能否识别模 5 余 2 的素数幂？

自行推导时在第五分圆域选标签 1 与 2，时间相隔 $\log n$。在极化公式中，无穷位只连接标签 1 与 4 两种相对位移。有限位的接触则要求位移为 $k\log p$。窄支撑使唯一可能的正整数为 $n$。共同选取上界 $B$，三次第一上同调长度组合后线性项抵消。

**更正。** 最初的目标对全部整数写成指定剩余类的 von Mangoldt 函数。未加修正的 $4\sqrt n\,\delta$ 在 $n=5^k$ 时为 $(\log 5)/4$，因为惯性陪集覆盖全部四个标签。若 $5\mid n$ 但 $n$ 不是 5 的幂，仍为零。故应限于 $5\nmid n$ 或乘上互素指示函数。这个计算调用了显式公式，不能据此主张有新的素性算法。

## 4. 没有曲面时如何产生微分？

把允许任意极点看作删去一点。两个位置各自解除限制后，向同时解除限制的对象作差。两轴上依次做此操作，交换方块保证微分平方为零。原始疑问在此分为三层：

- 形式层只需相容图表就可写下复形。
- 比较层须证明宽处的增广方块可缩，从而任意有限计算都能回到足够宽的截面。练习 2 展示支撑重叠时的失败。
- 算术层须构造共同的截面、评价和张量系统，证明局部核及宽度公式。把渐近计数直接当截面对象会遗漏这一层。

**待研究。** 这些局部图是否来自某个有自然结构层的广义空间？若只给出上同调长度，不同微分已经可能给出同一 Euler 示性数。恢复空间至少还应考虑限制、乘法和下降数据。这里未证明可表示性或唯一性。

## 原文回查

- [相交模型和零点平移](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L119-L580)
- [主定理、截面系统](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L819-L992)
- [有限比较、局部化、从宽截面延拓](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L5823-L5994)
- [一般除子的投射核问题](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L6752-L6798)
- [Bar 构造](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L7401-L7448)
- [极化显式公式与局部核](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L8482-L8536)
