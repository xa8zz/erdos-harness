# The lost foreign log price is bounded by a constant, not a polynomial

In (1) of [`b6be094`](round-09-foreign-future.md) one may
replace \(O_\Delta(r^{2802})\) by \(O_\Delta(1)\). This is
the parent track's weighted rather than cardinality-only estimate
on the discarded small marked subsets. It holds uniformly in \(r\)
and the foreign arity; no small bound on that fixed constant is
asserted.

Indeed only the branch \(b>.01r\) used a polynomial. The
clamping argument there discards subsets of size \(k\le2802\).
For each such nonempty subset in budget \(t=28r\), take
\(\lfloor t/(37k)\rfloor\ge28r/(74k)\) copies of each atom,
for all sufficiently large \(r\). Since there are at most
\(r^k/k!\) subsets, their **total** marked charge is at most
\[
       \log 2+\sum_{k=1}^{2802}
                  \frac{(74k/28)^k}{k!},
\]
independent of \(r\). Small bounded \(r\) are harmless. The
same argument works with an arbitrarily small fixed increase
of 37 in strictly perturbed profiles. Thus per prefix the possible
increase in the future *product* over the matching marked product
is only a fixed factor. It is still not the integrated, conditioned
weight of a true physical slot.

## A separate nominal endpoint variant

There is also a version covering every *intrinsic* canonical exit
through the last marked atom, without restricting that exit to
\(v\le.1\). Here the statement is only on the unperturbed
\(4,15,37\) lattice. Take any outside list \(F\) through this
intrinsic exit. Its total is \(C-t-v\), \(v<4\), and
**every element of \(F\) exceeds \(v\)**: all atoms up to the
closing one were at least as large as it, and it crossed. Put
\[
 L_3=\sum_{S\subseteq E}\log(1+1/b_S(t+3)).
\]
This is exactly the future price of the marked majority filler
with any exit \(3<v'<4\); in particular the empty and whole
\(S\) account for both obligatory halves. Then the post-\(t\)
price of \(E\cup F\) is at least \(L_3-O_\Delta(1)\).

To check, the same dominant dual and residue repairs as in
`b6be094` give \(L_3\le(1.01920+o(1))e^{-3\lambda_0}D_0\).
The three-unit shift does not change the linear typicality
margins; the code bounds **all** 37 residues. The discarded
nonleading breakpoints remain exponentially smaller, since their
extra factors are at most one. In the tilted, low-outside-mean
case the previous linear surplus absorbs \(v<4\). In the
high-mean case, let \(G\) and the optional atoms \(x\le110\)
be as in the original proof. When \(v\le3\) and optional mass is
at least .85, its original \(G>.0246>\log 1.0192\) suffices.
If \(3<v<4\) and any optional atom exists, one has \(3<x\le110\).
For \(3\le x\le37\), the concave
\(\log(1+e\lambda_0x)-\lambda_0x\) exceeds .07 at both ends;
for \(37\le x\le110\) use
\(\log(1+e^{-\lambda_0x})>.11\).
Thus \(G>.07>\log1.0192+\lambda_0\), paying for the entire
\(v-3\) shift.

In the remaining cases there are either no optional atoms, or
their total \(\epsilon<.85\) and \(v\le3\). In both cases
\(v+\epsilon<4\). The forced atoms alone exceed \(t\) for
\(\Delta>8\). Clamp multiplicities outside \(E\) for
\(|S|\ge(t+4)/b\); the resulting integer optimum is now at
most \(b_S(t+3)\). The small-\(b\) exponential tail and omitted
atom repair operate with the same \(\zeta\) and an \(O(1)\)
change in the exponent, while for \(b>.01r\) the first section's
summed small-cardinality bound applies (enlarge the fixed cutoff
by a few integers if needed).

The comparison at \(v\uparrow4\) may encounter new integer
floors after perturbation; it is not claimed here to hold for a
fixed \(v'\in(3,4)\) on every perturbed template. For the
small-*public*-cutoff route one instead compares all foreign atoms
through that public endpoint, not merely through the last
marked head. Its total unused budget can indeed be chosen
\(\le.1\) nominal, so the first section needs no endpoint variant.
