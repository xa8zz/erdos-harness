# Integer pair improvements below half without losing any smooth offers

After compulsory locks normalize residual capacity to 1. The
[quotient rule](quotient-pair-locks.md) already gives every pair of
cost \(t>1/2\) its exact integer price. Now suppose \(t=h+b\le1/2\),
\(h>b>0\), and \(2h+t>1\). Put \(p=4hb\) and let
\(I=(\max_{j=1,2,3}j\lfloor(1-jh)/b\rfloor)^{-1}\), maximizing only
over feasible positive counts. Three suffice since \(h>1/4\).
All other supports retain their previous offers. In particular this
is not a componentwise maximum of two unrelated budgets.

**Simple open region.** Every pair with \(h\ge7/16\) can use its full
integer price \(I=1/\lfloor(1-h)/b\rfloor\). On the larger region
\(2h+t>1\) the following rule can also give full or partial upgrades.
Let \(K=\lfloor(1-2h)/b\rfloor-1\). Use multiplier at most
\(1/[1-(h-b)^2]\) on \(p\), never exceed \(I\), and additionally cap
the price by the larger of the following one-class bounds. If
\(K<1\) that additional cap is unnecessary.

* For a common \(\phi>1\), the coordinatewise bound is
  \(4h[b/\phi+(1-\phi+h(\phi-\phi^{-2}))/(K\phi^2)]\).
  One may take the best of these bounds and \(p\).
* For each \(1\le k\le K\) write
  \(\theta=\phi-(\phi-1)/(h+kb)\). The load bound at this \(k\)
  is the best of \(p\) and
  \((1-1/(\theta\phi^2))/k +p\theta/\phi^2\) over
  \(\phi>1\) with \(\theta\phi^2>1\). Take the minimum over \(k\).

The quotient price \(p\) remains admissible even when a formula gives
less. Only finitely many rational choices of \(\phi\) are needed for
a concrete rule. Membership and normalization depend only on the
tagged pair, not on which donor will preempt it.

## Proof

Budget the separate singleton last. With no singleton, a donor that
supports no marked pair uses the all-rank homogeneous theorem.
Consider a donor with one marked pair \(E=\{h,b\}\), and let \(D\)
be the capacity remaining outside *all copies* of these two labels,
including unused mass.

If \(D<t\), every other support \(F\) retains exactly one of \(h,b\)
and replaces the other, say \(a\), by a set \(U\) of at least two
external labels. All such \(U\)'s, across both choices of omitted
label, are centered circuits modulo the rational span of \(h,b\),
by internal independence of \(F\). Retain the actual donor
multiplicity of the unomitted label in the unconstrained real
optimum. The competing smooth load is thus bounded by the one
quotient homogeneous budget on external mass and the largest of
\((D/(D+k_a a))^{|U|}\) over occurring types. For each occurring
type \(x=D/a\ge1\). The integer optimum on \(E\) can augment its
\(k_a\) copies by \(\lfloor x\rfloor\) without dropping anything.
The load on \(E\), plus its competitor coefficient, is at most
\[
 \frac{k_a}{k_a+\lfloor x\rfloor}
       +\left(\frac{x}{x+k_a}\right)^2\le1
\]
because \(x^2\le\lfloor x\rfloor(2x+k_a)\). This gives the whole
integer price on \(E\) in this donor.

If \(D\ge t\), there is exactly one heavy copy, since \(2h+t>1\).
The light count \(k\) is between 1 and \(K\); write \(B=kb\).
Normalize the donor masses in the homogeneous theorem after the
following rescaling. The marked heavy receives factor \(\phi^{-2}\),
its light companion \(\phi^2\rho\), and all others \(\phi\).
Here \(\rho\ge1\) is the desired multiplier on \(p\). Every unmarked
edge using the heavy has at least two other coordinates, because a
tied pair with that heavy must be the marked pair. Each unmarked
smooth monomial therefore keeps at least its former load. The marked
monomial gains \(\rho\). Requiring the new mass
\(h/\phi^2+\phi(1-h-B)+\phi^2\rho B\le1\) at the worst
\(B=Kb\) gives the first bound.

Alternatively multiply both pair coordinates by \(\theta\) and the
remaining mass by \(\phi\); this has total at most one. Every other
edge uses at least two outside coordinates, so its monomial grows
by at least \(\theta\phi^2\) (\(\theta\le1\)). The marked monomial
has value \(kp\theta^2\). The homogeneous theorem bounds all other
original loads by \((1-kp\theta^2)/(\theta\phi^2)\); the resulting
budget for the marked pair divided by \(k\) is the second bound.

If two or more marked pairs occur, let \(A\) be their total heavy
mass. Tied pairs are disjoint and for each of their heavy costs
\[
 A\ge h+(1-t)/2=(1+h-b)/2>1/2.
\]
Choose a common \(\phi^2=2A\) and rescale each heavy by \(\phi^{-2}\),
each companion by \(\phi^2\rho_i\), and the remaining labels by
\(\phi\). No support contains two marked heavies, since each exceeds
\((1-t)/2\ge t/2\). Unmarked monomials again retain their load.
The multiplier cap gives
\(\rho_i\le1/[1-(h_i-b_i)^2]\le1/[4A(1-A)]\) for every pair.
The transformed mass is at most
\(A/(2A)+2A(1-A)\max_i\rho_i\le1\).

Finally, \(t>1/3\) whenever any new mark is present. Two copies of a
singleton of cost \(t\) preclude any competitors. With one singleton
only one marked pair can coexist. At residual capacity \(1-t\) the
pair is pair-locked (or has compulsory singles) and the preceding
quotient theorem gives its exact integer budget with all smooth
competitors. Every local optimum has exactly one heavy copy, since
\(2h>1-t\). Adding one complete pair costs \(t\), at least doubling
the product, so the unit-capacity integer offer is at most half the
local offer. All smooth competitors likewise scale by at most
\((1-t)^2<1/2\). The singleton uses the other half. If the original
band has no marked pair, ordinary exact-singleton slack suffices.

## Why all \(h\ge7/16\) can be rounded exactly

Use \(\phi=11/10\), \(H=7/16\). The multiplier of the integer price
satisfies \(\rho\le1/[4h(1-t)]\) by the one-heavy integer packing.
When \(D\ge t\), \(B\le1-h-t\); hence the transformed mass is at most
\[
 h/\phi^2+\phi t+\frac{\phi^2(1-h-t)}{4h(1-t)}
 \le h/\phi^2+\phi-\phi^{3/2}+\frac{\phi^2}{4h},
\]
maximizing over \(1-t\). The final quantity decreases for \(H\le
h\le1/2\), and at \(H\) is below one because
\((H/\phi^2+\phi+\phi^2/(4H)-1)^2=(97659/84700)^2<\phi^3\).
The multi-class cap does not bind: at fixed \(h\) the worst
\(4h(1-t)-1+(h-b)^2\) occurs at \(t=1/2\), where it is
\(4h^2-3/4>0\). Thus the full integer price is valid.

## Directed implementation

Both bounds are nondecreasing in the two costs on their active
region. \(K\) only decreases. The first can exceed \(p\) only if its
extra numerator is positive. In the second, \(\theta\) increases in
either cost for fixed \(k,\phi\); \(p\) does too. The multi-class
cap on the absolute price is also increasing (its derivative sign
in \(b\) is \(1-h^2+b^2>0\)). Entering \(t>1/2\), or a newly
compulsory lock leaving only one coordinate, gives the full integer
budget and cannot weaken the price. Consequently one may round
costs down before evaluating boosts. The `--tilted-pairs` kernel uses
a 2048-unit lower table for partial boosts, and exact integer tests
on the original grid for \(h\ge7/16\). For large \(k\) it groups
consecutive counts: use the lower endpoint in \(\theta\), the upper
endpoint in the positive \(1/k\) term. The code subtracts \(2^{-40}\)
from the floating table computation before improving the baseline.
The independent high-root charts for the older rule remain upper
bounds because no offer was removed.
