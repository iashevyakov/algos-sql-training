def merge(a: list[int], b: list[int]) -> list[int]:
    i, j = 0, 0
    n, m = len(a), len(b)
    merged = []
    while i < n and j < m:
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    for k in range(i, n):
        merged.append(a[k])
    for k in range(j, m):
        merged.append(b[k])
    return merged


def merge_sort(nums: list[int]) -> list[int]:
    n = len(nums)
    if n <= 1:
        return nums
    mid = n // 2
    sorted_half_1 = merge_sort(nums[0: mid])
    sorted_half_2 = merge_sort(nums[mid:])
    return merge(sorted_half_1, sorted_half_2)


def main():
    _ = int(input())
    nums = list(map(int, input().split()))
    sorted_nums = merge_sort(nums)
    print(*sorted_nums)


if __name__ == '__main__':
    main()
