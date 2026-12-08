# Static sparse-dimer pressure at c = 0.61

One unchanged 320-by-320 directed integer matrix from M2 commit
`f726f6b` certifies the results below. The matrix uses 160 states per
root type and M2's grid settings `160 5 10 6`. Its exact original
certificate was reproduced as `40148297854739415057/20000000000000000000`.
No minimax lower bound, physical joint clone budget, or actual-game
sewing claim follows here.

| Minimum number of prime roots between any two dimers | Lower CW | Upper CW of the finite minorant |
|---:|---:|---:|
| 0 | 2.0074148907 | 2.0074149926 |
| 1 | 2.0056674465 | 2.0056674915 |
| 2 | 2.0037110940 | 2.0037111553 |
| 3 | 2.0019370543 | 2.0019371519 |
| 4 | 2.0003004117 | 2.0003005182 |
| 5 | 1.9987847893 | 1.9987848557 |

The exact rational lower witness at minimum spacing four is
`8843299115781253/4420985500000000`. All ratio tests use Python
arbitrary-precision integer arithmetic; floating point only proposes
the test vectors. The upper ratio at five excludes a sign only for
this finite minorant. It is not an upper bound on the true static
operator with that restriction.

## Two stronger restrictions

1. **Bounded gaps.** Restrict every pair of consecutive dimers to
   between **4 and 178 intervening prime roots**. The same finite
   lower matrix certifies pressure at least `200001/100000`. In this
   witness the exact minimum ratio in the dimer rows, after eliminating
   prime counters at that trial pressure, is
   `10846783245791527/10846683933148500 > 1`. At 177 this particular
   lower test fails; no upper assertion about physical pressure follows.
2. **Sparse frequencies.** With minimum gap four, paths whose dimer
   density is between **2.62% and 2.65%** retain exponential pressure
   at least the exact minimum-gap-four lower witness. A wider frequency
   filter **2% to 3%** can be imposed **simultaneously** with gap
   `[4,178]` and still retain the certified `200001/100000`.

The automaton records the number of primes seen since the last dimer,
capping the counter at the minimum gap when no maximum is imposed.
Primes and dimers keep their original M2 residual cells. Extra
automaton guards only delete transitions, so the product remains a
minorant of exactly the restricted path family. A `D`-start suffices;
the finite last-root lower boundary from M2 is unchanged.

For finite maximum \(L\), write the matrix in blocks \(A=P\to P\),
\(B=P\to D\), \(C=D\to P\), \(D=D\to D\), normalized by its
integer scale. For a trial \(\lambda\), the return operator on
dimer states is
\[
\sum_{\ell=k}^{L} C A^{\ell-1} B/\lambda^{\ell+1}.
\]
Given a nonnegative proposed dimer witness, reconstruct every prime
counter witness backwards, dividing by trial \(\lambda\) and rounding
down. This checks the prime row inequalities by construction. The final
dimer comparison uses exact products and tests every positive row
against \(\lambda\); zero rows have nonnegative image.

For the frequency restriction give each outgoing dimer step a weight
\(z\). For \(z<1\), the weight of paths with dimer fraction at most
\(a\) is bounded exponentially by \(U_z z^{-a}\), where \(U_z\)
is the certified upper CW bound for the tilted finite matrix. The same
bound holds for the fraction at least \(a\) when \(z>1\).
Exponentiate the rational comparison to the denominator of \(a\) and
verify it with exact integers. For the narrow band, the two tail
exponent upper bounds are below 2.000299995 and 2.000299190, strictly
below the unweighted lower witness. For the wide band, the two tail
bounds are below 1.999189088 and 1.999790417, both below 2. All growth
comparisons concern the **same finite minorant**: the full restricted
model's mass is bounded below by the retained good paths of this
minorant, not by subtracting a minorant tail from physical mass.

## Reproduce

Regenerate the original matrix from the independently reconstructed
integer input; its entire 102,400-entry integer array was compared,
not just an iteration ratio. Whitespace in its textual export does
not affect the checks.

```sh
git show f726f6b:erdos-872/order-run/m2-upper/dimer_clone_wall.cpp > /tmp/m2-wall.cpp
c++ -O3 -std=c++20 /tmp/m2-wall.cpp -o /tmp/m2-wall
python ../dimer-check/rebuild_original.py input | /tmp/m2-wall > /tmp/m2-matrix
OPENBLAS_NUM_THREADS=1 uv run --with numpy python -B spacing.py /tmp/m2-matrix --csv /tmp/m2-spacing.csv
OPENBLAS_NUM_THREADS=1 uv run --with numpy python -B sharp.py /tmp/m2-matrix
```

The exact rational display, rather than the rounded decimal display,
is authoritative in both scripts.
