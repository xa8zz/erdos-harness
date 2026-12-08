# The two-complete-pair load bound

The [full integer-pair theorem](all-integer-pairs.md) supersedes the
following elementary certificate. This records the precise intermediate
rule used by cached `--tilted-pairs` rows.

For \(5/12\le t\le1/2\) at most two distinct complete pair signatures
are present. With none or one use the same proof as for
[marked pairs](marked-pairs.md). In the one-class case with external
mass \(D\ge t\), the heavy count is one even for balanced pairs:
two heavy copies and one light copy together with \(D\) would cost
at least \(h+2t\ge5t/2>1\). With a singleton of cost \(t\), the
local residual capacity \(1-t<2t\) prevents using two copies of
both pair coordinates. One complete extra pair therefore at least
doubles the local integer product, regardless of which endpoint
was the minimum-count coordinate.

If there are two complete pairs, let \(X\ge2t\) be the total
mass of their four labels and \(P\) their combined smooth load.
Each pair class has mass at least \(t\), so
\(P\le(X-t)^2+t^2\). Scale all four paired coordinates by
\(\theta=\phi-(\phi-1)/X\), and all outside labels by
\(\phi>1\). Every other support takes at most one member of each
class; an unmarked pair is disjoint from both and a nonpair must
use at least one outside vertex. Thus its monomial scales by
at least \(\theta^2\phi\) when \(0<\theta\le1\).
The homogeneous theorem gives a common safe pair multiplier of at least
\[
 \frac1\phi+\frac{1-1/(\theta^2\phi)}{(X-t)^2+t^2}
 \quad\text{if }\theta^2\phi>1 .
\]

At each threshold \(t_0\), partition \([2t_0,1]\) into rational
cells, use its lower endpoint in \(\theta\), upper endpoint in
\((X-t_0)^2+t_0^2\), then take the best positive rational test
\(\phi\) per cell. For \(t\ge t_0\) the allowed \(X\)'s only
shrink and the denominator bound decreases. The exact checks give:

| \(t_0\) | Cells | Lower certificate | Usable multiplier |
|---|---:|---:|---:|
| \(5/12\) | 32 | \(472004866084/402154957841\) | \(7/6\) |
| \(7/16\) | 64 | \(79141886068/59334190227\) | \(4/3\) |
| \(9/20\) | 32 | \(1078793795250/748091394757\) | \(7/5\) |
| \(15/32\) | 32 | \(32784882/20244175\) | \(3/2\) |

Even the first cap preserves the old effective two-class boosts:
\(\min(1/[4h(1-t)],1/[1-(2h-t)^2])\le2/\sqrt3<7/6\).
Indeed if \(2h-t>d=(\sqrt3-1)/2\), one has \(t>d\) and
\(4h(1-t)>2(t+d)(1-t)\ge\sqrt3/2\) by checking the endpoints
of the concave quadratic on \([d,1/2]\); otherwise the second
denominator is at least \(\sqrt3/2\).
