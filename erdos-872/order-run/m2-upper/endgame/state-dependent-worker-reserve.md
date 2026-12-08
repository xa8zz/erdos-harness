# A state-dependent worker reserve, and why raw donor sparsity does not fund it

## 1. A conditional Shortener certificate on the physical worker clock

Use the M2 compressed clock, with the same noninterference filters and
root-service accounting. Within a band let \(L\) be the live worker slots,
\(m_i\) the actual discounted continuation mass of slot \(i\), and
\(\gamma_i\) its proposed price (which need not satisfy a joint static
budget). A Shortener selection of \(s\) removes at least \(m_s\) from the
ordinary terminal potential \(W\). The subsequent Prolonger action
preempting a set \(F\) of current live slots increases \(W\) by at most
\(\sum_{i\in F}\gamma_i m_i'\), where \(m_i'\) are the masses immediately
after the Shortener move. For surviving live slots these masses cannot
increase inside this band: a tag has at most one assigned slot in the
band, and discount release removes its assigned slot from \(L\).

For a set \(F\) contained in a currently possible donor, put
\[
 D(F;m)=\int_0^\infty
       \bigg(\sum_{\substack{i\in F\\m_i\ge z}}\gamma_i-1\bigg)_+\,dz.
\]
This is not a uniform price cut. It is the **sharp worst deficit after
arbitrary componentwise declines** in the current masses:
\[
 D(F;m)=\max_{0\le y_i\le m_i,\ i\in F}
       \left(\sum_{i\in F}\gamma_i y_i-\max_{i\in F}y_i\right)_+ .
\]
For a given maximum \(z\), the upper bound is
\(\sum_i\gamma_i\min(m_i,z)-z\), whose slope decreases through zero at
most once. Truncating all masses to that maximizing \(z\) attains the
bound. If the band guarantees frozen masses until capture, the sharper
quantity \((\sum_i\gamma_i m_i-\max_i m_i)_+\) can replace \(D\).

At state \(A\) take the reserve \(R(A)\) to be the value of this finite LP:
\[
 \min_{c_i\ge0}\sum_{i\in L}c_i,\qquad
 c_s+\sum_{i\in F}c_i\ \ge\ D(F;m)
 \quad
 (s\in L\setminus F,\ F\text{ contained in a possible donor}).
\]
Include all subsets of donor projections, not just the full projection.
Use all not-yet-blocked possible integers \(Y\) as donors, even if only
some are currently maximal endpoints. This family only shrinks as play
progresses; extending a donor to an endpoint does not make the
preempted set escape the constraints. Omitting \(c_s\) gives a simpler,
slightly more conservative reserve.

**Claim.** The usual greedy Shortener worker, choosing a live \(s\) of
greatest \(m_s\), keeps \(W+R\) nonincreasing across a Shortener move and
the next Prolonger action on the compressed clock. Indeed, immediately
after choosing \(s\), \(\max_{i\in F}m'_i\le m_s\), so the net increase
in \(W\) is at most \(D(F;m)\). Restrict an optimal reserve vector
from before the pair to the surviving slots. Every remaining LP
constraint existed before with a right side at least as large.
Thus the reserve falls by at least \(c_s+\sum_{i\in F}c_i\),
paying the increase. An unmatched opening Prolonger action can simply
be charged its full release; bounded-cost cutoffs still make this a
single-move boundary error. All other A2/M2 worker accounting is
unchanged.

This allows the ideal prices in a band with a **single state-dependent
surcharge \(R\)**, rather than a permanent joint-static haircut. For
example, if deleting a set \(C\) of live slots repairs every possible
donor's unit budget, then
\[
 R\le \sum_{i\in C}\gamma_i m_i .
\]
Each integrand is bounded by the total price of the slots of \(C\)
above the threshold. Thus a short *weighted repair set*, not the
number or fraction of bad donors, is a sufficient interface.

### Charging a previous safeguard

The reserve is monotone under deletion of slots, donor blocking, or
componentwise loss of mass. A continuation-mass increase \(\delta_i\)
in any live slot raises the reserve by at most \(\sum_i\gamma_i\delta_i\):
the same bound holds constraint by constraint for \(D\), and adding
\(\gamma_i\delta_i\) to \(c_i\) is feasible. Consequently future
reserves can be registered before a guard phase. An earlier legal
Shortener guard gets credit for the **actual drop** in their optima.
Releasing an earlier discount on a terminal tag raises the registered
reserves by at most the increase in its discounted mass times the sum
of that tag's future registered prices. There is at most one assigned
slot per tag in each future band. This gives an exact sufficient
condition for an inter-band receipt: the actual guard credit must pay
the corresponding extra releases, in addition to the ordinary
terminal ledger. Merely deleting many possible donors does not prove
such a receipt. No extra turn, independent terminal stream, or
anticipated drop in future reserve is credited.

## 2. The LP dual sees projective marginals, not joint donor density

By finite LP duality, \(R\) is the largest sum of \(D(F;m)\) paid by a
fractional packing of the sets \(\{s\}\cup F\), with incidence at most
one per slot. This is also an elementary lower certificate by weak
duality. Here is a sharp obstruction to replacing it by a bound on the
raw volume of possible Hamming donors.

In the known Hamming overload, one donor chooses a prime from both
option bins on every axis, and each of its \(Q>B\) target signatures
picks one option per axis. The exact proposed price of each target is
\(1/B\). Suppose the target grids have sizes \(M_j\), put
\(M=\min_jM_j\) and \(T=\sum_j M_j\), and suppose every live target
slot has discounted mass at least \(m>0\). Assign a coupling to the
two option labels on each axis \(i\) with bin sizes \(n_i,n_i'\):
take \((\lfloor n_i U_i\rfloor,\lfloor n_i'U_i\rfloor)\) for an
independent uniform \(U_i\in[0,1)\). This coupling has:

* at most \(n_i+n_i'-1\) pairs on axis \(i\), and uniform marginals
  on both options;
* a product support containing only a fraction
  \(\prod_i(n_i+n_i'-1)/(n_i n_i')=o(1)\) of the raw donor stock;
* uniform projection onto **every** one of the \(Q\) target grids,
  because each signature observes only one option per axis.

Sample \(F\) from the coupled donors, then take \(s\) uniformly from
the \(T-Q\) target slots outside \(F\). The probability of a given
slot occurring in \(\{s\}\cup F\) is at most
\(1/M+1/(T-Q)\). These LP constraints give
\[
 R\ \ge\ \frac{m(Q/B-1)}{1/M+1/(T-Q)} .
\]
Thus a reserve of target-order size can survive despite a vanishing
fraction of raw donors. In the symmetric model \(M_j=M\), the response
probability is exactly \(1/(QM)\) for each target slot, and the dual
gives \(R\ge mM(Q/B-1)/(1+1/Q)\). This is exact for an isolated,
uniform band with no action hitting more than \(Q\) slots:
constant \(c=m(Q/B-1)/(Q+1)\) is feasible on every constraint.
That exact value equals the ordinary surcharge from reducing
every uniform price from \(1/B\) to \(1/Q\). Raw sparsification
therefore need not buy any savings over the static haircut.

The same bound, multiplied by \(\rho\), works if only a set of
coupled tuples of probability \(\rho\) is live and all their projected
slots carry the lower stake \(m\), provided \(T\) in the denominator
is the number of live response slots used. Do not renormalize the
coupling after dropping tuples. In particular M4's adversarial guard
preparation already implies a positive reserve for fixed equal
stakes under the raw product coupling. Its lack of control of
*realized signed stakes* is a genuine missing premise.

## 3. Physical reachability of the sparse-but-expensive case

Use the below-half open Hamming gadget and its fixed-ratio
arithmetically generic prime pools. Starting empty, there is a legal
prefix of \(o(M)\) turns leaving all its target slots intact and making
the legal modeled one-prime-per-option donors exactly the coupled stock.
This is a reachable-state witness, not an adversarially forced prefix.

Down both option prime bins on every axis using maximal semiprimes
with fresh outside cofactors, while Shortener spends dummy high-prime
moves. Then Shortener selects the two-prime guard \(uv\) for every
light/heavy pair on the same axis **outside** that axis's coupling,
while Prolonger plays outside dummies. Such guards are legal minimal
endpoints once the singles are down. They have exponent strictly
below \(t\), and cannot divide any target slot or any dedicated
single-signature donor (those use only one option on each axis).
They delete exactly the unwanted one-prime-per-option tuples. To
make the target slots ready if necessary, down all their proper
divisors using fresh outside cofactors exactly as in M4's physical
prefix; none of these contains a collision guard. The below-half
assumption makes the number of available fresh primes
\(\gg N^{1-t}/\log N\) larger than the total preparatory move count
\(O(N^{t-\eta})\) up to fixed log factors. The dummy and preparation
moves do not hit target slots.

The actual marked tags \(xq\in(N/2,N]\) with \(q\) an outside
large prime survive the prefix for every target slot \(x\).
The associated q-windows have uniformly comparable populations
by the PNT, since the concrete target products lie in a fixed-ratio
window. Thus the sparse-stock obstruction does not need arbitrary
synthetic target weights to exhibit a positive common tranche. It
does not imply that the sparse stock survives later play: small
projection entropy can make higher-cost spoiling inexpensive, as
in the existing coding caveat.

The payoff of the reserve lemma is conditional: it gives a physical
Shortener bound if prior play funds a small weighted reserve or
exhibits actual safeguard receipts. Neither raw sparsity, individually
good guard margins, nor arbitrary cooperative reachability gives
that premise. The dual lower bounds here concern this reserve
certificate; they are not lower bounds on the full minimax length.
