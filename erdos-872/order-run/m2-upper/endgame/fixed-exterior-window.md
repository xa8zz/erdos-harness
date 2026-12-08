# The pinned comparison can hold the exterior suffix fixed

Use the [all-intrinsic-exit tick chart](intrinsic-tick.md), in
unit-capacity coordinates; its smallest pinned cost is \(a\asymp1/r\).
Fix a parent and a marked signature \(E'\). In a word containing
it, the head which finishes the pin occurs at an index
\(j\le 1+\log_2(1/a)\), because the remaining capacity of every
earlier head must still contain the pin. Reserve
\[
                s=3+\lceil\log_2(1/a)\rceil
\]
complete head positions and hold every subsequent normalized head
fixed. The raw upper/lower ratio on this one window still has log
\(O_\Delta(r)\), including all fixed-suffix positive coupons
*after this parent*. There is no loss depending on the length,
rank, or choice of that exterior suffix.

For the foreign upper, integrate to the intrinsic exit \(V\).
Its tilted density is \(O(a^{-2}V^{-c})\) on \(0<V\le a\).
The post-band intrinsic-prefix masks pay at least \(L_0-C_\Delta\);
at a perturbed chart handle the two endpoint strips against this
raw upper before choosing the chart width. Keep the exact prices of
the fixed exterior suffix written at its own normalized capacity:
every absolute mask consisting of the entire preceding completed
prefix and a nonempty suffix mask has exactly that suffix price,
since all prefix atoms exceed the residual at that cut. The
remaining \(s-j\) window heads cost at most \(M(c)^{s-j}\) in raw
mass by dropping their coupons. Dropping other mixed costs only
increases the positive integrand. The number of possible \(j\)'s
costs at most \(s\).

For the marked lower use \(d\mid E_{\rm bulk}\mid p\) with
\(V'\asymp a2^{-Kr}\) for a fixed \(K>1\), and append exactly
\(s-3\) ordinary prime heads with normalized residual in a fixed
small interval, such as \([.01,.02]\). This matches the exterior
suffix at the **same head clock**, not the same absolute residual.
Each added prime contributes a positive constant of raw mass and
has a total proper exterior-coupon cost \(O(1)\) uniformly over
all later atoms (the entire nonhead mass is at most .02).
All cross masks omitting a member of the three-head prefix and
using a tail atom cost in total
\[
  \le 2^{r+2}\sum_{k\ge1}{k^k\over k!}(V'/a)^k=O(1)
\]
by assigning the omitted atom's slack to the \(k\) chosen tail
coordinates. The full-prefix masks carry precisely the same
exterior suffix product as on the upper side. The initial raw
marked integral on its slab is \(\gg (V')^{1-c}\); the total
log cost of the \(s-3\) prime positions is \(O(s)\). The intrinsic
marked post-band cost is \(L_0\); this proves the ratio. Comparable
sibling cost profiles may use the same one-sided lattice and
residual clearances after the width is fixed.

For a compact word menu this **conditional** estimate remains valid
if, for every allowed foreign window and fixed exterior, the menu
contains the comparison family of marked replacement windows at that
same exterior with its prescribed full weights. Arbitrary clipping
need not have this property. In particular this is not a same-final-
residual-slab theorem. A physical account using a single output
shell, a nonuniformly thinned library, affected ancestor masks, or
a restricted good-tail lower on one side must additionally justify
those restrictions. The estimate does not turn an annealed
future-good event into a lower bound for every physical shared slot.
