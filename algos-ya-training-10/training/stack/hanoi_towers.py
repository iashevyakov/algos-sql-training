def move(n, x, y):
    if n == 0:
        return

    tmp = 6 - x - y
    move(n - 1, x, tmp)
    print(n, x, y)
    move(n - 1, tmp, y)


def main():
    n = int(input())
    move(n, 1, 3)


if __name__ == '__main__':
    main()
