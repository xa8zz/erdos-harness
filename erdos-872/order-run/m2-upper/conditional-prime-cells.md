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

## Two consecutive prime residuals

If a prime child of residual \(v\in[L,V]\) follows another prime
with \(w\in[l,h]\), the exact density conditional on the earlier
profile \(z\) is proportional to
\(\mu(dv)\mu(dw)G(v,(1-w,wz))G(w,z)\). The preceding
\(v\)-ratio is uniform at fixed \(w,z\). For the \(w\)-marginal
bound the variation of both discounts at each fixed \(v,z\).
Let \(s(a)=1/\lfloor1/a\rfloor\), \(s(0)=0\), and
\(e(a)=(\lfloor1/a\rfloor+1)/[\lfloor1/a\rfloor(\lfloor1/a\rfloor+2)]\).
For the first discount, its large singleton contributes a
minimum-to-maximum ratio at least
\((1+s(L(1-h)))/(1+s(V(1-l)))\). All small singleton log
variations sum to at most \(V(h-l)+Vh\,e(Vh)\).
The smooth log variation for degree \(k\ge2\) is at most
\[
 (h-l) k^k V^k\left[
 \frac{k h^{k-1}}{k!}
 +\frac{(k-1)h^{k-2}-k l^{k-1}}{(k-1)!}\right].
\]
Indeed the two classes contribute factors \(w^k\) and
\((1-w)w^{k-1}\); both increase for \(w\le1/2\), and the
elementary symmetric sums of \(z\) are at most the reciprocal
factorials. Add these logarithmic bounds to the original inner
\(w\)-bound, and multiply the resulting exponential lower by the
separate large-singleton ratio. As well as the Taylor lower one
may use \(2^{-\lceil3H/2\rceil}\le e^{-H}\).

`--memory-split` first applies the \(v\) mixture at each fixed
\(w\) subinterval, then the resulting \(w\) mixture. A positive
mixture in \(v\) of histories having the same uniform \(w\) ratio
also has this ratio. A missing second prior close to the terminal
end requires only another fixed, unrestricted opening moment.

For the full integer-pair rule, replace the small earlier marked-pair
oscillation allowance by \(\min(3V^2/2,2V^3/(1-V))\) at prime
residual \(V\). On a single-copy pair of cost at most \(V\le1/2\),
the arithmetic part of `all-integer-pairs.md` bounds its exact offer
both by \(7/4\) times smooth and by \(1/(1-V)\) times smooth.
Sum the resulting possible increases using \(\sum_{i<j}a_i a_j\le
V^2/2\). For `--shift-heavy`, at most one heavy is present and
the outside total is at most \(V-1/3\). At each degree \(r\ge3\)
the coefficient increase per outside monomial is at most
\[
 r^r\left[\frac{(2/3)^{r-1}}{3(1-V)^{r-1}}-V\right]
\]
when \(V>1/3\) (the bracket is increasing on this interval), zero
otherwise. Multiply by \((V-1/3)^{r-1}/(r-1)!\) and sum. Use these
allowances for *each* varying prime discount, including the outer
discount when the grandchild \(w\) varies.
