from fractions import Fraction as F
from itertools import product

def canonical(heads):
    for atoms, u in heads:
        assert atoms == sorted(atoms, reverse=True)
        assert sum(atoms)+u==1
        left=F(1)
        for x in atoms[:-1]:
            left-=x
            assert x<=left
        left-=atoms[-1]
        assert left==u<atoms[-1]

def absolute(heads):
    out=[];R=F(1)
    for atoms,u in heads:
        out.extend(R*x for x in atoms)
        R*=u
    return out,R

def ties(x):
    return [(a,sum(s*v for s,v in zip(a,x)))
            for a in product((-1,0,1), repeat=len(x))
            if any(a) and sum(s*v for s,v in zip(a,x))==0]

def angular_example():
    v=F(1,32)
    w,w2=F(1,8),F(1,128)
    q=F(3,5)
    d=F(1,4)*v*w2*q
    pair=([ (F(3,4)+d)/2, (F(3,4)-d)/2 ],F(1,4))
    def word(x):
        return [pair,([1-v],v),([1-x],x),([q],1-q)]
    original,replacement=word(w),word(w2)
    canonical(original);canonical(replacement)
    a,ra=absolute(original);b,rb=absolute(replacement)
    assert not ties(a)
    assert b[0]-b[1]-b[-1]==0
    assert all(len(h)==1 or len(h)==2 for h,_ in original)
    print("exact angle counterexample: original has zero signed ties;",
          "replacement adds pair difference − outside prime =",b[0]-b[1]-b[-1])
    print("unchanged prefix gap:",d,"pre/post window residual ratio:",ra/rb)

def proxy_example():
    base_rank=20
    standardized=10
    def proxy(rank):
        return max(standardized,rank)
    bound=15
    assert proxy(base_rank)>bound>=proxy(standardized)
    print("exact proxy example: previously bad later gate becomes good",
          "after earlier proxy falls",proxy(base_rank),"→",proxy(standardized))

def output_example():
    K=40
    a,b=F(1,16),F(1,8)
    assert 3*a<1 and 3*b<1
    assert b**K/a**K==2**K
    print("two contracting local residual alternatives create output spread 2^"+str(K),
          "in "+str(K)+" independent choices")

if __name__=="__main__":
    angular_example()
    proxy_example()
    output_example()
