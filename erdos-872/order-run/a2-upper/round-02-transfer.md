# A2 · condition on the next root instead of multiplying scalar means

**Result (true minimax).** The same fixed-depth divisor-coupon policy gives
\[
                  L(N)\ll N/(\log(2N))^{0.545}.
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
  a further \(1/(1+4bu(1-h))\). These are different targets from the
  child-side pairs. Subtract only positive, certified savings on wholly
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
induction for \(V_2(N)\) with the stated exponent.
