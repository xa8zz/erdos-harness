# Splitting a filler: a uniform comparison and an integer obstruction

Fix the current-parent absolute capacities. Let \(D\) be one majority
atom of cost \(d>1/2\), and let \(F=(f_i)\) be any refinement with
\(\sum_i f_i=d\) and \(f_i\ge\delta>0\). Write \(h=1-d\) and let \(E\)
be a collection of \(r\) atoms of total cost \(t\le h\), each at most
\(A/r\). For \(S\subseteq E\), put \(B(D,S)\) and \(B(F,S)\) for the
individual integer-product capacities on the indicated distinct atoms.

If \(|S|\ge h/\delta\), **\(B(F,S)=B(D,S)\)**. In any optimal allocation
for \(F,S\), some \(S\)-atom has total assigned mass at most \(h/|S|\).
If any filler has at least two copies, delete one of them and double
the count of that \(S\)-atom. This fits and changes the product by a
factor \(2(n-1)/n\ge1\). Repeat until each filler has one copy. A single
majority filler was compulsory to begin with, so both problems now
have exactly the same remaining capacity \(h\). No assumption on the
shape or integrality of \(E\) is needed here.

Consequently for fixed \(h,\delta,A,t\), uniformly in all sufficiently
large \(r\), the **total** positive reduction in full-filler coupon
log cost from the split is bounded independently of \(r\). Put
\(K=\lceil h/\delta\rceil\). Only \(0\le |S|<K\) need consideration.
For \(r\ge 2KA/h\), each such \(S\) has total at most \(h/2\).
Reserving one copy per \(S\)-atom then using the equally divided
spare capacity proves
\[
 \sum_{S\subset E}
   \left[\log(1+1/B(D,S))-\log(1+1/B(F,S))\right]_+
 \le \log 2+\sum_{k=1}^{K-1}\frac{k^k}{k!}(2t/h)^k .
\]
Additional coupons belonging to *proper* subsets of \(F\) decrease
survival and cannot increase this bound. In a local product with every
subset included and the same absolute residual, splitting a majority
atom into any fixed number of macroscopically bounded-below fillers
can therefore increase survival by at most a fixed factor, not one
growing exponentially in \(r\). Compatible small residual changes,
nonidentical head clocks and outer signed ledgers must be accounted
for separately. Nothing here is uniform for fillers tending to zero.

**Why not simply assert refinement monotonicity for all fillers?**
Even for a single \(S\)-atom it fails. In capacity 1 take \(S=\{.1\}\),
\(D=\{.801\}\) and \(F=\{.799,.002\}\). The merged capacity is 1.
The split capacities with the same \(S\) and, respectively, the first
filler, second filler, or both, are \(2,1250,50\). Thus their three
denominator factors multiply to
\[
 (1+1/2)(1+1/1250)(1+1/50)=191403/125000<2.
\]
All three together cost *less* than the one merged coupon on this
\(S\)-slice. This is an arithmetic cliff: the extra .002 of capacity
left when only .799 is selected takes the .1-axis from one copy to two.
The inequalities persist on a neighborhood. It refutes subsetwise
refinement monotonicity, not a possible integrated comparison or
actual empty-board separation.
