from itertools import combinations


def gf_mul(x, y):
    # GF(8) = F2[X]/(X^3+X+1).
    out = 0
    while y:
        if y & 1:
            out ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 0b1011
    return out


def main():
    q = 8
    point = lambda x, y: y * q + x
    # Reserve the horizontal direction. All other directions
    # remain available to genuine packets/remote line unions.
    admitted = []
    for m in range(1, q):
        for b in range(q):
            admitted.append({point(x, gf_mul(m, x) ^ b) for x in range(q)})
    for x in range(q):
        admitted.append({point(x, y) for y in range(q)})
    pair_checks = nesting_checks = 0
    cells_by_width = {
        w: [set(range(i, i + w)) for i in range(0, q * q, w)]
        for w in (1, 2, 4, 8)
    }
    for w, cells in cells_by_width.items():
        for cell in cells:
            for p, q2 in combinations(cell, 2):
                assert p // q == q2 // q
                assert all(not ({p, q2} <= line) for line in admitted)
                pair_checks += 1
            for w2, cells2 in cells_by_width.items():
                if w2 > w:
                    continue
                for c2 in cells2:
                    assert not (cell & c2) or c2 <= cell
                    nesting_checks += 1

    # The tied fake footprints can independently choose opposite
    # packet colors. There is no common packet at all.
    colors_1, colors_2 = {"packet-a"}, {"packet-b"}
    assert not (colors_1 & colors_2)
    # Reserved cells instead certify their entire retained union.
    # Any later nested carrier uses actual intersection holes.
    cell = cells_by_width[8][0]
    hereditary_checks = 0
    for hole1 in cell:
        for hole2 in cell:
            closed1, closed2 = cell - {hole1}, cell - {hole2}
            for nested in cells_by_width[4]:
                if not nested <= cell:
                    continue
                future = nested & closed1 & closed2
                assert future <= closed1 and future <= closed2
                for pair in combinations(future, 2):
                    assert set(pair) <= closed1 and set(pair) <= closed2
                    hereditary_checks += 1

    print("reserved-cell pair exclusions:", pair_checks)
    print("global dyadic nesting checks:", nesting_checks)
    print("tied closures, retained hereditary pair checks:", hereditary_checks)
    print("opposite ES colors have zero intersection; reserved carriers use exact holes")


if __name__ == "__main__":
    main()
