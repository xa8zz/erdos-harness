#!/usr/bin/env python3
"""Summarize complete matched continuations without treating them as minimax."""

import argparse
from collections import defaultdict
import csv
from math import log
from pathlib import Path


NAMES = {
    "base": (
        "N B starter P_rule tie vertices isolated initial_edges interaction_plies S_interaction "
        "bank_at_tail isolated_tail coupon_score best_score best_move best_S_turn"
    ),
    "reply": (
        "N B starter P_rule tie S_turn prefix_plies prefix_hash bank_before live_before edges_before "
        "coupon_move move sources live_coupon hot_coface hot_faces current_max_killed S_removed "
        "P_reply P_banked phi2 phi8 phi32 score gain"
    ),
    "pair": (
        "N B starter P_rule tie first_hash second_hash first_coupon first_move first_sources P_reply "
        "second_coupon second_move second_sources second_P_reply second_S_removed first_phi2 second_phi2 "
        "coupon_score first_only_score both_score total_gain second_gain S_turn"
    ),
    "adapt": (
        "N B starter P_rule tie method S_turn prefix_plies prefix_hash bank_before live_before edges_before "
        "candidate_count coupon_move move sources coupon_S_removed chosen_S_removed coupon_P_reply chosen_P_reply "
        "coupon_P_banked chosen_P_banked coupon_phi32 chosen_phi32 coupon_tail_score chosen_tail_score gain"
    ),
    "adapt-base": (
        "N B starter P_rule tie method vertices isolated checks changes coupon_score adaptive_score gain "
        "interaction_plies bank_at_tail isolated_tail"
    ),
    "beam": "N B starter P_rule tie depth branches states coupon_score beam_score gain S_path",
    "switch": (
        "N B starter P_rule tie S_continuation S_turn prefix_plies prefix_hash bank_before live_before "
        "edges_before coupon_move switched_move S_removed P_reply P_banked coupon_score switched_score gain"
    ),
    "refresh": (
        "N B starter S_turn prefix_plies prefix_hash bank_before live_before edges_before initial_edges "
        "ticketed_faces new_ticketed_faces coupon_move refreshed_move coupon_score refreshed_score gain"
    ),
    "cutoff": (
        "N live_after_3 edges_after_3 ticketed_faces new_ticketed_faces stale_B2_score rebuilt_score "
        "fresh_B3_P_score gain"
    ),
    "cutoff-control": (
        "N P_rule tie live_after_3 edges_after_3 ticketed_faces new_ticketed_faces stale_B2_score rebuilt_score "
        "fresh_B3_P_score gain"
    ),
    "periodic": (
        "N B starter refresh_count newly_ticketed_total coupon_score refreshed_score gain interaction_plies "
        "bank_at_tail isolated_tail"
    ),
    "refresh-cut": (
        "N B starter method S_turn prefix_plies prefix_hash edges_before live_before ticketed_faces new_ticketed_faces "
        "before_move refreshed_move before_forecast refreshed_forecast applied"
    ),
    "refresh-path": (
        "N B starter method checkpoints refresh_count newly_ticketed_total coupon_score refreshed_score gain"
    ),
    "refresh-split": (
        "N B starter method S_turn prefix_plies prefix_hash edges_before ticketed_faces new_ticketed_faces "
        "coupon_move refreshed_move coupon_score refreshed_score gain"
    ),
    "refresh-audit-split": (
        "N B starter S_turn prefix_plies prefix_hash new_ticketed_faces before_forecast support_forecast "
        "price_forecast refreshed_forecast"
    ),
}
STR = {"starter", "P_rule", "tie", "sources", "first_sources", "second_sources", "method", "S_path", "S_continuation"}
KEYS = ("N", "B", "starter", "P_rule", "tie")


def raw(path):
    with path.open() as stream:
        for row in csv.reader(stream):
            kind, *vals = row
            cols = NAMES[kind].split()
            if kind == "pair" and len(vals) == len(cols) - 1:
                vals.append("0")
            if len(vals) != len(cols):
                raise ValueError((path, row))
            yield kind, {k: v if k in STR else int(v) for k, v in zip(cols, vals)}


def section(root, name, kind):
    p = root / name if name else root
    return [r for f in sorted(p.glob("[0-9]*-*.csv")) for k, r in raw(f) if kind == k]


def group(rows, keys):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[k] for k in keys)].append(row)
    return groups


def emit(path, rows):
    if not rows:
        return
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def local_alpha(n1, l1, n2, l2):
    return -(log(l2 / n2) - log(l1 / n1)) / (log(log(n2)) - log(log(n1)))


def fmt(x):
    return f"{x:.9f}"


def fits(rows):
    for _, rs in group(rows, ("B", "starter", "P_rule", "tie")).items():
        previous = None
        for r in sorted(rs, key=lambda row: row["N"]):
            n, l, t = (r[k] for k in ("N", "coupon_score", "best_score"))
            yield dict(
                **r, automatic_B=int(log(log(n))),
                coupon_fraction_N=fmt(l / n), reply_fraction_N=fmt(t / n),
                coupon_fraction_kernel=fmt(l / r["vertices"]), reply_fraction_kernel=fmt(t / r["vertices"]),
                isolated_floor=r["isolated"] // 2,
                coupon_scaled_5over8=fmt(l / n * log(n) ** .625),
                reply_scaled_5over8=fmt(t / n * log(n) ** .625),
                coupon_alpha="" if not previous else fmt(local_alpha(previous["N"], previous["coupon_score"], n, l)),
                reply_alpha="" if not previous else fmt(local_alpha(previous["N"], previous["best_score"], n, t)),
            )
            previous = r


def best_reply(rs):
    base, = [r for r in rs if r["move"] == r["coupon_move"]]
    best = min(rs, key=lambda r: (r["score"], r["move"] != r["coupon_move"], r["move"]))
    assert best["score"] <= base["score"] and base["gain"] == 0
    assert len({r["prefix_hash"] for r in rs}) == 1
    return base, best


def summarize_replies(rows, exhaustive=False):
    for key, rs in group(rows, (*KEYS, "S_turn")).items():
        c, b = best_reply(rs)
        r = dict(
            **dict(zip((*KEYS, "S_turn"), key)), prefix_plies=b["prefix_plies"], live_before=b["live_before"],
            edges_before=b["edges_before"], candidates=len(rs), coupon_move=c["move"], best_move=b["move"],
            best_sources=b["sources"], coupon_score=c["score"], best_score=b["score"], gain=b["gain"],
            same_best_score=sum(r["score"] == b["score"] for r in rs), coupon_S_removed=c["S_removed"],
            best_S_removed=b["S_removed"], coupon_P_reply=c["P_reply"], best_P_reply=b["P_reply"],
            coupon_P_banked=c["P_banked"], best_P_banked=b["P_banked"],
        )
        if exhaustive:
            menu = [a for a in rs if a["sources"] not in ("other", "isolated")]
            alias, = [a for a in rs if a["sources"] == "isolated"]
            r.update(best_menu_score=min(a["score"] for a in menu), isolated_move=alias["move"],
                     isolated_score=alias["score"])
        else:
            simple = [a for a in rs if any(t.startswith(("coupon", "least", "up")) for t in a["sources"].split("+"))]
            r["best_simple_score"] = min(a["score"] for a in simple)
            r["gain_over_simple"] = r["best_simple_score"] - b["score"]
            for k in ("phi2", "phi8", "phi32"):
                predicted = min(rs, key=lambda a: (a[k], a["move"] != a["coupon_move"], a["move"]))
                r[f"{k}_choice"] = predicted["move"]
                r[f"{k}_regret"] = predicted["score"] - b["score"]
                r[f"winner_minus_coupon_{k}"] = b[k] - c[k]
        yield r


def summarize_pairs(rows):
    for key, rs in group(rows, (*KEYS, "S_turn")).items():
        r1 = min(rs, key=lambda r: (r["first_only_score"], r["first_move"] != r["first_coupon"], r["first_move"]))
        r2 = min(rs, key=lambda r: (r["both_score"], r["first_move"] != r["first_coupon"],
                                    r["second_move"] != r["second_coupon"], r["first_move"], r["second_move"]))
        yield dict(
            **dict(zip((*KEYS, "S_turn"), key)), pairs=len(rs), coupon_score=r2["coupon_score"],
            best_first_only_score=r1["first_only_score"], best_first_only_move=r1["first_move"],
            best_paired_score=r2["both_score"], paired_first_move=r2["first_move"],
            paired_second_move=r2["second_move"], total_gain=r2["total_gain"],
            gain_over_first_only=r1["first_only_score"] - r2["both_score"],
        )


def summarize_switches(rows, base):
    initial = {tuple(r[k] for k in KEYS): r["initial_edges"] for r in base}
    picked = []
    for rs in group(rows, (*KEYS, "S_continuation")).values():
        best = min(rs, key=lambda r: (r["switched_score"], r["S_turn"]))
        n, cut = best["N"], best["switched_score"]
        edges = initial[tuple(best[k] for k in KEYS)]
        picked.append(dict(**best, checkpoints=len(rs), edge_fraction=fmt(best["edges_before"] / edges),
                           switched_scaled_5over8=fmt(cut / n * log(n) ** .625)))
    for rs in group(picked, (*KEYS[1:], "S_continuation")).values():
        previous = None
        for r in sorted(rs, key=lambda row: row["N"]):
            yield dict(**r, switched_alpha="" if previous is None else fmt(local_alpha(
                previous["N"], previous["switched_score"], r["N"], r["switched_score"],
            )))
            previous = r


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("raw", type=Path)
    ap.add_argument("out", type=Path)
    cfg = ap.parse_args()
    raw_dir, out = cfg.raw, cfg.out
    out.mkdir(parents=True, exist_ok=True)
    base = section(raw_dir, "", "base")
    rows = section(raw_dir, "", "reply")
    emit(out / "completed.csv", list(fits(base)))
    emit(out / "replies.csv", rows)
    emit(out / "snapshots.csv", list(summarize_replies(rows)))
    exhaustive = section(raw_dir, "exhaust", "reply")
    emit(out / "exhaustive.csv", list(summarize_replies(exhaustive, exhaustive=True)))
    pairs = section(raw_dir, "paired", "pair")
    emit(out / "paired-options.csv", pairs)
    emit(out / "paired.csv", list(summarize_pairs(pairs)))
    emit(out / "adaptive.csv", section(raw_dir, "adapt", "adapt"))
    emit(out / "adaptive-completed.csv", section(raw_dir, "adapt", "adapt-base"))
    emit(out / "beam.csv", section(raw_dir, "beam", "beam"))
    switches = section(raw_dir, "switches", "switch")
    emit(out / "switches.csv", switches)
    emit(out / "best-switches.csv", list(summarize_switches(switches, base)))
    emit(out / "refresh.csv", section(raw_dir, "refresh", "refresh"))
    emit(out / "periodic-refresh.csv", section(raw_dir, "periodic", "periodic"))
    emit(out / "refresh-cuts.csv", section(raw_dir, "selective", "refresh-cut"))
    emit(out / "refresh-paths.csv", section(raw_dir, "selective", "refresh-path"))
    emit(out / "refresh-mechanisms.csv", section(raw_dir, "split", "refresh-split"))
    emit(out / "refresh-audit-mechanisms.csv", section(raw_dir, "audit-split", "refresh-audit-split"))
    cutoff = raw_dir / "cutoff-refresh.csv"
    if cutoff.exists():
        emit(out / "cutoff-refresh.csv", [r for k, r in raw(cutoff) if k == "cutoff"])
    cutoff_control = raw_dir / "cutoff-controls.csv"
    if cutoff_control.exists():
        emit(out / "cutoff-controls.csv", [r for k, r in raw(cutoff_control) if k == "cutoff-control"])
    sensitivity = section(raw_dir, "sensitivity", "reply")
    emit(out / "sensitivity.csv", list(summarize_replies(sensitivity)))
    print(f"{len(base)} completed base matches; {len(rows)} shared-state options; "
          f"{len(exhaustive)} exhaustive replies; {len(pairs)} pairs")


if __name__ == "__main__":
    main()
