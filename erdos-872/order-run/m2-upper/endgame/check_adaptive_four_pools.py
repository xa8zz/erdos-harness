from fractions import Fraction as F
from itertools import product

weights = (10, 17, 4, 11, 9, 8)
triangles = ((0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5))


def dot(xs, ys):
    return sum(x * y for x, y in zip(xs, ys, strict=True))


def action_vectors():
    actions = {(0,) * 6}
    for i in range(6):
        for k in (1, 2):
            actions.add(tuple(k if j == i else 0 for j in range(6)))
    for indices in triangles:
        for picked in product((0, 1), repeat=3):
            action = dict(zip(indices, picked, strict=True))
            actions.add(tuple(action.get(i, 0) for i in range(6)))
    return sorted(actions)


def excess(price, action):
    return dot(weights, action) - dot(price, action)


def check_static(price, actions):
    for action in actions:
        assert excess(price, action) <= max(
            (p for p, k in zip(price, action, strict=True) if k), default=0
        ), (price, action)


actions = action_vectors()
surviving = [action for action in actions if action[1] == 0]
static = (F(85, 12), F(34, 3), F(8, 3), F(33, 4), F(37, 6), F(16, 3))
u = (F(20, 3), 0, F(8, 3), F(95, 12), F(41, 6), F(16, 3))
v = (F(43, 6), 0, F(8, 3), F(25, 3), F(6), F(16, 3))
q = tuple(F(34, 3) if i == 1 else (2 * u[i] + 9 * v[i]) / 11 for i in range(6))

check_static(static, actions)
check_static(u, surviving)
check_static(v, surviving)
assert q == tuple(F(i, 66) for i in (467, 748, 176, 545, 406, 352))
assert max(excess(q, action) for action in actions) == q[1]
assert max(dot(weights, action) for action in actions) == 38
assert sum(static) == F(245, 6)
assert sum(q) == F(449, 11)
assert sum(static) - sum(q) == F(1, 66)
print(f"Checked {len(actions)} actions; {len(surviving)} after b is gone")
print(f"Static certificate {sum(static)}, adaptive upper {sum(q)}, gap {sum(static) - sum(q)}")
