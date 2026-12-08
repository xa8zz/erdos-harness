# A simultaneous Prolonger product bound on a whole fixed-depth window

This is a **one-sided actual-board theorem**, not a claim about the full
exponent or a restart theorem. It extends the lower strategy in the
[single-profile result](https://github.com/xa8zz/erdos-harness/blob/792fdb0/erdos-872/order-run/m1-exact/round-03-transverse.md).
The order of the quantifiers changes: **one** strategy protects the
weighted union of all regular target types at once, even though the
types occupy overlapping log bands. The score can be chosen before
play. This is not an assertion that one strategy works for every
possible score chosen after play.

## The window and the bound

Fix a normalized log lower cutoff \(\alpha>0\) and a multiplicative
ratio \(1+\epsilon>1\). Take the disjoint full prime bins
\((u,(1+\epsilon)u]\) inside \([N^\alpha,N]\), with
\(a_i=\log_N u_i\). Uniformly, their sizes are
\(m_i\asymp_{\alpha,\epsilon}N^{a_i}/\log N\) by the prime number
theorem on fixed-ratio intervals. Keep \(K=\lceil1/\alpha\rceil+1\)
fixed. There are \(O(\log N)\) bins and \(O_K((\log N)^K)\) types
(vectors of counts of distinct labels with at most \(K\) labels).
Write \(s(j)=\sum_i j_i a_i\) and \(M_j=\prod_i\binom{m_i}{j_i}\).
A true integer of type \(j\) has log size \(s(j)+O_K(1/\log N)\).

Use fixed normalized log stages of width at most \(\Delta<\alpha/4\),
and a fixed margin \(0<\tau<\Delta/4\). Types are staged by \(s(j)\),
not by individual integer product. A target family \(F\) uses one
label in each of a specified set of distinct bins; its actual targets
are those tuples of product \(\le N\) having nonnegative weight
\(w(z)\). Impose the following **local regularity** only on the families
receiving weight. Among nonempty types \(j\) supported in the bins of
\(F\) with \(|j|\le K\) and \(s(j)\le1\):

* Different types have costs more than \(2\Delta\) apart.
* Each cost is at least \(\tau\) above the lower edge of its stage.
  The top stage includes the endpoint 1 and requires no gap to 1.

For each nonempty subset \(S\subseteq F\), let \(b_S\) be the largest
\(\prod_{i\in S}k_i\) over positive integer \(k_i\) whose product of
**upper** bin endpoints (each raised to \(k_i\)) is at most \(N\).
If the unit box itself straddles \(N\), put \(b_S=1\): the strategy
can claim an individual live target, not a nonexistent full grid.
Set \(\beta_S=b_S/(1+b_S)\).
Write \(A_F=M_F\max_{z\in F}w(z)\), \(A=\sum_F A_F\).
Then either starter allows P to ensure a terminal downset of weight
at least
\[
     \sum_F\sum_{z\in F} w(z)\!
                   \prod_{\varnothing\ne S\subseteq F}\beta_S
                    -o_{\alpha,\epsilon,\Delta,\tau}(A).
     \tag{1}
\]
Here and below \(S\) denotes a set of *bin indices*, not a single
labelled face. No cross-family separation of cost sums is imposed.
The theorem is meaningful, for example, for comparable flat weights
on the tuples of each complete target family, however different their
total weights may be. Cutting cells are allowed with the stated
absolute envelope; a tiny fraction of a single cell is not promised
small *relative* error. Only a cutoff and fixed stages are asserted.

## Stage service

Work in the equivalent one-sided endpoint game: P may take the
downset of any live carrier, S the upset of any live divisor. P uses
only the displayed macro primes. Extra primes and powers in the
board do not create any S divisor of those carriers. Settle all
feasible registered types (one can register them all), in increasing
stages. At the start of a stage each type's eligible slots have all
proper subfaces down: distinct lower-support faces cost at least
\(\alpha\) less and have been settled. An ineligible face cannot
become eligible. Already-down eligible slots are free wins.

One S action can directly remove **at most one currently eligible
slot in the whole stage**: its generator would otherwise be a proper
divisor of a live eligible slot, but every such divisor is down.
If the previous S move removed a slot of a type still needing work,
P services that type; otherwise P services any unfinished type.
On surplus turns use the same local policy. Each P turn settles a
live slot, so the number of both players' actions through a stage
with upper edge \(h\) is \(O_K((\log N)^K N^h)\). Before any required
type \(j\) in a regular family's bins, the number of direct premature
claims is \(o(M_j)\) by the lower-edge gap \(\tau\). The per-move
number of down slots of a fixed type is bounded in terms of \(K\).
Premature attacks by *proper* lower-cost divisors are not called
small: they determine eligibility.

On nontransverse types, P uses the single-slot cylinder-test strategy
of the single-profile proof, separately on each microtype. Between
two S hits on that type there is a P turn servicing it, unless it
has finished; there may be free additional P turns. Its usual
potential proof therefore gives, simultaneously for every cylinder
test on that type, down mass at least half its eligible test mass
minus \(o(M_j)\), uniform over required microtypes. More explicitly,
the log count of tests is \(O_K(M_j/\min_i m_i)\); \(\min_i m_i
\gg N^\alpha/\log N\), and the early-exception ratio is
\(O_K((\log N)^{2K}N^{-\tau})\). A test weight multiplier from an
extra P hit only decreases all relevant prices. Transverse types not
needed by a scored family can be settled by single-slot claims.

## Why unrelated same-stage carriers do not invalidate P's boxes

For a required transverse type \(S\), fix a current set \(H\) of at
least \(\kappa M_S\) live slots, \(\kappa>0\) fixed. If \(b_S=1\)
take one member. Otherwise construct a \(b_S\)-corner donor **using
only bins in \(S\)**. The multipartite box inequality gives initial
normalized corner density at least \(\kappa^{b_S}\). Insert the
indicators for all earlier-stage nontransverse faces of that donor.
Just as in the single-profile proof, eliminate these indicators
from larger faces down using the cylinder inequalities, conditional
on the outside coordinates. Every remaining factor misses a
coordinate of the face; any proper transverse face is under a live
corner, and the smaller nontransverse faces are explicitly tested.
Eligibility is thus redundant after the substitution. There are at
most \(2^K\) factors and the density remaining is at least
\(2^{-2^K}\kappa^{b_S}-o(1)\), uniformly for these fixed cutoffs.
Repeated labels have probability \(o(1)\).

Any other face of the donor has multiplicities on the bins of \(S\),
not on some other family's larger union of bins. Therefore a
same-stage face is necessarily a transverse \(S\)-corner by **local**
regularity. Every higher-stage face type \(j'\) in that donor has
\(s(j')>h+\Delta\). Through this stage the probability a uniformly
sampled donor embedding contains a higher generator already chosen
by S is \(O_K((\log N)^{2K}N^{-\Delta})\): sum the number of
previous moves times \(O_K(1/M_{j'})\) over its bounded list of
subfaces. All lower transverse faces are already down. A positive
density of the embeddings is therefore genuinely legal, and one
claims \(b_S\) corners in \(H\). This is a deterministic existence
statement against the actual history. In particular it does **not**
require a global Shortener unit budget for unrelated microtypes.
No regular large P donor consumes a different same-stage microtype;
single-slot service does not do so either.

## One common potential, not a sum of separate minimaxes

At a stage track the target tuples whose transverse projections in
all preceding stages are down. Give each surviving tuple its original
weight times the product of its \(\beta\)'s in all **later** stages.
Each tuple has at most one required projection in this stage by its
own local regularity. Sum these discounted weights over the
completions of each current slot. The resulting weight on any slot
of a given type \(S\) is at most
\[
                  M_S^{-1}\sum_{F\supseteq S} A_F .
\]
While there are \(\kappa M_S\) live entries left, choose a box in
the highest-weight \(\lceil\kappa M_S\rceil\). At any fixed threshold,
before fewer than \(\lceil\kappa M_S\rceil\) live entries above it
remain, each serviced P turn captures \(b_S\) above threshold,
against at most one S capture per local turn and at most one
unmatched S opening. When fewer entries of the whole type remain,
finish by individual service. Threshold integration shows that
the final won portion of the initial tracked weight is at least
\(\beta_S\) times it, with error
\(O_K(\kappa+o(1))\sum_{F\supseteq S}A_F\). Earlier premature direct
upsets fit in the same error. Unchanged tuples lacking a projection
in this stage keep their weight. On summing, each \(A_F\) occurs
at most \(2^K\) times across **all** stages; no factor equal to
the number of microtypes is paid. Induction from the initial
fully discounted sum to the terminal actual score proves (1), first
as \(N\to\infty\), then \(\kappa\downarrow0\).

`continuum_draft_check.py` separately exhausts the local weighted
threshold bound through 30 slots (including a free S pass and the
worst available pack within the top set). It also checks the common
discounted potential with shared projections and equal-cost unrelated
types on 90 finite weighted schedules. These test the scheduling and
bookkeeping, not limiting box density.

With fixed dimension and a bounded-density continuous log-profile
law, the excluded internal relations are finitely many hyperplane
strips. One may first shrink \(\Delta\), and take
\(\tau/\Delta\to0\) for the stage-boundary strips. On the **terminal
simplex** \(\sum a_i=1\), the identity for the full tuple is not
discarded: use the top stage and \(b_F=1\). Other differences of
different costs \(s(j)-s(j')\) do not vanish identically on that
simplex. Likewise, a cost restricted to it can be a constant at an
integer boundary only for a multiple of the full tuple: among the
nonempty feasible types that is precisely the full tuple just kept.
This explains why regular fixed-depth continua, not just separated
point masses with product strictly below \(N\), are covered.

## Why this does not prove a recursive lower bound

The test density \(2^{-2^K}\kappa^{b_S}\) is held positive before
the limit. Multiplying (1) by a recursively obtained child score
requires a compatible guarantee on every mixed old/new guard, not
just the number of children down. Their weights can concentrate
very differently after an upset on one of the proper lifted
contexts. An outer-type-first strategy can even let S erase the
whole cheaper suffix before claiming the exterior types. The
[pure-path boundary calculation](pure-block-boundary.md) says
the **ideal product** has bounded price across a cut; it does not
establish that a live recursive block has the same interface.
