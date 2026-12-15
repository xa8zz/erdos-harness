#!/usr/bin/env bash
set -euo pipefail
repo=$(realpath "${1:?give a full Git checkout}")
job=${2:?give chart, upper, upper-fresh, fixed, fixed-high, clip-input, clip-upper or clip-chart}
w=$(realpath -m "${3:?give a nonexisting scratch directory}")
threads=${THREADS:-8}
src=erdos-872/order-run/m1-exact
standard=60233af12167d977f1a5de5f11b64866b465bc10
refined=d60bb1879c6c7bf6ab12e275c2fb9a3ea9cc5817
pinned=cf8a8df60a271d836cdeb2d5b27dd78871b9a529
case "$job" in
  chart|upper|upper-fresh|fixed) version=$standard;;
  fixed-high|clip-input|clip-upper|clip-chart) version=$refined;;
  *) exit 2;;
esac
test "$(git -C "$repo" rev-parse "$pinned")" = "$pinned"
export GIT_DIR=$(git -C "$repo" rev-parse --path-format=absolute --git-common-dir)
mkdir -- "$w"
mkdir -- "$w/source" "$w/scratch"
git archive "$version" "$src" | tar -xf - -C "$w/source"
cd "$w/source/$src"
export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$w/scratch" OMP_NUM_THREADS=$threads
unset M1_USE_RECORDED_MATRIX M1_HIGH_CLIP_LARGEST M1_PROFILE_PART M1_HIGH_FINE_SHAPES
printf 'source=%s job=%s threads=%s\n' "$version" "$job" "$threads"

upper_transfer() {
  mkdir -- "$w/transfer"
  python3 - "$w/transfer" <<'PY'
from contextlib import nullcontext
from sys import argv
import upper_shapes
upper_shapes.TemporaryDirectory = lambda: nullcontext(argv[1])
upper_shapes.replay(".601", "banked")
PY
  sha256sum "$w/transfer/raw" "$w/transfer/input"
}

case "$job" in
  chart|upper-fresh)
    time python3 make_refined_shapes.py banked "$w/rebuilt.gz"
    sha256sum "$w/rebuilt.gz" highshapes-banked.json.gz
    cmp "$w/rebuilt.gz" highshapes-banked.json.gz
    if [[ "$job" == upper-fresh ]]; then
      cp "$w/rebuilt.gz" highshapes-banked.json.gz
      time upper_transfer
    fi
    ;;
  upper)
    sha256sum highshapes-banked.json.gz
    time upper_transfer
    ;;
  fixed|fixed-high)
    rm -- lower_quad_certificate/checks/recorded.*.cost.gz
    if [[ "$job" == fixed ]]; then
      time M1_REPLAY_THREADS=$threads bash lower_quad_certificate/replay.sh "$w/law" .6018
    else
      time M1_REPLAY_THREADS=$threads M1_QUAD_REFINEMENT=high bash lower_quad_certificate/replay.sh "$w/law" .601696
    fi
    ;;
  clip-input) time python3 -u replay_clipped77.py clip "$w/prepared";;
  clip-upper) time python3 -u replay_clipped77.py clip;;
  clip-chart)
    time python3 -u make_clipped77_chart.py "$w/rebuilt-clipped.gz"
    sha256sum "$w/rebuilt-clipped.gz" highshapes-clipped77.json.gz
    cmp "$w/rebuilt-clipped.gz" highshapes-clipped77.json.gz
    ;;
esac
