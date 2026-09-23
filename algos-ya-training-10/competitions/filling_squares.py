def main():
    x, y = map(int, input().split())
    answer = 0
    while y > 0:
        answer += x // y
        x, y = y, x % y
    print(answer)


if __name__ == '__main__':
    main()