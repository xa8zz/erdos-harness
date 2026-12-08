from fractions import Fraction as F
from sys import argv

from dimer_sign_inputs import PS,ceil
from multi_sign_inputs import powerer


def tables(c,d,nz,maxindex=5):
    e=1-F(c);pw=powerer(e);s=10**14
    print(d,nz)
    for i in range(d,maxindex*d+1):
        g=F(pw(F(i-d,i))+1,PS)
        print(ceil(g*s),ceil(g*s*F(d,i-d)) if i>d else 0)
    for j in range(nz):
        z,v=F(j,nz),F(j+1,nz)
        m=F(v*(pw(v)+1)-z*pw(z),PS)/(1+e)*F(pw(1/(1+z))+1,PS)
        print(ceil(s*m))


if __name__=="__main__":tables(argv[1],int(argv[2]),int(argv[3]),int(argv[4]) if len(argv)>4 else 5)
