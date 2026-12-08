# The old joint-load counterexample is not generic

The optimistic all-subset offer for a labelled support \(E\) is
\(1/b_E\), with \(b_E\) the integer maximum product of clone counts
under donor capacity. A donor multiset of log sizes \(v_i\) and
multiplicities \(k_i\) contributes
\(\prod_{i\in E}k_i/b_E\) on a distinct-size support summing to the
current band point \(t\).

For normalized sizes \((1,1,1,1,2,3,3,4,5,6,7)/34\), \(t=21/34\),
the five contributions are

| Support in unnormalized units | Contribution |
| --- | ---: |
| \(3,5,6,7\) | \(1/3\) |
| \(1,2,5,6,7\) | \(1/8\) |
| \(1,3,4,6,7\) | \(2/7\) |
| \(2,3,4,5,7\) | \(1/8\) |
| \(1,2,3,4,5,6\) | \(4/21\) |

The total is \(89/84>1\), and removing even one edge drops it below 1.
This obstructs imposing the **literal** offers on all possible donors,
but it is not a pressure obstruction after removing nongeneric tags.

Indeed put \(A\) for the integer matrix of edge incidence differences
\(1_E-1_{E_0}\) for a proposed tied family. Keeping the sums equal means
the vector of scalar sizes lies in \(\ker A\). Internal rational
independence on a given edge \(E\) is possible exactly when
\(\mathrm{rank}(A)=\mathrm{rank}(A_{V\setminus E})\): otherwise a nonzero
rational row-space relation is supported within \(E\). If equality
holds on every edge, generic points of the common kernel avoid all
such relations simultaneously. Starting at positive costs of a donor
one can first shrink everything by an arbitrarily small common factor
to leave slack in its and its boxes' feasibility constraints, without
changing the integer optima; choose a small generic perturbation inside
that neighborhood. The finite list of feasible multiplicities remains
bounded for this donor. Conversely each impossible edge's relation
can be removed as a null strip at fixed depth in the tag law.
This statement concerns the *local* relation on an edge, not global
independence of every log size in the donor.

The displayed family has contrast rank four on seven sizes, so every
edge of size at least four is necessarily internally dependent. A
scan of all integer partitions at capacities
\(26,30,34,36,40,43,46,48,50\) found respectively
\(0,1,9,24,81,281,1940,17751,40459\) strictly overweight *subfamilies*
(not just whole layers); none is liftable to internally independent
supports. `independent_budget.py` uses exact rational ranks and
integer clone capacities. These are finitely many selected capacities,
not all integer donors, and do not prove the generic budget.

## Exact integer budget for every sunflower, at every rank

If the tied edges form a sunflower \(E_j=A\cup B_j\) with disjoint
nonempty petals, their petal costs are equal. This family satisfies the
ideal unit budget **without** a genericity or rank hypothesis.
Let \(m_j=\min_{i\in B_j} k_i\). In optimizing \(b_{E_j}\), keep all
the donor's \(k_i\) copies on \(A\cup B_j\). The other petals can
finance \(\sum_{\ell\ne j}m_\ell\) **whole extra copies** of \(B_j\):
each removed copy of another full petal costs exactly the same. One
minimum-multiplicity coordinate in \(B_j\) thus grows by a factor
\((\sum_\ell m_\ell)/m_j\), and no coordinate shrinks. Hence the
contribution of \(E_j\) is at most \(m_j/\sum_\ell m_\ell\); sum over
\(j\). In particular **two** distinct tied supports, however large,
can never overload an integer donor.

For a general internally independent family no third edge can contain
the symmetric difference of two distinct tied edges: their difference
would be an internal nonzero relation. This cancellativity is necessary,
not known here to be sufficient. A unit-load theorem for all such
families would justify the complete ideal offers on regular windows
and would bear on matching the [simultaneous lower](continuum-transverse.md).
It would not supply the missing actual-game block restart by itself.
