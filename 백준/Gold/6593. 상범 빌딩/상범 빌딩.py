from collections import deque

def bfs(sl, sr, sc):
    q = deque([(sl, sr, sc, 0)])
    visited = [[[False] * C for _ in range(R)] for _ in range(L)]
    visited[sl][sr][sc] = True

    while q:
        l, r, c, m = q.popleft()

        for k in range(6):
            nl = l + dl[k]
            nr = r + dr[k]
            nc = c + dc[k]

            if not (0 <= nl < L and 0 <= nr < R and 0 <= nc < C): continue

            if building[nl][nr][nc] == 'E':
                return m + 1

            if building[nl][nr][nc] == '.' and not visited[nl][nr][nc]:
                q.append((nl, nr, nc, m + 1))
                visited[nl][nr][nc] = True

    return -1

# 동 서 남 북 상 하
dr = [0, 0, 1, -1, 0, 0]
dc = [1, -1, 0, 0, 0, 0]
dl = [0, 0, 0, 0, 1, -1]

while True:
    L, R, C = map(int, input().split())

    if L == 0 and R == 0 and C == 0:
        break

    building = []
    for _ in range(L):
        row = []
        for i in range(R):
            row.append(list(input()))
        building.append(row)
        input()

    sl, sr, sc = -1, -1, -1

    for l in range(L):
        for r in range(R):
            for c in range(C):
                if building[l][r][c] == 'S':
                    sl = l
                    sr = r
                    sc = c
                    break
            if sl != -1 and sr != -1 and sc != -1:
                break
        if sl != -1 and sr != -1 and sc != -1:
            break

    minutes = bfs(sl, sr, sc)

    if minutes > 0:
        print(f'Escaped in {minutes} minute(s).')
    else:
        print('Trapped!')