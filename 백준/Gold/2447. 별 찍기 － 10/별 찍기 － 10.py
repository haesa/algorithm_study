def star(n):
    if n == 1:
        return ['*']

    prev_pattern = star(n // 3)

    edge = list(map(lambda x: x * 3, prev_pattern))
    middle = list(map(lambda x: x + ' ' * len(x) + x, prev_pattern))

    return edge + middle + edge

N = int(input())

pattern = star(N)

for row in pattern:
    print(row)