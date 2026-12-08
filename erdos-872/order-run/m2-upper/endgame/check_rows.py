from fractions import Fraction
from itertools import product


def proportional_holes(width, groups, fixed_rows):
    return {(row, col) for row in range(fixed_rows)
            for col in range(0, width * groups, width)}


def check_transpose(width, groups, fixed_rows):
    holes = proportional_holes(width, groups, fixed_rows)
    for row in range(fixed_rows):
        assert Fraction(sum((row, col) in holes for col in range(width * groups)),
                        width * groups) == Fraction(1, width)
    bad_cols = [col for col in range(width * groups)
                if all((row, col) in holes for row in range(fixed_rows))]
    assert Fraction(len(bad_cols), width * groups) == Fraction(1, width)


def check_triangular():
    width = 4
    points = tuple(product(range(8), repeat=2))
    exceptions = {(a, b) for a, b in points if a % width == 0 or b % width == a % width}
    assert Fraction(len(exceptions), len(points)) == Fraction(7, 16)
    assert Fraction(len(exceptions), len(points)) <= Fraction(2, width)


if __name__ == "__main__":
    count = 0
    for width, groups, fixed_rows in product((2, 4, 8, 16), range(1, 6), range(2, 9)):
        check_transpose(width, groups, fixed_rows)
        count += 1
    check_triangular()
    print(f"{count} exact transpose cases and one triangular union check passed")
