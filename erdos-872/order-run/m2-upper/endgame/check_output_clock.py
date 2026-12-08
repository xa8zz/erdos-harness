from fractions import Fraction as F


def canonical_absolute(heads, entering=F(1)):
    budgets = []
    atoms = []
    for head in heads:
        assert head == sorted(head, reverse=True)
        for j, x in enumerate(head):
            if atoms:
                assert x <= atoms[-1]
            atoms.append(x)
            entering -= x
            assert (x > entering) == (j == len(head) - 1)
        budgets.append(entering)
    return atoms, budgets


def first_crossing(budgets, target):
    return next(i for i, u in enumerate(budgets) if u < target)


def main():
    e1, e2, pin = F(1, 5), F(3, 20), F(1, 20)
    mark = {e1, e2, pin}
    q, U = F(1, 250), F(1, 400)
    foreign = [
        [F(8, 25), F(1, 4), e1, e2],
        [pin],
        [F(2, 125)],
        [F(1, 125)],
        [F(7, 2000)],
    ]
    V = F(1, 100)
    marked = [
        [1 - sum(mark) - V],
        [e1, e2],
        [pin],
        [V - U],
    ]
    original_atoms, original_budgets = canonical_absolute(foreign)
    new_atoms, new_budgets = canonical_absolute(marked)
    assert mark <= set(original_atoms) and mark <= set(new_atoms)
    assert original_budgets[-1] == new_budgets[-1] == U
    assert first_crossing(original_budgets, q) == len(foreign) - 1
    assert first_crossing(new_budgets, q) == len(marked) - 1
    assert len(foreign) != len(marked)
    outside = [[U - F(1, 100000)]]
    old_full, old_budgets = canonical_absolute(foreign + outside)
    new_full, new_full_budgets = canonical_absolute(marked + outside)
    assert old_full[-1] == new_full[-1]
    assert old_budgets[-1] == new_full_budgets[-1]
    tau = F(1, 10000)
    for a, b in [(old_full, old_budgets), (new_full, new_full_budgets)]:
        assert min(a) > 2 * tau
        assert b[-1] < tau / 2
    print("first-crossing clock heads:", len(foreign), "→", len(marked))
    print("foreign/marked exact output:", U)
    print("unchanged outside prime and low sum:", old_full[-1], old_budgets[-1])
    print("common strict high/low cutoff verified:", tau)


if __name__ == "__main__":
    main()
