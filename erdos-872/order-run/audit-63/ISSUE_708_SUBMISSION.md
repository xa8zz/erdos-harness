**Both optimal-play sequences through $n=200$.** The computations agree with every term of the two original lists and [Wenlan Wei’s extension](https://github.com/teorth/erdosproblems/issues/708#issuecomment-7600236586) (160 terms in total). The next 120 pairs are below. In particular $L(200)=69$ and $S(200)=57$.

Indexed text files for #710: [L, Prolonger first](https://raw.githubusercontent.com/xa8zz/erdos-harness/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/L.txt) · [S, Shortener first](https://raw.githubusercontent.com/xa8zz/erdos-harness/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/S.txt). Both start at $n=1$ with the empty set. [CSV with search counts](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/verified.csv).

Two separate C++ implementations agree for **every** $2\le n\le 200$. For $n=1$ the new solver and direct enumeration both give $(0,0)$. Each entry is an exact minimax result, not a prediction from earlier terms.

| $n$ | $L(n)$ in increasing order of $n$ | $S(n)$ in increasing order of $n$ |
|---|---|---|
| 1–10 | 0, 1, 2, 2, 3, 3, 4, 4, 5, 5 | 0, 1, 2, 2, 3, 3, 4, 4, 4, 4 |
| 11–20 | 6, 6, 7, 7, 7, 7, 8, 8, 9, 9 | 5, 5, 6, 6, 6, 6, 7, 7, 8, 8 |
| 21–30 | 10, 10, 11, 11, 11, 11, 11, 12, 13, 13 | 8, 8, 9, 9, 10, 10, 10, 10, 11, 11 |
| 31–40 | 14, 14, 14, 14, 15, 15, 16, 16, 16, 16 | 12, 12, 12, 12, 12, 12, 13, 13, 13, 13 |
| 41–50 | 17, 17, 18, 18, 18, 18, 19, 19, 20, 20 | 14, 14, 15, 15, 15, 15, 16, 16, 16, 16 |
| 51–60 | 21, 21, 22, 22, 22, 22, 23, 23, 24, 24 | 16, 16, 17, 17, 18, 18, 18, 18, 19, 19 |
| 61–70 | 25, 25, 25, 25, 26, 26, 27, 27, 27, 27 | 20, 20, 20, 20, 20, 20, 21, 21, 21, 21 |
| 71–80 | 28, 28, 29, 29, 30, 30, 30, 30, 31, 31 | 22, 22, 23, 23, 23, 23, 23, 23, 24, 24 |
| 81–90 | 31, 31, 32, 32, 32, 32, 33, 33, 34, 34 | 24, 24, 25, 25, 26, 26, 26, 26, 27, 27 |
| 91–100 | 34, 34, 34, 34, 35, 35, 36, 36, 37, 37 | 27, 27, 27, 27, 27, 27, 28, 28, 28, 28 |
| 101–110 | 38, 38, 39, 39, 39, 39, 40, 40, 41, 41 | 29, 29, 30, 30, 31, 31, 32, 32, 33, 33 |
| 111–120 | 41, 41, 42, 42, 42, 42, 43, 43, 43, 43 | 33, 33, 34, 34, 35, 35, 35, 35, 36, 36 |
| 121–130 | 44, 44, 44, 44, 45, 45, 46, 46, 47, 47 | 36, 36, 36, 36, 37, 37, 38, 38, 38, 38 |
| 131–140 | 48, 48, 48, 48, 48, 48, 49, 49, 50, 50 | 39, 39, 39, 39, 39, 39, 40, 40, 41, 41 |
| 141–150 | 51, 51, 51, 51, 51, 51, 51, 51, 52, 52 | 41, 41, 42, 42, 42, 42, 42, 42, 43, 43 |
| 151–160 | 53, 53, 54, 54, 54, 54, 55, 55, 56, 56 | 44, 44, 44, 44, 45, 45, 46, 46, 46, 46 |
| 161–170 | 56, 56, 57, 57, 57, 57, 58, 58, 59, 59 | 46, 46, 47, 47, 47, 47, 48, 48, 49, 49 |
| 171–180 | 59, 59, 60, 60, 60, 60, 61, 61, 62, 62 | 49, 49, 50, 50, 51, 51, 51, 51, 52, 52 |
| 181–190 | 63, 63, 63, 63, 64, 64, 65, 65, 65, 65 | 53, 53, 53, 53, 53, 53, 53, 53, 53, 53 |
| 191–200 | 66, 66, 67, 67, 67, 67, 68, 68, 69, 69 | 54, 54, 55, 55, 55, 55, 56, 56, 57, 57 |

**Verification.** Both programs delete the chosen vertex and its neighbors in the divisibility graph of the remaining legal integers. A disconnected clique is one optional move. A pair of such moves adds exactly two: either player can reserve the pair and answer a move in it with the other. The odd move is kept available, not forced.

* [First solver](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/a3-empirical/exact.cpp): threshold minimax, grouping multiples of primes $p>\sqrt n$ by their surviving coefficient sets. [Archived rows](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/a3-empirical/exact.csv) cover $2$–$191$ and $200$; [fresh runs](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/a3-gap.csv) fill $192$–$199$.
* [Independent solver](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/verify.cpp): signed alpha-beta with a different representation. For primes $p\ge7$ with $p>n/7$, all multiples are $jp$ with $1\le j\le6$. They interact with the rest of the board only through divisors of $j$ among $2,\ldots,6$. Distinct prime groups have no edges between them. The solver splits surviving groups into connected fragments and keeps the multiset of their coefficient masks and live contacts. Equal fragments really are interchangeable. It was written after reading the first solver but does not call it or use its results.
* Both cache lookups check the complete state, not just a hash. [Plain unreduced recursion](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/check.py) agrees on both starts through $n=30$. A [separate test](https://github.com/xa8zz/erdos-harness/blob/192e0c10ce8b722e1588a66bfa6ee3fcc987cdfc/erdos-872/order-run/audit-63/audit_positions.cpp) also compares both programs with exhaustive play on induced subgraphs, including optional isolated moves.

To reproduce a single board from the linked source files:

```sh
g++ -O3 -march=native -std=c++20 verify.cpp -o verify
./verify 200 200 27
g++ -O3 -march=native -std=c++20 -DA3_WIDE exact.cpp -o exact
./exact 200 200 26
```

The two table sizes are 3 GiB and 2.5 GiB, respectively. The first three output columns are $n,L(n),S(n)$.

AI disclosure: AI coding assistants wrote and ran the independent solver and checks and prepared this comment.
