"""有限例检查（Python 3.9+）。每个位置的向量分量可不同，均用精确整数计算。"""
from collections import Counter
from itertools import product
from math import comb

# 每个位置有五种形式选项。第一轮的差位置不会在第二轮重新替换。
LETTERS = "ABVBV"
SIGNS = (1, -1, 1, 1, -1)


def coefficients(t, k):
    words = Counter()
    paths = 0
    for choices in product(range(5), repeat=t):
        if sum(j < 2 for j in choices) > k or sum(j > 2 for j in choices) > k:
            continue
        word = ''.join(LETTERS[j] for j in choices)
        sign = (-1)**sum(SIGNS[j] < 0 for j in choices)
        words[word] += sign
        paths += 1
    counts = sum(comb(t, i)*comb(t-i, j)*2**(i+j)
                 for i in range(k+1) for j in range(min(k, t-i)+1))
    assert paths == counts <= 5**t
    nonzero = {w: v for w, v in words.items() if v}
    assert sum(abs(v) for v in nonzero.values()) <= paths
    assert all(w.count("V") >= t-2*k for w in nonzero)
    assert len(nonzero) <= sum(comb(t, i)*2**i for i in range(min(t, 2*k)+1))
    return nonzero


def transition(row, k):
    # 独立地按位置构造 (V+u(B-V)+z(A-B)) 的有序乘积。
    # 所有分量都可单独以这个多项式检验。
    poly = {(0, 0): 1}
    for a, b, v in row:
        out = Counter()
        for (i, j), c in poly.items():
            out[i, j] += c*v
            out[i+1, j] += c*(a-b)
            out[i, j+1] += c*(b-v)
        poly = out
    first = sum(c for (i, j), c in poly.items() if i <= k)
    second = sum(c for (i, j), c in poly.items() if i <= k and j <= k)
    return sum(poly.values()), first, second


def evaluate(row, words):
    total = 0
    for w, c in words.items():
        for triple, letter in zip(row, w):
            c *= triple["ABV".index(letter)]
        total += c
    return total


def run():
    tests = 0
    for t in range(1, 8):
        for k in range(t+1):
            words = coefficients(t, k)
            for shift in range(6):
                # 各行的首差整除 2^7，新差整除 3^4。两处小量并不相同。
                row = []
                for i in range(t):
                    b = (i*3+shift) % 11-6
                    row.append((b+128*(-1)**i, b, b-81*(-1)**(i+shift)))
                full, first, second = transition(row, k)
                assert full == evaluate(row, {'A'*t: 1})
                assert second == evaluate(row, words)
                assert (full-first) % (128**(k+1)) == 0
                assert (first-second) % (81**(k+1)) == 0
                tests += 1
    # 反例。若把旧差 A-B 内的 B 也改为 V，在一次项上已经改变了展开。
    assert transition([(7, 5, 2)], 1)[-1] == 7
    assert (7-2)+2+(5-2) != 7
    print("D01  双重截断，35 组形式展开，", tests, "个带符号数值例，旧差误替换反例通过")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请保留断言，不要使用 -O。")
    run()
