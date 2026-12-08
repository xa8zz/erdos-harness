# Every prime, pair, and triple gives a full-board \(7/12\) upper

**True minimax claim, submitted for blind audit.** For both starters,
\[
                  L(N),L_S(N)\ll N/(\log(2N))^{7/12}.
\]
This is not a numerical fit, nor a theorem about just one restricted
prime profile. The argument uses this track's [mixed-band transfer](mixed-band-transfer.md)
in the original robust envelope, so does not even need to transfer
back from a squarefree-only board. The reduction to the unweighted
knapsack complex is consistent with it. No exact exponent is claimed.

## The simultaneous budget is an additive-hypergraph Lagrangian

At each parent, offer prime, squarefree pair and squarefree triple
**exterior** slots, at all eligible sizes up to \(N^{1-\eta}\) as in
the mixed-band lemma. For a factor of size \(x=\log_Np\) use the prime
cost \(1/\lfloor1/x\rfloor\) away from its reciprocal boundaries;
for pairs and triples use respectively
\[
                             4xy,\qquad 27xyz .
\]
There is no majority requirement. Prices are multipliers \(1/(1+g)\).
As usual first bound factors below by \(N^\alpha\), require distinct
factor log sizes within a composite separated by a fixed \(\zeta>0\),
insert reciprocal integers as band boundaries, and take a fixed fine
mesh. A \(1-o(1)\) uniform reduction of costs at finite mesh suffices;
the limiting moment below has a strict margin.

Here is the load-bearing fact. Take **distinct** positive numbers as
vertices and any hypergraph with edges of size two or three whose
vertex sums equal \(t\). For arbitrary nonnegative \(Y_v\) of sum 1,
\[
        \sum_{\{i,j\}\in E}4Y_iY_j+
        \sum_{\{i,j,k\}\in E}27Y_iY_jY_k\le1.                 \tag{1}
\]
Maximize the polynomial, choosing a maximizer of minimum support.
Each two positive vertices must co-occur in a positive edge: otherwise
varying their weights at fixed sum makes the polynomial linear, so one
could delete a vertex. If the positive support contains a two-edge
\(\{a,b\}\), every other \(x\) must join \(a\) and \(b\) in triples.
Consequently the set of other vertex values is closed under both
\(x\mapsto a-x\) and \(x\mapsto b-x\); the forced third labels are
distinct and outside \(\{a,b\}\). A finite nonempty set cannot be
closed under translation by \(a-b\ne0\). If instead the positive
edges are all triples, each pair extends **uniquely** to a triple.
For a vertex of value \(x\) and support of size \(s\), the partners
in its triples partition the other vertices into pairs summing to
\(t-x\). Thus \(\sum_v v-x=(s-1)(t-x)/2\) for every such \(x\).
Distinct values imply \(s=3\). The only positive maxima therefore
come from a single edge; AM–GM proves (1).

Apply (1) to a donor's distinct macroscopic log sizes, aggregating
the total log mass of all its prime labels at a given size. Expanding
a product of aggregated masses sums the prices of all labeled
assignments. Composite offers have distinct factor sizes. With
remaining donor mass \(R\le1\) their sum is at most \(R^2\), by
homogeneity in degrees 2 and 3. To include primes in the same band
\((N^l,N^h]\), use \(s=\lceil1/l\rceil-1\) and cost \(1/s\) on
its primes. For \(k\) such primes in a donor, the other factors have
\(R\le1-kl\). If \(k=s\), no composite in the band fits in the
leftover (the selected primes are strictly larger than \(N^l\)).
Otherwise \((1-kl)^2\le1-k/s\).

For a finite-width band one uses compactness, **not** an assumption
that the opponent's factor sums are generic. If a fixed excess above
unit load persisted along widths tending to zero, extract a subsequence
with fixed factor count (at most \(1/\alpha\)), prime-band count and
cost denominator, fixed offered incidence patterns, limiting factor
sizes, and limiting band point \(t\). Within each offered composite
the \(\zeta\)-separation still makes the limiting factor sizes distinct;
aggregate coinciding donor sizes from *different* slots. Every offered
two- or three-edge now sums exactly to \(t\). A factor in an offered
composite is not a band prime (width \(<\alpha\)). The preceding
argument contradicts the excess, also at an endpoint by the
\(k=s\) test before taking the limit. Scale down all costs by a
common factor close to 1 to obtain literal finite unit budgets.
Regularize terminal tags as in the mixed-band transfer: repeated
macroscopic factors, nearly coincident distinct subset sums, the
exterior/root resonance \(dz\approx N\), and the small remaining
quotient tail have vanishing weighted cost in the successive
fixed-depth limits. In particular (1) handles engineered **donor**
ties; regularization is only used to omit offending **tag** discounts.

## Compressing the unrestricted root law

Use A2's canonical root \(r\), residual log fraction \(u\), and the
fixed-depth joint kernel \(\prod da_i/a_i\) on the ordered root factors
with only the final prefix crossing. Its tilt is \(u^{-c}\). A descendant
tag divisor at this parent is exterior precisely when it does not
contain the whole top root (on these disjoint cones). A prime root has
measure \(du/(1-u)\), \(0<u<1/2\).

To bound survival from above, keep the exact floor prime price for
known factors; for an unknown atom \(x\) use the weaker \(1/(1+x)\).
The resulting smooth loss from any group of unknown atoms is minimized
by concentrating their mass as much as its cap permits. Indeed, at
fixed \(x+y\), moving mass from the smaller to the larger can only
decrease each surviving denominator product: a common external factor
gives \((1+cx)(1+cy)\), an edge using both gives \(1+cxy\). This
also handles triples, including interactions with held-fixed
coordinates. When merging descendant atoms, the condition of omitting
some head factor is unchanged.

* For top ranks 1 or 2 the heads and \(u\) are known. If the next
  child is prime with quotient ratio \(v\), keep its leading atom
  \(u(1-v)\) with exact prime price and merge its remaining mass into
  one smooth \(uv\). For a composite child, each of its factors and
  all later factors is at most \(u/2\): compress the tail into two
  smooth atoms \(u/2,u/2\). Apply every exterior pair/triple on this
  short list; never discount a set containing the whole head.
* For top rank 3 keep its three exact heads, merge the tail into one
  smooth \(u\), and exclude the full head triple. No child type is
  needed in this rank's upper price.
* In top rank at least 4 *every* pair/triple is exterior. The descending
  partial sums of the three leading atoms are at most
  \(1/2,3/4,7/8\): each of the first three prefix crossings failed.
  Thus \((1/2,1/4,1/8,1/8)\) majorizes the entire unit-mass vector.
  Taking smooth singleton prices everywhere gives the uniform upper
  \[
      H_4=\prod_{j=1}^3 \prod_{|S|=j}(1+j^j\prod_{i\in S}x_i)^{-1}
            =0.0494034614661\ldots
  \]
  at precisely this four-atom vector. Equal synthetic atom sizes are
  just an algebraic bound *after* pricing the distinct true factors.

The missing log mass \(z\) in a finite terminal tag causes no
depth-dependent exponential loss. Append artificial smooth atoms of
arbitrarily small sizes totaling \(z\), without changing the known
heads or child caps. Their aggregate new log-denominator is bounded
by \(z(1+4+27/2)\): charge each new pair or triple to a new member
and bound the other first/second symmetric sums by 1 and \(1/2\).
The product of the resulting \(e^{O(z)}\)'s is bounded uniformly in
block depth since \(z\le 2^{-j}\) with \(j\) levels remaining. Treat
the last, childless step with the finite full moment. Floors/continuum
passage use the previously proved fixed-depth \(c'>c\) moment cutoff,
not a growing-depth interchange.

## Directed matrix certificate

Use one composite type and prime types binned by \(u\). Entry \(B_{ij}\)
integrates the upper price for child *type \(j\)* over the tilted law
of the *parent type \(i\)*. For its composite row start with
\(H_4(M(c)-I(c))\), the full composite moment times \(H_4\), using A2's
rigorous Buchstab and prime-moment enclosures. Add only the positive
parts of the excess prices from ranks 2 and 3 over \(H_4\).

For rank 2 integrate in \(u,a\) with
\(b=1-u-a,\ (1-u)/2\le a\le\min(1/2,1-2u)\);
the density is \(u^{-c}/(ab)\). For rank 3 integrate in \(u,a,b\) with
\(t=1-u-a-b,\ a\le1/2,\ a+2b\le1,\ u<t\le b\le a\);
the density is \(u^{-c}/(abt)\). These coordinates remove the singular
terminal quotient from the interval-box geometry. The code includes
*every possibly intersecting cell* and possibly extra cells. Each
denominator, each atom input to a monotone price and each child
endpoint is bounded in the direction that gives an upper sum.
Individual \(u^{-c}du\) cell masses use upward/downward integer roots
of the primitive. All upper products and additions are rounded with
integer ceilings; no floating point enters a sign decision.

`global_triples.py 7/12 --grid 480 --bins 20` gives
\[
       \max_i (Bf)_i/f_i \le 1.986263623244986 <2 .
\]
Here \(f\) is a positive integer vector found by 30 power iterations
and checked **entrywise exactly**. At grid 960 with 24 prime types
the independent enclosure is \(1.978695277326539<2\).
Thus for a sufficiently large *fixed* block, the upper discounted
moment is \(<2^d\), including the bounded terminal error. Use the
strict margin to pick finite cutoffs, separations, damped prices and
bands, then let \(N\) tend to infinity. The mixed-band load transfer
and the uniform-in-downset \(V_2\) induction close exactly as in the
previous block theorem. Both starter embeddings are unchanged.

`triple_budget_check.py` separately tests 14,088 exact integer donor
profiles (including repeated costs) and 878 rational majorization
comparisons. This is a mathematical/computer certificate, not a Lean
formalization. The baseline composite moment and the prior minimax
worker lemma are dependencies, not re-proved by numerical sampling.
