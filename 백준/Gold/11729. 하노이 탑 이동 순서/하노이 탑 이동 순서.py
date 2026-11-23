N = int(input())

def solution(n, start, end):
    if n == 1:  # 기저 조건
        print(start, end)
        return

    solution(n - 1, start, 6 - (start + end))
    print(start, end)
    solution(n - 1, 6 - (start + end), end)

print(2**N - 1)
solution(N, 1, 3)
