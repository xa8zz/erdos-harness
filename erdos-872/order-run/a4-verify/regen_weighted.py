"""Replay Mira's two sweep proofs with arbitrary integral root weights.

The generated modules are ordinary readable Lean files; regeneration is not
needed for a build. The pinned SHA prevents line selection against new text.
"""

from hashlib import sha256
from pathlib import Path

here = Path(__file__).resolve().parent
src = (here.parent / "refs" / "mira_pr8872_872.lean").read_bytes()
assert sha256(src).hexdigest() == "f4b70f826b267fba0cc14b79f968480c9af7e892ae1d80c890df7213fb5ccaa2"
lines = src.decode().splitlines()
out = here / "lean" / "OrderAudit"


def replay(name, lo, hi, imported):
    rendered = [
        *lines[:15],
        f"import {imported}",
        "",
        "/-! Weighted adaptation of the pinned formal-conjectures#8872 root sweep.",
        "Regenerate with `python3 regen_weighted.py`. The actual local board",
        "`N / r` in `V` and the imported game invariants are unchanged. -/",
        "",
        "noncomputable section",
        "namespace OrderAudit.Weighted",
        "open Erdos872 Erdos872.PartsIDisproof Filter Finset",
        "variable {N : ℕ} {M : ℝ} {W : ℕ → ℕ}",
        "",
    ]
    for i in range(lo, hi+1):
        line = lines[i-1]
        if line.startswith("@[category"):
            continue
        if i in (2682, 2694, 2700, 2706):
            line = line.replace("(N : ℕ)", "(W : ℕ → ℕ)")
        # The only unmodified quotients in these two proof bodies are the
        # real local V-boards, never their drafting weights.
        for tag in ("r", "r₀"):
            line = line.replace(f"V (b + 1) (N / {tag})", f"V (b + 1) (ACTUAL/{tag})")
        line = line.replace("N / r", "W r").replace("ACTUAL/", "N / ")
        for fn in ("maxW", "potShort", "potProl", "potOpen"):
            line = line.replace(f"{fn} N ", f"{fn} W ")
        rendered.append(line)
    rendered += ["", "end OrderAudit.Weighted", "end", ""]
    (out / (name + ".lean")).write_text("\n".join(rendered))


replay("WeightedCore", 2681, 2752, "FormalConjectures.ErdosProblems.«872»")
replay("WeightedPlay", 2782, 3330, "OrderAudit.WeightedCore")
replay("WeightedOpen", 3373, 3598, "OrderAudit.WeightedPlay")
