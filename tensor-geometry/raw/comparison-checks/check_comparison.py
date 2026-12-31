"""G01、A03 的有限例核验。Python 3.9+，仅用标准库，保留断言。

G01 枚举小素域中的归一化二元腿张量，检验抽线和生成树上的逐点相等。
A03 核对共同位平面、截断阈值与按整数重数计算的历史数。
有限例不能检验一般谱定理、无限展开或渐近比较。
"""
from functools import lru_cache
from itertools import product
from math import comb


@lru_cache(None)
def subsets(mask):
    """位掩码的全部子集，包含空集。"""
    return tuple(i for i in range(mask + 1) if i & mask == i)


def size(mask):
    return bin(mask).count("1")


def extract_edge(y, prime, left, ordered):
    # 二元坐标由取 1 的腿集合表示。y[0]=1，故余项为零当且仅当切割秩为一。
    for active in ordered:
        l = active & left
        r = active ^ l
        delta = (y[active] - y[l] * y[r]) % prime
        if delta:
            break
    else:
        return None

    a, b = l & -l, r & -r
    rest = active ^ a ^ b
    top = 0
    found = False
    for free in subsets(rest):
        # 其余活跃腿用 e_1^* + t e_0^*，free 中 t=1，外部 t=0。
        fixed = rest ^ free
        aa, ab, ba, bb = (
            sum(y[fixed | sub | pair] for sub in subsets(free)) % prime
            for pair in (0, b, a, a | b)
        )
        det = (aa * bb - ab * ba) % prime
        assert det == aa * delta % prime
        top += (-1)**size(fixed) * aa
        found |= det != 0
    assert top % prime == 1 and found
    return a | b


def tree_label(edges, full):
    """每条树边已化为二元恒等线，在顶点只保留相邻边同值的输入。"""
    seen = 1
    tree = []
    while seen != full:
        edge = next(e for e in edges if size(e & seen) == 1)
        tree.append(edge)
        seen |= edge
    vertices = [v for v in subsets(full) if size(v) == 1]
    outputs = []
    for bits in product(range(2), repeat=len(tree)):
        local = [{x for e, x in zip(tree, bits) if v & e} for v in vertices]
        if all(len(s) == 1 for s in local):
            outputs.append(tuple(next(iter(s)) for s in local))
    assert outputs == [(0,) * len(vertices), (1,) * len(vertices)]


def check_wires():
    for legs, prime in [(3, 2), (3, 3), (4, 2)]:
        full = (1 << legs) - 1
        ordered = sorted(range(1, full + 1), key=size)
        cuts = range(1, full, 2)  # 第一条腿在左侧，每个无序切割恰取一次
        total = connected = 0
        for tail in product(range(prime), repeat=full):
            y = (1,) + tail
            edges = {extract_edge(y, prime, left, ordered) for left in cuts}
            total += 1
            if None not in edges:
                tree_label(edges, full)
                connected += 1
        print(f"G01  F_{prime}，{legs} 腿，归一化 {total} 个，全切割秩大于一 {connected} 个")


def check_planes():
    count = 0
    for D, q, m, p in product((2, 3, 6), range(1, 5), range(1, 10), range(5)):
        # P 有负数、零和远大于模数的数。先张量乘，再就整个数组一起分位。
        P = tuple(x * D**q for x in (-D**14 - 1, 0, D**11 + 2))
        values = [1]
        for _ in range(p):
            values = [v * x for v in values for x in P]
        reduced = [v % D**m for v in values]
        rebuilt = [0] * len(values)
        for d in range(q * p, m):
            digits = [v // D**d % D for v in reduced]
            rebuilt = [w + z * D**d for w, z in zip(rebuilt, digits)]
        assert rebuilt == reduced
        count += 1
    print(f"A03  P 的共同位平面 {count} 组，含整支消失和空积")


def ceil_div(x, y):
    return (x + y - 1) // y


@lru_cache(None)
def histories(l, r):
    # 可以随时停止。每次至少转入 r 个新位置，故最多 floor(l/r) 轮。
    return 1 + sum(comb(l, j) * comb(j-1, r-1) * histories(l-j, r)
                   for j in range(r, l+1))


def check_cutoffs():
    count = 0
    for a, depth, excess, b in product((2, 3, 5), (1, 4, 13, 64), (0, 1, 5, 97), range(1, 65)):
        # δ=1/a，h 为清分母指数。上下两支只需要 d−m，最紧情形在阈值两旁。
        h = depth + excess
        R = 1 + ceil_div(4 * a * h, depth)
        r = ceil_div(b, R)
        cut = ceil_div(depth * b, 4 * a)
        smallest_l = b // (2 * a) + 1
        assert cut - h * (r - 1) >= 0
        assert 4 * a * (cut - 1 - depth * smallest_l) <= -depth * b
        assert b // r <= R
        assert histories(b, r) <= (1 + 2 * R)**b
        assert (1 + 2 * R) * depth <= (5 + 8 * a) * (depth + h)
        count += 1
    print(f"A03  位深阈值与返回历史 {count} 组，重复次数 1 到 64")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("核验必须启用 Python 断言，请去掉 -O。")
    check_wires()
    check_planes()
    check_cutoffs()
