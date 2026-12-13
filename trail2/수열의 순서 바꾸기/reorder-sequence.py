n = int(input())
arr = list(map(int, input().split()))

# 뒤에서부터 연속으로 증가(arr[i - 1] < arr[i])하는 구간 길이
keep = 1
for i in range(n - 1, 0, -1):
  if arr[i - 1] < arr[i]:
    keep += 1
  else:
    break

print(n - keep)