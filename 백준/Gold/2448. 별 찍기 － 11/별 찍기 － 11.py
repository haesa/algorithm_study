def star(n):
    if n == 3:
        return ['  *  ', ' * * ', '*****']

    prev_pattern = star(n // 2)

    top = []
    for x in prev_pattern:
        indent = ' ' * (n // 2)
        top.append(indent + x + indent)

    bottom = []
    for x in prev_pattern:
        bottom.append(x + ' ' + x)

    return top + bottom

N = int(input())
pattern = star(N)

for row in pattern:
    print(row)