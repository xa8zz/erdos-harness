# M1 hour 3 checkpoint

**Main theorem.** At fixed number of generic prime bands and fixed
positive log sizes, the *same labelled game* has matching P/S values
\(\prod_{\varnothing\ne I} b_I/(1+b_I)+o(1)\) on its full transverse
target box ([proof](round-03-transverse.md), `792fdb0`; independently
audited on the oracle track at `31d2fa3`). This is genuine minimax,
not an unconditional opening exponent. In addition, deleting prime
powers preserves that exponent ([proof](round-03-squarefree.md),
`c02956a`).

**Pure-path extrapolation.** The infinite all-coupon model has rigorous
signs \(.61<c_{\rm clone,pure}<.625\), with finite-memory radar near
.614 ([certificate](round-03-clone-pressure.md), `773194e`). The
[new macro-cut bound](round-03-macro-seam.md) proves its fresh-block
pressure differs from the infinite pressure by only \(O(1/d)\).
At \(c=2/3\), depth-two fresh-block amplitude is at least 1.68022
and depth-three at least 1.97091. Trading these for game bounds needs
an actual weighted hereditary restart; losing \(o(\#\text{handles})\)
old S moves does **not** suffice, by the explicit reachable example
there with every handle down and every single extension live.

**New strategy ingredient.** In a fixed pool, Cartesian boxes avoiding
\(e\) arbitrary forbidden points have fractional cover cost
\(O_r((e+1)^{1-1/r})\) in every fixed rank \(r\). With actual stored
rectangles immune to later proper-subcontext attacks, the arithmetic
single-pool strategy has new rank-\(s\) proxy loss
\(\log^{O_s(1)}(B)/B^s+m^{-1+o(1)}\) in addition to inherited
lower losses ([proof and online scheduler](round-03-sparse-rectangles.md)).
The proof does not by itself control the number of changing
high-prime coatoms at growing depth. Using only a blanket density
\(2^{-2^R}\), uniform discrepancy from the smallest band
\(\log\log p\ge\tau\log\log N\), and a cap of \(R\) cloned labels
also fails as a method: it requires \(R\log 2\lesssim\tau\log\log N\);
avoiding a superexponential cost over rank-\(s\) masks requires
\(R/d\ge e-o(1)\) by \(b_S\le(R/s)^s\). Even ideal prefix halves then
give gain no larger than
\(\max_\rho \rho[1+\log((1-e\rho\log2)/(2\rho))]<.290\).
This does not constrain algorithms that protect selected packs
proactively instead.

**Status at this checkpoint.** The opening bracket remains the other
tracks' audited \([.59,24/35]\); neither comparison to \(5/8\) is
settled. The next joint is to protect both sides of the macro boundary
with cost per block subexponential in its depth; the single-minimum-
pivot model is a promising strictly simpler subcase than all-coupon
cloning. No Lean work this round.

Approximate exclusive wall-clock split, 04:53:58–05:49 UTC (~55 min):
~40 min theory/exploration and proof, ~12 min empirical/oracle and
directed arithmetic, ~3 min independent checks/audit, 0 min Lean.
