"""Verify the small models in 专题合读 06. Python 3.10+, no dependencies.

Explicit subgroup lattices, cosets and integer numerators only. The general
bounds and local field constructions are proved in the note, not by search.
"""
from fractions import Fraction
from itertools import permutations, product
from math import prod


def group(p, n, flip=False):
    """Additive F_p^n, or its extension by inversion. Identity has index 0."""
    elements = list(product(range(p), repeat=n))
    if flip:
        elements = [v + (s,) for s in (0, 1) for v in elements]

    def mul(v, w):
        sign = -1 if flip and v[-1] else 1
        z = tuple((v[i] + sign*w[i]) % p for i in range(n))
        return z + (v[-1] ^ w[-1],) if flip else z

    return table(elements, mul)


def table(elts, mul):
    idx = {x: i for i, x in enumerate(elts)}
    return [[idx[mul(x, y)] for y in elts] for x in elts]


def subgroups(t):
    """Adjoin one element at a time. A finite submonoid is a subgroup."""
    todo = [(frozenset([0]), ())]
    seen = {todo[0][0]}
    for h, gens in todo:
        skip = set(h)
        for x in range(len(t)):
            if x in skip:
                continue
            skip.update(t[x][z] for z in h)
            gs = gens + (x,)
            known = set(h)
            queue = list(h)
            for z in queue:
                for g in gs:
                    y = t[z][g]
                    if y not in known:
                        known.add(y)
                        queue.append(y)
            k = frozenset(known)
            if k not in seen:
                seen.add(k)
                todo.append((k, gs))
    return sorted(seen, key=lambda h: (len(h), sorted(h)))


def verify_lattice(t, subs, r):
    """At every soluble subgroup H and every minimal normal N in H,
    test the two recursions using interval inversion (no chief series chosen).
    """
    checks = 0
    for h in subs[1:]:
        lattice = [k for k in subs if k <= h]
        mu = {h: 1}
        for k in reversed(lattice[:-1]):
            mu[k] = -sum(mu[j] for j in mu if k < j)
        score = sum(map(abs, mu.values()))
        normal = []
        for k in lattice[1:]:
            if (not any(n <= k for n in normal)
                    and all({t[x][u] for u in k} == {t[u][x] for u in k}
                            for x in h)):
                normal.append(k)
        assert normal
        for n in normal:
            assert all(t[u][v] == t[v][u] for u in n for v in n)
            a = len(n)
            cs = [k for k in lattice if len(k)*a == len(h) and len(k & n) == 1]
            for k in lattice:
                if not n <= k:
                    kn = frozenset(t[x][y] for x in k for y in n)
                    assert mu[k] == -sum(k <= c for c in cs)*mu[kn]
            assert score == (1+len(cs))*sum(abs(mu[k]) for k in mu if n <= k)
            for i in range(r+2):
                top = sum(m*len(k)**i for k, m in mu.items())
                quotient = sum(m*(len(k)//a)**i for k, m in mu.items() if n <= k)
                assert top == (a**i - len(cs))*quotient
            checks += 1
    return checks


def signed_orbits(subs, p, d, flip):
    """Return multiplicity differences, without using the computed mu."""
    v = frozenset(range(p**d))
    for u in subs:
        if u <= v:
            c = next(i for i in range(d+1) if len(u)*p**i == len(v))
            m = (-1)**c * p**(c*(c-1)//2)
            if flip:
                yield u | frozenset(x+len(v) for x in u), 2*m
                yield u, -m
            else:
                z, rem = divmod(p*m, p**c)
                assert rem == 0
                yield u, z


def test(p, d, flip, target):
    t = group(p, d, flip)
    r = d if flip else d-1
    subs = subgroups(t)
    g = subs[-1]
    checks = verify_lattice(t, subs, r)
    marks = {h: [0, 0] for h in subs}
    for k, signed in signed_orbits(subs, p, d, flip):
        assert k in marks
        cosets = {frozenset(t[x][y] for y in k) for x in g}
        assert len(cosets)*len(k) == len(g)
        for c in cosets:
            x = min(c)
            stab = frozenset(z for z in g if t[z][x] in c)
            for h in subs:
                if h <= stab:
                    marks[h][int(signed < 0)] += abs(signed)
    m = 2 if flip else p
    assert target == m*prod(1+p**i for i in range(1, r+1))
    assert marks[subs[0]] == [target, target]
    assert all(x-y == m*int(h == g) for h, (x, y) in marks.items())
    # Number of ordered tuples generating each subgroup via inclusion.
    for i in range(r+2):
        gen = {}
        for h in subs:
            gen[h] = len(h)**i - sum(gen[j] for j in gen if j < h)
            assert gen[h] >= 0
            diff = sum(gen[j]*(marks[j][0]-marks[j][1]) for j in gen if j <= h)
            assert (diff > 0) == (i == r+1 and h == g)
    if (p, d, flip) == (3, 2, True):
        assert gen[g] == 7*9*8*6
        assert Fraction(diff, len(g)**3) == Fraction(28, 27)
    print(f"p={p} d={d} flip={flip} n={target} subgroups={len(subs)} checks={checks}")
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    cases = [(2, 1, 2), (2, 2, 6), (2, 3, 30), (2, 4, 270),
             (3, 2, 12), (3, 3, 120), (5, 2, 30)]
    total = sum(test(p, d, False, n) for p, d, n in cases)
    for p, r, n in [(3, 2, 80), (3, 3, 2240), (5, 2, 312)]:
        total += test(p, r, True, n)
    # Non-split and non-scalar examples: Q8 and S4 (with A4 among its subgroups).
    def quat(x, y):
        a, b = x
        c, e = y
        return ((a + (-1)**b*c + 2*b*e) % 4, (b+e) % 2)

    for name, t in [
        ("Q8", table(list(product(range(4), range(2))), quat)),
        ("S4", table(list(permutations(range(4))), lambda x, y: tuple(x[i] for i in y)))
    ]:
        subs = subgroups(t)
        count = verify_lattice(t, subs, 2)
        total += count
        print(f"{name} subgroups={len(subs)} checks={count}")
    print("All checks passed; subgroup/minimal-normal pairs:", total)
