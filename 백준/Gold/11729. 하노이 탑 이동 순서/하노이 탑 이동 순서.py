N = int(input())

ans = []
def solution(n, start, end):
    if n == 1:  # 기저 조건
        ans.append((start, end))
        return

    solution(n - 1, start, 6 - (start + end))
    solution(1, start, end)
    solution(n - 1, 6 - (start + end), end)

solution(N, 1, 3)

print(len(ans))
for A, B in ans:
    print(A, B)
