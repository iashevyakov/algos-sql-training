def is_bracket_seq_correct(seq: str) -> bool:
    brackets_match = {'}': '{', ']': '[', ')': '('}
    stack = []
    for bracket in seq:
        if bracket not in brackets_match:
            stack.append(bracket)
        elif not stack or stack.pop() != brackets_match[bracket]:
            return False
    return not stack


def main():
    seq = input()
    is_correct = is_bracket_seq_correct(seq)
    print("yes" if is_correct else "no")


if __name__ == '__main__':
    main()
