import argparse
import csv
import itertools
import math
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


KEY = "n,Y,starter,p_policy,s_policy,core_priority"
MATCH = KEY + (
    ",tail_floor,v,plies,first_P,first_S,clear_ply,next_at_clear,live_at_clear,"
    "v_at_clear,core_D_mask,core_D,core_U,P_core_claim_plies,S_core_claim_plies,"
    "S_core_choices,core_gate_checks,core_gate_disagreements,first_core_gate_disagreement,"
    "untouched_fibers,p_in_D_at_clear,p_in_U_at_clear,"
    "untouched_vertices,untouched_v,remainder_v,remainder_v_after_clear"
)
FIBER = KEY + (
    ",q,core_D_mask,factor_mask,untouched_p,p_in_D_at_clear,p_in_U_at_clear,"
    "untouched_vertices,untouched_v"
)
SCALES = (1_000, 3_000, 10_000, 30_000, 100_000, 300_000, 1_000_000, 3_000_000, 10_000_000)


def write(path, header, rows):
    with open(path, "w", newline="") as handle:
        output = csv.writer(handle, lineterminator="\n")
        output.writerow(header.split(","))
        output.writerows(rows)


def key(row):
    return (int(row[0]), int(row[1]), *row[2:6], int(row[6]))


def run(args):
    def evaluate(case):
        n, y, who, p, s = case
        command = [args.binary, str(n), str(y), who, p, s, "both"]
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
        lines = list(csv.reader(result.stdout.splitlines()))
        actual_y = int(lines[0][2])
        assert len(lines) == 2 * max(1, actual_y)
        assert sum(line[0] == "M" for line in lines) == 2
        return lines

    policies = list(itertools.product(("raw", "tail"), repeat=2))
    starters = "PS" if args.starter == "both" else args.starter
    cases = []
    for n in args.n or SCALES:
        if args.sensitivity:
            cutoffs = sorted({math.floor(f * math.sqrt(n) / math.log(n)**2) for f in (.5, 2, 4)})
            cases.extend((n, y, w, p, p) for y, w, p in itertools.product(cutoffs, starters, ("raw", "tail")))
        else:
            cases.extend((n, "default", w, p, s) for w, (p,s) in itertools.product(starters, policies))

    matches, fibers = [], []
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        for lines in executor.map(evaluate, cases):
            for tag, *row in lines:
                assert len(row) == len((MATCH if tag == "M" else FIBER).split(","))
                (matches if tag == "M" else fibers).append(row)
    write(args.stem + "-matches.csv", MATCH, sorted(matches, key=key))
    write(args.stem + "-fibers.csv", FIBER, sorted(fibers, key=key))


def merge(args):
    for suffix, header in (("matches", MATCH), ("fibers", FIBER)):
        rows = []
        for stem in args.shards:
            with Path(f"{stem}-{suffix}.csv").open(newline="") as handle:
                reader = csv.reader(handle)
                assert next(reader) == header.split(",")
                rows.extend(reader)
        keys = [tuple(row[:6] if suffix == "matches" else row[:7]) for row in rows]
        assert len(set(keys)) == len(rows), f"duplicate {suffix} rows"
        write(args.stem + f"-{suffix}.csv", header, sorted(rows, key=key))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    actions = parser.add_subparsers(required=True)
    play = actions.add_parser("run")
    play.set_defaults(fn=run)
    play.add_argument("binary")
    play.add_argument("stem")
    play.add_argument("--starter", choices=("P", "S", "both"), default="both")
    play.add_argument("--n", type=int, nargs="+")
    play.add_argument("--jobs", type=int, default=1)
    play.add_argument("--sensitivity", action="store_true")
    combine = actions.add_parser("merge")
    combine.set_defaults(fn=merge)
    combine.add_argument("stem")
    combine.add_argument("shards", nargs="+")
    args = parser.parse_args()
    args.fn(args)
