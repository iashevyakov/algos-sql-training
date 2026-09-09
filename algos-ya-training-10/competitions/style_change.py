def to_snake_case(s: str) -> str:
    answer = ''
    for i, char in enumerate(s):
        if char.isupper() and i != 0:
            answer += f'_{char.lower()}'
        else:
            answer += char.lower()
    return answer


def main():
    n = int(input())
    for _ in range(n):
        s = input()
        print(to_snake_case(s))


if __name__ == '__main__':
    main()
