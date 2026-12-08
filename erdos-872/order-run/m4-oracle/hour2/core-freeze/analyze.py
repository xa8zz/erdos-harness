import csv
import itertools
import math
import sys
from pathlib import Path

from collect import KEY, SCALES, write


ID = KEY.split(",")
PAIR = ID[:-1]
DELTAS = ("v", "clear_ply", "v_at_clear", "untouched_fibers", "untouched_vertices",
          "untouched_v", "remainder_v", "remainder_v_after_clear")


def read(stem, kind):
    with Path(f"{stem}-{kind}.csv").open(newline="") as handle:
        return list(csv.DictReader(handle))


def prime_bands(n, cutoffs):
    flags = bytearray(b"\x01") * (n + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n)+1):
        if flags[p]:
            flags[p*p:n+1:p] = bytes((n-p*p)//p+1)
    return {q: flags.count(1, n//(q+1)+1, n//q+1) for q in range(1, max(cutoffs))}


def identifier(row, columns):
    return tuple(row[key] for key in columns)


def check(stem, primary, prime_counts, baseline):
    matches = read(stem, "matches")
    fibers = read(stem, "fibers")
    by_match = {key: list(group) for key, group in
                itertools.groupby(fibers, lambda row: identifier(row, ID))}
    same_n = {}
    mean_input = {}
    comparisons = []
    for pair, group in itertools.groupby(matches, lambda row: identifier(row, PAIR)):
        control, force = list(group)
        assert control["core_priority"] == "control" and force["core_priority"] == "force"
        assert not any(int(row["core_gate_disagreements"]) for row in (control,force)) or all(
            int(row["core_gate_disagreements"]) for row in (control,force)
        )
        if not int(force["core_gate_disagreements"]):
            assert all(control[k] == force[k] for k in control if k != "core_priority")
        else:
            assert control["first_core_gate_disagreement"] == force["first_core_gate_disagreement"]
        fallback = identifier(control, ("n", "starter", "p_policy", "s_policy"))
        end = tuple(control[k] for k in ("v","plies","first_P","first_S"))
        if primary:
            baseline[fallback] = end
        else:
            assert baseline[fallback] == end
        comparisons.append([stem, *pair, control["core_D_mask"], force["core_D_mask"],
                            force["core_gate_checks"], force["core_gate_disagreements"],
                            force["first_core_gate_disagreement"],
                            *(int(force[k])-int(control[k]) for k in DELTAS)])
        for match in (control,force):
            n, Y = map(int, (match["n"], match["Y"]))
            same_n.setdefault(n, set()).add(Y)
            assert int(match["tail_floor"]) == math.floor(n / math.log(n)**2)
            D_core = int(match["core_D_mask"], 16)
            core_d = {d for d in range(2,Y+1) if D_core & (1<<(d-2))}
            assert all(x % d or d in core_d for x in core_d for d in range(2,x))
            assert len(core_d) == int(match["core_D"]) == D_core.bit_count()
            assert len(core_d)+int(match["core_U"]) == max(0,Y-1)
            assert int(match["core_gate_disagreements"]) <= int(match["core_gate_checks"])
            data = by_match.pop(identifier(match, ID), [])
            assert [int(row["q"]) for row in data] == list(range(1,Y))
            for row in data:
                q = int(row["q"])
                mask = 1 | sum(1<<(k-1) for k in core_d if k<=q)
                assert int(row["factor_mask"],16) == mask
                assert int(row["core_D_mask"],16) == D_core
                counts = [int(row[k]) for k in ("untouched_p","p_in_D_at_clear","p_in_U_at_clear")]
                assert sum(counts) == prime_counts[n][q]
                assert int(row["untouched_vertices"]) == counts[0]*mask.bit_count()
                assert 0 <= int(row["untouched_v"]) <= int(row["untouched_vertices"])
                assert n > Y*int(match["tail_floor"])
                if primary:
                    key = (n,Y,match["core_D_mask"],q,row["factor_mask"])
                    keep = mean_input.setdefault(key, (counts[0],set()))
                    assert keep[0] == counts[0]
                    keep[1].add(match["starter"])
            aggregate = ("untouched_p", "p_in_D_at_clear", "p_in_U_at_clear",
                         "untouched_vertices", "untouched_v")
            for a in aggregate:
                target = "untouched_fibers" if a == "untouched_p" else a
                assert sum(int(r[a]) for r in data) == int(match[target])
            assert int(match["v"]) == int(match["untouched_v"]) + int(match["remainder_v"])
            assert int(match["remainder_v"]) == int(match["v_at_clear"]) + int(match["remainder_v_after_clear"])
    assert not by_match
    if primary:
        assert tuple(sorted(same_n)) == SCALES
        assert len(matches) == 16 * len(SCALES)
        for n in SCALES:
            assert same_n[n] == {math.floor(math.sqrt(n) / math.log(n)**2)}
    else:
        assert set(same_n) == {100_000, 1_000_000, 10_000_000}
        assert len(matches) == 3 * 3 * 8
        for n in same_n:
            assert same_n[n] == {math.floor(f*math.sqrt(n) / math.log(n)**2) for f in (.5,2,4)}
    return comparisons, mean_input


if __name__ == "__main__":
    primary, sensitivity = sys.argv[1:3]
    cutoffs = {}
    for stem in (primary, sensitivity):
        for row in read(stem, "matches"):
            cutoffs.setdefault(int(row["n"]),set()).add(int(row["Y"]))
    prime_counts = {n: prime_bands(n, ys) for n,ys in cutoffs.items()}
    baseline = {}
    a, mean_input = check(primary, True, prime_counts, baseline)
    b, _ = check(sensitivity, False, prime_counts, baseline)
    headers = "experiment," + ",".join(PAIR) + (
        ",control_D_mask,force_D_mask,force_gate_checks,force_gate_disagreements,"
        "first_gate_disagreement," + ",".join("delta_"+k for k in DELTAS)
    )
    write("matched-contrasts.csv", headers, a+b)
    write("mean-input.csv", "n,Y,core_D_mask,q,factor_mask,untouched_p,board_starters",
          [(*k, n, "".join(sorted(starters))) for k,(n,starters) in sorted(mean_input.items())])
    print(f"{len(a)+len(b)} matched comparisons checked; {len(mean_input)} unique primary mean-input bands")
