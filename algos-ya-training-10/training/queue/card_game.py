from collections import deque


def main():
    q_1, q_2 = deque(), deque()
    for move in input().split():
        q_1.append(int(move))
    for move in input().split():
        q_2.append(int(move))

    total_moves, moves_limit = 0, 10 ** 6
    while q_1 and q_2 and total_moves < moves_limit:
        move_1 = q_1.popleft()
        move_2 = q_2.popleft()
        if move_1 == 0 and move_2 == 9:
            q_1.append(move_1)
            q_1.append(move_2)
        elif move_1 == 9 and move_2 == 0:
            q_2.append(move_1)
            q_2.append(move_2)
        elif move_1 > move_2:
            q_1.append(move_1)
            q_1.append(move_2)
        else:
            q_2.append(move_1)
            q_2.append(move_2)
        total_moves += 1

    if total_moves == moves_limit:
        print('botva')
    elif q_1:
        print("first", total_moves)
    else:
        print("second", total_moves)


if __name__ == '__main__':
    main()