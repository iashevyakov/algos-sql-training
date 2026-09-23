import operator


def main():
    exp_parts = input().strip().split()
    stack = []
    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul
    }
    for char in exp_parts:
        if char.isdigit():
            stack.append(int(char))
        else:
            num_2, num_1 = stack.pop(), stack.pop()
            operation = operations[char]
            new_num = operation(num_1, num_2)
            stack.append(new_num)
    print(stack.pop())



if __name__ == '__main__':
    main()
