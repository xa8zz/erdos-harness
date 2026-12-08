from fractions import Fraction as F
from functools import cache
from itertools import combinations, product


def downclose(maxima):
    return tuple(sorted({c for upper in maxima
                         for c in product(*(range(k + 1) for k in upper))}))


def supports(C, indices):
    return tuple(sorted({tuple(c[i] for i in indices) for c in C}))


def vertices(constraints, n):
    out = set()
    for rows in combinations(constraints, n):
        mat = [[F(v) for v in a] + [F(b)] for a, b in rows]
        for i in range(n):
            candidates = [j for j in range(i, n) if mat[j][i]]
            if not candidates:
                break
            j = candidates[0]
            mat[i], mat[j] = mat[j], mat[i]
            pivot = mat[i][i]
            mat[i] = [v / pivot for v in mat[i]]
            for j in range(n):
                if j != i:
                    coeff = mat[j][i]
                    mat[j] = [v - coeff * u for u, v in zip(mat[i], mat[j])]
        else:
            p = tuple(row[-1] for row in mat)
            if all(sum(v * t for v, t in zip(a, p)) <= b for a, b in constraints):
                out.add(p)
    return sorted(out)


def prices(C, w):
    d = len(w)
    assert d == 2
    out = set()
    for j in range(d):
        i = 1 - j
        kid = supports(C, [i])
        lower = max(F(c[0], c[0] + 1) * w[i] for c in kid)
        constraints = [((1, 0), w[0]), ((0, 1), w[1]),
                       ((-1, 0), 0), ((0, -1), 0)]
        constraints.append((tuple(-int(k == i) for k in range(d)), -lower))
        for c in C:
            a = tuple(-c[k] - int(k == j) for k in range(d))
            constraints.append((a, -sum(t * v for t, v in zip(c, w))))
        out |= set(vertices(constraints, d))
    return sorted(out)


def exact_values(C, w):
    @cache
    def plays(x, starter):
        if not any(x):
            return F(0)
        if starter == "S":
            return min(plays(tuple(v - int(k == i) for k, v in enumerate(x)), "P")
                       for i, t in enumerate(x) if t)
        vals = [sum(t * v for t, v in zip(c, w))
                + plays(tuple(t - u for t, u in zip(x, c)), "S")
                for c in C if all(t <= u for t, u in zip(c, x))]
        return max(vals)
    return plays


def main():
    cases = [
        ([(2, 0), (0, 1)], (1, 2)),
        ([(4, 0), (0, 3), (2, 2)], (5, 2)),
        ([(1, 4), (4, 1)], (3, 4)),
        ([(2, 2)], (0, 3)),
        ([(0, 0)], (0, 3)),
        ([(0, 2)], (5, 2)),
        ([(2, 1), (1, 3)], (0, 0)),
    ]
    total = 0
    max_short = F(0)
    for maxima, w in cases:
        C = downclose(maxima)
        V = prices(C, w)
        assert V
        exact = exact_values(C, w)
        max_reward = max(sum(t * v for t, v in zip(c, w)) for c in C)
        for x in product(range(41), repeat=2):
            fx = min(sum(t * v for t, v in zip(p, x)) for p in V)
            s = exact(x, "S")
            p = exact(x, "P")
            assert s <= fx
            assert p <= fx + max_reward
            max_short = max(max_short, fx - s)
            total += 1
    print("exact rational count states:", total)
    print("max observed S-start gap below F:", max_short)
    print("all S-start exact upper and P-start one-capture upper checks pass")


if __name__ == "__main__":
    main()
