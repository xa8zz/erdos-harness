# Independent blind audit: M3 `8ff91ce`

**Verdict: clean pass.** I found no proof gap in the true both-starter
lower bound \(n/(\log n)^{.79}\). This audit is not a Lean proof.

* An attacker naming a possible child cannot harm another branch: the
  child window \(p>x^{.94}\) is disjoint from **every** lower bin at the
  node (their product is \(<x^{.06}\)). This follows uniformly from the
  gap 20 and \(x\ge Y\) away from the root, and from
  \(r\log Z/\log n=O(H e^{-.002H})\to0\) at the root.
  The weaker threshold \(q>n^{2/3}\) alone would not suffice.
* Without a child, the smallest occupied bin identifies the unique
  pivot; every other occupied bin must be a singleton in a harmful
  attack. Aligned powers of two divide their ancestors' block sizes
  since residual budgets only decrease. A closed cell would already
  have protected every viable attacking pivot together; a smaller
  future pivot leaves the whole old skinny fixed. The old tag exponent
  is at least the future one under support containment. This also
  handles virtual protection, by transitivity of divisibility.
* No fixed rank is needed for the price: replace the maximizing pivot
  **within the same bin** in each original extension; the new tuple's
  order and pivot rank are unchanged. For an expanded tuple and a
  prescribed subset of actual ranks one recovers the cell, maximizing
  pivot (tie fixed) and original tuple. Thus the summed surcharge is at
  most \((5/4)\sum_{d\ge1}(20\lambda)^{-d}=5/28\) times the reference
  weight. Half of the remainder is \(23/56=2/5+3/280\).
* Distinct positive prephase cells give distinct skinny lower products;
  the number of early replies and the maximum weight of one spoiled
  child are each \(O(x^{.06})\). Geometry errors sum because
  \(x^{.12}\le x/Y^{.88}\) and all suffix products are distinct.
  The top-prime count is uniform since all small products are
  \(n^{o(1)}\), and no thin-bin PNT is needed. The Mertens interpolation
  has a uniform additive \(o(1)\) quantile error; the separated-simplex
  volume with the two endpoint slacks gives \(0.21094816089\ldots>.21\).

**Falsification.** `audit_rankfree.py` imports the submission's move
engine, independently enumerates all possible divisors of prospective fat
carriers, and forks legal replies at real reachable prefixes. After each
fork it exhausts the proposed strategy against passes, explicitly checking
each actual proposal against the whole integer history. In the 12 dense
games every legal reply at each probed prefix was forked; in 3
rank-ambiguous sparse games larger pools were sampled. Both starters and
an opening divisible by 2 and 3 were exercised. This checks attack
routing and carrier legality, not the asymptotic counting estimate.

```
git show 8ff91ce:erdos-872/order-run/m3-lower/check_rankfree.py >/tmp/rankfree.py
uv run --with sympy python audit_rankfree.py /tmp/rankfree.py
dense: 74 prefixes, all 2,676 legal options forked, 25,656 real future moves
combined: 110 prefixes, 86,951 legal options, 2,856 branches, 109,136 real future moves
```

The submitted arithmetic and 108 dense / 8 sparse simulations were
independently rerun as well. The numerical checks are not substituted for
the proof review above.
