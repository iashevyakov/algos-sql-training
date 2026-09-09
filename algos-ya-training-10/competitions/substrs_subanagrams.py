from collections import Counter


def main():
    s, t = input(), input()
    t_capacity = Counter(t)
    answer, left = 0, 0
    for right in range(len(s)):
        right_char = s[right]
        t_capacity[right_char] -= 1

        while t_capacity[right_char] < 0:
            t_capacity[s[left]] += 1
            left += 1

        answer += right - left + 1
    print(answer)


if __name__ == '__main__':
    main()