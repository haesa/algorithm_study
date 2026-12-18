def main():
    result = []
    nums = []

    N, M = map(int, input().split())
    visited = [False] * (N + 1)

    def solution():
        if len(nums) == M:
            result.append([*nums])
            return

        for k in range(1, N + 1):
            if not visited[k]:
                nums.append(k)
                visited[k] = True

                solution()

                nums.pop()
                visited[k] = False

    solution()

    ans = []
    arr = list(map(lambda x: tuple(sorted(x)), result))
    s = set()
    for t in arr:
        if not t in s:
            ans.append(t)
            s.add(t)

    for nums in ans:
        print(*nums)

main()