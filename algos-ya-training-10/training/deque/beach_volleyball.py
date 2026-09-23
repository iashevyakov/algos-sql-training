from collections import deque


def main():
    n = int(input())
    deq = deque(map(int, input().split()))
    team_1_score = deq.popleft()
    team_2_score = deq.popleft()
    answers = []
    m, i = -1, 1
    while True:
        max_score = max(team_1_score, team_2_score)
        min_score = min(team_1_score, team_2_score)
        deq.append(min_score)
        answers.append((team_1_score, team_2_score))
        if max_score == n:
            m = i
            break
        team_1_score = max_score
        team_2_score = deq.popleft()
        i += 1

    q = int(input())
    for _ in range(q):
        k = int(input())
        if k <= m:
            print(*answers[k - 1])
        else:
            print(n, deq[(k - m - 1) % (n - 1)])


if __name__ == '__main__':
    main()
