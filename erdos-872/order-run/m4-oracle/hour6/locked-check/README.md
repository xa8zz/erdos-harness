# M2 `baf73aa` directed transfer at \(19/32\)

**Numerical transfer passes.** The submitted 1440 and 1920 grids both
reproduced exactly: maxima \(13007210955140910533/6510427000000000000\)
and \(328085294421825767/164429640000000000\), respectively. A third
1680 grid gives \(1.9966650543\) with the submitted analytic inputs.

A separate 525-state reconstruction changes the Buchstab moment solver,
primitive root comparisons, capped CDF quadrature, high-prefix product
rounding and signed prefix rebate accumulation. It uses the 1680 mesh
and **does not spend any fourth-prefix credit**. Its exact maximum is
\[
 4463251926730819033/2234147500000000000=1.99774273038410\ldots<2
\]
on row 82, from a strictly positive integer vector (minimum 1, maximum
\(10^{12}\)). The new calculation still uses the submitted native low-rank
parent/child pricing (`before_credits.cpp` differs only in omitting the
three signed savings from the final matrix). This is an audit of the
formal positive transfer, not independent construction of the game strategy.

## Numerical inputs and residual signs

The independent delayed-Buchstab Taylor solver and nested limiting range
give \(M(19/32)\in(3.96719323812512322886919,3.96719323812512322886921)\),
\(I\in(2.25015792259011766990177,2.25015792259011766990178)\).
Set \(F(1/2)=M-I,\ F(1)=M\). On a cap cell \([l,h]\), bound
\(\int_l^h (1-s)^{-c}ds/s\) by the exact primitive difference divided
by \(h\) or \(l\); use integer 32nd-root bounds on the powers. Above
one-half add these bounds. Below one-half, descending, the lower cap CDF
subtracts an **upper** increment including \(F^+(\lceil nh/(1-h)\rceil/n)\);
the upper cap subtracts a **lower** increment including
\(F^-(\lfloor nl/(1-l)\rfloor/n)\). Once this latter index no longer
advances, monotonicity supplies the small-cap upper bound; zero is a
valid lower bound. The largest-factor bin mass is
\(F^+(\text{high})-F^-(\text{low})\), never the opposite subtraction.

The full known-child product and the packed smooth upper are alternative
upper bounds, not independent coupons: take their minimum. The smooth
improvement multiplies only genuinely known *exterior* subsets, using upper
atoms in the old smooth numerator and lower atoms in the new lock denominator.
Native offers round down and survival rounds up. A lock seen at lower
endpoints persists as the true atoms increase; further locks can only restrict
the old continuous multiplicity optimum. Synthetic atoms receive no exact
lock upgrade. The global coordinate denominator is a multiple of all
halvings and prime-memory bin denominators used in packing. For the
rank-\(\ge3\) child tail, the second crossing failed, so the remaining
cap is at most \(\min(a_h,(1-a_l)/2)\); increasing this cap to \(1/8\)
when necessary weakens the upper bound safely.

## Collar ledger and orientation

* Rank-two integration **adds** over every possibly intersecting \((u,a)\)
  cell, using \(b_l=1-u_h-a_h\) in the positive mass denominator.
  Subtract its mass from the rank-\(\ge3\) baseline only on *wholly*
  inscribed cells: \(2a_l+u_l\ge1,\ a_h+2u_h\le1\), with
  \(a_h(1-u_l-a_l)\) and the **lower** mass primitive. Third-rank
  positive excess similarly includes any potentially intersecting cell.
* Prefix rebates use only ordered boxes whose upper endpoints all fail
  the prefix crossing tests. For \(j\) known factors in mesh \(G\), the
  residual interval is \([(r-j)/G,r/G]\), \(r=G-\sum i_k\). Use the
  **lower** residual mass for packing, upper per-atom caps for
  majorization, the lower cap CDF at \(i_j/r\) (also capped at \(1/2\)
  for a composite remainder), lower \(z^{-c}\) at the upper residual,
  and upper coordinate denominators in lower integrated savings.
* `credits.cpp` independently groups identical synthetic caps and sums
  their exact subset multiplicities. Its locked known-only coupon uses
  the exact reciprocal continuous packing optimum after setting
  compulsory counts to one (singletons use their integer cap), then
  rounds the survival factor **up** directly. For each three-prefix cell
  take the minimum of the actually paid two-prefix baselines over aligned
  subboxes; use \(H_4\) on unused cells. If this floor is \(P\), first
  subtract \(P-\min(P,U_1)\) for all continuations, then subtract
  \(\min(P,U_1)-\min(P,U_1,U_2)\) on only the composite continuation
  mass. Charge one grid unit of slack before each subtraction. The
  previous baseline is still at least \(P\) at every point, so neither
  term spends a prior savings twice. `assemble.py` applies the credits
  uniformly across child columns of the eligible parent row only.
* The submitted fourth-prefix rebate uses the minimum of the preceding
  rank-five three-prefix and two-prefix baselines, with the same two
  nested nonnegative deltas. It is not needed for the independent sign.
  By contrast, zeroing **both** third/fourth rebates gives a maximum
  \(2.00310920527\) on this grid and does not certify contraction.
* The matrix integrates the parent and records the child type. A prime
  row's lookahead category is determined by the actual child column;
  the final two unresolved levels cost only a fixed finite moment.
  `rows.py` checks all 525 exact positive-vector inequalities.

## Reproduce independent bound

```bash
python3 -B moment.py 24 44 4 50 >moment.txt
python3 -B inputs.py 1680 70 7 42000 5 0 14 0 >simple.in
python3 -B inputs.py 1680 70 7 42000 5 280 14 140 >ind.in
g++ -std=c++20 -O3 before_credits.cpp -o before_credits
./before_credits <simple.in >base.mat
g++ -std=c++20 -O3 credits.cpp -o credits
./credits <ind.in >credited.txt
python3 -B assemble.py
python3 -B rows.py second-third.mat
```
