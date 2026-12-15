arr = list(map(int, input().split()))

arr.sort()

# 최적 방식
a, b = arr[0], arr[1]
if a + b == arr[2]:
    c = arr[3]
else:
    c = arr[2]

d = arr[-1] - a - b - c

print(a, b, c, d)


# 내 방식
# a, b = arr[0], arr[1]   # a, b는 가장 작은 두 닶
# sum_cd = arr[-1] - a - b    # b + c는 가장 큰 값에서 a, b를 뺀 값

# # b + c + d , a + c + d, a + b + d 순으로 크다
# d = arr[-4] - a - b
# c = sum_cd - d

# print(a, b, c, d)

