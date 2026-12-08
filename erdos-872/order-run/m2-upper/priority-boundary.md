# An offline full-board upper test retaining the endpoint order constraints

**Exact for a prescribed Shortener, not for unrestricted minimax.**
Let S always take the numerically least live integer. For any proposed
terminal ideal \(D\subseteq[2,N]\), put \(Z=\max D\) and enumerate
\(B=\min([2,N]\setminus D)=\{b_1<\cdots<b_j\}\). An endpoint play
ending at \(D\) selects *exactly* \(Z\) on P turns and *exactly* \(B\)
on S turns. Indeed unselected strict multiples of a P maximum are
already in \(U\), and conversely every D member divides a P selection;
the S statement is dual. In particular the sizes alternate as required.

For this policy the following **integer scheduling criterion** is
necessary and sufficient. There must be an alternating permutation
of \(Z\) against the specified ascending list \(B\) with:

1. **Release.** Before selecting \(z\), every product \(pz\le N\)
   with \(p\) prime is already a multiple of a previously selected \(b\).
2. **Deadline.** Before selecting \(b_j\), every \(d\in D,\ d<b_j\)
   divides a previously selected \(z\).

Necessity is literal endpoint play. Conversely release makes each
scheduled \(z\) maximal: all strict multiples contain some \(pz\).
No other member of \(Z\) nor any member of \(B\) killed it. At the
specified S turn, smaller \(D\) members are already taken by deadline;
smaller \(U\) members contain an earlier member of \(B\). Thus the
next \(b_j\) really is least live. The terminal closures give exactly
the proposed partition. No local prices or independence enter.

Consequently a full-board bound for all ideals passing this release/
deadline test would give a minimax upper by *one explicit policy*.
The mere boundary equality \(|Z|=|B|+O(1)\) is inadequate: for example
\(D=[2,\lfloor2N/3\rfloor]\) has both boundary counts \(N/3+O(1)\)
and linear high mass, but almost nothing can be claimed before its
first very large \(b\). Conversely dropping the release tests can
admit many nonattainable outcomes. `priority_boundary.py` compares
the ideal permutation DP and independent true endpoint recursion:
15,396 ideal/starter tests through \(N=17\), exactly 261 attainable
outcomes; omitting release incorrectly adds 203. This formulation has
not yet produced an analytic exponent.
