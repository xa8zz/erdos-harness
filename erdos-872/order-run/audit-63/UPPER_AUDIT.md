# Erdős #872: hostile audit of the Shortener upper bounds

**Base:** `cf8a8df60a271d836cdeb2d5b27dd78871b9a529`, 15 December 2026.
The scope is the upper bound on actual minimax **length** for either
starter. This is a *lower* bound on the saving exponent. Nothing here
proves that exponent converges, identifies the true order, or audits
the other half of the sprint's enclosure.

## Verdict

| Saving exponent | Verdict on the supplied proof | Decisive test, before the half-draft |
|---:|---|---|
| 0.3434 | **VERIFIED** | \(B(c)\le-2.000045647858318<-2\) |
| 0.431 | **VERIFIED** | \(\le1.999554251712960\) |
| 0.5019 | **VERIFIED** | \(\Gamma(c)\le1.999581669108478\) |
| 0.53 | **VERIFIED** | \(\le1.997011996387668\) |
| 0.545 | **VERIFIED** | 13 types, historical \(\le1.999830420012080\) |
| 0.55 | **VERIFIED** | 49 types, \(\le1.997069139689000\) |
| 0.551 | **VERIFIED** | 97 types, \(\le1.999408113255275\) |
| 0.6 | **REPAIRABLE** | 4,662 types, both base and refined tests strictly below 2 |
| 0.6000875 | **REPAIRABLE** | refined whole-word Hölder sign; needs the same repair as 0.6 |

“Verified” in this table means a mathematical proof with reproducible
directed arithmetic, **not** an end-to-end formalization of the decimal
exponent. The repair is supplied in [§4 of the Wave 2 addendum](WAVE2_REPAIR.md#4-terminal-padding-the-missing-comparison).
The old smooth-only terminal argument does not cover all the strengthened
mixed prices. Their total missing log cost is nevertheless \(O_K(z)\)
for missing terminal mass \(z\). With this lemma the same construction
and entries prove the stated endpoint for both starters. No broken rung
or counterexample to the bounds was found.

**Separate kernel-checked result.** [The new Lean proof](lean/README.md)
proves, unconditionally, for the official game and for Shortener-first,
\[
  \max(L(n),L_S(n))\ll \frac{n}{(1+\log n)^{1/5000}},
  \qquad
  \max(L(n),L_S(n))\le \frac{n}{(\log n)^{1/10000}}
  \quad\text{eventually}.
\]
This uses no Weingartner, Buchstab, PNT, numerical integration or transfer
matrix. It is not an inference from the old `o(n)` theorem.

## 1. Definition, adversaries and induction

I compared the pinned import against
[official `872.lean`](https://github.com/google-deepmind/formal-conjectures/blob/91804c04e56b45f7b1a8c398737b9df77a3118d8/FormalConjectures/ErdosProblems/872.lean#L45-L152):
the first 152 lines through `Erdos872.L` agree byte for byte. The pool
retains illegal numbers. On a reachable position the *legal* set after
selecting \(x\) is exactly the old legal set minus all numbers comparable
to \(x\), including \(x\). Legality only decreases. Each selection erases
one pool member, so starting with the pool cardinality as fuel cannot
prematurely terminate play. The terminal score counts both players.

In [Leung's robust game](https://github.com/miraleung/formal-conjectures/blob/000affb1e9dbc719f8521dc0e4e5251e9c46dfbb/FormalConjectures/ErdosProblems/872.lean#L2124-L2142),
\(V_b(N)\) is a maximum over starting divisibility downsets of **[1,N]**.
The adversary may erase an upset relative to the current live set before
each step. P has *up to* \(b\) consecutive openings, can end the opening
early, then S plays, with P allowed to pass on ordinary P turns. Erasures
and passes are not selections. This is not an assumption that deleting
vertices from an arbitrary game is monotone in its value.

- P-first: match the first ordinary P selection as an opening from
  \([1,N]\); it removes 1. End the opening, then use no passes or extra
  erasures. Thus \(L\le V_1\le V_2\).
- S-first: for \(N\ge2\) pick 2. Count that move **and** the next ordinary
  P selection, if one exists, as the two adversarial openings. The board
  and next S turn agree exactly. For \(N<2\) the ordinary game is empty.
  This does not use starter equality, nor the false claim that \([2,N]\)
  is a downset of \([1,N]\). See [BothStarts](../a4-verify/lean/OrderAudit/BothStarts.lean).

A tag \(d\mid y\le N\) with \(dP^-(d)>N\) is a descending prime prefix
of \(y\), since \(y/d<P^-(d)\). Thus tags dividing one number form a
chain and the minimal tags \(r\) have disjoint cones of size
\(q_r=\lfloor N/r\rfloor<\sqrt N\). In a cone, an internal selection is
exactly a local quotient move. For an external \(x\) one cannot have
\(rm\mid x\); \(x\mid rm\) removes the local multiples of \(x/(x,r)\),
an upset. Global upset erasures project to relative upsets as well.
A virgin projection remains a downset. Absence of its root means the
whole projection is empty; this assertion is **not** made for active cones.

The weighted sweep in [WeightedBound](../a4-verify/lean/OrderAudit/WeightedBound.lean)
gives for \(b\ge1\), \(H\) uncovered points and nonnegative integer
\(W_r\ge V_{b+1}(q_r)\),
\[
 V_b(N)\le H+\#\{r\}+\tfrac12\left(\sum_r W_r+b\max_r W_r\right).
\]
Take exact integer local values as priorities and only then use real
majorants. Pair a new activation after a greedy firing to that firing;
the \(b\) initial entries may be unmatched. Repeats alternating with
local S replies do not use up a firing. A cone has its initial openings
and at most one further local P move before the first local S response.
After the draft, use local passes when the global move was elsewhere.
The standard proof with the looser \(b+1\) surcharge also works. These
facts explain why restarting on **actual untouched downsets**, with
no prior local entry and S to move, only needs \(V_2\).

## 2. The root law and the 0.3434 rung

Write \(F(m)=\max_{d\mid m,d>1}dP^-(d)\), \(F(1)=1\). Set \(Q_N(y)=q_r\)
on the cone of \(r\), zero outside. The [finite dilation](../a4-verify/lean/OrderAudit/Roots.lean)
with \(X=\lfloor N/A\rfloor,\ H_X=\#\{y\le X:F(y)\le N\}\) gives
\[
 \#\{Q_N<A\}\le N-AX+AH_X.
\]
The remainder is \(<A\), not zero. [Weingartner, arXiv:2310.13038v2](https://arxiv.org/pdf/2310.13038v2),
§2 (6)–(8), concerns precisely \(F(y)/y\le Y\). For \(X\ge Y\ge2\)
the uniform density is \(\eta(Y)d(\log X/\log Y)(1+O(1/\log X))\),
where \(\eta(Y)=1+O(1/\log Y)\) and \(d(v)\asymp(1+v)^{-1}\).
See also [arXiv:1405.2585v3](https://arxiv.org/pdf/1405.2585v3),
Theorem 3. Use the trivial bound for \(Y>X\). For \(A\le\sqrt N\)
split \((\sqrt X,X]\) dyadically: on block \(j\) one can take
\(Y=2^{j+2}A\), and the upper endpoint's log is comparable to \(\log N\).
Sum the term \(2^{-j}(\log(2A)+j)\); absorb the last \(\sqrt X\) points
and the floor remainder. For \(A>\sqrt N\) use the trivial bound.
Consequently the CDF of
\(U_N=\log(2\max(1,Q_N))/\log(2N)\) is \(O(u)\) uniformly in \(0<u<1\).

For fixed \(0<u<1/2\), take \(A=\lceil N^u\rceil\). The number of roots
through \(X\) is \(O(1+X/\log A)=o(X)\) by roughness (Weingartner §3,
Lemma 3). Comparing the **covered** proportions on both boards by
\(\sum_{r\le X}1/r\) gives \(\Pr(Q_N<A)=H_X/X+o(1)\).
With \(Y=N/X\), squeeze \(H_X\) between the dense counts with cutoffs
\(Y,CY\), adding \(X/C\) on the upper side. Both parameter pairs are in
range eventually for each fixed \(C\). Send \(N\) then \(C\) to infinity.
Squeeze with \(u\pm\epsilon\) for floors, the factors of 2 and the boundary
at \(1/2\). This proves the limiting CDF \(d(1/u-1)\). It is the **uniform**
finite bound above, not pointwise convergence alone, that justifies
integrating \(U_N^{-c}\) for \(c<1\). The discarded outside mass contributes
\(O((\log N)^{c-1})\); with \(A\asymp\log^2 N\) the outside count plus
root count is \(O(N\log\log N/\log N)\).

For \(w_c(N)=N/\log(2N)^c\) the limiting sum \(\sum_r w_c(q_r)/w_c(N)\)
is \(M(c)=1+c\int_0^\infty d(v)(1+v)^{c-1}\,dv\). The Laplace identity
is **§3**, (29), initially in \(\Re s>0\). Continue the product
\(s(1+\widehat\Omega(s))\widehat G(s)=1\), subtracting \(e^{-\gamma}\)
on \(t\ge\log2\) from \(\omega(e^t-1)\); the interval hull of \(\omega\)
shrinks factorially by its delay equation. The removable pole and the
\(d(v)\) decay justify evaluation at \(s=-c\), \(0<c<1\).
Thus \(M=B/(1+B)\), \(1+B<0\), so the required sign is \(B<-2\).
The `.3435` control is on the other side; it is **not** a game lower bound.

In the all-\(b\) induction choose \(d_0>1\) with \(d_0M(c)<2\).
Where \(C d_0^b w_c(N)\) is not already trivial, \(b=O(\log\log N)\);
after dividing by \(Cd_0^b\), the opening contribution is
\(O(d_0(b+1)\sqrt N)=o(w_c(N))\). All constants are independent of the
starting downset, and every nonempty child is strictly smaller. This
verifies the base/step for `.3434`, independently of the later strategies.

## 3. Subsequent Wave 1 strategies

**0.431.** In the [presweep](../a2-upper/round-01-prime-presweep.md),
a newly preempted set of live primes costs at most one in log mass.
For proper preemption of a full squarefree edge, \(m\le s\le S-m\)
implies \((1+s)(1+S-s)\ge(1+m)(1+S-m)\); preempting the whole edge
hits its root cone and removes it from this accounting. Subsequent
preemptions use \((1+a)/(1+a-s)\le1+s\). A greedy S pick pays the
increase; the two unmatched openings cost \(O(N^{1-\alpha})\).
Charge all future selections in touched cones by
\(O((1+N^\beta)\sqrt N)\) with fixed \(\beta<1/2\), and restart on the
rest. For composite roots \(u<1/3\). The bound for \(1/(1-u^2)\) uses
the \(9/8\) geometric remainder, hence \(9/16\) after the composite
price factor. The shifts \(c-2,c-4\) are negative and use ordinary
convergent transforms. No prime asymptotic on a shrinking interval is used.

**0.5019.** In the [layer construction](../a2-upper/round-02-layer-core.md)
products of root labels have exact quotient \(\lfloor N/\prod r_j\rfloor\).
At fixed depth their same-level cones are disjoint. Price the *surviving*
terminal tags; the local bound is uniform in the initial downset, not
just on a fresh board. The open lower endpoint \(l\) of a band permits
at most \(\lceil1/l\rceil-1\) such prime preemptions. Discount later
bands while processing this one. Slots dead from a divisor or erasure
lose their incident tags; only earlier proper multiples cause harmful
prehits. Each earlier P action has boundedly many relevant divisors and
incidence \(O(CN/N^l)\) apiece by disjointness. The rough-count bound
\(O_{\alpha}(1+N^l/\log N)\) suffices. The S-turn restart is the
[`restart_sifted`](../a4-verify/lean/OrderAudit/WeightedPlay.lean) one.

In the [signed corrections](../a2-upper/round-02-half-log.md), peeling
\(N^{1/3}<p\le\sqrt N\) is an exact bijection with composite roots at
\(\lfloor N/p\rfloor\): divisors containing \(p\) reduce to that board,
and a divisor \(d\) of the remaining root \(s\) has \(dP^-(d)\le ps\le N\).
Convergence at all large integers is uniform on the resulting quotient
range. For semiprimes at residual \(u\), the larger head ranges from
\((1-u)/2\) to \(\min(1/2,1-2u)\); the smaller exceeding \(1/3\) adds
the upper cap \(2/3-u\). This gives the switches at \(1/4,1/6\) and
the negative correction. The finite terminal loss product is at most
\(\prod_{j\ge1}(1-2^{-j})^{-1}\le e^2\).

**Uniformity for every fixed block.** Away from a small final residual,
every factor is macroscopic and rank is bounded. The descending
first-crossing inequalities and Mertens on fixed log rectangles give
the ordered root law \(\prod da_i/a_i\), no factorial. Repeated
macroscopic factors have negligible raw mass by the square-divisor
bound. Order ties, floor transitions, and nontrivial subset-sum
relations are null faces after common factors cancel. The normalized
weights telescope at successive levels. For fixed \(c<c'<1\) the
discarded residual \(<\epsilon\) has \(c\)-weight
\(O(K_{c'}^d\epsilon^{c'-c})\); Hölder also turns small raw exceptions
into small tilted exceptions. A local \(o(Cw_c(q))\) error sums to
\(o(Cw_c(N))\) by splitting at fixed \(q\) and using this stronger
moment. The number of levels is fixed **first**, followed by cutoffs,
bands and finally \(N\), not the reverse. Hence no growing-dimensional
PNT or probabilistic opponent model is implicit.

**0.53.** For the [majority offers](../a2-upper/round-02-divisor-coupons.md)
smaller supports for each fixed large prime form an antichain. The
ordered-prefix cylinder probabilities are disjoint, even for different
lengths. Their factorial products sum to at most the total small mass.
Therefore composite offers charge at most \(4R_LR_S\le(1-kl)^2\),
at most \(1-k/s\) for \(k<s\); for \(k=s\) no such target fits.
This is a pointwise donor budget, including repeated prime factors.
The capped CDF recursion peels one noncrossing head and uses the
rescaled cap \(t/(1-t)\). On each successive strip
\([1/(j+1),1/j]\) the child cap is already controlled. The child CDFs
converge uniformly on compact cap ranges by monotonicity and continuity
of the limit (finite-grid squeeze). No independent distribution for each
prime of a root is assumed.

**0.545, 0.55, 0.551.** The [matrix](../a2-upper/round-02-transfer.md)
indexes parent rows and child columns. Expanding over the finite type
sequences and conditioning on the actual child *board* gives the product
bound; it does not allow conditioning a move on a future play. In a
semiprime box the residual can span two mesh cells. Scale the visible
child vector down to the lower residual endpoint: every prime and
internal pair survival can only increase, with type and shape unchanged.
Cross-pair eligibility uses the **upper** endpoints. This justifies the
cell bound without assuming the exponential proxy is monotone across
mesh boundaries. The squared-mass packing bound fills the cap first;
\(R^2-\max\sum x_i^2\) is nondecreasing. The factorial lower bounds on
distinct samples justify the extra triple/quadruple savings. Only
disjoint groups and wholly valid cells are subtracted. At finite depth
the loss from missing mass \(z\) is \(\exp(O(z))/(1-z)\) in total per
level; these factors have bounded product. A strictly positive vector
with \(Bv\le\rho v,\ \rho<2\), now gives a sufficiently long fixed block.

The independent [Wave 1 regeneration](certificates/WAVE1_CERT.md)
includes all seven signs, exact ratios, hashes, mesh parameters and
commands. Both archived Lean matrices matched entrywise and regenerated
byte for byte. `.545` at `cf8a8df` is slightly stronger than the historical
export because it uses additional cross-pairs. One off-grid caveat:
`pair_coupon_certificate.py:32–48` seeds the half cut at `n//2`, so
require a **positive even** cap grid. Odd grids do not represent the
claimed cut. Every published configuration using that table has an
even cap grid. This does not affect any listed result.

## 4. Wave 2: endpoint, not just a liminf

For `082be77` + `5febc45` and the M4 replay at `25c9100`, see
[the strategy, budget, padding and conditioning audit](WAVE2_REPAIR.md)
and [the numerical reconstruction](certificates/WAVE2_CERT.md).
The four distinct issues are the **single** joint donor budget, the
adversarial clock with repeats removed, the comparison from finite tags
to completed profiles, and domination of true state masses by the matrix.
The explicit repair is needed at the third step. In particular a product
bound that priced only smooth padding would not follow from the code's
stronger mixed lock credits.

With the repair, write \(P_d\in[0,1]\) for the fixed, unpadded word
price, \(\nu\) for the untilted product law and \(U_j\) for relative
residuals. Then \(J_d(c)=\int P_d\prod U_j^{-c}\,d\nu\). At \(3/5\)
we have \(J_d\le C_0R^d\) with \(C_0\) independent of \(d\), and
\[
 R=\frac{13457427570007428899886731596721}
          {6733334164840202402000000000000}<2.
\]
At \(9/10\), discard prices for the upper bound \(M(9/10)^d<21^d\).
Hölder on **the same measure \(P_d\,d\nu\)** gives an upper rate
\(R^{1-\theta}21^\theta\). With \(\theta=7/24000\),
\(21^7R^{23993}<2^{24000}\) exactly, and the exponent is \(48007/80000\).
The margin is small: the unhalved rate bound is about 1.9999991750.
The v2-only matrix proves \(3/5\) but fails this particular interpolation
test. Neither interpolation between differently conditioned matrices
nor the assertion \(\liminf\alpha\ge c\) would prove \(O(n/\log^c n)\)
at the endpoint. The strict fixed-block inequality **does**.

**A small arithmetic corollary.** The original unrestricted moment
enclosure is already \(<5243/250\). With \(\theta=1/3425\),
\[
     (5243/250)R^{3424}<2^{3425},\qquad
     (1-\theta)3/5+\theta(9/10)=20553/34250
        =0.6000875912408759\ldots .
\]
This gives a slightly stronger bound with no new mesh. The two
cleared-denominator tests and the rational identities are kernel-checked
in [Arithmetic.lean](certificates/Arithmetic.lean). They do **not**
formalize the input integrals or certify that the generated matrix
encloses them.

## 5. Wijaya: obstruction and a short modification

[Wijaya's charging proof](https://github.com/deetilya/erdos-872-primitive-game/blob/2a1219f35fe173b0ae8ecf12e9cff60162dc94f6/paper/Erdos872_paper.tex#L33-L101)
is sound. Its fixed-CRT exceptional-set estimate is qualitative. In fact
the *unweighted* budget alone cannot force a log power: if \(d<e\) are
consecutive tags dividing \(y\), then \(e/d\ge P^-(e)>N/e\), so
\(N/d>(N/e)^2\). One step back already has \(N/d\ge2\); hence
\(h_N(y)\le2+\log_2\log_2 N\) for \(N\ge2\).
Even a primitive top-half subset of size \(\asymp N/\log\log N\)
can obey the \(4N\) inequality. This is an obstruction to deducing more
from that budget, not a lower bound on a game trajectory.

There **is** a simple modification. Let \(\lambda=5/4\), assign each
tag \(d\) weight \(W_d=\lambda^{h_N(d)-1}\lfloor N/d\rfloor\), and
choose a legal tag of maximum weight when possible. Parent-child weights
decrease by at least the factor \(5/8\). Assign each hit tag to the first
selection divisible by it. All newly assigned tags were legal up to that
move. S therefore gets only her chosen tag (any proper legal ancestor
would weigh more); a P chain costs at most \(8/3\) times its largest
weight, paid by the preceding S choice or by \(N/2\) for an unmatched
first P move. Write \(S,P\) for total assigned weights, \(T=S+P\).
Every non-root hit tag has a hit parent assigned to P, not S, and
siblings' cones are disjoint. Thus
\[
     P\le(8/3)(S+N/2),\qquad T\le N+\lambda P,\qquad T\le16N.
\]
Counting incidences as in the original proof gives
\(\sum_{y\in A}\lambda^{h_N(y)}\le |A|+(\lambda-1)T\le5N\).
On the other hand \(F_N=\sum_{y\le N}\lambda^{-h_N(y)}\) satisfies
\(F_N=H+\lambda^{-1}\sum_r F_{q_r}\): on \(y=rm\) the tags are
precisely \(r\) and the lifts of the quotient tags of \(m\), since
\(P^-(r)>q_r\). The [elementary moment](lean/README.md) at \(1/2500\)
has multiplier at most \(6/5<\lambda\), while \(H=o(w_{1/2500}(N))\).
Induction and Cauchy–Schwarz now give \(|A|\ll N/\log^{1/5000}N\).
The original \(4N\) budget with the same \(F_N\) would give
\(O(N/\log\log N)\) by splitting at a sufficiently small multiple of
\(\log\log N\). The modified-strategy argument in this section is a
paper proof; the new Lean proof uses the weighted root draft instead.
`python3 certificates/charging.py` checks the weighted inequalities over
156,130 distinct states for both starts through \(N=26\), including
all allowed greedy ties, and the quotient recursion through \(N=1000\).

## 6. What Lean checked

The pinned A4 package rebuilt successfully; `lake env lean Check.lean`
reported 41 results, 36 with the three standard axioms, two with
`propext, Quot.sound` and three with `propext`. The old finite theorems
alone do not prove the analytic bounds. The new `check551.py` additionally
kernel-checks `witnessCheck` on the fresh 97-type matrix (`[propext]`).

`lean/check.sh` built the nine new proof modules in a clean temporary
directory with warnings fatal. The final outputs were:

```text
Erdos872.both_log_bound : ∃ C, ∀ (n : ℕ), max ↑(L n) ↑(shortFirst n) ≤ C * ↑n / (1 + log ↑n) ^ (1 / 5000)
'Erdos872.both_log_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
Erdos872.both_log_power : ∀ᶠ (n : ℕ) in atTop, max ↑(L n) ↑(shortFirst n) ≤ ↑n / log ↑n ^ (1 / 10000)
'Erdos872.both_log_power' depends on axioms: [propext, Classical.choice, Quot.sound]
Erdos872.L_log_power : ∀ᶠ (n : ℕ) in atTop, ↑(L n) ≤ ↑n / log ↑n ^ (1 / 10000)
'Erdos872.L_log_power' depends on axioms: [propext, Classical.choice, Quot.sound]
```

There are no holes in the new proof. The upstream problem file has
unrelated `sorry` declarations at lines 3953 and 3984; none is a dependency.
For commands, pins and the pointwise estimate that replaces the external
dense-divisor theorem, see [the Lean proof map](lean/README.md).

**Publication recommendation.** Separate the kernel-checked elementary
theorem from the stronger computational theorem. For the latter include
the repaired terminal comparison, the exact regenerated row evidence
and the word-level interpolation. The advertised \(48007/80000\) is
conservative; \(20553/34250\) follows from the same enclosures. The
simplest proof among the decimal rungs is the one-step \(0.3434\)
argument. Do not state that Lean checked any of those decimal exponents.
