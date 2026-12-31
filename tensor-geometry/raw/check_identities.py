"""Python 3.8+ 标准库。四组有限核验，范围见输出，不替代一般证明。"""
from fractions import Fraction as Q
from itertools import product
from math import comb


def top_minors(matrix):
    """2 阶方阵的秩及该秩的全部子式，空子式为 1。"""
    a, b, c, d = matrix
    det = a*d - b*c
    if det:
        return 2, [det]
    return (1, matrix) if any(matrix) else (0, [Q(1)])


def check_volume():
    # 四个整数矩阵分别乘 0、1/2、1/3、1、-1、6。记录两素数处的赋值。
    identity = (1, 0, 0, 1)
    templates = [(1, 1, 1, 1), (1, -1, -1, 1), (0, 1, 0, 0), identity]
    scales = [(0, 0, 0), (1, -1, 0), (1, 0, -1),
              (1, 0, 0), (-1, 0, 0), (1, 1, 1)]
    ranks = set()
    for factors in product(scales, repeat=4):
        layers = [[sign * Q(2)**a * Q(3)**b * x for x in mat]
                  for (sign, a, b), mat in zip(factors, templates)]
        costs = [top_minors(mat)[0] for mat in layers]
        B = list(map(sum, zip(*layers)))
        s, minors = top_minors(B)
        ranks.add(s)
        volume2 = 4**(2-s) * sum(m*m for m in minors)
        for t2, t3 in product(range(-1, 2), repeat=2):
            divisor = Q(1)
            for p, t, idx in [(2, t2, 1), (3, t3, 2)]:
                loss = sum(r * max(0, t-f[idx]) for r, f in zip(costs, factors))
                divisor *= Q(p)**(s*t-loss)
            assert all((m/divisor).denominator == 1 for m in minors)
            assert 4**(2-s) * divisor**2 <= volume2

        # e = ε²。先移走 (1+√e)^4 的有理部分，再对正部平方。
        e = sum((x-y)**2 for x, y in zip(B, identity)) / 2
        assert 2-s <= 2*e
        assert max(0, volume2 - (1+6*e+e*e))**2 <= 16*e*(1+e)**2
    assert ranks == {0, 1, 2}
    print('A01  2 阶四层，6^4 组系数，素数 2、3 的阈值各取 -1、0、1')


def check_newton():
    # 逐次相乘构造 F(t) = D^d ∏[Z_i + (t-1) A_i]，A_i 的分母整除 D^h。
    # 只要求 F(1+u) 的前 r 项在 D^3 Z 中。高阶可以不是整数。
    for D, h, length in product((2, 6), range(3), range(1, 13)):
        for r in range(1, length+2):
            c = [Q(D**(3+h*(r-1)))]
            for i in range(length):
                a, z = Q(2*i+1, D**h), (-1)**i * (i+1)
                c = [(z-a)*x + a*y for x, y in zip(c+[0], [0]+c)]
            low = [sum(comb(j, k)*c[j] for j in range(k, len(c))) for k in range(r)]
            assert all(x % D**3 == 0 for x in low)
            tail = (-1)**r * sum(comb(j-1, r-1)*c[j] for j in range(r, len(c)))
            assert c[0]-tail == sum((-1)**k*x for k, x in enumerate(low))
            assert (c[0]-tail) % D**3 == 0
    print('Newton  D=2,6，h=0..2，长度 l=1..12，r=1..l+1，模 D^3')


def check_triangle():
    for n in range(1, 21):
        h = n-1
        projections = [set(), set(), set()]
        count = 0
        for i, j, k in product(range(n), repeat=3):
            pairs = [(i, j), (j, k), (k, i)]
            weights = [x*(x+2*y-2*h) for x, y in pairs]
            weights[0] += h*h
            assert sum(weights) == (i+j+k-h)**2
            if sum(weights) == 0:
                count += 1
                for seen, pair in zip(projections, pairs):
                    assert pair not in seen
                    seen.add(pair)
        assert count == n*(n+1)//2
    print('E  n=1..20，穷举所有三元组，核对总权、零集大小、三种投影单射')


def check_exterior():
    # 两个相同非零列，距离 1，评分 (ln q, 0)。指数化后只需整数运算。
    for n, q in product(range(1, 129), (1, 2)):
        sectors = [comb(n, k)*q**k for k in range(n+1)]
        peak = max(sectors)
        assert peak == sectors[(n+1)*q//(1+q)]
        assert peak <= sum(sectors) == (1+q)**n <= (n+1)*peak
        if q == 1 and n % 2 == 0:
            m = n//2
            assert peak == comb(2*m, m)
            assert (3*m+1)*peak**2 <= 16**m <= 4*m*peak**2
    print('X02  n=1..128，评分差 0、ln 2，含偶数长度中心二项式的双边界')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('请保留 Python 断言，勿使用 -O。')
    check_volume()
    check_newton()
    check_triangle()
    check_exterior()
