from tail import *
import json
from argparse import ArgumentParser


def prep(cm,mesh,first,last,steps,degree,path):
    c=F(3,5)
    m0,m1=interval(c,mesh,9,omega_cells(mesh,9),euler_box())
    lc,hc=lt.cap_enclosure(c,cm,Box(m0/(1+m0),m1/(1+m1)),Box(*prime_moment(c)))
    caps=rank_caps(cm,lc,hc,last)
    exact=exact_ranks(cm,last-1)
    np=8192
    data=[6,cm,last-first+1,np,len(steps),*steps,0,*[power(F(i,np),-3,5)[0] for i in range(1,np+1)]]
    for r in range(first,last+1):
        isexact=r<last
        if isexact:
            hi=exact[r][1]
            mass=[mass_exact(hi,j*cm//12,(j+1)*cm//12) for j in range(6)]
        else:
            ll,hh=caps[r]
            mass=[up(mass_cap(ll,hh,j*cm//12,(j+1)*cm//12,cm//r)*Q,CQ) for j in range(6)]
        data += [r,min(r-1,degree),*[lt.ceil_fraction(Q*H_row(r,F(j+1,12))) for j in range(6)],*mass]
        for d in range(len(steps)+1):
            ss=r-d
            if isexact:
                data += [0,*exact[ss][0],*exact[ss][1]]
            else:
                lo,hi=caps[ss]
                data += [cm//ss,*[x*Q//CQ for x in lo],*[up(x*Q,CQ) for x in hi]]
    path.write_text(' '.join(map(str,data)))


if __name__=='__main__':
    a=ArgumentParser()
    a.add_argument('--first',type=int,default=8)
    a.add_argument('--last',type=int,default=8)
    a.add_argument('--cap',type=int,default=24000)
    a.add_argument('--steps',type=int,nargs='+',default=[48,12,8,6])
    a.add_argument('--degree',type=int,default=7)
    a.add_argument('--signed',type=int,nargs=6)
    o=a.parse_args()
    p=P/f'cont-v2-{o.first}-{o.last}-{o.cap}-{o.degree}-{"-".join(map(str,o.steps))}.in'
    if not p.is_file():prep(o.cap,50000,o.first,o.last,o.steps,o.degree,p)
    if o.signed:
        f=p.read_text().split()
        off=6+len(o.steps)+int(f[3])
        f[off:off]=list(map(str,o.signed))
        z=run([P/'continuation','signed'],input=' '.join(f),text=True,capture_output=True,check=True)
    else:
        with p.open() as f:
            z=run([P/'continuation'],stdin=f,text=True,capture_output=True,check=True)
    print(z.stderr,end='')
    print(z.stdout,end='')
    print('sum',sum(map(int,z.stdout.split())))
