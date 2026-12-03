# 3003 

need = [1, 1, 2, 2, 2, 8]

have = list(map(int, input().split()))

result = []

for n, h in zip(need, have):
    result.append(n-h)

print(*result)