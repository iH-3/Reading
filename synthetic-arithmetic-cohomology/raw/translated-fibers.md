# 平移纤维的最小检测层级与障碍群

2027-01-01 · [六页讲义](../lecture/translated-fibers.pdf) · [TeX](../lecture/translated-fibers.tex) · [核验程序](check_translated_fibers.py) · [前篇](torsion-cuts.md)

## 什么数据被平移抹去了？

[问题 D 的非齐次情形](../lecture/guide.tex#L239) 先作 Smith 消元，再判断常数列的末几项是否为零。如果把问题交给[有限码切割](../../tensor-geometry/raw/theory-map.md#x01)，直接把 $Bx$ 换成 $Bx-c$ 却毫无作用：这只置换各输出字母表。即使保留输入副本，所有切割秩也无法区分空纤维与非空纤维。

这和 [General-Space 的 E02](https://github.com/iH-3/General-Space/blob/6790a5462347e46be53480e206d5ea693f952ffc/research/records.md#e02) 共同提示一个问题：传给观测者的究竟是带目标标记的方程，还是忘掉标记后的数据？此处没有用 E02 的定理代替证明。

## 先检验层级，再检验目标

- [第 1–2 页](../lecture/translated-fibers.pdf#page=1)：指定输出，保留解的指示向量；不要在正特征中改用系数和。在复乘椭圆曲线上直接检验全部二扭目标时，乘六映射只需四扭层；若还要求保留全部有限核，就需要十二扭层。
- [第 3 页](../lecture/translated-fibers.pdf#page=3)：比较两级像大小即可检验当前层级是否漏解。把目标族的生成元写成参数列，增广前后的秩比给出可解比例的倒数。
- [第 4–5 页](../lecture/translated-fibers.pdf#page=4)：把 [X–I 的最小表示数](https://github.com/iH-3/X-I-Operator/blob/bbf656d13aac906ae7b4c898357795dcd6a4e05d/XI.tex#L111-L127) 用在目标族上。将增广列分别乘以消去目标族的元的各个素因子，比较切割秩即可确定最少测试数。两个障碍群均有 16 个元素，却分别需要一条和两条方程。
- [第 6 页](../lecture/translated-fibers.pdf#page=6)：若允许针对指定子矩阵改变原张量，固定其余输入为零并忘掉多余输出，便能省去完整输入副本。这与只测同一张量的全部切割不同。

## 核验

在专题目录运行 `python3 raw/check_translated_fibers.py`。程序只用标准库，按高斯整数的两个整数坐标直接枚举 2244 组标量检测，对两个 16 元目标族穷举所有单行测试，另检查错误层级产生的额外障碍。有限算例只校验公式，不是一般证明。

范围限于研读稿的复乘椭圆曲线和有限扭点族。这里不是对原论文算术闭路问题的解答，也不改变 X01 的研读状态。
