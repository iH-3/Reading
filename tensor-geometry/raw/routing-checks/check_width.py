"""单一载荷宽度的有限核验。Python 3.9+ 标准库，保留断言。
只验整数与有理数预算，协议常数由证明选择，不从样本推断。
"""
from fractions import Fraction as Q
from itertools import product
from random import Random


def ceil_div(a, b):
    return (a + b - 1)//b


def ceil_root(n, q):
    """最小正整数 a 使 a^q >= n。"""
    lo, hi = 0, 1 << ceil_div(n.bit_length(), q)
    while hi - lo > 1:
        m = (lo + hi)//2
        if m**q < n:
            lo = m
        else:
            hi = m
    return hi


def width(g, q):
    # κ = 1/q，b(g) = ceil(g^(1+κ))。
    return ceil_root(g**(q+1), q)


def log_ceil(x):
    return (x-1).bit_length()


def gap_test(g, j):
    # n=2^g，s >= 2^(g-j)，D_j=2^(j-C log²(2j))。
    # 用子指数的下界和父指数的上界核验 sD_j/(2j) >= 4D_g。
    C = 4
    assert j < g and g <= j*j
    loss = C*(1 + log_ceil(j))**2
    saved = C*g.bit_length()**2 - loss
    assert saved >= 3 + log_ceil(j)
    assert j - loss >= 2*log_ceil(j) + 8


def check_width():
    count = 0
    for q, m, scale in product((2, 3, 4, 5), (1, 2), (1, 2)):
        k = Q(1, q)
        p, d, C0 = 1 + k/2, Q(1, 40*q), 16
        assert 1 + d*(C0+2) < (1+k)*(1-d)
        W = 24*q*m
        # t=2^-W，T=t^p，N=18(1/t-1)+1。这里的 N 指原文阶段数。
        assert (W*p).denominator == 1
        t = Q(1, 1 << W)
        T = Q(1, 1 << int(W*p))
        N = 18*((1 << W)-1)+1
        assert N*T < 18*Q(1, 1 << (W//(2*q)))
        # 用指数描述尺寸，绝不创建 2^g 个对象。
        height = 160*q*scale
        g = 1 << height
        w = width(g, q)
        for drift in (-19, 0, 7):
            j = (g >> W) + drift
            child = width(j, q)
            assert (Q(child, w))**q >= (t**(q+1))/(2**q)
            assert Q(child, w) <= T
            gap_test(g, j)
            count += 1
        # 延迟核验，包和排序的整数位数。
        z = int(height*d)
        assert z == height*d
        l = 1 << (height-z)
        pack = 1 << (z*(C0+2))
        assert g*pack <= width(l, q)
        assert (1+g//l)**C0 <= pack
        assert ceil_div(g, l)*width(l, q) <= w
        # (g/l)·b(l)/b(g) <= 2g^(-dκ)，交叉乘后升 q 次方。
        assert ((g//l)*width(l, q))**q * (1 << z) <= (2*w)**q
        gap_test(g, l)
    return count


def check_slots():
    # 以一份预算 V=ρU，B=V/w'（按子槽计）为单位。
    # 每组切成至多 K/2 个有效传输的批次，再把所有非空批压到固定模块。
    rng = Random(20270101)
    count = 0
    for q, j, groups in product((2, 3, 4), (2, 4, 6), (1, 3, 11, 17)):
        K = 1 << j
        g = 32*j
        w, child = width(g, q), width(j, q)
        fee = Q(1, 8)
        assert Q(child, w) <= fee
        for mode in range(4):
            sizes = [[] for _ in range(groups)]
            for i, batch in enumerate(sizes):
                for _ in range(rng.randrange(3*K+1)):
                    if mode == 0:
                        a = 0
                    elif mode == 1:
                        a = child
                    elif mode == 2:
                        a = 1
                    else:
                        a = rng.randrange(5*child+1)
                    if a:
                        batch.append(a)
            chunks = [sum(ceil_div(a, child) for a in ls) for ls in sizes]
            charged = sum(a+fee*w for ls in sizes for a in ls)
            assert sum(chunks)*child <= charged
            # 取整和未满批的合计余量由群数乘 K 控制。
            V = max(groups*K*child, Q(charged, 2))
            B = V/child if isinstance(V, Q) else Q(V, child)
            enabled = sum(ceil_div(u, K//2) for u in chunks)
            installed = ceil_div(10*B.numerator, B.denominator*K)
            assert enabled*K <= 2*sum(chunks)+groups*K <= 5*B
            assert 2*enabled <= installed
            assert 10*V <= installed*K*child <= 11*V
            count += 1
    return count


if __name__ == '__main__':
    print('单宽递归的子地址与宽度', check_width(), '组，延迟核验和两类间隙通过')
    print('填充、半满批与固定物理槽', check_slots(), '组，含空组、单比特、整宽和混合宽度')
