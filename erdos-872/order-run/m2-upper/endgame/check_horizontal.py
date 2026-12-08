def check():
    y1, y2 = (0, 0), (1, 0)
    assert y1[0] != y2[0]
    assert y1[1] == y2[1]
    assert not any({y1, y2} <= {(x, u) for u in range(8)}
                   for x in range(8))
    packets = [{(x, 0), (x + 1, 0)} for x in range(0, 8, 2)]
    assert sum({y1, y2} <= p for p in packets) == 1
    down, up = set(), set()
    moves = [("P", 530), ("S", 997), ("P", 555), ("S", 991),
             ("P", 534), ("S", 30), ("P", 770)]
    for owner, n in moves:
        proper = {k for k in range(1, n) if n % k == 0}
        assert n not in down | up
        if owner == "P":
            assert all(k in up for k in range(2 * n, 1001, n))
            down.update(proper | {n})
        else:
            assert proper <= down
            up.update(range(n, 1001, n))
        assert not down.intersection(up)
    assert {6, 10, 15} <= down and 30 in up
    print("F8-square cross-cell pairing and seven legal endpoint moves passed")


if __name__ == "__main__":
    check()
