"""《算术张量几何中的分块与条件熵》的有限例核验。仅用 Python 3 标准库。"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod


def path_check():
    # 允许平行边。以不同编号的边为字母。
    edges = [(0, 0), (0, 1), (0, 1), (1, 0), (1, 1)]
    walks = [(s, s, ()) for s in (0, 1)]
    total = 0
    for _ in range(7):
        walks = [(a, t, word + (i,)) for a, v, word in walks
                 for i, (s, t) in enumerate(edges) if v == s]
        total += len(walks)
        grid = Counter((a, v, tuple(w.count(i) for i in range(len(edges))))
                       for a, v, w in walks)
        for (_, _, counts), size in grid.items():
            out = [sum(c for (s, _), c in zip(edges, counts) if s == v)
                   for v in (0, 1)]
            assert size * prod(map(factorial, counts)) <= prod(map(factorial, out))
    print("出边清单计数通过，检查路径数", total)


def matmul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def block_check():
    # 转换禁止相邻两个 1 的自动机基底，让不合法字通过带符号求和消去。
    p = ((1, 2), (1, 3))
    inv = ((3, -2), (-1, 1))
    transitions = [((1, 0), (1, 0)), ((0, 1), (0, 0))]
    m = [matmul(matmul(inv, a), p) for a in transitions]
    left = p[0]
    right = tuple(sum(row) for row in inv)

    def core(word):
        a = ((1, 0), (0, 1))
        for x in word:
            a = matmul(a, m[x])
        return a

    rows = defaultdict(list)
    for word in product(range(2), repeat=7):
        parts = (word[:2], word[2:5], word[5:])
        rows[tuple(map(sum, parts))].append(parts)
    canceled = 0
    for words in rows.values():
        for parts in words:
            a, b, c = map(core, parts)
            terms = [left[i]*a[i][j]*b[j][k]*c[k][l]*right[l]
                     for i, j, k, l in product(range(2), repeat=4)]
            w = sum(parts, ())
            target = int(not any(x*y for x, y in zip(w, w[1:])))
            assert sum(terms) == target
            canceled += int(target == 0 and any(terms))
    assert canceled > 0
    print("分段矩阵乘积通过，128 个字中依靠相消得到零的字数", canceled)


def gram_check():
    # 两条二元线首尾相接。C(V)[a,d] = sum_j V[a,j,j,d]。
    # 只随机化相接的两条腿。外腿置换与变号不影响 C* C。
    ops = list(product(range(2), (-1, 1), (-1, 1)))
    basis = list(product(range(2), repeat=4))
    gram = Counter()
    for op1, op2 in product(ops, repeat=2):
        rows = defaultdict(list)
        for i, (a, b, c, d) in enumerate(basis):
            if b ^ op1[0] == c ^ op2[0]:
                rows[a, d].append((i, op1[b+1]*op2[c+1]))
        ideal_norm2 = 0
        for entries in rows.values():
            ideal_norm2 += sum(s for i, s in entries
                               if basis[i][0] == basis[i][1]
                               and basis[i][2] == basis[i][3])**2
            for (i, s), (j, t) in product(entries, repeat=2):
                gram[i, j] += s*t
        assert ideal_norm2 == 2
    for i, j in product(range(16), repeat=2):
        assert Fraction(gram[i, j], len(ops)**2) == Fraction(int(i == j), 2)
    print("均方恒等式通过，64 组置换与符号、256 个矩阵元")


def cutoff_check():
    # I_4 留前三个对角元。展开后误差位置就是指标等于第四个字母的位置。
    n = 8
    counts = Counter(w.count(3) for w in product(range(4), repeat=n))
    for j in range(n+1):
        assert counts[j] == comb(n, j)*3**(n-j)
    assert sum(j*counts[j] for j in counts) == n*4**(n-1)
    # 正方形例的解析界。eta' < 1/2，log2(4/3) < 1/2，J' < 3。
    assert Fraction(7, 5)**2 < 2
    assert Fraction(4, 3)**2 < 2
    assert Fraction(11, 4)**2 < 8
    half = Fraction(1, 2)
    assert (2*(half+1)+half*3)/(1-half) == 9
    print("正交截断与正方形常数通过")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请保留 Python 断言，勿使用 -O。")
    path_check()
    block_check()
    gram_check()
    cutoff_check()
