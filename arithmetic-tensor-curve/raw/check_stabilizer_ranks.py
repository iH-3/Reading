"""Exact checks for 专题合读 07. Run python3 check_stabilizer_ranks.py.

Only the integer partitions in the specified ranges are enumerated. General
identifiability, sharp fixed probe count, and adaptive bounds are proved in TeX.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import accumulate, product
from math import isqrt


def partitions(n, lo=1):
    if not n:
        yield ()
    for x in range(lo, n+1):
        if x == n or 2*x <= n:
            for tail in partitions(n-x, x):
                yield (x,) + tail


def oracle(lam):
    """Table b_0,...,b_a obtained from the column lengths."""
    a = sum(lam)
    counts = [0]*(a+1)
    for x in lam:
        counts[x] += 1
    cols = list(accumulate(counts[:0:-1]))[::-1]
    return tuple(accumulate([0]+cols))


def recover(a, read, adaptive):
    if a < 2:
        return (1,)*a
    old = 0
    lengths = []
    limit = isqrt(4*a-1)+1
    for j in range(1, a//2+1):
        b = read(j)
        count = b-old
        if j > 1:
            lengths.extend([j-1]*(prev-count))
        prev, old = count, b
        if j == a//2:
            excess = a-b
            if excess:
                return tuple(lengths+[j]*(count-1)+[j+excess])
            return tuple(lengths+[j]*count)
        if adaptive and j+2*count <= limit+2:
            break
    # sum and size of this group of lengths >= j; 'offset' counts
    # the total length of shorter parts; 'above' counts longer parts.
    def split(n, total, offset, above):
        if n == 0:
            assert total == 0
            return []
        if n == 1:
            return [total]
        t = total//n
        low, high = (read(k)-offset-k*above for k in (t,t+1))
        right = high-low
        if not right:
            return [t]*n
        left_sum = low-right*t
        assert 0 < right < n
        return (split(n-right, left_sum, offset, above+right)
                + split(right, total-left_sum, offset+left_sum, above))
    return tuple(lengths+split(count, a-sum(lengths), sum(lengths), 0))


def decision_depth(a):
    # A read at j>floor(a/2) can still be useful in an adaptive tree.
    # Include all j=1,...,a-1. Larger j give the known value a.
    answers = tuple(oracle(x) for x in partitions(a))

    @lru_cache(None)
    def value(rows):
        if len(rows) <= 1:
            return 0
        best = a
        for j in range(1, a):
            buckets = defaultdict(list)
            for row in rows:
                buckets[answers[row][j]].append(row)
            if len(buckets) > 1:
                best = min(best, 1+max(value(tuple(b)) for b in buckets.values()))
        return best

    return value(tuple(range(len(answers))))


def test_partitions():
    cases = witnesses = 0
    for a in range(1, 41):
        for j in range(1, a//2+1):
            rest = (1,)*(a-2*j)
            x = oracle(rest+(j+1, j-1))  # a zero part does not affect any column
            y = oracle(rest+(j, j))
            assert [i for i in range(a+1) if x[i] != y[i]] == [j]
            witnesses += 1
        for lam in partitions(a):
            b = oracle(lam)
            assert recover(a, lambda j: b[j], False) == lam
            used = set()

            def read(j):
                if 0 < j < a:
                    used.add(j)
                return b[min(j, a)]
            assert recover(a, read, True) == lam
            assert len(used) <= isqrt(4*a-1)+1
            cases += 1
    print("Partitions:", cases, "single-level witnesses:", witnesses)
    depths = [decision_depth(a) for a in range(1, 24)]
    assert depths[5] == 2 and depths[15] == 5
    print("Minimax, exponents 1..23:", depths)


def test_groups():
    # Normal forms r^a s^b for D8 or Q8; s^2 = r^shift.
    for shift in (0, 2):
        group = list(product(range(4), range(2)))

        def mul(x, y):
            a, b = x
            c, d = y
            return ((a+(-1)**b*c+shift*b*d) % 4, b ^ d)

        def power(x, d):
            v = (0, 0)
            for _ in range(d):
                v = mul(v, x)
            return v

        def cls(x):
            return frozenset(y for y in group if any(
                mul(g, x) == mul(y, g) for g in group))

        classes = {cls(x) for x in group}
        assert sorted(map(len, classes)) == [1, 1, 2, 2, 2]
        ranks = [len({cls(power(x, d)) for x in group}) for d in range(1, 5)]
        assert ranks == [5, 2, 5, 1]
        killed = sum(power(next(iter(c)), 2) == (0, 0) for c in classes)
        assert killed == (4 if shift == 0 else 2)
        if not shift:
            for h, rank in [([x for x in group if x[1] == 0], 2),
                            ([x for x in group if x[0] % 2 == 0], 1)]:
                assert len(h) == 4
                assert len({power(x, 2) for x in h}) == rank
                assert sum(power(x, 2) == (0, 0) for x in h) == 4//rank
    # Nonconstant C5, Frobenius multiplier 2 or 3, all residues e,d modulo 20.
    for e, d in product(range(1, 21), repeat=2):
        for f in (2, 3):
            m = pow(f, e, 5)
            projected = (1 if pow(m, d, 5) == 1 else 0)
            norm = sum(pow(m, i, 5) for i in range(d)) % 5
            assert (projected*norm) % 5 == (d % 5 if e % 4 == 0 else 0)
    print("Square, quaternion and twisted C5 checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Do not run with -O")
    from math import gcd, prod
    assert [prod(n // gcd(n, d) for n in (16, 4, 9, 9))
            for d in (6, 36, 8)] == [144, 4, 162]
    test_groups()
    test_partitions()
