from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def det(M):
    d = len(M)
    return sum((-1)**sum(perm[i] > perm[j] for i in range(d) for j in range(i+1, d))
               * prod(M[i][perm[i]] for i in range(d)) for perm in permutations(range(d)))


def intersections(constraints, d):
    out = set()
    for eq in combinations(constraints, d):
        M, b = zip(*eq)
        den = det(M)
        if den:
            v = tuple(F(det(tuple(tuple(b[i] if j == k else M[i][j] for j in range(d))
                                  for i in range(d))), den) for k in range(d))
            if all(dot(a, v) <= h for a, h in constraints):
                out.add(v)
    return out


def hull2(vertices):
    points = sorted(vertices)

    def chain(seq):
        rows = []
        for x, y in seq:
            while len(rows) >= 2:
                (a, b), (c, d) = rows[-2:]
                if (c-a)*(y-b) > (d-b)*(x-a):
                    break
                rows.pop()
            rows.append((x, y))
        return rows[:-1]

    return chain(points) + chain(reversed(points))


def support(vertices, d):
    if d == 0:
        return []
    if d == 1:
        return [((1,), max(vertices)[0]), ((-1,), -min(vertices)[0])]
    poly = hull2(vertices)
    return [((v-y, x-u), (v-y)*x + (x-u)*y)
            for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1])]


def face_value(C, w, x):
    @cache
    def vertices(J):
        d = len(J)
        if not d:
            return {()}
        wc = [w[j] for j in J]
        cj = [tuple(c[i] for i in J) for c in C if all(not k or i in J
                                                      for i, k in enumerate(c))]
        out = set()
        for i in range(d):
            R = J[:i] + J[i+1:]
            rows = {(tuple(-u - (t == i) for t, u in enumerate(c)), -dot(wc, c))
                    for c in cj}
            for t in range(d):
                rows.add((tuple(int(j == t) for j in range(d)), wc[t]))
                rows.add((tuple(-int(j == t) for j in range(d)), 0))
            for a, h in support(vertices(R), d-1):
                rows.add((a[:i] + (0,) + a[i:], h))
            out.update(intersections(rows, d))
        return out

    points = vertices(tuple(range(len(w))))
    return min(dot(p, x) for p in points), len(points)


if __name__ == "__main__":
    for caps, w, x, ans in [
        ([c for c in product(range(2), repeat=3) if sum(c) <= 2],
         (2, 1, 1), (F(1, 2), 1, 1), F(59, 32)),
        ([c for c in product(range(4), repeat=3) if dot(c, (30, 51, 34)) <= 100],
         (F(7, 4), 2, F(3, 2)), (F(1, 2), 1, 1), F(93, 32)),
    ]:
        value, size = face_value(caps, w, x)
        print("exact recursive face minimum:", value, "on", size, "component vertices")
        assert value == ans
