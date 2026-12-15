#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
cd "$here/../../a4-verify/lean"
lake build OrderAudit.Roots OrderAudit.BothStarts
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
mkdir "$build/Power"
deps=$(lake env bash -c 'printf "%s" "$LEAN_PATH"')
export LEAN_PATH="$build:$deps"
for unit in LogLoss Mertens PrimeMoment Dense Cover TailMoment RootMoment Game Upper; do
  lean -DwarningAsError=true --root="$here" -o "$build/Power/$unit.olean" "$here/Power/$unit.lean"
done
