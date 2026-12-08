from highrows import *


def make_input(n,m,c,np,K):
    a=[power(F(i,np),-3,5) for i in range(np+1)]
    x=[power(F(i,n),7,5) for i in range(n+1)]
    xx=[(max(0,5*(e[0]-s[1])//7),up(5*(e[1]-s[0]),7)) for s,e in zip(x,x[1:])]
    vp=[(power(F(3*n+i+1,n),-7,5)[0],power(F(3*n+i,n),-7,5)[1]) for i in range(n)]
    flat=' '.join(map(str,[n,m,c,np,1,0,0,K,*[x for z in a+xx+vp+[(0,D,0)] for x in z]]))
    return flat

if __name__=='__main__':
    A=ArgumentParser()
    A.add_argument('--rank',type=int,default=5)
    A.add_argument('--n',type=int,default=18)
    A.add_argument('--outer',type=int,default=8)
    A.add_argument('--middle',type=int,default=8)
    a=A.parse_args()
    r=a.rank;n=a.n;m=a.outer;middle=a.middle;cap=24000;c=6
    bases={4:[40,60,100,110,120,150],5:[4,8,22,35,43,59],6:[3,5,14,22,29,40]}[r]
    base=[z*Q//10000 for z in bases]
    inp=make_input(n,m,c,8192,min(8,r+2))+' '+' '.join(map(str,base))
    out=run([P/'rankN2','7',str(r),str(middle),'baseline'],input=inp,text=True,capture_output=True,check=True)
    print(out.stderr.replace('rank3 mass',f'rank{r} mass'),end='')
    ex=[int(x) for x in out.stdout.split()]
    er=exact_ranks(cap,r)[r][1]
    rows=[up(base[j]*mass_exact(er,j*cap//12,(j+1)*cap//12),Q)+x for j,x in enumerate(ex)]
    print('rows',rows,'sum',sum(rows)/Q)
    (P/f'rank{r}-direct-{n}-{m}-{middle}.json').write_text(json.dumps(rows))
