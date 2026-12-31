"""第 9–10、14 页的小规模精确核验。Python 3 标准库。"""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, lcm
from functools import lru_cache


def powers(points, b):
    return [sum(t, ()) for t in product(points, repeat=b)]


def check_projection(name, sizes, C, b):
    # 按循环坐标直接求所有平凡于码的字符。对所有副本只求一次迹。
    e = lcm(*sizes)
    units = [l for l in range(e) if gcd(e, l) == 1]
    d = len(units)
    sizes = sizes * b
    words = list(product(*(range(n) for n in sizes)))
    code = powers(C, b)
    support = set(code)
    zero = (0,) * len(sizes)
    assert zero in support

    def phase(z, u):
        return sum(x*y*(e//s) for x, y, s in zip(z, u, sizes)) % e

    dual = [u for u in words if all(phase(z, u)==0 for z in code)]
    assert len(support) * len(dual) == len(words)

    @lru_cache(None)
    def trace(k):
        # 直接逐根计算，指数 3、4、6 对应 2cos(2πl/e) 的整值。
        cos2 = {3: (2, -1, -1), 4: (2, 0, -2, 0),
                6: (2, 1, -1, -2, -1, 1)}[e]
        r = sum(cos2[(k*l) % e] for l in units)
        assert r % 2 == 0 and abs(r) <= 2*d
        return r//2

    # 按矩阵行核验：对偶平均是支撑投影，平移把留下的行化为一致分布。
    for z in words:
        row_scale = sum(trace(phase(z, u)) for u in dual)
        assert row_scale == (len(dual)*d if z in support else 0)
        if row_scale:
            shifted = {tuple((x+y) % s for x,y,s in zip(z,c,sizes)) for c in code}
            assert shifted == support
    print(name, '联合副本', b, '总行数', len(words), '码字', len(support), '迹上界', d)


def check_constant():
    # 同时核对菱形四顶点、前缀投影大小及式 (8) 代入时的有理常数。
    C = [(a,b,(a+b)%3,(a+2*b)%3) for a,b in product(range(3), repeat=2)]
    square = list(product((F(-1,2), F(1,2)), repeat=2))
    sums = set()
    for i, j in combinations(range(4),2):
        assert len({(w[i],w[j]) for w in C}) == 9
        sums.add(tuple(x+y for x,y in zip(square[i],square[j])))
    assert sums == {(0,0),(1,0),(-1,0),(0,1),(0,-1)}
    x = F(7,5)
    assert x < F(3,2) and 2-F(3,4)/F(5,4) == x
    upper = x**3*(2-x)/F(3,4)
    lower = 1/upper - F(1,4)
    assert upper == F(1372,625) and lower == F(141,686)
    assert F(1,lower)**200 < 2**457
    print('三元四位码', '常数计算', upper, lower, '亏损 < 4.57')
    return C


def check_supply():
    # 有限条射线生成的锥，其中至少一项要求的等式距离永远为零。
    # 因齐次性，只需在生成每条射线的向量上检验。
    rays = [(1,0,1),(0,1,2),(0,0,0)]
    b = [F(1),F(3,2),F(1,3)]
    I = [0,1]
    tau = F(1)
    rho = tau/(16*len(b))
    c = [rho*(1+ceil(x/rho)) for x in b]
    q = ceil(4*(max(b)+2*rho)/tau)
    B = sum(c[i] for i in I)-tau/2
    n = [floor(q*B/x) for x in c]
    for r in rays:
        assert q*sum(r[i] for i in I) <= max(t*x for t,x in zip(n,r))
    assert max(t*x for t,x in zip(n,b)) <= q*(sum(b[i] for i in I)-3*tau/8)
    print('供给判据', '需求倍数', q, '单项备选', n)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('请保留 Python 断言，勿使用 -O。')
    C = check_constant()
    for b in [1, 2]:
        check_projection('三元四位码', (3,)*4, C, b)
        check_projection('二元与四元', (2,4), [(i%2,i) for i in range(4)], b)
        check_projection('混合素数', (2,3,6), [(i%2,i%3,i) for i in range(6)], b)
    check_supply()
