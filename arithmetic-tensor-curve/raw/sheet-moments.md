# 专题合读 05 · 七张覆盖片要读到几次矩？

[六页讲义](../lecture/sheet-moments.pdf) · [TeX](../lecture/sheet-moments.tex) · [复算脚本](check_sheet_moments.py)

## 问题从哪里来

- [合读 04，第 3–4 节](https://github.com/iH-3/Reading/blob/dc1c965b51a1d7e412a550bd3e5ab09bc787c5c1/arithmetic-tensor-curve/lecture/return-periods.tex#L117-L173) 在两个七次域上核验了根的关联、分解群与轨道。域及素位来自 [Dummit–Kisilevsky，表 6、注 4.4](https://arxiv.org/pdf/1707.02493#page=23)。周期与局部群的字典沿用 [第一卷定理 21.16 及证明](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L27911-L27968)。
- [General-Space 原稿 77，定理 1–2](https://github.com/iH-3/General-Space/blob/9ff3eca326056a1e06f6060dc0aa4bd4f4dc7b96/raw/77-module-reconstruction/module-reconstruction.tex#L106-L139) 在自由模上恢复余乘法，认出群状元。[原稿 79，定理 1、推论 2](https://github.com/iH-3/General-Space/blob/41be2f10372c2fa8b40efaeaefab6d7e0126371a/raw/79-finite-probes/finite-probes.tex#L87-L123) 从测试代数的截面得到函数环，认出原子。有限群上只须一份带平移的函数代数。
- 这里问与上篇不同的问题：已经有实置换表示、单位、求和和标准内积，但没有给出片的基，逐次加入坐标乘积的和，何时首次区分这两例？如果用不变子空间上的数值代替整个张量，又会丢失什么？

## 两种次数不可混用

实数上，保留完整的三线性形式足以恢复所有有限片集，且二次数据对这两例不够。固定张量次数为三，另可对每个子群只保存一个收缩值。令 $L_H=\mu_H\mu_H^*$，其中 $\mu_H$ 为逐点乘法限制到不变子空间。$\sigma_r(H)=\operatorname{tr}(L_H^{r-1})$ 是 $r$ 个群元素的共同不动点数的平均值，不是 $r$ 次坐标矩。

[标记表](https://docs.gap-system.org/doc/ref/chap70_mj.html) 的三角性是标准事实。讲义直接从双计数推出这些收缩对哪些标记可逆，证明一般最小正阶数为 $\max(1,\max_{H\le G}d(H))$，其中 $d(H)$ 为最少生成元数。必要性比较所有有限 $G$-集，允许非传递作用；两组片不必来自全局数域。第 6 页给出局部可分代数的实例。没有从无标记的商栈选出分解群、惯性群或 Frobenius。

## 补充推导：二次等距的系数域条件

对 $\mathbf F_q^n$ 的点和超平面（$n\ge3$），取整个 $\operatorname{GL}_n(\mathbf F_q)$ 的标记作用。这里的点指一维子空间，系数域另记作 $K$。点数、每点所在的超平面数、两个不同点共同所在的超平面数依次记为 $v=[n]_q$、$k=[n-1]_q$、$\lambda=[n-2]_q$，其中 $[j]_q=1+q+\cdots+q^{j-1}$。置 $s=k-\lambda=q^{n-2}$。所有整数式映入 $K$。

**判据**：存在固定常向量、保持标准对称双线性形式的等变同构，当且仅当 $s$ 在 $K$ 中是非零平方。

点与超平面的有序对按关联与否分两轨（取适配基），故所有交织矩阵均为 $aM+bJ$。这里 $M$ 是关联矩阵，$J$ 是全一矩阵。比较单位与 Gram 矩阵得到

$$
ak+bv=1,\qquad sa^2=1,\qquad a^2\lambda+2abk+vb^2=0.
$$

故必要性成立。反之若 $v\ne0$，任选 $sa^2=1$，取 $b=(1-ak)/v$，由 $k^2=s+v\lambda$ 得末式。若 $v=0$，则 $k^2=s\ne0$，取 $a=1/k$。此时在特征非二时解 $2b=-a^2\lambda$；在特征二时，$v=0$ 迫使 $q$ 奇且 $n$ 偶，故 $\lambda=0$，可取 $b=0$。矩阵满足转置乘自身为单位阵，必可逆。七片例取 $n=3,q=2$。对任意子群，充分性仍成立；必要性不能直接限制下来。讲义第 2 页用局部符号特征另证有理数上的障碍。

## 独立复算

在本目录运行 **python3 check_sheet_moments.py**，只用标准库，不要开启 -O。上篇的域和素位证书另由 [check_return_periods.py](check_return_periods.py) 核验，需要 SymPy。

1. 枚举七个标签的全部排列，得 168 个保关联置换。令 $A=7M-3J$，按 $14U=2J+\sqrt2 A$ 分开比较两种系数，正反两侧都检查。单列立方和为 $(1064+168\sqrt2)/2744<1$。
2. 在克莱因四元群 $C_2^2$ 的全部 5 个子群及 $C_2^3$ 的全部 16 个子群上分别枚举轨道与有序组，核对式 (2) 及其反演。两例首次出现差异分别在 $r=2$ 和 $r=3$，读数分别为 $(5/2,13/4)$ 和 $(39/16,57/32)$。
3. 证明不依赖数值近似。脚本只核验这两组作用及七片等距，不宣称穷举一般有限群、一般系数域或数域。
