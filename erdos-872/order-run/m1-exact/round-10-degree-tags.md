# Separating chosen coupons by the number of later atoms

`tag_degree.cpp` is an experimental exact-upper-debit extension of
the audited `tagcdf.cpp`; a run that does not clear two is not a
negative pressure sign. For a fixed degree boundary \(k\), keep
separate debit resolvents for tail cardinalities \(2,3,\ldots,k-1\)
and \(\ge k\). A bank on the current mask may be chosen separately
for every such disjoint set of supports: the physical integer
optimum is itself pointwise in the full support. If \(p\) atoms of
the new head were selected and the later mask has degree \(j\),
send its bound to bucket \(\min(p+j,k)\). Direct masks and exactly
one later atom go into their respective buckets as well. The
singleton remains the audited positive Stieltjes-tag calculation;
none of its mass is copied to a nonsingleton branch.

For a fixed degree \(j<k\), the product of the \(j\) atom sizes
summed over all degree-\(j\) subsets is the elementary moment
\(e_j\). For the tail \(j=k\), instead sum the product of the
\(k\) *smallest* atoms over all sets of size at least \(k\).
The moments \(e_0=e_1=1\) are exact, the latter by budget
exhaustion. To compute \(e_j\) expand a subset into a present
mask of size \(p\) and a later mask of size \(t=j-p\).
Its coefficient is \((\prod_{i\in S}a_i)u^t e_t\). In the
tail bucket, a later set already of size \(\ge k\) contributes
\(u^k M_k\) for every present mask. If it has size \(t<k\),
the present mask must have at least \(k-t\) atoms; multiply
its \(k-t\) smallest costs by \(u^t e_t\). Upward rounding and
a checked decreasing supersolution give certified moment caps.

In capacity \(1+1/v\), keep one copy of each selected atom and
split the spare \(1/v\) equally among the \(j\) chosen smallest
axes. Their counts are at least \(1/(jvx_i)\), so the whole
bucket has reciprocal cost at most \(j^jv^j M_j\) (divide by
any external bank). Use the minimum with the older global linear
and quadratic caps. This especially avoids duplicating the
quadratic tail allowance below the mesh. Category mutations of
the true root law and the separate likelihood/slope are unchanged.

The `degree=2` branch on the \(8/5/256/16\) test produces the
original single nonsingleton matrix byte for byte. Larger degree
tables must still be evaluated; the split alone does not guarantee
a larger sign because each bucket has directed truncation errors.
