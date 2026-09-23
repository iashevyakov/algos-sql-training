def main():
    n, k = map(int, input().split())
    nums = list(map(int, input().split()))
    odd, even = nums[::2], nums[1::2]

    def _get_ops_count(dk: int) -> int:
        combined = odd + [even_num + dk for even_num in even]
        combined.sort()
        median = combined[len(combined) // 2]
        return sum(abs(num - median) for num in combined)

    if k == 0:
        print(_get_ops_count(0))
    else:
        print(min(_get_ops_count(k), _get_ops_count(-k)))


if __name__ == '__main__':
    main()
