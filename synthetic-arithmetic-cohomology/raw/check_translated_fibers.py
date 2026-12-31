"""Exact small cases for translated-fibers.tex, Python 3, no dependencies."""
from itertools import product
from functools import lru_cache

# Gaussian integer a+bi = (a,b). Points of E[D] represented by numerator pairs / D.
ONE = (1, 0)
ZERO = (0, 0)
PI = (1, 1)


def norm(x):
    return x[0]**2+x[1]**2


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c)


def rem(x, m):
    return tuple(y % m for y in x)


def divisible(x, a):
    return rem(mul(x, (a[0], -a[1])), norm(a)) == ZERO


@lru_cache(None)
def points(m):
    return tuple(product(range(m), repeat=2))


@lru_cache(None)
def torsion(a):
    # z/a = z*conj(a) / norm(a); the denominator annihilates every such point.
    m = norm(a)
    out = frozenset(rem(mul(z, (a[0], -a[1])), m) for z in points(m))
    assert len(out) == m
    return out


def image(d, g):
    return {rem(mul(d, z), norm(g)) for z in torsion(g)}


def check_levels():
    # primes up to norm 20, one per associate class
    primes = (PI, (2, 1), (2, -1), (3, 0), (3, 2), (3, -2), (4, 1), (4, -1))
    small = [(a, b) for a in range(1, 5) for b in range(5) if a*a+b*b <= 20]
    total = 0
    for beta, d, q in product(small, repeat=3):
        gamma = mul(beta, q)
        if norm(gamma) > 80:
            continue
        actual = image(d, gamma)
        targets = {mul((norm(q), 0), x) for x in torsion(beta)}
        supported = ONE
        for p in primes:
            if divisible(beta, p):
                power = p
                while divisible(d, power):
                    supported = mul(supported, p)
                    power = mul(power, p)
        success = targets <= actual
        assert success == divisible(gamma, mul(beta, supported))
        assert (success and divisible(gamma, d)) == divisible(gamma, mul(beta, d))
        assert len(actual) == len(image(d, q))*len(targets & actual)
        total += 1
    print("Gaussian scalar cases:", total)


def summ(x, y, m):
    return ((x[0]+y[0]) % m, (x[1]+y[1]) % m)


def check_equations():
    # Enumerate all scalar row tests on D, and all columns of the augmented graph.
    for strides, expected in [((1, 4), (256, 128, 1)), ((2, 2), (256, 64, 2))]:
        D = {(rem(mul((strides[0], 0), u), 4), rem(mul((strides[1], 0), v), 4))
             for u, v in product(points(4), repeat=2)}
        sizes = [len({(x, rem(mul(z, u), 4), rem(mul(z, v), 4))
                      for x in points(4) for u, v in D}) for z in [ONE, PI]]
        # D is nonzero, and the two coordinate tests together always suffice.
        single = any(all(summ(mul(a, u), mul(b, v), 4) != ZERO
                         for u, v in D if (u, v) != (ZERO, ZERO))
                     for a, b in product(points(4), repeat=2))
        assert (*sizes, 1 if single else 2) == expected
        print("augmented ranks and minimum tests:", expected)

    for m, expected in [(2, 16), (4, 4)]:
        J = {rem(mul((2, 0), x), m) for x in points(m)}
        D = [mul((m//2, 0), x) for x in points(2)]
        aug = {(summ(y, u, m), v) for y in J for u, v in product(D, repeat=2)}
        assert len(aug) == expected*len(J)
        print("level", m, "ratio", expected)


if __name__ == "__main__":
    check_levels()
    check_equations()
