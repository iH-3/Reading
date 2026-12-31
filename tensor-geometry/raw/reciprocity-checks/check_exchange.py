"""两端场的整数交叉。直接枚举每个矩阵元。Python 3 标准库。"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb


def states(cap, start=0):
    # 统一以两倍能量计。每个模式 i 占 2*i+1。
    if cap >= 0:
        yield ()
    for i in range(start, (cap + 1)//2):
        for tail in states(cap - 2*i - 1, i + 1):
            yield (i,) + tail


def energy(state):
    return sum(2*i + 1 for i in state)


def choose(n, k):
    return comb(n, k) if n >= 0 else (-1)**k * comb(k-n-1, k)


def multiply(f, g):
    result = [0]*(len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i+j] += a*b
    return result


def mode(j, b):
    # [x^j](z+xw)^b (1+x)^(-1-b)，按 w 次排序。交换 z,w 后按 z 次排序。
    return [choose(b, t)*choose(-1-b, j-t) for t in range(j+1)]


def parity(word):
    return (-1)**sum(a > b for a, b in combinations(word, 2))


@lru_cache(None)
def matrix(labels, out, inp, left):
    # 两端都乘 (z-w)^a。I 降序，J 升序。外变量与算子交换。
    # 仅有从 inp 删除、在 out 创建的模式可出现，同一模式可删后重建。
    m = len(labels)
    a = (m-1)//2
    result = [0]*(1 + a + sum(labels))
    common = sorted(set(inp) & set(out))
    keep2 = len(inp) + len(out) - m
    if keep2 < 0 or keep2 % 2:
        return ()
    order = labels[::-1] if left else labels
    for keep in combinations(common, keep2//2):
        create = [i for i in out if i not in keep]
        delete = [-1-i for i in inp if i not in keep]
        for assignment in permutations(order):
            # 所有创建放在所有删除前。外变量按指定次序读出。
            sign = parity(assignment) * parity(order)
            occupied = set(inp)
            for b in reversed(create + delete):
                i = b if b >= 0 else -1-b
                sign *= (-1)**sum(r < i for r in occupied)
                occupied.symmetric_difference_update([i])
            assert occupied == set(out)
            poly = [sign]
            for j, b in zip(assignment, create + delete):
                poly = multiply(poly, mode(j, b))
            for _ in range(a):
                poly = multiply(poly, [1, -1] if left else [-1, 1])
            assert len(poly) == len(result)
            result = [v+t for v, t in zip(result, poly)]
    return tuple(result) if any(result) else ()


def check(K=5, E=3, shifts=(-9, -2, -1, 0, 1, 2, 9)):
    H2 = 2*K+1
    X = [I for I in states(H2) if len(I) % 2]
    Y = list(states(2*E))
    assert (0, 1, 2) in X and (0, 1, 3) in X
    # [z^{-s-1}w^s] 要求两次移能为 ±(s+1/2+q-p)，0≤p,q≤K。
    # 另多枚举一单位能量。没有在 Y 的上限处截去中间态。
    cap = 2*E + H2 + 2*max(map(abs, shifts)) + 2
    middle = list(states(cap))
    terms = [Counter(), Counter()]
    too_short = Counter()
    for branch, g in product((0, 1), middle):
        # 正序 U_{I,αg} V_{J,gβ}，逆序 U_{I,gβ} V_{J,αg}。
        left, right = [], []
        for I, x in product(X, Y):
            a, b = (x, g) if branch == 0 else (g, x)
            u, v = matrix(I, a, b, True), matrix(I, b, a, False)
            for p, t in enumerate(u):
                if t:
                    left.append((I, x, p, t))
            for q, t in enumerate(v):
                if t:
                    right.append((I, x, q, t))
        for (I, x, p, u), (J, y, q, v) in product(left, right):
            alpha, beta = (x, y) if branch == 0 else (y, x)
            if energy(alpha) != energy(beta):
                continue  # 总次数不等于 -1，两个单项式不可能匹配。
            dv2 = (1-2*branch)*(energy(g)-energy(beta))
            assert dv2 % 2
            s = (dv2-1)//2 + p-q
            if s not in shifts:
                continue
            assert energy(g) <= 2*E+H2+(1-2*branch)*2*s
            key = s, I, J, alpha, beta
            terms[branch][key] += u*v
            if energy(g) <= 2*E:
                too_short[key] += u*v
    wrong, mixed = [], 0
    for key in product(shifts, X, X, Y, Y):
        s, I, J, alpha, beta = key
        expected = int(I == J and alpha == beta)
        u, v = terms[0][key], terms[1][key]
        assert u + v == expected, (key, u, v)
        mixed += int(u != 0 and v != 0)
        if too_short[key] != expected:
            wrong.append((key, too_short[key], expected))
    assert mixed and wrong
    triple = next(example for example in wrong if example[0][0] == 0 and len(example[0][1]) == len(example[0][2]) == 3)
    print("三元集在零偏移下截至 E 的反例", triple)
    print('X, Y, 中间态数', len(X), len(Y), len(middle))
    print('偏移', shifts, '整数恒等式检查数', len(shifts)*(len(X)*len(Y))**2)
    print('两项均非零', mixed, '误将中间态截在 E 时的失败数', len(wrong))
    print('错误截断例（输入、截断值、正确值）', wrong[0])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("请保留 Python 断言，勿使用 -O。")
    check()
