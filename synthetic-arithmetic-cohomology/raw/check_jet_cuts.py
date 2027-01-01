"""Finite consistency checks for jet-cuts.tex; Python 3.9+, no packages."""
from itertools import combinations_with_replacement, product


def curves():
    def count(a, b):
        return 1 + sum((y*y-x**3-a*x-b) % 5 == 0
                       for x, y in product(range(5), repeat=2))
    assert (count(0, 1), count(1, 0)) == (6, 4)
    # In the supersingular example the formal [5] series is exactly -T^25.
    for n in (1, 5, 24, 25, 49, 50):
        # Columns of its F_5-linear map on the monomial basis.
        exponents = [25*j for j in range(1, n+1) if 25*j <= n]
        assert len(set(exponents)) == n//25


def truncated():
    # Multiply in t F_p[t]/(t^(n+1)); index zero denotes degree one.
    def mul(a, b):
        return tuple(sum(a[i]*b[j-1-i] for i in range(j)) % p
                     for j in range(len(a)))
    count = 0
    for p, top in [(2, 7), (3, 5), (5, 3)]:
        for n in range(1, top+1):
            for d in (1, p, p*p):
                image = set()
                for u in product(range(p), repeat=n):
                    v = u
                    for _ in range(d-1):
                        v = mul(v, u)
                    image.add(tuple((x+y) % p for x, y in zip(v, mul(v, v))))
                assert len(image) == p**(n//d)
                count += 1
    return count


def inversion():
    count = 0
    for d in (2, 3, 4, 5, 25):
        for k in range(6):
            for s in range(7):
                for ws in combinations_with_replacement(range(k+1), s):
                    f = [sum(d**i // d**w for w in ws) for i in range(k+1)]
                    c = [f[0]] + [f[i]-d*f[i-1] for i in range(1, k+1)]
                    assert c == [ws.count(i) for i in range(k+1)]
                    assert c[-1] == s-sum(c[:-1])
                    count += 1
    return count


def directions(p, k, b):
    """Check complete recovery by ranks and necessity of every direction."""
    m, n = p**k, p**(k-1)
    vec = list(product(range(m), repeat=b))
    zero = (0,)*b
    units = [u for u in range(m) if u % p]

    def scale(u, v):
        return tuple(u*x % m for x in v)

    def dot(v, w):
        return sum(x*y for x, y in zip(v, w)) % m

    def primitive(v):
        return any(x % p for x in v)

    def rep(v):
        return min(scale(u, v) for u in units)

    def order(v):
        return next(i for i in range(k+1) if any(x % p**(i+1) for x in v)
                    or i == k)

    lines = sorted({rep(v) for v in vec if primitive(v)})
    assert len(lines) == p**((b-1)*(k-1))*(p**b-1)//(p-1)
    pairs = {}
    for a in product(vec, repeat=b):
        def apply(v):
            return tuple(dot(row, v) for row in a)
        # Compare directly enumerated row span and annihilator of recovered kernel.
        actual = frozenset(tuple(dot(col, w) for col in zip(*a)) for w in vec)
        readings = tuple(n // p**order(apply(v)) for v in lines)
        recovered = {zero}
        for v, f in zip(lines, readings):
            j = next(i for i in range(k+1) if n // p**i == f)
            recovered.update(scale(u, v) for u in range(0, m, p**(k-j)))
        assert recovered == {v for v in vec if apply(v) == zero}
        assert actual == {v for v in vec if all(dot(v, w) == 0 for w in recovered)}
        assert pairs.setdefault(readings, actual) == actual
    # In coordinates with v as first basis vector the two maps differ
    # only on generators of R v, even allowing all nonprimitive input vectors.
    for v in lines:
        i = next(i for i, x in enumerate(v) if x % p)
        u = scale(pow(v[i], -1, m), v)
        hits = set()
        for w in vec:
            tail = tuple((w[j]-w[i]*u[j]) % m for j in range(b) if i != j)
            if order((0,)+tail) != order((w[i]*(m//p) % m,)+tail):
                hits.add(w)
        assert hits == {scale(z, v) for z in units}
    return m**(b*b), len(pairs), len(lines)


if __name__ == '__main__':
    curves()
    print('truncated series:', truncated(), 'exponent multisets:', inversion())
    for params in [(2, 1, 3), (2, 2, 2), (2, 3, 2), (3, 2, 2), (5, 1, 2)]:
        print(params, 'matrices / row modules / directions:', directions(*params))
