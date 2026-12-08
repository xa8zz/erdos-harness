# Exact minimax for a fixed transverse logarithmic prime profile

**Scope.** This is an asymptotic minimax theorem on actual *labelled*
knapsack positions with a specified target payoff, not a multiplicity-
profile quotient and not a claim about the unrestricted exponent. The
number of pools and their positive relative log sizes are fixed before
the integer cutoff tends to infinity. In particular all carrier ranks
and the number of possible types below are bounded independently of
the cutoff.

## Statement

Fix \(d\), positive \(a_i\), and \(\sum_i a_i<1\). Assume the finitely
many nonnegative integer vectors under consideration have distinct
costs \(s(j)=\sum_i j_i a_i\), and no nonzero vector has cost exactly 1.
It suffices to take \(1,a_1,\ldots,a_d\) rationally independent.
Pool \(i\) has \(m_i=N^{a_i+o(1)}\) distinct prime labels of
individual log-cost \(\log_N p=a_i+o(1)\) uniformly, with different
pools disjoint. For example use a fixed multiplicative interval about
\(N^{a_i}\). Each vertex is a nonempty set of labels with product at
most \(N\); more than one *distinct* label of the same pool is allowed.
The targets are all \(M_*=\prod m_i\) sets with exactly one label from
each pool. Score the number of these targets allocated to the terminal
downset in the [one-sided endpoint game](round-02-endpoint-bridge.md).
The empty face is absent. Define, for \(\emptyset\ne S\subseteq[d]\),
\[
 b_S=\max\left\{\prod_{i\in S} k_i:
    k_i\in\mathbb N,\ k_i\ge1,\ \sum_{i\in S} k_i a_i<1\right\}.
\]
Then the minimax score, for **either starter**, is
\[
   \left(\prod_{\emptyset\ne S\subseteq[d]}\frac{b_S}{b_S+1}
              +o(1)\right)M_* .                                \tag{1}
\]
These are matching strategies on the *same* non-product game.
Any outside primes and prime powers may be included without changing
this target-payoff game: map a real play to the product of its
distinct labels in the allowed pools. Every eligible squarefree
divisor of the play divides that projection, and a unit projection
claims no scored or virtual vertex. The weighted shadow argument
in [the radical retraction](round-03-squarefree.md) applies.

## Size separation, including deviations

A type \(j=(j_i)\) is an unordered set of \(j_i\) distinct labels
from each pool. There are \(M_j=\prod_i\binom{m_i}{j_i}
=N^{s(j)+o(1)}\) such slots. The feasible types are eventually exactly
\(s(j)<1\). Their number and coordinate counts are fixed. Process
types in increasing cost. The player enforcing the stages claims
at least one live slot of the current type per own turn; thus before
that type only \(o(M_j)\) moves have happened. A carrier captures only
\(O(1)\) slots of any fixed type. A direct earlier S move on a type-\(j\)
slot preempts at most one such slot. If it has a proper S-owned
divisor it is of course already lost; precisely those with all proper
subfaces down are called *eligible*. Eligibility is fixed when all
cheaper types are settled. Up to \(o(M_j)\) exceptions all initially
eligible slots are still live (already-down exceptions only help P).
Within a stage any S action can remove at most one eligible slot:
a proper divisor was already down, and any other divisor of a slot of
that type would be the slot itself.

A future-type S move during this stage may interdict an entire
**joint** carrier, even if no live current slot was killed. Such
generators must not be dropped on a pointwise argument. For a fixed
carrier type \(\beta\), a uniformly sampled labelled embedding
contains a specified type-\(j'\) face with probability \(O(1/M_{j'})\).
So the \(O(M_j)\) S moves so far of types of cost **above** \(s(j)\)
forbid \(o(1)\) of the embeddings of \(\beta\), uniformly in that
history. Earlier lower-cost forbidden subfaces can instead forbid
positive density. The next two steps are needed precisely for them.

## P's lower: protect repeated-pool faces on cylinder tests

Call a type *transverse* if every coordinate is 0 or 1. On a
nontransverse type \(j\), P uses only single-slot claims; there is no
assumption he wins the full cloning rate here. Order the \(|j|\) input
coordinates temporarily. A cylinder test is an intersection of sets
each of which omits at least one labelled input coordinate; combine
all restrictions omitting coordinate \(l\) into one arbitrary Boolean
function of the other \(|j|-1\) variables. There are at most
\(\exp(o(M_j))\) tests: the logarithm is
\(O_j(\sum_i j_i M_j/m_i)\). Let \(g_X(x)\in[0,1]\) be the fraction
of orderings of an unordered slot \(x\) accepted by test \(X\).

P can guarantee, for **all** tests simultaneously,
\[
 \sum_x g_X(x)1_D(x)
       \ \ge\ \tfrac12\sum_x g_X(x)1_{\rm eligible}(x)-o(M_j).
                                                               \tag{2}
\]
Indeed give each test a positive price, initially 1, and on a P turn
take the live slot of highest incident price \(\sum_X W_X g_X(x)\).
Multiply each price by \(1-\lambda g_X(x)\). On an S hit multiply
by \(1+\lambda g_X(x)\), and do nothing on an S miss. The loss in
total price on P's turn pays the next gain by S since each price has
weakly decreased. An unmatched initial S hit costs a factor at most
\(1+\lambda\). Taking logs for each test and using the uniform
quadratic error in \(\log(1\pm\lambda g)\) bounds the excess S count
over P count by \(O(\lambda M_j+\log(\#X+1)/\lambda)=o(M_j)\), with
\(\lambda\downarrow0\) appropriately. Include the earlier exceptional
slots in the uniform error. The test for ordered distinct tuples follows
by multiplying by the fixed permutation multiplicity. Equivalently
one can sample tuples with replacement and discard coincident labels
at \(o(1)\) normalized cost.

## The legal-box lemma on transverse slots

Let \(S\) be a transverse type and \(H\) **any** set of at least
\(\delta M_S\) currently live slots, \(\delta>0\) fixed. Take
\(\beta_i=k_i\) on \(S\) attaining \(b_S\), zero elsewhere.
There is a legal carrier of this type with **all** its \(b_S\)
corners in \(H\), uniformly over the history and over \(H\).

Initially with replacement the probability that a uniform labelled
box has all its corners in \(H\) is at least \(\delta^{b_S}\).
This is the elementary complete multipartite box inequality: clone
the input coordinates one at a time. Conditional on all other
coordinates the expectation over the independent clones is a power
of the corresponding one-coordinate expectation; apply Jensen at
each cloning.

Into this box count insert the \(D\)-indicator for **every** face of
the box of cost below \(s(S)\) that is nontransverse. Process these
inserted factors from the largest faces down. For a chosen face \(f\),
condition on the labels outside \(f\). Every remaining other factor
is either independent of at least one of \(f\)'s input coordinates,
or is its own single factor. Indeed a larger nontransverse face
containing \(f\) was processed first, and no transverse corner in
\(H\) can contain all of \(f\) because \(f\) repeats a pool.
Thus the product of the other Boolean factors is exactly a cylinder
test on \(f\), *even when \(H\) depends on the actual play*. Apply
(2), paying a factor \(1/2\) and an \(o(1)\) normalized error.
The eligibility indicator introduced by this substitution is redundant:
all proper nontransverse subfaces were explicitly required and have
not yet been removed; every proper transverse subface is below a
corner of \(H\), hence already down if strict. (The possible coatom
equal to a whole \(S\)-corner cannot occur inside a face of cost
**less** than \(s(S)\).) A slot's eligibility is thus 1 whenever
the remaining factors are 1. Remove its indicator and continue.
This is a finite, if potentially very large, list of substitutions.

Consequently the box count with all lower guards satisfied is at
least \(2^{-C_\beta}\delta^{b_S}-o(1)>0\) for some fixed \(C_\beta\).
Equal-cost faces are its transverse \(S\)-corners by the separation
hypothesis and are all live; classes above cost \(s(S)\) have only
the sparse direct off-stage S generators already bounded. Repeated
labels in the same box cost \(o(1)\). Thus at least one genuinely
legal integer carrier exists, with no factor in the actual S upset.
It claims all corners in a single P turn. This argument does **not**
say every box is legal, or that two arbitrary coatom reserves intersect.

## Exact pricing on the target types

Track those terminal tuples whose transversal projections in all
completed transversal stages are down. At the start of a transversal
stage give each slot \(x\) the number \(w_x\) of those completions
using it. These weights may be fixed for this whole stage. They
satisfy \(0\le w_x\le M_*/M_S\) and sum to the tracked count
(every target has exactly one such projection). If premature slots
were lost they cost \(o(M_*)\).

For the lower bound apply the box lemma to the highest
\(\lceil\delta M_S\rceil\) remaining slots by these weights. P captures
\(b_S\) among them while possible. For every weight threshold, as
long as \(\lceil\delta M_S\rceil\) entries above threshold remain,
all these P captures were above threshold; S can take at most one per
turn. The final above-threshold P count is at least
\(\frac{b_S}{b_S+1}\) times its initial count minus
\(O(\delta M_S+b_S+1)\). Integrate thresholds to give the same
fraction of the tracked weight, with error \(O(\delta M_*)+o(M_*)\).
There are finitely many stages; take \(N\to\infty\) then
\(\delta\downarrow0\). At the final transverse stage this is actual
target down-mass.

For the upper bound S enforces the transversal stages in ascending
cost, actually taking a current slot of greatest residual completion
weight. Earlier nontransverse slots need not be settled on this side:
they do not divide a transverse target, and the one-sided formulation
allows arbitrary live S slots. Every P carrier captures at most
\(b_S\) slots of the current type, by the knapsack definition and
factorization. Pair each P sweep with the preceding greedy S choice:
the saved mass on that turn is at most \(b_S\) times its price.
An unmatched P opening costs \(O(b_S M_*/M_S)=o(M_*)\). Prior
premature actions on this type again cost \(o(M_*)\). Thus at most
\(\frac{b_S}{1+b_S}\) times its weight survives, up to \(o(M_*)\).
Applying successively to the same tracked-completion count finishes
both sides of (1).

**Wall for the opening exponent.** The absolute density lower bound
in the box lemma can be vastly smaller than any available arithmetic
sample at growing rank; the proof first holds *all* \(a_i,d,\beta\)
fixed. No rate uniform in \(d\asymp\log\log N\), no treatment of
coincident support sums in every actual profile, and no outer-to-inner
reinitialization of the conditional regularity is claimed by (1).
