# Which future tests can see a non-product row defect?

## S can win one large test chosen after play

Consider an eligible \(m\times n\) table of squarefree slots \(a_i b_j\)
with all its individual primes down, initially no cells down or up.
Suppose an arbitrary P move covers at most \(B\) cells total and at
most \(C<B\) in a single row. This occurs on the real integer knapsack
with row prime logs near \(0.181\) and column logs near \(0.203\):
\(B=6,C=4\), stable under small changes. The indicated starting
state is even reachable in the full integer game: for each desired
prime \(q\), let P take \(q\) times a fresh prime in \((N/(2q),N/q]\);
S can use fresh irrelevant primes above \(N/2\). The moves are
incomparable maxima, and none preclaims a cross cell. A lower cutoff
removing the empty face is understood as in the endpoint reduction.

Repeatedly choose an as-yet-untargeted row with the fewest cells
already down; attack its remaining live cells individually until
resolved. No S move in this policy affects another target row.
At row \(j+1\), at most \(jn+1\) previous P turns have occurred.
Some untargeted row starts with at most \(B(jn+1)/(m-j)\) cells
already down. During service, P preempts at most \(C\) further cells
per S move. A final unmatched move changes the \(O(1)\) endpoint
error only. If \(P_0\) cells were already down in it, the final
P row size is at most
\[
                 \frac{C}{1+C}n+\frac{P_0}{1+C}+O(C).
\]
For \(t=\lfloor\delta m\rfloor\) targeted rows, the **actual
history-selected cylinder** \(X\) consisting of these rows times
all columns therefore has
\[
        \frac{|D\cap X|}{|X|}
         \le \frac C{C+1}+\frac{B\delta}{(C+1)(1-\delta)}
                         +O_{B,C,\delta}(1/n+1/m).
\]
At \(\delta=1/50,B=6,C=4\) this is \(<0.825+o(1)\), strictly below
the full clone rate \(6/7\). In the bounded-\(B,C\) table, any
irrelevant actions by P count as passes and only help this upper.
The payoff being tested **is adaptive**. This refutes an all-cylinder
clone-rate discrepancy invariant, not the full unweighted initial
mean or any previously fixed target-payoff theorem. In particular
the exponent need not change just because these low rows exist.

## P can still protect every test in a small predetermined dictionary

Suppose a stage has \(M\) eligible slots, S can remove at most one
live entry per turn, and P can claim a legal \(b\)-pack inside **any**
set of \(h\) live slots, throughout actual play. Here \(b\) is fixed.
Allow harmless extra P captures and free service on an S miss.
For any predetermined family \(\mathcal X\) of tests \(g_X(x)\in[0,1]\)
with \(h\log(2+|\mathcal X|)=o(M)\), P simultaneously guarantees
\[
 \sum_{x\in D}g_X(x)\ \ge\
       \frac b{b+1}\sum_{x\ {\rm eligible}}g_X(x)-o(M),
                       \quad X\in\mathcal X .
\]
This strengthens the fixed-weight assertion without contradicting
the serial-row attack: the dictionary of every possible row subset
has exponential size in the number of rows.

Use epochs of \(s\) local P turns with \(h\ll s\ll
M/\log(2+|\mathcal X|)\). On each epoch freeze positive test prices
\(W_X\) and use \(\omega(x)=\sum_X W_X g_X(x)\). Take \(b\)-packs
inside the \(h\) greatest live prices until fewer than \(h\) remain.
At any threshold, as long as at least \(h\) above it remain, each
serviced P turn takes \(b\) above it; after that, at most \(h\) more S
captures can be above it. Allow one unmatched S opening. Integrating
thresholds gives
\[
 \sum_X W_X v_X\le b(h+1)\sum_X W_X,\qquad
                 v_X=bS(g_X)-P(g_X)
\]
within this epoch. In this accounting use only the \(b\) declared
P captures, plus at most \(b\) per remaining single-service turn;
if other slots also go down their test mass is automatically
favorable. In applying the bounded-increment argument, any extra
down captures can instead be ignored until virtually serviced:
they need no physical turn and cannot be taken by S. Then
\(|v_X|=O(bs)\). Update prices by
\(W_X\leftarrow W_X\exp(\lambda v_X/(bs))\).
The total price increases by a factor at most
\(\exp[O(\lambda(h+1)/s+\lambda^2)]\). There are at most
\(\lceil M/s\rceil\) epochs. Starting with unit prices,
\[
 \max_X\sum_{\rm epochs}v_X
     \ll_b s\log(2+|\mathcal X|)/\lambda
                       + M((h+1)/s+\lambda)+O_b(h+s).
\]
Choose \(\lambda\to0\) slowly. A final short epoch and fewer than
\(h\) unserviced entries cost \(o(M)\). Rewriting the resulting
debt bound proves the claim.

On the [regular fixed-depth continuum](continuum-transverse.md)
one can take \(h/M=N^{-\eta}\) for some fixed \(\eta>0\) depending
on the cutoffs. The single-slot cylinder discrepancy and counts
of premature moves there have power savings (prime pools
\(\gg N^\alpha/\log N\), stage and boundary margins fixed).
Choose \(\eta\) small enough that \(2^{-2^K}N^{-\eta b}\)
dominates those errors for every one of the bounded clone sizes.
Thus even \(\exp(N^{\eta/2})\) predetermined tests, in particular
polynomially many ordinary finite-depth context tests, are feasible.
An endogenous continuation choosing a high-complexity bad mask
after play is a genuinely different requirement.

`serial_and_frozen.py` exhausts 42 small serial-row games in the
stronger relaxation allowing arbitrary P allocations within the two
caps and checks 400 frozen epochs with hostile top-set pack choices.
