# Two-ended reserves in a positive record-length suffix

This is a fact about the integrated ideal portfolio, not yet a
closed physical word grammar. Use the after-half convention at the
ideal crossing \(c=c_*\), and \(Z_n^0\) for its ordinary partition.
Then \(Z_n^0\ge1\) and for each \(\epsilon_0>0\),
\(Z_n^0\le C_{\epsilon_0}e^{\epsilon_0 n}\), by submultiplicativity
and the critical growth rate one.

Let a positive reward be at most \(\epsilon\) in log per head and
use remaining-length indices for its deterministic schedule.
Suppose deleting a prefix and starting the suffix fresh cannot
decrease that suffix's rewards, apart from bounded-window rewards
straddling the cut. The following useful nonlocal example meets
this requirement. Keep an upper state for the backward guard sum:
\[
   B_0=8,\qquad B_{i+1}=\max(8,\;2^{r_i}-1+2^{r_i}u_iB_i).
\]
Require \(B_i\le K\) before the special small prime preceding a
marked opportunity. The recursion is monotone and 8 is its
smallest state. At the chosen incoming tiny prime it becomes
exactly 8. In the standardized \(d\mid E\mid p\) window the
middle head may produce \(O(2^r)\), whereas the pin head has
residual \(O(2^{-Kr})\) in its own units (\(K\) here can be any
fixed exponent greater than one); after the pin the state is
again **exactly 8**. Ordinary cheap prime translates preserve it.
Thus a marked window has no residual start-state penalty on an
attached suffix. On a stationary history with negative mean
\(\log(2^r u)\) the pullback state is finite a.s.: expanding the
affine part and positive floor bounds it by the usual converging
backward product-sum, with integrable logarithm of the single-site
addend. The [exterior edit argument](conditional-edit-support.md)
permits the mark after a positive-probability bounded preceding
state. The reward window otherwise has fixed length; a cut can
lose at most that many start rewards. No uniform conditional law
of arbitrary *physical* old lows is asserted.

For \(Z_n\) the resulting positive partition,
\(Z_n^0\le Z_n\le e^{\epsilon n}Z_n^0\).
At an \(e^{\delta n}Z_n\) running record, \(Z_{n-j}/Z_n\le
e^{\delta j}\). Records have positive lower density since
one-step log growth is bounded by the raw one-root mass plus
a bounded start-window reward. One may greedily retain records
separated by any prescribed fixed number of indices, still at
positive lower density. Whether to offer a reward at window entry
can use earlier-computed shorter-horizon records, so this
observation need not presuppose the enhanced pressure sign.

**Clock-phase hypothesis for the two-ended statement below.** Use the
ordinary translation-invariant portfolio, or an enhancement for which
the inherited reward schedules on both complementary intervals are
uniformly comparable to the indicated fresh partitions. A
translation-invariant finite-window rule with the monotone starting
state has only its bounded boundary effects. For an arbitrary schedule
based on *remaining* length, deleting a prefix indeed preserves the
suffix indices; deleting a suffix, however, **shifts every earlier
index**. One cannot insert \(Z_{n-j}\) for the long prefix in the
right-end estimate without an additional phase-uniform comparison
or separate compatible record argument. The monotone state alone
does not address a shifted nonstationary schedule.

Write \(b_i=2^{r_i}u_i/g_i^\star\), grouping all *ordinary*
exterior coupons by the head of their minimum atom; \(J_i=3^{r_i}u_i\),
\(\lambda=2/5\). For either the initial or the final \(j\) heads,
\[
  \mathbb E_n\!\left[\prod_{i\ {\rm in\ segment}} b_i^\lambda\right]
       \le C_{\rm cut}(I_b e^{\epsilon+\delta})^j,
 \qquad
  \mathbb E_n\!\left[\prod_{i\ {\rm in\ segment}} J_i^\lambda\right]
       \le C_{\rm cut}(I_J e^{\epsilon+\delta})^j ,
\]
where \(I_b=1.760568300536/2,\ I_J=1.935384351341/2\) are M3's
two all-rank bounds. Indeed dividing out the \(\lambda\)-power
of the chosen \(g_i^\star\)'s leaves every cross coupon at
power \(1-\lambda\) or 1 and retains the segment's own proper
mask prices at power at least \(1-\lambda\). In the complementary
segment its internal ordinary coupons remain intact. The \(J_i\)
case removes no coupons. The complement contributes \(Z_{n-j}\)
and the \(j\) measured heads cost at most \(e^{\epsilon j}\)
in rewards. A bounded number of boundary rewards gives
\(C_{\rm cut}\), independent of \(n,j\); restarting the monotone
state at 8 is conservative for this upper.

Even the potentially singular \(1/t_i\) in the mixed end sum is
manageable, \(t_i=\min a_{i,k}>u_i\). Let the site be distance
\(j-1\) from the nearer end under test. Split immediately on
either side, dropping cross costs and keeping both full
complementary partitions. For fixed \(\theta>0\) with
\(c+\theta<1\),
\[
 \mathbb P_n(u_i<e^{-\alpha j})
 \le C\, {Z_{j-1} Z_{n-j}\over Z_n}\,
               M(c+\theta)e^{-\theta\alpha j}
 \le C' e^{(\epsilon+\epsilon_0+\delta-\theta\alpha)j}.
\]
Select small \(\alpha>0\) compared with the fractional-drift
margin, then \(\epsilon,\epsilon_0,\delta\) much smaller than
\(\theta\alpha\). On the complementary event both \(1/t_i\)
and \(1/u_i\) are at most \(e^{\alpha j}\). With
\(H_i=\sum_\ell 2^\ell a_{i,\ell}\le 2^{r_i}\), the actual
forward end summand is at most
\(u_i^{-1}\prod_{k\le i}b_k\), the backward summand at most
\(t_i^{-1}\prod_{k\ge i}b_k\). The fractional bounds and Markov
give exponentially small probabilities that a term fails a
fixed exponential decay past distance \(j\). Sum over \(j\);
for the finitely many short distances choose a sufficiently
large front constant. A fixed positive fraction of the whole
record-length positive portfolio therefore has **both** end sums
bounded and both directional partial products exponentially
contracting up to a fixed prefactor, uniformly in the record
length. The same construction controls \(J\), and hence the
ordinary far-mask forward/backward sums.

What this buys is a candidate *fresh* suffix bank of comparable
positive mass after a standardized mark; it does not prove that
substituting this bank in a pre-existing word preserves one
common exact output-shrink slab or the physical cash/guard
requirements across repeated grafts. In particular a cap
depending arbitrarily on an unobserved future cannot determine a
response to the currently shared scored slot.
