"""Kernel-check the .551 witness produced by wave1.py."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def main():
    if not __debug__:
        raise SystemExit("The certificate requires Python assertions; remove -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path, help="fresh wave1.551.json")
    args = parser.parse_args()
    data = json.loads(args.result.read_text())
    assert data["exponent"] == ".551"
    witness = data["matrix_head"]
    rows, v = witness["matrix"], witness["vector"]
    assert len(rows) == len(v) == 97
    assert all(type(x) is int and x >= 0 for row in [*rows, v] for x in row)
    definitions = "\n".join(f"def row{i} : List ℕ := {row}" for i, row in enumerate(rows))
    names = ", ".join(f"row{i}" for i in range(len(rows)))
    here = Path(__file__).resolve().parent
    lake = here.parent.parent / "a4-verify/lean"
    subprocess.run(["lake", "build", "OrderAudit.Transfer"], cwd=lake, check=True)
    with tempfile.TemporaryDirectory() as temp:
        file = Path(temp) / "Matrix551.lean"
        file.write_text(f"""import OrderAudit.Transfer

/-! The .551 row comparison for freshly generated coefficients. -/

namespace OrderAudit.Transfer

set_option maxRecDepth 65536
set_option maxHeartbeats 4000000

{definitions}

def matrix551 : List (List ℕ) := [{names}]
def vector551 : List ℕ := {v}

theorem certificate551 :
    witnessCheck 10000000000000 matrix551 vector551 = true := by decide +kernel

#print axioms certificate551

end OrderAudit.Transfer
""")
        subprocess.run(["lake", "env", "lean", "-s65536", "-DwarningAsError=true", str(file)],
                       cwd=lake, check=True)


if __name__ == "__main__":
    main()
