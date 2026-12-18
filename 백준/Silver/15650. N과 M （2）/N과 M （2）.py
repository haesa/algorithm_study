def solution(start):
    if len(nums) == M:
        ans.append([*nums])
        return

    for k in range(start, N + 1):
        nums.append(k)

        solution(k + 1)

        nums.pop()

N, M = map(int, input().split())

ans = []
nums = []
solution(1)

for arr in ans:
    print(*arr)