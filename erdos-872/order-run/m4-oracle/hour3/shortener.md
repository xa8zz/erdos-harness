# A composite is strictly required on a full physical squarefree game

At \(N=78\), \(B=0\) (identically \(B=\lfloor\log\log78\rfloor=1\)
on prime labels), rootless unit endpoint minimax is (24,15). If S
must take a **nonisolated prime** whenever any remain, P-first is
**25** even if all singleton switch moves remain legal at all times.
Thus allowing S to interdict a composite can improve its true
root value, not merely a value on arbitrary unreachable states.

The genuine P-start history
`P78 S5 P77 S17 P38 S23 P42` leaves S with optimal scores 9 at
22 or 33. Every allowed prime or isolated singleton gives 10,
including 29, 31, 37 and the isolated composite 57. This is a
one-step loss even with *unrestricted* continuation afterwards;
the raw labelled replay checks every physical move, not just the
isomorphism representatives. Each preceding P move is a best reply
against prime-preferring S; each preceding S move is also optimal
in the unrestricted game. The predicate here is a dynamic menu,
not the mathematical class of every static coupon upper.

`shortener-grid.csv` contains 1,538 solved cutoffs/menus, rootless
and true Best P response throughout. The unrestricted rows comprise
243 distinct \((N,B)\): 52 with \(B=0\), 62 with 2, 65 with 3,
and 64 with 5. Entries omitted by the 3-million-state or 64-active-
vertex limit are not estimates. Modes: 0 unrestricted; 1 prefer
primes as above; 2 least-value nonisolated minimum; 3 highest live
up-degree among nonisolated minima; 4 highest original up-degree;
5 top two distinct live up-degree tiers. Modes 1–5 all additionally
permit every isolated switch. On this particular solved grid only
mode 1 differs at matched roots, at 78 and 83 (both only P-first,
one point). This is not a proof of global priority optimality.

`shortener.cpp` uses ordered arithmetic labels and raw masks. It
removes **pairs** of independent unit switches because either
player may always immediately answer a selection there with its
mate; this restores the external mover and gives exactly one point
to P, independent of any active-region restriction. It never cancels
a lone odd switch. `check_shortener.py` uses the actual labelled
sets, no switch cancellation, and checked 204 small starter values.

```
g++ -O3 -std=c++20 shortener.cpp -o /tmp/shortener
echo '78 0' | /tmp/shortener 0 20 3000000
echo '78 0' | /tmp/shortener 1 21 50000000 0
python check_shortener.py
```
