#!/usr/bin/env python3
"""Run paired complete native games with the same finite packet fixture."""

import argparse
import csv
from itertools import zip_longest
import json
from pathlib import Path
import subprocess

from fixtures import Fixture
from packets import Planner


ROLES = ("packet", "P_fallback", "root", "exterior_low", "exterior_high", "service", "S_fallback", "forced")


def read(p):
    line = p.stdout.readline()
    if not line:
        raise RuntimeError(f"worker closed output; exit={p.wait()}")
    return line.strip()


def command(p, msg):
    p.stdin.write(f"{msg}\n")
    p.stdin.flush()
    line = read(p)
    fields = line.split()
    if fields[0] == "E":
        return None
    if fields[0] == "B":
        return int(fields[1])
    if fields[0] != "M":
        raise RuntimeError(line)
    _, x, role, exact, band, *removed = fields
    return int(x), role, bool(int(exact)), int(band), list(map(int, removed))


def run_one(binary, f, starter, variant, trace):
    with subprocess.Popen(
        [str(binary), str(f.n), starter, variant, str(trace)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1,
    ) as p:
        try:
            p.stdin.write(str(len(f.targets)) + " " + " ".join(map(str, f.targets)) + "\n")
            p.stdin.flush()
            ready = read(p).split()
            assert ready[0] == "I"
            lo, hi, hi_assignment, prime_root, sqrt, cutoff, above_slots, target_roots = map(int, ready[1:])
            first = command(p, "s") if starter == "S" else None
            planner = Planner(f, first[0] if first else None)
            if first:
                planner.observe(first, True)
            while planner.root.step(lambda y: command(p, f"p {y}")) is not None:
                reply = command(p, "s")
                if reply is None:
                    break
                planner.observe(reply, True)
            p.stdin.write("f\n")
            p.stdin.flush()
            line = read(p)
            assert line.startswith("F "), line
            values = json.loads(line[2:])
            assert p.wait() == 0
        except BaseException:
            p.kill()
            raise
    assert len(planner.live) == values["targets_at_fallback"]
    assert sum(values[r][1] for r in ROLES) == len(f.targets)
    base = dict(
        family=f.kind, N=f.n, starter=starter, variant=variant,
    )
    main = dict(
        **base, targets=len(f.targets), q=len(f.qs), all_q=f.available_q, tag=planner.tag,
        root_prime_cover=prime_root, exterior_low_cover=lo, exterior_high_cover=hi,
        exterior_high_ticket_cover=hi_assignment, exterior_high_cover_slots=above_slots,
        target_root_cones=target_roots, sqrt=sqrt, worker_cutoff=cutoff,
        plies=values["plies"], prefix_plies=values["prefix_plies"],
        targets_at_fallback=len(planner.live), exact=sum(values[r][3] for r in ROLES),
        scheduled_exact=sum(v for (*_, typ), v in planner.dead_by_stage.items() if typ == "exact"),
        first_omitted_ply=values["switch_ply"], first_omitted_move=values["switch_x"],
        normal_entries=values["normal_entries"], premature_entries=values["premature_entries"],
    )
    for name in ("nonempty_cells", "fat_cells", "fat_actual", "virtual", "packet_type_0", "packet_type_1",
                 "routes_open", "prohibited_child"):
        main[name] = planner.stats[name]
    roles = [
        dict(**base, role=r, moves=v[0], targets_removed=v[1], shell_removed=v[2], chain_exact=v[3],
             target_positive_moves=v[4], shell_positive_moves=v[5])
        for r in ROLES for v in [values[r]]
    ]
    stages = [
        dict(**base, role=r, stage=s, outcome=k, count=v)
        for (r, s, k), v in sorted(planner.dead_by_stage.items())
    ]
    stages.extend(
        dict(**base, role=r, stage=s, outcome=k, count=v)
        for (r, s, k), v in sorted(planner.exposures.items())
    )
    events = []
    with trace.open() as stream:
        for ply, row in enumerate(csv.reader(stream), 1):
            x, role, band, chain, exact, upper, live_chain = map(int, row)
            if role == 4:
                events.append(dict(**base, ply=ply, move=x, band=band, targets_removed=chain, chain_exact=exact,
                                   shell_removed=upper, live_chain_before=live_chain,
                                   during_packet_schedule=ply <= main["prefix_plies"]))
    slots = []
    with Path(str(trace) + ".slots").open() as stream:
        for ply, d, y, role, before, after, is_exact in csv.reader(stream):
            d, y = int(d), int(y)
            relation = "selected" if d == y else "preempted" if y % d == 0 else "erased_by_divisor"
            slots.append(dict(**base, ply=int(ply), slot=d, by_move=y, role=role, relation=relation,
                              live_incident_before=int(before), live_incident_after=int(after),
                              by_exact_target=bool(int(is_exact))))
    planner.parts.cache_clear()
    return main, roles, stages, events, slots


def common_prefix(trace_full, trace_control, full, control):
    with trace_full.open() as a, trace_control.open() as b:
        shared = 0
        for p, q in zip_longest(csv.reader(a), csv.reader(b)):
            if p != q:
                assert p is not None and q is not None
                assert len(p) == len(q) == 7 and p[1] == "4", (shared, p, q)
                assert shared + 1 == control["first_omitted_ply"], (shared, control)
                assert int(p[0]) == control["first_omitted_move"], (p, control)
                return shared, int(p[0]), int(q[0])
            shared += 1
    assert shared == full["plies"] == control["plies"] and control["first_omitted_ply"] == 0
    return shared, 0, 0


def write(path, rows, columns=None):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns or list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("binary", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--sizes", default="1000000,2000000,5000000,10000000")
    ap.add_argument("--families", default="large-q,stress-q,early-q")
    ap.add_argument("--q-cap", type=int, default=192, help="0 means all eligible q primes")
    cfg = ap.parse_args()
    cfg.out.mkdir(parents=True, exist_ok=True)
    games, roles, stages, events, slots, paired = [], [], [], [], [], []
    for family in cfg.families.split(","):
        if family not in ("large-q", "stress-q", "early-q"):
            raise ValueError(family)
        for n in map(int, cfg.sizes.split(",")):
            f = Fixture(n, family, cfg.q_cap)
            for starter in "PS":
                traces = [cfg.out / f"{family}-{n}-{starter}-{v}.trace" for v in ("full", "control")]
                pair = []
                for variant, trace in zip(("full", "control"), traces):
                    a, b, c, d, e = run_one(cfg.binary.resolve(), f, starter, variant, trace)
                    pair.append(a)
                    games.append(a)
                    roles.extend(b)
                    stages.extend(c)
                    events.extend(d)
                    slots.extend(e)
                shared, full_move, control_move = common_prefix(*traces, *pair)
                paired.append(dict(
                    family=family, N=n, starter=starter, q=len(f.qs), targets=len(f.targets),
                    common_plies=shared, first_full=full_move, first_control=control_move,
                    full_plies=pair[0]["plies"], control_plies=pair[1]["plies"],
                    full_exact=pair[0]["exact"], control_exact=pair[1]["exact"],
                    full_packet_exact=pair[0]["scheduled_exact"], control_packet_exact=pair[1]["scheduled_exact"],
                ))
                print(paired[-1], flush=True)
    write(cfg.out / "games.csv", games)
    write(cfg.out / "roles.csv", roles)
    write(cfg.out / "stages.csv", stages)
    write(cfg.out / "paired.csv", paired)
    write(cfg.out / "exterior-events.csv", events, (
        "family", "N", "starter", "variant", "ply", "move", "band", "targets_removed", "chain_exact",
        "shell_removed", "live_chain_before", "during_packet_schedule",
    ))
    write(cfg.out / "cover-slots.csv", slots, (
        "family", "N", "starter", "variant", "ply", "slot", "by_move", "role", "relation",
        "live_incident_before", "live_incident_after", "by_exact_target",
    ))


if __name__ == "__main__":
    main()
