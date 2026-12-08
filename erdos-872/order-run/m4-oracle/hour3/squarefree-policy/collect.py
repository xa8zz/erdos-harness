import argparse
import csv
import itertools
import subprocess
from concurrent.futures import ThreadPoolExecutor


P = ("gain", "log", "sqrt", "block")
S = ("degree", "coupon", "weighted", "mixed")
TRAIN = (1000, 3000, 10000, 30000, 100000, 300000)
HELD = (1000000, 3000000, 10000000)
KEY = "n,B,starter,p_policy,s_policy"
FORMATS = {
    "M": ("matches", KEY + ",board,v,plies,first_P,first_S,switch_ply,switch_assigned"),
    "R": ("ranks", KEY + ",rank,board,P_points,S_points"),
    "H": ("phases", KEY + ",from_pct,to_pct,P_plies,S_plies,P_points,S_points,"
          "P_primes,S_primes,P_prime_moves,S_prime_moves"),
}


def write(filename, cols, rows):
    with open(filename, "w", newline="") as handle:
        output = csv.writer(handle, lineterminator="\n")
        output.writerow(cols.split(","))
        output.writerows(rows)


def sort_key(row):
    return (int(row[0]), int(row[1]), *row[2:5], int(row[5]))


def grid(binary, cases, jobs, stem):
    def execute(case):
        result = subprocess.run([binary, *map(str,case)], check=True, text=True,
                                stdout=subprocess.PIPE)
        return list(csv.reader(result.stdout.splitlines()))

    output = {tag: [] for tag in FORMATS}
    with ThreadPoolExecutor(max_workers=jobs) as executor:
        for result in executor.map(execute, cases):
            for tag, *row in result:
                assert len(row) == len(FORMATS[tag][1].split(","))
                output[tag].append(row)
    for tag, (name, cols) in FORMATS.items():
        write(f"{stem}-{name}.csv", cols, sorted(output[tag], key=sort_key))


def run(args):
    starters = "PS" if args.starter == "both" else args.starter
    ns = args.n or (TRAIN if args.round == "train" else HELD)
    cases = ((n, args.cutoff, who, p, "all") for n,who,p in itertools.product(ns,starters,P))
    grid(args.binary, cases, args.jobs, args.stem)


def exact_cases(args):
    with open(args.cases, newline="") as handle:
        rows = csv.reader(handle)
        assert next(rows) == KEY.split(",")
        cases = list(rows)
    grid(args.binary, cases, args.jobs, args.stem)


def merge(args):
    for tag, (name, cols) in FORMATS.items():
        output = []
        for shard in args.shards:
            with open(f"{shard}-{name}.csv", newline="") as handle:
                rows = csv.reader(handle)
                assert next(rows) == cols.split(",")
                output.extend(rows)
        keys = [tuple(row[:(5 if tag=="M" else 6)]) for row in output]
        assert len(set(keys)) == len(keys)
        write(f"{args.stem}-{name}.csv", cols, sorted(output,key=sort_key))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    action = parser.add_subparsers(required=True)
    play = action.add_parser("grid")
    play.set_defaults(fn=run)
    play.add_argument("binary")
    play.add_argument("stem")
    play.add_argument("round", choices=("train","held"))
    play.add_argument("--starter", choices=("P","S","both"), default="both")
    play.add_argument("--n", type=int, nargs="+")
    play.add_argument("--cutoff", default="default")
    play.add_argument("--jobs", type=int, default=1)
    case = action.add_parser("cases")
    case.set_defaults(fn=exact_cases)
    case.add_argument("binary")
    case.add_argument("stem")
    case.add_argument("cases")
    case.add_argument("--jobs", type=int, default=1)
    combine = action.add_parser("merge")
    combine.set_defaults(fn=merge)
    combine.add_argument("stem")
    combine.add_argument("shards", nargs="+")
    args = parser.parse_args()
    args.fn(args)
