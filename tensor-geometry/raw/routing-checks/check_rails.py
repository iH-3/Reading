"""有限例。固定维资源舍入、静态中转、同时重标与奇因子修正。Python 3.9+。"""
from fractions import Fraction as F
from itertools import permutations, product
from random import Random


def relation(columns):
    """此前各列线性无关。返回新列加入后末项为正的核向量，或 None。"""
    n = len(columns)
    rows = [[F(x) for x in row] for row in zip(*columns)]
    for j in range(n):
        p = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if p is None:
            assert j == n - 1
            return [-rows[i][j] for i in range(j)] + [F(1)]
        rows[j], rows[p] = rows[p], rows[j]
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for i in range(len(rows)):
            if i != j and rows[i][j]:
                rows[i] = [a - rows[i][j] * b for a, b in zip(rows[i], rows[j])]
    return None


def allocate(vectors, ids, t):
    if t == 1:
        return [ids]
    k = t // 2
    left, right, pending = [], [], {}
    for i in ids:
        pending[i] = F(k, t)
        z = relation([vectors[j] for j in pending])
        if z is None:
            continue
        step = min(((1 - x) if a > 0 else -x) / a
                   for x, a in zip(pending.values(), z) if a)
        for j, a in zip(list(pending), z):
            pending[j] += step * a
            assert 0 <= pending[j] <= 1
            if pending[j] in (0, 1):
                (left if pending.pop(j) else right).append(j)
    for i, x in pending.items():
        (left if 2*x > 1 else right).append(i)
    return allocate(vectors, left, k) + allocate(vectors, right, t-k)


def check_balance():
    rng = Random(20270101)
    count = 0
    for d, t, n in product((1, 2, 4, 6), (1, 2, 3, 4, 5, 8, 13), (1, 8, 51)):
        vs = [[rng.randrange(12) * (1 << j) for j in range(d)] for _ in range(n)]
        vs += [[0]*d, vs[0]]
        bins = allocate(vs, list(range(len(vs))), t)
        assert len(bins) == t and sorted(sum(bins, [])) == list(range(len(vs)))
        for column in zip(*vs):
            avg = F(sum(column), t)
            bound = d * max(column) * (F(3, 2) if t & (t-1) else F(1))
            assert all(abs(sum(column[i] for i in b) - avg) <= bound for b in bins)
        count += 1
    return count


def relay(lengths, capacity):
    """列出每逻辑位的两槽位置，依次按源、中转、目的或中转、目的、源排槽。"""
    t = len(lengths)
    used = [0] * (2*t*t)
    pairs = []

    def reserve(link):
        assert used[link] < capacity
        used[link] += 1
        return link * capacity + used[link] - 1

    for i in range(t):
        for j in range(t):
            a, b = divmod(lengths[i][j], t)
            for u in range(t):
                for _ in range(a + int(u < b)):
                    pairs.append((reserve(i*t + u), reserve(t*t + u*t + j)))
    occupied = {p for pair in pairs for p in pair}
    assert len(occupied) == 2 * sum(map(sum, lengths))
    return pairs, set(range(2*t*t*capacity)) - occupied


def check_relay():
    cases = 0
    for a, b, c, d in product(range(3), repeat=4):
        if max(a+b, c+d, a+c, b+d) > 2:
            continue
        lengths = [[a, b], [c, d]]
        # 有限例直接查每槽可放下，不要求渐近证明中的充分余量。
        cap = 2
        pairs, zeros = relay(lengths, cap)
        seen = set()
        for raw in range(1 << (8*cap)):
            if any((raw >> p) & 1 for p in zeros):
                continue
            if any(((raw >> p) ^ (raw >> q)) & 1 for p, q in pairs):
                continue
            logical = tuple((raw >> p) & 1 for p, _ in pairs)
            assert logical not in seen
            seen.add(logical)
        assert len(seen) == 1 << len(pairs)
        cases += 1
    # 检查处于证明余量内的非均匀长串，含自环、空串和不整除的分片。
    t, cap = 8, 64
    lengths = [[(i*i+j+1) % 5 + (92 if i == j else 0)
                for j in range(t)] for i in range(t)]
    assert max(map(sum, lengths + list(zip(*lengths)))) <= t*cap//4
    pairs, zeros = relay(lengths, cap)
    assert 2*len(pairs) + len(zeros) == 2*t*t*cap
    return cases, len(pairs)


def check_symmetry():
    e = 3
    group = list(permutations(range(e)))
    odd, nu = len(group), 0
    while odd % 2 == 0:
        odd //= 2
        nu += 1
    a = pow(odd, -1, 1 << (4*e))
    scale = F(a, 1 << nu)
    rng = Random(19203)
    indices = list(product(range(2), repeat=2*e))
    terms = [{x: F(rng.randint(-99, 99), 8) for x in indices} for _ in group]
    identity = {x: int(x[:e] == x[e:]) for x in indices}

    def perm(x, p):
        return tuple(x[i + offset] for offset in (0, e) for i in p)

    delta, hi, lo, cheap = {}, {}, {}, {}
    for x in indices:
        delta[x] = identity[x] + sum(f[perm(x, p)] - f[x]
                                     for f, p in zip(terms, group))
        hi[x] = rng.randint(-8, 8) << (20*e)
        lo[x] = F(rng.choice((-1, 0, 1)), 1 << (18*e))
        cheap[x] = delta[x] - hi[x] - lo[x]
    assert any(delta[x] != identity[x] for x in indices)
    for x in indices:
        def sym(f):
            return scale * sum(f[perm(x, p)] for p in group)
        assert sym(delta) == a * odd * identity[x]
        high = sym(hi) - (a*odd - 1)*identity[x]
        assert high % (1 << (4*e)) == 0
        assert abs(sym(lo)) <= F(1, 1 << (4*e))
        assert identity[x] == sym(cheap) + high + sym(lo)
    return len(indices), len(group), nu, odd, a


if __name__ == "__main__":
    print("资源分配例数", check_balance())
    print("静态中转的穷举组数、长串逻辑位数", check_relay())
    print("轨坐标数、群阶、二进赋值、奇因子、模逆", check_symmetry())
