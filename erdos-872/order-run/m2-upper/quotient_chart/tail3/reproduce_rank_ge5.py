from argparse import ArgumentParser
from ast import literal_eval
from pathlib import Path
from subprocess import run
import json
import sys
from fractions import Fraction as F
from tail import exact_ranks, H_row, mass_exact, lt

P=Path(__file__).resolve().parent
Q=10**12


def compute(script,*args):
    command=[sys.executable,str(P/script),*map(str,args)]
    print(' '.join(command[1:]),flush=True)
    result=run(command,check=True,text=True,capture_output=True)
    print(result.stdout,end='',flush=True)
    return result.stdout.splitlines()


def chart(r,*args):
    values=[literal_eval(s.removeprefix('rows ')) for s in compute('rank56.py',r,*args) if s.startswith('rows ')]
    assert len(values)==1 and len(values[0])==6
    assert all(len(row)==1 for row in values[0])
    return [row[0] for row in values[0]]

def assemble(r5,r6,r7a,cc):
    cm=24000
    exact=exact_ranks(cm,7)
    caps={r:[lt.ceil_fraction(H_row(r,F(j+1,12))*mass_exact(exact[r][1],j*cm//12,(j+1)*cm//12))
             for j in range(6)] for r in (5,6,7)}
    r5=list(map(min,zip(r5,caps[5])))
    r6=list(map(min,zip(r6,caps[6])))
    r7=list(map(min,zip(r7a,cc[7],caps[7])))
    rows=[r5,r6,r7,cc[8]]
    absolute=[sum(c) for c in zip(*rows)]
    assert sum(absolute)<700000000
    return {'denominator':Q,'exact5':r5,'exact6':r6,'exact7':r7,'at_least8':cc[8],
            'exact7_candidates':[r7a,cc[7]],'rows':absolute,'sum_numerator':sum(absolute)}


def main():
    a=ArgumentParser()
    a.add_argument('--no-build',action='store_true')
    a.add_argument('--write',type=Path,default=P/'rank-ge5-rows.json')
    args=a.parse_args()
    if not args.no_build:
        for bin in ('rank56','continuation'):
            run(['g++','-O3','-std=c++20',str(P/(bin+'.cpp')),'-o',str(P/bin)],check=True)
    run([sys.executable,str(P/'check_rank_ge5.py')],check=True)
    r5=chart(5,'--n',28,'--m',22,'--mid',14,'--inner',14)
    r6=chart(6,'--n',20,'--m',18,'--mid',8,'--inner',10,'--after_inner',7)
    r7a=chart(7,'--n',14,'--m',14,'--mid',7,'--inner',9,'--after_inner',5,'--preouter',5)
    ls=compute('continuation.py','--first',7,'--last',8,'--steps',216,54,28,16,'--cap',48000,
               '--signed',0,0,1000000,80000000,400000000,1500000000)
    cc={int(s.split()[-1]):list(map(int,s.split()[:6])) for s in ls if ' rank ' in s}
    assert set(cc)=={7,8} and all(len(r)==6 for r in cc.values())
    contents=assemble(r5,r6,r7a,cc)
    args.write.write_text(json.dumps(contents,indent=2)+'\n')
    print(json.dumps(contents),flush=True)


if __name__=='__main__':
    main()
