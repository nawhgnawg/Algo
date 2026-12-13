n = int(input())
arr = list(map(int, input().split()))

# 뒤에서부터 연속으로 오름차순(arr[i - 1] < arr[i])이 유지되는 원소 개수
suffix_len = 1
for i in range(n - 1, 0, -1):
  if arr[i - 1] < arr[i]:
    suffix_len += 1
  else:
    break

print(n - suffix_len)