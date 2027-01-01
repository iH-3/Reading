# 用喷射切割秩恢复带坐标的局部核

2027-01-01 · [六页讲义](../lecture/jet-cuts.pdf) · [TeX](../lecture/jet-cuts.tex) · [核验程序](check_jet_cuts.py)

## 先换标签，再决定是否标记方向

[前篇](torsion-cuts.md)让有限扭点充当[图码 X01](../../tensor-geometry/raw/theory-map.md#x01) 的标签。在正特征下，若连所有有限扩域上的点都不足以读出重数，增加多少扩域也没有用。以 $y^2=x^3+1$ 在五元域上的模型为例，恒等与乘五在每个有限扩域上都是置换，局部核的长度却分别为 1 与 25。只看一阶喷射就可分开，两个秩为 5 与 1。

问题来自对照 [D04 的嵌入喷射](https://github.com/iH-3/General-Space/blob/d527841863e32b121dcfb748d4f54295e351d32c/raw/34-jet-multiplicity/jet-multiplicity.tex#L55)、[A01 的局部测试](https://github.com/iH-3/General-Space/blob/d527841863e32b121dcfb748d4f54295e351d32c/research/records.md#a01) 和 [J09 的首次变化阶](https://github.com/iH-3/General-Space/blob/d527841863e32b121dcfb748d4f54295e351d32c/research/records.md#j09)。这里把测试对象限制在固定有限域椭圆曲线各次幂间的整数矩阵映射，使用群原点的形式参数。不是把一般完全交的结论推广到有限域。

## 观测与恢复

1. [第 2–3 页](../lecture/jet-cuts.pdf#page=2)。阶数 $N$ 指模 $t^{N+1}$。设 $D=p$（普通）或 $p^2$（超奇异），非零 Smith 因子的 $p$ 进赋值为 $w_i$。整图切割秩的以 $q$ 为底的对数为 $\sum_i\lfloor N/D^{w_i}\rfloor$。它能恢复抽象局部代数，但不会记录变基矩阵。
2. [第 4 页](../lecture/jet-cuts.pdf#page=4)。对于 $D^{k-1}\le N<D^k$，将输入沿每个整数方向限制再读秩，等价于知道行模模 $p^k$ 的像，也等价于知道核在原坐标中的 $N$ 阶截断理想。真正起作用的是拉回后的核，而非另一次整体计数。
3. [第 5 页](../lecture/jet-cuts.pdf#page=5)。固定同一阶、每次一个方向且预先选好时，最少要从每个本原方向的单位倍轨道选一个代表。下界比较两个仅在漏掉的轨道上给出不同读数的满秩矩阵。不能把这个下界套到自适应或多输入查询。
4. [第 6 页](../lecture/jet-cuts.pdf#page=6)。满列秩且 $w_i\le H$、$H\ge1$ 时，第 $D^{H-1}$ 阶已经足够恢复原点的完备核理想。若有自由方向，$(1,0)$ 和 $(1,p^L)$ 说明只限制非零因子还不够。

## 复核范围

在专题根目录执行 `python3 raw/check_jet_cuts.py`，仅需 Python 3.9 及以上的标准库。除直接数两个五元域模型上的点外，程序在截断多项式环中用乘法枚举 $g(T)=T+T^2$ 后复合的 45 组纯幂像，检查 8575 组赋值多重集的差分反演。矩阵部分按所有可能的行系数直接枚举行模，与方向秩反演后得到的解模的正交补比较，并逐项核对必要性构造的区分集合。

| 素数、层级、输入数 | 测试矩阵数 | 不同行模数 | 必要方向数 |
| --- | ---: | ---: | ---: |
| 2, 1, 3 | 512 | 16 | 7 |
| 2, 2, 2 | 256 | 15 | 6 |
| 2, 3, 2 | 4096 | 37 | 12 |
| 3, 2, 2 | 6561 | 23 | 12 |
| 5, 1, 2 | 625 | 8 | 6 |

这里的矩阵穷举核对的是模运算、计数及方向判据，不是对一般椭圆形式群的数值模拟。标准背景见 [Stacks 的 Frobenius 分解](https://stacks.math.columbia.edu/tag/0CD2)、[扭点定理](https://math.mit.edu/classes/18.783/2021/LectureNotes6.pdf)、[普通与超奇异判据](https://math.mit.edu/classes/18.783/2015/LectureNotes14.pdf)及 [Frobenius 特征方程](https://math.mit.edu/classes/18.783/2022/LectureSlides8.pdf)。本文是经典模型上的自行推导，不改动原研读状态，也不声称恢复了整个导出纤维。
