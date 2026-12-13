from math import gcd, lcm
from random import randint


def factorize(n, B=1<<10):
    for _ in range(10_000):
        M = lcm(*range(1, B + 1))
        a = randint(1, n - 1)
        g = gcd(a, n)
        if g > 1:
            return g, n // g

        g = gcd(pow(a, M, n) - 1, n)
        if g > 1 and g < n:
            return g, n // g
        if g == 1:
            B *= 2
        elif g == n:
            B //= 2
    

if __name__ == "__main__":
    print(factorize(100801 * 2521))
