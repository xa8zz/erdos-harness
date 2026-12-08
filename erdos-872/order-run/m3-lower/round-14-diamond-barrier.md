# Which synchronized rank-two stock graphs can exhibit an adaptive gap?

For simple rank-two, equal-total product signatures on a
**complete count model** there is an exact graph obstruction.
A type is an edge \(uv\) of a simple graph \(G\) on prime
pools; every edge satisfies \(a_u+a_v=t\). A donor at budget
\(C\) may choose nonnegative integer \(k_v\), then take any
subvector of \((k_uk_v)_{uv\in G}\). Every type has fixed
nonnegative ticket value \(w_e\) and a scaled initial
population \(n x_e\). Repeated roles within an edge, multiple
copies of the same type, and additional correlated/guarded
availability are not this count model.

* If \(G\) has no two triangles sharing an **edge**, then
  for *every* budget, stocks and values the exact fluid
  score is the best supportwise static price. This includes
  all graphs on at most four edge types, and allows two
  triangles meeting at a vertex rather than an edge.
* The five-edge diamond of `da02313` has a strict adaptive
  gap for a specific budget, stocks and values. Every graph
  containing that diamond as a not-necessarily-induced
  subgraph can consequently have a gap: use equal vertex
  costs, budget three unit labels and zero value on all
  other edges. Downward subpickups give exactly the old
  relevant projections. If additional positive but tiny
  values are desired, their entire score is bounded by
  their total weighted stock, while the original static
  lower on the diamond restriction remains. Thus the
  universal no-adaptation property over all allowed
  parameters is precisely absence of the diamond.

Here "gap" compares adaptive complete-count minimax to the
best static **supportwise price**. A triangle by itself
can already violate the *individual dedicated* load at
three equal unit labels (three simultaneous corners vs
dedicated two per edge), without an adaptive improvement
over the best supportwise book. On a genuinely angular-safe
positive-dimensional equal-mass sector no odd component
is admitted in the first place: all normalized costs
on such a component would equal \(t/2\). These structural
claims are not true full-board exponent identifications.

## A support-preserving integer clique calculation

For every feasible donor and nonnegative linear gain
weights \(z_e\), it can acquire no more \(z\)-value than
some donor supported on **one clique**, using the entire
budget if helpful. That clique uses only edges whose
endpoints were already present in the original donor.
An edge dropped from an actual subpickup can be assigned
zero \(z_e\) and treated as absent in this argument.

First discard unused vertex contributions. For each
represented connected component \(j\) let \(C_j\)
be its spending and \(Q_j=\sum_{uv\in j}z_{uv}k_uk_v\).
If more than one component contributes positive gain,
then \(C-C_j\ge t\). Weighted Euler counting gives
\(\sum_{u\in j} k_u\partial_u Q_j=2 Q_j\), so some
occupied \(u\) has
\(\partial_u Q_j/a_u\ge2Q_j/C_j\). Adding
\(\lfloor(C-C_j)/a_u\rfloor\) more copies there
increases \(Q_j\) by at least
\((C-C_j)Q_j/C_j\), since \(a_u\le t\) and this
polynomial is linear in each individual variable.
Thus the entire \(Q_j\) can be magnified by \(C/C_j\)
within that same occupied support. Some such component's
full-budget value dominates \(\sum_j Q_j\), by
\(\sum C_j\le C\). A sole positive component is
already the required choice.

Within a bipartite component vertex costs alternate
between two constants \(s,t-s\). All weighted gain is
at most \(z_{\max}(\sum_L k_u)(\sum_R k_v)\); assign
the two integer totals to the endpoints of a highest-
weight already represented edge, using the same cost.
Within a nonbipartite component all vertex costs are
identically \(t/2\). If two occupied vertices \(u,v\)
are not adjacent, then with their sum fixed the gain
is linear in \(k_u,k_v\), since there is no \(uv\)
term. Move all their copies to the one with larger
partial derivative. No new vertex is introduced;
integrality and the cost are unchanged. Repeat until
the occupied vertices form a clique. This is the
elementary integer mass-merging argument, not a
fractional relaxation. If weights on absent stock
types are zero, apply the reduction to the graph
with those edges removed.

It follows in particular that a triangle-free graph
has the individual dedicated unit-load certificate
for **every** donor: apply the reduction with
\(z_e=1/B_e(C)\). Conversely the above three-unit
triangle gives overload once a triangle is admitted
on an appropriate diagonal. For pricing assign
\(z_e=(w_e-p_e)\mathbf1_{\{e\in\operatorname{supp} c\}}\)
and consider only this support subgraph. If all clique
cuts are stationary-feasible, the reduction gives
\((w-p)\cdot c\le\max_{e\in\operatorname{supp}c}p_e\)
for every donor/subpickup. The reverse follows by
restriction.

## Independent maximal cliques and the fluid value

In a diamond-free graph every maximal clique is an
isolated edge or a triangle, and their sets of edge
**ticket types** are mutually disjoint (vertices can
still be shared). By the preceding support calculation
the static price constraints factor as the Cartesian
product of their local books. In particular the best
static value is \(F(x)=\sum_T F_T(x_T)\). At an edge
the dedicated pure price is exact. At a triangle
all proper cuts are already paid by the pure component
prices (the equal-mass two-template lemma). Hence the
local gradient-hull lower property of
`round-14-minimal-overload` holds for each triangle,
including one with an actual joint overload.

For interior stocks smooth the finitely many local
price minima and sum them. Choose the clique whose
gradient contains the largest individual marginal
price anywhere. Its locally maximizing pickup gains
at least that price minus the vanishing smoothing
error; any next S deletion in any clique costs at
most this global maximum. All other coordinates
of the intended pickup can be declined in the
downward-complete model. The same paired potential/
Taylor estimate of `round-14-minimal-overload` gives
the matching static lower until a stock is small.
Formally on a boundary, removing any zero type
removes an edge from \(G\) and cannot create a
diamond. Static prices extend from the residual
graph by pricing absent types at \(w_e\), or
restrict in the reverse direction: the downward
cut projects away those zero rewards. Consequently
the boundary static value is exactly the residual
one. Induct on the finite number of remaining edge
types and retire a first \(\delta n\)-stock with
\(O(\delta n)\) loss by Lipschitz continuity. This
also covers disconnected and zero-value components.
The static upper still uses one largest-price
remaining slot per S turn. Thus every diamond-free
model has the claimed zero adaptive improvement.

`python3 -B check_graph_cliques.py` exhausts the
graphs on five vertices and all four-unit donations
at two choices of nonnegative edge gains. It checks
the support-preserving clique comparison, not just
an unconstrained maximum somewhere else in the graph.
