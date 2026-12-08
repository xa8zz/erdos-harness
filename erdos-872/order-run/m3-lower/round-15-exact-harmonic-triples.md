# Exact empty-board value for all harmonic triples in a fixed open band

Fix \(1/4<a<b<1/3\). Give every product of three *distinct*
primes from \(N^a<p<N^b\) terminal weight \(1/(pqr)\),
zero elsewhere, on the actual endpoint divisor board.
Write \(W_N=\sum_{N^a<p<N^b}1/p\to\log(b/a)>0\). For
either starter,
\[
       V_{\rm empty}=W_N^3/96+o(1),\qquad
       V_{\rm prepared}=W_N^3/12+o(1).
\]
The second state is a reachable cooperative preparation
with all proper projections P-down, none of the marked
triples touched. In particular the **exact ratio is
one eighth**, on positive three-dimensional harmonic
mass. This sharpens, for \(r=3\), the coarser general-rank
bracketing `c3a1812` by separating the three economically
distinct edge sums and protecting a two-edge response.
It is a marked-subtotal theorem, not a value of
the whole unweighted length exponent.

All three distinct point primes fit in one actual move;
no four fit. In the point sweep the policy player
secures or limits the sum of P's retained point weights
at \(3W_N/4+o(1)\) exactly as in `c3a1812`: S can
take the heaviest live point and P can take the three
heaviest live together. Any earlier minimal S divisor
of three still-live points would itself have been one
of those points or would have had a live strict point
divisor. Outside moves are free in the corresponding
one-sided bounds. Each policy finishes the points in
\(O(N^b)\) turns. On every such P point set of weight
\(U\), its total distinct-triple weight is \(U^3/6+o(1)\).
The last weighted draft on individually available
full triples gives a half: a real P move takes at most
one and a still-live triple with all proper divisors
P-down is minimal. The prepared comparison is obtained
by the even top-half \(s2^k\) carriers of `b6dcee5`.

## Cost bands and real premature strikes

Work on normalized point logs \(\log(p)/\log N\).
Fix small width \(\epsilon>0\). Partition the range
of possible pair sums into finitely many intervals of
width at most \(\epsilon\), separated by positive gaps
of width, for example, \(O(\epsilon^3)\). Omit from
the comparison any original triple with two point
logs closer than \(4\epsilon\), or with a pair sum
or a doubled point log lying in a deleted gap or its
fixed small buffer. For fixed \(\epsilon\), let \(N\)
grow; then let \(\epsilon\downarrow0\). The original
mass omitted is \(o_\epsilon(1)+o_N(1)\), by
reciprocal-prime convergence to \(du/u\) on the compact
range: diagonal tubes have width \(O(\epsilon)\) and
there are \(O(1/\epsilon)\) bounded-density sum or
double-log gap strips. This is a bound on *all* choices
before conditioning on actual P point winners. Tiny
multiplicative fine bins of fixed ratio, bounded away
from one if desired, perturb normalized logs by
\(O(1/\log N)\); retain whole bins inside the stated
buffers. Each fine bin centered at exponent \(y\) has
\(m_y\gg N^y/\log N\) primes uniformly by PNT, up to
fixed endpoint constants.

The three pair sums of any kept triple are in distinct
bands: the difference of two of its sums is a
difference of two point logs. Sweep bands in ascending
cost. At band \([\ell,u]\) the number of *distinct
integer pair products* with that cost is at most
\(N^u\). Even including all auxiliary same-fine-bin
pairs assigned here, each completed physical opening
progresses at least one distinct current pair or is
virtual. Thus the player enforcing progress takes
\(O(N^u)\) turns there. Let \(u_-<\ell\) be the
largest completed previous band endpoint; include
the point cutoff \(b<2a\) if necessary. All genuine
early losses or wins on newly relevant pair skinnies
before their own band cost \(o(1)\) original triple
mass: \(O(N^{u_-})\) earlier turns, at most three
newly down pair skinnies per P move, or one actual
pair S generator per S move once points are settled,
times the original incidence \(O(W_N N^{-\ell})\).
During point play a killed point is already excluded
from the retained point set; other harmful S moves
have rank at least two. Before the terminal stage
there are \(O(N^{2b})\) turns, so direct triple hits
cost \(O(N^{2b-3a})=o(1)\). Unmodeled prime factors
and squareful S generators do not divide the scored
squarefree triples.

## Upper on all three genuine pair decisions

The band price per successful tagged pair is \(\beta=2/3\).
Before its own band a triple carries one such factor
for each unresolved pair. In the current band, strip
*just this* factor and aggregate all its surviving
afterweights at their unique current edge. Unrelated
tickets retain their own books. S takes a live
highest-price current edge (both its points were
settled so it is a legal minimum). No P move takes
three positive-price edges in this band: it would
contain exactly three point primes and all three
pair sums in an interval of width \(\epsilon\).
Those three point logs would all be within
\(\epsilon\), whereas every positive-price edge
has two points farther apart than \(4\epsilon\).
Thus an actual P uptake of at most two at no greater
price is paid by the paired maximum S hit; predowns
and the single endpoint are included above. Frozen
weights depend on prior decisions, not per-bin
independent survival fractions. At each band's close
the booked upper can only decrease up to these errors.
After all three actual edge decisions and the final
single half this gives
\((3W_N/4)^3(2/3)^3/12+o(1)=W_N^3/96+o(1)\).

## The matching lower uses only one free guard graph per smaller bin

Take the actual P-retained points in each whole fine
bin \(Y\). All *economical* retained edges \(xy\) have
\(\log x/\log N>\log y/\log N+4\epsilon\) or the
reverse; name the larger point \(x\). To win two
such edges together at fixed \(x,Y\), P only needs
some still-eligible \(y,y'\) for which the unscored
guard \(yy'\) is P-down. This guard's own cost band
is genuinely earlier than \(xy\)'s, by the gap and
width; the doubled-log buffer above puts the whole
fine-bin guard board in one earlier band.

On that earlier band draft the graph of pair skinnies
inside \(Y\) on its P-retained point labels. It is
**unscored**: no such pair is an economical edge of
any retained triple. For any fixed \(\delta>0\) P
can end with no independent set of size
\(\lceil\delta m_y\rceil\) there. If too few points
were retained this is vacuous. Otherwise for every
such set \(A\) compare on the test \(\binom A2\).
At activation at most \(O(N^{u_-})=o(m_y^2)\)
earlier actual S pair hits occurred, uniformly since
\(u_-<2\log y/\log N\) with a fixed positive gap.
Consequently the initial Breaker potential
\[
   \sum_{A:\ \text{no P edge in }A}
              2^{-\#\{\text{unclaimed pairs in }A\}}
       \le 2^{m_y-\binom{\lceil\delta m_y\rceil}{2}
                       +o(m_y^2)}<1/2 .
\]
After an initial local S hit it is still less than
one. P takes a pair of greatest total incident
potential, destroying those terms. Before the next
local S hit other surviving weights do not rise,
so that hit's increase is paid by the preceding
P choice. P-only steps help; unmodeled favorable
down collateral can be credited first. All vertices
of this graph represent live or secured **ordinary
pair integers**, and the only possible harmful
S move on their play is that exact pair because
their point divisors were already secured. At
completion no all-S \(A\) exists.

Now at a genuine band fix the actual \(x\), the
smaller coarse/fine bin \(Y\), and an additive
bucket of frozen edge afterweights. They are
nonnegative, and are at most \(O(W_N/(x y_{\min}))\)
per named slot in this row. Every dense subset of
its eligible, still available choices of \(y\)
contains a P-guarded \(yy'\). Request \(xyy'\) to
credit the two corresponding ordinary slots. If
one of the requested ordinary edges is actually
live, S cannot previously have killed the entire
triple by playing it as a *minimal* live integer:
that ordinary edge is still a proper live divisor.
Nor can any smaller S divisor block this triple:
the three points and \(yy'\) are P-down, and the
two ordinary edges are the eligible requests.
If a needed edge was already physically P-down
it can instead be formally credited directly,
once, with no claim of a combined later guard.
The combined \(xyy'\) itself is never required as
a witness at a future band. For sparse leftovers
take a singleton or charge their full weight.

On an S hit in this ordinary row/bucket P responds
there; at its free turns P progresses an unfinished
row or guard board. Until fewer than \(\delta m_y\)
choices remain, two can be taken per actual S loss
up to one unmatched turn. Arbitrary favorable
P-down collateral cannot lower this guarantee.
Use \(O(1/\eta)\) fixed additive buckets of width
\(\eta\,O(W_N/(x y_{\min}))\). Aggregate rounding,
sparse leftovers and endpoints cost
\[
 O\!\left(\eta+\delta/\eta+
                 1/(\eta\min m_y)\right)
   \sum_{x,Y}{W_N m_y\over x\,y_{\min}}
                     =O\!\left(\eta+\delta/\eta+o(1)\right).
\]
The sum is bounded on the original harmonic cubes
since \(Y\) has bounded multiplicative width.
Constants may depend on the fixed outer band design.
This earns the \(\beta=2/3\) coupon on frozen
*prospective money*, not on every assignment of
the remaining third point.

The two same-band real duties are disjoint. A
same-\(Y\) guard strike has two nearly equal point
logs, hence hits no retained economical pair.
A genuine \(xy\) hit determines its unique larger
point, smaller fine bin and price bucket. No
retained triple has two of its required pair
predicates in this band, so updating one such
ordinary predicate does not reprice another
active row. A strike on an unrelated or future
pair is a pass or the previously charged premature
incidence, not two responses. A direct S triple
may be debited at its raw weight on its own
separate \(o(1)\) account; freeze the ordinary
quote until the band closes. Complete all required
current jobs before the next band. Finally every
surviving retained triple with all three pair
decisions successful is physically available or
already P-down, apart from the paid direct
triple hits, and P can make the ordinary weighted
half draft. The lower bound is therefore the
same \((3W_N/4)^3(2/3)^3/12\) up to the stated
errors; let \(N\to\infty\), then tighten inner
rounding/density tolerances and outer cutoff
strips. No uniform conditional graphon occupancy
or exogenous small-fiber offer was assumed.
