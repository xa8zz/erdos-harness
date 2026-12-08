from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from verify_prices import *
P=Path(__file__).resolve().parent


def test_new():
    T=[F(1,9),F(2,5),F(7,8)]
    profiles=[(True,False,[F(3,7),F(2,7),F(1,7),F(1,7)]),
              (True,False,[F(4,5),F(3,20),F(1,20)]),
              (False,True,[F(3,10),F(1,4),F(1,5),F(1,7),F(3,28)]),
              (False,True,[F(7,9),F(1,9),F(1,9)])]
    lines=[];bounds=[]
    rr=product([3,4,5],T,T,T[:2],profiles,[F(0),F(1,50)])
    for r,v,x,h,profile,eps in rr:
        lo=lambda x:floor(D*max(0,x-eps))
        hi=lambda x:ceil(D*min(1,x+eps))
        two,half,p=profile
        s=x/(3+v)
        a=[(1-(1-v)*s)/2,(1-(1+v)*s)/2]
        pre=[]
        for j in range(r-2):
            L=a[0]/(1+a[0]);H=L+(F(1,2)-L)*h
            pre.extend([lo(H),hi(H)]);a=[H,*[(1-H)*z for z in a]];s*=1-H
        corn=[]
        for x0,v0 in product([F(lo(x),D),F(hi(x),D)],[F(lo(v),D),F(hi(v),D)]):
            s0=x0/(3+v0)
            corn.extend(ceil(D*z) for z in [(1-(1-v0)*s0)/2,(1-(1+v0)*s0)/2,s0])
        wp=sum(p[1+two:]);pp=[r,5,8,*[k for z in a for k in [lo(z),hi(z)]],lo(s),hi(s),lo(p[0]),hi(p[0]),0,
            lo(p[1]) if two else 0,hi(p[1]) if two else 0,lo(wp),hi(wp),int(two),int(half),*corn,*pre]
        lines.append(' '.join(map(str,pp)))
        f=[*a,*[s*z for z in p]]
        bounds.append(survival(f,r,5,len(f)))
    ret=run([P/'rankN-check','--probe'],input='\n'.join(lines),text=True,capture_output=True,check=True)
    gaps=[F(int(a),Q)-b for a,b in zip(ret.stdout.split(),bounds,strict=True)]
    assert min(gaps)>=0,(float(min(gaps)),gaps.index(min(gaps)))
    print(f'{len(gaps)} exact shapes (including two known child atoms, correlated slack and guaranteed mixed locks): min gap {float(min(gaps)):.12g}')

if __name__=='__main__':test_new()
