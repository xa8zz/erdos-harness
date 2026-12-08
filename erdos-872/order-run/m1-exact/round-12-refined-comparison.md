# Refinements for the negative-pressure direction

These are further one-sided comparisons. The already strict
standard signs and source replays are in `round-12-two-sided-crossing.md`.

* **Dimer relative bank.** For a proper nonempty old dimer mask,
  at most two copies of its larger axis or three of its smaller
  axis can occur (\(a>1/3,\ b>1/4\)). At each of these integers
  \(n\), enclose \((1-na_i)/u_H\) on the original primitive.
  In the native coordinates this is \(C(s)/u+L(s)\), with
  \(C,L\) affine in the shape coordinate \(s\); its extrema
  are obtained at the four corners on every native piece.
  Intersect its normalized offers with the old absolute ones.
  For a free terminal charge compare
  \(C_{\rm abs}/(C_{\rm abs}+u_Hu_Y)\) and
  \(C_{\rm rel}/(C_{\rm rel}+u_Y)\) in their *own* units.
  Do not convert a relative free cap to an absolute upper
  using a *lower* cell endpoint for \(u_H\). Mode 6 combines
  these offers with the high-neighbor/full-residual mode 5.
  On a matched 2,180/1,764/46 test at `.601`, modes 5 and 6
  give respectively `2.007321704` and `2.007021356`.
* **Clipped high-bin mass.** In reverse shape coordinates,
  \(a_1=1/t_1,\ t_1=2+s_0(t_2-1)\). For a particular
  largest-axis bin \(j/12\le a_1\le(j+1)/12\), intersect
  the primitive's \(s_0\) interval with
  \([(12/(j+1)-2)/(t_{2,\rm hi}-1),
    (12/j-2)/(t_{2,\rm lo}-1)]\); at \(j=0\) use no upper
  restriction. This upper projection of the true slice is valid
  for every deeper coordinate. The old separable density
  majorant is constant in this first mesh coordinate, so its
  old integrated mass times the conservatively rounded interval
  fraction suffices. `python3 check_clipped_high.py` checked
  108,000 exact rational conditional lengths on 2,832 primitives
  (963 split). `make_clipped_high.py` is a source producer for
  the finer `.6015625=77/128` physical chart.
* **A same-class high moment.** `highshapes-banked-90.gz` is the
  1,598-class `9/10` upper with no fixed successor atoms and all
  future singleton mass. It still retains each old intrinsic
  coupon. `python3 make_refined_shapes.py uniform90 OUT.gz`
  reproduces it. A true profiled high coefficient \(m\) at
  \(c>s\), its old `.601` cap \(d\), and its *same type's*
  uniform `.9` cap \(h\) obey \(m\le d^{1-t}h^t\),
  \(t=(c-s)/(.9-s)\), and \(m\le h\) by monotonicity.
  `lift_banked_profiles.py` checks all 1,598 type definitions
  before lifting. With \(k=\lceil\log_2(h/d)\rceil\) and
  \(h>d>0\) use \(d/(1-7kt/10)\) if its denominator is
  positive: \(\log2<.7\) and \(e^v\le(1-v)^{-1}\).
  Independently generated rank-5/6/7 dyadic direct rows replace
  their `.601` counterparts. SHA-256 of the uniform table:
  `2dd58f52f8ab148b971eeb96d98a6fee4dc11f59b0ca92e4eb8eaa037380144f`.
* **One positive vector, several lower Mellin radii.** After the
  first exact ratio, further one-sided discounts can be applied
  to each positive low atom row and each high aggregate/type
  cap. The positive test vector and the geometry need not be
  recomputed: each ratio is separately checked in integers.
  `M1_EXTRA_MELLIN_DELTAS` denotes **additional** decreases
  relative to the first checked radius, not changes relative
  to the source exponent.

None of these local or pilot bounds is by itself a second
crossing or an independent audit of the game transfer.
