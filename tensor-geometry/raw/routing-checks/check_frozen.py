"""半量合并、标记链和双向读数。仅用 Python 3.9+ 标准库，保留断言。"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil


def prices():
    # 每种需求逐坐标计，整体再除以 n。a 是盒上界，M 是铰链位置。
    ncase = 0
    for t in (Q(1, 2), Q(1, 4)):
        T, N, M = t**2, 18*(1/t - 1)+1, 2
        c = T / (2*N**2 + 4*N*(M+1)**2)
        for a, b in ((N, Q(0)), (M+1, T/N)):
            def v(x):
                return max(Q(0), x-M)

            def f(x):
                return c*x*x + b*v(x)**2

            def price(s, z):
                p = z/(2*s)
                x = p/c if p <= M*c else (p+b*M)/(c+b)
                x = min(a, x)
                return x, z*x-s*f(x)

            def gap(s, z, y):
                x, F = price(s, z)
                residual = z-2*s*(c*x+b*v(x))
                rem = c*(y-x)**2 + b*(v(y)-v(x))**2
                gap0 = F - z*y + s*f(y)
                assert residual*(x-y) >= 0
                assert gap0 == residual*(x-y)+s*(rem+2*b*v(x)*max(0, M-y))
                return gap0

            half = Q(1, 2)
            # 拐点、上面、下界、奇数位，及修复后不同的需求。
            zgrid = [Q(0), c, 2*c*M, 2*c*(M+1), 2*(c*a+b*v(a)), Q(1)]
            for w in (7, 2**17):
                vals = {Q(round(z*w), w) for z in zgrid} | {Q(j, w) for j in (1, 2, 3, w-1)}
                for z, repaired in product(vals, repeat=2):
                    x, F = price(Q(1), z)
                    z0 = Q((z*w)//2, w)
                    x0, F0 = price(half, z0)
                    y, val = price(half, z-z0)
                    assert abs(x0-x) <= 1/(2*c*w)
                    assert 0 <= F0+val-F <= (z0-z/2)**2/c
                    x1, F1 = price(half, repaired)
                    y, merged = price(Q(1), z0+repaired)
                    assert F0+F1-merged == gap(half, z0, y)+gap(half, repaired, y)
                    assert F0+F1-merged >= (c*(x0-x1)**2+b*(v(x0)-v(x1))**2)/4
                    d = repaired-z
                    assert price(Q(1), repaired)[1]-F <= d*x+d*d/(4*c)
                    ncase += 1
    print('库存分半、合并缺口和单步增量', ncase, '组')


def chains(graph, H):
    left = set(range(len(graph)))
    stack, done, taken = [], set(), []
    while left or stack:
        options = left if not stack else left & graph[stack[-1]]
        if options:
            v = min(options)
            left.remove(v)
            stack.append(v)
            if len(stack) == H:
                taken.append(stack)
                stack = []
        else:
            done.add(stack.pop())
        assert all(not (graph[i] & left) for i in done)
    used = set(done)
    for path in taken:
        assert all(v in graph[u] for u, v in zip(path, path[1:]))
        assert not used.intersection(path) and len(set(path)) == H
        used.update(path)
    assert used == set(range(len(graph)))
    return len(done)


def check_graphs():
    n = 4
    edges = [(i, j) for i in range(n) for j in range(n) if i != j]
    for mask in range(2**len(edges)):
        graph = [set() for _ in range(n)]
        for e, (i, j) in enumerate(edges):
            if mask >> e & 1:
                graph[i].add(j)
        # 对任意 a 个输出，未被打到的输入少于 a 个。空图取 a=n+1。
        a = next(k for k in range(1, n+2)
                 if all(n-len(set.union(*S)) < k for S in combinations(graph, k)))
        for H in (2, 3, 4):
            assert chains(graph, H) < 2*a+H
    # 再按显式满足采样条件的较大图核对非平凡上界。
    for n in (12, 29, 61):
        graph = [set(range(n)) - {i, (i+1) % n} for i in range(n)]
        for H in (2, 3, 5):
            assert chains(graph, H) < 2*3+H
    print('有向深搜', 2**len(edges), '个四点图，另验三组稠密图')


def check_signed():
    # 压缩记录两种砖的重数。原投影均为 T，新投影为 T 或 −1。
    for j in range(2, 12):
        t = Q(1, 2**j)
        T, N = t*t, 18*(1/t-1)+1
        H = ceil(128*N/(T*T))
        m = round(H*T/(1+T))
        assert abs((H-m)*T-m) <= 1
        one_side = m*T*T
        both = m*(1+T*T)
        assert one_side < H*T*T/8 <= both
        assert 4*T <= T*(H*T*T/8)/(4*N)
        # 只知道正读数的平方差，不能直接套双向估计。
        if j >= 3:
            assert T*one_side/(4*N) < T
    print('正负读数', 10, '组，正侧单独估计的反例通过')


if __name__ == '__main__':
    prices()
    check_graphs()
    check_signed()
