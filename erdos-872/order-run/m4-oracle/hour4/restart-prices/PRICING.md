# Block restart cannot be priced by incoming star degrees

**Two exact failures, on rootless squarefree endpoint boards.** All listed
targets are live in both histories, and the entire P move list is the same in
each pair of histories. The scores below are the number of the specified
unit-weight targets that P can guarantee, not the full all-unit board value.

| Cutoff \(N\) (all \(B=2\)) | Identical input to the price | Actual joint pair-carrier graph | Exact target-only values |
|---:|---|---|---:|
| 58,642,669 | At each pivot, all one- and two-context Boolean marginal counts | Empty / perfect matching on six pivots | 6 / 7 |
| 907,383,479 | At each pivot, the **entire three-context Boolean histogram**, including full joint degree | Disjoint \(C_5\sqcup C_5\) / \(C_{10}\) | 17 / 18 |
| Same 907,383,479 positions followed by the **same** legal sixteen-ply restriction | Both pre-restriction star summaries remain equal even if all weight is on the two surviving pivots | One edge / no edge | 5 / 3 |

Weights can be any nonnegative weights on the single-pivot target
completions: each pivot's count agrees separately, so summing it with any
weights depending on that pivot, the target completion, and the measured
context(s) preserves equality. This is not a claim about prices that depend
on the identity of the *other* endpoint of a lift or explicitly compute the
joint carrier graph after restriction. The second row shows even exact
incoming common degree does not determine protection time or target value;
the first gives zero versus positive joint mass from the same degree-two
coupons. The third shows the failure is not repaired just by putting the
whole pre-restriction weight on the ultimately eligible pivots.

## Arithmetic construction

Choose three root primes \(r_1,r_2,r_3\), put \(R=r_1r_2r_3\), and
give pivot \(p\) the targets \(Rpd\), with one for each donor prime \(d\).
The only live proper divisor of any of these targets at the fork is \(Rp\).
A two-group P move requires the pair carrier \(Rpq\). For each pivot
pair \(pq\), the three context faces are \((R/r_i)pq\), \(i=1,2,3\).
Prepare the proper divisors of these faces, and the proper target divisors
other than \(Rp\), in \(D\). For a maximal required generator \(v\), P
plays \(v\ell\in(N/2,N]\) for a tagging prime \(\ell\) outside the labels.
The tag prevents P's guard from playing the naked face itself or taking
any target or pair face. Interleave upper-half neutral primes. Now each
context face is a true minimum. The faces to be erased are incomparable
and S plays them with neutral P replies. A full pair carrier survives iff
all three faces do. Neither pair-face branch changes any target or its
singleton blocker. The smaller cutoffs also use common S moves on
products of three distinct tail labels, with their proper divisors down,
to rule out P capturing three groups or a target and another group in one
play. These moves do not divide any target or pair carrier. The script
includes a larger, saturated realization that needs no such moves.

For the parity collision, factor \(K_6\) into five perfect matchings. Give
four matchings the four distinct even-parity masks in one history and the
four odd-parity masks in the other. A mask's \(i\)-th bit records whether
the face omitting root \(i\) survives. Give the fifth matching the fixed
mask \(011\). Every star encounters each of the four varying patterns
once, so every one- and two-coordinate contingency count agrees. Only
the odd history has the mask \(111\), on one perfect matching. At the
58M cutoff the latter carriers are precisely `705405, 4279457, 8794049`.

For the full-degree collision the pivot primes, in order, are
`3, 5, 7, 11, 13, 17, 19, 23, 29, 31`; donors are
`37, 41, 43, 47, 53`; roots are `59, 61, 67`. In the first history
join each half cyclically; in the second join the whole list cyclically.
Every edge of the chosen graph gets mask \(111\), every nonedge mask
\(000\). Thus at every pivot the histogram is exactly two \(111\) and
seven \(000\). The first graph cannot perfectly match the ten pivots
(each odd component has an unmatched vertex); the second can. For the
same-\(U\) extension, S uses \(Rp\) for each pivot except `3,13`;
P's replies are identical fresh neutral primes. Then `3,13` are linked
only in the first graph. In particular the retained one-link versus
zero-link distinction is caused by the placement of identical initial
star mass, not by total weighted degrees.

The latter restriction obstruction can have arbitrarily large incoming
degree: replace each pivot by \(q\) distinct pivots and each graph edge
by the complete bipartite graph between its two copies. Degrees are
\(2q\) in both histories, and the common restriction to the two `3,13`
copy classes retains one fifth of the pivots, with a perfect matching
versus no edges. The same arithmetic realization works at each fixed
\(q\): pick the pivots/donors in \((X,1.1X)\), choose the three roots
in disjoint higher prime intervals, and take \(N=R\lfloor1.3X^2\rfloor\).
For large \(X\), all two-tail products fit and all three-tail products
exceed the cap after multiplication by \(R\). For each finite list of
proper generators the tag intervals \((N/(2v),N/v]\) and the upper half
contain enough primes off the labels, by prime abundance in fixed-ratio
intervals. This is a statewise construction; it does not show S can
force entry against a strategy enforcing M1's nested joint shadow, nor
does it contradict M3's near-regular matching theorem on the graph
already conditioned on the **actual common** eligible domain.

## Why the projected scores are exact

A P maximum can take any one target, by taking a live maximal multiple
of it; taking a target in an open group also captures \(Rp\), leaving its
other targets individually safe from proper-divisor attacks. P can
instead secure both endpoints of an available pair without capturing
an exact target. Neither three endpoints nor a pair and an exact target
can be taken together. S can erase an open group at \(Rp\), or erase
one protected target, which is now a minimum. If S attacks two live
pair carriers with no group erased, the S move divides their gcd:
that gcd is \(R\) for disjoint pairs or \(Rp\) for adjacent pairs.
The former is already down; the latter would require erasing the group,
because all its proper divisors are down. Thus an S intervention that
does not erase a group or take a protected target can prehit at most
one relevant pair.

`pricing_collision.py` sandwiches the actual target game by two finite
recursions on `(open groups, protected target count, live pairs, turn)`.
The lower recursion forces P to use only the listed constructive moves
and allows S a pass or arbitrary standalone pair prehit. The upper gives
P a pass or scoreless single-group protection, and restricts S to target
and group attacks. Those are all needed inclusions: unused physical
moves cannot take further target weight or improve the relevant pair
graph. Once all groups are settled, parity on individual targets is
exact. Both recursions give the displayed equal bounds. The checker
validates every maximum/minimum in each prefix and the identical final
restriction; it tests all proper divisors of every target directly.

## What degree two *can* certify

Take one common, current, nonnegative completion measure \(\mu\), after
any restriction being priced. Let total weight be \(W\), with failure
events \(F_i\), weighted debts \(a_i=\mu(F_i)\), and overlaps
\(b_{ij}=\mu(F_i\cap F_j)\). For every spanning tree \(T\),
\[
\mu(\text{retained})\ \ge\
\max\bigl(0,W-\textstyle\sum_i a_i+\sum_{\{i,j\}\in T}b_{ij}\bigr).
\]
Pointwise, the subgraph induced by the failed contexts is a forest: if
it has \(k>0\) vertices, vertex count minus edge count is at least one.
Integrate. A maximum-weight spanning tree gives the best such bound.
For **three** failures this lower bound is sharp from those moments
alone: writing \(x\) for their triple intersection, the retained mass
is \(W-\sum a_i+\sum b_{ij}-x\), maximized \(x\) is the smaller of
\(\min b_{ij}\) and \(W-\sum a_i+\sum b_{ij}\), and the other
nonnegativity constraints only lower-bound \(x\). The two parity
histories realize zero vs positive retention at exactly the same
moments. Thus degree-two coupons can certify a positive price when
their coherent *current* tree bound clears the desired ratio, but
cannot supply a restart uniformly under arbitrary \(U\). Nor does that
mass certificate by itself yield joint scheduling or a matching.

Run `python3 -B pricing_collision.py`; it writes three machine-readable
certificates including the literal histories, resulting masks, carrier
sets, and exact scores.
