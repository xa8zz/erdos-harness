# Arithmetic realization of the growing window, not a route through the wall

`growing-window.md` is not confined to a measure-zero collection of
generic cost vectors. Here is an actual central family with the stated
microscopic bins. It illustrates the quantifiers, **not** a better
numerical lower bound than the audited two-thirds construction.

Fix \(0<\epsilon<1/2\). Take \(d=\lfloor\eta H\rfloor\) consecutive
pure prime choices with \(u_i\in[\epsilon,1/2]\), then a final prime
in \((N/(2m),N/m]\), where \(m\) is the prefix product. The final
prime and the earlier canonical roots are in decreasing order apart
from boundary coincidences, which may be discarded; a fixed-ratio
interior clipping below \(1/2\) is also available. A given target
has its unique sorted prime decomposition. Put each prime in a full
fixed-ratio bin, permitting sharp weights on the actual central shell.

**Bad arithmetic strips.** For a contrast \(v\) of two local
rank-\(K\) types, write \(a_{d+1}=1-\sum_{i\le d}a_i+O(1/L)\)
for the terminal prime. The contrast becomes
\[
 v_{d+1}+\sum_{i\le d}(v_i-v_{d+1})a_i+O(K/L).
\]
If all adjusted coefficients vanish this is a nonzero integer
plus \(o(1)\), not a forbidden tie. Otherwise take the last
nonzero adjusted coefficient. Conditional on its prefix, varying
that one prime in a strip of global width \(\Delta\) involves an
interval of log-prime width \(O(K+\Delta L)\) (also allowing
all lower bin-end rounding), at log scale \(\gg\epsilon^d L\).
Chebyshev's prime-count upper bound on successive unit-width
log intervals bounds its reciprocal-prime mass by
\(O((1+K+\Delta L)/(\epsilon^d L))\). All earlier/later clipped
steps have total tilted mass between fixed positive constants;
equivalently conditional linear coefficients at the last relevant
coordinate see no later variable. The terminal prime count is
uniformly \((1+o(1))N/(2mLR_d)\), so the extra weights at each
step relative to reciprocal primes are \(1/u_i\), bounded on the
clip. Thus a union bound over
\(\binom{d+1+K}{K}^2=e^{O_C(d)}\) local contrasts discards an
exponentially small *fraction* of the target count if
\(\Delta=e^{-A_1d}\), \(A_1\) sufficiently large.

Use a common randomly shifted regular grid of stage width \(\Delta\);
each particular local cost lies within \(\tau\) above a lower edge
with probability at most \(O(\tau/\Delta)\). Choose the offset from
the half of the period that keeps the top stage at least
\(\Delta/2\) wide. With \(\tau=\Delta e^{-A_2d}\), a deterministic
offset discards an exponentially small additional weighted fraction.
Drop the incomplete bottom prime bin, or start the bins below the
minimum clipped label size. All regularity tests apply on actual
lower bin endpoints, whose shifts were included in the strips.
Choose \(\eta>0\) sufficiently small *after*
\(\epsilon,C,A_1,A_2\). The surviving collection of regular families
has total central unit weight
\[
  W=\frac{N}{L}\exp\!\left(d\log I_\epsilon+o(d)\right),
  \quad I_\epsilon=\log((1-\epsilon)/\epsilon),
\]
by the uniform product of one-step reciprocal-prime bounds in
`clipped-terminal-wall.md` (the fixed factor \(1/2\) is absorbed).
The cutting-cell error envelope satisfies \(A_*/W\le L e^{O(d)}\):
any actual tuple in a bin family meeting the shell has product
\(\le N(1+\varepsilon)^{d+1}\), and distinct sorted tuples give
distinct integers. This is far below the concentration threshold.

**A uniform lower price.** There are \(d+1\) coordinates, including
the terminal prime, so use total rank \(K=\lceil C(d+1)\rceil\)
when applying `growing-window.md`. A full-prefix coupon costs at worst
\(1/2\). At the first omitted index of any nonprefix subset, the
remaining normalized suffix sizes still obey \(x_i\le2^{-i}\),
\(\sum x_i\le1/2\) (the terminal prime can be treated as a final
zero residual step). For rank \(r\) use
\[
 k_i=1+\min\{\lfloor(3r x_i)^{-1}\rfloor,
                  \lfloor(C-2)(d+1)/r\rfloor\}.
\]
There is enough total rank after the preceding prefix; the local
cost has slack at least \(1/6\). Relative perturbation from all
upper bin endpoints is \(O(K/(\epsilon^dL))=o(1)\), so these are
genuinely affordable boxes on the actual board. The sum over all
suffix subsets of their inverse products is bounded by an absolute
constant for fixed sufficiently large \(C\). For clarity, expand
\(\prod(3r x_i+r/((C-2)(d+1)))\). If \(k\) genuine factors and
\(h=r-k\) flat factors are used, the summed term is at most
\[
  \left(\frac{e^2}{C-2}\right)^h
      (3e k)^k e_k(2^{-1},2^{-2},\ldots)
\]
using \(r^h/h!\le e^{h+k}\) and \(r^k\le k^k e^h\), with the
usual \(0^0=1\). Both sums converge for \(C>2+e^2\).
Consequently every surviving tuple has product of guaranteed
coupons \(\ge e^{-c_0(d+1)}\) for an absolute \(c_0\) once \(C\)
is fixed, independently of \(\epsilon\). With \(\epsilon\) fixed
small enough that \(\log I_\epsilon>c_0+1\), the one-window
physical lower strategy alone therefore gives
\(E_i(N)\gg N/L^{1-\gamma}\) for **some** \(\gamma>0\), and the
endpoint bridge preserves a strictly positive gain for both
ordinary starts. No competitive numerical \(\gamma\) is asserted.
Even with no game losses the bounded-suffix counting ceiling is
already \(1-1/e>5/8\); to address the present window requires a
different, nontrivial suffix or interface.
