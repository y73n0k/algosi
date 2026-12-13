from math import log, sqrt, exp, gcd, isqrt
from utils import primes, smooth, get_kernel, get_depence
from cipolla import sqrt_mod


def factorize(n):
    B = int(exp(sqrt(log(n) * log(log(n)) / 2)))
    ps = primes(B)

    for p in ps:
        if n % p == 0:
            return p, n // p

    H = isqrt(n) + 1
    J = H ** 2 - n
    F = lambda x: x ** 2 + 2 * H * x + J
    M = 10 * B
    A, C = -M, M
    sieve = [F(x) for x in range(A, C + 1)]

    def update_sieve(x, p):
        for i in range((x - A) % p, len(sieve), p):
            while sieve[i] != 0 and sieve[i] % p == 0:
                sieve[i] //= p

    update_sieve((n - H) % 2, 2)

    for p in ps[1:]:
        D = n % p
        if pow(D, (p - 1) // 2, p) != 1:
            continue

        r = sqrt_mod(D, p)[0]
        x0 = (-H + r) % p
        x1 = (-H - r) % p

        update_sieve(x0, p)
        update_sieve(x1, p)

    matrix = []
    vals = []
    for i, v in enumerate(sieve):
        if v == 1:
            x = A + i
            f = F(x)
            r, is_smooth = smooth(f, ps)
            if is_smooth:
                matrix.append((int(f < 0),) + r)
                vals.append(x)
    kernel = get_kernel(matrix)

    ps = (-1, ) + ps
    while True:
        idx = get_depence(kernel)

        x = 1
        for i in idx:
            x = (x * (H + vals[i])) % n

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
    print(factorize(4177661927 * 2360339521))
    print(factorize(1087943680067 * 629404238527))
