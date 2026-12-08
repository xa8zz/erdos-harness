# Prime-child cells have certified interior mass

At a *prime* root one may retain up to degree \(K=7\) (or any fixed
larger degree used on such roots) in the ideal continuum score.
Other roots may retain their own larger degree cutoffs. This only
drops discounts in the upper bound on tag survival; the actual
simultaneous offers on the board are unchanged. Preserving this
finite score is enough for the fixed-block terminal induction, with
the usual finite missing-tail bill. On a prime root of residual
\(v<1/2\), exterior sets contain *only* scaled child factors
\(v z_i\). Their sum is at most \(v\): in the original pair-lock rule
there are no locks or pair locks here. Thus its intervening discount
\(G(v,z)\) uses exact singleton floors and otherwise just
\(k^k v^k\prod z_i\), with \(\sum z_i\le1\).

Fix a bin \(v\in[l,h]\) and also condition on the entire deeper
profile \(z\), or any class depending only on it. The prime-root law
before this single discount is
\(\mu(dv)=v^{-c}dv/(1-v)\), independent of \(z\).
All prior factors depend on \(z\), not \(v\). The actual unnormalized
density within the bin is therefore exactly \(G(v,z)\mu(dv)\)
times the previous weight. It is not an adversarial point of the
bin. This statement is about the positive continuum operator before
applying its cellwise matrix bounds, not about a conditional measure
created by the already-bounded matrix.

Put \(j=\lfloor1/h\rfloor\). The smooth degree-\(k\) log variation is
at most
\((h-l) k^{k+1}h^{k-1}/k!\), since \(e_k(z)\le1/k!\).
For a singleton of cost \(a\le h\), \(n=\lfloor1/a\rfloor\ge j\)
and
\[
 0\le\log(1+1/n)-\log(1+a)
 \le (1/n-a)/(1+a)
 \le a\,\frac{n+1}{n(n+2)}
 \le a\,\frac{j+1}{j(j+2)}.
\]
The continuous singleton variation adds at most \(h-l\).
Consequently the ratio of minimum to maximum \(G\) on this bin is
at least \(\exp(-H)\), where
\[
 H=(h-l)\left(1+\sum_{k=2}^K\frac{k^{k+1}h^{k-1}}{k!}\right)
   + h\frac{j+1}{j(j+2)} .
\]
For the [marked pair upgrade](marked-pairs.md), add
\((h-1/4)_+\) to \(H\). Each boosted pair contains an atom bigger
than \(1/4\); at a prime step of total mass at most \(h\le1/2\)
there is at most one such atom, say \(a\). Each companion \(b\)
improves the offer by at most \(b/(1-a-b)-4ab\le b\) since
\(a+b\le1/2\). All the added log cost is therefore between zero and
\((h-1/4)_+\), which bounds its total oscillation.

For any subinterval \([p,q]\subset[l,h]\) its probability, even
after integrating over deeper histories, is at least
\[
 \delta\,\frac{1-h}{1-l}\,
 \frac{q^{1-c}-p^{1-c}}{h^{1-c}-l^{1-c}},\qquad
 \delta=\max(0,1-H+H^2/2-H^3/6)\le e^{-H}.
\]
The power primitive is evaluated with conservative rational outward
rounding. At \(b\ge144\) coarse bins (width \(1/(2b)\)) in the
original rule the actual uniform ratio is \(>1/2\).

`--prime-split S` forms up to eight subintervals. In a parent
integration tile let \(B_i\) be its upper price computed with the
child known to lie in subinterval \(i\), and \(d_i\) the lower
probability above. Instead of the worst price on the entire
child bin one may use
\[
 (1-\textstyle\sum d_i)\max_i B_i+\sum_i d_i B_i .
\]
The parent integration variable is independent of prior choices,
so this is a positive transfer upper for each tile and each actual
input history. The same one-step comparison of exact terminal masses
then iterates; the artificial coarse upper process itself need not
have this conditional distribution. A terminal profile not yet
preceded by this prime step is charged using the old unrestricted
initial moment for the first level.
