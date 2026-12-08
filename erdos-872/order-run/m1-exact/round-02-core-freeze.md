# One boundary game for all outer prime cones

**Whole-prime-component sewing and a restricted true upper operator,
not a new full-board exponent.** Use the endpoint-capture game proved
in [`a508d66`](round-02-endpoint-bridge.md). We may now give *every*
site unit weight: the difference from the proved shell payoff is
bounded on every play by \(n/\log^2 n=o(L_i(n))\). Linearity also
allows us to study the subtotal from outer prime cones alone, with
weight zero elsewhere. Optimizing that subtotal is not automatically
an upper strategy for the sum of prime and nonprime subtotals.

Fix \(Y=\lfloor\sqrt n/\log^2 n\rfloor\), sufficiently large. Ignore
primes in \((\sqrt n,n/Y]\); **all** their multiples together have
size \(O(n\log\log n/\log n)\) by summing the prime-count upper bound
over \(O(\log\log n)\) dyadic intervals. This is negligible at all
the opening exponents under discussion. Each remaining prime
\(p>n/Y\) has its own fiber \(p[1,Q_p]\), \(Q_p=\lfloor n/p\rfloor\le Y\).
Any comparison to a vertex outside that fiber uses an outside *divisor*
of the cofactor and so lies in \([2,Y]\); two different fibers have
none. The other direction would force the multiple back into the same
fiber.

## Exact conditional continuation

Stop at **any** time at which all of \([2,Y]\) is assigned. Write
\(G_p\) for the actual remaining cofactor poset and \(v_{\rm bank}\)
for the already captured prime-fiber payoff. For either next player,
the conditional prime subtotal has value
\[
      v_{\rm bank}+\sum_{p>n/Y} m(G_p)+O(Y).                 \tag{1}
\]
Here \(m\) is the Milnor mean of the *weighted endpoint game*, with
weights 1 for the unweighted version; for the original shell use
\(1_{p k>n/\log^2n}\) on local cofactor \(k\). This is not an
independence hypothesis: the above arithmetic proves that the live
components are by now disjoint. Zero-weight exterior moves are neutral
components. All games are dicotic and nonzugzwang by the endpoint
theorem. The mean is additive, temperature of a sum is at most the
maximum temperature, and either score differs from the mean by at most
that temperature ([Duchêne et al., Theorems 20, 22 and Corollary
23](https://arxiv.org/abs/2206.06118)). Each component has only
\(Q_p\le Y\) total available weight and temperature at most \(Y\):
at tax \(Y\) its prospective P stop is \(\le0\) and its S stop
\(\ge Y\) since all cooled scores lie in the original payoff range.
Crucially the error in (1) is \(Y\), not one such error per fiber.
Applying the stopped game's minimax to (1) keeps this uniform error.

## A computable core-first policy class

Restrict S to resolving \([2,Y]\) before outside moves. She can take a
minimal live element there (also a global minimum). P may play anywhere.
At most \(Y+1\) P turns occur during the prefix; each can touch at most
one \(p>n/Y\) fiber. Replacing **all** altered fibers by their pristine
post-core versions and ignoring their already banked points costs
\(O(Y^2)=O(n/\log^4 n)\), even with the most malicious P choices.
Each other fiber now sees the **same** downset of cofactor labels:
\[
      B_p(D)=(\{1\}\cup D)\cap[1,Q_p],\qquad
      \Phi_n(D)=\sum_{p>n/Y}m(B_p(D)).
      \tag{2}
\]
Indeed a prefix S move deletes \(p k\) exactly when it divides \(k\).
All cofactors other than 1 were settled in the core. The unrestricted
exterior components have weight zero and cause no further coupling.

An exact finite macro game for this restricted prefix, up to the
preceding additive error, has state only the disjoint core \(D,U\).
S claims the core upset of any live \(y\le Y\). P chooses any
\(x\le n\) with no member of \(U\) dividing it, and claims its core
divisors. Use (2) at the terminal state. A previously P-claimed \(x\)
has no new live core divisor; redundant passes may be omitted. This
follows either by the monotone coupling or by noting that taking a
larger core downset is weakly preferable for any monotone terminal
payoff, and \(\Phi_n\) is monotone (downset restriction is an
initial unfavorable upset erasure in each local game). If a redundant
pass is requested while the core is unfinished, claiming a live core
label is available. Endpoint versus arbitrary one-sided moves gives
the same restriction: an arbitrary productive \(x\) extends to a live
global maximum and this may only improve its macro claim. Conversely
any live global maximum is an admissible macro carrier. The prefix
retains precisely the non-product legality constraint
\(\operatorname{lcm}(S)\notin\uparrow U\) and \(\operatorname{lcm}(S)\le n\)
for any proposed joint claim of slots \(S\).

The free prime-subtotal minimax is **at most** this restricted-S value
plus the stated strip and prefix errors. We have not proved that a
free S always wants to sweep the entire core first; early outside
interdiction is legitimate. Nor have we evaluated (2)
asymptotically. The gain is that one shared boundary ideal and one
honest continuation value upper-price **all** outer prime cones at
once, not just preselected separated paths.

## Root equality, and the first genuinely nonlinear depth

An intact \(B_p(D)\) has least element 1. S can take it for zero
P-score. At Hanner's local temperature \(m=\sigma\), the S stop
equals the tax \(m\). Hence
\[
    2m=\max_{x\ {\rm maximal}}\left(w(\downarrow x)
                      +R_m(B_p(D)\setminus\downarrow x)\right),
\]
where \(R_m\) is the cooled, S-to-move child score. It is at most the
child mean. In particular \(m\le\tfrac12\) the *total available
weight*, but **not** necessarily half the ordinary P-first minimax.

Price only the tags \(p r\) with primes \(r>\sqrt{Q_p}\). In one
fiber their cofactors are atoms and no carrier contains two of them.
After the bottom is vaccinated, either player can claim one remaining
weighted atom of choice per move, and neither can affect two: this is
the ordinary independent item draft. With weights \(w_r\ge0\) on the
surviving atoms and no weight on 1, the exact rooted mean is
\[
        m=\tfrac14\big(\sum w_r+\max w_r\big),
\]
zero when none survive. To verify, the draft of the other items freezes
at their sum divided by two once the tax reaches half their maximum.
The displayed proposed temperature is at least half the maximum over
all items. At that tax the upper and lower stops meet on taking the
largest item; before the meeting the S stop rises with slope one while
the P stop is nonincreasing, so this is the first meeting. Unweighted
inert moves cannot improve either side inside a nonzugzwang sum; direct
target choices are always available.

Thus this depth-two subtotal depends **only on the live prime
marginals** in \(D\), up to the explicit largest item term, which
also depends only on primes. In the core draft any product of
currently live primes fitting \(n\) is a legal P carrier. Any earlier
minimal S composite had *all* its constituent primes already in \(D\);
it cannot divide such a product, and an earlier S prime is not live.
One S turn can kill at most one live prime, and P can achieve any
affordable batch. Consequently the degree-two pure-prime prefix has
exactly the prime-knapsack draft for this monotone prime payoff;
spending off-target composite moves cannot improve it. An
exponent-changing use of carrier interdiction in this core-first
operator needs deeper tags and inherited **composite** availability,
not just different pricing of outer-prime and child-prime marginals.

`core_freeze.py` computes the Hanner temperatures exactly on a dyadic
integer grid. For a position of \(j\) live sites all breakpoints are
dyadic with denominator dividing \(2^j\): child stops are piecewise
linear with slopes \(0,\pm1\), and any new crossing divides a previous
dyadic difference by 1 or 2. The implementation asserts equality at
every freeze; the scale uses one extra bit. It then uses exact two-turn
core recursion, with or without the `lcm`-against-\(U\) test. At
\((n,Y)=(420,20)\) the depth-two P/S starting values are
\(105/4,37/2\), identical with relaxed carriers. Three lower \(Y\)
pairs also coincide, as predicted; at depth three equality in these
small opening examples does not imply equality statewise or at scale.
Indeed `--n 420 --y 20 --score grandchild --drill` (and the three
other scores) compares **the very same** 29,114 nonterminal legal-prefix
positions to their relaxed versions. Differences are positive in 0
depth-two, **524 depth-three**, 917 high-quotient and 925 full
prime-shell positions. Maxima are 0, 1/4, 5/4, and 15/8 respectively.
For the shell maximum, \(D=\{2,3,4,5,6,7,10,11,13,14,15\}\),
\(U=\{12,17\}\), P next. Every optimal relaxed P move is 144 or 288,
capturing \(8,9,16,18\) together; neither is legal since \(12\mid144\).
The value falls from \(727/8\) to 89. The depth-three maximum is
\(15/4\) versus \(7/2\) in a different state. `audit_core.py`
also checks (1) by directly solving small disjoint arithmetic boards,
not by assuming the sum value.
These are values of the **specified finite operator**, not \(L(420)\).
