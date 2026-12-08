# `60233af` banked .601 upper: independent source checks

The rank-5/6/7 chart covers exactly the ordered stopping roots (apart
from null faces): write \(t_j=R_{j-1}/a_j\), \(1<t_r<2\) and
\(2\le t_j\le1+t_{j+1}\) before it. Thus
\(z=t_r-1,\ y_j=(t_j-2)/(t_{j+1}-1)\) form the unit cube.
The tilted density is \(f(t_1)\prod_{j=2}^{r-1}g(t_j)\,
z^{1-c}(1+z)^{c-1}\), where \(g(t)=(1-1/t)^{1-c}\) is increasing
and \(f(t)=g(t)/(t-1)\) is decreasing. The native table rounds up
the integral of the last factor using the exact power primitive
and the decreasing last denominator. The other table factors are
taken at opposite, correct endpoints. For coordinate bounds,
\[
 a_j=t_1^{-1}\prod_{i<j}(t_i-1)/t_{i+1}
     =t_1^{-1}\prod_{i<j}\{y_i+(1-y_i)/t_{i+1}\}.
\]
This proves \(a_j\) decreases in reverse coordinates at or after
\(j\), whereas its original formula \(R_{j-1}/t_j\) proves it
increases in earlier reverse coordinates. The mixed corners in
`TailBox` are therefore valid at all ranks; a straddling largest
axis may be charged to both true disjoint bins, an overcount only.

The signed bank update has derivative proportional to `room−k`.
The enumeration branches over **zero as well as positive**
multiplicities; it upper-bounds both the integer product on each
actual mask and its product-times-slack in *next residual units*.
All admissible counts are included by the two independent upper
ceilings. Singular end share 1 saturates upwards. For a fixed
proper root submask its own nonempty coupon and the entire set
of its distinct singleton future extensions are disjoint. The
correction for missing terminal residual at distance \(d\) for
the new bounded ranks is \(O(2^7 2^{-d})\) per mask: take one
copy of every selected atom, leaving the omitted atom's slack
\(\ge2^{-7}\). There are \(<2^7\) masks per such root, so the
correction summed over the full word is a constant, not per-head.
The old rank-at-least-eight price has its own fixed-degree
boundary correction. The `5febc45` v2 and v3 aggregate producers
both add the identical old tail vector; subtracting it before
the replacement is legitimate. Hölder at .601 has exponent
`1/300` towards `.9`; the integer root routine rounds up.

The high-known-neighbor price pays the interpreted singletons
first. When their known lower inverse offers sum to less than
the required total inverse mass, only the **remaining** deficit
is added to the denominator, using
\(\prod(1+b_i)-\prod(1+a_i)\ge\sum(b_i-a_i)\) for \(b_i\ge a_i\).
Rounding the already bought inverse sum upwards is conservative.
The banked secondary table is the identity, not a second charge,
on this branch. In the high-row transfer one LP per largest-axis
bin enforces both the total and individual upper masses against
the same nonnegative witness. Rank ≥8 is added exactly once.
Ceilings are upwards, including the intermediate 16-bit storage
of a number at most 50,000. The final nonlinear Collatz sum uses
the integer vector itself, not the floating proposed ratio.

**Independent adversarial checks on the retained source:**

- `h11-tail-oracle.py` constructs 396 exact rational rank 5/6/7
  roots from 132 actual official-grid cells (lows, highs, mixed
  corners and endpoint singularity cells). A separate enumerator
  of 6,838,662 feasible integer count vectors directly in
  **absolute original units** tests all 29,172 proper-mask
  sets' own and slack caps against both the native bank and its
  independent absolute cap. Zero violations.
- `h11-high-oracle.py` uses 40 representative *actual merged*
  future-profile cap maps, 1,598 typed shapes plus six residual
  atoms. Instead of the native primal sorting it solves the
  independent dual \(\min_s Hs+\sum_j d_j(w_j-s)_+\) in each bin
  for 120 full actions, including 156 active multilevel cap cases.
  Exact integer equality everywhere. The original joint-tail
  array and the separate rank sums were checked at source.
- `h11-reachable.py` eliminates rational inequalities exactly:
  all 1,598 potentially boundary-straddling typed receiver
  summaries admit an actual canonical root satisfying their
  rounded lower coordinates, residual, strict ordering and
  interior largest-axis bin. This matters for bounding the
  witness's numerical scale even on conservatively grouped states.

**Integer range check.** A conservative row sum for the unweighted
upper operator is \(<3.2\): prime endpoint chords are below
\(1+2u\) on \([0,1/2]\); dimer reciprocal factors are \(\le8\)
before \(1/4\), \(\le9\) after, with widths \(u/2,(1-3u)/2\).
Integrating these gives a combined low upper \(<3.07\).
Even the sum of the six inflated maxima of M2's original upper
rows is \(<.015\). MS/A rounding is negligible at this margin.
For the lower row sum fix any compatible concrete pair of future
roots. For a newly prepended prime with \(u\le1/20\) the *entire*
ideal log debit is bounded by
\(\sum_{k\ge1}(ku/(1-u))^k/k!\le e u/(1-(1+e)u)<.168\), by
the equal slack allocation. Integrating these prime candidates
alone supplies \(>.6\) in every row. The high proxies of rank
at least five are realizable in every largest bin (or directly
by taking sufficiently many nearly equal tail atoms); all low
classes have actual native cells. Therefore 10 normalized
positive iterations from ones put the rounded witness below
\(2\cdot10^{15}\), allowing ordinary double summation error.
The 128-bit main accumulator is then bounded by
\((10^{10}\cdot50000\cdot10^7)\,3.2\,(2\cdot10^{15})
<3.3\cdot10^{37}<2^{128}\); its final billion multiplier is
applied **after** dividing by `SB*sp`. The `SSS` numerators in
the unpaid-deficit step are \(\le10^{36}\). No silent integer
wrap or direction reversal was found.

This audit does not claim to have rerun the large producer or
the complete 20-million-entry positive vector; those are the
separate official replays.
