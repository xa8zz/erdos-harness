# A repeated-label pair layer loses only \(O(\log^2 B/B^2)\) after seeding

**Conditional actual endpoint-board result, for one anchored context.**
Fix a squarefree context \(s\) and \(m\) distinct new prime labels \(q_i\)
with \(s q_i\in D\) for each \(i\). Suppose every proposed donor
\(s\prod_{i\in I}q_i\), \(|I|\le B\), is within capacity. Let \(e\)
bound the number of existing S generators that can divide such a
donor. Count direct generators, not their upset sizes. At fixed
\(B\ge4\), if \(e=O_B(m)\), P can secure at least
\[
                  1-O(\log^2 B/B^2)-o_{m\to\infty}(1)
\]
of **all** \(\binom m2\) anchored guards \(s q_iq_j\), allowing an
arbitrary S move between successive preparations. The constant in
the displayed leading \(O\) is absolute. This is an almost-complete
guard *layer*, not a survival factor for every descendant target or
for several independently exposed contexts.

**Seed blocks.** Each relevant S generator has at least two distinct
projected labels outside \(s\), or it would divide one of the protected
\(sq_i\). Project it to one arbitrary pair of those labels. A set
independent of the resulting pairs gives a legal group donor (or one
already down). Greedily build disjoint groups of size
\(L=\lfloor B/2\rfloor\), claiming the whole group product over \(s\).
During grouping at most \(O(m)\) new S generators arise. With \(E\)
forbidden pairs and \(r\) unused labels the elementary independent-set
bound \(r^2/(r+2E)\) applies. At most
\(O(L+\sqrt{L(e+m)})\) labels are left out: disregard pairs meeting
these labels. For fixed \(B\) and \(e=O_B(m)\) they are \(o(m^2)\).
An S opening is just one more initial generator.

**Cross tables.** Between two protected groups consider the \(L\times L\)
table of cross pairs. A mixed generator with footprint in exactly
these two groups can be assigned any one crossing pair as a *hole*;
a legal rectangle merely avoids all such holes. The assigned pair
may already be down: artificial holes block rectangles but do not
undo won scores. Generators inside one group cannot occur, since
its complete group donor is down; those involving three groups
cannot divide a two-group donor. Reproject the pregrouping generators
once the groups are known. Only one table is charged by any relevant
generator. Crucially this includes large mixed obstructions such
as \(s q_iq_jq_k\), not just already-lost target pairs.

With \(a\) holes, give live entries arbitrary nonnegative weights
of total \(W\). Choose an integer \(d\ge1\). There are at most
\(a/(d+1)\) rows having more than \(d\) holes, each covered by its
own allowed star. For the others sample columns at probability
\(1/(d+1)\) and keep all rows with no sampled hole. Each live
entry in a low row is covered with probability at least
\((d+1)^{-1}(1-1/(d+1))^d\). Thus there is an allowed rectangle
with weight at least
\[
             W\big/\{a/(d+1)+(d+1)(1+1/d)^d\}
                     \ \gg W/\sqrt{a+1}
\]
on taking \(d=\lceil\sqrt{a+1}\rceil\). The union of its two sides
and \(s\) is an allowed donor by both protected group witnesses and
the crossing-hole test.

Count only live cells not assigned an artificial hole; we may forgo
the remaining ones. Greedy largest rectangles clear this table with \(a_0\) initial holes
in \(h=O(\ell^2+\sqrt{a_0+1}\,\ell)\) P actions,
\(\ell=1+\log L\). After \(t\) actions at most \(a_0+t+1\) holes
are present. If a live untouched cell persists after \(t\) choices,
its table count has been reduced by multiplicative factors at most
\(1-c/\sqrt{a_0+t+1}\); the initial count was at most \(L^2\).
Consequently \(t\ll\ell\sqrt{a_0+t+1}\), giving the claim.

Let \(T\le(m/L)^2\) be the number of tables and \(H\) the total
cross-table actions. The initial holes at the start of each separate
table sum to at most \(e+O(m)+H+1\), since an opponent may disrupt
a future table but cannot charge more than one. Cauchy–Schwarz
in the preceding estimate gives
\[
 H\ll T\ell^2 +\ell\sqrt{T(e+m+H+T)},\qquad
 H\ll T\ell^2+\ell\sqrt{T(e+m)} .
\]
Only \(e+O(m)+H\) actual scores could be lost to direct/artificial
holes, besides the disregarded labels. This proves the fraction
stated above. At growing \(B\) the displayed separate errors must
be retained rather than asserting any uniform \(o(1)\).

`rectangle_guards.py` checks the weighted inequality on 1,944 finite
instances including every hole mask through side three. A second
exhaustive minimax permits the adversary to place an artificial hole
even on an already covered entry and computes worst greedy completion
lengths on sides two and three. The conditional premise \(sq_i\in D\)
and the bound on previous mixed generators are real: a single
earlier S generator can project to many other *contexts*, so simply
summing this guarantee over all coatoms is not valid.
