# High-shape bounds inside the audited aggregate

At \(c=.60048\) a directed positive comparison gives
\[
                  P_{\rm clone,full}(.60048)\le1.999888994.
\]
In particular the ideal crossing is strictly above `.60048`.
This is not an actual Shortener strategy or an argument that
the saving exponent of either starter equals that crossing.
At `.601` the *same* 11,020 by 326 state space gives
`2.003155014`, which is on the wrong side of two.

The 177-shape reverse refinement, 19,590 fine states and 390
terminal classes, verifies
\[
 P_{\rm clone,full}(.60065)\le1.999909377,\qquad
 P_{\rm clone,full}(.601)\le2.002111108 .
\]
The rational chord with upper-endpoint weight \(144/3500\)
therefore gives
\(P_{\rm clone,full}(.6006644)\le249999995313/125000000000<2\).
Both are unrestricted integer positive-vector checks, using
16-bit upward-rounded secondary factors. This does not certify
`.601` or a new actual S strategy.

**A nonlinear upper operator.** Keep M2's six largest-atom
aggregate types for a newly integrated high root, but divide
each type into disjoint true rank-3/4 shape classes and an
unrestricted rank-at-least-five remainder. Independently bound
every shape's integral on each true child/grandchild profile
by \(d_j\), and reuse M2's profiled bound \(H_i\) for their sum.
For the last type use M2's separate disjoint tail, not another
copy of the whole \(H_i\). With \(v_j\ge0\) the actual test
potential after that shape, the needed high charge is at most
\[
 \max\Big\{\sum_j m_jv_j:\ 0\le m_j\le d_j,\
                       \sum_{j\in i}m_j\le H_i\ \ \forall i\Big\}.
\]
Exactly fill the caps from largest to smallest \(v_j\) in
each bin; the exchange proof is ordinary fractional knapsack.
No assumption that the physical continuation realizes these
simultaneously worst allocations is needed. The resulting
operator is monotone and homogeneous. One *positive* vector
with all nonlinear ratios \(\le R\) still bounds every power
by \(R^d\). Floating power iteration only chooses the vector;
the final sorts, finite capacities, sums and ratios are integer.
High shapes now expose every genuine leading axis to the next
parent, before the next older parent forgets them into the
original high bin. A native cell straddling a largest-atom
boundary can upper-bound two disjoint pieces by its entire
mass; the aggregate still bounds their true sum.

A low prime/dimer now uses an upper chord for the reciprocal
Jacobian. In the dimer's native independent orientation \(s\)
and residual \(u\) coordinates, \(1/(ab)\) is separately
log-convex: for fixed one coordinate the atoms are positive
affine functions of the other on each side of \(u=1/4\).
Interpolate the two \(s\)-endpoint values with equal weights,
then the \(u\)-endpoints at the directed mean of the true
residual-weighted slice. This is an upper quadrature,
not a midpoint substitution. The prior lower-Jensen path is
unchanged. If only one axis of a high head is exposed as a
future head, its unknown rest has a known total lower and
largest upper; greedily concentrating that rest minimizes
the finite smooth denominators through order four. For
fixed known axes the unknown-degree-\(j\) factors have form
\(1+C\prod_{i\in J}x_i\) by continuous AM–GM with the known
axes clamped. Concentrating two unknown coordinates decreases
the product: terms using both decrease and terms using just
one pair as \((1+cx)(1+cy)\). Flooring the synthetic lower
coordinates after scaling is conservative. A finite terminal
mass deficit has an \(O_K(z)\) cost as in the previous chart.

**High integrals.** `highshapes-native.json.gz` uses native
trimer cells and the reverse four-root cells. Every known
future coordinate is real; all remaining singleton mass is
priced only once as in the two-root theorem. The threshold
projection from a true low state to a coarser high integration
profile uses the supremum over **all** overlapping intervals.
For an exponent below `.601`, multiply each newly integrated
head by \(u_{\max}^{.601-c}\) using a directed logarithm.
Every rank-at-least-three head has \(u\le1/4\). A root
weight therefore changes at its own Mellin radius, not by
arbitrarily transporting a conditioned history.

`highshapes-reverse.json.gz` is the independent 4,780,032-cell
construction (exactly \(96^2\cdot192+28^2\cdot40\cdot96\)).
The reverse parametrization for rank \(r=3,4\) uses
\(t_r=1+z,\ t_i=2+s_i(t_{i+1}-1)\) and density
\(z^{1-c}(1+z)^{c-1} f(t_1)\prod_{i=2}^{r-1}g(t_i)\)
with \(f=(1-1/t)^{1-c}/(t-1),\ g=(1-1/t)^{1-c}\).
The power tables give directed upper coefficients; integrate
\(z^{1-c}\) by its primitive. Descending cost \(a_i=R_i/t_i\)
is increasing in each *earlier* independent shape coordinate
and decreasing in each later coordinate, including \(t_i\).
For fixed earlier shape coordinates,
\(t_i(\log R_i)'(t_i)\le1\) by induction: the derivative of
\(\log [R_i(1-1/t_i)]\) at the next variable is at most
\(s_i/(t_i-1)\le1/t_{i+1}\). This proves the sharp mixed
corner extrema in `reverse_upper_cells.cpp`; absolute residual
is increasing in all coordinates. This auxiliary source is
not needed for the native `.60048` sign.

```sh
OMP_NUM_THREADS=8 python3 upper_shapes.py .60048 native
OMP_NUM_THREADS=8 python3 upper_shapes.py .60065 reverse
OMP_NUM_THREADS=8 python3 upper_shapes.py .601 reverse
OMP_NUM_THREADS=8 python3 make_high_shapes.py native /tmp/high.gz
cmp /tmp/high.gz highshapes-native.json.gz
```

The artifact contains the chart, not a trusted sign. The native
chart was reproduced byte-for-byte. The original coarser exchange
and the direct `.601915287…` upper on the crossing use the
separate H9 sources.
