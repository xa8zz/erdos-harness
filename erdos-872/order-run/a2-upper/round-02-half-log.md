# A2 Round 2 · past the half-log exponent

**Claim (true robust minimax; analytic proof, not a fit).**
\[
                L(N)\le V_2(N)\ll N/(\log(2N))^{0.5019}.
\]
This does not resolve the true order and has no useful explicit starting
\(N\). It uses a large but **fixed** number of recursively priced levels.
The finite transfer and treatment of irregular tags are in
`round-02-layer-core.md`; we compute the strict multiplier (B) here.

## A one-step majorant for the stratified coupon product

In one parent board, write \(u=\log(N/r)/\log N\) for the real quotient
exponent of its top canonical root \(r\), \(z\) for the exponent of the
final quotient after the remaining \(k\) levels (\(z\le2^{-k}+o(1)\)),
and \(a\ge b\ge\cdots\) for the log-sizes of the ordered prime factors
of \(r\) relative to this board. On regular paths take the product of
\(\lambda(x)=\lfloor1/x\rfloor/(1+\lfloor1/x\rfloor)\) over every visible
prime along the remaining relative terminal tag, *including descendants*.
All bounds below allow an extra factor \((1-z)^{-1}\); floors and the
small/large cutoff exceptions are as in the block lemma.

Three simple facts are used repeatedly. First \(\lambda(x)\le(1+x)^{-1}\),
so a collection of visible factors of total log mass \(t\) has coupon
product at most \((1+t)^{-1}\). Second, if all \(x\le1/3\), their product
is \(\le(3/4)^{3t}\), since \(j\log(1+1/j)\) is increasing for \(j\ge1\).
Third, the total visible mass is \(1-z\) for a composite \(r\), or \(u-z\)
for a prime \(r\) (only that prime itself is invisible).

Write \(h_0=(3/4)^3=27/64\). A one-step majorant \(h\), before the common
\((1-z)^{-1}\), is:

1. **Prime \(r\):** \(h=1/(1+u)\), since
   \(1/(1+u-z)\le[(1+u)(1-z)]^{-1}\).
2. **Composite \(r\) with \(a\le1/3\):** \(h=h_0\). All remaining
   factors are no larger than this largest one. The missing log mass
   \(z\) costs at most \((4/3)^{3z}\le1/(1-z)\).
3. **At least three factors, \(1/3<a\le1/2\):**
   \(h=h_3(a):=\frac23(3/4)^{3(1-a)}\).
   The largest factor's coupon is \(2/3\). The second satisfies
   \(a+2b\le1\), since the largest-two-prime product is a proper divisor
   and its Schinzel–Szekeres value is \(\le N\). In particular all other
   factors, including descendants, are \(\le1/3\) in log-size.
4. **Two factors:** necessarily \(1/3<a\le1/2\) and
   \((1-a)/2<b\le a\), with \(u=1-a-b\).
   For \(b>1/3\) take \(h_2(a,b)=4/[9(1+u)]\);
   for \(b\le1/3\) take \(h_2(a,b)=1/[2(1+u)]\).
   In the second case \(b>1/4\), so its coupon is \(3/4\), while the
   first case gives \(2/3\). All descendant mass \(u-z\) is visible.

Endpoints at individual macroscopic prime sizes and repeated factors
have zero limiting contribution.

## Exact one-step average

Let \(M=M(c)\) be the full limiting root moment and \(I=I(c)\) its
prime component from Round 1. The average of majorant \(h\) is
\[
 \Gamma(c)=T(c)+(h_0+J_1(c))(M-I)+J_2(c),\qquad
 T(c)=\int_0^{1/2}\frac{u^{-c}}{1-u^2}\,du ,
\]
where
\[
 J_1(c)=\int_{1/3}^{1/2}\frac{(h_3(a)-h_0)(1-a)^{-c}}{a}\,da,\qquad
 J_2(c)=\int_{1/3}^{1/2}\!\int_{(1-a)/2}^{a}
   (h_2(a,b)-h_0)\frac{(1-a-b)^{-c}}{ab}\,db\,da .
\]
The first term prices prime roots. Charging \(h_0\) initially to every
composite leaves the two signed corrections.

For \(J_1\), the following **finite bijection** prevents a spurious
independence assumption. For each \(N^{1/3}<p\le\sqrt N\), prime,
put \(q=\lfloor N/p\rfloor\). The composite roots \(s\in\mathcal B(q)\)
are in bijection \(s\mapsto ps\) with the roots of \(N\) having at least
three prime factors and largest factor \(p\). All factors of such an \(s\)
are \(\le\sqrt q<p\). In descending prime order, \(p\) itself fails the
threshold \(p^2>N\); the remaining prefix-crossing tests are exactly
those for \(s\) at \(q\), since \(p\cdot tP^-(t)>N\) iff
\(tP^-(t)>q\). Conversely the first crossing only on the third or later
factor produces just such a composite \(s\). The prefix characterization
used here follows directly from \(F(x)=\max_{d\mid x}dP^-(d)\): among
divisors with a given least prime, adding every larger prime factor
maximizes the product, and the *minimal* crossing tag is the first
descending prefix to cross (copies of equal factors counted in order).
Alternatively, every self-rough divisor must be a descending prefix
of the integer containing it, since its complementary factor is smaller
than its least prime. The normalized weight of the composite \(s\)-family
is \((M-I+o(1))w_c(q)\) uniformly here. Mertens then gives precisely
\((M-I)J_1\), including its sign.

For \(J_2\), ordered distinct primes \(p_1>p_2\), with \(a,b\) their
log-sizes, are a canonical root iff \(p_1^2\le N,\ p_1p_2^2>N\).
Thus the limiting reciprocal measure is \(da\,db/(ab)\) on the stated
triangle, by applying Mertens in rectangles and approximating the
boundary. On \(u\ge\delta\) the floor error vanishes uniformly; send
\(\delta\downarrow0\) using Round 1's uniform integrability. This proves
the second signed correction without assuming a prime-factor model.

By one-step kernel iteration (block lemma), the product of the \(h\)'s
over a fixed depth \(d\) has limiting weighted mass \(\Gamma(c)^d\).
Only the one-step mean just proved is needed: condition on the first
root, and the same unconditional mean applies on every larger child
quotient. The finite-depth loss is at most
\(\prod_{k=1}^d(1-2^{-k})^{-1}\le e^2\).
At \(c=0.5019\) the certificate below gives \(\Gamma(c)<1.999582<2\).
Fix \(d\) so \(e^2\Gamma(c)^d<2^d\). Then fix the prime cutoffs and
finite band mesh so the irregular-tag error is smaller than this
strict margin. The finite block induction gives the claimed bound.

## Verification

`python3 layer_audit.py` checked the exact large-prime bijection for
each \(3\le N\le600\), as well as the finite layering and biased drafting.
`python3 coupon_certificate.py 0.5019` output (rounded outward):

| quantity | interval |
|---|---|
| \(M\) | \((2.9992681,\,2.9993640)\) |
| \(I\) | \((1.77084509,\,1.77084510)\) |
| \(J_1\) | \((-0.01052810,\,-0.01049082)\) |
| \(J_2\) | \((-0.01021352,\,-0.01009765)\) |
| \(\Gamma\) | \((1.9993806,\,1.9995817)\) |

The script uses the previous rational Buchstab certificate for \(M\),
geometric-tail series for \(I,T\), and interval Darboux bounds for the
two signed corrections. For reproduction, the inner integral in \(J_2\)
at fixed \(u\in(0,1/3)\) becomes \(u^{-c}/(1-u)\) times
\[
 \left(\frac1{2(1+u)}-h_0\right)\log R_H-\frac{\log R_G}{18(1+u)},
\]
where \(R_H=1/(1-2u)\) below \(1/4\), \(R_H=(1-2u)/u\) above it;
\(R_G=R_H\) below \(1/6\), and \(R_G=2-3u\) above it. This follows by
integrating \(1/[a(1-u-a)]\) from \(a=(1-u)/2\) to the relevant split
and upper endpoints. The first mesh cell is bounded in absolute value
by integrating \(12u^{1-c}\), and the other cells avoid singularities.
Rational arithmetic encloses all operations; for monotone `ln` and
`exp` the script calls Python decimal's correctly rounded 36-digit
operation with a one-ulp enlargement on both argument and result.
Float conversions are only for printing.
