def main():
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    b = list(map(int, input().split()))
    i, j = 0, 0
    answer = []
    while i < n and j < m:
        if a[i] <= b[j]:
            answer.append(a[i])
            i += 1
        else:
            answer.append(b[j])
            j += 1
    for k in range(i, n):
        answer.append(a[k])
    for k in range(j, m):
        answer.append(b[k])
    print(*answer)


if __name__ == '__main__':
    main()
