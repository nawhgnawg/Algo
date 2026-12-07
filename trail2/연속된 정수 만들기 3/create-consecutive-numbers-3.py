a, b, c = map(int, input().split())

max_moves = max(b - a - 1, c - b - 1)
print(max_moves)