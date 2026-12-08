# The unbounded-arity static pressure gap by small-residual replacement

At each depth \(d\), the partition function for any feasible static offer rule is exponentially larger than the ideal clone-price partition function. The exponent in the ratio is bounded below independently of \(d\) and of the rule. This is a finite-volume statement about static prices, not an adaptive game or a numerical pressure-sign claim.

## Model and statement

A normalized canonical root has a finite, nonempty decreasing list \(x_1,\dots,x_k>0\) and outgoing fraction \(u=1-\sum_i x_i>0\). The first crossing occurs at the last atom: \(x_i\le 1-\sum_{\ell\le i}x_\ell\) for \(i<k\), and \(x_k>u\). In particular every head atom exceeds \(u\) and \(u<1/2\), even at rank one. A depth-\(d\) path is a list of normalized roots. The incoming budget \(R_j\) at site \(j\) is \(\prod_{i<j}u_i\); multiply that site's normalized atoms by \(R_j\) to obtain their absolute costs. The total absolute cost through site \(j\) is \(1-R_{j+1}\).

For each nonempty subset \(E\) of the path's labelled atoms, put
\[
 b(E)=\max\Bigl\{\prod_{i\in E}n_i:\ n_i\in\mathbb Z_{\ge1},\
                      \sum_{i\in E}n_i x_i^{\rm abs}\le1\Bigr\},
 \qquad L(E)=\log(1+1/b(E)).
\]
The one-copy vector is strictly feasible. Either strict or weak budget inequality in the maximum works: all new witnesses below are strictly feasible if the old ones must be. Write \(L(\varnothing)=0\). Let \(F=\sum_{E\ne\varnothing}L(E)\). A subset that is precisely the union of the heads through site \(i\) has \(b=1\): its slack is \(R_{i+1}\), smaller than every atom it includes. These exactly \(d\) distinguished masks contribute \(d\log 2\). We keep them in \(F\) and put the same compulsory halves in the static integrand; both may equally be canceled from the outset.

For other masks a measurable static rule assigns an offer \(\gamma(E)\), with \(0\le\gamma(E)\le 1/b(E)\). Its energy \(F_\gamma\) replaces \(L(E)\) by \(\log(1+\gamma(E))\). We use one further feasibility condition: a single feasible donor carrying competing subsets in one common exterior context imposes \(\sum_E\gamma(E)\le1\) on those offers. Only the explicit family of equal-cost subsets in §3 is needed. Prices may depend arbitrarily on the site, volume, and all outside roots, and the comparison may hold fixed any additional common donor data. The rule must define the prices in the integrand; the condition means those same prices are compared under one donor budget, not reoptimized separately after revealing which of the competing subsets is present.

Let \(\mu\) be the finite positive raw one-root measure, of total mass \(M\). The proof needs positive mass on a fixed clipped prime interval and a locally bounded-below density in the interior rank-49 canonical chart. The canonical tilted model uses \(M=M(c)\) and density \(u^{-c}\prod_i dx_i/x_i\) on the descending rank charts, with \(u=1-\sum_i x_i\); equivalently use \(u\) in place of one atom. Finiteness is an input about the raw law, not a cutoff on arity. In the canonical model it follows for \(0<c<1\) from the raw quotient law \(\Pr(u\le t)=O(t)\) and the layer-cake integral. The result below in fact applies to any finite raw law with the two local positivity properties just stated.

Define \(\rho=\mu/M\) and \(Z_\star=\int e^{-F}\,d\rho^d\), \(Z_\gamma=\int e^{-F_\gamma}\,d\rho^d\), where \(d\) is implicit. We prove there is \(\varepsilon>0\) such that
\[
                         Z_\gamma/Z_\star\ \ge\ e^{\varepsilon d}
                    \qquad(d\ge1).
\]

## 1. An arity-independent comparison

Fix a site, with incoming budget \(R\), old outgoing fraction \(u\), and an old head \(H\). Replace the root by a canonical head \(H'\) of rank \(k\) with all its absolute atom costs at least \(aR>0\) and outgoing fraction \(v\). Keep the other normalized roots unchanged. All later absolute costs are then multiplied by \(\lambda=v/u\); older costs are unchanged. Every older atom costs strictly more than \(R\). Put
\[
 \lambda_0=\min\{1/8,\ (64\,2^k)^{-1},\ a/4,\ a/(8\,2^k)\},
 \qquad C_k=8(2^k-1).
\]
For \(\lambda\le\lambda_0\), we claim that
\[
 F_{\rm new}\le F_{\rm old}+C_k I_j,\qquad
 I_j=\sum_{S}\sum_{x\in H} L_{\rm old}(S\cup\{x\}),                 \tag{1}
\]
where \(S\) runs over all older subsets, and \(x\) denotes an atom as well as its cost. There are no later atoms in \(I_j\). The masks in these ledgers are disjoint across sites since their latest selected site is \(j\); hence \(\sum_j I_j\le F_{\rm old}\).

### A slack ledger

Fix an older subset \(S\) and a later subset \(T\). Write \(x_i\) for old absolute costs here and in the remainder of the comparison. Let
\[
 C_{S,T}=\max_{\substack{n_i\in\mathbb Z_{\ge1}\ (i\in S\cup T)\\
                         \sum n_i x_i\le1}}
                  \left(\prod n_i\right)\left(1-\sum n_i x_i\right),
 \qquad C_{\varnothing,\varnothing}=1 .
\]
In fact \(\sum_{S}x_i\le 1-R\) and \(\sum_T x_i<uR\), so the one-copy slack is at least \((1-u)R\); the finite maximum is positive and attained with strictly positive slack. Each atom of the old head satisfies \(x\le(1-u)R\le C_{S,T}\). Any clone vector for \(S\cup\{x\}\cup T\) has its \(x\)-multiplicity at most the slack of its \(S,T\) vector divided by \(x\). It follows that \(b_{\rm old}(S\cup\{x\}\cup T)\le C_{S,T}/x\), and therefore
\[
  \sum_{x\in H}L_{\rm old}(S\cup\{x\}\cup T)
       \ \ge\ \sum_{x\in H}\frac{x}{2C_{S,T}}
       \ \ge\ \frac{R}{4C_{S,T}}.                                \tag{2}
\]
Here \(\log(1+t)\ge t/2\) on \([0,1]\), and \(1-u>1/2\).

### All masks, grouped by \(S,T\)

For each group the new head subset \(U\) ranges over every subset of \(H'\), including empty and full. The corresponding old group ranges over all subsets of \(H\). Where an entire mask is empty its cost is zero.

**Nonempty \(T\); \(S\) not the full older prefix.** The empty-\(U\) cost is at most its old empty-head counterpart by monotone shrinking. For any nonempty \(U\), start from an optimizer for \(C_{S,T}\) with count product \(P\) and slack \(m>0\), so \(Pm=C_{S,T}\). Multiply every \(T\)-count by \(q=\lfloor1/(4\lambda)\rfloor\), with \(q\ge1/(8\lambda)\ge1\). This costs at most a quarter of the old \(T\)-allocation, and gains \(q^{|T|}\ge q\). Add one copy of each member of \(U\), costing less than \(R\).

* If \(m\ge R\) this fits. If \(m\ge2R\), use up to \(m-R\) further budget to repeat any one atom of \(U\), of cost \(z\le R\). Its count \(1+\lfloor(m-R)/z\rfloor\) is at least \(m/(2R)\). When \(R\le m<2R\), a single copy already suffices for that factor.
* If \(m<R\) and an older count was at least two, remove one such copy. This frees more than \(R\) and loses at most a factor of two in the product.
* Otherwise the older counts are all one. Write \(A=1-\sum_S x_i\). The omitted older atom costs more than \(R\), so \(A>2R\); the old \(T\)-allocation is at most \(A\). After shrinking, the slack before inserting \(U\) is at least \(3A/4>R\).

In each case the new capacity is at least \(qPm/(2R)\), and hence at least \(C_{S,T}/(16\lambda R)\). Since \(\log(1+t)\le t\), the total cost over nonempty \(U\) is at most \(16(2^k-1)\lambda R/C_{S,T}\). This is bounded by (2) for \(\lambda\le(64\,2^k)^{-1}\). The old empty-head and singleton coupons used here are distinct.

**Nonempty \(T\); \(S\) is the full older prefix.** All older counts are forced to one: once the older prefix is included it leaves \(R\), less than the cost of any older atom. A proper \(U\subsetneq H'\), even empty, leaves at least \(aR\) for later labels. Take the optimizer for \(b_{\rm old}(S\cup T)\) and multiply every \(T\)-count by \(q'=\lfloor a/(2\lambda)\rfloor\ge a/(4\lambda)\ge1\). Its new \(T\)-cost is at most \(aR/2\), since its old \(T\)-cost was at most \(R\). The capacity for each such \(U\) is at least \(q' b_{\rm old}(S\cup T)\). Consequently the sum over all proper \(U\), including empty, is at most
\[
 \frac{4\lambda(2^k-1)}{a\,b_{\rm old}(S\cup T)}
      \le \frac{1}{2b_{\rm old}(S\cup T)} \le L_{\rm old}(S\cup T).
\]
For full \(U=H'\), every older atom and every current atom is forced to one, because the remaining budget is \(vR\), less than any such atom's cost. The same holds for the old full head at outgoing budget \(uR\). All later costs and that budget change by exactly the same factor \(\lambda\); the capacities are equal. Thus the new full-head coupon is paid by the old full-head coupon, not by a singleton ledger. This remains valid when the old full head is a singleton.

**Empty \(T\); any \(S\).** Empty \(U\) has identical cost to the old empty-head mask. Start from an optimizer \(Pm=C_{S,\varnothing}\). For a nonempty \(U\), if \(m\ge R\), add \(U\) and use the same repetition witness as above to gain a factor at least \(m/(2R)\). If \(m<R\), at least one older count is repeated: the one-copy older subset has slack at least \(R\). Remove one older repeated copy at a product loss of at most two, freeing more than \(R\), and add \(U\). In either case \(b_{\rm new}(S\cup U)\ge C_{S,\varnothing}/(2R)\). The sum of its nonempty-\(U\) costs is at most \(2(2^k-1)R/C_{S,\varnothing}\), at most \(C_k\) times (2). These are exactly the terms in \(I_j\) after summing over \(S\). It is not necessary to spend any of the old nonempty-head costs in this group; they can be discarded in the upper bound.

Every mask belongs to one group. Summing proves (1), including all compulsory halves, without any factor depending on the rank of the old head, earlier heads or later heads.

## 2. Average conditional mass under the ideal law

Let \(\pi=e^{-F}\rho^d/Z_\star\). To bound its mean energy and its relative entropy, fix a prime-only interval \(0<\ell<U<1/2\) of positive \(\rho\)-mass \(p_0\) and require all \(d\) roots to be prime with \(u_i\in[\ell,U]\).

On this box, a mask is either a full prefix, empty, or has a first omitted prime at \(j\) and a nonempty tail. After dividing by the incoming budget at \(j\), its tail atom at offset \(i\ge1\) has cost \(z_i\le U^i\), and the sum of all tail costs is at most \(u_j\le U\) by telescoping. All selected earlier prefix counts are forced to one. For a selection of \(r\ge1\) tail atoms, take counts \(1+\lfloor1/(2rz_i)\rfloor\). The extra budget is at most \(1/2\); the total is strictly below one. Thus its cost is at most \((2r)^r\prod_i z_i\). Summing over tail subsets of size \(r\) costs at most
\[
 (2r)^r \!\!\sum_{i_1<\cdots<i_r}\! U^{i_1+\cdots+i_r}
   \le (2r)^r\, U^{r(r+1)/2}(1-U)^{-r}.
\]
Indeed the offsets \(i_m-m\) are weakly increasing and nonnegative; dropping their order gives the upper bound. The sum over \(r\) converges by the negative quadratic power of \(U\). Therefore \(F\le A d\) on the box for a finite \(A\), including \(d\log 2\). Taking \(C=A-\log p_0\) gives
\[
 Z_\star\ge e^{-Cd},\qquad
 \mathbb E_\pi F + D(\pi\Vert\rho^d)=-\log Z_\star\le Cd.          \tag{3}
\]
Both nonnegative terms are individually bounded. The identity is legitimate since \(F e^{-F}\) is bounded and \(Z_\star>0\).

Set \(p=\rho(u<\eta)\); it tends to zero as \(\eta\downarrow0\). For \(0<p<1\) and \(B_\eta=\sum_j\mathbf 1_{\{u_j<\eta\}}\), take \(t=\log(1/p)\). Nonnegativity of the relative entropy to the product law tilted by \(e^{tB_\eta}\) gives
\[
 t\,\mathbb E_\pi B_\eta
 \le D(\pi\Vert\rho^d)+\log\mathbb E_{\rho^d}e^{tB_\eta}
 \le d(C+\log2).
\]
If \(p=0\), the bad event instead has zero \(\pi\)-mass. Choose fixed \(\eta>0\) so the average bad probability is at most \(1/4\). By \(\sum_j I_j\le F\) and (3), choose fixed \(B>0\) so \(d^{-1}\sum_j\pi(I_j>B)\le C/B\le1/4\). Denote by \(G_j\) the event \(u_j\ge\eta,\ I_j\le B\). Then \(d^{-1}\sum_j\pi(G_j)\ge1/2\).

For a given site, condition on all other **normalized** roots \(\omega\). Let \(\nu\) be any probability law of replacement roots of rank \(k\), atom costs in normalized units at least \(a\), and \(v\le\lambda_0\eta\), with \(d\nu/d\rho\le D_0<\infty\). Write \(H(x)=e^{-F(\omega,x)}\), and use \(G_j(\omega)\) for the good fiber. By (1), for all good \(x\) and each such \(y\),
\[
 H(y)\ \ge\ e^{-C_kB}H(x)
      \ \Longrightarrow\
 H(y)\ \ge\ e^{-C_kB}\int_{G_j(\omega)} H(x)\,d\rho(x).
\]
The second inequality uses \(\rho(G_j(\omega))\le1\); it holds trivially on an empty good fiber. Integrate against \(\phi(\omega,y)\,d\nu(y)\) for any nonnegative measurable \(\phi\). Using \(d\nu\le D_0\,d\rho\) and dividing by \(\int H\,d\rho\) yields
\[
 \mathbb E_\pi[\phi(\omega,X_j)\mid\omega]
  \ \ge\ D_0^{-1}e^{-C_kB}\,\pi(G_j\mid\omega)
                           \int\phi(\omega,y)\,d\nu(y).            \tag{4}
\]
This is a lower bound in terms of the conditional good mass, not a uniform bound on that mass for each exterior configuration.

## 3. The rank-49 patch and its static deficit

Fix \(k=49\) and \(a=1/200\), hence fix \(\lambda_0\) from §1. Choose \(v_0>0\) with \(2v_0<\min(\lambda_0\eta,1/400)\), and put \(L_0=192.5\). Choose \(\delta>0\) with \(\delta<\min(1/768,L_0 v_0/4)\). For \(i=1,\dots,48\) take \(a_i\in(1,1+\delta)\) and \(w\in(2,2+\delta)\). There are two distinct labels at each coordinate, a light atom of cost \(a_i/L_0\) and a heavy atom of cost \((w+a_i)/L_0\). For \(J\subset[48]\) of size 12, let \(E_J\) contain the light labels at \(J\) and the heavy labels elsewhere. All \(m_*=\binom{48}{12}=69{,}668{,}534{,}468\) supports have the same cost
\[
                         t=(36w+\sum_i a_i)/L_0.
\]
Choose \(v\in[v_0,2v_0]\). For each \(J\), form the head consisting of the atoms in \(E_J\) and one largest dummy atom of cost \(1-v-t\). At the donor budget in local units, the *separate* donor is the union of all 96 light and heavy labels, once each, with no dummy; its cost is at most \((192+144\delta)/L_0<1\).

The head has outgoing fraction \(v\) and every atom is larger than \(a\). Indeed \(120/L_0<t<(120+84\delta)/L_0\), so the dummy lies between \(0.37\) and \(0.38\) and is smaller than the residual \(t+v\) immediately after it. Each heavy atom is below \(3.01/L_0\); at least twelve lights remain after every heavy atom. All but the last two light atoms are no larger than the sum of at least two remaining lights. For the penultimate light, its excess over the last light is at most \(\delta/L_0<v\). The last light exceeds \(v\). Thus these are strict first-crossing roots at rank 49; the small outgoing fraction does not force any atom to be small.

The clone capacity of each \(E_J\) at local budget one is the same exact \(b_*=2^{36}=68{,}719{,}476{,}736\). To see this, in units before division by \(L_0\) the nominal costs are twelve 1's and thirty-six 3's. Every count vector of nominal integer cost at most 192 has at most 192 total copies, so its perturbation increases its cost by at most \(384\delta<1/2\); any nominal cost at least 193 stays infeasible. Thus the feasible integer count vectors are exactly the nominal ones at budget 192. At fixed total count in a group of equal costs, the product is maximized by balancing the counts to differ by at most one: replacing \(p,q\) by \(p-1,q+1\) increases the product if \(p>q+1\). With \(36+j\) heavy counts for \(0\le j\le24\), their optimal product is \(2^j\), and the optimal light counts sum to \(84-3j\), using all residual unit budget. For the step from \(j\) to \(j+1\), let \(q=\lfloor(84-3(j+1))/12\rfloor\). The step changes three light counts from \(q+1\) to \(q\) in the balanced profile (the higher total differs by three, and both totals are multiples of three). Hence the ratio of full products is \(2(q/(q+1))^3\). It exceeds one for \(q\ge4\) and is less than one for \(q\le3\), so the maximum is at \(j=12\). Its product is \(2^{12}4^{12}=2^{36}\).

For a patch probability law \(\nu\), choose each \(a_i\) independently uniformly on a nondegenerate compact interval in \((1,1+\delta)\), with those intervals disjoint and in strictly increasing order. Take \(w\) uniformly on a nondegenerate compact interval in \((2,2+\delta)\), \(v\) uniformly on \([v_0,2v_0]\), and \(J\) uniformly among the \(m_*\) choices, independently. Keep the head in descending order. Conditional on \(w,J\), the map from \((a_1,\ldots,a_{48},v)\) to the ordered 48 non-dummy coordinates and \(v\) is affine with determinant of absolute value \(L_0^{-48}\): its permutation is fixed by \(J\) and the interval order. These are full-dimensional coordinates on the rank-49 chart, the dummy being fixed by the sum. The resulting Lebesgue densities are bounded by a finite constant independent of \(w,J\). The union of their supports is compact and interior, with the dummy strictly largest and every atom bounded away from zero. By the raw density in that chart, averaging gives \(d\nu/d\rho\le D_0<\infty\). No atom of \(\nu\) or lower density assumption at other ranks is needed.

For each site \(j\) and context \(\omega\), define \(\phi_j\) on the patch as the deficit
\[
 \log(1+1/b_*)-\log\!\bigl(1+\gamma(S_j\cup E_J)\bigr),
\]
where \(S_j\) is the full older prefix and \(E_J\) is the set of non-dummy head atoms. Define it to be zero off the patch. This is a function of the actual head and the exterior: the mask is the full older prefix and all head atoms except the largest, so no recovery of latent data from the head is required. The patch may be taken to be the compact support of \(\nu\). The older counts are forced to one and leave incoming budget \(R_j\), hence the capacity of this mask is exactly \(b_*\) in absolute units also. The same prefix followed by the 96-label donor fits under the global budget. Donor atoms are below the cost of any older atom and above that of any later atom. For fixed \(a_i,w,v\) and exterior normalized roots, all \(J\) give the identical cost \(t\), dummy, and outgoing scale \(R_jv\). The exterior absolute atoms are then the same as well. Therefore the common donor budget gives \(\sum_J\gamma(S_j\cup E_J)\le1\). Using the individual bound \(\gamma\le1/b_*\), the mean value formula for the logarithm yields
\[
 \int \phi_j(\omega,y)\,d\nu(y)\ \ge\
 \frac{1/b_*-1/m_*}{1+1/b_*}\ =:\ \Delta_0>0.                    \tag{5}
\]
Indeed the displayed lower bound holds already for the average over \(J\) at each fixed set of latent costs and \(v\). This is the only place simultaneous feasibility is used.

## 4. Finite-volume ratio

For each path the masks defining the nonzero deficits \(\phi_j\) are distinct: their latest site is \(j\), and they omit the dummy in that head. No mask is a compulsory full prefix. All other deficits are nonnegative, so \(F-F_\gamma\ge\sum_j\phi_j\). Averaging (4) with (5) over the outside roots and summing over sites gives
\[
 \mathbb E_\pi(F-F_\gamma)
 \ \ge\ D_0^{-1}e^{-C_kB}\Delta_0\sum_j\pi(G_j)
 \ \ge\ \tfrac12 D_0^{-1}e^{-C_kB}\Delta_0\,d .
\]
Jensen's inequality now gives \(Z_\gamma/Z_\star=\mathbb E_\pi e^{F-F_\gamma}\ge e^{\varepsilon d}\) for \(\varepsilon=\tfrac12 D_0^{-1}e^{-C_kB}\Delta_0>0\). Normalizing \(\mu\) divided both partition functions by \(M^d\); keeping the full-prefix costs multiplied both by \(2^{-d}\). Neither convention changes the ratio. A per-step pressure limit is not needed: any such limits, or the lower limit of the per-step logarithmic ratio, inherit the gap. The comparison says nothing about adaptive offers that need not share the stated donor budget.

The canonical constants can be held uniform with \(c\) in any
compact subinterval of \([0,1)\). The clipped prime probability
has a common lower bound, since \(M(c)\) is bounded above there.
The small-\(u\) tail is uniformly small by comparison with
\(M(c')\) for a fixed larger \(c'<1\). This makes \(C,B,\eta\),
the patch and its raw density comparison uniform. Consequently
strict separation of the normalized critical points follows by
continuity of \(\log P^\star_\infty(c)\) (it is a pointwise limit
of finite convex log partition functions and finite on this
open interval). The patch donor need not itself carry its common
dummy or its later suffix. If those are required physical factors
of the competing donor rather than just common contextual information
to an offer, this comparison is not justified.
