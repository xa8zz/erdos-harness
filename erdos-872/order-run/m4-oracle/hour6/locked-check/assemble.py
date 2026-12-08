from pathlib import Path
A=[list(map(int,l.split())) for l in Path('base.mat').read_text().splitlines()]
for l in Path('credited.txt').read_text().splitlines():
    i,a,b=map(int,l.split())
    A[i]=[v-a-b for v in A[i]]
assert all(min(r)>=0 for r in A)
Path('second-third.mat').write_text(''.join(' '.join(map(str,r))+'\n' for r in A))
