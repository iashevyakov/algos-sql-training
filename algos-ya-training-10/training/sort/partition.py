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


def main():
    n = int(input())
    a = list(map(int, input().split()))
    x = int(input())
    eq_idx, _ = partition(a, 0, n, x)
    print(eq_idx)
    print(n - eq_idx)


if __name__ == '__main__':
    main()
