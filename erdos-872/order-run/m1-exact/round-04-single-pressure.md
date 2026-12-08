# One repeated coordinate already has a pure critical exponent below 5/8

**All-rank static theorem, not an opening strategy.** In the complete
pure path law use only the smallest prime-cost coordinate of each
subset as repeated pivot. The infinite pressure *before* the pure
root half per step satisfies
\[
 \begin{array}{c|c|c}
 c & \text{all residual fractions }u\le U & P_{\min,U}(c)\ \ge\\ \hline
 13/20 &19/50 & 2.016455698434\\
 5/8   &99/200& 2.008921267435 .
 \end{array}
\]
The second sign already puts this single-pivot pure critical point
strictly below \(5/8\), without using any box with two repeated pools.
The first gives a relatively well-separated family at \(c=.65\).
These are not minimax signs for the opening board.

Use the [pure clone law](round-03-clone-pressure.md) with digit
measure \(\mu(du)=u^{-c}du/(1-u)\), truncated to \((0,U)\).
Write \(d=1-c\), \(g(u)=1-u\), and use the iid tilted probability
law \(\nu(du)=g(u)\mu(du)/M\), \(M=U^d/d\). Its moments are exactly
\(m_h=dU^h/(d+h)\), and put \(m=m_1,\ q=\sum_{h\ge1}m_h\).
An infinite first-omission suffix has sizes
\(x_h=u_0u_1\cdots u_{h-1}(1-u_h)\). For \(J\) with \(\max J=h\)
clone only this last, smallest coordinate: the capacity is
\(\lfloor(1-\sum_{i\in J\setminus\{h\}}x_i)/x_h\rfloor\) off its
null boundaries. Write \(H\) for the product of all these coupons.
Since \(U<1/2\), their total log cost is bounded even pointwise:
the total at largest index \(h\) is at most
\(2^{h-1}U^h/(1-U)\). Finite path tails have *fewer* coupons than
their infinite extensions. Jensen on the iid digits gives
\[
 P_{\min,U}(c)\ \ge\ M\exp\{\mathbb E_\nu[-\log(1-u)]+\mathbb E_\nu[\log H]\}.
\]
This Gibbs lower bound keeps the full rank tail; it is not a
finite-memory quadrature.

For the first singleton evaluate its exact integer price
\(\log(1+1/\lfloor1/[u(1-v)]\rfloor)\) on upper-cost boxes.
At \(h=2\) bound the singleton by \(x_2/(1-U^2)\), the pair by
\(x_2/(1-u_0)\). At \(h\ge3\), each of the \(2^{h-1}\) prices is
at most \(x_h/(1-u_0)\): the one-pivot capacity is at least
\((1-\sum_{i\in J}x_i)/x_h\) and \(\sum_Jx_i\le u_0\).
Independence gives the following upper bounds on total expected
cost at rank-index 2 and in the entire remaining tail, respectively:
\[
 (1-m)\big[m^2/(1-U^2)+qm\big],\qquad
 q(1-m)(2m)^2/(1-2m).
\]
In particular the tail mean decays with \(2m\), much smaller than
the worst-case \(2U\). Entropy correction is bounded below by
\(\sum_{k=1}^{32}m_k/k\); the geometric excess in \(q\) is bounded
above by \(m_{33}/(1-U)\).

`single_pivot_pressure.py` uses only integer or rational operations.
For \(d=a/b\) coprime, use \(u=U t^b\), whose \(\nu\)-distribution
function is \(t^a\); on each of \(256^2\) boxes the probabilities
are exact and the worst first cost uses upper \(u\), lower \(v\).
The alternating expansion of \(\log(1+1/k)\) through term five is
an upper bound. Round \(M\) down by an integer root comparison and
use \(\exp(z)\ge1+z\) to obtain the printed lower ratios.
For numerical scale only, the full-\(U=1/2\) single-pivot finite-
memory radar has roots .61686, .61815, .61842 at grid/tail-depth
\(24/3,14/4,8/5\); those are not error enclosures.

## Fixed relative-cutoff blocks really have static surplus

This sign also applies to *variable* block length at a fixed relative
residual cutoff \(\tau\downarrow0\). In either row above fix some
\(\epsilon\in(0,1/2)\) and sufficiently large fixed \(K\). Start
with residual 1 and stop at the first \(T\) with product of the
digits at most \(K\tau\). Under \(\nu\),
\(-\log u=\log(1/U)+\operatorname{Exp}(d)\). At the crossing the
overshoot is stochastically at most \(\log(1/U)+\operatorname{Exp}(d)\):
condition on the previous residual and use memorylessness when the
needed crossing exceeds the shift. Thus with probability bounded
below independently of \(\tau\), the residual at \(T\) lies
in \([3\tau,K\tau]\). Append one final digit in
\([\epsilon/(2K),\epsilon/K]\), another fixed positive probability.
All high logs before this final digit are at least \((1-U)K\tau\);
the final high log exceeds \(2\tau\), and the remaining low total
is at most \(\epsilon\tau\). The high/low roles really are separated
throughout the accepted block. Its length is at most
\(2+\log(1/\tau)/\log(1/U)\).

The stationary path function
\(\log(M/2)-\log(1-u_i)+\log H_i\) is bounded and ergodic, with
strictly positive expectation by the certified rows. Its empirical
average is eventually positive almost surely, including along
the above hitting times as these tend to infinity. Hence except
on a vanishing probability event the stopped path's actual static
tilted weight relative to \(\nu\) grows at least exponentially
in its length, even counting each root half; finite terminal
truncation only increases it. Intersect with the fixed-probability
good-overshoot and final-digit events. Their block integral tends
to infinity as \(\tau\downarrow0\). No arithmetic game handoff
has been used: the remaining challenge is an actual strategy whose
interface cost is bounded per block (or at least subexponential
relative to that growth).
