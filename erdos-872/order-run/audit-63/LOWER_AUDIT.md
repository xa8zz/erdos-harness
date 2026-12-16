# Erdős #872 — Prolonger bounds and strict separation

**Referee verdict.** I find all five rungs below **VERIFIED** at
`cf8a8df60a271d836cdeb2d5b27dd78871b9a529`, with the qualifications in the
table. This is a mathematical audit, not a claim that all five were
checked by Lean. The strongest **human** conclusion is, for a single
fixed, unevaluated \(d'>0\),
\[
 \max_{i=P,S}\limsup_{n\to\infty}\alpha_i(n)
 \le c_{\rm clone,full}-d' < c_{\rm clone,full}
 \le \frac{96252449402301881}{159968636582790500}
 =0.60169575398292019\ldots .
\]
Here \(L_P=L\) and \(L_S\) are the two actual minimax lengths,
\(\alpha_i(n)=\log(n/L_i(n))/\log\log n\), and \(c_{\rm clone,full}\)
is the crossing of **two** in the before-half convention defined in §3.
In particular, for any fixed \(0<d_0<d'\), both lengths exceed
\(n/(\log n)^{c_{\rm clone,full}-d_0}\) for every sufficiently large
integer \(n\). The stronger decimal uses the late higher-grid **positive**
sign, not the negative-sign refinement.

The strongest **Lean** asymptotic here is, for both starters and all
sufficiently large \(n\), with natural logarithms and \(H=\log\log n\),
\[
 L_i(n)\ \ge\ \frac{n}{\log n}
 \exp\!\left(\log H\left[\frac{\log\log H}{\log 2}-D_i\right]\right),
 \qquad (D_P,D_S)=(10,12).
\]
This beats every fixed multiple of every fixed power of \(H\) on top
of \(n/\log n\). The bound itself does **not** save a fixed power of
\(\log n\).
The finite sum and this growing-rank theorem concern the imported game
itself. See §5 for the theorem statements, pins and axiom check.

## Verdicts and proof map

| Rung | Verdict and scope | Evidence |
|---|---|---|
| 1. Wave 1 nested selector | **VERIFIED.** \(L(n)\ge S(n)=\sum_{n/2<t\le n}2^{-(\tau(t)-2)}\) for all \(n\ge2\). For S first the finite guarantee drops at most one prime star and credits the opener. The two guarantees have the same leading logarithmic gain. | §1 and §5; [Lower.lean](Lower.lean), [ShortenerLower.lean](../a4-verify/lean/OrderAudit/ShortenerLower.lean) |
| 2. Wave 1 tagged batches | **VERIFIED.** \(L_i(n)\gg n/(\log n)^{17/20}\), both starters, uniform over the first S move. No endpoint restriction or pressure premise. | [Tagged power proof](TAGGED_POWER.md), §§1–7 |
| 3. Two starters | **VERIFIED.** \(L_P/L_S=(\log n)^{o(1)}\); hence equal liminfs and equal limsups **between starters**. Neither convergence nor exact length initiative follows. | [Starter proof](STARTERS.md), §§1–6, including the rooted mean |
| 4. Wave 2 clone ceiling | **VERIFIED.** \(\limsup\alpha_i\le c_{\rm clone,full}\). The original certified upper endpoint \(96253648513402881/159968636582790500<.60170325\) and the higher-grid upper endpoint above are bounds on the **ideal** crossing. For either strict positive test point the game transfer even gives some positive margin below that point. | [Physical guard](PHYSICAL_GUARD.md), [raw head density](RAW_HEAD.md), [renewal](RENEWAL.md), [directed certificates](CERTIFICATE.md) |
| 5. Strict empty-board separation | **VERIFIED** for `d479025` read with `2ca7c71`, `2bd7f54`, `d0758ca` and the actual ownership/chronology in `0656487`. A common \(d'>0\), not a numerical value. No prepared initial position. | [Analytic reconstruction](STRICT_ANALYSIS.md) + [finite strategy and integer transfer](STRICT_FINITE.md), using the inputs of rungs 3–4 |

**Publication recommendation.** State the strict result as a mathematical
theorem with the joined proof, not as a consequence of the numerical
crossing or a computer-verified result. For a numerical lower bound
without the strict argument, \(L_i(n)>n/(\log n)^{.601696}\) eventually
already follows from rung 4. For a substantially shorter independent
paper, the \(17/20\) argument is self-contained apart from classical
prime estimates. For a formal claim, publish the finite and growing-rank
statements in §5. Do not claim an exact exponent, a limit, a measured
strict gap, a matching upper strategy, or resolution of a linear lower
bound from these results. This is not a priority or novelty assessment.

The numbered references in each appendix are to the files in
`erdos-872/order-run/` at the indicated revisions. The checks are
supplementary; the proof map is not an inference from earlier PASS labels.

## 1. The finite bank and its actual size

### Legal histories and rounds

Use the [shared primitive set on \(X=[2,n]\)](../refs/mira_pr8872_872.lean#L45-L152).
After a legal move \(x\) the live integers are the earlier live ones
incomparable with \(x\). Deleting comparables eagerly is equivalent to the
official filtering of the shrinking pool. Exactly one point enters the
claimed set per move; initial fuel is the original pool size, so fuel
cannot cut a legal play short. The Boolean `true` is Prolonger (P),
`false` Shortener (S). No pass, board containing \(1\), or second
player-owned set is implicit.

I checked the [nested selector](../a1-lower/round-01-nested-selector.md#L12-L53)
as follows. In any live antichain of targets, let \(D_t\) be the set of
live other integers comparable with \(t\), and \(b_t=2^{-|D_t|}\).
Start with the empty prefix of slots. At each step append an unused slot
maximizing the sum of **pre-move** \(b_t\)'s on targets containing the
extended prefix, stopping when the maximum is zero or no slot remains.
Choose any live target \(f\) containing the final prefix. Its slot set
is exactly that prefix, including in the empty case. P plays \(f\).

Write \(a_j\) for the mass containing the prefix of length \(j\), and
\(a_{m+1}=0\) at the end. Any legal S reply \(z\) is outside \(D_f\).
At most \(a_1\) of the old mass contains \(z\) (zero if the prefix is
empty); among targets containing prefix \(j\), at least \(a_j-a_{j+1}\)
avoid \(z\). Removing the slots in \(D_f\) multiplies each avoiding
target's credit by at least \(2^h\), with \(h=|D_t\cap D_f|\), unless
paid outright. Since \(2^h-1\ge h\), the gains pay for every contained
nonempty prefix, so at least \(\sum_j(a_j-a_{j+1})=a_1\).
The updated credit of \(f\) is exactly one; an S move equal to another
target pays its updated credit of at most one. A non-target S move
cannot delete any additional live target except through its own slot.
If P ends the game all other antichain targets would still be legal,
so there were none. If the targets vanish before the game ends, retain
the credited moves. Thus played points plus remaining bank never
decrease across rounds against **every** legal reply. This is a length
bound, not a claim that P personally played all credited targets.

For \(n/2<t\le n\) there is no strictly larger multiple in \(X\).
The upper half is an antichain; initially the slots are exactly the
\(\tau(t)-2\) divisors other than \(1,t\). This proves the stated sum.
The lower cutoff \(n\ge2\) matters: at \(n=1\) the interval contains
the forbidden integer \(1\). After an S opener \(x\), choose **any**
prime \(p\mid x\). Every upper target with \(p\nmid t\) remains legal:
\(x\nmid t\), while \(t\mid x\) would force equality. Restart with the
opener credited. In particular
\[
 L_S(n)\ \ge\ 1+\min_{p\le n,\ p\ {\rm prime}}
             \sum_{\substack{n/2<t\le n\\p\nmid t}}2^{-(\tau(t)-2)}.
\]
This does not invoke optimality of opening \(2\).

### Sharp arithmetic check (human proof)

The [original rank estimate](../a1-lower/round-01-certificate-size.md#L24-L75)
holds. In fact, preserving the discrete ranks rather than replacing the
sum by a continuous optimum,
\[
 S(n)\ \sim\ \frac{2n}{\log n}
       \sum_{k\ge1}\frac{H^{k-1}}{(k-1)!}\,2^{-2^k}.
 \tag{1}
\]
This is an asymptotic for the **certificate**, not for \(L\).

Let \(K=\lceil2\log_2(\log H)\rceil\) for large \(n\), and \(j=k-1\).
For \(1\le k\le K\) I claim the counts in the half shell with
\(\omega(t)=k\), and with the additional restriction to squarefree
integers, are both
\[
 (1+o(1))\,\frac{n}{2\log n}\frac{H^j}{j!}
 \quad\text{uniformly in } k .
\]
For the upper bound, weight by \(\log t=\sum_{p^a\parallel t}a\log p\),
write \(t=u p^a\), and drop the coprimality condition in the resulting
upper sum. For \(u\le\sqrt n\), the inner dyadic prime-power sum is
\((1+o(1))n/(2u)\) uniformly by the prime number theorem and the
\(O(\sqrt x\log^2(2x))\) higher-power bound at \(x=n/u\). For all
\(u\) it is \(O(n/u)\) by Chebyshev. The reciprocal sum over
\(\omega(u)=j,\ u\le n\) is at most
\((H+C)^j/j!\), by expanding \((\sum_{p\le n}1/(p-1))^j\).
If \(u>\sqrt n\), \(j\ge1\), some prime power in it exceeds
\(n^{1/(2j)}\). The reciprocal sum of such powers is at most
\(\log(2j)+O(1)\) by Mertens and the convergent sum over higher powers.
Hence these \(u\)'s contribute at most
\((\log(2j)+O(1))(H+C)^{j-1}/(j-1)!\) to the reciprocal sum, uniformly
\(o(H^j/j!)\). Divide by \(\log(n/2)\).

For the lower bound take \(j\) distinct primes \(\le n^{1/(3j)}\) with
product \(m\), and one prime \(n/(2m)<q\le n/m\). This last prime is
uniquely largest. At each small-prime choice the available harmonic
mass is at least \(H-\log(3j)-O(1)-j/2\); its \(j\)-th power is
\((1-o(1))H^j\) uniformly. Divide by \(j!\) for ordering; dyadic PNT
gives at least \((1-o(1))n/(2m\log n)\) final primes uniformly. For
\(j=0\) use just dyadic PNT. If S has started, a prescribed small
prime removes only an \(O(j/H)\) fraction at each such rank, by fixing
it in this construction and using the dyadic upper bound for \(q\).
A prime outside the pool occurs in at most \(n^{1/3}\) constructed
targets per rank. This is uniform in the chosen prime divisor, so
\(L_S(n)\ge(1-o(1))S(n)\) follows too.

Now \(\tau(t)\ge2^k\), with equality on the squarefree part. For the
upper tail use the all-\(k\) Chebyshev bound
\(O((n/\log n)(H+C)^{k-1}/(k-1)!)\) just proved without splitting \(u\).
The ratio of successive weighted terms at parameter \(h\) is
\(R_k=(h/k)2^{-2^k}\); \(R_K=o(1)\) even at \(h=H+C\), and the ratios
decrease by at least a factor four. This controls the entire tail.
The factor \(2\) in (1) is \(4\) from \(2^{-(\tau-2)}\) times the
half-shell \(1/2\). The sum is within bounded factors of its largest
term, attained at \(k=\log_2\log H+O(1)\). Thus
\[
 \log(S(n)\log n/n)
 =(\log H)(\log\log H)/\log2+O(\log H)=o(H).
\]
In particular the bank cannot prove a fixed power saving, even by
mixing ranks or using nonsquarefree targets. The same limitation of
the masking variation in the cited note follows because the targets
missing any proper nontrivial divisor \(\le\sqrt n\) have total weight at most
\(B\sqrt n\) under leakage bound \(B\); every other target tracks at
least half its proper nontrivial divisors by complementary pairing.
After dividing by \(B+1\), halving the exponent in the bank moves the
maximizing rank by only \(O(1)\). None of these are upper bounds on
the game or even on all ways of using the selector.

## 2. Independent power bound and the two starters

The tagged proof is different: a lower-half legal move protects many
upper-half possibilities. [TAGGED_POWER.md](TAGGED_POWER.md) checks the
actual integers, not just a tree with stipulated coupon factors. A
harmful divisor is assigned at its largest missing coordinate or to a
unique child; simultaneous protection of **all** viable pivot choices
at the earlier aligned block rules out an uncharged later attack.
Commands local to a suspended subtree resume there before another local
attack. Empty and already-protected requests consume no physical move.
A virtual leaf has a played multiple and that multiple is the leaf
itself. This handles the last incomplete round and either opener.
After charging the inherited losses at their correct levels, the local
cost is \(25/364\), \((1-25/364)/2-23/50=103/18200>0\), and the total
error is \(o(n/\log n)\). The gain is
\[
 \frac{.995\log((23/50)\,7.99\cdot .93)}{8+\log(21/20)}
 =.1519415709\ldots>.15.
\]
Ignoring the local return rule, or claiming all surviving pivot
projections are independently protected, would invalidate this proof.

[STARTERS.md](STARTERS.md) gives a separate argument. Color unavailable
strict divisors down and strict multiples up, with the point itself down
for P and up for S. For nonnegative down-score on the **unrestricted**
history tree, increasing the downset and shrinking the upset improves
the value for each fixed mover. This permits maximizing at live maxima
and minimizing at live minima for that score. It is not a reduction of
literal length. The unit endpoint values satisfy
\(1\le E_P/E_S\ll\log\log n\) eventually: swap prime exponents into a
downset to make \(2\) optimal for S, retract the odd score exactly,
and charge dyadic towers before minimax. For either starter, the
threshold \(n/\log^2n\), mandatory isolated primes, and the moment bound
\[
 n^{-1}\sum_{x\le n} d_{\log^2 n}(x)^r
 \ll_r(\log\log n)^{2^r-1},\qquad
 d_K(x)=\#\{m\le K:m\mid x\},
\]
give \(|\log E_i-\log L_i|=o(\log\log n)\) by Hölder with **fixed**
\(r\) chosen before \(n\). All terminal comparisons use the same
unrestricted tree. This proves the starter assertion, not convergence.

**A shorter transfer for the Prolonger direction.** For a score on
upper-half targets of weight in \([0,1]\) each, every down point scored
on the unrestricted tree was an actual P move: no strictly larger
multiple exists. Thus for the corresponding endpoint score values \(V_i\),
\[
             L_P\ge 2V_P-1,\qquad L_S\ge 2V_S .
\]
First compare the two payoffs pathwise and then by minimax; only then
replace the colored value by its endpoint normal form. For rungs 4–5
one can count the distinct down terminal addresses, without any moment
haircut. The signed intermediate accounting is not itself a terminal
score to which this shortcut applies.

## 3. The pressure implication and directed endpoints

For a descending head \(a_1\ge\cdots\ge a_r>0\), let
\(R_j=1-\sum_{h\le j}a_h\). The first \(a_j>R_j\) must be \(a_r\);
\(\,u=R_r>0\). Integrate with \(d\nu_c=u^{-c}\prod da_h/a_h\) on the
ordered domains over **all** finite ranks. Append each next head in
the residual units of its predecessor. At each parent charge nonempty
supports \(J\) of its word and suffix missing at least one current
head atom. Their cost is \(\log(1+1/b_J)\), with
\[
 b_J=\max\left\{\prod_{j\in J}k_j:
       k_j\in\mathbb Z_{\ge1},\quad\sum_{j\in J}k_j x_j\le1\right\}
\]
in that parent's units. Complete prefixes lock their atoms, contributing
one compulsory half each **separately**. With \(F_m\) the exterior cost
and \(Z_m(c)=\int e^{-F_m}d\nu_c^m\), write
\(P_\infty(c)=\lim_m Z_m(c)^{1/m}\). Submultiplicativity gives the
limit. Positivity on a compact one-atom interval, log convexity and
\(P_\infty(c+h)\ge2^hP_\infty(c)\) give continuity and strict growth
on \(0<c<1\). [RAW_HEAD.md](RAW_HEAD.md) proves directly that
\(\nu_0\) has mass one, residual density at most ten and an exponential
rank moment. Thus \(P_\infty(c)\le\nu_c(\text{all})\to1\) as
\(c\downarrow0\); a single positive test \(P_\infty(c)>2\) suffices
for existence and uniqueness of the crossing \(c_*\).

Three noninterchangeable steps are needed:

1. **A strategy, not independent slot prices.** The [physical proof](PHYSICAL_GUARD.md)
   registers all required repeat projections on one actual footprint,
   uses a single old-price greedy move, and bounds loss for every
   surviving test at every stop. An unhit edge is not yet an owned
   edge; closure or the direct legality check is required. Remote
   cross-packet hits use an aligned union or a permanent exclusion,
   not individual down corners. The signed restart charges gross
   inventory before later winner selection. Small fixed density errors
   and global inactive prehits have different bounds.
2. **Unbounded ranks, fixed witnesses.** [RENEWAL.md](RENEWAL.md)
   proves \(P_\infty=\sup_R P_{\le R}\), not by swapping two limits.
   Control the three-head crossing costs at the ends of blocks under a
   finite-entropy law, choose block length, then cap rank. There is
   no uniform seam bound on arbitrary uncapped words. The two
   directed fractional moments at \(\lambda=2/5\), before the half,
   are at most \(1.760568300536\) and \(1.935384351341\), below two.
   They give the signed end and angular estimates for every profitable
   fixed-rank witness. Fix the compact menu, guard parameters and
   positive tilt margin before taking \(n\) large. The prime sum uses
   the ordered Jacobian, first stopping and unique decoding; no
   factorial is lost. For each fixed \(0<c\le.61\) with \(P_\infty(c)>2\)
   this gives \(L_i(n)\gg_c n/(\log n)^{c-\epsilon(c)}\) for some
   \(\epsilon(c)>0\). Taking \(c\downarrow c_*\) proves only the
   **nonstrict** bound at \(c_*\).
3. **The sign.** [CERTIFICATE.md](CERTIFICATE.md) checks the finite-word
   Jensen direction, true-cell likelihood, integer packing offers,
   all-depth tag tail, rounding and stationary residual. The law has
   ranks at most four, but prices the full future. For the same law at
   \(c_0=.602\), a lower gain \(g\) and upper slope \(A\) give
   \(\log(P_\infty(c)/2)\ge g-(c_0-c)A\) for \(c\le c_0\).
   Here \(10^{14}A=319937273165581\). The standard and high gains
   in the same units are 94941418874 and 97339641076 respectively.
   The lower **log** margins at .60170325 and .601696 are exactly
   \(132248455353/400000000000000000000\) and
   \(4919377103961/6250000000000000000\) in the stock checks.
   At the fractional upper endpoint \(c_0-g/A\) this estimate gives
   only a weak inequality. No rounded decimal is substituted there.

For the **numerical statement alone**, the same finite-word Jensen
argument applies directly inside \(P_{\le4}\): the trial law never
leaves those ranks, and the actual capacities on its supports have
not been reduced. Thus at .601696 one can go straight to the
fixed-rank argument in [RENEWAL.md](RENEWAL.md), §§3–4. Neither the
entropy approximation of the full crossing nor the strict-comparison
construction is needed for that version.

**Cell-count correction.** The standard positive sign uses 2,148,096
fine cells, 26,627 body cells, 1,324,800 trimer sidecar rows and 2,753
resolving points. I reproduced it from scratch at `60233af`; the
matrix matched the archive byte for byte. I also rebuilt the
4,321-point higher-grid matrix at `cf8a8df` from the same six
regenerated inputs; it too matched the recorded bytes. A separate
26-term directed-log and stationary-residual check on the rebuilt
matrix gave a log margin at least \(7.87100564970242156\cdot10^{-7}\)
at .601696. The 7,077,888-cell figure in
[FINAL_REPORT.md:31](../FINAL_REPORT.md#L31) belongs to the *opposite*
ideal sign at .601. The historical negative-sign producers were
spot-checked, not fully regenerated here; neither that transfer nor
the 19,267,584-cell negative-sign refinement is a premise of this audit.
A negative ideal sign is **not** an actual Shortener bound.

## 4. Why the strict conclusion needs more

I checked the [submission](../m3-lower/round-13-strict-submission.md)
against the [whole-proof join](../m4-oracle/hour12/whole-join.md),
not just the final abstract. The [analytic appendix](STRICT_ANALYSIS.md)
and [finite appendix](STRICT_FINITE.md) check opposite sides of the
following interfaces:

* At **criticality**, after halves the word partitions are at least one
  and subexponential. A stopped code, record times and fractional
  end-product estimates give positive mass with many eligible marked
  windows. Conditional mark probabilities are bounded *before* the
  next window; final favorable end restrictions come later. Only after
  selecting a long finite record may one truncate and make compact cuts.
* The standard patch competes with ordinary continuations at the **same
  exact nominal exit and entire outside suffix**. Independent index and
  type shifts exclude unintended ties. Solve for the pad in integer
  ticks, rather than rounding two real witnesses independently.
  The marked size beats the copy capacity in exponential rate; the
  post-band comparison and rarity costs are accounted for before using
  the premium. This is not an appeal to a prepared local position.
* Real stock is priced on original edges per reached parent. Separate
  opening culls, cheap preparation, and current first-impact debits.
  A single reply pays the nested cuts. Reserved parallel lines handle
  auxiliary repeat requirements; genuine signatures stay registered.
  Exceptional losses are small on the full original product, not on
  every retrospectively selected fiber. The bound for genuinely inactive
  hits is an injection into consumed cheaper tasks in **absolute** key
  ranges over the whole board. Neither count is a conditional density
  assumption about S.
* A mixed expense \(E\le(1-\chi)M\) leaves \(M-D-E\ge\chi M-D\),
  **not** \(\chi(M-D)\). Keep one whole signed child and fund the
  positive inventory before uniformly rescaling both books. A stopped
  safe macro gives a fixed multiplier \(A_0>1\) with child shrink
  \(U_H\ge u_*>0\). Choose \(0<d<\min(c_*,\log A_0/\log(1/u_*))\).
  Thinning the whole child by \((u_*/U_H)^d\) at \(c_*-d\) keeps
  \(A_0 u_*^d>1\). Then choose a permanent band period making the
  unsafe-bridge exponent loss \(<d/2\). Only now send the board size
  to infinity. The initial ledger has no inherited debt, terminal
  addresses decode uniquely, and §2 transfers their score. Thus one
  can take \(d'=d/2>0\), **not** a computed decimal.

### Claims I would reject or change

* **REPAIRABLE:** “global \(S=2\) optimality” in
  [FINAL_REPORT.md:40](../FINAL_REPORT.md#L40). Replace with “opening
  \(2\) is optimal for the unit-weight endpoint game and incurs no
  logarithmic-exponent loss for official length.” The argument does
  not establish exact optimality for every official finite \(n\).
* **BROKEN:** raw length is preserved by endpoint restriction. At
  \(n=65\), unrestricted P obtains 26, uniquely by opening 30; the
  best upper-half opener gives 24. On the induced divisibility
  six-cycle \(\{2,3,5,6,10,15\}\) raw starts are \((2,3)\), also
  disproving generic length initiative (not a full-interval reversal).
  See [the counterchecks](STARTERS.md#5-what-can-transfer-about-the-opener-exact-order-guardrails).
* **BROKEN as shortcuts, not used in the final proof:** density on
  \(H\times Y\) need not control the selected row
  \(\{h_0\}\times Y\); two half-sets of packet IDs can be complementary;
  \(2\cdot4-3\cdot15+37=0\) produces extraneous literal type ties;
  \(M=2,D=1,\chi=1/2,E=1\) leaves zero, not \(1/2\).
  The original-grid lifting, reserved direction, type shifts and
  gross-only reserve above are essential. Dropping these repairs
  would not yield the submitted theorem.

## 5. Lean 4: exact scope, proof and reproduction

The module is `FormalConjectures.ErdosProblems.«872»`; the declaration
is **`Erdos872.L`** (not a declaration named after the module path).
The imported `872.lean` and [the reference](../refs/mira_pr8872_872.lean)
match byte for byte, SHA-256
`f4b70f826b267fba0cc14b79f968480c9af7e892ae1d80c890df7213fb5ccaa2`.
`OrderAudit.shortFirst n` is
`gameValueAux (startPos n).pool.card false (startPos n)`, using
that same import and original fuel. Versions:

* Lean 4.33.1 `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`;
* Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`;
* `miraleung/formal-conjectures` `000affb1e9dbc719f8521dc0e4e5251e9c46dfbb`.

The baseline already contained the rational
[`upper_half_target_sum`](../a4-verify/lean/OrderAudit/DivisorBound.lean)
for **any** eligible family. Its dependencies were the weighted finite
selector `Nested.select`, the actual legal-move invariant in
`TargetGame.lower` and the fuel induction in `lower_of_certificate`.
I generalized the last two to restart from a position, with the
already-claimed count credited; `upper_half_target_sum_from` also
allows restart. The former start theorems are specializations.
`upper_half_real` takes the entire shell, proves \(\tau\ge2\), and
uses signed integer exponents. `shortFirst_sum` takes an actual
minimizing first move. These statements have no supplied strategy,
game bound, pressure or arithmetic-asymptotic hypotheses.

For the S-first uniform theorem, set \(m=\lfloor n/4\rfloor\).
For a smaller shell target \(t\) with \(\tau(t)\le r\), remove its
entire \(p\)-power to get \(u\), where \(p\) divides the opening move.
Put \(x=\lfloor n/u\rfloor\ge4\). Bertrand supplies a prime in
\((x/2,x]\); if it is \(p\), twice a prime from the smaller Bertrand
interval works instead. Thus \(z=qu\) is upper-half, \(p\nmid z\),
\(\tau(z)\le4r\). The pair \((z,u)\) recovers \(t\), since equal
\(p\)-free complements make the original targets comparable. There
are at most \(4r\) possible \(u\mid z\). This proves `shortFirst_lower`
without an asymptotic estimate for deleted prime stars.

For the arithmetic in [Lower.lean](Lower.lean), put
\(B(n,r)=\{n/2<t\le n:\tau(t)\le r\}\). The injection
\((p,t)\mapsto(pt,p)\) gives
\(\sum_{p\in P}|B(\lfloor n/p\rfloor,r)|\le2r|B(n,2r)|\)
for any finite prime set. Seed with \(p\in(n/128,n]\) and
\(t=\lfloor n/p\rfloor\); Chebyshev bounds suffice. The finite Euler
product supplies \(\sum_{p\le\sqrt n}1/p\ge H/4\) eventually.
Induction, taking \(p\le\sqrt n\), yields **one** \(N\ge4\) with
\[
  |B(n,256\cdot 2^k)|\log n
  \ge 2^{-12\cdot 2^k}nH^k
  \quad(k\ge0,\ n\ge N^{2^k}).
\]
This quantifier order permits \(k=\lfloor\log_2(\log H)-8\rfloor\)
eventually. It is not a diagonal substitution in a fixed-rank
asymptotic. Lean does not need PNT, Mertens or Sathe–Selberg for this
bound. The matching asymptotic (1) is **not** formalized.

### Public statements

These are the declaration types with `open Filter Finset Real Erdos872`
inside `namespace OrderAudit`; proofs are in the linked sources.

```lean
theorem upper_half_real (n : ℕ) (hn : 2 ≤ n) :
    (∑ t ∈ Ioc (n / 2) n, (2 : ℝ) ^ (-((t.divisors.card : ℤ) - 2))) ≤ (L n : ℝ)

theorem shortFirst_sum {n : ℕ} (hn : 2 ≤ n) :
    ∃ p : ℕ, p.Prime ∧ p ≤ n ∧
      1 + ∑ t ∈ (Ioc (n / 2) n).filter (fun t => ¬p ∣ t),
        (1/2 : ℚ) ^ (t.divisors.card - 2) ≤ (shortFirst n : ℚ)

theorem shortFirst_lower {n r : ℕ} (hn : 2 ≤ n) (F : Finset ℕ)
    (hf : ∀ t ∈ F, t ∈ Ioc (n / 4 / 2) (n / 4) ∧ t.divisors.card ≤ r) :
    F.card ≤ 2 ^ (4 * r) * shortFirst n * (4 * r)

theorem uniform_lower :
    ∃ N : ℕ, 4 ≤ N ∧ ∀ k n : ℕ, N ^ (2 ^ k) ≤ n →
      (n : ℝ) * log (log n) ^ k / 2 ^ (268 * 2 ^ k) / log n ≤ (L n : ℝ)

theorem uniform_short :
    ∃ N : ℕ, 4 ≤ N ∧ ∀ k n : ℕ, N ^ (2 ^ k) ≤ n →
      (n : ℝ) * log (log n) ^ k / 2 ^ (1049 * 2 ^ k) / log n ≤ (shortFirst n : ℝ)

theorem dominates_loglog (k : ℕ) (A : ℝ) :
    ∀ᶠ n : ℕ in atTop, A * n * log (log n) ^ k / log n ≤ (L n : ℝ)

theorem short_dominates_loglog (k : ℕ) (A : ℝ) :
    ∀ᶠ n : ℕ in atTop, A * n * log (log n) ^ k / log n ≤ (shortFirst n : ℝ)

theorem growing_rank_lower :
    ∀ᶠ n : ℕ in atTop, let H := log (log n)
      (n : ℝ) * exp (log H * (log (log H) / log 2 - 10)) / log n ≤ (L n : ℝ)

theorem short_growing_rank_lower :
    ∀ᶠ n : ℕ in atTop, let H := log (log n)
      (n : ℝ) * exp (log H * (log (log H) / log 2 - 12)) / log n ≤ (shortFirst n : ℝ)
```

### Commands and checks

From `erdos-872/order-run/`, using the pinned Lake package:

```sh
cd a4-verify/lean
lake exe cache get Mathlib
lake build OrderAudit
lake env lean Check.lean
lake env lean -DwarningAsError=true ../../audit-63/Lower.lean
python3 -B ../../audit-63/check_lean.py
```

The full A4 build and `Check.lean` are useful for regression testing;
only `lake build OrderAudit.ShortenerLower` is required for the new
file after cache setup. [check_lean.py](check_lean.py) checks the
source bytes and the actual `#print axioms` outputs, with warnings
treated as errors in the checked files. The nine reports are:

```text
'OrderAudit.upper_half_real' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.uniform_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.dominates_loglog' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.growing_rank_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.shortFirst_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.shortFirst_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.uniform_short' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.short_dominates_loglog' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrderAudit.short_growing_rank_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No `sorryAx`, custom axiom, oracle or changed upstream declaration is
used by these results. Unrelated admissions elsewhere in upstream do
not become dependencies merely by importing it. I also checked all
19 earlier M1 finite theorems (8 stopped-shadow, 5 saved-gross, 6
stock-book) with the same three axioms. **REPAIRABLE portability issue:**
the original 4.28 `StoppedJointShadow.lean` uses `convert hh using 1`
at line 19; on 4.33.1 the next `simp` makes no progress. The checker
uses `convert! hh using 1` in a temporary copy, adds missing axiom
prints, and does not change the original M1 files or statements.
These checks and A4's finite batch lemmas do **not** formalize the
whole tagged recursion, both-starter equivalence, pressure, or strict
comparison. There is no Lean claim of a fixed power saving here.

### Independent finite checks

```sh
cd erdos-872/order-run   # from repository root
python3 -B audit-63/check_board.py --through 30
python3 -B audit-63/check_posets.py
python3 -B audit-63/check_cuts.py
python3 -B a1-lower/check_nested_selector.py
python3 -B a1-lower/check_certificate_size.py
python3 -B a1-lower/check_tagged_batches.py
python3 -B a1-lower/check_gap_optimization.py
uv run --no-project --with sympy python -B a1-lower/check_tagged_end_to_end.py
python3 -B a4-verify/audit_tagged.py
python3 -B m3-lower/full-menu-cert/all_rank_drift.py
python3 -B m3-lower/check_full_menu_drift.py
python3 -B m4-oracle/hour12/check-join.py
```

The new full-board DP checked 785,008 residual/mover states. The
separate poset checks covered 407 posets, 55,740 endpoint-state
comparisons and 1,068,540 ordered-state comparisons. The independent
cut tests used 512 masks, 670 count vectors and 896 signed tilts.
The original selector checker covered 17,488 exhaustive, 2,016
fiber and 5,000 random states; the masking check covered 298 boards.
See the appendices for the other replay counts and
[certificate commands](CERTIFICATE.md#reproduction). None of the finite
samples is a proof of a quantifier over all boards or all histories.
