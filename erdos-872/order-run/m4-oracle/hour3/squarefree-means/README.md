# Exact Hanner means on rooted squarefree rough knapsacks

The board is
\[
K_{N,B}=\{1\}\cup\left\{\prod_{p\in A}p\le N:
A\ne\varnothing,\ A\text{ a finite set of primes }>B\right\}.
\]
The score is unit weight at **every** vertex including the root 1. P selects a maximal live vertex and banks the size of its live downset; S selects a minimal vertex and erases its live upset for no score. This is the endpoint score game, not the ordinary divisibility-comparability length game.

`solve.cpp` uses exact Hanner thermographs and reuses only proved position equivalences. Its integer coordinates are multiples of \(2^{-48}\) by default; every required intersection and cached value is checked for exact representability. The optional `-DTHERM_BITS=20` build uses a smaller storage type and the same checks. A failed representability check is an error, not numerical approximation.

The underlying thermograph and sum rules are Hanner's [Mean play of sums of positional games](https://doi.org/10.2140/pjm.1959.9.81), §5, as used in the preceding [hour-2 oracle](../../hour2/means-and-freeze.md). The reductions below concern this Hanner endpoint game.

Representative finished rows (the full table is `means.csv`):

| \(N\) | \(B\) | Full vertices | Interacting core including 1 | Maximum prime-factor count | Exact mean = temperature |
|---:|---:|---:|---:|---:|---:|
| 180 | 0 | 109 | 92 | 3 | 415/16 |
| 350 | 2 | 143 | 103 | 3 | 1071/32 |
| 600 | 3 | 183 | 104 | 3 | 677/16 |
| 800 | 5 | 205 | 96 | 2 | 5975/128 |
| 900 | 7 | 200 | 68 | 2 | 753/16 |
| 1,200 | 11 | 242 | 70 | 2 | 1839/32 |
| 10,000,000 | 3,100 | 664,171 | 46 | 2 | 664163/4 |
| \(10^{12}\) | 999,907 | 37,607,833,572 | 57 | 2 | 601725336953/64 |

The last row's nonpendant adjustment \(m-z/4\) is \(713/64\); the enormous leaf count has not been mistaken for depth or core complexity.

## Board reductions

**Pendant leaves.** Write \(p_0\) for the smallest permitted prime. Every prime \(p>N/p_0\) is a singleton in the rootless comparability graph: it is incident to the root but cannot occur in a squarefree product with another prime. Remove these singleton prime vertices from the stored core, recording their exact count \(z\); the one-prime/no-partner edge case is included. The remaining core still contains 1. At the root, S can only erase 1 and its entire upset, so its right scaffold is exactly \(t\). Every P opening removes 1. A core maximal opening captures its full downset and leaves one core residual plus \(z\) independent singleton games; a pendant opening captures 2 and leaves the rootless core plus \(z-1\) singleton games.

For each arm let \(a\) be its captured weight, \(\mu\) the residual core's Hanner mean, \(\sigma\) its temperature and \(j\) the surviving pendant count. Additivity gives that arm's frozen intercept \(a+\mu+j/2\). The residual temperature is at most \(\max(\sigma,1/2)\) when \(j>0\), since a singleton has mean/temperature \(1/2\) and the temperature of a disjunctive sum is at most the largest component temperature. We also split an arm's disconnected core into components for its mean and temperature bound. Consequently, if
\[
h=\frac12\max_{\rm arms}(a+\mu+j/2)
\quad\text{satisfies}\quad
h\ge\max_{\rm arms}\sigma_{\rm bound},
\]
the exact root mean and temperature are both \(h\). At \(t=h\) every arm is frozen, the largest left scaffold equals \(h\), and the monotone left scaffold cannot meet the strictly increasing right scaffold earlier. If the inequality does not hold, the solver evaluates complete root-arm curves with the excess singleton count reduced to parity and freezes exactly. In the pure-star case \(z\ge1\) and no core other than 1, the formula is \((z+3)/4\). With no leaves it is \(1/2\).

**High prime fibers.** A prime \(q>\sqrt N\) occurs at most once and cannot share a product with another high prime. The fiber of \(q\) consists of \(q c\) for permitted squarefree cofactors \(c\le N/q\) on low-prime labels. Between different high fibers there are no comparisons; the relation to any core vertex \(d\) is exactly \(d\mid c\) (every high vertex is above, never below, a core vertex). Equal template masks can therefore be sorted. More strongly, a surviving fiber can be moved to any high-prime slot whose original cofactor template contains its live cofactor set; this is a poset isomorphism of the *current* live game, although it need not be an automorphism of the original board. Capacities give nested templates. Sorting live patterns by smallest adequate template and mask and assigning them to the first adequate free slot succeeds: any feasible assignment can be changed to this sorted greedy assignment by swapping two nested slots. This also replaces identical live fibers by one action representative.

For the optional colored-fiber reduction, hold the current low core fixed. For each live cofactor pattern in increasing numerical order, its signature is the full matrix of internal divisibility plus the exact subset of **currently live** core divisors of each cofactor. Equal signatures give an order-preserving bijection fixing every live core vertex. Choose the equivalent pattern that fits the smallest template, then the least mask; afterwards perform the same nested slot assignment. Replacing by this order-isomorphic pattern cannot increase its template requirement, so assignment remains feasible. An equal-signature reduction is never based on a numerical hash alone. Low-prime permutations are used only when they preserve the entire original list of products; `run.py` constructs and checks these permutations explicitly.

**Neutral pairs and extreme twins.** A disconnected chain takes exactly one endpoint move. An equal-weight pair of chains contributes its common weight as a number to both cooled scaffolds (mirroring cancels the two temperature taxes and preserves the external turn). Every remaining game move is still evaluated recursively. Two maximal vertices with exactly the same proper live downset are interchangeable; likewise two minimal vertices with exactly the same proper live upset. Their transposition fixes the remainder of the current poset. The solver discards only such fully equal masks, and compares the complete memoization key.

## Exact recurrence

With child thermographs already frozen after their meeting, take the upper envelope of \(w(\downarrow x)+R_{\rm child}(t)-t\) over maximal \(x\), and the lower envelope of \(L_{\rm child}(t)+t\) over minimal \(x\). The two envelopes have slopes respectively \(\{-1,0\}\) and \(\{0,1\}\). `curves.hpp` merges the continuous piecewise-linear curves, finds all intersections and freezes at the first meeting. Integer scores and slope differences of at most two imply dyadic coordinates; all divisions use exact checks. No floating-point value enters the solver.

The root has \(\sigma=\mu\) under this recurrence, not a separate assumption about the length of either starter game.

**Lazy mean summaries.** Once each child has an exact mean and a valid upper bound on its temperature, the parent often avoids building its full curves. Let \(L^*=\max_P(w+\mu_{\rm child})\), \(R^*=\min_S\mu_{\rm child}\). Before freezing, the left scaffold is at most \(L^*-t\), because every child right curve is bounded above by its mean. Symmetrically the right scaffold is at least \(R^*+t\). Put \(h=(L^*-R^*)/2\). If \(h\ge0\) and one extremizing arm on **each** side is certified frozen by \(h\), equality holds for both scaffolds at \(h\); hence the exact mean is \((L^*+R^*)/2\), and the actual temperature is at most \(h\). This argument does not require every nonextremizing child to be cold. Otherwise the solver falls back to full piecewise-linear curves. Disconnected positions can always be summarized by the sum of component means and the largest component temperature upper bound. These summaries recursively feed the same proof; stored temperatures from summary states are upper bounds, whereas the output root temperature is exact.

## Data and reproducibility

```sh
g++ -O3 -march=native -DTHERM_BITS=20 -std=c++20 -Wall -Wextra solve.cpp -o /tmp/sqfree-mean
python3 check.py /tmp/sqfree-mean
python3 run.py /tmp/sqfree-mean 140 0
python3 collect.py /tmp/sqfree-mean 100:0 250:2 385:3 600:5
```

`check.py` is an independent raw labelled reference: trial-prime generation, explicit subsets, direct divisibility, arbitrary-precision `Fraction` coordinates and pairwise envelope intersections. It does not use the production thermograph, fiber compression, chain pairing, or root reduction. The reference compares all available small boards up to its explicit-board size limit, plus the published \(N=12317,B=100\) fixture with known mean \(1459/4\).

The final independent check passed 168 raw full-board tests and 180 arbitrary induced-position tests of both exact curves and summary bounds.

`run.py` emits board metadata, the exact mean and temperature, the child temperature upper bound, winning frozen-arm product (or `-1` for a pendant, `-2` for a direct scaffold intersection), and actual memoization/search counters. `--raw` disables high-fiber compression; `--no-swaps` disables low-prime permutation. There is no extrapolation from a fitted curve or from the two starter scores.

`means.csv` contains the complete finished data; no incomplete search enters the table. Its `mean_minus_pendant_quarter` column subtracts \(z/4\), the singleton-pendant contribution in the frozen-root formula. In that formula the remaining term depends only on the interacting core and whether a pendant opening is available. It is useful for separating enormous absolute \(N\) from genuine interaction complexity. `verify_data.py` verifies arithmetic board metadata and rational identities for every row; with `--solver /tmp/sqfree-mean` it replays exact values (optionally limit replay core size using `--max-core`).

`arm-lower.csv` is **separate** from the finished means. It gives exact residual means and valid root lower bounds for specified maximal openings at the first depth-four unrough board \(N=210,B=0\) and first depth-three cutoff-five board \(N=1001,B=5\). For opening 210, capture 16, the residual core mean is \(77/2\), and 19 pendant singletons remain; the residual temperature bound is 4, so this arm contributes root lower bound \(32\). For opening 1001, capture 8, the corresponding values are \(2687/64\), 134, and \(229/64\), giving lower bound \(7487/128\). These are not assertions that either is the winning arm.

The 210 residual was also independently split into its 20 connected components. The 19 small component means were checked using the raw Fraction recursion; the remaining 35-vertex component was replayed with no high-fiber or low-label symmetry and had mean \(51/4\), temperature 4. Their exact sum is \(77/2\). The optional `verify_data.py --solver` repeats this check.

```sh
python3 run.py /tmp/sqfree-mean 210 0 --descriptor | /tmp/sqfree-mean arm 210
python3 run.py /tmp/sqfree-mean 1001 5 --descriptor | /tmp/sqfree-mean arm 1001
```

At half of an arm's frozen intercept, the full root left scaffold is at least the selected arm's scaffold. Therefore its intersection with the root's strictly rising right scaffold is no earlier; this proves the lower bound without enumerating competing openings. If the arm is not yet frozen, `arm` computes its exact scaffold intersection instead.

The optional `rootless` mode removes 1 and returns both exact zero-tax one-copy endpoint scores, followed by the Hanner mean and temperature of that rootless game. These are distinct objects from the rooted means and from the ordinary length minimax. `rootless.csv` records 14 such comparisons.

```sh
python3 run.py /tmp/sqfree-mean 100 0 --descriptor | /tmp/sqfree-mean rootless
```

For narrow high-cutoff boards above \(10^7\), `primecount.py` constructs the interacting core by sieving only through \(N/p_0\) and uses the exact Lehmer prime-counting recurrence for \(\pi(N)-\pi(B)\). It uses integer roots, integer subtraction and a finite sieve. `check.py` verifies known prime counts through \(10^8\) and compares its core and pendant counts against direct sieves on 30 independently sampled smaller cases.

`verify_data.py --primecount /usr/bin/primecount` optionally compares the large eligible-prime counts against the independent `primecount` implementation. This is a verification option, not a solver dependency.

The large \(B\approx\sqrt N\) instances are structural stress tests, not evidence for the asymptotics under the microscopic cutoff \(B=\lfloor\log\log N\rfloor\). The latter first actually deletes a prime at \(N=1619\), where the interacting core already has 501 vertices and degree four. Exact values below this transition have \(B=0\) or 1 and thus coincide with the unrough squarefree board. No exact value at the first nontrivial dynamic cutoff is claimed.
