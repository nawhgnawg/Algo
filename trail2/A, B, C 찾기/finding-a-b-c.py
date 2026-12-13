arr = list(map(int, input().split()))

arr.sort()

# a, b는 반드시 제일 작은 두 값
a, b = arr[0], arr[1]

# a + b + c는 반드시 제일 큰 값
c = arr[-1] - a - b

print(a, b, c)


