# The Hamming burst survives an adversarial prefix, but raw matching does not

Take the rank-48 Hamming experiment of `fa73aca` (fixed-arity, §2).
The 96 bins have log costs \(a_i/C,(a_i+2)/C\), \(C=192.5\),
\(a_i=1+\epsilon_i\), with \(1,\epsilon_1,\ldots,\epsilon_{48}\)
rationally independent in the given open perturbation box. There
are \(Q=\binom{48}{12}=69,668,534,468\) target supports taking
one per pair with 12 light choices, common normalized cost \(t\);
the individual cap is \(B=2^{36}=68,719,476,736<Q\).
Every modeled multiplicity vector of this cost has that support:
the independent coefficients determine exactly one factor per pair,
and the rational part determines the number of heavy choices. Let
\(m_i\) be the population of bin \(i\), \(M_E=\prod_{i\in E}m_i\)
and \(M=\min_E M_E\asymp N^t/(\log N)^{48}\). Write
\(\Omega=\prod_{i=1}^{96}[m_i]\); a point names one prime per bin
and hence a feasible joint donor. All implied constants below may
depend on the fixed bins, ranks and gaps, never on \(N\).

**Theorem (adversarial preparation and linear burst).** From the
empty endpoint board, with either starter, P can in \(o(M)\)
turns secure a subset \(G\subset\Omega\) of density \(\rho>0\)
on every member of which *every* nonempty divisor of normalized
nominal cost \(<t\) belongs to the P-downset. Then, for some fixed
\(\varepsilon>0\), on each of the next \(\lfloor\varepsilon M\rfloor\)
P turns P can claim one joint donor all \(Q\) of whose target divisors
are still live. S cuts at most one target *projected from \(G\)* per
turn. In particular no adaptive presweep, including off-target mixed
blockers or a history-dependent filtration, can force complete
separation of the signatures at negligible earlier cost against
this preparation.

**Proof.** Enumerate the finitely many *subsets* \(F\) of the 96 bins
of cost \(<t\), in increasing cost, grouping all ties into one band.
A square or two distinct primes in one bin cannot divide a joint
donor. Every band has finitely many types of a common rank: cost
equality fixes the multiplicity (0, 1 or 2) in every pair. Thus
their \(m_F=\prod_{i\in F}m_i\) are mutually comparable. The
smallest positive cost gap between different bands is fixed.

Inductively keep a candidate set \(A\subset\Omega\) of positive
density on which every lower-band projection is already physically
down. Initially \(A=\Omega\), with `1` inert. If the present band
has \(h\) distinct types, take a board of concrete slots
\(x_F=(p_i)_{i\in F}\). Each \(d\in A\) yields an indexed
\(h\)-edge containing precisely its \(h\) projections. Even if two
whole edges coincide, count donors with multiplicity. A slot
belongs to at most \(|\Omega|/\min m_F\) edges. For distinct slots
of the same type the codegree is zero; for different types sharing a
donor, their union fixes an additional bin outside either type, so
their codegree is at most
\[
 \Delta_2={|\Omega|\over(\min m_F)(\min_i m_i)}.
\]
These bounds hold for arbitrary \(A\). A current-band S prehit from
any previous band removes only \(o(|\Omega|)\) candidates in total:
each earlier real turn had the strictly smaller size exponent and a
hit here has degree at most \(|\Omega|/\min m_F\).

On this incidence board an S hit removes all incident edges. P
secures one unclaimed slot per turn. Start the edge weight of an
unhit edge at \(2^{-k}\), where \(k\) of its vertices remain unclaimed;
the initial potential is at least \(2^{-h}(|A|-o(|\Omega|))\).
The gain of a P choice and loss of an S choice, before the pair, both
equal the total weight of incident unhit edges. P chooses the largest
gain. It increases the next S choice's potential loss by at most
\(\Delta_2\), since weights at most one double only on their common
edges. A first unmatched S hit costs at most \(|\Omega|/\min m_F\).
At most \(\sum_Fm_F=O(\min m_F)\) such physical/virtual P choices
are needed. Thus at closure the mass is at least
\(2^{-h}|A|-o(|\Omega|)\), consisting of donors with **all** the
current slots physically down. The cumulative error over the fixed
finite list of bands is \(o(|\Omega|)\).

The greedy P choice is legal in the endpoint game: a positive slot
lies on an unhit edge, every strictly cheaper divisor that could
block it is already down on that donor, and a same-band hostile
divisor can only equal the slot itself. Already-down slots are
credited virtually (immediately, or with harmless postponed credit);
otherwise take a live maximum above it. Extra down collateral
cannot hurt. One S move outside the band takes no slot in a
surviving edge: cheaper generators dividing the donor are already
down, and a more expensive generator cannot divide a current slot.
Its effect on *later* bands is charged as a prehit. If a pair of
turns straddles a band boundary the same single-opening bound applies.
The number of real P and S turns through all subcritical bands is
\(O(N^{t-\gamma}\operatorname{polylog}N)\) for fixed \(\gamma>0\).
This proves the preparation with e.g.
\(\rho=2^{-1-\#\{F:0<\operatorname{cost}(F)<t\}}\) for large \(N\).

A donor sampled uniformly from this fixed \(G\) has all incidence
probabilities at most \(1/\rho\) times those under the uniform product
law. A previously selected S generator capable of blocking it is
either down and illegal, a cost-\(t\) target, or of cost \(t+\gamma'\)
or larger for fixed \(\gamma'>0\). Higher-cost S generators on
\(O(M)\) turns exclude \(o(1)\) of the sampled donors, by the ordinary
hypergeometric incidence bound. Any previously nonlive cost-\(t\)
target projected from \(G\) was preempted by P or equalled one S
move: every proper divisor is already permanently down on its
supporting donor. At most \(J=2^{O(1)}\) targets are downed by
one P endpoint. The initial prehits and P captures through
preparation are \(o(M)\) among targets projected from \(G\).
After \(j\) burst turns the exclusion probability from such targets
is at most \(((J+1)j+o(M))/(\rho M)\). For
\(\varepsilon<\rho/(4(J+1))\) a safe donor with all \(Q\) live
targets exists; it extends to a true endpoint maximum. This also
works for the rank-300 actual-state gadget in the same source.

**Why this is not a raw matched-coupon contradiction.** At the start
S may sweep just *one* light bin \(A_i\), choosing live singleton
primes until none remain. One P move can secure at most
\(k=\lfloor C/a_i\rfloor=192\) such primes (or use the slightly
looser bound 193). Hence at least
\((m_i-O(k))/(k+1)\) distinct primes enter the S upset; all target
rectangles using \(A_i\) lose this fraction, and none of these losses
could already have been scored by P. Choose \(i\) of maximum light
incidence under raw target-cardinality weights. Each target uses
12 lights, so at least \(12/48=1/4\) of the raw target count uses
that bin. Thus against *every P strategy* the eventual P target tally
from the empty board is at most
\[
 (1-1/[4(k+1)]+o(1))\,\sum_E M_E
 \ <\ (1-1/(1+2^{36}))\,\sum_E M_E .
\]
The preparatory cost is \(O(m_i)=o(M)\). This destroys the **raw**
prepared-board conclusion even though a synchronized burst remains
available. The same singleton discount is already present in the full
ideal product; charging it twice proves nothing about the exponent.

**Actual fork.** The positive-density preparation earns synchronization
but no ideal *prior* individual coupons for its full inventory.
The density \(\rho\) can be fantastically small. The prepared-state
fallback on every raw adversarial survivor also needs lower repeated-bin
guards for the dedicated \(B\)-corner donor, which the joint ordinary
preparation above does not supply. A true dynamic strict-pressure gap
requires a signed/weighted excess above **the same lower-priced
inventory**, not a burst on the surviving protected fraction. A
matched upper instead must account for the density sacrificed there,
not argue that early history can simply forbid simultaneous signatures.
