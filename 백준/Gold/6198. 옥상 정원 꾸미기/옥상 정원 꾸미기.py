N = int(input())
building_height_list = [int(input()) for _ in range(N)]

ans = 0

stack = []
for i in range(N):
    while stack and stack[-1] <= building_height_list[i]:
        stack.pop()

    ans += len(stack)
    stack.append(building_height_list[i])

print(ans)
