# An exact two-type stock game, and a strict adaptive S effect at three types

This is a local count model. It does **not** identify the minimax of
the unrestricted integer game. Its S certificates need only a
one-sided bound on possible pickups, and therefore have a concrete
use even when the count-model P strategy is not physically available.

Take finitely many types, weights \(w_i>0\), and a finite downward
closed set \(C\subset\mathbb Z_{\ge0}^d\) containing the unit vectors.
In each round S removes one remaining item; P earns \(w\cdot c\)
and removes the available vector \(c\in C\) it names (zero is
allowed). \(V(x)\) is the S-first value for integer stock \(x\).
Allowing a free P pass is harmless: P can count an extra previously
collected item as a virtual corner by downward closure.

**Limit.** \(0\le V(x+z)-V(x)\le w\cdot z\). For the upper, S
plays the \(x\) game first; any P move splits into an admitted
old move (possibly zero) and extra items of total value at most
\(w\cdot z\). For the lower, play the old game on old S hits
only. In fact \(V(x+z)\ge V(x)+V(z)\): allocate the S strike to
one of the two inventories and play its own response. Each
simulated game is S-first. Since floors of summed scaled stocks
dominate sums of floors, Fekete gives the exact concave homogeneous
continuous value \(v(x)=\lim_n V(\lfloor nx\rfloor)/n\) for
every \(x\ge0\). Homogeneity and concavity follow first on rational
scales, then by the displayed Lipschitz estimate.

## The priority upper and an exact two-type formula

For a reserve vector \(0\le p\le w\) require
\[
        (w-p)\cdot c\ \le\ \max_{i:c_i>0}p_i
                        \qquad(0\ne c\in C).                 \tag{1}
\]
S takes a largest live \(p_i\); the P release on its next
move is no greater than the S removal, so \(V(x)\le p\cdot x\).
Write \(U(x)=\min p\cdot x\) under (1). It is the minimum of
finitely many linear functions: enumerate type orders and take
the vertices of the resulting compact polytopes. The original
unit budget \(\sum_i c_i\gamma_i\le1\) gives (1) with
\(p_i=w_i/(1+\gamma_i)\), but the converse need not hold on
heterogeneous weights.

For any number of types \(U\) is the exact fluid value of the
**best once-for-all type priority**. With S order \(\pi\), let
\(t_{k,c}\) be the mass of rounds removing type \(\pi_k\) on
which P chooses \(c\) supported on \(I_k=\{\pi_k,\ldots,\pi_d\}\).
The LP maximizes \(\sum t_{k,c}w\cdot c\) subject to
\(\sum t_{k,c}(c+e_{\pi_k})\le x,\ t\ge0\).
Every real transcript fits. Conversely floor \(nt_{k,c}\) and
play these choices in phase order. They fit even after the
current S removal, because their whole phase demand including
its S units fits. Pass through any excess stock of that priority
before the next phase. The rounding costs \(O_C(1)\).
The dual prices obey \(p_{\pi_k}\ge (w-p)\cdot c\) for all
\(c\in C_{I_k}\), with \(p\ge0\). Take the phase of the earliest
constituent of each \(c\) to get (1). One may truncate a price
above \(w_i\) to \(w_i\) in (1): discard all truncated coordinates
from the test vector, using downward closure. Conversely any
vector in (1) works for its decreasing order on every phase.

**Two types.** Even against adaptive S,
\[
                 V(x)=U(x)+O_{C,w}((1+\|x\|_1)^{2/3}).       \tag{2}
\]
Here are details of the matching P strategy. Let \(A\) be the
finite vertex list above, \(N=1+\|x\|_1\), and
\(u_\tau(y)=-\tau\log\sum_{p\in A}e^{-p\cdot y/\tau}\) with
\(\tau=N^{1/3}\). Its gradient \(g\) is a convex average of these
prices, \(U-\tau\log|A|\le u_\tau\le U\), and
\(0\le g\cdot y-U(y)\le\tau\log|A|\) by finite entropy.
Its negative Hessian is a covariance matrix divided by \(\tau\),
so bounded moves have Taylor error \(O(1/\tau)\).

Put \(B=\max_{c\in C}\sum_i c_i\), \(b_i=\max c_i\) and
\(h(g)=\max_{c\in C}(w-g)\cdot c\). All singleton-class
constraints \(g_i\ge b_iw_i/(1+b_i)\) survive averaging.
Choose \(i\) of largest \(g_i\). If \(D=g_i-h(g)>0\), lower
only \(g_i\) by \(D/(B+1)\). The resulting vector is **feasible
for (1)**: the slack above its one-type floor is at least
\(D/(b_i+1)\), by testing \(b_i e_i\); every mixed vector contains
both types, so its right side drops by at most \(D/(B+1)\) and
its left side rises by at most \(BD/(B+1)\). The other one-type
test was already valid. Hence
\[
        D \le (B+1)\tau\log|A|/y_i .
\]
While both stocks exceed \(N^{2/3}+B+1\), P takes a vector
attaining \(h(g)\), feasible after either S choice. Its reward
plus new soft potential is at least the old soft potential minus
\(O(\tau/N^{2/3}+1/\tau)\). Sum at most \(N\) rounds. At the
boundary ignore the small class and play the remaining class's
ordinary \(b/(b+1)\) draft. \(U(y)\) exceeds that single-class
value by at most the small class's raw weight plus \(O(1)\):
set its reserve to its full value and the other reserve to its
one-type floor. This proves (2). It is precisely the two-type
fact about mixed support, not convexity of (1), that permits
the price correction.

## Three types can strictly beat every fixed priority

Let P collect at most two distinct types (no duplicate of one
type on a turn), \(w=(4,1,1)\), initial stock \((n,2n,2n)\).
Then \(U/n=19/4\). In (1) the high price is at least 2. Write
the two low prices \(y\ge z\ge1/2\). Then
\(2p_1+z\ge5,\ 2y+z\ge2\), so
\(p_1+2y+2z\ge9/2+z/2\ge19/4\), attained at
\((9/4,3/4,1/2)\) and its low swap.

But the actual value is
\[
                    V(n,2n,2n)=75n/16+O(1)
                          <(19/4)n-O(1).                    \tag{3}
\]
S strikes high until it is exhausted. The average of the two
valid continuation prices is \(\bar p=(9/4,5/8,5/8)\). It is
**not** a one-stage feasible book. However its potential dominates
the better actual continuation book at every remaining inventory.
The largest possible per-P-turn release \((w-\bar p)\cdot c\)
is \(17/8\), versus \(9/4\) on each high S turn. At least
\(n/2\) such turns occur. Choose the cheaper of the two valid
books on the remaining stocks: the initial \(19n/4\) has fallen
by at least \(n/16\) beyond the P reward. This is a finite
two-stage upper certificate.

P matches: while a high remains after S, take one and one of
the currently more numerous low types. The low imbalance remains
at most one (apart from a bounded terminal move). If P takes
\(h\) highs, \(h\ge(n-1)/2\), the early P score is \(5h\),
and the total low stock left is \(T=5n-3h+O(1)\). There is
always ample low stock through this phase. From balanced lows
take both when possible, then the half of the surviving type.
This earns at least \(5T/8-O(1)\): before one is exhausted
there are at least \(\min(x_2,x_3)/2-O(1)\) double rounds.
The total is at least \(25(n+h)/8-O(1)\), proving (3).

**Board scope.** In a physical band a minimal live divisor can
kill a still-live requested target; additional S collateral
only helps an upper accounting with nonnegative reserves. (1)
or its two-stage extension therefore gives an S test for any
frozen unique-tag prices and a proved upper menu \(C\), with
previous preemptions and cross-band clocks separately paid.
The matching P arguments above assume every available type
pickup in \(C\) is physically feasible on its named stocks.
Arbitrary correlations in Hamming donors do not provide that
hypothesis. Nor has (3)'s toy menu, or a positive density of
bands meeting its strict comparison, been verified on the true
integer board. The point is the exact local minimax and the
failure of a static-priority identification beyond two types.
