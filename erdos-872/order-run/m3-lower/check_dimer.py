"""Finite checks for optional dimers. Integer atoms are pairwise coprime labels,
not asserted prime; modeled attacks use whole atoms. No asymptotic inference.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import gcd, log, floor, prod

K=Q(13,8); T=Q(6,5); C=Q(1,10)

def fixed_menu_ceiling():
    m, scale = 256, 10**5
    end = next(j for j in range(m,2*m) if 5*j**3 >= 6*m**3)
    score = 0
    for j in range(end):
        n, d = j**3, m**3
        a, b = 16*d-5*n, 16*(2*d+n)
        lo, hi = 0, scale+1
        while lo+1 < hi:
            k = (lo+hi)//2
            if k**3*b*(d+n) <= scale**3*a*d:
                lo = k
            else:
                hi = k
        score += -(-(a*(lo+1))//b)
    upper = Q(3*score,m*scale)
    assert end == 273 and upper == Q(23800161,25600000)
    assert upper + Q(1,80000) < 1
    return upper

def subsets(xs, nonempty=False):
    for j in range(int(nonempty),len(xs)+1): yield from combinations(xs,j)

def recurrence():
    checked=0
    for steps in product(('O','D'), repeat=5):
        # Q coefficients reconstructed independently from P at every stage.
        s=[Q(1)]; W=Q(1,2); P=[Q(1,2)]; debt=Q(1); u=Q(1,2)
        for step in steps:
            old_n=len(s); oldP=P[:]; oldW=W; oldE=debt; oldS=sum(s)
            if step=='O':
                t=Q(6,5) if checked%2 else Q(1,3)
                high=debt/(W*t); v=Q(1,2)-K*t/(4*(1+t*u)); s.append(high)
                W*=v; debt+=oldW*high; u=v*(1+t*u)/(1+t)
                P=[x/2 for x in P]+[oldW/2]
                assert W==oldW/2-K*oldE/(4*sum(s))
            else:
                t=Q(1,500); r=1+u*t/3; B=debt/(W*t); H=r*B
                s.extend([B,H]); W*=C; debt=2*debt+oldW*(2*B+H)
                u=C*(t*u+1+r)/(2*t+2+r)
                P=[x/2 for x in P]+[oldW/2,oldW/2]
                assert max(B,H)*2<sum(s) and min(B,H)>Q(49,100)*sum(s)
                assert oldW/8-5*K*oldE/(4*sum(s))>=W
            n=len(s); q=[2**(n-i)*p for i,p in enumerate(P)]
            assert debt==sum(a*b for a,b in zip(q,s)) and u==sum(s)*W/debt
            assert Q(1,176)<=u<=Q(1,2)
            assert all(P[i]==oldP[i]/2 for i in range(old_n))
            # Explicit lower projection subsets, not just scalar formula.
            if old_n<=9:
                cost=sum(oldP[min(J)]*s[min(J)]/2 for J in subsets(tuple(range(old_n)),True))
                assert cost==oldE/4
            checked+=1
    return checked


def matching_audit():
    # Two adjacent bins (0,1), (2,3); each edge is a distinct full dimer class.
    # Weighted main mass, inherited high-only removal, and edge-ban/delete replies.
    edges=((0,2),(0,3),(1,2),(1,3)); pairs=((0,1),(2,3)); cases=0
    for weights in product((1,2,4),repeat=4):
      M=sum(weights); old=[sum(w for e,w in zip(edges,weights) if i in e) for i in range(4)]
      E=M-sum(min(old[i],old[j]) for i,j in pairs)
      for removed in range(1<<4):
        ww=[0 if removed>>j&1 else w for j,w in enumerate(weights)]
        L=M-sum(ww); w=[sum(a for e,a in zip(edges,ww) if i in e) for i in range(4)]
        for initial_bans in range(4):
          EB=sum(Q(min(w[i],w[j]),3) for q,(i,j) in enumerate(pairs) if initial_bans>>q&1)
          @lru_cache(None)
          def play(V,B,opened):
            if not V:
                return sum(a for e,a in zip(edges,ww) if all(opened>>i&1 for i in e))
            opts=[]; taken=set()
            for q,(i,j) in enumerate(pairs):
                if V>>i&1 and V>>j&1 and not B>>q&1:
                    a,b=sorted((w[i],w[j]),reverse=True)
                    opts.append((Q(a,2)+Q(b,4),(1<<i)|(1<<j)));taken.update((i,j))
            opts.extend((Q(w[i],2),1<<i) for i in range(4) if V>>i&1 and i not in taken)
            _,A=max(opts); V2=V&~A; O=opened|A
            replies=[play(V2,B,O)]
            replies.extend(play(V2&~(1<<i),B,O) for i in range(4) if V2>>i&1)
            replies.extend(play(V2,B|(1<<q),O) for q,(i,j) in enumerate(pairs)
                           if V2>>i&1 and V2>>j&1 and not B>>q&1)
            return min(replies)
          actual=play(15,initial_bans,0)
          # Matching potential charges edge bans one-quarter min; one-third here is conservative.
          bound=Q(M,4)-Q(L,2)-Q(E,4)-EB
          assert actual>=bound,(weights,removed,initial_bans,actual,bound)
          cases+=1
    return cases


class AtomBoard:
    """Exact integer divisibility on a coprime-atom model, with nested two-dimer
    and mixed ordinary branches. No claim of unrestricted prime-board minimax.
    All physical P moves use capacity checked integer products; S passes here.
    Guarded missing-high divisors are tested exhaustively up to pivot-group compression.
    """
    def __init__(self, attack=False):
        self.attack=attack;self.bans=[];self.attacked=False
        specs={'L':(40,4),'B1':(900,32),'C1':(920,2),'B2':(18000,2),'C2':(18200,2),
               'P':(300,2),'B3':(5800,8),'C3':(5920,2),'O':(26000,2)}
        self.bits={k:v[0] for k,v in specs.items()}; self.bins={}; self.values={}; self.of={}; used=6
        for name,(bits,N) in specs.items():
            group=[]; z=(1<<bits)+1
            for i in range(N):
                while gcd(z,used)!=1: z+=1
                a=(name,i); group.append(a);self.of[a]=name;self.values[a]=z;used*=z;z+=1
            self.bins[name]=tuple(group)
        self.k=5;self.n=1<<38061;self.reserve=self.k*log(6)
        # Both sorted patterns have total logarithmic exponent 38060.
        paths=[(('L','B1','C1','B2','C2'),(1,2,2)),(('L','P','B3','C3','O'),(1,1,2,1))]
        self.targets={}
        for names,stages in paths:
            for a in product(*(self.bins[name] for name in names)):
                assert self.n//2<prod(self.values[p] for p in a)<=self.n
                self.targets[a]=stages
        self.past=[];self.stats=Counter()

    def tag(self,s,c):
        if s==0:return self.k,self.k
        if s==self.k:return 0,0
        h=self.k-s;return h-1+c,h-c

    def divides(self,a,b): # exact because atoms pairwise coprime and coprime to 6
        A,e,f=a;B,g,h=b
        return A<=B and e<=g and f<=h

    def claim(self,fixed,pivots,s,c,guards,kind):
        raw=frozenset(fixed+pivots); e,f=self.tag(s,c); proposal=(raw,e,f)
        nval=prod(self.values[a] for a in raw)*2**e*3**f
        assert nval<=self.n,(kind,'capacity')
        # All guarded attacks: choose subsets of fixed atoms, and either no pivot
        # or the entire pivot list. Subsets of the latter are automatically covered.
        assert not any(b<=raw for b in self.bans),('ban not respected',kind,raw,self.bans)
        for u in subsets(tuple(fixed)):
            for pv in ((),tuple(pivots)) if pivots else ((),):
                A=frozenset(u+pv)
                if not any(base<=A and not child<=A for base,child in guards):continue
                attack=(A,e,f)
                assert any(self.divides(attack,old) for old in self.past),('unguarded',kind,A,s,e,f,guards)
                self.stats['guarded_divisors']+=1
        old_div=[old for old in self.past if self.divides(old,proposal)]
        assert not any(old!=proposal for old in old_div),('older divisor',kind,raw,old_div[:1])
        if any(self.divides(proposal,old) for old in self.past):self.stats['virtual']+=1
        else:self.past.append(proposal);self.stats['physical']+=1
        self.stats[kind]+=1

    def logx(self,alpha):return log(self.n)-sum(log(self.values[p]) for p in alpha)

    def guards(self,alpha,entries,high=(),oldguards=(),finer=False):
        """entries are (lower prefix tuple, target stage tuple) with fixed highs."""
        groups=defaultdict(set)
        for low,_ in entries:
            for sub in subsets(low,True):
                groups[(sub[1:],self.of[sub[0]])].add(sub[0])
        # Smaller support first models the critical same-node comparable cells.
        for (other,binname),valid in sorted(groups.items(),key=lambda z:(len(z[0][0]),z[0])):
            binps=self.bins[binname];N=len(binps);a=log(self.values[binps[-1]])
            fixed=alpha+high+other
            W=floor((log(self.n)-sum(log(self.values[p]) for p in fixed)-self.reserve)/a)
            D=floor(self.logx(alpha)/(1.61*a))+1
            if finer:
                assert D>=2 and W>=((D+1)//2) and W<2*(D//2),(W,D,binname)
                starts=sorted({j*D+i for j in range((N+D-1)//D) for i in (0,D//2) if j*D+i<N})
            else:
                assert D<=W<2*D,(W,D,binname)
                starts=list(range(0,N,D))
            self.stats['overlap_hits']+=sum(1 for a in valid if sum(start<=binps.index(a)<start+W for start in starts)>1)
            for j,start in enumerate(starts):
                pivots=tuple(p for p in binps[start:start+W] if p in valid and
                             not any(b<=frozenset(fixed+(p,)) for b in self.bans))
                if not pivots:continue
                self.claim(fixed,pivots,len(fixed)+1,j%2,oldguards,'fine_guard' if finer else 'shared_guard')
                if len(pivots)>1:self.stats['fat']+=1

    def node(self,alpha,entries,guards):
        h=self.k-len(alpha)
        assert all(len(low)==h for low,_ in entries)
        entries=[(low,st) for low,st in entries if not any(b<=frozenset(alpha+low) for b in self.bans)]
        if not entries:return
        if not h:
            # leaf opener is exact target
            self.claim(alpha,(),self.k,0,guards,'exact');return
        self.stats['nodes']+=1
        # Node opener is already made by its parent (root special).
        ordinary=[];macro=[]
        for low,st in entries:
            assert sum(st)==h
            d=st[-1]; (macro if d==2 else ordinary).append((low,st))
        if ordinary and macro:self.stats['mixed_nodes']+=1
        self.guards(alpha,[(low[:-st[-1]],st[:-1]) for low,st in entries],oldguards=guards)
        M=defaultdict(list); children=defaultdict(list)
        for low,st in macro:
            hs=low[-2:];assert self.of[hs[0]]!=self.of[hs[1]]
            assert all(log(self.values[p])/self.logx(alpha)<.5 for p in hs)
            for p in hs:M[p].append((low[:-2],st[:-1]))
            children[hs].append((low[:-2],st[:-1]))
        for low,st in ordinary:
            children[(low[-1],)].append((low[:-1],st[:-1]))
        if macro:
            self.stats['macro_nodes']+=1
            # Open only fixed adjacent pairs, then all their singleton guards.
            seen=set()
            for p in sorted(M):
                if p in seen:continue
                q=self.bins[self.of[p]][p[1]^1]
                ps=(p,q) if q in M else (p,)
                seen.update(ps)
                self.claim(alpha,ps,len(alpha)+1,0,guards,'pair_open' if len(ps)==2 else 'single_open')
                for a in ps:
                    if len(ps)==2:self.claim(alpha,(a,),len(alpha)+1,0,guards,'virtual_single')
                    # Synthetic actual S attack after the VIRTUAL singleton opening,
                    # at a strict descendant dimer. It contains the full opened suffix,
                    # one high label, one lower atom and no tag. High-only attack
                    # would divide the physical pair witness and is therefore illegal.
                    if self.attack and not self.attacked and alpha and len(ps)==2:
                        high_only=(frozenset(alpha+(a,)),0,0)
                        assert any(self.divides(high_only,past) for past in self.past)
                        low=M[a][0][0][0]; e=frozenset(alpha+(a,low)); y=(e,0,0)
                        assert not any(self.divides(y,past) or self.divides(past,y) for past in self.past),('active reply unexpectedly illegal',y)
                        self.past.append(y);self.bans.append(e);self.attacked=True
                        self.stats['active_attacks']+=1;self.stats['high_only_blocked']+=1
                    self.guards(alpha,M[a],high=(a,),oldguards=guards+((frozenset(alpha),frozenset((a,))),),finer=True)
        # Common final pool (passes in this model): all child classes open and descend.
        for highs,sub in sorted(children.items()):
            sub=[(low,st) for low,st in sub if not any(b<=frozenset(alpha+highs+low) for b in self.bans)]
            if not sub:continue
            ag=guards+((frozenset(alpha),frozenset(highs)),)
            new=alpha+highs
            if len(new)==self.k:self.node(new,sub,ag);continue
            self.claim(new,(),len(new),0,ag,'child_open')
            self.node(new,sub,ag)

    def run(self):
        self.claim((),(),0,0,(),'root')
        self.node((),list(self.targets.items()),())
        survivors=sum(not any(b<=frozenset(t) for b in self.bans) for t in self.targets)
        assert self.stats['exact']==survivors
        assert self.stats['overlap_hits'] and self.stats['virtual']
        if self.attack:assert self.attacked
        assert self.stats['mixed_nodes'] and self.stats['macro_nodes']>1 and self.stats['pair_open']
        return len(self.targets),dict(sorted(self.stats.items()))

if __name__=='__main__':
    print('fixed ordinary+dimer menu at b=1/3 ≤', fixed_menu_ceiling(), '+ 1/80000 < 1')
    print('mixed recurrence/subset identities:',recurrence())
    print('adversarial matching intersection cases:',matching_audit())
    print('modeled integer mixed/nested dimer arithmetic:',AtomBoard().run())
    print('modeled active attack after virtual pair at nested dimer:',AtomBoard(True).run())
