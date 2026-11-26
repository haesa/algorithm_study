from collections import deque

# 상 하 좌 우
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

def bfs(r, c):
    q = deque([(r, c, 1)])
    visited = [[False] * (M + 1) for _ in range(N + 1)]
    visited[r][c] = True

    while q:
        r, c, l = q.popleft()

        if r == N and c == M:
            return l

        for k in range(4):
            nr = r + dr[k]
            nc = c + dc[k]

            if 1 <= nr <= N and 1 <= nc <= M and board[nr][nc] and not visited[nr][nc]:
                q.append((nr, nc, l + 1))
                visited[nr][nc] = True

N, M = map(int, input().split())
board = [[0] * (M + 1)] + [[0] + list(map(int, input())) for _ in range(N)]

ans = bfs(1, 1)
print(ans)