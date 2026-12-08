# M4 oracles

Three different claims are measured here. `simplex.cpp`, `extrema.cpp`
and `poly-exact/` (when present) use exact backward induction on the
specified board and move sets. `real.cpp` and `poly-policy/` play two
deterministic policies to exhaustion. The pure maximin and minimax of
a policy matrix restrict **both** players and are **neither** bounds
on the unrestricted game. No extrapolation here is a proof of an
arithmetic exponent.

## Labelled log-simplex minimax

```
g++ -O3 -std=c++20 -march=native simplex.cpp -o /tmp/simplex
/tmp/simplex 6 labels 2:1:2:3:6:9 0 powers values 21
/tmp/simplex 3 labels 3:1:1 0 powers spectrum
/tmp/simplex 6 real 120 5 powers values
python audit.py bins /tmp/simplex
python audit.py collision
```

The only nonstandard compilation dependency here is Boost's header-only
`multiprecision` (`libboost-dev` on Ubuntu). Individual prime labels have
independent exponents. Monomials are adjacent iff comparable
coordinatewise; `sf` restricts each exponent to 0 or 1. In `real N B`
mode, primes at most `B` have **exact** costs and the others cost
\(\lceil M\log p/\log N\rceil\). Admission is checked with exact big
integers, including ties on a bin edge. With `B=N` this gives the actual
integer game. For example `M=6,N=120`, `B=0,5,120` give 78, 93, 119
vertices and values `(36,31),(38,31),(43,36)`. Values on nested
subboards should not be assumed monotonic in general.

The search reuses A3's threshold engine. A label whose cost is over half
the budget occurs at most once and cannot coexist with a different such
label. Its fiber is a prefix of one fixed, cost-sorted low-label list,
including the unit. Equal live fiber masks are interchangeable; a shift
preserves actual coordinate comparisons to the core. Fibers are only
compressed within the mask/array widths supported by the A3 engine;
otherwise the full masks are used. Isolated high labels are represented
by their count, with one optional pass retained when odd. A chain cover
is obtained by fixing every exponent but one. These are reductions of
the **labelled** game, not a histogram approximation. The solver refuses
large unsolved cores; a timeout in `collect.py bins` contributes no row.
`simplex-options.csv` gives the minimax total after forcing an opening;
the isolated-label row accounts for its full multiplicity.

`rounded-wall.md` proves why rounding all prime logs up fails for
\(M=o(\log n)\). `poly-policy/` instead fixes the atomic log width and
uses monic binary polynomials with the exact Euler product. There is no
universality result transferring their values to integers.

## Full arithmetic policy matches

```
g++ -O3 -std=c++20 -march=native real.cpp -o /tmp/real
/tmp/real 1000000 p-u0-u-3-1-0.25~ord w-a-1-2-0-0~p1.5 both
/tmp/real 1000000 burnsq topkill P 720720:17
python audit.py real /tmp/real
python audit.py evolve /tmp/real
python audit.py paired /tmp/real
python summarize.py
```

Every move removes all comparable live integers, the selected vertex
included. The finite A3 prime presweep, `divkill`, `topkill`, `prime`,
and `burnsq` are reused from the original arena. A custom P name is
`p-scope-source-power-penalty-composite` with optional `~shape`.
For an eligible \(x\), sum \(w_d u_d^{\rm power}\) over all live strict
divisors and divide by \(1+\text{penalty}(\lfloor n/x\rfloor-1)\).
`u` counts live strict multiples of \(d\); `t` counts only original
upper-half ones. Scope `t` is the upper half, `a` all, `iK` initially at
most `K` multiples, and `uK` currently at most `K` (thus `u0` means
currently maximal). `flat` discounts all composite divisors by the
specified multiplier \(c\); `ord` uses \(c^{\Omega(d)-1}\), `dist`
uses \(c^{\omega(d)-1}\), `pp` exempts prime powers. `~bW:C` adds a
positive geometric-mean pair reward for live prime divisors in the same
width-`W` log-log bin; `~cW:C` rewards pairs in different bins. Positive
score ties favor larger \(x\); an exhausted rule takes A3's `lowdeg`.

A custom S name is `w-scope-power-offset-rootboost-logbias`. First value
each live target \(t\) by the rounded integer
\(65536[(1+\mathrm{offset})/(d_t+\mathrm{offset})]^\mathrm{power}\)
(clipped at \(10^{14}\)); sum these over the candidate's **strict live
multiples**. `a` covers the whole board and uses full comparability
degree; `m` covers current maxima, `t` the original upper half, using
live strict-divisor degree. `~pr` counts prime blockers only; `~hi`
uses the initial strict-divisor count. The score multiplier is
\((\log(1+x))^{\mathrm{logbias}}\) times \(1+\mathrm{rootboost}\)
on A2 boundary roots. `~pF`, `~qF`, `~eF` additionally multiply
respectively prime, prime-power, and \(\Omega=2\) candidates by `F`.
Ties prefer the smaller candidate. Zero scores revert to A3 `maxdeg`.
`~x{p,t,d,m,r}L:H` replaces S's choice on rounds L..H by A3's prime,
topkill, divkill, maxdeg or presweep. A final numeric `-K` uses up to K
top-level A2 presweep choices before the ordinary custom price.

`~vK:a` reranks the top K candidates by the exact one-move decrease
of \(\sum_y(1+\deg y)^{-a}\), including the rebounds of all survivors.
Optional `~aJ:l:c` subtracts \(l\) times the square root of the best
remaining squared-burn score among the prior top J upper-half baskets,
using exact updated degrees and composite multiplier `c`. This is a
shortlist, not a minimax search. All scoring policies use actual evolving
state; none reads the identity of the other policy. A forced prefix is
different: it records one opponent-specific deviation followed by a
stated continuation. `deviate.py` evaluates those deviations to the true
end of the deterministic match, and keeps only strict improvements.

`matrix-*.csv` contains identical 7×9 grids at seven sizes, both
starters. `matrix-summary.csv` records pure maximin/minimax separately.
`matched-scaling.csv` holds out the *same* selected pair across nine
sizes; `finite-fits.csv` demonstrates its exponent ambiguity. `screening.csv`
holds the exploratory grids with an experiment column. `phases-1m.csv`
groups actor turns 1–10, 11–100, etc.; “proper live primes” never counts
a prime simply played as a vertex. `starter-exact.csv` is derived from
A3's solved table, not interpolated at missing sizes.

## Exact one-sided restrictions on the real game

```
g++ -O3 -std=c++20 -march=native extrema.cpp -o /tmp/extrema
/tmp/extrema 60 120 P 20 10
/tmp/extrema 60 120 S 20 10
awk -F, 'NR>1{print $1,$2,$3}' ../a3-empirical/exact_growth.csv \
  | /tmp/extrema certS 191 23 111
python audit.py extrema /tmp/extrema
```

`P` restricts **only P** to maximal elements, producing a true lower
bound for both starters. `S` restricts **only S** to minimal elements,
producing a true upper bound. `PS` is a distinct game with neither
general bound. At a complete-multipartite draft component, the P value
is the largest eligible part size and the S value the smallest eligible
part size; these moves create only neutral vertices. If any component's
spread is negative, the code declines this terminal shortcut. Otherwise
descending-spread drafting is exact as in A3. Clique stripping and
large-prime fiber permutations preserve both directional restrictions.
`certS` accepts a previously *proved* unrestricted value as a lower bound
and discharges the one threshold that certifies equality, falling back
to full exact search when larger. A fresh unpruned recursion checks all
four move systems at every \(n=2,\ldots,30\).
