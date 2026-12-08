from fractions import Fraction as F


def main():
    rho = F(99, 100)
    quadratic_max = F(1, 2) + F(5, 2) ** 2 / (4 * F(14, 5))
    assert quadratic_max == F(237, 224) < F(53, 50)
    assert F(7, 9) ** 3 < (rho / F(53, 50)) ** 10
    t = F(7, 2)
    at_cut = F(1, 2) + F(5, 2) / t - F(14, 5) / t**2
    assert at_cut == F(69, 70) < rho
    assert F(28, 5) < F(5, 2) * t
    first = F(10, 3)
    assert first * (1 + 4 / (1 - rho)) == F(4010, 3)
    assert rho * F(201, 200) < 1
    print("unweighted quadratic maximum", quadratic_max)
    print("large-coordinate bound", at_cut)
    print("all-c<=.7 weighted raw drift", rho)
    print("upper total raw one-head mass", F(4010, 3))
    print("rank moment base 201/200 contracts at", rho * F(201, 200))


if __name__ == "__main__":
    main()
