N = int(input())
board = [list(map(int, input())) for _ in range(N)]

def solution(r, c, size):
    flag = True
    for i in range(size):
        for j in range(size):
            if board[r][c] != board[r + i][c + j]:
                flag = False
                break
        if flag == False:
            break

    # 기저 조건
    if flag:
        print(board[r][c], end='')
        return

    print('(', end='')

    # 분할
    next_size = size // 2
    for i in range(2):
        for j in range(2):
            solution(r + next_size * i, c + next_size * j, next_size)

    print(')', end='')

solution(0, 0, N)