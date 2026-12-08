# Sparse reservations shared by all later prime fibers

**Lower-strategy lemma in the exponent-equivalent endpoint game.**
This is a positive *conditional* defense against off-target interdiction
in the [core-freeze operator](round-02-core-freeze.md). It is **not** a
new unconditional exponent. All cost, timing and common-base conditions
below matter.

Suppose \(f a_1,\ldots,f a_m\) have **already** entered P's downset.
The \(a_i\) are distinct primes not dividing \(f\). Fix \(k\ge2\);
every \(x_e=f\prod_{i\in e}a_i\) for a \(k\)-subset \(e\) must fit the
intended capacity. Suppose \(O(m)\) prior S moves may have damaged these
carriers. There is a reservation of only \(m^{1+o(1)}\) further P turns
after which, for every subset \(A\) of at least \(\delta m\) pivot
labels, \(D\) contains some whole \(x_e\) with \(e\subseteq A\).
One may take \(\delta\downarrow0\) slowly. Alternatively use
\(O(m^{1+\epsilon})\) turns, \(0<\epsilon<1/2\), and
\(\delta=m^{-\eta}\) with \(0<2k\eta<\epsilon\).
There is no constraint on intervening S plays. Their damage to *other*
goals must be paid by an application.

## The template and the play

For the first regime sample \(L=\lceil m\log^2 m\rceil\) uniform
\(k\)-sets independently. Every \(A\) of size at least \(\delta m\)
contains \(\gg_k\delta^kL\) samples simultaneously, by Chernoff and
the union bound over at most \(2^m\) subsets. We will need
\(\delta^{2k}L\gg m\), e.g. \(\delta=(\log m)^{-1/(4k)}\).
The expected number of sample pairs sharing two labels is
\(O_k(L^2/m^2)\). Remove a member per collision, obtaining a *linear*
family \(H\) (intersections at most one); the number removed is
\(o(\delta^k L)\) with probability tending to one. The same proof
works with \(L=\lceil m^{1+\epsilon}\rceil\) and the parameters above:
\(2\epsilon<1+\epsilon-k\eta\).

The gcd of \(x_e,x_{e'}\) divides an already-down \(f a_i\), even for
disjoint template edges. Consequently **a single S generator can kill
at most one template carrier**, at any time: if it divided two, its
upset would contain that \(f a_i\). Discard the at most \(O(m)\)
formerly killed templates. Pair the remaining templates in a uniformly
random perfect matching (discard one leftover if odd). If a subset
contains \(h\) of the templates, the probability none is paired
internally is at most \(\exp[-c h^2/L]\) for \(h\gg1\). This follows by
exposing partners until half the \(h\) are exposed, or is zero if
\(h>L/2+1\). Thus *every* \(\delta m\)-subset contains a complete
matched pair, again by \(2^m\exp[-\Omega_k(\delta^{2k}L)]<1\).

Respond to any newly spoiled template in an untouched matched pair
by taking its mate, or when no response is required take a member of
another untouched pair. Previously down templates already count.
This stores at least one carrier in every matched pair in at most
\(O(L)\) P turns, even when S has the first turn. M1's arbitrary
one-sided claim formulation plays a desired available carrier directly;
in the endpoint rules extend it to any live maximum, which only
stores additional divisors.

**One reserve, many fibers.** For \(f=1\), after freezing the shared
core the same \(D\)-reserve is inherited by **every** virgin outer
prime fiber whose quotient admits the relevant \(k\)-products. In the
local game any such product of *currently live local primes* avoids
the local S-upset: S cannot previously have fired a live prime; every
prime divisor of an earlier minimal S composite was already down when
it was fired. The inherited global D is the only additional legality
constraint. Thus P can simultaneously open \(k\) among **any**
\(\delta m\) currently live primes of the pool in such a fiber.
For general \(f\), the same reserve provides decorated products
\(f\prod a_i\); later local *decorated* slots require their own
guard conditions, not the live-primes observation.

For a simple draft in which S can remove one live label per P turn,
this gives \(k/(k+1)\) of any nonnegative weights with additive loss
\(O((\delta m+2)w_{\max})\): choose a compatible \(k\)-set among the
highest \(\lceil\delta m\rceil\) live weights whenever possible. At
each weight threshold P takes \(k\) above that threshold per turn
while at least that many top-ranked labels as this cutoff remain.
The count bound integrated over thresholds gives the weight bound.
In a fixed band \([Z,2Z]\) each column in a fiber of size \(Q\) has at
most \(Q/Z\) integer descendants. A protected subset of size
\(m^{1-\eta}\) therefore has total incidence at most
\(Q m^{1-\eta}/Z\), negligible at the logarithmic-exponent scale for
macroscopic \(Z\), \(m\asymp Z/\log Z\). This explains why a
two-**heavy**-column guard cannot be summed blindly over diffuse
guarded bands.

## Exactly where it breaks; conditional exponents

1. The reserve needs \(O(L)\) real P turns. A subsequent band of size
   \(Z^{1+c}\) tolerates \(O(Z^{1+\epsilon})\) early spoiled labels
   if \(\epsilon<c\), but attacks on unsettled cheaper resources
   are **not** free. Nor does the lemma allow arbitrarily many
   pre-spoils: \(O(m)\) is safely below the template density in
   each tested subset.
2. Old reserves in the two coatoms of \(s=FG\) do **not** imply
   \(sH\subset D\). In particular, while P tries to save \(Fh\) for
   each \(h\) in a template, S may fire \(Gh\) in a disjoint row.
   This can disqualify the entire row of \(FGh\) carriers even though
   P meets its guarantee in the \(F\) row. M3's actual paired-coatom
   example uses \(F=101,G=103\), with \(h\) a product of two pivot
   primes and a separate P tag. The budget here is \(\Theta(|H|)\)
   hostile plays, not \(O(m)\). Inside an inherited local ideal the
   product must already have survived in the *full* ancestor, not
   just in projections.
3. Pure outer roots \(r>\sqrt Q\) have no legal two-root carrier in
   quotient \(Q\); a larger packing capacity for smaller atoms does
   not repeal the geometric half-draft for these roots.

Consequently the proved reserve alone has **no new full-game decimal**.
`reserve_counterfactual.py` evaluates what particular otherwise-
unchanged M3 laws would predict if all the coatom and timing conditions
could justify replacing the price constant by 1:

| Counterfactual family | gain | length exponent |
|---|---:|---:|
| old scalar, \(K=1,\ T=1\) | .322748 | .677252 |
| overlapping law, \(K=1,\ T=6/5\) | .336096 | .663904 |
| overlapping law, \(K=1,\ T\uparrow2\) and all geometry still valid | .352548 | .647452 |

The last two values use a finite floating quadrature/interpolated
operator, not a certificate. The actual \(K=13/8,\ T=6/5\) grid
has gain .315083, consistent with M3's rigorous \(11/35\).
These are not predictions of the true exponent.

## A population-level variant, short of full coatom control

If legal reservation slots form \((\mathcal F\sqcup\mathcal G)\times H\)
and each S move can erase only one, P can preserve nearly half the
slots in **every macroscopic rectangle** simultaneously. For a family
of test sets \(X\), give each price
\((1+\lambda)^{s_X}(1-\lambda)^{p_X}\); on P's turn pick a slot of
largest incident price. His step decreases the total by \(\lambda\)
times this maximum; all prices weakly decreased before S can raise
them by at most the same amount. A starting S turn costs only
a factor \(1+\lambda\). At exhaustion,
\[
     p_X\ge |X|/2-O\big(\lambda |X|+\log(\#\mathrm{tests}+1)/\lambda\big).
\]
For rectangle tests in either row pool, \(\log\#\mathrm{tests}\)
is \(O(|\mathcal F|+|\mathcal G|+|H|)\). Thus the half-density
conclusion holds when that logarithm is \(o(|X|)\) (in particular
for comparable large row-pool sizes and macroscopic rectangles).

For *a fixed* positive-density \(H_0\subset H\) this prevents
simultaneous coatom spoiling across a diffuse Cartesian population:
almost every \(F\) has a positive fraction of \(H_0\), and for each
such \(F\), all but a vanishing fraction of \(G\)'s meet its saved
part of \(H_0\) in positive density. Otherwise the violating rows and
that saved part form a bad rectangle. It does not give one common set of
exceptional pairs for *all adversarial* future pivot subsets
\(H_0(F,G)\), nor establish the required single-slot preemption for
every earlier support. These are the two missing joints before deriving
any improved integer exponent.

`reserve_check.py` exhausts all \(2^{20}\) pivot subsets of a finite
linear-triple reserve and verifies the carrier gcd implication. It also
checks 1,200 weighted discrepancy steps exactly. The asymptotic density
is the probabilistic proof above, not a fit to that finite example.
