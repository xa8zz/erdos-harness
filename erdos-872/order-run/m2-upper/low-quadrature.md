# Directed prime/dimer geometry for the pair-lock transfer

In a dimer root let \(u\) be the residual and \(x\) the larger head.
The density before the head discount is
\[
 \frac{u^{-c}\,du\,dx}{x(1-u-x)},\qquad
 0<u<1/3,\quad (1-u)/2<x<\min(1/2,1-2u).
\]
`--clip-dimer` computes a two-sided positive mass on every intersecting
rectangle, including its clipped boundary. Put \(i=\lfloor mu\rfloor\)
and \(a=\lfloor mx\rfloor\). In units \(v=6mu\) the clipped width in
\(12m x\) coordinates is
\[
 w(v)=\big[\min(12(a+1),6m,12m-4v)-\max(12a,6m-v)\big]_+ .
\]
Every breakpoint is an integer: the intercepts and crossings occur at
multiples of \(1/(6m)\) in \(u\), including \(u=1/3\).
Thus the width on \([j,j+1]\) is between its two endpoint values.
Multiply these by independent outward rational enclosures of
\(\int_{j/(6m)}^{(j+1)/(6m)}u^{-c}\,du\). For the upper mass, the
denominator \(m^2x(1-u-x)\) is at least
\((a+1)(m-i-a-2)>0\): move \(u\) to its upper boundary and then \(x\)
to its upper boundary, using \(x\ge(1-u)/2\). For the lower mass, it
is at most \(a(m-i-a)\) if \(2a\ge m-i\), otherwise
\((m-i)^2/4\). These upper/lower masses replace, respectively, the
old integral over the whole intersecting box and the old subtraction
only over wholly inscribed boxes. Rank-at-least-three root bins must
subtract only the lower dimer mass.

## Factoring the exterior at the two heads

No exterior subset contains both current dimer heads. Its discount is
therefore the product of three disjoint blocks: no head, first head
only, second head only. For a prime root only the no-head block remains.
`--fast-low` bounds each block by the better of the two [old shape
majorants](locked-upper.md), rather than taking one minimum after
multiplying all three. All known child subsets receive the
[pair-lock/smooth price](quotient-pair-locks.md); synthetic coordinates
receive at most the existing smooth degree-three baseline.

With `--low-degree K` (\(3\le K\le8\)), the smooth baseline can also
retain higher degrees on synthetic atoms. Within each block the extra
positive denominators have product at least one plus their sum; the
native evaluator uses this latter conservative value. It is computed
*after* constructing the smooth majorant and does not assume that
the approximation itself has a separate majorization property.

The code precomputes, per residual and child type, the eligible
synthetic smooth monomials and the small exact coordinate pools.
All branch, pair-lock, singleton and floor tests use integer costs.
Only the products of positive factors use binary64. Both sketches
have at most nine coordinates (tail bins are filled up to a cap at
least one eighth), including at most two known ones; in the separate
native checker we permit three. At most 129 degree-\(\le3\) factors
occur in any one sketch/block, plus at most eight positive exact
ratios. Each known or smooth weight uses fewer than 16 rounded
operations, all multiplications/divisions of nonnegative values
and addition of one, with no cancellation. A factor-ratio error is
at most \((1+\varepsilon)^{40}\) in either direction, where
\(\varepsilon=2^{-52}\); multiplying three paired blocks and the
scale \(10^{12}\) costs less than
\((1+\varepsilon)^{20000}<1+2^{-36}\). Taking the minimum of
two upper approximations does not accumulate an additional error.
Costs and integers converted to binary64 are exact at these grid
bounds, and all positive intermediate products lie well within the
normal range. The optional higher-degree aggregate introduces fewer
than 512 nonnegative summands per group, with the same well-within-
normal coordinate products; including them still satisfies the
displayed error allowance. Before conversion to the fixed-point upper, multiply
by \(1+2^{-34}\), ceil, and add one unit. Compile using ordinary
binary64 semantics, not `-ffast-math`.

High and low grids can be refined independently. With dimer types
enabled the existing high-root estimate is one child-independent
upper coefficient per maximum-head bin. `--high-output` records
those coefficients, and `--high-input` reuses them at matching
exponent, maximum-head bins, split rank and offer rule. The export
must itself use a valid directed run; an arbitrary JSON file is not
a certificate. This is an experimental interface, not a new sign.

`python3 low_quadrature_checks.py` checks the native factor rule on
440 independently computed rational sketches, and the exact polygon
linearity and denominator bounds on 3,717 small-grid segments. On the
`1440/72` mesh at \(3/5\), boundary clipping changes the upper bound
from 2.03259614 to 2.03070392; separate block pricing gives
2.03069956. These remain above two. Substituting the independent
[absolute high-rank charts](quotient_chart/README.md) and retaining
the fine `5760/240` low geometry gives 2.00620803; using twelve
prime-memory bins, 48-by-32 dimer types and smooth degree seven
gives **2.00514313**. These are directed bounds, not a \(3/5\)
contraction.
