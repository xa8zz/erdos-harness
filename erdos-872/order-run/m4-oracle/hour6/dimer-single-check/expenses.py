from fractions import Fraction as F
Q=10**9
def ceil(a,b):return -(-a//b)
for k in range(1,30001):
    d=2*k+1
    z=sum(ceil(2*Q,j*d**j) for j in range(1,18,2))
    z+=ceil(2*Q,19*d**17*(d*d-1))
    print(z)
