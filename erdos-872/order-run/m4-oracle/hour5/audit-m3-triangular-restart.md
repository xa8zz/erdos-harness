# Blind audit: the strict 13/20 lower holds on the actual game

**PASS on M3 `301380b` and `a5b45a1`.** For some fixed \(\varepsilon>0\),
both original starter lengths satisfy \(L_i(n)\gg n/\log^{13/20-\varepsilon}n\).
Together with the audited 0.59 upper and starter equivalence, both
common lower and upper saving exponents lie in \([.59,.65-\varepsilon]\).
This is not an exact exponent or a proof that the exponents converge.

## Static pressure, rebuilt

In units of the residual before the new smallest pivot, earlier high
\(l\) has size \(a_l=(1-v_l)/P_l,\ P_l=v_1\cdots v_l\), with nearest
gap first. A strict capacity ratio \(r=(1+\sum_{l\in M}a_l)/(1-u)\)
admits \(B-1\) pivot labels for \(B=\operatorname{bitfloor}(\lceil r\rceil)\).
At integer \(r=2^j-1\) that is **not** the larger group
\(\operatorname{bitfloor}(1+\lfloor r\rfloor)\). M3's code's `−1`
implements the strict direction. One group incurs one hole. Group by
**present minimum**, sum the omitted-larger-mask holes there, and only
then take the pivot half. No first-omitted product or independent
mask hypothesis is interchangeable with this operator.

For farthest omission \(l\ge4\), half the \(2^{l-1}\) masks also
omit its predecessor. The one-hole bound \(1/B\le2/r\) and
\(a_l+a_{l-1}=(1-v_lv_{l-1})/P_l\) give total far charge
\[
 8(1-u)P_3\sum_{l\ge4}2^{l-4}(v_4\cdots v_l)
       [(1-v_l)^{-1}+(1-Tv_l)^{-1}].
\]
It covers **all** older ranks and gives the stated scalar transition.
Padding absent gaps and starting with nonnegative artificial tail only
worsen the guarantee; the empty physical history is allowed. Rounding
history gaps and the tail up, the new digit down, or discarding an
over-cap transition gives a minorant. In the archive the mass of a
row is below \(3\cdot10^9\) and the witness is at most \(10^9\); the
integer dot products fit. Floor/cube calculations use 128 bits.

* The original program returned exactly \(1002828834000/10^{12}\) at
  row 1135532, with 1,029,891 positive states. Independently reversing
  the positive graph gives distance counts to a terminal-safe state
  \(902035,102084,23553,2219\), hence maximum distance three.
* `triangle_grid.py` and `triangle_integer.cpp` construct another
  directed operator: 256 integration tiles instead of 128, one
  common exact rational denominator for every recent omission sum,
  a different scalar boundary convention, and an integer-only
  witness from seven normalized matrix actions. Its worst row
  1121571 is **\(100361615166666/10^{14}>1\)**; 259,167,420
  positive tile contributions, 902,035 safe of 1,030,250 positive
  states, all connected within three. This is a separate sign,
  not just the archive's floating witness replayed.
* `triangle_finite.py` explicitly enumerates the actual omissions
  on 3,580 rational histories plus 156 strict dyadic cliffs.
* One explicit static compact tilt: discard \(u<10^{-40}\). Even
  with the archive's \(10^9\) witness ratio the relative row loss
  is \(<2\cdot10^{-5}\). Lower \(c\) to \(0.64998\); the remaining
  weights retain at least \(10^{-1/1250}>1-3/1250\). The row ratio
  stays \(>1.0004\). This number is **not** claimed as the exact
  exponent after the other game-level transfers.

## Physical clock and actual bundle legality

At each chosen prefix the next majority high is \(>(1-T)R\), while
its entire omitted projection has log \(\le TR\). At the first
omitted majority no remaining label can pass that test. Two different
possible virgin highs cannot appear together in a child's carrier.
An attack naming one high can harm only that child; one missing it
belongs to the prephase, not one reply per open child. Outside turns
are deferred. A down request is a virtual credit, an up request is
**never** used as a supporting guard.

At a node the attack's exact fixed values, occupied bins and
minimum-pivot cell identify its service item. Active virgin groups
can respond to a multi-pivot hit by omitting one attacked pivot and
claiming **the others together** in that cell. A prior exclusion
already contained in the request is paid separately. Proper support
is strictly below the active nominal-product band. An inactive hit
to a future microtype of product \(p\) gets one different frontier
item of product \(\le p/Y^\theta\); P either consumes it for real
or discharges it virtually before another actual S action. Empty
ghosts need no turn. Productive items inject into original skinny
integers at that node. Thus there are \(O(p/Y^\theta+1)\) such hits
of the specified type, each costing at most \(x/p\) completions.
A prehit to a whole next high is bounded by that high's own raw
completion count and the \(x^{T+o(1)}\) prephase census, not the
possibly much smaller number belonging to an arbitrary mixed product.
The unmatched local opener is separate.

To test heredity, follow a putative S divisor to its first missing
fixed high. With unchanged minimum the new fixed product contains
the old one. Pure dyadic cells nest; for mixed cells full physical
width is nonincreasing. Across old mixed to new pure, the newly fixed
old high costs \(>2\tau X\), the entire later pivot costs
\(<\tau X/2\); the lost capacity pays more than the extra **one**
pivot needed to fit the whole formal \(k_{\rm new}+1\) group, not
just its occupied count. Left-aligned powers of two nest at either
bin edge. A changed smaller minimum uses at most one old pivot.
Each viable label had an original supporting completion in that old
assignment; all such labels of one old cell were protected by a
**single actual request**. Thus this S divisor was down, impossible,
or contains a recorded exclusion. Separate singleton guards, star
degrees and marginal histograms would not prove this. The containing
guard need not have an original target with several copies of its
minimum bin.

## Two different ends of the ledger

At the mandatory draft, for fixed larger identities all masks with
this minimum have already been settled. Their common formal survivor
count is at least \(g_hm\), regardless of smaller labels. Trim first,
then pair adjacent sorted nonnegative signed **row** values, using
zero ghosts or dropping negative whole rows. The sum of the cheaper
mates loses at most half one maximum in the bin; selections occupy
at most \(g_hm/2\) places. An inherited ban ending at \(h\) deletes a
whole row with *booked* prospective mass \(2^{-(D-h)}WG_{h+1:D}\);
this is not claimed to upper-bound its raw physical score. The row
fixes no smaller coordinate. Its remaining halves give price
\(2^{-D}WG_{h+1:D}\), without damaging sibling guards. Old arbitrary
low debts get all the halves and **none** of the \(g\) discounts.

A new mixed bill at first missing high \(h\) has \(2^{D-h}\)
smaller-high masks and \(2^{a-i}\) old low supports of each minimum
\(i\). The full old cell count per bin member is at most
\(K s_i/(Xx_h)\), including the last partial cell. Replace the
maximizing pivot by its whole fine bin; only bin-stable future gross
and future upper bills receive the earlier \(G_{1:h-1}\) cap. No
arbitrary realized signed debt is averaged by a \(g\). Expanding the
actual masks gives precisely, with \(b_h=2u_h/g_h\),
\[
 \kappa\le {Kz\over4(1-T)}\sum_h\prod_{v=h}^{D}b_v,\qquad
 z'={z\prod b_v+\sum_h[2(1-u_h)/g_h]\prod_{v<h}b_v\over1-\kappa}.
\]
The opposite orientations matter. Pricing a lost high at raw \(W\),
or suppressing an inherited debt by a conditional \(g\), does not
give this update.

## Uniform restart and transfer

Under the compact positive-witness Doob law, \(g_{\rm low}\le g_h\)
on every allowed path, so for **any** deterministic segment, conditional
on its starting past, \(\mathbb E\prod b_h\le(\max f/\min f)q^\ell\),
\(q=(\int_0^T u^{1-c}du/(1-u))/\lambda<.57\). This pays suffixes
by conditioning at each suffix start, not by reversing the chain.
The prefix sum's additional coefficient is uniformly bounded. Markov
on the two sums and on the exponentially small full product leaves
fixed positive probability at each sufficiently large deterministic
bulk length \(m\). The bounded positive connectors cost a fixed
factor. The last arbitrarily small positive safe digit has
\(a_D\le16,\ b_D\le16\eta_0\). Pick \(M\) after bounding the large end
but before picking \(\eta_0\). Uniformly for all incoming \(z\le M\):
\(\kappa\le1/4\), numerator at most \(M/8+M/2\), hence
\(z'\le5M/6<M\). The initial singleton has \(z=2\).

Cells have positive fixed compact digit range. There are four
connector lengths and \(O(m)\) unit-width preterminal shrink slabs.
One fixed length/slab retains tilted mass \(\gg\lambda^m/m\), so
choose *one* large finite \(m,D,\tau\) once, not afresh per restart.
The slab forces every high \(>2\tau X\) and the low total
\(<\tau X/2\). Strict thresholds hold on a finite union of interior
rectangles after removing the finitely many null capacity cliffs;
good-event limits can be slightly relaxed inside the numerical
margins. The reversed inner-to-outer Jacobian really gives
\((X/A)^{-b}\prod ds_h/s_h=\prod u_h^{-c}du_h/(1-u_h)\) with
\(b=1-c\). Bounded increments give a strict \(b'>.35\); uniform
Mertens on fixed log-ratio rectangles transfers the mass without
assuming PNT for microscopic bins. Fixed arity and one total-rank
pigeonhole remove path ambiguity. Summing local early losses over
the unique sorted suffix divisors costs \(nY^{-\theta+o(1)}\) times
logarithmic factors; shell errors, bin trims and unmatched replies
are \(o(n/\log n)\). The final separately drafted prime has earlier
log sum \(A=o(\log q)\) and \(E/(W\log q)=o(1)\). Actual upper-half
targets lie in the true downset. The already audited endpoint bridge
uses the same starter and loses only \((\log n)^{o(1)}\).

`triangle_routing.py` verifies 189,056 canonical projection/frontier
cases and two literal integer-game histories at \(N=1549571792456577201\)
with old/new widths 16/4. `triangle_sewing.py` expands 180 exact
mask/charge accounts and 240 hostile conditional signed trees (199
nonzero pair errors). These stress the proof; none substitutes
policy play for a minimax bound.

```
python3 triangle_grid.py > /tmp/triangle_grid.h
c++ -O3 -std=c++20 -Wall -Wextra -Werror -I/tmp triangle_integer.cpp -o /tmp/tri
/tmp/tri
python3 triangle_finite.py
python3 triangle_routing.py
python3 triangle_sewing.py
```
