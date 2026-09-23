import sys

sys.setrecursionlimit(1000000000)


def fast_pow(num: float, exp: int) -> float:
    if exp == 0:
        return 1
    if exp < 0:
        return fast_pow(1 / num, -exp)
    if exp % 2 == 0:
        return fast_pow(num * num, exp // 2)
    return num * fast_pow(num, exp - 1)

def main():
    a = float(input())
    n = int(input())
    print(fast_pow(a, n))


if __name__ == '__main__':
    main()
