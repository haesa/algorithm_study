def star(r, c, n):
    if n == 1:
        board[r][c] = '*'
        return

    nn = n // 3

    for i in range(3):
        for j in range(3):
            if i != 1 or j != 1:
                nr = r + i * nn
                nc = c + j * nn
                star(nr, nc, n // 3)

N = int(input())

board = [[' '] * N for _ in range(N)]
star(0, 0, N)

for row in board:
    print(''.join(row))