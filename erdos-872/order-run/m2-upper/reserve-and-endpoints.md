# What can actually obstruct a joint endpoint donor?

For live slots \(d_i\) in M1's endpoint game, one maximal P move
contains all of them iff \(l=\operatorname{lcm}(d_i)\le N\) and
\(l\notin U\). It cannot already belong to the downset \(D\), and then
extends to a live maximum. Dually a single minimizing S move kills
all live tags \(t_i\) iff their gcd is at least 2 and is not in \(D\).
In particular the product of any set of still-live primes is legal
if it fits: a prior minimal S divisor involving one of these primes
could never have been selected while leaving that prime live. Endpoint
normal form alone does not shrink the static cloning budget.

## A local robust repacking obstruction, not a global exponent

Let \(m\) primes \(q_j\) in a bin already have singleton protection
by earlier proper selections divisible by \(\ell^2 q_j\), \(\ell\)
an outside marker prime. Fix \(k\ge2,\delta>0\). Suppose
\(\ell(\max q)^k\le N\), and that the relevant prior possible
obstructions involving at least two labels can be excluded with
\(O(m)\) forbidden label pairs: e.g. for each of \(O(m)\) earlier
selections of the form \(\ell^\epsilon\prod_{j\in I}q_j\),
\(\epsilon=0,1,\ 2\le|I|\le k\), exclude one pair in \(I\).
If this last hypothesis fails, the lemma cannot be invoked.

Choose \(M=C_{k,\delta}m\) random *pairs* of independent uniform
\(k\)-sets. For every \(W\) of size at least \(\delta m\), each pair
has probability at least \((\delta/2)^{2k}\) to lie wholly in \(W\).
The binomial lower-tail bound and a union bound over \(2^m\) sets give
\(\gg_{k,\delta}m\) internal pairs in **every** \(W\), with probability
tending to one for sufficiently large constant \(C_{k,\delta}\).
The expected number of candidate intersections of size at least two is
\(O_{k,\delta}(1)\); so is the expected number touching a prior forbidden
pair. Remove both candidates' entire pairs for such defects. Markov
removes only \(o(m)\) pairs with high probability. The surviving
candidate family is **linear**, and every \(W\) still contains both
sets of some pair.

P ensures that one candidate \(R\) from each pair has a *proper*
witness divisible by \(\prod_{j\in R}q_j\): play
\(\ell\prod_{j\in R}q_j\). If this proposal already divides a previous
selection, that selection is a sufficient witness, without a turn.
A hostile selection that blocks a candidate without witnessing it
must divide the proposal and involve at least two of its labels:
all smaller one-label divisors were immune from the singleton seeds.
By linearity such a selection endangers at most one candidate. After
each opposing move secure the endangered candidate's mate if its pair
is unfinished; otherwise process an arbitrary unfinished pair.
Equal-sized distinct proposals do not spoil each other. This costs
\(O_{k,\delta}(m)\) turns; it does **not** make the effects of those
opposing turns in the rest of the game free.

Consequently in any later \(p\)-fiber, \(p\) prime outside these labels,
\(p(\max q)^k\le N\), every residual group of \(\ge\delta m\) live
\(p q_j\) slots contains a legally packable \(k\)-set **even after
local service began**. For the secured \(R\), an outside divisor of
\(p\prod_R q_j\) divides the protected base product. An inside divisor
is \(p\) or a multiple of some live \(p q_j\), and a comparable
multiple also contains one of those live slots. Therefore the joint
carrier is legal and extends to an endpoint maximum. If \(p\) and
all the \(q_j\) are in \(D\), one S move can kill at most one of the
indicated slots. For the conditional *slot-ownership* payoff this lets
P preempt at least a \(k/(k+1)-O(\delta)-O(k/m)\) fraction of an initially
live equal-weight cohort, until fewer than \(\delta m\) remain. It is
not a statement about every future leaf target.

## The composite-prefix and density reservations are real

On \(N=10,000\) the legal history \(30,\ 606=101\cdot2\cdot3\)
leaves both \(101\cdot13\cdot2=2626\) and \(101\cdot13\cdot3=3939\)
live, but \(7878\), their lcm, is dead. The base pair \(2,3\) was
already shielded by \(30\). Its lift fails at the proper prefix \(101\).
For general \(s\) the *same* candidate pack must escape the guards
at every coatom \(s/p\), not just be plentiful separately for each.
An ordinary small-bin preparation has no theorem paying the extra
turns across all those interacting supports. This example is an
unrestricted legal history (the same obstruction statuses can be read
as \(D\) containing the base product and \(U\) its guarded lift);
no claim of optimal play is involved.

There is also no implication that exactly-on-threshold capacity events
move a full pressure. At fixed depth, equality of two distinct
macroscopic subset log sums, or equality to 1, is a null hyperplane
under the absolutely continuous prime profile laws; a strictly
shrinking strip vanishes after the usual weighted-tail cutoff. One
needs a positive-measure overlap, a coatom obstruction, or a genuinely
nonuniform set of valuable labels. The extensive [two-column mean
effect](depth-three-core.md) supplies the last mechanism on conditional
states, not its adversarial prevalence on the initial full board.
