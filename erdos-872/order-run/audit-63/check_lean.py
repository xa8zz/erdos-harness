"""Check the actual imported game and all 9 lower-bound and 19 M1 axiom reports."""

import hashlib
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "a4-verify/lean"
GAME = (
    PACKAGE
    / ".lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/872.lean"
)
GAME_HASH = "f4b70f826b267fba0cc14b79f968480c9af7e892ae1d80c890df7213fb5ccaa2"
AXIOMS = "[propext, Classical.choice, Quot.sound]"


def check(file, count):
    result = subprocess.run(
        ["lake", "env", "lean", "-DwarningAsError=true", file],
        check=False,
        text=True,
        cwd=PACKAGE,
        stdout=subprocess.PIPE,
    )
    print(result.stdout, end="")
    result.check_returncode()
    reports = re.findall(r"depends on axioms: (\[.*?\])", result.stdout)
    if reports != [AXIOMS] * count:
        raise ValueError(f"Unexpected dependencies in {file}: {reports}")


def main():
    subprocess.run(
        ["lake", "build", "OrderAudit.ShortenerLower"], cwd=PACKAGE, check=True
    )
    if GAME.read_bytes() != (ROOT / "refs/mira_pr8872_872.lean").read_bytes():
        raise ValueError("The imported game differs from the reference.")
    if hashlib.sha256(GAME.read_bytes()).hexdigest() != GAME_HASH:
        raise ValueError("The pinned game has changed.")
    check(ROOT / "audit-63/Lower.lean", 9)
    with tempfile.TemporaryDirectory() as tmp:
        for module, count in [
            ("StoppedJointShadow", 8),
            ("SavedGross", 5),
            ("StockBooks", 6),
        ]:
            source = ROOT / "m1-exact/lean" / f"{module}.lean"
            text = source.read_text()
            if module == "StoppedJointShadow":
                text = text.replace("convert hh using 1", "convert! hh using 1")
            if "#print axioms" not in text:
                namespace = re.search(r"^namespace (.*)$", text, re.MULTILINE)[1]
                for name in re.findall(r"^(?:lemma|theorem) (\w+)", text, re.MULTILINE):
                    text += f"\n#print axioms {namespace}.{name}\n"
            copy = Path(tmp) / source.name
            copy.write_text(text)
            check(copy, count)


if __name__ == "__main__":
    main()
