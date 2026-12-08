# Exact pairs and clamped triples on one simultaneous budget

Use the [nonlinear pair theorem](all-integer-pairs.md). After
compulsory locks, normalize the capacity to one, write \(t\) for the
slot cost and \(1-t\) for its slack. Every participating residual
label is at most \(1-t\). Keep exact integer pairs, exact singletons,
all previous pair-locked integer prices and all higher homogeneous
smooth prices. For a residual edge of rank \(r\ge3\) containing
\(h>1/3\), increase its price to
\[
 G_r(E)=\frac{r^r2^{r-1}}{3^r}
        \frac{\prod_{a\in E\setminus\{h\}}a}{(1-h)^{r-1}} .
\]
There is at most one such label in an edge: if one occurs then
\(t\le1-h<2/3\). The bonus ratio is
\(B_r(h)=2^{r-1}/[3^rh(1-h)^{r-1}]\ge1\) since the denominator
decreases for \(h\ge1/3\) and equality holds at \(1/3\).
At rank three the price is the **full clamped-real optimum**:
the heavy coordinate is fixed at one and neither remaining coordinate
can exceed \((1-h)/2\), since that would make it compulsory. Triples
without a heavy have their ordinary balanced optimum.

## Nonisolated pairs

First omit a separate singleton. Let \(F(a)=a\) for \(a\le1/3\)
and \(F(h)=(1-h)/2\) otherwise. Apply the nonlinear homogeneous
inequality to \(y_i=k_iF(a_i)/\sum k_j F(a_j)\). For every
support with a heavy, its denominator is at most \(1-h+F(h)\);
the ordinary higher monomial at \(y\) therefore pays at least
the claimed price times the donor multiplicities. Without a heavy
it pays the former smooth price.

Suppose all represented pairs have donor mass at most \(1-t\). A
pair with no heavy sees its \(f(4y_i y_j)\) only increase, so the
old integer proof applies. For a pair \(\{h,b\}\) with \(h>1/3\),
there is exactly one heavy copy, \(t\le1/2\), and its integer
capacity is \(N=\lfloor(1-h)/b\rfloor\): a second heavy copy
cannot beat the one-heavy option. Put
\(\beta=b/(1-h)\le1/4\). For \(k\) light copies,
\(k\beta\le(1-2h)/(1-h)-\beta\le1/2-\beta\).
The new pair argument \(4y_hy_b\) is at least \(z k\) for
\(z=8\beta/9\). Since \(N\beta\ge1-\beta\),
\[
 zN(7-3zk)\ge \frac89(1-\beta)(17/3+8\beta/3)
 \ge\frac{38}9>4 .
\]
The polynomial is decreasing for \(0\le\beta\le1/4\).
Thus \(k/N\le f(zk)\), using
\(f(p)=1-(1-p)^{7/4}\ge p(7-3p)/4\). All exact pairs still fit.

## An isolated pair

If a pair has donor mass \(X>1-t\), all other edges replace one
endpoint of cost \(a\) by an outside centered circuit \(U\) of
size \(m=r-1\ge2\). Use the usual quotient by the span of both
pair labels, with \(D=1-X\), \(k_a\) omitted copies, and
\(\eta=D/(D+k_a a)\). The previous proof pays the exact pair
provided each competing edge is bounded by \(\eta^2\) times
its normalized outside smooth monomial. Unchanged smooth offers
already satisfy this. For \(G_r\) there are two cases:

* If the heavy is the retained endpoint, its count \(k_h\) is
  one or two. The coefficient \(r^r2^{r-1}/3^r\le m^m\) by
  AM–GM with probabilities \(1/3,2/(3m),\ldots,2/(3m)\).
  Also \(k_h((1-k_hh)/(1-h))^m\le1\). Thus the new cost is
  bounded by the normalized outside coefficient at rate
  \(\eta^m\le\eta^2\).
* If \(h\) is in the replacement \(U\), then \(a\ge h\).
  At \(r=3\), retain the actual retained-endpoint count and balance
  the two outside coordinates at capacity \(D+k_a a\).
  Both counts are at least one since \(D\ge a\); thus the clamped
  real optimum allows this witness. For \(r\ge4\) the unboosted
  contribution already has rate \(\eta^m\). Because \(D<t\)
  and \(t+a\le1\), \(\eta\le t/(t+a)\le1-a\le1-h\).
  Hence
  \(B_r(h)\eta^{r-3}\le(2/3)^{r-3}4/[27h(1-h)^2]\le64/81\),
  using \(1/3<h\le1/2\). The boosted rate is no more than
  \(\eta^2\).

If an originally pair-locked residual of rank at least three is
represented, it contains no heavy: otherwise \(t-h>1-t\), because
its two smallest exceed the slack, while \(h\le1-t\) and \(h>1/3\),
an inconsistency. Its refinements replace one endpoint by smaller
labels, so cannot have a heavy either. The original integer upgrade
therefore coexists without change.

## Singletons and directed prices

If a singleton is present but no non-singleton heavy slot is
represented, apply the existing singleton slack. Otherwise every
non-singleton must contain the same heavy \(h\): a disjoint-from-\(h\)
slot together with the singleton would cost at least \(2t+h>1\).
The singleton and the heavy each occur once, and the available
outside mass is at most \(1-h-t\). On all tails of size \(m\ge2\)
the boosted coefficient is bounded by the smooth tail optimum at
capacity \(1-h\), hence shrinks by at least
\(((1-h-t)/(1-h))^m\le1/4\) relative to the residual capacity.
For a competing pair, add one whole pair to the optimal local
knapsack at capacity \(1-t\), at least doubling its product since
the heavy there must have count one. The inside game therefore
spends at most half and the singleton takes its half.

The update is monotone in all known costs. If a new compulsory lock
appears within a boosted edge, the removed factor may be chosen as
the heavy first; \(G_r\) is already bounded by the smooth tail
after fixing it. Other compulsory factors only strengthen the price.
At an original price cell the upper numerical kernel may retain the
older (smaller) quotes without invalidating any old estimate.
