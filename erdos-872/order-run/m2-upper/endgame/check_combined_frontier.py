from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def divisors(n):
    return {x for j in range(1, isqrt(n) + 1) if n % j == 0 for x in (j, n // j)}


rows = [
    (101, 103, 107, 109),
    (113, 127, 131, 137),
    (139, 149, 151, 157),
    (163, 167, 173, 179),
]
f = 211
N = f * 179**3
assert all(prime(x) for x in [f, *sum(rows, ())])
assert f * 101**4 > N


class Endpoints:
    def __init__(self, limit=N, named=(f, *sum(rows, ()))):
        self.limit = limit
        self.named = named
        self.down = {1}
        self.up = set()
        self.pass_candidate = limit

    def live(self, n):
        return 1 <= n <= self.limit and n not in self.down and not any(n % s == 0 for s in self.up)

    def p(self, carrier):
        assert self.live(carrier), carrier
        c = next(
            j for j in range(self.limit // carrier, 0, -1)
            if self.live(j * carrier) and not any(j % x == 0 for x in self.named)
        )
        n = carrier * c
        assert n > self.limit // 2
        self.down.update(divisors(n))
        return n

    def s(self, n):
        assert self.live(n) and divisors(n) - {n} <= self.down, n
        self.up.add(n)

    def s_pass(self):
        while not prime(self.pass_candidate) or not self.live(self.pass_candidate):
            self.pass_candidate -= 1
        self.s(self.pass_candidate)


board = Endpoints()
a, b, c, d = rows[0]
e = rows[1][0]
for request in (f * a, f * b, a * b, f * e, a * e):
    board.p(request)
    board.s_pass()

reserved = f * a * b
genuine = f * a * e
assert board.live(reserved) and board.live(genuine)
assert {f * a, f * b} <= board.down
board.p(f * rows[2][0])
board.s(reserved)
assert not board.live(f * a * b * c)
reserved_reply = board.p(f * b * c * d)
assert board.live(genuine)
assert f * b * c * d in board.down
board.s(genuine)
true_reply = board.p(prod((f, rows[0][2], rows[1][2])))

print("N =", N)
print("Reserved and genuine-direction S strikes:", reserved, genuine)
print("Actual maximal P replies:", reserved_reply, true_reply)
print("Both genuine skinnies down did not make the reserved pair down.")
print("Reserved pair strike did not require / take the genuine-direction reply.")

checks = 0
f1, f2 = 191 * 193, 197 * 199
for mask1 in range(16):
    keep1 = {y for i, y in enumerate(rows[0]) if mask1 >> i & 1}
    for mask2 in range(16):
        keep2 = {y for i, y in enumerate(rows[0]) if mask2 >> i & 1}
        for child_cell in (set(rows[0][:2]), set(rows[0][2:])):
            labels = child_cell & keep1 & keep2
            child = f1 * f2 * prod(labels)
            for owner, keep in ((f1, keep1), (f2, keep2)):
                old_carrier = owner * prod(keep)
                for divisor in divisors(prod(rows[0])):
                    attacked = owner * divisor
                    assert child % attacked or old_carrier % attacked == 0
                    checks += 1

print("Tied incomparable ancestor projections with exact inherited holes:", checks)

z = (73, 79, 83, 89)
board = Endpoints(20 * N, (f, *sum(rows, ()), *z))
assert f * a * min(z) ** 4 > board.limit >= f * a * max(z) ** 3
mixed_reserved = f * a * z[0] * z[1]
mixed_genuine = f * z[0] * a * e
for factors in ((f, a, z[0], z[1]), (f, z[0], a, e)):
    for p in factors:
        request = prod(factors) // p
        if request not in board.down:
            board.p(request)
            board.s_pass()
assert board.live(mixed_reserved) and board.live(mixed_genuine)
board.p(f * z[2] * rows[2][0])
board.s(mixed_reserved)
mixed_reply = board.p(f * a * z[0] * z[2] * z[3])
assert board.live(mixed_genuine)
board.s(mixed_genuine)
mixed_true_reply = board.p(f * z[0] * rows[0][2] * rows[1][2])
print("Old mixed, y repeated above fixed z: S strikes", mixed_reserved, mixed_genuine)
print("Merged min-z and H7 nonminimum-y maximal replies:", mixed_reply, mixed_true_reply)

q = 1009
limit = q * 800
assert prime(q) and q * q > limit
board = Endpoints(limit, (q, 2, 3, 5, 7, 17, 19, 23, 29))
old_guard = 2 * 17 * 19
winner = 2 * 17 * 23
for request in (2 * 17, 2 * 19, 17 * 19):
    board.p(request)
    board.s_pass()
board.p(29)
assert board.live(q) and board.live(q * old_guard)
board.s(old_guard)
bridge_guard_reply = board.p(winner)
assert not board.live(q * old_guard) and board.live(q * winner)
print("Virgin majority bridge, H7 key (y,z), fixed z=2:", old_guard, bridge_guard_reply)
