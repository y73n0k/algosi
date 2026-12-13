from math import sqrt


def factorize(n):
    res = {}

    def commit_factor(p, d):
        v = 1
        while d % p == 0:
            d //= p
            v += 1
        res[p] = v
        return d
        
    p = 2
    if n % 2 == 0:
        n //= 2
        n = commit_factor(2, n)

    for p in range(3, int(sqrt(n)) + 1, 2):
        if n == 1:
            break

        if n % p == 0:
            n //= p
            n = commit_factor(p, n)

    return res


if __name__ == "__main__":
    print(factorize(2 ** 5 * 3 ** 2 * 5 ** 1 * 7 ** 1 * 11 ** 1 * 13 ** 1))