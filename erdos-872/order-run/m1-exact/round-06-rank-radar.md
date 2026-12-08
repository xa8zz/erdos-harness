# A tail majorant for composite pressures, and the first trimer comparison

This is a **rigorous majorant formula** with a **non-directed numerical
evaluation**. It is not a new pressure sign or a board strategy.

For a rank-three root write its sizes as \(a\ge b\ge z>u\) with
\(a+b+z=1-u\). The failure of the earlier prime and dimer heads gives
\(a\le 1/2,\ a+2b\le1\). Thus
\[
 \begin{split}
 0<u<1/4,\quad &(1-u)/3\le a\le\min(1/2,1-3u),\\
 &(1-u-a)/2\le b\le\min(a,(1-a)/2,1-2u-a).
 \end{split}
\]
The tilted mass is \(u^{-c}\,du\,da\,db/(abz)\).
`root_rank_radar.cpp` allows any of the three ranks, any fixed minimum
number of prime-only roots between composites, all proper masks within
a head, and cross masks through a chosen history. An append assigns
all newly ending coupon charges to the newest root, with earlier
complete heads removed from the starting capacity. One-pivot capacity
is the floor of the remaining budget divided by the smallest selected
atom. It does not optimize a Cartesian product of several clone pools.

For each possible first omitted head, fix any of its proper subsets
and any selected subset from each of the next \(L\) fully known heads.
Let \(m=1-\sum x_i\) be the available margin and \(w\) the normalized
mass of all subsequent atoms (the product of the \(L+1\) residuals).
For each later atom \(x\), include the previously uncounted mask that
adds only that atom to the fixed known subset. Its capacity is
at most \(m/x\). Thus the omitted product is at most
\[
  \prod_x (1+x/m)^{-1}\ \le\ \frac{m}{m+w}.
\]
All these masks are distinct, even for empty known selections, by
their first omitted head, known subset and sole later atom. On a finite
path with at least \(B\) further digits, \(w\) is replaced by
\(w(1-2^{-B})\); the last \(L+B+1\) rows can be dropped. There are
boundedly many factors per row for fixed maximum rank and \(L\).
The limit \(B\to\infty\) is uniform: \(w/m\le1\) since at least one
atom of the first head is omitted. This yields the displayed
limiting finite-memory **upper bound** on all-history pressure. For
full multiaxis capacities the same derivation uses
\[
 C=\max_{k_i\ge1}\Big(\prod_i k_i\Big)
          \Big(1-\sum_i k_i x_i\Big)
\]
in place of \(m\): feasibility with \(k_x\) copies implies
\((\prod_i k_i)k_x\le C/x\). The file evaluates only the one-axis case.

Selected floating Perron radars before the compulsory root half:

| ranks | grid `P,D,A,T,B` | memory | minimum gap | singleton tail | .603 | .605 | .6075 |
|---|---|---:|---:|---|---:|---:|---:|
| ≤2 | 10,3,2,0,2 | 3 | 0 | dropped | 1.97441 | 1.98689 | 2.00149 |
| ≤3 | 10,3,2,3,2 | 3 | 0 | dropped | 1.98073 | 1.99325 | 2.00793 |
| ≤3 | 16,6,2,5,2 | 3 | 4 | dropped | 1.96775 | 1.98075 | 1.99695 |
| ≤2 | 14,6,2,0,2 | 3 | 3 | dropped | 1.96536 | 1.97793 | 1.99372 |
| ≤3 | 14,6,2,4,2 | 3 | 3 | dropped | 1.97058 | 1.98319 | 1.99904 |
| ≤3 | 24,7,3,6,2 | 1 | 0 | included | 1.99259 | 2.00588 | 2.02181 |
| ≤3 | 24,7,3,6,2 | 2 | 0 | included | 1.97280 | 1.98618 | 2.00217 |
| ≤3 | 10,3,2,3,2 | 3 | 0 | included | 1.97409 | 1.98667 | 2.00151 |

On the last two rows the interpolation is around `.6072`, not `.601`.
The trimer gain on equal depth-three grids is around `.005–.0065` in
**pressure** or `.0008–.0011` in critical exponent: these units must
not be confused. Neither finite-volume midpoint values nor differences
between two meshes enclose the mathematical pressure. A proper
directed upper run can use this tail formula; a positive all-history
lower needs a separate Gibbs or path certificate.

```
g++ -std=c++20 -O3 -Wall -Wextra -Werror root_rank_radar.cpp -o /tmp/rank-radar
/tmp/rank-radar 24 7 3 6 2 2 0 .603 tail
/tmp/rank-radar 10 3 2 3 2 3 0 .605 tail
```
