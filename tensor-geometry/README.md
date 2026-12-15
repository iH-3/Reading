# 张量几何｜从共享指标到算术逼近

两篇文章共用一个问题。若同一个指标要在几个位置同时出现，局部线性操作需要多少线长？第二篇允许实范数误差和整除误差同时出现。

## 本科生从这里开始

[张量欧氏几何与算术张量几何导论](lecture/intro.pdf) · [XeLaTeX 源稿](lecture/intro.tex)

读过矩阵乘法和秩即可开始。导论共 11 页，按三讲编排。第 5 页需要基础积分，高斯表示与矩阵乘法指数可选读。

| 页码 | 阅读目标 | 配套题册 |
| --- | --- | --- |
| 2–4 | 用矩阵展开判断局部变换是否可行，区分直和与普通和 | 第一题（4）、第三题（1）–（2） |
| 5–7 | 从投影算出半周长，比较构造成本与谱下界，理解矩阵乘法实例 | 第一、二题及第三题（3）–（4） |
| 8–11 | 通过同余与范数理解双误差，从有限估计推到渐近下界 | 第五、六题 |

第四题可在阅读原综述第 3 页的阿贝尔码公式之后完成。题册和逐题详解仍独立存放。导论的插图使用 TikZ。

## 张量几何习题集

[题目 PDF](teaching/exercises.pdf) · [逐题详解 PDF](teaching/exercises-solutions.pdf) · [题目源稿](teaching/exercises.tex) · [详解源稿](teaching/exercises-solutions.tex)

E 系列练习欧氏几何与张量限制，A 系列练习算术逼近与多项式证书。两册按题号对应，独立于按课编排的研究性题册。[原始记录](raw/exercises/)保留初稿。

续编时直接在上述两份源稿中追加题目与详解，沿用已有题号，按系列顺延。只给有挑战性的小问加提示。分别用 XeLaTeX 编译两次，同步更新同名 PDF，无需另建分册。

## 研读版本

| 记号 | OpenAI Math Release 预印本 | 版本 | 源码入口 |
| --- | --- | --- | --- |
| E | [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) | 2026-11-24 | [引言](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) |
| A | [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) | 2026-12-11 | [全文](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) |

矩阵乘法选读另参见 [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026)。

[发布方说明](https://github.com/openai/math#readme)指出各稿验证进度不同。这里按上述版本整理，不宣称已复核全部证明或完成形式化验证。

## 进阶阅读与教学材料

| 先读 [讲义](lecture/guide.pdf) | 再查 [讨论](raw/discussion.md) | 最后做 [教学题](teaching/problems.pdf) |
| --- | --- | --- |
| 第 1–2 页，几何的对象与平均宽度 | 1–3，归一化与可实现性 | 第一课，复制区域与三角形网络 |
| 第 3 页，谱点存在性与切割公式 | 4–5，直和反例与码张量 | 第二课，同秩反例与陪集结构 |
| 第 4–5 页，近似下界与数域 | 6–9，秩估计、边界、域迹与参数 | 第三课，误差预算与域迹 |

先修知识为张量积、矩阵秩、凸集投影及初等概率。第三课最后一题用到二次数域的迹。[题册](teaching/problems.pdf)仅在问题二（2）、三（2）和六（3）附提示。[逐题详解](teaching/solutions.pdf)共 6 页，每题一页，按题册顺序解答全部 24 个小问。

[讲义源稿](lecture/guide.tex) · [题册源稿](teaching/problems.tex) · [解答源稿](teaching/solutions.tex)

在各自目录用 XeLaTeX 编译对应源稿两次。中文字体为 Noto Serif CJK SC，可将导言区字体名替换为本机已安装的中文字体。
