# Subphasing does not repair the matched coupon on every physical downset

This is a statement about a real divisor board with the entire unweighted
live terminal stock \((N/2,N]\), not about the value of the whole game from
the empty position. The score is the current-band preempted terminal mass,
with the actual terminals incident to a given slot as its stake. No
conclusion about arbitrary *signed continuation* weights is claimed.

## Proposition

There is an empty-board-reachable (cooperatively prepared) legal position,
and a fixed finite collection of equal-cost Hamming signatures \(E\),
such that the following holds for either starter. Prolonger has a strategy
against **every adaptive Shortener**, with all physical endpoint moves
allowed, which in \(O(M)\) further turns preempts marked slots incident to
at least

\[
     \frac{B}{B+1}\,W+\varepsilon W
\]

of the original marked terminal mass, for fixed \(\varepsilon>0\) and
large \(N\). Here \(B\) is the true individual integer clone optimum of
each marked signature, \(M\) is any common-order marked rectangle count,
and \(W\) is the mass of **all** initially live top terminals incident
to any marked slot, counted once. The displayed bound counts only
terminals not destroyed by Shortener through the end of these turns.
If "live" excludes those already downed by Prolonger as well, the same
bound holds after reducing \(\varepsilon\).

In particular no choice of fixed or adaptively reordered subphases at
this state can implement the independent matched individual coupon
on every such marked current-band cash account. Cancelling the
preempted slot's future-phase discount does not remove this liability.

## Marked and blocking signatures

Take the hour-8 ternary mark with \(r=242\) coordinates, and three
options per coordinate of costs \(4+e_i,15+e_i,37+e_i\) before dividing
by \(C=56r+\delta\), where \(0<\delta<1\). Use positive, distinct
perturbations \(e_i=\eta\sqrt{p_i}\), \(p_i\) distinct primes, with a
positive rational \(\eta\) small enough that every bounded feasible
count vector incurs total perturbation less than \(\delta/2\).
Use independent narrow fixed-ratio prime bins in each normalized
cost. In each coordinate choose one option, using exactly \(22,66,154\)
of the light, middle, and heavy options. The marked set has

\[
  Q=\binom{242}{22}\binom{220}{66},\qquad
  t=\frac{28r+\sum_i e_i}{C}=\frac12-\sigma<\frac12.
\]

There is one joint donor choosing one prime from **each** of the \(3r\)
bins, with strict capacity slack. Because \(1,\sqrt{p_i}\) are
rationally independent, *every* modeled divisor of cost exactly \(t\)
uses precisely one prime in each coordinate. Its counts need not be
the marked counts: the condition is \(m+3h=528\). Include all these
other same-cost signatures as possible blockers. They are a finite
list of rank-\(r\) signatures; their rectangle cardinalities are of
common order \(M=N^t/(\log N)^r\).

For a donor confined to any one marked signature the possible
integer multiplicity vectors are exactly those with base budget
\(56r=13552\). Positivity excludes the next integer cost, while the
strict slack absorbs the perturbations and the fixed-ratio widths
for large \(N\). Within each cost class the maximizing counts balance.
The exact optimum at budget 13552 has total multiplicities
\((289,264,228)\) in the three classes. The attached integer diagnostic
verifies

\[
   B=\mathrm{balanced}(289,22)
      \mathrm{balanced}(264,66)
      \mathrm{balanced}(228,154),\qquad Q>30B .
\]

The same argument applies to a dedicated box having distinct prime
labels in each bin with these multiplicities. Such a box has \(B\)
marked corners. Any cost-\(t\) modeled divisor of the box must be
a corner of this same signature, not one of the competing signatures.

## Real full-stock color programming and removal of harmful faces

Let \(H\) be the modeled prime bins. Their normalized exponents lie
strictly between \(0.0002\) and \(0.003\), and bin relative widths
can be chosen so that every marked product \(x\) lies in
\([N^t,2N^t]\). Choose \(b=10^{-4}\), and take \(Q\) disjoint
selector exponent intervals \(I_j\subset[a,b]\), one per marked
signature, with \(\int_{I_j}ds/s=\log2\). For example use adjacent
dyadic intervals from \(a=b2^{-Q}\) up to \(b\); their endpoints are
fixed before taking \(N\to\infty\). Now choose \(\delta\) and the
positive perturbations so small that \(2\sigma<a/2\).
Add an uncolored selector interval \(I_0=(\sigma/4,\sigma/2)\).
Let \(Z\) be all primes in these intervals.

The following cooperative preparation takes \(o(M)\) turns.
The unmodeled player always uses unused isolated primes in
\((N/2,N]\) when a dummy turn is needed. They cannot divide a
marked slot or its donor; there are much more than \(M\) such
primes. All quantities, including the huge number of colors and
the minute exponents, are fixed constants.

1. S selects every prime at most \(N^{.4}\) outside \(H\cup Z\).
   P then downs the retained prime labels using top semiprimes.
   Both operations need \(o(M)\) turns; none of these moves
   preempts or forbids a marked \(E\) or modeled joint/dedicated
   donor.
2. S selects all products \(zz'\) of two selectors, including
   squares; and every \(pz\) with \(p\in H\) incompatible with the
   marked signature of the color of \(z\). Do not select \(pz\)
   for uncolored \(z\). These are legal minimal moves after the
   single primes have been downed. Their number is
   \(O(N^{2b}+N^{b+.003})=o(M)\). The donors, which contain only
   \(H\), are unaffected.
3. P downs every \(H\)-only product of nominal cost strictly below
   \(t\), including repeated-bin products, and every compatible
   proper \(H\)-subface of a marked slot times a selector. For the
   proper faces without a selector the first family suffices.
   The smallest strictly positive gap between bounded modeled
   costs and \(t\) is fixed. Every proper face times a selector
   also has a fixed gap below \(t\), since the face omits at least
   one \(H\) atom of cost \(>.0002>b\). Thus the entire list is
   contained in integers of size \(O(N^{t-\gamma_1})\) for some
   fixed \(\gamma_1>0\).
4. P also downs all primes \(q\) in
   \((N^{.4},N^{1-t-a}]\). This covers the large single-prime
   cofactor of every colored main terminal. Their number is
   \(O(N^{t-\gamma_2})=o(M)\), since
   \(1-t-a=t+2\sigma-a<t-a/2\).

Every required down preemption in steps 3--4 can use a fresh
unmodeled prime \(q'\) with \(gq'\in(N/2,N]\), where \(g\) is
the item to be downed, unless \(g\) is already down. It is not
blocked: an \(H\)-only item contains no S generator; a compatible
selector face contains no disallowed pair; a large \(q\) is not
among the deleted small primes. For \(g\le O(N^{t-\gamma})\)
there are \(\gg N^{1-t+\gamma}/\log N\) choices of \(q'\), more
than all the earlier turns, so avoid all used labels when needed.
The resulting endpoint has no entire marked \(E\) as a divisor
and cannot remove a main marked terminal. A top semiprime used
to down a single \(q\) has only two factors. A product with a
proper \(H\)-face and one fresh non-\(H\) prime likewise lacks
a marked signature. If an incompatible face is already up,
it need not be downed and cannot divide any compatible main tag.

All marked slots are now genuinely minimal live endpoints, and
all modeled joint/dedicated donors are still live. In particular,
proper divisors of any marked slot are down. This is important:
downing merely the proper divisors of the joint star would not
guard repeated-bin lower blockers of dedicated clones.

## Actual top weights, and attacks using arbitrary other fillers

For each marked slot \(x\) of pattern \(j\) the main tags are
the top integers \(xq\), \(xzq\), with \(z\) of color \(j\) or
uncolored and \(q>N^{.4}\) prime. Their normalized cofactor size
is bounded away from all small endpoints. No other S generator
has excluded these tags and no preparation P move has downed
one of them. They contain exactly one marked slot. Write \(w(x)\)
for their count, and \(Y=N/x\). Uniformly over such slots the
prime number theorem with partial summation gives

\[
  w(x)=\frac{Y}{2\log N}
   \left[\frac{1}{1-t}+K(I_0)+K(I_j)+o(1)\right],
 \qquad K(I)=\int_I\frac{ds}{s(1-t-s)}.
\]

For the colored terms
\(\log 2/(1-t)\le K(I_j)\le\log 2/(1-t-b)\).
The uncolored term is common. Consequently, since \(x/N^t\in[1,2]\),
the ratio of largest to smallest main-tag stake is eventually less
than 3, with \(w(x)\asymp N^{1-t}/\log N\). This is the weight
of real tags, not a putative uniform expected continuation.

Any other initially live top integer divisible by \(x\) must use
at least one additional \(H\) prime (including a repetition).
There cannot be two large primes \(>N^{.4}\) in its cofactor,
or two selectors. The total reciprocal sum of the finitely many
fixed-ratio \(H\) bins is \(O(1/\log N)\); the total selector
reciprocal sum is \(O(1)\), though the constant is huge and fixed.
If the remaining factorization has a large prime, count that
prime last with the upper prime bound \(O(X/\log N)\), then
sum reciprocals of the additional \(H\) factors and the optional
selector. If there is no large prime but there is a selector,
count that selector last using its fixed positive lower exponent;
there must be an additional \(H\) factor. If neither is present,
at least two additional \(H\) factors are needed to make the
cofactor exceed \(Y/2\); count one last and sum the others'
reciprocals. Bounded multiplicities and the geometric sum bound
give \(O(Y/\log^2 N)\) exceptional tags per slot in all cases.

Thus the sum of main-tag weights \(W_0=\sum_x w(x)\) is
\((1-o(1))W\), where \(W\) counts all live top tags incident to
some marked slot, without double counting. In particular it
includes every possible filler, including unmarked continuation
shapes; no assumption excludes a competing future color from
the stock.

During the subsequent \(O(M)\) turns, the **only** legal S generator
of size below \(N^{t+\gamma}\) that can destroy a main tag is
its own marked slot \(x\), for a fixed \(\gamma>0\):

* An \(H\)-only proper divisor is down, and an \(H\)-only divisor
  containing the full signature equals \(x\).
* With a selector but no large prime, a compatible proper face
  is down by step 3. The full \(xz\) has a fixed positive gap
  above \(t\).
* For a colored tag the single \(q\) is down by step 4; for an
  uncolored or selector-free tag its exponent exceeds \(t\)
  by a fixed positive gap. A divisor involving \(q\) and an \(H\)
  prime has exponent at least \(1-t-b+.0002>t\); a divisor
  involving \(qz\) has exponent \(1-t+o(1)>t\).

All other attacks, even arbitrary unmodeled S moves, therefore
destroy at most \(N^{1-t-\gamma}\) main tags per move. Across
\(O(M)\) turns this is \(o(W_0)\). P downing a top tag itself
uses one move and accounts for only \(O(M)=o(W_0)\) tags.
This is the required physical error budget for **harmful** early
or foreign slots. It is not a claim that every arbitrary earlier
slot is harmless without steps 1--4.

## Burst, then weighted clone fallback, for any subphase order

Write \(w_{\min},w_{\max}\) for the extrema just obtained.
Let \(M_*\asymp M\) be the smallest rectangle size across **all**
cost-\(t\) modeled signatures (including competing unmarked ones).
One P endpoint can down at most a fixed \(J\) modeled slots, since
all modeled primes have positive fixed minimum exponent. One S
move can destroy at most one marked slot, because its proper
divisors are permanently down.

Choose one prime independently in every \(H\) bin to build a
joint donor. The probability it meets any of \(O(j)\) previously
preempted marked slots or any previously S-selected modeled
cost-\(t\) blocker is \(O(j/M_*)\), by a union bound on uniform
marginals. A blocker of nominal cost strictly greater than \(t\)
has a fixed gap; its occurrence probability is
\(O(N^{-t-\gamma_3}\operatorname{polylog}N)\), uniformly over the
finitely many multiplicity patterns. Across \(O(M_*)\) turns this
is \(o(1)\). A lower-\(t\) blocker is already down. Any unmodeled
blocker cannot divide the sampled donor. Hence for a fixed
sufficiently small \(\theta>0\), on each of
\(T=\lfloor\theta M_*\rfloor\) P turns, there is a live joint
donor with every marked slot still live. Its maximal live extension
is a legal P move; extra collateral only helps.

In this burst the P score is at least \(QT w_{\min}\), whereas
S's marked score is at most \((T+1)w_{\max}\). Calling
\(\beta=B/(B+1)\), the excess contributed by these resolved slots
over their matched individual baseline is at least

\[
  (1-\beta)P_{\rm burst}-\beta S_{\rm burst}
  \ge \frac{Qw_{\min}-Bw_{\max}}{B+1}T-\beta w_{\max}.
\]

The coefficient is positive because \(w_{\max}/w_{\min}<3\)
and \(Q/B>30\). This argument imposes no restrictions on S's
choice among earlier, later, mixed-color, or unmarked eligible
slots. Spending a turn on an unmarked blocker can suppress only
a small fraction of the remaining donor stock; it does not make
P legally obey the current subphase.

After the burst, reply to each S hit of an unfinished marked type
by scoring a dedicated \(B\)-corner clone box within that type;
on a turn without such a hit choose any unfinished type. Fix
\(h_F=\lceil\kappa M_F\rceil\) for each rectangle, with \(\kappa>0\)
arbitrarily small but fixed. Retire a type when fewer than \(h_F\)
live slots remain. On each nonretired service, choose the box
inside the \(h_F\) highest-weight live slots. The density of this
selected rectangle subset is at least \(\kappa\). Successive
Jensen in each coordinate shows a random dedicated box (sampling
with replacement) has all corners in that subset with probability
at least \(\kappa^B\). Removing within-bin prime collisions costs
\(o(1)\). All earlier S blockers of cost \(>t\) cost another
\(o(1)\) of sampled boxes by the hypergeometric incidence bound,
since total play is \(O(M)\). S blockers of cost \(t\) equal a
corner when they divide this dedicated box, as established above,
so already exclude themselves. Lower blockers are down. Thus a
legal box exists for every service until retirement.

For clarity the weighted guarantee does not approximate weights by
their mean. In one unfinished type, fix any weight threshold
\(\lambda\). Each S hit of weight at least \(\lambda\), while at
least \(h_F\) such live slots remain *after* that hit, receives a
P response with \(B\) scores of weight at least \(\lambda\).
After the first time fewer than \(h_F\) remain, at most \(h_F+1\)
more S hits at that threshold can occur. A possible unmatched
opening only adds one. Hence
\(B S_F(\lambda)-P_F(\lambda)\le B(h_F+2)\).
Integrating thresholds \(0\le\lambda\le w_{\max}\) proves
\[
    P_F^{\rm weighted}\ge
     \beta W_F^{\rm live\ at\ burst\ end}
        -\beta(2h_F+2)w_{\max}.
\]
The residual \(h_F w_{\max}\) in the error allows arbitrary
unscored slots after retirement. Other P captures, including
maximal-extension collateral, only improve the inequality.
Every service downs a new slot, so the total number of additional
turns is \(O(\sum_F M_F)=O(M)\), as required for every blocker
estimate.

Summing burst and fallback yields

\[
  P^{\rm weighted}
  \ge\beta W_0+
        \frac{Qw_{\min}-Bw_{\max}}{B+1}T
        -O\!\left(w_{\max}\sum_F (h_F+1)\right).
\]

The positive term is a fixed positive fraction of \(W_0\).
Choose fixed \(\kappa>0\) small enough that the error uses only
half this gain, then take \(N\) large. Finally subtract the
\(o(W_0)\) true non-E destruction loss and replace \(W_0\) by
\(W=(1+o(1))W_0\). This proves the proposition.

## What this does not settle

* In a fixed order, earlier cost-\(t\) masks may forbid a donor
  by selecting one of its divisors; however they must physically
  spend a turn, and the preceding bound covers such attempts.
  In adaptive order S may choose an entirely different mask
  on every turn; the argument covers those moves as well.
* Earlier smaller-cost slots can destroy many future opportunities.
  They are not covered by the same-cost union bound without
  preparation. Hour-7's `empty-burst.md` protects a positive
  density of joint donors against an adversarial earlier sweep,
  not all current stakes or dedicated survivor boxes. Replacing
  our cooperative preparation with adversarial preparation while
  paying the same old signed coupons remains open.
* The weights here are actual unweighted current-parent top
  incidences on a full physical board. The same proof works
  for predetermined positive terminal weights whenever their
  realized main-tag aggregate stakes satisfy
  \(w_{\max}/w_{\min}<Q/B\) and the non-E losses are still \(o(W)\).
  It does not work for arbitrary signed stakes, for geometric
  priorities with ratio beyond this threshold, or for unbounded
  post-phase deletions. The hour-8 unequal-color construction
  and hour-7 conditional foreign filler obstruction remain
  genuine. A global minimax gap would still require paying
  those foreign/earlier continuation accounts, not merely claiming
  an equal-weight Hamming win.

References in `origin/erdos-872-order-m4-oracle` at `c8ce4db`:
`hour6/local-band/local-counter.md`, `hour6/joint-pressure/unrestricted.md`,
`hour7/exact-fork/{empty-burst,conditional-mark,weight-and-code-obstructions}.md`,
and `hour8/fork/{full-top-color,conditional-filler,ternary-cap}.md`.
The weighted threshold argument also uses the same mechanism as
`m2-upper/adaptive-cylinder.md`; its tests here are the fixed weight
thresholds, not targets chosen after the fact.

## Small exact finite diagnostic (local surrogate, not arithmetic)

For comparison, consider three colors with six unit-weight slots each,
an individual donor of at most two slots in a single color, and the
complete product of three-color joint donors. Shortener can select
any one live slot, or permanently block a future joint donor without
scoring a slot. To make the diagnostic stronger for S, retain the
number \(b\) of all past off-target blocks even when a blocked donor
has ceased to be usable anyway.

With \(a=(a_1,a_2,a_3)\) the counts of remaining slots, grant P a joint
donor only if \(a_1a_2a_3>b\). This guarantee follows because there
are that many joint donors and at most \(b\) individually blocked.
Then the minimax recurrence on the symmetric integer count state
\((a,b,\mathrm{turn})\) gives value 13 for either starter at
\((6,6,6,0)\), strictly above the independent \(2/3\) coupon value 12.
The diagnostic computes this recurrence exactly, allowing fully
adaptive S order and the persistent block action. The much weaker
disjoint-star surrogate need not beat the S-first baseline at those
small counts. Neither surrogate is asserted to have an arithmetic
realization; the liftability in the proposition comes instead from
the explicitly constructed ternary Hamming bins and the uniform
incidence estimates.
