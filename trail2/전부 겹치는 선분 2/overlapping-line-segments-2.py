n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

# O(N)
pref_max = [0] * n
pref_min = [0] * n
suff_max = [0] * n
suff_min = [0] * n

# 0 ~ k번 선분까지의 시작점 최댓값 / 끝점 최솟값
pref_max[0], pref_min[0] = segments[0][0], segments[0][1]
for i in range(1, n):
  x1, x2 = segments[i]
  pref_max[i] = max(pref_max[i - 1], x1)
  pref_min[i] = min(pref_min[i - 1], x2)

# k ~ n-1번 선분까지의 시작점 최댓값 / 끝점 최솟값
suff_max[n - 1], suff_min[n - 1] = segments[n - 1][0], segments[n - 1][1]
for i in range(n - 2, -1, -1):
  x1, x2 = segments[i]
  suff_max[i] = max(suff_max[i + 1], x1)
  suff_min[i] = min(suff_min[i + 1], x2)

found = False
for i in range(n):
  if i == 0:
    max_x1, min_x2 = suff_max[1], suff_min[1]
  elif i == n - 1:
    max_x1, min_x2 = pref_max[n - 2], pref_min[n - 2]
  else:
    max_x1 = max(pref_max[i - 1], suff_max[i + 1])
    min_x2 = min(pref_min[i - 1], suff_min[i + 1])

  if max_x1 <= min_x2:
    found = True
    break

print("Yes" if found else "No")


# O(N^2)
# answer = False
# for i in range(n):
#     max_x1 = max(x1 for idx, (x1, _) in enumerate(segments) if idx != i)
#     min_x2 = min(x2 for idx, (_, x2) in enumerate(segments) if idx != i)

#     if max_x1 <= min_x2:
#         answer = True
#         break

# print("Yes" if answer else "No")
    