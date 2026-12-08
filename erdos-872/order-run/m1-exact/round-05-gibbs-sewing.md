# Simultaneous two-end and affine-line control under the certified iid witness

Take the finite-parameter physical-scale hybrid of
[the packet socket](round-05-physical-socket.md).
This lemma applies to the audited triangular form of the two end
debits, or to that form with any **fixed** multiplicative constants.
It is not a substitute for deriving those debit bounds from play.

Write \(t=3/8,\ U=99/200,\ \nu(du)=t u^{t-1}du/U^t\).
The original step measure is \(u^{-5/8}du/(1-u)\), and its
Radon–Nikodym derivative over \(\nu\) is \(M/(1-u)\), \(M=U^t/t\).
On a two-sided iid history let \(g_i^\infty\) be the triangular
product of the scored near coupons times the single far dyadic
survivor factor at pivot \(i\) with *all* predecessors. It is
bounded away from zero by a constant \(g_0>0\), since
\(\sum_l2^{l-1}U^l/(1-U)<\infty\) and the far sum is uniformly
less than \(1/2\). Its finite, fresh-boundary version \(g_i\)
is at least \(g_i^\infty\): the price of an extant mask after
classification by first omission involves only the intervening
digits, and adding past omissions adds only unfavorable coupons
or far holes.

By stationarity and summability, grouping all single-pivot coupons
by first omission or by last pivot gives the same expected log
price. The [directed hybrid sign](hybrid_pivot_sign.py) therefore
proves the strict positive mean
\[
 \mathbb E\,\log\!\left[\frac{M\,g_i^\infty}{2(1-u_i)}\right]>0.
\]
It also proves \(\mathbb E[-\log g_i^\infty]<.233\). Since
\(\mathbb E\log(2u_i)=\log(2U)-1/t<-8/3\), the stationary
multipliers \(a_i=2u_i/g_i^\infty\) have mean log \(<-2\).
Independence of the \(a_i\)'s is neither true nor needed: they
are bounded-log-above stationary ergodic functions of the iid
history with integrable logarithms.

Set \(R_h=\prod_{i=1}^h u_i,\ x_h=R_{h-1}(1-u_h)\). For an
arbitrarily large fixed length \(n\), with probability \(\ge.8\)
for all sufficiently large \(n\), jointly:

1. the finite block likelihood over \(\nu^n\), including all
   mandatory halves, is at least \(\exp(\epsilon n)\), and
   \(\prod_{h=1}^n 2u_h/g_h\le\exp(-\epsilon n)\) for some fixed
   \(\epsilon>0\);
2. \(R_n\) lies in \([e^{-b n},e^{-a n}]\) for two fixed
   \(0<a<b\);
3. both
   \[
   S_n=\sum_{h=1}^n\frac{2(1-u_h)}{g_h}
                         \prod_{v<h}\frac{2u_v}{g_v},\qquad
   T_n=\sum_{h=1}^n\frac{u_h}{(1-u_h)g_h}
                         \prod_{v>h}\frac{2u_v}{g_v}
   \]
   are at most a fixed \(H\), independently of \(n\);
4. \(\sum_{h\ge1}2^h\sqrt{R_{h-1}}\le H\), independently of \(n\).

For 1–2 use the ergodic theorem and finite-boundary monotonicity.
For 3, the stationary infinite forward series for \(S_n\) is
finite a.s. by negative log drift and the bounded prefactor;
the infinite series from the past ending at time \(n\) dominates
\(T_n\) and has a time-independent a.s.-finite distribution by
the same ergodic theorem for the reverse shift. Choose large
quantiles, not pointwise bounds on \(a_i\). For 4 the expectation
is \(2/(1-2\mathbb E\sqrt u)<5.1\); use Markov and enlarge \(H\).
For a purely finite good event only the first \(n+1\) terms in 4
are needed. All estimates survive projection from the two-sided
history to the \(n\) digits by the same finite-boundary monotonicity.

Partition the range of \(R_n\) into \(O(n)\) factor-two slabs.
One slab \([r,2r]\) contains good paths of \(\nu^n\)-probability
\(\gg1/n\). Append a digit \(v\in[\beta,2\beta]\), with fixed
\(\beta>0\) as small as required below. Its probability is a
positive constant, and its finite likelihood factor is bounded
below by \(Mg_0/2\). Every old high exceeds
\((1/U-1)R_n>r\); the new high is at least \((1-2\beta)r\).
Taking \(\tau=r/3\) gives all highs \(>2\tau\) and a remaining
lower sum at most \(4\beta r\le\tau/R_{\rm sep}\) by choosing
\(\beta\le1/(12R_{\rm sep})\). The common separator \(R_{\rm sep}\)
can be chosen after \(H\) to cover all affine-sector losses from 4.
The appended line-cap term is controlled by \(2^{n+1}\sqrt{R_n}\),
already included in 4.

For the two-end recurrence with entry ratio \(z\), the mixed tax
is bounded by a fixed constant times \(zT_{n+1}\), while the
exit ratio is bounded by
\[
  \frac{z\,\prod_{h\le n+1}(2u_h/g_h)+S_{n+1}}{1-\mathrm{tax}}
\]
up to the fixed constants in the respective ledger. But
\[
 T_{n+1}\le (2\beta/g_0)\big[(1-2\beta)^{-1}+2H\big],\qquad
 S_{n+1}\le H+2e^{-\epsilon n}/g_0 .
\]
Choose \(Z\) a sufficiently large fixed multiple of \(H+1\),
then \(\beta\) so the mixed tax is below \(1/4\) for every
\(z\le Z\), then \(n\) so the exit ratio is again \(\le Z\).
If a ledger carries extra fixed multipliers, absorb them in this
order. Thus the block has restartable positive mass with integrated
tilted surplus \(\gg e^{\epsilon n}/n\), enough for all fixed
boundary costs. Once the slab is fixed, every original digit
also exceeds \(r\), giving the required fixed positive compact
range. All necessary tests here concern finite block parameters;
one can discard jump hypersurfaces and shrink to positive-volume
interior parameter boxes before the usual prime-bin transfer.
