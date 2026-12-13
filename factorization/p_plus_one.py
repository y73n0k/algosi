from math import gcd, lcm
from random import randint


def factorize(n, B=1<<10):
    for _ in range(10_000):
        M = lcm(*range(1, B + 1))
        A = randint(1, n - 1)
        vs = (2, A)

        for b in bin(M)[2:]:
            if b == "1":
                vs_new = ((vs[0] * vs[1] - A) % n, (vs[1] * vs[1] - 2) % n)
            else:
                vs_new = ((vs[0] * vs[0] - 2) % n, (vs[0] * vs[1] - A) % n)
            vs = vs_new

        g = gcd(vs[0] - 2, n)
        if g > 1 and g < n:
            return g, n // g
        if g == 1:
            B *= 2
        elif g == n:
            B //= 2
    

if __name__ == "__main__":
    print(factorize(112729))
