# 合成算术上同调 · 从截面到上同调

研读 OpenAI, *Synthetic arithmetic cohomology I. Construction and Riemann–Roch*，2026-12-25 版。[原文 PDF](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/paper.pdf) · [TeX](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) · [版本 0364b3e](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15)

本篇集中讨论一个问题。假想算术曲面尚无通常的概形模型，哪些截面和限制数据足以建立上同调？原文的定理按预印本陈述引用。分圆域算例是依据其公式所作的推导，未独立核验整套算术构造。

## 阅读顺序

1. [讨论记录与更正](raw/discussion.md) 从曲面投影、相交数和零点谱回到局部化问题。
2. [阅读笔记](lecture/guide.pdf) · [源稿](lecture/guide.tex)。第 1–3 页从射影直线到单轴有限比较，第 4–5 页处理两轴微分、延拓与数值定理，第 6 页计算模 5 的素数幂权重。第 7–15 页为椭圆曲线模型的延伸研读，详见下表。
3. [题册](teaching/problems.pdf) · [源稿](teaching/problems.tex)。先试做不交条件失效的反例，再计算分歧与无穷位的修正。第 5–8 题依次讨论冗余方程、零行基变换、二度顶点的评价证明和两种四边形。
4. [逐题详解](teaching/solutions.pdf) · [源稿](teaching/solutions.tex)。

## 延伸研读 · 复乘椭圆曲线

从 [SAC I 的单圈递推边界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L9477-L9486) 出发。以下是对经典几何工具的应用，未主张文献新颖性，也未解决原论文的算术闭路问题。

| 讲义页码 | 研究问题与结论 |
| --- | --- |
| 7 | 三角形各边同构，闭路作用却可能不同。 |
| 8–10 | 问题 D。高斯整数矩阵的导出纤维、Tor 层、结构层上同调环、非齐次纤维及零次线丛跳跃。 |
| 11–12 | 问题 B。在给定群律拉回与核的条件下，用局部截面和 Koszul 复形消元，得到任意带权二分图的维数公式。 |
| 13–14 | 三角形、奇偶单圈、重复相交与图的差分方程。 |
| 15 | 区分具体模型的比较定理、抽象消元的充分输入和待检验的算术猜想。 |

配套参考包括 Stacks Project 的 [Proj](https://stacks.math.columbia.edu/tag/01M3)、[Koszul 正则列](https://stacks.math.columbia.edu/tag/062D)、[拟凝聚层的 Čech 上同调](https://stacks.math.columbia.edu/tag/01X8) 及 [椭圆曲线 Fourier–Mukai 变换讲义](https://math.pku.edu.cn/puremath/docs/2025-05/20250530155446773636.pdf)。

## 专题合读 · 有限扭点与张量切割

[六页讲义](lecture/torsion-cuts.pdf) · [TeX](lecture/torsion-cuts.tex) · [讨论记录](raw/torsion-cuts.md) · [算例核验](raw/check_torsion_cuts.py)。从问题 D 的五行算例出发，用两级充分扭点的函数图恢复上同调维数。第 4 页给出普通图码的逆转置反例，第 5 页给出逐素恢复判据。

[续篇：平移纤维的最小检测层级与障碍群](lecture/translated-fibers.pdf) · [TeX](lecture/translated-fibers.tex) · [讨论记录](raw/translated-fibers.md) · [算例核验](raw/check_translated_fibers.py)。区分只检测整体可解性与同时保留有限核；再用增广秩比计算最少需要多少条线性方程。

[专题合读 03：用喷射切割秩恢复带坐标的局部核](lecture/jet-cuts.pdf) · [TeX](lecture/jet-cuts.tex) · [讨论记录](raw/jet-cuts.md) · [算例核验](raw/check_jet_cuts.py)。从所有有限扩域均无法区分的两个映射出发，在正特征下用标记方向恢复截断核理想，给出最优阶数和非自适应方向数。

## 编译

安装 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC 和 DejaVu Sans。在专题根目录执行以下命令，输出保存在各源稿旁。

```sh
for f in lecture/guide lecture/torsion-cuts lecture/translated-fibers lecture/jet-cuts teaching/problems teaching/solutions; do
  (cd "$(dirname "$f")" && latexmk -xelatex -halt-on-error "$(basename "$f").tex") || exit 1
done
```
