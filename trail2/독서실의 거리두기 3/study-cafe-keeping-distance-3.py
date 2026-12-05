N = int(input())
seats = input().strip()

# 현재 앉아 있는 좌석의 위치(0-indexed 또는 1-indexed 동일하게 차이 계산 가능)
occupied = [i for i, ch in enumerate(seats) if ch == '1']

min_gap = float('inf')
max_gap = 0

for i in range(1, len(occupied)):
    gap = occupied[i] - occupied[i - 1]
    if gap < min_gap:
        min_gap = gap
    if gap > max_gap:
        max_gap = gap

answer = min(min_gap, max_gap // 2)
print(answer)


