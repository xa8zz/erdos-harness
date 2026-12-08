# All-rank price decoding, two-axis tails, and distinct full-profile pressures

## A genuine simultaneous all-rank Shortener budget

Fix a band point \(t\), group the donor's macro primes by distinct log
sizes \(a_i\), with label multiplicities \(k_i\) and \(\sum k_i a_i\le1\).
Offer every distinct-size edge \(E\) summing to \(t\) whose ordered
costs are **superincreasing**: each successive largest is strictly
larger than the sum of all the later ones. Set
\[
 b_E^{\mathbb R}=\max_{\substack{n_i\in[1,\infty)\\
                        \sum_{i\in E} n_i a_i\le1}}\prod_{i\in E}n_i .
\]
Then the offers \(1/b_E^{\mathbb R}\) satisfy the joint unit budget at
**every** rank, simultaneously, even when many donor type sums tie.

Start with remainder \(R=t\). Choose one donor size in \((R/2,R]\)
with probability \(k_i a_i/W_R\), where \(W_R\) is the donor mass in
that interval, and replace \(R\) by \(R-a_i\). Fail if there is no
choice and finish on \(R=0\). Each eligible \(E\) is a particular
disjoint successful path. Along that path the intervals are pairwise
disjoint, so \(n_i=W_R/a_i\ge1\) are feasible **real** counts:
\(\sum n_i a_i=\sum W_R\le1\). Consequently the donor's contribution
\(\prod_{i\in E}k_i/b_E^{\mathbb R}\) is at most its path probability.
Sum over the paths. This does not round the \(n_i\) to integers.

Exact singleton offers \(1/\lfloor1/t\rfloor\) may replace the real
singleton offers. If there are \(k\) such primes, all composite edges
lie in residual donor mass \(R\le1-kt\). For a rank-\(d\ge2\) edge,
scaling all real optimum counts at capacity \(R\) by \(1/R\) shows its
unit-capacity offer is at most \(R^d\) times its rescaled offer. Thus
the total composite load is at most \(R^2\) times the previously
proved rescaled budget. Put \(j=\lfloor1/t\rfloor\): for \(k<j\),
\((1-kt)^2\le1-k/j\), and at \(k=j\) the leftover is \(<t\), hence
no other edge fits. This argument also handles a donor with no
composite in the range. The usual fixed guard separating subset
sums and majority equalities on tags, and compactness for arbitrary
donor ties, transfer the exact-band inequality to fine bands.

Separately, all optimal **real** offers on ranks two and three,
with exact primes, are jointly feasible without a superincreasing
test. In the [additive-hypergraph proof](round-03-seven-twelfths.md),
if two active sizes never co-occur, move their total donor mass
to whichever one gives the better linear load. Starting with positive
counts at least 1, any remaining count stays at least 1 even when
the transfer is real rather than integral. The minimal resulting
support is pair-covered, hence a single edge by the pair/triple
reflection and Steiner argument; its real optimum then bounds the
load. Use the same singleton slack separately. This is not a general
integral merging argument.

All superincreasing real offers **together with** \(27xyz\) on the
remaining non-superincreasing triples is a different candidate.
`decoder_budget.py 18 26 32 38 44` finds no overload across
1,941,411 exact donor partition/layer tests, including exact primes.
The two separate budget theorems do not in themselves prove
their pointwise union. Nor does the passing finite search fix this.
Any *convex mixture* of two proved complete budgets is legal.

There is a useful reduction of that unresolved mixed inequality.
Compress incompatible donor sizes by transferring all their mass
as above until the remaining support is pair-covered. If both types
of edge remain, there is just one high size \(h>t/2\), used by
every super edge; write \(r=t-h<h\). Every low size lies on a
super tail of sum \(r\) (it must co-occur with \(h\)), so is at
most \(r\). The two largest low sizes \(a>b\) exceed \(r/2\):
any non-super triple sums to \(t>2r\) with all entries \(\le r\).
For \(v=a,b\), every other low \(y>r-v\) must be in a low triple
with \(v\); the partner \(t-v-y\) is distinct and is again
greater than \(r-v\) since \(h>r\ge y\).
The low sets above \(r-a\) and \(r-b\) coincide: an element
\(r-a<y\le r-b\) would need a partner with \(a\) at least
\(h+b-a>b\), distinct from \(a\), impossible. Calling this common
set \(U\), reflection partners partition \(U\setminus\{v\}\), so
\(2\sum_{U}x=(|U|-1)t-(|U|-3)v\) for both \(v=a,b\).
Hence \(|U|=3\), comprising exactly one low triple. Every other
low atom is \(\le r-a\) and cannot belong to any low triple.
All three members of this triple exceed \(r/2\): if the third
did not, it would still need a super tail of sum \(r\) containing
it; neither possible majority \(a,b\) can pair with it in that
tail, since any two of the triple sum to at least \(t-r>r\).
Thus every super edge in a mixed pair-covered support uses \(h\)
and exactly one of these three atoms. The rest is a system of
super tails at three distinct prescribed sums. This reduction
does not by itself bound the mixed load.

## Only two axes need repeat in the remote pure tail

Number the successive lower prime fractions \(x_1,x_2,\ldots\) after
omitting a pure head, in units of its own parent capacity. They sum
to at most \(1/2\), and \(x_t\le2^{-t}\). For an exterior subset
whose last (smallest) two coordinates are \(s<t\), leave every other
coordinate at one copy. Assign the free half budget equally to those
two as extra copies with floors. Its feasible two-repeated-axis
integer-clone price satisfies
\[
           1/b_E^{(2)}\le16 x_s x_t.
\]
There are exactly \(2^{s-1}\) subsets with those last two coordinates;
the singleton price is at most \(2x_t\). Therefore the sum of all
two-axis log prices on subsets involving a coordinate \(t>D\) is
\[
      \le \sum_{t>D}x_t\left(2+16\sum_{s<t}2^{s-1}x_s\right)
      \le \sum_{t>D}2^{-t}(2+8(t-1))
      =O((D+1)2^{-D}).
\]
The inequality is **pointwise**, uniform in the entire path length.
Use full optimal integer boxes on the first \(D\) positions and only
two repeated axes on farther subsets: the error per level of the full
pure ideal log pressure is at most the displayed quantity. Thus an
actual recursive strategy need not repeat unboundedly many **different**
prime pools *far across a cut* to approach that ideal law. This does
not produce the required physical two-axis carriers across old
contexts; each repeated axis could have many individual labels.
For one repeated axis alone the crude count is \(2^{t-1}x_t\) and
no uniform geometric tail follows on the exactly halving boundary.

## Full-root numerical diagnostic, not an exact ceiling

`decoder_particles.cpp` uses independently sampled tilted prime-root
steps and the GEM/ordered composite-root law. It resamples finite
particles at each level, truncates prime fractions below the input
cutoff and subset rank above the requested rank, and adds omitted
mass as a smooth singleton approximation. The quantity below is
the geometric mean of the normalization factors over the latter
half of the levels, before the root-half per step. The critical
sign test would be comparison with 2, but these are **not** directed
quadrature enclosures or rigorous signs.

| Full-profile candidate | \(c=.598\), two seeds | \(c=.600\), two seeds |
| --- | --- | --- |
| Super-real decoder + exact primes, alone (mode 14) | 2.01350 / 2.01456 | 2.02642 / 2.02756 |
| Same with unproved non-super \(27xyz\) addition (12) | 1.99977 / 2.00046 | 2.01232 / 2.01317 |
| All integer supports, two knapsack approximations (0 and 1) | 1.97871–1.98219 | 1.99126–1.99470 |

Reproduce with `g++ -O3 -march=native -std=c++20 decoder_particles.cpp -o /tmp/decoder`
and `/tmp/decoder .598 110000 16 91031 .0015 7 12 0`; repeat with
seed `41011`, exponent `.600`, and modes `0,1,14`. Mode 0 supplies a
feasible integer packing for its cost, mode 1 an optimistic
continuous/one-integer relaxation (some tiny pairs approximated).
These only bracket **individual clone capacities**, not sampling
uncertainty in the full particle system. Smaller runs (30,000
particles, depth 12, cutoff .003, rank 6) also placed mode 12
near 2 at .598 and clearly above at .602. The full integer model
was around 2 at .601–.602, not a proved wall at .599. The full
super/other-triples mixture itself appears near .598; it is not
identical to the full integer product. The current certified
unrestricted game exponent from above remains \(59/100\).
