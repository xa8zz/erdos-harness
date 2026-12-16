# Erdős #872 — independent referee report on the two starters

**Verdict: VERIFIED for the theorem at `56a79a9`, including the rooted Hanner corollary and the transfer to the official move-count game.** No step requires \(L_P(n)\ge L_S(n)\), and the proof does not establish that inequality. `FINAL_REPORT.md:40` needs a scope correction: “global \(S=2\) optimality” is exact for the **unit-weight endpoint payoff**, not established for unrestricted move count. A forced first move of 2 is nevertheless exponent-optimal for official \(S\)-first play; the transfer proof below gives this precisely.

## Numbered sources

Paths are relative to `erdos-872/order-run`, at `cf8a8df60a271d836cdeb2d5b27dd78871b9a529`. The two main proof files match their introducing commits.

1. `m4-oracle/hour2/round-02-starter-bridge.md` (`56a79a9`): theorem 3–12; unit score and prime swap 14–44; odd shadow 46–76; tower estimate and starter comparison 78–106; rooted mean 108–125.
2. `m1-exact/round-02-endpoint-bridge.md` (`a508d66`): colored same-turn coupling and endpoint restriction 20–60; initiative 62–70; uniform unrestricted-payoff estimates 72–105; scope 107–115.
3. `../_forum_transcript.md:1–25`: saved public #872 problem text, shared primitive set, alternating play to saturation, no specified starter. `refs/mira_pr8872_872.lean:23–39,50–111,144–152`: local formal-conjectures source for primitiveness, legal moves, fuel/minimax, and its Prolonger-first convention. `a4-verify/lean/OrderAudit/BothStarts.lean:5–10`: Shortener-first on the same `gameValueAux`. The official definition and the local reference were also compared byte for byte; see [LOWER_AUDIT.md](LOWER_AUDIT.md).
4. `m4-oracle/hour2/means-and-freeze.md:12–20` and `m4-oracle/hour2/means.py:22–58,83–101`: Hanner’s first-contact recursion and its local implementation. The proof below derives the needed slope bound; no sum/additivity or mean-as-midpoint assumption is used. For identifying the standard mean with this recursion, [Hanner, *Mean play of sums of positional games*, §5, equations (5.3)–(5.7)](https://doi.org/10.2140/pjm.1959.9.81) is the referenced classical result.
5. `FINAL_REPORT.md:16–22,38–41`: exponent definition and the overbroad wording about the opener. The analogous statement in the actual proof [1, 38–44] is correctly qualified.
6. `m4-oracle/hour2/check_starter_bridge.py`, `m1-exact/endpoint_bridge.py`, and `audit-63/check_posets.py`: finite checks, not assumptions of the proof. `a3-empirical/exact.cpp:297–312,345–359`: optional additional local check on literal length.
7. Standard analytic facts used: the prime number theorem gives \(\pi(n)-\pi(n/2)\sim n/(2\log n)\); Mertens’ product bound gives \(\prod_{p\le K}(1-1/p)^{-1}=O(\log(2K))\) for \(K\ge2\). No sieve, conjectural analytic input, numerical pressure bound, or other Wave 2 theorem is needed.

## 1. The exact original history tree, and what the coloring changes

Fix integer \(n\ge2\), either starter \(i\in\{P,S\}\), and write \(X=[2,n]\cap\mathbb Z\) with divisibility order. An official history chooses successively distinct vertices incomparable with **every** previously chosen vertex; both players add to one shared set. Given a legal prefix \(A\), the official legal moves are exactly
\[
X\setminus\bigcup_{a\in A}(\downarrow a\cup\uparrow a).
\]
The previously selected vertices are included in the union. Thus marking unavailable vertices eagerly yields the same legal histories and stopping time as keeping them in the pool and filtering for primitiveness. By one move per selected vertex, terminal length is \(|A|\). The formal recursion’s initial fuel \(|X|\) cannot truncate a continuation: after \(k\) moves exactly \(k\) pool vertices and \(k\) fuel units have been consumed. Its `true`/`false` values at the empty prefix are \(L_P(n)\)/\(L_S(n)\) respectively. Neither vertex 1, a pass, nor separate player-owned primitive sets enter this model.

Now put disjoint colors \(D,U\) on the removed vertices. On any unrestricted legal choice \(x\), assign strict divisors down and strict multiples up, assigning \(x\) down for P and up for S:
\[
P:(D,U)\mapsto(D\cup\downarrow x,U\cup\uparrow^{\circ}x),\qquad
S:(D,U)\mapsto(D\cup\downarrow^{\circ}x,U\cup\uparrow x).
\]
Here arrows are in the ambient poset and \({}^\circ\) omits equality. From a disjoint downset/upset pair and a live \(x\), no element of \(\downarrow x\) can already be up (\(x\) would be up), and dually no element of \(\uparrow x\) can already be down. Within the new assignments the two arrows are disjoint. Hence disjointness and the downset/upset invariants persist. The **union**, not the individual colors, gives exactly the official unavailable vertices. Changing the payoff to \(w(D)\) on this unrestricted tree changes no possible history but can change optimal play.

## 2. Endpoint normal form and initiative are exact for the colored score

On **any finite poset**, fix **any nonnegative weight function** \(w\), write \(V_i(D,U)\) for the unrestricted colored value including the existing bank, and allow every disjoint downset/upset state (even if not reached from an empty history).

**Same-turn monotonicity.** For all pairs with \(D_0\subseteq D_1,\ U_1\subseteq U_0\), and each common mover \(i\), \(V_i(D_0,U_0)\le V_i(D_1,U_1)\). To prove this, have real P at state 1 simulate an optimal virtual P at state 0, with an arbitrary real S. Couple one turn at a time until either side empties. On P's turn, play the virtual choice on both boards when possible; otherwise it is already in \(D_1\) (it cannot be in \(U_1\subseteq U_0\)). Then its entire ideal is paid in state 1; taking any live real maximum increases only \(D_1\). On an S turn, replay real S's choice in state 0 if possible; otherwise it is already in \(U_0\) (it cannot be in \(D_0\subseteq D_1\)). Its filter is already lost there; taking any live virtual minimum increases only \(U_0\). For a live maximum, every strict successor is up, not down; a live minimum has all strict predecessors down, not up. In particular the substitute moves do not cause an unwanted color increase. Both inclusions persist. If state 0 terminates first, its score is already contained in the real bank, which never shrinks. If state 1 terminates first, \(D_1=X\setminus U_1\) and every **eventual** virtual down vertex avoids the current \(U_0\supseteq U_1\). Complete the unfinished game legally, continuing optimal virtual P if still needed. Nonnegative weights now give a real guarantee against every real S, proving the comparison. There is no change of move order or implicit pass when both games still have moves.

**Dominance.** For any live P option \(x\), choose a live maximal \(z\ge x\); its post-move \(D\) contains the one from \(x\), while its post-move \(U\) is contained in the one from \(x\). Apply the comparison at the common next mover S. Dually a live minimal \(a\le x\) is at least as good for S as \(x\) is. Thus in the unrestricted colored recursion the max/min always has an endpoint optimizer. Induction on the residual size now removes all nonendpoint moves from both menus at every node, preserving the finite value. P's live maxima only enlarge \(D\); S's live minima only enlarge \(U\). This is exactly the endpoint game \(E_i(X;w)\).

**Downsets and initiative.** If \(A\subseteq X\) is a downset, the endpoint game on \(A\) is the game on \(X\) started with \(D=\varnothing,U=X\setminus A\); legal live extrema and the weights agree there. Same-turn comparison gives \(E_i(A;w|_A)\le E_i(X;w)\). At any nonterminal colored state a P maximum enlarges \(D\), never \(U\), so the next S-turn value is at least the value of starting S at the original state. Consequently \(V_P\ge V_S\) for the **colored scoring game**, including endpoint values, not for move count by this argument.

## 3. Uniform, both-direction comparison with official length

Take natural logs and \(n\) sufficiently large; set \(K=(\log n)^2\) and \(T=\{x\in X:x>n/K\}\). In this section \(E_i^T=E_i(X;{\bf1}_T)\) and \(E_i=E_i(X;1)\).

Fix **any complete play on the unrestricted tree**, with chosen set \(A\), \(\ell=|A|\) and \(v=|D\cap T|\). Both of the following bounds are uniform over complete histories and over the starter.

* All P moves in \(T\) score by the equality rule; there are at most \(n/K\) low vertices, and the number of P moves is at least \((\ell-1)/2\). Thus \(\ell\le2v+2n/K+1\). Every prime \(p\in(n/2,n]\) is isolated in \(X\) and must eventually be selected, regardless of either player's actions. Therefore \(\ell\ge c n/\log n\) for a fixed \(c>0\) and all sufficiently large \(n\). So \((2n/K+1)/\ell=o(1)\) uniformly, giving \(\ell\le (2+o(1))v\); in particular \(v\gg n/\log n\).
* Any scored \(y\in T\) divides a chosen \(x\in A\); the integer cofactor satisfies \(1\le x/y\le K\). Allow cofactor 1 although it is not a move. With \(d_K(x)=\#\{d\mid x:d\le K\}\), this gives \(v\le\sum_{x\in A}d_K(x)\). For every **fixed** integer \(r\ge1\),
  \[
  \begin{aligned}
  \frac1n\sum_{x\le n}d_K(x)^r
     &\le \sum_{d_1,\dots,d_r\le K}\frac1{\operatorname{lcm}(d_1,\dots,d_r)}\\
     &\le \prod_{p\le K}\left(1+\sum_{j\ge1}\frac{(j+1)^r-j^r}{p^j}\right)
      \ll_r (\log(2K))^{2^r-1}.
  \end{aligned}
  \]
  The first inequality counts multiples of the lcm using \(\lfloor n/m\rfloor/n\le1/m\). The second drops the size restriction on each \(d_j\) while retaining the prime support \(p\le K\); the numerator counts tuples of prime exponents whose maximum is \(j\). The local factor is \(1+(2^r-1)/p+O_r(p^{-2})\) uniformly (bound the tail using \(p\ge2\)); dividing by \((1-1/p)^{-(2^r-1)}\) leaves factors \(1+O_r(p^{-2})\) with bounded product. This gives the last bound by [7]. Hölder yields
  \[
  \frac{v}{\ell}\ll_r \left(\frac n\ell\right)^{1/r}(\log(2K))^{(2^r-1)/r}
  \ll_r (\log n)^{1/r}(\log\log n)^{(2^r-1)/r}.
  \]
  For any \(\eta>0\) fix \(r\) with \(1/r<\eta/2\) **before** letting \(n\to\infty\). For this fixed \(r\), the constant and the \(\log\log n\) power are bounded by \((\log n)^{\eta/2}\) eventually. Thus for every \(\eta>0\) there is \(N(\eta)\) such that \(v\le(\log n)^\eta\ell\) for **all** \(n\ge N(\eta)\) and **every** terminal history for **either** starter.

Minimax is monotone in pointwise terminal payoffs on the **same** tree, and multiplication by a positive constant and addition of a play-independent constant commute with it. Hence \(L_i\le(2+o(1))E_i^T\) and \(E_i^T\le(\log n)^\eta L_i\) eventually for each \(\eta>0\), using §2 only to identify the unrestricted colored value with \(E_i^T\). Comparing the two endpoint payoffs next, \(0\le |D|-|D\cap T|\le n/K\) on every play. Since \(E_i^T\gg n/\log n\), this gives \(E_i^T\le E_i\le(1+o(1))E_i^T\). In particular
\[
\lim_{n\to\infty}\frac{|\log E_i-\log L_i|}{\log\log n}=0
\quad(i=P,S).
\]
Equivalently for each \(\eta>0\), for all sufficiently large integers \(n\) and both starters, \(L_i/3\le E_i\le(\log n)^\eta L_i\) (use \(\eta/2\) first to absorb the unit-weight conversion). There is no comparison of different trees by pathwise inequalities and no need to identify optimal length moves with optimal colored moves.

## 4. Prime swap, odd shadow, and tower estimate

**Exact first Shortener option, unit endpoints.** For any \(n\ge2\), minima of \(X\) are primes; choosing \(p\) leaves \(A_p=\{x\in X:p\nmid x\}\), no P bank, P to move. For each pair of primes \(p<q\le n\), a point in \(A_p\) has a unique form \(q^k a\), with \((a,pq)=1\). Map it to \(p^k a\). The image lies in \(A_q\), is at most the original integer and is never 1. This is an order isomorphism onto the image, by prime-exponent coordinates. A nonunit divisor \(p^j b\mid p^k a\) lifts to \(q^j b\mid q^k a\), which is in \(A_p\) and below the size cutoff. The image is therefore a **downset** in \(A_q\), not just an embedded induced poset, and its unit weights match. By §2, \(E_P(A_p)\le E_P(A_q)\). Minimizing over \(p\) gives the exact formula \(E_S(X;1)=E_P(O;1)\), \(O=X\cap(2\mathbb Z+1)\), with \(p=2\) optimal, possibly tied.

**Exact odd-score retraction.** For every \(n\ge2\), either mover, and any nonnegative weights on \(O\) extended by zero elsewhere, \(E_i(X;w)=E_i(O;w|_O)\). The lower bound is downset monotonicity. For the other direction fix an optimal virtual S strategy on \(O\) and an arbitrary real P strategy on \(X\). Use the **same starter**, coupling until either board is empty and maintaining \(D_{\rm real}\cap O\subseteq D_{\rm virtual}\) and \(U_{\rm virtual}\subseteq U_{\rm real}\cap O\), initially trivial.

* For each real P maximum \(y\), let \(u=y/2^{v_2(y)}\). If \(u>1\) were virtually up then \(u\) would be really up and so would its multiple \(y\), contradictory. If \(u>1\) is virtually live, select a virtual maximum above it; its downset contains every live odd divisor of \(y\). If \(u\) is virtually down, those divisors are already virtually down; if \(u=1\), there is no odd divisor in the board. In either of the last two cases select any virtual maximum. Both ups stay unchanged.
* For each virtual S choice \(x\in O\), \(x\) cannot already be really down (it would be virtually down). If really live, take a live real minimum below \(x\); then every odd multiple of \(x\) is really up after the choice. If \(x\) is really up, all its multiples are already really up and any real minimum will do. Both downs stay unchanged.

Each fallback is legal while both boards are nonempty. If the real game ends first, its odd bank is a subset of the current virtual bank; finish in the virtual game against any virtual P continuation and the chosen optimal virtual S. If the virtual game ends first, its D/U colors partition \(O\); all odd vertices that ever reach real D avoid the already-real-up virtual U, so lie in the terminal virtual D. Arbitrary remaining real S choices then suffice. Thus the real S strategy caps the weighted score at the virtual minimax against **all** real P strategies. This also handles \(n=2\), when the virtual game starts empty; 1 is solely a value of the projection, not a virtual move.

**Uniform dyadic downset charge.** Put \(H=\log\log n\), \(B=\lfloor n/(\log n)^3\rfloor\); take \(n\) large enough that \(B\ge1\) and \(B\ge n/(2(\log n)^3)\). For **every downset** \(D\subseteq X\), if \(D\) touches the tower with odd part \(u>B\), then \(u>1\) and \(u\in D\cap O\). Since \(u\ge B+1>n/(\log n)^3\), this tower has at most \(1+3H/\log2\) points. The total size of all exceptional towers, even counting 1 and all bases \(1\le u\le B\) rather than only odd ones, is at most
\[
\sum_{u=1}^{B}\left(1+\frac{\log(n/u)}{\log2}\right)
\le B\left(1+\frac{\log(n/B)+1}{\log2}\right)
=O\left(\frac{nH}{(\log n)^3}\right)=o(n/\log n).
\]
Here \(\log(B!)\ge B\log B-B\) by integration and \(\log(n/B)\le3H+\log2\). In particular pure powers of two are counted in the error. Therefore there is a play-independent \(R_n=o(n/\log n)\) such that \(|D|\le(1+3H/\log2)|D\cap O|+R_n\) for every \(D\). The two payoffs are on the **same \(X\) endpoint tree**. By pointwise minimax and then the odd-score identity,
\[
E_P(X;1)\le(1+3H/\log2)E_P(O;1)+R_n.
\]
The odd endpoint board still contains every prime of \((n/2,n]\) for \(n\ge4\); they are isolated mandatory moves. P himself takes at least \((\ell-1)/2\) vertices over \(\ell\) endpoint moves and receives at least one unit for each, so \(E_P(O;1)\gg n/\log n\). There is no assumption that half the isolated primes individually go to P.

Combining prime swap, the tower bound, and **colored** initiative yields, for some fixed \(C\) and all sufficiently large \(n\),
\[
1\le E_P(X;1)/E_S(X;1)\le C\log\log n.
\]
This ratio statement is not meant at \(n=2\), where \(E_S(X;1)=0\). Taking logarithms gives \(|\log E_P-\log E_S|\le \log(C\log\log n)=o(\log\log n)\). The two transfer errors from §3 are also \(o(\log\log n)\) in **absolute value**, so the triangle inequality proves
\[
\lim_{n\to\infty}\frac{|\log L_P(n)-\log L_S(n)|}{\log\log n}=0.
\]
In explicit ratio form: for every \(\eta>0\) there is \(N\) such that for all \(n\ge N\),
\((\log n)^{-\eta}\le L_P(n)/L_S(n)\le(\log n)^\eta\).
This does not require a sign for the length ratio. For \(\alpha_i(n)=\log(n/L_i(n))/\log\log n\), \(|\alpha_P-\alpha_S|\to0\) gives equality of liminf **between starters** and equality of limsup **between starters**, not equality of liminf with limsup. In particular either starter’s limiting exponent exists if and only if the other’s does, and then they agree. Neither a numerical exponent, a constant-factor length comparison, nor a resolution of the original linear-length questions follows from this equality alone.

## 5. What can transfer about the opener; exact order guardrails

Let \(L_{S,2}(n)\) be the official minimax count with S required to open 2 and both players thereafter unrestricted. Restricting S gives \(L_S(n)\le L_{S,2}(n)\). The pathwise lower comparison of \(v\) against \(\ell\) in §3 still holds on this forced-root subtree (including that first S turn). Its threshold-colored value is exactly \(E_P(O;{\bf1}_T|_O)\): the first move is 2, creates no D, and removes its filter; use the finite colored theorem for the continuation. Hence
\[
L_{S,2}(n)\le(2+o(1))E_P(O;{\bf1}_T|_O)
\le(2+o(1))E_S(X;1).
\]
By §3 this proves \(1\le L_{S,2}(n)/L_S(n)\le(\log n)^\eta\) eventually for every \(\eta>0\), absorbing the constant using \(\eta/2\). Thus “S can open 2 without losing a logarithmic exponent” is valid for the original payoff; “2 is always a finite length minimizer” is not a consequence. Exact replacement for [5, line 40]: “Both starters have exponent-equivalent official lengths; opening 2 is optimal in the unit-weight endpoint game and incurs no exponent loss in the official length game.”

Concrete failures of tempting extensions:

* **Raw nonnegative initiative is false for comparable-deletion games even on an induced divisibility poset.** On \(\{2,3,5,6,10,15\}\) the comparability graph is the six-cycle. After any first move its live graph is a three-vertex path. P to move there chooses an end and gets two moves; S to move chooses the middle and gets one. Thus the six-cycle has \((L_P,L_S)=(2,3)\). This is a subboard counterexample to the generic inference, **not** a counterexample to \(L_P(n)\ge L_S(n)\) on a full interval.
* **Raw endpoint restriction is not justified.** On \(\{2,3,5,30\}\), playing the top 30 ends the game in one move; playing any leaf first leaves two isolated leaves and produces three moves. The unrestricted P opener is a leaf, the unrestricted S opener is 30; the endpoint restriction gives the opposite menus. In particular downset length monotonicity fails for S: the downset \(\{2,3,5\}\) has length 3, the whole star has \(L_S=1\). On the **full official interval** \(X_{65}\), the repository’s exact opening solver also reproduces an unrestricted \(L_P=26\) and unique optimal opener 30, not maximal because \(30\mid60\); even simply requiring the first move to be maximal can lower the literal value.
* **Unit weight in prime swap is essential.** On \(X_3=\{2,3\}\), weights \(w(2)=0,w(3)=1\), S must open 3 for score 0; opening 2 gives P score 1. This does not conflict with the odd-score retraction, which is a different statement.

## 6. Rooted Hanner corollary

Here only, adjoin vertex \(1\), with unit weight, making \(G=[1,n]\cap\mathbb Z\). Its S opener is uniquely 1 and leaves the empty game with score 0. For \(n\ge2\), every P maximum \(z\) is also an \(X\) maximum and takes exactly one extra point for 1, after which the residual live board is identical. Put \(A=1+E_P(X;1)\), the \(G\) P-start score.

For completeness, in the Hanner recursion the terminal residual score is constant under cooling. At tax \(t\ge0\), each left scaffold arm is its P move's bank plus the child's right stop minus \(t\); each right arm is the child's left stop plus \(t\) (an S endpoint move has no new P bank). Take max on the left, min on the right, and freeze both at their first contact at temperature \(\sigma\) and ordinate \(m\). Inductively the left curve is nonincreasing and 1-Lipschitz; the right curve nondecreasing and 1-Lipschitz. Indeed the child slope bounds give these properties for each opposite child's stop shifted by \(\mp t\); max/min preserve the properties and freezing preserves them too. The zero-tax values are the two ordinary endpoint starts by induction, with left \(\ge\) right by §2; the functions eventually meet because all child stops are eventually constant. At \(G\), the untruncated right scaffold is \(t\) exactly (the 1 move); hence \(m(G)=\sigma\). The left starts at \(A\) and falls by at most \(\sigma\) and by no less than zero before first contact. Consequently
\[
m(G)\le A\le m(G)+\sigma=2m(G).
\]
Since \(E_P(X;1)\gg n/\log n\), \(\log m(G)-\log E_P(X;1)=O(1)\), which is enough for both official lower and upper saving exponents. The argument does not identify \(m(G)\) with \(A/2\) or a zero-tax payoff.

## 7. Checks performed

* Independent exact Python comparator-deletion DP in `audit-63/check_posets.py`: 407 posets on fixed natural linear extensions through five vertices; 55,740 endpoint state/mover comparisons, 1,068,540 ordered-state/mover comparisons, and colored nonnegative initiative on the enumerated states. Enumerated admissible downset/upset states, not only from reachable starts. For all 26 full intervals \(2\le n\le27\), checked 152 initial prime options and 558 odd-projection state-of-start / weight / mover comparisons, with binary patterns and nonconstant integer weights. No literal order reversal or suboptimal opening 2 found **on those full intervals**; the script verifies the six-cycle reversal and the \(X_3\) weighted exception separately. Also checked 1,898 all-prime-pair image/divisor-closure cases, 186,384 large odd towers, and 96 exact rational cofactor-moment inequalities.
* The supplied `check_starter_bridge.py` returned 203 initial prime rows, 188 weighted odd-shadow comparisons, 3,976 adjacent-prime downset image cases, and 55,511 tower checks. The supplied endpoint checker returned 60,456 arithmetic and 16,841 random-poset live states, and replayed the recorded histories. Both exited 0 with bytecode writes disabled.
* `means.py 20` ran successfully with exact rational arithmetic and returned temperature equal to mean at all 20 rooted prefixes. For instance at \(n=3\) it gives \((A, E_S(G), \sigma,m)=(2,0,5/4,5/4)\), which also illustrates that the Hanner mean is not the midpoint of the two starts.
* Built `a3-empirical/exact.cpp` and reran `65 65 19 1 open`: P `26,24,30` (value, best upper-half opener value, optimal openers), S `20,26,2 3`. The 30 witness checks the finite endpoint/length distinction on the official board; no numerical solver is needed for the exponent proof.
