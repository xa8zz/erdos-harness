"""Extract A2's rigorously rounded matrix; have Lean check exact integer row comparisons."""

from fractions import Fraction
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from argparse import ArgumentParser
import sys

here = Path(__file__).resolve().parent
ap = ArgumentParser()
ap.add_argument("--latest", action="store_true", help="export the 49-type c=.55 matrix instead")
latest = ap.parse_args().latest
ref = "ff73513" if latest else "f3a49b6"
suffix = "550" if latest else "545"
with TemporaryDirectory() as d:
    for f in ("transfer_certificate", "pair_coupon_certificate", "coupon_certificate",
              "buchstab_certificate"):
        (Path(d)/(f+".py")).write_bytes(check_output(
            ["git", "show", f"{ref}:erdos-872/order-run/a2-upper/{f}.py"], cwd=here))
    if latest:
        (Path(d)/"rich_prefix.cpp").write_bytes(check_output(
            ["git", "show", f"{ref}:erdos-872/order-run/a2-upper/rich_prefix.cpp"], cwd=here))
    sys.path.insert(0, d)
    import transfer_certificate as a
    c, mesh = Fraction(int(suffix), 1000), 100000
    g, h = a.omega_cells(mesh, 9), a.euler_box()
    old = a.certify(c, 500, g, h, mesh)
    b = a.Box(*a.interval(c, mesh, 9, g, h))
    M = a.Box(b.a/(1+b.a), b.b/(1+b.b))
    caps = a.lower_cap_table(c, 30000 if latest else 4500, M, a.Box(*a.prime_moment(c)))
    gain = a.savings(c, 3000, caps, True, True) if latest else a.savings(c, 660, caps, True)
    B, _ = a.matrix(c, 3072 if latest else 720, 48 if latest else 12, old.b - gain - a.tilted_prime(c).a)
    ratio, v = a.ratio(B)
    assert ratio < 2
    dest = here/"lean"/"OrderAudit"/f"Matrix{suffix}.lean"
    rows = ",\n  ".join(map(str, B))
    dest.write_text(f"""import OrderAudit.Transfer

/-! Exact finite matrix witness for the .{suffix} type transfer. The derivation
of the analytic entry enclosures is in A2, not in this declaration. -/

namespace OrderAudit.Transfer

set_option maxRecDepth 16384
set_option maxHeartbeats 4000000

def matrix{suffix} : List (List ℕ) := [
  {rows}]

def vector{suffix} : List ℕ := {v}

theorem certificate{suffix} : witnessCheck {a.Q} matrix{suffix} vector{suffix} = true := by decide

end OrderAudit.Transfer
""")
    print(f"exported exact {len(v)}×{len(v)} upper matrix; maximum row ratio:", ratio)
