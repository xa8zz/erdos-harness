# Uniform good cuts survive the rare-trigger code clock

Use `6eb4468`: each codeword is one canonical root except
when its first root is the special tiny incoming prime, in which
case it continues until the public fractional exit \(v_0\).
Let \(H\) be its maximum number of ordinary roots. All prices,
halves, ranks and physical end formulas below count **ordinary
roots**, not one charge per codeword.

The following estimates allow additional fixed factors \(e^C\)
in the complete-window drift products at triggered codewords.
For the angular and ordinary old-hole proxy one can replace the
triggered window's total rank by
\(\bar r(W)=\max(\text{total rank},r+3)\), leaving other ranks
unchanged. The tiny reset in `6eb4468` can always be made
rarer after \(r,H,C\) are known. Constants outside its vanishing
mass do not change.

## Raw exceptional windows and drift powers

Let \(M\ge2\) dominate the several fixed one-root raw or
moment masses in use. The raw law has some positive rank
exponential moment; its residual tail is
\(\nu_c\{u<z\}\le C z^{1-c}\). If the trigger has raw mass
\(p\), the same calculation as in `6eb4468`, with sufficiently
small \(p\), bounds the raw codeword mass weighted by
\(e^{\eta\bar r}\), for a fixed \(\eta>0\), uniformly in \(H,r\).
Also
\[
 \nu_c^{\rm cd}\{\text{some ordinary root has }u<z\}
      \ll z^{(1-c)/2}.
\]
Indeed, if the trigger itself is that root, use
\(\min(p,C z^{1-c})\le p^{1/2}C^{1/2}z^{(1-c)/2}\) and
sum over at most \(H\) remaining raw heads. If it occurs
later in a triggered window, retain both \(p\) and the
ordinary small-\(u\) bound, with \(O(H^2 M^H)\) other costs.
The untriggered case is just the one-head tail.

In a complete product put \(J_W=3^{\bar r(W)}u_W\), where \(u_W\)
is the actual product shrink. For the \(b\)-moment use
the actual \(\prod_{h\in W}2^{r_h}u_h/g_h\), with \(g_h\)
the nonmandatory ideal survival by smallest pivot. Multiplying
by the Gibbs integrand leaves exponent \(1-\lambda>0\)
on every inverse coupon used, so unwanted cross costs can be
dropped. For both moments the unrestricted one-root caps
from `977652c` are below one, with \(\lambda=2/5\). The
nontrigger portion remains no larger than the old cap. The
triggered portion with the reweightings above is bounded by
\[
 O(e^{\lambda C}3^{\lambda(r+3)}p_{\rm relevant})
                \sum_{k=1}^{H-1} I_{\rm root}^k;
\]
here the trigger-prime moment tends to zero with its interval.
Thus the full window caps \(I_{\rm cd}\) can be taken below
one with a uniform margin. In an upper bound for a prefix or
suffix subproduct of \(b\)'s on the whole word, external
cross prices are either untouched or left with positive
exponent; this permits the same split.

At a code quasi-record \(n\), with \(Z_{n-k}^{\rm cd}/
Z_n^{\rm cd}\le C e^{\delta k}\), `6eb4468` gives the
other-side estimate \(Z_k^{\rm cd}\le C_\epsilon e^{\epsilon k}\).
From **either** end discard windows at distance \(\ell\)
with \(\bar r_i>K+e\ell\), or with some \(u<e^{-K-e\ell}\).
The excluded probabilities are bounded by
\[
 C_K'\sum_{\ell\ge m}
         e^{(\epsilon+\delta)\ell}
         \big[e^{-\eta(K+e\ell)}
              +e^{-(1-c)(K+e\ell)/2}\big]
\]
when only distances \(\ell\ge m\) are being considered;
the prefactor \(C_K'\) here can be chosen independent of
\(K,H,r\). Split the raw current window and two partitions.
Take \(e>0\) small relative to the fractional moment margin,
then \(\epsilon,\delta\) still smaller relative to
\(e\min(\eta,(1-c)/2)\), then \(K\) large. These discarded
probabilities are arbitrarily small, and their distant tails
are geometric.

## Angular and liability sums

For `59db708` first differences in an untriggered window use
the same two-distinguished-coordinate integral. A first
difference at the trigger itself cannot nearly cancel since
this prime greatly exceeds all subsequent mass. For a first
difference in its interior, forget its stopping constraint
for an upper bound. The part before that head costs
\(O(pM^H)\), the distinguished-head integral is unchanged,
and its remaining internal suffix pays its own \(J^\lambda\)
moments. There are at most \(H^2\) possible positions and
window lengths. The external suffix of complete codewords
pays \(I_{\rm cd}^\ell\); the record ratio costs
\(O(e^{\delta\ell})\). The truncated singularity costs
\(e^{4\lambda(K+e\ell)}\) as before. Thus the robust angular
margin \(22\beta R_n\) against the three offsets \(kR_n\)
in `59db708` can be chosen with any fixed high probability,
uniform in the marking parameters. Failure from distance
\(\ell\ge m\) is exponentially small.

For the real \(S_D,T_D\) end formulas the solitary normalized
coefficients satisfy \(H_h\le 2^{r_h+1}\) and
\((2^{r_h}-1)u_h/t_h\le2^{r_h}\). Multiplying an end term
to the \(\lambda\)-power by the whole Gibbs integrand leaves
the appropriate positive coupon power even for this solitary
head. On the retained rank slope charge
\(O(2^{\lambda(K+e\ell)})\) for it. The partial heads of
this same codeword cost a fixed constant in the integral:
untriggered it is one raw head, while triggered it has at
most \(O(H^2)\) cases, an earlier or current tiny reset
(or its corresponding powered moment), at most \(M^H\)
other raw factors and the relevant internal partial root
moments. Choosing the trigger sufficiently rare covers them.
For each of \(S_D\) from the left and \(T_D\) from the
right, the \(\lambda\)-moment on the retained event is then
bounded by a constant times
\[
 e^{\lambda K\log2}
       \sum_{\ell\ge0}
           [I_{\rm cd}e^{\delta+\lambda e\log2}]^\ell .
\]
Use \((\sum x_i)^\lambda\le\sum x_i^\lambda\).
A small extra factor \(e^{a\ell}\) still gives convergence,
and the same calculation works with the preceding fixed
per-trigger complete-product reserve. This bounds the
*intrinsic unmodified* end sums; a partial end through the
middle of a standardized high-rank substitution can have a
large \(r\)-dependent local price and is not being estimated
by pretending it was an ordinary typical head.

Similarly a past upper envelope for `round-11-ancestral-stock`
at a code cut is a sum of terms
\(H^{\mathbf1_{\rm trigger}}3^{\bar r_i}\prod_{v>i}J_v\).
It covers all possible internal starts, since inside one
window there are at most \(H\) terms and \(u_h/t_h<1\).
The same rank-slope and fractional estimate leave it bounded
on any requested fixed high fraction of a record. The separate
rank-tail proxy
\(\sum_{i\le n}2^{3\bar r_i}2^{-(n-i)/3}\) is bounded on
the slope when \(e<1/9\). These proxies are nonincreasing
under a standardized marked substitution because its exact
window shrink is unchanged and its post-trigger rank with
the trigger is exactly \(r+3\).

## Observable good prefixes

Records of \(e^{\delta n}Z_n^{\rm cd}\) have positive
lower density. Their running log maximum is at least
\(\delta n\) because \(Z_n^{\rm cd}\ge1\); each new record
increments it by at most \(\delta+\log Z_1^{\rm cd}\).
For record \(l\) the initial rank envelope gives a fixed
high-probability good cut. Append two ordinary, nontrigger
small-residual primes and then any complete code suffix.
The M4 three-head cut estimate bounds all newly exposed
crossing coupons by a constant depending only on that rank
envelope: the first two new ranks are one and actual head
distance is at least codeword distance. The two new primes'
proper masks on later atoms of sufficiently small total mass
are uniformly summable. Consequently
\[
 Z_{n}^{\rm cd}\ \gg\ Z_l^{\rm cd} Z_{n-l-2}^{\rm cd}
          \ \gg\ Z_l^{\rm cd} Z_{n-l}^{\rm cd}
             \qquad(n\ge l+2).
\]
Choose one fixed base cut for the comparison constant here,
then, when using it, take stricter error probabilities using
larger allowed caps on the record prefix. Thus its marginal
under the full \(n\)-word is dominated by a fixed multiple
of its own record Gibbs law. At a bounded ancestral/angle
prefix the upcoming trigger, tiny \(d|E|\)pad patch and
arbitrary common suffix have a strictly positive conditional
Gibbs mass, at fixed geometry: use the fixed raw patch and
the older-proper/marked-cross bounds, and
\(Z_{m+1}^{\rm cd}\le Z_1^{\rm cd} Z_m^{\rm cd}\).
These are ideal mass and clock facts; they do not replace a
physical earned-window or same-financed-law incidence theorem.
