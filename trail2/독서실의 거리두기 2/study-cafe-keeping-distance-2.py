N = int(input())
seats = input()

# 처음이나 끝이 0이 있을 경우 + 0이 앖을 경우
occupied = [i for i, ch in enumerate(seats) if ch == '1']

min_gap = float('inf')
max_gap = 0

for i in range(1, len(occupied)):
    gap = occupied[i] - occupied[i - 1]
    if gap < min_gap:
        min_gap = gap
    if gap > max_gap:
        max_gap = gap

# 새 사람을 앉혀서 만들 수 있는 후보 거리들
candidate_dists = []

# 1) 기존 사람들 사이 가장 넓은 간격의 가운데에 앉는 경우
if max_gap > 0:
    candidate_dists.append(max_gap // 2)

# 2) 맨 앞(0번)이 비어 있을 때 앉는 경우
if occupied[0] > 0:
    candidate_dists.append(occupied[0])

# 3) 맨 뒤(N - 1번)가 비어 있을 때 앉는 경우
if occupied[-1] < N - 1:
    candidate_dists.append((N - 1) - occupied[-1])

best_new_dist = max(candidate_dists)

# 기존에 좁은 간격(min_gap)이 이미 있었다면 그 이상으로 넓어질 수 없음
answer = min(min_gap, best_new_dist) if min_gap != float("inf") else best_new_dist
print(answer)