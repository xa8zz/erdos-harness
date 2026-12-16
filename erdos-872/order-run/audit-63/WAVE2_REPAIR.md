# From the mixed draft to a bound on a finite game

This supplements [three-fifths.md](../m2-upper/three-fifths.md) at `5febc45`.
The important repair is §4. It does not change the worker, the matrix,
the witness, or the admissible moves. All exponents here concern the
*length* of the game, not a count limited to particular targets.

## 1. What gets a price

At one node use the descending prime factorization of its first-crossing
root. Its normalized log sizes \(a_1\ge\cdots\ge a_r\) have residual
\(u=1-\sum_i a_i>0\). The first \(r-1\) heads each take at most half
the then remaining mass; the last takes more than half. Every deeper
atom is smaller than \(a_r\). An exterior support in the whole remaining
tag is a subset **not containing all of the current root**. Indeed, any
other root dividing this subset would divide the same tag. A word is a
sequence of such roots, the next profile rescaled by \(u\) on prepending.

Use the [common offer](../m2-upper/all-integer-pairs.md) on each support.
For total \(t\) and slack \(s=1-t\), first strip labels \(a_i>s\) and
subtract their costs from the unit capacity. With residual capacity \(R\):

- an empty residual gets 1, a singleton the inverse floor capacity;
- a pair gets the inverse of the largest feasible product of two positive
  integer counts;
- a larger residual whose two cheapest labels sum to more than \(s\)
  gets the inverse integer optimum \(1/(1+\lfloor s/\min a_i\rfloor)\);
- otherwise a residual of size \(k\) gets \(k^k\prod a_i/R^k\).

For the **comparison score** keep all exterior supports through degree 7
at a prime root and through degree 10 at a composite root. Each degree
is counted *before* stripping. The chart only uses subsets of this rule:
the exact-rank correction through rank 10 subtracts the full-root factor
it artificially included, and the rank-at-least-11 estimate uses at most
degree 10. Unknown or packed factors in the *numerical majorant* do not
receive integer bonuses. Dropping available discounts can only raise the
survival product. Do not use a prime degree greater than seven in the
true density to which the degree-seven oscillation estimate is applied.

## 2. Simultaneous budget, including ties

The arithmetic argument must control **every** possible opposing multiple,
not just words of generic primes. At a tied band point aggregate equal
log costs into label multiplicities. A support of distinct sizes has
at most the product of the multiplicities many physical representatives.
All supports in a donor must contain each compulsory label of any one:
otherwise their own cost plus that omitted copy exceeds capacity. No
compulsory label repeats. This proves the common stripping reduction.

The underlying [homogeneous inequality](../m4-oracle/hour6/real-budget/harmonic-budget.md)
uses the rational span of the costs modulo the common sum, **then** extends
scalars; ordinary real scalar costs viewed as one-dimensional vectors
would not work. Every support's vectors are centered and have just the
one sum relation. For a positive-face maximizer the weighted derivative
identity puts it in the centered slice. The displayed diffusion there is
the diagonal square-root sandwich of the projection off the constraint
columns. Its range and drift are tangent, with strictly positive diffusion
on that tangent space. For a squarefree monomial of degree \(k\), the
operator divided by the monomial is \(k(d+1-k)\ge0\). At a nonconstant
maximum on a positive-dimensional slice, the first nonconstant Taylor
term is nonpositive, but after a linear change its Laplacian is
nonnegative. Spherical averaging gives a contradiction, also in dimension
one by taking the second derivative. A constant slice permits passing
to a smaller positive face; a point slice contains every active edge's
uniform vector. This proves the claimed unit homogeneous load. The
argument works for centered circuits of differing sizes.

For the [nonlinear pair step](../m2-upper/all-integer-pairs.md#1-a-nonlinear-homogeneous-inequality),
distinct pair signatures are disjoint. With \(X=x_i+x_j,\ p=4x_ix_j\)
the gradient quadratic form is \(4p(X-p)\); the two weighted derivatives
are equal. For \(f(p)=1-(1-p)^{7/4}\) this yields the strict positive
operator sign when \(X<2/3+p/3\) and any higher edge survives (\(d\ge2\)).
For an exceptional pair put \(D=1-X\le(1-p)/3\). Disjoint edges contribute
at most \(7D^2/4\) by induction, edges retaining an endpoint at most
\(27D^2/4\) by the common quotient. The latter quotient kills both
endpoint vectors: any extra relation would lift, and eliminating the
omitted cost using the replacement sum would contradict independence
inside the original edge. Distinct replacements cannot coincide since
their sum identifies the omitted endpoint. Thus
\((17/2)D^2\le(3D)^{7/4}\le1-f(p)\). The pure-pair case uses
superadditivity of \(f(X^2)\) on total mass at most one.

The conversion to actual integer offers uses \(4hbN(7-3p)\ge4\) only
when an outside tied support could fit. The small-cost polynomial and
the concave endpoint bound in §2 of that note cover the two analytic
pieces. In the remaining 65 cells, on each interior the feasible counts
are constant; minimize \(hb\) at a vertex and use the positive derivative
\(N(7-6zM)\). Approaching a boundary by decreasing both costs preserves
its feasible list for a small enough step; the outer edges are also
covered by the analytic cases or by the same one-sided limit. For
\(X>1-t\) the omitted-endpoint proof uses
\(u^2\le\lfloor u\rfloor(2u+k)\) for \(u\ge1,k\ge1\). With an exact
singleton, rescaling the remaining capacity as in §3 leaves the required
slack. Finally, a [higher pair lock](../m2-upper/quotient-pair-locks.md)
forces every other support to replace just one label by at least two.
There is no simultaneous exact pair in this case. The quotient on the
whole locked signature therefore pays for all replacement sets together.

**Why no irrationality assumption on P is needed.** Fix the lower
macroscopic cutoff \(\alpha>0\). There are boundedly many prime copies
and finitely many possible incidence matrices and partitions into
equal-cost classes in a limiting donor. At this step the argument only
needs that the common-sum equations, projected to each supported edge,
force no nonzero rational linear relation inside that edge. If they do,
choose one such relation for each offending pattern and delete a narrow
strip around it on the *priced tags*. Otherwise work with the formal
vectors in the free rational space modulo the common-sum relations;
their independence is now literal. Positive actual costs evaluate these
vectors and distinguish the classes. Equivalently one can make a generic
perturbation in that solution space. Also remove the finitely many active
floor, lock, pair-lock, tie and resonance surfaces at fixed cutoff. These
are null strips in the tag measure, not restrictions on P. With strips
fixed, a sequence of violating donors as mesh tends to zero has a fixed
incidence pattern on a subsequence and a compact tied limit. Internal
repeats are excluded by the strips. Aggregating equal labels can only
enlarge the multiplicity bound. The tied budget contradicts a violation
after any fixed small common damping. This gives literal finite budgets.

## 3. The interleaved worker

The order in [mixed-band-transfer.md](../m2-upper/mixed-band-transfer.md)
is essential. If a common multiple of a root \(r\) and exterior \(d\)
exists, set \(g=(r,d)\) and \(m=r/g\). Then \(m>N/r,\ dm\le N\),
so \(d<r\). In a band \((L,H]\) with \(H^2<NL\), \(m\) must be prime:
two prime factors give \(m>(N/r)^2>N/d\). Consequently
\(z=d/g\mid d\) has \(N(L/H)^2<dz\le N\). Removing exterior slots with
this property costs a null strip in the limiting tag law. Thus a
same-band root preemption is a unit preemption **instead of**, not in
addition to, exterior preemptions. Earlier roots cannot hit later slots.

A regular tag has at most one slot in the band and all its exterior
slots precede its root. A live group of current discounted mass \(w\)
releases at most \(\gamma w\) upon preemption. The preceding greedy
worker action removed a maximum such mass, and the costs on the next
adverse action sum to at most one. A selected divisor or upset can
only drop groups. Previously preempted slots are charged once at band
entry. A premature first hit costs the *entire* cone and is never
serviced. A normal first hit banks its actual downset estimate immediately
before the hit. Service on repeats begins after at most two local P
openings. Remove repeat/service pairs from the worker clock: they do
not affect current or later slots, even after arbitrarily many intervening
moves. After the worker ends, finish nonempty active projections with
local passes as needed. No extra counted selection is introduced by a
pass. Worker S moves outside cones and root firings must also be paid.

Before a band there are \(O_{\alpha,\eta}(1+L/\log N)\) earlier worker
actions by the rough-number bound, plus bounded boundary actions.
Each such opposing action has \(O_\alpha(1)\) relevant divisors or hits
one future cone. Each incidence costs \(O(CN/L)\) by disjoint leaf cones;
each premature cone has cardinality at most \(N/L\). This applies also
to the final roots-only band starting at \(N^{1-\eta}\). Exterior worker
moves themselves number at most \(N^{1-\eta}\); root firings and
uncovered points are already negligible. Thus every bill is
\(o(CN/\log^c N)\) for fixed cutoffs and \(c<1\), uniformly in the
adversary and the starting downset.

## 4. Terminal padding: the missing comparison

The old bound \(z\sum_{k\le K}k^k/(k-1)!\) in
[`quotient_chart/README.md`](../m2-upper/quotient_chart/README.md)
accounts for **plain smooth** padding. It does not by itself justify
the strengthened mixed offers after stripping known locks; see
[`v2/rankN.cpp`](../m2-upper/quotient_chart/v2/rankN.cpp#L138-L155)
and the [refined tail](../m2-upper/quotient_chart/tail3/README.md#L59-L95).
For example heads \((.45,.27,.15)\) stop at the third factor with
residual .13. For a small appended atom \(x\), the first two heads
plus \(x\) have plain smooth price \(27(.45)(.27)x\), whereas stripping
the compulsory .45 gives at least \(4(.27)x/.55^2\), strictly larger.
The strict inequalities persist on an open set. The following bound
repairs the comparison.

Complete the terminal residual by an independent generic continuation
of the same canonical root law, priced by the **same** support rule.
This is only for comparison; there is no extra move on the physical
board. Infinite continuation fills the mass since every relative
residual is at most \(1/2\). Write \(K=10\) and \(z\) for the appended
mass at a given ancestor. For any exterior support of degree \(k\le K\),
its slack \(s\) is at least \(2^{-K}\):

- if \(r\le K\) it omits a head, even the smallest of which exceeds
  \(2^{-r}\) by the failed crossings and the final successful crossing;
- if \(r>K\), the first \(K\) heads are the largest atoms and leave
  mass at least \(2^{-K}\).

Every offer is at most the inverse integer optimum on the original
support. Stripped labels are forced to count one, and the smooth
alternative is the inverse of a relaxed real optimum. The integer
counts \(1+\lfloor s/(k x_i)\rfloor\) are jointly feasible. Hence
\[
       g(E)\le(k/s)^k\prod_{i\in E}x_i
              \le(k2^K)^k\prod_{i\in E}x_i.
\]
Old supports keep their price. Marking one appended member in each
new support, using \(\log(1+g)\le g\) and the elementary symmetric-sum
bound, increases the log denominator by at most
\[
     z\sum_{k=1}^{K}\frac{(k2^K)^k}{(k-1)!}.
\]
The same bound without \(z\) proves convergence of every product by
nonnegative summation. The cost constant is large but independent of
the word and its length. From \(j\) levels out, \(z\le2^{-j}\), so
the total ratio of finite to padded survival is bounded by a constant
independent of the block depth. This is the direction needed for an
upper bound.

## 5. Applying a positive matrix without inventing a Markov property

The completed profile is independent of the prepended root *before*
pricing. Initialize with two genuine inward levels (using their actual
discounts in the distribution, but bounding their total mass by unrestricted
moments). Conditional on deeper profile \(z\), two consecutive prime
residuals \(v,w\) have density proportional to
\[
    G(v,(1-w,wz))G(w,z)\,
    \frac{v^{-c}\,dv}{1-v}\frac{w^{-c}\,dw}{1-w}.
\]
No earlier outer factor has yet been prepended. The first subcell
comparison holds at each fixed \(w,z\); the marginal in \(w\) must
charge the variation of **both** discounts. See the details in the
[arithmetic report](certificates/WAVE2_CERT.md). Integrating a uniform
pointwise ratio preserves it. The guaranteed \(v\) mixture is used inside
each \(w\) subcell, then the \(w\) mixture, with each unassigned part
sent to the worst value. Only the vectors of *true* state masses need
satisfy \(m_{j+1}\le A m_j\). The artificial upper vector need not
regenerate these conditional densities.

For a positive vector \(v_*\) with \(Av_*\le Rv_*\), dominate the
initial vector by a fixed multiple of \(v_*\) and iterate by positivity.
The norm conversion, two unrestricted initial moments and §4 therefore
give \(J_d(3/5)\le C_0R^d\) for the **unpadded** true words, with \(C_0\)
independent of \(d\). Now apply Hölder to these same words as in the
[main audit](UPPER_AUDIT.md). The strict margin chooses a finite depth
first; only then choose arithmetic cutoffs, strip widths, damping and
mesh, and finally a sufficiently large starting board. No argument here
requires a density limit uniform in a growing depth.
