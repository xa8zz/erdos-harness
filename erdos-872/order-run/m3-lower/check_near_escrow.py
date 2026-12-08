"""Finite checks of causal target filters and post-filter error reservations."""

from fractions import Fraction as F
from itertools import product
from random import Random


def chronology(seed=872):
    rng, checked, intervening = Random(seed), 0, 0
    for D in range(2, 12):
        for _ in range(15):
            u = [F(rng.randint(4, 48), 100) for _ in range(D)]
            R = [F(1)]
            for gap in u:
                R.append(R[-1] * gap)
            x = [R[h] - R[h + 1] for h in range(D)]
            C = rng.randrange(3, 19)
            intro = [next(h for h in range(i + 1) if R[h] <= C * x[i]) for i in range(D)]
            events = [(h, 0, F(i), "intro", i, 0) for i, h in enumerate(intro)]
            for mask in range(1, 1 << D):
                i = mask.bit_length() - 1
                h = next((j for j in range(i + 1) if not mask & (1 << j)), i)
                if mask == (1 << (i + 1)) - 1:
                    events.append((i, 2, F(0), "half", i, mask))
                elif R[h] <= C * x[i]:
                    cost = sum(x[j] for j in range(i + 1) if mask & (1 << j))
                    events.append((h, 1, cost, "near", i, mask))
            seen, at = set(), {}
            for n, (h, _, _, kind, i, mask) in enumerate(sorted(events)):
                if kind == "intro":
                    assert i not in seen
                    seen.update(range(i + 1))
                    at[i] = n
                else:
                    assert i in at and h >= intro[i]
                    seen.update(j for j in range(i + 1) if mask & (1 << j))
                    if kind == "near":
                        intervening = max(intervening, n - at[i])
                        assert R[intro[i]] <= C * x[i] <= C * R[h]
                checked += 1
    return checked, intervening


def vouchers(seed=1961):
    rng, checked = Random(seed), 0
    for _ in range(600):
        m = rng.randrange(4, 15)
        A, B, L = [range(rng.randrange(2, 7)) for _ in range(3)]
        kept = {(a, b) for a, b in product(A, B) if rng.randrange(4)}
        main = {(a, b, l): rng.randrange(1, 50) for a, b, l in product(A, B, L)}
        discount = {(a, b, l): F(rng.randrange(1, 10), 11) for a, b, l in product(A, B, L)}
        live = {(a, b, x) for a, b in kept for x in range(m) if rng.randrange(3)}
        ghost = {(a, x) for a, x in product(A, range(m)) if not rng.randrange(4)}
        for a in A:
            gx = [sum(main[a, b, l] * discount[a, b, l] for b, l in product(B, L)
                      if (a, b, x) in live and (a, x) not in ghost and rng.randrange(5))
                  for x in range(m)]
            snapshot = m * sum(main[a, b, l] * discount[a, b, l]
                               for b, l in product(B, L) if (a, b) in kept)
            assert m * max(gx) <= snapshot
            checked += 1
    # Clearing old bans first can miss by an unbounded factor.
    m = 1000
    assert m * max([1] + [0] * (m - 1)) == 1000 * sum([1] + [0] * (m - 1))
    return checked


def haircut():
    c, omega, eta = F(5, 8), F(1, 10000), F(3, 1000)
    assert eta > (1 + 2 * (1 - c)) * omega / (1 - omega)
    assert F(11, 20)**8 > F(1, 2)**7
    bound = F(11, 20) * (F(8, 7) + F(4, 15) + F(4, 23))
    assert bound < F(22, 25)
    return eta - (1 + 2 * (1 - c)) * omega / (1 - omega), bound


if __name__ == "__main__":
    print("causal filter/near/half events and largest observed pending span:", chronology())
    print("pre-clearing discounted positive-weight voucher rows:", vouchers())
    print("net iid surplus after haircut and terminal toll, affine-moment bound:", haircut())
