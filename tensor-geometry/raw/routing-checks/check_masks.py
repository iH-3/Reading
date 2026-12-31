"""二元稀疏码只需在同一合法掩码内单射。Python 3.9+，保留断言。"""
from itertools import product


def words(active):
    for digits in product((0, 1), repeat=len(active)):
        yield sum(x << i for x, i in zip(digits, active))


def syndrome(rows, word):
    # 与系数域无关的布尔门。输出逐位为所选坐标的异或。
    return sum((bin(row & word).count("1") % 2) << i
               for i, row in enumerate(rows))


def main():
    # 每位置可选 0、1、2 位，预留两位。直方图为每种字母各两次。
    alphabet = [p for p in product(range(3), repeat=6)
                if all(p.count(x) == 2 for x in range(3))]
    masks = [tuple(2*i+j for i, a in enumerate(p) for j in range(a))
             for p in alphabet]
    assert len(masks) == 90 and all(len(m) == 6 for m in masks)
    rows = [2154, 279, 334, 1828, 2819, 1287, 738, 3086, 482, 2131]
    assert all(bin(r).count('1') == 5 for r in rows)
    seen = {}
    collision = None
    pairs = 0
    total = compressed = 0
    for order, mask in enumerate(masks):
        table = [(x, syndrome(rows, x)) for x in words(mask)]
        for x, left in table:
            if left in seen and x != seen[left]:
                collision = (x, seen[left])
            seen[left] = x
            for y, right in table:
                assert (x == y) == (left == right)
                weight = (-1)**(order % 3)*(1+x-2*y)
                total += weight * (x == y)
                compressed += weight * (left == right)
                pairs += 1
    assert total == compressed and collision == (95, 212)
    print('同一掩码', len(masks), '组，逐对核对', pairs, '次')
    print('不同掩码允许碰撞，例如', collision, '，不可省去共同选择字')


if __name__ == '__main__':
    main()
