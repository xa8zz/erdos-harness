# Six-type exhaustion-tree minimax: exactly 449/11

Use M2 `25335fb` `endgame/adaptive-four-pools.md`: the six
types \(a,b,c,d,e,f\) are the edges of \(K_4\), with stocks
\((N,N,N,N,N,N)\) and weights \((10,17,4,11,9,8)\).
The advertised pickup menu consists of all subpatterns of a
single-type double or of triangles \(abd,ace,bcf,def\).
M2's physical S policy earns the upper \(449N/11+O(1)\),
strictly better than its least single-priority book \(245N/6\).

That phased coefficient is **exact for the full count relaxation**.
On the complete inventory its value is \(449N/11+O(1)\) for both
starters. There is no stricter bound obtained by optimizing any
S strategy within that same six-count game. M2's Cartesian
divisor realization supplies a conservative P menu: this result
does not say all of its listed triangle choices survive arbitrarily
correlated S strikes on particular pairs of labels.

Avoid enumerating vertices in six-dimensional price space. Lift
the entire recursive price polytope to the tree of ordered
exhaustions, retaining the nonnegative mass at every node. It is
enough to use the convex hull of the child branches with no separate
positive orthant variables: the normalized books are upward closed
inside \([0,w]\). Each component is upward closed by induction on
its face, the constraints being monotone in all prices. A convex
mixture can increase a coordinate by any amount up to its upper-box
slack by distributing that increase among its components according
to their remaining slack.

At an \(I\)-node of mass \(m\), split \(m=\sum_{i\in I}\lambda_i\).
For branch \(i\) introduce a fresh controller price \(t_i\) with
\(0\le t_i\le\lambda_iw_i\). The remaining prices are exactly the
node prices of its \((I-i)\)-child with mass \(\lambda_i\). For
the resulting vector \(p^{(i)}\), impose for every maximal pickup
\[
             \lambda_i w\cdot c \le p_i^{(i)}+p^{(i)}\cdot c.
\]
Their sum \(\sum_i p^{(i)}\) is the price at the current node.
Zero-mass branches give zero prices by induction. Scaling positive
branches back to unit mass proves both directions of equivalence
with the convex hull in `round-14-stock-dual.md`. Root mass is
one; minimize its price dotted with \((1,1,1,1,1,1)\).

```
python3 stock_tree_certificate.py
```

No solver is required to verify. There are 5,869 nonnegative
variables, 3,194 equalities and 7,686 inequalities. The 22,145-byte
`six-stock-tree.json` gives 1,092 nonzero primal/dual entries.
The checker regenerates all sparse rows from the above maximal
pickups, verifies all primal bounds and dual signs, checks every
dual column inequality, and proves both objectives equal \(449/11\)
as exact rationals. Optional regeneration:
`OPENBLAS_NUM_THREADS=2 uv run --with scipy --with python-flint python stock_tree_certificate.py fit`.
The floating LP only selects supports and a sparse active basis;
the recovered candidate is always subjected to the exact checks.
