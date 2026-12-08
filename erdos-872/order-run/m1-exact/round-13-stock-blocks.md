# Matching any finite complete-stock menu to additive square-root error

Use the downward-closed finite menu \(C\), weighted draft, and exact
Bellman value \(V\) in [the stock note](round-13-stock-minimax.md).
Write \(b_i=\max_{c\in C}c_i\), \(N=\|x\|_1\). For every integer \(k\),
\[
  V(x)\le V(kx)/k\le V(x)+
             \sum_i w_i(b_i+1+2b_i\sqrt{N+1}).              \tag{1}
\]
In particular both bounds hold with \(V(kx)/k\) replaced by the
fluid value \(v(x)\). This does not impose a priority order,
a particular knapsack geometry, or two types.

The lower is superadditivity. For the upper, an S strategy
maintains one ordinary virtual S-first inventory, initially \(x\).
If the true game with stock \(kx\) is unfinished, start a block.
For every still-live real coordinate, top up its virtual inventory
to at least \(b_i+1\), adding only its actual deficit. Use an
optimal virtual S choice \(i\), and for the next \(k\) actual rounds
hit type \(i\) whenever it remains; otherwise hit any live type.
After all \(k\) observed responses, sample a uniformly random one
for the virtual P move. Pad a final partial block with zero
responses. A drawn nonzero coordinate was live at the start of the
block and therefore fits even after the virtual S move. There are
at most \(N+1\) blocks. Arbitrary real P may use the entire past
and may respond differently on every round of a block.

Let \(M_{h,i}\) be the sum through block \(h\) of actual average
P pickups of type \(i\) minus sampled virtual pickups. It is a
martingale with increments bounded in absolute value by \(b_i\):
condition first on the complete observed current responses, then
draw the independent index. Stop (and pad by zero increments) at
the actual end. At the start of a block in which true \(i\) is
still live, *all* past prescribed actual S strikes of type \(i\)
succeeded, in full blocks. Substitutions could only have depleted
this coordinate further. Thus at such a time, before the next topup,
\[
     Z_i-Y_i/k\ \ge\ A_i+M_{h,i}
\]
for virtual stock \(Z\), real stock \(Y\), and cumulative added
items \(A_i\). Whenever a topup is needed its new cumulative
amount is therefore at most \(b_i+1-M_{h,i}\). When the real type
has exhausted it is never topped up again. In particular
\(\mathbb E A_i\le b_i+1+2b_i\sqrt{N+1}\) by Doob's \(L^2\)
maximal inequality and orthogonality of martingale differences.

Each virtual topup increases the minimax reserve by at most
\(w_i\) per item by the Lipschitz lemma. Each optimal virtual
S move followed by an admitted P response decreases this reserve
by at least that response's reward. At the real end, discard the
nonnegative remainder. In expectation the sampled P score equals
the scaled true score, by the same conditional-mean identity.
This proves (1) against every true P. A randomized S upper
certificate suffices in the finite perfect-information game:
a pure minimax P lower would also hold against it in expectation.

Hence for fixed rational proportions scaled by \(n\), the normalized
Bellman minimax is within \(O(n^{-1/2})\) of the exact stock limit,
with computable constants for both inequalities. A P first move
changes at most \(\max_{c\in C}w\cdot c\) from the S-first value
by monotonicity and a zero move, so the starter does not change the
stock limit. In dimension two this sharpens the finite error in
(2) of the stock note, once its identification \(v=U\) is made.
This is a general finite **local stock** approximation; it has
no independent implication that the full divisibility game has
fixed-dimensional count-only bands.
