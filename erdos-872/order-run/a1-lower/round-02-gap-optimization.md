# A three-twentieths log-power gain, either move order

**Candidate sharpened estimate:** $L(n),L_S(n)\gg n/(\log n)^{17/20}$.
Here are two modifications of the [tagged batch proof](round-02-power-lower.md).
The finite protection, tagging, suffix drafting, and geometry of thin
prohibitions are unchanged. The changes concern the priority coefficient
and which arithmetic targets are counted. In particular the original
$0.9$ exponent does not rely on these refinements.

## 1. Keep the half-draft discount in inherited prices

In the level-$h$ induction price a prohibition with pivot $i\le h$ at
$$
 2^{-(h-i+1)}\lambda^{i-1}W_{\alpha,e}.
$$
If $i=h$, it can eliminate an entire child, costing
$\lambda^{h-1}W_{\alpha,e}$ **before** the half-draft, exactly the stated
coefficient afterwards. If $i<h$, the discounted child prices add over
children and the factor $1/2$ gives the stated coefficient. Use the
level-$(h-1)$ coefficient for *new* prephase damage before the half-draft;
within one node the priority order becomes
$(2\lambda)^{i-1}\max_{e\in C}W_{\alpha,e}$ across **all** fat cells $C$.
The same argument then gives the surcharge constant
$$
 \sum_{d\ge1}\frac{2^{d-1}}{2^d(B\lambda)^d}
    =\frac{1}{2(B\lambda-1)}.
$$
The local inequality to check is still $(1-c_0)/2>\lambda$.

## 2. Enforce gaps on adjacent primes of a target, not on entire pools

Set $\lambda=23/50$, $B=18$, $S=21/20$, $D=e^8$,
$\log Y_1=(\log n)^{0.002}$ and
$$
 j=\left\lfloor\frac{0.995H}{8+\log S}\right\rfloor,\qquad k=j+1,\qquad
 \log Y_{i+1}=SD\log Y_i,\quad \log Z_i=D\log Y_i\quad (i\le j),
$$
where the recursion is only for *small* $Y_{i+1}$; the last part is
still $P_k\subset(n^{2/3},n]$ as before. Thus
$\log Z_j\le D(\log n)^{0.997}$. Use the same within-part bins of ratio
$1+\eta$ with $\eta=(\log n)^{-10}$, beginning at $Y_i$, and nested
$B$-adic batches. Write $A(p)$ for the **lower endpoint** of the bin of
$p$. In both $F$ and $F^+$ keep only tuples satisfying
$$
    \log A(p_{i+1}) \ge B\log A(p_i) \qquad(1\le i<j).
$$
Replacing any batched prime by another member of its batch does not
change its bin, so preserves every gap requirement. In particular the
expanded-shell error is **still only** $O(\eta n+1)$, not an error from
removing adjacent pairs.

**Capacity.** A live skinny projection with pivot $i$ extends an original
target. If $h<k$ is omitted, the corresponding completion has
$\log p_h\ge B^{h-i}\log A(p_i)$. Fattening this projection introduces
at most $B^{h-i}-1$ extra primes, each at most $(1+\eta)A(p_i)$.
Including a tag with prime $\ell\le2\log n$, the log cost in addition
to the skinny assignment is at most
$$
 (B^{h-i}-1)\big(\log A(p_i)+\log(1+\eta)\big)+k\log\ell
 \le B^{h-i}\log A(p_i),
$$
since $B^k\eta+k\log\ell=o(\log Y_1)$. If $h=k$, the omitted $q$ has
$\log q>\frac23\log n$, whereas
$B^{k-i}\log Z_i\le BD(\log n)^{0.997}=o(\log n)$.
Every carrier therefore fits. The same bound works for Shortener first.

**Early child spoilage.** Pool separation, as opposed to target-specific
separation, is used only in the crude duration error. For $h<k$,
$$
 \frac{\log R_h}{\log Y_h}
 \le \frac{1+o(1)}{S(1-1/(SD))}<0.97
$$
uniformly, since $R_h\le\prod_{i<h}(1+Z_i)$ and the ratios of the
log endpoints are geometric. At $h=k$ the small product is $n^{o(1)}$.
Replace $\sqrt{Y_1}$ in the final geometry error by $Y_1^{0.03}$; the
result is still $o(n/\log n)$. Sorting/clipping the bins still costs
$o(1)$ harmonic mass per small part.

**Mass of spacing-admissible tuples.** In each small part independently
sample $p$ with probability proportional to $1/p$. The variables
$$
 X_i=\log\log A(p_i)-\log\log Y_i
$$
lie in $[0,8]$; their CDFs converge uniformly in $i$ to the uniform CDF
on this interval. Indeed Mertens gives reciprocal mass $u+o(1)$ up
to log-log displacement $u$, uniformly for $0\le u\le8$ and all lower
endpoints $\ge Y_1\to\infty$. The bin rounding displaces the log-log
coordinate by $o(1)$ and clipping removes $o(1)$ total harmonic mass.

Failure on link $i,i+1$ means $X_i-X_{i+1}>8-a$, where
$a=\log(B/S)<4$. Its probability is
$$
 p_i=a^2/128+o(1)=0.0630827\ldots+o(1)<0.065
$$
uniformly, by the area of the corresponding triangle and the independent
CDF estimate (or first squeeze that triangle between finite unions of
rectangles). Two adjacent links cannot both fail: the shared coordinate
would have to be $<a$ and $>8-a$. Nonadjacent links involve disjoint
variables. If $P_t$ is the probability of all gaps holding among the
first $t$ coordinates, then
$P_t=P_{t-1}-p_{t-1}P_{t-2}$ for $t\ge2$, with $P_0=P_1=1$.
Since $0.065<0.93(1-0.93)$, induction gives $P_t\ge0.93 P_{t-1}$.
Each part has mass at least $7.99$. Dyadic PNT for the final prime yields
$$
 W\gg (n/\log n)\,(7.99\cdot0.93)^j.
$$

Finally $c_0=25/364$, so $(1-c_0)/2>23/50$. The same induction gives
$L(n),L_S(n)\ge\lambda^k W-o(n/\log n)$; the gain exponent is at least
$$
 \frac{0.995\log((23/50)\cdot7.99\cdot0.93)}{8+\log(21/20)}
   =0.1519415708\ldots>3/20.
$$
The exponent $17/20$ leaves room below this calculation. This is a
true minimax claim, not an asymptotic estimate for a chosen opponent.

## Is $\beta=0.2$ within reach by retuning this certificate?

No. Even with no spacing loss, no prephase damage and free carrier
capacity, the current certificate retains at most $1/2$ per obligatory
coordinate. If the $j$ small disjoint parts have harmonic masses
$H_1,\ldots,H_j$, then $\sum H_i\le H+O(1)$ by Mertens. The possible
gain above $n/\log n$ certified in this architecture is therefore at most
$$
 \prod_{i=1}^j(H_i/2)
 \le \left(\frac{H+O(1)}{2j}\right)^j
 \le \exp\big((1/(2e)+o(1))H\big).
$$
The dyadic PNT upper estimate for $q$ is uniform since $q>n^{2/3}$.
This is a ceiling of $1/(2e)\approx0.18394$ on the **gain exponent of
this particular obligatory-part half-draft calculation**, not an upper
bound on the game or even on the full performance of this strategy.
A finite real-parameter search within the discounted, bin-gap variant
found values around $0.1557$ before asymptotic margins; this numerical
search is not an optimality theorem. The proof above claims $0.15$.

## Verification

`python3 check_gap_optimization.py` verifies the discounted finite proof
coefficient and strict exponent and gap margins with rational arithmetic, and the
adjacent-failure recurrence by exhaustive small discrete products.
