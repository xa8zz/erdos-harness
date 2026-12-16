#!/usr/bin/env bash
set -euo pipefail

repo=$(realpath "${1:?usage: bash wave2.sh CLONE NEW_WORK_DIR [prepare|low|high|check|probes|all]}")
work=$(realpath -m "${2:?provide a clean scratch directory}")
mode=${3:-all}
self=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
rev=5febc45cde39aaa323f20c7148040a39f782e357
auditrev=25c91002541972b16134ccc7fd86d5fd2768c7a9
prefix=erdos-872/order-run
m2=$work/src/$prefix/m2-upper
q=$m2/quotient_chart
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
export LC_ALL=C

prepare() {
    mkdir "$work"
    mkdir "$work/src" "$work/reference"
    git -C "$repo" archive "$rev" "$prefix/m2-upper" "$prefix/a2-upper" | tar -x -C "$work/src"
    git -C "$repo" show "$auditrev:$prefix/m4-oracle/hour8/three-fifths/check_rows.py" > "$work/reference/check_rows.py"
    for item in "$q/v2/highrows-v2.json" "$q/v2/tail-combined.out" \
                "$q/v3/highrows-v3-prime-fine.json" "$q/tail3/rank-ge5-rows.json"; do
        mv "$item" "$work/reference/"
    done
    find "$q" -type f \( -name '*.json' -o -name '*.out' -o -name '*.log' -o -name '*.in' \) -delete
    mv "$m2/three-fifths-witness.json" "$work/reference/"
}

cxx() {
    g++ -O3 -std=c++20 "$1" -o "$2"
}

low() (
    cd "$m2"
    test ! -e "$work/wave2.low.gz"
    python3 - "$work/wave2.placeholder.json" <<'PY'
import json, sys
with open(sys.argv[1], "w") as out:
    json.dump(dict(Q=10**12, types=6, composite_rows=[[0]*20 for _ in range(6)]), out)
PY
    cxx locked_transfer.cpp "$work/wave2.locked"
    printf '%s\n' 'Low generation only: the native ratio against zero high rows is not a certificate.'
    python3 -u locked_transfer.py 3/5 --grid 5760 --bins 240 --types 6 \
        --cap-grid 24000 --memory 12 --dimer-types 48 --dimer-bins 32 \
        --pair-locked-smooth --clip-dimer --fast-low --low-degree 7 \
        --prime-split 2 --memory-split 2 --integer-pairs \
        --high-chart "$work/wave2.placeholder.json" --exe "$work/wave2.locked" \
        --low-cache "$work/wave2.low.gz"
)

high() (
    cd "$q"
    cxx rankN.cpp "$work/wave2.rankN-original"
    cxx tail.cpp "$work/wave2.tail-original"
    python3 -u - "$work" <<'PY'
import sys
from pathlib import Path
from subprocess import run
from build import prep_tail
work = Path(sys.argv[1])
inp = work/"wave2.old-tail.in"
prep_tail(720,6,24000,120,60,8,50000,7,inp)
with inp.open() as src, open("v2/tail-direct-8-720-120-60-24000-7.out", "w") as out:
    run([work/"wave2.tail-original"], stdin=src, stdout=out, check=True)
PY

    cd "$q/v2"
    ln -s "$work/wave2.rankN-original" rankN
    python3 -u highrows.py --mode 2 --output highrows-original.json
    rm rankN
    cxx rankN.cpp rankN
    ln -s rankN rankN2
    ln -s rankN rankN-check
    cxx tail.cpp tail
    python3 -u highrows.py --mode 5 --steps3 64 32 12 --steps4 28 14 14 --output highrows-factorized.json
    python3 -u highrows.py --mode 6 --steps3 112 56 12 --steps4 32 16 16 --output highrows-refined.json
    python3 -u tail.py
    python3 -u direct_tail.py --rank 5 --n 20 --outer 10 --middle 10
    python3 -u direct_tail.py --rank 6 --n 14 --outer 8 --middle 7
    python3 -u highrows2.py
    test -s highrows-two.json
    python3 -u assemble-v2.py
    python3 -u verify_new_prices.py
    cd "$q/v3"
    python3 -u generate.py
    cd "$q/tail3"
    python3 -u reproduce_rank_ge5.py
)

check() {
    local item
    for item in v2/highrows-v2.json v2/tail-combined.out v3/highrows-v3-prime-fine.json tail3/rank-ge5-rows.json; do
        cmp "$q/$item" "$work/reference/${item##*/}"
        sha256sum "$q/$item"
    done
    sha256sum "$work/reference/three-fifths-witness.json" "$work/reference/check_rows.py"
    python3 "$m2/assemble_chart.py" "$work/wave2.low.gz" "$q/v2/highrows-v2.json" \
      --fine "$q/v3/highrows-v3-prime-fine.json" --tail "$q/tail3/rank-ge5-rows.json" \
      --witness-out "$work/regenerated-witness.json" --require
    cmp "$work/regenerated-witness.json" "$work/reference/three-fifths-witness.json"
    python3 "$self/wave2.check.py" "$m2" "$work/wave2.low.gz" "$work/reference/three-fifths-witness.json"
    ln -sfn "$work/reference/three-fifths-witness.json" "$m2/three-fifths-witness.json"
    python3 "$work/reference/check_rows.py" "$m2" "$work/wave2.low.gz"
}

probes() (
    cd "$m2"
    python3 -u pair_exact_certificate.py
    python3 -u full_pair_checks.py
    python3 -u low_quadrature_checks.py
    python3 -u quotient_chart/verify_prices.py
)

case "$mode" in
    prepare) prepare ;;
    low) low ;;
    high) high ;;
    probes) probes ;;
    check) check ;;
    all) prepare; low; high; check ;;
    *) printf 'unknown stage: %s\n' "$mode" >&2; exit 2 ;;
esac
