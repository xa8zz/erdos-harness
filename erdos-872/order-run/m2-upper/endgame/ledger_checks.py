from fractions import Fraction as F
from itertools import product
from math import factorial


def signed():
    checks=0
    for b,w,e,win in product(range(1,21),range(12),range(12),(0,1)):
        beta=F(b,b+1)
        old=beta*(w-e)
        charged=beta*w-e
        change=win*(w-e)-charged
        assert charged<=old
        assert change==(win-beta)*w+(1-win)*e
        assert change>=(win-beta)*w
        checks+=1
    for n in range(1,8):
        for choices in product((0,1),repeat=n):
            for marked in product((0,1),repeat=n):
                original=all(choices)
                charged=all(x or m for x,m in zip(choices,marked))
                assert int(charged)>=int(original)
                checks+=1
    return checks


def convolutions():
    checks=0
    for constant in (F(1,3),F(1),F(5,2),F(13)):
        p=[F(1)]
        for j in range(14):
            assert p==[F(0)]*j+[constant**j/factorial(j)]
            p=[F(0)]+[constant*c/(k+1) for k,c in enumerate(p)]
            checks+=1
    return checks


def pending():
    checks=0
    for w,e in product(range(1,12),range(12)):
        for shared,far,senior,win in product((0,1),repeat=4):
            positive=F(21,29) if far else F(12,13)
            expense=(F(23,29) if far else positive) if shared and not senior else F(1)
            assert e*expense/(w*positive)>=F(e,w)
            if win and senior:
                assert (w-e)-(positive*w-e)==(1-positive)*w
            if not win:
                assert -(positive*w-expense*e)>=-positive*w
            checks+=1
    return checks


if __name__=="__main__":
    print(signed(),"exact signed and tag-product comparisons")
    print(convolutions(),"exact log-convolution polynomial recursions")
    print(pending(),"maturity-ratio and refund comparisons")
