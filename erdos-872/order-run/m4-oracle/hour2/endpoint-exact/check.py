"""Independent raw minimax and optional M1 unrestricted-normal-form audit."""

import argparse
import csv
import io
import subprocess
from functools import lru_cache
from pathlib import Path
from random import Random

from cutoffs import floor_cut


def raw(n, cut):
    xs = list(range(2, n + 1))
    down = [sum(1 << j for j, a in enumerate(xs) if b % a == 0) for b in xs]
    up = [sum(1 << j for j, b in enumerate(xs) if b % a == 0) for a in xs]
    tag = sum(1 << j for j, a in enumerate(xs) if a > cut)

    @lru_cache(None)
    def eval_pos(live):
        if not live:
            return (0, 0)
        p, s = 0, len(xs)
        for j in range(len(xs)):
            own = 1 << j
            if not own & live:
                continue
            if up[j] & live == own:
                p = max(p, (down[j] & live & tag).bit_count() + eval_pos(live & ~down[j])[1])
            if down[j] & live == own:
                s = min(s, eval_pos(live & ~up[j])[0])
        return p, s

    out = eval_pos((1 << len(xs)) - 1)
    return out, eval_pos.cache_info().currsize, down


def main():
    p = argparse.ArgumentParser()
    p.add_argument("binary")
    p.add_argument("--m1", default="")
    p.add_argument("--tt-log", type=int, default=14)
    p.add_argument("--csv-file", type=Path)
    args = p.parse_args()
    rng = Random(872)
    boards = [(n, cut) for n in range(2, 17) for cut in range(n + 2)]
    boards += [(2, floor_cut(2))]
    boards += [(n, floor_cut(n)) for n in range(17, 27)]
    boards += [(n, rng.randint(0, n)) for n in range(17, 24)]
    boards += [(26, 12), (26, 23), (28, 12), (28, 24)]
    rows = subprocess.run(
        [args.binary, str(args.tt_log)],
        input="".join(f"{n} {cut}\n" for n, cut in boards),
        text=True, capture_output=True, check=True,
    ).stdout
    rows = list(csv.DictReader(io.StringIO(rows)))
    assert len(boards) == len(rows)
    if args.m1:
        code = subprocess.run(
            ["git", "show", f"{args.m1}:erdos-872/order-run/m1-exact/endpoint_bridge.py"],
            check=True, capture_output=True, text=True,
        ).stdout
        namespace = {"__name__": "audit_m1"}
        exec(compile(code, "endpoint_bridge.py", "exec"), namespace)
        bridge = namespace["check"]
    else:
        bridge = None
    raw_states = bridge_states = bridge_boards = 0
    natural = {}
    for (n, cut), row in zip(boards, rows):
        assert int(row["n"]) == n and int(row["cut"]) == cut
        assert int(row["target"]) == sum(x > cut for x in range(2, n + 1))
        exact, states, down = raw(n, cut)
        vals = int(row["E_P"]), int(row["E_S"])
        assert exact == vals, (n, cut, exact, vals)
        raw_states += states
        if cut == floor_cut(n):
            natural[n] = exact
            if bridge and n <= 22:
                bridge_states += bridge(down, [int(x > cut) for x in range(2, n + 1)])
                bridge_boards += 1
    print(f"raw: {len(boards)} boards, {raw_states} live states, both starters")
    if bridge:
        print(f"M1: {bridge_boards} boards, {bridge_states} unrestricted live states")
    if args.csv_file:
        with args.csv_file.open() as f:
            data = list(csv.DictReader(f))
        prev = 1
        seen = set()
        for row in data:
            n, c, w, p, s = (int(row[k]) for k in ("n", "cut", "target", "E_P", "E_S"))
            assert n > prev and c == floor_cut(n) and w == max(0, n - max(c, 1))
            assert 0 <= s <= p <= w
            if n in natural:
                assert (p, s) == natural[n]
                seen.add(n)
            prev = n
        assert seen == natural.keys()
        print(f"CSV: {len(data)} certified cutoffs, {len(seen)} exact comparisons to raw boards")


if __name__ == "__main__":
    main()
