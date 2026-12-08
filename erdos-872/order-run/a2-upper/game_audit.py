"""Exhaust the weighted R179 policy against every move, pass and upset erasure."""

from argparse import ArgumentParser
from functools import cache

from cones import least_factors, partition


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


class Board:
    def __init__(self, n):
        self.n = n
        self.full = (1 << n) - 1
        self.up = []
        self.comp = []
        for x in range(1, n + 1):
            up = sum(1 << (y - 1) for y in range(x, n + 1, x))
            self.up.append(up)
            self.comp.append(up | sum(1 << (y - 1) for y in range(1, x) if x % y == 0))

    @cache
    def opt(self, live, phase):
        if not live:
            return 0
        after = [live & ~self.comp[i] for i in bits(live)]
        if phase == -2:
            actual = min(1 + self.opt(l2, -1) for l2 in after)
        elif phase == -1:
            actual = max(self.opt(live, -2), max(1 + self.opt(l2, -2) for l2 in after))
        elif phase == 0:
            return self.opt(live, -2)
        else:
            actual = max(self.opt(live, -2), max(1 + self.opt(l2, phase - 1) for l2 in after))
        return max(actual, max(self.opt(live & ~self.up[i], phase) for i in bits(live)))


def test(n, b, scramble, focus=None, target=None):
    roots, quotient = partition(n, least_factors(n))
    board = Board(n)
    initial = board.full
    if focus:
        allowed = [x for r in focus for x in range(r, n + 1, r)]
        initial = sum(1 << (i - 1) for i in range(1, n + 1) if any(x % i == 0 for x in allowed))
        roots = [r for r in roots if initial & (1 << (r - 1))]
    root_index = {r: t for t, r in enumerate(roots)}
    owner = [-1] * n
    cones = []
    locals_ = {}
    prices = []
    for t, r in enumerate(roots):
        cones.append(board.up[r - 1])
        for x in bits(cones[-1]):
            assert owner[x] == -1
            owner[x] = t
        q = quotient[r]
        local = locals_.setdefault(q, Board(q))
        price = local.opt(local.full, b + 1)
        prices.append(price + (r * 19 % 5 if scramble else 0))
    order = sorted(root_index.values(), key=lambda t: (-prices[t], t))
    draft_limit = sum(prices) + (b + 1) * max(prices, default=0)

    @cache
    def check_draft(active):
        assert 2 * sum(prices[t] for t in bits(active)) <= draft_limit

    def credit(i):
        return int(target is None or owner[i] == root_index[target])

    def as_local(mask, t):
        return sum(1 << ((i + 1) // roots[t] - 1) for i in bits(mask & cones[t]))

    def local_move(live, t):
        local = locals_[quotient[roots[t]]]
        return min(bits(live & cones[t]), key=lambda i:
                   (local.opt(as_local(live & ~board.comp[i], t), -1), i))

    @cache
    def pro(live, active, opening):
        check_draft(active)
        if not live:
            return 0
        if opening == 0:
            return short(live, active, -1)
        best = short(live, active, -1)
        for i in bits(live):
            best = max(best, pro(live & ~board.up[i], active, opening))
            t = owner[i]
            active2 = active if t < 0 else active | (1 << t)
            l2 = live & ~board.comp[i]
            if opening >= 1:
                future = pro(l2, active2, opening - 1)
            else:
                request = t if t >= 0 and active & (1 << t) else -1
                future = short(l2, active2, request)
            best = max(best, credit(i) + future)
        return best

    @cache
    def short(live, active, request):
        check_draft(active)
        if not live:
            return 0
        for t, r in enumerate(roots):
            if not active & (1 << t) and live & cones[t]:
                assert live & (1 << (r - 1))
        if request >= 0 and live & cones[request]:
            move = local_move(live, request)
        else:
            virgin = next((t for t in order if not active & (1 << t) and live & cones[t]), -1)
            local = next((t for t in order if active & (1 << t) and live & cones[t]), -1)
            if virgin >= 0:
                move = roots[virgin] - 1
            elif local >= 0:
                move = local_move(live, local)
            else:
                move = next(bits(live))
                assert owner[move] < 0
        assert live & (1 << move)
        value = credit(move) + pro(live & ~board.comp[move], active, -1)
        return max(value, max(short(live & ~board.up[i], active, request) for i in bits(live)))

    exact = board.opt(initial, b)
    policy = pro(initial, 0, b)
    outside = sum(owner[i] == -1 for i in bits(initial))
    twice_bound = 2 * (outside + len(roots)) + draft_limit
    if target is None:
        assert exact <= policy and 2 * policy <= twice_bound, (n, b, scramble, exact, policy, twice_bound)
    else:
        local = locals_[quotient[target]]
        assert policy <= local.opt(local.full, b + 1), (n, b, target, policy)
    states = pro.cache_info().currsize + short.cache_info().currsize
    pro.cache_clear()
    short.cache_clear()
    Board.opt.cache_clear()
    return exact, policy, twice_bound, states


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--focused", action="store_true")
    args = parser.parse_args()
    states = runs = 0
    for n in range(2, args.max_n + 1):
        for b in (1, 2, 3):
            for scramble in (False, True):
                exact, policy, twice_bound, count = test(n, b, scramble)
                runs += 1
                states += count
                if n == args.max_n:
                    print(f"N={n} b={b} scramble={scramble}: robust={exact} policy={policy} bound={twice_bound}/2")
    if args.focused:
        for n, roots in [(64, (11, 13)), (77, (11, 13)), (95, (11,))]:
            for b in (1, 2):
                for target in (None, *roots):
                    exact, policy, _, count = test(n, b, True, focus=roots, target=target)
                    states += count
                    runs += 1
                    print(f"focused N={n} b={b} roots={roots} target={target} worst score={policy}")
    print(f"pass: {runs} all-adversary cases, {states} global policy states")
