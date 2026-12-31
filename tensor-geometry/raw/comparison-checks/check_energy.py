"""六点能量和分组投影的有限核验。Python 3.8+ 标准库，保留断言。"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def six_points(a, b):
    # 元素 (x,y) 表示 x+y/s，s²=r。只用有理数，不近似角度。
    r = a*a + a*b + b*b

    def add(*args):
        return tuple(map(sum, zip(*args)))

    def mul(x, y):
        return x[0]*y[0] + x[1]*y[1]/r, x[0]*y[1] + x[1]*y[0]

    u, v, w, t = (2*a, 2*a*a), (0, 2*a*b), (0, 2*b*b), (2*b, 0)
    # 两个串联公式交叉相乘，得到需求系数 a,b。
    assert mul((2*a, -2*a*a), add(v, w, t)) == mul(v, add(w, t))
    assert mul((2*b, -2*b*b), add(u, v)) == mul(u, v)
    assert add(u, v, w, t) == (2*(a+b), 2*r)
    h = add(u, v)
    assert mul(h, h) == add(mul((4*a, 0), h), mul((a/b, 0), mul(v, v)))

    # 取 X=cos(2θ)，Y=sin(2θ)/√3。c=cos θ，h=sin θ。
    X, Y = (0, (a+2*b)/2), (0, a/2)
    assert add(mul(X, X), mul((3, 0), mul(Y, Y))) == (1, 0)
    c2, h2, root3ch = (Q(1, 2), X[1]/2), (Q(1, 2), -X[1]/2), (0, 3*Y[1]/2)
    # (i,j,k,l) 表示点 (ic+j√3h, k√3c+lh)。
    e = Q(1, 2)
    points = dict(C=(0, 0, 0, 0), D=(2, 0, 0, 0),
                  M=(1, 0, 0, 1), N=(1, 0, 0, -1),
                  A=(e, -e, e, e), B=(e, -e, -e, -e))

    def dist2(edge):
        A, B = edge
        i, j, k, l = [x-y for x, y in zip(points[A], points[B])]
        return add(mul((i*i+3*k*k, 0), c2), mul((3*j*j+l*l, 0), h2),
                   mul((2*(i*j+k*l), 0), root3ch))

    for edge in 'AC AM CM DN BC BN CN DM'.split():
        assert dist2(edge) == (1, 0)
    assert add(mul((a, 0), dist2('AB')), mul((b, 0), dist2('CD'))) == add(u, v, w, t)


def slots():
    J, upper = Q(381, 200), Q(61, 32)
    assert J < upper < Q(31, 16) and upper/2 == Q(61, 64)
    for denom, nums in [(1024, (229, 150, 448, 538)), (256, (56, 39, 112, 134))]:
        q = [Q(j, denom) for j in nums]
        assert sum(q) < Q(4, 3)
        if denom == 1024:
            # Jq 逐项大于 ((1+1/√13)/3,1/√13,3/√13,1)。
            for qi, (x, y) in zip(q, [(Q(1, 3), Q(1, 3)), (0, 1), (0, 3), (1, 0)]):
                assert J*qi > x and 13*(J*qi-x)**2 > y*y
        u, v, w, t = [2*J*qi for qi in q]
        k = w + u*v/(u+v)
        assert (u+v*(w+t)/(v+w+t))/4 >= Q(1, 3) and k*t/(k+t) >= 1
        for d in (2, 4, 8):
            K = 2**(2*d+1)*d
            new_d = denom*K*d
            pieces = [qi*Q(new_d, K*d) for qi in q]
            assert pieces == list(nums)
            assert new_d - (3*K*d//4)*sum(pieces) == K*d//4
    print('槽数  分母 1024、256，d=2,4,8，J₀=381/200，J′/2=61/64')


def gf16(a, b):
    # 模 x^4+x+1 相乘。
    c = 0
    while b:
        if b & 1:
            c ^= a
        a = (a << 1) ^ (19 if a & 8 else 0)
        b >>= 1
    return c


def candidates():
    # 前缀两位 R=4。其余三位按从低到高的次序存储，一个高位和两个低位。
    # 用 GF(16) 元素的最低位作非零线性读数。
    for a, b in product(range(16), repeat=2):
        M = [sum((gf16(i, g) & 1) << j
                 for j, i in enumerate((b, gf16(b, a), gf16(gf16(b, a), a))))
             for g in range(4)]
        for i, j in product(range(1, 4), repeat=2):
            if i != j:
                B = (0, i, j, i ^ j)
                yield tuple(B[g] + 4*(z ^ M[g]) for z in range(8) for g in range(4))


def projection():
    L, R, x, bases = 32, 4, 8, 64
    T = Counter(candidates())
    count = sum(T.values())
    assert count == 6*16**2
    # 每一高位陪集的低位只作一次平移。
    for perm in T:
        assert sorted(perm) == list(range(L))
        for j in range(L):
            for i in (1, 2, 4, 8, 16):
                assert perm[i ^ j] == perm[i] ^ perm[j]
                if i >= 8:
                    assert perm[i] == i
    signs = [[(-1)**bin(k & j).count('1') for j in range(L)] for k in range(L)]
    live = {}
    for t in (1, 2, 4):
        for perm in T:
            live[perm, t] = {k for k in range(1, L)
                             if all(signs[k][perm[j]] == 1 for j in range(t))}
        for k in range(1, L):
            probability = Q(sum(mult for perm, mult in T.items() if k in live[perm, t]), count)
            if k < R:
                assert probability == Q(R//t-1, R-1)
            else:
                assert probability <= Q(1, t) + Q(1, R)

    # 在环上每点出入各四条弧，仅一条可能有正宽度，位移为零。另加每位置 1 位。
    def width(v, j):
        if v == 0:
            return 31 + 4*(j % 2)
        if v == 8:
            return 10 + j % 4
        return int((v*j+j//3+v//4) % 5 < 2)

    rows = [[1+width((v-1) % bases, j)+width(v, j) for j in range(L)] for v in range(bases)]
    energy = sum(y*y for row in rows for y in row)
    n = L*bases
    assert energy <= n*x*x
    # 对这个 R 和度数，截帽后的任何相邻贡献均低于 x。
    means = [Q(sum(row), L) for row in rows]
    size = [max(t for t in (1, 2, 4) if t*min(R*x, max(x, mu)) <= R*x) for mu in means]
    assert set(size) == {1, 2, 4}
    heavy = [i for i, mu in enumerate(means) if mu > R*x]
    assert heavy == [0, 1] and all(size[i] == 1 for i in heavy)
    spectra = [[sum(y*s for y, s in zip(row, sign))**2 for sign in signs] for row in rows]
    average = 0
    chosen = None
    for perm, mult in T.items():
        total = tail = 0
        for row, t, spec in zip(rows, size, spectra):
            sums = [sum(row[perm[i+j]] for j in range(t)) for i in range(0, L, t)]
            # 左侧为 L 倍的离差平方和。右侧使用未归一化的 Fourier 系数。
            value = L*sum(y*y for y in sums)-t*sum(row)**2
            assert value == t*sum(spec[k] for k in live[perm, t])
            total += value
            tail += sum(max(0, y-R*x)**2 for y in sums)
        average += mult*total
        if total <= 2*L*energy:
            assert tail <= 3*energy
            if chosen is None:
                chosen = tail
    assert average <= 2*L*energy*count and chosen is not None
    print('重装  候选', count, '种，去重后', len(T), '种，位置', n, '个，重基', heavy,
          '，首个通过者的超额平方和', chosen)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('请保留断言，勿使用 -O。')
    values = [Q(1, 3), Q(1, 2), Q(1), Q(2), Q(3)]
    for a, b in product(values, repeat=2):
        six_points(a, b)
    print('六点  25 组正有理需求，复核权重、八条单位边和取等值')
    slots()
    projection()
