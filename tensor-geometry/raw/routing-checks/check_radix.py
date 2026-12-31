"""核对定长分包的稳定排序。Python 3.9+ 标准库，运行时保留断言。"""
from itertools import combinations, product
from random import Random


def legal(values, src, b, minimal=True):
    # 单块的输入由数位和哑记录 None 组成。src 是 Tag 给出的局部输入位置。
    if sorted(src) != list(range(len(values))):
        return False
    dummy = -1
    previous = (-1, -1)
    vacancy = False
    ended = False
    for start in range(0, len(src), b):
        first = None
        gap = False
        for i in src[start:start+b]:
            d = values[i]
            if d is None:
                if i <= dummy:
                    return False
                dummy = i
                gap = True
            else:
                if gap or ended or (d, i) <= previous:
                    return False
                if first is None:
                    if minimal and vacancy and previous[0] == d:
                        return False
                    first = d
                if first != d:
                    return False
                previous = (d, i)
        ended |= first is None
        vacancy = gap
    return True


def canonical(values, b):
    # 实记录每一数位只在末包留下空位。空位和尾部按输入顺序填哑记录。
    order = sorted((d, i) for i, d in enumerate(values) if d is not None)
    used = iter(i for i, d in enumerate(values) if d is None)
    out = []
    last = None
    for d, i in order:
        if d != last:
            out += [next(used) for _ in range(-len(out) % b)]
        out.append(i)
        last = d
    out.extend(used)
    assert legal(values, out, b)
    return out


def witnesses(values, b, minimal=True):
    # 候选排列先满足两个必要的严格次序，再枚举两列的所有交织。
    real = [i for d, i in sorted((d, i) for i, d in enumerate(values)
                                if d is not None)]
    empty = [i for i, d in enumerate(values) if d is None]
    for subset in combinations(range(len(values)), len(real)):
        r, e = iter(real), iter(empty)
        a = [next(r) if j in subset else next(e) for j in range(len(values))]
        if legal(values, a, b, minimal):
            yield a


def small_checks():
    count = 0
    for b in (1, 2, 4):
        for xs in product((None, 0, 1), repeat=4):
            values = list(xs) + [None]*4
            assert list(witnesses(values, b)) == [canonical(values, b)]
            count += 1
    # 去掉一条条件，两个零可合为一包也可占两个半包。
    v = [0, 0, None, None]
    assert len(list(witnesses(v, 2, False))) == 2
    assert len(list(witnesses(v, 2))) == 1
    # 哑记录若不按输入标签排序，调换哑标签会有额外见证。
    assert legal(v, [0, 1, 2, 3], 2) and not legal(v, [0, 1, 3, 2], 2)
    print('单块穷举', count, '组，未满包与哑标签的反例通过')


def run_pass(slots, Q, b, base, unit):
    def digit(x):
        return None if x is None else (x[0] // unit) % base

    length = len(slots)
    assert length % (Q//2) == 0 and 4*b*base <= Q and (Q//2) % b == 0
    packets = []
    for start in range(0, length, Q//2):
        seq = slots[start:start+Q//2] + [None]*(Q//2)
        src = canonical([digit(x) for x in seq], b)
        ordered = [seq[i] for i in src]
        for j in range(0, Q, b):
            pack = ordered[j:j+b]
            d = digit(pack[0])
            packets.append((base if d is None else d, len(packets), pack))
    used = b*sum(d < base for d, _, _ in packets)
    reals = [x for x in slots if x is not None]
    assert used <= len(reals) + (2*length//Q)*b*base <= length
    ordered = [x for _, _, pack in sorted(packets) for x in pack]
    assert len(ordered) == 2*length and not any(x is not None for x in ordered[length:])
    assert [x for x in ordered if x is not None] == sorted(reals, key=digit)
    return ordered[:length]


def multiround_checks():
    rng = Random(71453)
    ncase = npass = 0
    for Q, b, base in ((16, 2, 2), (32, 2, 4), (64, 4, 4), (256, 8, 8)):
        for n in (1, Q//2-1, Q//2, Q//2+1, Q+1, 3*Q+7):
            length = ((2*n + Q//2-1)//(Q//2))*(Q//2)
            for variant in range(7):
                cap = base**5
                keys = [rng.randrange(cap) for _ in range(n)]
                if variant == 0:
                    keys = [0]*n
                if variant == 1:
                    keys = [i % base for i in range(n)]
                if variant == 2:
                    keys = [(-i) % cap for i in range(n)]
                active = set(rng.sample(range(length), n))
                records = [(d, i) for i, d in enumerate(keys)]
                it = iter(records)
                slots = [next(it) if i in active else None for i in range(length)]
                for j in range(5):
                    slots = run_pass(slots, Q, b, base, base**j)
                    assert len(slots) == length
                    npass += 1
                assert [x for x in slots if x is not None] == sorted(records)
                ncase += 1
    print('定长排序', ncase, '组，共', npass, '趟，稳定性与尾部截断通过')


if __name__ == '__main__':
    small_checks()
    multiround_checks()
