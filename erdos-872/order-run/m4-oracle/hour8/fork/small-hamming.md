# Hamming bonuses at arbitrarily small marked cost

The half-cost boundary is not inherent in a Hamming clash. For every
\(\tau>0\) there are fixed, positive-width physical Hamming templates
with target cost \(t<\tau\) and with the joint number of tied signatures
\(Q\) exponentially larger in the number of indices than their common
dedicated integer capacity bound \(B\). This is a local geometry
statement, not an actual empty-board signed improvement.

Choose \(k\) and distinct positive rational frequencies \(p_j\) of sum
one, near \(1/k\), with \(\sum p_j^2<\tau\) and at least one \(1/p_j\)
nonintegral. Let \(r\) run through sufficiently large common multiples
of the denominators. At each of \(r\) indices, give option \(j\)
unnormalized cost \(p_j\); full-donor capacity is \(r\). Use one option
per index and precisely \(r p_j\) of type \(j\). The normalized target
cost is \(t=\sum p_j^2\), and the multinomial number of signatures is
\[
Q=\binom{r}{r p_1,\ldots,r p_k}
\ge (r+1)^{-k}e^{r H(p)} .
\]
For the inequality, the counts \(rp_j\) maximize the multinomial
probability at these frequencies (moving a count from above its mode
to one below cannot decrease the probability), among at most \((r+1)^k\)
outcomes.

If a dedicated donor has \(n_i\ge1\) copies at position \(i\),
\(\sum_i p_{j(i)}n_i\le r\). Let
\[
\eta_j=\min_{n\ge1}\{p_j n-1-\log(p_j n)\},\qquad
\eta=\sum_jp_j\eta_j>0 .
\]
Summing the inequalities for \(\log n_i\) gives
\(\log B\le rH(p)-r\eta\). Thus \(Q/B\ge e^{r\eta}/(r+1)^k\).
For a fixed large \(r\), take all true costs inside a sufficiently
small box about these costs with positive independent perturbations
per index and per option type. The sums of their index and type
increments are the same for every target. Raising raw capacity to
\(r(1+\epsilon)\) makes a full donor feasible throughout its physical
prime windows; the integer upper only gains \(\epsilon r\) in the
displayed logarithmic inequality if all atom lower prices are at least
their original \(p_j\). Take \(\epsilon<\eta/2\) and use the strict
\(\tau\) margin. Rationally independent positive increments ensure any
tied projection has the same prescribed counts and rank; proper lower
cost layers and joint stock can use the previous finite-product
preparation. The continuum open mark is the selected \(r\) atom vector;
partners in the other prime bins are supplied by summing over them,
not by asserting that exact additive equalities have positive measure.

**A uniform debit when normalized total atom mass is small.**
Take *any* collection \(E=(a_i)\) of total mass \(T\). Write \(B_S\)
for the integer product capacity on its nonempty subset \(S\).
With \(m=|S|\), the feasible counts
\(1+\lfloor(1-T)/(ma_i)\rfloor\) give
\[
 \sum_{\emptyset\ne S\subset E}\log(1+1/B_S)
 \le \sum_{m\ge1}\frac{m^m}{m!}
                    \left(\frac{T}{1-T}\right)^m .
\]
This is bounded independently of arity for \(T<1/(e+1)\), and is
\(O(T)\) as \(T\to0\). Reserving one copy of each atom in a fixed
additional filler set of mass \(f\) gives the same bound on the sum
over nonempty \(S\) with \(1-T\) replaced by \(1-f-T\).
In particular, choosing \(k\) sufficiently large removes exponential
**absolute-parent, E-only** coupon variation as a proposed necessary
obstruction. It does not bound the total over many different filler
sets, nor the normalized \(E\) debit after reserving the near-complete
marked filler \(d\simeq1-t\). Adaptive earlier hits and background
terminal weights remain necessary in any strict exponent proof.
