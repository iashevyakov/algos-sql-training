import random
import sys

sys.setrecursionlimit(10 ** 9)


def partition(nums: list[int], left: int, right: int, x: int) -> tuple[int, int]:
    eq, gr = left, left
    for i in range(left, right):
        if nums[i] < x:
            temp = nums[i]
            nums[i] = nums[gr]
            nums[gr] = nums[eq]
            nums[eq] = temp
            eq += 1
            gr += 1
        elif nums[i] == x:
            nums[i], nums[gr] = nums[gr], nums[i]
            gr += 1
    return eq, gr


def quick_sort(nums: list[int], left: int, right: int):
    if left + 1 >= right:
        return
    x = nums[random.randint(left, right - 1)]
    eq, gr = partition(nums, left, right, x)
    quick_sort(nums, left, eq)
    quick_sort(nums, gr, right)


def main():
    n = int(input())
    a = list(map(int, input().split()))
    quick_sort(a, 0, n)
    print(*a)


if __name__ == '__main__':
    main()
