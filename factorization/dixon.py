from math import log, sqrt, exp, gcd
from utils import primes, smooth, get_kernel, get_depence
from random import randint


def factorize(n):
    B = int(exp(sqrt(log(n) * log(log(n)) / 2)))
    ps = primes(B)

    for p in ps:
        if n % p == 0:
            return p, n // p

    matrix = []
    vals = []
    while len(matrix) < int(B / log(B)) + 10:
        x = randint(2, n - 1)
        r, is_smooth = smooth(pow(x, 2, n), ps)
        if is_smooth:
            matrix.append(r)
            vals.append(x)
    kernel = get_kernel(matrix)

    while True:
        idx = get_depence(kernel)

        x = 1
        for i in idx:
            x = (x * vals[i]) % n

        y = 1
        for i in range(len(ps)):
            v = sum(matrix[j][i] for j in idx) // 2
            y = (y * pow(ps[i], v, n)) % n

        assert pow(x, 2, n) == pow(y, 2, n)

        d = gcd(x - y, n)
        if d != 1 and d != n:
            return d, n // d


if __name__ == "__main__":
    print(factorize(10007 * 14983))
    # print(factorize(4177661927 * 2360339521))
