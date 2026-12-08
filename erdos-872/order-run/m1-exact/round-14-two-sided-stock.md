# When both sides have complete multi-item menus

Let S remove a vector from a finite downward-closed set \(A\),
and P collect a vector from \(C\) for additive score \(w\cdot c\).
Both menus contain all coordinate units, and every pickup vector
available by counts must be physically feasible for its player.
Let \(V^-(x),V^+(x)\) be the minimax P scores for S-first and
P-first. Even without the one-hit concavity, there exists a
computable (for rational \(w\)) homogeneous Lipschitz limit and
a stock-independent constant:
\[
                    |V^\pm(x)-v(x)|\le K_{A,C,w}.             \tag{1}
\]
The multi-hit Poisson/graph history is **not** being replaced by
such menus without proving this stronger availability for both
players.

For clarity allow a virtual player to pass when mirroring a real
strike hits nothing in its private inventory. This is harmless.
Label each item, with cumulative P sets \(D\), S sets \(U\).
Couple \(D_1\supset D_0,\ U_1\subset U_0\): a virtual P move in
0 can take all still-needed members in 1, and a real S move in 1
can take all still-needed members in 0. The omitted items were
already owned by the respective player; the subvector is legal
by downward closure. If empty, a forced nonempty move can take
any unclaimed singleton of its own. The inclusions persist.
Initially giving all extra \(z\) to S or P therefore yields
\[
     V^\pm(x)\le V^\pm(x+z)\le V^\pm(x)+w\cdot z,\qquad
     0\le V^+(x)-V^-(x)\le B_C=\max_C w\cdot c.
\]
The latter follows by the first-P Bellman recurrence. Both sides
with nonempty legal options may be required to take nonzero
batches; no infinite mutual-pass convention is used.

**First, existence.** The upper block emulator of
`round-13-stock-blocks.md` does not need a unit-sized S pickup.
For each \(k\)-turn block on \(kx\), S chooses its optimal
virtual \(a\), repeatedly takes \(a\wedge Y\) in true stock,
and when empty uses any real singleton. Put
\(a_j^*=\max_A a_j,\ b_j=\max_C c_j\) and top up every virtual
coordinate still live in the real game to at least \(a_j^*+b_j\).
After the block sample one real P response as the virtual one.
If coordinate \(j\) is still real-live at a later block start,
all previously prescribed real S deletions on \(j\) occurred in
full: any short payment to \(a_j\) would have exhausted it.
Thus the same stopped martingale proof gives
\[
 \frac{V^-(kx)}k\le V^-(x)+
     \sum_j w_j\{a_j^*+b_j+2b_j\sqrt{\|x\|_1+1}\}.
\]
Every full real S round removes something, so there are at most
\(\|x\|_1+1\) blocks; final padding only affects the last one.

Now exchange the two menus and score the other player's items.
If \(W^-\) is its minimizer-first value, all items are ultimately
assigned, so \(V^+(x)=w\cdot x-W^-(x)\) *exactly*. Apply the
same upper to \(W^-\) and the bounded initiative difference to
obtain the reverse inequality with \(O(\sqrt{\|x\|_1+1})\).
For fixed rational rays compare \(V^-(nx)/n\) and \(V^-(mx)/m\)
via \(V^-(nmx)/(nm)\), proving Cauchy convergence. The finite
Lipschitz estimate extends \(v\) continuously to the orthant
and gives locally uniform convergence at real scaled stocks
(finite nets suffice). No superadditivity is used here.

**Then bounded error.** At fractional \(y_j>a_j^*+b_j\) for
all \(j\), fix any announcing S vector \(a\). Repeat \(a\) for
\(n\) consecutive rounds from \(\lfloor ny\rfloor\), then use
optimal S continuation; every repetition fits for all large
\(n\). For a maximizing P response take a convergent subsequence
of its average \(q_n\in\operatorname{conv}C\). The locally
uniform value convergence just proved gives
\[
           w\cdot q+v(y-a-q)\ge v(y)                         \tag{2}
\]
for the limit \(q\). It need not work against another \(a\).
P observes the actual \(a\), decomposes this \(q\), and uses
the same largest-deficit rounding as in `round-14-stock-primal.md`.
The action-count discrepancies, hence all coordinate discrepancies,
are bounded for arbitrarily many turns. At the first small
coordinate discard it and run the lower-dimensional lower:
each remaining real S batch projects to an admitted vector by
downward closure; an empty projection can be simulated as an
extra virtual singleton. The labeled live-set coupling covers
later real strikes on those phantom items. Boundary comparison
uses the Lipschitz \(v\), and each face is exited at most once.
With \(D_j=|C|\sum_{c\in C}c_j\), a valid uniform P error is
\[
 |I|\left(2\sum_jw_jD_j+
       \max_j w_j(1+a_j^*+b_j+D_j)\right).
\]
This bound also dominates errors from projected menus on any
face. Apply the statement to the swapped game for the other side,
using complement and the bounded starter difference. This proves
(1) with explicit constants. In particular ordinary finite
rational Bellman at scale \(n\) gives both sides of \(v(x)\) to
\(O(1/n)\) at every rational \(x\). No general polyhedral
representation for two arbitrary menus is claimed.

Concavity can actually fail: if S can take one of each of two
types at once, P takes one item, and both weights are one, the
limit at \((1,1)\) is \(3/4\), versus \(1/2+1/2\) on the two
axes. Indeed complement reduces the diagonal to the exact swapped
two-type one-hit value \(5/4\). The one-hit supporting-book proof
cannot just change “one strike” to “several.” M3's empty and
prepared affine lines also have different *actual* S multi-hit
availability despite identical P opportunities; (1) neither
grants S such a supply nor forgets that obstruction.
