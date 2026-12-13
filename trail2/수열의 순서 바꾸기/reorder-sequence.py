n = int(input())
arr = list(map(int, input().split()))

# 뒤에서부터 거슬러 올라가며 arr[i - 1] > arr[i]인 첫 지점 i를 찾으면
# 0 ~ i-1 구간의 원소(총 i개)를 차례로 빼서 정렬해야 함
ans = 0
for i in range(n - 1, 0, -1):
  if arr[i - 1] > arr[i]:
    ans = i
    break

print(ans)