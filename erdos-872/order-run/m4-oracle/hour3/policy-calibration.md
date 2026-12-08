# Exact best responses to the two training-selected policies

For each rootless board let \(L\) be the true **minimum** against
fixed `block` P, \(U\) the true **maximum** against fixed `weighted`
S, and \(v\) their actual head-to-head payout. Thus \(L\le E\le U\)
for the real unrestricted score, and \(L\le v\le U\); **a restricted
matrix saddle alone gives neither guarantee**. We also solve the
true best P response to the static `coupon` Shortener. The
complete file `policy-response.csv` covers 625 distinct boards,
both starters, at fixed \(B=0,2,3,5,7,11\).

Of all 1,250 starter positions, **1,079 pin \(E\) exactly** by
\(L=U\). The largest remaining bracket width is 2. The large-\(N\)
policies are not always optimal: at \(N=78,B=0\), P-first has
\((L,v,E,U)=(23,23,24,25)\). Independent full minimax in
`squarefree-exact/exact.csv` overlaps 354 starter positions in this
version of the calibration grid: 314 head-to-head results are
correct, 40 are one below true \(E\). On every one of the 1,250
small positions, actual best P response scores to `coupon` and
`weighted` agree. Their large-board matched-policy difference
does not appear as a certified improvement against unrestricted
P at these small scales. Conversely these finite tests cannot rule
such an improvement out at \(10^7\).

The largest solved \(N\)'s for these six cutoffs respectively are
128, 230, 402, 587, 870, 1140. `policy_response.cpp` recomputes the
frozen policy ranks at each reached state and searches all legal
opponent endpoints, including using an isolate as a waiting move.
Existing isolated units are interchangeable by label: fixed
`block`, `weighted` and `coupon` always choose a linked endpoint
instead if one exists. We keep their **full count**, not just
parity, because a frozen player may not mirror an adversary's
single move into that bank. Raw labelled recursion validated all
four objectives on small boards; every head-to-head payout was
also independently reproduced by the original large-board engine.

```
g++ -O3 -std=c++20 policy_response.cpp -o /tmp/response
echo '78 0' | /tmp/response 20 2500000 0
for m in 0 1 2 3; do
  python calibrate_response.py grid dense | /tmp/response 20 2500000 "$m" >/tmp/dense-"$m".csv
  python calibrate_response.py grid sparse | /tmp/response 20 4000000 "$m" >/tmp/sparse-"$m".csv
done
python calibrate_response.py merge /tmp/dense-?.csv /tmp/sparse-?.csv > policy-response.csv
g++ -O3 -std=c++20 squarefree-policy/squarefree.cpp -o /tmp/sf
python calibrate_response.py check policy-response.csv /tmp/sf
```
