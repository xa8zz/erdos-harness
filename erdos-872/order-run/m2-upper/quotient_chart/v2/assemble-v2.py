from run import *
import json


def read(name):
    return json.loads((P/name).read_text())


def write(name,obj):
    (P/name).write_text(json.dumps(obj))


def combine_tail():
    z={int(x.split()[1]):list(map(int,x.split()[2:])) for x in (P/'tail-extended.log').read_text().splitlines() if x.startswith('bucket ')}
    for r,path in [(5,'rank5-direct-20-10-10.json'),(6,'rank6-direct-14-8-7.json')]:
        z[r]=[min(a,b) for a,b in zip(read(path),z[r])]
    tail=list(map(sum,zip(*z.values())))
    (P/'tail-combined.out').write_text(' '.join(map(str,tail))+'\n')
    return tail


def combine_rows(include_two=True):
    tail=combine_tail()
    z=read('highrows-refined.json')
    matrices=[read(n)['composite_rows'] for n in ['highrows-original.json','highrows-factorized.json','highrows-refined.json']]
    old_tail=list(map(int,(P/'tail-direct-8-720-120-60-24000-7.out').read_text().split()))
    r=[[min(x)-old_tail[i]+tail[i] for x in zip(*(m[i] for m in matrices))] for i in range(6)]
    if include_two and (P/'highrows-two.json').is_file():
        z=read('highrows-two.json');two=z['composite_rows']
        tail_two=list(map(int,(P/z['tail_read_from']).read_text().split()))
        def coarse_group(label):
            typ,i,*_=label
            return i if typ=='high' else i+6 if typ=='dimer' else i+12
        r=[[min(row[coarse_group(lab)],v-tail_two[i]+tail[i]) for v,lab in zip(two[i],z['profiles'])] for i,row in enumerate(r)]
    z['composite_rows']=r;z['tail_read_from']='tail-combined.out'
    z['assembly']='Entrywise min of independently directed rank-three/four charts; disjoint tail array added once.'
    write('highrows-v2.json',z)
    print('tail sum',sum(tail)/Q,'profiles:',len(r[0]))


if __name__=='__main__':
    combine_rows()
