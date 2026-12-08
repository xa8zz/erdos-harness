from functools import cache
from itertools import combinations,product
from math import comb,prod
from random import Random


def finite(m,n,anymove):
    costs=[13]*m+[21]*n
    vs=[s for s in range(1,1<<(m+n)) if sum(a for i,a in enumerate(costs) if s>>i&1)<51]
    targets=sum(1<<i for i,x in enumerate(vs) if x.bit_count()==2 and (x&((1<<m)-1)).bit_count()==1)
    dn=[sum(1<<j for j,y in enumerate(vs) if x&y==y) for x in vs]
    up=[sum(1<<j for j,y in enumerate(vs) if x&y==x) for x in vs]
    @cache
    def walk(a):
        if not a&targets:return (0,0)
        p=-1;s=1<<30
        for i in range(len(vs)):
            b=1<<i
            if not a&b:continue
            if anymove or not a&up[i]&~b:
                p=max(p,(a&dn[i]&targets).bit_count()+walk(a&~dn[i])[1])
            if anymove or not a&dn[i]&~b:
                s=min(s,walk(a&~up[i])[0])
        return p,s
    v=walk((1<<len(vs))-1)
    return v,walk.cache_info().currsize


def cylinder2(z):
    a=len(z)
    return max(sum(max(0,sum(z[i][j] for i in range(a) if X>>i&1)) for j in range(a)) for X in range(1<<a))


def cylinder3(z):
    a=len(z);b=len(z[0][0]);s=n=0
    for X in range(1<<(a*b)):
        for Y in range(1<<(a*b)):
            s=0
            for i in range(a):
                for j in range(a):
                    t=(X>>(i*b)) & (Y>>(j*b))
                    s+=max(0,sum(z[i][j][k] for k in range(b) if t>>k&1))
            n=max(n,s)
    return n


def nested_peel(tests=12):
    rng=Random(403);a=3;b=c=2;nested=0
    for _ in range(tests):
        e=[[int(i!=j)for j in range(a)]for i in range(a)]
        d=[[0]*a for _ in range(a)]
        f=[[[0]*b for _ in range(a)]for _ in range(a)]
        g=[[[0]*c for _ in range(a)]for _ in range(a)]
        for i,j in combinations(range(a),2):
            d[i][j]=d[j][i]=rng.randrange(2)
            for k in range(b):f[i][j][k]=f[j][i][k]=rng.randint(0,d[i][j])
            for l in range(c):g[i][j][l]=g[j][i][l]=rng.randint(0,d[i][j])
        e0=cylinder2([[e[i][j]-2*d[i][j] for j in range(a)]for i in range(a)])
        e1=cylinder3([[[d[i][j]-2*f[i][j][k] for k in range(b)]for j in range(a)]for i in range(a)])
        e2=cylinder3([[[d[i][j]-2*g[i][j][l] for l in range(c)]for j in range(a)]for i in range(a)])
        cases=[rng.randrange(1<<(a*b*c)) for _ in range(60)]
        cases+=[(1<<(a*b*c))-1,0]
        for H in cases:
            Hf=lambda i,k,l:H>>(i*b*c+k*c+l)&1
            base=mid=fg=df=final=0
            for i,j,k,l in product(range(a),range(a),range(b),range(c)):
                t=Hf(i,k,l)*Hf(j,k,l)
                base+=t;mid+=t*e[i][j];fg+=t*d[i][j];df+=t*d[i][j]*g[i][j][l]
                final+=t*d[i][j]*g[i][j][l]*f[i][j][k]
            assert base*a*b*c>=H.bit_count()**2*a
            assert mid==base-H.bit_count()
            assert 2*final>=df-c*e1
            assert 2*df>=fg-b*e2
            assert 2*fg>=mid-b*c*e0
            assert 8*final>=mid-4*c*e1-2*b*e2-b*c*e0
            nested+=1
    return nested


def guards():
    pools=(5,7,8);beta=(3,2,1)
    boxes=list(product(*(combinations(range(m),q) for m,q in zip(pools,beta))))
    checked=0
    for j in product(*(range(v+1)for v in beta)):
        if not any(j):continue
        face=tuple(range(t) for t in j)
        den=prod(comb(m,t) for m,t in zip(pools,j))
        num=prod(comb(k,t) for k,t in zip(beta,j))
        hits=sum(all(set(f)<=set(c)for f,c in zip(face,box))for box in boxes)
        assert hits*den==len(boxes)*num
        checked+=len(boxes)
    return checked


def protect():
    a=4;cells=list(combinations(range(a),2))
    tests=list({tuple(((X>>i&1)*(Y>>j&1)+(X>>j&1)*(Y>>i&1)) for i,j in cells)
                for X in range(1<<a) for Y in range(1<<a)})
    checks=0
    def walk(live,W):
        nonlocal checks
        if not live:return
        x=max(live,key=lambda i:sum(w*t[i] for w,t in zip(W,tests)))
        pw=[w*(8-t[x])for w,t in zip(W,tests)]
        rem=[y for y in live if y!=x]
        for z in rem+[None]:
            after=[w*(8+(0 if z is None else t[z]))for w,t in zip(pw,tests)]
            assert sum(after)<=64*sum(W);checks+=1
            walk([y for y in rem if y!=z],after)
    for m in range(1,1<<len(cells)):
        live=[i for i in range(len(cells))if m>>i&1]
        walk(live,[1]*len(tests))
        for s in live:
            walk([i for i in live if i!=s],[8+t[s]for t in tests])
    return len(tests),checks


def quantiles():
    count=0
    for b in range(1,5):
        for q in range(b,8):
            @cache
            def low(h,l,p):
                if h+l<q:return 0
                if p:
                    H=min(q,h)
                    return min(x+low(h-x,l-b+x,False)for x in range(max(0,b-q+H),min(b,H)+1))
                opts=[low(h,l,True)]
                if h:opts.append(low(h-1,l,True))
                if l:opts.append(low(h,l-1,True))
                return min(opts)
            @cache
            def high(h,l,p):
                if not h:return 0
                if p:return max(x+high(h-x,l-y,False)for x in range(min(b,h)+1)for y in range(min(b-x,l)+1))
                return high(h-1,l,True)
            for h,l,p in product(range(17),range(7),(False,True)):
                v=low(h,l,p)
                assert (b+1)*v>=b*(h-q-1)
                z=high(h,l,p)
                assert z<=b*(h-z)+b*int(p)
                count+=2
    return count


def main():
    nm=0
    for m,n in ((2,2),(3,2),(2,3)):
        v,a=finite(m,n,True);w,b=finite(m,n,False);assert w==v
        print("labelled pools",m,n,"targets",m*n,"both values",v,"arbitrary/endpoint states",a,b,flush=True);nm+=a+b
    v,b=finite(3,3,False);print("3x3 alternate costs",v,"states",b,flush=True)
    print("DP states",nm+b,"three nested repeated-face peeling checks",nested_peel(),"direct labelled guard/box tests",guards(),flush=True)
    print("unordered-slot cylinder family and adversarial paired price updates",protect(),"weighted threshold count checks",quantiles(),flush=True)


if __name__=="__main__":main()
