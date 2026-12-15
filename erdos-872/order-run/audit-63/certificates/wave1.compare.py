#!/usr/bin/env python3
"""Post-hoc comparison with fresh A2 CLI output and A4's historical exports."""

import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

from wave1 import CASES, digest, show, verify


PIN = "cf8a8df60a271d836cdeb2d5b27dd78871b9a529"


def load(out, case):
    return json.loads((out/f"wave1{case}.json").read_text())


def original_clis(repo, out):
    directory = repo/"erdos-872/order-run/a2-upper"
    commands = [
        ("buchstab_certificate.py", ".3434", ".3435"),
        ("buchstab_certificate.py", "--prime-phase", ".431"),
        ("coupon_certificate.py", ".5019"),
        ("pair_coupon_certificate.py", ".53", "--grid", "360"),
        ("transfer_certificate.py", ".545", "--prefix-grid", "660"),
        ("transfer_certificate.py", ".55", "--rich-prefix", "--prefix-grid", "3000",
         "--cap-grid", "30000", "--grid", "3072", "--bins", "48"),
        ("transfer_certificate.py", ".551", "--rich-prefix", "--prefix-grid", "4800",
         "--cap-grid", "48000", "--grid", "4608", "--bins", "96"),
    ]
    with out.open("w") as sink:
        for args in commands:
            subprocess.run(["python3", "-B", *args], cwd=directory, stdout=sink, check=True)


def compare_clis(log, out):
    text = log.read_text()
    limits = re.findall(r"maximum ratio upper ([^ ]+) strictly below 2: True", text)
    vectors = re.findall(r"positive integer witness (\[[^\n]+\])", text)
    assert len(limits) == len(vectors) == 3
    for case, limit, raw in zip(CASES[-3:], limits, vectors, strict=True):
        cert = load(out, case)["matrix_head"]
        v = ast.literal_eval(raw)
        ratio, row, margins = verify(cert["matrix"], v)
        assert v == cert["vector"]
        assert float(ratio) == float(limit)
        print(case, "fresh original CLI vector on independently regenerated B:",
              show(ratio), "row", row, "min margin", min(margins), "vector SHA-256", digest(v))
    shifted = re.search(r"prime-phase coefficient before half-draft <= ([^ ]+)", text).group(1)
    pair = re.search(r"improved multiplier <= ([^ ]+)", text).group(1)
    gamma = re.search(r"multiplier \([^,]+, ([^)]+)\) strictly below 2: True", text).group(1)
    for case, value in zip(CASES[1:4], [shifted, gamma, pair], strict=True):
        cert = load(out, case)
        end = cert["gamma"][1] if case == ".5019" else cert["upper"]
        assert float(F(end)) == float(value)
    for case, key in ((".3434", "transform"), (".3435", "neighbor_transform")):
        raw = re.search(rf"^{re.escape(case)} B\(c\) in (\([^)]+\))", text, re.M).group(1)
        assert tuple(float(F(v)) for v in load(out, ".3434")[key]) == ast.literal_eval(raw)
    print("All original CLI signs/endpoints agree at CLI precision.")


def compare_exports(repo):
    a4 = repo/"erdos-872/order-run/a4-verify"
    exporter = a4/"export_transfer.py"
    env = dict(os.environ, GIT_DIR=str(repo/".git"), PYTHONDONTWRITEBYTECODE="1")
    for suffix, args in (("545", []), ("550", ["--latest"])):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            (tmp/exporter.name).write_bytes(exporter.read_bytes())
            target = tmp/"lean/OrderAudit"/f"Matrix{suffix}.lean"
            target.parent.mkdir(parents=True)
            stdout = subprocess.check_output(["python3", "-B", str(tmp/exporter.name), *args],
                                             env=env, text=True)
            raw = target.read_bytes()
            assert raw == (a4/"lean/OrderAudit"/target.name).read_bytes()
            print(target.name, "historical replay byte-for-byte", hashlib.sha256(raw).hexdigest(),
                  stdout.splitlines()[-1])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--fresh-clis", type=Path, help="rerun all original commands into this fresh log")
    p.add_argument("--source-log", type=Path, help="use already-fresh A2 CLI log for comparison only")
    p.add_argument("--skip-exports", action="store_true")
    a = p.parse_args()
    repo = a.repo.resolve()
    subprocess.run(["git", "diff", "--exit-code", PIN, "--", "erdos-872/order-run/a2-upper",
                    "erdos-872/order-run/a4-verify"], cwd=repo, check=True)
    if a.fresh_clis:
        original_clis(repo, a.fresh_clis)
    if a.fresh_clis or a.source_log:
        compare_clis(a.fresh_clis or a.source_log, a.out)
    if not a.skip_exports:
        compare_exports(repo)


if __name__ == "__main__":
    main()
