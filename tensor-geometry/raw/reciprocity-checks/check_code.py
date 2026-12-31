"""阿贝尔码格盒的有限例核验。仅用 Python 3 标准库，保留断言运行。

每个例子只有一个素数 p，长度以 p 进位计。对选定小区域与重标，
直接匹配各处码字枚举全部解，不用方向扫描产生解，再检查所有投影次序。
"""

from collections import defaultdict
from itertools import permutations, product
from math import prod
from random import Random


def dual(p, sizes, code):
    # sizes[j] 是循环群阶的 p 进指数。把配对通分到 p^max(sizes)。
    m = max(sizes)
    w = [p**(m-a) for a in sizes]
    space = product(*(range(p**a) for a in sizes))
    return [u for u in space if all(
        sum(i*j*k for i, j, k in zip(u, c, w)) % p**m == 0 for c in code)]


def free(p, sizes, code, order):
    # 独立枚举每个前缀的合法下一个字母，检查高位自由、低位固定。
    k = [0]*len(sizes)
    for i, j in enumerate(order):
        next_symbols = defaultdict(set)
        for word in code:
            next_symbols[tuple(word[h] for h in order[:i])].add(word[j])
        n = len(next(iter(next_symbols.values())))
        k[j] = next(d for d in range(sizes[j]+1) if p**d == n)
        mod = p**(sizes[j]-k[j])
        for symbols in next_symbols.values():
            assert symbols == {min(symbols) % mod + mod*t for t in range(n)}
    assert p**sum(k) == len(code)
    return tuple(k)


def table(p, sizes, code, rng, reverse):
    # 每个端口各数位独立重标与变号，最低位排在最前。
    ops = []
    for a in sizes:
        block = []
        for _ in range(a):
            perm = list(range(p))
            signs = [1]*p
            if rng is not None:
                rng.shuffle(perm)
                signs = [rng.choice((-1, 1)) for _ in range(p)]
            block.append((perm, signs))
        ops.append(block)
    for c in code:
        word, sign = [], 1
        for z, block in zip(c, ops):
            digits = []
            for perm, signs in block:
                digits.append(perm[z % p])
                sign *= signs[z % p]
                z //= p
            word.append(tuple(reversed(digits)) if reverse else tuple(digits))
        yield tuple(word), sign


def add(o, j, step=1):
    return tuple(x + step*(i == j) for i, x in enumerate(o))


def network(p, sizes, code, check, region, rng):
    # 表示 y 处的校验时仍按校验端本身的数位次序书写。
    r = len(sizes)
    src = {(add(o, j), j): i for i, o in enumerate(region) for j in range(r)}
    ys = sorted({y for y, j in src})
    boundary = [(y, j) for y in ys for j in range(r) if (y, j) not in src]
    tiles = [list(table(p, sizes, code, rng, True)) for _ in region]
    checks = []
    for y in ys:
        inside = [j for j in range(r) if (y, j) in src]
        outside = [j for j in range(r) if (y, j) not in src]
        buckets = defaultdict(list)
        for word, sign in table(p, sizes, check, rng, False):
            buckets[tuple(word[j] for j in inside)].append(
                (tuple(word[j] for j in outside), sign))
        checks.append(([(src[y, j], j) for j in inside], buckets))

    # 只剔除已知内部数位不相等的项。保留重复边界解，供唯一性检查。
    solutions = []
    for choices in product(*tiles):
        options = [buckets[tuple(choices[i][0][j] for i, j in inside)]
                   for inside, buckets in checks]
        for selected in product(*options):
            sign = prod(s for _, s in choices)*prod(s for _, s in selected)
            solutions.append((sum((word for word, _ in selected), ()), sign))
    return ys, boundary, solutions


def test(name, p, sizes, code, centers):
    r = len(sizes)
    check = dual(p, sizes, code)
    assert len(code)*len(check) == p**sum(sizes)
    orders = {}
    for order in permutations(range(r)):
        k = free(p, sizes, code, order)
        h = free(p, sizes, check, order[::-1])
        assert all(k[j]+h[j] == sizes[j] for j in range(r))
        for j in range(r):
            # 原码的高 k 位恰好接到对偶的低 k 位。
            assert {sizes[j]-1-i for i in range(h[j], sizes[j])} == set(range(k[j]))
        orders[order] = k, h
    rng = Random(137)
    runs = words = projected = 0
    negatives = 0
    for mask in range(1, 1 << len(centers)):
        region = [o for i, o in enumerate(centers) if (mask >> i) & 1]
        for relabel in [None, rng]:
            ys, boundary, solutions = network(p, sizes, code, check, region, relabel)
            runs += 1
            words += len(solutions)
            negatives += sum(s < 0 for _, s in solutions)
            assert all(abs(s) == 1 for _, s in solutions)
            m = len(region)
            seen = set()
            for order, (k, h) in orders.items():
                incoming = sum(h[j] for y, j in boundary)
                assert incoming == (len(ys)-m)*sum(h)
                assert len(solutions) == p**incoming
                # 在形式格轴上逐分量比对，故任意线性放置（含重合点）均成立。
                for i in range(r):
                    ext = sum(h[j]*y[i] for y, j in boundary)
                    linear = sum(h)*(sum(y[i] for y in ys)-sum(o[i] for o in region))
                    linear -= m*sizes[i]
                    assert ext - linear == m*k[i]

                # 投影相同的次序只枚举一次输入字。
                if h in seen:
                    continue
                seen.add(h)
                take = [(i, sizes[j]-h[j]) for i, (_, j) in enumerate(boundary) if h[j]]
                inputs = {tuple(w[i][start:] for i, start in take) for w, _ in solutions}
                assert len(inputs) == len(solutions)
                projected += len(inputs)
    assert negatives > 0
    print(name, '次序', len(orders), '网络', runs, '完整解', words,
          '负号', negatives, '按不同自由位型核验输入字', projected)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('请保留 Python 断言，勿使用 -O。')
    test('Z/2 × Z/4', 2, (1, 2), [(a % 2, a) for a in range(4)],
         [(i, -i) for i in range(4)])
    patch = [(0, 0, 0), (1, -1, 0), (0, 1, -1), (1, 0, -1)]
    test('Z/4 × Z/4 × Z/2', 2, (2, 2, 1),
         [(a, (a+2*b) % 4, a % 2) for a in range(4) for b in range(2)], patch)
    test('二元三位校验', 2, (1, 1, 1),
         [(a, b, a ^ b) for a, b in product(range(2), repeat=2)], patch)
    test('三元四位线性码', 3, (1, 1, 1, 1),
         [(a, b, (a+b) % 3, (a+2*b) % 3) for a, b in product(range(3), repeat=2)],
         [(0, 0, 0, 0), (1, -1, 0, 0)])
