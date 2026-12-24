import sys
input = sys.stdin.readline

N = int(input())
building = [int(input()) for _ in range(N)]

ans = 0

stack = []
for i in range(N):
    while stack and stack[-1] <= building[i]:
        stack.pop()

    ans += len(stack)
    stack.append(building[i])

print(ans)
