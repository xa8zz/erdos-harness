# A sparse-guard box bound in every rank

**Combinatorial theorem, no arithmetic assumptions.** Let \(r\ge1\).
In a finite \(r\)-dimensional Cartesian table with \(e\) forbidden
points and arbitrary nonnegative weight \(W\) on its allowed points,
some Cartesian box disjoint from the forbidden set has weight at least
\[
                 W/\big[C_r(e+1)^{1-1/r}\big].                 \tag{1}
\]
For \(r=2\) this recovers the sparse weighted biclique estimate used
by M2. Constants depend only on \(r\). This proof gives a fractional
cover of the allowed cells by safe boxes of total weight at most the
denominator. It is not an enumeration of all maximal boxes.

**Proof.** The empty forbidden set and rank one are immediate. Fix a
proper nonempty coordinate subset \(I\) of size \(s\). Call a value
assignment on \(I\) heavy if its link contains \(e_I>e^{(r-s)/r}\)
forbidden points. There are at most \(e^{s/r}\) heavy assignments for
this \(I\), since their links are disjoint. Cover each heavy slice by
the induction hypothesis on its other \(r-s\) coordinates. Its boxes,
extended by singleton fixed coordinates, are safe in the original
table. The sum of the costs for this \(I\) is \(O_r(e^{1-1/r})\):
by Hölder,
\[
 \sum_{\rm heavy}e_I^{\,1-1/(r-s)}
 \le (e^{s/r})^{1/(r-s)} e^{\,1-1/(r-s)}
 = e^{\,1-1/r}.
\]
The exponent zero is interpreted as the number of heavy slices.
Sum over the at most \(2^r\) choices of \(I\).

It remains to cover each allowed target \(x\) through which no heavy
slice passes. Sample values on each of the first \(r-1\) axes
independently with probability \(p=e^{-1/r}/(4r)\), where here
\(e^{-1/r}=1/\sqrt[r]{e}\) uses the **number of forbidden points**.
Keep on the last axis every value having no forbidden prefix inside
the sampled sets. The result is a safe box. Conditional on sampling
the first \(r-1\) labels of \(x\), consider a forbidden cell with the
same last label and Hamming distance \(h\) from \(x\) in those first
coordinates. For each choice of the differing coordinates there are
at most \(e^{h/r}\) such cells by nonheaviness, and each is retained
with probability \(p^h\). There is none at distance zero. The chance
that the last label of \(x\) is rejected is at most
\((1+p e^{1/r})^{r-1}-1<1/2\). Scaling this random box distribution
by \(2p^{-(r-1)}\) covers each light cell fractionally to weight at
least one. Combine the covers. Averaging gives (1).

**Online consequence.** If at most one point can be forbidden per
answer, greedy application of (1) covers a side-\(L\) table (apart
from expressly sacrificed forbidden proxies) in
\[
 O_r\big((C\log(2L))^r
       +(e_0+1)^{1-1/r} C\log(2L)\big)
\]
P moves if the box price has an additional factor \(C\ge1\) and
\(e_0\) proxies preexist. The unclaimed count is at most
\(L^r\exp[-C_r^{-1} C^{-1}\sum_{j<t}(e_0+j+1)^{-(1-1/r)}]\)
after \(t\) P moves. When it drops below 1 it vanishes.

## Arithmetic realization through every fixed repeated rank

This is a *single fixed guarded pool*, not all the coatoms of a
full terminal prime path. Suppose \(f a_i\in D\) for \(m\) distinct
equal-cost-bin primes \(a_i\nmid f\); any carrier containing \(f\)
and at most \(B=m^{o(1)}\) pivot primes fits. Assume at most \(m^{1+o(1)}\)
past S moves and \(B\to\infty\). Fix maximum rank \(r\), put
\(L=\lfloor B/r\rfloor\) and take \(m/L-O(m^{1/2+o(1)}/L)\) disjoint
actual protected \(L\)-blocks. To obtain them, associate one pair of
pivot labels with each S spoiler dividing \(f\) times a prospective
batch (a zero/one-label spoiler is impossible). Avoid those pairs.
In \(j\) ungrouped labels a graph with \(E\) such edges has independence
number at least \(j^2/(j+2E)\). Thus blocks are available until
\(O(L+\sqrt{LE})=m^{1/2+o(1)}\) labels remain; this phase itself takes
at most \(m/L\) P turns. Every stored block is a full \(f\)-decorated
product in \(D\).

Process tuples of \(s\) different retained blocks in successive ranks
\(s=2,\ldots,r\). A table cell chooses one pivot from each of these
blocks. For each good table \(J\), store actual played products
representing boxes, covering all its cells except those lost through
earlier excluded subtables and explicitly recorded proxy cells.
For fixed \(s\), the number of its boxes and its *newly* sacrificed
cells are both at most \(\log^{O_s(1)}(2L)\).

Assume this holds for earlier ranks. Exclude a table if it uses an
already excluded subtable. Also exclude one hit by any full-block-
support \(J\) spoiler **before** the current rank (a polylogarithmic
threshold in place of one would work). There are at most
\(m^{1+o(1)}+O_r((m/L)^{s-1}\log^{O_r(1)}(2L))\) such previous
turns. Each full-support spoiler has just one block-index set.
Consequently direct prefix-excluded tables form at most
\(m^{-1+o(1)}\) of the rank-\(s\) tables; the same statement for their
extensions follows by averaging, with \(s\) fixed.

In a good \(J\) retain only cells all of whose proper block projections
are covered by stored rectangles. Among any nonnegative weight on these
cells, classify each cell by one witnessing stored rectangle in **each**
proper subtable. There are at most
\(\prod_{I\subsetneq J}\max(1,\#\text{rectangles at }I)
=\log^{O_s(1)}(2L)\) classes. The largest-weight class has the
corresponding fraction of mass. Intersect its chosen rectangle side
sets on every relevant axis; the resulting product contains the
class. Any move with proper block support that divided a carrier from
this box would divide one of the actual stored witness products, which
is impossible. This remains true for S moves with *multiple labels in
one block*: having protected the individual cells alone would not
suffice.

For each S move of full support \(J\), forbid one proxy point by taking
one of its pivot factors from each block. Avoiding these points in the
chosen box is sufficient for genuine legality, even if an S integer
has extra factors and was harmless. Apply (1) with weight on the
class; the union of the selected side sets, times \(f\), fits because
\(s L\le B\). Mark the resulting actual box in \(D\), not merely an
abstract score. A full-support S move affects at most one unfinished
table of the current rank. Answer there, and when S hits none, advance
any unfinished table. Each such table has at most its number of local
P turns plus one new proxy, so the online bound gives
\(\log^{O_s(1)}(2L)\) turns there. Later S moves after completion cannot
invalidate its stored rectangles; subsequent ranks use the containment
test, not arbitrary unions of rectangles. This proves the induction.

Thus new rank-\(s\) proxy loss over the full \(s\)-cell population is
\[
   O_s\!\left(\frac{\log^{O_s(1)}(2B)}{B^s}\right)+m^{-1+o(1)}.
\]
There is **also inherited loss** from bad lower projections; e.g.
rank-two loss can dominate the aggregate. This count concerns one
pivot per different block. A uniformly sampled fixed number of
distinct pivots collides in the same block with probability
\(O_r(L/m)\). Large template widths cause no fixed-rank Jensen
penalty in this mechanism. No uniform estimate in the number of
*different high coatom contexts*, nor in \(r\asymp\log\log n\),
has been proved. A crude recursion for the polylog exponents already
contains \(s\sum_{\ell<s}\binom{s}{\ell}A_\ell\).

`guard_rectangles.py` constructs the entire heavy-slice plus sampled-
box fractional cover in rational arithmetic for small arbitrary
forbidden sets. It explicitly verifies that every positive-certificate
box is safe and every allowed point has coverage at least one.
