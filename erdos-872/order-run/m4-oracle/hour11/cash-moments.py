from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, run
from sys import argv, path
from tempfile import TemporaryDirectory


def main(directory, d=128, s=20):
    directory = Path(directory).resolve()
    path.insert(0, str(directory))
    from all_rank_drift import Q, ceil, power_interval
    original = (directory / "all_rank_drift.cpp").read_text()
    cases = [(F(199, 500), F(33, 25), 6, 4418422779134),
             (F(79, 100), F(44, 25), 6, 5102184127029),
             (F(79, 100), F(33, 25), 2, 1760568300536)]
    shift = F(5, 4)
    assert (shift*d).denominator == 1
    for p, a, upper, expected in cases:
        assert a * (F(1, 3) + 3*shift/(2*(10+shift))
                    + (3*shift**2+shift**3)/(10+shift)**2) < F(99, 100)
        src = original.replace("assert(result < 2 * Q);", f"assert(result < {upper} * Q);")
        src = src.replace("mul(17 * Q, poly[i])", "mul(200 * Q, poly[i])")
        src = src.replace("10 * scale <= 17 * Q", "100 * scale <= 200 * Q")
        src = src.replace("i + 1 + D", f"i + 1 + {int(shift*d)}")
        src = src.replace("I s = i + D;", f"I s = i + {int(shift*d)};")
        src = src.replace("poly_mass <= W(lower) * 9 * Q / 10",
                          "poly_mass <= W(lower) * 99 * Q / 100")
        data = [d, s, 2, ceil(a * Q)]
        data.extend(power_interval(F(k, k+1), F(3, 5))[1] for k in range(1, 4097))
        u = [power_interval(F(i, d), p) for i in range(d+1)]
        for i in range(d):
            den = power_interval(1+F(i, d), p)[0]
            data.append(ceil(Q * a * F(u[i+1][1] - u[i][0], den) / p))
        for i in range(d, (s+1) * d):
            data.append(ceil(a * power_interval(F(i, d+i), p)[1] / i))
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "cert.cpp"
            exe = str(Path(tmp) / "cert")
            file.write_text(src)
            check_call(["g++", "-std=c++20", "-O3", str(file), "-o", exe])
            print("p", p, "per-rank", a, "coupon power", F(3, 5), flush=True)
            output = run([exe], input=" ".join(map(str, data)), text=True,
                         check=True, capture_output=True).stdout.strip()
            if (d,s) == (128,20):
                assert output == f"2 full-rank upper {expected}/{Q}"
            print(output, flush=True)


if __name__ == "__main__":
    main(argv[1], *(int(x) for x in argv[2:]))
