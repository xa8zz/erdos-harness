"""Compare independently computed values with the issue, A3, and plain minimax."""

import argparse
import csv
import json
import re
from functools import cache
from pathlib import Path


HERE = Path(__file__).resolve().parent
A3 = HERE.parent / "a3-empirical" / "exact.csv"


def brute(n):
    @cache
    def both(remaining):
        if not remaining:
            return 0, 0
        children = [
            both(tuple(y for y in remaining if x % y and y % x))
            for x in remaining
        ]
        return 1 + max(s for _, s in children), 1 + min(l for l, _ in children)

    return both(tuple(range(2, n + 1)))


def published(issue, comments):
    original = json.loads(issue.read_text())
    if original["html_url"] != "https://github.com/teorth/erdosproblems/issues/708":
        raise ValueError("wrong issue")
    rows = [list(map(int, line.split(","))) for line in original["body"].splitlines()
            if re.fullmatch(r"\d+(?:, *\d+){74}", line.strip())]
    if len(rows) != 2:
        raise ValueError("expected the two original 75-term lists")
    reply, = (c for page in json.loads(comments.read_text()) for c in page
              if c["id"] == 7600236586 and c["user"]["login"] == "weiwenlan")
    tab = {}
    for line in reply["body"].splitlines():
        if line.startswith("|") and line.endswith("|"):
            key, *cells = map(str.strip, line[1:-1].split("|"))
            if key in ("n", "L(n)", "S(n)"):
                tab[key] = list(map(int, cells))
    if tab["n"] != list(range(76, 81)):
        raise ValueError("unexpected extension indices")
    return dict(enumerate(zip(rows[0] + tab["L(n)"], rows[1] + tab["S(n)"], strict=True), 1))


def load(paths, columns):
    result = {}
    for path in paths:
        with path.open() as fp:
            for row in csv.DictReader(fp):
                n = int(row["n"])
                if n in result:
                    raise ValueError(f"duplicate n={n} in {path}")
                result[n] = tuple(int(row[k]) for k in columns)
    return result


def compare(label, expected, actual, indices):
    bad = [(n, expected.get(n), actual.get(n)) for n in indices
           if n not in expected or expected[n] != actual.get(n)]
    if bad:
        raise ValueError(f"{label}: n, expected, actual: {bad}")
    print(f"{label}: {len(indices)} pairs, no differences")


def exports(vals):
    bfiles = []
    for name in ("L.txt", "S.txt"):
        entries = [tuple(map(int, row.split())) for row in (HERE / name).read_text().splitlines()]
        if [i for i, _ in entries] != list(range(1, 201)):
            raise ValueError(f"invalid indices in {name}")
        bfiles.append(dict(entries))
    bvalues = {n: (bfiles[0][n], bfiles[1][n]) for n in range(1, 201)}
    compare("b-files / independent", vals, bvalues, range(1, 201))
    table = {}
    for line in (HERE / "ISSUE_708_SUBMISSION.md").read_text().splitlines():
        match = re.fullmatch(r"\| (\d+)–(\d+) \| ([0-9, ]+) \| ([0-9, ]+) \|", line)
        if match:
            a, b, l, s = match.groups()
            if int(a) != len(table) + 1 or int(b) != int(a) + 9:
                raise ValueError("nonconsecutive draft table rows")
            for n, x, y in zip(range(int(a), int(b)+1), l.split(","), s.split(","), strict=True):
                table[n] = (int(x), int(y))
    compare("issue draft / independent", vals, table, range(1, 201))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--github", type=Path, nargs=2, metavar=("ISSUE", "COMMENTS"))
    parser.add_argument("--solver", type=Path, nargs="+", default=[HERE / "verified.csv"])
    parser.add_argument("--gap", type=Path, nargs="+", default=[HERE / "a3-gap.csv"])
    parser.add_argument("--through", type=int, default=200, choices=range(1, 201), metavar="N")
    parser.add_argument("--brute", type=int, default=22)
    parser.add_argument("--exports", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.brute <= args.through:
        parser.error("require 1 <= brute <= through")
    ref = load([A3], ("L_P", "L_S"))
    if set(ref) != set(range(2, 192)) | {200}:
        raise ValueError("A3 coverage changed")
    vals = load(args.solver, ("L", "S"))
    target = set(range(1, args.through + 1))
    if not target <= vals.keys():
        raise ValueError(f"Missing solver indices {sorted(target - vals.keys())}")
    compare("A3 exact.csv / independent", ref, vals, sorted(target & ref.keys()))
    if args.through >= 192:
        gap = load(args.gap, ("L_P", "L_S"))
        compare("Fresh A3 / independent", gap, vals, range(192, min(args.through, 199) + 1))
    if args.github:
        pub = published(*args.github)
        if set(pub) != set(range(1, 81)) or pub[1] != (0, 0):
            raise ValueError("publication coverage or empty-board value changed")
        compare("Issue 708 / A3 exact.csv", pub, ref, range(2, 81))
        compare("Issue 708 / independent", pub, vals, range(1, min(args.through, 80) + 1))
    plain = {n: brute(n) for n in range(1, args.brute + 1)}
    compare("Unreduced minimax / independent", plain, vals, sorted(plain))
    if args.exports:
        exports(vals)


if __name__ == "__main__":
    main()
