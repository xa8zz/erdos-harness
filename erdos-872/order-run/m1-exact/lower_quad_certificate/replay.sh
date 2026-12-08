#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
work=${1:?give a scratch output directory}
target=${2:-.601704}
mkdir -p -- "$work"
work=$(cd -- "$work" && pwd)

if [[ ! -f "$work/.inputs-ready" ]]; then
  python3 "$here/rebuild_base.py" "$here/baseline.policy.gz" "$work/base"
  python3 "$here/freeze_law.py" restore "$here/frozen/fine64" "$work/base/baseline.raw" \
    "$work/policy" "$work/shaded.fine" "$work/shaded.bonus"
  python3 "$here/refine_native.py" 3 "$work/base/baseline.policy" "$work/trimer.indexed" 576 96 24
  python3 "$here/refine_native.py" 4 "$work/base/baseline.policy" "$work/quad.indexed" 96 32 16 16
  python3 "$here/assemble_refinement.py" "$work/base/baseline.raw" "$work/shaded.fine" \
    "$work/trimer.indexed" "$work/quad.indexed" "$work/joint"
  mv -- "$work/joint.fine" "$work/fine"
  mv -- "$work/joint.body" "$work/body"
  mv -- "$work/joint.bonus" "$work/bonus"
  python3 "$here/tri_vertices.py" "$work/tri.chart" 576 96 24
  python3 "$here/quad_vertices.py" "$work/quad.chart" 96 32 16 16
  (cd -- "$work" && sha256sum --check "$here/checks/quad.inputs")
  touch "$work/.inputs-ready"
else
  (cd -- "$work" && sha256sum --check "$here/checks/quad.inputs")
fi

name=quad
bands='640 576 512 384 256 160 96 64 40 24'
mesh=32768
depth=160
if [[ "${M1_QUAD_REFINEMENT:-standard}" == high ]]; then
  name=quad-hi
  bands='960 960 800 560 400 256 160 112 64 48'
  mesh=49152
  depth=192
fi
if [[ "${M1_USE_RECORDED_MATRIX:-0}" == 1 ]]; then
  gzip -cd -- "$here/checks/recorded.$name.cost.gz" > "$work/result.cost"
else
  g++ -O3 -Wall -Wextra -Werror -std=c++20 -fopenmp "$here/tagcdf_quad.cpp" -o "$work/tagged"
  OMP_NUM_THREADS=${M1_REPLAY_THREADS:-2} M1_QUAD_CHART="$work/quad.chart" \
    M1_BAND_SIZES="$bands" \
    "$work/tagged" "$work/policy" "$work/body" 1 10 2 "$work/fine" "$mesh" "$depth" "$work/tri.chart" > "$work/result.cost"
fi
(cd -- "$work" && sha256sum --check "$here/checks/$name.cost")
python3 "$here/sign.py" "$work/policy" "$work/result.cost" "$work/bonus" "$work/fine" "$target" 4096
