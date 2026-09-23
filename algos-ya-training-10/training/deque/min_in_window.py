from collections import deque


def main():
    n, k = map(int, input().split())
    nums = tuple(map(int, input().split()))
    deq = deque()
    for i, num in enumerate(nums):
        if deq and deq[0] < i - k + 1:
            deq.popleft()

        while deq and nums[deq[-1]] > num:
            deq.pop()

        deq.append(i)

        if i >= k - 1:
            print(nums[deq[0]])


if __name__ == '__main__':
    main()
