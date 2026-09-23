import operator

operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul
}
operations_match = {
    "+": {'-', '*'},
    "-": {'+', '*'},
    "*": {'*'}
}
brackets = {'(', ')'}


def check_token_common(token: str):
    if (
        token not in operations and
        token not in brackets and
        not token.isdigit()
    ):
        raise ValueError()


def preprocess_infix_exp(infix_exp: str) -> list[str]:
    exp_with_spaces = ''
    for char in infix_exp:
        if char in operations or char in brackets:
            exp_with_spaces += f' {char} '
        else:
            exp_with_spaces += char

    tokens = exp_with_spaces.split()
    check_token_common(tokens[0])
    tokens_with_zeros = []
    if tokens[0] in ('+', '-'):
        tokens_with_zeros.append(0)
    tokens_with_zeros.append(tokens[0])

    for i in range(1, len(tokens)):
        check_token_common(tokens[i])
        if i == len(tokens) - 1 and tokens[i] in operations:
            raise ValueError()
        if tokens[i] in operations and tokens[i - 1] in operations:
            raise ValueError()
        if tokens[i].isdigit() and tokens[i - 1].isdigit():
            raise ValueError()
        if tokens[i] == ')' and tokens[i - 1] in operations:
            raise ValueError()
        if tokens[i - 1] == '(' and tokens[i] in (')', '*'):
            raise ValueError()
        if tokens[i - 1] == '(' and tokens[i] in ('+', '-'):
            tokens_with_zeros.append('0')
        tokens_with_zeros.append(tokens[i])
    return tokens_with_zeros


def get_postfix_exp(exp: str) -> list[str]:
    tokens = preprocess_infix_exp(exp)
    postfix_exp = []
    stack = []
    for token in tokens:
        if token.isdigit():
            postfix_exp.append(token)
        elif token == '(':
            stack.append(token)
        elif token in operations:
            while stack and stack[-1] in operations_match[token]:
                postfix_exp.append(stack.pop())
            stack.append(token)
        else:
            while stack and stack[-1] != '(':
                postfix_exp.append(stack.pop())
            if not stack or stack[-1] != '(':
                raise ValueError()
            stack.pop()
    while stack:
        char = stack.pop()
        if char not in operations:
            raise ValueError()
        postfix_exp.append(char)
    return postfix_exp


def get_postfix_exp_value(postfix_tokens: list[str]) -> int:
    stack = []
    for token in postfix_tokens:
        if token.isdigit():
            stack.append(int(token))
        else:
            num_2, num_1 = stack.pop(), stack.pop()
            operation = operations[token]
            new_num = operation(num_1, num_2)
            stack.append(new_num)
    return stack.pop()


def main():
    exp = input().strip()
    try:
        postfix_exp = get_postfix_exp(exp)
    except ValueError:
        print('WRONG')
    else:
        postfix_exp_value = get_postfix_exp_value(postfix_exp)
        print(postfix_exp_value)


if __name__ == '__main__':
    main()
