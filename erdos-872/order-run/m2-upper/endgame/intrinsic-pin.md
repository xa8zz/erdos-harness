# The pinned ternary chart: all intrinsic exits, by paired residues

This extends M3 `b6be094` and `3c51c19` on the nominal integer
lattice. The previously outstanding branch is a small optional
foreign remainder which pushes the integer capacity through one
or two lattice units, despite the intrinsic exit being below one.
The same rounding constant must be used on both sides of that
capacity shift.

## Statement and geometry

Let \(r\) be a sufficiently large multiple of 11. Let \(E_0\)
have integer costs \(4,15,37\), with multiplicities
\(r/11,3r/11,7r/11\). Append one labelled pin of integer
cost 1, obtaining \(E=E_0\cup\{1\}\) of total cost
\(t=28r+1\). Let \(C-2t=\Delta_0>3\) be fixed.
For each finite labelled cost subset \(S\), let \(b_S(c)\)
be its optimal integer multiplicity product at capacity \(c\);
\(b_\varnothing=1\), and \(\ell(b)=\log(1+1/b)\). Set
\[
       L_j=\sum_{S\subseteq E}\ell(b_S(t+j)),\qquad j\ge0.
\]

For every \(0<V<1\), and every finite outside list \(F\)
of positive costs with total \(C-t-V\) and each cost at
least \(V\), the following holds uniformly in \(V\) and \(F\):
\[
 \boxed{\quad
   \sum_{\substack{S\subseteq E,\ T\subseteq F\\
                 \operatorname{cost}(S)+\operatorname{cost}(T)>t}}
                    \ell(b_{S\cup T}(C))
       \ \ge\ L_0-O_{\Delta_0}(1).
       \quad}                                                     \tag{1}
\]

The marked completion has the single majority filler
\(d=C-t-V>C/2\). Its canonical word is **three** heads:
\((d)\mid E_0\mid(1)\), not \((d)\mid E\).
For large \(r\) the earlier heavy and middle groups cannot
cross; the penultimate light has the last light and the pin
still below it, so fails. The last light crosses since the
remaining budget is \(1+V<2<4\); then the pin crosses since
\(1>V\). All masks \(d\cup S\) come after the tied cost \(t\);
the \(d\) copy is compulsory, so their price is
\(\ell(b_S(t+V))=\ell(b_S(t))\). This accounts for all three
compulsory halves: \(S=\varnothing,E_0,E\).
There is no delicate almost-equal-light crossing at a tiny exit.

At the intrinsic foreign exit through the head containing the
last marked atom (the common pin), \(V<1\) and all atoms up to
that exit have size at least \(V\), by decreasing order and the
last crossing. Each later mask in (1) is a genuine predicate
or complete-prefix half: fully included earlier heads are
compulsory in the global \(C\) capacity and their fixed copies
can be stripped to reach the correct local integer capacity.

Adding this common pin does not change the exponential
Hamming count-to-cap ratio of the bulk ternary family:
each dedicated multiplicity product increases by at most a
factor \(O(r)\) over the bulk optimum at the same capacity,
since the one pin can have at most \(C=O(r)\) copies.
The joint donor also only needs one pin label.

## 1. The common rounded residue constant

As in M3, set \(\lambda=\log2/37\), \(z=e^\lambda\),
\(m(s)=\min_{n\ge1}e^{ns}/n\), and let
\[
  D'_0=e^{-\lambda t}\prod_{x\in E}(1+m(\lambda x)),\qquad
  p_x=\frac{m(\lambda x)}{1+m(\lambda x)}.
\]
Sample each marked coordinate independently with probability
\(p_x\). The pin changes all bulk first-order estimates in
`b6be094` by only \(O(1)\).

The bulk dominant marginal-copy breakpoint is still
\(\lambda\). Its optimal base multiplicities are 13, 4, and
either 1 or 2 on the heavy labels; the pin base multiplicity
is **53**, since \(54/53<z<53/52\). With probability
\(1-o(1)\) under the independent \(p_x\) law, all three bulk
selected counts \(n_4,n_{15},n_{37}\) are linear in \(r\),
and the target budget is linearly separated from both the
base all-single-heavy and all-double-heavy allocations.
This is precisely the typical event used in `b6be094`,
with its minimum/maximum mean costs \(23.6122r\) and
\(39.3092r\) bracketing \(28r\).

The repair in that proof using light upgrades and middle
downgrades gives a feasible allocation of any specified residue
modulo 37 with inverse-product defect bounded by \(1.02\).
It remains feasible for the pin-selected or pin-unselected
case, and for any bounded capacity shift \(j\).

More precisely the exact inverse integer optimum divided by
its one-support \(\lambda\)-dual is
\[
 \min_{\text{feasible }(k_i)}
   z^{\,t+j-\sum_i k_i x_i}
        \prod_{i\in S}\frac{z^{k_i x_i}/k_i}{m(\lambda x_i)}.
                                                               \tag{2}
\]
Every factor is at least one. The heavy base multiplicities
1 and 2 both have factor one and cost difference 37.
All nonbase multiplicities on the three other atom classes
have factor strictly greater than one, and all heavy counts
above 2 have factor greater than 1.02. Positive integer
unused slack contributes \(z\) per unit. Since (2) is at most
1.02 on the typical event, there are at most boundedly many
nonbase multiplicities, each drawn from a fixed finite set,
and unused slack is at most one. All these bounds are
independent of \(r\), \(j\), and selected counts. The typical
counts are abundant enough to realize any such finite changes
on distinct selected labels; the number of doubled remaining
heavy labels then adjusts the budget freely by multiples of 37
through a linearly wide interval around the target.

Consequently for sufficiently large \(r\) on the typical
event, (2) is exactly a function \(h_\pi(d)\) of only the pin
inclusion bit \(\pi\) and the residue
\[
        d\equiv t+j-(52n_4+60n_{15}+37n_{37}+53\pi)
                                 \pmod {37}.
\]
It lies between one and 1.02. No dependence on the other
selected counts or on the value of \(j\) survives once the
residue is fixed. The auxiliary exact solver computes these
74 values by shortest paths on residues: permitted one-label
defects have algebraic form \(a z^k\); compare two exactly
by their positive 37th powers. Nontrivial repeated light/mid
deviations have strictly greater than one defect, so a minimal
path never contains a residue cycle and needs at most 36
steps. Append the at-most-one pin deviation and slack 0 or 1.
This is a finite computation, not a continuum tuning.

Now \(n_4\) is binomial with positive fixed success probability
strictly below one. Modulo 37 it is uniform to an exponentially
small error: Fourier expansion uses factors
\(|1-p_4+p_4e^{2\pi i k/37}|^{r/11}<1\) for every nonzero
\(k\bmod37\). The coefficient 52 is invertible modulo 37;
the other independent bulk counts and the pin bit cannot
obstruct equidistribution. Deleting the atypical event changes
these probabilities by \(o(1)\). Thus \(h_\pi(d)\) has
the same limiting mean for every bounded integer shift \(j\).

The atypical marked charge is \(o(D'_0)\). To see this without
scanning any *new* pin breakpoints, simply give the selected
pin one copy if it is present: \(b_S(t+j)\) is at least the
bulk optimum on \(S\setminus\{1\}\) at capacity \(28r\).
Hence the atypical sum is no more than twice the unpinned
atypical bound from `b6be094`, which uses the dominant
\(\lambda\)-dual and its separated other breakpoints. The
same comparison gives the entire small-cardinality cut bound
for \(|S|\le .26r\) as \(O(rD'_0e^{-\zeta r})\) with
the original \(\zeta=.0007\).
On the typical event \(b_S(t+j)\) is exponentially large
(many selected coordinates can be doubled), so replacing
\(1/b\) by \(\ell(b)\) changes its charge by relative \(o(1)\).

We have proved the crucial **common shift asymptotic**
\[
       \boxed{\quad
        L_j=(\bar h+o(1))e^{-\lambda j}D'_0
             \qquad(j=0,1,2,3),\qquad 1\le\bar h<1.02.
                    \quad}                                       \tag{3}
\]
Here the same \(\bar h\) occurs at every \(j\). The code also
gives the directed numerical enclosures
\[
\begin{array}{ll}
\pi=0:\ &[1.009622197714,1.009622197715],\\
\pi=1:\ &[1.003168962837,1.003168962838],\\
\bar h:\ &[1.009309492520,1.009309492521].
\end{array}
\]
Only the loose exact upper \(1.02\) is used in the proof.

## 2. Large optional mass and low foreign mean

Force all foreign atoms \(x>110\) into the subset, as in
`b6be094`; write \(A\) for these forced atoms and \(P\) for
the remaining optional list, and \(f=\sum_{x\in P}x\).
At \(\lambda\), the forced atoms have \(m(\lambda x)=z^x\).
Use the same independent optional odds and the foreign quantity
\[
       G=\sum_{x\in P}[\log(1+m(\lambda x))-\lambda x].
\]
Before enforcing the future cutoff the restricted dual sum is
\(D'_0e^{G-\lambda V}\).

If the expected selected foreign mass fraction is at most
\(z_0+.02\) in the notation of `b6be094`, its same tilted
marked-coordinate probability proof gives a linear surplus
in the log of the restricted dual. The addition of a single
pin, \(t\mapsto t+1\), and bounded \(V<1\) change those mass
or entropy inequalities by \(O(1)\), not the linear margin
\(.24r-O(r^{2/3})\). Force the pin **included** throughout
this branch; its odds have a fixed positive inclusion
probability, so this costs only a fixed factor. In the
saturated tilt where all bulk marked atoms are forced,
the full pinned mark is now present and merely a nonempty
foreign subset suffices for future eligibility. One cannot
omit the pin in that argument: arbitrarily diffuse foreign
atoms may have selected mass below one even when many are
selected. The forced-plus-optional mass variance bound
and typical unused slack argument are unchanged. Thus
future charge exceeds (3) uniformly in this branch.

In the high-foreign-mean branch the unchanged independent
law has a linear margin above the future cutoff, and enough
unused slack to give exponentially large \(b\), exactly as
in `b6be094`. Include the pin independently with its odds,
which costs only \(O(1)\) in these margins.

If \(f\ge2\), the original small-optional bound can be
strengthened uniformly as follows. Since \(m(\lambda x)\ge
e\lambda x\), for \(0<x\le2\) use
\[
  \log(1+m(\lambda x))-\lambda x
   \ge ((e-1)\lambda-(e\lambda)^2)x >.029x .
\]
For \(2\le x\le37\) the lower bound
\(\log(1+e\lambda x)-\lambda x\) is concave, and exceeds .05
at both endpoints. For \(37\le x\le110\), the exact
\(m(\lambda x)=e^{\lambda x}\) gives
\(\log(1+e^{-\lambda x})>.1\).
If any optional coordinate is at least 2, it alone gives
\(G>.05\); otherwise the sum gives \(G>.058\).
Hence uniformly for \(f\ge2,V<1\),
\(G-\lambda V>.031\), so the future dual charge,
asymptotically at least \(D'_0e^{G-\lambda V}\), exceeds
\(1.02D'_0\). All the loose constants are covered by the
directed rational checks in the attached code.

## 3. Small optional mass: the paired repair

It remains to consider \(f<2\). The forced list has
\(\operatorname{cost}(A)=C-t-V-f>t\), since
\(C-2t=\Delta_0>3\). Thus every mask \(S\cup A\) is a future
mask. Set \(b=\min A>110\), and \(k=\lfloor V+f\rfloor\)
(so \(k=0,1,2\)).

For any \(S\) with \(|S|\ge (t+3)/b\), the exact forced-copy
clamp of `b6be094` applies. If an allocation repeats a
forced atom, some included marked atom's current allocation
has total cost at most \((t+3)/|S|\le b\): total marked
allocation is bounded by \(t+V+f<t+3\).
Remove one extra forced copy and double that marked
allocation. It is feasible and cannot decrease the
multiplicity product. Repeat until every forced coordinate
is used once. The residual marked integer capacity is
\(t+V+f\), hence exactly \(t+k\) on the integer lattice.
Consequently the future family \(S\cup A\) supplies \(L_k\)
minus the omitted small-cardinality cut. For all large \(r\)
that cut satisfies \(|S|\le .26r\).

If \(k\ge1\), the intrinsic exit condition is decisive:
an optional atom exists, every optional atom costs at least
\(V\), hence \(f\ge V\) and \(f\ge k/2\).
For each individual optional label \(x\), add the disjoint
family of future masks \(S\cup A\cup\{x\}\). Their sum of
one-support \(\lambda\)-duals is exactly
\[
             D'_0 e^{-\lambda(V+f)}m(\lambda x).
\]
Restrict to typical marked \(S\): their omitted one-copy
mass is linear in \(r\) and \(x<2\). Integer products are
exponentially large there; the retained log charge is
\((1-o(1))\) times this dual lower. This estimate is uniform
in the optional label, and the summed optional odds are
bounded using \(m(\lambda x)\le e^{1+\lambda x}\lambda x\).
Therefore all singleton optional families together pay at least
\[
 \begin{aligned}
  (1-o(1))D'_0e^{-\lambda(V+f)}\sum_{x\in P}m(\lambda x)
   &\ge (1-o(1))D'_0e^{-3\lambda}e\lambda f\\
   &\ge (1-o(1))D'_0e^{-3\lambda} e\lambda k/2 .
 \end{aligned}
\]
The coefficient of \(\lambda k D'_0\) is strictly larger than
**1.27**. Meanwhile the actual loss from the integer capacity
shift is, by the same mean repair constant in (3),
\[
      L_0-L_k
       = [\bar h(1-e^{-\lambda k})+o(1)]D'_0
       \le 1.02\lambda k D'_0+o(D'_0).
\]
Thus the singleton optional families more than repair the
capacity shift, with a fixed multiple of \(D'_0\) spare.
This absorbs the omitted small-cardinality cut and proves
(1) for **all** \(k\ge1\), including \(f+V\) arbitrarily
close to either integer boundary. Using 1.02 separately for
the upper and lower shifted energies would lose this
comparison; the paired residues are the essential step.

## 4. The floor-zero branch

For \(k=0\) the forced-only family agrees with the original
\(L_0\) exactly outside the omitted small-cardinality cut.
There are two cases, with the same omitted-atom repair as M3.

If \(b>.01r\), then the omitted cut has cardinality degree
at most a fixed number (say 3000 for all sufficiently large
\(r\)). Its **summed weight** is bounded independent of
\(r\): for nonempty \(S\) of size \(l\le3000\), assigning
\(\lfloor 28r/(37l)\rfloor\ge28r/(74l)\) to each selected
label is feasible. Since there are at most
\((r+1)^l/l!\) labelled subsets, their total log weight is
bounded by a fixed finite sum, including \(\log2\) for the
empty support. Thus the loss is only \(O(1)\).

If \(110<b\le .01r\), use also the disjoint family
\(S\cup(A\setminus\{b\})\), omitting one specified least
forced atom. On typical independent marked \(S\), these
masks have cost above \(t\) by a linear margin and unused
one-copy slack linear in \(r\). Their log charge is at least
\[
             (1-o(1))D'_0e^{-\lambda(b+V+f)}.
\]
It dominates the whole discarded \(.26r\) cut
\(O(rD'_0e^{-\zeta r})\), since
\(.01\lambda<.0007=\zeta\). This proves the required
comparison also in the remaining \(k=0\) branch.

Together sections 1--4 prove the uniform nominal theorem (1).

## 5. Perturbation and why the endpoint boundary is not a uniform claim

For an actual full-dimensional chart fix \(r\) first.
Perturb the marked costs by arbitrarily small amounts
(the pin may also vary). Let \(\xi>0\) bound the total
marked-cost perturbation and the difference between actual
and nominal costs of any feasible marked multiplicity vector.
Because all marked atoms stay bounded below by a fixed
positive number in base units, there are \(O(r)\) total
copies in any relevant vector; hence \(\xi\) can be made
arbitrarily small by the width of the perturbation boxes.
The dominant marked dual changes by a multiplicative
factor \(e^{O(r\max|\delta_i|)}\), uniformly in the
outside list. The large-optional and low-mean branches
have fixed margin. The forced clamp, after perturbation,
upper-bounds the integer remaining product by the
**nominal** \(b_S(t+k)\) with
\(k=\lfloor V+f+\xi\rfloor\), using an outward choice of
\(\xi\). The intrinsic exit is now \(V<1+o(1)\).

When optional atoms exist and \(k\ge1\),
\(f\ge V\) still gives \(f\ge(k-\xi)/2\).
For small \(\xi\), \(k\le3\). The rational singleton
margin remains ample even with \(e^{-3.1\lambda}\) and the
factor \(1-\xi/k\) (and the arbitrarily small dual
perturbation factor). The same \(L_3\) asymptotic in (3)
is already proved. With \(k=0\) the clamp and omitted
atom repair remain safe. For a marked reference choose
an interior \(V\)-interval in \((0,1)\) with enough
clearance, so all nominal integer capacities \(t\) are
unchanged in the marked future price.

The only unabsorbed perturbation corner is **no optional
atom and \(V\) in a thin strip close to 1**, where the
first integer floor can change although \(f=0\).
It is not legitimate to assert a uniform pointwise
perturbed theorem on this strip. For the integrated
intrinsic-exit comparison, however, M3
`round-09-residual-interface.md` supplies a raw residual
density bound \(O(a^{-2})\,dv\) at fixed marked labels of
minimum normalized atom \(a>0\), independently of
foreign arity. The strip has normalized measure \(O(\xi/C)\)
and is bounded away from zero residual. Its entire possible
weighted contribution (survival at most one) tends to zero
with the perturbation width. Choose that width after fixed
\(r\), sufficiently tiny even relative to \(e^{-L_0}\)
if necessary. This pays the strip in an integrated
comparison against a positive marked reference interval.
No interchange of the \(r\to\infty\) and perturbation-width
limits is needed.

This last step controls the raw conditional **prefix energy**
and its actual perturbation boundary. It still does not
identify arbitrary inherited signed low books, fresh child
continuation values, or the full physical upper/lower
matching theorem. It supplies the all-intrinsic-exit
future-energy part of that interface, with a genuine
three-head marked chart of arbitrarily small positive
perturbation width.

## Reproduction

Run `python check_pin_residue.py`. It first replays M3's
independent directed dominant-breakpoint/repair code, then
checks the exact 74 residue values with the common pin,
the exact pin minimizing multiplicity, and the optional
margin constants using rational series bounds. No
floating-point comparison enters the certificate.
