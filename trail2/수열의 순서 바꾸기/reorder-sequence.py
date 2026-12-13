
import sys

data = list(map(int, sys.stdin.read().split()))

n = data[0]
arr = data[1:n + 1]

ans = 0

for i in range(n - 1, 0, -1):
    if arr[i - 1] > arr[i]:
        ans = i
        break

print(ans)
