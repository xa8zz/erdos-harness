# Bounded canonical ranks need only finitely many remote clone axes

**Ideal product theorem.** Permit all canonical roots of rank at most
\(r\), fixed. The two-sided finite-block pressure hierarchy for
pure paths extends to this law. More usefully, outside a fixed
memory window all supports need at most \(r+1\) **different**
repeated prime pools to approximate the optimal integer product
uniformly in path length. For the [prime/dimer law which already
separates the static critical points](strict-composite-wall.md),
that is just **three** repeated axes. This does not say how many
distinct labels one of the three axes might need or provide a
physical strategy for them on the opening board.

Normalize the capacity at each parent. If an ordered root has rank
\(j\le r\), every internal prefix failed to cross: the residual at
each of its first \(j-1\) atoms is still at least half its preceding
residual. The last atom crosses, so exceeds \(2^{-j}\). Hence any
exterior subset—one missing some member of this head—leaves slack
at least \(\sigma=2^{-r}\). Every root also consumes more than half
of its initial capacity.

As in the pure model, all factors in a **complete** prefix of root
blocks are compulsory: after their first block the remaining capacity
is smaller than each of its atoms, so none can be doubled. Remove
that complete block and iterate. The ideal product therefore
factorizes into one half per whole root and, by the *first omitted
root*, a product of ordinary exterior coupons at each parent.

### Finite cut bill

The full ordered atom list majorizes \(r\) equal pieces per geometric
halving level, by the \(jr\)-th partial sums and decreasing order
in between; pad a finite list by halving atoms if needed. If
\(A_k^{(r)}\) is the elementary sum of this comparison sequence,
the generating function is
\(\prod_{j\ge1}(1+2^{-j}z/r)^r\).
Convolving the \(r\) pure halving coefficient sequences shows
\(A_k^{(r)}\le2^{-k^2/(2r)+O_r(k+\log(k+1))}\): for a composition
\(\sum m_i=k\), use \(\sum m_i^2\ge k^2/r\) and the pure coefficient
\(\prod_{j=1}^m(2^j-1)^{-1}\le2^{-m(m-1)/2}\).

On a \(k\)-coordinate exterior support, one copy each plus equal
allocation of the remaining slack gives
\(1/b_E\le(k/\sigma)^k\prod_{i\in E}x_i\). Mark any factor beyond
the cut. If its remote suffix has mass \(\delta\) at the current
parent, the total log bill for all such coupons is at most \(C_r\delta\),
where \(C_r=\sum_{k\ge1}(k/\sigma)^k A_{k-1}^{(r)}<\infty\).
Over all earlier parents the relative suffix masses sum to at most 1
by halving. The complete ideal cut ratio is consequently in
\([e^{-C_r},1]\), independent of both block lengths. Integration
gives the same \(C_r/d\) enclosure of normalized log pressure as in
[the pure calculation](pure-block-boundary.md). This does not
pretend the crude constants are numerical tools at small \(d\), or
uniform as \(r\to\infty\).

### A much smaller class beyond the finite window

Write \(q=2^{-1/r}\). Every successive individual atom satisfies
\(x_t\le C q^t\) for an absolute \(C\le 2\), since at least
\(\lfloor(t-1)/r\rfloor\) roots have finished. In a remote exterior
support with more than \(L=r+1\) coordinates keep only its \(L\)
smallest costs repeatable, leaving all others at one copy. If their
positions are \(i_1<\cdots<i_L\), the feasible price satisfies
\[
        1/b_E^{(L)}\le(L/\sigma)^L
                                  \prod_{j=1}^L x_{i_j}.
\]
There are at most \(2^{i_1-1}\) choices for the earlier skinny
factors. With gaps \(d_j=i_j-i_{j-1}\), the resulting geometric term
is bounded by a constant times
\[
       (2q^L)^{i_1} \prod_{j=2}^L q^{(L-j+1)d_j}
            \le q^{i_L},
\]
because \(2q^L=q\). Group by \(t=i_L>D\): there are \(O_r(t^r)\)
compositions. The lost single-level log price relative to unrestricted
clones is \(O_r(\sum_{t>D}t^r q^t)\), tending uniformly to zero.
Supports already of size at most \(L\) incur no approximation.
For a memory cutoff measured in root blocks the same displayed
bound is valid, since \(D\) blocks contain at least \(D\) atoms.

In particular the rank-one/two separation is **not** caused by an
intrinsic need to fatten indefinitely many coordinate pools at long
range. What is missing in the true game is a weighted legality or
loss statement simultaneously for the necessary lifted carriers,
not an unbounded-axis count in this formal law.

`bounded_axis_check.py` checks 403 exact prime/dimer cut
factorizations and 1,101 three-axis estimates on integer paths.

## A numerical size for a proposed dimer-only saving

At \(c=.61\), multiply every **dimer** row of the existing directed
rank-one/two minorant by \(9/10\), rounding downward; leave its
prime rows unchanged. `python3 dimer_haircut.py --fine --penalty .90
--require` gives exact minimum lower ratio
\[
       200084743486111017737/100000000000000000000
                           =2.0008474349\ldots>2 .
\]
The coarser mesh already passes with factor \(47/50\), ratio
\(40005022754797319883/20000000000000000000>2\).
Thus even a multiplicative *hypothetical* extra ten-percent loss
uniformly on every dimer, with no other change, does not eliminate
the formal obstruction at .61. This tests a proposed price model;
it does not bound which state-dependent changes can occur in the
real game.
