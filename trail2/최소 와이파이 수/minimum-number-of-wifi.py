n, m = map(int, input().split())
arr = list(map(int, input().split()))

wifi = [False] * n

count = 0
for i in range(n):
    if arr[i] == 1 and not wifi[i]:
        center = min(n - 1, i + m)
        left = max(0, center - m)
        right = min(n - 1, center + m)

        for j in range(left, right + 1):
            wifi[j] = True
        
        count += 1

print(count)