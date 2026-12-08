# Directed rank-five-and-higher rows at \(c=3/5\)

These are absolute upper rows for the canonical-parent root contribution. Output bins are
\([i/12,(i+1)/12]\) for \(i=0,\ldots,5\), and entries are integers in units of \(10^{-12}\).
Take entrywise minima between independent bounds for **the same** rank bucket; add only
disjoint rank buckets. The integer price is the quotient pair-locked smooth price of
`79e8dfb`, not an additional offer.

## Common pointwise enclosure

The complete configuration consists of the ordered stopping root and the normalized
child scaled to the residual. Every child coordinate is no larger than the smallest
root head, since the stopping residual is smaller than that head. Write \(D=2^{30}\)
for the coordinate denominator.

Two disjoint families of factors \((1+\mathrm{offer})^{-1}\) are charged directly:
root subsets whose every coordinate is known, and supports containing at least one
unknown coordinate. In the second family use \(k^k\prod x_i\) on degree \(k\) up to
the stated cutoff. For the finite charts omit supports containing the entire root.
For a rank-\(\ge r\) bucket truncated at degree \(K<r\), all supports charged are
exterior. No fictitious coordinate receives an integer offer.

For a box of known coordinates, the slack for a selected support is at most the
smaller of (1) one minus the sum of selected lower endpoints and (2) the unobserved
residual upper endpoint plus the sum of omitted known upper endpoints. Also test
prefix-residual bounds: after fixing a largest-head prefix, add the omitted upper
endpoints in that prefix and subtract the selected lower endpoints outside it.
Use the minimum of all such slack bounds. A label with
lower endpoint exceeding this bound is certainly compulsory. Strip these labels,
and let \(k\) be the number of remaining possibilities. If this leaves no label
the price is one; if it leaves one or if the sum of the two least lower endpoints
exceeds the common slack bound, use the directed integer quotient with that slack
bound and least lower endpoint. Otherwise apply smooth AM–GM to the remaining
possible labels, using the smaller of one minus the compulsory lower sum and the
slack bound plus the remaining upper sum as a capacity upper bound. It is safe to
leave more possibly compulsory labels in the smooth calculation: fixing an extra
label to one can only increase the clamped offer, by the real AM–GM inequality.
The true pair lock cannot decrease this smooth offer.

For smooth mixed supports, move mass to the smallest known head by scaling the
unknown group proportionately down to its residual lower endpoint. This decreases
the denominator product. Indeed, fixing all other atoms of a support, if both
one-atom alternatives are present, the paired factor
\((1+Cx)(1+Cy)\) does not increase under concentration; if only one is present it
can only be the unknown alternative. The factor using both also does not increase.
This proves the same statement when all-root supports are excluded. Within each
group its symmetric denominator is Schur-concave under the denominator-product
convention just proved. Majorize the shifted head group by cumulative bounds on
its largest \(k\) sums, maximizing over whether the shifted head was included;
sort the differences if needed (sorting can only increase those cumulative
bounds). In the unknown group majorize by its largest bound and any non-crossing
bounds used below. In a finite chart with a child profile, the leading child
coordinate has a directed known interval and the remaining child mass is packed
to its profile-derived cap. The profile-independent choice is the one-atom child
majorant. A mixed support involving only known heads and the actual leading
child may receive an additional ratio credit. The credit is at most one, using
the upper smooth numerator and directed lower actual-offer denominator.

### Compulsory real heads in mixed supports

Fix a selected subset \(S\) of genuinely known root heads and a degree \(q\)
in unknown atoms. If a label of \(S\) exceeds the slack upper for \(S\) alone,
it remains compulsory after selecting unknown atoms. Strip all such labels.
With \(z=\prod_{i\in T}x_i\) for the selected unknown \(q\)-subset \(T\),
the old smooth offer is at most \(A z\), and the clamped smooth offer after
stripping is at least \(Bz\). Here \(A\) uses upper known endpoints, and
\(B\) uses lower retained known endpoints and the upper remaining capacity
\(1-\sum_{\text{stripped}}x_i^{\rm lo}\). Both coefficients are independent
of \(T\). The actual quotient offer is no smaller than the clamped smooth
one. If \(B>A\), the additional log denominator is therefore at least
\[
f(z)=\log(1+Bz)-\log(1+Az).
\]
This is increasing and concave, and \(f(0)=0\), so
\(\sum_T f(z_T)\ge f(\sum_Tz_T)\). The elementary symmetric sum
\(\sum_T z_T\) is bounded below by the same packed unknown group: elementary
symmetric sums decrease with concentration, as seen by grouping terms
using zero, one, or two of the affected atoms. Shrinking the group's mass
proportionally can only decrease these sums. No unknown coordinate is
assigned an integer price or assumed to equal a synthetic coordinate.

For calculation let \(L\) lower-bound \(B\) times the packed symmetric sum,
and let \(U\) upper-bound \(A\) times that **same directed lower** symmetric
sum. If \(L>U\), the extra log bill is at least
\((L-U)/(1+L)\) by integrating \(1/(1+t)\) from \(U\) to \(L\).
Alternatively it is at least \((L-U)/2\): individually \(Bz_T\le1\) by
AM–GM, so the per-support log bill is at least \((B-A)z_T/2\).
`continuation.cpp` takes the better lower bill. In the finite charts only
degree one in the unknown group is credited. If no largest-child integer
upgrade is used, the symmetric sum is the entire residual and the exact
ratio \((1+U)/(1+L)\) is applied for each \(S\). Otherwise this applies only
to child atoms other than the known leading child, and their residual is
bounded below by \(u_{\min}(1-\mathrm{profile}_{\max})\); the implementation
uses the half-log estimate for this smaller group. Thus these credits
never repeat the leading-child ratio.

## Exact ranks 5, 6 and 7

Use the two final factors at their own remaining scale:

\[
s=x/(3+v),\quad B=(1-(1-v)s)/2,\quad C=(1-(1+v)s)/2.
\]

Apart from null boundaries, \(x,v\in[0,1]\) encode exactly \(B\le1/2\),
\(B\ge C>s\). The tilted measure on this chart is
\(x^{2/5}/(2BC(3+v)^{7/5})\,dx\,dv\). The primitive in \(x\) is
\((5/7)x^{7/5}\), and \(BC\) decreases in \(x\) and increases in \(v\).
A prepend replaces a normalized tail of largest \(L\) by
\((a,(1-a)\cdot\mathrm{tail})\), with \(a\in[L/(1+L),1/2]\), and attaches
the density \((1-a)^{-3/5}\,da/a\). Intersect with the outer output bin
and map each interval linearly onto a fresh \(y\in[0,1]\).
The exact-rank lower cutoff \(1/(q+1)\) at normalized rank \(q\) is
valid since the sum of the \(q\) heads and the stopping residual is one
and each is at most the largest. An empty intersection has width zero.

The chart factors have correlated corner extrema. Each prepend is a monotone
function \(A(L)\) of its input lead; on any differentiable piece
\(A'(L)/(1-A(L))\le 1/(1+L)\). Without clipping the upper endpoint below
the allowed interval, \(A(L)\ge L/(1+L)\) and
\(A'(L)\le(1+L)^{-2}\). Thus after \(m\) further prepends \(A_i\), an
internal lead \(L\) contributes \(L\prod_{i=1}^m(1-A_i)\), increasing in
\(L\): the magnitude of the logarithmic derivative of the product is
bounded by
\[
\sum_{i=1}^m \frac{1}{(1+(i-1)L)(1+iL)}
=\frac{m}{1+mL}<\frac1L.
\]
An outer clipped constant piece has derivative zero and loses no term.
An internal factor decreases as a more outward chart \(y\) grows
(it is only rescaled), and increases with its own or any inward \(y\)
(the dependence is through its own lead). For the base pair the second
factor is also decreasing in \(x,v\) after prepends: \(C/B\) decreases in
\(x\), \(B\) decreases in \(x\), and \(C\) decreases while \(B\) increases
in \(v\). The residual \(s\prod(1-A_i)\) increases in \(x\) and decreases
in \(v\) and all \(y\)'s. Track the current lead at each factor's own
extreme corner; the next scaling then uses the same corner, not the
global extreme of the lead. This avoids interval dependency without
replacing the chart or using nondirected evaluation.

For each row choose a nonnegative reference \(\beta\). The contribution
is bounded by \(\beta M^+ + \sum (p-\beta) m^\pm\) using upper cell measure
for a nonnegative deviation and lower measure for a negative deviation.
Here \(p\) is a pointwise upper on price, \(M^+\) is an independent upper
on exact-rank mass, and the sign is applied before rounding. Multiple
references use independent upper bounds; the verifier takes their minimum.
The native chart uses denominator \(10^{16}\), rounded up to \(10^{12}\)
only after summing.

The alternative forward chart (`--mode 4`) exposes the \(r-2\) known
heads before the final pair. At prefix depth \(d\), the next normalized
factor ranges over \([1/(r-d+1),C(L)]\), intersected with the original
root bin for the first factor; this omits only regions with no exact-rank
completion. An empty interval is evaluated with zero width. The final
pair is the same square chart subject to \(B\le C(L)\). At fixed \(v<1\)
this clips \(x\) to \([\tau,1]\), where
\(\tau=\min(1,(1-2C(L))(3+v)/(1-v))\). For \(C(L)=1/2\) take \(\tau=0\).
The directed \(\tau\) endpoints come from monotonicity in \(v\) and \(C(L)\);
mapped to \(x=\tau+(1-\tau)w\), the \(x^{2/5}\,dx\) measure is bounded
by its tabulated power endpoints and the directed width, using the
unclipped primitive when \(\tau=0\). The exact-rank mass reference and
known-factor prices are otherwise unchanged.

## Normalized continuation chart for rank buckets

For exact rank \(q\), or at least rank \(q\), let \(F_q(t)\) be the tilted
root mass with largest coordinate at most \(t\). For \(q\ge2\),
\[
F_q'(a)=(1-a)^{-3/5}F_{q-1}\!\left(\frac{a}{1-a}\right)/a
\quad(a\le1/2).
\]
An exact-rank cumulative is zero below \(1/(q+1)\); an at-least-\(q\)
cumulative equals the unrestricted composite cap law up to \(1/q\).
`tail.py` and `separate.py` implement directed Darboux sums for these
recurrences and the exact-rank-one primitive.

After observing the previous normalized factor \(L\), the next
non-crossing factor is \(a=C(L)y\), for
\(C(L)=\min(1/2,L/(1-L))\) and \(y\in[0,1]\).
Its tilted density before the next recursion is
\((1-C(L)y)^{-3/5}\,dy/y\). For a fixed range in \(y\), the conditional
rank mass \(F_q(C(L)y_1)-F_q(C(L)y_0)\) is increasing in \(C(L)\);
this follows from the displayed derivative after substitution. Thus
bound both endpoints of the cumulative difference at the **same** lower
or upper normalized cap. Above the recurrence's start, differences of
lower Darboux cumulative values bound the local increment below; differences
of upper values bound it above. Else take the opposite enclosure endpoints.
Rescaling from the support code's integer denominator costs one unit
outward in a same-direction difference.

For positive \(y\) cells, enclose the preceding \((1-Cy)^{-3/5}\,dy/y\)
coefficient independently. Use the convergent
\(\log(b/a)=2\sum_{j\ge0} ((b-a)/(b+a))^{2j+1}/(2j+1)\) with a geometric
upper remainder. Under \(dy/y\) the mean of \(y\) is between the harmonic
and arithmetic endpoint means. The harmonic bound follows from the
trapezoidal upper bound on \(\int_a^b dy/y\); the arithmetic bound
follows because the density is decreasing. Jensen at the lower mean
gives a lower tilted coefficient, and a chord averaged at the arithmetic
mean gives an upper coefficient. The cell at zero is bounded directly
by a cap cumulative, without evaluating a logarithm at zero.

For known-head coordinate enclosures, two successive steps admit the
identity \(R_{\rm before}\, y\,\min(L,(1-L)/2)\) for the next absolute
factor, where \(R_{\rm before}\) is the residual before removing \(L\).
The corresponding new residual relative to \(R_{\rm before}\) is
\(1-L-y\min(L,(1-L)/2)\), decreasing in both \(L\) and \(y\).
These two-step evaluations intersect the naive interval products.

Retain the observed heads for genuine integer prices. Proportionately
scale the unknown continuation to its residual lower endpoint as above.
If \(q\) root factors still remain, its next largest is at most
\(C(L)\), and cumulative sums in the rescaled unknown group obey
\(S_k\le(z+S_{k-1})/2\) for \(k<q\), where \(z\) is its total rescaled
mass. Use these bounds together with the largest bound for its packing.

`continuation.cpp` computes the mixed smooth log bill from elementary
symmetric sums of atoms, squared atoms and cubed atoms, counting only
subsets with at least one unknown atom. For \(0\le g\le1\),
\[
\log(1+g)\ge g-g^2/2+g^3/6,
\]
since the remainder after the quadratic is \(\int_0^g t^2/(1+t)\,dt\).
The dynamic program rounds the linear and cubic sums down and the
quadratic sum up. It uses only the first two terms above degree seven.
A degree with negative numerical lower bill instead contributes zero.
The exponential lower denominator is its positive Taylor sum after
dividing the log bound by 16, then raising to the sixteenth power by
four directed squarings of the reciprocal. Known-offer product factors
are then applied directly.
For a high-degree mode that also evaluates degrees above seven, sorting
the packed coordinates bounds \(g\) for any mixed support by \(k^k\)
times the largest unknown coordinate and the product of the \(k-1\)
largest packed coordinates (allowing duplication in the upper bound).
If this gives \(g\le g_{\max}\), the alternative log lower bound is
\(g(1-g_{\max}/2)\). Take the better lower log bill per degree.

Each prefix refinement can subtract a nonnegative price drop using
lower measure; these savings telescope. Alternatively integrate
signed deviations from a row reference as in the finite charts.
For each branch compare its direct signed bound minus its computed
descendant savings with the sum of the signed descendant bounds. Both
bound the same branch. At the root take the smaller of this signed
bound plus the reference mass upper and the row baseline minus its
telescoped savings. No statement about the empirical sample or a tail
decay estimate enters the directed rows.

## Reproduction and integration

Run `python3 reproduce_rank_ge5.py` in this directory with Python 3
and a C++20 compiler; the shared chart inputs are in the parent.
The script compiles both directed kernels, checks 84 independently
evaluated price boxes, and writes `rank-ge5-rows.json`. Its combined
`rows` field is the absolute rank-\(\ge5\) contribution, valid identically
in every child column. Add it to the separately certified exact-rank-three
and exact-rank-four rows; do not add the old rank-\(\ge5\) bound.

As an independent fallback in each exact-rank bin, `assemble` also
multiplies the exact-rank mass upper by the row-wide smooth bound from
`H_row`. It greedily majorizes all coordinates using the bin's largest
upper bound and \(S_k\le(1+S_{k-1})/2\) for \(k<r\), and charges all
smooth supports of degrees less than \(r\). This fallback matters only
in the second bin of ranks five and six.

The exact-rank chart also accepts `--profile 0 20` to price all twenty
child classes from the original chart. This optional run is not needed
to reproduce the universal rows.
