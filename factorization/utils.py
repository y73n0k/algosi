import galois


GF2 = galois.GF(2)


def primes(n):
    sieve = [True] * n
    sieve[0:2] = [False, False]
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i ** 2, n, i):
                sieve[j] = False
    return tuple(i for i, is_prime in enumerate(sieve) if is_prime)


def smooth(v, ps):
    res = [0] * len(ps)
    for i, p in enumerate(ps):
        while v % p == 0:
            res[i] += 1
            v //= p
    return tuple(res), abs(v) == 1


def get_kernel(matrix):
    return GF2([[v & 1 for v in r] for r in matrix]).left_null_space()


def get_depence(kernel):
    coeffs = GF2.Random(kernel.shape[0])
    v = coeffs @ kernel
    return tuple(i for i in range(len(v)) if v[i] == 1)
