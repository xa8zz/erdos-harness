# A tiny incoming prime creates a strong signed-gap gate

This answers the stationary prefix-supply question at the end of M2
`9b1b648`. It is not a physical bank or an integer-game sign.

Use an ergodic two-sided ideal equilibrium \(P\) at its crossing.
Write \(a_{ij}\) for the ordered atoms of head \(i\), \(r_i\) for
their number and \(u_i=1-\sum_j a_{ij}<1/2\). By M4 `256a382` the
relative entropy rate against the product of
\(\mu=M(c)^{-1}u^{-c}\prod_j da_j/a_j\) is finite and
\(\mathbb E(r+|\log u|)<\infty\). By the one-site moment in M3
`3c51c19` (or `round-10-mixed-angle.md`),
\(\mathbb E\log(3^ru)<0\). Choose \(0<\theta<1\) with
\(\mathbb E\log(3^r u^{1-\theta})<0\).

**Theorem.** At a typical cut the set of all finite past signed
sums in units of the current remaining capacity is locally finite.
No nonzero signed pattern gives 0, and no pattern gives \(1\) or
\(-1\). Therefore, after any positive-probability past requirement,
there is a positive-probability subevent and a deterministic open
interval of tiny prime residuals on which *every* nonzero signed
sum of the extended prefix exceeds any prescribed \(k\) in absolute
value, in the new residual units. This holds for all finite
truncations of the same past at once.

## 1. Future signed sums have thin neighborhoods, with tempered cost

Let \(U_{i,m}=\prod_{j=1}^m u_{i+j}\), \(U_{i,0}=1\),
\(N_{i,m}=3^{\sum_{j=1}^m r_{i+j}}\). The infinite future after
head \(i\), in its own units, has compact signed-sum set
\[
 T_i=\left\{\sum_{m\ge1} U_{i,m-1}\sum_j e_{mj}a_{i+m,j}
                :e_{mj}\in\{-1,0,1\}\right\}\subset[-1,1].
\]
The uniform tail is at most \(U_{i,m}\), so this set also contains
every truncated sum. Put
\[
 K_i=1+\sup_{m\ge1} N_{i,m}U_{i,m-1}^{1-\theta}.
\]
Almost surely \(K_i<\infty\) and \(\log K_i=o(|i|)\) as
\(i\to\pm\infty\). Indeed the log of each supremand is the sum of
\(r\log3+(1-\theta)\log u\) on its first \(m-1\) sites plus
\(r_{i+m}\log3\). The two-sided cumulative sum is
\(-d n+o(|n|)\) for some \(d>0\); \(r_n=o(|n|)\) by the finite
first moment. For every sufficiently small \(\epsilon>0\), the
log supremand is bounded by
\(-d(m-1)+O(\epsilon)(|i|+m)+O_\epsilon(1)\). Take the supremum
then let \(\epsilon\downarrow0\).

For \(0<t<1\) stop at the first \(m\) with \(U_{i,m}\le t\). The
\(t\)-neighborhood of \(T_i\) is covered by \(N_{i,m}\) intervals
of length \(4t\). Since \(U_{i,m-1}>t\),
\[
                   |(T_i)_t|\le4K_i t^\theta.                 \tag{1}
\]
Using the *previous* \(U\) in \(K_i\) avoids an unbounded last-step
undershoot.

## 2. Raw anti-concentration against a fixed outside

For a head \(h\) and a fixed future \(T=T_i\) define
\[
 d(h,T)=1\wedge
  \min_{e\in\{-1,0,1\}^{r}\setminus\{0\}}
       {\rm dist}\bigl((\sum_j e_j a_j)/u,\,-T\bigr).
\]
For any \(c<c'<1\), the raw mass of \(u<\eta\) is at most
\(M(c')\eta^{c'-c}\). On \(u\ge\eta\), fix a mixed sign vector,
choose two coordinates with unequal coefficients, and hold
\(u\) and the other \(r-2\) coordinates fixed. In the coordinates
\((u,a_j)\) for that pair the Jacobian has absolute value one. The
slope of \(\sum e_j a_j/u\) in \(a_j\) has magnitude at least
\(1/u\). The two denominator factors cost at most \(\eta^{-2}\)
since every root atom exceeds \(u\). The integral over the
remaining ordered coordinates is at most
\((\log(1/\eta))^{r-2}/(r-2)!\); the \(u\)-integral of \(u^{1-c}\)
is at most one. Thus the sum over at most \(3^r\) sign choices and
all \(r\ge2\) costs at most \(9\eta^{-5}|(T)_t|\). There is no
rank cutoff or \(r|\log u|\) integrability assumption here.

For a nonzero constant sign vector the test is at
\(\pm(1-u)/u\). For \(t<1\) it requires \(u\ge1/(2+t)>1/3\),
so \(r=1\); the raw density near \(u=1/2\) is bounded and the
mass is \(O(t)\). Normalize the estimates, take
\(\eta=t^{\theta/10}\) in (1), and decrease a fixed
\(\kappa>0\) if necessary to get
\[
              \mu\{d(h,T_i)<t\}\le C K_i t^\kappa.            \tag{2}
\]
All constants except \(K_i\) are deterministic.

## 3. Transfer through finite conditional entropy

Stationarity and the chain rule in reverse order give
\(\mathbb E D(P(dh_i\mid h_{i+1:\infty})\Vert\mu)<\infty\):
the expected finite-future conditional divergences increase and
their Cesàro averages are the block relative entropies per site.
For a fixed future, (2) gives
\[
  G_i=\left[-\log d(h_i,T_i)-\kappa^{-1}\log(CK_i)\right]_+,
       \qquad \int e^{\kappa G_i/2}\,d\mu\le2
\]
(enlarge \(C\) to at least one). Conditional entropy duality implies
\(\mathbb E_P G_i<\infty\). Stationarity and Borel–Cantelli yield
\(G_i=o(|i|)\) in both directions. Temperedness of \(K_i\) now gives
\[
        d_i=d(h_i,T_i)>0,\qquad -\log d_i=o(|i|).              \tag{3}
\]
No uniform conditional Gibbs density or independence was used.

At the cut just after site 0, a finite signed pattern with earliest
nonzero head \(i\le0\) has magnitude at least
\[
                    d_i/U_{i,-i}\ge d_i\,2^{-i}
\]
in cut-residual units: its later part is in \(T_i\). The bound
diverges as \(i\to-\infty\) by (3), proving local finiteness and
noncancellation. Each finite past block has law absolutely
continuous against the raw product. The event that its signed sum
equals plus or minus the final residual is a nontrivial polynomial
zero set (at zero coordinates its two sides are 0 and \(\pm1\));
the countable union is null.

Let \(D\) be the resulting past set, including 0. Local finiteness
and the last conclusion give a positive distance between
\(D\setminus\{0\}\) and \(\{-1,0,1\}\). Select a positive lower
quantile \(\gamma\le1/4\) inside the prescribed positive past
event. Appending a prime of residual \(0<v<\gamma/[2(k+1)]\)
changes the set to \((D+\{0,\pm(1-v)\})/v\). For old nonzero
terms its nonzero magnitudes are at least \((\gamma-v)/v>k\);
an old zero with the new prime has magnitude \((1-v)/v>k\).
M2's exterior edit support (`114b14e`) places this prime interval,
and any compatible bounded-rank positive raw mark after it, with
positive probability after the selected past. Ergodicity gives
positive density. This is a past-measurable gate, not a licence
to thin a physical template by a prospective suffix multiplier.

## 4. What survives a synchronized substitution

Suppose a window begins after a gate with clearance \(L R_{\rm in}\)
and a replacement has the same absolute exit residual \(R_{\rm out}\).
Require every nonzero internal signed pattern in the replacement
to exceed \(L R_{\rm out}\); M3 `6eb4468` constructs such a padded
window. Take \(L\ge1\). At any later tested cut of residual \(R\)
a signed pattern using the old prefix nontrivially exceeds
\[
 L R_{\rm in}-(R_{\rm in}-R)\ \ge\ L R.
\]
If it uses only the replacement and later tail, but the former
nontrivially, the same argument uses \(R_{\rm out}\). All remaining
patterns use only the unchanged suffix in its original absolute
units. Thus an already-strong later gate remains strong. This
argument iterates over finitely many disjoint exact-exit substitutions
without a loss of the clearance multiplier.

For any fixed positive bounded local reward for the above gate
and mark, recording only its finite-prefix strong filter does not
lose the stationary pressure gain: the actual finite prefix is a
subset of the infinite past tested by the event. Apply the usual
finite-word entropy inequality with the original stationary marginal;
the expected number of such interior marks is \(p(n-O(1))\).
This conditional corollary needs rewards whose *other* requirements
also hold on that positive event. Neither it nor angular invariance
has established the physical signed-stock transactions or the losses
for the rest of the synchronized stopped grammar.
