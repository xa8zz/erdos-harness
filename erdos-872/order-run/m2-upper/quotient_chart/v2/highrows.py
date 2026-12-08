from tail import *
import json


def low_rank(rank,n,m,middle,K,base, executable,mode):
    inp,group=rank3_inputs(n,m,6,8192,K,72,3,12,8)
    inp+=' '+' '.join(map(str,base))
    out=run([executable,str(mode),str(rank),str(middle),'baseline'],input=inp,text=True,capture_output=True,check=True)
    print(out.stderr.replace('rank3 mass',f'rank{rank} mass'),end='',flush=True)
    return [list(map(int,x.split())) for x in out.stdout.splitlines()],group


def build(path,steps3,steps4,cap=24000,mode=2,output=None):
    bases={3:[110,170,240,300,400,520],4:[40,60,100,110,120,150]}
    bases={r:[z*Q//10000 for z in l] for r,l in bases.items()}
    D3,g3=low_rank(3,*steps3,5,bases[3],P/'rankN',mode)
    D4,g4=low_rank(4,*steps4,5,bases[4],P/'rankN',mode)
    assert g3==g4
    l=exact_ranks(cap,4)
    T=list(map(int,path.read_text().split()))
    M=[]
    for i,(a,b,t) in enumerate(zip(D3,D4,T)):
        m3=mass_exact(l[3][1],i*cap//12,(i+1)*cap//12)
        m4=mass_exact(l[4][1],i*cap//12,(i+1)*cap//12)
        b3,b4=up(bases[3][i]*m3,Q),up(bases[4][i]*m4,Q)
        print('row',i,'masses',m3/Q,m4/Q,'r3',[(min(a)+b3)/Q,(max(a)+b3)/Q], 'r4',[(min(b)+b4)/Q,(max(b)+b4)/Q],'tail5+',t/Q,flush=True)
        M.append([a0+b0+b3+b4+t for a0,b0 in zip(a,b)])
    pathj=output or P/'highrows.json';pathj.write_text(json.dumps(dict(Q=Q, composite_rows=M, column_group=g3, types=6, bins=72, memory=3,dimer_bins=12,steps3=steps3,steps4=steps4,cap=cap,tail_read_from=path.name)))
    print('high-row sums by profile:',[sum(row[j] for row in M)/Q for j in range(len(M[0]))])

if __name__=='__main__':
    A=ArgumentParser()
    A.add_argument('--tail',type=Path,default=P/'tail-direct-8-720-120-60-24000-7.out')
    A.add_argument('--steps3',nargs=3,type=int,default=[64,32,12])
    A.add_argument('--steps4',nargs=3,type=int,default=[28,14,14])
    A.add_argument('--mode',type=int,default=2)
    A.add_argument('--output',type=Path)
    a=A.parse_args();build(a.tail,a.steps3,a.steps4,mode=a.mode,output=a.output)
