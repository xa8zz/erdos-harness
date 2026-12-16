#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
root=$(realpath "$1")
output=$(realpath -m "$2")
job=${3:-all}
[[ "$root" != "$output" && "$output" != "$root/"* ]]
mkdir -p "$output"
case "$job" in
init)
    [[ ! -e "$output/tree" ]]
    mkdir -p "$output/tree"
    cp -R "$root"/{m2-upper,a2-upper} "$output/tree/"
    cd "$output/tree/m2-upper"
    find quotient_chart -type f \( -name '*.json' -o -name '*.out' -o -name '*.log' -o -name '*.in' \) -delete
    find . -name __pycache__ -type d -prune -exec rm -r {} +
    rm -f three-fifths-witness.json
    g++ -O3 -std=c++20 quotient_chart/v2/rankN.cpp -o quotient_chart/v2/rankN
    ln -s rankN quotient_chart/v2/rankN2
    ;;
all)
    for phase in init old-tail extended-tail direct5 direct6 original factorized refined two fine tail3 low assemble; do
        bash "$0" "$root" "$output" "$phase"
    done
    ;;
*)
    cd "$output/tree/m2-upper"
    q=$PWD/quotient_chart
    v2=$q/v2
    v3=$q/v3
    case "$job" in
    old-tail)
        g++ -O3 -std=c++20 "$q/tail.cpp" -o "$output/tail-orig"
        (cd "$q" && python3 -c 'from build import *; prep_tail(720,6,24000,120,60,8,50000,7,Path(sys.argv[1]))' "$output/tail-orig.in")
        "$output/tail-orig" < "$output/tail-orig.in" > "$v2/tail-direct-8-720-120-60-24000-7.out"
        ;;
    extended-tail)
        g++ -O3 -std=c++20 "$v2/tail.cpp" -o "$v2/tail"
        python3 "$v2/tail.py"
        ;;
    direct5|direct6)
        if [[ "$job" = direct5 ]]; then
            python3 "$v2/direct_tail.py" --rank 5 --n 20 --outer 10 --middle 10
        else
            python3 "$v2/direct_tail.py" --rank 6 --n 14 --outer 8 --middle 7
        fi
        ;;
    original|factorized|refined)
        case "$job" in
            original) python3 "$v2/highrows.py" --mode 2 --output "$v2/highrows-original.json" ;;
            factorized) python3 "$v2/highrows.py" --mode 5 --steps3 64 32 12 --steps4 28 14 14 --output "$v2/highrows-factorized.json" ;;
            refined) python3 "$v2/highrows.py" --mode 6 --steps3 112 56 12 --steps4 32 16 16 --output "$v2/highrows-refined.json" ;;
        esac
        ;;
    two)
        python3 "$v2/highrows2.py"
        ;;
    base)
        python3 "$v2/assemble-v2.py"
        ;;
    fine)
        g++ -O3 -std=c++20 "$v3/rankN.cpp" -o "$v3/rankN-width"
        (cd "$v3" && python3 - "$output" <<'PY'
from generate import *
output = Path(sys.argv[1])
values = [(F(j,48), F(j+1,48), a, b) for j in range(24)
          for a,b in [(F(0), F(1,24)), (F(1,24), F(1,6))]]
for r,n,m in [(3,64,24),(4,28,14)]:
    (output / f"fine{r}.json").write_text(json.dumps(targeted(n,m,r,values)))
    print(f"rank {r} rows finished", flush=True)
PY
        )
        ;;
    tail3)
        python3 "$q/tail3/reproduce_rank_ge5.py"
        ;;
    low)
        g++ -O3 -std=c++20 -fopenmp -fno-fast-math -ffp-contract=off \
            "$PWD/locked_transfer.cpp" -o "$output/locked"
        python3 - "$output/placeholder.json" <<'PY'
from pathlib import Path
import json,sys
Path(sys.argv[1]).write_text(json.dumps({"Q":10**12,"types":6,"composite_rows":[[0]*20 for _ in range(6)]}))
PY
        test ! -e "$output/low.gz"
        OMP_NUM_THREADS="${OMP_NUM_THREADS:-4}" python3 locked_transfer.py 3/5 \
            --grid 5760 --bins 240 --types 6 --cap-grid 24000 --memory 12 \
            --dimer-types 48 --dimer-bins 32 --pair-locked-smooth --clip-dimer \
            --fast-low --low-degree 7 --prime-split 2 --memory-split 2 --integer-pairs \
            --high-chart "$output/placeholder.json" --low-cache "$output/low.gz" \
            --exe "$output/locked"
        ;;
    assemble)
        python3 "$v2/assemble-v2.py"
        (cd "$v3" && python3 - "$output" <<'PY'
from generate import *
output = Path(sys.argv[1])
values = [(F(j,48), F(j+1,48), a,b) for j in range(24)
          for a,b in [(F(0), F(1,24)), (F(1,24), F(1,6))]]
a,b = [json.loads((output/f"fine{r}.json").read_text()) for r in [3,4]]
tail = list(map(int,(P.parent/'v2/tail-combined.out').read_text().split()))
z = dict(grid=[64,24,28,14],bounds=[list(map(str,v)) for v in values],
         upper=[[u+v+t for u,v in zip(aa,bb)] for aa,bb,t in zip(a,b,tail)],
         rank3=a,rank4=b,tail=tail)
(P/'highrows-v3-prime-fine.json').write_text(json.dumps(z))
PY
        )
        sha256sum "$v2"/{highrows-{original,factorized,refined,two,v2}.json,tail-combined.out} \
            "$v3/highrows-v3-prime-fine.json" "$q/tail3/rank-ge5-rows.json"
        ;;
    *) exit 2;;
    esac
    ;;
esac
