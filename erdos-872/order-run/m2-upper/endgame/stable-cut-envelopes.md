# Uniform cut envelopes for substitutions at rare high-rank windows

This is a stationary *guard and drift* lemma. It does not prove
that an arbitrary filtered menu is closed under the substitutions.

Tile normalized head positions by disjoint windows of
\(s=O(1+\log r)\) heads, with an immovable entry/reset position
between them if desired. A promotable window must contain all
atoms of a specified bulk \(E\) in its current coordinate units.
Its smallest bulk atom is at least \(4/C\), its largest at most
\((37+o(1))/C\). Once a canonical head has contained the first
bulk atom and closed, the outgoing residual is smaller than that
atom, so at most a fixed number of later bulk atoms can fit.
Previous head boundaries contain no bulk atoms. Thus one of
the original window's heads has rank at least \(r-O(1)\).
A standardized replacement as in [the fixed-exterior
comparison](fixed-exterior-window.md) has \(r+O(s)\) total atoms,
whole product \(\prod 2^{r_h}u_h\le1\) for sufficiently large
fixed \(K\) in \(V'=a2^{-Kr}\), and within-window forward and
backward sums of rank factors times partial products bounded by
\(C2^{r+O(s)}\). In fact for the chosen cheap prime heads these
sums are \(O(2^r)\): away from the single rank-\(r\) head all
heads have rank one, and after the pin each \(2u\le.04\);
the three leading ranks are \(1,r,1\). For the one backward
sum, terms before the pin likewise contain either its very small
residual or only the bounded initial prefix. Partial sums entirely
inside a fixed window have a fixed bound for each \(r\).

Write \(A_h=2^{r_h}u_h\). For a block \(B\), take the maximum
of its actual \(\prod A_h\) and the corresponding fixed upper for
a standardized replacement on promotable blocks; do the same
for its two local sums
\(\sum_{j\in B} 2^{r_j}\prod_{i<j,\ i\in B}A_i\) and
\(\sum_{j\in B}2^{r_j}\prod_{i>j,\ i\in B}A_i\).
On nonpromotable blocks use the actual quantities. These
nonnegative block maxima cannot increase when a promotable block
is standardized, provided the replacement contains no new kind of
template (a single coded mark, followed by atoms smaller than its
entire bin family, has this property). Consequently the forward
and backward sums made of these maxima dominate those for **every**
sequence of such substitutions.

There are dominating stationary quantiles independent of large
\(r\), not just huge arbitrary deterministic maxima selected after
the rare marked event. An ideal ergodic equilibrium has finite
means of rank, \(-\log u\), and per-parent energy, and strict
negative mean of \(\log(2^{r_h}u_h)\) by M3's all-rank moment.
Choose \(R_0\) large. Flag a site if a rank \(R\ge R_0\) occurs
within \(C_0(1+\log(1+R))\) positions of it, with \(C_0\)
large enough to cover the windows above. Almost surely the chance
of this event tends to zero as \(R_0\to\infty\): its probability
is at most \(C_1\mathbb E[(1+\log(1+R)){\bf1}_{R\ge R_0}]\).
Set
\[
     \overline A_i=2^{r_i}u_i^{\,1-{\bf1}_{\rm flagged}} .
\]
Its mean log remains strictly negative, since the added term is at
most \((-\log u_i){\bf1}_{\rm flagged}\), with expectation tending
to zero. Every site in a sufficiently high-rank promotable window
is flagged, so \(\overline A_i\ge1\) throughout that window and
one of its original factors \(2^{r_i}\) dominates the new
\(O(2^r)\) local sums up to a fixed constant. On all other blocks
\(\overline A_i\ge A_i\). Concatenating local sums therefore bounds
the forward envelope from a tiling boundary \(k\) by
\[
       C_2\sum_{j\ge k}2^{r_j}
                         \prod_{k\le i<j}\overline A_i ,
\]
and analogously backward. These sums are finite a.s. by the
negative ergodic drift and \(r_{k\pm n}=o(n)\). At a boundary,
flags for the right half can be computed from the right half
alone (and similarly left): any future substitution window lies
entirely there and supplies its own large rank. These half-line
sums are no larger than the stationary full-flag bounds. A
single fixed quantile therefore gives a positive-probability
exterior event for both cuts surrounding any specified window.
The [conditional edit lemma](conditional-edit-support.md) permits
a rare reset/mark inside afterward. No requirement that the
incoming reset's minute raw measure exceed an earlier tail
probability is involved.

There is a companion estimate for whole-letter **mean drift**.
For a rare window the standardized rank increase is \(O(s)\);
an increase in its sum of log residuals is at most the original
\(\sum_{h\in B}(-\log u_h)\). Terms with these costs or a
constant times the original \(\sum_{h\in B} f_h\) on disjoint
promotable windows have arbitrarily small per-head mean for
large \(r\). Indeed any affected site lies in the above flag event
with \(R_0\ge r-O(1)\), and both observables are integrable.
This pays a *liability-drift* margin, not the possibly much
smaller positive revenue increment of the Hamming mark.

Two distinct interface questions remain. First, local eligibility
and all scored outside continuations must actually be retained
under the proposed completion of the compact menu; an allowed
foreign branch can have a future far envelope exceeding the chosen
good quantile. Its stake sits on the same physical slot as the
branch with a good future. Second, a single output shrink-slab
or angular-clearance condition may not survive replacement by
the standardized window. Neither issue is settled by finiteness
of the exterior quantiles.
