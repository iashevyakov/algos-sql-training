def main():
    colors = []
    for _ in range(4):
        __ = int(input())
        nums = list(map(int, input().split()))
        nums.sort()
        colors.append(nums)

    nums_1, nums_2, nums_3, nums_4 = colors
    i, j, k, m = 0, 0, 0, 0
    min_diff = 10 ** 5
    answer = None
    while i < len(nums_1) and j < len(nums_2) and k < len(nums_3) and m < len(nums_4):
        cap = nums_1[i]
        jersey = nums_2[j]
        pants = nums_3[k]
        boots = nums_4[m]

        min_color = min(cap, jersey, pants, boots)
        max_color = max(cap, jersey, pants, boots)
        diff = max_color - min_color
        if diff == 0:
            answer = (cap, jersey, pants, boots)
            break
        elif diff < min_diff:
            min_diff = diff
            answer = (cap, jersey, pants, boots)

        if min_color == cap:
            i += 1
        elif min_color == jersey:
            j += 1
        elif min_color == pants:
            k += 1
        else:
            m += 1

    print(*answer)


if __name__ == '__main__':
    main()
