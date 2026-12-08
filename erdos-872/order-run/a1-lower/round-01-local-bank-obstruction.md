# Twin-star obstruction: why Boolean-lattice slot weights cannot fix the loss

**Scope.** This is an obstruction to a proof method, **not** an upper bound
on $L(n)$ or on any actual strategy's performance. It applies even to
nonmultiplicative local potentials that know the entire ideal of previously
protected divisors of an individual target. It does not exclude potentials
coupling targets/fibers, exploiting target-specific degrees, or requiring a
special invariant of the chosen play history.

Give a squarefree upper-half target $t$ on $k$ prime coordinates value
$b(I_t)\in[0,1]$, nondecreasing in the ideal $I_t$ of its proper faces
already contained in previously played carriers. A face is a set of prime
coordinates, representing its product. The empty face is vacuously included;
the full face is never a slot. All targets use the same value function on
coordinate-labelled ideals; it need **not** be symmetric in the coordinates.
Bank the sum of these values plus one credit per actual move (scoring only
exact targets is weaker). Consider a claim that on **every** such state
some Prolonger move prevents a decrease after every Shortener reply.

* If Prolonger chooses a live target in the prescribed family, then
  $b(\{\varnothing\})\le 2^{-(2^k-2)}$. The nested selector attains this.
* Even if Prolonger may play **any legal integer**, then
  $b(\{\varnothing\})\le 2^{-s_k}$ for
  $s_k=\sum_{k/2<j<k}\binom{k}{j}=(1/2+o(1))2^k$.

Thus changing constant slot weights into rank-dependent or
permutation-chain weights cannot yield $C^{-k}$ by this kind of all-state
round lemma.

## The gadget

Let $A$ be any nonempty proper face, $j=|A|$, and let $I$ contain every
proper subface of $A$ but not $A$. Construct two disjoint stars with $N$
live targets each. Within either star the $j$ atoms of $A$ are common;
all atoms at coordinates outside $A$ are private to each target. All
arithmetic atoms are distinct primes in $[X,(1+\epsilon)X]$, in ordered
subintervals according to coordinate, with $(1+\epsilon)^k<2$.
Take $n=\lfloor((1+\epsilon)X)^k\rfloor$. For any fixed $k,N$ there are
enough primes as $X\to\infty$, and every coordinate-wise product lies in
the upper half.

The same starting ideal $I$ can actually be realized at every live target.
For each maximal nonempty face $B\in I$ at each target, play an auxiliary
upper-half $k$-prime product matching this target on $B$ and using fresh
atoms elsewhere. Its intersection with another target of the same star is
at most $B\cap A$, a proper subface of $A$ already in $I$; with the other
star it is empty. Fill the intervening opponent turns with unrelated
upper-half primes. All these moves are mutually incomparable and the two
core products remain legal. If Prolonger is required to select only targets,
include these auxiliaries in the initial family and retire them by the
specified prefix. Reachability of a state is not a claim that this prefix
is forced under optimal play.

If Prolonger selects a live target of one star, Shortener plays the other
core, killing its whole star. Except for the one selected target, the
surviving star only changes from $I$ to $I\cup\{A\}$. Consequently a
nondecrease would require
$$
 2N b(I)\ \le\ N b(I\cup\{A\})+2.
$$
Let $N\to\infty$. This forces doubling for every addition of a face whose
proper subfaces are already protected. Add all $2^k-2$ nonempty proper
faces in increasing size. Since $b\le1$, the first assertion follows.

Now allow arbitrary integer moves and take $j>k/2$. Any integer at most
$n$ contains at most $k$ modeled primes, and cannot contain both cores
since $X^{2j}>n$. Let $A'$ be a core it does not contain. If the move
divides $A'$, that star is dead; otherwise $A'$ is legal and Shortener
kills its star. In the former case Shortener can make a neutral reply
with a fresh upper prime. In the surviving star, at most $k$ targets have
a private prime dividing the Prolonger move. All other targets have
acquired at most the new face $A$, since their intersections with the
carrier lie in their common core. Discarding any additional kills only
increases the upper estimate on the bank. Thus
$$
 2N b(I)\ \le\ N b(I\cup\{A\})+k+2 .
$$
Again doubling is mandatory. Start with every face of size $\le k/2$
protected and apply this successively to the $s_k$ remaining faces.
Monotonicity gives the desired initial-bank ceiling.

**Scale-separated version.** Put coordinate $k$ in a narrow interval near
$X^{u_k}$ and coordinate $i<k$ near $X^{u_i}$, where all $u_i>0$ are
fixed and $u_k>\sum_{i<k}u_i$. Define $n$ from the product of interval
endpoints, with total ratio less than two. For *every* $A$ containing
coordinate $k$, the two distinct cores cannot both divide an integer
$\le n$ since their largest primes alone have product $>n$. A carrier
contains $O_{(u_i)}(1)$ modeled primes; let $N\to\infty$ after fixing the
scales. First protect all faces without coordinate $k$, then adjoin every
proper face containing it. This gives the ceiling $2^{-(2^{k-1}-1)}$
even with arbitrary carriers. It also applies when the value function
is allowed to depend on those fixed coordinate-scale bins.

## Check

An attractive cut-down bank averages $2^{-u}$ over uniform maximal chains
of proper faces, where $u$ counts their unprotected nodes. For $k=4$,
$j=3$ and all faces of ranks 1 and 2 protected it has value $1/2$;
capturing just the common facet changes it only to $5/8$. The gadget has
12 targets per star. `python3 check_twin_stars.py` enumerates all 31,931
carrier supports of at most four atoms, even crediting both actual moves
and double-counting a hypothetically scored surviving target. Nevertheless
the initial bank of 12 is driven to at most $79/8$ after the reply.

Time from the previous checkpoint (01:19–01:28 UTC, rounded):
7 minutes theory/proof and 2 minutes coding and empirical falsification;
0 minutes formal verification.
