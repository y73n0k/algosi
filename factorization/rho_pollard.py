from math import log, sqrt, gcd
from random import randint


def factorize(n, epsilon=1/10):
    T1 = 4 * round(sqrt(2 * sqrt(n) * log(1 / epsilon))) + 1
    c = randint(1, n - 1)
    F = lambda x: (x * x + c) % n
    xk = randint(1, n - 1)
    xi = xk
    for i in range(1, T1 + 1):
        xi = F(xi)
        d = gcd(xi - xk, n)

        if d > 1 and d < n:
            return d, n // d

        if d == n:
            return None

        h = i.bit_length()
        if i == (1 << h) - 1:
            xk = xi


if __name__ == "__main__":
    print(factorize((1 << 256) + 1))
