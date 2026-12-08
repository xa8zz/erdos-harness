# End products and local prices on the closed bin family

There are two separate comparisons. The cost to concatenate base
letters must be bounded **before** choosing the Hamming rank. The
cost to control partial products of an already fixed closed letter
can be enormous as a function of that letter. It must be independent
of the number \(k\) of repetitions.

## Use a single prefix code and immutable seams

For definiteness use the M3 `6eb4468`/`58e8dd9` code: an ordinary
head is one token unless it is a prime in the tiny trigger interval.
In that case finish the token at the first complete residual below
\(q\), measured after the trigger. This is the same local crossing as
in [output-clock](output-clock.md). The fixed-token-number alphabet
in [q-token-audit](q-token-audit.md) is an alternative; the two
clocks are not simultaneous restrictions. Score the marked mode
only at a sparse list of token ordinals. After the rank and trigger
interval are fixed one may make that spacing as large as necessary
before choosing the long letter.

Use the code-record past proxies of `58e8dd9` at the gate and at
the letter end. On promotable tokens take the maximum of the
actual and possible standardized total rank, likewise for the
token \(J\)-product. The total rank of the four-head marked
window is at most two more than that of *any* foreign window
carrying its full pinned tuple (it also needs positive outside
mass). Thus at an eligible trigger one may safely inflate its
actual rank by this fixed integer for the purposes of the
pre-law moment estimate. Nontrigger tokens get no such fixed
rank surcharge. The trigger's raw and exponential-rank weighted
mass can be made arbitrarily small. Use the larger proxy before
any edit, not a charge each time the same window is edited.
Ranks across a token boundary meet the bounds of at most three
tokens. A raw-head distance to a cut is at least the number of
complete intervening tokens. The rank slope per token may be
chosen arbitrarily small. Hence every possible substituted
letter has the physical three-head end slope
\[
      r_j+r_{j+1}+r_{j+2} \le K_1+(d_{\rm end}-j)/2
\]
at its end, with a fixed \(K_1\) chosen at the initial record
quantile. The beginning is protected too: put two ordinary
nontrigger primes at the front of every letter, with normalized
residuals in fixed small intervals. The first is small enough
to turn the preceding terminal angular clearance into a strong
cut; choose the much tinier trigger disjoint from both intervals.
These are two actual heads, with their own after-halves and
bounded future cross price, not free token separators. Each
beats all later mass, so prepending them creates no delicate
interior angular cancellation. Avoid potential edits near either
letter end. The reset raw price and ordinary cross-seam bound
are fixed before the mark rank.

On any concatenation the same slope holds at the chosen seam
against the **whole** earlier prefix: a head from an older
letter has only become farther from that cut; three-head sums
straddling its own letter end use the fixed boundary ranks.
The unrestricted M4 ancestor estimate used in M3 `977652c`
charges all new ideal masks crossing this cut at most
\[
        D_0\ \le\ C\sum_{j\le d_{\rm cut}}
        2^{r_j+r_{j+1}+r_{j+2}}\,2^{-(d_{\rm cut}+1-j)}
                    =O_{K_1}(1).
\]
The adjacent cases use the whole-parent bound. This estimate
does not charge one \(D_0\) for each *old* seam when bounding
all incoming effects into one segment. Charge them all at its
one left boundary.

## An edit cost is per distinct window, not per graph step

At the ordinary critical crossing the two fractional directed
moments in M3 `977652c`,`58e8dd9` give high mass to code-record
words for which both isolated products
\(\prod J_h,\ \prod b_h^\star\) are at most
\(\exp(-dn)\), with fixed \(d>0\) and \(n\) code tokens;
\(J_h=3^{r_h}u_h,\ b_h^\star=2^{r_h}u_h/g_h^\star\).
Keep these seed words as well as the end projections and a
positive mass of adapted marked occurrences. One may insert
the preceding two prime heads at constant cost. To bound
growth on the original saturated family, compare **each final
word** with a seed which reaches it.

For a changed window the whole shrink is identical, the
rank increase is bounded, and the worst local log energy
increase is at most a finite \(D_r\) independent of \(n,k\).
For this last coarse estimate use the whole standardized
intrinsic-positive cost, not a seed-average bound on a bad
endpoint strip. The marked core has fixed arity and a fixed
finite price. Missing-prefix masks from its core to any
post-core suffix have summable price by the tiny-\(v\)
multiaxis estimate; missing the final pad has its own
ordinary small-relative-residual bound. The incoming reset
and new majority are rank one. On the eligible pre-reset
history the three-rank ancestor estimate charges all older
newly exposed terms by a constant. Full-prefix masks using
only the unchanged outside suffix keep their prices. If
using energy including the after-halves, use
\((\#\mathrm{atoms}-\#\mathrm{heads})\log2+F_{\rm all}\);
the bounded stopped window also gives a finite \(r\)-only
bound on its head-count change.

One can make this comparison in left-to-right order using
the final shapes at all earlier changed windows and the
original shapes at all later ones. A changed site's incoming
prefix is now its final prefix. Its conservative rank/\(K\)
gate was good when the site was last changed and is still
good, by the monotone envelope; the price bound allows
*any* following suffix. The intermediate comparison words
need not pass the angular restriction: this is an *upper on
their nominal energy increment*, not a claim to play those
intermediate words. Earlier changes keep the exact local
exits and leave the as-yet-unchanged coordinate sets
available. Thus each changed site is charged at most once,
even if the finite support graph has cycles among its sibling
versions. The \(D_r\) cost includes any fixed worst angular
strip exceptions needed for drift, not for the local
log-aperture comparison.

With spacing \(L_{\rm mark}>8(1+D_r)/d\) (and as large as
the angular proof requires), every final whole letter still
contracts both isolated products exponentially in \(n\),
after choosing \(n\) large. These drift charges do **not**
have to fit inside the tiny positive Hamming gain. The
positive mass lower uses the seed, not hypothetical
discounted costs of the entire expansion.

For any \(m\) consecutive whole letters, the product of
the actual ideal minimum-pivot \(b_h^\star\)'s evaluated with
their full older high history is at most
\[
       \exp(-dnm/2+D_0m).
\]
With internal coupons already priced in each letter, every
remaining minimum-pivot coupon starts across one of its
preceding seams. Those starting to the left of the whole
segment also cross its first seam. Overcounting all such
coupons at those \(m\) cuts only raises this upper. Thus
the estimate holds for every contiguous segment, not only
one long word measured at its two ends. Partial letters
cost a finite compact-letter prefactor; the prior-cost
factor remains bounded by the same single seam argument.

## The far replacement in the *actual* common after-price

For fixed letter, choose \(H,C\) as in
[two-sided-stock](two-sided-stock.md). On a safe whole macro
all its genuine high profiles are in one permanent band.
True pure near offers can therefore use the unrestricted
integer optimizer. A one-minimum far offer has hole price
\(e_S\ll x_{\min}/(t_jR_{j-1})\) at its first omission
\(j\). The physical raw sieve at a pivot is one minus the sum
of its far holes, not the product of their individual fractions.
At any fixed interior cut the sum of all far \(e_S\) crossing
that cut is \(O_{\rm letter}(\vartheta^H)\): if both the first
omission and the minimum are in the \(H\)-letter neighborhood,
the compact ratio is below \(C\), so the row is near. Otherwise
use the backward or forward geometric tail. The same proof
for a pivot uses the current one-head term, or covers it by
the two neighboring complete cuts. Within a compact head all
supports are near when \(C\) is sufficiently large. Increase
\(H,C\) after fixing the letter until the sum at every pivot is
less than \(1/4\) and the total per-letter substitution of
far prices for ideal prices is less than any prescribed fixed
log margin. The end reset's own pivot remains comparable to
its entering budget even when the *following residual* is
very small; no \(1/u_{\rm reset}\) is necessary here.

In particular the physical far factor is positive and
\[
 -\log(1-e_{\rm common}-e_{\rm extra})
          +\log(1-e_{\rm common})\le 2e_{\rm extra}.
\]
This is needed to compare **conditional** marked/foreign
prices; simply cancelling products of far groups as though
they were individual coupons is wrong. In the marked/foreign
comparison make the common suffix its ordinary book with
the entire earlier prefix selected. Additional old-cross
masks omitted by the foreign upper can only reduce survival:
the physical combined far price is no better than the
product of the corresponding ideal unconstrained coupons
(\(1-\sum e\le\prod(1-e)\)). In the marked lower, all
close pure masks are genuine unrestricted near masks. The
extra far-hole sum of all masks touching the window or
crossing its two boundaries is \(O(1)\) by the preceding
cut estimate; masks contained wholly inside the compact
window are near. Thus one loses only a fixed multiplicative
factor relative to the common suffix. This is not an
\(O(1)\) deduction at *every head of the suffix*. Old
incurred prices remain on their separate signed book.
The whole finite macro positive per-atom haircut can be
kept above a fixed constant by choosing \(\omega\) after
its actual total maximum atom count is known.

Taking the physical far approximation error per letter
smaller than the drift margin preserves a bound
\(A_* b_*^m\), \(b_*<1\), for **every** contiguous segment
of \(m\) letters, with finite end partials. The marked
positive coupons are at least the ordinary ones (choose
each local positive multiplier so the combined coupon
does not exceed one). The geometric bound thus applies
to their \(b\)'s as well. All isolated coefficients in
\(S_D,T_D\) are bounded on the eventual fixed compact
alphabet. The exact prefix and suffix product expansions
then give uniform end sums, independent of \(k\). A final
ordinary reset of relative size \(s\) has bounded own
price by the above endpoint argument, so attenuates
\(T_D\) and the whole \(b\)-product by \(O(s)\) while
preserving bounded \(S_D\). The finite high-only
supplement of [the voucher](priced-high-ban-voucher.md)
multiplies only the new \(S_D\) coefficient. This fixes
the debt cap and \(s>0\) before the large repetition
count; \(k\) can then pay the reset mass and the finite
first/last \(H\)-letter omission.

This is an end-product and conditional-price calculation,
not a substitute for showing that the augmented signed
worker actually earns its local tagged payments.
