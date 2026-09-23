def main():
    n = int(input())
    ordered_brackets = input()
    s = input()
    stack = []
    brackets_match = {']': '[', ')': '('}
    for bracket in s:
        if bracket in brackets_match:
            stack.pop()
        else:
            stack.append(bracket)
    answer = s
    for _ in range(len(s), n):
        for o_bracket in ordered_brackets:
            if o_bracket in brackets_match:
                if stack and stack[-1] == brackets_match[o_bracket]:
                    answer += o_bracket
                    stack.pop()
                    break
            elif n - (len(answer) + 1) >= len(stack) + 1:
                answer += o_bracket
                stack.append(o_bracket)
                break
    print(answer)


if __name__ == '__main__':
    main()