# The generic same-rank integer S joint-budget conjecture is false

The counterexample is a **two-choice family**. It is substantially
different from the one-replacement split-star: one selects *many*
light alternatives at once, and does not need any common label or
central different-rank support.

For \(r>\ell\ge1\) let two distinct labels \(A_i,V_i\) cost
\[
                a_i,\quad w+a_i\qquad(1\le i\le r),
\]
where all \(a_i,w>0\). Include every support
\[
 E_J=\{A_i:i\in J\}\cup\{V_i:i\notin J\},\qquad |J|=\ell .
\]
There are \(\binom r\ell\) supports, each of rank \(r\) and cost
\[
          t=(r-\ell)w+\sum_i a_i .
\]
For \(2\le\ell\le r-2\), all supports have no private label:
every individual label belongs to many supports. Our examples
use those interior choices. On generic \(w,a_i\), these are exactly the full
same-cost class: the coefficient of each \(a_i\) forces a
support to choose exactly one of its two labels, and the
coefficient of \(w\) then fixes the number of heavy choices.
The \(r\) chosen forms on every support are linearly independent
(look at the individual \(a_i\) coordinates). Thus no internal
rational dependence is forced, despite the huge number of tied
supports. All donor multiplicities are one.

The failure of a positive atom cover is explicit. A binary
exact transversal \(q\) must have \(q_{A_i}-q_{V_i}\) constant
in \(i\), by comparing supports which exchange one light choice.
When \(2\le\ell\le r-2\), the constant cannot be \(+1\) or
\(-1\); either would meet a support more than once. Thus
\(q_{A_i}=q_{V_i}\) for each \(i\), and a transversal consists
of the two labels of exactly one pair. A positive mixture
of these would force equal costs on the two labels of each
pair, contrary to \(w>0\). Equivalently the normalized cost
polytope has fractional vertices with all V-coordinates zero
and all A-coordinates \(1/\ell\), or vice versa at
\(1/(r-\ell)\).

## 1. A small compressed exact certificate

Take \(r=48,\ell=12,w=2,a_i=1\). The nominal cost on every
support consists of twelve 1's and thirty-six 3's. The donor
is one of **each** of the 96 labels, of cost
\[
                         C=48(1+3)=192 .
\]
Let
\[
 B(q,d)=\lfloor q/d\rfloor^{\,d-(q\bmod d)}
          (\lfloor q/d\rfloor+1)^{q\bmod d}
 \quad(q\ge d)
\]
be the maximum integer product of \(d\) positive factors
with fixed sum \(q\). The usual integer exchange
\((x,y)\mapsto(x-1,y+1)\) for \(x>y+1\) proves this.

Write \(h\) for the total copies of the thirty-six heavy
coordinates. Then the maximum clone product is
\[
  b=\max_{36\le h\le60} B(h,36)B(192-3h,12)
   =2^{36}=68,719,476,736.
\]
This value occurs at \(h=48\), with twelve heavy coordinates
doubled and each light coordinate taken four times.
For a short hand proof of maximality write \(h=36+j\).
The heavy product is \(2^j\), and the light total is \(84-3j\).
Each step that reduces the light total from \(12q+s\) by 3
multiplies the whole candidate product by
\(2(q/(q+1))^3\) within the corresponding four-step block.
These ratios are greater than one for \(q\ge4\) and below one
for \(q\le3\); the transition occurs at \(j=12\).

There are exactly
\[
             \binom{48}{12}=69,668,534,468
\]
tied supports. Hence their load on the one-copy donor is
\[
        \frac{69,668,534,468}{68,719,476,736}
       =\boxed{\frac{17,417,133,617}{17,179,869,184}>1}.
\]
The excess is about 1.381%, not a floating rounding effect.
No distinct-rank central support is used.

### Make every label genuinely generic, with strict capacity

The nominal equal numbers above are only a convenient exact
calculation, not the asserted tag sizes. Let \(u=e^{-1}\)
be transcendental, \(\epsilon=10^{-4}\), and set
\[
       w=2+\epsilon u,\qquad a_i=1+\epsilon u^{i+1},
       \qquad C'=192+\tfrac12.
\]
Then \(1,w,a_1,\ldots,a_{48}\) are rationally independent by
polynomial independence of powers of a transcendental.
All 96 label costs are distinct. Every support remains exactly
tied and internally rationally independent. There are no
integer working-cost ties with \(C'\).

The full donor's cost is strictly less than \(192+3(48)\epsilon
=192.0144<C'\). Every clone vector with product \(>2^{36}\)
had nominal integer cost at least 193, and all actual sizes
increased. Such a vector is still unaffordable. Conversely the
attaining nominal vector has at most 192 total copies, each
cost increase at most \(2\epsilon\); its actual cost is at most
\(192+384\epsilon=192.0384<C'\). Thus every actual cap remains
**exactly** \(2^{36}\), with strict affordability conventions
and a positive slack donor. Normalizing all costs by \(C'\)
gives the required unit-budget exponents.

This explicit generic perturbation avoids the ambiguity of a
rank test alone. It satisfies even the no-budget-tie hypothesis
of the fixed-tied-window theorem.

## 2. Physical lift and failure of the one-pair price inequality

For each of these 96 normalized positive exponents \(v_i\),
choose a fixed-ratio prime pool near \(N^{v_i}\). Since the
exponents are distinct, the pools are disjoint for sufficiently
large \(N\). All \(\binom{48}{12}\) support types have exactly
the same log exponent and rank. Each type has internally
independent exponents (even together with 1), so its own
different proper subfaces have distinct costs. Every type
obeys the same exact limiting integer clone cap \(2^{36}\);
the strict margins above imply this uniformly on those fixed
pools for large \(N\). Choose one prime of each label: their
total product is below \(N\), by the strict donor slack.

The obstruction can also be exhibited at a legal endpoint
state, not merely as a formally available weight vector.
Choose two distinct primes per pool, denoted \(p_i,q_i\),
and consider the full target products corresponding to all
the supports separately in each copy. For every distinct
rank-47 coatom of one of those target products, prepare it
in \(D\) by a P maximum: if its product is \(v\), multiply it
by an auxiliary prime in \((N/(2v),N/v]\) outside every chosen
label. Such primes exist for sufficiently large \(N\), since
every coatom has exponent strictly below 1. Interleave neutral
upper-half primes as S replies. The number of guards and
neutral moves is finite and fixed as \(N\to\infty\).
The guards are distinct upper-half maxima, and no guard
contains a full rank-48 target, since its extra factor is
outside all target labels. All full target products therefore
remain live while every proper divisor is down.

Let S play any one full target from the \(p\)-copy. It is a
legal minimum. Let the following P move be a maximal
multiple of the product of all 96 labels in the \(q\)-copy
(a fresh upper-half tag outside all chosen labels suffices).
It is live and captures one slot of **every** tied support
type. In particular one actual S-P pair with equal slot
stakes gives, at the nominal ideal price
\(\theta=b/(1+b)\),
\[
 \text{S loss}=\frac{b}{1+b}
 \quad<\quad
 \text{P gain}=\frac{\binom{48}{12}}{1+b}.
\]
This is precisely the local charge inequality that a
full joint-load argument would require. It is a statewise
obstruction, not a forcing strategy against every possible S
policy from the opening. The counterexample refutes the
general exact ideal unit-budget conjecture and its unconditional
use in a same-rank class; it does not itself disprove a terminal
minimax formula achieved by a different strategy, the established
compulsory-lock upper bound, or the accepted lower bound.

## 3. Unbounded generic joint load

Fix \(\ell\) and let \(r\to\infty\) in the same two-choice
family with nominal \(a_i=1\) and positive integers \(w\)
satisfying \(w/r\to\lambda=\log2/\ell\).
The one-copy donor budget is \(r(w+2)\). A side support has
\(r-\ell\) heavy coordinates of cost \(w+1\) and \(\ell\)
light coordinates of cost one.

If the total heavy count exceeds its minimum by \(j\),
the remaining light count equals
\[
              p=r+\ell-j+(\ell-j)w.
\]
Here \(j\ge0\) is bounded independently of \(r\) for the fixed
\(\ell\), since \(p\ge\ell\) and \(w/r\to\lambda>0\).
For sufficiently large \(r\), the balanced heavy product is
exactly \(2^j\). The balanced light product, divided by \(r^\ell\),
converges to
\(\ell^{-\ell}(1+\lambda(\ell-j))_+^\ell\).
Consequently the actual integer clone maximum obeys
\[
 \frac{b}{r^\ell}\longrightarrow
 \ell^{-\ell}\max_{j\ge0}
           2^j(1+\lambda(\ell-j))_+^\ell
 = \frac{2^\ell}{\ell^\ell}.
\]
The last maximum is exactly at \(j=\ell\): its log on the
positive range is strictly concave in the real variable \(j\),
and has derivative \(\log2-\ell\lambda=0\) there.

It follows that, for every fixed \(\ell\),
\[
 \frac{\binom r\ell}{b}
     \longrightarrow \frac{\ell^\ell}{2^\ell\ell!}.
\]
This already exceeds one at \(\ell=6\) and diverges with
\(\ell\) by Stirling, as \((e/2)^\ell/\sqrt{2\pi\ell}\).
At each finite rank make a sufficiently small positive generic
perturbation and put the capacity strictly between its nominal
integer value and the next integer. Exactly as in §1 this
preserves the integer caps and enables distinct actual prime
pools. Thus **no rank-independent upper bound whatsoever**
holds for the formal generic joint load, even for a single
same-rank, internally independent tied class with all donor
multiplicities one.

## 4. Exact minimization within the symmetric one-copy family

The 48-coordinate witness has a short hand proof. For a slightly
smaller counterexample one can take \(r=46,\ell=12,w=5,a_i=3\):
the budget is 506, rank-46 support cap is 38,654,705,664, and
there are 38,910,617,655 supports, giving load
\(12,970,205,885/12,884,901,888>1\). At these same coordinates
the exact optimizer uses 46 heavy and 46 light copies. At
rank 46, \(\ell=13\) also gives an excess (about 4%).

`pairs.py` certifies that rank 46 is the first rank permitting
an overload in this **symmetric one-copy two-choice family**
over every positive real ratio \(w/a\), not merely a sampled
integer grid. For fixed \(r,\ell\), heavy total \(h\), and cap
upper \(B\), let \(p_h\) be the least positive total such that
\[
 B(h,r-\ell) B(p_h,\ell)>B .
\]
Then the exact condition that no such heavy-total allocation
beats \(B\) is
\[
 (r-h)(w/a)+2r-h < p_h .
\]
For \(h\in[r-\ell,2r-\ell]\) this is an open rational half-line,
and for larger \(h\) even a zero heavy increment \(w\) could
not leave \(\ell\) light copies. Intersect all these half-lines,
including the constant constraint at \(h=r\).
Binary-search the minimal feasible cap if a strict overload
exists. The 1,035 rank/light-count cases through rank 46 give
the two displayed minimal-rank examples; the simpler rank-48
witness suffices for the theorem. No claim about minimal rank
across arbitrary nonsymmetric hosts or other donor
multiplicities is made.

## Reproducibility

`python3 -B pairs.py 100` produces the compressed exact max
certificate and all-ratio rank search. `python3 -B check.py`
independently recomputes the finite caps by ordinary integer
knapsack DP over each of the actual label coordinates (not
the balanced-count reduction), checks 38,808 exact ratio
memberships and prints numerical diagnostics of the proved
asymptotic limit. Both passed.
