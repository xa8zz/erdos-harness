from fractions import Fraction as F
from itertools import product
from check_stock_minimax import bellman,dot,menu
from stock_polytope import books,fractional_reply


def test(C,w,x,target):
    p=books(C,w);v=min(dot(q,x) for q in p)
    assert v==target,(v,target)
    deficits={};rp=0
    for a in range(45):
        y=tuple(F(4)+F((a+3)**(j+1)%47,7) for j in range(len(w)))
        i=a%len(w);cs,mu=fractional_reply(C,w,p,y,i)
        q=tuple(sum(t*c[j] for t,c in zip(mu,cs)) for j in range(len(w)))
        z=tuple(v-r-int(k==i) for k,(v,r) in enumerate(zip(y,q)))
        assert min(mu)>=0 and sum(mu)==1 and min(z)>=0
        assert dot(w,q)+min(dot(r,z) for r in p)>=min(dot(r,y) for r in p)
        for t,c in zip(mu,cs):deficits[c]=deficits.get(c,0)+t
        k=max(deficits,key=deficits.__getitem__);deficits[k]-=1
        assert sum(deficits.values())==0 and min(deficits.values())>=-1 and max(deficits.values())<=len(cs)-1
        rp+=1
    N=(13,)*len(w);S=bellman(C,w,N)
    assert all(z<=min(dot(q,y) for q in p) for y,z in S.items())
    print(w,x,":",v,"from",len(p),"rational price vertices;",len(S),"finite upper checks;",rp,"joint fractional replies")


if __name__=="__main__":
    test(menu([(1,1,0),(1,0,1),(0,1,1)]),(4,1,1),(1,2,2),F(75,16))
    test(menu([(1,1,0),(1,0,1),(0,1,1)]),(2,1,1),(1,1,1),F(39,16))
    test([c for c in product(range(4),range(3),range(2)) if dot((4,5,7),c)<=12],
         (3,7,5),(9,9,14),F(1225,12))
    test(menu([(2,0,0),(0,2,0),(1,1,0),(1,0,1),(0,1,1)]),
         (6,4,5),(4,4,5),F(169,4))
