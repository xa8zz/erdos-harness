# Compulsory factors give a full-board upper at \(19/32\)

**True minimax claim for blind audit.** For both starters,
\[
                    L(N),L_S(N)\ll N/(\log(2N))^{19/32}.
\]
The strategy is different from the previous \(59/100\) strategy.
A near-full exterior slot can have many compulsory factors; this
gives actual unit-budget offers at arbitrarily high total rank.
This result uses no unproved budget for the union of the majority
decoder and non-superincreasing triples.

## The new band offers

Fix one absolute band point \(t\) with normalized total capacity 1.
For a distinct-size exterior support \(E\) with \(\sum_{i\in E}a_i=t\),
strip the **locks** \(H=\{i\in E:a_i>1-t\}\). They are not a
heuristic majority: in *any* donor containing such an \(E\), every
other same-band support must contain each locked label, or its
own cost \(t\) plus the missing label would exceed 1. A locked
label occurs just once in the donor, for the same reason. All
same-band slots in the donor have exactly the same physical locks.
Let \(R=1-\sum_{i\in H}a_i\), \(S=E\setminus H\).

* If \(S\) is empty, offer 1. No other same-band support fits.
* If \(S=\{i\}\), offer \(1/\lfloor R/a_i\rfloor\).
* At residual rank two or three, offer \(1/b_R^{\mathbb R}(S)\)
  with \(b_R^{\mathbb R}=\max_{\sum a_i n_i\le R,\ n_i\ge1}\prod n_i\).
  Give zero at greater residual rank.

Condition on the common locks and divide the remaining costs by
\(R\). The [degree-at-most-three real budget](majority-decoder.md)
applies verbatim: merge any pair of non-co-occurring donor sizes
by moving all their log mass to the better one for the linear
load. All surviving real multiplicities stay at least one.
The pair-covered minimum support is a single edge by the
[additive reflection/Steiner proof](round-03-seven-twelfths.md).
Use exact singleton slack separately as there. This proves a
simultaneous unit budget at the original scale. These prices
dominate every previous smooth singleton/pair/triple price:
fixing some real multiplicities to exactly one only decreases
the optimum; taking a floor can only decrease it further.

For a finite-width band take the usual fixed macroscopic cutoff,
distinct-size separation and tag regularization. Also separate
\(a_i+\sum_E a_j=1\) and the residual floor thresholds from
equality on priced tags. These are finitely many null hyperplanes
at fixed cutoff and depth; positive terminal factors occur
once and a locked threshold repeats one factor. At a singleton
residual floor use the conservative upper integer denominator
at a discontinuity, or discard its discount on the vanishing
strip. In a limiting overbudget donor all surviving incidence
patterns are fixed. The same-band lock argument then forces
their common locks; distinct within-slot factors remain distinct
while equal-size factors of different slots aggregate multiplicities.
The exact-band inequality and arbitrarily small common damping
give the literal finite budget. Exterior/root resonances and the
two-starter robust induction are unchanged from the
[mixed worker](mixed-band-transfer.md).

## Positive transfer and the order of the credits

In `locked_transfer.cpp` rows integrate the parent, columns specify
the child. The composite types record the largest fraction in
fixed bins; dimer types additionally bin their residual ratio.
Other composite types have rank at least three. A prime type
records its residual \(u\) and a coarse bin for the *next* root
(composite, or a bin for the next prime residual). When a parent
is prepended, the children's recorded types determine the parent's
new type with no assumption of range independence.

Every shape starts with lower factor endpoints and deleted uncertain
mass, as in the earlier three-coupon certificate. On real known
subsets compute the new offer using those lower endpoints. A lock
already recognized at these endpoints stays locked; additional
true locks only strengthen a positive computed offer. At residual
rank 2/3 clamp the large factors whose balanced real counts would
be below 1, then use the ordinary equal-mass optimum on the rest.
The native price is rounded **down**, every surviving factor **up**.
On subsets using synthetic unknown atoms retain only the baseline
\(k^k\prod a_i\), \(1\le k\le3\).

There is a second upper price retaining all the child mass when
its shape intervals are wide. First use the symmetric *smooth*
baseline. A child-prime profile with next residual \(v\) is
majorized by taking the first fraction \(1-v_l\), the maximum
possible, and leaving exactly \(v_l\). For a known prime grandchild
repeat with \(1-w_l\); for a composite grandchild use two equal
halves of the residual. A child-dimer box is majorized by setting
the first partial sum to its upper endpoint, the first two to
\(1-v_l\), and merging the remaining \(v_l\). Sorting the synthetic
list if needed only increases the partial-sum majorant.
For a rank-at-least-three child with largest in \([a_l,a_h]\),
put the first at \(a_h\), fill the remaining \(1-a_h\) up to cap
\(\min(a_h,(1-a_l)/2)\) because the second crossing has not
occurred, and optionally loosen the cap to \(1/8\) for small bins.
These partial sums dominate the true sorted child; moving mass
toward larger tail atoms increases smooth survival also with fixed
parent factors.

Separately for each *actually known* subset, the true improvement
ratio is at most
\[
    \min\left(1,\frac{1+g_{\rm smooth}(\text{upper known factors})}
                      {1+g_{\rm lock}(\text{lower known factors})}\right).
\]
Its numerator is 1 at rank above three. Multiply these ratios
onto the mass-preserving smooth upper, and take the smaller
of this and the first direct upper. The synthetic atoms are
**not** given speculative integer or lock bonuses. The bounded
finite-terminal padding bill from the previous proof is unchanged:
use only smooth at invented atoms; the price ratio improvement
uses only true heads/child factors. The last two levels with
insufficient recorded children cost a fixed unrestricted moment.

Use A2's certified total and prime moments and capped root CDF
\(F_c\). The prior descending cap recursion already computes both
upper and lower endpoint arrays; when the backward step no longer
advances use monotonicity for an upper bound on the remaining
small indices. The mass of a largest-factor bin is bounded above by
\(F_c^+(h)-F_c^-(l)\). Subtract only a lower dimer integral over
wholly inscribed cells to initialize rank-at-least-three types.
Integrate the full dimer price over all possibly intersecting cells
into its own types. For the other types start at the previous
rank-four baseline \(H_4\) times their upper mass, and add the
up-rounded positive excess from rank-three cells.

## Nested high-rank savings

At an ordered prefix \(x_1,\ldots,x_j\) before the last crossing,
write \(z=1-\sum_{i\le j}x_i\). The weighted completion measure is
\(z^{-c}F_c(x_j/z)\prod dx_i/x_i\); for at least two remaining
root factors replace the cap by \(\min(1/2,x_j/z)\).

* For \(j=2\), only use the latter mass, i.e. rank at least four.
  On each wholly valid cell there is a uniform price upper \(U_2\)
  by keeping its two real heads and compressing the lower tail
  mass up to the upper cap \(\min(x_2,z/2)\). Subtract only
  downward-rounded \((H_4-U_2)_+\) times a lower mass. Else retain
  the constant \(H_4\).
* On a coarser aligned three-prefix cell let \(P\) be the minimum
  of the previous baseline values over its fine two-prefix cells,
  using \(H_4\) wherever the previous credit was absent. The
  previous baseline **still pays at least \(P\)**. Keep three real
  heads, use the cap \(x_3\) for all completions (rank at least
  four) and additionally \(\min(x_3,z/2)\) for rank at least five.
  Call their upper prices \(V_1,V_2\). Charge the decrease first
  from \(P\) to \(\min(P,V_1)\), then to \(\min(P,V_1,V_2)\) on
  the smaller mass. This never spends an old credit twice.
* Repeat on a further aligned fourth-prefix grid for ranks at
  least five/six. Use the minimum of the two-prefix baselines
  **and** the three-prefix baselines for rank at least five over
  the coarse cell, including the old fallback where a previous
  cell was not used. The four known factors may now have a true
  rank-four exterior offer when enough locks are recognized.

All savings use only fully ordered cells with no premature crossing,
the lower residual mass after truncation, the upper allowed atom
cap, lower capped CDF and lower \(z^{-c}\), and the largest coordinate
denominators. A unit of upper fixed-point slack is removed before
subtracting high-root credit. The underlying \(H_4\), mass primitives
and the final two-opening transfer have the same enclosures as in
the [audited predecessor](round-03-59.md).

## Reproduce

```sh
python3 locked_transfer.py 19/32 --grid 1440 --bins 72 --types 6 --cap-grid 24000 --memory 3 --third 360 --dimer-bins 12 --fourth 120 --require
python3 locked_transfer.py 19/32 --grid 1920 --bins 80 --types 8 --cap-grid 32000 --memory 4 --third 320 --dimer-bins 16 --fourth 160 --require
python3 locked_offer_checks.py
```

The first exact upper ratio is
\(13007210955140910533/6510427000000000000=
1.9979044316\ldots<2\); the second is
\(328085294421825767/164429640000000000=1.9952929072\ldots<2\).
The positive integer witness is verified
entrywise on the directed matrix, so a sufficiently long **fixed**
block contracts, then the original induction closes. Separate finite
tests enumerate 13,366 integer donor loads, compare 203 actual
profile prices with the smooth-to-exact majorants, and check 480
native mixed-known/synthetic products against exact rational prices.
The particle estimates are not used by this certificate.
