from fractions import Fraction
from math import isqrt

FINE = 256
T = Fraction(49, 100)
X = 10**9
Y = 10**14


def bounds(n, d, root):
    q = n // d
    if root == 2:
        x = isqrt(q)
    else:
        x = 1 << ((q.bit_length() + root - 1) // root)
        while True:
            nx = ((root - 1) * x + q // x ** (root - 1)) // root
            if nx >= x:
                break
            x = nx
    assert x**root * d <= n < (x + 1) ** root * d
    return x, x + (x**root * d != n)


rows = []
for j in range(FINE + 1):
    sq_u = T * T * Fraction(j, FINE) ** 3
    lo, hi = bounds(sq_u.numerator * X**2, sq_u.denominator, 2)
    f40 = sq_u**7
    if not j:
        flo, fhi = 0, 0
    else:
        flo, fhi = bounds(f40.numerator * Y**40, f40.denominator, 40)
    rows.append((lo, hi, flo, fhi))
print("constexpr unsigned long long "
      f"D={X}, Y={Y}, F={FINE}, Top={int(T * X)};")
for name, col in zip(("lo", "hi", "pow_lo", "pow_hi"), zip(*rows)):
    print(f"constexpr unsigned long long {name}[F+1]={{"
          + ",".join(map(str, col)) + "};")
