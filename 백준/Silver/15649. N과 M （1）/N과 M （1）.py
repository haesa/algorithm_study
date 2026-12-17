def solution(nums):
    if len(nums) == M:
        print(*nums)
        return

    for k in range(1, N + 1):
        if k not in nums:
            solution([*nums, k])

N, M = map(int, input().split())

solution([])
