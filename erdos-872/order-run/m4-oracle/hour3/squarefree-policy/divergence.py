import csv
import itertools
import subprocess
import sys

from collect import HELD


def first_difference(binary,n,who,shorteners):
    jobs = [subprocess.Popen([binary,str(n),"default",who,"block",s,"trace"],
                             stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
            for s in shorteners]
    assigned=0
    try:
        while True:
            a,b=(job.stdout.readline() for job in jobs)
            assert a and b
            if a.startswith(b"M,"):
                assert b.startswith(b"M,")
                return n,who,*shorteners,0,"",0,0,0,0,assigned
            aa,bb=(line.split(b",",4) for line in (a,b))
            assert aa[0]==bb[0]==b"T" and aa[1:3]==bb[1:3]
            if aa[3]!=bb[3]:
                return (n,who,*shorteners,int(aa[1]),aa[2].decode(),int(aa[3]),int(bb[3]),
                        a.count(b",")-3,b.count(b",")-3,assigned)
            assert a==b
            assigned+=a.count(b",")-3
    finally:
        for job in jobs:
            if job.poll() is None:
                job.terminate()
            job.communicate()


if __name__ == "__main__":
    binary,who=sys.argv[1:3]
    output=csv.writer(sys.stdout,lineterminator="\n")
    output.writerow("n,starter,left_S,right_S,ply,mover,left_move,right_move,left_claims,"
                    "right_claims,assigned_before".split(","))
    for n,s in itertools.product(HELD,("coupon","fixed")):
        output.writerow(first_difference(binary,n,who,(s,"weighted")))
