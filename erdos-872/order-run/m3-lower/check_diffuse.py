"""Reproducible finite checks for diffuse all-A/row-domain and tagged gcd lemmas.
Asymptotic probability guarantees are proved in diffuse-note.md, not inferred
from finite samples. Arithmetic cases below use actual small integer products.
"""
from itertools import combinations, product
from math import gcd, prod
from random import Random
from collections import Counter


def random_matching(n,rng):
    a=list(range(n));rng.shuffle(a);return tuple((a[i],a[i+1]) for i in range(0,n,2))


def mask(xs):
    return sum(1<<x for x in xs)


def pairmasks(P):return tuple((1<<i)|(1<<j) for i,j in P)


def internal(P,A):return sum(p&A==p for p in P)


def thin_exact():
    """All-A test, not just fixed sampled A; every row protected outcome is covered."""
    rng=Random(872);m=12;R=100
    rows=[pairmasks(random_matching(m,rng)) for _ in range(R)]
    worst=0;tested=0
    for A in range(1<<m):
        if A.bit_count()<m//2:continue
        bad=sum(internal(P,A)==0 for P in rows)
        worst=max(worst,bad);tested+=1
    # Check ALL actual transversal outcomes of selected rows against all other
    # rows' internal-pair lower bound; arbitrary orientations of g cannot beat it.
    events=0
    for f in range(8):
        for bits in range(1<<(m//2)):
            A=0
            for j,p in enumerate(rows[f]):
                low=p&-p;A|=low if bits>>j&1 else p^low
            for g,P in enumerate(rows):
                if f==g:continue
                minimum=internal(P,A)
                # An adversarial orientation chooses outside A whenever possible.
                B=0
                for p in P:
                    q=p&~A;u=(q&-q) if q else (p&-p);B|=u
                assert (A&B).bit_count()==minimum
                events+=1
    return tested,worst,events


def domain_prespoil_exact():
    """Tiny pack domain: enumerate every A,W and adaptive B; test disrupted
    matchings and arbitrary hostile orientations with row-specific domains.
    The tiny constants need not satisfy the large-m asymptotic theorem.
    """
    rng=Random(42);m=6
    # Linear 2-packs; omit one to obtain even M=14.
    H=tuple(combinations(range(m),2))[:-1];M=len(H)
    packmask=[mask(h) for h in H]
    dom=[mask(i for i,h in enumerate(packmask) if h&W==h) for W in range(1<<m)]
    R=18;rows=[pairmasks(random_matching(M,rng)) for _ in range(R)]
    tests=[W for W in range(1<<m) if W.bit_count()>=4]
    # All A,W with large-enough label domain rich on every large subset of W.
    rich=0;worst=0;checks=0
    for A in range(1<<M):
      if A.bit_count()<4:continue
      for W in tests:
        Bs=[B for B in tests if B&W==B]
        if min((A&dom[B]).bit_count() for B in Bs)<3:continue
        rich+=1
        bad=sum(any(internal(P,A&dom[B])<1 for B in Bs) for P in rows)
        worst=max(worst,bad)
    # Independent domains and one disrupted slot per row. Orient first row
    # arbitrarily, then choose pair-dependent B to minimize g's intersection;
    # every internal pair survives except one (or fewer) disrupted pair.
    for f,g in combinations(range(R),2):
      Wf=mask(rng.sample(range(m),5));Wg=mask(rng.sample(range(m),5))
      Uf=1<<rng.randrange(M);Ug=1<<rng.randrange(M)
      Af=0
      for p in rows[f]:
        if p&dom[Wf]==p and not p&Uf:Af|=p&-p
      for B in tests:
        if B&(Wf&Wg)!=B:continue
        C=Af&dom[B];Ag=0
        for p in rows[g]:
          if p&dom[Wg]!=p or p&Ug:continue
          q=p&~C;Ag|=(q&-q) if q else (p&-p)
        assert (Af&Ag&dom[B]).bit_count()>=internal(rows[g],C)-1
        checks+=1
    return rich,worst,checks


def divisors_from_factors(fs):
    vals=[1]
    for p,e in fs:
        vals=[v*p**j for v in vals for j in range(e+1)]
    return vals


def arithmetic():
    n=10**9;s=5;ell=2;F=(101,103);G=(107,109);rows=F+G
    ps=(7,11,13,17,19,23);H=tuple(combinations(ps,2));a,b,t,c,d=4,3,3,2,0
    hist=[];stats=Counter()
    def D(z):return any(y%z==0 for y in hist)
    def U(z):return any(z%y==0 for y in hist)
    def legal(z):return 2<=z<=n and not D(z) and not U(z)
    def play(z):
        assert legal(z),(z,hist[-4:]);hist.append(z)
    def base(h):return ell**b*s*prod(h)
    def thin(r,p):return ell**t*s*r*p
    def row(r,h):return ell**c*s*r*prod(h)
    def joint(f,g,h):return ell**d*s*f*g*prod(h)
    def gcd_audit(cands,name):
        for x,y in combinations(cands,2):
            assert D(gcd(x,y)),(name,x,y,gcd(x,y));stats[name]+=1
    for z in tuple(ell**a*s*r for r in rows)+tuple(ell**a*s*p for p in ps):play(z)
    # Base clean and linear. One actual S bare divisor spoils a pack before
    # base acquisition; all other base guards are then acquired tagged.
    gcd_audit([base(h) for h in H],'base_gcds')
    badH=H[0];play(s*prod(badH));assert U(base(badH)) and not D(base(badH))
    H0=[h for h in H if h!=badH]
    for h in H0:play(base(h))
    # Thin prespoil has one label. A second actual exact tagged thin move
    # counts in D even if the opponent played it; lower-tag supersets survive.
    gcd_audit([thin(r,p) for r in rows for p in ps],'thin_gcds')
    dead=(F[0],ps[0]);play(s*prod(dead));assert U(thin(*dead)) and not D(thin(*dead))
    for r,p in product(rows,ps):
        if (r,p)!=dead:play(thin(r,p))
    W={r:{p for p in ps if D(thin(r,p))} for r in rows}
    assert ps[0] not in W[F[0]] and len(W[F[1]])==len(ps)
    # Prior active row attack with >=2 pivots can hit exactly one linear pack.
    eligible=[(r,h) for r in rows for h in H0 if set(h)<=W[r]]
    candidates=[row(r,h) for r,h in eligible]
    gcd_audit(candidates,'row_gcds')
    r,h=eligible[0];attack=s*r*prod(h);play(attack)
    assert sum(z%attack==0 for z in candidates)==1
    spoiled=(r,h)
    # Also record a genuine future joint prehit: both row coatoms will still
    # be acquired, but this joint slot stays dead.
    f,g=F[1],G[1];hh=H0[-1];badjoint=joint(f,g,hh);play(badjoint)
    for r,h in eligible:
        if (r,h)!=spoiled:play(row(r,h))
    assert D(row(f,hh)) and D(row(g,hh)) and U(badjoint)
    f,g=F[1],G[0]  # different pair: no joint prehit has protected sfg
    # Enumerate every proper modeled divisor of row candidates at the
    # acquisition-entry gcd stage conceptually via pairwise gcd test above.
    # Now every joint divisor omitting at least one row is in D.
    common=[h for h in H0 if D(row(f,h)) and D(row(g,h))]
    for h in common:
        for z in divisors_from_factors([(s,1),(f,1),(g,1),*( (p,1) for p in h)]):
            if z%f or z%g:assert D(z);stats['joint_missing_row_divisors']+=1
    assert legal(s*f*g)
    assert sum(joint(f,g,h)%(s*f*g)==0 for h in common)>1
    # The missing sfg guard really is needed. Protect it tagged, choose a
    # disjoint common matching avoiding the prehit, then joint gcds lie in D.
    play(ell*s*f*g)
    live=[h for h in common if not U(joint(f,g,h))]
    match=[];used=set()
    for h in live:
        if not used.intersection(h):match.append(h);used.update(h)
    assert len(match)>=2
    gcd_audit([joint(f,g,h) for h in match],'joint_matching_gcds')
    for h in match:play(joint(f,g,h))
    # Actual D∩U equality check on many divisors/multiples of played moves.
    for z in range(2,10000):
        if D(z) and U(z):assert z in hist
    return len(hist),len(common),len(match),dict(stats)


def wrong_order():
    # With thin matrix before base protection, S can spend every reply on
    # a fresh bare pack and kill the whole base; actual arithmetic witness.
    n=10**8;s=5;ell=2;rows=(101,103,107);ps=(7,11,13,17)
    H=list(combinations(ps,2));hist=[]
    def legal(z):return 2<=z<=n and all(z%y and y%z for y in hist)
    for z in [ell**4*s*r for r in rows]+[ell**4*s*p for p in ps]:
        assert legal(z);hist.append(z)
    slots=list(product(rows,ps))
    for (r,p),h in zip(slots,H):
        for z in (ell**3*s*r*p,s*prod(h)):
            assert legal(z);hist.append(z)
    assert all(any((ell**3*s*prod(h))%y==0 for y in hist) for h in H)
    return len(H)


def structured_audit():
    # Pairwise diffuse intersections alone cannot certify correlated triangles.
    # Assets are all bit assignments to 3 pools of 3 labels each. Row parity
    # events on any two distinct edges are independent, but triangle signs
    # chosen inconsistent force the triple intersection empty.
    pools=((0,1,2),(3,4,5),(6,7,8));M=1<<9
    A={}
    for i,j in ((0,1),(0,2),(1,2)):
        sign=int((i,j)==(1,2))
        for x,y in product(pools[i],pools[j]):
            A[(x,y)]={h for h in range(M) if ((h>>x)^(h>>y))&1==sign}
    assert all(len(x)==M//2 for x in A.values())
    assert all(len(x&y)==M//4 for x,y in combinations(A.values(),2))
    for f,g,h in product(*pools):assert not (A[f,g]&A[f,h]&A[g,h])
    # Check exact row-context counts in the layered slice union argument.
    cases=0;rng=Random(5)
    for d in range(2,7):
        R=[rng.randrange(3,9) for _ in range(d)]
        w=[rng.randrange(1,100) for _ in range(d)]
        types=sorted((frozenset(J) for z in range(1,d+1) for J in combinations(range(d),z)),key=lambda J:sum(w[i] for i in J))
        for z,J in enumerate(types):
            N=prod(R[i] for i in J)
            assert all(not J<=I for I in types[:z])
            C=sum(prod(R[i] for i in I&J) for I in types[:z])
            assert C<=z*N//min(R[i] for i in J)
            cases+=1
    return len(A),3**3,cases


def discrepancy_check():
    # Exact potential factors for exp(lambda)=2, cosh=5/4.
    from fractions import Fraction as Q
    rng=Random(17);checks=0
    for _ in range(30):
        n=12;tests=[set(rng.sample(range(n),rng.randrange(2,n+1))) for j in range(20)]
        weights=[Q(5,4)**len(A) for A in tests];live=set(range(n))
        def hit(x):return sum(w for A,w in zip(tests,weights) if x in A)
        while live:
            before=sum(weights);p=max(live,key=hit);live.remove(p)
            weights=[w*Q(2,5) if p in A else w for A,w in zip(tests,weights)]
            if not live:break
            # S maximizes its increase (strongest single reply for potential).
            q=max(live,key=hit);live.remove(q)
            weights=[w*Q(8,5) if q in A else w for A,w in zip(tests,weights)]
            assert sum(weights)<=before;checks+=1
    return checks


if __name__=='__main__':
    print('thin exhaustive all-A (sets,max zero-internal rows,orientations):',thin_exact())
    print('pack-domain exhaustive rich pairs (count,max bad rows,adaptive prespoil checks):',domain_prespoil_exact())
    print('tagged arithmetic gcd realization:',arithmetic())
    print('thin-before-base hostile mirror, all base slots killed:',wrong_order())
    print('structured parity obstruction and slice-context counts:',structured_audit())
    print('exact discrepancy potential move pairs:',discrepancy_check())
