"""Rebuild the late M1 chart by independent groups of future profiles."""

from gzip import compress, decompress
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import copyfileobj
from subprocess import run
import sys
from tempfile import TemporaryDirectory


def shard(src, dst, part):
    env = {**os.environ, "M1_HIGH_REFINE": "5", "M1_HIGH_FINE_SHAPES": "1",
           "M1_HIGH_CLIP_LARGEST": "1", "M1_PROFILE_PART": part}
    with TemporaryDirectory() as td:
        w = Path(td)
        def write(filename, command):
            with (w / filename).open("w") as fp:
                run(command, env=env, stdout=fp, check=True)
        for name in ("reverse_upper_cells", "upper_high"):
            run(["g++", "-std=c++20", "-O3", "-march=native", "-Wall", "-Wextra", "-Werror",
                 "-fopenmp", src / f"{name}.cpp", "-o", w / name], check=True)
        with (w / "roots").open("wb") as stream:
            stream.write(b"19267584\n")
            for rank, grid in [(3, (192,192,256,1)), (4, (40,40,48,128))]:
                write("tab", ["python3", src / "reverse_upper_tables.py", ".6015625",
                              "3072", str(grid[rank-1])])
                write("cells", [w / "reverse_upper_cells", w / "tab", str(rank), *map(str, grid), "rel"])
                with (w / "cells").open("rb") as fp:
                    if int(next(fp)) != {3: 9437184, 4: 9830400}[rank]:
                        raise ValueError("wrong cell count")
                    copyfileobj(fp, stream)
        producer = ["python3", src / "upper_high_profile.py"]
        for name in ("inputs", "axes"):
            write(name, [*producer, name])
        write("rows", [w / "upper_high", w / "roots", w / "inputs", "typed", "rel", w / "axes"])
        run([*producer, ".6015625", w / "rows", w / "json"], env=env, check=True)
        obj = json.loads((w / "json").read_text())
        dst.write_bytes(compress(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode(), mtime=0))
        print("profiles", part, len(obj["rows"]), len(obj["types"]))


def tails(dst):
    from make_refined_shapes import HERE, TAIL, make

    dst.mkdir()
    make("uniform90", dst / "uniform.gz")
    with TemporaryDirectory() as td:
        binpath = Path(td) / "tail"
        run(["g++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Werror", "-fopenmp",
             HERE / "rank_tail_upper.cpp", "-o", binpath], check=True)
        for rank, grid in TAIL.items():
            table = Path(td) / "tab"
            with table.open("w") as fp:
                run(["python3", HERE / "reverse_upper_tables.py", ".6015625", "1024",
                     str(grid[-1]), str(rank+1)], stdout=fp, check=True)
            with (dst / f"rank{rank}").open("w") as fp:
                run([binpath, table, *map(str, grid)], env={**os.environ, "M1_TAIL_BANKS": "1"},
                    stdout=fp, check=True)


def merge(src, dst, extra, pieces):
    from make_clipped77_chart import join
    from upper_high_profile import encode, profiles

    chart = None
    for i, file in enumerate(pieces):
        piece = json.loads(decompress(file.read_bytes()))
        rows = piece.pop("rows")
        if chart is None:
            chart = {**piece, "rows": {}}
        if piece != {k: v for k, v in chart.items() if k != "rows"}:
            raise ValueError("different type dictionaries")
        wanted = {encode(k) for j, k in enumerate(profiles(5)) if j % len(pieces) == i}
        if set(rows) != wanted or set(rows) & chart["rows"].keys():
            raise ValueError(f"wrong profile set in shard {i}")
        if any(len(row) != 1598 or min(row) < 0 for row in rows.values()):
            raise ValueError("invalid upper masses")
        chart["rows"].update(rows)
    if len(chart["rows"]) != 584:
        raise ValueError("wrong number of profiles")
    with TemporaryDirectory() as td:
        raw = Path(td) / "raw.gz"
        raw.write_bytes(compress(json.dumps(chart, sort_keys=True, separators=(",", ":")).encode(), mtime=0))
        digest = sha256(raw.read_bytes()).hexdigest()
        print("raw", digest)
        if digest != "2b63561f727d6717cd97350d5451b3f2902060e94cedd5fd25b569886408b4a1":
            raise ValueError("raw chart changed")
        join(dst, raw, extra / "uniform.gz", [extra / f"rank{j}" for j in (5, 6, 7)])
        if dst.read_bytes() != (src / "highshapes-clipped77.json.gz").read_bytes():
            raise ValueError("rebuilt chart differs")


if __name__ == "__main__":
    _, mode, folder, out, *args = sys.argv
    src = Path(folder).resolve()
    sys.path.insert(0, str(src))
    for name in ("M1_PROFILE_PART", "M1_HIGH_CLIP_LARGEST", "M1_HIGH_FINE_SHAPES"):
        os.environ.pop(name, None)
    if mode == "shard":
        shard(src, Path(out), *args)
    elif mode == "tails":
        tails(Path(out))
    elif mode == "merge":
        merge(src, Path(out), Path(args[0]), list(map(Path, args[1:])))
    else:
        raise ValueError("expected shard, tails or merge")
