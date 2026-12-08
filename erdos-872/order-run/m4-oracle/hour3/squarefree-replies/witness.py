#!/usr/bin/env python3
"""Read real replay traces and expose common prefix, coface changes, and ownership."""

import argparse
from collections import Counter
import csv
from itertools import zip_longest
from pathlib import Path

from verify import Arithmetic, factors, proper


def records(path):
    with Path(path).open() as stream:
        return list(csv.reader(stream))


def live_after(ar, rows):
    live = ar.valid[:]
    for side, label, *_ in rows:
        x = int(label)
        live[x] = 0
        if side == "P":
            for d in proper(x, ar.spf):
                live[d] = 0
        else:
            for y in ar.multiples(x):
                live[y] = 0
    return live


def births_after_S(ar, live, x):
    removed = [x] + [y for y in ar.multiples(x) if live[y]]
    gone = set(removed)
    live_max_killed = [t for t in removed if not live[3 * t::2 * t].count(1)]
    possible = {d for y in removed for d in proper(y, ar.spf) if live[d] and d not in gone}
    released_max = [
        d for d in possible if not any(live[y] and y not in gone for y in ar.multiples(d))
    ]
    return {
        "deleted_max": len(live_max_killed),
        "released_max": len(released_max),
        "released_max_with_2plus_live_divisors": sum(
            sum(live[z] and z not in gone for z in proper(y, ar.spf)) >= 2 for y in released_max
        ),
    }


def row(i, prefix, ar, base, alternative):
    b, r = base[i], alternative[i]
    if b[0] == "tail" or r[0] == "tail":
        return None
    out = dict(ply=i + 1, common_prefix=i < prefix, side=b[0])
    cols = ("move", "removed", "live", "P_bank", "edges")
    for label, v in (("coupon", b), ("reply", r)):
        for k, x in zip(cols, v[1:]):
            out[f"{label}_{k}"] = x
        out[f"{label}_factors"] = ":".join(map(str, factors(int(v[1]), ar.spf)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("N", type=int)
    ap.add_argument("B", type=int)
    ap.add_argument("base", type=Path)
    ap.add_argument("reply", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--name", default="witness")
    cfg = ap.parse_args()
    ar = Arithmetic(cfg.N, cfg.B)
    base, reply = records(cfg.base), records(cfg.reply)
    assert base[0][0] == reply[0][0]
    bplies, bfinal, bc = ar.verify(cfg.base, base[0][0], capture=True)
    rplies, rfinal, rc = ar.verify(cfg.reply, reply[0][0], capture=True)
    prefix = next(i for i, (b, a) in enumerate(zip_longest(base, reply)) if b != a)
    print(f"{cfg.name}: first difference ply {prefix + 1}; scores {bfinal}/{rfinal}; "
          f"interacting plies {bplies}/{rplies}")
    before = live_after(ar, base[:prefix])
    for name, trace in (("coupon", base), ("reply", reply)):
        print(name, trace[prefix], births_after_S(ar, before, int(trace[prefix][1])))
    changes = Counter((ar.rank[x], a, b) for x, (a, b) in enumerate(zip(bc, rc)) if a != b)
    print("rank, coupon ownership, reply ownership counts:", sorted(changes.items()))
    cfg.out.mkdir(parents=True, exist_ok=True)
    after_p = []
    for i in range(prefix, min(bplies, rplies)):
        if base[i][0] != "P":
            continue
        bank_delta = int(reply[i][4]) - int(base[i][4])
        live_delta = int(reply[i][3]) - int(base[i][3])
        after_p.append((i + 1, 2 * bank_delta + live_delta))
    bank_b, bank_r = int(base[-1][3]), int(reply[-1][3])
    timing = dict(
        N=cfg.N, B=cfg.B, starter=base[0][0], common_plies=prefix, coupon_score=bfinal, reply_score=rfinal,
        coupon_S_removed=int(base[prefix][2]), reply_S_removed=int(reply[prefix][2]),
        first_post_P_phi_difference=after_p[0][1] if after_p else 0,
        first_ply_with_negative_phi=next((i for i, delta in after_p if delta < 0), ""),
        coupon_bank_at_tail=bank_b, reply_bank_at_tail=bank_r, coupon_tail_vertices=int(base[-1][2]),
        reply_tail_vertices=int(reply[-1][2]), explicit_bank_gain=bank_b - bank_r,
        isolated_credit_gain=(bfinal - bank_b) - (rfinal - bank_r),
    )
    with (cfg.out / f"{cfg.name}-timing.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(timing), lineterminator="\n")
        writer.writeheader()
        writer.writerow(timing)
    rows = [r for i in range(0, min(len(base), len(reply), max(40, prefix + 24))) if
            (r := row(i, prefix, ar, base, reply))]
    with (cfg.out / f"{cfg.name}-opening.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (cfg.out / f"{cfg.name}-flow.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("rank", "coupon", "reply", "count"))
        tag = ("isolated_tail", "P_bank", "S_erasure")
        for (rank, a, b), count in sorted(changes.items()):
            writer.writerow((rank, tag[a], tag[b], count))


if __name__ == "__main__":
    main()
