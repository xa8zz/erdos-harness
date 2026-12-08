from fractions import Fraction
from itertools import combinations
from multiprocessing import Pool
import csv
import sys
from triad_lp import search


def worker(k):
    tests,w=search(k,Fraction(1))
    return (*k,tests,w is not None,str(w)if w is not None else "")


def main(total):
    vectors=[]
    for n in range(5,total+1):
        for cuts in combinations(range(1,n),4):
            pts=(0,*cuts,n);ks=tuple(b-a for a,b in zip(pts,pts[1:]))
            vectors.append(ks)
    out=csv.writer(sys.stdout,lineterminator="\n");out.writerow(["k_u","k_v","k_w","k_v_minus_w","k_u_minus_w","polygons","overload","witness"])
    with Pool(3)as pool:
        for row in pool.imap(worker,vectors,chunksize=1):out.writerow(row)


if __name__=="__main__":main(int(sys.argv[1]))
