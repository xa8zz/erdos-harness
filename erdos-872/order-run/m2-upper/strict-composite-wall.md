# Two-prime roots strictly lower the static critical point below 0.61

**Formal clone pressure and a ceiling on static upper certificates,
not a minimax lower bound.** At \(c=61/100\), permit only canonical
roots of ranks one and two, in arbitrary order. Use the OPTIMAL
integer clone offer \(1/b_E\) for **every** exterior subset, even if
the offers for unrelated support types could not coexist in a unit
budget. The discounted path growth rate, **before** the root half
per level, is strictly greater than 2. In contrast, the [pure
prime-only rate at the same exponent](https://github.com/xa8zz/erdos-harness/blob/773194e/erdos-872/order-run/m1-exact/round-03-clone-pressure.md)
is at most \(1.993880186<2\). Thus rank-two roots alone give a
strict separation between the two static critical points:
\[
     c_{\rm clone,full}<0.61<c_{\rm clone,pure}.
\]
In particular no label-symmetric unit-budget static product strategy
of the [previous all-subset class](static-wall-5-8.md) reaches 0.61,
strengthening the previous 5/8 wall. This does not show that P can
realize those discounted composite roots in the original game.

## Root law and compressed state

Normalize the current capacity to 1. A prime root has size \(1-u\),
\(0<u<1/2\), and measure \(u^{-c}\,du/(1-u)\). A dimer (two-prime
root) has ordered sizes \(a\ge b=1-u-a>u\), with \(a\le1/2\).
Its measure and domain are
\[
 \frac{u^{-c}\,du\,da}{a(1-u-a)},\qquad
 0<u<1/3,\quad (1-u)/2\le a\le \min(1/2,1-2u).
\]
These are the first two cases of the canonical ordered root law
\(\prod da_i/a_i\); endpoints have zero measure. Every member of
a complete root exceeds its residual, so a subset containing that
whole root can use only one copy of each of its factors. Such
subsets are priced at the child capacity, and the root alone pays
the single half. At this parent only subsets **not containing the
whole head** are exterior. Each contributes the survival factor
\(b_E/(1+b_E)\).

Condition also on the next root, with residual ratio \(v\). The
known atoms are the two parent atoms if it is a dimer (a prime
parent's single head is excluded from every exterior subset), and
either \(u(1-v)\) or the two scaled child-head atoms. All further
atoms have total mass at most \(z=uv\). Enumerate every subset \(J\)
of the known atoms except those containing a whole parent dimer.
On nonempty \(J\) include its exact factor using **any feasible
integer packing** in place of \(b_J\); this gives a lower survival
bound.

## The entire unknown tail, with no depth or support cutoff

For any rank-one/two path scaled to total residual \(z\), its \(k\)-th
elementary symmetric sum is at most \(A_k z^k\), where
\[
 A_0=A_1=1,\qquad
 A_k=(A_{k-1}+A_{k-2}/4)/(2^k-1).
\]
Indeed after \(2j\) atoms at least \(j\) roots have finished and each
residual is at most half its predecessor. If the finite path ends
earlier, pad the remaining budget by an infinite halving sequence;
the last root's smallest atom was larger than its residual, so
the ordering is preserved. The resulting sequence majorizes
\((1/4,1/4,1/8,1/8,\ldots)\): use the even partial sums and their
averages at the odd indices by decreasing order. Elementary sums
increase under equalizing mass. The displayed recurrence follows
by dividing out the first pair in the geometric sequence's product.

Fix any known subset \(J\) and integer counts \(n_i\ge1\) on it.
If \(h=1-z-\sum_{i\in J}n_i x_i>0\), then for every \(k\)-subset
\(T\) of unknown atoms give each one copy and split the remaining
capacity equally among them for extra copies, rounded down.
This gives
\[
       \frac1{b_{J\cup T}}
         \le \frac{k^k\prod_{x\in T}x}{h^k\prod_{i\in J}n_i}.
\]
Consequently the total added **negative log survival** for all
such \(T\) is at most
\(C_k(z/h)^k/\prod n_i\), \(C_k=k^k A_k\), since
\(\log(1+1/b)\le1/b\). Choose separate feasible candidate counts
for each \(J,k\); no cross-subset feasibility is needed for this
lower pressure obstruction. For \(k\ge4\) the implementation
uses only one copy of every known atom. For \(k=1,2,3\) it also
tries floors/ceilings of balanced counts with \(k\) extra free
coordinates. **Only** the integer products and actual remaining
capacity of those candidates are used.

If the all-ones \(z/h\) lies above 1 on a conservative cell, give
the entire cell survival zero. Otherwise the coefficients through 12
are explicit; the remaining tail is bounded by
\(2(C_{12}+C_{13})(z/h)^{13}\). For \(k\ge14\) the recurrence gives
\[
 C_k\le[3k C_{k-1}+9k^2 C_{k-2}/4]/(2^k-1),
\]
whose coefficient sum is less than \(1/4\) and decreases. Bounding
successive pairs by a geometric progression proves the tail estimate.
This treats arbitrary finite descendants supported by the two allowed
root types, not just a numerical number of future levels.

## Directed finite certificate

The state records current rank and a residual interval. In matrix
entry \(i,j\), integrate the parent over state \(i\) and take a
uniform lower bound over the child in state \(j\). For a parent
microinterval \([u_l,u_h]\) in a dimer, integrate only the inscribed
range \([(1-u_l)/2,\min(1/2,1-2u_h)]\), split into subintervals.
Use upper endpoints for the factors in \(1/(ab)\) and for every
known atom in the price. The child dimer's larger atom is instead
enclosed in the **outer** range
\([(1-v_h)/2,\min(1/2,1-2v_l)]\); take the minimum over its
subintervals. Use \(u_hv_h\) as tail bound. All price margins shrink
and all subtracted log charges round **up**; all positive integrated
masses and known survival factors round **down**.

Scale is \(Q=10^{10}\). `target_renewal.ceil_power` uses integer
100th-power comparisons to enclose \(u^{39/100}\); subtract its
upper endpoint at the lower end of the cell and a lower endpoint
at the upper end in the primitive. If the accumulated unknown
log charge is at most \(L\), \((1-L/2^{14})^{2^{14}}\le e^{-L}\)
is evaluated by downward integer squaring; discard a cell rather
than use a negative base. The matrix is a nonnegative minorant.
For an actually terminal state the last root-only survival is
bounded below by a positive constant (at worst two singleton factors
on a dimer); no factor depending exponentially on path length is
lost at this boundary.

An integer power iterate only proposes \(f\ge0\), \(f\ne0\).
The printed ratio is checked with exact integers for every index
with \(f_i>0\); the other entries of \(Mf\) are nonnegative.
All states with positive \(f_i\) have positive path mass. Thus
\(Mf\ge\rho f\) proves exponential growth at least \(\rho\).

```sh
python3 dimer_clone_wall.py .61 --grid 112 --micro 4 --parent 8 --child 5 --require
python3 dimer_clone_wall.py .61 --grid 160 --micro 5 --parent 10 --child 6 --require
python3 dimer_wall_checks.py
```

The two lower ratios are respectively
\[
 200413214814661801647/100000000000000000000=2.0041321481\ldots,\qquad
 40148297854739415057/20000000000000000000=2.0074148927\ldots .
\]
Strictness persists for slightly smaller \(c\) by continuity of the
underlying finitely many positive cell integrals. Restoring other
root ranks only increases the full path partition sum. Conversely,
at .59 the complete ideal exterior product is no larger than the
[certified actual prime/pair/triple product](round-03-59.md), since
its optimal per-support offer is at least each of those feasible
offers. The result locates the full formal crossover in \((.59,.61)\),
not exactly at a sampled .598 or .601. Path partition sums are
submultiplicative by dropping extra earlier-parent exterior factors
after concatenation; finiteness at these \(c\) follows from the
ordinary weighted root mass. The simultaneous budget and actual
restart questions remain distinct.
