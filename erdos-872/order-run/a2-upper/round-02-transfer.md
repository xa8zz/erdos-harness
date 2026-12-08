# A2 · condition on the next root instead of multiplying scalar means

**Result (true minimax).** The same fixed-depth divisor-coupon policy gives
\[
                  L(N)\ll N/(\log(2N))^{0.551}.
\]
The numerical test is an entrywise rigorous nonnegative matrix bound;
neither the strategy nor the conclusion assumes a random opponent.

Write \(u\) for the parent's top-root quotient exponent and split nodes
into types: one composite type \(C\), and prime types \(P_j\) according
to the quotient exponent in a fixed partition of \((0,1/2]\).
In the relative view of a parent, prime factors of the **child-side**
part of the terminal tag have total log mass \(u\) in the idealized
zero-leaf-mass limit. If the child is composite, every such factor is
\(\le u/2\). If its top root is prime and has local quotient exponent
\(v\), one factor has size \(u(1-v)\) and the others total \(uv\).

* For a **prime parent**, all child-side factors are visible and their
  pairs are affordable since their total is at most \(1/2\).
  For child \(C\), its prime contribution is at most
  \(1/(1+u)\), also at most \(e^{-j\log(1+1/j)u}\) if each size \(\le1/j\).
  The pair-cost sum is at least \(u^2\) since each size is \(\le u/2\);
  this multiplies the survival bound by \(e^{-0.89u^2}\).
  For a prime child with \(v\in[l,h]\), the whole price is at most
  \[
    H(u;[l,h])=\min\left\{\frac1{1+u},\
    \frac{\lambda(u(1-h))}
     {(1+ul)(1+4u^2l(1-l))}\right\}.
  \]
  The numerator bounds the leading prime coupon, \(1/(1+ul)\) bounds
  the remaining prime coupons, and the last term takes pairs of the
  leading prime with all remaining primes, using \(v(1-v)\ge l(1-l)\).
* For a **semiprime parent** with log-primes \(a\ge b\), retain their
  two prime coupons and apply the preceding child-side bound. Add
  disjoint cross-pairs between factor \(b\) and all small remaining
  factors: \(b+u/2\le1/2\) since \(a+b+u=1\) and \(b\le a\).
  Thus use an extra factor \(1/(1+4bu)\) for child \(C\), or
  \(1/(1+4bul)\) for child \(P_j\). In the latter case, if
  \(b+u(1-l)<1/2\), the leading prime also pairs with \(b\), giving
  a further \(1/(1+4bu(1-h))\). The larger \(a\) similarly pairs with
  the small tail when \(a+uh<1/2\), and with the leading prime when
  \(a+u(1-l)<1/2\). These are different targets from the child-side
  pairs. Subtract only positive, certified savings on wholly
  valid semiprime boxes from the divisor-coupon composite upper row.
* For parents of rank at least three, keep the previous upper function
  unchanged. No discount just computed is added to this class.

For finite-depth relative leaf mass \(z\), the disappearing factors
are all in the child-side remainder, not in a retained parent or child
root. Each reciprocal denominator loses at most \(e^{O(z)}\), and the
bounded quadratic pair-cost exponents have the same property. Thus the
finite-depth error factors still have bounded product. The last step,
which has no child, uses the plain bounded \(M(c)\) moment.

Let \(B_{ij}\) be the integral over **parent** type \(i\) of its upper
price knowing child type \(j\), against the parent one-step \(c\)-weighted
measure. The product-kernel argument of the layer note now gives an upper
of the form \(\mathbf 1^{\!T} B^{d-1}v_0\) for the block, apart from
the bounded-depth-loss product; the terminal vector \(v_0\) is bounded.
Thus a strictly positive \(v\) with \(Bv<2v\) suffices. All inequalities
are in the upper-bound direction, even though the matrix labels use a
future child type: the *strategy* prices the known finite list of
terminal tags up front, while the type appears only in the arithmetic
bound on the available coupons for that terminal tag.

`transfer_certificate.py` constructs an entrywise upper enclosure:
prime rows integrate cellwise maximum prices against an upper enclosure
of \(\int u^{-c}/(1-u)\,du\) on each cell (including the integrable first
cell); the composite row subtracts lower semiprime savings from its former
upper bound. Floating point merely proposes a positive vector; the final
maximum of \((Bv)_i/v_i\) is checked as a rational number for an integer
\(v\). For

```
python3 transfer_certificate.py .545 --prefix-grid 660
```

the certificate has maximum ratio \(<1.999831\). Its 13 types are one
composite and 12 equal-width prime-quotient bins. This closes the block
induction already at exponent \(0.545\).

## Reaching exactly \(0.55\)

The stronger native prefix enclosure `rich_prefix.cpp` retains the
preceding proof and includes four refinements. All arithmetic is directed
integer rounding (`__int128` intermediates); the small transcendental
tables are the preceding Python enclosures.

* For a known prime \(x\), if not all remaining factors form affordable
  pairs with \(x\), a guaranteed mass is still
  \([R_{\min}-\lfloor R_{\max}/(1/2-x_{\max})\rfloor T_{\max}]_+\).
  Indeed at most that many factors (the integer under the floor) can
  be too large and each costs at most \(T_{\max}\). On this available
  mass \(s\) the group has price at most both \((1+4xs)^{-1}\) and
  \(e^{-0.89\cdot4xs}\).
* For remaining cap \(T\), the squared mass is bounded above by
  \(jT^2+(R-jT)^2\), \(j=\lfloor R/T\rfloor\), by filling one slot
  before the next. This strengthens the lower sum of remaining-pair
  costs. The difference from \(R^2\) is nondecreasing in \(R\).
* Eligible **quadruples** with a known majority \(x\) have cost
  \(24x\,y_1y_2y_3\), at most \(24(1/8)^4<.01\). If \(x\) exceeds the
  sum of the other known factors plus the appropriate multiple of \(T\),
  and that whole group fits below \(1/2\), collect the coupons for
  two known others and one remaining factor, one known other and two
  remaining factors, or three remaining factors. Their total costs
  are at least \(24xyzR,\ 12xyR(R-T)_+,\ 4xR(R-T)_+(R-2T)_+\)
  respectively. The last two use sequential sampling of different
  factors: \(t!e_t\ge R(R-T)_+\cdots(R-(t-1)T)_+\). Each log saving
  is at least \(0.99\) of its cost. These groups do not overlap any
  of the earlier pairs/triples.
* Increases in resolution only include wholly valid cells. An integer
  positive vector verifies the final matrix bound; no eigensolver
  roundoff enters the sign test.

Run

```
python3 transfer_certificate.py .55 --rich-prefix --prefix-grid 3000 --cap-grid 30000 --grid 3072 --bins 48
```

At \(c=.55\), lower savings are \(0.0311892215251\) and
\(0.1893592127552\) on rank-three and higher-rank prefix boxes. The
remaining unconditioned composite mass is at most \(0.367254874237\).
Even *before* the extra optional pairings with \(a\), the 49-type
certificate gives maximum ratio \(<1.998906\). The stronger entries
cannot increase the true transfer multiplier; rerunning with both gives
the directly certified maximum ratio \(1.997069139689\), rounded at the
last digit.

One finer run, without any change to the inequalities, certifies
**\(c=0.551\)**:

```
python3 transfer_certificate.py .551 --rich-prefix --prefix-grid 4800 --cap-grid 48000 --grid 4608 --bins 96
```

The rank-three/higher-rank prefix savings are at least
\(0.0315022979858\) and \(0.1916916440062\), leaving unconditioned
composite mass at most \(0.366775786314\). The 97-type witness gives
maximum ratio \(<1.999408114<2\). A coarser 61-type enclosure at the
same exponent gave \(2.0015282\); that was inconclusive, not a refutation.

**Either starting order.** The robust \(V_2(N)\) bound is enough for
Shortener-first as well. Shortener plays 2 on her first ordinary turn;
interpret this and the following ordinary Prolonger move as the robust
Prolonger's two consecutive opening selections on \([N]\), with no
erasures. The next turn in both games is Shortener's, and vertex 1
has already been blocked. Thus the same robust policy bounds all
remaining play; both first selections were counted. Prolonger-first is
the usual embedding with one opening selection. In particular both
ordinary lengths satisfy the displayed asymptotic upper bound.
