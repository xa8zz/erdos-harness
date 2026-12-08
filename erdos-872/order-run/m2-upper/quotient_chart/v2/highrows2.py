from highrows import *


def profile_data(n,m,K,np=8192,b=72,mm=3,db=12):
    group=[];pf=[];label=[];cuts=[F(i,144) for i in [0,1,3,6,12,24,40,60,72]]
    def add(title,a,b,ddlo=F(),ddhi=F(),wlo=None,whi=None,two=False,half=False,high=False):
        if wlo is None:wlo=1-b
        if whi is None:whi=1-a
        lower=lambda x:(D*x).__floor__()
        upper=lambda x:(D*x).__ceil__()
        pf.append([lower(a),upper(b),int(high),lower(ddlo),upper(ddhi),lower(wlo),upper(whi),int(two),int(half)])
        label.append(title)
        return len(pf)-1
    for i in range(6):
        group.append(add(['high',i],F(i,12),F(i+1,12),high=True))
    for i in range(6):
        for v in range(3):
            L,H=F(v,9),F(v+1,9)
            al,ah=max(F(i,12),(1-H)/2),min(F(i+1,12),F(1,2),1-2*L)
            if al>ah:
                g=add(['dimer',i,v],F(i,12),F(i+1,12))
            else:
                g=add(['dimer',i,v],al,ah,max(F(),1-H-ah),1-L-al,L,H,True)
            group.extend([g]*(db//3))
    gp={}
    for v,(L,H) in enumerate(zip(cuts,cuts[1:])):
        for k in range(mm+1):
            if not k:
                g=add(['prime',v,k],1-H,1-L,wlo=L,whi=H,half=True)
            else:
                w,W=F(k-1,2*mm),F(k,2*mm)
                g=add(['prime',v,k],1-H,1-L,L*(1-W),H*(1-w),L*w,H*W,True)
            gp[v,k]=g
    for j in range(b):
        v=next(i for i,(L,H) in enumerate(zip(cuts,cuts[1:])) if L<=F(j,2*b)<F(j+1,2*b)<=H)
        group.extend(gp[v,k] for k in range(mm+1))
    a=[power(F(i,np),-3,5) for i in range(np+1)]
    x=[power(F(i,n),7,5) for i in range(n+1)]
    xx=[(max(0,5*(e[0]-s[1])//7),up(5*(e[1]-s[0]),7)) for s,e in zip(x,x[1:])]
    vp=[(power(F(3*n+i+1,n),-7,5)[0],power(F(3*n+i,n),-7,5)[1]) for i in range(n)]
    flat=' '.join(map(str,[n,m,6,np,len(pf),0,0,K,*[x for z in a+xx+vp+pf for x in z]]))
    return flat,group,label


def low(r,n,m,middle,base):
    inp,g,label=profile_data(n,m,6);inp+=' '+' '.join(map(str,base))
    out=run([P/'rankN2','8',str(r),str(middle),'baseline'],input=inp,text=True,capture_output=True,check=True)
    print(out.stderr.replace('rank3 mass',f'rank{r} mass'),end='',flush=True)
    return [list(map(int,x.split())) for x in out.stdout.splitlines()],g,label


def build(path,steps3,steps4,cap=24000):
    base={3:[110,170,240,300,400,520],4:[40,60,100,110,120,150]}
    base={r:[z*Q//10000 for z in l] for r,l in base.items()}
    d3,g,label=low(3,*steps3,base[3]);d4,g4,l4=low(4,*steps4,base[4]);assert g==g4 and label==l4
    er=exact_ranks(cap,4)
    tail=list(map(int,path.read_text().split()));M=[]
    for i,(a,b,t) in enumerate(zip(d3,d4,tail)):
        m3=mass_exact(er[3][1],i*cap//12,(i+1)*cap//12)
        m4=mass_exact(er[4][1],i*cap//12,(i+1)*cap//12)
        b3,b4=up(base[3][i]*m3,Q),up(base[4][i]*m4,Q)
        print('row',i,'r3',[(min(a)+b3)/Q,(max(a)+b3)/Q], 'r4',[(min(b)+b4)/Q,(max(b)+b4)/Q],'tail5+',t/Q,flush=True)
        M.append([a0+b0+b3+b4+t for a0,b0 in zip(a,b)])
    (P/'highrows-two.json').write_text(json.dumps(dict(Q=Q,composite_rows=M,column_group=g,profiles=label,types=6,bins=72,memory=3,dimer_bins=12,steps3=steps3,steps4=steps4,cap=cap,tail_read_from=path.name)))

if __name__=='__main__':
    A=ArgumentParser()
    A.add_argument('--tail',type=Path,default=P/'tail-direct-11-1440-240-120-24000-10.out')
    A.add_argument('--steps3',nargs=3,type=int,default=[72,36,12])
    A.add_argument('--steps4',nargs=3,type=int,default=[32,16,16])
    a=A.parse_args();build(a.tail,a.steps3,a.steps4)
