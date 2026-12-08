# Uniform transverse minimax for a small positive fraction of log-log depth

This quantifies M1 `792fdb0` on a *single actual labelled transverse
target family*. It gives matching values on a rank-capped board, and
two directed bounds on the uncapped board. No full-board exponent
is derived by adding different families.

**Assumptions.** Write \(L=\log N,\ H=\log L\). Fix constants
\(A>0,\ C\ge2\), take \(d\to\infty,\ d\le\eta H\) and \(K=\lceil Cd\rceil\),
where \(\eta>0\) is sufficiently small in \(A,C\). For \(i=1,\ldots,d\)
take all primes in \((N^{a_i},2N^{a_i}]\), \(a_i\ge e^{-Ad}\),
with \(\sum a_i<1\). All distinct type costs
\(s(j)=\sum j_i a_i,\ j_i\in\mathbb Z_{\ge0},\ |j|\le K\) are
separated by at least \(\Delta=e^{-Ad}\), including separation from
1. This implies the pools are disjoint and the entire target fits.
Put \(M_*=\prod m_i\), \(m_i\) the pool sizes. Targets have one
label from every pool; score their terminal down-mass. Define
\(\theta_S=b_S/(1+b_S),\ \theta_{S,K}=b_{S,K}/(1+b_{S,K})\) from
the strict log budget on type \(S\), with \(b_{S,K}\) also requiring
total clones \(\le K\).

**Conclusion (either starter).** On the truncated real board
discarding vertices of rank \(>K\), the minimax is
\[
       (1+o(1))M_*\prod_{\varnothing\ne S\subseteq[d]}\theta_{S,K}.
                                                                  \tag{1}
\]
On the full uncapped board, (1) is a lower bound up to \(1-o(1)\);
the upper bound is \((1+o(1))M_*\prod_S\theta_S\).
The errors are **relative** and uniform over profiles satisfying the
assumptions. On a pure-prime renewal path the two products have log
ratio \(O(d/(C-1))\) for any fixed sufficiently large \(C\) by
`clone-rank-cap.md`. Choosing \(C\) after a per-level error tolerance
therefore gives that tolerance on some interval \(d\le\eta(C,A)H\).
This does not assert \(o(d)\) distortion for a single fixed \(C\).

## Uniformizing the game

It suffices to take \(\eta\) with \(A\eta<1/8\) and
\((C+2)\eta\log2<1/8\). Constants below may depend on \(A,C\).
PNT uniformly on the pools gives
\(\log m_i=a_i L+O(H)\), since \(a_iL\ge L^{7/8}\).
For every type \(|j|\le K\),
\[
  \log M_j=\log\prod_i\binom{m_i}{j_i}
     =s(j)L+O(KH+K\log(2K)).
\]
Thus \(m_{\min}\ge\exp(\tfrac12 L^{7/8})\), and any earlier type
has population at most \(\exp(-\tfrac12 L^{7/8})M_j\).
The number of working types is \(\binom{d+K}{K}=\exp(O_C(d))\).
For a capped type, finite label perturbations change total log cost
by at most \(K\log2/L\ll\Delta\), so affordability is exactly as
in its declared cost. An uncapped carrier can have rank at most
\(e^{Ad}\); it captures at most \(\exp(O_{A,C}(d^2))\) slots of
a working type in one turn, still negligible compared to the
population separation. Since every prime exceeds its lower endpoint,
even a high-rank actual carrier takes at most the **uncapped**
strict-budget \(b_S\) transverse slots.

For P's lower, process only working types of rank \(\le K\), by
increasing cost, calling a slot eligible when all its proper faces
are down. Every proper face of a working slot is also working.
An arbitrary S move of rank \(>K\) cannot divide either a working
slot or a capped P carrier and is harmless. On a restricted-pool
board this is literal; arbitrary outside primes/powers can first
be projected by the weighted downset shadow. The enforcer spends
at most one own turn per slot including single-slot cleanup. The
number of premature assignments of any working type, divided by
its size, is \(\le \exp(-2L^{3/4})\) for all large \(N\): allow
all prior types, the crude uncapped sweep count above, and starters.
A proper S divisor of an eligible current slot is already down.

For each working repeated type use M1's unit-claim multiplying-
weights proof on all ordered-coordinate cylinders simultaneously.
If its rank is \(r\le K\), the logarithm of the number of tests
divided by \(M_j\) is at most
\[
 O(K)\exp(O(K\log K+K^2/m_{\min}))/m_{\min}.
\]
To see this, the domain of a Boolean function omitting coordinate
\(l\) has size \(\prod m_i^{j_i}/m_{i(l)}\). Divide by the product
of the binomial coefficients and allow \(K!\) for unordered-to-
ordered multiplicity. A test is their intersection and its slot
weight is the average over orderings. With learning rate of order
the square root of the displayed bound, the normalized additive
error for a single arbitrary test is \(O(e^{-2L^{3/4}})\). The
same bound absorbs collisions/previous assignments. Denote the
consequent, slightly enlarged error by \(\epsilon_N=e^{-L^{3/4}}\).
The number of tests itself need not be tractable computationally.

In a transverse stage set \(\delta=2^{-2^{d+1}}\). A live set \(J\)
of density at least \(\delta\) in its current type has, as before,
a box of any optimizing capped carrier shape: independent coordinate
cloning gives with-replacement corner density at least
\(\delta^{b_{S,K}}\). There are at most \(2^K\) corners and at most
\(2^K\) smaller repeated guard faces. Reverse inclusion peeling
costs a factor \(\ge1/2\) and additive error at most \(\epsilon_N\)
per guard, even for a history-dependent live set, since every
remaining factor misses at least one coordinate of the face being
peeled. Its proper repeated faces are still explicit; its proper
transverse faces are strict settled subfaces of a live corner.
Equal-cost faces are exactly that transverse type by separation.
For each higher working face type, at most \(O(M_S)\) direct S
generators have been played by now. Its incidence per fixed generator
is \(\le2^K/M_{j'}\). Sum over all higher types; the result and
label collisions are \(O(\epsilon_N)\). Faces of rank \(>K\)
cannot occur. The legal-box measure is consequently at least
\[
  2^{-2^K}\delta^{\,2^K}-O(2^K\epsilon_N)>0.
\]
The negative log of the main term is \(O(2^{K+d})\ll L^{1/4}\);
the error has negative log \(\gg L^{3/4}\). This is where a
linear *total* clone-rank cap, rather than a cap on just one pivot,
is essential. Rounding \(\delta M_S\) to an integer and demanding
enough slots for the entire batch are harmless by the same estimates.

For a transverse stage each frozen completion weight is at most
\(M_*/M_S\). M1's top-quantile batch argument loses at most
\(O(\delta+(b_{S,K}+1)/M_S+\epsilon_N)M_*\) per stage. Upper S
needs only transverse stages and charges a sweep to its preceding
largest live completion weight, losing \(O((b_S+1)/M_S+
\epsilon_N)M_*\) to the opening and prehits; on a capped board
replace \(b_S\) with \(b_{S,K}\). Even \(b_S\le\exp(O_A(d^2))\).
Summing over at most \(2^d\) stages gives an absolute error
\(o(2^{-2^d})M_*\), negligible relative to either product, each
at least \(2^{-(2^d-1)}\). No approximation requires an arbitrary
uncapped P opponent to respect P's capped *lower* policy.

## Typical genericity, not typical central mass

For the pure path let independent \(u_j\in[\epsilon,1/2]\) have
the clipped tilted prime law \(u^{-c}du/(1-u)\), normalized, and
\(a_i=(1-u_i)\prod_{j<i}u_j\). For a nonzero bounded-rank
coefficient difference \(v\), condition on all variables except
the last one \(u_h\) with \(v_h\ne0\). The slope of \(v\cdot a\)
is \(-v_h\prod_{i<h}u_i\), of magnitude at least
\(\epsilon^{d-1}\). Its density is bounded on the clipped interval.
Union-bound the \(\le O(\binom{d+K}{K}^2)\) differences and the
affordability strips. With \(A\) sufficiently large in \(C,\epsilon\),
the gap assumption fails with probability \(O(e^{-\gamma d})\).
The same bound tolerates an additional normalized tilt with
density ratio \(e^{O(d)}\), by increasing \(A\); the pure clone
products have just this property. This genericity assertion concerns
the sampled profiles, not a cardinality statement about the central
integer board.
