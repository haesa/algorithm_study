def solution(nums):
    if len(nums) == M:
        print(*nums)
        return

    for k in range(1, N + 1):
        if k not in visited:
            visited.add(k)
            nums.append(k)

            solution(nums)

            nums.pop()
            visited.remove(k)

N, M = map(int, input().split())
visited = set()
solution([])
