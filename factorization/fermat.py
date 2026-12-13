from math import isqrt


def factorize(n):
    for x in range(isqrt(n) + 1, (n + 1) // 2 + 1):
        t = x * x - n
        y = isqrt(t)
        if y * y == t:
            return x - y, x + y


if __name__ == "__main__":
    print(factorize(320685538460442389338439650320291697627 * 320685538460442389338439650320291697687))