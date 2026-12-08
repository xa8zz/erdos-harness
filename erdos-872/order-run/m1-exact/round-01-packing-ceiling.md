# Exact optimal uniform cost of nested batches: \(1/\log 2\)

**Method theorem, not a bound on the integer game.** Consider \(N\)
members of one bin. At every capacity \(C\) use a partition into groups
of size at most \(C\); the partitions refine as capacity decreases.
No restriction to binary splits, intervals, equal sizes or one phase.
Write \(m(C)\) for the number of groups. If a scheme guarantees
\[
 K(C)=C\,m(C)/N\le K\qquad(a\le C\le b),
\]
then
\[
 K\log(b/a)\ \ge\ 1-K+
                  \frac{\log(b/a)-\log K}{\log 2}.             \tag{1}
\]
In particular no uniform constant \(K<1/\log 2\) can cover capacity
intervals of unbounded aspect ratio. Additive \(O(1)\) integer
rounding in the capacity does not change the asymptotic on intervals
with \(a\to\infty\): use the shifted size cap and the \(1+O(1/a)\)
change in the normalized uniform upper bound. The same lower barrier
holds for randomized schemes with a uniform bound in expectation
(see below).

## Proof: charge each branching its information cost

Take the coarsest admissible cuts of the finite laminar family induced
by the prescribed partitions. Equivalently, extend its refinement tree
by singleton leaves and an artificial root, and use the maximal nodes
of size at most \(C\). For any \(C\) they use no more groups than the
given cut. Thus it suffices to prove (1) for these canonical cuts.
At an internal node \(v\) of size \(s_v\) with \(d_v\) children, its
split makes \(d_v-1\) new groups when descending past capacity \(s_v\).
Consequently, by summing the step function or integration by parts,
\[
 \int_a^b m(C)dC
   = b\,m(b)-a\,m(a)+\sum_{a<s_v\le b}(d_v-1)s_v.             \tag{2}
\]
This convention keeps a node unsplit at its exact size, as required.
If \(s_i\) are its child sizes, the split reveals Shannon entropy
\(\mathcal H(s_i/s_v)\le\log d_v\le(d_v-1)\log2\).
Let \(S(C)=N^{-1}\sum_{\text{blocks }w}|w|\log|w|\). The sum of
\(s_v\mathcal H/N\) over these splits telescopes to \(S(b)-S(a)\).
Moreover \(S(a)\le\log a\), while
\(S(b)\ge\log(N/m(b))\ge\log(b/K)\) by Jensen. The endpoint terms
in (2) divided by \(N\) are at least \(1-K\). Integrating the uniform
upper bound \(m(C)/N\le K/C\) gives (1). For random partitions or
mixtures, take expectations in (2) and use
\(\mathbb E[-\log m(b)]\ge-\log\mathbb E[m(b)]\); the rest is linear.

On the full interval \([1,N]\) the boundary terms cancel exactly:
\(\int_1^N m(C)dC=\sum_v(d_v-1)s_v\ge N\log N/\log2\).
Balanced binary splitting achieves this *average*. To attain the
uniform overhead on interior capacity ranges, M3 `011b014` uses
staggered binary packet phases with
\(K_M=(\sum_{j=M+1}^{2M}1/j)^{-1}\to1/\log2\), with integer slack
explicit in its certificate. Together these give the exact asymptotic
constant of the abstract uniform nested-packing problem.

**Implication for the renewal equation.** Keep M3's specific scalar
debt recurrence \(v(t)=1/2-Kt/4\), its state-independent range
\(0<t<1\), and require the preceding uniform guarantee. Since its
renewal mass is increasing pointwise in \(v\), no redesign of this
partition bound can beat the root at \(K=1/\log2\):
\[
  \int_0^1 \frac{t^{b-1}(1/2-t/(4\log2))^{1+b}}{(1+t)^b}\,dt=1,
  \qquad b\simeq .308482.
\]
M3's actual certificate attains every smaller gain. Thus **.691518 is
a method ceiling in length-exponent coordinates, not a forecast or lower
bound on the true exponent**. It is not a ceiling for nonuniform
capacity pricing, targets using only a sparse subset of capacities,
overlapping/nonlaminar batches, or changes to the debt recurrence.

`packing_ceiling.py` checked the entropy identity for 600 randomly
generated arity-varying trees, the exact endpoint convention in 2,400
subintervals, and the numerical root bracket .30845–.30852. The numeric
quadrature uses floating endpoint sums; (1) and the method ceiling
rest on the analytic proof, not floating rounding.
