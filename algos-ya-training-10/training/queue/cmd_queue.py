from collections import deque


def main():
    q = deque()
    cmd = input()
    while cmd != 'exit':
        if cmd.startswith('push'):
            num = cmd.split()[-1]
            q.append(num)
            print('ok')
        elif cmd == 'front':
            if not q:
                print('error')
            else:
                print(q[0])
        elif cmd == 'pop':
            if not q:
                print('error')
            else:
                print(q.popleft())
        elif cmd == 'size':
            print(len(q))
        elif cmd == 'clear':
            while q:
                q.popleft()
            print('ok')
        cmd = input()
    print('bye')

if __name__ == '__main__':
    main()