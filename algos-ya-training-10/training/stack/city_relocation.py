import sys


def main():
    n = int(input())
    prices = tuple(map(int, input().split()))
    stack = []
    answer = [-1] * n
    for i in range(0, n):
        if not stack or stack[-1][1] <= prices[i]:
            stack.append((i, prices[i]))
        else:
            while stack and stack[-1][1] > prices[i]:
                city_idx, _ = stack.pop()
                answer[city_idx] = i
            stack.append((i, prices[i]))
    print(*answer)



if __name__ == '__main__':
    main()