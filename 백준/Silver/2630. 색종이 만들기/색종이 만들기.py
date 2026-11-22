N = int(input())
paper = [list(map(int, input().split())) for _ in range(N)]

ans = [0] * 2

def cut(r, c, size):
    s = set()
    for i in range(size):
        for j in range(size):
            s.add(paper[r + i][c + j])

    # 기저 조건
    if len(s) == 1:
        ans[paper[r][c]] += 1
        return

    # 분할
    next_size = size // 2
    for i in range(2):
        for j in range(2):
            cut(r + next_size * i, c + next_size * j, next_size)

cut(0, 0, N)

for x in ans:
    print(x)