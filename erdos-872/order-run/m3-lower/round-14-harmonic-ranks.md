# A positive harmonic open band through every actual divisor rank

**Later resolution at rank three:** `b397292` proves the exact
ratio \(1/8\) by preparing the strictly cheaper repeated-small
edge guard. The interval below is the valid general-hierarchy
estimate, not the final rank-three value.

Fix \(r\ge2\) and \(1/(r+1)<a<b<1/r\).
Mark every product \(T\) of \(r\) distinct point primes
\(N^a<p<N^b\), with terminal weight
\(w_T=\prod_{p\in T}1/p\); all other payoff is zero.
Write \(W=\sum_p1/p\to\log(b/a)>0\), and
\(B_j=\binom rj\). All \(r\) different points fit
together and no \(r+1\) fit. Let \(V_{\rm empty}\) be
the real endpoint value for either starter. The reachable
state with all proper marked projections P-down and no
marked slot claimed has
\[
       V_{\rm prepared}={W^r\over 2r!}+o(1).
\]
Indeed fill every nontrivial proper projection cooperatively
using its odd-part \(2^k\) top-half carrier as in `b6dcee5`;
distinct isolated S moves suffice. Afterwards every
remaining unit move takes or kills at most one marked
\(r\)-slot, and each is physically selectable; sorted
weighted alternation costs \(o(1)\) at the endpoint.

For every fixed \(r\) the genuine bounds from empty are
\[
 \left({r\over r+1}\right)^r
       \prod_{j=2}^{r-1}2^{-B_j}
 \ \le\ \liminf {V_{\rm empty}\over V_{\rm prepared}}
 \ \le\ \limsup {V_{\rm empty}\over V_{\rm prepared}}
 \ \le\
 \left({r\over r+1}\right)^r
       \prod_{j=2}^{r-1}{B_j\over1+B_j}.
\]
For two points this recovers the other track's sharp
\(4/9\) ratio on an open range. For three it gives
\([27/512,81/256]\), already a strict positive-size
history effect but **not** the exact intermediate graph
game. This is a marked harmonic subtotal, not the full
unweighted length exponent.

**Physical counting.** A point set \(J\) of size \(j\)
has total original \(r\)-ticket incidence at most
\[
           N^{-ja} W^{r-j}/(r-j)! .
\]
There are \(O_r(N^{jb})\) prospective \(j\)-faces. For
\(j<r\), \(jb<(j+1)a\); for all \(2\le j\le r\),
\((j-1)b<ja\). These strict inequalities make direct
higher-rank prehits negligible on the **original**
harmonic currency. The losing player can play elsewhere;
the player executing the indicated policy always makes
progress on its current rank, so a completed phase
lasts at most twice its face count plus endpoints.
An S generator involving any unmodeled prime or a
true prime power cannot divide a marked squarefree
ticket.

**Points.** For the upper S deletes the heaviest still
live point first; P can secure at most \(r\) point
primes in one turn. Comparing each S weight to the
next P weights shows the retained P point weight is
at most \(rW/(r+1)+o(1)\). For the lower P can take
the \(r\) heaviest live points together and charge
the next S loss. No earlier minimal S generator can
divide a product of fresh live points: a previously
played composite would have had a live prime strict
divisor at the time, and a previously S-played
prime is not live. The last partly filled group and
unpaired starter change point weight by \(O_r(N^{-a})\).
So P guarantees the reverse retained-weight bound.
The weighted sum of all distinct \(r\)-subsets of
any retained point set of weight \(W'\) is
\((W')^r/r!+o(1)\), uniformly by the maximal-point-
weight bound. For the lower, larger actual S prehits
during this phase remove at most \(O_r(N^{b-2a})=o(1)\)
original ticket mass; initial incidental larger
P claims only help.

**Upper at level \(j\ge2\).** Use the current original
eligible candidate roster after the completed smaller
faces. Assign each remaining ticket to **one**
deterministic \(j\)-face, for example its \(j\)
largest points. Freeze the sum of assigned ticket
weights at each such face. Discard actual already-up
candidates for an upper bound by keeping any harmless
overestimate; only being in P-down at the prescribed
face is a necessary condition for a terminal P award.
Any \(j\)-face already P-down from an earlier stage
can be credited in full: at most
\(O_r(N^{(j-1)b})\) such moves times \(B_j\) new
faces per move, with incidence \(O_r(N^{-ja})\).
All live \(j\)-faces are minimal after S has settled
every lower rank (including zero-weight leftovers).
S takes maximum frozen weight among them, paired
with the next P move, which can acquire at most
\(B_j\) fresh faces at no greater individual weight.
Hence the new candidate roster need retain at most
\(B_j/(1+B_j)\) of the entering mass plus \(o(1)\).
At \(j=r\) this is the actual endpoint half. This
does not erroneously multiply that same fraction
once per subface of a single ticket.

**Lower at level \(j\ge2\).** On the original surviving
tickets require **all** \(B_j\) of their \(j\)-faces
to become P-down. Previous S first losses have already
been discarded, while existing P-down faces count as
formally won. For each ticket not yet S-killed use
potential \(w_T2^{-u_T}\) where \(u_T\) is its number
of unresolved required faces at this rank. The initial
sum is at least \(2^{-B_j}\) times its surviving mass.
P formally claims a single truly live face of maximal
potential increment by playing a maximal live multiple;
uncredited P-down faces may be credited first, and
irrelevant collateral can be ignored. S's next
ordinary face deletion can cost more than P's maximal
increment only by the pair codegree of that face with
the just credited one. Distinct \(j\)-sets have union
of at least \(j+1\) points, giving raw weighted
codegree \(O_r(N^{-(j+1)a})\) for \(j<r\), zero
for \(j=r\). There are \(O_r(N^{jb})\) rounds, so
all paired errors are \(o(1)\). One unmatched loss
costs \(O_r(N^{-ja})\). S can instead make a
higher-rank genuine first hit in this phase; discard
every ticket containing that actual generator at
raw original weight \(O_r(N^{-(j+1)a})\). This
cannot block an actual still-live individual
\(j\)-face and the same time count pays the loss.
If necessary finish physical zero-weight faces
before proceeding; larger hits on those turns
retain their bound. Actual smaller S masks have
already been accounted. Thus at the end a proportion
\(2^{-B_j}\) of entering genuinely surviving mass,
minus \(o(1)\), has all required faces P-down. At
\(j=r\) the factor is exactly the usual guaranteed
half. Taking the finite product over levels gives
the lower bound.

This argument explains exactly where the two-point
open-band evaluation stops being exact: at an
intermediate rank, S may correlate distinct
subfaces while P can use a joint resource-feasible
bundle. Neither the unconditional product of
uniform marginal half laws nor a graphon depending
only on the number of surviving \(j\)-faces has
been used or established.
