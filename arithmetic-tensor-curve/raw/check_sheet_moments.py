"""专题合读 05：二次等距、共同不动点和收缩阶数。Python 3.9+，只用标准库。"""
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O to check all assertions.")


def incidence():
    I = range(7)
    rows = [frozenset((i + j) % 7 for j in (0, 1, 5)) for i in I]
    counts = Counter()
    for p in permutations(I):
        mapped = [frozenset(p[j] for j in row) for row in rows]
        if set(mapped) == set(rows):
            q = tuple(rows.index(s) for s in mapped)
            for i, j in product(I, repeat=2):
                assert (j in rows[i]) == (p[j] in rows[q[i]])
            counts[sum(i == p[i] for i in I)] += 1
    assert sum(counts.values()) == 168
    # 14 U = 2 J + sqrt(2) A. Check both coefficients separately.
    A = [[7 * (j in rows[i]) - 3 for j in I] for i in I]
    for M in (A, list(zip(*A))):
        assert all(sum(row) == 0 for row in M)
        for i, j in product(I, repeat=2):
            assert len(rows[i] & rows[j]) == (3 if i == j else 1)
            assert 28 + 2 * sum(x*y for x, y in zip(M[i], M[j])) == 196 * (i == j)
    # Numerator of the cubic trace of U delta, denominator 14^3
    nums = [A[i][0] for i in I]
    c0 = sum(8 + 12*x*x for x in nums)
    c1 = sum(12*x + 2*x**3 for x in nums)
    assert c0 < 14**3 and 2*c1*c1 < (14**3-c0)**2
    print("incidence permutations:", sum(counts.values()), "cubic:", c0, c1, "over", 14**3)


def span(xs):
    S = {0}
    for x in xs:
        S |= {x ^ t for t in S}
    return frozenset(S)


def subgroups(n):
    return sorted({span(xs) for xs in product(range(1 << n), repeat=n)}, key=lambda s: (len(s), sorted(s)))


def marks(G, H, orbits):
    return sum(len(G)//len(K) for K in orbits if H <= K)


def sigma(G, H, orbits, r):
    # Enumerate H-orbits on each G/K directly, then check the ordered tuples independently.
    lengths = []
    for K in orbits:
        quotient = {frozenset(g ^ k for k in K) for g in G}
        while quotient:
            point = quotient.pop()
            orb = {frozenset(h ^ y for y in point) for h in H}
            lengths.append(len(orb))
            quotient.difference_update(orb)
    v = sum(Q(1, a**(r-1)) for a in lengths)
    w = sum(marks(G, span(x), orbits) for x in product(H, repeat=r))
    assert v == Q(w, len(H)**r)
    return v


def compare(n):
    sub = subgroups(n)
    G = sub[-1]
    lines = [K for K in sub if len(K) == 2]
    if n == 2:
        X, Y = [G]+lines, [G]*3+[sub[0]]
        assert [marks(G, G, T) for T in (X,Y)] == [1,3]
        assert all(marks(G, L, T) == 3 for L in lines for T in (X,Y))
        assert [sigma(G, G, T, 2) for T in (X,Y)] == [Q(5,2),Q(13,4)]
    else:
        X, Y = [G]*2+lines, [sub[0]]*2+[K for K in sub if len(K) == 4]
        assert [marks(G, G, T) for T in (X,Y)] == [2,0]
        assert all(marks(G, H, T) == {1:30,2:6,4:2}[len(H)] for H in sub[:-1] for T in (X,Y))
        assert sigma(G,G,X,3) - sigma(G,G,Y,3) == Q(21,32)
    for r in range(1,n+1):
        for T in (X,Y):
            recovered = {}
            for H in sub:
                count = Counter(span(x) for x in product(H, repeat=r))
                rem = sigma(G,H,T,r) * len(H)**r
                rem -= sum(v*recovered[K] for K,v in count.items() if K != H)
                if count[H]:
                    recovered[H] = rem / count[H]
                    assert recovered[H] == marks(G,H,T)
                else:
                    assert not rem
        diff = [H for H in sub if sigma(G,H,X,r) != sigma(G,H,Y,r)]
        assert diff == ([G] if r == n else [])
    print("rank:", n, "subgroups:", len(sub), "first difference:", r,
          "values:", str(sigma(G,G,X,n)), str(sigma(G,G,Y,n)))


if __name__ == "__main__":
    incidence()
    compare(2)
    compare(3)
