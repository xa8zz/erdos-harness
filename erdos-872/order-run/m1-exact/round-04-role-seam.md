# Two high primes: the shared prime slot, mixed windows and a floor correction

**Scope.** These are strategy lemmas for the proposed two-rank restart,
not a complete lower certificate. In additive log coordinates write
\(X=r+s+A\) for current residual budget. The two high primes have
logs \(r>s+A,\ s>A\), where \(A\) is the total log of all old
lower factors in a target. These inequalities hold on every canonical
pure two-level path. In particular \(r>X/2\) and \(s+A<X/2\).
In the fresh high-only game only the singleton \(s\) can be repeated:
\(\{r\}\) and \(\{r,s\}\) both have capture coupon \(1/2\).
Varying target profiles can give one actual prime the role of \(s\)
in some targets but an old low factor in others.

## The physical one-repeated-pool interface

At a completed ancestor low window, all retained labels with an
admissible skinny completion were stored together with the fixed
nonpivot factors. Missing skinny assignments recorded earlier stay
missing; a future target is never newly admitted. Consider a new
carrier with one repeated pivot pool, every other label fixed, and
each repeated label separately witnessed by a currently admissible
completion. They need not share that completion. If all its pivot
labels lie together in an old window at every relevant inherited
fixed support, no old low-window attack can divide this carrier:
its pivot factors each had an admissible extension at that old
window, and were therefore all stored **together**. If the window
had not closed at the time of the attack, the corresponding recorded
skinny ban rules out one of those pivot labels instead. A prior
attack in a different repeated bin can only occur *singly* in the
current carrier. This is the one-pivot application of backward
containment; having individually won the pivot labels in different
windows is not an adequate hypothesis.

For a fixed row and a fixed old *disjoint* cell, if one may take any
up to \(k\) of its live entries, choose the globally highest-weight
slot and the up-to-\(k\) highest in its own cell. At any threshold,
a P turn that takes fewer than \(k\) above threshold exhausts its
row-cell at that threshold. Pairing S hits with these turns gives
\(S_\lambda\le P_\lambda/k+\#\{\text{row-cells}\}+1\), not an error
of \(k\) times the number of cells. This argument permits nonuniform
frozen weights; it does not give an error proportional to the *net*
when only one valuable entry remains per cell.

## The universal prime-bin draft

Use a single physical draft for each pure pivot bin \(p\), whether
it represents the present \(s\) or an old low factor. Set
\(k=\lfloor X/\log p\rfloor\) using conservative bin endpoints and
the actual available capacity. In a group of \(k+1\) labels, if an
S move naming one or more of the labels first threatens a group,
phantom-sacrifice one named label and immediately take the other
available group members. If an attack spans several virgin groups,
sacrificing just one of its actual factors rules out the entire
generator in later pure carriers. On a free turn keep \(k\) of an
untouched group, discarding the last virtually. Already-claimed
entries can be credited virtually; old holes cannot. At most \(k\)
entries are ever *tracked* from a group, including when earlier
incidental P moves actually captured more. A group of fewer than
\(k+1\) is handled by keeping at most all but one. In particular a
complete initially viable group survives to fraction
\(\chi=k/(k+1)\) from both below and above. This is a deterministic
per-bin gross cap, not an adversarial cylinder-discrepancy assumption.
When all groups in a bin are legal, sorting their entries first by
an arbitrary *fixed* net weight gives this lower bound up to an
additive maximum weight: the sum of group maxima in a decreasing
list is at most \(\sum_xw_x/(k+1)+\chi\max_xw_x\). Sorting across
old cells is not permitted without a physical containment argument.

The two singleton survivor sets in the same fixed macro node form
a Cartesian product as sets of labels, even if the second set was
chosen based on the actual first set. Replacing a high coordinate
throughout its original fine bin in an enlarged shell therefore
bounds any **bin-stable gross** sum after a singleton stage by its
\(\chi\) coupon. One can replace both coordinates to get the
product cap. One cannot similarly cap an arbitrary net moment
supported on the chosen labels. For low roles, a universal singleton
draft on otherwise fresh bins costs at most \(A/X\) gross:
\[
 \prod_{\log p\text{ low}}\frac{\lfloor X/\log p\rfloor}
                   {1+\lfloor X/\log p\rfloor}
 \ \ge\ \prod_{\log p\text{ low}}(1-\log p/X)
 \ \ge\ 1-A/X .
\]
The endpoint cutoff and the fine-bin replacement errors are separate.
Actual inherited subsets need the ghost correction below.

## Lazy service of the colliding small roles

Work before the \(r\) stage at a fixed macro prefix. Every prospective
non-\(r\) skinny key has log mass at most \(s+A<X/2\). A key with
at least two bins that can contain the current \(s\) of **any**
of its compatible targets has just one possible such anchor: its
single largest fixed prime \(b\). All lower factors in that target
together have log mass \(A<s\). Other targets can regard the very
same key as low-only. Its physical operation is the same in both
roles: play the fixed factors times the retained labels of its
*smallest* pivot window. Only the set of completions used for
accounting differs.

In a low prephase whose contained attacks have the usual one-skinny
charging rule, one may **answer at the attacked unfinished window**,
instead of relying on a global descending priority order. Record one
skinny ban and settle that window immediately (empty windows can be
marked for free). The charge is at most its own largest eligible
pivot price. If multiple old windows contain all attacking factors,
choose any unfinished relevant one. Once all such windows have closed,
the physical containment test above prevents a new loss on a future
proposal; the proof still requires the stated containment condition
for those proposals. Between S hits P may settle any ready window.

Before physically settling a mixed window whose anchor \(b\) could
be a high singleton, make sure the universal singleton group of \(b\)
has resolved. If an S hit would require that window before this
happens, record the ban but use that P response to settle \(b\)'s
group instead. For each such group there is **at most one**
activation exception; later hits go to ordinary window service.
Each exceptional skinny fixes both \(b\) and another distinct prime
\(c\). On a fixed original fine-bin profile, for a fixed \(b\) and
\(c\)-bin it can address only this one \(c\), not every \(c\) in
the bin. Replacing that \(c\) throughout its bin in the expanded
shell bounds these costs by \(O(h^2/\min m_c)\) of the gross
envelope (summing over choices of the two coordinates), with the
appropriate bounded priority coefficients. This remains negligible
at \(h=O(\log\log N)\) with large fine-bin populations. For example
the usual zero-free-region prime-number estimate gives
\(m_c\gg Y^{1-o(1)}\) on fixed inverse-polylog ratio bins above
\(Y=\exp((\log N)^\delta)\), fixed \(\delta>0\).

Consequently a normally paid high-\(s\) mixed window only serves an
already resolved high singleton. Its gross accounting may use the
actual retained \(s\)-set cap. The same window may simultaneously
serve low-only profiles; it is **not** a second move for them. Finish
the sub-\(r\) keys before the \(r\) rows. With a fixed
\(r>(1/2+\varepsilon)X\) margin, the number of earlier real turns
is negligible relative to each \(r\)-bin: all sub-\(r\) projections
are at most \(\exp(X/2+o(X))\), with at most a bounded number of
overlapping windows per skinny key. A prehit involving \(r\) is
charged to its one row. In each fixed \(r\) row the two remaining
roles no longer collide: \(s>(X-r)/2\) in all compatible targets
and their entire old part is smaller than \((X-r)/2\). This
description only addresses who pays for an S reply and when the
singleton group is known. A gross cap on one charged snapshot still
does not imply discounting every inherited net debt.

## Sliding-window integer repair and old ghost holes

For real pitch \(P\), pivot log \(z\), take integer stride
\(D=\lfloor P/z\rfloor+1\). If an old window has width \(W\), a
later interval of length \(k\) is contained for *every* start
provided \(W-D+1\ge k\). A \(k+1\) group needs one more. For
instance \(M/z=5.20,\ P/z=5.10,\ A/z=2.10\) gives \(W=7,D=6,k=2\),
so some three-label groups cross a boundary. When the floor loses
this last unit, \(W=D+k-1\) and there is exactly **one** unsafe
start residue modulo \(D\), namely \(D-1\) in zero-based indexing.
Every \(k\)-interval is still safe. Choose a uniform offset for the
partition of the entire fine bin into consecutive \(k+1\) groups
(at most two truncated ends). On a group bad for any old grid,
pre-sacrifice an endpoint; use the remaining \(k\) consecutive
labels as a group able to retain \(k-1\) after a possible S hit.
Averaging over offsets in the bin, the *additional* loss fraction
is at most
\[
              \frac{1}{k+1}\sum_{\rm tight\ grids}\frac1D+o(1).
\]
For a fixed prior state and current pivot bin these grids depend
only on the inherited fixed support and bin, not on the choice
of pivot label in the group. Choose an offset realizing the
average. An incomplete end has \(o(1)\) mass when bin size much
exceeds \(k\) and the old strides. For \(k=1\) no joint carrier is
needed and no such loss arises.

Take the before-\(r\) pitch \(P_0=X/2\) (same at \(\varnothing,\{s\}\))
and in an \(r\) row \(P_1=(X-r)/(1+\sigma)\) when \(A/s\le\sigma<1\).
On the move to the next macro budget \(A\), the old \(\varnothing\)
grid has spare \(r+s-P_0\ge A\). The other two have spare at least
zero. Only \(\{s\}\) if \(r-P_0<z\), and \(\{r\}\) if \(s-P_1<z\),
can lose the unit. Earlier macro nodes have an intervening fixed
pair whose log already exceeds \(A\), so only the immediate cut
can have tight grids. For a new target with largest high prime
of log \(r'>A/2\), all repeated pools together have total log
at most \(A-r'\). Since \(1/D<z/P\) and \(1/(k+1)\le z/A\),
one simple boundary loss bound is
\[
     \big(A/P_0+A/P_1\big)(1-r'/A)^2 .
\]
This can be sharpened with the two spare tests. The upper bound
concerns the boundary-residue loss, not all old holes or the total
macro price.

Finally, never compress old partially depleted bins while invoking
an old original-index window. With \(h\) preexisting ghost holes
in an original \(k+1\) group a worst first S hit leaves \(k-h\)
credit, which is \(\chi\) times the surviving count minus only
\(h/(k+1)\), or zero if this expression is negative. This applies
to deliberate universal thinning as well as actual bans. Earlier
universal thinning alone removes at most
\(\sum_{\rm ancestors}1/(k_{\rm old}+1)\le O(z/X_{\rm previous})\)
of the original bin when each older macro budget exceeds four times
the next (ignoring the separately priced bad-start/early exceptions).
Its uncompensated loss on the present group thus again has second-
moment size, not a fresh density-one assumption. Arbitrary higher-
context skinny prohibitions remain in the separate inherited book.

`role_draft_check.py` exhausts the stride and one-hit quota arithmetic
and exercises the distinct lazy-activation accounting. For comparison,
`macro_buffer_wall.py` rigorously excludes the **fresh** two-rank
approach at \(c=2/3\) if every boundary imposes the hard gap \(s\ge6A\):
the amplitude is at most \(999896926734610/10^{15}<1\) before any
other loss. Expand
\(\chi=2/3+\sum_{h\ge3}\mathbf1_{u\le1/(h(1-v))}/[h(h+1)]\),
\(v\le1/7\). The script sums the positive binomial series with
upward rounded cube roots and geometric tails. This is a wall only
for that hard-gap strategy.
