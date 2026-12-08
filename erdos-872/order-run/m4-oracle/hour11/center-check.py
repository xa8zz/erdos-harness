from fractions import Fraction as F
from itertools import product
from math import prod


def main():
    a, b, ceiling = F(31,10), F(81,20), F(20)
    choices = [(1,F(1,8)),(2,F(1,40)),(2,F(3,20)),(3,F(1,16))]
    windows = 0
    for path in product(choices,repeat=5):
        states, mult = [F(1)], []
        for rank,u in path:
            m = a**rank*u
            after = max(F(1), b**rank*u+m*states[-1])
            if after > ceiling:
                break
            mult.append(m)
            states.append(after)
        for start in range(len(mult)):
            for end in range(start+1,len(mult)+1):
                assert prod(mult[start:end]) <= (states[end]/states[start]
                        * (ceiling/(ceiling+b/a))**(end-start))
                windows += 1
    for r in range(1,46):
        for initial in [F(1), F(5,4), F(2)]:
            u = 1/(16*b**r)
            assert max(F(1),(b**r+a**r*initial)*u) == 1
    print("floored interval products",windows,"exact mark-exit regenerations",45*3)


if __name__ == "__main__":
    main()
