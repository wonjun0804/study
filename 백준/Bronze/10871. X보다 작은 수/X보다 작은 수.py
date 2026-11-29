n, x = map(int, input().split())
a = list(map(int, input().split()))
print(*[v for v in a if v < x])