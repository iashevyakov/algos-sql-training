"""Кол-во обменов в пузырьковой сортировке (все элементы различны)."""


def merge(a: list[int], b: list[int]) -> tuple[list[int], int]:
    i, j = 0, 0
    n, m = len(a), len(b)
    merged = []
    inv_cnt = 0
    while i < n and j < m:
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
            inv_cnt += n - i
    for k in range(i, n):
        merged.append(a[k])
    for k in range(j, m):
        merged.append(b[k])
    return merged, inv_cnt


def merge_sort(nums: list[int]) -> tuple[list[int], int]:
    n = len(nums)
    if n <= 1:
        return nums, 0

    mid = n // 2
    left, inv_left = merge_sort(nums[0: mid])
    right, inv_right = merge_sort(nums[mid:])
    merged_nums, inv_merge = merge(left, right)
    return merged_nums, inv_left + inv_right + inv_merge


if __name__ == "__main__":
    _ = int(input())
    nums = list(map(int, input().strip().split()))
    _, swap_cnt = merge_sort(nums)
    print(swap_cnt)
