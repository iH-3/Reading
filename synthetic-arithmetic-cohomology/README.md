# 合成算术上同调 · 从截面到上同调

研读 OpenAI, *Synthetic arithmetic cohomology I. Construction and Riemann–Roch*，2026-12-25 版。[原文 PDF](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/paper.pdf) · [TeX](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) · [版本 0364b3e](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15)

本篇集中讨论一个问题。假想算术曲面尚无通常的概形模型，哪些截面和限制数据足以建立上同调？原文的定理按预印本陈述引用。分圆域算例是依据其公式所作的推导，未独立核验整套算术构造。

## 阅读顺序

1. [讨论记录与更正](raw/discussion.md) 从曲面投影、相交数和零点谱回到局部化问题。
2. [阅读笔记](lecture/guide.pdf) · [源稿](lecture/guide.tex)。第 1–3 页从射影直线到单轴有限比较，第 4–5 页处理两轴微分、延拓与数值定理，第 6 页计算模 5 的素数幂权重。
3. [题册](teaching/problems.pdf) · [源稿](teaching/problems.tex)。先试做不交条件失效的反例，再计算分歧与无穷位的修正。
4. [逐题详解](teaching/solutions.pdf) · [源稿](teaching/solutions.tex)。

## 编译

安装 XeLaTeX、Noto Serif CJK SC 和 DejaVu Sans。在专题根目录执行以下命令，输出保存在各源稿旁。

```sh
for f in lecture/guide teaching/problems teaching/solutions; do
  (cd "$(dirname "$f")" && latexmk -xelatex -halt-on-error "$(basename "$f").tex") || exit 1
done
```
