# Independent audit: M2 `f726f6b0185c`

**PASS on the static wall at \(c=.61\).** Directly re-running the original
gave its exact \(40148297854739415057/20000000000000000000>2\) on 318
positive states out of 320. An independently written **shape-resolved**
minorant gives
\[
 \min_i (Mf)_i/f_i =
  251009327477607653/125000000000000000
  = 2.008074619820861224 > 2.0074148927 .
\]
All 1008 states have positive witness. A separate 560-state grid also passes
at \(2.006658779\) (rounded down). The table is not evidence for a minimax
lower bound.

## Why the all-rank inequality has the claimed direction

At a dimer \(a\ge b>u,\ a\le1/2,\ a+b=1-u\), yielding
\(a\in[(1-u)/2,\min(1/2,1-2u)]\) and Jacobian
\(u^{-.61}\,du\,da/(ab)\), with no factorial. A complete head cannot
duplicate either atom since each exceeds the residual. Supports containing
the full head reduce exactly to child capacity; the empty descendant
remainder gives the root half. The exterior prices are on all *other*
supports. Assign each its unique known part \(J\) and unknown part \(T\).
Nonempty \(J\) already pays a factor for \(T=\varnothing\); this factor
increases with the candidate integer product and hence any verified
feasible packing gives a lower bound.

After \(2r\) atoms, at least \(r\) roots have finished, so the remaining
mass is at most \(2^{-r}z\). Pad a finite path by positive halving atoms;
this only increases elementary symmetric sums. Descending order gives the
odd partial-sum lower bounds by averaging their neighboring even sums.
On adjoining the total mass, the resulting list majorizes the pairwise
halving list \(z(1/4,1/4,1/8,1/8,\ldots)\). Elementary symmetric sums
increase under equalizing two masses (the only variable term is their
product times a nonnegative lower-degree sum). For a direct finite
approximation, lump the actual tail after \(N\) into one atom and split
the reference tail after \(N\) into finitely many equal atoms no bigger
than its \(N\)-th. Sorted partial sums up to \(N\) still have the right
order; the lumped actual list has its full mass by \(N+1\). Let \(N\)
increase using \(\ell^1\) continuity of fixed elementary sums. The generating function of the extremizer
is \(F(t)=(1+t/4)^2F(t/2)\), which proves the stated recurrence for \(A_k\).

For fixed positive counts on \(J\), put
\(h=1-z-\sum_{i\in J}n_i x_i>0\). Allocate each unknown atom \(t\) in a
\(k\)-set \(1+\lfloor h/(k t)\rfloor\) copies. The first copies cost at
most \(z\), so this is feasible; its clone product is at least
\(\prod n_i\, h^k/(k^k\prod t)\). Consequently all such parts cost at most
\(C_k(z/h)^k/\prod n_i\) in *negative log* survival. Larger caps on
\(z,x_i\) weaken this estimate in the correct direction. There is no
simultaneous budget requirement across these test packings. If nominal
capacity is strict, equality in the submitted at-most-budget knapsack
tests can occur only on endpoint/null capacity surfaces in the integrated
profile law; the pointwise bounds throughout are understood a.e.

For \(k\ge14\), \(C_k\le(3k\,C_{k-1}+\frac94 k^2 C_{k-2})/(2^k-1)\).
The sum of coefficients is \(<1/4\) at 14 and decreasing. Bounding
successive pairs by geometric decay covers the submitted tail by
\(2(C_{12}+C_{13})(z/h)^{13}\) at \(z/h\le1\). The alternate solver retains
through 16 and uses the same proved bound \(2(C_{16}+C_{17})(z/h)^{17}\).

## Different matrix and arithmetic

`inputs.py`, `dimer.cpp` and `check_matrix.py` do not import any submitted
code. Besides rank and the residual, a dimer state records its shape
\(\theta\in[0,1]\), with
\[
 a=\tfrac12(1-u)+\tfrac12\theta\min(u,1-3u),\qquad b=1-u-a .
\]
There are 144 prime bins and \(6\cdot144\) dimer bins. Residual cuts are
quadratic rather than cubic. On a parent cell \(u\in[l,h]\) use
\(\min(l,1-3h)\Delta\theta/2\) as an integrated shape-width lower bound,
so the full cell mass has the factor \(1/(a_{\max}b_{\max})\). For both
parents and children, \(a\) decreases in \(u\) and increases in \(\theta\);
\(b\) decreases in \(\theta\) and is convex piecewise-linear in \(u\),
so its maximum is at a \(u\) endpoint. A prime head has size \(1-u\).
All price inputs are rounded upward at \(10^{-9}\). Cells with inadequate
all-ones margin get price zero. Primitive endpoints use independent
hundredth-power comparisons on \(u^{39/100}\).

For a known support this solver proposes integer counts recursively from
large atoms down to small, recomputing the free space at each coordinate.
For the \(k>0\) tail envelope it uses a float score only to *choose* one
previously verified integer product and remainder; every candidate is
genuinely feasible, and the returned negative log bound is evaluated
upward in integer arithmetic with the actual chosen product/remainder.
For \(k\ge4\), all-ones counts and the ratio polynomial through the infinite
tail are evaluated by an upper lookup with 8192 ratio intervals.
Known products, mass, square-and-multiply lower \(\exp(-L)\), and matrix
weights are rounded down. A nonnegative integer power vector is tested by
every exact row dot product; `check_matrix.py` independently rereads the
binary matrix and checks the reported dots with unbounded Python integers.

Rows integrate the **parent**, columns specify the next child type/shape
uniformly. The path partition for \(d\) levels has lower bound
\(\mathbf1^\top M^{d-1}m/4\), with \(m_i\) the positive terminal
root mass (a terminal dimer has at worst two singleton half factors).
Thus testing \(Mf\ge \rho f\), not the transpose, is correct and costs no
per-level boundary constant. The strict finite mass surplus persists at
slightly smaller \(c\) by continuity of finitely many cell integrals.
This separates the full formal critical point from the published pure
prime-only bound; no new conclusion about actual optimal game play follows.

## Reproduce

```bash
g++ -std=c++20 -O3 -march=native -fopenmp dimer.cpp -o dimer
python3 -B inputs.py 144 4 6 2 >fine2.in
OMP_NUM_THREADS=2 ./dimer fine2.mat <fine2.in >fine2.csv
python3 -B check_matrix.py fine2
```

For the separate original-grid cross-check, `rebuild_original.py input`
regenerates the original integer inputs without using the submitted Python
code. Pass those inputs through the submitted C++ routine, then run
`python3 rebuild_original.py <matrix-output>` to check all 320 rows and
the exact ratio, outputting the full original integer test vector.
