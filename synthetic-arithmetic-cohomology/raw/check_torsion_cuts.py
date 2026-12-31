"""Small independent checks for torsion-cuts.tex. Python 3, standard library."""
from itertools import product
from math import comb


def point_image(M, x, m):
    # Gaussian integers are pairs; the only nonreal entry used below is 1+i.
    def mul(a, z):
        u, v = z
        if a == "1+i":
            return u - v, u + v
        return a*u, a*v

    def dot(row):
        terms = [mul(a, z) for a, z in zip(row, x)]
        return tuple(sum(t[i] for t in terms) % m for i in range(2))

    return tuple(map(dot, M))


def graph(M, m):
    letters = list(product(range(m), repeat=2))
    return [(x, point_image(M, x, m)) for x in product(letters, repeat=len(M[0]))]


def column_ranks(M, m):
    # Direct sparse row reduction over F_2 on every flattening (not formula (4)).
    cells = graph(M, m)
    ans = {}
    for a, b, c, d in product(range(2), repeat=4):
        def split(x, y):
            w = x + y
            mask = (a, b, 1-c, 1-d)
            return tuple(tuple(z for z, k in zip(w, mask) if k == j) for j in (1, 0))

        marked = set()
        rows, ids = {}, {}
        for x, y in cells:
            left, right = split(x, y)
            marked.add(right)  # reference x makes every nonempty row a singleton
            j = ids.setdefault(right, len(ids))
            rows[left] = rows.get(left, 0) | (1 << j)
        pivots = {}
        for v in rows.values():
            while v:
                j = v.bit_length()
                if j not in pivots:
                    pivots[j] = v
                    break
                v ^= pivots[j]
        ans[a, b, c, d] = len(pivots), len(marked)

        def image_size(A, U):
            return len({tuple(z for z, t in zip(y, U) if t) for x, y in cells
                        if all(t or z == (0, 0) for z, t in zip(x, A))})

        first = image_size((a, b), (c, d))
        second = image_size((1-a, 1-b), (1-c, 1-d))
        assert len(pivots) == first*second
        assert len(marked) == m**(2*(2-a-b))*first
    return ans


def main():
    M = ((1, 1, 0, 0), (1, -1, 0, 0), (0, 0, "1+i", 0),
         (2, 0, 0, 0), (1, 1, "1+i", 0))
    for a in (3, 5):
        ranks = [len({y for _, y in graph(M[:a], m)}) for m in (2, 4)]
        assert ranks == [8, 512]
        s, = (s for s in range(5) if ranks[0]*4**s == ranks[1])
        N, d, e = 4**s//ranks[0], 4-s, a-s
        h = {k: N*comb(d+e, k+e) for k in range(-e, d+1)}
        assert sum(h.values()) == 2**(4+a)//ranks[0]
        print(a, "rows; ranks:", ranks, "dimensions:", h)
    for m in (2, 3, 4, 5):
        u = column_ranks(((1, 1), (1, 2)), m)
        v = column_ranks(((2, -1), (-1, 1)), m)
        assert all(u[k][0] == v[k][0] for k in u)
        pair = tuple(w[1, 0, 1, 0][1] for w in (u, v))
        if m == 2:
            assert pair == (16, 4)
        print("m =", m, "; all 16 ordinary ranks match; marked corner:", pair)


if __name__ == "__main__":
    main()
