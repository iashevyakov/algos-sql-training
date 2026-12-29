def main():
    n, *heights = list(map(int, input().split()))
    heights.append(0)
    stack = []
    max_area = 0

    for i, h in enumerate(heights):
        while stack and heights[i] < heights[stack[-1]]:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1 if stack else i
            max_area = max(max_area, height * width)
        stack.append(i)

    print(max_area)


if __name__ == '__main__':
    main()
