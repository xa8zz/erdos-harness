# A playable drift-certified trimer witness at .603

**PASS `5957122` with `13fa7b6`.** Both starter lengths are
\(\gg n/(\log n)^{.603-\epsilon}\). With the independently validated
short game at .595, the common saving-exponent liminf and limsup
lie in \([.595,.603-\epsilon]\). The bounded-rank statement is for
profitable witnesses satisfying its two drifts, not a claim that
every higher-rank profitable law automatically satisfies them.

**The trimer integral.** After the first two failed crossings and
the last successful one, sorting gives
\[
0<u<1/4,\quad (1-u)/3\le a\le\min(1/2,1-3u),\quad
(1-u-a)/2\le b\le\min(a,(1-a)/2,1-2u-a)
\]
with \(z=1-u-a-b\). Thus the \(b\)-width equals
\(\min(3a-1+u,u,1-3u-a)/2\). One relative coordinate on each
interval covers this chart once. The \(a\)-width changes formula
at \(u=1/6\), an exact fine-grid edge. For each angular endpoint,
the three \(b\)-width-to-\(u\) candidates are fractional-linear
on a residual cell; for fixed \(u\) each is monotone in the first
angular coordinate. Consequently corner minima are directed, also
at \(u=0\) by the one-sided limit (the first term is identically
zero on the lower angular edge). For the \(b\) endpoint, enclose
all three affine pieces *before* taking their minimum. The actual
map from the second angular parameter to \(b\) is increasing, so
even conservative independently bounded endpoints give valid
coordinate bounds.

The proof uses only the original nonnegative lower fine-cell
masses. Each internal group keeps a fixed Markov category, sums
its incoming masses and encloses every member's coordinates.
Floating grouping keys do not integrate the enclosing hull, and
so merging more coarsely can only weaken the certificate. The
outer parent is evaluated on the fine cells of the same proposal.
Both evaluators use the trimer successor for the coarse \(4u\)
bin and the composite flag.

**The bank and the actual transfer.** Inside a trimer every
nonempty mask has an immediate stop (seven) and all eight masks
have continuations; at the outer parent only the complete head is
excluded, for its separate half. Every count proposal is checked
with full actual selected costs at upper endpoints. The linear
majorant adds \(a+2b+4z\) by grouping subsets according to their
smallest selected atom. The true functions are monotone at fixed
bank; clipping the all-one continuation and falling back to the
reciprocal table on a dropped bank have the same justification as
`banked-605/audit.md`.

At every fixed head rank \(r\), the failed earlier tests preserve
at least half the remaining budget and the final test takes over
half. Thus the last atom exceeds \(2^{-r}\) in parent units and
every atom exceeds the outgoing residual. A complete head in a
physical donor is uniquely its first successful sorted prefix;
if it occurs in a repeated-bin carrier, a skinny corner contains
it because admitted head bins are distinct. A partial head
can belong to many completed types and must stay in the shared
exterior job. Replace the far slack constant by \(2^{-R}\), the
new individual-rank contribution by
\(H_h=\sum_{\ell=1}^{r_h}2^\ell a_{h,\ell}\), and preserve
\((2^{r_h}-1)2^{\sum_{v>h}r_v}\) proper first-omission masks.
The positive haircut is \(\xi=(1-\omega)^{RD}\), not one per head.
These are uniform constants at fixed \(R\), not at growing rank.

For a first differing head use genuine compact product boxes in
\((u,a_1,\ldots,a_{r-1})\). A nonconstant ternary signed vector
\(\sigma\) has slope \(\sigma_j-\sigma_r\in\{\pm1,\pm2\}\) in
some free coordinate, after fixing \(u\) and every other shape.
This includes trimer cancellations beyond pair swaps. A constant
nonzero vector selects the whole signed head and dominates its
lower tail. The resulting bad probability before slab conditioning
is \(O_{R,\mathrm{boxes}}(\beta)\) per whole macro because
\(\prod 3^r u\) contracts. The ascending atom-coordinate Jacobian
is \(du\prod_{j<r}da_j/(u\prod_{j\le r}a_j)\), with no factorial.

**Replays.** Immutable policy SHA-256
`d0e7cb4102ed198dd1e2810892d4ab8caa0cc172b7fbe8e9bd0ec15858201314`,
32 states and 288 categories. Exact post-half log surplus
\(150650511030/10^{14}\), hence pressure
\(\ge 200301301022060/10^{14}>2\). Row upper drifts
.48229042775982 for \(3^r u\), .67472239599619 for
\(2^r\sqrt u\), and -2.1540849122142 for \(\log(2^r u)\)
plus parent-attributed cost. Stationarity transfers the last mean
to the minimum-pivot book, not to every conditional row. The
finite shape check reproduced 180 individual prices, 2,510 proper
prefix exclusions and 49,080 nonconstant signed directions. A
separate read of all 197,548 fine cells found minimum directed
mass 120,208 in \(10^{-16}\) units. On the submitted expense matrix
`banked-605/stationary.py` solves the 32 invariant equations
exactly, giving pressure \(\ge200301301022099/10^{14}\) with its
independent logarithm enclosure. The stationary dimer and trimer
rates times \(10^{14}\) are in \([3423157472607,3423157472608]\)
and \([323863089706,323863089707]\), respectively.
