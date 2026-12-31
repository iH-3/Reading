# 局部编码与对偶校验的讨论记录

2026-12-31 · [16 页研究稿](../lecture/tensor-reciprocity.pdf) · [可编辑源稿](../lecture/tensor-reciprocity.tex) · [条目与状态](theory-map.md) · [续篇](tensor-identities.md)

本稿承接[首次建表版本](https://github.com/iH-3/Reading/blob/ef8fb895edc5a8260553849800b5c7e1e345dc38/tensor-geometry/raw/theory-map.md)。原始问题是从 A04、B01 和 C01 入手，找出能同时简化若干证明的操作。以下保留最初做法为何受限、替换后的检验条件和反例。标号均为本稿标号。

## 原文与依赖

- [E 的两线构造](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex#L1-L175)给出态空间、交叉分解及计数背景。
- [A 的方向通量](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1767)、[远端解码](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1789-L1948)、[格盒及校验](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2140-L2225)、[算术下界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064)与[阿贝尔码](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7043)是式 (1) 至 (9) 的原文输入。另用[分块与条件熵稿](../lecture/tensor-transfer.pdf)的分段与频率估计。
- [局部路由输入](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4390-L4459)、[整数供给](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4518-L4555)及[串联估价](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4862-L4986)对应第 14–15 页。式 (15) 和固定端点的变分估计没有给出多轮路由算法。

## 为什么要允许读取一个字母的部分数位

考虑码字 $(a\bmod 2,a)$，其中 $a$ 取四个值。若先读二元位置，再读四元位置，只要在后者读一个高位就能恢复全字。把每条腿限制为“全读或不读”，这种方向上的最优选择就会丢失。改成逐位置局部函数，只要求在支撑上联合给出到输出字母表直积的双射。对每个可行编码，用输出字母表的比特数给位置加权，再取这些加权和的凸包。方向通量现在是一个支撑函数。

[第 2–4 页](../lecture/tensor-reciprocity.pdf#page=2)将这一定义与两件事对接。任意符号支撑上的下界需要固定维数中的模谱假设、原文的高精度条件以及全部非扩张像上的统一谱上界。有限阿贝尔子群码上，按方向顺序读商群的自由度实现最优值。精确价格的另一个方向仍用原文复制论证。单独计算理想通量不能说明近似一定支付同样费用。

## 反接与区域

[第 5–6 页](../lecture/tensor-reciprocity.pdf#page=5)让有限阿贝尔群和对偶群在相邻格点之间配对。对于循环素幂分量，要把数位次序反转。以混合二元和四元的例子为准，若只放一个中心、左端投影更高，直接同位相接会强制右端值 $a=2t$，使左端应自由的高位消失。反接使 $a=t$，恢复自由度。这个检验能揭示只在单一素数域的向量空间上试验看不到的错误。

有限区域可以不连通。方向扫描使用严格先后关系，计数由内部端口相消得到。应用到渐近下界时，还要分别控制外端口数、缩放直径和传输次数表的费用。[第 7–10 页](../lecture/tensor-reciprocity.pdf#page=7)的整数迹抽样须把联合副本一起处理。相关性结论对无任意符号的码张量使用。固定精度式 (9) 要求逐幂有相同格式的谱上界，正方形上的三元码给出具体例子。仅有固定范数误差和整除精度时，一般码的常数量级亏损仍未由该式解决。

## 交叉构造中的反例

[第 11–13 页](../lecture/tensor-reciprocity.pdf#page=11)改用两端的外代数变量，先产生单位配对，再一次取系数。输入和输出的能量上限不能拿来截中间态。取 $K=5,E=3$，零偏移，两组三元集均为 $\{0,1,2\}$，外态为空。需要的中间能量至少为 $9/2$。若只保留能量不超过 3 的中间态，等式左端成为零，正确值为一。偏移与正负能级范围应在整数等式成立后再接入原文的态数渐近。

## 可复核的有限例

从本目录运行以下命令。仅需 Python 3.9 及以上的标准库，保留断言。

```sh
python3 reciprocity-checks/check_bounds.py
python3 reciprocity-checks/check_code.py
python3 reciprocity-checks/check_exchange.py
```

| 脚本 | 检验范围 | 结果 |
| --- | --- | --- |
| [常数和整数迹](reciprocity-checks/check_bounds.py) | 指数 3、4、6 的群，各取一份及两份联合副本，逐行检验迹投影 | 各例的绝对值不超过 2，另复算三元码常数与式 (15) 的供给 |
| [对偶校验](reciprocity-checks/check_code.py) | 四种码、48 个小区域，原标记和固定种子的带符号重标共 96 个网络 | 124838 个完整解，按不同输入位型复核 737476 个输入字 |
| [交叉构造](reciprocity-checks/check_exchange.py) | 七个偏移值，直接枚举创建、删除并取系数 | 16128 个等式成立，故意截错时检出 1295 个失败例 |

这些枚举检验符号、截断和具体常数。它们既不计算谱的上确界，也不验证所有有限码或原文的全部上游定理。
