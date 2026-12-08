# Exact obstruction for ceiling-rounded log bins

Let the labels of bin \(i\) be the actual primes in
\((n^{(i-1)/M},n^{i/M}]\), and allow all powers with total integer cost
at most \(M\). Incidence is coordinatewise on the **labelled** exponent
vectors. For every \(M=o(\log n)\), both starter values on this board
are \(n/(\log n)^{1+o(1)}\), not the proved arithmetic window. In fact,
for fixed \(M\) the two values are both \((1+o(1))\pi(n)\).
This is a theorem on this discretization, not on the original game.

For fixed \(M\), each multiplicity \(b_i=O_M(n^{i/M}/\log n)\).
The finitely many cost profiles involving at least two prime factors
therefore yield only \(O_M(n/\log^2 n)\) vertices, including powers (use
ordered lists of labels to overcount). Yet all primes larger than
\(n^{1-1/M}\) are isolated and must be played.

For the uniform claim put \(u=\log(n)/M\) and let \(a_j\) count total
rounded cost \(j\), including \(a_0=1\). Logarithmically differentiating
\(\prod_{i=1}^M(1-z^i)^{-b_i}\) gives
\[
 j a_j = \sum_{r=1}^j\left(\sum_{i\mid r} i b_i\right) a_{j-r}
 \qquad(j\le M).
\]
The elementary prime-count upper bound yields \(i b_i\le C e^{ui}/u\)
when \(u\to\infty\). Thus \(e^{-ur}\sum_{i\mid r}i b_i\le
\kappa=C/[u(1-e^{-u})]\). With \(A_j=e^{-uj}a_j\) we obtain
\(j A_j\le\kappa\sum_{k<j}A_k\), whence
\[
 A_j\le\frac{\kappa}{j}\prod_{k<j}(1+\kappa/k)
      \le \frac{\kappa}{j}\exp(\kappa H_M).
\]
Summing \(e^{u(j-M)}/j\) for \(1\le j\le M\) gives \(O(1/M)\)
uniformly for \(u\ge1\): split at \(M/2\) and sum geometric series.
Consequently the complete board has at most
\(O(n/\log n)\exp[O((1+\log M)/u)]\) vertices. When
\(M=o(\log n)\), the exponential factor is \((\log n)^{o(1)}\);
at least \((1-o(1))\pi(n)\) vertices are isolated singleton primes.
In particular a sublogarithmic number of uniformly spaced
ceiling-rounded bins cannot produce the arithmetic exponent even on a
diagonal. This excludes neither exact microscopic prime cores nor
diagonals with bin width bounded on the *unscaled* log axis.

**Two-bin solution, exact at all multiplicities.** With \(q\) small
labels and \(r\) large ones, every product of two small labels is a
maximal target (repetition allowed). Let \(b\) be the number of small
labels not played singly. All targets supported on those \(b\) labels
are eventually played and no others are. Length is
\(r+q-b+\binom{b+1}{2}=r+q+\binom b2\), nondecreasing in \(b\).
P can disable two available singles per turn by playing their product,
or one by its square. S can play one available single per turn; neither
can do better on that count. Thus \(b=q-\lfloor q/3\rfloor\) for P-first
and \(b=q-\lceil q/3\rceil\) for S-first, under the opposing guarantees.
Optional neutral moves do not improve either guarantee. Direct unpruned
minimax checked all \(q\le5\); at \(q=5,r=10\) the C++ solver gives
\((21,18)\), as required.

**Profile histograms lose information.** With \(M=3,b=(3,1,1)\), name
the weight-1 labels \(a,b,c\). The two legal histories \((bc,ab^2)\)
and \((bc,a^2c)\) leave 14 live vertices each. Even the histograms of
per-bin **sorted multiplicity partitions** agree for every type.
Remaining true P/S values are respectively \((8,7)\) and \((9,7)\).
`python audit.py collision` independently regenerates both full states.
