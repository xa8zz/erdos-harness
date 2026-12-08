# Which mixed captures survive every adaptive count-price strategy?

This section concerns complete count stocks, not unprepared
or already blocked divisors. Let \(b_i\ge1\) be the exact
largest pure pickup in coordinate \(i\). The independent
clone bill at frozen rewards \(w_i\) is
\(\sum_i p_i x_i\), where \(p_i=b_iw_i/(1+b_i)\).

**A uniform criterion.** The fluid value equals that bill for
all nonnegative \(w,x\) if and only if every pickup \(c\)
satisfies \(\sum_i c_i/b_i\le1\). For sufficiency, this is
the supportwise inequality
\((w-p)\cdot c=\sum p_i c_i/b_i\le\max_{c_i>0}p_i\);
the lower bound follows from the one-coordinate restrictions
of the [exact face program](face-price-program.md). For
necessity, take \(w_i=(b_i+1)/b_i\), so all \(p_i=1\).
If a mixed action has overload \(\delta=\sum c_i/b_i-1>0\),
P can repeat it for at least
\(\min_{i:c_i>0}\lfloor x_i/(c_i+1)\rfloor-O(1)\) rounds
(choose all its stocks positive). Even a strike on its most
depleted coordinate cannot preempt this. Each completed round
increases banked reward plus remaining independent bill by
\(\delta\). Afterward use the pure-clone lower on the
remaining stocks. For fixed menu it has only \(O(1)\) error:
P picks a type maximizing \(p_i\) while its stock permits a
full pure pickup; drop stocks below their \(b_i\), which
costs at most \(\sum_i b_i p_i\) once. A strike outside the
retained types is a pass for this lower. This proves strict
failure on linearly scaled stocks with no static-strategy
assumption.

**The exact symmetric subgame.** Take \(m\) types, unit
rewards, \(b\) copies of any one type available on a P
turn, and additionally one slot of **every** type in a
single pickup. Take the downward closure of these actions;
no other menu is assumed. For \(r\) nonempty types, write
their integer inventories in descending order \(y_{(i)}\).
Put
\[
 p_i={b\over b+1}\ (1\le i\le b),\qquad
 p_{b+j}=1-\frac{2^{-j}}{b+1}\ (j\ge1),\qquad
 V(y)=\sum_{i=1}^r p_i y_{(i)}.
\]
The fluid value is \(V\) for every stock vector. The
integer either-starter error is \(O_{m,b}(1)\).

For S, these are supportwise prices in any permutation.
They pay every pure pickup, since \(p_i\ge b/(b+1)\).
For each prefix of length \(k\), its total all-one excess
is \(k-\sum_{i\le k}p_i\le p_k\), with equality for
\(k\ge b\). Every subset has excess at most its last
prefix's excess. Assign the cheapest prices to the largest
stocks at the outset. For P, \(V\) is the minimum of these
linear functions over permutations. It agrees on all
coordinate faces, since a zero stock receives the highest
price. While \(r>b\), pick one of every remaining type.
All permutations of its supporting prices have the **same**
residual \(r-\sum p_i=p_r\), enough to pay any subsequent
S deletion in the lower telescope. Even if some stocks
become zero, taking the minimum of the resulting linear
inequalities gives
\[
      r+V(y-\mathbf1-e_{\rm S})\ge V(y).
\]
Omit the strike if there are no slots left. At \(r\le b\)
the potential is just \(b/(b+1)\) times remaining stock;
use a pure \(b\)-pickup while one is available. All
undersized end-stocks together cost \(O(b^2)\), and an
unpaired opening S strike costs at most one. Additional
P pickups can only strengthen this lower bound.

For equal stocks \(M\) and \(m\ge b\), the fluid amount is
\[
        \bigl(m-1+2^{-(m-b)}/(b+1)\bigr)M.
\]
Subtracting the independent bill yields the excess
\((m-b-1+2^{-(m-b)})M/(b+1)\). The rank-49 synchronized
trade of [M4's joint-pressure patch](https://github.com/xa8zz/erdos-harness/blob/e8c8062/erdos-872/order-run/m4-oracle/hour7/joint-pressure/small-residual.md)
has \(b=2^{36}\) and \(m=\binom{48}{12}=69{,}668{,}534{,}468\).
Pure clone actions and its single mixed donor alone therefore
give the complete-stock lower more than \(0.0138106M\)
above the ideal bill at equal stock. If the stocks vary, the
excess of this symmetric subgame above its corresponding pure
bill is at least the equal-stock excess at \(M=\min_i y_i\),
since every \(p_i-b/(b+1)\) is nonnegative. Realizing the
mixed donor once, even at a positive-measure family of root
shapes, does not prove that P can sustain repeated live
captures on the original table. The physical strict separation
requires the separate [audited H7 argument](https://github.com/xa8zz/erdos-harness/blob/0656487e289e/erdos-872/order-run/m4-oracle/hour12/whole-join.md).
