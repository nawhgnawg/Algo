a, b, x, y = map(int, input().split())

# 기본
# abs(b - a)

# 텔레포트 이용
# abs(a - x) + abs(b - y)
# abs(a - y) + abs(b - x)

print(min(abs(b - a), abs(a - x) + abs(b - y), abs(a - y) + abs(b - x)))
