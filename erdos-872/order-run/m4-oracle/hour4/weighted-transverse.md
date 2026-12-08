# One policy for a weighted mixture on one separated pool system

M2 `5fa9ccd` already gives the weighted lower with *locally*
separated, overlapping families at fixed rank. This note explicitly
credits its future-discount accounting. The contribution here is the
quantitative growing-rank version, the two-sided bound under *global*
separation, and its allowable concentration. The growing-profile
theorem need not optimize a single type in
isolation. Keep *one common family of \(d\) prime pools* and its
gap, rank and size assumptions from `growing-profile.md`. Give
arbitrary nonnegative weights \(w_t\) to any feasible transverse
slots \(t\), of possibly different types \(\tau(t)\subseteq[d]\).
Write \(W=\sum_t w_t>0\). In particular one may choose any
\(N\)-dependent constant weight per type and optimize their **sum**
in the real game. Define an incidence concentration
\[
 \Lambda=\max_{\substack{S\ne\varnothing,\ x\ {\rm type}\ S}}
       \frac{M_S}{W}\sum_{t:\,x\subseteq t} w_t .
\]
A weight constant on each target type has \(\Lambda\le1\), since
a slot is used by exactly \(M_T/M_S\) of the type-\(T\) tuples for
each \(T\supseteq S\). The argument even allows label-dependent
weights with \(\log(1+\Lambda)\le(\log N)^{1/4}\).

For either starter, in the rank-capped real game the exact limiting
value up to relative \(1+o(1)\) is
\[
       \sum_t w_t\prod_{\varnothing\ne S\subseteq\tau(t)}\theta_{S,K}.
                                                               \tag{1}
\]
On the uncapped real board the same expression gives the lower
bound up to \(1-o(1)\); replace all prices by the unrestricted
\(\theta_S\) for the upper up to \(1+o(1)\). In particular, for
pure-prime paths one has the same per-level cap-distortion bound
for **each** product in the sum: classify the subsets of \(\tau(t)\)
by their first absent head index in the full ambient path. After
that first omission, restricting to any subcollection of suffix
coupons only reduces the nonnegative truncation loss. This is not
the generally false assertion that arbitrary minimax payoffs can
be summed: the strategy depends on the aggregate weights and uses
the common pool geometry.

**One telescoping account.** Use either the lower or upper prices
as appropriate. Just before a transverse stage \(S\), retain a
target if every already processed transverse projection of that
target is down. Price each retained target by its original weight
times the discounts of all its *unprocessed* projections. Targets
not containing \(S\) are unaffected by this accounting step. For
each type-\(S\) slot \(x\), freeze
\[
 h_x=\sum_{\substack{t\text{ retained}:\\t|_S=x}}
       w_t\prod_{\substack{R\subseteq\tau(t)\\s(R)>s(S)}}\theta_R .
\]
Use capped \(\theta\)'s in this formula for the capped/lower
policy. Then \(h_x\le\Lambda W/M_S\). The **before** price of all
incident targets is exactly \(\theta_S\sum_xh_x\). Their **after**
price is exactly \(\sum_{x\ {\rm down}}h_x\); the stage change for
nonincident targets is zero. Thus M1's weighted-quantile lower
and previous-greedy-charge upper apply directly to this *one*
ledger, without requiring the same move to maximize each profile
separately. This also handles a target which is a proper subset
of another target in the objective. Earlier direct losses/payments
have at most \(O(\epsilon_N\Lambda W)\) total price per stage;
all proper divisors of a retained positive-weight current slot are
already down, except the slot itself may have been assigned early.

Take \(\delta=2^{-2^{d+2}}/(1+\Lambda)\). There are still at
most \(2^K\) guards/corners. The negative log of the box-density
main term is \(O(2^{K+d}+2^K\log(1+\Lambda))\ll L^{1/2}\),
whereas the bad-box fraction is exponentially small in
\(L^{3/4}\) (\(L=\log N\)). Quantile and prehit errors over all
stages together are \(o(2^{-2^d})W\), including truncation and
premature high-rank sweeps as in the uniform proof. Each target's
product in (1) is at least \(2^{-(2^d-1)}\). Therefore the error
is relative. Initially the ledger is the right side of (1), and
at the end it is the actual down-mass because every target's
own type has been processed. This proves the formula.

**Scope.** With a strongly separated system of powers and unit
weights on every feasible profile, the heaviest type can dwarf
all others: two distinct capped costs are separated by at least
\(\Delta\) in a regime where \(N^\Delta\) is enormous. Nonconstant
weights can balance many types, but cannot simply replace unit
weights in the original full-board objective. A union of separately
chosen pool systems need not fit any one such separated partition.
Indeed on an arbitrary \(K_N\), each single labelled target can
be secured by opening on a maximum above it, whereas P cannot
secure the entire board. Those individual weights have large
projection concentration; they do not refute (1).

`weighted_profile.py` independently checks the before/after
conservation identity, normalized incidence bound and terminal
scoring across overlapping labelled target types with random
nonnegative type weights and stage assignments. The asserted game
bounds use the proof, not this finite algebra check.
