# Which games can actually remain after legal integer moves?

**True reachability theorem, not a strategy forcing a position.** Up to
isomorphism, the possible remaining boards include *every* finite
order-convex subposet of divisibility, with any prescribed finite number
of disjoint copies. Conversely every remaining board is order-convex:
if \(a\mid b\mid c\) and \(a,c\) survive, any move comparable to \(b\)
would also have been comparable to \(a\) or \(c\).

## Construction

Let \(T\) be the desired nonempty finite set of integers. By multiplying
everything by a new prime we may assume \(1\notin T\); this preserves
convexity. Write \(D=\downarrow T\) for all divisors of its elements.
Convexity says \(B=D\setminus T\) is a divisibility downset. Choose a
prime \(t\) not dividing any element of \(D\). Set \(E=D\cup tB\);
it too is a downset. Let \(P\) be the prime support of \(E\), and set
\(K=\max E\) (or any larger common ceiling when comparing two families).
Choose a prime \(u>2K\). The minimal nonmembers \(F\) of \(E\) **in
the monoid on \(P\)** form a finite antichain: each has the form
\(p e\) with \(e\in E,p\in P\).

Choose \(k\) primes \(q_i\) in a sufficiently distant interval
\([Q,2Q)\), and put \(n=K\max q_i\). Now \(q_iq_j>n\) (also for
\(i=j\)), \(q_i u>n\), and the following moves all fit:

1. Every prime at most \(n\) outside \(P\cup\{u,q_1,\ldots,q_k\}\).
2. Every element of \(F\), the integer \(u^2\), and \(u e\) for
   each maximal \(e\in E\).
3. For each \(q_i\), every \(q_i t b\) with \(b\) maximal in \(B\).

Their union is an antichain, so *every* order of these moves is a legal
history. Indeed \(F\) cannot divide elements of \(E\); the remaining
carriers are separated by \(u\) versus \(q_i\), by maximality within
their respective lists, and by the initial prime exclusions. Maximal \(e\)
are \(>1\), \(u\nmid e\). Outside primes hit none of the carriers.

Any surviving integer contains only allowed primes. If it has no \(q_i\),
it either contains \(u^2\) or a forbidden \(f\), or equals \(u^a e\)
with \(a\in\{0,1\}, e\in E\); the latter divides one of the \(u e_{\max}\).
Otherwise it is \(q_i e\) with \(e\in E\); all \(e\in B\cup tB\)
are removed by the third group. Conversely each \(q_i e\) with \(e\in T\)
is untouched. For the only subtle direction, \(e\mid tb\) would imply
\(e\mid b\) since \(t\nmid e\), impossible since \(B\) is a downset.
Also \(tb\nmid e\). Different \(q_i\) copies have no comparable pair.
This proves exact isomorphism. It works for prime powers, not only
squarefree vertices.

For a **common board** for two constructions take common \(K,u,q_i\).
For a specified player to move, include as an extra disjoint component
\(\{v,va,vb\}\) on three fresh primes in the requested \(T\), then clear
it either by \(v\) (one move) or \(va,vb\) (two); the resulting position
does not depend on that choice. In the applications below we need just
one copy and \(n=O(K^2)\): a prime \(q\) in a fixed large constant
multiple of \(K\) works, since \(\max F\le K^2\) and \(u=O(K)\).

## Two different labels are not two independent copies; even disjoint copies need tempo

On the actual board \(n=105\), play every prime except \(2,3,5,7\),
and \(4,9,25,49,30\). The 28 moves leave exactly
\(7\{2,3,5,6,10,15\}\). Its comparability graph is \(C_6\).
After any first move it becomes the three-vertex path. Hence its exact
remaining values are \((L_P,L_S)=(2,3)\) and both ending parities are
possible. This violates the nonnegative-incentive assumption (2.3)
of [Hanner's original mean theorem](https://projecteuclid.org/journals/pacific-journal-of-mathematics/volume-9/issue-1/Mean-play-of-sums-of-positional-games/pjm/1103039454.pdf)
and the fixed-parity hypothesis of [well-tempered scoring games](https://arxiv.org/html/1112.3610v1).
It does **not** prove the nonexistence of a possibly nonadditive
arithmetic mean. The underlying graph game is known as the
[competition-independence game](https://doi.org/10.3390/math8030359).

## Polynomial gap for unlabeled histograms

Take two center primes \(a,b\) and \(2m\) private primes \(p_j\) in
\([Y,2Y]\). The live family is \(\{a,b\}\) together with one pair
\(h_j p_j\) for each \(j\), \(h_j\in\{a,b\}\). It is order-convex and
is the union of two stars. In A the leaf counts are \(2m-1,1\);
in B they are \(m,m\). In each star a first choice of its center
eventually earns 1, or a leaf earns the number of leaves (the remainder
are isolated). With S first A is exactly 2, B exactly \(m+1\): S can
fire one center and P can take a leaf of the other; if S starts with a
leaf, P can even take a leaf in the other. P-first values are \(2m,m+1\).

The construction on a common \(n\asymp Y^4\) makes the root \(q\) the
same on both boards; choosing constants with \((2Y)^4<n\) places all
the \(a,b,p_j\) on the same side of the limiting boundary \(1/4\).
For each fixed uniform prime-log grid they eventually occupy one bin,
and the complete live profile histograms agree. PNT permits
\(m\asymp Y/\log Y\). The two prehistories have the same length even
without the tempo gadget: the extended downsets have the same number of
singleton and pair faces, no triangle, and all their maximal faces are
pairs. The count of minimal nonfaces (all squares and forbidden
distinct pairs) is thus also the same. Consequently the same player is
to move. This is a **polynomial separation on true continuations**,
not a lower or upper bound on the opening values.

`python3 residual_realization.py` replays original integers, not just
their symbolic projections, checks exact continuations by unpruned DP,
and verifies every one of the 81 nonempty convex subfamilies of the
nonempty Boolean lattice on three primes. Same-board star pairs include
\(n=4,507,609\), both at depth \(316,495\); three-copy and prime-power
examples are tested separately.
