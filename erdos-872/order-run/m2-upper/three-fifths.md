# A three-fifths upper for the two starting positions

At \(c=3/5\) the full-board Shortener strategy has a strictly
contracting finite block. In particular, for either starter,
\[
                 L(N),L_S(N)\ll {N\over(\log(2N))^{3/5}}.
\]
No adaptive Hamming rule, exact higher-rank integer law, particle
estimate, shifted-heavy law, or conjecture about the exponent is used.

## From a physical move to a positive matrix

Use the [mixed exterior/root worker](mixed-band-transfer.md) at each
level of a fixed block. Its interleaved sweep keeps the full root
half-draft; after the worker's largest current discounted tag mass
is removed, an arbitrary adverse move releases no greater total
mass, by the same-band unit budget. Earlier hits, premature root
entries, and unmatched boundary actions cost \(o(N/\log^c N)\)
after the fixed cutoffs. Servicing a normally entered root uses the
robust two-opening induction, so the same strategy works for both
starters.

The [integer-pair theorem](all-integer-pairs.md) gives a **single**
unit budget: strip compulsory factors, pay exact singletons and every
integer pair, retain every higher smooth offer, and retain the
stated pair-lock improvements. Only a subset of these simultaneous
offers is used to bound the transfer. The continuum law has no
mesh-dependent gift: the compact finite-support band regularization
and damping from the worker are chosen *after* obtaining a strict
sign.

The positive matrix prepends one canonical root, **before** its
root half-draft. Its 4,662 states are six high-root bins, \(48\cdot32\)
dimer bins, and \(240\cdot13\) prime/recent-root bins. Low rows use
[clipped prime/dimer quadrature](low-quadrature.md) and condition on
[two consecutive prime residuals](conditional-prime-cells.md) in
the actual previously truncated word, not in the artificial matrix.
The smooth degree is seven there. High rows use the independent
[ordered last-pair chart](quotient_chart/v2/README.md).
In the refined test only, use the narrower prime-profile upper and
replace the old disjoint rank-\(\ge5\) tail by the smaller of the
old and new estimates in each high bin. These are upper row
replacements, not an addition of discounts computed on a different
optimizing configuration.

With the v2 high rows alone the maximum positive-vector ratio is
\[
 {60115506255267880925256328549\over30068959851997238000000000000}
                  =1.9992545985\ldots < 2 .
\]
The refined rows give
\[
 R={13457427570007428899886731596721\over6733334164840202402000000000000}
                  =1.9986276101\ldots < 2.
\]
The [integer witness](three-fifths-witness.json) for the latter
has every entry positive; the replay checks its metadata and
\(\max_i(Aw)_i/w_i=R\) with integer/rational arithmetic. Submultiplicativity
gives rate at most \(R\). Missing terminal histories cost a fixed
number of unrestricted moments; terminal mass padding through each
fixed maximal degree \(K\) costs \(O_K(z)\) at residual mass \(z\),
as in the [earlier transfer](locked-upper.md). Thus a sufficiently
long **fixed** block has normalized rate below one after the
\(2^{-d}\) root draft. Choose cutoffs, narrow bands, and damping
to fit this strict margin and close the robust induction. No limit
interchange with a growing \(N\)-dependent block is needed.

## Reproduction

Run from this directory, using a fresh low-cache path. The first
command generates all low rows and already proves the simpler v2 sign.

```sh
python3 locked_transfer.py 3/5 --grid 5760 --bins 240 --types 6 \
    --cap-grid 24000 --memory 12 --dimer-types 48 --dimer-bins 32 \
    --pair-locked-smooth --clip-dimer --fast-low --low-degree 7 \
    --prime-split 2 --memory-split 2 --integer-pairs \
    --high-chart quotient_chart/v2/highrows-v2.json \
    --low-cache /tmp/three-fifths-low.gz --require
python3 assemble_chart.py /tmp/three-fifths-low.gz \
    quotient_chart/v2/highrows-v2.json \
    --fine quotient_chart/v3/highrows-v3-prime-fine.json \
    --tail quotient_chart/tail3/rank-ge5-rows.json \
    --witness-in three-fifths-witness.json --require
```

The SHA-256 of the low-row text (excluding the build stamp and six
replaced high rows) is
`e57d3ecedcf7439a93bf51ab513559f48eef5a8b6d843703a76b88769b8088d7`.
The larger high/lower grid ratio is a strict result on its own; for
comparison, the refined but smaller `2880/144` grid gave
\(2.0010271044\ldots\), which does not certify contraction.

## A strictly larger explicit exponent without another mesh

Write \(J_d(c)\) for the unhalved \(d\)-root continuum integral. The
canonical root variables are independent before discounts. Each
path receives a single \(c\)-independent product \(0\le P_d\le1\)
of the physical prices. At \(3/5\), the transfer gives
\(J_d(3/5)\le C R^d\); at \(9/10\) the unrestricted root moment
is \(<21\), hence \(J_d(9/10)\le21^d\).
Hölder applied to these **same true paths**, not to matrix entries
whose conditional histories were changed, gives
\[
 \limsup_d J_d((1-\theta)3/5+\theta\,9/10)^{1/d}
 \le R^{1-\theta}21^\theta .
\]
At \(\theta=7/24000\), \(21^7R^{23993}<2^{24000}\) by integer
comparison. Thus the same physical upper holds at
\(c=48007/80000=0.6000875\). The inequality \(u\le1/2\) alone
cannot make an upward exponent change.

```sh
python3 - <<'PY'
from fractions import Fraction as F
from global_triples import euler_box, interval, omega_cells
_, v = interval(F(9,10),10000,9,omega_cells(10000,9),euler_box())
assert v < -1 and v/(1+v) < 21
R = F(13457427570007428899886731596721,6733334164840202402000000000000)
assert 21**7 * R.numerator**23993 < 2**24000 * R.denominator**23993
PY
```
