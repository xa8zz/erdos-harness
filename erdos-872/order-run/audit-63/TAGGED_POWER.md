# Referee report: Erdős #872, Wave 1 Round 2 power lower bound

**VERIFIED at `cf8a8df`, for both starters.** There are absolute \(c>0\) and \(n_0\) such that, for every integer \(n\ge n_0\), Prolonger can ensure at least \(c n/(\log n)^{17/20}\) distinct actual moves against every sequence of legal Shortener moves. With Shortener first, this is uniform in the opening integer \(y\in[2,n]\): Prolonger's strategy may depend on \(y\), but \(c,n_0\) do not. The proof below counts only distinct selected upper-half integers actually played by either player; not one virtual action is itself a score.

I found no mathematical counterexample or required change to the construction. I would make three details explicit in the manuscript: (1) charge a reply to the preceding action **at that node**, not to the preceding global move; (2) a side-branch ban is incompatible with the current suffix, and no strict ancestor can make a new ban after launching a child; (3) after physical termination, finish the finite bookkeeping under no further attacks. Any proposed nonvirtual move at that point would contradict termination. The routing rule in [2, lines 74–79] is essential, not a presentational convenience.

## Sources at the audited commit

1. `refs/mira_pr8872_872.lean:45–108`: original board, distinctness, both directions of divisibility, terminal condition and minimax objective.
2. `a1-lower/round-02-power-lower.md:10–84,86–129,131–189,211–225`: arithmetic board, carrier scheme, attack routing, undiscounted induction and starter change.
3. `a1-lower/round-02-gap-optimization.md:10–28,30–77,79–115`: inherited discounts, spacing/capacity, duration and analytic estimates for \(17/20\).
4. `a1-lower/round-01-fiber-draft.md:3–21`: finite half-draft and pairing. The proof below reconstructs its use with virtual carriers and nested scheduling.
5. `a4-verify/round-02-tagged-lower-audit.md:3–19`, `a4-verify/round-02-latest-exponents.md:3–12,18`, `a4-verify/FINAL.md:3–17`: prior audit claims, used only as comparison.
6. `a4-verify/lean/OrderAudit/TaggedBatches.lean:8–78,82–124`: finite tagged-divisibility, alternate-opening, survival and ban lemmas; not a formalization of the recursive strategy or asymptotics.
7. `a1-lower/check_gap_optimization.py:8–42`, `a1-lower/check_tagged_batches.py`, `a4-verify/audit_tagged.py`, `a1-lower/check_tagged_end_to_end.py:43–78,93–121,147–211,214–235`: supplementary checks and their limits.

## 1. Prime pools, tuple count and uniform estimates

Write \(T=\log n,\ H=\log T,\ B=18,\ S=21/20,\ D=e^8,\ \lambda=23/50,\ \eta=T^{-10}\), using natural logs. Let
\[
j=\Big\lfloor\frac{0.995H}{8+\log S}\Big\rfloor,\qquad k=j+1,\qquad
\log Y_i=(SD)^{i-1}T^{0.002},\quad \log Z_i=D\log Y_i\quad(1\le i\le j).
\]
The small pools are primes in \([Y_i,Z_i]\); \(P_k\) is the set of primes in \((n^{2/3},n]\) and \(Y_k=n^{2/3}\). All parts are disjoint for all sufficiently large \(n\) since \(Y_{i+1}=Z_i^S>Z_i\) for adjacent small parts, and
\[
\log Z_j=O(T^{0.997}),\qquad \sum_{i\le j}\log Z_i=O(T^{0.997})=o(T).
\]
The implied constants here and below are independent of the part, history and tag. For each small part bin the primes with lower endpoints \(Y_i(1+\eta)^b\), \(b\ge0\), truncating the last bin if necessary. Clip each bin to a multiple of \(B^k\) primes, keeping the order. For all \(0\le d\le k\) use contiguous, aligned blocks of \(B^d\) retained primes in each bin. Thus any two blocks in one part at different scales are disjoint or nested; there are no short positive blocks. The discarded reciprocal mass from part \(i\) is at most
\[
B^k\sum_{b\ge0}\frac{1}{Y_i(1+\eta)^b}
=O(B^k/(\eta Y_i))=o(1)
\]
uniformly, because \(k=O(H)\) and \(\log Y_1=T^{0.002}\). Denote the resulting pools by \(P_i\), and the lower bin label of \(p\) by \(A(p)\).

Let \(F\) be the set of one-prime-per-part tuples whose product is in \((n/2,n]\), subject to
\[
\log A(p_{i+1})\ge B\log A(p_i)\quad(1\le i<j).
\]
Define \(F^+\) with the same pools and same gap condition, in the enlarged shell \((n/[2(1+\eta)],(1+\eta)n]\). Replacing a prime by any member of its batch preserves the gap condition, even if the bin is clipped. Its ratio to the replaced prime lies between \((1+\eta)^{-1}\) and \(1+\eta\); hence an original completion maps into \(F^+\). Products are injective on tuples by unique factorization and disjoint pools. Each tuple in \(F^+\setminus F\) has integer product in one of the two narrow shell differences, so \(|F^+\setminus F|=O(\eta n+1)\). No gap-failure error belongs in this shell estimate.

For the mass in \(F\), use independent small primes with probability proportional to \(1/p_i\). If \(M_i=\sum_{p\in P_i}1/p\), Mertens and clipping give \(M_i=8+o(1)\) uniformly in \(i\le j\). More precisely, the distribution of \(X_i=\log\log A(p_i)-\log\log Y_i\) on \([0,8]\) has CDF uniformly within \(o(1)\) of the uniform CDF. Indeed the error \(r(x)\to0\) in \(\sum_{p\le x}1/p=\log\log x+c+r(x)\) has \(\sup_{x\ge Y_1}|r(x)|\to0\). Subtract the Mertens estimates at \(Y_i\) and the endpoint for any displacement \(u\in[0,8]\), allowing \(O(1/Y_1)\) for endpoint conventions. Then subtract at most the uniform clipping loss and use that bin rounding shifts log-log coordinates by at most \(\log(1+\eta)/\log Y_1=o(1)\). The denominator is \(8+o(1)\).

A failed link at \(i\) is \(X_i-X_{i+1}>8-a\), with \(a=\log(B/S)<4\). Its probability \(p_i\) is \(a^2/128+o(1)<0.065\) uniformly: the uniform-square area is a triangle of area \(a^2/2\) in a square of area \(64\), and rectangle approximation of the triangle gives the uniform error without assuming continuous discrete-prime laws. Neighboring failures are mutually exclusive (the shared \(X\) would have to be both \(<a\) and \(>8-a\)). For the probability \(Q_t\) that the first \(t\) coordinates have no failed link,
\[
Q_t=Q_{t-1}-p_{t-1}Q_{t-2},\qquad Q_0=Q_1=1.
\]
The subtracted event is exactly failure of the last link and survival through coordinate \(t-2\): the intervening link is then automatically good. These two events are independent since their variables are disjoint. For \(\rho=.93\), \(p_i\le .065<\rho(1-\rho)\) for every \(i\) for all sufficiently large \(n\). Inducting on \(t\) gives \(Q_t\ge\rho Q_{t-1}>0\), hence \(Q_j\ge\rho^j\). This controls the growing number of links, not merely a fixed-\(j\) limit.

For every spacing-admissible small tuple, \(m=\prod_{i<k}p_i\le\exp(O(T^{0.997}))\) uniformly, so \(n/(2m)>n^{2/3}\) for all sufficiently large \(n\). The primes \(q\) available in \((n/(2m),n/m]\) thus all belong to \(P_k\). The dyadic PNT with argument \(x=n/m\) gives at least \(c_1n/(mT)\) of them, with fixed \(c_1>0\); apply the asymptotic uniformly on the tail \(x\ge n^{2/3}\) and use \(\log x\le T\). Summing over small tuples with the harmonic sampling law, with \(W=|F|\), yields
\[
W\ge c_1(n/T)\,\prod_{i\le j}M_i\,Q_j
\ge c_1(n/T)\,(7.99\cdot .93)^j. \tag{1}
\]

## 2. Actual integers and capacity

Use tag prime \(\ell=2\) if Prolonger starts. Otherwise, after any first move \(y\in[2,n]\), choose the least prime \(\ell\nmid y\). By the PNT in the form \(\sum_{p\le x}\log p\sim x\), eventually \(\prod_{p\le2T}p>n\), so \(\ell\le2T<Y_1\) for every \(y\). In either order \(\ell\) is outside all modeled pools; \(k\log\ell=O(H^2)=o(\log Y_1)\). The root opener \(\ell^k\) fits, and in the second order is incomparable with \(y\): \(y\ge2\), has no factor \(\ell\), and all prime factors of \(\ell^k\) are \(\ell\).

A node \((\alpha,h)\) is indexed by its assigned suffix \(\alpha=(p_{h+1},\ldots,p_k)\). Treat assignments also as sets of actual prime atoms. It has one thin opener, tagged \(\ell^{k-|\alpha|}\prod\alpha\), and, for \(h\ge1\), children indexed by \(p_h\in P_h\). Its prephase cells have support \(I=\{h+1,\ldots,k\}\cup J\), where \(\varnothing\ne J\subseteq[1,h-1]\); their pivot is \(i=\min J\). A cell fixes all atoms off \(i\) and a block of \(B^{h-i}\) pivot values. Each pivot value with those fixed atoms forms a skinny assignment. A skinny is *viable* if it extends to at least one tuple in the original \(F\) and contains no previously recorded skinny prohibition. Viability is hereditary under restriction and cannot increase with time. A fat carrier consists of all fixed atoms and **all** currently viable pivot values, tagged \(\ell^{k-|I|}\); omit empty cells. Thin openers are used only for viable suffixes. Height-zero openers are the exact targets and end the leaf.

Every thin opener fits: for a proper suffix choose any original completion, replace at least one omitted factor \(\ge Y_1\) by a tag of cost \(\ell^k<Y_1\). A fat carrier uses a viable skinny's original completion. For \(h<k\), that completion has \(\log p_h\ge B^{h-i}\log A(p_i)\) by chaining the adjacent bin gaps; \(p_h\ge A(p_h)\). The log cost added to the skinny is bounded by
\[
(B^{h-i}-1)(\log A(p_i)+\log(1+\eta))+k\log\ell
\le B^{h-i}\log A(p_i)
\]
uniformly for large \(n\), because \(B^k\eta+k\log\ell=o(\log Y_1)\). For the last-scale omission \(h=k\), \(B^{k-i}\log Z_i=O(T^{0.997})\) uniformly (the upper bound increases with \(i\), since \(SD>B\)); \(\log p_k>(2/3)T\) pays for this and the tag. Multiplying in the fat factors therefore costs less than just the omitted factor even if other coordinates are also omitted. These inequalities in fact leave a ratio tending uniformly to zero for proper carriers relative to the chosen completion. All these moves are positive integers at least two, and the exact targets are in \((n/2,n]\).

If two carrier supports differ, divisibility requires inclusion of supports in its direction and the opposite weak order on support sizes by the tag exponent. Strict nesting is impossible, as is comparison of incomparable supports. At a given support, a thin suffix opener is never a fat cell; a fat support determines its level by its largest missing index and the node by its fixed suffix. Different cells of that support have different fixed prime values or disjoint pivot blocks, with nonempty retained sets. Distinct thin openers at the same support likewise have different values. Each opener/cell is attempted at most once. Thus **all carriers actually proposed by the policy form an antichain**, irrespective of which of them are virtual. If a proposed carrier divides an already played integer, mark it protected without using a turn; otherwise it must actually be played. The remaining legality obligation is to prove that no earlier Shortener proper divisor can block that second case.

## 3. Global routing and the divisor invariant

The following rules apply to every legal Shortener integer, not just products in the model. Parse its \(\ell\)-power and other factors. A possible divisor of any carrier has squarefree other factors all from the pools; its tag exponent is at most \(k-|I(y)|\) for its occupied coordinate support \(I(y)\). Pure tag powers are illegal after the protected root opener; a first move \(y\) in the other turn order cannot be such a power. Repeated **distinct** primes in a part can occur only at \(i=\min I(y)\), since a carrier has at most one repeated coordinate and that is its own smallest. If \(I(y)\) is full, it has no repeats in any possible dividing case (only exact leaves have full support).

For a partial support, let \(r\) be its largest missing index. All larger indices have a value. If none below \(r\) are occupied, the attack is a thin suffix, with one value in every occupied part in any dividing case: any carrier it could divide fixes each of these coordinates, since any missing index of that carrier is \(\le r\). If some index below \(r\) is occupied, \(i=\min I(y)<r\), and the potential attack identifies just one fat cell at \((\alpha,r)\), where \(\alpha\) is the fixed suffix above \(r\). In particular all its pivot values must belong to one \(B^{r-i}\)-block. Proof of this necessity: if it divides a carrier then \(I(y)\) is contained in the latter support. A carrier that repeats \(i\) has largest missing index \(r'\le r\), so its \(B^{r'-i}\)-block is nested in the \(B^{r-i}\)-block; a carrier not repeating \(i\) can fit only one attack-pivot value. These are exhaustive necessary conditions. Failed tests are safe to ignore; passing a test need not certify that an attack is actually harmful.

Route a syntactically possible attacker from the root as follows. At an open node of height \(h\) the path so far has matched all its suffix atoms.

* If the attacker occupies \(h\) and the node is in its prephase, its carriers omit \(h\), so only a child can be in danger. Spoil the indicated child if there is one value at \(h\), or do nothing for multiple values there (no descendant repeats its fixed coordinate). During drafting, for one value, abandon the indicated eligible virgin or descend into the corresponding open unfinished child. If that child is excluded or finished there is no future carrier in it.
* If it omits \(h\) and has some occupied coordinate below \(h\), this is its unique fat cell at height \(h\). If the cell is pending, record one ban consisting of its fixed atoms and any one attacking pivot. If already processed, no new ban is needed by the argument below; if there is no original positive skinny at all the cell is permanently immune by the same argument. Omission at a node also precludes routing the attack independently to multiple children.
* If it omits \(h\) with no occupied coordinate below it, its atom set is exactly the node's suffix. This cannot be a legal move at this open node: it divides the opener, which was played or divides an actual earlier move. The analogue at a completed exact leaf is equality and is also illegal. A suffix attack before the suffix is opened was handled by spoiling/abandoning its branch at the first stopping point. The first Shortener move, if applicable, is classified before the root prephase by the above rules, with the separate check for the tag already made.

Two facts establish the divisor invariant in the fat-cell case. First, *if a carrier contains a skinny assignment as atoms, at least one of its constituent skinnies contains it*: a forbidden skinny can ask for at most one value at the carrier's own pivot. Thus after one attacking skinny is banned, no subsequently proposed carrier that contains all attacking atoms can exist. This holds even if the pivot changes or the future carrier omits other coordinates.

Second, suppose the attacker's canonical cell was processed and a later candidate could contain the attacker. For **each** attacking pivot value pick a constituent skinny of the later candidate containing that value and all the attack's fixed atoms, using the preceding fact. That constituent is viable now, so its restriction to the attacker's skinny was viable when the old cell was processed. Therefore all attacking pivot values were retained **simultaneously** in the old carrier. The tag comparison holds because \(v_\ell(y)\le k-|I(y)|\), exactly the old exponent. Consequently \(y\) divides the old fat carrier, and in turn divides the actual move that protected it; that makes \(y\) illegal. If the cell was empty at processing, at least one viable old skinny derived above is itself a contradiction. The proof does not require a single target containing all attack pivots, and it works if the old carrier was virtual.

These cases exhaust prior Shortener divisors of a prospective carrier. An attack stopped at a mismatching branch cannot divide a carrier there because it lacks the required matching atom inclusion; one stopped before a matching unopened child excludes that whole child. A legal attack stopped by a missing suffix coordinate is paid at its actual canonical node or is excluded by old protection; it is not a second attack lower down. The argument also covers previous exact moves and all directions of comparison: previous Prolonger carriers are incomparable; previous Shortener multiples simply make the new proposal virtual; earlier Shortener proper divisors are excluded as above. Hence on **every** legal history and for **every** carrier proposed by the strategy, either it has an actual protecting multiple already played or it is a legal actual next move.

## 4. Scheduler, local alternation and the half-draft

At each open internal node first process its entire prephase, using one queue over *all* its cells in decreasing priority (defined below, ties fixed arbitrarily). Process only on Prolonger's control. Mark a cell processed when attempted, whether empty, virtual or physically played. A real carrier consumes the physical Prolonger turn. Empty work and virtual protection do not consume a physical turn, and state changes on them are performed before examining any further action. A node with a virtual opener starts its prephase immediately on that same turn. An actual opener may have a reply before the first prephase action. At each end of a prephase freeze the list of eligible virgin children and their nonnegative guarantees as computed below, then begin drafting.

Use the routing above to direct the next Prolonger control along the addressed path if a reply enters an open unfinished subtree, **even if the reply's effect inside that subtree is to abandon a virgin there**. At its actual destination finish any forced local work next. If that subtree finishes in bookkeeping without a physical action, unwind to its parent in the same turn; the parent chooses freely if there is no further directed child. Whenever a node in draft has no directed immediate child, open its highest-valued remaining positive virgin child, or if none remain, advance any open unfinished child. Zero-valued children may be discarded. Between two administrations of a genuine S-event directed to the same node, the first event gets this control before any later S-event can occur. Queue priorities and frozen values do not change on a free turn. In particular a future ban generated outside a node's subtree cannot newly affect it: a strict ancestor's prephase has ended, and a ban at an incomparable node contains a suffix atom conflicting with its own. Once it drafts, new descendant bans can concern only already opened children, not still-virgin siblings. These facts prevent outside suspension from leaking extra damages or changing frozen virgin guarantees.

This is an explicit control procedure with no physical passes. In local-transcript language an outside or virtual turn is a simulated pass only as needed when the local control advances; do not manufacture one local attack opportunity per open node per physical turn. There is at most one genuine S-event delivered at a prephase per preceding genuine P prephase action *at that node*, unless there has not been one yet (the opener allowance); once a genuine event reaches that prephase the next control there either makes a new local prephase carrier or finishes the prephase. An outside real reply can make an upcoming local carrier virtual, which only improves its availability and adds no genuine local reply. Root Shortener-first can have both the original \(y\) and a genuine reply to \(\ell^k\) before its first prephase carrier; use allowance two uniformly.

At a node in draft, just before any new abandonment of a virgin, there is an as-yet-unpaired opening of at least that virgin's value. At the start, the draft arises under Prolonger control and opens a maximum before the next genuine attack. After each abandonment the immediate next control at this node is free of any outstanding directed child (the abandoned child was virgin), and opens a maximum if any positive virgins remain. Thus between two abandonments there is a distinct opening, which was at least as valuable as the later abandoned child, since that child was already virgin when the opening occurred. Virtual openings count as openings in this pairing: they launch the same local strategy but do not conjure an attack. This proves the half-sum inequality for opened values. By induction on height, each opened child is eventually completed and yields its guarantee against all its routed local attacks and arbitrary outside protection. Child leaf sets are disjoint, so their actual scores add. Opening receives no independent score except at a leaf.

There are finitely many nodes/cells and none is used twice. On a Prolonger control the procedure either makes a real move or advances bookkeeping up to another such move or completion. If the real game terminates before bookkeeping is done, continue bookkeeping without future attacks: any proposal requiring a real move would be legal by the divisor invariant, contradicting physical terminality. A virtual leaf \(t>n/2\) has an earlier actual multiple in the board; the only such integer is \(t\) itself. Thus every credited leaf really appears once in the history, even at the last turn and regardless of the player who made it. If instead the abstract strategy completes while the physical board still has moves, switch to arbitrary legal play; the credited moves cannot disappear. This handles both terminal parities and avoids any assumption of a spare physical move at a boundary.

## 5. Discounted accounting and the value induction

For a suffix write \(m_\alpha=\prod\alpha\), \(W_\alpha=|\{t\in F:\alpha\subseteq t\}|\), \(W_\alpha^+\) analogously, and \(W_{\alpha,e}=|\{t\in F:\alpha\cup e\subseteq t\}|\) for any skinny \(e\). All counts are original and do **not** shrink when bans grow. For a ban with minimum coordinate \(i\le h\), set
\[
b_{h,i}=2^{-(h-i)}\lambda^{i-1},\qquad a_{h,i}=\tfrac12b_{h,i}.
\]
Here \(b_{h,i}\) is the before-draft cost and \(a_{h,i}\) the level-\(h\) post-draft cost. For \(i<h\) we have \(a_{h-1,i}=b_{h,i}\); for \(i=h,\ b_{h,h}=\lambda^{h-1}\), exactly the before-draft price of killing a child outright.

Set the priority of a level-\(h\) cell of pivot \(i\) to \(\max_{e\text{ in cell}} b_{h,i}W_{\alpha,e}\), the same order as \((2\lambda)^{i-1}\max_e W_{\alpha,e}\). For any fixed \(J\) with minimum \(i\), take one maximizing skinny in each cell. Map each of its original completions to each of the \(B^{h-i}\) block primes by swapping the pivot. This is injective on pairs (completion, replacement) *within* the cell: the replacement is visible and the original pivot is fixed. Different cells for this \(J\) have disjoint images (other fixed atoms or block differ). These are images in \(F^+_\alpha\), so the sum of maxima of the **unweighted** \(W_{\alpha,e}\) over those cells is at most \(W_\alpha^+/B^{h-i}\). The argument does not require equal weights, full Cartesian targets, or survival of the substituted tuple in \(F\).

A new ban from a genuine local prephase reply affects an unprocessed cell. Its price is no more than the last genuine local prephase action's priority except for the opening allowance, bounded by \(2A_\alpha\) where \(A_\alpha=n/(m_\alpha Y_1)\): each added ban fixes a new small prime \(\ge Y_1\) and weights are at most one. For the ordinary charges, a prephase action pays at most one reply, by §4. There are \(2^{h-i-1}\) possible \(J\) of minimum \(i\); with \(d=h-i\), total new before-draft ban price is at most
\[
2A_\alpha+\lambda^{h-1}W_\alpha^+\sum_{d=1}^{h-1}
\frac{2^{d-1}}{2^d(B\lambda)^d}
\le 2A_\alpha+c_0\lambda^{h-1}W_\alpha^+,\qquad
c_0=\frac{1}{2(B\lambda-1)}=\frac{25}{364}. \tag{2}
\]
Repeated recording, if allowed, only overcounts. No virtual reply pays a new ban, and a genuine reply on its way to an open sibling cannot be charged at this node.

At most \(R_h+2\) children can be pre-spoiled, where \(R_h=\prod_{\ell'<h}(1+|P_{\ell'}|)\). In fact there are at most \(R_h\) cells: for any \(J\) there are at most \(\prod_{i\in J}|P_i|\) cells even without batching. There is at most one indicated child per charged action plus the two opening allowances. Fixing \(p_h\) and \(\alpha\) leaves at most \(n/(m_\alpha p_h)\) completions by injectivity of the remaining integer product. Thus the total original pre-spoiled mass is at most \(D_\alpha=(R_h+2)n/(m_\alpha Y_h)\).

Define deterministic nonnegative errors for all suffixes, setting \(E_\alpha=0\) at height zero, otherwise
\[
E_\alpha=\sum_{p\in P_h}E_{\alpha p}+(W_\alpha^+-W_\alpha)+2A_\alpha+D_\alpha. \tag{3}
\]
Claim by induction on \(h\): for **every** viable node that is opened at an arbitrary reachable history and every subsequent permitted scheduling and legal Shortener history following the rules in §§3–4, the number of credited leaves of that node is at least
\[
g_\alpha=\lambda^hW_\alpha
-\sum_{\text{bans }e\text{ inherited at entry},\, i(e)\le h}
a_{h,i(e)}W_{\alpha,e}-E_\alpha. \tag{4}
\]
One may use \(\max(0,g_\alpha)\) as the node's guarantee. Height zero gives one real score, by the upper-half property, and \(W_\alpha=1\). At positive height, a compatible inherited ban of minimum \(>h\) would already be contained in \(\alpha\), contradicting viable opening; incompatible bans have zero mass. For the root in the S-first order treat \(y\) as its opening reply, not an inherited ban.

At the beginning of the draft, any child eliminated by a ban not already forbidding its parent must have an eliminating ban of minimum exactly \(h\): a ban using a smaller coordinate cannot be contained in this thin child suffix. Every completion of a child eliminated this way is counted by at least one such ban, costing at most \(\lambda^{h-1}W_{\alpha,e}\) before the draft. If \(i<h\), the child prices are \(a_{h-1,i}\) and sum over compatible children to at most \(b_{h,i}W_{\alpha,e}\), since each completion has exactly one \(p_h\). Pre-spoiled children cost at most \(\lambda^{h-1}D_\alpha\) before the draft. This argument remains valid if categories overlap or a child bound is negative: drop a nonpositive bound and only increase the eligible sum. The errors of the contributing children are at most the sum in (3). The guarantees used when ranking virgins stay valid until opening by the compatibility and routing already proved.

Use the half-sum on these eligible guarantees. By (2) the resulting lower bound is at least one half of
\[
\lambda^{h-1}W_\alpha-
\sum_{\rm inherited,\ i\le h} b_{h,i}W_{\alpha,e}
-c_0\lambda^{h-1}W_\alpha^+
-2A_\alpha-\lambda^{h-1}D_\alpha-\sum_p E_{\alpha p}.
\]
Since \((1-c_0)/2-\lambda=103/18200>0\), substitute \(W_\alpha^+=W_\alpha+(W_\alpha^+-W_\alpha)\), retain \(\lambda^h W_\alpha\), and absorb all undiscounted errors using (3). This gives (4) with its exact inherited coefficients; keeping them, rather than losing the factor \(1/2\) at each level, is essential for the constants in [3].

## 6. Error sum and strict gain

For \(h<k\),
\[
\log R_h\le\sum_{i<h}(\log Z_i+O(1)),\qquad
\frac{\log R_h}{\log Y_h}\le \frac{1}{S(1-1/(SD))}+o(1)<.97
\]
uniformly: the endpoint logs sum geometrically, the \(O(k)\) error is \(o(\log Y_1)\), and \(1/[S(1-1/(SD))]=1/(1.05-e^{-8})<.97\). At \(h=k\) use \(\sum_{i<k}\log Z_i=o(T)\) instead, so there too \(R_h\le Y_h^{.97}\) for all sufficiently large \(n\). Thus \(D_\alpha=O(n/(m_\alpha Y_1^{.03}))\) uniformly. At each level \(\sum_\alpha 1/m_\alpha=\prod_{i>h}\sum_{p\in P_i}1/p\le C^k\) for a fixed \(C\), by Mertens also at the last pool. Moreover \(\sum_\alpha(W_\alpha^+-W_\alpha)=|F^+\setminus F|\) exactly at a fixed level, summing over all suffixes even those never opened. Therefore
\[
E_\varnothing=O\big(k(\eta n+1)+kn C^k/Y_1^{.03}\big)=o(n/T).
\]
Here \(C^k\) and \(B^k\) are fixed powers of \(T\) up to constants, while \(Y_1^{.03}=\exp(.03T^{.002})\) eventually exceeds every fixed power of \(T\). This also verifies the uniformity of the earlier clipping and capacity estimates.

There is no inherited price at the root. Equations (1) and (4) give
\[
L(n),\,L_S(n)\ \ge\ c_1\lambda(n/T)(\lambda\cdot7.99\cdot.93)^j -o(n/T).
\]
The base is greater than one; the floor in \(j\) costs only a constant factor. The gain is
\[
\beta=\frac{.995\,\log((23/50)\cdot7.99\cdot.93)}{8+\log(21/20)}
=0.1519415709\ldots>.15.
\]
For strict checks without trusting rounding, \(e^{2.85}>120/7=B/S\) by the Taylor sum through degree 18, and \(2.85^2/128<.065<.93\cdot.07\). Also \(e^{1.22}< (23/50)\cdot7.99\cdot.93\) by the degree-12 sum plus its geometric upper tail, and \(.995\cdot1.22>.15(8+.05)\), while \(\log(1.05)<.05\). This proves the required power with absolute constants. The optional ceiling in [3, lines 117–135] is a ceiling on the *half-per-coordinate harmonic product certificate*: by Mertens \(\sum M_i\le H+O(1)\), AM–GM bounds \(\prod(M_i/2)\le((H+O(1))/(2j))^j\), and maximization in \(j>0\) gives log gain at most \((H+O(1))/(2e)\). It says nothing about the actual score of a better strategy.

## 7. Checked failure modes and verification boundary

* **Actual divisibility:** external primes, odd square factors, repeated coordinates, tag exponent, mismatched siblings, changed pivot, empty ancestor cell, a prior multiple, and upper-half equality all receive separate cases above. A tag multiple can protect a cell without scoring a target; this is not confused with a destructive divisor.
* **Chronology:** local replies can arrive long after the relevant local P action, but not twice without new local control. After abandonment of a virgin deep in an open subtree, a globally free turn elsewhere would break the pairing; the written rule routes back to that subtree. First S move and first reply after the root tag are separate; virtual work after terminality can add no new physical score.
* **Scaling:** the enlarged shell serves only the block-injection argument; capacity uses an original valid completion. The number of prephase cells is bounded from the whole pools, not the gap-admissible tuples. Uniform Mertens and PNT bounds are taken on tails before the \(j(n)\)-dependent recurrence/product.
* **Fresh local checks:** [7]'s rational optimization check returned \(25/364\), failure probability \(0.0630827028\), and gain \(0.1519415709\). The batch checks returned 7,358 cells, 4,830 legal adversarial moves and 398 exact induction checks, and the A4 sparse shadow check returned 79,046 actual-divisibility and 56,060 single-skinny checks on 2,458 later carriers with no violations. The unmodified scheduler script (`uv run --no-project --with sympy python -B a1-lower/check_tagged_end_to_end.py`) replayed 64 P-first and 28 S-first sampled schedules (including truncated shells; S-first tags 2,3,5,7), with 20 virtual captures in the P-first runs. It uses \(B=2\), a sampled S move pool, and raw child weights rather than the proof's frozen discounted guarantees; it is a legality smoke test, not a proof or a test of the positive asymptotic constant. The finite Lean statements in [6] do not prove the recursive strategy.
